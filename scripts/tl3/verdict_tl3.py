"""BAR-TL3 scorer.  usage: verdict_tl3.py <seal id> [out.json]      (selftest entry points: decide_arm, score_arm, combine)
Order: (0) anchored seal line 'SEAL BAR-TL3 <id>' must be a full line of LOG.md and tl3/tl3_sha256.txt must check,
else VOID with NO run file opened; (1) provenance + branch-identity guards per point; (2) readings (tl3/width_fit.py);
(3) decisions per arm; (4) combine.  Predicted values are read ONLY from theory2/PREDICTION2.json (pinned)."""
import sys, os, json, hashlib, subprocess
import mpmath as mp
ROOT = '<LAB>'
sys.path.insert(0, ROOT + '/tl3')
import width_fit as WF

mp.mp.dps = 50
SPIN = '9/10'
# ---------------- sealed design ----------------
MX = [8, 9, 10, 12, 14, 16, 18, 20, 24, 28, 32, 36, 40, 44, 48]
ARMS = {
    'Xp': dict(delta='1/50', ms=MX, kind='X', gating=True),
    'Xm': dict(delta='-1/50', ms=MX, kind='X', gating=True),
    'Y': dict(delta='1/20', ms=[6, 7, 8, 9, 10, 12, 14, 16, 20, 24, 28, 32], kind='X', gating=False),
    'W5': dict(delta='1/5', ms=[20, 22, 24, 26, 28, 32, 36, 40, 44, 48], kind='W', gating=True),
    'W4': dict(delta='1/4', ms=[56, 64, 72, 80, 88, 96, 104, 112, 120, 128], kind='W', gating=False),
}
TOL = dict(
    s_band=(mp.mpf('-1.3'), mp.mpf('-0.7')), s_spread=mp.mpf('0.5'),
    a0_band=(mp.mpf('0.97'), mp.mpf('1.03')), a0_spread=mp.mpf('0.02'),
    dA_rel=mp.mpf('0.05'),
    agree_im=mp.mpf('1e-12'), agree_re=mp.mpf('1e-20'),
    g0_rel=mp.mpf('1e-25'), ser_resid=mp.mpf('1e-15'),
    rho_abs=mp.mpf('1e-20'),
)
JS = (4, 5, 6)


def guard_tol(m):
    return mp.mpf('1e-4') if m < 8 else (mp.mpf('1e-5') if m <= 10 else mp.mpf('1e-6'))  # lead pre-seal: F4b margin 2.3x at m=8


