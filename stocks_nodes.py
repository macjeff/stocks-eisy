import json
import re
import threading
import time
import urllib.parse
import urllib.request

import udi_interface

LOGGER = udi_interface.LOGGER

UA = {'User-Agent': 'Mozilla/5.0 (eisy Stocks plugin)'}
OPEN_EVERY = 60          # seconds between updates while pre-market, open or after hours
CLOSED_EVERY = 900       # seconds between updates when the market is closed
RETRY_EVERY = 120
BLANK = ' '
MAX_STOCKS = 60


def _json(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode('utf-8'))


def parse_row(value):
    """'AAPL, 10' -> ('AAPL', 10.0). The symbol may be missing ('' returned)."""
    text = re.sub(r'(?<=\d),(?=\d{3}(?!\d))', '', str(value or ''))
    text = re.sub(r'\d+(?:\.\d+)?\s*%', ' ', text)   # the alert level is not a share count
    sym, shares = '', 0.0
    for tok in re.split(r'[\s,;]+', text.strip()):
        if not tok:
            continue
        try:
            shares = float(tok)
            continue
        except ValueError:
            pass
        if not sym and re.match(r'^[A-Za-z][A-Za-z0-9.\-^=]{0,9}$', tok):
            sym = tok.upper()
    return sym, shares


def parse_percent(text):
    """A number followed by % ('5%') is an alert level; None when there is none."""
    m = re.search(r'(\d+(?:\.\d+)?)\s*%', str(text or ''))
    return float(m.group(1)) if m else None


def search_symbol(name):
    """Look a stock symbol up from a company name. Returns (symbol, found name) or ('', reason)."""
    url = 'https://query2.finance.yahoo.com/v1/finance/search?quotesCount=8&newsCount=0&q=' + urllib.parse.quote(name)
    try:
        d = _json(url)
    except Exception as ex:
        return '', 'lookup failed: %s' % ex
    for q in d.get('quotes', []):
        if q.get('quoteType') in ('EQUITY', 'ETF') and q.get('symbol'):
            return q['symbol'], q.get('longname') or q.get('shortname') or q['symbol']
    return '', 'no stock found for "%s"' % name


def fetch_quote(sym):
    url = 'https://query1.finance.yahoo.com/v8/finance/chart/%s?interval=1m&range=1d&includePrePost=true' % urllib.parse.quote(sym)
    d = _json(url)
    res = d['chart']['result'][0]
    m = res['meta']
    now = time.time()
    tp = m.get('currentTradingPeriod') or {}

    def win(k):
        w = tp.get(k) or {}
        return w.get('start'), w.get('end')

    state = 0
    for code, key in ((1, 'pre'), (2, 'regular'), (3, 'post')):
        s, e = win(key)
        if s is not None and e is not None and s <= now < e:
            state = code
    ext = None
    kind = None
    if state == 1:
        kind = 'pre'
    elif state == 3:
        kind = 'post'
    elif state == 0:
        pe = win('post')[1]
        if pe is not None and now >= pe:
            kind = 'post'   # session over: keep showing the after-hours price until the next pre-market opens
    if kind:
        s, e = win(kind)
        closes = ((res.get('indicators') or {}).get('quote') or [{}])[0].get('close') or []
        for t, c in zip(res.get('timestamp') or [], closes):
            if c is not None and s <= t < e:
                ext = c
    prev = m.get('chartPreviousClose') or m.get('previousClose')
    return {
        'name': m.get('longName') or m.get('shortName') or sym,
        'price': m.get('regularMarketPrice'),
        'prev': prev,
        'hi52': m.get('fiftyTwoWeekHigh'),
        'lo52': m.get('fiftyTwoWeekLow'),
        'dayhi': m.get('regularMarketDayHigh'),
        'daylo': m.get('regularMarketDayLow'),
        'vol': m.get('regularMarketVolume'),
        'state': state,
        'ext': ext,
        'kind': kind,
    }


