"""TL3 instrument: readings of a finite-m width sequence.  Uses NO predicted width value: it is given the data Q(m)
(already normalised by the caller) and the spacing dA at which the second exponential is looked for.

USED BY THE SEALED SCORER (verdict_tl3.decide_arm): the log-space fits only (BAR-TL3 'Instrument'):
    logfit2:   log Q(m) = log(1 + e^{-m dA} (s + t/m)) + sum_{j<=J} b_j m^-j   -> s, t, b0 (a0 = e^b0), rms
               (t by golden section on [-10, 10], s by golden section on [-1.6, 1.6] at each t)
    logfit:    the same with s (and an optional A_+-sector correction c) fixed -> b0, rms  (W arms: s = 0)
    logfit_dA: s fixed, spacing dA minimised by golden section                        -> the dA reading
    parse_mpc: digit-preserving parser for mpmath complex strings.
The scorer takes the median and spread (max - min) of each reading over its (window, J) set.
NOT used by the scorer (development only, kept for the record): fit / readings / richardson_a0, the first linear
model Q(m) = P(1/m) + e^{-m dA} R(1/m), which converged too slowly in 1/m on the toy.
"""
import mpmath as mp


def lsq(rows, rhs):
    A = mp.matrix(rows); b = mp.matrix(rhs)
    At = A.T
    return mp.lu_solve(At * A, At * b)


def fit(ms, Q, dA, J, JR):
    rows, rhs = [], []
    for m, q in zip(ms, Q):
        m = mp.mpf(m)
        row = [m ** (-j) for j in range(J + 1)]
        if JR >= 0:
            e = mp.exp(-m * dA)
            row += [e * m ** (-j) for j in range(JR + 1)]
        rows.append(row); rhs.append(q)
    if len(rows) < len(rows[0]):
        return None
    x = lsq(rows, rhs)
    a = [x[j] for j in range(J + 1)]
    r = [x[J + 1 + j] for j in range(JR + 1)] if JR >= 0 else []
    res = max(abs(sum(rows[i][k] * x[k] for k in range(len(x))) - rhs[i]) for i in range(len(rows)))
    return dict(a=a, r=r, maxres=res)


