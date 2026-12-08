"""verdict_tl2.py - score BAR-TL2 (off-threshold Borel singularity of the large-m S=+1 Proca ladder on Kerr, against the
blind predictions theory2/PREDICTION2.json; theory2/RESULT2.md sections 4, 5, 7).
usage: verdict_tl2.py <out json> <seal id>

Runs (coefficients c_0..c_40 of mu/m = sum_k c_k m^-k at fixed real omega = m Omega_H (1 + delta)):
  prim1  a = 9/10,  delta = 1/4   coeffs  tl2/coeffs/ser_a090_d1o4_K40.json      (gating)
  prim2  a = 19/20, delta = 3/20  coeffs  tl2/coeffs/ser_a095_d3o20_K40.json     (gating)
  third  a = 9/10,  delta = 1/5   coeffs  tl2/coeffs/ser_a090_d1o5_K40.json      (optional; scored only if the file exists
                                   AND is pinned in tl2_sha256.txt; NEVER gates HOLD; absent -> "NOT RUN", present but
                                   unpinned -> "NOT SCORED"; neither affects the overall verdict)
  N1     a = 9/10,  delta = 0     coeffs  coeffs/ser_a090_K40_d130.json (the TL1 threshold run; sha256 must equal its TL1 pin)

Order of operations (non-selftest):
  1. the anchored line "SEAL BAR-TL2 <id>" must be a full line of the lane LOG.md, and every pin in tl2/tl2_sha256.txt must
     match; otherwise VOID and NO coefficient file is opened (the output records coefficient_files_read = 0).
  2. PROV per run (VOID if broken): JSON parses; K == 40; exactly 41 coefficients, each a finite real number; fields a and
     delta equal the run's (a, delta) (a missing delta field is accepted only for N1, whose engine predates delta);
     resid <= 1e-5 (SANITY ONLY: the engine's absolute residual through order 2K-1 grows fast off threshold while the
     coefficients stay accurate - referee TL2 B1; required for the TL2 runs, checked if present for N1); leading orders agree
     with the analytic values of PREDICTION2 (|c_0/g0 - 1| <= 1e-25, |c_1/g1 - 1| <= 1e-20; r0 field, if present, within 1e-20
     relative): this guards against a run that converged to the wrong branch. N1 file: sha256 equals the TL1 pin. A missing
     primary file -> FAILED (coverage); a missing N1 file -> VOID.
     PRECISION CONTROL (referee TL2 B1): every scored off-threshold run needs its reference run
     tl2/coeffs/ref_<tag>_K24_d170.json (same run_series_off.py, K = 24, dps = 170, N_extra = 30; fields K = 24, 25 real
     coefficients, a and delta matching, resid <= 1e-5), and max_{k <= 24} |c_k(K40 file)/c_k(ref) - 1| <= 1e-60. Only that
     max is printed. Primary: reference missing or failing -> VOID. Third: reference missing -> "NOT SCORED"; failing -> VOID
     (reported; non-gating).
  3. Instrument tl2/borel_v2.py read_series(c_0..c_40) (no predicted value used). Then the sealed decisions below.

Sealed predictions, per primary run (third: same with the wider tolerances in brackets):
  P1 location: the Borel-chain answer (smallest-modulus SUPPORTED singularity) is real (|Im|/|A| <= 0.015) and within 1.5%
     (2.5%) of A_-; AND, if the ratio reading is supported, its Richardson-2 and -3 A both lie within 1.5% (2.5%) of A_-
     (a supported second reading that disagrees vetoes; an unsupported one does not).
  P2 exponent: Borel-chain beta (from the residues) in -0.5 +- 0.4; AND, if the ratio reading is supported, its
     Richardson-2 and -3 beta both in -0.5 +- 0.4. Borel beta out of band -> "exponent wrong"; Borel beta in band but a
     supported ratio beta out of band -> "readings disagree (exponent)" (instrument-level; referee TL2 B3).
  P3 constant: M_k = c_k pi A_-^(k-1/2) / (C' Gamma(k-1/2)) with A_- and C' from PREDICTION2; Richardson orders 2 and 3 at
     k = 40 both inside [0.85, 1.15] ([0.7, 1.4]).
  P4 sign (SECONDARY, reported, not gating): c_k > 0 for all k >= 24 (prim1), 26 (prim2), 32 (third).
Null N1 (gating): the instrument on the TL1 threshold coefficients returns NO supported real positive singularity.
HOLD = no VOID, P1 and P2 and P3 at prim1 and prim2, and N1 not violated. Otherwise FAILED. The third point and P4 are
reported (third: PASS / FAILED / VOID / NOT RUN, with dose-response) and never change the overall verdict.

Reading branches (each failure carries a fail_reading; fixed before any data):
  "P1-P3 pass"
  "no supported answer"         -> instrument-level: 40 orders / this instrument cannot resolve; nothing for or against
  "supported answer elsewhere"  -> against the location rule (sub-cases: a smaller supported singularity; a real one away
                                   from A_-; a complex one)
  "readings disagree"           -> Borel at A_-, supported ratio reading outside tolerance: not resolved (instrument-level)
  "readings disagree (exponent)" -> P1 holds, Borel beta in band, supported ratio beta out of band (instrument-level)
  "exponent wrong"              -> P1 holds, Borel beta out of band: against beta = -1/2
  "constant wrong"              -> P1, P2 hold, P3 fails: C' off, or A_- off by > ~0.35% (P3 is a joint test at the
                                   predicted A_-; see M_at_measured_A_R3_info)
  N1: "N1 not violated" / "null violated at A_H" (real singularity visible at threshold: the size prediction is wrong) /
      "null violated elsewhere" (a supported real positive pole away from A_H: instrument or rule problem)
  N1 sealed INFO reading (non-gating): N1 prints supported chains of every sign; a supported NEGATIVE-real chain in
      [-3.9, -3.3] (where TL1's leaked zeros sat) means v2's zero rejection failed on real data -> the primaries are
      flagged "instrument-suspect" (reported; does not change the overall verdict).
"""
import sys, os, json, hashlib
import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # TUNNEL-LADDER-2026-12-07
sys.path.insert(0, HERE)
import borel_v2 as BV

