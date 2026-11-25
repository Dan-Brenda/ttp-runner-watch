"""Sympathy fade paper log (watch only, never traded or counted with Rule A).

Frozen rule from Prompt 9 Part E (research/results/sympathy_moves/PREREGISTERED.md, version 1430|x3|mv|700, 'sic' peers):
  leader  = a top-100 US stock by market cap (official close x SEC shares outstanding) whose earnings 8-K (Item 2.02)
            is accepted after the 1:00 PM PT close and before the 2:29 PM PT bar (known at entry time)
  peer    = same 4-digit SIC code as the leader (also logged: the hand-written groups), not the leader, 20-day average
            $ volume >= $20M, price >= $5, no 8-K of its own accepted between 6:30 AM PT and the check bar
  signal  = the peer's 2:29 PM PT 1-min bar closes 3%+ away from its official 1:00 PM PT close
  trade   = FADE it at that bar's close (short up-movers, buy down-movers); stop = the same distance again beyond the
            entry (1.0 x the after-hours move); cover at the 7:00 AM PT bar's open next trading day (Fridays and
            pre-weekend days: the last bar before after-hours ends, 4:59 PM PT); one trade per peer per evening (first
            leader by acceptance time), at most 3 per evening, largest moves first
  costs   = Prompt 6 slippage by 20-day $ volume (0.05% / 0.10% / 0.25% per side) doubled for after-hours fills
  backtest: +0.38R over 73 trades 2024-26, +0.24R 2020-23, +0.21R 2016-19; capacity tiny (80% of signals fit $41 of
            risk under TTP's 5%-of-prior-minute cap), so this log measures it with paper size only
Known gap vs the backtest: the backtest also skipped peers reporting earnings in the next 2 trading days, which is not
known at 2:30 PM PT. The log keeps those trades and flags them ('peer_reports_soon') when the morning run closes them.
"""
import csv, datetime as dt, math, os
import sec_tools as S

GROUPS = {
    'semis': 'NVDA AMD AVGO QCOM INTC TXN MU AMAT LRCX KLAC ADI MRVL NXPI MCHP ON SWKS QRVO TSM ASML ARM SMCI MPWR TER',
    'megatech': 'AAPL MSFT GOOGL GOOG AMZN META NFLX NVDA TSLA',
    'ev_auto': 'TSLA RIVN LCID GM F STLA TM HMC NIO XPEV LI',
    'banks': 'JPM BAC C WFC GS MS USB PNC TFC SCHW COF',
    'retail': 'WMT TGT COST HD LOW AMZN BBY DG DLTR KR TJX ROST',
    'software': 'CRM ORCL ADBE NOW INTU SAP WDAY SNOW PANW CRWD DDOG ZS MDB TEAM'}
GROUPS = {k: v.split() for k, v in GROUPS.items()}
CHECK, MOVE, MIN_ADV, MIN_PX, MAX_PER_EVENING = dt.time(14, 29), 0.03, 20e6, 5.0, 3
FIELDS = ['signal_date', 'symbol', 'peer_def', 'leader', 'leader_time_pt', 'status', 'side', 'entry_time_pt', 'entry',
          'close_1pm', 'move_pct', 'stop', 'adv20', 'slip_per_side', 'prior_min_shares', 'cap_shares_5pct', 'shares',
          'risk_usd', 'fits_5pct', 'notes', 'exit_time_pt', 'exit', 'R', 'pnl_usd']


def path(P):
    return os.path.join(os.path.dirname(P['csv']), 'sympathy.csv')


def load(P):
    f = path(P)
    return list(csv.DictReader(open(f, newline=''))) if os.path.exists(f) else []


def save(P, rows):
    rows.sort(key=lambda r: (r['signal_date'], r['entry_time_pt'], r['symbol']))
    with open(path(P), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction='ignore')
        w.writeheader(); w.writerows(rows)


def slip_for(adv):
    return 2 * (0.0005 if adv >= 100e6 else 0.0010 if adv >= 20e6 else 0.0025)


def r_mult(side, e, x, stop, s):
    risk = abs(e - stop)
    if side == 'short':
        return (e * (1 - s) - x * (1 + s)) / risk
    return (x * (1 - s) - e * (1 + s)) / risk


def daily_stats(L, syms, d):
    """official close on d and 20-day average $ volume (20 sessions up to and including d)."""
    t0 = dt.datetime.combine(d - dt.timedelta(days=40), dt.time(0), L.ET)
    b = L.bars(syms, '1Day', t0, dt.datetime.combine(d, dt.time(23), L.ET), 200)
    close, adv = {}, {}
    for s, x in b.items():
        x = sorted(x, key=lambda r: r['t'])
        if not x or x[-1]['t'].astimezone(L.ET).date() != d:
            continue
        close[s] = x[-1]['c']
        last = x[-20:]
        adv[s] = sum(r['v'] * r['c'] for r in last) / len(last)
    return close, adv


