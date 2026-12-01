"""Runner Watchlist: finds the small caps most likely to make a big move next session.

Backtest 2016-2026 (5.4M stock-days): a +50% next-day move happens on 0.14% of small-cap days.
Stocks under $5 that already had 2+ "spike days" (high 30%+ over the prior close) in the last
60 days are 9x more likely; add today's volume 2x+ normal with $1M+ traded and it's ~37x (about 1 in 20).
This is a WHERE-TO-LOOK list, not a buy list: buying it blindly overnight lost money.
Use it to focus on the names for Rule A (after hours) and the morning premarket check.

Usage (Windows: double-click run_watch_night.bat / run_watch_morning.bat):
  python runner_watch.py            night mode: build tonight's list (run after 1:20 PM PT)
  python runner_watch.py --morning  premarket check of the latest list (run 1:05 AM or 4:00 AM PT)
Free Alpaca data is delayed 15 minutes. All times shown in Pacific time (PT).
No extra installs needed (plain Python 3.9+).
"""
import argparse, configparser, csv, datetime as dt, json, os, re, sys, time, urllib.parse, urllib.request, urllib.error
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
PT, ET = ZoneInfo('America/Los_Angeles'), ZoneInfo('America/New_York')
OUT = os.path.join(HERE, 'watchlists')

# ---- filters (from the precursor backtest; change only after re-testing) ----
MIN_PX, MAX_PX = 0.50, 5.00
MIN_AVG_DVOL = 1_000_000        # 20-day average $ volume (raised from $200k on 2026-11-23: drop dead names)
MIN_TODAY_DVOL = 1_000_000      # HOT / MOVER need $1M+ traded today (backtest: HOT keeps 95% of runners)
MIN_PM_DVOL = 100_000           # premarket movers need $100k+ traded premarket to count
SPIKE = 0.30                    # a "spike day": high >= 30% above prior close
MIN_SPIKES = 2                  # spike days in the prior 60 sessions
HOT_RV = 2.0                    # today's volume vs 20-day average
HOT_MOVE = 0.10                 # or today's move, either direction


def keys():
    if os.environ.get('ALPACA_KEY') and os.environ.get('ALPACA_SECRET'):
        return {'APCA-API-KEY-ID': os.environ['ALPACA_KEY'], 'APCA-API-SECRET-KEY': os.environ['ALPACA_SECRET']}
    cfg = configparser.ConfigParser(); cfg.read(os.path.join(HERE, 'config.ini'))
    cands = [cfg.get('alpaca', 'keys_file', fallback=''),
             os.path.join(HERE, '..', 'Keys', 'alpaca_keys.txt'),
             os.path.join(HERE, 'alpaca_keys.txt'),
             os.path.expanduser(r'~\Documents\TTP-Trading\Keys\alpaca_keys.txt')]
    for p in cands:
        if p and os.path.exists(p):
            k, s = [l.strip() for l in open(p, encoding='utf-8-sig') if l.strip()][:2]
            return {'APCA-API-KEY-ID': k, 'APCA-API-SECRET-KEY': s}
    sys.exit('Alpaca key file not found. Put alpaca_keys.txt (key on line 1, secret on line 2) in TTP-Trading\\Keys.')


H = None
_last = [0.0]


def get(url):
    for a in range(6):
        w = 0.31 - (time.time() - _last[0])
        if w > 0:
            time.sleep(w)
        _last[0] = time.time()
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=60))
        except urllib.error.HTTPError as e:
            if e.code == 429 or e.code >= 500:
                time.sleep(5); continue
            raise
        except Exception:
            time.sleep(3)
    raise RuntimeError('Alpaca not responding: ' + url[:80])


def bars(symbols, **params):
    out, tok = {}, None
    while True:
        p = dict(params, symbols=','.join(symbols), limit=10000, feed='sip')
        if tok:
            p['page_token'] = tok
        j = get('https://data.alpaca.markets/v2/stocks/bars?' + urllib.parse.urlencode(p))
        for s, b in (j.get('bars') or {}).items():
            out.setdefault(s, []).extend(b)
        tok = j.get('next_page_token')
        if not tok:
            return out


def universe():
    for base in ('https://paper-api.alpaca.markets', 'https://api.alpaca.markets'):
        try:
            a = get(base + '/v2/assets?status=active&asset_class=us_equity')
            break
        except Exception:
            a = None
    if not a:
        sys.exit('Could not load the stock list from Alpaca.')
    info = {x['symbol']: x for x in a if x['exchange'] in ('NASDAQ', 'NYSE', 'AMEX') and x['tradable']
            and re.fullmatch(r'[A-Z]{1,5}', x['symbol'])
            and not re.search(r'warrant|right|unit', x.get('name', ''), re.I)}
    return info


def delayed_now():
    return dt.datetime.now(dt.timezone.utc) - dt.timedelta(minutes=16)


