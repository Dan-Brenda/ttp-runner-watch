# Rule A analysis journal

## 2026-11-23 7:25 AM PT Rule A morning results

Results filled in this morning: none.
- MACI (signal 2026-11-20, pre-log, short 9 @ 16.01, stop 20.0125): left open. The logger found no 1-minute bars between Fri 1:14 PM PT and Mon 7:15 AM PT and wrote "no bar at/after 7:00 AM PT yet (halted?)". Result unknown; needs a manual check (halt, symbol change, or data gap).
- Because today is now marked morning_done and the logger only fills signals whose next trading day is today, MACI will not be retried automatically.

Run problems:
- The 7:25 AM PT run failed: Alpaca 403 "subscription does not permit querying recent SIP data". The morning query ends at 7:15 AM PT, which is inside the free plan's 15-minute SIP delay at 7:25. A re-trigger at 7:34 AM PT ran cleanly. This will repeat every morning unless the query end is capped at now minus 16 minutes, the run is moved to 7:32 AM PT or later, or the code retries.

Live forward-test stats: 0 of 30 live signals (forward test starts with tonight's 2026-11-23 signals). Sample too small to judge.
Pre-log reference (not counted): FGL +1.56R, FCHL +3.72R covered; MACI open.
Plan reminder: realistic +0.10 to +0.20R per trade (backtest +0.33R). After 30 live signals: mean below 0 = stop; 0 to +0.1R = stay at $20 risk; above +0.1R = confirmed.
