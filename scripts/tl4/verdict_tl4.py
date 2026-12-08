"""BAR-TL4 scorer.  Order: (0) provenance (anchored seal line in LOG.md + tl4/tl4_sha256.txt), else VOID with no run
file read; (1) per-point guards (any failure on a gating arm -> VOID); (2) coverage; (3) readings per arm; (4) combine.
Predictions are read ONLY from tl4/PREDICTION_TL4.json (sealed); PREDICTION2.json only for the g0 provenance check and
the information-only theory ratio.  Any crash -> VOID verdict written (never a silent exit).
usage: verdict_tl4.py <seal id> [out.json]"""
import sys, os, json, hashlib, re, traceback
import mpmath as mp

ROOT = '<LAB>'
ARMS = ('Xm', 'Xp')
MS = (8, 12, 16, 24, 32)
# sealed tolerances
TOL_IM_AGREE = mp.mpf('1e-25')     # two settings, Im omega relative
TOL_RE_AGREE = mp.mpf('1e-40')     # two settings, Re omega relative
TOL_SAME_RE = mp.mpf('1e-20')      # |Re omega - omega0| / omega0 (predicted shift O(m (Im g)^2) < 1e-38)
TOL_SAME_NU = mp.mpf('1e-20')      # |Re nu - Re nu_TL3| / |nu|
TOL_P = mp.mpf('1e-30')            # |p - p_formula| (ingoing exponent at complex omega)
P2_SAFETY = 10                     # P2: |R_meas/R_pred - 1| <= 10 * trunc(m) + 1e-20
P2_FLOOR = mp.mpf('1e-20')
R0_BAND = mp.mpf('0.005')          # P1: median r0 in [1 - 0.005, 1 + 0.005]
R0_SPREAD = mp.mpf('0.005')
C1_BAND = mp.mpf('0.25')           # P1: median c1 in d1 +- 0.25
C1_SPREAD = mp.mpf('0.25')
O1_FACTOR = mp.mpf('0.1')          # |r0 - 1| > 0.1 -> sub-reading 'O(1) factor'


def cpx(s):
    return mp.mpmathify(str(s).replace(' ', '').replace('(', '').replace(')', ''))


def load_runs(path):
    last = {}
    if os.path.exists(path):
        for l in open(path):
            l = l.strip()
            if l:
                r = json.loads(l)
                last[r['m']] = r
    return last


def check_point(rec, pt, delta):
    """guards; returns list of failure strings (empty = OK)"""
    bad = []
    if rec.get('error'):
        return ['instrument fault: %s' % rec['error'][:120]]
    if rec.get('a') != '9/10' or rec.get('delta') != delta:
        bad.append('a/delta field mismatch')
    S = rec.get('settings', [])
    if len(S) != 2:
        return bad + ['settings missing']
    if not (S[0].get('converged') is True and S[1].get('converged') is True):
        bad.append('not converged')
    if rec.get('nodes') != 0 or rec.get('node_scan_complete') is not True:
        bad.append('node count %s (complete %s), need 0 (complete)' % (rec.get('nodes'), rec.get('node_scan_complete')))
    mp.mp.dps = max(s['dps'] for s in S) + 10
    w1, w2 = cpx(S[0]['omega']), cpx(S[1]['omega'])
    if mp.im(w2) == 0:
        bad.append('Im omega exactly 0')
        return bad
    if abs(mp.im(w1) - mp.im(w2)) / abs(mp.im(w2)) > TOL_IM_AGREE:
        bad.append('settings disagree in Im omega')
    if abs(mp.re(w1) - mp.re(w2)) / abs(mp.re(w2)) > TOL_RE_AGREE:
        bad.append('settings disagree in Re omega')
    for s in S:
        if abs(cpx(s['p']) - cpx(s['p_formula'])) > TOL_P:
            bad.append('horizon exponent != ingoing -i K(r+)/(r+ - r-)')
    om0 = mp.mpf(pt['omega0'])
    if abs(mp.re(w2) - om0) / om0 > TOL_SAME_RE:
        bad.append('same-mode: Re omega != omega0 of the TL3 point')
    if rec.get('mu_r') != pt['mu_r']:
        bad.append('mu_r is not the bar value')
    nu2 = cpx(S[1]['nu'])
    if abs(mp.re(nu2) - mp.mpf(pt['nu_re_tl3'])) / abs(nu2) > TOL_SAME_NU:
        bad.append('same-mode: Re nu != Re nu of the TL3 point')
    return bad