mp.mp.dps = 110
PRED = os.path.join(ROOT, "theory2", "PREDICTION2.json")
PINS = os.path.join(HERE, "tl2_sha256.txt")
TL1_PINS = os.path.join(ROOT, "tl1", "tl1_sha256.txt")
N1_SHA_TL1 = "59cc757b6765e5902ab450df136ff9064d66132f91ebf98684fe9f0925b7d4c4"  # coeffs/ser_a090_K40_d130.json in tl1_sha256.txt

REFS = {  # precision-control reference runs (K = 24, dps = 170, N_extra = 30); N1 has none (TL1 provenance by hash)
    "prim1": "tl2/coeffs/ref_a090_d1o4_K24_d170.json",
    "prim2": "tl2/coeffs/ref_a095_d3o20_K24_d170.json",
    "third": "tl2/coeffs/ref_a090_d1o5_K24_d170.json",
}
K_REF = 24
PREC_MAX = mp.mpf("1e-60")
NEG_ZERO_WINDOW = (mp.mpf("-3.9"), mp.mpf("-3.3"))
RUNS = {  # name: (a, delta, relative path, tol_A, M band, sign-from k, role)
    "prim1": ("9/10", "1/4", "tl2/coeffs/ser_a090_d1o4_K40.json", "0.015", ("0.85", "1.15"), 24, "primary"),
    "prim2": ("19/20", "3/20", "tl2/coeffs/ser_a095_d3o20_K40.json", "0.015", ("0.85", "1.15"), 26, "primary"),
    "third": ("9/10", "1/5", "tl2/coeffs/ser_a090_d1o5_K40.json", "0.025", ("0.7", "1.4"), 32, "third"),
    "N1": ("9/10", "0", "coeffs/ser_a090_K40_d130.json", "0.015", None, None, "null"),
}
BETA_C, BETA_W = mp.mpf("-0.5"), mp.mpf("0.4")
RESID_MAX = mp.mpf("1e-5")  # sanity only (referee TL2 B1); precision is gated by the K = 24 / dps 170 reference
G0_TOL, G1_TOL, R0_TOL = mp.mpf("1e-25"), mp.mpf("1e-20"), mp.mpf("1e-20")
K_REQ = 40
COEFF_READS = [0]


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def check_pins():
    bad = []
    if not os.path.exists(PINS):
        return ["tl2_sha256.txt missing"]
    n = 0
    for line in open(PINS, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        n += 1
        h, rel = line.split(None, 1)
        rel = rel.lstrip("*")
        p = rel if os.path.isabs(rel) else os.path.join(ROOT, rel)
        if not os.path.exists(p) or sha(p) != h:
            bad.append(rel)
    if n == 0:
        bad.append("tl2_sha256.txt empty")
    return bad


def pinned(rel):
    try:
        return any(line.split(None, 1)[1].strip().lstrip("*") == rel for line in open(PINS, encoding="utf-8") if line.strip())
    except Exception:
        return False


def frac(s):
    s = str(s).strip()
    if "/" in s:
        n, d = s.split("/")
        return mp.mpf(n) / mp.mpf(d)
    return mp.mpf(s)


def pc(s):
    s = s.strip("()").replace(" ", "").rstrip("j")
    i = max(s.rfind("+"), s.rfind("-"))
    return mp.mpc(mp.mpf(s[:i]), mp.mpf(s[i:]))


def pred_for(P, a, delta):
    q = P["spins"][a]["deltas"][delta]
    return dict(A=mp.mpf(q["A_minus_30"]), Cp=mp.mpf(q["C_prime"]), g0=mp.mpf(q["g0"]), g1=mp.mpf(q["g1"]),
                r0=mp.mpf(q["r0"]), A_plus=mp.mpf(q["A_plus_30"]), At=pc(q["At_pair"]), A0=pc(q["A0_pair"]),
                two_pi_varpi=mp.mpf(q["two_pi_abs_varpi"]))


def load_run(path, a, delta, pr, null=False, expect_sha=None):
    """PROV checks for one coefficient file. Returns (coeffs or None, list of void reasons, info dict)."""
    COEFF_READS[0] += 1
    info, void = {}, []
    if expect_sha is not None:
        h = sha(path)
        info["sha256"] = h
        if h != expect_sha:
            void.append("sha256 differs from the TL1 pin of the threshold run")
    try:
        d = json.load(open(path))
    except Exception as e:
        return None, ["JSON unreadable (%s)" % type(e).__name__], info
    try:
        if int(d.get("K", -1)) != K_REQ:
            void.append("K is %s, not %d" % (d.get("K"), K_REQ))
        gs = d["g"]
        if len(gs) != K_REQ + 1:
            void.append("%d coefficients, not %d" % (len(gs), K_REQ + 1))
        g = []
        for x in gs:
            if isinstance(x, str) and ("j" in x or "i" in x.lower().replace("inf", "")):
                raise ValueError("complex coefficient")
            v = mp.mpf(x)
            if not mp.isfinite(v):
                raise ValueError("non-finite coefficient")
            g.append(v)
    except Exception as e:
        return None, void + ["coefficients malformed (%s: %s)" % (type(e).__name__, e)], info
    if "a" in d:
        if abs(frac(d["a"]) - frac(a)) > mp.mpf("1e-25"):
            void.append("a field %s does not match %s" % (d["a"], a))
    elif not null:
        void.append("a field missing")
    if "delta" in d:
        if abs(frac(d["delta"]) - frac(delta)) > mp.mpf("1e-25"):
            void.append("delta field %s does not match %s" % (d["delta"], delta))
    elif not null:
        void.append("delta field missing")
    if "resid" in d:
        info["resid"] = str(d["resid"])
        if not (mp.mpf(d["resid"]) <= RESID_MAX):
            void.append("residual %s above %s" % (d["resid"], mp.nstr(RESID_MAX, 2)))
    elif not null:
        void.append("resid field missing")
    if "r0" in d and abs(mp.mpf(d["r0"]) / pr["r0"] - 1) > R0_TOL:
        void.append("r0 field differs from the analytic r0 (wrong branch?)")
    if len(g) >= 2:
        e0 = abs(g[0] / pr["g0"] - 1); e1 = abs(g[1] / pr["g1"] - 1)
        info["leading_order_rel_err"] = [mp.nstr(e0, 3), mp.nstr(e1, 3)]
        if e0 > G0_TOL or e1 > G1_TOL:
            void.append("c_0 or c_1 differs from the analytic leading orders (wrong branch or wrong object)")
    return g, void, info


def precision_control(g, refpath, a, delta):
    """Referee TL2 B1. Compare c_0..c_24 of the K = 40 file with the K = 24, dps = 170 reference run. Returns
    (ok, info dict, void reasons). Prints / returns ONLY the max relative deviation (no coefficient value)."""
    if refpath is None or not os.path.exists(refpath):
        return False, dict(precision_control="reference missing"), ["precision reference run missing"]
    COEFF_READS[0] += 1
    void = []
    try:
        d = json.load(open(refpath))
        ref = [mp.mpf(x) for x in d["g"]]
    except Exception as e:
        return False, dict(precision_control="reference unreadable"), ["precision reference unreadable (%s)" % type(e).__name__]
    if int(d.get("K", -1)) != K_REF or len(ref) != K_REF + 1:
        void.append("precision reference is not K = %d with %d coefficients" % (K_REF, K_REF + 1))
    if "a" not in d or abs(frac(d["a"]) - frac(a)) > mp.mpf("1e-25"):
        void.append("precision reference a field missing or mismatched")
    if "delta" not in d or abs(frac(d["delta"]) - frac(delta)) > mp.mpf("1e-25"):
        void.append("precision reference delta field missing or mismatched")
    if "resid" not in d or not (mp.mpf(d["resid"]) <= RESID_MAX):
        void.append("precision reference resid missing or above sanity bound")
    if void:
        return False, dict(precision_control="reference malformed"), void
    worst = mp.mpf(0)
    for k in range(K_REF + 1):
        dev = abs(g[k] / ref[k] - 1) if ref[k] != 0 else abs(g[k])
        worst = max(worst, dev)
    info = dict(precision_control_max_rel_dev_k0_24=mp.nstr(worst, 3), precision_control_limit=mp.nstr(PREC_MAX, 2))
    if not worst <= PREC_MAX:
        return False, info, ["precision control failed: max_k<=24 |c_k/c_k(ref) - 1| = %s > %s" % (mp.nstr(worst, 3), mp.nstr(PREC_MAX, 2))]
    return True, info, []


def dose_response(z3, z1, third_P1):
    """Reported only. Takes the measured A values as numbers (mpc), never strings (referee TL2 B2)."""
    rule = "A_meas(9/10, 1/5) > A_meas(9/10, 1/4), and the third point's P1 holds (reported only)"
    try:
        return dict(rule=rule, holds=bool(mp.re(mp.mpc(z3)) > mp.re(mp.mpc(z1)) and third_P1 is True),
                    A_third=zstr(z3, 12), A_prim1=zstr(z1, 12))
    except Exception as e:
        return dict(rule=rule, holds=None, note="dose-response unparsed (%s)" % type(e).__name__)


def zstr(z, nd=12):
    if z is None:
        return None
    z = mp.mpc(z)
    if mp.im(z) == 0:
        return mp.nstr(mp.re(z), nd)
    return "%s%s%si" % (mp.nstr(mp.re(z), nd), "+" if mp.im(z) > 0 else "-", mp.nstr(abs(mp.im(z)), nd))


def is_real_pos(z):
    z = mp.mpc(z)
    return mp.re(z) > 0 and abs(mp.im(z)) <= BV.REAL_IM_TOL * abs(z)


def decide_run(r, M, pred):
    """THE sealed decision for one scored run. r = borel_v2.read_series output; M = borel_v2.multiplier output at the
    predicted A_- and C'; pred = dict(A, tol_A, beta_c, beta_w, M_band). Returns a dict with P1, P2, P3, branch,
    fail_reading."""
    A, tol = mp.mpf(pred["A"]), mp.mpf(pred["tol_A"])
    bc, bw = mp.mpf(pred.get("beta_c", BETA_C)), mp.mpf(pred.get("beta_w", BETA_W))
    lo, hi = (mp.mpf(x) for x in pred["M_band"])
    b, ra = r["borel"], r["ratio"]
    out = dict()
    # P3 does not depend on the instrument reading (prediction-anchored multiplier)
    out["P3_M_raw40"] = mp.nstr(M["raw"], 8); out["P3_M_R2"] = mp.nstr(M["R2"], 8); out["P3_M_R3"] = mp.nstr(M["R3"], 8)
    P3 = bool(lo <= M["R2"] <= hi and lo <= M["R3"] <= hi)
    ratio_sup = ra["status"] == "supported answer"
    if ratio_sup:
        rA = [ra["orders"][o]["A"] for o in (2, 3)]
        rB = [ra["orders"][o]["beta"] for o in (2, 3)]
        out["ratio_A_rel"] = [mp.nstr(x / A - 1, 4) for x in rA]
        out["ratio_beta"] = [mp.nstr(x, 5) for x in rB]
    ans = b["answer"]
    if ans is None:
        out.update(P1=False, P2=False, P3=P3, branch="no supported answer",
                   fail_reading="no supported answer: the Borel chain found no singularity fixed across bL with residues stepping "
                                "by 1 (instrument-level: 40 orders or this instrument cannot resolve it; nothing for or against the rule)")
        return out
    Am = mp.mpc(ans["z"])
    rel = abs(Am - A) / A
    out["A_meas"] = zstr(Am, 15); out["A_rel_dist"] = mp.nstr(rel, 4); out["beta_borel"] = mp.nstr(ans["beta"], 5)
    out["Im_over_A"] = mp.nstr(mp.im(Am) / A, 3)
    if not (rel <= tol and is_real_pos(Am)):
        near = [ch for ch in b["supported"] if abs(mp.mpc(ch["z"]) - A) / A <= tol and is_real_pos(ch["z"])]
        sub = ("a smaller supported singularity at %s leads; a supported one at A_- also exists" % zstr(Am, 8) if near else
               "leading supported singularity is real at %s, away from A_-" % zstr(Am, 8) if is_real_pos(Am) else
               "leading supported singularity is complex/negative at %s" % zstr(Am, 8))
        out.update(P1=False, P2=False, P3=P3, branch="supported answer elsewhere",
                   fail_reading="supported answer elsewhere: " + sub + " (against the location rule)")
        return out
    if ratio_sup and not all(abs(x / A - 1) <= tol for x in rA):
        out.update(P1=False, P2=False, P3=P3, branch="readings disagree",
                   fail_reading="readings disagree: Borel chain at A_- but the supported ratio reading is outside tolerance "
                                "(not resolved; instrument-level)")
        return out
    borel_beta_ok = bool(abs(ans["beta"] - bc) <= bw)
    ratio_beta_ok = bool(not ratio_sup or all(abs(x - bc) <= bw for x in rB))
    P2 = borel_beta_ok and ratio_beta_ok
    out.update(P1=True, P2=P2, P3=P3)
    if not borel_beta_ok:
        out.update(branch="exponent wrong", fail_reading="location holds, Borel-chain exponent outside %s +- %s (against beta)" % (mp.nstr(bc, 3), mp.nstr(bw, 3)))
    elif not ratio_beta_ok:
        out.update(branch="readings disagree (exponent)",
                   fail_reading="readings disagree (exponent): Borel-chain beta in band but the supported ratio beta is outside "
                                "%s +- %s (not resolved; instrument-level)" % (mp.nstr(bc, 3), mp.nstr(bw, 3)))
    elif not P3:
        out.update(branch="constant wrong", fail_reading="constant wrong: C' off, or A_- off by > ~0.35%% (joint test; see "
                                                         "M_at_measured_A); Stokes multiplier outside [%s, %s]" % (pred["M_band"][0], pred["M_band"][1]))
    else:
        out.update(branch="P1-P3 pass")
    return out


def decide_null(r, A_H, tol=mp.mpf("0.015")):
    """THE sealed N1 decision: no supported real positive singularity on the threshold coefficients."""
    b = r["borel"]
    rp = [ch for ch in b["supported"] if is_real_pos(ch["z"])]
    lo, hi = NEG_ZERO_WINDOW
    neg = [ch for ch in b["supported"] if mp.re(mp.mpc(ch["z"])) < 0 and abs(mp.im(mp.mpc(ch["z"]))) <= BV.REAL_IM_TOL * abs(mp.mpc(ch["z"]))
           and lo <= mp.re(mp.mpc(ch["z"])) <= hi]
    out = dict(borel_status=b["status"],
               supported_all_signs=[dict(z=zstr(ch["z"], 10), beta=mp.nstr(ch.get("beta", mp.nan), 5), bL=ch.get("bL")) for ch in b["supported"]],
               real_positive_supported=[zstr(ch["z"], 10) for ch in rp])
    if neg:
        out["info_zero_rejection"] = ("INSTRUMENT-SUSPECT: supported negative-real chain(s) %s in [-3.9, -3.3], where TL1's leaked "
                                      "zeros sat: v2 zero rejection failed on real data; read the primaries as instrument-suspect "
                                      "(info, non-gating)" % [zstr(ch["z"], 8) for ch in neg])
        out["instrument_suspect"] = True
    else:
        out["info_zero_rejection"] = "no supported negative-real chain in [-3.9, -3.3] (v2 zero rejection not contradicted on real data)"
        out["instrument_suspect"] = False
    if not rp:
        out.update(violated=False, branch="N1 not violated")
    elif any(abs(mp.mpc(ch["z"]) - A_H) / A_H <= tol for ch in rp):
        out.update(violated=True, branch="null violated at A_H",
                   fail_reading="a supported real singularity at A_H is visible at threshold at K = 40: the size prediction "
                                "(k* ~ 117) is wrong; location consistent with A_H")
    else:
        out.update(violated=True, branch="null violated elsewhere",
                   fail_reading="a supported real positive pole away from A_H at threshold: instrument or rule problem")
    return out


def combine(runs, null, void):
    """Overall verdict. runs: dict name -> decision dict (or dict with coverage); third never gates."""
    if void:
        return "VOID"
    ok = all(runs.get(n, {}).get("branch") == "P1-P3 pass" for n in ("prim1", "prim2"))
    ok = ok and null is not None and null.get("violated") is False
    return "HOLD" if ok else "FAILED"


def discrimination(pr, tol):
    A = pr["A"]
    alts = {"A_plus": pr["A_plus"], "A_minus_minus_4pi_varpi": A - 2 * pr["two_pi_varpi"], "one_way_A_over_2": A / 2,
            "angular_pair_At": pr["At"], "inner_zero_pair_A0": pr["A0"]}
    d = {k: mp.nstr(abs(mp.mpc(v) - A) / A, 4) for k, v in alts.items()}
    ok = all(abs(mp.mpc(v) - A) / A > 2 * tol for v in alts.values())
    return d, ok


def main():
    outp, sid = sys.argv[1], sys.argv[2]
    st = sid == "selftest"  # env overrides honoured only in selftest
    res = dict(bar="BAR-TL2", seal=sid, instrument_params=BV.PARAMS, runs={})
    void = []
    if not st:
        logp = os.path.join(ROOT, "LOG.md")
        lines = open(logp, encoding="utf-8").read().splitlines() if os.path.exists(logp) else []
        if ("SEAL BAR-TL2 %s" % sid) not in [x.strip() for x in lines]:
            void.append("seal line missing in LOG.md")
        bp = check_pins()
        if bp:
            void.append("pins differ: " + ", ".join(bp))
        if void:
            res.update(void=void, overall="VOID", coefficient_files_read=COEFF_READS[0])
            json.dump(res, open(outp, "w"), indent=1); print("OVERALL VOID"); return
    P = json.load(open(PRED))
    decisions, null, ameas = {}, None, {}
    for name, (a, delta, rel, tolA, band, ksign, role) in RUNS.items():
        path = (os.environ.get("TL2_COEFF_" + name) if st else None) or os.path.join(ROOT, rel)
        pr = pred_for(P, a, delta)
        row = dict(a=a, delta=delta, role=role, file=rel, A_pred=mp.nstr(pr["A"], 30))
        res["runs"][name] = row
        if not os.path.exists(path):
            if role == "primary":
                row.update(coverage="coefficients missing -> FAILED (coverage)", branch="coverage")
                decisions[name] = row
            elif role == "third":
                row.update(third_point="NOT RUN (file absent; no effect on the overall verdict)")
            else:
                void.append("N1: threshold coefficient file missing")
            continue
        if role == "third" and not st and not pinned(rel):
            row.update(third_point="NOT SCORED (file present but not pinned at seal time; no effect on the overall verdict)")
            continue
        exp_sha = None
        if role == "null":
            exp_sha = (os.environ.get("TL2_N1_SHA") if st else None) or N1_SHA_TL1
        g, rv, info = load_run(path, a, delta, pr, null=(role == "null"), expect_sha=exp_sha)
        row["prov"] = info
        if role != "null":
            row["discrimination_rel_dist"], dok = discrimination(pr, mp.mpf(tolA))
            if not dok:
                rv.append("an alternative lies within 2x tolerance of A_-")
        if g is not None and not rv and role != "null":
            refrel = REFS[name]
            refpath = (os.environ.get("TL2_REF_" + name) if st else None) or os.path.join(ROOT, refrel)
            if role == "third" and (not os.path.exists(refpath) or (not st and not pinned(refrel))):
                row.update(third_point="NOT SCORED (precision reference run absent or unpinned; no effect on the overall verdict)")
                continue
            pok, pinfo, pvoid = precision_control(g, refpath, a, delta)
            row["prov"].update(pinfo)
            rv.extend(pvoid)
        if rv or g is None:
            row["void"] = rv or ["unreadable"]
            if role == "third":
                row["third_point"] = "VOID (reported; no effect on the overall verdict)"
            else:
                void.extend("%s: %s" % (name, v) for v in row["void"])
            continue
        r = BV.read_series(g)
        if r["borel"]["answer"] is not None:
            ameas[name] = mp.mpc(r["borel"]["answer"]["z"])
        row["instrument"] = BV.fmt(r)
        if role == "null":
            null = decide_null(r, pr["A"])
            row.update(null)
            continue
        M = BV.multiplier(g, pr["A"], mp.mpf("-0.5"), pr["Cp"] / mp.pi)
        dcs = decide_run(r, M, dict(A=pr["A"], tol_A=tolA, M_band=band))
        if r["borel"]["answer"] is not None:
            Mm = BV.multiplier(g, mp.re(r["borel"]["answer"]["z"]), mp.mpf("-0.5"), pr["Cp"] / mp.pi)
            dcs["M_at_measured_A_R3_info"] = mp.nstr(Mm["R3"], 6)
        row.update(dcs)
        sgn = [k for k in range(ksign, K_REQ + 1) if not g[k] > 0]
        row["P4_secondary_sign"] = dict(rule="c_k > 0 for all k >= %d" % ksign, holds=not sgn, exceptions=sgn)
        settle = next((k for k in range(1, K_REQ + 1) if all((g[j] > 0) == (g[K_REQ] > 0) for j in range(k, K_REQ + 1))), None)
        row["sign_settles_at_k"] = settle
        row["signs_c1_c40"] = "".join("+" if x > 0 else "-" for x in g[1:])
        if role == "third":
            row["third_point"] = "PASS" if row["branch"] == "P1-P3 pass" else "FAILED (%s; no effect on the overall verdict)" % row["branch"]
        else:
            decisions[name] = row
    if "third" in ameas and "prim1" in ameas:
        res["dose_response"] = dose_response(ameas["third"], ameas["prim1"], res["runs"]["third"].get("P1"))
    res["N1"] = null
    if null is not None and null.get("instrument_suspect"):
        res["instrument_suspect_info"] = null["info_zero_rejection"]
    res["void"] = void
    res["overall"] = combine(decisions, null, void)
    res["coefficient_files_read"] = COEFF_READS[0]
    json.dump(res, open(outp, "w"), indent=1, default=str)
    print("OVERALL", res["overall"])


if __name__ == "__main__":
    main()
