# Stocks for eisy

**Track the value of each stock you own and the net value of your whole portfolio**, right on your eisy. Enter your number of shares to see what every company is worth to you, your total for all stocks, and today's gain or loss. Follow dozens of stocks, with company name, price, pre-market and after-hours price, change today, day and 52-week high and low and volume. No account or API key needed.

![A Stocks node with example numbers](stocks_node.png)

**Price:** 7-day free trial, then $5. In eisy-ui open Plugins, add a Store plugin, and pick **Stocks** (author macjeff).

**Please note:** prices come from free public data (Yahoo Finance) that may be delayed or unavailable. For information only, not investment advice. The plugin cannot buy or sell anything.

## Settings (configuration page)

**Each row is one stock, and each stock gets its own node.** Dozens of stocks.

- The **name** (left side) is what the node is called, for example `Apple Computer`.
- The **value** (right side) is the stock symbol and the number of shares you own, in either order: `AAPL, 10`. Use `0` shares (or leave the number out) if you do not own any.
- If you leave the symbol out and give only the shares (for example `10`), the plugin looks the symbol up from the name. That is a best guess, so check the match in the plugin's notices.

Examples:
- `Apple Computer` = `AAPL, 10`
- `Royal Caribbean` = `RCL, 5`

To add a stock, add a row and save. The node appears within a minute. To remove one, delete its row.

### Alerts (optional)
Add any of these rows. They are settings, not stocks.

- `Alert Percent` = `5` : alert when a stock is up or down that much today. Leave it out for no alerts.
- For a different level on one stock, put it in that stock's value: `AAPL, 10, 3%`.
- `Pushover User Key` and `Pushover Token` : the plugin then sends the alert itself, once per stock, per direction, per day.
- **UD Mobile:** make a program on the stock's **Alert** item (None, Up Alert, Down Alert).

#### What each node shows
- **Company** and **Alert**.
- **Stock Symbol**: the first field, for example AAPL.
- **Price**: the current price (the status text also shows the change today).
- **Market**: closed, pre-market, open or after hours (US market times).
- **Pre-Market Price**: only filled in during pre-market trading (about 4:00 to 9:30 a.m. Eastern); blank otherwise.
- **After-Hours Price**: filled in during after-hours trading (about 4:00 to 8:00 p.m. Eastern) and kept until the next pre-market opens.
- **Change Today** in dollars and percent, **Previous Close**, **52-Week High and Low**, **Day High and Low**, and **Volume**.
- **Shares Owned**, **Value of Shares** (shares times the price), and **Shares Change Today** in dollars.

Prices come from Yahoo Finance's free data, which can be delayed by a few minutes. They update about every minute while the market is open or in pre-market or after-hours trading, and about every 15 minutes when it is closed. This is for information only, not investment advice, and the plugin cannot buy or sell anything.

The **Stocks Controller** node shows your portfolio's **Total Value** and **Total Change Today**.

## Disclaimer

Stocks is for information only and is not a trading tool. Prices can be late or wrong, and an alert can be delayed or never arrive. The author is not responsible for any loss or missed alert. Use it at your own risk.

## Changelog

### 1.1.1 - 2026-12-24
- Fixed: stocks could show as "Stock 1", "Stock 2" and the company name could be blank.
- Room for more stocks, and a message if you list too many.
- A removed stock's place is used again.

### 1.1.0 - 2026-12-24
- Tracks each stock's value and your portfolio's net value (total value and total change today).
- Follow dozens of stocks.
- Company name on each stock.
- Optional percentage alerts: Pushover built in, UD Mobile with a program.

### 1.0.0 - 2026-12
- First release.
- One node per stock.
- Price, pre-market and after hours price, change today, day and 52 week high and low, volume.
- Shares owned, value of those shares, and their change today.

FULLY COMPATIBLE WITH NEW EISY PLUGINS.
