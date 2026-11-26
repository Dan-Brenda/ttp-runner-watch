"""Rule A signal logger: records every Rule A signal and its result, to compare live with the backtest.

Same rules as the corrected backtest (research/strategies/rule_a.py, N=15 min, S=10%):
  close     = OFFICIAL 1:00 PM PT close (daily bar close)
  spike     = an after-hours 1-min bar's high >= close x 1.20
  candidate = from the spike bar on, the FIRST 1-min bar that CLOSES <= running AH high x 0.80
              (one per stock per evening; if it fails a filter there is no trade for that stock)
  filters   = bar starts by 1:15 PM PT, close >= close x 1.10, AH $ volume (volume x close of AH bars
              up to and including the candle, NOT counting the 1:00 PM bar = closing auction) >= $250k,
              candle close >= $0.50, official close < $20
  only the FIRST qualifying signal of the evening is taken; a split taking effect next morning = no trade
  trade     = short at the candle close, stop 25% above, cover at the open of the first bar at/after
              7:00 AM PT next trading day (stop fills at the stop, or the bar's open if it gapped)
  R         = after 1% slippage per side (backtest: +0.33R per trade incl. $1.50 commission at $40)
  phase     = 'live' from Mon 2026-11-23 (the forward test); earlier signals are 'pre-log'; early-close
              days (1:00 PM ET close, window 10:00-10:15 AM PT) are 'watch-only'. Only 'live' is ever
              counted in the Friday stats or the 30-signal forward test
  shadow    = the looser variant (candle by 1:30 PM PT, still +5% above the close, other filters the same).
              When its first signal of the evening is not the live trade, it is logged as phase 'shadow' and
              its result tracked, but it is never traded or counted. Not used on early-close days
  atm flag  = 'atm_in_place' (yes/no/unknown) on every signal: an ATM prospectus supplement in the last year plus a
              shelf, from SEC EDGAR, using only filings accepted before the entry candle. Watch only: Prompt 9 found
              Rule A did ~0.16R worse on these, on too few trades to make it a rule (needs the SEC_USER_AGENT secret)
  sympathy  = the evening and morning runs also keep the sympathy-fade paper log (sympathy.py, sympathy.csv)
  late surge= and the late-surge fade shadow log (late_surge.py, late_surge.csv), Prompt 11 Part D's frozen rule
  weekends  = TTP day accounts cannot hold over a weekend: when a weekend falls before the next trading
              day (normally Friday signals), the trade covers at the last 1-min bar before after-hours
              ends that same evening (4:59 PM PT; 1:59 PM PT on early-close days) instead of 7:00 AM PT.
              The evening run closes these out right away

Usage (all times PT; free Alpaca data is delayed 15 min):
  python rule_a_logger.py evening [--date YYYY-MM-DD]   after 5:16 PM PT: log that evening's signals
  python rule_a_logger.py morning [--date YYYY-MM-DD]   after 7:16 AM PT: fill in results of open signals
  python rule_a_logger.py weekly                         running live stats vs the backtest
Options: --dir PATH (where signals.csv / state live, default this folder), --force (redo a date).
Writes signals.csv, rule_a_state.json and rule_a_summary.md (posted to the GitHub issue by the workflow).
Plain Python 3.9+, no installs.
"""
import argparse, csv, datetime as dt, json, math, os, re, sys, time, urllib.error, urllib.parse, urllib.request
from zoneinfo import ZoneInfo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sec_tools, sympathy, late_surge
_EVENING = None

HERE = os.path.dirname(os.path.abspath(__file__))
PT, ET, UTC = ZoneInfo('America/Los_Angeles'), ZoneInfo('America/New_York'), dt.timezone.utc

SPIKE, FADE, STILL_UP, MAX_MIN = 0.20, 0.20, 0.10, 15
SHADOW_MAX_MIN, SHADOW_STILL_UP = 30, 0.05      # looser variant tracked as 'shadow' (watch only)
MIN_DVOL, MIN_PX, MAX_PX, STOP = 250_000, 0.50, 20.0, 0.25
EXIT_PT = dt.time(7, 0)
SLIP, COMMISSION = 0.01, 1.50
BACKTEST_R, WARN_GAP, WARN_MIN_TRADES = 0.33, 0.5, 20
FORWARD_START, FORWARD_TARGET = dt.date(2026, 11, 23), 30   # forward test: only signals from this date count