def iso(t):
    return t.strftime('%Y-%m-%dT%H:%M:%SZ')


SCORECARD = None  # set in night(): one-line summary of how the previous night list did


def score_previous(daily, today):
    """Score the most recent earlier night list against today's daily bars and append to scorecard.csv."""
    global SCORECARD
    if not os.path.isdir(OUT):
        return
    prev = sorted(f for f in os.listdir(OUT) if f.endswith('_night.csv') and f[:10] < today)
    if not prev:
        return
    rows = list(csv.DictReader(open(os.path.join(OUT, prev[-1]))))
    sc_path = os.path.join(OUT, 'scorecard.csv')
    done = set()
    if os.path.exists(sc_path):
        done = {(r['list_date'], r['symbol']) for r in csv.DictReader(open(sc_path))}
    out = []
    for r in rows:
        b = daily.get(r['symbol'])
        if not b or b[-1]['t'][:10] != today or (r['date'], r['symbol']) in done:
            continue
        ref = float(r['price'])
        hi = b[-1]['h'] / ref - 1; cl = b[-1]['c'] / ref - 1; op = b[-1]['o'] / ref - 1
        tier = 'HOT' if 'HOT' in r['tags'] else ('MOVER' if 'MOVER' in r['tags'] else 'WATCH')
        out.append(dict(list_date=r['date'], next_date=today, symbol=r['symbol'], tier=tier,
                        spike_days_60=r['spike_days_60'], rel_vol=r['rel_vol'], price=r['price'],
                        next_open_pct=round(op * 100, 1), next_high_pct=round(hi * 100, 1),
                        next_close_pct=round(cl * 100, 1), ran_50=int(hi >= 0.5), tags=r['tags']))
    if not out:
        return
    new = not os.path.exists(sc_path)
    with open(sc_path, 'a', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(out[0])); new and w.writeheader(); w.writerows(out)
    allr = list(csv.DictReader(open(sc_path)))
    def rate(rs):
        return f"{sum(int(x['ran_50']) for x in rs)}/{len(rs)}" if rs else '0/0'
    parts = []
    for t in ('HOT', 'MOVER', 'WATCH'):
        y = [x for x in out if x['tier'] == t]; c = [x for x in allr if x['tier'] == t]
        parts.append(f"{t} {rate(y)} (all-time {rate(c)})")
    best = sorted(out, key=lambda x: -x['next_high_pct'])[:3]
    SCORECARD = (f"Scorecard for the {out[0]['list_date']} list (ran +50% at some point today): " + ', '.join(parts) +
                 '. Biggest: ' + ', '.join(f"{x['symbol']} high {x['next_high_pct']:+.0f}% / close {x['next_close_pct']:+.0f}%" for x in best) +
                 '. Backtest expects about 1 in 21 HOT and 1 in 30 MOVER.')


