"""compare_tl3b.py - score BAR-TL3B: blind g = mu/m vs the first solver (tl3/runs/*.jsonl, settings[0].g).
usage: compare_tl3b.py <blind json> <out json>      blind json: {"points": [{"delta": "-1/50", "m": 12,
       "g_re": "...", "g_im": "...", "converged": true, "nodes": 0, "digits_im": 30}, ...]}
       compare_tl3b.py --selftest
"""
import sys, json
import mpmath as mp
mp.mp.dps = 80
ROOT = "<LAB>"
POINTS = [("-1/50", 12, "Xm"), ("-1/50", 20, "Xm"), ("-1/50", 32, "Xm"), ("1/50", 16, "Xp")]
TOL_IM, TOL_RE, MIN_DIGITS = mp.mpf("1e-20"), mp.mpf("1e-30"), 25


def first(tag, m):
    rec = None
    for line in open(f"{ROOT}/tl3/runs/{tag}.jsonl", encoding="utf-8"):
        d = json.loads(line)
        if d.get("m") == m and d.get("settings"):
            rec = d  # last line wins
    s = rec["settings"][0]["g"].strip("()").replace(" ", "")
    return mp.mpmathify(s)


def score(blind, ref=first):
    out, statuses = [], []
    bl = {(p["delta"], int(p["m"])): p for p in blind["points"]}
    for dl, m, tag in POINTS:
        p = bl.get((dl, m))
        if p is None:
            r = dict(delta=dl, m=m, status="VOID", why="missing")
        elif p.get("converged") is not True or int(p.get("nodes", -1)) != 0 or int(p.get("digits_im", 0)) < MIN_DIGITS:
            r = dict(delta=dl, m=m, status="VOID", why="blind convergence/branch/precision")
        else:
            g1 = ref(tag, m)
            gb = mp.mpc(mp.mpf(p["g_re"]), mp.mpf(p["g_im"]))
            di = abs(gb.imag / g1.imag - 1)
            dr = abs(gb.real / g1.real - 1)
            ok = bool(di <= TOL_IM and dr <= TOL_RE)
            r = dict(delta=dl, m=m, status="AGREE" if ok else "DISAGREE",
                     rel_im=mp.nstr(di, 3), rel_re=mp.nstr(dr, 3))
        out.append(r)
        statuses.append(r["status"])
    if "DISAGREE" in statuses:
        overall = "FAILED"
    elif "VOID" in statuses:
        overall = "VOID"
    else:
        overall = "HOLD"
    return dict(bar="BAR-TL3B", points=out, overall=overall)


def selftest():
    g = {("Xm", 12): mp.mpc("0.3", "-1e-30"), ("Xm", 20): mp.mpc("0.31", "-1e-45"),
         ("Xm", 32): mp.mpc("0.32", "-1e-70"), ("Xp", 16): mp.mpc("0.34", "2e-35")}
    ref = lambda t, m: g[(t, m)]
    mk = lambda f: {"points": [dict(delta=dl, m=m, g_re=mp.nstr(g[(t, m)].real, 60),
                                    g_im=mp.nstr(f(g[(t, m)].imag), 60), converged=True, nodes=0, digits_im=30)
                               for dl, m, t in POINTS]}
    assert score(mk(lambda x: x), ref)["overall"] == "HOLD"
    assert score(mk(lambda x: x * (1 + mp.mpf("1e-15"))), ref)["overall"] == "FAILED"
    b = mk(lambda x: x); b["points"][0]["nodes"] = 1
    assert score(b, ref)["overall"] == "VOID"
    print("compare_tl3b selftest PASS (truth HOLD, 1e-15 plant FAILED, wrong branch VOID)")


if __name__ == "__main__":
    if sys.argv[1] == "--selftest":
        selftest()
    else:
        r = score(json.load(open(sys.argv[1], encoding="utf-8")))
        json.dump(r, open(sys.argv[2], "w"), indent=1)
        print(json.dumps(r, indent=1))