FIELDS = ['signal_date', 'phase', 'symbol', 'status', 'reason', 'entry_time_pt', 'entry', 'stop', 'shares', 'risk_usd',
          'close_1pm', 'pct_above_close', 'ah_dollar_vol', 'minutes_after_close',
          'exit_time_pt', 'exit', 'R', 'pnl_usd', 'atm_in_place']
DEFAULT_SIZING = {   # same formula as the TradingView / thinkorswim TTP sizing inputs
    'account_size': 5000, 'normal_risk_pct': 0.8, 'daily_pause_pct': 2.0, 'loss_so_far_today': 0,
    'max_loss_room_left': 874.61, 'ext_hours_buying_power': 5000, 'max_trades_per_evening': 1,
    'worst_gap_multiple': 2.5, 'sympathy_paper_risk': 300}


# ----------------------------------------------------------------------------- Alpaca
def keys():
    if os.environ.get('ALPACA_KEY') and os.environ.get('ALPACA_SECRET'):
        return {'APCA-API-KEY-ID': os.environ['ALPACA_KEY'], 'APCA-API-SECRET-KEY': os.environ['ALPACA_SECRET']}
    for p in (os.path.join(HERE, '..', 'Keys', 'alpaca_keys.txt'), os.path.join(HERE, '..', '..', 'Keys', 'alpaca_keys.txt'),
              os.path.expanduser(r'~\Documents\TTP-Trading\Keys\alpaca_keys.txt')):
        if os.path.exists(p):
            k, s = [l.strip() for l in open(p, encoding='utf-8-sig') if l.strip()][:2]
            return {'APCA-API-KEY-ID': k, 'APCA-API-SECRET-KEY': s}
    sys.exit('Alpaca keys not found (env ALPACA_KEY/ALPACA_SECRET or TTP-Trading\\Keys\\alpaca_keys.txt).')


H = None
_last = [0.0]


def get(url):
    for a in range(8):
        w = 0.31 - (time.time() - _last[0])
        if w > 0:
            time.sleep(w)
        _last[0] = time.time()
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=60))
        except urllib.error.HTTPError as e:
            if e.code == 429 or e.code >= 500:
                time.sleep(5 * (a + 1)); continue
            raise RuntimeError(f'Alpaca {e.code}: {e.read()[:200]!r} for {url[:120]}')
        except Exception:
            time.sleep(3)
    raise RuntimeError('Alpaca not responding: ' + url[:120])


def bars(symbols, timeframe, start, end, batch):
    # the free plan refuses SIP data from the last 15 minutes (HTTP 403), so never ask for it
    end = min(end, dt.datetime.now(UTC) - dt.timedelta(minutes=16))
    out = {}
    for i in range(0, len(symbols), batch):
        tok = None
        while True:
            p = dict(symbols=','.join(symbols[i:i + batch]), timeframe=timeframe, start=iso(start), end=iso(end),
                     feed='sip', adjustment='raw', limit=10000)
            if tok:
                p['page_token'] = tok
            j = get('https://data.alpaca.markets/v2/stocks/bars?' + urllib.parse.urlencode(p))
            for s, b in (j.get('bars') or {}).items():
                out.setdefault(s, []).extend(b)
            tok = j.get('next_page_token')
            if not tok:
                break
    for b in out.values():
        for x in b:
            x['t'] = dt.datetime.fromisoformat(x['t'].replace('Z', '+00:00'))
    return out


def iso(t):
    return t.astimezone(UTC).strftime('%Y-%m-%dT%H:%M:%SZ') if isinstance(t, dt.datetime) else str(t)


_cal = {}