def night():
    info = universe()
    syms = sorted(info)
    print(f'Checking {len(syms)} stocks (about 2-3 minutes)...', flush=True)
    start = (dt.date.today() - dt.timedelta(days=400)).isoformat()
    end = iso(delayed_now())
    daily = {}
    for i in range(0, len(syms), 200):
        daily.update(bars(syms[i:i + 200], timeframe='1Day', start=start, end=end, adjustment='split'))
        print(f'  {min(i + 200, len(syms))}/{len(syms)}', end='\r', flush=True)
    print()
    last = max((b[-1]['t'][:10] for b in daily.values() if b), default='')
    if last != dt.datetime.now(ET).date().isoformat():
        msg = f'No market session today (latest data {last}). No new list; mornings keep using the last one.'
        print(msg); summary(msg); return
    try:
        score_previous(daily, last)
    except Exception as e:
        print('scorecard skipped:', e)
    rows = []
    for s, b in daily.items():
        if len(b) < 30:
            continue
        c = [x['c'] for x in b]; h = [x['h'] for x in b]; v = [x['v'] for x in b]
        px = c[-1]
        if not (MIN_PX <= px <= MAX_PX):
            continue
        dv = [c[i] * v[i] for i in range(len(b))]
        avg_dv = sum(dv[-21:-1]) / 20
        avg_v = sum(v[-21:-1]) / 20
        if avg_dv < MIN_AVG_DVOL or avg_v <= 0:
            continue
        rng = [None] + [h[i] / c[i - 1] - 1 for i in range(1, len(b))]
        spikes = sum(1 for r in rng[-61:-1] if r is not None and r >= SPIKE)
        if spikes < MIN_SPIKES:
            continue
        today = c[-1] / c[-2] - 1
        rv = v[-1] / avg_v
        big20 = max(r for r in rng[-21:-1] if r is not None)
        off_hi = px / max(h[-250:]) - 1
        today_dv = c[-1] * v[-1]
        real = today_dv >= MIN_TODAY_DVOL
        hot = rv >= HOT_RV and real             # ~37x normal odds of a +50% next day (1 in 20)
        mover = abs(today) >= HOT_MOVE and real  # ~22x (1 in 33)
        tags = []
        if hot: tags.append('HOT (volume)')
        elif mover: tags.append('MOVER (10%+ today)')
        if today >= 1.0: tags.append('DAY-2 RUNNER')
        if off_hi <= -0.8: tags.append('down 80%+ from 1y high')
        if spikes >= 4: tags.append('serial runner')
        a = info.get(s, {})
        rows.append(dict(symbol=s, date=b[-1]['t'][:10], price=round(px, 4), today_pct=round(today * 100, 1),
                         rel_vol=round(rv, 1), spike_days_60=spikes, biggest_spike_20d_pct=round(big20 * 100),
                         off_1y_high_pct=round(off_hi * 100), avg_dvol_k=round(avg_dv / 1000), today_dvol_k=round(today_dv / 1000),
                         shortable='yes' if a.get('shortable') else 'no', easy_to_borrow='yes' if a.get('easy_to_borrow') else 'no',
                         ah_pct='', tags=', '.join(tags), hot=hot, tier=0 if hot else (1 if mover else 2)))
    # after-hours move for the list (16:00-20:00 ET today)
    today_et = dt.datetime.now(ET).date()
    ah_start = dt.datetime.combine(today_et, dt.time(16, 0), ET).astimezone(dt.timezone.utc)
    if delayed_now() > ah_start and rows:
        lst = [r['symbol'] for r in rows]
        for i in range(0, len(lst), 100):
            m = bars(lst[i:i + 100], timeframe='1Min', start=iso(ah_start), end=iso(delayed_now()))
            for r in rows:
                b = m.get(r['symbol'])
                if b:
                    r['ah_pct'] = round((b[-1]['c'] / r['price'] - 1) * 100, 1)
                    if r['ah_pct'] >= 20:
                        r['tags'] = (r['tags'] + ', ' if r['tags'] else '') + 'AH SPIKE: check Rule A'
    rows.sort(key=lambda r: (r['tier'], -r['rel_vol']))
    save(rows, 'night')


def morning():
    files = sorted(f for f in os.listdir(OUT) if f.endswith('_night.csv')) if os.path.isdir(OUT) else []
    if not files:
        sys.exit('No night list yet. Run night mode first.')
    rows = list(csv.DictReader(open(os.path.join(OUT, files[-1]))))
    print(f'Premarket check of {files[-1]} ({len(rows)} stocks)')
    now = delayed_now()
    pm_start = dt.datetime.combine(dt.datetime.now(ET).date(), dt.time(4, 0), ET).astimezone(dt.timezone.utc)
    if now <= pm_start:
        sys.exit('Premarket opens 1:00 AM PT; data is delayed 15 min, so run after 1:16 AM PT.')
    lst = [r['symbol'] for r in rows]
    m = {}
    for i in range(0, len(lst), 100):   # collect every batch first; assigning per batch blanked all but the last 100
        m.update(bars(lst[i:i + 100], timeframe='1Min', start=iso(pm_start), end=iso(now)))
    for r in rows:
        b = m.get(r['symbol'])
        ref = float(r['price'])
        if b:
            r['pm_pct'] = round((b[-1]['c'] / ref - 1) * 100, 1)
            r['pm_high_pct'] = round((max(x['h'] for x in b) / ref - 1) * 100, 1)
            r['pm_dvol_k'] = round(sum(x['c'] * x['v'] for x in b) / 1000)
        else:
            r['pm_pct'] = r['pm_high_pct'] = r['pm_dvol_k'] = ''
    # real movers first (enough premarket $ volume), each group sorted by premarket $ volume
    def key(r):
        dv = float(r['pm_dvol_k']) if r.get('pm_dvol_k') not in ('', None) else -1
        return (0 if dv * 1000 >= MIN_PM_DVOL else 1, -dv)
    rows.sort(key=key)
    save(rows, 'morning')


def summary(text):
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, 'latest_summary.md'), 'w').write(text + '\n')


