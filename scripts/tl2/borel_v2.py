"""borel_v2.py - instrument v2 for BAR-TL2 (theory2/RESULT2.md section 7; lane LESSONS.md guards 1 and 2).

Reads an asymptotic series c_0..c_K (real) and returns, WITHOUT using any predicted value:

 READING 1 (Borel chain; primary).
   Borel-Leroy transform at INTEGER index bL only:  B_bL(z) = sum_{k >= K0} c_k z^k / Gamma(k + bL)
   The sum starts at K0 = 18 (c_0..c_17 are never used by this reading). Dropping finitely many terms changes B by a
   polynomial, so no singularity moves; it removes the non-asymptotic low orders, which in Kerr-like series (Stokes constant
   ~1e-6 against O(1) early terms) otherwise swamp the log-derivative pole (development record: with K0 = 1 the pole of the
   frozen-Kerr toys was invisible at every bL in -12..1; with K0 = 14-18 it is clean). Grid BL_GRID = -8..2: the log-derivative
   pole is a clean simple pole only when p = bL - beta - 1 < 0, and is cleanest for p <= -3/2 (at p = -1/2 the analytic
   background adds a (1 - z/A)^(-1/2) term at the same point); the grid therefore reaches well below 0. For bL >= 1 with
   beta = -1/2 there is no pole and those bL simply drop out of the chain.
   For c_k ~ S Gamma(k + beta) A^-k the function B_bL behaves like (1 - z/A)^p with p = bL - beta - 1, so
   d/dz log B_bL has a SIMPLE POLE at z = A with residue p = bL - beta - 1 whenever p < 0. The pole does not move with bL
   and its residue moves by exactly +1 per unit bL. A ZERO of B_bL is also a simple pole of the log-derivative, but with
   residue +1 (a positive integer), and it MOVES with bL (B_bL is a different function at each bL).
   Steps:
   (a) for every bL in BL_GRID: near-diagonal Pade [L/M] of the log-derivative series, L + M = n for all
       n in [ceil(2N/3), N - 1] (N = number of log-derivative coefficients), |L - M| <= 1, M >= 2; poles + residues
       (P(z0)/Q'(z0)). A pole is STABLE at this bL if a pole lies within STAB_ORDER (relative, complex distance) of it
       in at least MIN_ORDER_FRAC of the orders. Poles with |residue| < FROISSART_RES are dropped (Froissart doublets).
       Real series: conjugate poles are folded to Im >= 0.
       Each stable pole is checked against the roots of B_bL's own Pade numerator (highest non-degenerate diagonal
       order): a root within ZERO_MATCH (relative) marks the pole "zero_of_B".
   (b) CHAIN across bL: consecutive integer bL whose stable poles sit at one position (each within POS_TOL_BL,
       relative, of the chain's first member) and whose residues step by 1 +- RES_STEP_TOL per unit bL. A member
       with residue within RES_STEP_TOL of a positive integer, or flagged zero_of_B, cannot be part of a chain.
       A chain of at least MIN_CHAIN consecutive bL is a SUPPORTED singularity. Position = median of the members,
       beta = median of (bL - 1 - residue).
   (c) The answer is the supported singularity of smallest modulus. If there is none the output says, explicitly,
       borel["answer"] = None, borel["status"] = "no supported answer".
   Every stable pole that is in no chain is listed with the reason it was rejected.

 READING 2 (ratio test with Richardson; independent).
   invA_k = c_{k+1}/c_k - c_k/c_{k-1} (k = KMIN_RATIO..K-1) -> 1/A; Richardson of orders 2 and 3 at the last point;
   beta_o = Richardson_o of (A_o c_{k+1}/c_k - k). (Identical formulae to theory2/frozen_kerr_toy.py, so the K = 40 control
   C7 calibrates it.) Status "no supported answer" if an A_o is not real positive, or A_2 and A_3 differ by more than
   RATIO_AGREE (relative).
   Crude blind Stokes constant (own A_3, own beta_3): Richardson-3 of c_k A^(k+beta)/Gamma(k+beta). Informational only.

 UTILITY (not a reading; the caller supplies A, beta and the normalisation, e.g. from a prediction):
   multiplier(c, A, beta, norm): M_k = c_k A^(k+beta) / (norm Gamma(k+beta)), raw M_K and Richardson orders 2, 3 at K.
   For BAR-TL2 P3: beta = -1/2, norm = C'/pi gives M_k = c_k pi A^(k-1/2)/(C' Gamma(k-1/2)) (RESULT2 section 7).

usage (library): read_series(c) -> dict(borel=..., ratio=...);  multiplier(c, A, beta, norm) -> dict.
CLI: borel_v2.py <json with key "g" or "E"> prints the two readings (no comparison with anything).
All tolerances below are SEALED parameters of the instrument (BAR-TL2); they were set on synthetic series only.
"""
import sys, json
import mpmath as mp