def calendar(d0, d1):
    for base in ('https://paper-api.alpaca.markets', 'https://api.alpaca.markets'):
        try:
            rows = get(f'{base}/v2/calendar?start={d0}&end={d1}')
            break
        except Exception:
            rows = None
    if rows is None:
        sys.exit('Could not load the market calendar from Alpaca.')
    for r in rows:
        d = dt.date.fromisoformat(r['date'])
        o = dt.datetime.combine(d, dt.time.fromisoformat(r['open']), ET)
        c = dt.datetime.combine(d, dt.time.fromisoformat(r['close']), ET)
        sc = str(r.get('session_close') or '2000').replace(':', '').zfill(4)        # after-hours end, ET
        post = dt.datetime.combine(d, dt.time(int(sc[:2]), int(sc[2:])), ET)
        _cal[d] = dict(open=o, close=c, post=post, half=c.time() != dt.time(16, 0))
    return _cal


def session(d):
    if not _cal:
        calendar(d - dt.timedelta(days=40), d + dt.timedelta(days=40))
    return _cal.get(d)


def next_trading_day(d):
    for k in range(1, 15):
        if session(d + dt.timedelta(days=k)):
            return d + dt.timedelta(days=k)


def universe():
    for base in ('https://paper-api.alpaca.markets', 'https://api.alpaca.markets'):
        try:
            a = get(base + '/v2/assets?status=active&asset_class=us_equity')
            break
        except Exception:
            a = None
    if not a:
        sys.exit('Could not load the stock list from Alpaca.')
    return sorted(x['symbol'] for x in a if x['exchange'] in ('NASDAQ', 'NYSE', 'AMEX')
                  and re.fullmatch(r'[A-Z]{1,5}', x['symbol']))


def splits_on(symbols, d):
    """Symbols with a recorded split taking effect on day d (raw prices would jump overnight)."""
    out = set()
    for i in range(0, len(symbols), 50):
        p = dict(symbols=','.join(symbols[i:i + 50]), types='forward_split,reverse_split', start=str(d), end=str(d))
        j = get('https://data.alpaca.markets/v1/corporate-actions?' + urllib.parse.urlencode(p))
        for v in (j.get('corporate_actions') or {}).values():
            for x in v:
                out.add(x.get('symbol')); out.add(x.get('new_symbol'))
    return out


# ----------------------------------------------------------------------------- files
def paths(base):
    return dict(csv=os.path.join(base, 'signals.csv'), state=os.path.join(base, 'rule_a_state.json'),
                summary=os.path.join(base, 'rule_a_summary.md'), sizing=os.path.join(base, 'rule_a_sizing.json'))


def load_rows(P):
    return list(csv.DictReader(open(P['csv'], newline=''))) if os.path.exists(P['csv']) else []


def save_rows(P, rows):
    rows.sort(key=lambda r: (r['signal_date'], r['entry_time_pt'] or '99', r['symbol']))
    with open(P['csv'], 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction='ignore')
        w.writeheader(); w.writerows(rows)


def load_state(P):
    return json.load(open(P['state'])) if os.path.exists(P['state']) else {'evening_done': [], 'morning_done': [], 'weekly_done': []}


def save_state(P, s):
    json.dump(s, open(P['state'], 'w'), indent=1)


def write_summary(P, text, post=True):
    open(P['summary'], 'w', encoding='utf-8').write(text + '\n')
    gh = os.environ.get('GITHUB_OUTPUT')
    if gh:
        open(gh, 'a').write(f'post={"true" if post else "false"}\n')
    print(text)


def load_sizing(P):
    return {**DEFAULT_SIZING, **(json.load(open(P['sizing'])) if os.path.exists(P['sizing']) else {})}


def sizing(P):
    if not os.path.exists(P['sizing']):
        json.dump(DEFAULT_SIZING, open(P['sizing'], 'w'), indent=1)
    s = {**DEFAULT_SIZING, **json.load(open(P['sizing']))}
    n = max(1, int(s['max_trades_per_evening']))
    cap_risk = s['account_size'] * s['normal_risk_pct'] / 100
    cap_pause = max(0.0, s['account_size'] * s['daily_pause_pct'] / 100 - s['loss_so_far_today']) / (s['worst_gap_multiple'] * n)
    cap_dd = max(0.0, s['max_loss_room_left']) / (s['worst_gap_multiple'] * n * 2)
    risk = min(cap_risk, cap_pause, cap_dd)

    def shares(px):
        return max(0, min(math.floor(risk / (px * STOP)), math.floor(s['ext_hours_buying_power'] / n / px)))
    return risk, shares


