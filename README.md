# Stocks for eisy

NEW in 1.2: Now supports UD Mobile and Alexa direct alerts (requires the [Alexa Devices plugin](https://github.com/macjeff/alexa-devices-eisy)).

**Track the value of each stock you own and the net value of your whole portfolio**, right on your eisy. Enter your number of shares to see what every company is worth to you, your total for all stocks, and today's gain or loss. Follow dozens of stocks, with company name, price, pre-market and after-hours price, change today, day and 52-week high and low and volume. No account or API key needed.

![A Stocks node with example numbers](stocks_node.png)

**Price:** 7-day free trial, then $5. In eisy-ui open Plugins, add a Store plugin, and pick **Stocks** (author macjeff).

**Please note:** prices come from free public data (Yahoo Finance) that may be delayed or unavailable. For information only, not investment advice. The plugin cannot buy or sell anything.

## Phone alerts (UD Mobile)

Supports direct UD Mobile alerts, with no program to write: a stock moving up or down past your Alert Percent and the price lookup failing. Off until you turn them on.

1. On your phone, install the UD Mobile app, sign in to this eisy and allow notifications.
2. In this plugin's Configuration, add a custom parameter named `phone_alerts` with the value `yes`, and Save.
3. Optional: to alert one UD Mobile group only, add `alert_group` with the group's name exactly as UD Mobile shows it.
4. Optional: add `alert_skip` with the alerts you do not want, separated by commas: price, connection.
5. Reload the eisy page, open the Stocks Controller node and press **Send Test Alert**.

## Alexa alerts

Supports Alexa alerts (requires the Alexa Devices plugin): your Echo or speaker group says the same alerts. Off until you turn them on.

1. Install **Alexa Devices**, version 2.2 or newer (2.1 works with Echo numbers only), from the eisy plugin store, and sign it in to Amazon. Page: https://github.com/macjeff/alexa-devices-eisy Forum: https://forum.universal-devices.com/topic/47873-alexa-devices-21-speaks-for-other-plugins/
2. In this plugin's Configuration, add `alexa_alerts` with the value `yes`, and Save.
3. Choose the Echo (optional): see **Pick which Echo speaks** below. Leave `alexa_device` empty and every Echo speaks.
4. Optional: `alexa_message` for your own wording, with {what} where the alert goes. Start it with `[announce]` for a chime.
5. Press **Send Test Alert**. The Echo says it within a few seconds.

- **alexa_device**: which Echo or speaker group speaks. Leave it empty and every Echo speaks. To use one, type its **name** (for example `Kitchen`) or its **number** (for example `5`). Capitals, spaces and apostrophes do not matter: `Jeffs office` finds Jeff's office. Names need Alexa Devices 2.2 or newer. See "Pick which Echo speaks" below for how to find the name and the number.

### Pick which Echo speaks

By default every Echo speaks. To use just one:

1. In eisy-ui, open the **Alexa Devices** plugin and click its **Announcements** node.
2. Press **Set Target**. The list shows every Echo and speaker group with its number, like **Kitchen (5)** or **Jeffs office (11)**. Do not choose one; just read it and close the list.
3. Open this plugin's **Configuration** page, add the setting **alexa_device**, and type the name (`Kitchen`) or the number (`5`). Press **Save**.
4. Press **Send Test Alert** on this plugin's controller node and listen. The Echo you picked should speak.

Good to know:
- A name or a number both work. Names are easier to read; numbers are shorter.
- If two Echos have similar names, type the whole name. A name that fits two Echos is refused, and the log says so.
- If the name matches no Echo, nothing is spoken and the log says "no Echo called ...". Check the spelling against the Set Target list.
- Speaker groups work too, so one group can reach many Echos.
- If you ever delete and reinstall Alexa Devices, names keep working, but numbers might change. Check the Set Target list again.
- To pick the Echo for one message only, start `alexa_message` with `[device Kitchen]` or `[device 5]`. Start it with `[announce]` for the announcement chime. You can use both: `[device Kitchen] [announce] Heads up. {what}`.

`alert_skip` applies to both. Alerts are checked once a minute, starting a few minutes after the plugin starts. They are extra notice only.

## Plugin notices

The messages this plugin shows on its own page about a problem (a failed sign-in, a lost connection and the like) can also alert you. Each is a separate setting, off until you add it: add a custom parameter named `Alert on plugin problem to UD Mobile` with the value `yes`, and/or one named `Alert on plugin problem to Alexa` with the value `yes`, then Save. Optional: `notice_group` sends the UD Mobile ones to another group than `alert_group`. Each problem is sent once, when it first appears.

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

### 1.2.1 - 2026-12-30
- New: the Echo for Alexa alerts can be chosen by its name or its number, and the Alexa instructions are rewritten step by step.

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
