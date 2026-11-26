# Runner Watchlist (GitHub Actions)

Scans ~7,300 US stocks on a schedule in GitHub's cloud, so no PC needs to be on.
Free Alpaca market data (15-minute delay). All times Pacific (PT).

- Weekdays 1:22 PM PT: night list. Under $5, 2+ "spike days" (high 30%+ over prior close) in the last 60 sessions,
  20-day avg $ volume >= $1M. HOT = volume 2x+ and $1M+ traded today (~37x normal odds of a +50% next day), MOVER = 10%+ move and $1M+ today (~22x). Premarket movers need $100k+ premarket $ volume.
  Flags after-hours spikes for Rule A.
- Weekdays 1:22 AM and 4:07 AM PT: premarket check of the last night list.
- Each run commits the CSV + TradingView import file to `watchlists/` and comments a summary on the
  "Runner Watchlist" issue (you get a GitHub notification).
- Run by hand: Actions tab > Runner Watchlist > Run workflow.

Secrets needed (Settings > Secrets and variables > Actions): `ALPACA_KEY`, `ALPACA_SECRET`.
This is a where-to-look list, not a buy signal.

## Rule A signal log (second workflow: `rule-a-logger.yml`, script `rule_a_logger.py`)
Same rules as the corrected backtest (official 1:00 PM PT close, N=15 min, still +10%, $250k after-hours
$ volume not counting the 1:00 PM auction candle, $0.50-$20, first signal of the evening only, no trade
if a split takes effect next morning; short at the candle close, 25% stop, cover 7:00 AM PT).
- Weekdays ~5:25 PM PT: logs every Rule A signal of the evening to `signals.csv` (status `open`), plus every
  first fade candle that did not qualify (status `no trade`, with the reason).
- Weekdays ~7:25 AM PT: fills in each open signal's result (`stopped` / `covered`), exit price and R after
  1% slippage per side (`pnl_usd` also subtracts $1.50).
- Fridays after the morning run: live stats vs the backtest (+0.33R per trade expected); warns after 20+
  trades if live results trail by more than 0.5R per trade.
- `phase` column: signals from Mon 2026-11-23 on are `live` (the forward test, 30 signals); the Nov 16-20
  backfill (FGL, FCHL, MACI) is `pre-log` and early-close days are `watch-only`; neither is ever counted
  in the Friday stats or the forward test.
- Weekends: TTP day accounts cannot hold over a weekend, so Friday signals (or any signal with a weekend
  before the next trading day) cover at the last minute bar before after-hours ends, 4:59 PM PT (1:59 PM PT
  on early-close days). The evening run closes these out right away.
- `shadow` phase: the looser variant (candle by 1:30 PM PT, still +5% above the close, other filters the
  same). When its first signal of the evening is not the live trade, it is logged and its result tracked,
  but it is never traded or counted. The Friday stats show shadow results on their own line.
- `atm_in_place` column (yes / no / unknown): an at-the-market offering supplement in the last year plus a shelf on
  file, from SEC EDGAR, using only filings accepted before the entry candle (`sec_tools.py`). Watch only: Prompt 9
  found Rule A did ~0.16R worse on these, on too few trades to make it a rule. The Friday stats split results by it.
- Sympathy fade paper log (`sympathy.py`, `sympathy.csv`), watch only, never traded or counted: when a top-100 company
  reports earnings between 1:00 and 2:29 PM PT, same-industry peers (SIC code; hand-written groups logged separately)
  that moved 3%+ by the 2:30 PM PT bar with no news of their own are faded at that bar, stop the same distance again,
  cover 7:00 AM PT (Fridays 4:59 PM PT), at most 3 an evening. Paper size `sympathy_paper_risk` ($300) in
  `rule_a_sizing.json`; `fits_5pct` shows whether TTP's 5%-of-prior-minute cap allows it. Backtest +0.38R (73 trades
  2024-26). The evening run logs it, the morning run closes it, the Friday stats summarize it.
- Late-surge fade shadow log (`late_surge.py`, `late_surge.csv`), watch only, never traded or counted: Prompt 11
  Part D's frozen rule (official close 15%+ above the 12:30 PM PT price, after-hours push 10%+ over the close, first
  1-min close 20%+ below the high since 12:30 PM PT, by 1:30 PM PT, still 10%+ above the 12:30 price, $250k+ AH $,
  $0.50-$20, not a Rule A signal; 25% stop; cover 7:00 AM PT or 4:59 PM PT before a weekend). Backtest +0.37R
  (65 trades 2024-26), review confirmed with caveats. 30 signals decide; fill in `shortable_at_ttp` by hand.
- SEC checks need the `SEC_USER_AGENT` secret (EDGAR's required contact string, same as Keys\sec_user_agent.txt).
  Without it they are skipped and marked unknown. `sec_map.json` caches ticker -> SEC company ID and industry code.
- Summaries are posted to issue #1 with an @mention. Holidays are skipped (Alpaca calendar).
- Early-close days (1:00 PM ET close, e.g. Nov 27 and Dec 24, 2026): same rules from the 1:00 PM ET close
  (window 10:00-10:15 AM PT), logged as `watch-only` and never counted. On a Friday (Nov 27) they cover by
  2:00 PM PT that day; otherwise 7:00 AM PT next trading day.
  Backtest 2016-2025: no qualifying signal on any of the 21 early-close days (wider 30/60-min windows lost).
- Share size uses `rule_a_sizing.json` (same formula as the TradingView/thinkorswim TTP sizing inputs).
  Update `max_loss_room_left` and the other values from your TTP dashboard when they change.
- By hand: Actions tab > Rule A Signal Log > Run workflow (mode evening/morning/weekly, optional date).
  Locally: `python rule_a_logger.py evening --date 2026-11-20`.