DPS = 110
BL_GRID = (-8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2)
K0 = 18
STAB_ORDER = mp.mpf("3e-3")
MIN_ORDER_FRAC = mp.mpf("0.6")
FROISSART_RES = mp.mpf("0.05")
ZERO_MATCH = mp.mpf("1e-4")
POS_TOL_BL = mp.mpf("5e-3")
RES_STEP_TOL = mp.mpf("0.3")
MIN_CHAIN = 3
KMIN_RATIO = 8
RATIO_AGREE = mp.mpf("0.05")
REAL_IM_TOL = mp.mpf("0.015")  # |Im z|/|z| at or below this counts as on the real axis (for reporting / scorer)

PARAMS = dict(DPS=DPS, BL_GRID=BL_GRID, K0=K0, STAB_ORDER=str(STAB_ORDER), MIN_ORDER_FRAC=str(MIN_ORDER_FRAC),
              FROISSART_RES=str(FROISSART_RES), ZERO_MATCH=str(ZERO_MATCH), POS_TOL_BL=str(POS_TOL_BL),
              RES_STEP_TOL=str(RES_STEP_TOL), MIN_CHAIN=MIN_CHAIN, KMIN_RATIO=KMIN_RATIO, RATIO_AGREE=str(RATIO_AGREE),
              REAL_IM_TOL=str(REAL_IM_TOL))


def _fold(z):
    z = mp.mpc(z)
    return mp.conj(z) if mp.im(z) < 0 else z


def _roots(poly):
    poly = list(poly)
    while len(poly) > 1 and poly[-1] == 0:
        poly = poly[:-1]
    if len(poly) < 2:
        return []
    try:
        return mp.polyroots(list(reversed(poly)), maxsteps=600, extraprec=4 * mp.mp.dps)
    except mp.libmp.libhyper.NoConvergence:
        return mp.polyroots(list(reversed(poly)), maxsteps=3000, extraprec=8 * mp.mp.dps, error=False)


def _polyval(p, z):
    return mp.polyval(list(reversed(p)), z)


def borel_series(c, bL):
    """b_j = c_{k} / Gamma(k + bL) for k = max(K0, 1 - bL) .. K (leading vanishing terms stripped)."""
    kst = max(K0, 1 - bL)
    return [c[k] * mp.rgamma(k + bL) for k in range(kst, len(c))]


def logderiv_series(b):
    if b[0] == 0:
        raise ZeroDivisionError("leading Borel coefficient is zero")
    K = len(b) - 1
    dB = [(k + 1) * b[k + 1] for k in range(K)]
    d = []
    for n in range(K):
        s = dB[n] - mp.fsum(d[j] * b[n - j] for j in range(n))
        d.append(s / b[0])
    return d


def _pade_poles(d, L, M):
    try:
        p, q = mp.pade(d[:L + M + 1], L, M)
    except (ZeroDivisionError, ValueError):
        return []
    dq = [(i + 1) * q[i + 1] for i in range(len(q) - 1)]
    out = []
    for z in _roots(q):
        qz = _polyval(dq, z)
        if qz == 0:
            continue
        res = _polyval(p, z) / qz
        if abs(res) < FROISSART_RES:
            continue
        out.append((z, res))
    return out