def evening(d, L, P, risk_usd):
    """Log tonight's paper signals. Returns summary lines."""
    if not S.available():
        return ['- Sympathy fade (paper): skipped, no SEC user agent (add the SEC_USER_AGENT secret).']
    ses = L.session(d)
    if not ses or ses['half']:
        return []
    chk = dt.datetime.combine(d, CHECK, L.PT)
    syms = L.universe()
    close, adv = daily_stats(L, syms, d)
    liquid = {s for s in close if adv.get(s, 0) >= MIN_ADV and close[s] >= MIN_PX}
    top = S.top_by_mcap({s: close[s] for s in liquid}, d)
    leaders = []
    for s, cik, mc in top:
        k = [f for f in S.eight_ks(cik, ses['close'], chk) if '2.02' in f['items']]
        if k:
            leaders.append((min(f['accepted'] for f in k), s, cik))
    leaders.sort()
    if not leaders:
        return [f'- Sympathy fade (paper): no top-100 company reported between 1:00 and 2:29 PM PT ({len(top)} checked).']
    cands = {}                                         # (peer, def) -> first leader
    for acc, ls, lcik in leaders:
        lsic = S.sic_of(ls)
        for p in liquid:
            if p != ls and lsic and S.sec_map().get(p, [None, None])[1] == lsic:
                cands.setdefault((p, 'sic'), (acc, ls))
        for mem in GROUPS.values():
            if ls in mem:
                for p in mem:
                    if p != ls and p in liquid:
                        cands.setdefault((p, 'groups'), (acc, ls))
    peers = sorted({p for p, _ in cands})
    mb = L.bars(peers, '1Min', chk - dt.timedelta(minutes=30), chk + dt.timedelta(minutes=1) - dt.timedelta(seconds=1), 100) if peers else {}
    sig = []
    for (p, pdef), (acc, ls) in cands.items():
        b = sorted(mb.get(p, []), key=lambda x: x['t'])
        at = [x for x in b if x['t'] == chk]
        if not at:
            continue
        e = at[0]['c']; mv = e / close[p] - 1
        if abs(mv) < MOVE:
            continue
        prior = [x for x in b if x['t'] < chk]
        sig.append(dict(p=p, pdef=pdef, acc=acc, ls=ls, e=e, mv=mv, pv=prior[-1]['v'] if prior else 0))
    rows, lines = load(P), []
    new = []
    for pdef in ('sic', 'groups'):
        got = sorted([x for x in sig if x['pdef'] == pdef], key=lambda x: -abs(x['mv']))
        taken = 0
        for x in got:
            if taken >= MAX_PER_EVENING:
                break
            cik = S.cik_of(x['p'])
            own = S.eight_ks(cik, dt.datetime.combine(d, dt.time(6, 30), L.PT), chk) if cik else []
            if own:
                continue                               # the peer had news of its own today: not a sympathy move
            late = S.eight_ks(cik, chk, dt.datetime.now(L.UTC)) if cik else []
            side = 'short' if x['mv'] > 0 else 'long'
            dist = abs(x['e'] - close[x['p']])
            stop = x['e'] + dist if side == 'short' else x['e'] - dist
            cap = math.floor(0.05 * x['pv'])
            want = math.floor(risk_usd / dist) if dist > 0 else 0
            sh = min(want, cap) if cap > 0 else want
            notes = []
            if late:
                notes.append('peer filed an 8-K after 2:29 PM PT' + (' (earnings)' if any('2.02' in f['items'] for f in late) else ''))
            new.append(dict(signal_date=str(d), symbol=x['p'], peer_def=pdef, leader=x['ls'], leader_time_pt=L.pt(x['acc']),
                            status='open', side=side, entry_time_pt=L.pt(chk), entry=round(x['e'], 4),
                            close_1pm=round(close[x['p']], 4), move_pct=round(x['mv'] * 100, 2), stop=round(stop, 4),
                            adv20=round(adv[x['p']]), slip_per_side=slip_for(adv[x['p']]), prior_min_shares=int(x['pv']),
                            cap_shares_5pct=cap, shares=sh, risk_usd=round(sh * dist, 2), fits_5pct=want <= cap,
                            notes='; '.join(notes), exit_time_pt='', exit='', R='', pnl_usd=''))
            taken += 1
    exit_t, same_evening = L.exit_plan(d)
    closed = [close_row(r, L) for r in new] if same_evening else []
    save(P, rows + new)
    S.save_map()
    names = ', '.join(sorted({ls for _, ls, _ in leaders}))
    lines.append(f'\n**Sympathy fade (paper, watch only)**: leaders reporting by 2:29 PM PT: {names}.')
    if not new:
        lines.append('- No peer moved 3%+ by 2:29 PM PT without news of its own.')
    for r in new:
        verb = 'short' if r['side'] == 'short' else 'buy'
        lines.append(f"- {r['symbol']} ({r['peer_def']} peer of {r['leader']}): {r['move_pct']:+}% at 2:30 PM PT, "
                     f"paper {verb} {r['shares']} sh @ {r['entry']}, stop {r['stop']}, risk ${r['risk_usd']}"
                     f"{'' if r['fits_5pct'] else ' (TTP 5% cap limits size)'}"
                     f"{'; ' + r['notes'] if r['notes'] else ''}")
    lines += [c for c in closed if c]
    return lines