def phase(d, early=False):
    """'live' counts in the forward test. 'pre-log' = logged after the fact before the forward test
    started; 'watch-only' = early-close day (1:00 PM ET close); 'shadow' = looser variant. None is ever counted."""
    if early:
        return 'watch-only'
    return 'live' if d >= FORWARD_START else 'pre-log'


def tag(r):
    return {'pre-log': ' (pre-log, not counted)',
            'watch-only': ' (watch-only: early close, not counted)',
            'shadow': ' (SHADOW: looser 1:30 PM PT / +5% rule, watch only, not traded or counted)',
            'late-surge': ' (late-surge shadow, watch only, not traded or counted)'}.get(r.get('phase'), '')


def pt(t):
    return t.astimezone(PT).strftime('%Y-%m-%d %H:%M')


def weekend_before_next(sd):
    """True when a Saturday falls between signal day sd and the next trading day (TTP: no weekend holds)."""
    nd = next_trading_day(sd)
    return any((sd + dt.timedelta(days=k)).weekday() == 5 for k in range(1, (nd - sd).days))


def exit_plan(sd):
    """(exit time, same_evening). Normally 7:00 AM PT next trading day; before a weekend, the last
    1-min bar before after-hours ends on the signal day."""
    if weekend_before_next(sd):
        return session(sd)['post'] - dt.timedelta(minutes=1), True
    return dt.datetime.combine(next_trading_day(sd), EXIT_PT, PT), False


def close_row(r):
    """Fill in the result of an open row if its exit time has passed. Returns a summary line, or None if
    not due yet. Leaves the row open (with a note) when there are no trades to cover at."""
    sd = dt.date.fromisoformat(r['signal_date'])
    exit_t, same_evening = exit_plan(sd)
    end = session(sd)['post'] if same_evening else exit_t + dt.timedelta(minutes=15)
    if dt.datetime.now(UTC) < (end if same_evening else exit_t + dt.timedelta(minutes=1)) + dt.timedelta(minutes=16):
        return None
    entry_t = dt.datetime.fromisoformat(r['entry_time_pt']).replace(tzinfo=PT)
    b = sorted(bars([r['symbol']], '1Min', entry_t + dt.timedelta(minutes=1), end - dt.timedelta(seconds=1), 1)
               .get(r['symbol'], []), key=lambda x: x['t'])
    e, stop = float(r['entry']), float(r['stop'])
    out = None
    for x in b:
        if x['t'] >= exit_t:
            out = ('covered', x['t'], x['o']); break
        if x['h'] >= stop:
            out = ('stopped', x['t'], max(stop, x['o'])); break
    if out is None and same_evening and b:            # no bar in the last minute: cover at the last trade
        out = ('covered', b[-1]['t'], b[-1]['c'])
    if out is None:
        last = b[-1]['t'].astimezone(PT).strftime('%a %b %d %I:%M %p') if b else 'none'
        if 'halt or ticker change' not in (r.get('reason') or ''):
            r['reason'] = (r.get('reason') or '') + ('; ' if r.get('reason') else '') + \
                f'no trades after {last} PT: check for a halt or ticker change'
        return (f"- {r['symbol']}{tag(r)}: no trades at or after the {exit_t.astimezone(PT):%I:%M %p} PT exit "
                f"(last trade {last} PT). Possible halt or ticker change; still open, needs a manual check.")
    R = result(e, out[2])
    r.update(status=out[0], exit_time_pt=pt(out[1]), exit=round(out[2], 4), R=round(R, 3),
             pnl_usd=round(int(r['shares'] or 0) * (e * (1 - SLIP) - out[2] * (1 + SLIP)) - COMMISSION, 2))
    how = ' (same-evening cover: no weekend holds)' if same_evening else ''
    return (f"- **{r['symbol']}**{tag(r)} {out[0]}{how} at {r['exit_time_pt'][11:]} PT @ {r['exit']}: **{R:+.2f}R** "
            f"(${r['pnl_usd']}, short {r['shares']} @ {e}, after 1% slippage per side)")