def summarize(rows, mode):
    now = dt.datetime.now(PT).strftime('%a %b %d, %I:%M %p PT')
    L = []
    if mode == 'night':
        n_hot = sum(1 for r in rows if 'HOT' in r['tags']); n_mov = sum(1 for r in rows if 'MOVER' in r['tags'])
        L.append(f'**Night list, {now}**: {len(rows)} names, {n_hot} HOT, {n_mov} MOVER (data {rows[0]["date"]})')
        if SCORECARD:
            L.append('\n' + SCORECARD)
        ah = [r for r in rows if 'AH SPIKE' in r['tags']]
        if ah:
            L.append('\n**After-hours spikes (check Rule A):**')
            L += [f"- {r['symbol']} ${float(r['price']):.3f}, today {float(r['today_pct']):+.1f}%, AH {float(r['ah_pct']):+.1f}%, rel vol {float(r['rel_vol']):.1f}x, {r['spike_days_60']} spike days" for r in ah]
        hot = [r for r in rows if 'HOT' in r['tags']][:10]
        if hot:
            L.append('\n**HOT (volume 2x+ and $1M+ today, ~37x odds of a +50% day):**')
            L += [f"- {r['symbol']} ${float(r['price']):.3f}, today {float(r['today_pct']):+.1f}%, rel vol {float(r['rel_vol']):.1f}x, {r['spike_days_60']} spike days" + (f", AH {float(r['ah_pct']):+.1f}%" if r['ah_pct'] not in ('', None) else '') + (f" ({r['tags'].replace('HOT (volume), ', '')})" if ', ' in r['tags'] else '') for r in hot]
        d2 = [r['symbol'] for r in rows if 'DAY-2' in r['tags']]
        if d2:
            L.append('\nDay-2 runners: ' + ', '.join(d2))
    else:
        movers = [r for r in rows if r.get('pm_pct') not in ('', None) and float(r['pm_dvol_k']) * 1000 >= MIN_PM_DVOL
                  and (float(r['pm_pct']) >= 10 or float(r['pm_high_pct']) >= 20)]
        thin = [r for r in rows if r.get('pm_pct') not in ('', None) and float(r['pm_dvol_k']) * 1000 < MIN_PM_DVOL
                and (float(r['pm_pct']) >= 10 or float(r['pm_high_pct']) >= 20)]
        L.append(f'**Premarket check, {now}** (list from the last night run)')
        if movers:
            L += [f"- {r['symbol']} ${float(r['price']):.3f} close, PM {float(r['pm_pct']):+.1f}%, PM high {float(r['pm_high_pct']):+.1f}%, PM ${r['pm_dvol_k']}k, {r['spike_days_60']} spike days" for r in movers[:15]]
        else:
            top = [r for r in rows if r.get('pm_pct') not in ('', None)][:3]
            L.append('No premarket movers with real volume ($100k+) on the list yet.')
        if thin:
            L.append('Moving on thin volume (ignore unless volume picks up): ' +
                     ', '.join(f"{r['symbol']} {float(r['pm_pct']):+.0f}% on ${r['pm_dvol_k']}k" for r in thin[:6]))
        L.append('\nData delayed 15 min. Regular open 6:30 AM PT.')
    L.append('\n_Where to look, not a buy signal. Rule A rules and earnings check still apply._')
    summary('\n'.join(L))


def save(rows, mode):
    os.makedirs(OUT, exist_ok=True)
    stamp = dt.datetime.now(PT).strftime('%Y-%m-%d_%H%M')
    if not rows:
        print('No stocks passed the filters.'); summary('No stocks passed the filters.'); return
    summarize(rows, mode)
    fields = [k for k in rows[0] if k not in ('hot', 'tier')]
    p = os.path.join(OUT, f'{stamp}_{mode}.csv')
    with open(p, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction='ignore'); w.writeheader(); w.writerows(rows)
    tv = os.path.join(OUT, f'{stamp}_{mode}_tradingview.txt')
    open(tv, 'w').write(','.join(r['symbol'] for r in rows))
    print(f"\n{'SYMBOL':7} {'PRICE':>7} {'TODAY%':>7} {'RELVOL':>6} {'SPK60':>5} {'OFF1Y%':>6} " +
          (f"{'PM%':>6} {'PMHI%':>6} {'PM$K':>6}" if mode == 'morning' else f"{'AH%':>6}") + '  TAGS')
    for r in rows[:40]:
        extra = (f"{str(r.get('pm_pct','')):>6} {str(r.get('pm_high_pct','')):>6} {str(r.get('pm_dvol_k','')):>6}"
                 if mode == 'morning' else f"{str(r['ah_pct']):>6}")
        print(f"{r['symbol']:7} {float(r['price']):7.3f} {float(r['today_pct']):7.1f} {float(r['rel_vol']):6.1f} "
              f"{int(r['spike_days_60']):5d} {int(r['off_1y_high_pct']):6d} {extra}  {r['tags']}")
    n_hot = sum(1 for r in rows if 'HOT' in r['tags']); n_mov = sum(1 for r in rows if 'MOVER' in r['tags'])
    print(f'\n{len(rows)} stocks on the list: {n_hot} HOT, {n_mov} MOVER. Saved {p}')
    print(f'TradingView: Watchlist > Import list > {tv}')
    print('Reminder: this list shows where big moves usually come from. It is not a buy signal.')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--morning', action='store_true')
    a = ap.parse_args()
    H = keys()
    morning() if a.morning else night()
