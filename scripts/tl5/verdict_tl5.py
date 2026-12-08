"""verdict_tl5.py - scorer for BAR-TL5 (the finite-m tanh sum rule at a = 9/10, delta = +1/50).

Reading (sealed): per m in M_GRID, per instrument setting (tl5/lateral_tl5.py, 36 settings):
    s = [(J / I) (1 - q) - 1] / q,   I = |Im g| (TL3 exact, arm Xp), q = exp(-m dA), dA = 4 pi |varpi| (PREDICTION2)
J = half Borel jump of the K = 40 series. Sum rule: s = +1 (R = I/J = tanh(m dA/2)). Single exponential: s = 0.
Difference instead of sum: s = -1.
Support at m: >= MIN_OK settings succeeded AND IQR(s) <= IQR_MAX. Class of m by its median s:
    sum [0.5, 1.5]; single [-0.5, 0.5); difference [-1.5, -0.5); other (anything else); negJ if median J <= 0.
Only m in M_GRID gate; m in INFO_M are scored for information (s trend in m, referee F8).
Any exception -> VOID verdict.json with the traceback (main wraps _main).
Outcome: < 2 supported m -> FAILED (no supported answer); supported m disagree in class -> FAILED (no supported answer:
per-m readings disagree); all 'sum' and pooled median in [0.5, 1.5] -> PASS; all 'single' / 'difference' / 'other' ->
FAILED (sum-rule wrong: <class>). VOID on any order/pin/provenance/calibration failure.
usage: verdict_tl5.py <seal id>     (writes tl5/verdict.json; refuses if it exists)
"""
import sys, os, json, hashlib
import mpmath as mp

ROOT = '<LAB>'
sys.path.insert(0, ROOT + '/tl5')
import lateral_tl5 as LT

M_GRID = (8, 9, 10)
CAL_M = (20, 24, 28)
MIN_OK = 24
IQR_MAX = '0.8'
BAND = ('0.5', '1.5')
SINGLE_LO = '-0.5'
DIFF_LO = '-1.5'
INFO_M = (12,)  # scored for information (location trend, referee F8), never gating; set from the F1 hybrids
CAL_TOL = '1e-5'
PREC_TOL = '1e-60'

DEFAULT = dict(
    series='tl5/coeffs/ser_a090_d1o50_K40.json', series_log='tl5/coeffs/ser_a090_d1o50_K40.log',
    ref='tl5/coeffs/ref_a090_d1o50_K24_d170.json', ref_log='tl5/coeffs/ref_a090_d1o50_K24_d170.log',
    tl3='tl3/runs/Xp.jsonl', tl3_sha='187fb44814bfefdf66eec1df56988c5df29a2c3537fa5a25c02b34221ab38c85',
    cal_series='tl2/coeffs/ser_a090_d1o5_K40.json', cal_series_sha='92c4bc4a7744c187dacdb1b6ea6b3433f0629995a7b85479e3f08b6c7fd0f0ca',
    cal_tl3='tl3/runs/W5.jsonl', cal_tl3_sha='feba2d43ab0b9b263d649719a65857c436d5c87cd367a9ac7e24b65b570cb622',
    pred2='theory2/PREDICTION2.json', key='1/50', a='9/10',
    pins='tl5/tl5_sha256.txt', log='LOG.md', skip_calib=False)


def P(rel):
    return rel if os.path.isabs(rel) or rel[1:2] == ':' else ROOT + '/' + rel


def sha(path):
    return hashlib.sha256(open(P(path), 'rb').read()).hexdigest()


def frac(s):
    n, d = s.split('/')
    return mp.mpf(n) / mp.mpf(d)


def parse_c(s):
    s = s.strip().strip('()').replace('j', '')
    i = max(s.rfind(' + '), s.rfind(' - '))
    return mp.mpf(s[:i]), mp.mpf(s[i + 3:]) * (1 if s[i + 1] == '+' else -1)


def tl3_last(path):
    L = {}
    for line in open(P(path)):
        r = json.loads(line)
        L[r['m']] = r
    return L


def tl3_point(rec, a, key):
    """exact g from the higher-precision setting; branch/provenance checks of TL3 re-applied (VOID on failure)."""
    if rec.get('error') or len(rec.get('settings', [])) != 2:
        return None, 'TL3 record not completed'
    if rec['a'] != a or rec['delta'] != key:
        return None, 'TL3 record a/delta mismatch'
    for st in rec['settings']:
        if not st.get('converged') or st.get('nodesR') != 0 or st.get('nodesS') != 0:
            return None, 'TL3 record not converged / nodes != 0'
    return parse_c(rec['settings'][1]['g']), None