def readings(ms, Q, dA, windows, degrees):
    """windows: list of lists of m; degrees: list of (J, JR).  Returns per-reading lists and summaries."""
    S, A0, A0n = [], [], []
    for W in windows:
        idx = [ms.index(m) for m in W if m in ms]
        if len(idx) != len(W):
            continue
        mm = [ms[i] for i in idx]; qq = [Q[i] for i in idx]
        for J, JR in degrees:
            f = fit(mm, qq, dA, J, JR)
            if f is None:
                continue
            A0.append(f['a'][0])
            if JR >= 0:
                S.append(f['r'][0] / f['a'][0])
            fn = fit(mm, qq, dA, J, -1)
            if fn is not None:
                A0n.append(fn['a'][0])

    def summ(v):
        if not v:
            return None
        v = sorted(v)
        return dict(median=v[len(v) // 2], spread=v[-1] - v[0], n=len(v))
    return dict(s=summ(S), a0=summ(A0), a0_noexp=summ(A0n))


def richardson_a0(ms, Q, order):
    """polynomial extrapolation in 1/m through the LAST order+1 points (any spacing)."""
    xs = [mp.mpf(1) / m for m in ms[-(order + 1):]]
    ys = Q[-(order + 1):]
    tot = mp.mpf(0)
    for i, (xi, yi) in enumerate(zip(xs, ys)):
        L = mp.mpf(1)
        for j, xj in enumerate(xs):
            if j != i:
                L *= (0 - xj) / (xi - xj)
        tot += yi * L
    return tot


def parse_mpc(s):
    """parse mpmath's str(mpc) '(x + yj)' / '(x - yj)' without losing digits."""
    t = s.strip().strip('()').replace(' ', '')
    if not t.endswith('j'):
        return mp.mpc(mp.mpf(t), 0)
    t = t[:-1]
    for i in range(len(t) - 1, 0, -1):
        if t[i] in '+-' and t[i - 1] not in 'eE':
            return mp.mpc(mp.mpf(t[:i]), mp.mpf(t[i:]))
    raise ValueError(s)


# ---------------- log-space readings (primary; see BAR-TL3 'Instrument') ----------------
def _lin(ms, ys, J):
    rows = [[mp.mpf(m) ** (-j) for j in range(J + 1)] for m in ms]
    x = lsq(rows, ys)
    res = [ys[i] - sum(rows[i][k] * x[k] for k in range(J + 1)) for i in range(len(ms))]
    return x, mp.sqrt(sum(r * r for r in res) / len(res))


def logfit(ms, Q, dA, J, s=None, c=0):
    """log Q(m) = log(1 + s e^{-m dA} (1 + c/m)) + sum_{j<=J} b_j m^-j.  s None -> s minimised (golden section on
    [-1.6, 1.6], rms residual).  Returns (s, b0 = log a0, rms, b)."""
    def resid(s_):
        ys = []
        for m, q in zip(ms, Q):
            f = 1 + s_ * mp.exp(-m * dA) * (1 + c / mp.mpf(m))
            if f <= 0 or q <= 0:
                return mp.inf, None
            ys.append(mp.log(q) - mp.log(f))
        x, r = _lin(ms, ys, J)
        return r, x
    if s is not None:
        r, x = resid(mp.mpf(s))
        return dict(s=mp.mpf(s), b0=x[0], rms=r, b=x)
    lo, hi = mp.mpf('-1.6'), mp.mpf('1.6')
    gr = (mp.sqrt(5) - 1) / 2
    x1 = hi - gr * (hi - lo); x2 = lo + gr * (hi - lo)
    f1 = resid(x1)[0]; f2 = resid(x2)[0]
    for _ in range(90):
        if f1 < f2:
            hi, x2, f2 = x2, x1, f1
            x1 = hi - gr * (hi - lo); f1 = resid(x1)[0]
        else:
            lo, x1, f1 = x1, x2, f2
            x2 = lo + gr * (hi - lo); f2 = resid(x2)[0]
    sb = (lo + hi) / 2
    r, x = resid(sb)
    return dict(s=sb, b0=x[0], rms=r, b=x)


def logfit_dA(ms, Q, J, s, dA_lo, dA_hi, c=0):
    """spacing reading: s fixed, dA minimised by golden section on [dA_lo, dA_hi]."""
    def f(d):
        return logfit(ms, Q, d, J, s=s, c=c)["rms"]
    lo, hi = mp.mpf(dA_lo), mp.mpf(dA_hi)
    gr = (mp.sqrt(5) - 1) / 2
    x1 = hi - gr * (hi - lo); x2 = lo + gr * (hi - lo)
    f1 = f(x1); f2 = f(x2)
    for _ in range(80):
        if f1 < f2:
            hi, x2, f2 = x2, x1, f1
            x1 = hi - gr * (hi - lo); f1 = f(x1)
        else:
            lo, x1, f1 = x1, x2, f2
            x2 = lo + gr * (hi - lo); f2 = f(x2)
    return (lo + hi) / 2


def _golden(f, lo, hi, it=60):
    gr = (mp.sqrt(5) - 1) / 2
    lo, hi = mp.mpf(lo), mp.mpf(hi)
    x1 = hi - gr * (hi - lo); x2 = lo + gr * (hi - lo)
    f1, f2 = f(x1), f(x2)
    for _ in range(it):
        if f1 < f2:
            hi, x2, f2 = x2, x1, f1
            x1 = hi - gr * (hi - lo); f1 = f(x1)
        else:
            lo, x1, f1 = x1, x2, f2
            x2 = lo + gr * (hi - lo); f2 = f(x2)
    return (lo + hi) / 2


def logfit2(ms, Q, dA, J, tmax=10):
    """second exponential with its own 1/m correction: log Q = log(1 + e^{-m dA}(s + t/m)) + sum b_j m^-j.
    t minimised on [-tmax, tmax] (outer golden), s on [-1.6, 1.6] (inner golden).  Returns s, t, b0, rms."""
    def best_s(t):
        def r(s_):
            ys = []
            for m, q in zip(ms, Q):
                f = 1 + mp.exp(-m * dA) * (s_ + t / mp.mpf(m))
                if f <= 0 or q <= 0:
                    return mp.inf
                ys.append(mp.log(q) - mp.log(f))
            return _lin(ms, ys, J)[1]
        s = _golden(r, '-1.6', '1.6', 40)
        return s, r(s)
    t = _golden(lambda t_: best_s(t_)[1], -tmax, tmax, 32)
    s, rr = best_s(t)
    ys = [mp.log(q) - mp.log(1 + mp.exp(-m * dA) * (s + t / mp.mpf(m))) for m, q in zip(ms, Q)]
    x, r = _lin(ms, ys, J)
    return dict(s=s, t=t, b0=x[0], rms=r)