def _numerator_roots_of_B(b):
    Kp = len(b) - 1
    for h in range(Kp // 2, 1, -1):
        try:
            pp, qq = mp.pade(b[:2 * h + 1], h, h)
        except (ZeroDivisionError, ValueError):
            continue
        return [_fold(w) for w in _roots(pp)]
    return []


def stable_poles(c, bL):
    """Stable log-derivative poles at one Borel-Leroy index. Returns (list of dict, n_orders)."""
    b = borel_series(c, bL)
    d = logderiv_series(b)
    N = len(d)
    n_lo = -(-2 * N // 3)
    per_order = []
    for n in range(n_lo, N):
        for dd in (-1, 0, 1):
            if (n - dd) % 2:
                continue
            M = (n + dd) // 2
            L = n - M
            if L < 1 or M < 2:
                continue
            per_order.append([(_fold(z), (r if mp.im(z) >= 0 else mp.conj(r))) for z, r in _pade_poles(d, L, M)])
    no = len(per_order)
    if no == 0:
        return [], 0
    zeros_B = _numerator_roots_of_B(b)
    seeds = []
    for lst in per_order[-3:]:
        seeds.extend(lst)
    found = []
    for z0, _ in seeds:
        if any(abs(z0 - f["z"]) <= STAB_ORDER * abs(f["z"]) for f in found):
            continue
        zs, rs = [], []
        for lst in per_order:
            near = [(z, r) for z, r in lst if abs(z - z0) <= STAB_ORDER * abs(z0)]
            if near:
                z, r = min(near, key=lambda t: abs(t[0] - z0))
                zs.append(z); rs.append(r)
        if len(zs) < MIN_ORDER_FRAC * no:
            continue
        zs_s = sorted(zs, key=lambda z: (mp.re(z), mp.im(z)))
        zmed = zs_s[len(zs_s) // 2]
        rs_s = sorted(rs, key=lambda r: mp.re(r))
        rmed = rs_s[len(rs_s) // 2]
        spread = max(abs(z - zmed) for z in zs) / abs(zmed)
        zb = any(abs(zmed - w) <= ZERO_MATCH * abs(zmed) for w in zeros_B)
        found.append(dict(z=zmed, res=rmed, bL=bL, support=len(zs), n_orders=no, spread=spread, zero_of_B=zb))
    return found, no


def _near_pos_int(r):
    n = mp.nint(mp.re(r))
    return n >= 1 and abs(r - n) <= RES_STEP_TOL


def borel_chain(c):
    per_bL = {}
    for bL in BL_GRID:
        try:
            per_bL[bL] = stable_poles(c, bL)[0]
        except ZeroDivisionError:
            per_bL[bL] = []
    used = set()
    chains = []
    for i, bL in enumerate(BL_GRID):
        for j0, f0 in enumerate(per_bL[bL]):
            if (bL, j0) in used or f0["zero_of_B"] or _near_pos_int(f0["res"]):
                continue
            chain = [(bL, j0, f0)]
            for bL2 in BL_GRID[i + 1:]:
                prev = chain[-1][2]
                cand = [(j, f) for j, f in enumerate(per_bL[bL2])
                        if (bL2, j) not in used and abs(f["z"] - f0["z"]) <= POS_TOL_BL * abs(f0["z"])
                        and abs((f["res"] - prev["res"]) - 1) <= RES_STEP_TOL
                        and not f["zero_of_B"] and not _near_pos_int(f["res"])]
                if not cand:
                    break
                j, f = min(cand, key=lambda t: abs(t[1]["z"] - f0["z"]))
                chain.append((bL2, j, f))
            if len(chain) >= MIN_CHAIN:
                for bL2, j, f in chain:
                    used.add((bL2, j))
                zs = sorted([f["z"] for _, _, f in chain], key=lambda z: (mp.re(z), mp.im(z)))
                zmed = zs[len(zs) // 2]
                betas = sorted([mp.re(bb - 1 - f["res"]) for bb, _, f in chain])
                chains.append(dict(z=zmed, beta=betas[len(betas) // 2], bL=[bb for bb, _, _ in chain],
                                   residues=[f["res"] for _, _, f in chain],
                                   pos_spread=max(abs(z - zmed) for z in zs) / abs(zmed),
                                   beta_spread=betas[-1] - betas[0]))
    rejected = []
    for bL in BL_GRID:
        for j, f in enumerate(per_bL[bL]):
            if (bL, j) in used:
                continue
            why = ("zero of B (matched by a root of B's own Pade numerator)" if f["zero_of_B"] else
                   "residue near a positive integer (zero of B)" if _near_pos_int(f["res"]) else
                   "not fixed across bL or residue does not step by 1 (chain shorter than %d)" % MIN_CHAIN)
            rejected.append(dict(z=f["z"], res=f["res"], bL=bL, why=why))
    chains.sort(key=lambda ch: abs(ch["z"]))
    out = dict(supported=chains, rejected=rejected,
               n_stable=sum(len(v) for v in per_bL.values()))
    if chains:
        out["answer"] = chains[0]
        out["status"] = "supported answer"
    else:
        out["answer"] = None
        out["status"] = "no supported answer"
    return out


def rich(seq, ks, order):
    """Richardson extrapolation of order `order` at the last point ks[-1] (same formula as theory2/frozen_kerr_toy.py)."""
    N = ks[-1]
    tot = mp.mpf(0)
    for j in range(order + 1):
        k = N - j
        tot += seq[ks.index(k)] * mp.mpf(k) ** order * (-1) ** j / (mp.factorial(j) * mp.factorial(order - j))
    return tot


def ratio_reading(c):
    K = len(c) - 1
    ks = list(range(KMIN_RATIO, K))
    out = dict(orders={})
    try:
        invA = [c[k + 1] / c[k] - c[k] / c[k - 1] for k in ks]
    except ZeroDivisionError:
        out.update(status="no supported answer", why="a zero coefficient"); return out
    ok = True
    for o in (2, 3):
        iA = rich(invA, ks, o)
        if iA <= 0:
            out["orders"][o] = dict(A=None, beta=None); ok = False; continue
        A = 1 / iA
        beta = rich([A * c[k + 1] / c[k] - k for k in ks], ks, o)
        out["orders"][o] = dict(A=A, beta=beta)
    if ok:
        A2, A3 = out["orders"][2]["A"], out["orders"][3]["A"]
        if abs(A2 - A3) / A3 > RATIO_AGREE:
            ok = False; out["why"] = "Richardson orders 2 and 3 disagree on A by more than %s" % RATIO_AGREE
    else:
        out["why"] = "Richardson 1/A not positive"
    out["status"] = "supported answer" if ok else "no supported answer"
    if ok:
        A, beta = out["orders"][3]["A"], out["orders"][3]["beta"]
        ks2 = list(range(KMIN_RATIO, K + 1))
        seq = [c[k] * A ** (k + beta) * mp.rgamma(k + beta) for k in ks2]
        out["S_blind_crude"] = rich(seq, ks2, 3)
    return out


def multiplier(c, A, beta, norm, kmin=KMIN_RATIO):
    """M_k = c_k A^(k+beta)/(norm Gamma(k+beta)); returns raw M_K and Richardson orders 2, 3 at K. Inputs supplied by the
    caller (this is not a blind reading)."""
    K = len(c) - 1
    ks = list(range(kmin, K + 1))
    A = mp.mpf(A); beta = mp.mpf(beta); norm = mp.mpf(norm)
    Mk = [c[k] * A ** (k + beta) * mp.rgamma(k + beta) / norm for k in ks]
    return dict(raw=Mk[-1], R2=rich(Mk, ks, 2), R3=rich(Mk, ks, 3))


def read_series(c):
    """The instrument of record for BAR-TL2. c = list of the coefficients c_0..c_K (mpf or str)."""
    with mp.workdps(DPS):
        c = [mp.mpf(x) for x in c]
        return dict(borel=borel_chain(c), ratio=ratio_reading(c), params=PARAMS)


def fmt(r, nd=12):
    """JSON-friendly rendering of read_series output."""
    def z(x):
        if x is None:
            return None
        x = mp.mpc(x)
        if mp.im(x) == 0:
            return mp.nstr(mp.re(x), nd)
        return "%s%s%si" % (mp.nstr(mp.re(x), nd), "+" if mp.im(x) > 0 else "-", mp.nstr(abs(mp.im(x)), nd))
    b = r["borel"]
    out = dict(borel=dict(status=b["status"], n_stable=b["n_stable"],
                          answer=None if b["answer"] is None else dict(z=z(b["answer"]["z"]), beta=mp.nstr(b["answer"]["beta"], 6),
                                                                       bL=b["answer"]["bL"]),
                          supported=[dict(z=z(ch["z"]), beta=mp.nstr(ch["beta"], 6), bL=ch["bL"],
                                          residues=[z(x, ) for x in ch["residues"]], pos_spread=mp.nstr(ch["pos_spread"], 3),
                                          beta_spread=mp.nstr(ch["beta_spread"], 3)) for ch in b["supported"]],
                          rejected=[dict(z=z(x["z"]), res=z(x["res"]), bL=x["bL"], why=x["why"]) for x in b["rejected"]]))
    ra = r["ratio"]
    out["ratio"] = dict(status=ra["status"], why=ra.get("why"),
                        orders={o: dict(A=z(v["A"]), beta=None if v["beta"] is None else mp.nstr(v["beta"], 6))
                                for o, v in ra["orders"].items()},
                        S_blind_crude=None if "S_blind_crude" not in ra else mp.nstr(ra["S_blind_crude"], 6))
    out["params"] = r["params"]
    return out


if __name__ == "__main__":
    d = json.load(open(sys.argv[1]))
    c = d.get("g") or d.get("E")
    print(json.dumps(fmt(read_series(c[:41])), indent=1))