class StockNode(udi_interface.Node):
    id = 'stock'
    drivers = [
        {'driver': 'ST', 'value': 0, 'uom': 25, 'name': 'Stock Symbol'},
        {'driver': 'GV16', 'value': 0, 'uom': 25, 'name': 'Company'},
        {'driver': 'GV15', 'value': 0, 'uom': 56, 'name': 'Price ($)'},
        {'driver': 'GV14', 'value': 0, 'uom': 25, 'name': 'Market'},
        {'driver': 'GV1', 'value': 0, 'uom': 56, 'name': 'Pre-Market Price ($)'},
        {'driver': 'GV2', 'value': 0, 'uom': 56, 'name': 'After-Hours Price ($)'},
        {'driver': 'GV3', 'value': 0, 'uom': 56, 'name': 'Change Today ($)'},
        {'driver': 'GV4', 'value': 0, 'uom': 51, 'name': 'Change Today'},
        {'driver': 'GV5', 'value': 0, 'uom': 56, 'name': 'Previous Close ($)'},
        {'driver': 'GV6', 'value': 0, 'uom': 56, 'name': '52-Week High ($)'},
        {'driver': 'GV7', 'value': 0, 'uom': 56, 'name': '52-Week Low ($)'},
        {'driver': 'GV8', 'value': 0, 'uom': 56, 'name': 'Day High ($)'},
        {'driver': 'GV9', 'value': 0, 'uom': 56, 'name': 'Day Low ($)'},
        {'driver': 'GV10', 'value': 0, 'uom': 56, 'name': 'Volume'},
        {'driver': 'GV11', 'value': 0, 'uom': 56, 'name': 'Shares Owned'},
        {'driver': 'GV12', 'value': 0, 'uom': 56, 'name': 'Value of Shares ($)'},
        {'driver': 'GV13', 'value': 0, 'uom': 56, 'name': 'Shares Change Today ($)'},
        {'driver': 'GV17', 'value': 0, 'uom': 25, 'name': 'Alert'},
    ]

    def __init__(self, polyglot, primary, address, name, symbol, shares, idx):
        super().__init__(polyglot, primary, address, name)
        self.symbol = symbol
        self.shares = shares
        self.idx = idx
        self.due = 0.0
        self.busy = False
        self.last = None
        self.alert_pct = 0.0
        self.company = ''
        self.labelled = False
        self.open_every = OPEN_EVERY
        self.on_update = None   # set by the controller: totals
        self.on_alert = None    # set by the controller: sends the alert

    def check_alert(self, state, pct, price):
        if state == 1 or not self.alert_pct:
            self.setDriver('GV17', 0)
            return
        if state not in (2, 3) or pct is None:
            return
        way = 1 if pct >= self.alert_pct else 2 if pct <= -self.alert_pct else 0
        self.setDriver('GV17', way)
        if way and self.on_alert:
            self.on_alert(self, way, pct, price)

    def _set(self, drv, value, text=None):
        try:
            self.setDriver(drv, ('%.2f' % float(value)) if value is not None else '0.00', text=text)
        except Exception as ex:
            LOGGER.warning('Stocks: could not set %s on %s: %s', drv, self.name, ex)

    def apply(self, q):
        price, prev = q['price'], q['prev']
        self.last = q
        change = pct = None
        if price is not None and prev:
            change = price - prev
            pct = change / prev * 100.0
        sign = '' if pct is None else ' %+.2f%%' % pct
        if not self.labelled:
            # the screen keeps the old word until the number changes, so change it once
            self.setDriver('ST', 0, force=True)
            time.sleep(2)
            self.labelled = True
        self.setDriver('ST', self.idx, text=('%s $%.2f%s' % (self.symbol, price, sign)) if price is not None else self.symbol)
        self.setDriver('GV16', self.idx if self.company else 0, text=self.company or '-')
        self._set('GV15', price)
        self.setDriver('GV14', q['state'])
        # pre-market stays blank unless that session is on; after-hours stays until the next pre-market
        if q['kind'] == 'pre' and q['ext'] is not None:
            self._set('GV1', q['ext'], text='$%.2f' % q['ext'])
        else:
            self._set('GV1', 0, text=BLANK)
        if q['kind'] == 'post' and q['ext'] is not None:
            ptxt = '$%.2f' % q['ext']
            if price:
                ptxt += ' %+.2f%%' % ((q['ext'] - price) / price * 100.0)
            self._set('GV2', q['ext'], text=ptxt)
        else:
            self._set('GV2', 0, text=BLANK)
        self._set('GV3', change)
        self._set('GV4', pct)
        self._set('GV5', prev)
        self._set('GV6', q['hi52'])
        self._set('GV7', q['lo52'])
        self._set('GV8', q['dayhi'])
        self._set('GV9', q['daylo'])
        try:
            self.setDriver('GV10', int(q['vol'] or 0))
        except Exception as ex:
            LOGGER.warning('Stocks: could not set volume on %s: %s', self.name, ex)
        self.show_position()
        self.due = time.time() + (CLOSED_EVERY if q['state'] == 0 else self.open_every)
        self.check_alert(q['state'], pct, price)
        if self.on_update:
            self.on_update()

    def show_position(self):
        q = self.last
        self._set('GV11', self.shares)
        if not q or q['price'] is None:
            return
        value = self.shares * q['price']
        day = self.shares * (q['price'] - q['prev']) if q['prev'] else None
        self._set('GV12', value, text='%s shares = $%s' % (('{:,.2f}'.format(self.shares)).rstrip('0').rstrip('.'), '{:,.2f}'.format(value)))
        self._set('GV13', day)

    def refresh(self):
        if self.busy:
            return
        self.busy = True
        try:
            self.apply(fetch_quote(self.symbol))
        except Exception as ex:
            LOGGER.warning('Stocks: update of %s (%s) failed: %s', self.name, self.symbol, ex)
            self.due = time.time() + RETRY_EVERY
        finally:
            self.busy = False

    def cmd_update(self, command=None):
        threading.Thread(target=self.refresh, daemon=True).start()

    commands = {'UPDATE': cmd_update}
