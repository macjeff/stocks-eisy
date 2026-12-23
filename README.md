# Stocks for eisy

Stock prices and the value of your shares, right on your eisy. One node per stock (up to 20): price, pre-market and after hours price, change today, day and 52 week high and low, volume, and the value of your shares. No account or key needed.

![A Stocks node with example numbers](stocks_node.png)

**Price:** 7-day free trial, then $5. In eisy-ui open Plugins, add a Store plugin, and pick **Stocks** (author macjeff).

**Please note:** prices come from free public data (Yahoo Finance) that may be delayed or unavailable. For information only, not investment advice. The plugin cannot buy or sell anything.

## Settings (configuration page)

**Each row is one stock, and each stock gets its own node.** Up to 20 stocks.

- The **name** (left side) is what the node is called, for example `Apple Computer`.
- The **value** (right side) is the stock symbol and the number of shares you own, in either order: `AAPL, 10`. Use `0` shares (or leave the number out) if you do not own any.
- If you leave the symbol out and give only the shares (for example `10`), the plugin looks the symbol up from the name. That is a best guess, so check the match in the plugin's notices.

Examples:
- `Apple Computer` = `AAPL, 10`
- `Royal Caribbean` = `RCL, 5`

To add a stock, add a row and save. The node appears within a minute. To remove one, delete its row.

#### What each node shows
- **Stock Symbol**: the first field, for example AAPL.
- **Price**: the current price (the status text also shows the change today).
- **Market**: closed, pre-market, open or after hours (US market times).
- **Pre-Market Price**: only filled in during pre-market trading (about 4:00 to 9:30 a.m. Eastern); blank otherwise.
- **After-Hours Price**: filled in during after-hours trading (about 4:00 to 8:00 p.m. Eastern) and kept until the next pre-market opens.
- **Change Today** in dollars and percent, **Previous Close**, **52-Week High and Low**, **Day High and Low**, and **Volume**.
- **Shares Owned**, **Value of Shares** (shares times the price), and **Shares Change Today** in dollars.

Prices come from Yahoo Finance's free data, which can be delayed by a few minutes. They update about every minute while the market is open or in pre-market or after-hours trading, and about every 15 minutes when it is closed. This is for information only, not investment advice, and the plugin cannot buy or sell anything.

## Changelog

### 1.0.0 - 2026-12
- First release.
- One node per stock, up to 20.
- Price, pre-market and after hours price, change today, day and 52 week high and low, volume.
- Shares owned, value of those shares, and their change today.

FULLY COMPATIBLE WITH NEW EISY PLUGINS.