def windows(ms):
    ms = sorted(ms)
    w = [ms, [m for m in ms if m <= ms[len(ms) * 2 // 3]], ms[2:]]
    return [x for x in w if len(x) >= 8]


# ---------------- prediction (PREDICTION2 only) ----------------
def pred(delta):
    P = json.load(open(ROOT + '/theory2/PREDICTION2.json'))['spins'][SPIN]['deltas'][delta]
    vp = mp.mpf(P['varpi'])
    return dict(Am=mp.mpf(P['A_minus_30']), Ap=mp.mpf(P['A_plus_30']), Cp=mp.mpf(P['C_prime']), varpi=vp,
                dA=4 * mp.pi * abs(vp), g0=mp.mpf(P['g0']), sign=1 if delta[0] != '-' else -1)


# ---------------- per-point guards (branch identity first) ----------------
def rho_ingoing(spin, delta, m):
    """ingoing horizon exponent -i K(r+)/(r+ - r-), K(r+) = (r+^2 + a^2) omega - a m, omega = m Omega_H (1 + delta),
    Omega_H = a/(r+^2 + a^2)  =>  K(r+) = a m delta exactly (M = 1)."""
    a = mp.mpf(int(spin.split('/')[0])) / int(spin.split('/')[1])
    d = mp.mpf(int(delta.split('/')[0])) / int(delta.split('/')[1])
    rp = 1 + mp.sqrt(1 - a * a); rm = 1 - mp.sqrt(1 - a * a)
    om = m * a / (rp * rp + a * a) * (1 + d)
    return -1j * ((rp * rp + a * a) * om - a * m) / (rp - rm)


def check_point(rec, arm, P):
    bad = []
    if rec.get('error'):       # PENDING (killed / timed out) or solver ERROR record: instrument fault -> VOID
        return ['solver record not completed: %s' % str(rec['error'])[:200]], None
    if rec.get('a') != SPIN or rec.get('delta') != arm['delta']:
        bad.append('a/delta field mismatch')
    st = rec.get('settings', [])
    if len(st) != 2 or any(s.get('error') or 'g' not in s for s in st):
        return ['settings missing or errored'], None
    rin = rho_ingoing(SPIN, arm['delta'], rec['m'])
    for s in st:
        if 'rho' not in s:
            bad.append('rho missing')
        elif abs(WF.parse_mpc(s['rho']) - rin) > TOL['rho_abs']:
            bad.append('horizon exponent rho != ingoing -iK(r+)/(r+ - r-) (outgoing branch?)')
    ser = rec['series']
    if abs(mp.mpf(ser['g'][0]) / P['g0'] - 1) > TOL['g0_rel']:
        bad.append('series c_0 != PREDICTION2 g0 (wrong well)')
    if mp.mpf(ser['resid']) > TOL['ser_resid']:
        bad.append('series residual')
    gs = []
    for s in st:
        if not s['converged']:
            bad.append('not converged')
        if s['nodesR'] != 0 or s['nodesS'] != 0:
            bad.append('nodes %d/%d (not the fundamental)' % (s['nodesR'], s['nodesS']))
        gs.append(WF.parse_mpc(s['g']))
    m = rec['m']
    sre = sum(mp.mpf(c) / mp.mpf(m) ** k for k, c in enumerate(ser['g']))
    if abs(mp.re(gs[1]) - sre) > guard_tol(m):
        bad.append('Re g off the series branch by %s' % mp.nstr(abs(mp.re(gs[1]) - sre), 3))
    if mp.im(gs[1]) == 0 or abs(mp.im(gs[0]) - mp.im(gs[1])) > TOL['agree_im'] * abs(mp.im(gs[1])):
        bad.append('Im g settings disagree')
    if abs(mp.re(gs[0]) - mp.re(gs[1])) > TOL['agree_re'] * abs(mp.re(gs[1])):
        bad.append('Re g settings disagree')
    return bad, gs[1]


# ---------------- readings + decision for one arm ----------------
def score_arm(name, arm, recs):
    """recs: dict m -> record (may be missing).  Returns result dict with 'status' in PASS/FAILED/VOID/NOT RUN."""
    P = pred(arm['delta'])
    out = dict(arm=name, delta=arm['delta'], gating=arm['gating'])
    if not recs:
        out.update(status='NOT RUN' if not arm['gating'] else 'FAILED', reading='coverage: no run file')
        return out
    missing = [m for m in arm['ms'] if m not in recs]
    if missing:
        out.update(status='FAILED', reading='coverage: missing m %s' % missing)
        return out
    gq, bad_all = [], {}
    for m in arm['ms']:
        bad, g = check_point(recs[m], arm, P)
        if bad:
            bad_all[m] = bad
        gq.append(g)
    if bad_all:
        out.update(status='VOID', reading='guards failed', guards=bad_all)
        return out
    ms = arm['ms']
    imv = [mp.im(g) for g in gq]
    out['sign_ok_all_m'] = all(P['sign'] * v > 0 for v in imv)
    Q = [P['sign'] * v * mp.sqrt(m) * mp.exp(m * P['Am']) / P['Cp'] for m, v in zip(ms, imv)]
    out['Q'] = {m: mp.nstr(q, 12) for m, q in zip(ms, Q)}
    return decide_arm(out, arm, ms, Q, P)


def decide_arm(out, arm, ms, Q, P):
    if not out.get('sign_ok_all_m', True) or any(q <= 0 for q in Q):
        out.update(status='FAILED', reading='sign wrong: sgn(Im g) != sgn(delta) at some m')
        return out
    dA = P['dA']
    if arm['kind'] == 'W':
        a0s = []
        for W in windows(ms):
            qq = [Q[ms.index(m)] for m in W]
            for J in JS:
                a0s.append(mp.exp(WF.logfit(W, qq, dA, J, s=0)['b0']))
        a0s.sort()
        med, spr = a0s[len(a0s) // 2], a0s[-1] - a0s[0]
        out.update(a0=mp.nstr(med, 8), a0_spread=mp.nstr(spr, 3))
        if spr > TOL['a0_spread']:
            out.update(status='FAILED', reading='no supported answer (a0 unstable across windows/degrees; instrument-level)')
        elif TOL['a0_band'][0] <= med <= TOL['a0_band'][1]:
            out.update(status='PASS', reading='width = a0 C\' m^-1/2 e^{-m A_-} (1 + O(1/m)) with a0 = 1 within +-0.03')
        else:
            out.update(status='FAILED', reading='constant wrong: a0 = %s (C\' or A_- off)' % mp.nstr(med, 6))
        return out
    # X kind: second exponential
    ss, a0s, rr, ts = [], [], [], []
    for W in windows(ms):
        qq = [Q[ms.index(m)] for m in W]
        for J in JS:
            f = WF.logfit2(W, qq, dA, J)          # s with its own 1/m correction t (|t| <= 10)
            ss.append(f['s']); ts.append(f['t'])
            a0s.append(mp.exp(f['b0']))
            fm = WF.logfit(W, qq, dA, J, s=-1)
            f0 = WF.logfit(W, qq, dA, J, s=0)
            rr.append(f0['rms'] / fm['rms'] if fm['rms'] > 0 else mp.inf)
    ss.sort(); a0s.sort()
    s_med, s_spr = ss[len(ss) // 2], ss[-1] - ss[0]
    a_med, a_spr = a0s[len(a0s) // 2], a0s[-1] - a0s[0]
    t_med = sorted(ts)[len(ts) // 2]
    dA_fit = WF.logfit_dA(ms, Q, 4, -1, dA / 3, 3 * dA, c=-t_med)   # s = -1 with the measured A_+-sector correction: -(1 + c/m) = -1 + t/m
    out.update(s=mp.nstr(s_med, 6), s_spread=mp.nstr(s_spr, 3), a0=mp.nstr(a_med, 8), a0_spread=mp.nstr(a_spr, 3),
               dA_fit=mp.nstr(dA_fit, 8), dA_pred=mp.nstr(dA, 8), dA_rel=mp.nstr(dA_fit / dA - 1, 3),
               rms_ratio_s0_over_sm1_min=mp.nstr(min(rr), 3), t_median=mp.nstr(sorted(ts)[len(ts) // 2], 4))
    if s_spr > TOL['s_spread']:
        out.update(status='FAILED', reading='no supported answer (s unstable across windows/degrees; instrument-level)')
        return out
    if not (TOL['s_band'][0] <= s_med <= TOL['s_band'][1]):
        alt = 'absent (s ~ 0)' if abs(s_med) < mp.mpf('0.25') else ('opposite sign (s ~ +1)' if abs(s_med - 1) < mp.mpf('0.25') else 'other')
        out.update(status='FAILED', reading='second exponential wrong: s = %s, %s' % (mp.nstr(s_med, 4), alt))
        return out
    if a_spr > TOL['a0_spread']:
        out.update(status='FAILED', reading='no supported answer (a0 unstable; instrument-level)')
        return out
    if not (TOL['a0_band'][0] <= a_med <= TOL['a0_band'][1]):
        out.update(status='FAILED', reading='constant wrong: a0 = %s' % mp.nstr(a_med, 6))
        return out
    if abs(dA_fit / dA - 1) > TOL['dA_rel']:
        out.update(status='FAILED', reading='spacing wrong: dA_fit/dA_pred - 1 = %s' % mp.nstr(dA_fit / dA - 1, 3))
        return out
    out.update(status='PASS', reading='e^{-mA_-} + s e^{-mA_+} with s = -1 within +-0.3, a0 = 1 within +-0.03, spacing = Hawking within 5%')
    return out


def combine(results):
    gat = [r for r in results if r['gating']]
    if any(r['status'] == 'VOID' for r in gat):
        return 'VOID'
    if all(r['status'] == 'PASS' for r in gat):
        return 'HOLD'
    return 'FAILED'


def load_runs(tag):
    p = ROOT + '/tl3/runs/%s.jsonl' % tag
    if not os.path.exists(p):
        return {}
    recs = {}
    for l in open(p):
        r = json.loads(l)
        recs[r['m']] = r          # last line for an m wins (a rerun replaces)
    return recs


def sealed(seal_id):
    log = open(ROOT + '/LOG.md', encoding='utf-8').read().splitlines()
    if ('SEAL BAR-TL3 %s' % seal_id) not in log:
        return False, 'seal line missing'
    for line in open(ROOT + '/tl3/tl3_sha256.txt'):
        h, f = line.split()
        f = f.lstrip('*')
        if hashlib.sha256(open(os.path.join(ROOT, f), 'rb').read()).hexdigest() != h:
            return False, 'pin mismatch ' + f
    return True, ''


def main(seal_id, outp, loader=load_runs, check_seal=True):
    res = dict(bar='BAR-TL3', seal=seal_id, run_files_read=0)
    if check_seal:
        ok, why = sealed(seal_id)
        if not ok:
            res.update(overall='VOID', why=why)
            return res
    results = []
    for name, arm in ARMS.items():
        recs = loader(name)
        res['run_files_read'] += 1 if recs else 0
        results.append(score_arm(name, arm, recs))
    res['arms'] = results
    res['overall'] = combine(results)
    return res


if __name__ == '__main__':
    sid = sys.argv[1]
    outp = sys.argv[2] if len(sys.argv) > 2 else ROOT + '/tl3/verdict.json'
    r = main(sid, outp)
    json.dump(r, open(outp, "w"), indent=1, default=lambda o: bool(o) if type(o).__name__ in ("bool", "bool_") else str(o))  # strict_bool guard: bools stay bools, never a bare str default
    for a in r.get('arms', []):
        print(a['arm'], a['status'], '-', a['reading'])
    print('OVERALL', r['overall'])