# ----------------------------------------------------------------------------- evening
def detect(sym, ah, close_px, close_t):
    """First 20%-fade candle after a 20% spike over the official close. Uses nothing after the candle."""
    trig = [i for i, b in enumerate(ah) if b['h'] >= close_px * (1 + SPIKE)]
    if not trig:
        return None
    run_high = 0.0
    for b in ah[trig[0]:]:
        run_high = max(run_high, b['h'])
        if b['c'] <= run_high * (1 - FADE):
            upto = [x for x in ah if close_t < x['t'] <= b['t']]          # skip the 1:00 PM auction bar
            dvol = sum(x['v'] * x['c'] for x in upto)
            minutes = (b['t'] - close_t).total_seconds() / 60
            why = []
            if minutes > MAX_MIN: why.append(f'late ({minutes:.0f} min after the close)')
            if b['c'] < close_px * (1 + STILL_UP): why.append(f"faded too far ({(b['c'] / close_px - 1) * 100:+.1f}%, need +10%)")
            if dvol < MIN_DVOL: why.append(f'AH $ volume ${dvol / 1000:.0f}k < $250k')
            if b['c'] < MIN_PX: why.append('price under $0.50')
            if close_px >= MAX_PX: why.append('close $20 or more')
            loose = (minutes <= SHADOW_MAX_MIN and b['c'] >= close_px * (1 + SHADOW_STILL_UP) and dvol >= MIN_DVOL
                     and b['c'] >= MIN_PX and close_px < MAX_PX)
            return dict(symbol=sym, t=b['t'], entry=b['c'], close=close_px, dvol=dvol, minutes=minutes, why=why,
                        loose=loose)
    return None