def fit(ms, R, deg):
    A = mp.matrix([[mp.mpf(1) / mp.mpf(m) ** j for j in range(deg + 1)] for m in ms])
    b = mp.matrix(R)
    x = mp.lu_solve(A.T * A, A.T * b)
    return x[0], x[1]


def median(xs):
    s = sorted(xs)
    n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2


def decide_arm(tag, runs, P, P2=None):
    """runs: {m: record}; P: PREDICTION_TL4 arm dict.  Returns dict with status in
    PASS / FAILED / VOID and reading."""
    out = dict(arm=tag, delta=P['delta'], guards={}, points={})
    delta = P['delta']
    sgn_delta = 1 if not delta.startswith('-') else -1
    missing = [m for m in MS if m not in runs]
    void = False
    for m in MS:
        if m in runs:
            b = check_point(runs[m], P['points'][str(m)], delta)
            out['guards'][str(m)] = b
            if b:
                void = True
    if void:
        out.update(status='VOID', reading='VOID (branch, convergence, precision or instrument fault)')
        return out
    if missing:
        out.update(status='FAILED', reading='no supported answer (coverage: missing m %s)' % missing)
        return out
    mp.mp.dps = 60
    c0p = mp.mpf(P['dg0_dw']); d1 = mp.mpf(P['d1'])
    R = []
    sign_ok = True
    p2_ok = True
    for m in MS:
        rec = runs[m]; pt = P['points'][str(m)]
        mp.mp.dps = rec['settings'][1]['dps'] + 10
        imw = mp.im(cpx(rec['settings'][1]['omega']))
        mp.mp.dps = 60
        imw = +imw
        lead = mp.mpf(pt['Im_omega_pred_lead']); Rp = mp.mpf(pt['R_pred']); tr = mp.mpf(pt['trunc_rel'])
        Rm = imw / lead
        dev = abs(Rm / Rp - 1)
        tolp2 = P2_SAFETY * tr + P2_FLOOR
        s_ok = bool(mp.sign(imw) == -sgn_delta)
        sign_ok = sign_ok and s_ok
        p2 = bool(dev <= tolp2)
        p2_ok = p2_ok and p2
        info = {}
        if P2 is not None:
            Q = P2['spins']['9/10']['deltas'][delta]
            Cp, Am, Ap = mp.mpf(Q['C_prime']), mp.mpf(Q['A_minus_30']), mp.mpf(Q['A_plus_30'])
            th = -(m / c0p) * sgn_delta * Cp * mp.mpf(m) ** mp.mpf(-0.5) * (mp.exp(-m * Am) - mp.exp(-m * Ap))
            info = dict(ratio_to_theory_only=mp.nstr(imw / th, 8))
        out['points'][str(m)] = dict(R_meas=mp.nstr(Rm, 20), R_pred=mp.nstr(Rp, 20), dev_P2=mp.nstr(dev, 3),
                                     tol_P2=mp.nstr(tolp2, 3), P2=p2, sign_ok=s_ok, **info)
        R.append(Rm)
    fits = []
    for nm, mm, deg in (('V1', list(MS), 2), ('V2', list(MS), 3), ('V3', [m for m in MS if m >= 12], 2)):
        sub = [R[MS.index(m)] for m in mm]
        r0, c1 = fit(mm, sub, deg)
        fits.append((nm, r0, c1))
    r0s = [f[1] for f in fits]; c1s = [f[2] for f in fits]
    r0m, c1m = median(r0s), median(c1s)
    r0sp, c1sp = max(r0s) - min(r0s), max(c1s) - min(c1s)
    out['P1'] = dict(fits=[dict(variant=f[0], r0=mp.nstr(f[1], 10), c1=mp.nstr(f[2], 8)) for f in fits],
                     r0_median=mp.nstr(r0m, 10), r0_spread=mp.nstr(r0sp, 3), c1_median=mp.nstr(c1m, 8),
                     c1_spread=mp.nstr(c1sp, 3), d1_pred=mp.nstr(d1, 8))
    out['sign_ok'] = sign_ok
    out['P2_all'] = p2_ok
    if not sign_ok:
        out.update(status='FAILED', reading='conversion wrong (sign: Im omega does not have sign -sgn(delta))')
        return out
    if r0sp > R0_SPREAD or c1sp > C1_SPREAD:
        out.update(status='FAILED', reading='no supported answer (m-trend fits unstable: r0 spread %s, c1 spread %s)'
                   % (mp.nstr(r0sp, 3), mp.nstr(c1sp, 3)))
        return out
    p1_r0 = bool(abs(r0m - 1) <= R0_BAND)
    p1_c1 = bool(abs(c1m - d1) <= C1_BAND)
    out['P1_r0'] = p1_r0
    out['P1_c1'] = p1_c1
    if not p1_r0:
        sub = 'O(1) factor (r0 = %s)' % mp.nstr(r0m, 6) if abs(r0m - 1) > O1_FACTOR else \
            'leading conversion off by %s (wrong-derivative class)' % mp.nstr(r0m - 1, 3)
        out.update(status='FAILED', reading='conversion wrong (%s)' % sub)
        return out
    if not p1_c1:
        out.update(status='FAILED', reading='conversion wrong (1/m coefficient: c1 = %s vs d1 = %s)' % (mp.nstr(c1m, 6), mp.nstr(d1, 6)))
        return out
    if not p2_ok:
        out.update(status='FAILED', reading='conversion wrong (finite-m identity R_meas = c0\'/G\'(m) fails beyond series truncation)')
        return out
    out.update(status='PASS', reading='PASS')
    return out


