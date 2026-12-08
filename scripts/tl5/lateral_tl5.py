"""lateral_tl5.py - instrument for BAR-TL5: lateral Borel-Pade sum of a real asymptotic series sum_k c_k m^-k.

Uses NO predicted value. For one m and one setting (K0, M, bL):
  B(z)  = sum_{k=K0..K} c_k z^(k-K0) / Gamma(k + bL)        (Borel-Leroy, first K0 terms summed directly)
  [L/M] Pade of B (L = K - K0 - M)
  S_up  = sum_{k<K0} c_k m^-k + int_0^{inf e^{i theta}} e^{-t} t^(bL-1) (t/m)^K0 B_pade(t/m) dt,  theta = +0.3
  half Borel jump J = Im S_up (real series: S_down = conj(S_up), so J = (S_up - S_down)/2i); Re S_up = median-type sum.
Settings grid (sealed): bL in {-1/2, -3/2, +1/2} x K0 in {2, 4, 6, 8} x M in {n//2 - 1, n//2, n//2 + 1}, n = K - K0:
36 settings. A setting whose Pade or quadrature raises is recorded as failed (never silently dropped).
bL = -1/2 turns a beta = -1/2 branch point into a simple pole; -3/2 and +1/2 are the neighbours (pole^2 / log).
No Froissart-doublet removal (optional in referee TL5 F3; not validated on the hybrids, so not used). Spurious poles in
the sector are recorded per setting by pole_census() (information only); the median + IQR gate is what tolerates them.
Development record (tl5/dev/, synthetic + settled data only): real-data calibration at delta = 1/5 (tl5/dev/calib_w5.py:
|Im g|/J - 1 <= 7e-8 on all 12 (K0, M) settings at bL = -1/2, m = 20..48) and hybrid plants (tl5/dev/feas_hybrid2*.out).
"""
import mpmath as mp

DPS = 80
THETA = '0.3'
BL_GRID = ('-0.5', '-1.5', '0.5')
K0_GRID = (2, 4, 6, 8)


def settings(K):
    out = []
    for bL in BL_GRID:
        for K0 in K0_GRID:
            n = K - K0
            for M in (n // 2 - 1, n // 2, n // 2 + 1):
                out.append((K0, M, bL))
    return out


def lateral_one(c, m, K0, M, bL):
    """c: list of mpf (already at working precision). Returns (Re S_up, J)."""
    K = len(c) - 1
    bL = mp.mpf(bL)
    m = mp.mpf(m)
    b = [c[k] / mp.gamma(k + bL) for k in range(K0, K + 1)]
    n = len(b) - 1
    p, q = mp.pade(b, n - M, M)
    e = mp.expj(mp.mpf(THETA))

    def f(r):
        t = r * e
        z = t / m
        return mp.exp(-t) * t ** (bL - 1) * z ** K0 * mp.polyval(p[::-1], z) / mp.polyval(q[::-1], z) * e
    S = mp.quad(f, [0, m / 2, m, 2 * m, 4 * m, 8 * m, mp.inf])
    head = mp.fsum(c[k] * m ** (-k) for k in range(K0))
    return head + mp.re(S), mp.im(S)


def lateral_all(c_str, m):
    """c_str: coefficient strings. Sets mp.dps first (LESSONS: precision ordering), then builds mpf.
    Quadrature breakpoints are fixed multiples of m (no predicted location enters)."""
    mp.mp.dps = DPS
    c = [mp.mpf(x) for x in c_str]
    res = []
    for (K0, M, bL) in settings(len(c) - 1):
        try:
            re_s, J = lateral_one(c, m, K0, M, bL)
            if not (mp.isfinite(re_s) and mp.isfinite(J)):  # referee TL5 F4: non-finite counts as a failed setting
                res.append(dict(K0=K0, M=M, bL=bL, ok=False, err='non-finite J or Re'))
                continue
            res.append(dict(K0=K0, M=M, bL=bL, ok=True, re=re_s, J=J))
        except Exception as ex:  # recorded, counted against support
            res.append(dict(K0=K0, M=M, bL=bL, ok=False, err=repr(ex)[:120]))
    return res


SECTOR = '0.3'          # |arg z| < SECTOR: the region the lateral Im integrates over (same as THETA)
REAL_REL = '1e-6'       # a Pade pole with |Im z| <= REAL_REL |z| counts as real


def pole_census(c_str):
    """INFORMATION ONLY (referee TL5 F3): per setting, the smallest positive real pole of the Borel-Pade denominator and
    the number of off-axis poles inside the integration sector |arg z| < SECTOR. m-independent. No gating."""
    mp.mp.dps = DPS
    c = [mp.mpf(x) for x in c_str]
    K = len(c) - 1
    out = []
    for (K0, M, bL) in settings(K):
        try:
            b = [c[k] / mp.gamma(k + mp.mpf(bL)) for k in range(K0, K + 1)]
            p, q = mp.pade(b, len(b) - 1 - M, M)
            r = mp.polyroots(q[::-1], maxsteps=400, extraprec=200)
            tol = mp.mpf(REAL_REL)
            sect = [z for z in r if abs(mp.arg(z)) < mp.mpf(SECTOR) and abs(mp.im(z)) > tol * abs(z)]
            realp = sorted(mp.re(z) for z in r if abs(mp.im(z)) <= tol * abs(z) and mp.re(z) > 0)
            out.append(dict(K0=K0, M=M, bL=bL, smallest_pos_real_pole=mp.nstr(realp[0], 6) if realp else None,
                            n_sector_offaxis_poles=len(sect)))
        except Exception as ex:
            out.append(dict(K0=K0, M=M, bL=bL, error=repr(ex)[:120]))
    return out