def close_row(r, L):
    sd = dt.date.fromisoformat(r['signal_date'])
    exit_t, same_evening = L.exit_plan(sd)
    end = L.session(sd)['post'] if same_evening else exit_t + dt.timedelta(minutes=15)
    if dt.datetime.now(L.UTC) < (end if same_evening else exit_t + dt.timedelta(minutes=1)) + dt.timedelta(minutes=16):
        return None
    et = dt.datetime.fromisoformat(r['entry_time_pt']).replace(tzinfo=L.PT)
    b = sorted(L.bars([r['symbol']], '1Min', et + dt.timedelta(minutes=1), end - dt.timedelta(seconds=1), 1)
               .get(r['symbol'], []), key=lambda x: x['t'])
    e, stop, side = float(r['entry']), float(r['stop']), r['side']
    out = None
    for x in b:
        if x['t'] >= exit_t:
            out = ('covered', x['t'], x['o']); break
        if (side == 'short' and x['h'] >= stop) or (side == 'long' and x['l'] <= stop):
            out = ('stopped', x['t'], max(stop, x['o']) if side == 'short' else min(stop, x['o'])); break
    if out is None and b:
        out = ('covered', b[-1]['t'], b[-1]['c'])
    if out is None:
        return f"- {r['symbol']} (sympathy paper): no trades to close at; still open."
    s = float(r['slip_per_side'])
    R = r_mult(side, e, out[2], stop, s)
    n = int(r['shares'] or 0)
    fee = 2 * max(0.75, 0.005 * n) if n else 0
    pnl = n * (e * (1 - s) - out[2] * (1 + s)) if side == 'short' else n * (out[2] * (1 - s) - e * (1 + s))
    r.update(status=out[0], exit_time_pt=L.pt(out[1]), exit=round(out[2], 4), R=round(R, 3), pnl_usd=round(pnl - fee, 2))
    if S.available():                                  # flag peers that report earnings before the exit (backtest skipped them)
        try:
            cik = S.cik_of(r['symbol'])
            nd = L.next_trading_day(sd)
            rep = [f for f in S.eight_ks(cik, dt.datetime.combine(sd, dt.time(0), L.PT),
                                         dt.datetime.combine(L.next_trading_day(nd), dt.time(23, 59), L.PT))
                   if '2.02' in f['items']] if cik else []
            if rep:
                r['notes'] = (r['notes'] + '; ' if r['notes'] else '') + 'peer_reports_soon (backtest would have skipped)'
        except Exception:
            pass
    return (f"- {r['symbol']} (sympathy paper, {r['peer_def']}) {out[0]} at {r['exit_time_pt'][11:]} PT @ {r['exit']}: "
            f"**{R:+.2f}R** (paper ${r['pnl_usd']})")


def morning(d, L, P):
    rows = load(P)
    lines = []
    for r in rows:
        if r['status'] != 'open':
            continue
        sd = dt.date.fromisoformat(r['signal_date'])
        if L.exit_plan(sd)[0].astimezone(L.PT).date() > d:
            continue
        line = close_row(r, L)
        if line:
            lines.append(line)
    if lines:
        save(P, rows)
        lines.insert(0, '\n**Sympathy fade (paper, watch only)**')
    return lines


def weekly(P):
    rows = [r for r in load(P) if r['status'] in ('stopped', 'covered')]
    if not rows:
        return '- Sympathy fade (paper): no closed trades yet.'
    out = []
    for pdef in ('sic', 'groups'):
        x = [r for r in rows if r['peer_def'] == pdef]
        if x:
            R = [float(r['R']) for r in x]
            fit = sum(1 for r in x if r['fits_5pct'] == 'True') / len(x)
            out.append(f'{pdef}: {len(R)} closed, mean {sum(R) / len(R):+.2f}R, win {sum(1 for v in R if v > 0) / len(R):.0%}, '
                       f'{fit:.0%} fit the paper size under TTP\'s 5% cap')
    return '- Sympathy fade (paper, backtest +0.38R): ' + '; '.join(out) + '. Not counted.'
