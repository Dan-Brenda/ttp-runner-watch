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

## 2026-11-23 7:50 AM PT MACI resolved (by hand)
MACI stopped trading after Friday because its SPAC merger closed on Nov 20; the shares became EVRL on Monday Nov 23. EVRL opened the 7:00 AM PT minute at 8.08 (high since the switch 12.11, well under the 20.01 stop). Treating EVRL's 7:00 AM PT open as the cover: +1.94R (+$67.70 at $40 risk). Pre-log, not counted. Lesson: a SPAC whose merger closes that day changes ticker overnight; the evening check now looks for this. Logger fixes: data requests stay outside the free plan's last 15 minutes (the 7:25 AM run had failed with HTTP 403), overdue open signals are retried each morning, and a signal with no trades after the cover time is flagged for a manual check.

## 2026-11-23 1:22 PM PT night list
Run: triggered 1:23 PM PT, bot commit 1:25 PM PT. 94 names, 7 HOT, 13 MOVER (data 2026-11-23). AH figures were taken about 25 minutes into after-hours, so they are early.

Scorecard (Fri 2026-11-20 list, scored on today's session, ran +50% at some point):
- HOT 0/7 (all-time 0/7). MOVER 1/53 (all-time 1/53, CRWG). WATCH 3/84 (all-time 3/84: BRAI, ADVB, XCH).
- Backtest expects about 1 in 21 HOT and 1 in 30 MOVER. Only 7 scored HOT names so far; far below 50, so the sample is too small to judge.
- Closest HOT miss: MEDS opened +38.8%, high +46.3%, closed +23.9%. Three of the four hits came from the WATCH tier.

HOT names:
- WETO $0.54: +240% today, rel vol 60.2x, $159.6M traded vs $2.8M average, 6 spike days, AH -4.2%. Only DAY-2 RUNNER tonight. Shows -100% from 1y high (rounded; likely reverse-split history). New to the list tonight.
- MEDS $1.66: second straight night as HOT (+84.1% Fri, +23.9% today), rel vol 9.0x, 7 spike days, $99.0M traded, AH -6.0%.
- SMX $2.07: HOT on volume while down 23.3% today, rel vol 2.6x, 5 spike days, AH flat.
- BRAI $1.85: Friday WATCH name that hit +71.6% today and closed +25.0%; now HOT, rel vol 2.1x, 4 spike days. AH -9.7%, the weakest AH move among the HOT names.
- MSS $1.20: +9.1%, rel vol 2.1x, biggest 20-day spike +151%, AH +4.2% (only HOT name up meaningfully AH). New tonight.
- PSIG $3.80: +1.1%, rel vol 2.1x, the only HOT name not down 80%+ from its 1y high (-68%).
- SPWR $2.88: +11.2%, rel vol 2.0x, today's dollar volume $1.12M, barely over the $1M floor.

AH SPIKE (check Rule A): none tagged tonight. For reference, the Rule A entry window closed at 1:15 PM PT, so the 5:25 PM PT logger run decides whether anything qualified.

Repeats and day-2: 87 of 94 names were also on the 2026-11-22 night list (Fri data); only one previous night file exists. New tonight: WETO, MSS, PARA, SRTM, AUUD, CYAB, SMTK. Fri MOVER CRWG (high +63.1%, close +44.3%) is a MOVER again with $127.7M traded. Fri HOT names LVWR, SEGG and RAYA dropped to lower tiers. DAY-2 RUNNER: WETO only.

Other facts: only 3 of 94 names show easy-to-borrow at Alpaca (CYPH, MNTK, NAUT); the rest show not shortable there, so TTP locate availability is the deciding check for any short idea.

## 2026-11-23 5:25 PM PT Rule A evening log
Run: triggered 5:26 PM PT, bot commit 5:26 PM PT. First live evening of the forward test.

Signal: none. No Rule A signal tonight, so no entry, stop, size or 7:00 AM PT cover. The earnings / SPAC merger / ticker change / reverse split / halt check was not needed.

No-trade candidates: 9 (all phase "live", none counted as signals).
- Late (first 20%-below-high candle after 1:15 PM PT): 7 of 9 (ZNB, APUS, ZBAO, ALTG, FNGR, FFR, SURG).
- Price under $0.50: 4 (ZNB, ZBAO, FNGR, SURG; all also late).
- Faded too far (under +10% above the 1:00 PM PT close): 3 (PAAI -3.4%, AHMA +3.0%, ALTG +1.5%).
- All 9 cleared the $250k after-hours dollar volume floor.

Near misses (failed one filter by a small margin):
- APUS: failed only the time filter. Entry candle 1:20 PM PT, 5 minutes past the 1:15 PM PT cutoff; $1.78, +18.7% above the close, $803k AH dollar volume.
- Not near: AHMA and PAAI failed only the fade filter but by 7 and 13 points. FFR failed only the time filter but at 3:47 PM PT (167 min late).

Live signal count: 0 of 30.

## 2026-11-24 1:23 AM PT premarket
Run: triggered 1:23 AM PT, bot commit about 1:24 AM PT. Data is delayed 15 minutes, so this covers only about the first 9 minutes of premarket (4:00 AM ET start). First morning check today; no earlier run to compare. List checked: 2026-11-23_1325_night.csv (94 names). 65 names had premarket prints.

Real movers ($100k+ premarket $ volume, up 10%+ or high +20%+):
- LGHL: PM +102.4%, PM high +153.0%, PM $2.28M. Watch tier last night (no HOT/MOVER tag; -8.1% yesterday on 0.1x rel vol, AH -3.4%), 4 spike days, serial runner, down 80%+ from 1y high. Not a DAY-2 RUNNER. Already about 20% below its premarket high ($1.65 high vs about $1.32 now, from a $0.652 close). Biggest premarket $ volume on the list by far, and it came from the lowest tier.
- WETO: PM +16.7%, PM high +24.6%, PM $1.37M. HOT and the only DAY-2 RUNNER last night (+240% yesterday, rel vol 60x, $159.6M traded). About 6% below its premarket high.
- BRAI: PM +11.9%, PM high +16.2%, PM $828k. HOT last night (+25.0% close after a +71.6% intraday high; AH -9.7%). 4 spike days. About 4% below its premarket high; it has recovered the AH drop.
- SAIQ: PM +14.1%, PM high +18.5%, PM $291k. Watch tier (serial runner, 5 spike days, +12.5% yesterday on 0.2x rel vol). About 4% below its premarket high. Volume between thin and meaningful.

Thin (under $100k, unreliable): MSS +15.0% (high +24.2%) on $95k, HOT last night and the only HOT name up AH (+4.2%); right at the threshold. VCIG +14.6% on $2k, FCUV +10.2% on $1k, RAIN +10.9% on under $1k.

Down premarket with real volume: MSTX -8.1% on $748k (MOVER), CRWG -7.0% on $495k (MOVER; Fri MOVER that ran +63% intraday Mon), MEDS -4.8% on $232k (HOT two nights running), GMM -5.5% on $106k. These are giving back part of yesterday's moves.

HOT tier summary: WETO and BRAI up on real volume; MSS up on thin volume; MEDS down; SMX +3.9% on $51k; PSIG +0.3% on $8k; SPWR no prints.

Fades from premarket high: LGHL is the clear one (high +153% vs +102% now, about 20% off the high within the first minutes). Others are 4 to 7% off their highs so far. Too early to call any fade; the 4:00 AM PT check, if run, will show whether the LGHL spike held.

Borrow: none of the four real movers is shortable or easy-to-borrow at Alpaca; TTP locate availability decides any short idea. Earnings and corporate-action checks (reverse split, offering) still apply before any trade.

## 2026-11-24 4:10 AM PT premarket
Run: triggered 4:10 AM PT, bot commit 4:10 AM PT. Data is delayed 15 minutes, so this covers premarket through about 3:55 AM PT. List checked: 2026-11-23_1325_night.csv (94 names). 81 names had premarket prints (65 at 1:23 AM); 15 have $100k+ premarket $ volume, 9 have $500k+.

Real movers ($500k+ premarket $ volume, up or with a high of +15% or more):
- LGHL: PM +52.3%, PM high +153.0% (set before 1:23 AM, not exceeded since), PM $16.02M. Watch tier last night (no HOT/MOVER tag), 4 spike days, serial runner, not a DAY-2 RUNNER. Now about $0.99 vs a $1.65 high from a $0.652 close, about 40% below the premarket high (was about 20% below at 1:23 AM). Volume grew from $2.28M to $16.0M while price faded. Largest premarket $ volume on the list by a wide margin.
- WETO: PM +9.5%, PM high +24.6% (unchanged since 1:23 AM), PM $3.25M. HOT and the only DAY-2 RUNNER (+240% yesterday, 6 spike days). About 12% below the premarket high (6% at 1:23 AM). Fading slowly.
- MSS: PM +18.3%, PM high +30.0% (new high since 1:23 AM, was +24.2%), PM $2.22M. HOT, 2 spike days, not DAY-2. New real mover: volume went from a thin $95k to $2.2M. About 9% below the new high.
- SAIQ: PM +3.9%, PM high +23.9% (new high since 1:23 AM, was +18.5%), PM $1.09M. Watch tier, serial runner, 5 spike days. Pushed to a new high, then gave it back: about 16% below the high and down from +14.1% at 1:23 AM.
- BRAI: PM +3.1%, PM high +16.2% (unchanged), PM $1.70M. HOT, 4 spike days. Faded from +11.9% at 1:23 AM; about 11% below the high.
- MEDS: PM +1.8%, PM high +5.4%, PM $1.07M. HOT, 7 spike days. Turned from -4.8% at 1:23 AM to slightly green; no real move yet.
- SMX: PM 0.0%, PM high +15.5% (new since 1:23 AM, was +4.3%), PM $781k. HOT, 5 spike days. Full round trip of a new spike: back to the close, about 13% below the high.

Down premarket with real volume: MSTX -5.8% on $3.21M and CRWG -8.7% on $1.89M (both MOVER last night), giving back part of yesterday's moves. GMM -6.9% on $228k.

Thin (under $100k): RZAI +10.1% (high +13.6%) on $22k, watch tier.

What changed since 1:23 AM PT:
- New real mover: MSS (thin to $2.2M, new high).
- New spikes that already faded: SAIQ (new high +23.9%, now +3.9%) and SMX (new high +15.5%, now flat).
- Faded without a new high: LGHL (+102% to +52%), WETO (+16.7% to +9.5%), BRAI (+11.9% to +3.1%).
- Kept running: none at the latest print. MSS made a new high but is now 9% off it.

Fade pattern: every name that spiked premarket is now 9% to 40% below its premarket high. No name is printing at or near its high. This matches the common pattern for these stocks of spikes fading.

Borrow: none of these movers is shortable or easy-to-borrow at Alpaca; TTP locate availability decides any short idea. Earnings and corporate-action checks (reverse split, offering) still apply before any trade.

## 2026-11-24 7:25 AM PT Rule A morning results
Run: triggered 7:25 AM PT, bot commit 7:26 AM PT. The bot only updated rule_a_state.json (2026-11-24 added to morning_done); signals.csv did not change.

Results filled in this morning: none. No live Rule A trades were open. All 8 live signals from Mon Nov 23 evening were "no trade" (faded too far, late, or price under $0.50).

Shadow (watch only, not counted): APUS (Nov 23, entry 1.7801 at 1:20 PM PT, stop 2.2251, 89 sh) is still "open". Its 7:00 AM PT exit was not filled because the run started too early: morning() accepts runs from 7:17 AM PT, but close_row() waits until 7:31 AM PT (exit + 15 min window + 16 min data delay), so it returned "not due" and the date was still marked done. The catch-up logic should fill it on the Wed Nov 25 morning run. The same gap would delay a live trade's fill by one day (the 7:00 AM exit price itself would still be correct). Fix to consider: move the morning trigger and cron to 7:35 AM PT or later, or align the two time checks.

Live-only running stats: 0 of 30 forward-test trades so far (no live trades taken yet; live phase started Nov 23). Win rate, mean R, worst trade and total R: n/a. Sample is far too small to judge; nothing alarming. Plan set in advance: realistic +0.10 to +0.20R per trade (backtest +0.33R); after 30 live signals, mean R below 0 = stop Rule A, 0 to +0.1R = stay at $20 risk, above +0.1R = confirmed.

For reference only (not counted): pre-log trades Nov 16 to 20 were 3 covered, 0 stopped (FGL +1.56R, FCHL +3.72R, MACI +1.94R by hand), $273.50 at $40 risk.

## 2026-11-24 1:22 PM PT night list
Run: triggered 1:23 PM PT, bot commit 1:24 PM PT. List: 2026-11-24_1324_night.csv, 104 names (7 HOT, 23 MOVER, 74 WATCH), data 2026-11-24. Previous lists compared: 2026-11-23_1325_night.csv (Mon data, 94 names) and 2026-11-22_1611_night.csv (Fri Nov 20 data, 145 names).

Scorecard, Nov 23 list scored on Nov 24 (ran +50% at some point): HOT 0/7, MOVER 0/13, WATCH 2/74. All-time: HOT 0/14, MOVER 1/66 (about 1 in 66), WATCH 5/158. Backtest expects about 1 in 21 HOT and 1 in 30 MOVER. Only 14 HOT names scored so far (two lists), well under 50, so the sample is still too small to judge the tiers.
- Both of today's +50% runners came from the WATCH tier, with rel vol 0.4x and 0.1x the night before: LVWR high +113% / close +91%, LGHL high +67% / close +42%. SVRE (WATCH) high +46% / close +23% just missed.
- Nov 23 HOT names: best high was MSS +22.5% and MEDS +20.5%, both closed red (-8.3%, -10.8%). WETO high +14.2%, close +13.3%. BRAI, SMX, PSIG did nothing.
- Nov 23 MOVER names: STAK high +27.8%, close +24.3% was the only real follow-through. Most others closed -5% to -23% (CRWG -23.2%, GP -20.6%, MSTX -16.1%).

HOT names tonight:
- FGL $0.630, +43.1% today, rel vol 69.5x (by far the highest), $64.0M traded vs $1.6M average, 6 spike days, down about 100% from 1y high, AH +3.7%. New to the list; not on the Nov 20 or Nov 23 lists. Under the $1 mark. (FGL was also one of the Nov 16 to 20 pre-log Rule A shorts.)
- LGHL $0.924, +41.7%, rel vol 12.5x, $25.1M, 4 spike days, AH +4.7% (second-highest AH move on the list). Nov 23 +50% runner (WATCH tier then). Premarket it hit +153% and faded about 40% from that high by 4 AM, yet still closed +41.7%. On all three lists (MOVER Nov 20, WATCH Nov 23, HOT now).
- LVWR $1.870, +90.8%, rel vol 5.7x, $66.3M (largest $ volume on the list), 4 spike days, AH -3.2% (giving back a little). Nov 23 +50% runner. Was HOT on Nov 20 (+51.6% that day), WATCH Nov 23, HOT now. Distance from 1y high shrank from 80%+ to 64% after the double.
- MGN $4.130, +3.0%, rel vol 6.9x, $10.1M, 6 spike days, down 97% from 1y high, AH flat. Heavy volume with almost no price move. HOT on Nov 20 too (rel vol 6.0x then), absent Nov 23.
- IVVD $0.536, +10.4%, rel vol 2.4x, 2 spike days, down 82%, AH -1.9%. New.
- PSIG $3.810, +0.3%, rel vol 2.4x, 2 spike days, AH +0.3%. HOT for the second night; did nothing today (high +4.2%). Flat price on high volume both days.
- FFR $0.515, -0.9%, rel vol 2.0x, 5 spike days, down 84%, AH +1.1%. New; just above the $0.50 floor.
Four of seven HOT names (FGL, LGHL, IVVD, FFR) trade under $1, and FFR and IVVD are close to the $0.50 price floor Rule A uses.

AH SPIKE tags: none tonight. The largest after-hours moves at 1:24 PM PT were RBNE +9.7% (MOVER, +18.1% today, thin: $3.8M vs $7.9M average), LGHL +4.7% and PDSB +3.9%. The Rule A entry window closed at 1:15 PM PT, so the 5:25 PM PT logger run decides whether any name qualified.

DAY-2 RUNNER tags: none tonight.

Repeats:
- 86 of 104 names were also on the Nov 23 list; 81 were on all three lists (the WATCH tier is mostly the same serial-runner pool night to night).
- HOT or MOVER tonight and on both earlier lists: LGHL, LVWR, PSIG, MEDS, MSTX, CRWG, BUUU, STAK, NCPL, BRAI, PDSB, GMM, SVRE, OKLL.
- MOVER all three nights: MSTX, CRWG, BUUU, NCPL (all red today: -16.1%, -23.2%, -10.2%, -10.7%).
- MEDS: HOT Nov 20 and Nov 23, MOVER tonight at -10.8% (8 spike days).
- STAK: price stepped up each list, $1.90, $2.30, $2.86 (+24.3% today), MOVER tonight, AH -3.5%.
- New to HOT/MOVER tonight (not on the Nov 23 list): FGL, MGN, IVVD, FFR, NBIL, CRVO, NBIG, RBNE, SMCX, DWTX, IREG, RGTX, SMCL, PAAI.

Other notes:
- Leveraged single-stock ETF-style tickers (MSTX, CRWG, SMCX, SMCL, NBIL, NBIG, OKLL, RGTX) make up 8 of the 23 MOVERs, all down 10% to 25% today. They move with their underlying rather than on their own news.
- Borrow: no name on tonight's list is shortable or easy-to-borrow at Alpaca; TTP locate availability decides any short idea.
- AH % is blank for 7 WATCH names (AUUD, CHOW, FRGT, IPST, RAIN, SGRX, TNMG): no after-hours prints yet.

Where to look, not a buy signal. Rule A rules and earnings check still apply.

## 2026-11-24 5:25 PM PT Rule A evening log

Run: triggered 5:25 PM PT; GitHub Actions run 13 finished at 5:26 PM PT and posted its summary to issue #1. It did NOT save to the repo: signals.csv and rule_a_state.json are unchanged and 2026-11-24 is missing from evening_done.
- Cause: the workflow's save step runs `git add signals.csv rule_a_state.json rule_a_sizing.json sympathy.csv sec_map.json 2>/dev/null || true`. sympathy.csv does not exist yet (the sympathy log is skipped without the SEC_USER_AGENT secret), and one missing pathspec makes git add stage nothing; `|| true` hides the error. Introduced in ccea5d2 (Nov 24 12:33 PT). The 7:25 AM PT morning run on Nov 25 will hit the same problem.
- Proposed fix (not pushed; this run was not permitted to change the workflow): stage each file only if it exists, e.g. `for f in signals.csv rule_a_state.json rule_a_sizing.json sympathy.csv sec_map.json; do if [ -e "$f" ]; then git add "$f"; fi; done`. Then rerun the evening with workflow_dispatch (mode evening, date 2026-11-24) so tonight's rows reach signals.csv.
- Not re-triggered: a second run would hit the same bug and post a duplicate comment.

Results (from the run log; 8 after-hours spikers checked, data delayed 15 min):
- No Rule A signal tonight. No live trade; nothing to cover at 7:00 AM PT Nov 25.
- Shadow (watch only, looser 1:30 PM PT / +5% rule): SRTM, 283 sh short @ 0.5645 at 13:27 PT, stop 0.7056, cover 7:00 AM PT 2026-11-25. Failed the live rule on time only (27 min after the close vs 15 max). ATM in place: unknown (no SEC user agent).
  - SRTM (Stratum Holdings) check: 1-for-9 reverse split already took effect Nov 23, so none pending before the cover. Nov 24 news: collaboration with Ocean Power Technologies on offshore renewable-powered AI data centers (likely the spike catalyst). No earnings, merger close, ticker change or halt found before 7:00 AM PT Nov 25.

No-trade candidates (6 first fade candles):
- CRMT 13:11 PT @ 0.3756: price under $0.50 (only failure; 25% below the floor, not a near miss)
- FCHL 13:16 PT @ 0.012: late (16 min); price under $0.50
- LHSW 14:38 PT @ 1.65: late (98 min); AH $ volume $110k < $250k
- GDRX 15:22 PT @ 3.10: late (142 min); faded too far (+3.3%, need +10%)
- SVRE 15:38 PT @ 1.55: late (158 min)
- DKI 16:04 PT @ 1.11: late (184 min)
- Most common reason: late (5 of 6), then price under $0.50 (2). Near misses: none by a small margin; FCHL was 1 min late but priced at $0.012.

Live signal count toward 30: 0 (8 live no-trade rows Nov 23; tonight's 6 not yet saved).

## 2026-11-25 1:23 AM PT premarket

Run: triggered 1:23 AM PT; runner-watch-bot committed the morning list (2026-11-25_0123_morning.csv) within about 20 seconds. First morning check today; checked against last night's list (2026-11-24_1324_night.csv, 104 names). Data delayed 15 minutes, so this reflects roughly the first 8 minutes of premarket (4:00 AM ET open).

Movers:
- No meaningful premarket movers. Only 1 of 104 names had any premarket prints.
- YMAT: PM -0.9%, PM high -0.9%, PM $ volume $2k (thin, unreliable). Night tier: watch (no HOT or MOVER tag); 9 spike days in 60, biggest 20d spike +49%, down 93% from 1y high, serial runner.
- No DAY-2 RUNNER tags on last night's list.
- No fades to report; no name has a premarket high above its current level.

Last night's HOT names with no premarket prints yet: FGL (+43.1%, rel vol 69.5), LGHL (+41.7%), LVWR (+90.8%), MGN, IVVD, PSIG, FFR. These are the ones to recheck on a later morning run.

Calendar: today (Wed Nov 25) is a full session. Thu Nov 26 US markets closed (Thanksgiving); Fri Nov 27 early close at 10:00 AM PT. Any hold past today's close runs into the holiday and a half day.

Where to look, not a buy signal.

## 2026-11-25 4:09 AM PT premarket

Run: triggered 4:09 AM PT; runner-watch-bot committed the morning list (2026-11-25_0409_morning.csv) within about 20 seconds. Checked against last night's list (2026-11-24_1324_night.csv, 104 names). Data delayed 15 minutes, so this reflects premarket up to about 6:54 AM ET.

Movers:
- No meaningful premarket movers. Only 3 of 104 names had any premarket prints, and none reached $100k in premarket $ volume.
- YMAT: PM -2.6%, PM high -0.9%, PM $ volume $4k (thin). Night tier: watch; 9 spike days in 60, biggest 20d spike +49%, down 93% from 1y high, serial runner.
- VSA: PM -3.1%, PM high -3.1%, PM $ volume $2k (thin). Night tier: watch; 2 spike days in 60, biggest 20d spike +53%, down 98% from 1y high.
- YMT: PM -1.7%, PM high -1.7%, PM $ volume under $1k (thin). Night tier: watch; 5 spike days in 60, biggest 20d spike +456%, down 100% from 1y high, serial runner.
- No DAY-2 RUNNER tags on last night's list.

Changes since the 1:23 AM PT check:
- New names with prints: VSA and YMT (both small and red).
- YMAT slipped from -0.9% to -2.6%; its PM high is still -0.9%, so it has drifted lower all premarket with no green print.
- No name kept running; none is green premarket.

Fades: nothing has spiked, so there is nothing to fade from. All three printing names sit at or below their premarket high and below yesterday's close.

Still no premarket prints on any HOT name from last night: FGL (+43.1%, rel vol 69.5), LGHL (+41.7%), LVWR (+90.8%), MGN, IVVD, PSIG, FFR. The MOVER tier is also silent. The lack of prints on names that traded $10M to $66M yesterday suggests the delayed feed is covering little premarket activity rather than proving these names are untouched; worth confirming on a chart before the open.

Calendar: today (Wed Nov 25) is a full session. Thu Nov 26 US markets closed (Thanksgiving); Fri Nov 27 early close at 10:00 AM PT.

Where to look, not a buy signal.

## 2026-11-25 7:25 AM PT Rule A morning results

Run: triggered 7:26 AM PT; GitHub Actions run 16 finished at 7:26 AM PT and posted its summary to issue #1. It again did NOT save to the repo (no rule-a-logger-bot commit; signals.csv and rule_a_state.json unchanged, 2026-11-25 missing from morning_done). Same cause as the Nov 24 evening run: sympathy.csv still does not exist, so the workflow's single `git add ... || true` stages nothing. The workflow fix proposed on Nov 24 has not been applied.

Results (from the run log, not yet in signals.csv):
- Live trades to close: none. No live Rule A trade was open.
- Shadow (watch only, not counted): APUS (Nov 23, short 89 @ 1.7801, stop 2.2251) stopped at 15:46 PT @ 2.2251: -1.10R, -$44.67 at $40 risk (about -$22 at $20), after 1% slippage per side.
- Shadow SRTM (Nov 24, short 283 @ 0.5645, stop 0.7056, cover 7:00 AM PT today) was never saved to signals.csv, so this run could not fill it. Its result is unknown until the evening rows are re-logged.

Live-only running stats: 0 of 30 forward-test trades (8 live rows on Nov 23, all "no trade"; Nov 24 rows unsaved). Win rate, mean R, worst trade, total R: n/a. Sample is far too small to judge; no live stop-outs, nothing alarming in trading terms. Plan set in advance: realistic +0.10 to +0.20R per trade (backtest +0.33R); after 30 live signals, mean R below 0 = stop Rule A, 0 to +0.1R = stay at $20 risk, above +0.1R = confirmed.

Shadow record so far (watch only): 1 closed, 1 stopped (APUS -1.10R).

To watch: until the save step is fixed, every logger run (evening and morning) posts to issue #1 but loses its rows and state, so live signals tonight would not be tracked for the Friday cover. Thu Nov 26 is Thanksgiving (market closed); Fri Nov 27 is an early close, so Friday evening signals are watch-only.

## 2026-11-25 1:22 PM PT night list

Run: triggered 1:23 PM PT; runner-watch-bot committed the list at 1:25 PM PT (about 2.5 minutes). File: watchlists/2026-11-25_1325_night.csv.

Counts: 102 names; 8 HOT, 12 MOVER, 82 WATCH.

Scorecard (Nov 24 night list, scored on today's session, +50% intraday high counts as a hit):
- HOT 0/6 today; all-time 0/20 (backtest about 1 in 21, so about 1 expected so far).
- MOVER 1/23 today (STAK, high +131%, closed -4%); all-time 2/89 (backtest about 1 in 30, about 3 expected).
- WATCH 2/74 today (FCUV high +90%, close +53%; DKI high +50%, close +41%); all-time 7/232 (3.0%).
- Only 20 scored HOT names, so the sample is still far too small to say whether the tier beats or lags the backtest. Today's two biggest movers came from the lower tiers.
- Yesterday's HOT names were quiet: FGL (rel vol 69.5x) high +11%, LVWR high +24%, MGN +5%, IVVD +11%, PSIG +4%, FFR +5%.

HOT names tonight:
- APUS $2.76, +19.5%, rel vol 11.8x, 6 spike days in 60, $46.7M traded, down 95% from 1y high, AH -3.1%. New to the night list. Same ticker as the Nov 23 shadow Rule A short that stopped out yesterday at -1.10R.
- RAYA $0.655, +54.2%, rel vol 10.6x, 3 spike days, $63.0M traded, down 99% from 1y high, AH -2.6%. Was WATCH on Nov 23; on the Nov 20 HOT list it went -11% next day.
- NXAT $0.645, +52.1%, rel vol 6.3x, 3 spike days, biggest 20d spike +267%, $75.7M traded (largest on the list), AH +10.1%. The only HOT name extending after hours. New to the list.
- DKI $1.28, +40.9%, rel vol 5.7x, $24.2M traded, AH -6.2%. Was WATCH the last two nights; today it was one of the scorecard hits (high +50%). This is its second big day in a row, though the scanner did not tag it DAY-2 RUNNER.
- MGN $4.29, +3.9%, rel vol 5.4x, 6 spike days, AH flat. Third time on a HOT list (Nov 20, Nov 24, tonight); next-day highs so far +9% and +5%. Volume without price.
- RUBI $0.536, -14.8%, rel vol 3.2x, only $1.6M traded. HOT on volume while falling.
- IONL $3.55, +10.2%, rel vol 2.2x, AH flat.
- MSTX $4.26, +6.0%, rel vol 2.1x, $74.3M traded, AH flat. On all three recent night lists (MOVER, MOVER, now HOT); next-day highs +33% (Nov 23) and +8% (today).
- All HOT names are 94% to 100% off their 1-year highs. Alpaca flags every HOT name as not shortable (only NAUT on the whole MOVER/HOT set shows shortable); TTP locates may differ.

AH SPIKE (check Rule A): POM $1.61, today -2.4%, AH +24.7%, rel vol 0.2x, $0.9M traded today, 4 spike days, biggest 20d spike +112%, flagged not shortable/not ETB by Alpaca. The Rule A entry window closed at 1:15 PM PT, so the 5:25 PM PT logger run decides whether POM (or anything else) qualified.

Repeats and DAY-2:
- 78 of 102 names were on both of the previous two night lists; 95 were on Nov 24's list. The list is mostly the same pool of beaten-down serial runners.
- Repeats on HOT/MOVER tonight: DKI, RUBI, MSTX (HOT); SVRE, MEDS, SLSN, JLHL, NAUT, BRAI, NCPL, XLAB, WETO (MOVER). SVRE ran +30% today (high +41%) after being a MOVER last night. MEDS, BRAI and WETO have now been HOT then MOVER on consecutive nights.
- No DAY-2 RUNNER tags. Of today's three hits, DKI is back (HOT), STAK is on as WATCH (-4.2%), FCUV is not on tonight's list.
- MOVER tier oddities: CODX -33% and RBNE -28.6% made the MOVER tier on downside moves; SLSN +32.9% sits only 3% off its 1y high (unusual for this list); JLHL is up 13.3% after hours.

Calendar: Thu Nov 26 US markets closed (Thanksgiving). Tonight's list is scored on Fri Nov 27, an early close at 10:00 AM PT, so expect thin volume.

Where to look, not a buy signal.

## 2026-11-25 5:25 PM PT Rule A evening log

Run: triggered 5:25 PM PT; rule-a-logger-bot committed at 5:26 PM PT (8a64a5c). Saved correctly this time: 8 rows added to signals.csv and 2026-11-25 added to evening_done.

Results (8 after-hours spikers with a first 20%-below-high candle):
- No Rule A signal tonight. No live trade; nothing to cover.
- No shadow signal either (looser 1:30 PM PT / +5% rule): the only candle by 1:30 PM PT (JDZG) failed on fade, volume and price.
- Earnings / merger / ticker change / split / halt check: not needed, no signal.
- Calendar: Thu Nov 26 US markets closed (Thanksgiving). Fri Nov 27 early close at 10:00 AM PT, so Friday evening is watch-only and any signal there would need a weekend hold, which TTP day accounts cannot do.

No-trade candidates:
- JDZG 13:05 PT @ 0.07: faded too far (-35.8% vs close, need +10%); AH $ volume $249k < $250k; price under $0.50
- TGHL 13:37 PT @ 0.2352: late (37 min); faded too far (+8.9%); price under $0.50
- PMAX 13:41 PT @ 0.5599: late (41 min); faded too far (-4.7%)
- LOOP 13:44 PT @ 0.2313: late (44 min); price under $0.50
- FTHM 13:47 PT @ 0.0946: late (47 min); price under $0.50
- FMFC 14:05 PT @ 1.37: late (65 min); faded too far (+9.2%)
- DOGZ 15:48 PT @ 0.3289: late (168 min); price under $0.50
- NXAT 16:26 PT @ 0.76: late (206 min), only failure but by a wide margin
- Most common reasons: late (7 of 8), price under $0.50 (5), faded too far (4).
- Near misses: none that failed only one filter by a small margin. JDZG missed the $250k volume floor by about $1k but also failed price and fade badly; FMFC was 0.8 points short of +10% but 50 min past the 1:15 PM PT cutoff.

Live signal count toward 30: 0 (22 live no-trade rows across Nov 23-25; no qualifying live signal yet).

## 2026-11-27 1:22 AM PT premarket

Run: triggered 1:22 AM PT; runner-watch-bot committed the morning list (2026-11-27_0122_morning.csv) within about 20 seconds. First morning check today. Checked against the newest night list, 2026-11-25_1325_night.csv (102 names, data from Wed Nov 25); the Thu Nov 26 night run only cleared latest_summary.md (market closed for Thanksgiving) and wrote no new list. Data delayed 15 minutes, so this reflects roughly the first 7 minutes of premarket (4:00 AM ET open).

Movers:
- No meaningful premarket movers. Only 2 of 102 names had any premarket prints, both far under the $100k thin threshold.
- YMT: PM -0.2%, PM high -0.2%, PM $ volume $5k (thin, unreliable). Night tier: watch (no HOT or MOVER tag); Wed -9.4%, 5 spike days in 60, biggest 20d spike +456%, about 100% off 1y high, serial runner, AH -5.0% on Wed.
- YMAT: PM 0.0%, PM high +5.0%, PM $ volume $3k (thin, unreliable). Night tier: watch; Wed -6.8%, 9 spike days in 60, biggest 20d spike +49%, down 94% from 1y high, serial runner. Same name was the only premarket print on the Nov 25 1:23 AM check.
- Fades: YMAT is 5 points below its premarket high, but on $3k of volume that is noise, not a real fade.
- No DAY-2 RUNNER tags on the Nov 25 night list.

Wednesday's HOT names with no premarket prints yet: APUS (+19.5%, rel vol 11.8x), RAYA (+54.2%), NXAT (+52.1%, AH +10.1%), DKI (+40.9%), MGN, RUBI, IONL, MSTX. AH spike POM (AH +24.7% Wed) also has no prints. These are the ones to recheck on a later morning run.

Calendar: today (Fri Nov 27) is an early close at 10:00 AM PT, after the Thanksgiving break; expect thin volume all session. The list is two sessions old, so Wednesday's moves have had a full day off to cool. Any hold past today's close runs over the weekend.

Where to look, not a buy signal.

## 2026-11-27 4:09 AM PT premarket

Run: triggered 4:09 AM PT; runner-watch-bot committed the morning list (2026-11-27_0409_morning.csv, c5a081d) about 11 seconds later. Second morning check today, after the 1:22 AM PT check. Checked against the same night list, 2026-11-25_1325_night.csv (102 names, data from Wed Nov 25). Data delayed 15 minutes, so this reflects premarket up to about 3:54 AM PT (6:54 AM ET).

Movers:
- Still no meaningful premarket movers. The same 2 of 102 names have premarket prints, both far under the $100k thin threshold. Summary file agrees: no movers with $100k+.
- YMT: PM +7.5%, PM high +7.5% (trading at its high), PM $ volume $7k (thin, unreliable). Night tier: watch (no HOT or MOVER tag); Wed -9.4% at 1.0421, 5 spike days in 60, biggest 20d spike +456%, about 100% off 1y high, serial runner, AH -5.0% Wed.
- YMAT: PM 0.0%, PM high +5.0%, PM $ volume $3k (thin, unreliable). Night tier: watch; Wed -6.8% at 0.8136, 9 spike days in 60, biggest 20d spike +49%, down 94% from 1y high, serial runner.
- No DAY-2 RUNNER tags on the Nov 25 night list.

Changes since the 1:22 AM PT check:
- YMT went from -0.2% to +7.5% and is at its premarket high, but only about $2k of extra volume traded. Not a real move yet.
- YMAT unchanged: same +5.0% high, same $3k, no new prints since 1:22.
- No new movers. Wednesday's HOT names (APUS, RAYA, NXAT, DKI, MGN, RUBI, IONL, MSTX), the MOVER names, and the AH spike POM (AH +24.7% Wed) still have no premarket prints at all.

Fades from the premarket high: YMAT is 5 points below its PM high, but on $3k of volume that is noise. YMT has not faded (last = high). No real fades to note.

Read: the post-Thanksgiving premarket on this list is dead so far, consistent with a holiday-shortened session. Wednesday's big HOT movers are not showing any follow-through interest about 3 hours into premarket. Today closes early at 10:00 AM PT and any hold past the close runs over the weekend.

Where to look, not a buy signal.

## 2026-11-27 7:25 AM PT Rule A morning results

Run: triggered 7:25 AM PT; rule-a-logger-bot committed at 7:25 AM PT (1b43179). Saved correctly: 2026-11-27 added to morning_done and weekly_done. Only rule_a_state.json changed; no rows were filled because nothing was open.

Results filled in this morning:
- None. The Nov 25 evening log had no Rule A signal and no shadow signal, and Thu Nov 26 was closed (Thanksgiving), so there was nothing to cover at 7:00 AM PT today.
- Shadow, late-surge, sympathy: nothing to fill. late_surge.csv has one Nov 25 row (JDZG, no trade). sympathy.csv still does not exist.

Earlier shadow result now saved (watch only, not counted): SRTM (Nov 24, short 283 @ 0.5645, stop 0.7056) covered Nov 25 7:00 AM PT @ 0.3337: +1.59R, +$61.27 at $40 risk (about +$30.63 at $20). ATM in place: yes. This row was missing on the Nov 25 morning run; it is in signals.csv now, so the save problem noted on Nov 24 and Nov 25 appears fixed.

Live-only running stats: 0 of 30 forward-test signals. 22 live rows (Nov 23 to Nov 25), all "no trade". Win rate, mean R, worst trade, total R: n/a. Sample is far too small to judge; nothing alarming (no live stop-outs). Plan set in advance: realistic +0.10 to +0.20R per trade (backtest +0.33R); after 30 live signals, mean R below 0 = stop Rule A, 0 to +0.1R = stay at $20 risk, above +0.1R = confirmed.

Week of Nov 23 to Nov 27 (Friday summary):
- Live: 0 trades. 22 candidates rejected. Reasons (a row can have several): late 18, price under $0.50 11, faded too far 8, AH $ volume under $250k 2.
- Shadow (looser 1:30 PM PT / +5% rule, not counted): 2 closed. APUS (Nov 23) stopped Nov 23 15:46 PT @ 2.2251, -1.10R, -$44.67 at $40 (about -$22.34 at $20). SRTM (Nov 24) covered +1.59R, +$61.27 at $40. Shadow total +0.49R, mean +0.24R, 1 win of 2. By ATM flag: SRTM (yes) +1.59R; APUS (flag blank).
- Pre-log (not counted): MACI (Nov 20) covered Nov 23 as EVRL @ 8.08, +1.94R, +$67.70 at $40 (filled by hand). Pre-log record overall 3 of 3 covered (FGL +1.56R, FCHL +3.72R, MACI +1.94R), mean +2.41R; small sample and not part of the forward test.
- Late-surge (watch only): 1 row this week (JDZG Nov 25), no trade. Sympathy: no file yet.
- Ops: the Nov 24 evening and Nov 25 morning runs did not save; the Nov 25 evening run and today's run saved correctly.
- Calendar: today closes early at 10:00 AM PT, so tonight is watch-only (any signal would need a weekend hold). Next live signal chance is Mon Nov 30 after the close.

## 2026-11-27 1:22 PM PT night list

Run: triggered 1:23 PM PT; runner-watch-bot committed the list at 1:24 PM PT (b87ecd6). 106 names: 4 HOT, 15 MOVER, rest WATCH. Today was the post-Thanksgiving half day (close 10:00 AM PT), so "today" volume and rel vol cover a short session and the AH column covers about 3.5 hours after the early close.

Scorecard (Wed Nov 25 list, scored on today's half day; Thu was closed):
- HOT 1 of 8 ran +50%: NXAT (open +31.8%, high +53.5%, close +33.4%). Near misses: RAYA high +46.2% / close +33.5%. APUS (the top HOT by rel vol, 11.8x) went the other way: high -4.3%, close -15.2%.
- MOVER 0 of 12. Best: NCPL high +33.7%, XLAB high +41.3% / close +25.5%, WETO high +31.1% / close +29.3%.
- WATCH 2 of 82, and they were the day's two biggest runners: POM (high +123.6%, close +93.8%; it carried the AH SPIKE tag Wed) and RETO (high +130.4%, close +43.5%, 8 spike days). Both were WATCH because Wed rel vol was only 0.1x to 0.2x.
- All-time: HOT 1 of 28 (about 1 in 28 vs backtest 1 in 21), MOVER 2 of 101 (about 1 in 50 vs backtest 1 in 30), WATCH 9 of 314 (about 1 in 35). Only 28 HOT names scored, so the sample is still small (under 50); both tiers are running below backtest so far, and WATCH is outscoring MOVER.

HOT names tonight:
- POM $3.12, +93.8% today, rel vol 78.0x ($155M traded vs $1.1M avg), 4 spike days in 60, 99% off 1y high, AH -7.0%. This is the Wed AH spike that ran today; now tagged HOT. Day-2 behavior is the question for Monday.
- VESI $0.763, +3.2% today, rel vol 15.4x ($4.6M), 4 spike days, 97% off 1y high, AH +75.4%. Flat regular session, then the spike came after the early close. Under $1.
- ELOG $2.32, +4.0%, rel vol 6.9x ($10.1M), 8 spike days (most on the HOT list), only 18% off 1y high (the one HOT name not crushed), no AH print.
- WETO $0.689, +29.3%, rel vol 3.1x ($46M), 5 spike days, biggest 20d spike +390%, 100% off 1y high, AH -4.1%. Third straight night on the list (MOVER Nov 24 and Nov 25, now HOT).
- All four show shortable "no" / easy-to-borrow "no" in the Alpaca data column.

AH SPIKE: check Rule A:
- VESI (AH +75.4%). The Rule A entry window closed at 1:15 PM PT, so the 5:25 PM PT logger run decides whether it qualified. Facts that bear on the existing filters: price $0.76 is above the $0.50 floor; the spike came during a half-day AH session with today's close at 10:00 AM PT, and earlier today's journal notes tonight is watch-only because any signal would need a weekend hold.
- Same tag on Wed's list (POM) was followed by a +124% next-day high, worth keeping in mind when reading the logger's shadow rows.

Repeats:
- On all three of the last night lists (Nov 24, Nov 25, Nov 27) in a HOT or MOVER tier at least once: WETO (MOVER, MOVER, HOT), BRAI (MOVER all three), XLAB, SLSN, IONL, RGTX, STAK, OKLL, LVWR (HOT Nov 24). 90 of tonight's 106 symbols appeared on both prior lists in some tier, so the list is mostly the same pool of serial low-float names.
- Moved up from Wed HOT to tonight's MOVER on follow-through: NXAT, RAYA, IONL. APUS dropped from HOT to MOVER on a -15.2% day.
- DAY-2 RUNNER tags: none tonight.

Where to look, not a buy signal.

## 2026-11-27 5:25 PM PT Rule A evening log

Run: triggered 5:26 PM PT (263f8b0); rule-a-logger-bot committed at 5:26 PM PT (2d0674a). Saved correctly: 14 rows added to signals.csv and 2026-11-27 added to evening_done.

Results (early-close day: close 10:00 AM PT, Rule A window 10:00 to 10:15 AM PT; all rows are watch-only and never count):
- No Rule A signal tonight, not even a watch-only one. No live trade; nothing to cover.
- No shadow rows logged tonight.
- Earnings / merger / ticker change / split / halt check: not needed, no signal.
- Calendar: tonight would have needed a weekend hold anyway (cover 4:59 PM PT same evening rule applies before a weekend).

No-trade candidates (14, all watch-only):
- VNTG 10:13 PT @ 0.4462: faded too far (-2.8%); AH $ volume $146k; price under $0.50
- ZYN 10:18 PT @ 2.24: late (18 min); faded too far (-7.8%)
- GDEV 10:21 PT @ 15.00: late (21 min), only failure (+100.0% vs close, AH $ volume $271k)
- FIEE 10:27 PT @ 3.16: late (27 min); AH $ volume $74k
- PMVP 10:27 PT @ 1.17: late (27 min); faded too far (+0.9%)
- KIDZ 10:29 PT @ 1.07: late (29 min); faded too far (+3.9%)
- HQ 10:31 PT @ 9.5706: late (31 min); faded too far (+2.9%)
- IMNN 10:34 PT @ 0.4307: late (34 min); faded too far (-0.5%); price under $0.50
- RYDE 10:37 PT @ 0.4443: late (37 min); price under $0.50
- GLXG 10:52 PT @ 1.55: late (52 min), only failure
- TOPP 11:12 PT @ 0.6111: late (72 min), only failure
- DOGZ 11:15 PT @ 0.3901: late (75 min); price under $0.50
- VESI 11:48 PT @ 1.13: late (108 min), only failure (the AH SPIKE name from the night list)
- BGL 11:54 PT @ 0.1231: late (114 min); price under $0.50
- Most common reasons: late (13 of 14), faded too far (6), price under $0.50 (5), AH $ volume under $250k (2).
- Near miss: GDEV failed only the time filter, 6 minutes past the cutoff (21 min vs 15), with AH $ volume just over the floor ($271k vs $250k). The +100% vs close at a $15.00 print is unusual and worth a glance at the raw bars before reading anything into it. GLXG, TOPP and VESI also failed only on time, but by 37 to 93 minutes.
- Late-surge (watch only): no rows today. Sympathy: no file yet.

Live signal count toward 30: 0 (22 live no-trade rows across Nov 23 to Nov 25; tonight is watch-only and not counted). Next live chance: Mon Nov 30 after the 1:00 PM PT close.

## 2026-11-30 1:23 AM PT premarket

Run: triggered 1:22 AM PT (3c4258a); runner-watch-bot committed the morning list (2026-11-30_0123_morning.csv, a17986d) within about 20 seconds. First morning check today. Checked against the newest night list, 2026-11-27_1324_night.csv (106 names, data from Fri Nov 27, the early-close session). Data delayed 15 minutes, so this reflects roughly the first 8 minutes of premarket (4:00 AM ET open).

Movers:
- No meaningful premarket movers. Only 2 of 106 names have any premarket prints, both far under the $100k thin threshold. Summary file agrees: no movers with $100k+.
- XHLD: PM -3.4%, PM high +17.7%, PM $ volume $3k (thin, unreliable). Night tier: watch (no HOT or MOVER tag); Fri +3.3% at 0.6502 on only $29k of volume, 3 spike days in 60, biggest 20d spike +80%, down 96% from 1y high.
- YMAT: PM +3.8%, PM high +3.8% (at its high), PM $ volume $2k (thin, unreliable). Night tier: watch; Fri -4.1% at 0.7805, 9 spike days in 60, biggest 20d spike +49%, down 94% from 1y high, serial runner. Fourth straight morning check where YMAT is one of the only names printing, always on a few thousand dollars.
- No DAY-2 RUNNER tags on the Nov 27 night list.

Fades from the premarket high: XHLD printed +17.7% and is now -3.4%, a 21-point round trip, but on $3k of volume that is noise, not a real spike-and-fade. YMAT has not faded (last = high).

Friday's HOT names with no premarket prints yet: POM (+93.8% Fri, rel vol 78x, $155M traded, AH -7.0%), VESI (AH SPIKE +75.4% after the close; it showed up in Friday's Rule A log only as a late watch-only row at 11:48 PT), WETO (+29.3%, $46M), ELOG (HOT volume, 8 spike days). MOVERs NXAT (+33.4%), RAYA (+33.5%), SPRC (+39.4%), XLAB, SLSN and AIOK (-48.8%) also have no prints. POM and VESI are the two to recheck on a later morning run: POM for any day-2 follow-through or fade after a near-double, VESI for whether the Friday after-hours spike holds after the weekend.

Calendar: Mon Nov 30, normal session, regular open 6:30 AM PT. The list is from a thin holiday half-day plus a weekend, so Friday's volumes and moves may overstate real interest.

Where to look, not a buy signal.

## 2026-11-30 04:09 PT premarket
Run did not finish: the scan job for trigger commit 3ec7017 ended in failure (Actions run 46415935967, logs unavailable) and no runner-watch-bot commit appeared within 10 minutes. See https://github.com/Dan-Brenda/ttp-runner-watch/actions

## 2026-11-30 7:25 AM PT Rule A morning results

Run: triggered 7:25 AM PT (f2cbb0f); rule-a-logger-bot committed 23e609f at 7:26 AM PT. The bot only updated rule_a_state.json (2026-11-30 added to morning_done); no rows in signals.csv changed.

Results filled in this morning: none. The only open session was Fri Nov 27 (early close, watch-only phase), and all 14 of its rows were no-trade, so there was nothing to cover at today's 7:00 AM PT open. No shadow, late-surge or sympathy results to fill (late_surge.csv has only the Nov 25 JDZG no-trade row; sympathy.csv does not exist yet).

Live-only running stats: 0 of 30 signals. The 22 live rows (Nov 23 to Nov 25) were all no-trade; no win rate, mean R, worst trade or total R yet. Sample is far too small to judge against the plan (+0.10 to +0.20R expected, backtest +0.33R; after 30: below 0 = stop, 0 to +0.1R = stay at $20 risk, above +0.1R = confirmed). Nothing alarming: no live stop-outs.

For reference only (not counted): pre-log 3 trades, all covered (FGL +1.56R, FCHL +3.72R, MACI +1.94R); shadow 2 trades (APUS stopped -1.10R, SRTM covered +1.59R).

Next live chance: today, Mon Nov 30, after the 1:00 PM PT close.

## 2026-11-30 1:22 PM PT night list

Run: triggered 1:22 PM PT (2acdea0); runner-watch-bot committed 384b490 at 1:24 PM PT (2026-11-30_1324_night.csv). 112 names: 9 HOT, 20 MOVER, 83 WATCH. Normal full session today (Mon Nov 30).

Scorecard, Fri Nov 27 list scored on today's session (+50% at any point today):
- HOT 1 of 4: VESI (open +50.6%, high +62.4%, close +34.9%). It carried the Friday "AH SPIKE: check Rule A" tag (+75.4% after hours Friday). POM (Friday +93.8%) opened -22.8% and closed -7.7%; WETO closed -11.4%; ELOG +1.7%.
- MOVER 2 of 15: APUS (open +14.1%, high +115.4%, close +80.3%) and BRAI (open +11.3%, high +50.9%, close -15.7%, a full round trip from the high). Other MOVERs mostly faded: BENF -24.8%, SLSN -22.4%, RAYA -17.0%, NXAT -10.6%; STAK +14.0% close (high +24.5%) was the best non-hit.
- WATCH 0 of 87.
- Running all-time (5 scored lists, Nov 20 to Nov 27): HOT 2 of 32 (6.3%, about 1 in 16) vs backtest about 1 in 21; MOVER 4 of 116 (3.4%, about 1 in 29) vs about 1 in 30; WATCH 9 of 401 (2.2%). Both tiers are near expectation, but with only 32 scored HOT names (under 50) the sample is still small and one hit moves the HOT rate a lot.

HOT names tonight (all tagged "down 80%+ from 1y high" except QTEX; all show shortable no, easy to borrow no in the scan data):
- APUS $4.22, +80.3%, rel vol 11.5x, $113M traded, 7 spike days in 60, -93% from 1y high, AH -2.8%. Most dollar volume on the list. Third straight night on the list (HOT Nov 25, MOVER Nov 27, HOT tonight).
- VESI $1.03, +34.9%, rel vol 61.9x (highest), $51.5M, 4 spike days, -96% from 1y high, AH -6.8% (weakest AH among HOT). Third straight night (WATCH Nov 25, HOT Nov 27, HOT tonight). Today is effectively its second run day after Friday's AH spike.
- DOGZ $0.54, +54.3%, rel vol 6.9x, $23.6M, 2 spike days, -96% from 1y high, AH +4.9%. New name, not on either prior list.
- MNDR $1.38, +49.7%, rel vol 6.2x, $31.1M, 4 spike days, biggest 20d spike +92%, -91% from 1y high, AH -2.2%. New name.
- BRAI $1.34, -15.7%, rel vol 4.5x, $14.5M, 5 spike days, -96% from 1y high, AH +6.7% (strongest AH among HOT). Third straight night (MOVER Nov 25 and Nov 27). Spiked to +50.9% intraday and closed red.
- GRML $3.63, +21.0%, rel vol 3.6x, $8.6M, 4 spike days, -90% from 1y high, AH -0.7%. On all three lists, WATCH the prior two.
- MGN $4.61, +3.4%, rel vol 3.0x, $7.5M, 5 spike days, -97% from 1y high, AH 0.0%. On all three lists (HOT Nov 25, WATCH Nov 27). HOT on volume only, price barely moved.
- LGHL $0.96, +11.5%, rel vol 2.8x, $9.7M, 5 spike days, -100% from 1y high, AH +1.4%. On the Nov 27 list (WATCH).
- QTEX $0.82, -11.0%, rel vol 2.2x, $5.8M, 2 spike days, -79% from 1y high, AH +1.2%. On all three lists (WATCH both prior nights).

What stands out: three HOT names (APUS, DOGZ, MNDR) closed up roughly 50% or more today on 6x+ rel volume, and APUS plus VESI were also scorecard hits, so tonight's top HOT names are day-2 or day-3 runners rather than fresh ones. BRAI is the only HOT name that spiked and reversed to a red close. After-hours readings are from about 24 minutes after the 1:00 PM PT close, so they are thin and early.

MOVERs: top gainers SKYA +22.7%, IREG +21.7%, CRWG +17.4%, HUTG +15.3%, SGRX +15.2% (7 spike days); biggest decliners MEDS -26.9%, NRSN -26.4%, BENF -24.8%, SLSN -22.4%, INLF -22.3%. All MOVERs are on rel vol 1.3x or less.

AH SPIKE: no names carry the "AH SPIKE: check Rule A" tag tonight. Largest AH moves list-wide: FGL +7.8%, YMAT +6.9%, SPRC +6.8%, BRAI +6.7%; AIMD -6.9% and VESI -6.8% on the downside. The Rule A entry window closed at 1:15 PM PT, so the 5:25 PM PT logger run decides whether any name qualified today.

Repeats and DAY-2: 102 of 112 names were on at least one of the two prior night lists (Nov 25, Nov 27), and 93 were on all three, so the list is mostly the same serial-runner universe night to night. Only 10 names are new: DOGZ, MNDR, SES, UFG, FISN, GDHG, NIVF, WHLR, GOVX, SEAT. No names carry a DAY-2 RUNNER tag tonight, though APUS and VESI meet the description informally (scorecard hits today that remain HOT).

Where to look, not a buy signal. Rule A rules and earnings check still apply.

## 2026-11-30 5:25 PM PT Rule A evening log

Run: triggered 5:25 PM PT (db1d358); rule-a-logger-bot committed 9317741 at 5:26 PM PT. Saved correctly: 12 rows added to signals.csv (11 live, 1 shadow) and 2026-11-30 added to evening_done. Normal full session (close 1:00 PM PT, Rule A window to 1:15 PM PT).

Results:
- No qualifying live Rule A signal tonight. No live trade; nothing to cover tomorrow for the forward test.
- Shadow (not counted): JEM, entry 1:10 PM PT (10 min after the close) @ 2.03, stop 2.5375, 78 shares at $40 risk (39 shares at $20), close 1.85, AH $ volume $419k. Failed live only on "faded too far": +9.7% above the close vs the +10% minimum. Cover 7:00 AM PT Tue Dec 1. ATM flag: unknown.
- JEM check before the cover (web search): no earnings date, SPAC merger, ticker or name change, scheduled reverse split, or halt found for Dec 1. Context only: 707 Cayman Holdings did share consolidations in 2026 (20-for-1 on Apr 13 and 12-for-1 on Jul 14) to keep its Nasdaq listing, appears on a Nasdaq delisting watchlist, and previously announced it would not proceed with its Crucial Innovation acquisition. Nothing found that takes effect before tomorrow's cover.

No-trade candidates (11 live rows):
- GELS 13:19 PT @ 0.3765: late (19 min); price under $0.50
- GOSS 13:21 PT @ 11.00: late (21 min); faded too far (-6.4%)
- PWCM 13:23 PT @ 0.5826: late (23 min), only failure (+21.4% vs close, AH $ volume $2.1M)
- HAO 13:52 PT @ 1.99: late (52 min), only failure
- CNET 13:57 PT @ 0.8001: late (57 min); AH $ volume $134k
- CIRC 14:02 PT @ 0.4152: late (62 min); price under $0.50
- TWG 14:17 PT @ 1.29: late (77 min); faded too far (+3.2%)
- PBM 14:18 PT @ 2.60: late (78 min); faded too far (-5.5%); AH $ volume $197k
- BOXL 14:52 PT @ 0.5399: late (112 min); faded too far (-2.1%)
- KIDZ 15:00 PT @ 0.8233: late (120 min), only failure
- TPST 16:03 PT @ 0.373: late (183 min); price under $0.50
- Most common reasons: late (11 of 11), faded too far (4), price under $0.50 (3), AH $ volume under $250k (2).
- Near misses: JEM (shadow row) missed the +10% filter by 0.3 points and was otherwise on time and liquid. PWCM failed only on time, 8 minutes past the 1:15 PM PT cutoff, with $2.1M of AH $ volume. HAO and KIDZ also failed only on time, but by 37 and 105 minutes.
- None of tonight's night-list HOT names (APUS, VESI, DOGZ, MNDR, BRAI, GRML, MGN, LGHL, QTEX) produced a Rule A row; KIDZ was a WATCH-pool repeat (also late on Nov 27).
- Late-surge (watch only): no rows today. Sympathy (watch only): no sympathy.csv yet.

Live signal count toward 30: 0 (33 live no-trade rows across Nov 23 to Nov 25 and Nov 30; no qualifying live signal yet). Next live chance: Tue Dec 1 after the 1:00 PM PT close. JEM shadow result fills in on the 7:25 AM PT morning run.

## 2026-12-01 1:23 AM PT premarket

Run: triggered 1:23 AM PT (c2941ad); runner-watch-bot committed the morning list (2026-12-01_0123_morning.csv, a19d550) about 20 seconds later. First morning check today. Checked against the newest night list, 2026-11-30_1324_night.csv (112 names, data from Mon Nov 30). Data delayed 15 minutes, so this reflects roughly the first 8 minutes of premarket (4:00 AM ET open).

Movers:
- No meaningful premarket movers. Only 5 of 112 names have any premarket prints, all between $1k and $7k, far under the $100k thin threshold. Summary file agrees: no movers with $100k+.
- SVRE: PM +4.8%, PM high +5.1%, PM $ volume $7k (thin, unreliable). Night tier: watch (no HOT or MOVER tag); Mon -15.4% at 1.04 on $288k, 6 spike days in 60, biggest 20d spike +181%, down 95% from 1y high, serial runner, AH -1.9%.
- YMT: PM +4.7%, at its PM high, PM $ volume $2k (thin). Night tier: watch; Mon -1.8% at 1.07 on $19k, 5 spike days, biggest 20d spike +456%, down 100% from 1y high, serial runner.
- RAYA: PM -7.8%, PM high -7.5%, PM $ volume $2k (thin). Night tier: watch; Mon -17.0% at 0.7262 on $446k, 5 spike days, biggest 20d spike +133%, down 99%, serial runner, AH -2.4%. It was a Friday MOVER (+33.5%), gave back 17% Monday, and the few early prints are lower again.
- POAS: PM -0.7%, PM high +3.6%, PM $ volume $1k (thin). Night tier: watch; Mon +6.0% at 2.81 on $472k, 4 spike days, biggest 20d spike +522%, down 97%, serial runner.
- SMTK: PM 0.0%, PM high +1.0%, PM $ volume $1k (thin). Night tier: watch; Mon -5.9% at 0.9509, 3 spike days, down 100% from 1y high.
- No DAY-2 RUNNER tags on the Nov 30 night list. All 5 printing names are low-rel-vol watch-tier names from the bottom of the list, not last night's HOT or MOVER names.

Fades from the premarket high: POAS printed +3.6% and is now -0.7%, a 4-point give-back on $1k; SVRE is 0.3 points off its high; YMT is at its high. None of this is a real spike-and-fade at these volumes.

Last night's HOT names with no premarket prints yet: APUS (+80.3% Mon, rel vol 11.5x, $113M, AH -2.8%), VESI (+34.9%, rel vol 61.9x, $51.5M, AH -6.8%), DOGZ (+54.3%, $23.6M, AH +4.9%), MNDR (+49.7%, $31.1M, AH -2.2%), BRAI (-15.7% after a spike, AH +6.7%), GRML (+21.0%), MGN, LGHL, QTEX. APUS and VESI are day-2/day-3 runners informally (scorecard hits Monday that stayed HOT), and APUS, DOGZ and MNDR each closed up about 50% or more; these are the names to recheck on a later morning run for follow-through or a fade from any premarket spike. Top MOVERs (SKYA +22.7%, IREG +21.7%, CRWG +17.4%) also have no prints.

Calendar: Tue Dec 1, normal session, regular open 6:30 AM PT. JEM shadow Rule A cover is at 7:00 AM PT (filled in by the 7:25 AM PT run).

Where to look, not a buy signal.

## 2026-12-01 4:09 AM PT premarket

Run: triggered 4:08 AM PT (b33292d); runner-watch-bot committed the morning list (2026-12-01_0409_morning.csv, c935f77) within about 20 seconds. Second morning check today, compared with the 1:23 AM PT check. Checked against 2026-11-30_1324_night.csv (112 names, Mon Nov 30 data). Data delayed 15 minutes, so this reflects premarket through roughly 6:54 AM ET.

Movers:
- Still no meaningful premarket movers. 10 of 112 names now have premarket rows (up from 5), but the largest is $32k, all far under the $100k thin threshold. Summary file agrees: no movers with $100k+.
- SVRE: PM -6.1%, PM high +5.1%, PM $ volume $32k (thin, but the most active name on the list). Night tier: watch; Mon -15.4% at 1.04 on $288k, 6 spike days in 60, biggest 20d spike +181%, down 95% from 1y high, serial runner, AH -1.9%.
- RAYA: PM -13.1%, PM high -7.5%, PM $ volume $11k (thin). Night tier: watch; Mon -17.0% at 0.7262, 5 spike days, biggest 20d spike +133%, down 99%, serial runner. Friday MOVER (+33.5%), now a third straight leg lower.
- POAS: PM +1.1%, PM high +3.6%, $8k (thin). Watch tier; 4 spike days, biggest 20d spike +522%, down 97%, serial runner.
- NWGL (new since 1:23): PM -3.3%, PM high +2.4%, $7k (thin). Watch tier; Mon +2.0% at 2.09, 5 spike days, biggest 20d spike +229%, down 99%, serial runner, AH +2.5%.
- RCT (new): PM +1.7%, PM high +2.3%, $6k (thin). Watch tier; 4 spike days, serial runner.
- YMT: PM +3.7%, PM high +4.7%, $2k, no added volume since 1:23. VSA (new, -1.9%, $2k), RAIN (new, -4.3% after a +0.1% high, $1k), SMTK (-0.1%, $1k), TNMG (new, flat, under $1k): all noise.
- No DAY-2 RUNNER tags on the Nov 30 night list. Every printing name is a low-rel-vol watch-tier name; none of last night's HOT or MOVER names has a premarket row yet.

What changed since 1:23 AM PT:
- New prints: NWGL, RCT, VSA, RAIN, TNMG, all under $10k.
- Faded: SVRE went from +4.8% to -6.1% with no new high (high still +5.1%), an 11-point give-back while its PM $ volume rose from $7k to $32k, so the extra volume came on the way down. YMT slipped 1 point off its high.
- Kept running: none. RAYA kept falling (-7.8% to -13.1%), on $11k.
- POAS recovered from -0.7% to +1.1% but stays 2.5 points under its early +3.6% high.

Fades from the premarket high: SVRE (-11.2 points from high), NWGL (-5.7), RAYA (-5.6), RAIN (-4.4), POAS (-2.5). Same pattern as these stocks usually show (early pop, then give-back), but only SVRE has enough prints to mean much, and even it is thin.

Last night's HOT names still with no premarket rows: APUS (+80.3% Mon, $113M), VESI (+34.9%, rel vol 61.9x), DOGZ (+54.3%), MNDR (+49.7%), BRAI, GRML, MGN, LGHL, QTEX; MOVERs SKYA, IREG, CRWG also blank. With 2.5 hours of premarket elapsed, a blank row on Monday's highest-volume names may reflect the scanner's data feed coverage rather than no trading; worth a direct chart check on APUS, VESI, DOGZ and MNDR before the open.

Calendar: Tue Dec 1, normal session, regular open 6:30 AM PT. JEM shadow Rule A cover at 7:00 AM PT (filled in by the 7:25 AM PT run).

Where to look, not a buy signal.

## 2026-12-01 7:25 AM PT Rule A morning results

Run: triggered 7:25 AM PT (b936866); rule-a-logger-bot committed 43a5beb at 7:26 AM PT. The bot changed one row in signals.csv (JEM shadow) and added 2026-12-01 to morning_done.

Results filled in this morning:
- JEM (shadow, NOT counted): stopped. Short 78 shares at 2.03 (1:10 PM PT Mon, 10 min after the close, +9.7% above the close, just under the +10% rule, which is why it was shadow only). Stop 2.5375 hit at 1:03 AM PT today in the overnight/early premarket session, before the 7:00 AM PT cover. Exit 2.5375, R -1.10, P&L -$44.65 at $40 risk (about -$22.33 at $20 risk). The extra 0.10R beyond -1R is costs.
- All 11 live rows from Mon Nov 30 were no-trade (late, faded too far, under $0.50, or AH $ volume under $250k), so no live results to fill.
- Late-surge: no new rows (only the Nov 25 JDZG no-trade). Sympathy: sympathy.csv does not exist yet.

Live-only running stats: 0 of 30 signals. 33 live rows so far (Nov 23 to Nov 30), all no-trade; no win rate, mean R, worst trade or total R yet. Sample is far too small to judge against the plan (+0.10 to +0.20R expected, backtest +0.33R; after 30: below 0 = stop, 0 to +0.1R = stay at $20 risk, above +0.1R = confirmed). Nothing alarming: no live stop-outs.

For reference only (not counted): pre-log 3 trades, all covered (FGL +1.56R, FCHL +3.72R, MACI +1.94R), total +7.22R. Shadow 3 trades: APUS -1.10R, SRTM +1.59R, JEM -1.10R, total -0.61R, mean -0.20R. Both shadow stop-outs were near-miss entries; 3 trades say nothing about the rule yet.

Fact to note: JEM's stop was hit at 1:03 AM PT, a time when nobody would be watching. For a live trade, the stop has to be a resting order (or ATM) that works in the overnight/early premarket session, or the loss could run past -1R before the 7:00 AM PT cover. The atm_in_place column for JEM reads "unknown".

Next live chance: today, Tue Dec 1, after the 1:00 PM PT close.

## 2026-12-01 1:22 PM PT night list

Run: triggered 1:22 PM PT (92595a4); runner-watch-bot committed 14750c1 at 1:26 PM PT (2026-12-01_1326_night.csv). 113 names: 8 HOT, 22 MOVER, rest WATCH. Data from Tue Dec 1.

Scorecard (Nov 30 list, scored on today's session):
- HOT 0/9, MOVER 0/20, WATCH 4/83 ran +50% at some point today. Biggest: INHD (WATCH) high +88% / close +67%, ELPW (WATCH) high +63% / close +48%, SMX (WATCH) high +60% / close +53%; the 4th was XHLD (WATCH) high +51.6% / close +37.9%.
- Best HOT/MOVER today: HUTG (MOVER) high +37.5% / close +29.7%, LVWR (MOVER) high +28.4%, NBIG high +26.9%, NBIL high +26.6%. Worst: NCPL close -30.3%, MNDR close -21.0%.
- All-time (6 scored lists, Nov 20 to Nov 30): HOT 2/41 (4.9%, about 1 in 20.5), MOVER 4/136 (2.9%, about 1 in 34), WATCH 13/484 (2.7%, about 1 in 37). Backtest expects about 1 in 21 HOT and 1 in 30 MOVER, so both tiers sit right on expectation. With 41 scored HOT names (under 50), the sample is still small; one more or one fewer hit moves the HOT rate by about 2.4 points.
- Note: WATCH (1 in 37) is running close to MOVER (1 in 34) so far, and three of today's four +50% days came from WATCH names. Small sample; worth watching whether the tier split holds.

HOT names tonight:
- PARA $3.13, +27.8%, rel vol 19.1x (by far the top), $59.6M traded vs $22.9M average, 5 spike days, biggest 20-day spike +428%, AH 0.0%. On every night list since Nov 23 (WATCH tier until tonight).
- ELPW $0.995, +47.9%, rel vol 4.4x, $16.0M, 4 spike days, AH -1.8%. Was a WATCH name on the Nov 30 list and ran high +63% today; on every night list since Nov 22. Under $1.
- CODX $1.89, -11.7%, rel vol 4.2x, 2 spike days, AH -4.2%. The only HOT name that was down today; HOT on volume alone.
- ELOG $2.49, +5.5%, rel vol 4.1x, 8 spike days (most on the HOT list), only 12% off its 1-year high (every other HOT name is 89% to 100% off). HOT on Nov 27 too.
- HXHX $2.31, +26.4%, rel vol 2.8x, 4 spike days, AH -3.5%. New: not on any prior night list.
- MGN $4.67, +1.3%, rel vol 2.8x, 5 spike days, AH 0.0%. HOT on Nov 30 too (scored high +10.8%, close +1.3%).
- GRML $4.03, +11.0%, rel vol 2.1x, 5 spike days, AH +1.7% (the only HOT name green after hours). HOT on Nov 30 too (scored high +21.2%, close +11.0%).
- HUTG $4.765, +29.7%, rel vol 2.0x, 3 spike days, no AH print. MOVER on Nov 30, the best HOT/MOVER performer today.
- Common traits: 7 of 8 are 89% to 100% off their 1-year high, 6 of 8 tagged serial runner, 4 of 8 under 0 AH (ELPW, CODX, HXHX at -1.8% to -4.2%), none moved more than +1.7% AH. All 8 show shortable = no, easy_to_borrow = no in the scan.
- Data check: PARA, ELPW, SMX and WHLR show -100% off the 1-year high. For PARA in particular (a reused or changed ticker is possible), the 1-year high may come from a different security or a pre-reverse-split price; confirm on the chart before using that field.

AH SPIKE: no names tagged "AH SPIKE: check Rule A" tonight. The Rule A entry window closed at 1:15 PM PT; the 5:25 PM PT logger run decides whether anything qualified.

Repeats and DAY-2:
- On all three of the last night lists (Nov 27, Nov 30, Dec 1): PARA, ELPW, CODX, ELOG, MGN, GRML, HUTG among the HOT names, and INHD, MEDS, MSTX, NCPL, RGTX, NBIL, OKLL, IONL, NBIG, SDEV, CRWG, SMCX, XHLD, IREG, MRKR, SMX, STAK, LVWR among the MOVERs. Only HXHX (HOT) is new. The list is mostly the same pool of serial low-priced names night to night.
- Back-to-back HOT (Nov 30 and Dec 1): MGN, GRML. Moved up a tier: PARA, ELPW, CODX (WATCH to HOT), HUTG (MOVER to HOT), INHD and SMX (WATCH to MOVER after today's +50% days).
- DAY-2 RUNNER: CRIS $3.81, tagged +1,038.7% today, but on 0.1x rel vol and $560k traded vs a $12.5M average, and not on any prior night list. A tenfold move on almost no volume usually means a reverse split or price adjustment in the data, not a real run; verify before treating it as a day-2 runner.

Where to look, not a buy signal.

## 2026-12-01 5:25 PM PT Rule A evening log

Run: triggered 5:26 PM PT (610d013); rule-a-logger-bot committed fb4507a at 5:26 PM PT. Saved correctly: 11 rows added to signals.csv (10 live, 1 shadow) and 2026-12-01 added to evening_done. Normal full session (close 1:00 PM PT, Rule A window to 1:15 PM PT).

Results:
- No qualifying live Rule A signal tonight. No live trade; nothing to cover tomorrow for the forward test.
- Shadow (not counted): BYAH (Park Ha Biological Technology), entry 1:19 PM PT (19 min after the close) @ 1.5501, stop 1.9376, 103 shares at $40 risk (51 shares at $20), close 1.20, +29.2% above the close, AH $ volume $6.36M. Failed live only on time: 4 minutes past the 1:15 PM PT cutoff. Cover 7:00 AM PT Wed Dec 2. ATM flag: unknown.
- BYAH check before the cover (web search): no earnings date, SPAC merger, ticker or name change, scheduled reverse split, or halt found for Dec 2. Context only: BYAH did a 1-for-50 reverse split (effective Feb 20, 2026) and a 1-for-8 reverse split (effective Aug 6, 2026), and has announced several small offerings (a $2.0M registered direct and a $2.45M follow-on public offering; dates not confirmed). Dilution history is a reason the atm_in_place check matters here.
- Data check on JEM: today's 1:00 PM PT close is 14.03 vs 1.85 on Nov 30, about 7.6x higher. That jump looks like a share consolidation taking effect around Dec 1 (707 Cayman has done 20-for-1 and 12-for-1 consolidations this year). A search did not confirm a December consolidation. If one did take effect, the Nov 30 JEM shadow result (stopped at 2.5375 at 1:03 AM PT, -1.10R) may be a split artifact rather than a real stop; worth confirming on the chart before counting that shadow result.

No-trade candidates (10 live rows):
- JEM 13:04 PT @ 13.73: faded too far (-2.1%), only failure (on time, AH $ volume $13.6M)
- TGHL 13:11 PT @ 0.1723: faded too far (+0.1%); AH $ volume $130k; price under $0.50
- VGAS 13:15 PT @ 1.67: AH $ volume $76k < $250k, only failure (+67.2% above the close, right at the cutoff)
- MIRA 13:25 PT @ 0.2312: late (25 min); faded too far (+9.5%); price under $0.50
- TDIC 14:06 PT @ 2.08: late (66 min), only failure
- DFNS 14:45 PT @ 1.77: late (105 min), only failure
- ZNB 14:46 PT @ 0.2508: late (106 min); price under $0.50
- XCUR 14:49 PT @ 2.6158: late (109 min), only failure
- GIPR 15:00 PT @ 0.2302: late (120 min); price under $0.50
- SRFM 16:40 PT @ 0.5501: late (220 min); faded too far (+4.2%)
- Most common reasons: late (7 of 10), faded too far (4), price under $0.50 (4), AH $ volume under $250k (2).
- Near misses: BYAH (shadow row) missed the time cutoff by 4 minutes with heavy AH $ volume. No live row failed a single filter by a small margin: VGAS failed only AH $ volume but at $76k (under a third of $250k); JEM failed only the fade filter but sat 2.1% below the close; TDIC, DFNS and XCUR failed only on time, by 51 to 94 minutes.
- None of tonight's night-list HOT names (PARA, ELPW, CODX, ELOG, HXHX, MGN, GRML, HUTG) produced a Rule A row.
- Late-surge (watch only): no rows today. Sympathy (watch only): no sympathy.csv yet.

Live signal count toward 30: 0 (43 live no-trade rows across Nov 23 to Dec 1; no qualifying live signal yet). Next live chance: Wed Dec 2 after the 1:00 PM PT close. BYAH shadow result fills in on the 7:25 AM PT morning run.

## 2026-12-02 1:23 AM PT premarket

Run: triggered 1:23 AM PT (5f96fa1); runner-watch-bot committed the morning list (2026-12-02_0123_morning.csv, da0ca88) within about 20 seconds. First morning check today. Checked against the newest night list, 2026-12-01_1326_night.csv (113 names, data from Tue Dec 1). Data delayed 15 minutes.

Data note: 94 of 113 names already have premarket rows and 12 have $100k+ (3 at $500k+). At the same 1:23 AM PT check yesterday only 5 of 112 had rows, all under $7k. Either activity is much heavier this morning or the premarket figures now include overnight-session prints; worth keeping in mind before trusting the PM % as "since 4:00 AM ET".

Meaningful movers ($500k+):
- WHLR: PM +117.1% (about 1.52 vs 0.6999 close), PM high +157.2% (about 1.80), PM $ volume $3.99M. Night tier: MOVER, row 25 of 113; Tue -43.6% at 0.6999 on $1.04M (rel vol 0.7), Mon -23.0% at 1.24, 6 spike days in 60, biggest 20d spike +243%, down 100% from 1y high, serial runner, AH -2.8%. Not tagged DAY-2 RUNNER (the move is a rebound after two down days, not a continuation). Already 40 points (about 16% in price) off its premarket high.
- MSTX: PM -4.0%, PM high -0.8%, $1.47M. MOVER, row 11; Tue +14.4% at 4.78, 2 spike days. Appears to be a leveraged single-stock ETF, so it tracks its underlying rather than runner dynamics.
- NBIL: PM -9.5%, PM high -8.3%, $1.25M. MOVER, row 14; Tue +17.5% at 3.49. Same caveat (likely a leveraged ETF, as are NBIG, CRWG, IONL, SMCX, OKLL on this list); this group is giving back Tuesday's gains (-6% to -10%).

Moderate ($100k to $500k):
- SDEV: PM +8.7%, PM high +18.7%, $217k. MOVER, row 18; Tue +18.7% at 0.69, rel vol 0.9, 8 spike days, serial runner. Popped to roughly a second +18% leg, then gave back 10 points.
- DDC: PM +14.5%, PM high +16.8%, $181k. Watch tier, row 41; Tue -3.7% at 1.31, 2 spike days, biggest 20d spike +116%, AH -4.9%. Holding near its high.
- INHD: PM -11.2%, PM high -1.8%, $161k. MOVER, row 9; Tue +67.3% at 2.86, rel vol 2.0, $9.8M, AH -4.2%. Day-after fade so far: never traded above the close premarket.
- SMX: PM +5.8%, PM high +9.3%, $153k. MOVER, row 24; Tue +53.2% at 3.11, 5 spike days, biggest 20d spike +130%, serial runner. Follow-through, small give-back.
- MEDS: PM -9.7%, PM high -3.7%, $107k. MOVER, row 10; Tue +14.5% at 1.34, 8 spike days, serial runner, AH -5.6%. Fading.
- CRWG -9.4% ($279k), NBIG -9.6% ($166k), IONL -7.3% ($146k): leveraged ETF group, lower. QTEX -0.4% ($128k): flat.

DAY-2 RUNNER: CRIS is the only tagged name (Tue +1038.7% at 3.81, but only $560k on the day with rel vol 0.1, which looks more like a reverse split or data artifact than a real 11x move; check the chart). PM +13.6%, high +19.4%, on $10k: thin.

Last night's HOT names: all quiet or thin. PARA (row 1, Tue +27.8%, rel vol 19.1x, $59.6M) PM -2.2%, high +0.3%, $44k. ELPW (row 2, +47.9%, rel vol 4.4x) PM -17.0%, high -8.8%, $23k. GRML +1.7% ($13k), ELOG +0.4% ($3k), CODX -3.2% ($1k), HXHX -3.9% ($1k). MGN and HUTG have no prints.

Thin movers (ignore unless volume picks up): CRIS +13.6% ($10k), VCIG +11.9% ($4k), SGRX +10.7% ($3k), SLSN +9.0% ($2k), POAS +8.8% ($2k).

Fades from the premarket high: WHLR (-40 points from high, on real volume, the main one), SDEV (-10.0), INHD (-9.4), ELPW (-8.2), IREG (-8.1, $19k), VESI (-9.1, $6k), NXAT (-10.5, $5k), CRIS (-5.8, thin). Pattern matches the usual: the biggest early spike (WHLR) is already giving back, and Tuesday's big gainers (INHD, MEDS, ELPW) are lower premarket.

What changed since an earlier check: none, this is the first morning check today.

Calendar: Wed Dec 2, normal session, regular open 6:30 AM PT. BYAH shadow Rule A cover at 7:00 AM PT (filled in by the 7:25 AM PT run).

Where to look, not a buy signal.

## 2026-12-02 4:09 AM PT premarket

Run: triggered 4:09 AM PT (480b2ac); runner-watch-bot committed the morning list (2026-12-02_0409_morning.csv, 24859dc) within about 20 seconds. Second morning check today, compared with the 1:23 AM PT check (2026-12-02_0123_morning.csv). Checked against the newest night list, 2026-12-01_1326_night.csv (113 names, data from Tue Dec 1). Data delayed 15 minutes.

Coverage: 106 of 113 names have premarket prints, 23 with $100k+ and 9 with $500k+ (at 1:23 AM: 94, 12 and 3).

Meaningful movers ($500k+), with approximate prices from close x PM %:
- WHLR: PM +41.0% (about 0.99 vs 0.6999 close), PM high +157.2% (about 1.80, unchanged since 1:23 AM), $14.70M (was $3.99M). MOVER, row 25; Tue -43.6%, 6 spike days, biggest 20d spike +243%, serial runner, not shortable per the list. Not a DAY-2 RUNNER (rebound after two down days). Now about 45% below its premarket high and has given back more than half of its 1:23 AM gain (+117% to +41%) on heavy volume.
- SMX: PM +5.1% (about 3.27), PM high +30.9% (about 4.07, new high since 1:23 AM when it was +9.3%), $8.21M (was $153k). MOVER, row 24; Tue +53.2% at 3.11, 5 spike days, biggest 20d spike +130%, serial runner. Spiked a second leg then faded about 20% from the high; back near where it was at 1:23 AM.
- NIVF: PM +1.0% (about 1.02), PM high +38.6% (about 1.40), $2.58M (was $18k). Watch tier, row 44; Tue -19.2%, 6 spike days, serial runner. New mover since 1:23 AM; spiked and fully faded, about 27% below its high and flat on the close.
- GDHG: PM -1.0% (about 3.91), PM high +42.5% (about 5.63), $709k (was $3k). Watch tier, row 54; Tue -12.6% on rel vol 0.3, 2 spike days, biggest 20d spike +1504%. New mover; spike fully faded, now below Tuesday's close (about 30% off the high).
- VIVK: PM -1.5% (about 1.35), PM high +22.6% (about 1.68), $678k (was $5k). Watch tier, row 53; Tue -8.6%, 4 spike days, biggest 20d spike +157%, serial runner. New mover; spike fully faded, below the close (about 20% off the high).
- SDEV: PM +2.8%, PM high +18.7% (unchanged), $557k (was $217k). MOVER, row 18; Tue +18.7% at 0.69, 8 spike days, serial runner. Kept fading (+8.7% at 1:23 AM to +2.8%), about 13% off the high.
- MSTX -3.3% ($3.00M), NBIL -8.3% ($2.67M), CRWG -7.8% ($831k): leveraged single-stock ETF group, still lower, little change since 1:23 AM.

Moderate ($100k to $500k):
- MEDS -14.9% ($461k, was -9.7%), row 10, Tue +14.5%: fade deepened.
- INHD -12.9% ($405k, was -11.2%), row 9, Tue +67.3%: day-after fade continuing, never above the close premarket.
- DDC +0.8%, high +16.8%, $287k (was +14.5%): watch tier row 41; gave back nearly the whole premarket gain.
- WFF +4.8%, high +8.7%, $209k, row 34, 8 spike days: holding part of a small gain.
- Others: NBIG -7.9% ($426k), SMCX -6.7% ($334k), QTEX -3.8% ($297k), IONL -6.5% ($289k), BRAI -2.0% ($176k), STAK 0.0% ($140k), WETO -9.5% ($130k), OKLL -5.3% ($128k), GMM -2.2% ($113k), POM -7.5% ($108k).

DAY-2 RUNNER: CRIS only. PM +1.0%, high +19.4%, $21k: thin, and faded from +13.6% at 1:23 AM. Tuesday's +1038.7% print still looks like a split or data artifact.

Last night's HOT names: no meaningful volume. PARA -6.7% ($89k), ELPW -14.7% ($70k), GRML +1.0% ($47k), HXHX -2.6% ($11k), CODX -10.4% ($10k), ELOG +0.8% ($8k), HUTG -6.0% ($3k), MGN -2.4% (no $ volume). PARA and ELPW drifted lower since 1:23 AM.

Thin movers (ignore unless volume picks up): VCIG +10.1% (high +17.5%, $13k), POAS +8.6% ($30k).

What changed since 1:23 AM PT:
- New meaningful movers: SMX (second spike to +30.9%), NIVF (+38.6% high), GDHG (+42.5% high), VIVK (+22.6% high). All four came from quiet at 1:23 AM, and three of the four are watch tier (rows 44 to 54), not HOT or MOVER.
- Faded: WHLR (+117% to +41%), SDEV (+8.7% to +2.8%), DDC (+14.5% to +0.8%), CRIS (+13.6% to +1.0%). Every new spike also faded: NIVF, GDHG and VIVK are flat to below the close.
- Kept running: none. No list name is holding near its premarket high on real volume.
- Day-after gainers kept slipping: INHD, MEDS, ELPW lower than at 1:23 AM.

Fades from the premarket high (the common pattern again): WHLR about -45%, GDHG about -30%, NIVF about -27%, SMX about -20%, VIVK about -20%, DDC about -14%, SDEV about -13%. All of the $500k+ spikers are short-list names marked not shortable / not easy to borrow on the list.

Calendar: Wed Dec 2, normal session, regular open 6:30 AM PT. BYAH shadow Rule A cover at 7:00 AM PT (filled in by the 7:25 AM PT run).

Where to look, not a buy signal.

## 2026-12-02 7:25 AM PT Rule A morning results

Run: triggered 7:26 AM PT (d85172c); rule-a-logger-bot committed 9121347 at 7:26 AM PT. The bot changed one row in signals.csv (BYAH shadow) and added 2026-12-02 to morning_done.

Results filled in this morning:
- BYAH (shadow, NOT counted): stopped. Short 103 shares at 1.5501 (1:19 PM PT Tue, 19 min after the close, +29.2% above the 1.20 close, AH $ volume about $6.36M; shadow only because it was later than the entry window). Stop 1.9376 hit at 1:04 AM PT today in the overnight/early premarket session, before the 7:00 AM PT cover. Exit 1.9376, R -1.10, P&L -$45.00 at $40 risk (about -$22.50 at $20 risk). The extra 0.10R beyond -1R is costs.
- All 10 live rows from Tue Dec 1 were no-trade (late, faded too far, under $0.50, or AH $ volume under $250k), so no live results to fill.
- Late-surge: no new rows (only the Nov 25 JDZG no-trade). Sympathy: sympathy.csv does not exist yet.

Live-only running stats: 0 of 30 signals. 43 live rows so far (Nov 23 to Dec 1), all no-trade; no win rate, mean R, worst trade or total R yet. Sample is far too small to judge against the plan (+0.10 to +0.20R expected, backtest +0.33R; after 30: below 0 = stop, 0 to +0.1R = stay at $20 risk, above +0.1R = confirmed). Nothing alarming on live: no live stop-outs.

For reference only (not counted): pre-log 3 trades, all covered (FGL +1.56R, FCHL +3.72R, MACI +1.94R), total +7.22R. Shadow 4 trades: APUS -1.10R, SRTM +1.59R, JEM -1.10R, BYAH -1.10R; total -1.71R, mean -0.43R, 1 win of 4. Two shadow stop-outs in a row (JEM, BYAH), not 5+, and 4 trades say nothing about the rule yet.

Fact to note: BYAH's stop was hit at 1:04 AM PT, the second night running (JEM at 1:03 AM PT) that a stop fired in the overnight session around 1 AM. For a live trade, the stop has to be a resting order (or ATM) that works in that session, or the loss could run past -1R before the 7:00 AM PT cover. The atm_in_place column for BYAH reads "unknown".

Next live chance: today, Wed Dec 2, after the 1:00 PM PT close.

## 2026-12-02 1:22 PM PT night list

Run: triggered 1:23 PM PT (99f4e2a); runner-watch-bot committed 264e430 at 1:24 PM PT. 119 names: 9 HOT, 15 MOVER, rest WATCH (data 2026-12-02).

Scorecard, Tue Dec 1 list scored on today:
- HOT 0 of 8, MOVER 0 of 22, WATCH 1 of 83 ran +50%. The one hit was GOVX (watch tier on 12/01): high +54%, close +44%.
- Best HOT next-day highs: GRML +27.3% (close +23.3%), HXHX +18.6% (close -4.8%), HUTG +12.7%. Worst: ELPW open -22.6%, high -10.9%; CODX high -4.2%; PARA high +0.6%, close -8.0%.
- Best MOVER highs: LVWR +19.7% (close +19.1%), SMX +19.3%, WHLR +11.6%, RGTX +11.3%, CRWG +11.4%. Most MOVERs opened red (17 of 22 opened below the prior close).
- All-time: HOT 2 of 49 (4.1%, about 1 in 24.5) vs backtest about 1 in 21 (4.8%). MOVER 4 of 158 (2.5%, about 1 in 40) vs backtest about 1 in 30 (3.3%). WATCH 14 of 567 (2.5%). HOT is one name short of 50, so the HOT sample is still small; 2 vs an expected 2.3 is in line. MOVER is running a bit under backtest (4 vs about 5.3 expected), not a meaningful gap at this size.

HOT names tonight:
- TWG $3.90, +146.8%, rel vol 51.6x, $270M traded (vs $2.2M average), 3 spike days, AH -4.1%. DAY-2 RUNNER, about 100% off 1y high (rounds to -100). Largest dollar volume on the list by far.
- BYAH $2.36, +96.7%, rel vol 46.2x, $87M, 4 spike days, AH -6.8%, -98% off 1y high, serial runner. This is the same BYAH whose Rule A shadow short (1.5501 entry Tue) was stopped at 1.9376 at 1:04 AM PT today; it has since closed well above that stop.
- LAES $3.01, +35.6%, rel vol 6.5x, $274M (avg $23M), 2 spike days, AH -1.5%, only -45% off 1y high. The one HOT name not in the down-80% bucket and the most liquid on average.
- CIRC $0.511, +46.9%, rel vol 2.0x, $36.5M, 3 spike days, AH +0.6%, -89%.
- TDIC $2.33, +29.4%, rel vol 5.6x, $18.2M, 4 spike days, AH -6.9%, serial runner.
- GRML $4.97, +23.3%, rel vol 3.4x, $11.9M, 5 spike days, AH +0.6%, serial runner. Third straight night as HOT.
- WHLR $0.719, +2.7%, rel vol 7.7x, $13.1M, 6 spike days, AH -10.3% (the largest AH drop on the list). Price is in the $0.50 to $1 range; it faded about 45% from its premarket high today per the morning entry.
- MGN $4.88, +4.5%, rel vol 3.4x, $11.8M, 5 spike days, AH -0.8%. Third straight night as HOT, small daily moves each time.
- NIVF $0.939, -7.0% on the day, rel vol 3.8x, 6 spike days, AH -5.2%. HOT on volume only after a +38.6% premarket spike that faded.
- Common thread: 8 of 9 HOT names are down 80%+ from the 1y high; 7 of 9 show red AH prints; none has an AH spike. Every HOT name is marked shortable "no" and easy_to_borrow "no" on the list.

AH SPIKE: check Rule A: no names carry that tag tonight. In any case the Rule A entry window closed at 1:15 PM PT; the 5:25 PM PT logger run decides whether anything qualified today.

Repeats from the prior two night lists (11/30, 12/01):
- HOT all three nights: GRML, MGN.
- HOT tonight, MOVER or WATCH before: WHLR (MOVER 12/01, WATCH 11/30), NIVF (WATCH both nights).
- MOVER all three nights: NCPL (19 spike days in 60, closed -10.5% today), LVWR, STAK.
- MOVER tonight and on one prior list as MOVER or HOT: SMX, INHD, SES, SKYA, APUS (HOT 11/30).
- MOVER tonight, WATCH before: GOVX (the +54% hit), PDSB, DDC, POAS.
- New tonight among HOT: TWG, BYAH, LAES, TDIC, CIRC (not on either prior HOT list; BYAH traded via Rule A shadow Tue).

DAY-2 RUNNER: TWG only (+146.8% on 51.6x rel vol after a prior spike; biggest 20-day spike 105%).

Where to look, not a buy signal. Rule A rules and earnings check still apply.

## 2026-12-02 5:25 PM PT Rule A evening log

Run: triggered 5:26 PM PT (8f669be); rule-a-logger-bot committed 80a1344 at 5:26 PM PT. Saved correctly: 7 live rows added to signals.csv for 2026-12-02, 3 rows to late_surge.csv, the BYAH shadow row from Dec 1 filled in, and 2026-12-02 added to evening_done. Normal full session (close 1:00 PM PT, Rule A window to 1:15 PM PT).

Results:
- No qualifying live Rule A signal tonight. No live trade; nothing to cover tomorrow (Thu Dec 3) for the forward test.
- No shadow row tonight either, so there is no stock to check for earnings, a SPAC close, a ticker change, a reverse split or a halt before a cover.
- Dec 1 shadow result (not counted): BYAH stopped at 1.9376 at 1:04 AM PT Dec 2, -1.10R (-$45 on 103 shares), ATM flag unknown. Matches what the 1:22 PM PT night-list entry noted.

No-trade candidates (7 live rows):
- MKDW 13:07 PT @ 2.10: faded too far (+1.9%); AH $ volume $100k
- WXM 13:12 PT @ 1.09: faded too far (+3.8%); AH $ volume $145k
- LBGJ 13:32 PT @ 1.8016: late (32 min); faded too far (+0.1%); AH $ volume $216k
- ISPC 13:33 PT @ 3.45: late (33 min), only failure (+25.0% above the close, AH $ volume $6.84M)
- LOOP 14:00 PT @ 0.4973: late (60 min); price under $0.50 (+165.9% above a 0.187 close, AH $ volume $27.7M)
- SXTP 14:08 PT @ 4.69: late (68 min), only failure (+20.6%, AH $ volume $23.0M)
- SLGB 14:26 PT @ 0.2139: late (86 min); price under $0.50
- Most common reasons: late (5 of 7), faded too far (3), AH $ volume under $250k (3), price under $0.50 (2).
- Near misses: none by a small margin. The two in-window names (MKDW, WXM) failed two filters each, both well short (+1.9% and +3.8% vs the +10% floor; $100k and $145k vs $250k). Closest overall was ISPC, which passed everything but time and missed the 1:15 PM PT cutoff by 18 minutes. LOOP would also have failed price at 0.4973, just under $0.50, but it was 45 minutes late as well.
- None of the night-list HOT names (TWG, BYAH, LAES, CIRC, TDIC, GRML, WHLR, MGN, NIVF) produced a Rule A row tonight.

Watch only (not counted):
- Late-surge: MKDW 13:07 PT @ 2.10, +28.8% surge, 31.3% above the 12:30 price, no trade (AH $ volume $100k). SXTP 14:08 PT @ 4.69, +30.5% surge, no trade (candle after 1:30 PM PT). OXBR 14:30 PT @ 0.7323, +16.7% surge, no trade (after 1:30 PM PT; only 7.5% above the 12:30 price).
- Sympathy: no sympathy.csv in the repo yet.

Live signal count toward 30: 0 (50 live no-trade rows across Nov 23 to Dec 2; no qualifying live signal yet). Next live chance: Thu Dec 3 after the 1:00 PM PT close.

## 2026-12-03 1:23 AM PT premarket

Run: triggered 1:23 AM PT (141ffed); runner-watch-bot committed the morning list (2026-12-03_0123_morning.csv, 75482f4) within about 20 seconds. First morning check today. Checked against the newest night list, 2026-12-02_1324_night.csv (119 names, data from Wed Dec 2). Data delayed 15 minutes.

Data note: 100 of 119 names have premarket rows; 15 have $100k+ and 8 have $500k+. Same heavy early activity as yesterday's 1:23 AM PT check (94 rows, 12 at $100k+), so the overnight-session caveat from yesterday still applies to the PM % figures.

Meaningful movers ($500k+):
- LAES: PM +13.6% (about 3.42 vs 3.01 close), PM high +40.5% (about 4.23), PM $ volume $18.99M, by far the heaviest. Night tier: HOT, row 4; Wed +35.6% on $273.6M (rel vol 6.5), 2 spike days, biggest 20d spike +50%, only 45% off its 1y high (not a down-80% name), AH -1.5%. Not tagged DAY-2 RUNNER, but it is a second up day in premarket. Already about 19% in price (27 points) off its premarket high: spike then fade.
- LICN: PM +92.6% (about 2.60 vs 1.35), PM high +107.4% (about 2.80), $3.17M. MOVER, row 19; Wed -24.6% at 1.35 on $1.17M (rel vol 0.2), 2 spike days, biggest 20d spike +68%, down 100% from 1y high, AH +0.7%. Rebound after a big down day; nearly doubled premarket with real volume. About 7% off its high, holding most of the move so far. Likely news driven; worth a news and filing check.
- FGL: PM +55.3% (about 0.82 vs 0.5255), PM high +109.3% (about 1.10), $2.76M. Watch tier, row 74; Wed -4.1% on only $44k (rel vol 0.1), 6 spike days, biggest 20d spike +70%, serial runner, AH +4.7%. Came from nowhere (dead volume yesterday) to $2.8M premarket. Largest fade on the list: 54 points, about 26% in price below its premarket high. Under $1 most of the session.
- QTEX: PM +6.5%, PM high +19.3%, $1.84M. Watch tier, row 41; Wed +0.7%, 2 spike days. Popped to +19% and gave back about 11% in price.
- TWG: PM -3.8% (about 3.75 vs 3.90), PM high +9.8% (about 4.28), $574k. HOT, row 1, the only DAY-2 RUNNER; Wed +146.8% on $270.3M (rel vol 51.6), 3 spike days, biggest 20d spike +105%, down 100% from 1y high, AH -4.1%. Traded up early then rolled over below the close: day-3 fade so far.
- MSTX -18.9% ($10.87M), CRWG +0.9% ($1.09M), NBIL +2.0% ($1.08M): leveraged single-stock ETF group (with NBIG, SMCX, OKLL), tracking their underlyings, not runner dynamics. MSTX is sharply lower.

Moderate ($100k to $500k):
- RGTX: PM +13.0%, high +17.3%, $422k. Watch tier, row 25; Wed +8.5% on rel vol 2.0, 2 spike days. Near its high.
- INLF: PM +23.4%, high +38.3%, $382k. Watch tier, row 60; Wed -15.7%, 9 spike days, biggest 20d spike +128%, serial runner. About 11% off its high.
- LGHL: PM +21.3%, high +30.2%, $212k. Watch tier, row 79; Wed -9.0% on $326k, 6 spike days, serial runner. About 7% off its high.
- SDEV: PM -4.7%, high +4.8%, $172k. Watch tier, row 30; 8 spike days. Popped then went red.
- USDE -3.6% ($158k), NBIG +2.3% ($268k): quiet.
- BYAH: PM +6.0%, high +10.6%, $114k. HOT, row 2; Wed +96.7% on $87.0M (rel vol 46.2), 4 spike days, serial runner, AH -6.8%. Modest follow-through so far on light volume relative to Wednesday.

Last night's other HOT names: GRML +1.6% ($98k), WHLR +6.5% (high +16.7%, $93k, giving back), TDIC -3.9% ($44k), CIRC -6.2% ($44k), NIVF -2.9% ($11k). MGN has no prints. Other MOVERs: DDC -14.0% (high 0.0%, $85k, never above the close), SMX -4.0% ($43k), BIAF +3.2% ($46k), POAS +10.1% (thin).

Thin movers (ignore unless volume picks up): SLSN +11.8% ($32k), POAS +10.1% ($18k), UFG +8.8% ($5k), ELPW +7.3% ($8k), AMBR -10.2% ($15k).

Fades from the premarket high: FGL (-54 points, about 26% in price, on $2.8M, the main one), LAES (-27 points, about 19%, on $19.0M), INLF (-15, about 11%), LICN (-15, about 7%), DDC (-14, never green), TWG (-14, about 12%, now below the close), QTEX (-13, about 11%), WHLR (-10), SDEV (-10, now red), POAS (-10, thin). Same pattern as most mornings: the early spikes (FGL, LAES, QTEX) are already giving back, and the Wednesday HOT runner TWG has slipped below its close.

What changed since an earlier check: none, this is the first morning check today.

Calendar: Thu Dec 3, normal session, regular open 6:30 AM PT. No Rule A position or shadow cover from last night.

Where to look, not a buy signal.

## 2026-12-03 4:08 AM PT premarket

Run: triggered 4:08 AM PT (857e18d); runner-watch-bot committed the morning list (2026-12-03_0408_morning.csv, ec7d5b0) within about 20 seconds. Second morning check today; compared against the 1:23 AM PT check (2026-12-03_0123_morning.csv). List checked: 2026-12-02_1324_night.csv (119 names, data from Wed Dec 2). Data delayed 15 minutes.

Data note: 110 of 119 names have premarket rows (100 at 1:23 AM); 32 have $100k+ (15 at 1:23 AM) and 15 have $500k+ (8 at 1:23 AM). Volume is building into the 4 AM ET session open.

Meaningful movers ($500k+):
- LAES: PM +36.9% (about 4.12 vs 3.01 close), PM high +50.5% (about 4.53), PM $ volume $115.2M, by far the heaviest on the list (was $19.0M at 1:23 AM). Night tier: HOT, row 4; Wed +35.6% on $273.6M (rel vol 6.5), 2 spike days, only 45% off its 1y high. Not tagged DAY-2 RUNNER, but trading as a second up day. Kept running: from +13.6% to +36.9% and set a new high (+40.5% to +50.5%). About 9% in price below the premarket high.
- LICN: PM +61.5% (about 2.18 vs 1.35), PM high +143.0% (about 3.28), $32.9M (was $3.2M). MOVER, row 19; Wed -24.6% on $1.17M, 2 spike days, biggest 20d spike +68%, down 100% from 1y high. Spiked to a new high after 1:23 AM (+107% to +143%) and then gave back 81 points, about 33% in price. Largest fade on the list with real volume.
- FGL: PM +86.5% (about 0.98 vs 0.5255), PM high +109.3% (about 1.10, unchanged since 1:23 AM), $18.7M (was $2.8M). Watch tier, row 74; Wed -4.1% on only $44k, 6 spike days, serial runner. Recovered from +55% back toward its high; now about 11% below the high. Under $1.
- INLF: PM +22.8% (about 2.05 vs 1.67), PM high +58.7% (about 2.65), $6.74M (was $382k). Watch tier, row 60; Wed -15.7%, 9 spike days, biggest 20d spike +128%, serial runner. New spike high after 1:23 AM (+38% to +59%), then faded back to the same +23% level: about 23% in price off the high.
- BIAF: PM +17.6% (about 2.54 vs 2.16), PM high +25.9% (about 2.72), $2.21M (was $46k). MOVER, row 12; Wed -18.5%, 5 spike days, biggest 20d spike +105%, serial runner. New mover since 1:23 AM (was +3.2% on thin volume). About 7% off its high.
- RGTX: PM +17.3% (about 3.60 vs 3.07), PM high +21.8%, $1.70M (was $422k). Watch tier, row 25; Wed +8.5% on rel vol 2.0, 2 spike days. Kept running and is near its high (about 4% off).
- QTEX: PM +7.8%, PM high +19.3% (unchanged), $3.18M. Watch tier, row 41. Still about 10% in price below the early high.
- BYAH: PM +5.1%, PM high +16.5% (about 2.75, new high vs +10.6%), $1.01M. HOT, row 2; Wed +96.7% on $87.0M (rel vol 46.2), 4 spike days, serial runner, AH -6.8%. Pushed to a new high, then gave back about 10% in price.
- TWG: PM -12.8% (about 3.40 vs 3.90), PM high +9.8% (about 4.28, unchanged), $990k. HOT, row 1, the only DAY-2 RUNNER; Wed +146.8% on $270.3M (rel vol 51.6), 3 spike days. Kept fading: -3.8% at 1:23 AM, now -12.8%, about 21% in price below the early high.
- GRML: PM -3.0%, high +6.4%, $639k. HOT, row 7; Wed +23.3%, 5 spike days. Slipped from +1.6% to red.
- MSTX -31.1% ($40.8M, was -18.9%), CRWG -2.1% ($3.73M), NBIL -1.8% ($3.20M), NBIG -2.3% ($769k), USDE -10.0% ($569k): leveraged ETF or crypto-linked group, tracking underlyings rather than runner dynamics. MSTX and USDE fell further since 1:23 AM.

Moderate ($100k to $500k):
- LGHL: PM +10.8%, high +30.2% (unchanged), $456k. Watch tier, row 79; serial runner. Faded from +21.3% at 1:23 AM; about 15% off its high.
- GDHG: PM +10.3%, high +17.5%, $133k. Watch tier, row 28; 2 spike days, biggest 20d spike +1504%. New since 1:23 AM (flat then).
- SLSN: PM +7.9%, high +14.3%, $105k. Watch tier, row 88. Eased from +11.8%.
- WHLR: PM -7.3%, high +16.7%, $262k. HOT, row 3; serial runner. Went from +6.5% to red; about 21% in price off the high.
- SDEV -8.9% (high +4.8%, $390k), TDIC -8.4% (never green, $228k), DDC -10.0% (never green, $170k), INHD -7.6% ($147k, never green), CIRC -7.0% ($112k, never green), IREG -5.1% (high +7.2%, $124k): last night's movers and HOT names drifting lower.
- WFF +3.0%, SMX -1.6%, STAK +1.6%, MEDS 0.0%, BRAI -0.7%, SMCX, OKLL: quiet.

Thin movers (ignore unless volume picks up): POM -0.6% (high +21.9%, $98k, spiked and fully faded), POAS +7.1% (high +19.7%, $35k), CRVO +1.4% (high +20.8%, $5k), GOVX +11.7% ($1k). MGN still has no prints.

What changed since 1:23 AM PT:
- New movers: BIAF (+3% to +18%, $2.2M), GDHG (flat to +10%), POM (brief spike to +22%, faded).
- Kept running: LAES (+13.6% to +36.9%, new high, volume up 6x), RGTX (+13.0% to +17.3%, new high), FGL (+55% back up to +87%, high unchanged).
- Faded or reversed: LICN (new high +143%, now +61.5%, down from +92.6%), INLF (new high +59%, back to +23%), LGHL (+21% to +11%), TWG (-4% to -13%), WHLR (+6.5% to -7.3%), GRML (+1.6% to -3.0%), SDEV and TDIC further red.

Fades from the premarket high (points / price): LICN (-81.5 / 33%, $32.9M, the main one), INLF (-36 / 23%, $6.7M), WHLR (-24 / 21%), FGL (-23 / 11%), TWG (-23 / 21%, below the close), POM (-22.5 / 18%, thin), LGHL (-19 / 15%), LAES (-14 / 9%), SDEV (-14 / 13%, red), QTEX (-11.5 / 10%), BYAH (-11 / 10%). Same pattern as most mornings: the new spikes after 1:23 AM (LICN, INLF) gave most of it back within the hour; LAES and RGTX are the ones holding near highs, and both HOT Wednesday runners (TWG, BYAH) are giving back.

Calendar: Thu Dec 3, normal session, regular open 6:30 AM PT.

Where to look, not a buy signal.

## 2026-12-03 7:25 AM PT Rule A morning results

Run: triggered 7:25 AM PT (808fb5a); rule-a-logger-bot committed 13cb47e at 7:25 AM PT. The bot only added 2026-12-03 to morning_done in rule_a_state.json; signals.csv was not changed.

Results filled in this morning:
- None. All 7 live rows from Wed Dec 2 (MKDW, WXM, LBGJ, ISPC, LOOP, SXTP, SLGB) were no-trade, and there was no shadow row, so nothing was open to cover at 7:00 AM PT today.
- Late-surge (NOT counted): the 3 Dec 2 rows (MKDW, SXTP, OXBR) were all no-trade; no results to fill. Sympathy: sympathy.csv does not exist yet.

Live-only running stats: 0 of 30 signals. 50 live rows so far (Nov 23 to Dec 2), all no-trade; no win rate, mean R, worst trade or total R yet. Sample is far too small to judge against the plan (+0.10 to +0.20R expected, backtest +0.33R; after 30: below 0 = stop, 0 to +0.1R = stay at $20 risk, above +0.1R = confirmed). Nothing alarming on live: no live trades, no live stop-outs.

For reference only (not counted): pre-log 3 trades, all covered, total +7.22R. Shadow 4 trades (APUS -1.10R, SRTM +1.59R, JEM -1.10R, BYAH -1.10R), total -1.71R, mean -0.43R; unchanged since yesterday.

Fact to note: 6 live signal days (Nov 23 to Dec 2; Nov 27 was watch-only) with no qualifying live signal. No-trade reasons across the 50 live rows (a row can have more than one): late 41, price under $0.50 20, faded too far 19, AH $ volume under $250k 9.

Next live chance: today, Thu Dec 3, after the 1:00 PM PT close.

## 2026-12-03 1:22 PM PT night list

Run: triggered 1:22 PM PT (72d5e90); runner-watch-bot committed b6309d4 at 1:24 PM PT. 121 names: 12 HOT, 13 MOVER, 96 WATCH (data 2026-12-03). The summary file lists only 10 of the 12 HOT names; JEM and INLF are HOT in the CSV but cut from the summary bullets.

Scorecard, Wed Dec 2 list scored on today:
- HOT 0 of 9, MOVER 4 of 15, WATCH 2 of 95 ran +50%. Six hits in total, the most of any day so far.
- MOVER hits: LICN (open +48.9%, high +84.4%, close +58.5%), GOVX (high +51.6%, close +32.3%; second straight +50% day after the 12/01 hit), SMX (high +51.0%, close +33.5%), BIAF (open +19.7%, high +50.0% exactly, close +15.7%). All four are down 80%+ from the 1y high; SMX and BIAF are serial runners.
- WATCH hits: FGL (open +99.8%, high +179.7%, close +122.6%, the biggest), GP (high +57.0%, close +37.2%). Both serial runners, down 80%+, rel vol 0.0 to 0.1x on the list day.
- HOT results: best LAES high +42.5% (close +17.3%), BYAH high +27.1% but close -9.7%; TWG high -19.2%, close -43.8% (the Dec 2 DAY-2 RUNNER collapsed); NIVF close -16.4%, TDIC -12.0%, WHLR -9.0%; GRML, MGN, CIRC small (+1.9% to +4.7% closes).
- All-time: HOT 2 of 58 (3.4%, about 1 in 29) vs backtest about 1 in 21 (4.8%); expected about 2.8 hits, got 2. MOVER 8 of 173 (4.6%, about 1 in 22) vs backtest about 1 in 30 (3.3%); expected about 5.8, got 8, so MOVER moved from under to over backtest in one day. WATCH 16 of 662 (2.4%). HOT is now past 50 scored names but at 58 the sample is still modest; the HOT and MOVER gaps to backtest are within one to two hits.
- Fact to note: across both scored days with hits (12/01, 12/02), 0 of 7 hits came from the HOT tier; the hits came from MOVER and WATCH names with low rel vol on the list day.

HOT names tonight ($ traded today vs average):
- FGL $1.17, +122.6%, rel vol 198.6x, $200.6M (avg $5.0M), 6 spike days, AH +4.3%. DAY-2 RUNNER, about 100% off 1y high, serial runner. Last night's top hit; the only HOT name with a green AH print above +2%.
- LAES $3.53, +17.3%, rel vol 9.9x, $642.9M (avg $36.8M), 3 spike days, AH -2.8%, -36% off 1y high. HOT for the second night running; by far the most liquid name and again the only HOT name not in the down-80% bucket besides BTQ and QTEX.
- MSTX $3.19, -30.7%, rel vol 8.2x, $247.7M, 2 spike days, AH -0.6%, -95% off 1y high. HOT on volume during a large down day.
- BTQ $2.90, +5.8%, rel vol 11.3x, $100.5M, 2 spike days, AH -0.2%, -60% off 1y high. New tonight.
- LICN $2.14, +58.5%, rel vol 5.3x, $47.5M, 2 spike days, AH 0.0%. Promoted from MOVER (last night's hit).
- RGTX $4.06, +32.2%, rel vol 3.2x, $31.2M, AH -0.4%, -96%.
- BIAF $2.50, +15.7%, rel vol 3.8x, $26.5M, 5 spike days, AH +1.6%, -97%, serial runner (last night's hit; biggest 20-day spike 105%).
- QTEX $0.959, +16.8%, rel vol 6.4x, $21.3M, AH +0.1%, -75%.
- INLF $2.06, +23.4%, rel vol 2.2x, $10.5M, 9 spike days (most among HOT), AH -0.8%, serial runner. Morning entry noted a new high at +59% that faded back to +23%.
- JEM $2.02, -93.7% on the day, rel vol 2.5x, AH +1.5%, biggest 20-day spike 830%. A -93.7% day is unusual; worth checking for a reverse split, ticker event or data issue before trusting this row. JEM was a Rule A shadow trade earlier (-1.10R).
- GDHG $4.03, -3.4%, rel vol 3.3x, only $3.7M (below its $11.9M average), biggest 20-day spike 1504%.
- HUBC $0.858, -16.7%, rel vol 2.6x, $1.9M, 5 spike days, AH -0.9%, serial runner.
- Common thread: 9 of 12 HOT names are down 80%+ from the 1y high; AH moves are small (-2.8% to +4.3%), no AH spike. Every HOT name is shortable "no" and easy_to_borrow "no"; only 5 names on the whole list are shortable (QSI, TGEN, MNTK, NAUT, MRKR, all WATCH).

AH SPIKE: check Rule A: no names carry that tag tonight. In any case the Rule A entry window closed at 1:15 PM PT; the 5:25 PM PT logger run decides whether anything qualified today.

Repeats from the prior two night lists (12/01, 12/02):
- HOT tonight and HOT last night: LAES.
- HOT tonight, MOVER last night: LICN, BIAF (both +50% hits today).
- HOT tonight, MOVER on 12/01: MSTX, RGTX (WATCH on 12/02).
- HOT tonight, WATCH both prior nights: FGL, QTEX, GDHG, HUBC, INLF.
- New tonight among HOT: BTQ, JEM.
- MOVER all three nights: SMX (+50% hit today), LVWR.
- MOVER tonight and on one prior list as MOVER or HOT: PDSB, EMAT, SDEV, NBIG, NBIL, HUTG (HOT 12/01).
- Last night's HOT names now MOVER: TDIC (-12.0%), TWG (-43.8%, AH -6.4%).
- 110 of 121 names were on at least one of the two prior night lists.

DAY-2 RUNNER: FGL only (+122.6% on 198.6x rel vol, after opening +99.8%).

Where to look, not a buy signal. Rule A rules and earnings check still apply.

## 2026-12-03 5:25 PM PT Rule A evening log

Run: triggered 5:25 PM PT (3c46d72); rule-a-logger-bot committed b8195f0 at 5:26 PM PT. 12 live rows added to signals.csv; 2026-12-03 added to evening_done. No late_surge.csv rows today; sympathy.csv does not exist yet.

Qualifying Rule A signal: YES, the first live signal of the forward test.
- YMAT (J-Star Holding), phase live, status open.
- Entry: first qualifying 1-min close at 1:12 PM PT (12 min after the close), $0.5024.
- Stop: $0.628 (25% above entry); risk $0.1256 per share.
- Shares: 318 at $40 risk ($39.94 risk, about $160 notional); 159 at $20 risk ($19.97).
- Close at 1:00 PM PT $0.3899; entry was +28.9% above the close. AH $ volume $2.58M.
- Cover: 7:00 AM PT Fri Dec 4 (next trading day; not a weekend case).
- ATM flag: unknown.
- Filter margins: price $0.5024 vs the $0.50 floor (0.5% above it, the tightest margin); +28.9% vs the +10% floor; $2.58M vs $250k; 1:12 vs 1:15 PM PT cutoff (3 min to spare).
- Context: YMAT was on the 11/27, 11/30 and 12/01 night lists as a WATCH name tagged "down 80%+ from 1y high, serial runner", with shortable "no" and easy_to_borrow "no" in those rows. Whether TTP can short it at the entry was not checked by the logger.

Events before the cover (web check):
- Reverse split: a 1-for-10 reverse split is reported effective Monday, Dec 7, 2026, with a new CUSIP (G81237144) and par value $0.001 to $0.01 (FinScans, Dec 3, citing a Nasdaq Trader notice; gurufocus and moomoo/futunn headlines say the same date). That is after the 7:00 AM PT Fri Dec 4 cover, so it does not fall inside the hold. Shareholders approved the consolidation Oct 29; the company's Nov 4 release said no date was set then. No ticker change was reported.
- Earnings: none found before the cover (last interim report was a 6-K on Oct 23). Rule A skip does not apply.
- SPAC merger or name change: none found.
- Trading halt: no current halt found. Older halt items exist (a volatility pause and a "news pending" halt, dates not confirmed); nothing tied to Dec 3 or Dec 4.
- Offering: no new offering or ATM announcement found; an F-3 shelf is referenced in the Nov 4 release.

No-trade candidates: 11 of 12 rows.
- Reasons (a row can have more than one): late 9, faded too far 5, price under $0.50 4, AH $ volume under $250k 1.
- Late names (all after 1:15 PM PT): PLAG 1:35, POLA 1:45, SXTC 1:56, BDRX 2:06, DFNS 2:22, QUCY 2:27, UK 2:43, FCHL 2:53, LOOP 4:47.
- Early but failed: AIFC 1:03 (+9.1% vs +10%, AH $ vol $150k, price $0.107); RETO 1:09 (-4.9%, below the close).
- Near misses: none. No row failed exactly one filter by a small margin. The late-only rows (SXTC, BDRX, DFNS, UK, FCHL) were 41 to 98 min past the 1:15 PM PT cutoff. AIFC was +9.1% vs +10% but also failed AH $ volume and price.
- FCHL is a repeat name (pre-log covered +3.72R on Nov 18); tonight it surged +39.2% but too late.

Late-surge and sympathy (watch only, not counted): no late_surge.csv rows today; sympathy.csv not present.

Running count: 1 of 30 live signals (YMAT, open). 62 live rows so far (Nov 23 to Dec 3), 61 no-trade. Across all live rows: late 50, faded too far 24, price under $0.50 24, AH $ volume under $250k 10.

Sources: https://finscans.com/news/2026/12/03/j-star-holding-to-execute-1-for-10-reverse-stock-split-on ; https://www.gurufocus.com/news/9237705/jstar-ymat-sets-1for10-share-consolidation-pricetosales-check ; https://finviz.com/news/415561/j-star-holding-co-ltd-provides-update-on-capital-structure-authorization-and-strategic-execution-timeline

## 2026-12-04 1:22 AM PT premarket

Run: triggered 1:22 AM PT (b9f2e9e); runner-watch-bot committed the morning list (2026-12-04_0122_morning.csv, 6b71b17) within about 20 seconds. First morning check today. Checked against the newest night list, 2026-12-03_1324_night.csv (121 names, data from Thu Dec 3). Data delayed 15 minutes.

Data note: 94 of 121 names have premarket rows; 15 have $100k+ and 6 have $500k+. Same early-hour pattern as the prior two 1:2x AM PT checks (100 and 94 rows), so the overnight-session caveat on PM % figures still applies.

Meaningful movers ($500k+):
- JEM: PM +22.2% (about 2.47 vs 2.02 close), PM high +46.0% (about 2.95), PM $ volume $4.44M, the only big green mover. Night tier: HOT, row 11; Thu -93.7% on $30.9M (rel vol 2.5), 2 spike days, biggest 20d spike +830%, down 99% from 1y high, AH +1.5%. Already about 16% in price (24 points) off its premarket high: spike then fade. The -93.7% Thursday row was flagged last night as needing a check for a reverse split, ticker event or data issue; that is still unverified, so the % figures for JEM may not be comparable to the other names.
- LAES: PM -10.5% (about 3.16 vs 3.53), PM high -2.8% (about 3.43), $3.87M. HOT, row 3; Thu +17.3% on $642.9M (rel vol 9.9), 3 spike days, biggest 20d spike +50%, 36% off its 1y high (not a down-80% name), AH -2.8%. Never traded above Thursday's close premarket; HOT on both the 12/02 and 12/03 night lists, and now red early, after Thursday morning's spike to +40.5% also faded.
- MSTX -4.7% (high +1.6%, $5.37M), NBIL -15.3% ($1.56M), NBIG -14.8% ($630k), SMCX -10.5% ($509k): leveraged single-stock ETF group, tracking their underlyings, not runner dynamics. NBIL and NBIG gave back most of Thursday's +24% moves; OKLL also -9.7% (thin, $41k).

Moderate ($100k to $500k):
- BTQ: PM -6.8%, high -2.1%, $474k. HOT, row 2 (new last night); Thu +5.8% on $100.5M (rel vol 11.3). Below the close all premarket.
- RGTX: PM -13.8%, high -10.6%, $267k. HOT, row 9; Thu +32.2% on $31.2M. Giving back about 40% of Thursday's gain, in step with the ETF group.
- FGL: PM -16.2% (about 0.98 vs 1.17), PM high +6.8% (about 1.25), $217k. HOT, row 1, the only DAY-2 RUNNER; Thu +122.6% on $200.6M (rel vol 198.6), 6 spike days, serial runner, AH +4.3%. Popped above the close then dropped about 22% in price (23 points) from its premarket high, now back under $1. Day-3 fade so far, on light volume relative to Thursday.
- SMX: PM -4.8%, high -2.6%, $153k. MOVER, row 15; Thu +33.5%, 6 spike days, serial runner. Quiet, below the close.
- LICN: PM +7.9%, high +15.9%, $147k. HOT, row 6; Thu +58.5% on $47.5M, 2 spike days. Modest follow-through after yesterday's premarket double; about 7% in price off its high.
- BRAI +0.7% ($146k, Watch, row 45), QTEX -5.6% ($138k, HOT, row 5), HUTG -13.6% ($114k, MOVER, row 17): no real move up; HUTG is extending Thursday's -10.8%.
- TWG: PM +3.7%, high +14.2% (about 2.50 vs 2.19), $112k. MOVER, row 23; Thu -43.8% after Wednesday's +146.8%, 4 spike days, serial runner, AH -6.4%. Bounce attempt faded about 9% in price from its high.

Last night's other HOT names: INLF -8.2% ($30k), BIAF -1.6% ($17k), GDHG +1.7% ($4k), HUBC +2.6% ($2k). Other MOVERs: TDIC -5.4% ($26k), SDEV -3.5% ($34k), GP +2.4% ($9k), LVWR +9.0% ($2k, thin), PDSB, EMAT, CABO, STEM all under $15k.

Thin movers (ignore unless volume picks up): BFRG +11.5% ($14k), VRAX +10.4% (under $1k), LVWR +9.0% ($2k), POM -12.2% ($43k), SEGG -10.3% (under $1k, high +13.9%), RAYA high +12.1% (now +1.5%, $1k).

Fades from the premarket high: JEM (-24 points, about 16% in price, on $4.4M, the main one), FGL (-23, about 22%, now below the close), TWG (-10.5, about 9%), LICN (-8, about 7%), LAES (-8, about 8%, never green), OKLL (-9, thin), POM (-8.5, thin), SEGG (-24, thin, under $1k). Same pattern as most mornings: the one real green spike (JEM) is already giving back, the Thursday DAY-2 RUNNER FGL slipped below its close, and most of Thursday's HOT and MOVER names are red premarket.

What changed since an earlier check: none, this is the first morning check today.

Calendar: Fri Dec 4, normal session, regular open 6:30 AM PT. Open Rule A position from last night: YMAT (live, entry $0.5024, stop $0.628), cover scheduled 7:00 AM PT today; YMAT is not on the runner night list, so it has no row in this check.

Where to look, not a buy signal.

## 2026-12-04 4:08 AM PT premarket

Run: triggered 4:07 AM PT (8c819f0); runner-watch-bot committed the morning list (2026-12-04_0408_morning.csv, 4c71003) within about 20 seconds. Second morning check today; compared with the 1:22 AM PT check (2026-12-04_0122_morning.csv). Checked against the newest night list, 2026-12-03_1324_night.csv (121 names, data from Thu Dec 3). Data delayed 15 minutes.

Data note: 106 of 121 names have premarket rows (94 at 1:22); 20 have $100k+ (15 at 1:22) and 10 have $500k+ (6 at 1:22).

Meaningful movers ($500k+):
- JEM: PM +1.5% (about 2.05 vs 2.02 close), PM high +46.0% (about 2.95, unchanged since 1:22), PM $ volume $13.94M (up from $4.44M). HOT, row 11; Thu -93.7%, 2 spike days, down 99% from 1y high. About $9.5M traded since 1:22 while it slid from +22.2% to +1.5%: now about 30% in price off its premarket high, nearly back to the close. The -93.7% Thursday row is still unverified (possible reverse split, ticker event or data issue), so JEM % figures may not compare cleanly.
- VESI: PM -0.7% (about 0.870 vs 0.876 close), PM high +26.7% (about 1.11), $1.45M (from $4k at 1:22). Watch tier, row 90; Thu -6.8%, 5 spike days, serial runner, down 96% from 1y high. New mover since 1:22; spiked to +26.7% and has already given back all of it, about 22% in price off the high, now slightly red.
- FGL: PM -23.1% (about 0.90 vs 1.17), PM high +6.8% (about 1.25), $573k (from $217k). HOT, row 1, the only DAY-2 RUNNER; Thu +122.6% on $200.6M, 6 spike days, serial runner. Still sliding: -16.2% at 1:22, -23.1% now, about 28% in price off its premarket high. Day-3 fade continuing on volume now in the meaningful band.
- LICN: PM -6.5% (about 2.00 vs 2.14), PM high +15.9% (about 2.48, unchanged), $622k (from $147k). HOT, row 6; Thu +58.5%, 2 spike days. Flipped from +7.9% at 1:22 to red; about 19% in price off the high.
- LAES: PM -3.7% (about 3.40 vs 3.53), PM high now +3.1% (was -2.8% at 1:22), $11.13M. HOT, row 3; Thu +17.3% on $642.9M, 3 spike days, 36% off 1y high. Recovered from -10.5% at 1:22, briefly went green, now about 7% in price off that new high.
- BTQ -6.2% (high -2.1%, $1.18M), HOT row 2: below the close all premarket.
- Leveraged single-stock ETF group: MSTX -3.8% ($9.44M), NBIL -15.2% ($3.23M), NBIG -14.8% ($1.04M), SMCX -8.1% ($825k). Little change since 1:22; tracking underlyings, not runner dynamics.

Moderate ($100k to $500k):
- RGTX -9.1% (high -8.2%, $490k), HOT row 9: improved from -13.8%, still giving back Thursday's +32.2%.
- QTEX -6.4% ($474k), HOT row 5; SMX -6.0% ($363k), MOVER row 15: quiet, below the close.
- TWG: PM -6.8% (about 2.04 vs 2.19), high +14.2% (about 2.50, unchanged), $322k. MOVER, row 23, 4 spike days, serial runner. Was +3.7% at 1:22; bounce attempt fully faded, about 18% in price off the high.
- SXTP: PM +10.0% (about 4.12 vs 3.745), PM high +20.2% (about 4.50, new since 1:22 when the high was +8.1%), $278k (from $54k). Watch tier, row 26; Thu -3.7%, 2 spike days, down 94% from 1y high. The one list name still green by a meaningful amount, but under the $500k mark and about 8.5% in price off its high.
- BRAI 0.0% ($200k, Watch row 45), WHLR -13.1% ($157k, Watch row 51, 6 spike days), WFF -3.8% ($138k), HUTG -6.2% ($115k, MOVER row 17, improved from -13.6%): no move up.

Last night's other HOT names: INLF -8.7% ($178k), BIAF -4.8% ($38k), GDHG -3.2% ($41k), HUBC -3.3% ($8k). Other MOVERs: TDIC -9.8% ($59k), SDEV -2.0% ($61k), GP -0.6% ($22k), NBIL/NBIG covered above; LVWR, PDSB, EMAT, CABO, STEM all under $15k.

Thin movers (ignore unless volume picks up): DWTX +10.0% ($6k, the scanner's flagged thin name), BFRG +7.9% (high +11.5%, $80k), BYAH +6.1% (high +17.1%, new since 1:22, $35k), BENF +6.0% (high +13.8%, $11k), DOGZ +3.6% (high +10.3%, $18k), AMBR -15.8% ($75k), TRUG -13.3% ($43k), POM -11.0% ($55k).

What changed since the 1:22 AM PT check:
- New movers: VESI (spike to +26.7% on $1.45M, then gave it all back) and SXTP (new high +20.2%, still +10%, volume up from $54k to $278k). BYAH and BENF made new thin highs.
- Faded: JEM (+22.2% to +1.5% on $9.5M more volume), LICN (+7.9% to -6.5%), TWG (+3.7% to -6.8%), FGL (-16.2% to -23.1%).
- Kept running: none on meaningful volume. SXTP is the only name higher than at 1:22, on moderate volume. LAES, RGTX and HUTG recovered part of their early losses but stay red.

Fades from the premarket high (price terms): JEM about 30% (on $13.9M, the largest), FGL about 28%, VESI about 22%, LICN about 19%, TWG about 18%, BYAH about 9% (thin), SXTP about 8.5%, LAES about 7%. Every name that spiked premarket on real volume has faded most or all of the spike by 4:08 AM PT, consistent with the usual pattern for these stocks.

Calendar: Fri Dec 4, normal session, regular open 6:30 AM PT. Open Rule A position from last night: YMAT (entry $0.5024, stop $0.628), cover scheduled 7:00 AM PT today; not on the runner night list, no row in this check.

Where to look, not a buy signal.

## 2026-12-04 7:25 AM PT Rule A morning results

Run: triggered 7:25 AM PT (5d98ec7); rule-a-logger-bot committed 578a13c at 7:25 AM PT. The bot filled the YMAT row in signals.csv and added 2026-12-04 to morning_done and weekly_done in rule_a_state.json. The weekly stats text itself is not saved in the repo (only the weekly_done flag changed), so the weekly numbers below are computed from signals.csv.

Results filled in this morning:
- YMAT (live, signal Thu Dec 3): short 318 @ 0.5024 at 1:12 PM PT (12 min after the close, +28.9% above the 1:00 PM close of 0.3899, AH $ volume $2.58M), stop 0.628. Covered Fri Dec 4 7:00 AM PT @ 0.3847. Not stopped. +0.875R after 1% slippage per side; +$33.11 at $40 risk (about +$16.56 at $20). About +0.84R after the $1.50 commission. Price fell about 23.4% from entry to exit. ATM in place: unknown.
- Shadow: no Dec 3 shadow row, nothing to fill. Late-surge (not counted): no Dec 3 rows. Sympathy: sympathy.csv still does not exist.

Live-only running stats (forward test from Nov 23):
- Signals: 1 of 30. Win rate 100% (1 of 1). Mean R +0.88 (+0.84 after commission). Worst trade: YMAT +0.88R (the only trade). Total +0.88R, +$33.11 at $40 risk.
- 62 live rows so far (Nov 23 to Dec 3); YMAT is the first that qualified.
- Compared with the plan set in advance (realistic +0.10 to +0.20R per trade, backtest +0.33R; after 30: below 0 = stop Rule A, 0 to +0.1R = stay at $20 risk, above +0.1R = confirmed): one trade is far too small a sample to judge. Nothing alarming; no live stop-outs.

For reference only (not counted): pre-log 3 trades, all covered, total +7.22R. Shadow 4 closed (APUS -1.10R, SRTM +1.59R, JEM -1.10R, BYAH -1.10R), total -1.71R, mean -0.43R, 1 win of 4; unchanged since yesterday.

Week of Nov 30 to Dec 4 (Friday summary):
- Live: 40 rows over 4 signal days (Nov 30: 11, Dec 1: 10, Dec 2: 7, Dec 3: 12); 1 trade (YMAT, +0.88R, +$33.11 at $40), 39 rejected. Rejection reasons (a row can have several): late 32, faded too far 16, price under $0.50 13, AH $ volume under $250k 8. Tonight (Fri Dec 4) is still to come; any signal would be held over the weekend to Mon Dec 7 7:00 AM PT.
- Shadow (looser rule, not counted): 2 closed this week, both stopped overnight. JEM (Nov 30) stopped Dec 1 1:03 AM PT @ 2.5375, -1.10R, -$44.65 at $40. BYAH (Dec 1) stopped Dec 2 1:04 AM PT @ 1.9376, -1.10R, -$45.00 at $40. Week total -2.20R. JEM's row is from 9.7% above the close (just under the 10% live cut) and BYAH's from 19 min after the close (outside the live 15 min window).
- Late-surge (watch only): 3 rows on Dec 2 (MKDW, SXTP, OXBR), all no trade. Sympathy: no file yet.
- Ops: every evening and morning run this week saved; no missed runs.

## 2026-12-04 5:25 PM PT Rule A evening log (backfilled Sat Dec 5)

Run: the scheduled 5:25 PM PT run (and the 1:22 PM PT night list) failed on Fri Dec 4 because the Claude usage limit was reached; GitHub's own schedule did not fire either. Backfilled Sat Dec 5 9:17 AM PT with workflow_dispatch (mode evening, date 2026-12-04); rule-a-logger-bot committed ea021de. The Dec 3 night list was not re-run, so Monday's scorecard will score the 12/03 list against Monday's bars (treat that line as unreliable).

Qualifying Rule A signal: YES, live.
- NTH (Nth Cycle Holdings), entry 1:14 PM PT at $35.00, +233.3% above the 1:00 PM close of $10.50, AH $ volume $1.25M, stop $43.75, 4 shares at $40 risk.
- Weekend case: covered Fri 4:59 PM PT at $12.80. R +2.51, +$85.39 at $40 risk.
- Context: NTH began trading after its SPAC merger with Kensington Capital Acquisition Corp.; the after-hours prints match public post-market quotes ($12.80 last). A newly listed de-SPAC is very unlikely to have shares to borrow at TTP; the $20 price cap is applied to the close ($10.50), not the $35 entry, consistent with the backtest.

No-trade: 15 rows (late, faded too far, price under $0.50, AH $ volume). No near misses.

Running count: 2 of 30 live signals (YMAT +0.88R, NTH +2.51R).

## 2026-12-07 1:22 AM PT premarket

Run: triggered 1:22 AM PT (15f4ad2); runner-watch-bot committed the morning list (2026-12-07_0122_morning.csv, 01bf82f) within about 20 seconds. First morning check today. Checked against the newest night list, 2026-12-03_1324_night.csv (121 names, data from Thu Dec 3). Data delayed 15 minutes, so this covers only about the first 7 minutes of premarket.

Stale-list caveat: the Fri Dec 4 night list did not run (usage limit, see the Dec 4 evening entry) and was not backfilled, so the scanner measured PM % against the Thu Dec 3 close. Every PM % below includes Friday's full session plus today's premarket; it is not a move from Friday's close. Friday closes are not in the repo, so moves "since Friday" cannot be separated out here. Big red numbers on the leveraged ETFs and many small caps are probably mostly Friday moves.

Data note: 69 of 121 names have premarket rows; 5 have $100k+, and all 5 are $500k+. Fewer rows than the 94 to 106 seen on the Dec 3 and Dec 4 early checks.

Meaningful movers ($500k+):
- TWG: PM +54.8% (about 3.39 vs 2.19 Thu close), PM high +69.9% (about 3.72), PM $ volume $3.18M, the largest by far and the only big green mover. Night tier: MOVER, row 23; Thu -43.8% after Wed +146.8%, 4 spike days, serial runner, biggest 20d spike +196%, down 100% (rounded) from 1y high, AH -6.4%. Not tagged DAY-2 RUNNER (that tag was from Thursday's data). Already about 9% in price off its premarket high. Friday premarket it faded from +14.2% to -6.8% by 4:08 AM PT; how much of today's +54.8% came Friday versus this morning is unknown.
- LAES: PM +5.4% (about 3.72 vs 3.53), high +7.6% (about 3.80), $628k. HOT, row 3; Thu +17.3% on $642.9M (rel vol 9.9), 3 spike days, 36% off 1y high (not a down-80% name). Quiet green, about 2% off the high.
- JEM: PM -35.6% (about 1.30 vs 2.02), high -16.3% (about 1.69), $530k. HOT, row 11; Thu -93.7%, 2 spike days, down 99% from 1y high. Never near Thursday's close; about 23% in price off its premarket high already. The -93.7% Thursday row (possible reverse split or data issue) is still unverified, so JEM % figures may not compare cleanly.
- MSTX: PM -10.7%, high -10.0%, $516k. HOT, row 4; leveraged single-stock ETF, tracks its underlying, not runner dynamics. NBIL -25.7% and NBIG -25.4% (both under $20k) and SMCX -13.6% (no volume yet) are the same group; their drops are likely mostly Friday.
- WFF: PM +1.9% (about 1.07 vs 1.05), high +13.3% (about 1.19), $508k. Watch tier, row 38; Thu +5.0%, 8 spike days, serial runner, down 100% from 1y high, AH -3.8%. Spiked to +13% and gave nearly all of it back, about 10% in price off the high.

Moderate ($100k to $500k): none.

Last night's (Thursday's) HOT names: FGL, the only DAY-2 RUNNER (row 1; Thu +122.6% on $200.6M, 6 spike days), PM +29.1% (about 1.51), high +35.9% (about 1.59), but only $20k, so thin; it had faded to about 0.90 by 4:08 AM PT Friday, so most of this gap is Friday's session or later. BTQ -6.9% ($60k), LICN +2.3% ($57k), QTEX -3.1% ($16k), RGTX -14.0% ($5k), BIAF -18.7% (under $1k); GDHG, HUBC, INLF no rows yet. Other MOVERs: NBIL, NBIG covered above; SMX -17.2% ($5k), GP -13.9%, CABO +18.2% (both under $1k); TDIC, SDEV, PDSB, STEM, HUTG, EMAT, LVWR no meaningful volume.

Thin movers (ignore unless volume picks up): SPWR +47.4% (high +63.8%, about 3.42 vs 2.32, $16k, watch row 30), ELPW +15.9% (high +19.3%, $11k, 5 spike days), HIHO +7.7% (high +13.2%, $5k), CABO +18.2% ($0k). IREG shows +1060% (about 9.58 vs 0.83) on $2k: almost certainly a reverse split or data issue, not a real move. Large red prints on near-zero volume (NXAT -53.5%, CIRC -27.0%, VRAX -26.9%, TRUG -25.4%, CODX -22.7%, WHLR -20.5%) may also be Friday moves or splits; unverified.

Fades from the premarket high (price terms): JEM about 23% (on $530k), WFF about 10% (on $508k), SPWR about 10% (thin), TWG about 9% (on $3.18M), HIHO about 5% (thin), FGL about 5% (thin), LAES about 2%. Seven minutes in, the two real spikes (TWG, WFF) are already off their highs; WFF has given back almost the whole spike.

What changed since an earlier check: none, this is the first morning check today.

Calendar: Mon Dec 7, normal session, regular open 6:30 AM PT. Rule A: Friday's NTH signal was logged as covered Fri 4:59 PM PT (weekend case), so no open Rule A position is recorded for this morning. Because the Friday night list is missing, today's scorecard line for the 12/03 list will be unreliable (noted Dec 5).

Where to look, not a buy signal.

## 2026-12-07 4:08 AM PT premarket

Run: triggered 4:08 AM PT (71b4281); runner-watch-bot committed the morning list (2026-12-07_0408_morning.csv, c5ddb75) about 10 seconds later. Second morning check today, compared with the 1:22 AM PT check. Checked against the newest night list, 2026-12-03_1324_night.csv (121 names, data from Thu Dec 3). Data delayed 15 minutes, so this covers premarket to about 3:53 AM PT.

Stale-list caveat (same as 1:22): no Fri Dec 4 night list, so every PM % is measured from the Thu Dec 3 close and includes Friday's session. Where a name had a 1:22 print on $0 to $1k volume, that print is probably close to Friday's last trade, which gives a rough read on what moved this morning.

Data note: 105 of 121 names have premarket rows (69 at 1:22); 17 have $100k+, 8 have $500k+ (5 and 5 at 1:22).

Meaningful movers ($500k+):
- TWG: PM +39.3% (about 3.05 vs 2.19 Thu close), high +69.9% (about 3.72, unchanged since 1:22, so the high was set in the first minutes), $14.27M, the largest by far. MOVER, row 23; Thu -43.8% after Wed +146.8%, 4 spike days, serial runner, AH -6.4%. Faded from +54.8% (about 3.39) at 1:22 to +39.3% now; about 18% in price off the premarket high on heavy volume. A clear spike-and-fade so far.
- WFF: PM +4.7% (about 1.10 vs 1.05), high +22.9% (about 1.29, new high since 1:22, was +13.3%), $9.15M (was $508k). Watch tier, row 38; Thu +5.0%, 8 spike days, serial runner. Made a second, bigger spike after 1:22 and again gave most of it back; about 15% in price off the high.
- POAS: PM +74.7% (about 2.76 vs 1.58), high +76.6% (about 2.79), $9.02M. NEW since 1:22 (then -6.9% on $0k, likely Friday's last print near 1.47). Watch tier, row 112 of 121; 4 spike days, serial runner, down 80%+ from 1y high. Holding within about 1% of its high, the strongest-held move on the list. If the 1:22 print was Friday's close, today's move is roughly +88% from Friday.
- LAES: PM +9.9% (about 3.88 vs 3.53), high +11.3% (about 3.93), $8.85M (was $628k). HOT, row 3; Thu +17.3% on $642.9M (rel vol 9.9), 3 spike days, only 36% off its 1y high (not a down-80% name). Kept grinding up from +5.4% at 1:22; about 1% off the high.
- JEM: PM -32.7% (about 1.36 vs 2.02), high -16.3% (unchanged), $5.0M. HOT, row 11; Thu -93.7% (possible split or data issue, still unverified). Slightly up from -35.6% at 1:22; still about 20% under the early high.
- MSTX: PM -16.0%, high -9.4%, $2.75M. HOT, row 4; leveraged single-stock ETF, tracks its underlying. Weaker than 1:22 (-10.7%).
- NBIL: PM -26.2%, $782k. MOVER, row 21; leveraged ETF, same as 1:22, now with volume.
- BTQ: PM -5.9%, high -3.1%, $569k. HOT, row 2; little change from 1:22 (-6.9%).

Moderate ($100k to $500k):
- NBIG -25.4% ($401k), SMCX -14.3% ($133k), OKLL -27.3% ($100k): leveraged ETFs, flat versus 1:22; likely Friday moves.
- LICN: PM -8.9%, high +4.7% (about 2.24), $397k. HOT, row 6. Was +2.3% at 1:22; faded about 13% in price from the high.
- NIVF: PM -27.0% (about 0.57 vs 0.785), high +11.6% (about 0.88), $360k. NEW volume since 1:22 (then -16.0% on $2k). Watch, row 48; 6 spike days, serial runner. Spiked above the Thu close and then dropped about 35% from the high, the biggest fade on the list.
- RGTX -14.1% ($198k, HOT row 9) and QTEX -7.4% ($195k, HOT row 5): red and near their lows, little change.
- FGL: PM +37.6% (about 1.61 vs 1.17), high +38.5% (about 1.62, new high, was +35.9%), $186k (was $20k). HOT, row 1, the only DAY-2 RUNNER; Thu +122.6% on $200.6M, 6 spike days. Kept running since 1:22 and sits at its high, but volume is still only moderate. Most of the gap from Thursday is likely Friday's session (it was about 0.90 at 4:08 AM PT Friday).
- ELPW: PM +12.1% (about 0.87), high +19.3% (about 0.93, unchanged), $123k. Watch row 76, 5 spike days. Slipped from +15.9% at 1:22; about 6% off the high.

Thin movers (ignore unless volume picks up): SPWR +46.1% (high +63.8%, $92k, about 11% off the high), NAUT +2.1% ($88k), IREG +1026% ($57k) and ONDG +1679% ($9k, new) are almost certainly reverse splits or data issues, CABO +21.5% ($4k), IVVD +9.4% ($33k), DOGZ +7.8% ($1k). Large red prints on small volume (NXAT -55.1%, CIRC -25.1%, VRAX -26.3%, TRUG -25.4%, WHLR -24.2%, UFG -22.8%, CODX -22.1%, HUBC -21.5%) are unchanged in character from 1:22; likely Friday moves or splits, unverified.

Other HOT names: BIAF -12.4% ($12k), GDHG -11.2% ($12k), INLF -11.1% ($33k), HUBC -21.5% ($7k); none meaningful.

What changed since 1:22 AM PT:
- New movers: POAS (from flat to +74.7% on $9.0M), NIVF (spike to +11.6% then -27.0% on $360k). WFF's volume jumped from $508k to $9.15M on a second spike.
- Kept running: LAES (+5.4% to +9.9%, $8.85M), FGL (+29.1% to +37.6%, new high, $186k), POAS.
- Faded: TWG (+54.8% to +39.3%, high unchanged), WFF (new high +22.9%, back to +4.7%), LICN (+2.3% to -8.9%), ELPW (+15.9% to +12.1%). MSTX weaker (-10.7% to -16.0%).

Fades from the premarket high (price terms): NIVF about 35% ($360k), JEM about 20% ($5.0M, high was below the Thu close), TWG about 18% ($14.27M), WFF about 15% ($9.15M), LICN about 13% ($397k), SPWR about 11% (thin), MSTX about 7%, ELPW about 6%. Holding near highs: POAS about 1%, LAES about 1%, FGL under 1%. The pattern holds for the two earliest spikes (TWG, WFF): both faded hard on real volume; the three names near their highs (POAS, LAES, FGL) still have about 2.5 hours to the open.

Calendar: Mon Dec 7, normal session, regular open 6:30 AM PT. No open Rule A position recorded for this morning. Today's scorecard line for the 12/03 list will be unreliable (no Friday night list).

Where to look, not a buy signal.

## 2026-12-07 7:25 AM PT Rule A morning results

Run: triggered 7:25 AM PT (63d6988); rule-a-logger-bot committed b913283 at 7:26 AM PT. The bot only added 2026-12-07 to morning_done in rule_a_state.json; signals.csv, late_surge.csv were unchanged.

Results filled in this morning: none. No Rule A position was open over the weekend: Friday's only live signal, NTH, was already logged as covered Fri Dec 4 4:59 PM PT @ 12.80 (+2.51R, +$85.39 at $40 risk, about +$42.70 at $20) in the backfilled Friday evening log. No shadow rows from Fri Dec 4. Late-surge (not counted): no new rows since Dec 2. Sympathy: sympathy.csv still does not exist.

Live-only running stats (forward test from Nov 23):
- Signals: 2 of 30. Win rate 100% (2 of 2). Mean R +1.69. Worst trade: YMAT +0.88R. Total +3.38R, +$118.50 at $40 risk (about +$59.25 at $20).
- Trades: YMAT (Dec 3) +0.875R, +$33.11; NTH (Dec 4) +2.508R, +$85.39.
- Caveat on NTH: newly listed de-SPAC, very unlikely to have been borrowable at TTP, and the cover was a Friday 4:59 PM PT weekend-case exit rather than the normal next-morning 7:00 AM PT cover. Without NTH the live record is 1 trade, +0.88R.
- Compared with the plan set in advance (realistic +0.10 to +0.20R per trade, backtest +0.33R; after 30: below 0 = stop Rule A, 0 to +0.1R = stay at $20 risk, above +0.1R = confirmed): 2 signals is far too small a sample to judge. Nothing alarming; no live stop-outs.

For reference only (not counted): pre-log 3 trades, all covered, total +7.22R. Shadow 4 closed (APUS -1.10R, SRTM +1.59R, JEM -1.10R, BYAH -1.10R), total -1.71R, mean -0.43R; unchanged.

## 2026-12-07 1:22 PM PT night list

Run: triggered 1:22 PM PT (24582af); runner-watch-bot committed the list at 1:23 PM PT (965d483), about 80 seconds. File: watchlists/2026-12-07_1323_night.csv, 129 names (7 HOT, 17 MOVER, 105 WATCH), data 2026-12-07. Previous lists compared: 2026-12-03_1324_night.csv (Thu) and 2026-12-02_1324_night.csv (Wed). There is no Friday Dec 4 night list.

Scorecard, Thu Dec 3 list scored on Mon Dec 7 (+50% intraday high counts as a hit):
- Caveat: with no Friday list, these percentages run from the Thursday close to Monday, so they span two sessions (Friday and today).
- HOT 0/12 today; all-time 2/70 (about 1 in 35; backtest about 1 in 21, about 3.3 expected). Every Dec 3 HOT name closed red except LAES (high +12.7%, close +5.4%); JEM was worst (close -43.1%). 70 scored HOT names now clears 50, so the tier is past the small-sample stage, but it is running below the backtest rate.
- MOVER 1/13 today (TWG, high +54.3%, close +1.8%); all-time 9/186 (about 1 in 21; backtest about 1 in 30), ahead of expectation.
- WATCH 7/96 today; all-time 23/758 (3.0%). Hits: CIFG (high +4122%, close +4088%), ONDG (+1640% / +1530%), IREG (+980% / +864%), WFF (+170.5% / +10.5%), POAS (+81.0% / +32.3%), SPWR (+77.2% / +54.3%), STAK (+72.5% / -20.4%). CIFG, ONDG and IREG moves of that size are almost certainly reverse splits or data issues (the morning journal flagged IREG and ONDG as such), so the true WATCH count is likely 4 of 96.
- Three of tonight's HOT names (WFF, POAS, TWG) were scorecard hits from the Dec 3 list, all from below the HOT tier.

HOT names tonight:
- WFF $1.16, +62.2%, rel vol 66.1x (the highest on the list), $186.6M traded vs a $2.6M average, 8 spike days in 60, about 100% below its 1y high, AH +2.2%. Was WATCH on Dec 2 and Dec 3; ran +170% intraday from Thursday's close before settling.
- POAS $2.09, +43.2%, rel vol 6.8x, $103.3M traded, 4 spike days, biggest 20d spike +522%, down 98% from 1y high, AH +0.5%. MOVER on Dec 2 (-23.8%), WATCH on Dec 3; premarket it was near its high at about +75%, so it gave back much of that in the session.
- YMAT $4.16, -7.1%, rel vol 6.6x, $10.3M traded, 8 spike days, down 97% from 1y high, AH -0.2%. It was $0.70 on the Dec 2 list, so a reverse split is likely (unverified). It is the same ticker as the Dec 3 live Rule A trade (+0.88R).
- TWG $2.23, +31.2%, rel vol 4.5x, $53.2M traded, 4 spike days, biggest 20d spike +196%, about 100% below its 1y high, AH +0.4%. HOT on Dec 2 (+146.8%), MOVER on Dec 3 (-43.8%), HOT again: its third straight night on the list, alternating spike and crash.
- XTND $2.45, +33.2%, rel vol 3.5x, $16.8M traded, 2 spike days, down 86% from 1y high, AH -0.8%. WATCH the prior two nights ($1.67, then $1.83); a steady climb, now a volume day.
- ABTS $1.64, -10.6%, rel vol 3.1x, $4.2M traded, 2 spike days, down 99% from 1y high, AH +39.0% (about $2.28 at the time of the scan). New to the list. See the AH note below.
- LAES $3.72, +10.4%, rel vol 2.1x, $235.8M traded (largest dollar volume on the list), 4 spike days, only 32% off its 1y high (the only HOT name not down 80%+), AH 0.0%. HOT for the third night in a row ($3.01, $3.53, $3.72); a slow grind higher rather than a spike.
- Common traits: 6 of 7 HOT names are down 80%+ from the 1y high, 4 are tagged serial runner. None show shortable or easy to borrow at Alpaca; only 4 names on the whole list do (NAUT, QSI, TGEN, MRKR), so TTP locate availability stays the deciding check for any short idea.

AH SPIKE (check Rule A): ABTS, AH +39.0% on a red regular session (-10.6%). The Rule A entry window closed at 1:15 PM PT, so this list cannot decide it; the 5:25 PM PT logger run decides whether ABTS qualified. Other AH moves of note: LABT -14.6% (MOVER, +23.0% today), RAYA +10.1% (MOVER, +22.6% today, on only $1.4M traded).

Repeats and day-2:
- 113 of 129 names were also on the Dec 2 or Dec 3 list; the WATCH universe is mostly the same serial-runner pool each night.
- HOT repeats: LAES (HOT all three nights), TWG (HOT, MOVER, HOT), WFF, POAS, XTND (all moved up from WATCH), YMAT (WATCH Dec 2). ABTS is the only new HOT name.
- MOVER repeats from the Dec 3 list: CABO, NBIL, NBIG, SMX (SMX is a MOVER for the third night running), plus FGL, which dropped from HOT (Dec 3, +122.6%) to MOVER tonight at -54.3%, a full round trip from Thursday's spike. GOVX (MOVER Dec 2, +43.5%) is back as a MOVER at -51.1%. NBIL, NBIG, SMCX, OKLL are leveraged single-stock ETFs, so their moves track an underlying.
- DAY-2 RUNNER: none tagged tonight.

Where to look, not a buy signal. Rule A rules and earnings check still apply.

## 2026-12-07 5:25 PM PT Rule A evening log

Run: triggered 5:25 PM PT (4c21492); rule-a-logger-bot committed at 5:26 PM PT (f7d3d5e). 2026-12-07 added to evening_done. 12 new signals.csv rows (11 live, 1 shadow) and 1 late_surge.csv row. sympathy.csv still does not exist.

Qualifying Rule A signal: NO. None of the 11 live candidates met all filters, so nothing to cover tomorrow at 7:00 AM PT.

Shadow (not counted): ABTS (Abits Group), first candle 1:26 PM PT at $1.90, 15.9% above the 1:00 PM close of $1.64, AH $ volume $5.86M, stop $2.375, 84 shares at $40 risk (42 at $20). Status open; ATM flag unknown. It failed only the time filter (26 min after the close, 11 min past the 1:15 PM PT cutoff). This is the AH spike flagged on tonight's 1:22 PM PT night list (AH +39%).
- Catalyst check before the 7:00 AM PT Dec 8 cover: Abits Group announced on Dec 3 a 1-for-22 share consolidation that took effect at the open today, Mon Dec 7. Same ticker (ABTS), new CUSIP G6S34K121, fractional shares rounded up to the next whole share, stated purpose the Nasdaq $1 minimum bid rule. So the split already happened before the signal; nothing takes effect between the signal and the cover. Today's $1.64 close and the AH prints are on the post-split basis; if any data source mixes pre-split and post-split prices, the shadow result could be off.
- Earnings: none found before the cover (last reported: H1 2026 results in October). Trading halt: none found. SPAC merger or ticker change: none.
- No news found for today's AH move itself. The "jumped 48% after hours" headline in search results is from April 2026 (FY2025 results), not today.

No-trade candidates (11 live): RAYA, BFLR, JYD, ZCMD, MTEN, FGL, LNKS, WBUY, EDBL, FFAI, PLAG.
- Every one was late (first qualifying candle 18 to 135 min after the close). Also: faded too far 6, price under $0.50 6, AH $ volume under $250k 2.
- Failed only the time filter: FGL (1:41 PM PT, $1.18, +33.7% above the $0.88 close, $2.0M AH $ volume), 26 min past the cutoff; not a small margin.
- Closest on time: RAYA at 1:18 PM PT (3 min past the cutoff), but it was only +1.6% above the close (needs +10%), so it fails two filters.
- Near misses (one filter, small margin): none.

Late-surge (watch only, not counted): RAYA, 12:30 PM price $0.4918, 1:00 PM close $0.571 (+16.1% surge into the close), entry 1:18 PM PT at $0.5802 (+18.0% above the 12:30 price), AH $ volume $1.42M, stop $0.7253, price 1 min later $0.59. Status open. Search turned up no news for RAYA today.

Sympathy (watch only): no file, no rows.

Running count: 2 of 30 live signals, unchanged (YMAT +0.88R, NTH +2.51R). 89 live rows since Nov 23, 87 no-trade. Across all live rows: late 73, faded too far 44, price under $0.50 34, AH $ volume under $250k 16.

Sources: [financialcontent, ABTS share consolidation Dec 3 2026](https://www.financialcontent.com/article/accwirecq-2026-12-3-abits-group-announces-share-consolidation); [Finviz, same release](https://finviz.com/news/429881/abits-group-announces-share-consolidation); [Tiger/Benzinga, April 2026 AH jump](https://www-web.itiger.com/news/2631060605).

## 2026-12-08 1:22 AM PT premarket

Run: triggered 1:22 AM PT (c7cc6c7); runner-watch-bot committed the morning list (2026-12-08_0122_morning.csv, 9c9b106) within about 20 seconds. First morning check today. Checked against the newest night list, 2026-12-07_1323_night.csv (129 names, data from Mon Dec 7), so PM % is measured from Monday's close. Data delayed 15 minutes, so this covers only about the first 7 minutes of premarket.

Data note: 65 of 129 names have premarket rows; 5 have $100k+, 2 have $500k+.

Meaningful movers ($500k+):
- TWG: PM +37.7% (about 3.07 vs 2.23 Mon close), PM high +48.9% (about 3.32), $2.48M, the largest. HOT, row 4; Mon +31.2% on $53.2M (rel vol 4.5), 4 spike days, serial runner, biggest 20d spike +196%, about 100% below its 1y high, AH +0.4%. Not tagged DAY-2 RUNNER on last night's list, but this is a second straight up move after Monday's HOT day (list history: HOT Dec 2 +146.8%, MOVER Dec 3 -43.8%, HOT Dec 7). About 7.5% in price off its premarket high already. Same setup as yesterday morning: Mon 1:22 AM it was +54.8% and had faded to +39.3% (about 18% off the high) by 4:08 AM, then still closed +31.2%.
- LGHL: PM +42.9% (about 1.02 vs 0.714), high +68.1% (about 1.20), $1.37M. Watch tier, row 110 (near the bottom); Mon -14.8% on only $111k (rel vol 0.0), 6 spike days, serial runner, biggest 20d spike +67%, about 100% below its 1y high. A fresh spike from a quiet name, not a continuation. Already about 15% in price off its premarket high, the largest fade among real movers. Catalyst not checked in this run.

Moderate ($100k to $500k):
- WFF: PM -9.5% (about 1.05 vs 1.16), high +2.6% (about 1.19), $476k, close to the meaningful line. HOT, row 1; Mon +62.2% on $186.6M (rel vol 66.1, the biggest volume day on the list), 8 spike days, serial runner, AH +2.2%. Opened slightly green and slid about 12% in price off the premarket high; the day after the spike is red so far.
- MSTX: PM 0.0%, high +1.1%, $385k. Watch tier, row 30; leveraged single-stock ETF, tracks its underlying.
- LAES: PM +1.1% (about 3.76), high +2.4% (about 3.81), $261k. HOT, row 7; Mon +10.4% on $235.8M, 4 spike days, only 32% off its 1y high. Quiet, about 1% off the high, continuing the slow grind (HOT three nights running).

Other HOT names: POAS (row 2, Mon +43.2%) PM +9.1%, high +10.0%, $26k; YMAT (row 3) +5.3%, high +7.7%, $71k; ABTS (row 6) -26.2% (about 1.21 vs 1.64 close), high -23.8%, only $9k; XTND -1.6% ($1k). All thin. ABTS context: Monday's AH spike was logged as a Rule A shadow (entry $1.90, stop $2.375, cover 7:00 AM PT today); its thin premarket prints sit well below both the close and the shadow entry.
MOVERs: NBIL +9.8% ($86k) and NBIG +10.1% ($4k), leveraged ETFs, rebounding after Monday's -15.6% and -16.0%; CRWG +11.3% ($1k); FGL +7.6% ($26k) after Monday's -54.3%; OKLL +6.5% ($10k); EVRL +7.2% ($8k); RAYA -8.9% ($16k), giving back Monday's +10.1% AH move; STAK -3.9%, FISN -3.4%, GOVX -6.4%, EHGO -1.1%, SKYA +4.1%, all under $20k. LABT, CABO, SMCX, SMX no rows yet.

Thin movers (ignore unless volume picks up): STEM +25.0% (high +27.7%, $11k, row 39, Mon -28.7%), RCT +16.3% (high +22.5%, $8k, row 118, no Monday volume), BIAF +12.6% ($3k), DWTX +11.0% (under $1k), JEM +3.5% ($71k).

Fades from the premarket high (price terms): LGHL about 15% (on $1.37M), WFF about 12% (on $476k), TWG about 7.5% (on $2.48M), RCT about 5% (thin), QXL and ABTS about 3% (thin), YMAT about 2%, LAES and MSTX about 1%. Seven minutes in, all three real spikes or tests (LGHL, TWG, WFF) are already off their highs; the pattern of early spikes fading holds again.

What changed since an earlier check: none, this is the first morning check today.

Calendar: Tue Dec 8, normal session, regular open 6:30 AM PT. Rule A: Monday's evening log had no qualifying live signal, so no live cover this morning; the ABTS shadow cover is at 7:00 AM PT.

Where to look, not a buy signal.

## 2026-12-08 4:07 AM PT premarket

Run: triggered 4:08 AM PT (a7852fb); runner-watch-bot committed the morning list (2026-12-08_0407_morning.csv, 062c1ee) within about 20 seconds. Second morning check today; compared with the 1:22 AM PT check (2026-12-08_0122_morning.csv). Checked against the newest night list, 2026-12-07_1323_night.csv (129 names, Mon Dec 7 data), so PM % is from Monday's close. Data delayed 15 minutes, so this covers premarket to about 3:52 AM PT.

Data note: 114 of 129 names now have premarket rows (65 at 1:22 AM); 21 have $100k+, 12 have $500k+ (2 at 1:22 AM). Prices below are derived from the close and the PM %; "off high" is in price terms.

Meaningful movers ($500k+), by $ volume:
- TWG: PM +33.6% (about 2.98 vs 2.23), high still +48.9% (about 3.32, set before 1:22 AM), $11.6M, by far the most active. HOT, row 4; Mon +31.2% on $53.2M, 4 spike days, serial runner. About 10% off its premarket high (7.5% at 1:22 AM). Holding most of the gap but drifting lower, no new high in nearly 3 hours.
- LGHL: PM +22.5% (about 0.875 vs 0.714), high +68.1% (about 1.20, unchanged), $6.48M. Watch tier, row 110; Mon -14.8% on $111k, 6 spike days; last real spike Nov 24 (+41.7%, HOT). Now about 27% off the high (15% at 1:22 AM); gave back roughly two thirds of the gap's peak gain. Biggest fade among the early movers.
- MSTX: PM +1.2%, $3.37M. Watch tier, row 30. Leveraged single-stock ETF; volume, not a runner move.
- CIGL (new since 1:22 AM, no rows then): PM +1.3% (about 3.93 vs 3.88), high +69.3% (about 6.57), $3.16M. Watch tier, row 55; Mon -41.9% on $740k, 7 spike days, serial runner. Spiked and round-tripped almost all of it, about 40% off the high.
- POAS: PM +1.4% (about 2.12 vs 2.09), high +28.2% (about 2.68, new; was +10.0% at 1:22 AM), $3.01M (was $26k). HOT, row 2; Mon +43.2% on $103.3M (rel vol 6.8), 4 spike days. Day 2 after the HOT day: spiked after 1:22 AM, then faded about 21% off the high back to roughly flat.
- LAES: PM -0.3%, high +2.4% (unchanged), $2.70M. HOT, row 7. Flat; the slow grind paused.
- WFF: PM -7.8% (about 1.07 vs 1.16), high +2.6% (unchanged), $2.54M. HOT, row 1; Mon +62.2% on $186.6M, 8 spike days. Day after the spike still red, about 10% off the early high; slightly better than -9.5% at 1:22 AM.
- NBIL: PM +5.5%, high +10.5%, $1.33M. MOVER, row 17, leveraged ETF; rebound fading (was +9.8% at 1:22 AM).
- HUBC (new): PM -7.8% (about 0.61 vs 0.661), high +58.8% (about 1.05), $1.22M. Watch tier, row 59; Mon -7.2% on $170k, 5 spike days (last HOT Dec 3). Spiked and fully reversed below Monday's close, about 42% off the high, the deepest fade on the list.
- SMX (no rows at 1:22 AM): PM +12.8% (about 3.09 vs 2.74), high +26.6% (about 3.47), $799k. MOVER, row 24; Mon -21.0% on only $1.24M, 7 spike days; ran Dec 1 to Dec 3 (+53%, +12%, +34%, closing 4.66) and has since dropped to 2.74. About 11% off the high.
- JEM: PM -4.3%, high +5.2%, $789k. Watch tier, row 29; was +3.5% at 1:22 AM, now red.
- FGL: PM +17.8% (about 1.04 vs 0.883), high +40.5% (about 1.24; was +8.1% at 1:22 AM), $728k (was $26k). MOVER, row 22; Mon -54.3% after its Dec 3 DAY-2 RUNNER day (+122.6% on $200.6M). Bounce attempt that is about 16% off its high.
- CRWG: PM +6.9%, high +11.3%, $664k. MOVER, row 15; was +11.3% at 1:22 AM, slipping.

Moderate ($100k to $500k): QXL -8.2% ($282k), YMAT -3.1% (high +7.7%, $242k; HOT row 3, was +5.3% at 1:22 AM, now red and 10% off the high), BTQ +1.6% ($183k), EVRL +4.5% (high +12.6%, $182k), SMCX +1.1% ($169k), VWAV -15.3% ($151k, about 16% off a flat high), MEDS +0.8% ($132k), QTEX -4.2% ($112k).

Other HOT names: XTND +2.0% ($88k, thin). ABTS -26.2% (about 1.21), high -23.8%, $85k (was $9k); still below both Monday's 1.64 close and the Rule A shadow entry of $1.90 (stop $2.375, shadow cover 7:00 AM PT).

Thin movers (ignore unless volume picks up): STEM +24.1% ($73k, was +25.0%), AMBR +12.7% ($6k), GP +3.3% with high +20.7% ($7k), RCT +1.2% (was +16.3% at 1:22 AM, high +22.5%, $14k).

DAY-2 RUNNER: none tagged on last night's list. Second-day names after Monday HOT days: TWG (holding +33.6%), POAS (spiked to +28% then flat), WFF (red), XTND (flat, thin). FGL is on its third session after a DAY-2 RUNNER tag (Dec 3).

What changed since 1:22 AM PT:
- New movers: CIGL, HUBC, SMX (no meaningful rows at 1:22 AM), plus POAS and FGL, which went from thin to $700k+ with new, higher premarket highs.
- Faded from the high: LGHL (15% off the high to 27%), TWG (7.5% to 10%), and every new spike (CIGL 40%, HUBC 42%, POAS 21%, FGL 16%, SMX 11%). RCT gave back its thin +16% move; YMAT and JEM turned red.
- Kept running: none. No name set a new premarket high and held near it; the closest are NBIL, CRWG and LAES, all within about 5% of their highs but on small moves.

Fades: 7 of the 7 names that spiked 25%+ intraday premarket (TWG, LGHL, CIGL, POAS, HUBC, SMX, FGL) are now 10% to 42% off their premarket highs; two (CIGL, HUBC) are back at or below Monday's close. Spikes fading remains the dominant pattern this morning.

Calendar: Tue Dec 8, normal session, regular open 6:30 AM PT. Rule A: no live cover this morning; ABTS shadow cover at 7:00 AM PT.

Where to look, not a buy signal.

## 2026-12-08 7:25 AM PT Rule A morning results

Run: triggered 7:25 AM PT (f1fd470); rule-a-logger-bot committed 9ec2b4f at 7:25 AM PT, within about 20 seconds. The bot filled in the ABTS shadow row in signals.csv and the RAYA row in late_surge.csv, and added 2026-12-08 to morning_done in rule_a_state.json.

Results filled in this morning (none counted toward the 30-signal forward test):
- ABTS (shadow, Dec 7, not counted; shadowed because the signal came 26 min after the close): short 84 @ 1.90 (1:26 PM PT), stop 2.375. Covered Tue Dec 8 7:01 AM PT @ 1.11. +1.616R, +$62.33 at $40 risk (about +$31.17 at $20). ATM status unknown. Matches the premarket read (ABTS trading about 1.21, below Monday's 1.64 close and the 1.90 entry).
- RAYA (late-surge, Dec 7, watch-only, not counted): entry 0.5802 (1:18 PM PT), 18.0% above the 12:30 price, stop 0.7253. Covered Tue Dec 8 7:00 AM PT @ 0.5678. +0.006R, -$1.50 logged (essentially flat; costs turned a tiny gain into a small loss), about -$0.75 at $20. RAYA did not qualify for live Rule A (+1.6% vs the 1 PM close, needed +10%, and 18 min after the close).
- Live: no live Rule A signal from Mon Dec 7 (all 11 live rows were no trade), so nothing to fill in. Sympathy: sympathy.csv still does not exist.

Live-only running stats (forward test from Nov 23), unchanged:
- Signals: 2 of 30. Win rate 100% (2 of 2). Mean R +1.69. Worst trade: YMAT +0.88R. Total +3.38R, +$118.50 at $40 risk (about +$59.25 at $20).
- Trades: YMAT (Dec 3) +0.875R, +$33.11; NTH (Dec 4) +2.508R, +$85.39. NTH caveat stands (newly listed de-SPAC, likely not borrowable at TTP, Friday 4:59 PM PT weekend-case exit); without it, 1 trade, +0.88R.
- Plan set in advance: realistic +0.10 to +0.20R per trade (backtest +0.33R); after 30 live signals, mean below 0 = stop Rule A, 0 to +0.1R = stay at $20 risk, above +0.1R = confirmed. At 2 of 30 the sample is far too small to judge. Nothing alarming: no live stop-outs.
- Pace: 2 live signals in 11 trading days since Nov 23 (about 1 per 5.5 days). At that rate 30 signals would take roughly 150 more trading days; most rejections are "late" (after the 1:15 PM PT window) or "faded too far".

For reference only (not counted):
- Shadow: 5 closed (APUS -1.10R, SRTM +1.59R, JEM -1.10R, BYAH -1.10R, ABTS +1.62R). Total -0.10R, mean -0.02R, -$10.72 at $40 risk.
- Late-surge: 1 closed (RAYA +0.006R, -$1.50).
- Pre-log: 3 trades, all covered, total +7.22R; unchanged.

## 2026-12-08 1:22 PM PT night list

Run: triggered 1:22 PM PT (30a9022); runner-watch-bot committed 4f62959 at 1:23 PM PT. List: 130 names, 9 HOT, 12 MOVER, 1 after-hours spike (data 2026-12-08). Market session today: yes (Tue Dec 8, normal session).

Scorecard, Dec 7 night list scored on today's session (ran +50% at some point):
- HOT 1 of 7: TWG (high +59.2%, close +28.7%). Misses: WFF (high -81.9%, close -83.6%), POAS (high +19.6%), YMAT (high +12.0%), XTND (high +9.4%), ABTS (high -23.2%), LAES (high -3.8%).
- MOVER 3 of 17: RAYA (high +83.9%, close +76.0%), SMX (high +65.3%, close +20.4%), STAK (high +59.1%, close -29.6%). All three had low rel vol on Dec 7 (0.1x to 1.3x) and 5 to 8 spike days.
- WATCH 1 of 105: SPWR (high +61.7%, close +47.5%).
- All-time: HOT 3 of 77 (about 1 in 26), MOVER 12 of 203 (about 1 in 17), WATCH 24 of 863 (about 1 in 36). Backtest expects about 1 in 21 HOT and 1 in 30 MOVER. HOT is running slightly below the backtest and MOVER well above it. With only 77 scored HOT names (and 3 hits) the sample is still small; one or two hits either way moves the HOT rate a lot.

Tonight's HOT names (9):
- STAK $1.43, -29.6% today, rel vol 8.8x (highest tonight), $52.4M traded, 9 spike days, 88% off 1y high, AH +0.7%. Ran +59% intraday today then gave it all back and closed red; on all three recent night lists.
- TWG $2.87, +28.7%, rel vol 2.3x, $42.6M, 5 spike days, biggest 20d spike +196%, at the bottom of its 1y range (-100%), AH -1.0%. Second straight HOT night; today's HOT hit.
- SMX $3.30, +20.4%, rel vol 2.0x, $26.4M, 7 spike days, -100% off 1y high, AH +4.5% (largest AH move among HOT). Today's MOVER hit, now upgraded to HOT.
- CHGA $1.25, +7.8%, rel vol 4.2x, $19.5M, 2 spike days, biggest 20d spike +119%, 96% off 1y high, AH -2.4%. New: not on Dec 7 or Dec 3 lists.
- LGHL $0.778, +9.0%, rel vol 3.3x, $11.0M, 6 spike days, -100% off 1y high, AH -0.3%. Sub-$1.
- VEEA $3.68, -48.8%, rel vol 2.1x, $7.7M, 10 spike days (most tonight), 78% off 1y high, AH +2.3%. New: not on Dec 7 or Dec 3 lists; today was a collapse day, not a run.
- TROO $1.60, +28.0%, rel vol 3.2x, $4.0M, 2 spike days, 70% off 1y high (the only HOT name not in the 78%+ group besides VEEA), AH flat.
- STEM $0.84, -25.0%, rel vol 2.4x, $1.9M, 3 spike days, 96% off 1y high, AH flat. Sub-$1.
- HUBC $0.551, -16.7%, rel vol 3.2x, $1.6M, 5 spike days, -100% off 1y high, AH -1.0%. Sub-$1.
- Pattern: 7 of 9 are 78%+ off their 1y high and 5 are tagged serial runners. 4 of 9 closed red today (STAK, VEEA, STEM, HUBC), i.e. HOT on volume from a selloff. AH moves are small (-2.4% to +4.5%); no HOT name is spiking after hours. The scanner shows shortable = no and easy_to_borrow = no for every HOT name (Alpaca borrow data, not TTP's).

After-hours spike, check Rule A:
- LABT $3.11, -9.1% today, AH +26.7%, rel vol 2.0x, 5 spike days, -100% off 1y high, serial runner; Alpaca shortable = no. It was a Dec 7 MOVER (today: open -10.8%, high +6.6%, close -9.1%). The Rule A entry window closed at 1:15 PM PT, so this spike came after it; the 5:25 PM PT logger run decides whether anything qualified.

MOVER names (12): LAES (-21.2%, $161M traded, the most liquid name on the list), RAYA (+76.0%, today's MOVER hit, now 98% off 1y high), BTQ (-13.5%), JEM (-54.5%, AH +8.9%, the largest AH move among non-tagged names), USDE (+16.7%), IVVD (-10.7%), PDSB (-12.1%, 8 spike days), SKYA (+21.1%), POAS (+15.3%, AH -6.6%), QXL (-29.4%), GOVX (-18.5%), WETO (+11.7%). JEM and BYAH-style names have appeared in the Rule A shadow log before (JEM shadow -1.10R).

Repeats and DAY-2 runners:
- 123 of 130 names were also on the Dec 7 night list and 102 were on all three (Dec 3, Dec 7, Dec 8); the list is mostly a stable universe of low-priced serial runners.
- HOT names on all three lists: STAK, LGHL, HUBC, STEM, TWG, SMX. TROO and LABT were on Dec 7 but not Dec 3. New tonight among HOT: CHGA and VEEA.
- Dec 7 hits that return tonight: TWG (HOT again), SMX (MOVER to HOT), STAK (MOVER to HOT), RAYA (MOVER again). SPWR is not on tonight's list.
- No names carry a DAY-2 RUNNER tag tonight.

Where to look, not a buy signal. Rule A rules and earnings check still apply.

## 2026-12-08 5:25 PM PT Rule A evening log

Run: the bot had already logged tonight at 5:21 PM PT (e1a3154, rule-a-logger-bot). My trigger (3817e3f, 5:25 PM PT) got no new bot commit within 8 minutes; rule_a_state.json already lists 2026-12-08 in evening_done, so the run finished with nothing new. Results below come from the 5:21 PM PT commit.

Live Rule A signal: none. All 6 live candidates were no trade, so nothing to trade tonight.

Shadow (looser 1:30 PM PT / +5% rule, watch only, not traded or counted):
- NTH: would short 36 sh @ 4.35 at 1:18 PM PT (18 sh at $20 risk), stop 5.4375, cover Wed Dec 9 7:00 AM PT. 27.9% above the 3.40 close, $3.18M after-hours $ volume. Failed the live rule only on time (18 min after the close, 3 min past the 1:15 PM PT cutoff). ATM in place: unknown.
- Pre-cover check (WebSearch): NTH is Nth Cycle Holdings, the newly listed de-SPAC (business combination and domestication closed around Dec 2 per its 8-K). Found no earnings date, reverse split, ticker change or trading halt scheduled before the Dec 9 7:00 AM PT cover. Same borrow caveat as the Dec 4 live NTH trade: newly listed de-SPAC, likely hard to borrow at TTP.

No-trade candidates (6 live rows):
- Reasons: late (after 1:15 PM PT) 6 of 6; faded too far (under +10% vs the close) 4 (LABT, RAYA, FRSX, DAIC); price under $0.50 1 (ZBAO).
- Near misses: OMSW failed only the time filter (1:21 PM PT, 6 min late; +22.4% vs close, $2.81M AH $ volume, $1.885). LABT failed two filters by small margins (1:19 PM PT, 4 min late; +9.3% vs the +10% needed). LABT was the after-hours spike flagged on tonight's night list.
- RAYA, FRSX, DAIC, ZBAO missed by wide margins (RAYA -8.1% vs close; FRSX/DAIC 151 to 184 min late; ZBAO $0.15).

Watch only (not traded or counted):
- Late-surge: RAYA open, entry 0.9237 at 1:19 PM PT (11.3% above the 12:30 price, $5.35M AH $ volume), stop 1.1546, cover Wed Dec 9 7:00 AM PT. Pre-cover check: Erayak Power Solution; its 1-for-10 reverse split took effect Apr 20, 2026; found nothing new scheduled (no earnings, split, ticker change or halt) before the cover. DRMA no trade (8.0% above the 12:30 price, $119k AH $ volume, under $0.50).
- Sympathy: sympathy.csv does not exist; nothing logged.

Running count: 2 of 30 live signals (YMAT Dec 3 +0.875R, NTH Dec 4 +2.508R), unchanged. Pace about 1 live signal per 6 trading days since Nov 23; "late" remains the dominant rejection.

Sources: https://www.sec.gov/Archives/edgar/data/2102713/000119312526491060/nth-20261202.htm ; https://in.investing.com/news/stock-market-news/nth-cycle-holdings-completes-domestication-and-amends-charter-documents-93CH-5747204 ; https://www.barchart.com/story/news/4223282/erayak-power-solution-group-inc-announces-1-for-10-reverse-stock-split-effective-april-20-2026

## 2026-12-09 1:22 AM PT premarket

Run: trigger 31e0e44 (1:22 AM PT), bot commit 4eb64ff (1:22 AM PT, 2026-12-09_0122_morning.csv). First morning check today; no earlier run to compare. List checked: Dec 8 night list (130 names, 58 with premarket rows). Data delayed 15 min; very early session, so volumes are small for most names.

Moving premarket with real volume:
- GDHG: PM +68.2% (about 4.29 vs the 2.55 close), PM high +100.0% (about 5.10), $2.50M PM $ volume, the only name over $500k. On last night's list it was untagged watch tier (only "down 80%+ from 1y high"): Dec 8 close -21.3%, rel vol 0.2x, $166k traded vs a $12.1M average, 3 spike days, biggest 20-day spike +1504%. Not a DAY-2 RUNNER. It was HOT on earlier night lists and has a history of premarket moves logged here.
- JEM: PM +29.4% (about 0.676 vs 0.5227), PM high +45.0% (about 0.758), $339k, between thin and meaningful. Last night: MOVER (Dec 8 -54.5%, AH +8.9%), 2 spike days, biggest 20-day spike +830%, sub-$1. Not a DAY-2 RUNNER. Prior Rule A shadow JEM was -1.10R.

Thin moves (under $100k, unreliable): STAK +11.9% (high +13.3%, $15k; HOT last night, 9 spike days, serial runner); SMX +7.1% (high +11.8%, $33k; HOT, 7 spike days); DDC +5.6% ($6k); MSTX +3.9% ($67k). Down on small volume: RAYA -11.9% ($5k), ABTS -8.4% ($9k), AIXI -7.3% ($5k), QXL -6.4% ($35k). LAES -3.4% on $180k is the only other name over $100k.

Other HOT names from last night: TWG -3.8% ($42k), STEM flat ($12k), LGHL flat ($4k), CHGA -3.2% ($3k); TROO, HUBC, VEEA no meaningful premarket volume.

Fades from the premarket high: both real movers are already off their highs. GDHG is about 16% below its +100% high (now +68%); JEM about 11% below its +45% high (now +29%). No other name is 5+ points off its PM high.

Follow-ups from last night:
- LABT (AH +26.7% spike flagged last night): PM -0.3% on $2k, so the after-hours spike is gone.
- RAYA late-surge watch (entry 0.9237, cover 7:00 AM PT): PM about 0.885, below the watch entry, on only $5k.
- NTH (Rule A shadow, cover 7:00 AM PT) is not on the night list, so no premarket row here.

No DAY-2 RUNNER tags on last night's list. Where to look, not a buy signal; Rule A rules and earnings check still apply.

## 2026-12-09 4:07 AM PT premarket

Run: trigger f3dff1c (4:07 AM PT), bot commit d23bf47 (2026-12-09_0407_morning.csv). Compared with the 1:22 AM PT check (2026-12-09_0122_morning.csv). List checked: Dec 8 night list (130 names, 102 with premarket rows now vs 58 at 1:22). Data delayed 15 min; regular open 6:30 AM PT.

Moving premarket with meaningful volume ($500k+):
- GDHG: PM +79.2% (about 4.57 vs the 2.55 close), PM high +100.0% (about 5.10, unchanged since 1:22), $18.53M PM $ volume (was $2.50M). Rank 68 of 130 on last night's list, untagged watch tier: Dec 8 close -21.3%, rel vol 0.2x, 3 spike days, biggest 20-day spike +1504%. Not a DAY-2 RUNNER. By far the heaviest premarket volume on the list.
- GMEX: new since 1:22 (was flat, no volume). PM +2.1% (about 1.49 vs 1.46), PM high +30.9% (about 1.91), $1.77M. Rank 82, watch tier, serial runner, 4 spike days, Dec 8 close -12.0%. Not a DAY-2 RUNNER. Spiked and gave back almost all of it.
- JEM: PM +20.6% (about 0.630 vs 0.5227), PM high +45.0% (about 0.758, unchanged), $1.72M (was $339k). Rank 13, MOVER (Dec 8 -54.5%, AH +8.9%), 2 spike days, biggest 20-day spike +830%, sub-$1. Not a DAY-2 RUNNER. Lower than at 1:22 (+29.4%) on much more volume.
- LAES: PM -4.4% (high -2.4%), $1.16M. Rank 10, MOVER (Dec 8 -21.2%), serial runner. Down, not running.
- MSTX: PM +3.9% (high +7.4%), $857k. CRWG PM -5.6%, $597k. Both rank in the watch tier and as far as I know are leveraged single-stock ETFs, so their moves track the underlying rather than a runner pattern.

Between thin and meaningful ($100k to $500k):
- WETO: new since 1:22 (no row then). PM +7.2% (high +18.8%), $485k. Rank 21, MOVER (Dec 8 +11.7%), serial runner, 6 spike days.
- STAK: PM +3.5% (high +15.4%), $346k. Rank 1, HOT (rel vol 8.8x, Dec 8 -29.6%), serial runner, 9 spike days. Was +11.9% at 1:22.
- TWG: PM -11.1% (high -2.1%), $258k. Rank 7, HOT (Dec 8 +28.7%), serial runner. Giving back part of Monday's gain.
- QXL -6.4% (high +2.3%, $225k; rank 19 MOVER). SMX +8.5% (high +15.1%, $208k; rank 9 HOT, 7 spike days; was +7.1%). RAYA +2.5% ($166k; rank 11 MOVER; was -11.9% on $5k). GOVX +11.5% (high +17.2%, $137k; rank 20 MOVER, 5 spike days; was +3.3% on $1k). NBIL -6.0% ($436k), NBIG -4.9% ($198k), QPUX -5.4% ($137k), BTQ -1.9% ($109k): down moves, no runner tags beyond "down 80%+".

Thin (under $100k, unreliable): INHD +12.1% (high +16.5%, $5k); DDC +7.9% ($21k); EVRL +4.5% ($45k); LGHL +4.4% ($31k; HOT); PARA -11.9% ($40k).

What changed since 1:22 AM PT:
- New movers: GMEX (+30.9% spike, now nearly flat, $1.77M) and WETO (+18.8% high, $485k). GOVX woke up (+11.5% from +3.3%).
- Kept running: GDHG, higher (+68% to +79%) with volume up about 7x, but still below the +100% high set before 1:22. SMX edged up (+7.1% to +8.5%, new high +15.1%). RAYA flipped from -11.9% to +2.5% with real volume.
- Faded: JEM (+29.4% to +20.6% on 5x the volume). STAK (+11.9% to +3.5% after a new +15.4% high). TWG (-3.8% to -11.1%).

Fades from the premarket high (now vs PM high, price terms): GMEX about 22% below; JEM about 17%; GDHG about 10%; STAK about 10%; WETO about 10%; TWG about 9%; QXL about 9%; SMX about 6%; GOVX about 5%. Every name that spiked 15%+ premarket is now at least 5% off its high; GMEX is the clearest spike-and-fade so far.

Follow-ups from last night:
- RAYA late-surge watch (entry 0.9237, cover 7:00 AM PT): PM about 1.03, now above the watch entry, on $166k.
- LABT (AH +26.7% spike flagged last night): PM -1.6% (high +5.8%) on $27k; the after-hours spike is still gone.
- NTH (Rule A shadow, cover 7:00 AM PT) is not on the night list, so no premarket row here.

No DAY-2 RUNNER tags on last night's list. Where to look, not a buy signal; Rule A rules and earnings check still apply.

## 2026-12-09 7:25 AM PT Rule A morning results

Run: triggered 7:25 AM PT (8a706f9); rule-a-logger-bot committed 879af94 at 7:25 AM PT, within about a minute. The bot filled in the NTH shadow row in signals.csv and the RAYA row in late_surge.csv, and added 2026-12-09 to morning_done in rule_a_state.json.

Results filled in this morning (none counted toward the 30-signal forward test):
- NTH (shadow, Dec 8, not counted; shadowed because the signal came 18 min after the close): short 36 @ 4.35 (1:18 PM PT), stop 5.4375. Covered Wed Dec 9 7:00 AM PT @ 3.025. +1.162R, +$43.54 at $40 risk (about +$21.77 at $20). ATM status unknown. Same borrow caveat as the Dec 4 live NTH trade (newly listed de-SPAC, likely hard to borrow at TTP).
- RAYA (late-surge, Dec 8, watch-only, not counted): entry 0.9237 (1:19 PM PT), 11.3% above the 12:30 price, stop 1.1546. Covered Wed Dec 9 7:00 AM PT @ 0.9655, above the entry, so a loss. -0.265R, about -$10.60 at $40 risk (about -$5.30 at $20). The logged pnl_usd is -$1.50 with the shares column blank, the same placeholder value as the Dec 7 RAYA row, so the R figure is the one to use. Consistent with the 4:07 AM premarket read (RAYA about 1.03, above the watch entry).
- Live: no live Rule A signal from Tue Dec 8 (all live rows were no trade: LABT and RAYA faded too far, OMSW and others late), so nothing to fill in. Sympathy: sympathy.csv still does not exist.

Live-only running stats (forward test from Nov 23), unchanged:
- Signals: 2 of 30. Win rate 100% (2 of 2). Mean R +1.69. Worst trade: YMAT +0.88R. Total +3.38R, +$118.50 at $40 risk (about +$59.25 at $20).
- Trades: YMAT (Dec 3) +0.875R, +$33.11; NTH (Dec 4) +2.508R, +$85.39. NTH caveat stands; without it, 1 trade, +0.88R.
- Plan set in advance: realistic +0.10 to +0.20R per trade (backtest +0.33R); after 30 live signals, mean below 0 = stop Rule A, 0 to +0.1R = stay at $20 risk, above +0.1R = confirmed. At 2 of 30 the sample is far too small to judge. Nothing alarming: no live stop-outs.
- Pace: 2 live signals in 12 trading days since Nov 23 (about 1 per 6 days). "Late" (after the 1:15 PM PT window) and "faded too far" remain the main rejections.

For reference only (not counted):
- Shadow: 6 closed (APUS -1.10R, SRTM +1.59R, JEM -1.10R, BYAH -1.10R, ABTS +1.62R, NTH +1.16R). Total +1.06R, mean +0.18R, +$32.82 at $40 risk. Three of the six were stop-outs at -1.10R; the three winners were all +1.16R or better.
- Late-surge: 2 closed (RAYA Dec 7 +0.006R, RAYA Dec 8 -0.265R). Total -0.26R.
- Pre-log: 3 trades, all covered, total +7.22R; unchanged.

## 2026-12-09 1:22 PM PT night list

Run: triggered 1:22 PM PT (6ed554b); runner-watch-bot committed 926bb64 at 1:23 PM PT, within about a minute. 129 names: 11 HOT, 16 MOVER, the rest WATCH (data 2026-12-09). The summary file prints 10 HOT names; HUTG is the 11th, in the CSV only.

Scorecard (Dec 8 night list, scored on today's session; "ran" = high +50% or more):
- HOT 1 of 9: HUBC (open +49.8%, high +166.7%, close +22.0%). The other 8 HOT names did not get there; best were TROO (high +30.6%, close +24.4%) and STEM (high +29.8%). TWG was the weakest (close -27.5%).
- MOVER 0 of 12. Best highs: GOVX +36.0%, PDSB +31.9%, JEM +26.0%.
- WATCH 1 of 109: CODX (open +133.0%, high +148.7%, close +18.3%). It was WATCH last night at rel vol 0.3x, so the tiers did not flag it.
- All-time: HOT 4 of 86 (4.7%, about 1 in 21.5), right on the backtest's 1 in 21. MOVER 12 of 215 (5.6%, about 1 in 18), better than the backtest's 1 in 30. WATCH 25 of 972 (about 1 in 39). HOT is now past 50 scored names, but at 86 the sample is still modest: one hit more or less moves the rate by about a point.
- Both of today's runners (HUBC, CODX) gave back most of the move by the close, so for Rule A purposes the high-to-close fade was large on both.

HOT names tonight, what stands out:
- CODX $1.36, +18.3%, rel vol 150.6x, $93.8M traded vs $1.75M average, 3 spike days, down 80%+ from 1-year high, AH -10.3%. Yesterday's +149% runner, now HOT on extreme volume; already fading after hours.
- HUBC $0.6725, +22.0%, rel vol 61.2x, $42.9M traded, 5 spike days, serial runner, down 80%+, AH -13.7%. Yesterday's HOT hit; also fading after hours.
- GDHG $2.05, -19.6%, rel vol 36.8x, 3 spike days, biggest 20-day spike +1504%, down 80%+, AH +2.0%. High volume on a down day; it has fallen on all three recent lists (3.24, 2.55, 2.05).
- FAMI $2.25, +493.5%, rel vol 7.7x, $605M traded, at its 1-year high (0% off), DAY-2 RUNNER. The AH reading of -72.5% would put it near $0.62, about where it was before today's move; that looks like a quote or data problem rather than a real after-hours move. Worth checking on a chart before trusting it.
- FFTT $3.91, +4.3%, rel vol 7.2x, 5 spike days, serial runner, down 93% from 1-year high. Flat AH.
- QTEX, PDSB, TROO, GMEX, MSTX, HUTG: rel vol 2.0x to 2.8x, the low end of HOT. PDSB has 7 spike days in 60. TROO is +24.4% today after +28.0% yesterday (two up days in a row, HOT both nights). MSTX is the most liquid name on the list ($68M average daily dollar volume).
- 7 of 11 HOT names are down 80%+ from the 1-year high; 5 are serial runners. None are shortable or easy to borrow per the scanner's flags.

AH SPIKE: no names carry the "AH SPIKE: check Rule A" tag tonight. The Rule A entry window closed at 1:15 PM PT, so the 5:25 PM PT logger run decides whether anything qualified.

Repeats: 120 of tonight's 129 names were also on the Dec 8 list, and 114 on both Dec 8 and Dec 7, so the WATCH tier is mostly a standing list. Among HOT names, all but FAMI and FFTT were on both prior nights. New to HOT tonight vs last night: CODX (was WATCH), GDHG, QTEX, GMEX, MSTX, HUTG (were lower tiers). Repeats from last night's HOT: HUBC and TROO. PDSB moves up from MOVER.

DAY-2 RUNNER: FAMI (+493.5% today, at its 1-year high). See the AH data caveat above.

Where to look, not a buy signal; Rule A rules and earnings check still apply.

## 2026-12-09 5:25 PM PT Rule A evening log

Run: triggered 5:25 PM PT (49b6106); rule-a-logger-bot committed 34df9ce at 5:26 PM PT, within about a minute. rule_a_state.json now lists 2026-12-09 in evening_done.

Live Rule A signal: none. All 14 live candidates were no trade, so nothing to trade tonight.

Shadow: no shadow row tonight. No signal of any kind, so no pre-cover check (earnings, SPAC close, ticker change, reverse split, halt) was needed.

No-trade candidates (14 live rows):
- Reasons (a row can have several): faded too far (under +10% vs the close) 11; late (after 1:15 PM PT) 9; AH $ volume under $250k 6; price under $0.50 5 (DCX, DBGI, SXTC, DRMA, NIVF, all sub-$0.20 except NIVF $0.35).
- Near misses (failed one filter only):
  - TGHL: 1:06 PM PT, $0.6209, +19.2% vs the 0.5207 close; failed only on AH $ volume, $236k vs $250k (about 6% short).
  - BRLT: 1:11 PM PT, $1.25, +12.6% vs the 1.11 close; failed only on AH $ volume, $204k vs $250k (about 19% short).
  - TOPP failed only the time filter but by a wide margin (2:21 PM PT, 81 min after the close; +25.3% vs close, $5.42M AH $ volume, $0.5371). Not a near miss on the rule, but the only candidate with strong volume and a full +20% premium.
- FAMI (the day's +493% runner) logged at 1:00 PM PT at 1.9615, -12.8% vs the 2.25 close, with $0 AH $ volume. Together with the night list's -72.5% AH reading, this looks like a data problem for FAMI after hours rather than a real reading; treat its row with caution.
- GDHG and SNOA had $1.08M and $4.74M AH $ volume but were both late (16 and 22 min) and only +4% vs the close.

Watch only (not traded or counted):
- Late-surge: FAMI no trade (AH $ volume $0k < $250k; 75.8% surge from the 12:30 price of 1.28, entry would have been 1.9615 at 1:00 PM PT). Same data caveat as above.
- Late-surge carryover: RAYA (Dec 8) covered 7:00 AM PT today at 0.9655, -0.265R, -$1.50.
- Shadow carryover: NTH (Dec 8) covered 7:00 AM PT today at 3.025 vs 4.35 entry, +1.162R, +$43.54 on 36 sh. Shadow, not counted.
- Sympathy: sympathy.csv does not exist; nothing logged.

Running count: 2 of 30 live signals (YMAT Dec 3 +0.875R, NTH Dec 4 +2.508R), unchanged. Third straight trading evening with no live signal (Dec 7, 8, 9). Tonight the main blockers were fade below +10% and AH $ volume rather than lateness alone.

## 2026-12-11 7:25 AM PT Rule A morning results

Run: no trigger was needed. GitHub's own 7:25 AM PT schedule started the logger (run created 7:25 AM PT) and rule-a-logger-bot committed 3d83320 at 7:25 AM PT. Only rule_a_state.json changed: 2026-12-11 added to morning_done and weekly_done. As on Dec 4, the weekly stats text is not saved in the repo, so the weekly numbers below are computed from signals.csv.

Results filled in this morning: none. No open rows existed in signals.csv or late_surge.csv. Sympathy: sympathy.csv still does not exist.

Ops gap: the Thu Dec 10 evening log never ran. There are no 2026-12-10 rows in signals.csv or late_surge.csv, and 2026-12-10 is missing from evening_done. GitHub's Dec 10 evening cron fired late (runs started 11:12 PM and 11:41 PM PT), outside the workflow's 5 to 9 PM PT evening window, so both runs chose "skip"; no Claude trigger commit was made that evening either (the last one was Dec 9 5:25 PM PT). Also no Dec 10 morning journal entry; the bot's Dec 10 morning run (7:30 AM PT) had nothing to fill. So any Dec 10 Rule A signal, which would have covered at 7:00 AM PT today, is not in the log. To recover it, run the "Rule A Signal Log" workflow by hand (Actions, Run workflow) with mode evening and date 2026-12-10; the logger retries earlier due dates, so Monday's morning run would then fill in the 7:00 AM PT Dec 11 cover. This run could not start that backfill. https://github.com/Dan-Brenda/ttp-runner-watch/actions

Live-only running stats (forward test from Nov 23), unchanged:
- Signals: 2 of 30. Win rate 100% (2 of 2). Mean R +1.69. Worst trade: YMAT +0.88R. Total +3.38R, +$118.50 at $40 risk (about +$59.25 at $20).
- Trades: YMAT (Dec 3) +0.875R, +$33.11; NTH (Dec 4) +2.508R, +$85.39 (weekend case, covered Fri 4:59 PM PT; borrow caveat stands). Without NTH, 1 trade, +0.88R.
- Plan set in advance: realistic +0.10 to +0.20R per trade (backtest +0.33R); after 30 live signals, mean below 0 = stop Rule A, 0 to +0.1R = stay at $20 risk, above +0.1R = confirmed. At 2 of 30 the sample is far too small to judge. Nothing alarming: no live stop-outs.
- Pace: 2 live signals in 11 logged live evenings (Nov 23 to Dec 9; Nov 27 was watch-only and Dec 10 is missing). No live signal on any logged evening since Dec 4.

Week of Dec 7 to Dec 11 (Friday summary):
- Live: 31 rows over 3 logged signal days (Dec 7: 11, Dec 8: 6, Dec 9: 14); Dec 10 not logged; tonight (Fri Dec 11) still to come, and any signal would be a weekend case (cover 4:59 PM PT the same evening). 0 trades, 31 rejected. Rejection reasons (a row can have several): late 26, faded too far 22, price under $0.50 12, AH $ volume under $250k 8.
- Single-filter misses: TGHL Dec 9 (AH $ volume $236k), BRLT Dec 9 (AH $ volume $204k), OMSW Dec 8 (21 min late), FGL Dec 7 (41 min late), TOPP Dec 9 (81 min late).
- Shadow (looser rule, not counted): 2 closed, both covered at 7:00 AM PT. ABTS (Dec 7) @ 1.11 vs 1.90 entry, +1.616R, +$62.33 at $40 (about +$31.17 at $20). NTH (Dec 8) @ 3.025 vs 4.35 entry, +1.162R, +$43.54 at $40 (about +$21.77 at $20). Week +2.78R, +$105.87 at $40.
- Late-surge (watch only, not counted): 2 closed, RAYA Dec 7 +0.006R and RAYA Dec 8 -0.265R (week -0.26R; logged pnl_usd is a -$1.50 placeholder on both); DRMA Dec 8 and FAMI Dec 9 no trade.
- Ops: Dec 7, 8 and 9 evening and morning runs saved; Dec 10 evening missed (above); Dec 10 and Dec 11 mornings saved by GitHub's schedule.

For reference only (not counted), cumulative and unchanged: shadow 6 closed, total +1.06R, mean +0.18R; late-surge 2 closed, total -0.26R; pre-log 3 trades, total +7.22R.

## 2026-12-11 1:22 PM PT night list

Run: triggered 1:22 PM PT (08b25cf); runner-watch-bot committed 72ba922 at 1:24 PM PT, about two minutes later. 136 names: 14 HOT, 19 MOVER, the rest WATCH (data 2026-12-11). The summary file prints 10 HOT names; PDSB, ELOG, GIXI and MNTK are the other 4, in the CSV only.

Gap: there is no Dec 10 night list in watchlists/ (no Dec 10 trigger was made), so the scorecard below grades the Dec 9 list against today's Dec 11 session. Prices are measured from the Dec 9 list price, so each move spans two sessions (Dec 10 and Dec 11), not one.

Scorecard (Dec 9 night list, scored on Dec 11; "ran" = high +50% or more from the list price):
- HOT 0 of 11. Best was FFTT (high +36.8%, close +34.0%). Big drops: FAMI -89.9% at the close (consistent with the AH quote that looked like a data problem on Dec 9 actually being real), HUBC -70.8%, CODX -44.5%. Yesterday's two runners (CODX, HUBC) both gave back far more than their Dec 8 gains.
- MOVER 0 of 16. Best: FISN (high and close +30.4%), STAK (high +12.8%), CRE (high +13.0%). Most closed down 10% to 37%.
- WATCH 3 of 102: CABO (high +170%, close +127%), ELPW (high +82%, close +27%), NCT (high +53%, close +48%). All three were WATCH on Dec 9 at rel vol near 0, so the tiers did not flag them; CABO and ELPW are HOT tonight.
- All-time: HOT 4 of 97 (4.1%, about 1 in 24), a little below the backtest's 1 in 21. MOVER 12 of 231 (5.2%, about 1 in 19), still better than the backtest's 1 in 30. WATCH 28 of 1074 (about 1 in 38). HOT is past 50 scored names, but at 97 one hit more or less moves the rate by about a point. Second straight list where the +50% hits came mostly from WATCH rather than HOT (Dec 8 list: 1 HOT, 1 WATCH; Dec 9 list: 0 HOT, 3 WATCH).

HOT names tonight, what stands out:
- CABO $3.95, +168.7% today, rel vol 79.3x, $215.7M traded vs $1.66M average, 2 spike days, down 97% from 1-year high, AH +1.8%. DAY-2 RUNNER: it was on the Dec 9 list at $1.74 and is up about 127% from there. Holding its gain after hours so far.
- GNLN $1.15, +137.1%, rel vol 48.6x, $117.3M traded, 2 spike days, down 95% from 1-year high, AH -2.6%. DAY-2 RUNNER, new to the list (not on Dec 8 or Dec 9).
- YSXT $2.96, -11.4%, rel vol 26.4x, $189.9M traded vs $8.05M average, biggest 20-day spike +768%, down 80% from 1-year high, AH -3.4%. Heavy volume on a down day after a large recent spike; new to the list.
- INDP $4.01, +2.8%, rel vol 15.6x, only 33% off its 1-year high (the least beaten-down HOT name besides ELOG). Flat AH. New to the list.
- ELPW $1.04, +33.3%, rel vol 10.5x, 6 spike days, serial runner, essentially at -100% from its 1-year high (reverse-split history likely). AH -1.0%. Up from $0.818 on Dec 9.
- CD (+10.1%, 9.5x) and XTND (+0.7%, 9.0x) both move up from MOVER on Dec 9; XTND is down 84% from its high. Both closed lower on Dec 11 vs the Dec 9 list price in the scorecard (CD -5.5%, XTND -3.2%) yet carry heavy volume.
- NXL (-9.8%, 6.8x, AH +3.2%) and XHG (-11.7%, 6.5x, 5 spike days, biggest 20-day spike +230%, AH +1.6%) are down days with a small AH bounce.
- QSI, PDSB, ELOG, GIXI, MNTK: rel vol 2.0x to 6.3x, the lower end of HOT. PDSB is on its third straight list (MOVER Dec 8, HOT Dec 9, HOT tonight) and is AH -11.8%. GIXI is AH +11.6%, the largest after-hours gain among HOT names. ELOG has 8 spike days in 60 and is only 8% off its 1-year high.
- 8 of 14 HOT names are down 80%+ from the 1-year high; 4 are serial runners. None are shortable or easy to borrow per the scanner's flags.

AH SPIKE: no names carry the "AH SPIKE: check Rule A" tag tonight. The Rule A entry window closed at 1:15 PM PT, so the 5:25 PM PT logger run decides whether anything qualified. Tonight is Friday, so any signal would be a weekend case (cover 4:59 PM PT the same evening per the existing plan).

Repeats: 118 of tonight's 136 names were also on the Dec 9 list, and 113 on both Dec 8 and Dec 9, so the WATCH tier is still mostly a standing list. Among HOT names, 9 of 14 were on both prior lists (CABO, ELPW, CD, XTND, QSI, PDSB, ELOG, GIXI, MNTK); new tonight: GNLN, YSXT, INDP, NXL, XHG. Only PDSB repeats from the Dec 9 HOT tier. Dec 9 HOT names HUTG and MSTX drop to MOVER tonight; NBIL, NBIG and OMSW stay MOVER; VEEA (HOT Dec 8) is MOVER.

DAY-2 RUNNER: CABO and GNLN. CABO was a Dec 9 WATCH name that ran today; GNLN came from off the list.

Where to look, not a buy signal; Rule A rules and earnings check still apply.

## 2026-12-11 5:25 PM PT Rule A evening log

Run: triggered 5:25 PM PT (0f192d0); rule-a-logger-bot committed 9e9eb7c at 5:26 PM PT, within about a minute. rule_a_state.json now lists 2026-12-11 in evening_done. Friday, so any signal tonight would have covered at 4:59 PM PT this evening, before the weekend.

Live Rule A signal: none. All 12 live candidates were no trade, so nothing to trade tonight. Every live candidate printed its first qualifying candle after 1:15 PM PT.

Shadow (not counted): CLDI, 1:18 PM PT (18 min after the close, 3 min past the cutoff). Entry 0.7699, stop 0.9624, 207 sh at $40 risk (about 103 sh at $20), +14.9% vs the 0.67 close, $601k AH $ volume, ATM flag unknown. Covered 4:57 PM PT this evening (weekend rule) at 0.625, +0.687R, +$25.61 as logged. Pre-cover check (web search): found no earnings, SPAC merger, ticker or name change, reverse split taking effect, or trading halt for CLDI before the cover; its Q3 2026 results came out in November. The cover has already happened, so nothing is pending.

No-trade candidates (12 live rows):
- Reasons (a row can have several): late (after 1:15 PM PT) 12; faded too far (under +10% vs the close) 8; price under $0.50 7 (TYGO, JYD, GYGY, JTAI, OLOX, NXAT, UK); AH $ volume under $250k 2 (UONEK $242k, JTAI $248k).
- Near misses: none on a single filter by a small margin among live rows. Closest:
  - PBM: only 1 min late (1:16 PM PT) but also faded to +1.5% vs the close, so two failures.
  - UONEK: +20.8% vs close at $0.93, but late (38 min) and AH $ volume $242k (about 3% short).
  - NXL failed only the time filter, by a wide margin (3:23 PM PT, 143 min after the close; +23.5% vs close, $5.18M AH $ volume, $1.94). Not a near miss on the rule, but the strongest candidate by premium and volume.
- NXAT (+20.4%, $3.21M) and UK (+30.7%, $2.04M) had strong premiums and volume but were very late and under $0.50.
- The shadow CLDI is the real near miss of the evening: it failed only the time cutoff, by 3 minutes.

Watch only (not traded or counted):
- Late-surge: no rows for 2026-12-11 in late_surge.csv.
- Sympathy: sympathy.csv does not exist; nothing logged.

Running count: 2 of 30 live signals (YMAT Dec 3 +0.875R, NTH Dec 4 +2.508R), unchanged. No live signal on any logged evening since Dec 4 (Dec 7, 8, 9, 11). The Dec 10 evening is still missing: there are no 2026-12-10 rows in signals.csv and 2026-12-10 is still absent from evening_done, so the backfill noted this morning has not run yet. https://github.com/Dan-Brenda/ttp-runner-watch/actions

Sources: [Calidi Q3 2026 results (BioSpace)](https://biospace.com/press-releases/calidi-biotherapeutics-reports-third-quarter-2026-financial-results-and-recent-business-highlights), [CLDI on Earnings Whispers](https://www.earningswhispers.com/article/CLDI/2611137645), [CLDI quote (Yahoo Finance)](https://finance.yahoo.com/quote/CLDI/?p=CLDI)

## 2026-12-14 1:22 AM PT premarket

Run: trigger 0eba175 (1:22 AM PT), bot commit c9a3938 (1:22 AM PT, 2026-12-14_0122_morning.csv). First morning check today; no earlier run to compare. List checked: Dec 11 (Friday) night list, 136 names, 66 with premarket rows. Monday, so the moves below are vs Friday's close. Data delayed 15 min; very early session.

Moving premarket with meaningful volume ($500k+):
- GNLN: PM +62.5% (about 1.87 vs the 1.15 close), PM high +89.6% (about 2.18), $3.51M PM $ volume, the heaviest on the list. Rank 2 of 136 on Friday's list: HOT (rel vol 48.6x, $117.3M traded vs a $1.56M average), Friday +137.1%, AH -2.6%, 2 spike days, down 95% from its 1-year high. Tagged DAY-2 RUNNER, so this is a third session of movement after Friday's run. About 14% below its PM high.
- YSXT: PM +48.0% (about 4.38 vs 2.96), PM high +80.7% (about 5.35), $2.70M. Rank 3, HOT (rel vol 26.4x, $189.9M traded), Friday -11.4%, AH -3.4%, 2 spike days, biggest 20-day spike +768%, down 80% from its 1-year high. Not a DAY-2 RUNNER; it closed down Friday and is gapping up now. About 18% below its PM high, the largest fade of the three.

Between thin and meaningful ($100k to $500k):
- NXL: PM +57.3% (about 2.47 vs 1.57), PM high +77.7% (about 2.79), $333k. Rank 8, HOT (rel vol 6.8x), Friday -9.8%, AH +3.2% at list time, 2 spike days, down 94% from its 1-year high. Not a DAY-2 RUNNER. Friday's Rule A log had NXL as the strongest no-trade candidate (+23.5% vs close at 3:23 PM PT on $5.18M AH $ volume, failed only the time filter), so the after-hours move carried into Monday premarket and extended. About 11% below its PM high.
- LAES: PM +2.7% (high +3.9%), $247k. Rank 43, serial runner. Not a real move.

Thin (under $100k, unreliable): TWG +31.3% (high +37.3%, $27k; rank 133, serial runner, 6 spike days); YMAT +25.0% (high +36.8%, $34k; rank 65, serial runner, 8 spike days, about 9% off its PM high); UFG +13.4% (no measurable volume; rank 134); SMX +10.3% (at its high, $14k; rank 95, serial runner); QNC +9.5% ($0k). Down on small volume: ELPW -10.2% ($21k; rank 5 HOT, Friday +33.3%), FGL -10.8% (high +0.2%, $0k), XHG -6.4% ($6k; rank 9 HOT).

Other HOT names from Friday: CABO (rank 1, the other DAY-2 RUNNER, Friday +168.7%) is PM -5.6% (high -5.3%) on $72k, so no follow-through so far. GIXI (AH +11.6% Friday) is PM +0.4% on $2k, so the after-hours gain is gone. INDP +1.5% ($1k). CD, XTND, QSI, PDSB, ELOG, MNTK have no premarket rows yet.

Fades from the premarket high (now vs PM high, price terms): YSXT about 18%; GNLN about 14%; NXL about 11%; FGL about 11% (no volume); YMAT about 9% (thin); LVWR about 9% (thin). All three real movers spiked 75%+ early and are already 11% to 18% off their highs, the usual spike-and-fade shape, though all three are still up 48% to 63% vs Friday's close.

DAY-2 RUNNER check: GNLN is following through hard on volume; CABO is not (slightly red, little volume).

Where to look, not a buy signal; Rule A rules and earnings check still apply.

## 2026-12-14 4:10 AM PT premarket

Run: trigger 79ae406 (4:10 AM PT), bot commit b846d9a (4:10 AM PT, 2026-12-14_0410_morning.csv), within about a minute. List checked: Dec 11 (Friday) night list, 136 names, now 115 with premarket rows (66 at 1:22 AM PT). Moves are vs Friday's close. Data delayed 15 min; regular open 6:30 AM PT.

Moving premarket with meaningful volume ($500k+):
- GNLN: PM +62.6% (about 1.87 vs 1.15), PM high +89.6% (about 2.18, unchanged since 1:22), $30.37M PM $ volume, up from $3.51M at 1:22 and the heaviest on the list by far. Rank 2, HOT (rel vol 48.6x), Friday +137.1%, 2 spike days, down 95% from its 1-year high, DAY-2 RUNNER. Price is flat vs 1:22 (+62.5% then) and still about 14% below its PM high: heavy volume, holding the level, no new high.
- YSXT: PM +33.8% (about 3.96 vs 2.96), PM high +80.7% (about 5.35, unchanged), $16.76M (was $2.70M). Rank 3, HOT (rel vol 26.4x), Friday -11.4%, 2 spike days, biggest 20-day spike +768%. Not a DAY-2 RUNNER. Faded from +48.0% at 1:22 to +33.8%; now about 26% below its PM high.
- YMAT: PM +29.7% (about 2.75 vs 2.12), PM high +83.5% (about 3.89), $9.51M (was $34k). Rank 65, WATCH tier (serial runner, 8 spike days, down 98% from its 1-year high, Friday -26.6% on 0.3x rel vol). New real mover since 1:22: it was thin then (+25.0%, high +36.8%). It made a new PM high after 1:22 and has already given back about 29% of the price from that high. Note: YMAT was the Dec 3 live Rule A signal.
- NXL: PM +25.5% (about 1.97 vs 1.57), PM high +77.7% (about 2.79, unchanged), $2.41M (was $333k, so now meaningful). Rank 8, HOT (rel vol 6.8x), Friday -9.8%, 2 spike days. Not a DAY-2 RUNNER. Faded from +57.3% at 1:22 to +25.5%; about 29% below its PM high, the largest fade among the real movers. This is Friday's strongest Rule A no-trade candidate (late AH move), and the after-hours plus early-premarket extension is now mostly unwinding.
- LAES: PM +3.0% (high +4.5%), $1.46M. Rank 43, serial runner. Volume but no move.
- CABO: PM -7.1% (high flat at 0.0%), $1.14M. Rank 1, HOT, DAY-2 RUNNER, Friday +168.7%. Weaker than at 1:22 (-5.6%) on more volume; no follow-through.
- NBIL: PM +0.9% (high +3.7%), $691k. Rank 22, MOVER. No real move.

Between thin and meaningful ($100k to $500k):
- TWG: PM +26.1% (high +37.3%, unchanged), $266k (was $27k). Rank 133, serial runner, 6 spike days. Slipped from +31.3% at 1:22; about 8% below its PM high.
- XHG: PM -12.9% (high -6.2%), $184k. Rank 9, HOT, Friday -11.7%. Down further from -6.4% at 1:22.
- ELPW: PM -11.6% (high -5.9%), $115k. Rank 5, HOT, Friday +33.3%. Little changed from -10.2% at 1:22; giving back part of Friday's run.

Thin (under $100k, unreliable): VESI +12.1% ($7k, rank 135, new since 1:22); SVRE +11.2% ($1k, rank 130, new); SLND +10.0% ($0k, rank 93, new); UFG +13.4% ($0k, unchanged); JUNS -13.1% ($3k, new); DOGZ -13.6% ($1k, new). SMX and QNC, both +10% at 1:22 on thin volume, have faded to +3.8% and +2.0%. FGL went from -10.8% to +0.7% on $12k.

Other HOT names from Friday: GIXI +0.4% ($11k), INDP +1.5% ($1k), CD -0.8% ($1k), XTND +2.5% ($14k), QSI 0.0% ($31k), PDSB -0.4% ($4k); ELOG and MNTK still have no premarket rows. None are moving.

Changes since 1:22 AM PT:
- New real mover: YMAT (thin at 1:22, now $9.5M with a new PM high and a 29% pullback from it).
- Kept running: none made a new PM high except YMAT. GNLN held its level on about 9x the volume.
- Faded: NXL (+57% to +26%) and YSXT (+48% to +34%) both gave back a large part of their gains while volume grew; their PM highs were set before 1:22.
- Weaker: CABO and XHG drifted lower on more volume.

Fades from the premarket high (now vs PM high, price terms): NXL about 29%; YMAT about 29%; YSXT about 26%; GNLN about 14%; TWG about 8%; CABO about 7%; XHG about 7%. Three of the four real movers are now 26% to 29% below their highs, the common spike-and-fade shape; GNLN is the exception so far, holding about 14% below its high.

DAY-2 RUNNER check: GNLN holding a large gap on very heavy volume; CABO red and slipping.

Where to look, not a buy signal; Rule A rules and earnings check still apply.

## 2026-12-14 7:25 AM PT Rule A morning results

Run: triggered 7:25 AM PT (fcdbabf); rule-a-logger-bot committed 26f3b97 at 7:26 AM PT, within about a minute. Only rule_a_state.json changed: 2026-12-14 added to morning_done. Monday, so no weekly stats this run.

Results filled in this morning: none. Friday Dec 11 had no live trade, and its only shadow trade (CLDI) already covered at 4:57 PM PT Friday under the weekend rule. No open rows in signals.csv or late_surge.csv (no late-surge rows for Dec 11). Sympathy: sympathy.csv still does not exist.

Live-only running stats (forward test from Nov 23), unchanged:
- Signals: 2 of 30. Win rate 100% (2 of 2). Mean R +1.69. Worst trade: YMAT +0.88R. Total +3.38R, +$118.50 at $40 risk (about +$59.25 at $20).
- Trades: YMAT (Dec 3) +0.875R, +$33.11; NTH (Dec 4) +2.508R, +$85.39 (weekend case; borrow caveat stands).
- Plan set in advance: realistic +0.10 to +0.20R per trade (backtest +0.33R); after 30 live signals, mean below 0 = stop Rule A, 0 to +0.1R = stay at $20 risk, above +0.1R = confirmed. At 2 of 30 the sample is far too small to judge. Nothing alarming: no live stop-outs.
- Pace: 2 live signals in 12 logged live evenings (Nov 23 to Dec 11; Nov 27 was watch-only and Dec 10 is missing). No live signal on any logged evening since Dec 4 (Dec 7, 8, 9, 11).

Ops: the Thu Dec 10 evening is still missing. There are no 2026-12-10 rows in signals.csv and 2026-12-10 is still absent from evening_done, so the manual backfill (Rule A Signal Log workflow, mode evening, date 2026-12-10) has not run. https://github.com/Dan-Brenda/ttp-runner-watch/actions

For reference only (not counted), cumulative: shadow 7 closed, total +1.75R, mean +0.25R (CLDI Dec 11 +0.687R added since the Dec 11 morning entry); late-surge 2 closed, total -0.26R; pre-log 3 trades, total +7.22R.

## 2026-12-14 1:22 PM PT night list

Run: triggered 1:22 PM PT (e9997d6); runner-watch-bot committed fbd7029 at 1:25 PM PT, about three minutes later. 140 names: 12 HOT, 12 MOVER, the rest WATCH (data 2026-12-14). The summary file prints 10 HOT names; XTND and AUC are the other 2, in the CSV only.

Scorecard (Dec 11 night list, scored on today's Dec 14 session; "ran" = high +50% or more from the list price):
- HOT 1 of 14: GNLN (open +68.7%, high +113.9%, close +80.0%). Next best: INDP (high +30.6%, close +19.7%), NXL (high +22.9% but close -8.3%), QSI (high +22.0%, close +17.9%), YSXT (high +21.6%, close -26.0%). Weakest: ELPW (close -16.4%), XHG (close -17.6%), XTND (close -13.4%), GIXI (close -11.3%). Friday's DAY-2 RUNNER CABO only reached +11.1% and closed +3.0%.
- MOVER 0 of 19. Best: XLAB (open +18.8%, high +41.6%, close +16.3%), CRWG (high +19.5%), TOPP (high +17.2%). Big drops at the close: LVWR -34.7%, BTQ -28.6%, MOBX -23.5%.
- WATCH 0 of 102, though two came close: CNEY (high +49.3%, close +22.4%) and YMAT (high +40.6%). CHGA high +37.1%, TWG high +32.8% (opened +29.9%).
- All-time: HOT 5 of 111 (4.5%, about 1 in 22), close to the backtest's 1 in 21. MOVER 12 of 250 (4.8%, about 1 in 21), still better than the backtest's 1 in 30. WATCH 28 of 1176 (about 1 in 42). HOT is past 50 scored names, but one hit more or less still moves its rate by about a point. First list since the Dec 8 list where the only +50% hit came from HOT rather than WATCH.

HOT names tonight, what stands out:
- GNLN $2.07, +80.0% today, rel vol 11.4x, $185.0M traded vs $8.1M average, 3 spike days, biggest 20-day spike +259%, down 92% from 1-year high, AH -8.2% (the largest AH drop among HOT names). Second straight large up day: $1.15 on the Dec 11 list (that day +137%), now $2.07.
- SPRC $0.529, -23.3%, rel vol 33.8x (highest tonight), $23.2M traded vs $1.77M average, 4 spike days, serial runner, down 99% from 1-year high, AH -2.3%. Price sits just above $0.50. Was WATCH on both Dec 9 and Dec 11.
- YMAT $2.19, +3.3%, rel vol 12.5x, $14.7M traded, 8 spike days, serial runner, down 98% from 1-year high, AH -2.3%. WATCH on Dec 11 (scored high +40.6% today), MOVER on Dec 9. It was the Dec 3 live Rule A trade.
- XLAB $2.42, +16.3%, rel vol 5.5x, 8 spike days, serial runner, down 78% from 1-year high, AH -2.1%. Moves up from MOVER; today's best MOVER on the scorecard.
- YSXT $2.19, -26.0%, rel vol 3.8x, $47.4M traded, biggest 20-day spike +768%, down 85% from 1-year high, flat AH. Second straight heavy down day (-11.4% Dec 11).
- ELOG $2.67, +2.7%, rel vol 3.6x, 8 spike days, serial runner, only 6% off its 1-year high (the least beaten-down HOT name), flat AH.
- BTQ $1.36, -28.6%, rel vol 3.5x, $29.5M traded, down 81% from 1-year high, AH +0.6% (the only HOT name green after hours). Moves up from MOVER.
- INDP $4.80, +19.7%, rel vol 3.4x (down from 15.6x on Dec 11), 19% off its 1-year high, flat AH. HOT for the second night.
- NXL (-8.3%, 3.3x, down 94% from high, AH -1.2%), QNC (+15.5%, 2.7x, down 61%, AH -4.0%), XTND (-13.4%, 2.4x, down 86%, flat AH) and AUC (-19.6%, 2.0x, $2.1M traded, down 50%, flat AH) are the lower end of HOT. AUC is new to the list.
- 6 of 12 HOT names were up today and 6 down. 7 of 12 are down 80%+ from the 1-year high; 4 are serial runners. None of the HOT names are shortable or easy to borrow per the scanner's flags; NAUT (MOVER) is the only name tonight flagged shortable and easy to borrow.

AH SPIKE: no names carry the "AH SPIKE: check Rule A" tag tonight. The Rule A entry window closed at 1:15 PM PT, so the 5:25 PM PT logger run decides whether anything qualified. Monday, so the normal hold rules apply (not a weekend case).

Repeats: 128 of tonight's 140 names were also on the Dec 11 list, and 111 on both Dec 9 and Dec 11, so the WATCH tier is still mostly a standing list. Among HOT names, 7 of 12 were on both prior lists (SPRC, YMAT, XLAB, ELOG, BTQ, QNC, XTND); GNLN, YSXT, INDP and NXL were on Dec 11 only; AUC is new. Six stay HOT from Dec 11 (GNLN, YSXT, INDP, XTND, NXL, ELOG). Dec 11 HOT names that dropped: QSI and XHG to MOVER; CABO, CD, PDSB, MNTK, GIXI and ELPW to WATCH. MRAL and MOBX stay MOVER.

DAY-2 RUNNER: no names carry the DAY-2 RUNNER tag tonight. By the numbers, GNLN is the one name that ran from the prior list (Friday DAY-2 RUNNER, then +80% today on 11.4x rel vol); CABO, Friday's other DAY-2 RUNNER, did not follow through.

Where to look, not a buy signal; Rule A rules and earnings check still apply.

## 2026-12-14 5:25 PM PT Rule A evening log

Run: triggered 5:25 PM PT (e8c6a4b); rule-a-logger-bot committed 39dd42b at 5:26 PM PT, within about a minute. rule_a_state.json now lists 2026-12-14 in evening_done. Monday, so normal hold rules: any signal covers 7:00 AM PT Tue Dec 15.

Live Rule A signal: none. All 12 live candidates were no trade, so nothing to trade tonight.

Shadow (not counted): CNET, 1:16 PM PT (16 min after the close, 1 min past the cutoff). Entry 1.10, stop 1.375, 145 sh at $40 risk (about 72 sh at $20), +10.0% vs the 0.9999 close (right at the +10% floor), $343k AH $ volume, ATM flag unknown. Cover 7:00 AM PT Tue Dec 15; still open. Pre-cover check (web search): found no earnings, SPAC merger, ticker or name change, reverse split taking effect, or trading halt for CNET before the cover. Its Q3 2026 results came out Nov 16 and no next earnings date is listed; past reverse splits are from 2023 and 2024 only, with none upcoming; latest company news is the Aug 18 regain of Nasdaq bid price compliance. StockAnalysis showed an after-hours print of $0.93 late in the session, below the 1.10 entry.

No-trade candidates (12 live rows):
- Reasons (a row can have several): late (after 1:15 PM PT) 11; faded too far (under +10% vs the close) 8; price under $0.50 6 (DRMA, ENRD, EVRL, RUBI, DWTX, XXII); AH $ volume under $250k 3 (ENRD $228k, YTRA $213k, DWTX $202k).
- Near misses: none among live rows on a single filter by a small margin. Closest:
  - DRMA was the only live candidate inside the time window (1:15 PM PT, +23.4%, $1.15M AH $ volume) but failed only on price, by a wide margin ($0.12 vs the $0.50 floor).
  - EVRL (the former MACI ticker): +26.4% vs close, $1.86M AH $ volume, price $0.475 (5% under $0.50), but also 51 min late, so two failures.
  - CODX: 28 min late and faded to +8.8% (need +10%), two failures.
  - AGXI failed only the time filter, by a wide margin (3:32 PM PT, 152 min after the close; +16.1% vs close, $1.17M AH $ volume, $16.83).
- The shadow CNET is the real near miss of the evening: it failed only the time cutoff, by 1 minute, and its premium sat exactly at the +10% floor.

Watch only (not traded or counted):
- Late-surge: BIYA, entry 1:09 PM PT at 1.7459, stop 2.1824, +32.3% vs the 12:30 PM PT price of 1.32 (close 1.89, surge +43.2%, combined high 2.20), $1.80M AH $ volume; open.
- Sympathy: sympathy.csv does not exist; nothing logged.

Running count: 2 of 30 live signals (YMAT Dec 3 +0.875R, NTH Dec 4 +2.508R), unchanged. No live signal on any logged evening since Dec 4 (Dec 7, 8, 9, 11, 14). The Dec 10 evening is still missing: no 2026-12-10 rows in signals.csv and 2026-12-10 still absent from evening_done. https://github.com/Dan-Brenda/ttp-runner-watch/actions

Sources: [CNET on StockAnalysis](https://stockanalysis.com/stocks/CNET), [CNET on Benzinga](https://www.benzinga.com/stock/CNET), [ZW Data reverse split, Sept 2024 (Nasdaq)](https://www.nasdaq.com/press-release/zw-data-action-technologies-inc-announces-reverse-stock-split-2024-09-25)

## 2026-12-15 1:22 AM PT premarket

Run: trigger bc49a82 (1:22 AM PT), bot commit 5904da4 (1:22 AM PT, 2026-12-15_0122_morning.csv). First morning check today; no earlier run to compare. List checked: Dec 14 (Monday) night list, 140 names, 64 with premarket rows. Moves are vs Monday's close. Data delayed 15 min; very early session.

Moving premarket with meaningful volume ($500k+): none. A much quieter start than Monday at 1:22, when GNLN ($3.51M) and YSXT ($2.70M) were already up 48%+.

Between thin and meaningful ($100k to $500k):
- GMEX: PM +54.7% (about 1.64 vs the 1.06 close), at its PM high, $332k. The only real candidate so far, but still under the $500k mark. Rank 83 of 140, WATCH tier: Monday -2.8% on 0.1x rel vol, flat AH, 3 spike days in 60, biggest 20-day spike +76%, down 80%+ from its 1-year high, not flagged shortable. Not a DAY-2 RUNNER. Nothing on Monday's list hinted at it: it traded only $40k all day Monday, so premarket is already about 8x that (about 11% of its $2.96M 20-day average). Precedent: on Dec 9 it spiked to +30.9% premarket on $1.77M, was back to +2.1% by 4:07 AM PT, and closed -7.5%. Cause of today's move not checked.
- LAES: PM +0.3% (high +1.8%), $350k. Rank 15, MOVER, serial runner. Volume but no move.
- YSXT: PM +3.7% (at its high), $234k. Rank 5, HOT, Monday -26.0%. Small bounce after two down days, not a real move.

Thin (under $100k, unreliable): RBNE +5.7% (high +35.2%, $80k; rank 66, WATCH, 2 spike days, Monday -0.9%); EZGO +10.5% ($1k; rank 110); DDC +8.6% ($1k); GMM +7.9% (high +10.6%, $11k); ELPW +7.0% (high +9.9%, $1k). Down on small volume: SPRC -14.4% ($9k), ZCMD -10.8% ($3k), GNLN -10.1% ($52k), CODX -9.9% ($3k), JEM -8.8% ($7k).

Monday's HOT names (12):
- GNLN (rank 3): PM -10.1% (about 1.86 vs 2.07; PM high only -9.2%), $52k. In line with its -8.2% after hours, so no follow-through so far after +137% Friday and +80% Monday. At 1:22 on Monday it was +62.5% on $3.51M.
- SPRC (rank 1): PM -14.4% (about 0.45 vs 0.529, now under $0.50; PM high -7.4%), $9k. Monday's 33.8x volume is not carrying over.
- YMAT (rank 2): PM +0.9% (high +12.8%), $30k. Early push already gone.
- BTQ (rank 7) +3.7% ($14k), XLAB (rank 4) 0.0% ($1k), NXL (rank 9) -5.3% ($3k): no real moves. YSXT is above.
- ELOG, INDP, QNC, XTND and AUC have no premarket rows yet.

Fades from the premarket high (now vs PM high, price terms): RBNE about 22% (about 1.11 vs 1.42, the clearest spike-and-fade so far, on thin volume); YMAT about 11% (thin); LGHL about 9% (thin, $10k); SPRC about 8% (thin, never green). GMEX is the exception, sitting at its high with no fade yet.

DAY-2 RUNNER check: no names on Monday's list carried the tag. GNLN, the one that ran Monday, is red on small volume.

Where to look, not a buy signal; Rule A rules and earnings check still apply.

## 2026-12-15 4:10 AM PT premarket

Run: trigger edf222a (4:10 AM PT), bot commit 9a7cc15 (4:10 AM PT, 2026-12-15_0410_morning.csv), within about a minute. List checked: Dec 14 (Monday) night list, 140 names, now 116 with premarket rows (64 at 1:22 AM PT). Moves are vs Monday's close. Data delayed 15 min; regular open 6:30 AM PT.

Premarket volume of $500k+ (6 names), but no large gain is holding:
- POAS: PM +3.1% (about 1.67 vs 1.62), PM high +39.5% (about 2.26), $6.37M, the heaviest on the list. Rank 128 of 140, WATCH tier, serial runner, 5 spike days, biggest 20-day spike +106%, down 99% from its 1-year high; Monday +1.2% on only $130k, so premarket is already about 49x Monday's full-day volume. Not a DAY-2 RUNNER. New since 1:22 (then +0.6% on almost no volume): spiked and gave back nearly all of it. Precedents: on Dec 7 it was about 2.76 at the 4:08 AM check (+74.7% vs the Dec 3 close), near its high, and closed at 2.09, about 24% lower; on Dec 8 it had the same shape as today (high +28.2%, back to +1.4% by 4:07 AM) and closed +15.3%.
- GMEX: PM -22.6% (about 0.82 vs 1.06), PM high +62.3% (about 1.72), $6.07M (was $332k). Rank 83, WATCH tier, 3 spike days, down 80%+ from its 1-year high; Monday -2.8% on $40k. Not a DAY-2 RUNNER. It was +54.7% and at its high at 1:22; it made a slightly higher high, then fully reversed to below Monday's close. The largest reversal on the list, on real volume (about 2x its 20-day average day).
- CNEY: PM +6.2% (about 2.90 vs 2.73), PM high +19.0% (about 3.25), $1.92M (was -4.4% on $4k). Rank 20, MOVER, Monday +22.4%, 2 spike days, biggest 20-day spike +700%, only 18% off its 1-year high. No DAY-2 RUNNER tag, though it is a second day up so far. The best gain still holding among the $500k+ names, and it is modest.
- YSXT: PM -15.1% (about 1.86 vs 2.19), PM high +4.1%, $2.23M (was +3.7% on $234k). Rank 5, HOT, Monday -26.0% after -11.4% Friday. The small early bounce failed; heading for a third down day so far.
- LAES: PM +1.4% (high +2.5%), $2.41M. Rank 15, MOVER, Monday +17.8%. Volume but no move; normal for a $120M average-volume name.
- MSTX: PM -3.7% (high -2.6%), $778k. Rank 31, WATCH, never green. No real move; off its lows vs -6.8% at 1:22.

Between thin and meaningful ($100k to $500k):
- RBNE: PM -1.9%, PM high +35.2% (unchanged since before 1:22), $207k (was $80k). Rank 66, WATCH, 2 spike days. Now below Monday's close; spike fully gone.
- GNLN: PM -9.4% (high -5.8%), $256k. Rank 3, HOT. Little changed from -10.1% at 1:22; no follow-through after +137% Friday and +80% Monday. At this time Monday it had $30.4M premarket.
- BTQ: PM +4.8% (high +5.1%), $137k. Rank 7, HOT, Monday -28.6%. Small bounce, holding at its high.
- CRWG +1.2% ($477k), CABO +2.0% ($345k), TROO -1.6% ($182k), NBIL +2.8% ($156k), OMSW -4.5% ($118k): no real moves.

Thin (under $100k, unreliable): up: EZGO +11.1% ($6k, rank 110), ELRY +9.8% ($1k), ABTS +7.2% ($9k), DKI +7.2% (high +12.4%, $3k), FCHL +6.2% ($6k). Down: SPRC -16.9% ($92k), UFG -16.5% (under $1k), CODX -14.6% ($27k), POM -12.7% (under $1k), JEM -12.3% ($74k), CRMN -11.6% ($1k), ZCMD -10.8% ($73k).

Monday's HOT names (12): none is making a real move up.
- Red: YSXT -15.1% and GNLN -9.4% (above); SPRC (rank 1) -16.9% (about 0.44, under $0.50, never green); NXL (rank 9) -4.2% ($41k); XLAB (rank 4) -2.8% ($64k); YMAT (rank 2) -0.9% (high +12.8%, unchanged, $84k).
- Green: BTQ +4.8% ($137k); INDP (rank 8) +4.2% (high +7.5%, $13k); QNC (rank 10) +2.3% ($5k); XTND (rank 11) +1.7% ($3k).
- ELOG and AUC still have no premarket rows.
- The two biggest premarket spikes (POAS, GMEX) both came from the WATCH tier, ranks 128 and 83, with almost no volume Monday. The list's ranking did not point to either.

Changes since 1:22 AM PT:
- New movers: POAS (flat to a +39.5% high on $6.4M) and CNEY (-4.4% to a +19.0% high on $1.9M). Both are already off their highs.
- Faded: GMEX (+54.7% to -22.6%), YSXT (+3.7% to -15.1%), RBNE (+5.7% to -1.9%). On thin volume: GMM (+7.9% to +0.3%), DDC (+8.6% to -1.7%), LGHL (-0.1% to -5.0%).
- Weaker on more volume: SPRC, CODX and JEM slipped 2 to 5 points further.
- Kept running: none on meaningful volume. BTQ edged from +3.7% to +4.8%.

Fades from the premarket high (now vs PM high, price terms): GMEX about 52%; RBNE about 27%; POAS about 26%; YSXT about 18%; CNEY about 11%. On thin volume: LGHL about 13%; YMAT about 12%; VESI about 11%; EHGO about 11%; SPRC about 10%. All five names whose PM high was +15% or more (GMEX, POAS, RBNE, CNEY, VESI) are now at least 10% below that high, and two of them (GMEX, RBNE) are below Monday's close. Spike-and-fade again, and faster than Monday, when GNLN was still holding +62.6% at this time.

DAY-2 RUNNER check: no names on Monday's list carried the tag.

Causes of the POAS, GMEX and CNEY moves were not checked.

Where to look, not a buy signal; Rule A rules and earnings check still apply.

## 2026-12-15 7:25 AM PT Rule A morning results

Run: triggered 7:25 AM PT (ffa19f9); rule-a-logger-bot committed 3121bfc at 7:26 AM PT, within about a minute. rule_a_state.json now lists 2026-12-15 in morning_done. Tuesday, so no weekly stats this run.

Results filled in this morning (R is after 1% slippage per side):
- Live (counted): none. Monday Dec 14 had no live signal.
- Shadow (not counted): CNET, covered at 7:00 AM PT. Entry 1.10, exit 0.7631, stop 1.375 not hit. +1.169R, +$44.65 at $40 risk (145 sh), about +$22.33 at $20. The exit is about 31% below the entry and about 24% below Monday's 0.9999 close. It was shadow only because the entry came 1 minute past the 1:15 PM PT cutoff; ATM flag unknown.
- Late-surge (watch only, not counted): BIYA, covered at 7:01 AM PT. Entry 1.7459, exit 1.63, stop 2.1824 not hit. +0.19R, which is about +$7.60 at $40 and +$3.80 at $20 before commission (the logged pnl_usd of -$1.50 is the commission placeholder, since no shares are recorded).
- Sympathy: sympathy.csv still does not exist.
- No open rows remain in signals.csv or late_surge.csv.

Live-only running stats (forward test from Nov 23), unchanged:
- Signals: 2 of 30. Win rate 100% (2 of 2). Mean R +1.69. Worst trade: YMAT +0.88R. Total +3.38R, +$118.50 at $40 risk (about +$59.25 at $20).
- Trades: YMAT (Dec 3) +0.875R, +$33.11; NTH (Dec 4) +2.508R, +$85.39 (weekend case; borrow caveat stands).
- Plan set in advance: realistic +0.10 to +0.20R per trade (backtest +0.33R); after 30 live signals, mean below 0 = stop Rule A, 0 to +0.1R = stay at $20 risk, above +0.1R = confirmed. At 2 of 30 the sample is far too small to judge. Nothing alarming: no live stop-outs.
- Pace: 2 live signals in 13 logged live evenings (Nov 23 to Dec 14; Nov 27 was watch-only and Dec 10 is missing). No live signal on any logged evening since Dec 4 (Dec 7, 8, 9, 11, 14).

For reference only (not counted), cumulative: shadow 8 closed, 5 wins and 3 stop-outs, total +2.92R, mean +0.36R, +$103.08 at $40 (the last 4 in a row were wins: ABTS, NTH, CLDI, CNET); late-surge 3 closed, total -0.07R, mean -0.02R; pre-log 3 trades, total +7.22R. The shadow sample is also too small to support changing the 1:15 PM PT cutoff.

Ops: the Thu Dec 10 evening is still missing (no 2026-12-10 rows in signals.csv, and 2026-12-10 absent from evening_done), so the manual backfill (Rule A Signal Log workflow, mode evening, date 2026-12-10) has not run. https://github.com/Dan-Brenda/ttp-runner-watch/actions

## 2026-12-15 1:22 PM PT night list

Run: triggered 1:22 PM PT (da3f382); runner-watch-bot committed fee6cf7 at 1:24 PM PT, under two minutes later. 137 names: 5 HOT, 17 MOVER, 115 WATCH (data 2026-12-15). HOT is down from 12 on Monday and 14 on Friday.

Scorecard (Dec 14 night list, scored on today's Dec 15 session; "ran" = high +50% or more from the list price):
- HOT 0 of 12. Best: XTND (high +23.1%, close +20.1%), NXL (opened -13.9%, high +10.4%, close +9.0%), INDP (high +8.3%, close +7.5%). Weakest: YSXT (close -36.1%), AUC (-29.0%), SPRC (-28.2%), YMAT (-16.9%), GNLN (-11.6%). 4 of 12 closed green; 5 of 12 (YMAT, AUC, GNLN, YSXT, SPRC) never traded above Monday's close in the regular session.
- MOVER 0 of 12. Best: CNEY (opened at its +26.4% high, closed flat), LAES (high +17.1%, close +0.9%), MOBX (high +13.4%, close +2.4%). Weakest: CODX (close -20.4%), XHG (-17.5%). 4 of 12 closed green.
- WATCH 2 of 116: TRUG (high +103.7%, close +64.4%) and SVRE (high +84.0%, close +61.0%). FCHL came close (high +46.1%, close +6.1%). Both hits opened about flat (+0.5% and -1.1%) and showed rel vol of 0.0x on Monday, so Monday's volume gave no warning.
- All-time: HOT 5 of 123 (4.1%, about 1 in 25), slightly behind the backtest's 1 in 21. MOVER 12 of 262 (4.6%, about 1 in 22), still ahead of the backtest's 1 in 30. WATCH 30 of 1292 (2.3%, about 1 in 43). HOT is past 50 scored names, but with only 5 hits, one more or less still moves its rate by about 0.8 points. So far HOT is not beating MOVER live.
- Scoring note: the scorecard uses the regular-session daily bar. GMEX's +62.3% premarket high this morning is not counted; its regular-session high was -10.2%.

HOT names tonight, what stands out:
- TRUG $0.88, +64.4% today, rel vol 18.3x (highest tonight), $56.1M traded vs $5.9M average, 3 spike days, biggest 20-day spike +204%, down nearly 100% from 1-year high, AH -3.3%. Closed about 19% below its high (+103.7%). It had closed lower on each of its previous five scored lists.
- YAAS $3.90, +64.6%, rel vol 12.6x, $113.8M traded vs $5.4M average (largest dollar volume among HOT names), 2 spike days, biggest 20-day spike +292%, down 95% from 1-year high, AH -3.3%. New: not on the Dec 14 or Dec 11 list.
- GMEX $0.67, -36.7%, rel vol 8.5x, $4.4M traded, 3 spike days, down nearly 100% from 1-year high, AH -4.5%. The premarket spike fully reversed: PM high about 1.72, close 0.67, about 61% lower. HOT on volume from a down day.
- SVRE $1.05, +61.0%, rel vol 7.8x, $29.6M traded, 6 spike days, serial runner, biggest 20-day spike +181%, down 96% from 1-year high, AH +27.6% (about 1.34). Closed about 12.5% below its regular-session high (about 1.20); the after-hours price is above that high. The only HOT name with a real after-hours move up.
- NANO $4.91, +5.4%, rel vol 2.4x, $3.5M traded, 2 spike days, biggest 20-day spike +40%, down 59% from 1-year high, AH +0.2%. Moves up from MOVER; the mildest HOT name and close to the list's $5 cap.
- 4 of 5 HOT names were up today, 3 of them by 60% or more. 4 of 5 are down 80%+ from the 1-year high; only SVRE is tagged a serial runner. None are flagged shortable or easy to borrow by the scanner; the only names flagged both on tonight's list are QSI and NAUT (both WATCH).

AH SPIKE: one name, SVRE (AH +27.6% at scan time; data is delayed about 16 minutes, so this is roughly the 1:08 PM PT price). The Rule A entry window closed at 1:15 PM PT, so the 5:25 PM PT logger run decides whether it qualified. Borrow and ATM status were not checked here. SVRE's last row in signals.csv (Nov 24) was a no trade because the signal came 158 minutes after the close. Tuesday, so not a weekend case.
Other after-hours moves of 5% or more: BYSI +7.8% and XHG +5.2% up; POAS -8.8%, YSXT -7.1%, DDC -5.5%, ESYN -5.2%, AUC -5.1% down.

Repeats: 126 of tonight's 137 names were also on the Dec 14 list, and 116 on both Dec 14 and Dec 11, so WATCH is still mostly a standing list.
- HOT: TRUG, GMEX and SVRE were on both prior lists (all WATCH both nights); NANO on Dec 14 only (MOVER); YAAS on neither.
- None of Monday's 12 HOT names stayed HOT. To MOVER: GNLN, YSXT, XTND, AUC. To WATCH: YMAT, XLAB, ELOG, BTQ, NXL, QNC. Off the list: SPRC (now about 0.38, under the $0.50 floor) and INDP (now about 5.16, over the $5 cap).
- YSXT: third straight heavy down day (-11.4%, -26.0%, -36.1%). GNLN: -11.6% on 0.1x rel vol after +137% and +80%.
- 11 names were on neither prior list: YAAS (HOT); ZSQR, BGIN, ESYN, IVVD (MOVER); BYSI, ICU, CRIS, CURR, EPSM, BGL (WATCH).

DAY-2 RUNNER: no names carry the tag tonight (it needs +100% on the day at the close). TRUG traded above +100% intraday but closed +64.4%.

Causes of the TRUG, YAAS and SVRE moves were not checked.

Where to look, not a buy signal; Rule A rules and earnings check still apply.

## 2026-12-15 5:25 PM PT Rule A evening log

Run: triggered 5:25 PM PT (bd9319b); rule-a-logger-bot committed 5c2fd5b at 5:26 PM PT, within about a minute. rule_a_state.json now lists 2026-12-15 in evening_done. Tuesday, so normal hold rules: any signal covers 7:00 AM PT Wed Dec 16.

Live Rule A signal: none. All 11 live candidates were no trade, so nothing to trade tonight.

Shadow (not counted): SVRE, 1:19 PM PT (19 min after the close, 4 min past the cutoff). Entry 1.11, stop 1.3875, 144 sh at $40 risk (72 sh at $20), +5.7% vs the 1.05 close (need +10%), $5.96M AH $ volume, ATM flag unknown. It failed two filters: late, and faded too far. Cover 7:00 AM PT Wed Dec 16; still open. This settles the AH SPIKE tag from the 1:22 PM PT night list: SVRE did not qualify.

Pre-cover check for SVRE (web search):
- Earnings: no date found before the cover.
- Merger: a non-binding letter of intent for a reverse merger with Drew Therapeutics was reported Nov 25. No signing or closing date found, and no ticker or name change found.
- Reverse split: a 1-for-3 is listed with a Dec 2, 2026 date by two data sites, so before this signal. Not confirmed in a company filing. Nothing found taking effect Dec 16.
- Halt: no current halt found. MarketBeat mentions a 5-minute LULD pause (7:23 to 7:28 AM PT) without giving its date.
- Share supply: a Sep 28 filing describes a standby equity deal with Yorkville (up to $50M, through Oct 2028) and a resale registration. This is not a classic ATM; the logger's ATM flag stays "unknown".
- Gap: a 6-K dated about Dec 12 exists but could not be opened, so its contents are unchecked.
- Price after the entry: quote pages showed late after-hours prints of about $0.81 to $0.83, below the 1.11 entry. Not a result; the morning run records the cover.

No-trade candidates (11 live rows):
- Reasons (a row can have several): late (after 1:15 PM PT) 9; faded too far (under +10% vs the close) 7; price under $0.50 5 (FBLG, BDMD, CWD, LVWR, ZBAO); AH $ volume under $250k 3 (FBLG $244k, LVWR $191k, EJH $207k).
- Near misses: none on a single filter by a small margin. Closest:
  - EDBL was inside the window (1:11 PM PT, $691k AH $ volume, $1.75) and failed only the fade filter, but by a wide margin (-1.2% vs the close, need +10%).
  - CGTL failed only the time filter, also by a wide margin (1:46 PM PT, 31 min past the cutoff; +11.7% vs the close, $1.05M AH $ volume, $2.20).
  - FBLG was inside the window (1:13 PM PT) but failed three filters. Its AH $ volume was close ($244k vs $250k); its price ($0.06) and fade (-4.0%) were not.
- The shadow SVRE missed the time cutoff by 4 minutes, but would still have failed the +10% filter.

Watch only (not traded or counted):
- Late-surge: no rows today.
- Sympathy: sympathy.csv does not exist; nothing logged.

Running count: 2 of 30 live signals (YMAT Dec 3 +0.875R, NTH Dec 4 +2.508R), unchanged. No live signal on any logged evening since Dec 4 (Dec 7, 8, 9, 11, 14, 15). The Dec 10 evening is still missing from signals.csv and evening_done. https://github.com/Dan-Brenda/ttp-runner-watch/actions

Sources: [SVRE news on MarketBeat](https://www.marketbeat.com/stocks/NASDAQ/SVRE/news/), [SVRE splits on TradingKey](https://www.tradingkey.com/markets/stocks/svre/dividend-splits), [Reverse split notice, Nov 20 (Defense World)](https://www.defenseworld.net/2026/11/20/saverone-2014-stock-set-to-reverse-split-on-wednesday-december-2nd-nasdaqsvre.html), [SaverOne POS AM, Sep 28 (SEC)](https://www.sec.gov/Archives/edgar/data/0001894693/000121390026104160/ea0306838-posam2_saverone.htm)

## 2026-12-16 1:22 PM PT night list

Run: triggered 1:22 PM PT (cb5992b); runner-watch-bot committed 6d4c2c6 at 1:25 PM PT, under three minutes later. 126 names: 8 HOT, 13 MOVER, 105 WATCH (data 2026-12-16). HOT is up from 5 on Tuesday, against 12 on Monday.

Scorecard (Dec 15 night list, scored on today's Dec 16 session; "ran" = high +50% or more from the list price):
- HOT 0 of 5. Best: NANO (high +11.5%, close +8.4%) and YAAS (high +9.5%, close +5.6%). Weakest: GMEX (close -26.0%), SVRE (opened -24.1%, close -17.8%), TRUG (opened at its -9.1% high, close -13.9%). 2 of 5 closed green; GMEX, SVRE and TRUG never traded above Tuesday's close in the regular session.
- MOVER 0 of 17. Best: CD (high +24.5%, close +21.4%), GNLN (high +17.5%, close +4.4%), FISN (high +12.5%, close +10.7%). Weakest: ESYN (close -47.6%), OMSW (-42.6%), YSXT (-24.3%), CABO (-24.0%). 5 of 17 closed green; 5 of 17 never traded above Tuesday's close.
- WATCH 2 of 115: SEGG (high +91.6%, close +58.4%) and HCAI (high +75.3%, close +47.4%). FGL just missed (high +47.9%, close +24.4%); NXL reached +40.1% and closed -34.4%. SEGG opened -2.6%, while HCAI opened already up 58.3%, so most of its move came before the regular session.
- Both hits showed rel vol of 0.0x on Tuesday, the same as Tuesday's two WATCH hits (TRUG, SVRE). That is four WATCH hits in two sessions with no volume warning the day before.
- All-time: HOT 5 of 128 (3.9%, about 1 in 26), behind the backtest's 1 in 21. MOVER 12 of 279 (4.3%, about 1 in 23), ahead of the backtest's 1 in 30. WATCH 32 of 1407 (2.3%, about 1 in 44). HOT is past 50 scored names, but 5 hits against about 6 expected is well within chance. HOT is still not beating MOVER live.

HOT names tonight, what stands out:
- HCAI $3.64, +47.4% today, rel vol 29.0x (highest tonight), $110.0M traded vs $3.8M average (largest dollar volume among HOT names), 5 spike days, serial runner, biggest 20-day spike +90%, down 99% from 1-year high, AH +6.0%. Closed about 16% below its high (about 4.33).
- SEGG $0.79, +58.4%, rel vol 24.5x, $37.4M traded vs $1.5M average, 3 spike days, down 98% from 1-year high, AH -5.1%. Closed about 17% below its high (about 0.96).
- NXL $1.03, -34.4%, rel vol 8.6x, $20.9M traded, 3 spike days, biggest 20-day spike +66%, down 96% from 1-year high, AH -5.6%. Full reversal: the high was about 2.20, and the close is about 53% below it.
- GDHG $1.29, +8.4%, rel vol 8.4x, $12.6M traded, 4 spike days, serial runner, down nearly 100% from 1-year high, AH +1.6%. First green close after five straight lower ones on the scorecard; about 15% below its high.
- NWGL $3.26, -37.1%, rel vol 6.5x, $59.0M traded, 4 spike days, serial runner, biggest 20-day spike +353% (largest among HOT names), down 98% from 1-year high, AH -3.7%. Its implied Tuesday close of about 5.18 was over the list's $5 cap.
- YMAT $2.00, +9.9%, rel vol 5.1x, $9.1M traded, 9 spike days (most among HOT names), serial runner, down 98% from 1-year high, AH -2.5%. Opened at its +22.0% high and faded.
- ELOG $2.72, +3.0%, rel vol 3.9x, $22.9M traded, 8 spike days, serial runner, only 4% below its 1-year high, AH 0.0%. The outlier: heavy volume with little price movement. Its highs on the last six scored sessions were all under +5%.
- AUUD $1.17, -39.1%, rel vol 2.0x (right at the HOT cutoff), $8.1M traded, 3 spike days, biggest 20-day spike +173%, down 99% from 1-year high, AH -5.1%.
- 5 of 8 were up today, 3 of 8 fell 34% or more (NXL, NWGL, AUUD), so part of the HOT tier is volume on a down day. 7 of 8 are down 80%+ from the 1-year high. None are flagged shortable or easy to borrow by the scanner; the only names flagged both tonight are KYNB, NAUT, QSI and GLAS (all WATCH).

MOVER note: 5 of the 13 look like leveraged single-stock funds that rose together (CRWG +28.8%, SMCL +18.7%, NBIG +18.3%, SMCX +18.1%, NBIL +17.5%), not low-float runners.

AH SPIKE: no names carry the tag tonight (it needs +20% after hours at scan time). YSXT was closest at +17.9% (about 1.25), a MOVER that closed -24.3% today. Data is delayed about 16 minutes, so this is roughly the 1:09 PM PT price, and a later push would not show here. The Rule A entry window closed at 1:15 PM PT, so the 5:25 PM PT logger run decides whether anything qualified.
Other after-hours moves of 5% or more: HCAI +6.0% up; BRNX -7.4%, FCHL -6.5%, RBNE -6.1%, YFOR -6.0%, MEDS -5.8%, NXL -5.6%, ABTS -5.3%, FGL -5.2%, SEGG -5.1%, AUUD -5.1%, TRUG -5.1% down.

Repeats: 119 of tonight's 126 names were also on the Dec 15 list, and 111 on both Dec 15 and Dec 14, so WATCH is still mostly a standing list.
- HOT: NXL, YMAT and ELOG were HOT on Dec 14, WATCH on Dec 15, and are HOT again. HCAI, SEGG and GDHG were WATCH both nights. NWGL and AUUD were on neither list (both were WATCH earlier this month).
- None of Tuesday's 5 HOT names stayed HOT. To WATCH: TRUG, YAAS, SVRE. Off the list: GMEX (now about 0.50, at the $0.50 floor) and NANO (now about 5.32, over the $5 cap).
- MOVER repeats from Tuesday: XTND, FISN, OMSW, YSXT, CABO. FISN is on its third straight MOVER night. YSXT: fourth straight heavy down day (-11.4%, -26.0%, -36.1%, -24.3%).
- 6 names were on neither prior list: NWGL, AUUD (HOT); KYNB, SPWR, ATPC, YFOR (WATCH).

DAY-2 RUNNER: no names carry the tag tonight (it needs +100% on the day at the close). The largest gain at the close was SEGG at +58.4%.

Ops: no morning commits appear for today (no 1:22 AM or 4:07 AM PT premarket lists, and no 7:25 AM PT Rule A morning log). rule_a_state.json does not list 2026-12-16 in morning_done, so the SVRE shadow row from Dec 15 (entry 1.11, stop 1.3875, not counted) is still open with no 7:00 AM PT cover recorded. SVRE closed today at about 0.86. The Dec 10 evening is also still missing. https://github.com/Dan-Brenda/ttp-runner-watch/actions

Causes of the HCAI, SEGG, NXL, NWGL and AUUD moves were not checked.

Where to look, not a buy signal; Rule A rules and earnings check still apply.

## 2026-12-16 5:25 PM PT Rule A evening log

Run: triggered 5:26 PM PT (e7f95b8); rule-a-logger-bot committed 4be4bd8 at 5:26 PM PT, under a minute later.

Live Rule A signal: none. All 9 live candidates were no trade, so there is no entry, stop, share count, cover or ATM flag to report. No shadow rows today either, so no pre-cover check (earnings, merger, split, halt) was needed.

No-trade candidates (9 live rows):
- Reasons (a row can have several): faded too far (under +10% vs the close) 7; late (after 1:15 PM PT) 5; AH $ volume under $250k 2 (SMJF $127k, CLNE $18k); price under $0.50 2 (SMJF, ZNB).
- Near misses: none on a single filter by a small margin. Closest:
  - RZLT (1:08 PM PT, 3.83, $3.81M AH $ volume) and OMSW (1:09 PM PT, 0.57, $546k) failed only the fade filter, but by a wide margin: -5.2% and -4.8% vs the close, need +10%.
  - SMJF (1:08 PM PT) was in the window and passed the fade filter (+10.5%), but failed on price (0.31) and AH $ volume ($127k).
  - YSXT missed the time cutoff by 2 minutes (1:17 PM PT), but would still have failed the fade filter (-2.8%).
  - YMAT was close on the fade filter (+8.5%), but it came at 4:40 PM PT, 220 min after the close.
- YSXT was the closest name to an AH SPIKE tag on the 1:22 PM PT night list (+17.9%). It did not qualify.
- Largest AH $ volume: CSAI $14.8M and YMAT $9.0M, both more than 3 hours after the close.

Watch only (not traded or counted):
- Late-surge: no rows today.
- Sympathy: sympathy.csv does not exist; nothing logged.

Running count: 2 of 30 live signals (YMAT Dec 3 +0.875R, NTH Dec 4 +2.508R), unchanged. No live signal on any logged evening since Dec 4 (Dec 7, 8, 9, 11, 14, 15, 16).

Ops: 2026-12-16 is still not in morning_done, so the Dec 15 SVRE shadow row (entry 1.11, not counted) still has no 7:00 AM PT cover recorded. The Dec 10 evening is also still missing. https://github.com/Dan-Brenda/ttp-runner-watch/actions

## 2026-12-17 1:22 PM PT night list

Run: triggered 1:22 PM PT (c1218be); runner-watch-bot committed 3f58bc6 at 1:24 PM PT, about two minutes later. 124 names: 4 HOT, 18 MOVER, 102 WATCH (data 2026-12-17). HOT is down from 8 on Wednesday.

Scorecard (Dec 16 night list, scored on today's Dec 17 session; "ran" = high +50% or more from the list price):
- HOT 0 of 8. Best high: SEGG (+13.4%, close -3.9%), NXL (+11.7%, close -1.9%), ELOG (+5.1%, close +2.9%). Weakest close: GDHG (-22.5%), NWGL (-20.2%), HCAI (-16.2%), YMAT (-16.0%). Only ELOG closed green. 5 of 8 opened down 10% or more (GDHG, HCAI, YMAT, SEGG, AUUD), and 4 of 8 never traded above Wednesday's close in the regular session (HCAI, GDHG, YMAT, AUUD).
- MOVER 0 of 13. Best: the leveraged single-stock funds NBIL (high +26.0%, close +19.5%), NBIG (+25.4%, +18.8%), CRWG (+22.6%, +18.7%), SMCX (+21.5%, +21.2%), SMCL (+21.1%, +20.9%). OMSW reached +22.0% and closed -12.3%. Weakest: YSXT (close -13.5%). 7 of 13 closed green.
- WATCH 0 of 105. EPSM just missed (high +48.6%, close +20.6%). Next: AUC (high +40.2%, close +34.1%), SPWR (high +34.0%, close +26.7%). Largest drops: XHG (close -75.9%), MYND (-42.7%). 60 of 105 closed green.
- Not one of the 126 names ran +50%.
- All-time: HOT 5 of 136 (3.7%, about 1 in 27), behind the backtest's 1 in 21. MOVER 12 of 292 (4.1%, about 1 in 24), ahead of the backtest's 1 in 30. WATCH 32 of 1512 (2.1%, about 1 in 47). HOT is past 50 scored names, but 5 hits against about 6.5 expected is well within chance. HOT is still not beating MOVER live.

HOT names tonight, what stands out:
- IMCC $0.549, +50.1% today, rel vol 25.6x (highest tonight), $82.5M traded vs $2.7M average (largest dollar volume on the HOT tier), 2 spike days before today, biggest 20-day spike +63%, down nearly 100% from 1-year high, AH -3.6%. First time on any night list. Price is just above the $0.50 floor.
- TROO $3.495, +19.3%, rel vol 2.9x, $12.0M traded, 4 spike days, serial runner, 34% below its 1-year high, AH -0.7%. Closed about 7% below its high (about 3.74). Up from 1.25 on the Dec 7 list without a single scored +50% day; of the listed sessions since, only Dec 11 was red (-1.0%).
- ELOG $2.80, +2.9%, rel vol 2.8x, $20.4M traded, 8 spike days (most on the HOT tier), serial runner, 2% below its 1-year high, AH 0.0%. Same pattern as Wednesday: heavy volume, little price movement. Its highs on the last seven scored sessions were all about +5% or less.
- MRAL $4.585, +16.7%, rel vol 2.6x, $3.2M traded, 2 spike days, down 95% from 1-year high, AH 0.0%. Opened +12.0%, closed about 8% below its high (about 5.01).
- All 4 were up today, unlike Wednesday, when 3 of 8 were volume on a down day. IMCC is the only one with extreme volume; the other three sit between 2.6x and 2.9x, near the 2x cutoff. None are flagged shortable or easy to borrow by the scanner; the only names flagged both tonight are TGEN, NAUT, QSI and KYNB (all WATCH).

MOVER note: 6 of the 18 look like leveraged single-stock funds (SMCX +21.2%, NBIL +19.5%, NBIG +18.8%, CRWG +18.7%, OKLL +17.2%, RGTX +16.2%), not low-float runners. 12 of 18 were up today, 6 down.

AH SPIKE: no names carry the tag tonight (it needs +20% after hours at scan time). PASW was closest at +10.7% (about 0.89), a WATCH name that closed -17.9% today. Data is delayed about 16 minutes, so this is roughly the 1:08 PM PT price, and a later push would not show here. The Rule A entry window closed at 1:15 PM PT, so the 5:25 PM PT logger run decides whether anything qualified.
Other after-hours moves of 5% or more: VEEA +5.6%, LGHL +5.3% up; SEGG -8.2%, UFG -7.8%, TOPP -7.4%, NXL -5.2% down.

Repeats: 116 of tonight's 124 names were also on the Dec 16 list, and 111 on both Dec 16 and Dec 15, so WATCH is still mostly a standing list.
- HOT: ELOG is the only one of Wednesday's 8 HOT names to stay HOT (also HOT on Dec 11 and 14). TROO and MRAL were WATCH both prior nights and MOVER on Dec 14. IMCC is new.
- Wednesday's other HOT names: HCAI, NWGL, YMAT are MOVER on down days; SEGG, NXL, GDHG, AUUD are WATCH.
- MOVER repeats from Wednesday: CRWG, NBIL, NBIG, SMCX, OMSW, YSXT. OMSW and YSXT are on their third straight MOVER night. YSXT: fifth straight heavy down day (-11.4%, -26.0%, -36.1%, -24.3%, -13.5%).
- 5 names were on neither prior list: IMCC (HOT); CSAI, SES (MOVER); TGEN, CANG (WATCH). IMCC, CSAI and CANG have never been on a night list before. CSAI was also a late no-trade row in Wednesday's Rule A log ($14.8M AH $ volume); it closed +19.7% today.

DAY-2 RUNNER: no names carry the tag tonight (it needs +100% on the day at the close). The largest gain at the close was IMCC at +50.1%.

Ops:
- The Dec 15 SVRE shadow row is now closed, which settles Wednesday's open item. This morning's Rule A log (9963c15) recorded the Dec 16 7:00 AM PT cover at 0.7779 against the 1.11 entry: +1.14R, $43.60. It is a shadow row, so it does not count toward the 30 live signals.
- That morning log ran at 11:09 AM PT, not the scheduled 7:25 AM PT.
- The 1:22 AM PT premarket list ran today (no premarket movers with $100k+ volume); no commit appears for the 4:07 AM PT one.
- The Dec 10 evening Rule A log is still missing. https://github.com/Dan-Brenda/ttp-runner-watch/actions

Causes of the IMCC, TROO, MRAL, XHG and MYND moves were not checked.

Where to look, not a buy signal; Rule A rules and earnings check still apply.