def median(v):
    v = sorted(v)
    n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


def quartiles(v):
    v = sorted(v)
    n = len(v)
    return v[n // 4], v[(3 * n) // 4]


def classify(x):
    """referee TL5 F2: bounded classes; anything outside the three bands is 'other'."""
    lo, hi = mp.mpf(BAND[0]), mp.mpf(BAND[1])
    if lo <= x <= hi:
        return 'sum'
    if mp.mpf(SINGLE_LO) <= x < lo:
        return 'single'
    if mp.mpf(DIFF_LO) <= x < mp.mpf(SINGLE_LO):
        return 'difference'
    return 'other'


def reading_at_m(s_list, n_ok, J_list=None):
    """pure: s_list = list of mpf s values from the settings that succeeded; J_list = their J (for the sign branch)."""
    if n_ok < MIN_OK or len(s_list) < MIN_OK:
        return dict(supported=False, why='only %d settings succeeded (< %d)' % (n_ok, MIN_OK))
    q1, q3 = quartiles(s_list)
    iqr = q3 - q1
    med = median(s_list)
    if iqr > mp.mpf(IQR_MAX):
        return dict(supported=False, why='IQR %s > %s' % (mp.nstr(iqr, 3), IQR_MAX), median=med, iqr=iqr)
    if J_list is not None and median(J_list) <= 0:  # referee TL5 F2: explicit wrong-sign branch, never 'difference'
        return dict(supported=True, median=med, iqr=iqr, cls='negJ')
    return dict(supported=True, median=med, iqr=iqr, cls=classify(med))


def decide(per_m, pooled):
    """pure: per_m = {m: reading_at_m(...)}, pooled = list of all s at supported m. Returns (outcome, branch)."""
    sup = [m for m in per_m if per_m[m]['supported']]
    if len(sup) < 2:
        return 'FAILED', 'no supported answer (fewer than 2 supported m)'
    classes = set(per_m[m]['cls'] for m in sup)
    if len(classes) > 1:
        return 'FAILED', 'no supported answer (per-m readings disagree: %s)' % ','.join(sorted(classes))
    c = classes.pop()
    pm = median(pooled)
    if c == 'sum':
        if classify(pm) == 'sum':
            return 'PASS', 'sum rule holds (s_B = +1 within band at every supported m)'
        return 'FAILED', 'no supported answer (pooled median out of band while per-m in band)'
    return 'FAILED', 'sum-rule wrong: ' + {'single': 'single exponential (s_B ~ 0)',
                                           'difference': 'difference instead of sum (s_B ~ -1)',
                                           'other': 'other (s_B outside [-1.5, 1.5] and not in a band)',
                                           'negJ': 'Borel jump of the wrong sign (median J <= 0)'}[c]


def check_series(cfg, g0, g1):
    """provenance of the K = 40 series and its precision reference. Returns (coeff strings, None) or (None, why)."""
    for f, lg in ((cfg['series'], cfg['series_log']), (cfg['ref'], cfg['ref_log'])):
        if not os.path.exists(P(f)):
            return None, 'missing ' + f
        if lg and (not os.path.exists(P(lg)) or 'memcap: exit 0' not in open(P(lg)).read()):
            return None, 'log without memcap: exit 0: ' + str(lg)
    d = json.load(open(P(cfg['series'])))
    r = json.load(open(P(cfg['ref'])))
    if d.get('K') != 40 or len(d.get('g', [])) != 41:
        return None, 'series not K = 40 with 41 coefficients'
    if r.get('K') != 24 or len(r.get('g', [])) != 25:
        return None, 'reference not K = 24 with 25 coefficients'
    a, dl = frac(cfg['a']), frac(cfg['key'])
    for x in (d, r):
        if abs(mp.mpf(x['a']) - a) > mp.mpf('1e-40') or abs(mp.mpf(x['delta']) - dl) > mp.mpf('1e-40'):
            return None, 'a/delta field mismatch'
        if mp.mpf(x['resid']) > mp.mpf('1e-5'):
            return None, 'residual above sanity bound 1e-5'
    c = [mp.mpf(x) for x in d['g']]
    cr = [mp.mpf(x) for x in r['g']]
    if any(mp.im(mp.mpmathify(x)) != 0 for x in d['g']):
        return None, 'complex coefficient'
    if abs(c[0] / g0 - 1) > mp.mpf('1e-25') or abs(c[1] / g1 - 1) > mp.mpf('1e-20'):
        return None, 'c_0/c_1 do not match PREDICTION2 g0/g1 (wrong branch)'
    dev = max(abs(c[k] / cr[k] - 1) for k in range(25))
    if dev > mp.mpf(PREC_TOL):
        return None, 'precision control failed (max rel dev %s)' % mp.nstr(dev, 3)
    return dict(c=d['g'], prec_dev=mp.nstr(dev, 3)), None


def calibration(cfg):
    """real-data instrument calibration (settled data): delta = 1/5 K = 40 series vs TL3 W5 exact Im g.
    There q = exp(-m 2.59) < 1e-22, so |Im g|/J must be 1. Requires median |R - 1| <= CAL_TOL at each CAL_M."""
    if sha(cfg['cal_series']) != cfg['cal_series_sha'] or sha(cfg['cal_tl3']) != cfg['cal_tl3_sha']:
        return False, 'calibration file hash mismatch', {}
    c = json.load(open(P(cfg['cal_series'])))['g']
    L = tl3_last(cfg['cal_tl3'])
    info = {}
    for m in CAL_M:
        g, why = tl3_point(L[m], '9/10', '1/5')
        if why:
            return False, 'calibration ' + why, info
        res = LT.lateral_all(c, m)
        mp.mp.dps = LT.DPS
        ok = [x for x in res if x['ok']]
        if len(ok) < MIN_OK:
            return False, 'calibration: only %d settings succeeded at m = %d' % (len(ok), m), info
        dev = median([abs(abs(g[1]) / x['J'] - 1) for x in ok])
        info[str(m)] = mp.nstr(dev, 3)
        if dev > mp.mpf(CAL_TOL):
            return False, 'calibration failed at m = %d (median |R-1| = %s)' % (m, mp.nstr(dev, 3)), info
    return True, None, info


def order_ok(seal, cfg):
    if not seal or any(ch not in '0123456789abcdef' for ch in seal):
        return False, 'bad seal id'
    lines = [l.rstrip('\r\n') for l in open(P(cfg['log']), encoding='utf-8')]
    if ('SEAL BAR-TL5 ' + seal) not in lines:
        return False, 'anchored seal line not in LOG.md'
    if not os.path.exists(P(cfg['pins'])):
        return False, 'pins file missing'
    for line in open(P(cfg['pins'])):
        if not line.strip():
            continue
        h, f = line.split(None, 1)
        f = f.strip().lstrip('*')
        if not os.path.exists(P(f)) or sha(f) != h:
            return False, 'pin mismatch: ' + f
    return True, None


def _main(seal, cfg=None, out=None, selftest=False):
    mp.mp.dps = 140  # set before any mpf is built from a string (LESSONS, TL4); >= 130 so the 1e-60 precision control is resolvable
    C = dict(DEFAULT)
    C.update(cfg or {})
    if C['skip_calib'] and not selftest:
        raise SystemExit('skip_calib is a selftest-only option')
    V = dict(bar='BAR-TL5', seal=str(seal), files_read=0, params=dict(M_GRID=list(M_GRID), CAL_M=list(CAL_M), MIN_OK=MIN_OK,
             IQR_MAX=IQR_MAX, BAND=list(BAND), SINGLE_LO=SINGLE_LO, CAL_TOL=CAL_TOL, PREC_TOL=PREC_TOL, THETA=LT.THETA,
             BL_GRID=list(LT.BL_GRID), K0_GRID=list(LT.K0_GRID), DPS=LT.DPS))

    def done(outcome, branch):
        V['outcome'], V['branch'] = outcome, branch
        if out:
            json.dump(V, open(P(out), 'w'), indent=1)
        return V
    if not selftest:
        ok, why = order_ok(seal, C)
        if not ok:
            return done('VOID', why)
    if sha(C['tl3']) != C['tl3_sha']:
        return done('VOID', 'TL3 run file hash mismatch')
    Pq = json.load(open(P(C['pred2'])))['spins'][C['a']]['deltas'][C['key']]
    g0, g1 = mp.mpf(Pq['g0']), mp.mpf(Pq['g1'])
    dA = 4 * mp.pi * abs(mp.mpf(Pq['varpi']))
    ser, why = check_series(C, g0, g1)
    V['files_read'] = 2
    if why:
        return done('VOID', 'provenance: ' + why)
    V['precision_control_max_rel_dev'] = ser['prec_dev']
    V['sha256_series'], V['sha256_ref'] = sha(C['series']), sha(C['ref'])
    if not C['skip_calib']:
        ok, why, info = calibration(C)
        V['calibration_median_abs_R_minus_1'] = info
        if not ok:
            return done('VOID', why)
    else:
        V['calibration_median_abs_R_minus_1'] = 'skipped (selftest)'
    V['pole_census_info'] = LT.pole_census(ser['c'])  # referee TL5 F3, information only
    L = tl3_last(C['tl3'])
    per_m, pooled, info = {}, [], {}
    for m in tuple(M_GRID) + tuple(INFO_M):
        if m not in L:
            if m in M_GRID:
                return done('FAILED', 'coverage: TL3 m = %d missing' % m)
            continue
        mp.mp.dps = 140  # referee TL5 F5: precision set BEFORE the TL3 g string is parsed
        g, why = tl3_point(L[m], C['a'], C['key'])
        if why:
            if m in M_GRID:
                return done('VOID', why)
            continue
        I = abs(g[1])
        q = mp.exp(-m * dA)
        res = LT.lateral_all(ser['c'], m)
        mp.mp.dps = LT.DPS
        ok = [x for x in res if x['ok']]
        s = [((x['J'] / I) * (1 - q) - 1) / q for x in ok]
        Js = [x['J'] for x in ok]
        rd = reading_at_m(s, len(ok), Js)
        if m in M_GRID:
            per_m[m] = rd
            if rd['supported']:
                pooled += s
        if Js:
            j1, j3 = quartiles(Js)
            relJ = mp.nstr((j3 - j1) / abs(median(Js)), 4) if median(Js) != 0 else None
        else:
            relJ = None
        info[str(m)] = dict(gating=m in M_GRID, n_ok=len(ok), q=mp.nstr(q, 6), tanh_pred=mp.nstr(mp.tanh(m * dA / 2), 8),
                            J_rel_IQR=relJ,
                            R_median=mp.nstr(I / median(Js), 8) if Js else None,
                            J_median=mp.nstr(median(Js), 6) if Js else None, I=mp.nstr(I, 6),
                            Re_rel_err_median=mp.nstr(median([abs(x['re'] / g[0] - 1) for x in ok]), 3) if ok else None,
                            supported=rd['supported'], s_median=mp.nstr(rd['median'], 4) if 'median' in rd else None,
                            s_IQR=mp.nstr(rd['iqr'], 3) if 'iqr' in rd else None, cls=rd.get('cls'), why=rd.get('why'),
                            s_all=[mp.nstr(x, 4) for x in s])
    V['per_m'] = info
    V['s_median_trend_by_m'] = {k: v['s_median'] for k, v in info.items()}  # referee TL5 F8: location trend, info only
    V['s_B_pooled_median'] = mp.nstr(median(pooled), 4) if pooled else None
    return done(*decide(per_m, pooled))


def main(seal, cfg=None, out=None, selftest=False):
    """referee TL5 F4: any exception -> VOID verdict with the traceback (never a missing verdict.json)."""
    try:
        return _main(seal, cfg=cfg, out=out, selftest=selftest)
    except SystemExit:
        raise
    except Exception:
        import traceback, re
        tb = traceback.format_exc()[-4000:]
        tb = re.sub(r'[A-Za-z]:[\\/]+Users[\\/]+[^\\/]+', '<home>', tb)  # privacy: no user home path in any output
        V = dict(bar='BAR-TL5', seal=str(seal), outcome='VOID', branch='scorer exception (instrument fault)',
                 traceback=tb)
        if out:
            json.dump(V, open(P(out), 'w'), indent=1)
        return V


if __name__ == '__main__':
    if len(sys.argv) == 4 and sys.argv[1] == '--selftest-cfg':  # fresh-process selftest entry (LESSONS: default dps start)
        V = main('selftest', cfg=json.load(open(sys.argv[2])), out=sys.argv[3], selftest=True)
        print(V['outcome'], '-', V['branch'])
        raise SystemExit(0)
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    outp = 'tl5/verdict.json'
    if os.path.exists(P(outp)):
        raise SystemExit('tl5/verdict.json exists; refusing')
    V = main(sys.argv[1], out=outp)
    print(V['outcome'], '-', V['branch'])
