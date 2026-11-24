"""SEC EDGAR helpers for the Rule A logger (ATM-in-place flag, earnings 8-Ks, SIC codes, top-100 market caps).

EDGAR asks every client to identify itself: the User-Agent comes from the SEC_USER_AGENT environment variable
(a GitHub secret) or TTP-Trading\\Keys\\sec_user_agent.txt. Without it, every SEC check is skipped and reported as
'unknown'. At most 8 requests per second (SEC limit: 10). Plain Python 3.9+, no installs.
"""
import datetime as dt, json, os, time, urllib.error, urllib.parse, urllib.request
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
PT, ET = ZoneInfo('America/Los_Angeles'), ZoneInfo('America/New_York')
MAP_FILE = os.path.join(HERE, 'sec_map.json')      # symbol -> [cik, sic], seeded from the Prompt 9 research cache
_last, _subs, _map, _tickers = [0.0], {}, None, None
ATM_WORDS = ('"at-the-market"', '"at the market offering"')
ATM_FORMS = '424B5,424B3,424B2'


def user_agent():
    ua = os.environ.get('SEC_USER_AGENT', '').replace('\ufeff', '').strip()
    if ua:
        return ua
    for p in (os.path.join(HERE, '..', 'Keys', 'sec_user_agent.txt'), os.path.join(HERE, '..', '..', 'Keys', 'sec_user_agent.txt'),
              os.path.expanduser(r'~\Documents\TTP-Trading\Keys\sec_user_agent.txt')):
        if os.path.exists(p):
            ua = open(p, encoding='utf-8-sig').read().strip()
            if ua:
                return ua
    return ''


def available():
    return bool(user_agent())


def get(url, tries=6):
    for a in range(tries):
        w = 0.125 - (time.time() - _last[0])
        if w > 0:
            time.sleep(w)
        _last[0] = time.time()
        try:
            req = urllib.request.Request(url, headers={'User-Agent': user_agent()})
            return json.load(urllib.request.urlopen(req, timeout=60))
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code in (403, 429) or e.code >= 500:
                time.sleep(2 * (a + 1)); continue
            raise
        except Exception:
            time.sleep(2 * (a + 1))
    raise RuntimeError('SEC not responding: ' + url[:100])


# ----------------------------------------------------------------------------- identifiers
def sec_map():
    global _map
    if _map is None:
        _map = json.load(open(MAP_FILE)) if os.path.exists(MAP_FILE) else {}
    return _map


def save_map():
    if _map is not None:
        json.dump(_map, open(MAP_FILE, 'w'), separators=(',', ':'), sort_keys=True)


def cik_of(symbol):
    m = sec_map().get(symbol)
    if m and m[0]:
        return int(m[0])
    global _tickers
    if _tickers is None:
        j = get('https://www.sec.gov/files/company_tickers.json') or {}
        _tickers = {v['ticker'].replace('-', '.'): int(v['cik_str']) for v in j.values()}
    c = _tickers.get(symbol)
    if c:
        sic = (submissions(c) or {}).get('sic')
        sec_map()[symbol] = [c, int(sic) if str(sic or '').isdigit() else None]
    return c


def sic_of(symbol):
    m = sec_map().get(symbol)
    if m and m[1]:
        return int(m[1])
    c = cik_of(symbol)
    if not c:
        return None
    sic = (submissions(c) or {}).get('sic')
    sic = int(sic) if str(sic or '').isdigit() else None
    sec_map()[symbol] = [c, sic]
    return sic


# ----------------------------------------------------------------------------- filings
def submissions(cik):
    if cik not in _subs:
        _subs[cik] = get(f'https://data.sec.gov/submissions/CIK{int(cik):010d}.json')
    return _subs[cik]


