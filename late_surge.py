"""Late-surge fade shadow log (watch only, never traded or counted with Rule A).

Frozen rule from Prompt 11 Part D (research/results/late_surge/RULES_CARD.md and PREREGISTERED.md; G = 15%, candle by
1:30 PM PT). Passed its preregistered backtest once (2024-26: 65 trades, +0.37R) and an independent review confirmed it
with caveats (thin history, a few big winners carry it, shortability unknown). This log collects 30 live signals.

  12:30 price  = close of the last 1-min bar that starts 12:00-12:29 PM PT (none: no event)
  late surge   = official 1:00 PM PT close is 15%+ above the 12:30 price
  push         = after the close, a 1-min high at or above 1.10 x the official close
  combined high= highest 1-min high from the 12:30 PM bar through the current bar (regular + after hours)
  signal       = from the push bar on, the first 1-min close 20%+ below the combined high; only that candle counts:
                 starts by 1:30 PM PT, close still 10%+ above the 12:30 price, after-hours $ volume up to and including
                 it $250k+ (the 1:00 PM auction bar excluded), close $0.50+, official close under $20
  not Rule A   = skipped (status 'overlap') when frozen Rule A has a signal in the same stock that evening
  trade        = short the candle close, stop 25% above, cover 7:00 AM PT (4:59 PM PT before a weekend);
                 one per evening (first by time); no half days; earnings nights and next-day splits skipped
Rows go to late_surge.csv. 'shortable_at_ttp' and 'ttp_fill' are left blank for Daniel to fill in by hand.
"""
import csv, datetime as dt, os
import sec_tools as S

SURGE, PUSH, FADE, FLOOR, MIN_DVOL, MIN_PX, MAX_PX, STOP = 0.15, 0.10, 0.20, 0.10, 250_000, 0.50, 20.0, 0.25
CUTOFF = dt.time(13, 30)
FIELDS = ['signal_date', 'phase', 'symbol', 'status', 'reason', 'p1230', 'close_1pm', 'surge_pct', 'comb_high',
          'entry_time_pt', 'entry', 'pct_above_1230', 'ah_dollar_vol', 'stop', 'price_1min_later', 'shares',
          'shortable_at_ttp', 'ttp_fill', 'exit_time_pt', 'exit', 'R', 'pnl_usd']


def path(P):
    return os.path.join(os.path.dirname(P['csv']), 'late_surge.csv')


def load(P):
    f = path(P)
    return list(csv.DictReader(open(f, newline=''))) if os.path.exists(f) else []


def save(P, rows):
    rows.sort(key=lambda r: (r['signal_date'], r['entry_time_pt'], r['symbol']))
    with open(path(P), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction='ignore')
        w.writeheader(); w.writerows(rows)


def detect(bars, close0, d, c_t, PT):
    """Returns a dict for the one candidate candle, or None. Uses nothing after the candle."""
    t1200, t1230 = dt.datetime.combine(d, dt.time(12, 0), PT), dt.datetime.combine(d, dt.time(12, 30), PT)
    pre = [b for b in bars if t1200 <= b['t'] < t1230]
    if not pre:
        return None
    p1230 = pre[-1]['c']
    if close0 < p1230 * (1 + SURGE):
        return None
    hi, pushed = 0.0, False
    for i, b in enumerate(bars):
        if b['t'] < t1230:
            continue
        hi = max(hi, b['h'])
        if b['t'] < c_t:
            continue
        if not pushed and b['h'] >= close0 * (1 + PUSH):
            pushed = True
        if pushed and b['c'] <= hi * (1 - FADE):
            dvol = sum(x['v'] * x['c'] for x in bars if c_t < x['t'] <= b['t'])
            why = []
            if b['t'].astimezone(PT).time() > CUTOFF: why.append('candle after 1:30 PM PT')
            if b['c'] < p1230 * (1 + FLOOR): why.append('less than 10% above the 12:30 price')
            if dvol < MIN_DVOL: why.append(f'AH $ volume ${dvol / 1000:.0f}k < $250k')
            if b['c'] < MIN_PX: why.append('under $0.50')
            if close0 >= MAX_PX: why.append('close $20 or more')
            nxt = bars[i + 1]['c'] if i + 1 < len(bars) else ''
            return dict(t=b['t'], entry=b['c'], p1230=p1230, hi=hi, dvol=dvol, why=why, nxt=nxt)
    return None