def evening(d, P, force=False):
    st = load_state(P)
    if str(d) in st['evening_done'] and not force:
        print(f'Evening {d} already logged.'); return write_summary(P, '', post=False)
    ses = session(d)
    if not ses:
        return write_summary(P, f'No market session on {d}: no Rule A.', post=False)
    early = ses['half']   # early close: same rules from the 1:00 PM ET close, logged as watch-only
    if dt.datetime.now(UTC) < ses['post'] + dt.timedelta(minutes=16):
        sys.exit(f"After-hours data for {d} is not complete yet (run after {(ses['post'] + dt.timedelta(minutes=16)).astimezone(PT):%I:%M %p} PT).")
    syms = universe()
    print(f'{d}: {len(syms)} stocks; daily bars...', flush=True)
    day0 = dt.datetime.combine(d, dt.time(0), ET)
    daily = bars(syms, '1Day', day0, day0 + dt.timedelta(hours=23), 200)
    close = {s: b[0]['c'] for s, b in daily.items() if b and b[0]['t'].astimezone(ET).date() == d and b[0]['v'] > 0}
    cands = sorted(s for s, c in close.items() if c < MAX_PX)
    c_t = ses['close']
    print(f'  {len(cands)} under $20; after-hours hourly bars...', flush=True)
    hourly = bars(cands, '1Hour', c_t, c_t + dt.timedelta(hours=2) - dt.timedelta(seconds=1), 200)
    global _EVENING
    _EVENING = dict(close=close, hourly=hourly, c_t=c_t, ses=ses, early=early)
    keep = sorted(s for s, b in hourly.items()
                  if max(x['h'] for x in b) >= 1.19 * close[s] and sum(x['v'] * (x.get('vw') or x['c']) for x in b) >= 200_000)
    print(f'  {len(keep)} spiked; minute bars...', flush=True)
    minute = bars(keep, '1Min', c_t, ses['post'] - dt.timedelta(seconds=1), 100) if keep else {}
    found = [x for x in (detect(s, sorted(minute.get(s, []), key=lambda b: b['t']), close[s], c_t) for s in keep) if x]
    nd = next_trading_day(d)
    valid = sorted([x for x in found if not x['why']], key=lambda x: (x['t'], x['symbol']))
    check = sorted({x['symbol'] for x in found if not x['why'] or x['loose']})
    split_syms = splits_on(check, nd) if check else set()
    risk, shares = sizing(P)
    taken = 0
    rows = [r for r in load_rows(P) if not (force and r['signal_date'] == str(d))]
    new = []
    for x in sorted(found, key=lambda x: (x['t'], x['symbol'])):
        if not x['why'] and x['symbol'] in split_syms:
            x['why'].append(f'split takes effect {nd}')
        if not x['why'] and taken >= DEFAULT_SIZING['max_trades_per_evening']:
            x['why'].append('not the first signal of the evening')
        sh = shares(x['entry'])
        if not x['why'] and sh < 1:
            x['why'].append('size 0 at current sizing')
        status = 'no trade' if x['why'] else 'open'
        taken += status == 'open'
        new.append(dict(signal_date=str(d), phase=phase(d, early), symbol=x['symbol'], status=status, reason='; '.join(x['why']),
                        entry_time_pt=pt(x['t']), entry=round(x['entry'], 4),
                        stop=round(x['entry'] * (1 + STOP), 4) if status == 'open' else '',
                        shares=sh if status == 'open' else '', risk_usd=round(risk, 2) if status == 'open' else '',
                        close_1pm=round(x['close'], 4), pct_above_close=round((x['entry'] / x['close'] - 1) * 100, 1),
                        ah_dollar_vol=round(x['dvol']), minutes_after_close=round(x['minutes']),
                        exit_time_pt='', exit='', R='', pnl_usd=''))
    # shadow: the looser variant's first signal of the evening, if it is not the live trade
    shadow = None
    if not early:
        loose = [(x, r) for x, r in zip(sorted(found, key=lambda x: (x['t'], x['symbol'])), new)
                 if x['loose'] and x['symbol'] not in split_syms]
        if loose and loose[0][1]['status'] == 'no trade' and shares(loose[0][0]['entry']) >= 1:
            x, shadow = loose[0]
            shadow.update(phase='shadow', status='open', stop=round(x['entry'] * (1 + STOP), 4),
                          shares=shares(x['entry']), risk_usd=round(risk, 2))
    for r in new:
        if r['status'] == 'open':
            r['atm_in_place'], note = sec_tools.atm_in_place(
                r['symbol'], dt.datetime.fromisoformat(r['entry_time_pt']).replace(tzinfo=PT))
            r['atm_note'] = note
    exit_t, same_evening = exit_plan(d)
    closed = [close_row(r) for r in new if r['status'] == 'open'] if same_evening else []
    save_rows(P, rows + new)
    st['evening_done'] = sorted(set(st['evening_done']) | {str(d)}); save_state(P, st)
    cover = (f"cover by {(exit_t + dt.timedelta(minutes=1)).astimezone(PT):%I:%M %p}".replace(' 0', ' ') + ' PT today (no weekend holds)'
             if same_evening else f'cover 7:00 AM PT {nd}')
    L = [f'**Rule A evening {d}** ({len(keep)} after-hours spikers checked, data delayed 15 min)']
    if early:
        L.append(f"_Early close today ({c_t.astimezone(PT):%I:%M %p} PT): Rule A window "
                 f"{c_t.astimezone(PT):%I:%M}-{(c_t + dt.timedelta(minutes=MAX_MIN)).astimezone(PT):%I:%M %p} PT, "
                 f"signals are WATCH-ONLY and never count toward the forward test._")
    t = [r for r in new if r['shares'] != '' and r['phase'] != 'shadow']
    if t:
        for r in t:
            L.append(f"- SIGNAL **{r['symbol']}**{tag(r)}: short {r['shares']} sh @ {r['entry']} at {r['entry_time_pt'][11:]} PT, "
                     f"stop {r['stop']}, risk ${r['risk_usd']}, {cover} "
                     f"(close {r['close_1pm']}, +{r['pct_above_close']}%, AH ${int(r['ah_dollar_vol']) // 1000}k). "
                     f"ATM in place: {r.get('atm_in_place') or 'unknown'}"
                     f"{' (watch: Prompt 9 found these ~0.16R worse; not a rule)' if r.get('atm_in_place') == 'yes' else ''}")
    else:
        L.append('- No Rule A trade this evening.')
    if shadow:
        L.append(f"- SHADOW {shadow['symbol']} (watch only, looser 1:30 PM PT / +5% rule; failed live rule: {shadow['reason']}): "
                 f"would short {shadow['shares']} sh @ {shadow['entry']} at {shadow['entry_time_pt'][11:]} PT, "
                 f"stop {shadow['stop']}, {cover}. ATM in place: {shadow.get('atm_in_place') or 'unknown'}. Not traded, not counted.")
    if closed:
        L.append('\nClosed this evening:')
        L += [c for c in closed if c]
    nt = [r for r in new if r['status'] == 'no trade']
    if nt:
        L.append('\nFirst fade candles that did not qualify:')
        L += [f"- {r['symbol']} {r['entry_time_pt'][11:]} PT @ {r['entry']}: {r['reason']}" for r in nt[:15]]
    try:
        L += sympathy.evening(d, sys.modules[__name__], P, float(load_sizing(P).get('sympathy_paper_risk', 300)))
    except Exception as e:
        L.append(f'\n- Sympathy fade (paper): run failed ({str(e)[:120]}).')
    try:
        L += late_surge.evening(d, sys.modules[__name__], P)
    except Exception as e:
        L.append(f'\n- Late-surge shadow: run failed ({str(e)[:120]}).')
    write_summary(P, '\n'.join(L))