def combine(arms):
    st = [a['status'] for a in arms.values()]
    if 'VOID' in st:
        return 'VOID'
    if any(a['status'] == 'FAILED' and a['reading'].startswith('conversion wrong') for a in arms.values()):
        return 'FAILED (conversion wrong)'
    if 'FAILED' in st:
        return 'FAILED (no supported answer)'
    return 'PASS'


def sha_ok():
    path = ROOT + '/tl4/tl4_sha256.txt'
    if not os.path.exists(path):
        return False, 'tl4_sha256.txt missing'
    for l in open(path):
        l = l.strip()
        if not l:
            continue
        h, f = l.split(None, 1)
        f = f.lstrip('*')
        if not os.path.isabs(f) and not re.match(r'^[A-Za-z]:', f):
            f = ROOT + '/' + f
        if not os.path.exists(f) or hashlib.sha256(open(f, 'rb').read()).hexdigest() != h:
            return False, 'hash mismatch: %s' % f
    return True, ''


def provenance(seal):
    if not re.fullmatch(r'[0-9a-f]{10}', seal or ''):
        return False, 'bogus seal id'
    log = open(ROOT + '/LOG.md').read().splitlines()
    if not any(re.fullmatch(r'SEAL BAR-TL4 %s(\s.*)?' % seal, l) for l in log):
        return False, 'no anchored "SEAL BAR-TL4 %s" line in LOG.md' % seal
    return sha_ok()


def main(seal, outp, runs_dir=None, skip_provenance=False):
    res = dict(bar='BAR-TL4', seal=seal, run_files_read=0)
    try:
        if not skip_provenance:
            ok, why = provenance(seal)
            if not ok:
                res.update(verdict='VOID', reason='provenance: ' + why)
                return res
        P = json.load(open(ROOT + '/tl4/PREDICTION_TL4.json'))
        P2 = json.load(open(ROOT + '/theory2/PREDICTION2.json'))
        arms = {}
        for tag in ARMS:
            A = P['arms'][tag]
            g0 = mp.mpf(P2['spins']['9/10']['deltas'][A['delta']]['g0'])
            mp.mp.dps = 60
            if abs(mp.mpf(A['c'][0]) - g0) > mp.mpf('1e-25'):
                arms[tag] = dict(arm=tag, status='VOID', reading='VOID (prediction series c_0 != PREDICTION2 g0)')
                continue
            runs = load_runs((runs_dir or ROOT + '/tl4/runs') + '/%s.jsonl' % tag)
            res['run_files_read'] += 1
            arms[tag] = decide_arm(tag, runs, A, P2)
        res['arms'] = arms
        res['verdict'] = combine(arms)
    except Exception as e:
        res.update(verdict='VOID', reason='scorer crash: %s: %s' % (type(e).__name__, e), trace=traceback.format_exc(limit=4)[-800:])
    return res


if __name__ == '__main__':
    seal = sys.argv[1] if len(sys.argv) > 1 else ''
    outp = sys.argv[2] if len(sys.argv) > 2 else ROOT + '/tl4/verdict.json'
    res = main(seal, outp)
    with open(outp, 'w') as fh:
        json.dump(res, fh, indent=1)
    print('VERDICT', res['verdict'])
    for t, a in res.get('arms', {}).items():
        print(' ', t, a['status'], '-', a['reading'])