def filings(cik):
    """Recent filings (EDGAR keeps roughly the last 1,000 or 1 year in 'recent'): dicts with form, items,
    accession, accepted (datetime, PT)."""
    j = submissions(cik) or {}
    r = (j.get('filings') or {}).get('recent') or {}
    out = []
    for i in range(len(r.get('form', []))):
        acc = r['acceptanceDateTime'][i]
        try:
            t = dt.datetime.fromisoformat(acc.replace('Z', '+00:00')).astimezone(PT)
        except Exception:
            continue
        out.append(dict(form=r['form'][i], items=r.get('items', [''] * (i + 1))[i] or '', accession=r['accessionNumber'][i],
                        accepted=t))
    return out


def eight_ks(cik, start, end):
    """8-K / 8-K/A filings accepted in [start, end] (PT datetimes)."""
    return [f for f in filings(cik) if f['form'] in ('8-K', '8-K/A') and start <= f['accepted'] <= end]


def atm_in_place(symbol, before):
    """'yes' / 'no' / 'unknown' plus a note. Same definition as Prompt 9: an ATM prospectus supplement (424B5/3/2
    whose text says 'at-the-market' or 'at the market offering', via EDGAR full-text search) accepted in the 365 days
    before `before`, and an S-3/F-3 (or /A) filed in the 3 years before. Only filings accepted before `before` count."""
    if not available():
        return 'unknown', 'no SEC user agent'
    try:
        c = cik_of(symbol)
        if not c:
            return 'unknown', 'no SEC company ID for this ticker'
        d = before.astimezone(PT).date()
        adsh = set()
        for q in ATM_WORDS:
            p = dict(q=q, forms=ATM_FORMS, dateRange='custom', startdt=str(d - dt.timedelta(days=365)), enddt=str(d),
                     ciks=f'{c:010d}')
            j = get('https://efts.sec.gov/LATEST/search-index?' + urllib.parse.urlencode(p)) or {}
            for h in (j.get('hits') or {}).get('hits', []):
                adsh.add((h.get('_source') or {}).get('adsh') or h.get('_id', '').split(':')[0])
        fl = filings(c)
        acc = {f['accession']: f['accepted'] for f in fl}
        atm = [a for a in adsh if a in acc and acc[a] < before] or \
              [a for a in adsh if a not in acc]          # older than the 'recent' list: dated by the search window
        shelf = [f for f in fl if f['form'] in ('S-3', 'S-3/A', 'F-3', 'F-3/A') and
                 before - dt.timedelta(days=3 * 365) <= f['accepted'] < before]
        if atm and shelf:
            return 'yes', f'{len(atm)} ATM supplement(s) in the last year, shelf on file'
        if atm:
            return 'no', 'ATM supplement but no S-3/F-3 in 3 years (in the recent filings list)'
        return 'no', ''
    except Exception as e:
        return 'unknown', f'SEC check failed: {str(e)[:80]}'


# ----------------------------------------------------------------------------- market caps
def shares_outstanding(today):
    """cik -> latest dei:EntityCommonStockSharesOutstanding from the XBRL frames of the last 4 quarters."""
    out, q0 = {}, (today.year, (today.month - 1) // 3 + 1)
    qs = []
    y, q = q0
    for _ in range(5):
        qs.append((y, q)); q -= 1
        if q == 0:
            y, q = y - 1, 4
    for y, q in reversed(qs):                         # oldest first, so newer values overwrite
        j = get(f'https://data.sec.gov/api/xbrl/frames/dei/EntityCommonStockSharesOutstanding/shares/CY{y}Q{q}I.json')
        for r in (j or {}).get('data', []):
            if r.get('end', '9999') <= str(today):
                out[int(r['cik'])] = float(r['val'])
    return out


def top_by_mcap(closes, today, n=100):
    """[(symbol, cik, market cap)] for the n largest, from today's official closes x shares outstanding."""
    sh = shares_outstanding(today)
    rows = []
    for s, c in closes.items():
        m = sec_map().get(s)
        if not m or not m[0] or int(m[0]) not in sh:
            continue
        rows.append((s, int(m[0]), c * sh[int(m[0])]))
    return sorted(rows, key=lambda x: -x[2])[:n]        # ranked per symbol, as in the Prompt 9 backtest