# ----------------------------------------------------------------------------- morning
def result(entry, exit_):
    e, x = entry * (1 - SLIP), exit_ * (1 + SLIP)
    return (e - x) / e / STOP


def morning(d, P, force=False):
    st = load_state(P)
    if str(d) in st['morning_done'] and not force:
        print(f'Morning {d} already done.'); return write_summary(P, '', post=False)
    if not session(d):
        return write_summary(P, f'No market session on {d}.', post=False)
    exit_t = dt.datetime.combine(d, EXIT_PT, PT)
    if dt.datetime.now(UTC) < exit_t + dt.timedelta(minutes=17):
        sys.exit('7:00 AM PT data is not available yet (run after 7:17 AM PT).')
    rows = load_rows(P)
    L, done = [f'**Rule A morning {d}**'], 0
    for r in rows:
        if r['status'] != 'open':
            continue
        sd = dt.date.fromisoformat(r['signal_date'])
        if exit_plan(sd)[0].astimezone(PT).date() > d:   # not due yet; earlier due dates are retried (catch-up)
            continue
        line = close_row(r)
        if line is None:
            continue
        done += r['status'] != 'open'
        L.append(line)
    if done == 0 and len(L) == 1:
        L.append('- No open Rule A signals to close this morning.')
    save_rows(P, rows)
    try:
        sl = sympathy.morning(d, sys.modules[__name__], P)
    except Exception as e:
        sl = [f'\n- Sympathy fade (paper): close-out failed ({str(e)[:120]}).']
    try:
        sl += late_surge.morning(d, sys.modules[__name__], P)
    except Exception as e:
        sl += [f'\n- Late-surge shadow: close-out failed ({str(e)[:120]}).']
    L += sl
    st['morning_done'] = sorted(set(st['morning_done']) | {str(d)}); save_state(P, st)
    write_summary(P, '\n'.join(L), post=done > 0 or len(L) > 2 or bool(sl))


