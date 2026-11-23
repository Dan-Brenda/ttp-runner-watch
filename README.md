# Runner Watchlist (GitHub Actions)

Scans ~7,300 US stocks on a schedule in GitHub's cloud, so no PC needs to be on.
Free Alpaca market data (15-minute delay). All times Pacific (PT).

- Weekdays 1:22 PM PT: night list. Under $5, 2+ "spike days" (high 30%+ over prior close) in the last 60 sessions,
  20-day avg $ volume >= $200k. HOT = volume 2x+ (~34x normal odds of a +50% next day), MOVER = 10%+ move (~25x).
  Flags after-hours spikes for Rule A.
- Weekdays 1:22 AM and 4:07 AM PT: premarket check of the last night list.
- Each run commits the CSV + TradingView import file to `watchlists/` and comments a summary on the
  "Runner Watchlist" issue (you get a GitHub notification).
- Run by hand: Actions tab > Runner Watchlist > Run workflow.

Secrets needed (Settings > Secrets and variables > Actions): `ALPACA_KEY`, `ALPACA_SECRET`.
This is a where-to-look list, not a buy signal.