def evening(d, L, P):
    """Called by rule_a_logger.evening after the Rule A screen. Returns summary lines."""
    ev = getattr(L, '_EVENING', None)
    if not ev or ev['early']:
        return []
    close, hourly, c_t, ses = ev['close'], ev['hourly'], ev['c_t'], ev['ses']
    cands = sorted(s for s, b in hourly.items() if s in close and close[s] < MAX_PX
                   and max(x['h'] for x in b) >= (1 + PUSH) * close[s]
                   and sum(x['v'] * (x.get('vw') or x['c']) for x in b) >= 200_000)
    if not cands:
        return ['\n**Late-surge fade (shadow, watch only)**: no after-hours pushes of 10%+ tonight.']
    start = dt.datetime.combine(d, dt.time(12, 0), L.PT)
    mb = L.bars(cands, '1Min', start, ses['post'] - dt.timedelta(seconds=1), 100)
    found = []
    for s in cands:
        b = sorted(mb.get(s, []), key=lambda x: x['t'])
        x = detect(b, close[s], d, c_t, L.PT)
        if not x:
            continue
        ra = L.detect(s, [y for y in b if y['t'] >= c_t], close[s], c_t)
        x.update(symbol=s, close0=close[s], rule_a=bool(ra and not ra['why']))
        found.append(x)
    if not found:
        return ['\n**Late-surge fade (shadow, watch only)**: no late-surge candle tonight.']
    nd = L.next_trading_day(d)
    try:
        split_syms = L.splits_on(sorted({x['symbol'] for x in found}), nd)
    except Exception:
        split_syms = set()
    exit_t, same_evening = L.exit_plan(d)
    rows, new, taken = load(P), [], 0
    for x in sorted(found, key=lambda x: (x['t'], x['symbol'])):
        why = list(x['why'])
        status = 'no trade'
        if x['rule_a']:
            status, why = 'overlap', ['Rule A signal in this stock tonight: trade it as Rule A']
        if not why and x['symbol'] in split_syms:
            why.append(f'split takes effect {nd}')
        if not why and S.available():
            try:
                cik = S.cik_of(x['symbol'])
                if cik and any('2.02' in f['items'] for f in
                               S.eight_ks(cik, dt.datetime.combine(d, dt.time(6, 30), L.PT), x['t'])):
                    why.append('earnings report today (TTP: no earnings-night holds)')
            except Exception:
                pass
        if not why and taken >= 1:
            why.append('not the first late-surge signal tonight')
        if not why:
            status, taken = 'open', taken + 1
        new.append(dict(signal_date=str(d), phase='late-surge', symbol=x['symbol'], status=status, reason='; '.join(why),
                        p1230=round(x['p1230'], 4), close_1pm=round(x['close0'], 4),
                        surge_pct=round((x['close0'] / x['p1230'] - 1) * 100, 1), comb_high=round(x['hi'], 4),
                        entry_time_pt=L.pt(x['t']), entry=round(x['entry'], 4),
                        pct_above_1230=round((x['entry'] / x['p1230'] - 1) * 100, 1), ah_dollar_vol=round(x['dvol']),
                        stop=round(x['entry'] * (1 + STOP), 4) if status == 'open' else '',
                        price_1min_later=x['nxt'], shares='', shortable_at_ttp='', ttp_fill='',
                        exit_time_pt='', exit='', R='', pnl_usd=''))
    cover = 'cover 4:59 PM PT tonight (no weekend holds)' if same_evening else f'cover 7:00 AM PT {nd}'
    L_ = ['\n**Late-surge fade (shadow, watch only, not traded or counted)**']
    for r in new:
        if r['status'] == 'open':
            L_.append(f"- SHADOW SIGNAL **{r['symbol']}**: short @ {r['entry']} at {r['entry_time_pt'][11:]} PT, stop {r['stop']}, "
                      f"{cover} (12:30 price {r['p1230']}, surged {r['surge_pct']}% into the close, AH ${int(r['ah_dollar_vol']) // 1000}k). "
                      f"If you can, note whether TTP showed shares to short.")
        else:
            L_.append(f"- {r['symbol']} {r['entry_time_pt'][11:]} PT @ {r['entry']}: {r['status']}, {r['reason']}")
    closed = [L.close_row(r) for r in new if r['status'] == 'open'] if same_evening else []
    save(P, rows + new)
    L_ += [c for c in closed if c]
    return L_


def morning(d, L, P):
    rows, lines = load(P), []
    for r in rows:
        if r['status'] != 'open':
            continue
        sd = dt.date.fromisoformat(r['signal_date'])
        if L.exit_plan(sd)[0].astimezone(L.PT).date() > d:
            continue
        line = L.close_row(r)
        if line:
            lines.append(line)
    if lines:
        save(P, rows)
        lines.insert(0, '\n**Late-surge fade (shadow, watch only)**')
    return lines


def weekly(P):
    rows = [r for r in load(P) if r['status'] in ('stopped', 'covered')]
    if not rows:
        return '- Late-surge fade (shadow, backtest +0.37R): no closed signals yet (0/30).'
    R = [float(r['R']) for r in rows]
    short = [r for r in rows if r.get('shortable_at_ttp')]
    ok = sum(1 for r in short if r['shortable_at_ttp'].strip().lower() in ('y', 'yes', 'true', '1'))
    s = (f'- Late-surge fade (shadow, backtest +0.37R): {len(R)}/30 closed, mean {sum(R) / len(R):+.2f}R, '
         f'win {sum(1 for v in R if v > 0) / len(R):.0%}')
    if short:
        s += f', shortable at TTP {ok}/{len(short)} noted'
    return s + ('. Stop rules: under 6 of 10 shortable; mean at or below -0.30R at 15; below 0 at 30.')