# ----------------------------------------------------------------------------- weekly
def weekly(d, P, force=False):
    st = load_state(P)
    if str(d) in st.get('weekly_done', []) and not force:
        print(f'Weekly stats for {d} already posted.'); return write_summary(P, '', post=False)
    st['weekly_done'] = sorted(set(st.get('weekly_done', [])) | {str(d)}); save_state(P, st)
    live = [r for r in load_rows(P) if r.get('phase', 'live') == 'live' and r['signal_date'] >= str(FORWARD_START)]
    rows = [r for r in live if r['status'] in ('stopped', 'covered')]
    n_open = sum(1 for r in live if r['status'] == 'open')
    sh = [r for r in load_rows(P) if r.get('phase') == 'shadow' and r['status'] in ('stopped', 'covered')]
    extra = []
    closed_all = [r for r in load_rows(P) if r.get('phase') in ('live', 'shadow') and r['status'] in ('stopped', 'covered')]
    for flag in ('yes', 'no'):
        x = [float(r['R']) for r in closed_all if r.get('atm_in_place') == flag]
        if x:
            extra.append(f'ATM {flag}: {len(x)} trades, mean {sum(x) / len(x):+.2f}R')
    atm_line = ('- Rule A by ATM flag (live + shadow, watch only): ' + '; '.join(extra) + '.') if extra else ''
    try:
        sym_line = sympathy.weekly(P) + '\n' + late_surge.weekly(P)
    except Exception as e:
        sym_line = f'- Sympathy / late-surge stats failed ({str(e)[:80]}).'
    sh_line = ''
    if sh:
        sr = [float(r['R']) for r in sh]
        sh_line = (f'- Shadow (looser 1:30 PM PT / +5% rule, watch only): {len(sr)} closed, mean {sum(sr) / len(sr):+.2f}R, '
                   f'win rate {sum(1 for x in sr if x > 0) / len(sr):.0%}. Not counted.')
    if not rows:
        return write_summary(P, f'**Rule A forward test** (signals from {FORWARD_START}): no closed trades yet '
                                f'({n_open} open, 0/{FORWARD_TARGET}).' +
                             ''.join('\n' + x for x in (sh_line, atm_line, sym_line) if x))
    R = [float(r['R']) for r in rows]
    net = [float(r['R']) - COMMISSION / float(r['risk_usd'] or 40) for r in rows]
    n, mean = len(R), sum(net) / len(net)
    worst = min(rows, key=lambda r: float(r['R']))
    L = [f'**Rule A forward test** (signals from {FORWARD_START}; pre-log signals not counted)',
         f'- Trades: {n} closed, {n_open} open ({n}/{FORWARD_TARGET} of the forward test). '
         f'Win rate {sum(1 for x in R if x > 0) / n:.0%}.',
         f'- Mean R: {sum(R) / n:+.2f} after 1% slippage per side; {mean:+.2f} after $1.50 commission too '
         f'(backtest: {BACKTEST_R:+.2f}R per trade on the same basis).',
         f"- Worst trade: {worst['symbol']} {worst['signal_date']} {float(worst['R']):+.2f}R. "
         f"Total: {sum(net):+.1f}R, ${sum(float(r['pnl_usd'] or 0) for r in rows):+,.2f}."]
    if n >= WARN_MIN_TRADES and mean < BACKTEST_R - WARN_GAP:
        L.append(f'- **WARNING: live results trail the backtest by {BACKTEST_R - mean:.2f}R per trade after {n} trades.** '
                 'Check fills, shortability and whether the rules are being followed before trading more.')
    elif n < WARN_MIN_TRADES:
        L.append(f'- Too few trades to judge yet ({n} of {WARN_MIN_TRADES}).')
    L += [x for x in (sh_line, atm_line, sym_line) if x]
    write_summary(P, '\n'.join(L))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('mode', choices=['evening', 'morning', 'weekly'])
    ap.add_argument('--date', help='YYYY-MM-DD (default: today in PT)')
    ap.add_argument('--dir', default=HERE)
    ap.add_argument('--force', action='store_true')
    a = ap.parse_args()
    H = keys()
    P = paths(a.dir)
    d = dt.date.fromisoformat(a.date) if a.date else dt.datetime.now(PT).date()
    if a.mode == 'evening':
        evening(d, P, a.force)
    elif a.mode == 'morning':
        morning(d, P, a.force)
    else:
        weekly(d, P, a.force)
