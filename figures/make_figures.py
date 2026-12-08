"""make_figures.py -- draw the release figures from data shipped in this repository (no hand-typed numbers).

Run from anywhere:  python figures/make_figures.py
Writes figures/twin_tunnel.svg and figures/physical_rate.svg. Python 3.11, matplotlib, mpmath (the hero figure re-runs the TL3 log-space fits of scripts/tl3/width_fit.py).
"""
import json
import logging
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data")

BG, BORDER, GRID, AX, TXT = "#1c2026", "#2f353d", "#22272e", "#9aa4ae", "#e8edf2"
CAT = ["#3987e5", "#d95926", "#199e70", "#c98500"]
plt.rcParams.update({"svg.fonttype": "none", "font.family": ["Segoe UI", "Helvetica", "Arial", "sans-serif"],
                     "font.size": 11, "text.color": TXT, "axes.labelcolor": TXT, "xtick.color": AX,
                     "ytick.color": AX, "axes.edgecolor": BORDER, "figure.facecolor": BG, "axes.facecolor": BG,
                     "svg.hashsalt": "twin-tunnel"})


def load(rel):
    with open(os.path.join(DATA, rel), encoding="utf-8") as f:
        return json.load(f)


def style(ax):
    ax.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for s in ax.spines.values():
        s.set_color(BORDER)


def save(fig, name):
    fig.savefig(os.path.join(HERE, name), format="svg", facecolor=BG, metadata={"Date": None})
    plt.close(fig)


def twin_tunnel():
    """The twin term made visible, both detunings (Xp: delta = +1/50, Xm: delta = -1/50).

    Left: r(m) = log Q(m) - B(m), where B(m) = sum_{j<=4} b_j m^-j is the smooth part of the scorer's free-weight fit
    log Q = log(1 + e^{-m dA}(s + t/m)) + B(m) (scripts/tl3/width_fit.logfit2, all 15 m, J = 4; s is fitted, not
    imposed), drawn against log(1 - e^{-m dA}) (weight -1), log(1 + e^{-m dA}) (weight +1) and 0 (one exponential).
    Right: rms residual of the best fit of log Q with the twin weight FIXED at -1, 0 or +1, each with its own smooth
    part (width_fit.logfit, same m and J). dA = 4 pi |varpi|, as in the sealed scorer."""
    import sys
    import mpmath as mp
    sys.path.insert(0, os.path.join(ROOT, "scripts", "tl3"))
    import width_fit as WF
    mp.mp.dps = 30
    J = 4
    P2 = load("theory2/PREDICTION2.json")["spins"]["9/10"]["deltas"]
    arms = {a["arm"]: a for a in load("tl3/verdict.json")["arms"]}
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(9, 5.0), gridspec_kw={"width_ratios": [1.65, 1]})
    style(ax)
    style(bx)
    spec = (("Xp", "delta = +1/50 (decaying side)", "o", CAT[0], None),
            ("Xm", "delta = -1/50 (growing side)", "s", CAT[1], BG))
    dAs, rms, printed = {}, {}, []
    for arm, label, mk, c, mfc in spec:
        a = arms[arm]
        dA = 4 * mp.pi * abs(mp.mpf(P2[a["delta"]]["varpi"]))
        dAs[arm] = dA
        ms = sorted(int(k) for k in a["Q"])
        Q = [mp.mpf(a["Q"][str(m)]) for m in ms]
        f = WF.logfit2(ms, Q, dA, J)
        ys = [mp.log(q) - mp.log(1 + mp.exp(-m * dA) * (f["s"] + f["t"] / mp.mpf(m))) for m, q in zip(ms, Q)]
        b, _ = WF._lin(ms, ys, J)
        r = [float(mp.log(q) - sum(b[j] * mp.mpf(m) ** (-j) for j in range(J + 1))) for m, q in zip(ms, Q)]
        ax.plot(ms, r, mk, color=c, ms=7 if mk == "o" else 12, mfc=mfc if mfc else c, mec=c, mew=2, ls="none",
                label="measured, " + label, zorder=4 if mk == "o" else 3)
        rms[arm] = {s: float(WF.logfit(ms, Q, dA, J, s=s)["rms"]) for s in (-1, 0, 1)}
        printed.append("%s: free-fit weight s = %s (t = %s); rms of fixed-weight fits: s=-1 %.2e, s=0 %.2e, s=+1 %.2e"
                       % (arm, mp.nstr(f["s"], 6), mp.nstr(f["t"], 4), rms[arm][-1], rms[arm][0], rms[arm][1]))
    assert abs(dAs["Xp"] - dAs["Xm"]) < mp.mpf("1e-25")
    dA = float(dAs["Xp"])
    mm = [6 + 0.25 * k for k in range(177)]
    ax.plot(mm, [math.log(1 - math.exp(-m * dA)) for m in mm], "-", color=CAT[2], lw=2, zorder=2,
            label="predicted, twin weight -1:  log(1 - e^(-m dA))")
    ax.plot(mm, [math.log(1 + math.exp(-m * dA)) for m in mm], "--", color=CAT[3], lw=2, zorder=2,
            label="alternative, twin weight +1:  log(1 + e^(-m dA))")
    ax.axhline(0.0, color=AX, lw=1.5, ls=":", zorder=1, label="one exponential (weight 0)")
    ax.set_xlim(6, 50)
    ax.set_xlabel("azimuthal number m")
    ax.set_ylabel("log Q  minus its smooth 1/m part")
    ax.set_title("What the smooth part leaves", color=TXT, fontsize=11)
    leg = ax.legend(loc="lower right", fontsize=8.5, frameon=True)
    leg.get_frame().set_facecolor(BG)
    leg.get_frame().set_edgecolor(BORDER)
    rows = ((-1, "weight -1\n(predicted)"), (0, "weight 0\n(one exponential)"), (1, "weight +1"))
    for arm, label, mk, c, mfc in spec:
        off = -0.14 if arm == "Xp" else 0.14
        for k, (s, _) in enumerate(rows):
            v = rms[arm][s]
            bx.plot([v], [k + off], mk, color=c, ms=8 if mk == "o" else 9, mfc=mfc if mfc else c, mec=c, mew=2)
            bx.annotate("%.1e" % v, xy=(v, k + off), xytext=(8, 0), textcoords="offset points", va="center",
                        color=TXT, fontsize=8.5)
    bx.set_xscale("log")
    bx.set_xlim(3e-8, 1e-2)
    bx.set_ylim(2.6, -0.6)
    bx.set_yticks(range(3))
    bx.set_yticklabels([t for _, t in rows], fontsize=9)
    bx.set_xlabel("rms residual of the best fit of log Q\n(log scale; lower is better)")
    bx.set_title("How well each weight fits", color=TXT, fontsize=11)
    fig.suptitle("Proca cloud on Kerr (a = 0.9): the second exponential has weight -1", color=TXT, fontsize=12)
    fig.tight_layout()
    save(fig, "twin_tunnel.svg")
    for line in printed:
        print(line)
    print("rms ratio s=0 over s=-1: Xp %.3g, Xm %.3g; at m = 8 the twin term log(1 - e^(-m dA)) = %.4f"
          % (rms["Xp"][0] / rms["Xp"][-1], rms["Xm"][0] / rms["Xm"][-1], math.log(1 - math.exp(-8 * dA))))


def physical_rate():
    """|R_meas/R_pred - 1| at each m against the sealed tolerance (BAR-TL4a re-score of BAR-TL4)."""
    v = load("tl4/verdict_tl4a.json")["arms"]
    fig, ax = plt.subplots(figsize=(9, 4.8))
    style(ax)
    for i, (arm, label) in enumerate((("Xm", "growing side, delta = -1/50"), ("Xp", "decaying side, delta = +1/50"))):
        pts = v[arm]["points"]
        ms = sorted(int(m) for m in pts)
        dev = [float(pts[str(m)]["dev_P2"]) for m in ms]
        tol = [float(pts[str(m)]["tol_P2"]) for m in ms]
        ax.plot(ms, dev, "-o", color=CAT[i], lw=2, ms=8, label=label + ": measured deviation")
        ax.plot(ms, tol, ":", color=CAT[i], lw=1.5, label=label + ": sealed tolerance")
    ax.set_yscale("log")
    ax.set_xlabel("azimuthal number m")
    ax.set_ylabel("|R_meas / R_pred - 1|  (log scale)")
    ax.set_title("Physical growth / decay rate: solved directly vs converted from the width", color=TXT, fontsize=12)
    leg = ax.legend(loc="upper right", fontsize=9, frameon=True)
    leg.get_frame().set_facecolor(BG)
    leg.get_frame().set_edgecolor(BORDER)
    fig.tight_layout()
    save(fig, "physical_rate.svg")


if __name__ == "__main__":
    twin_tunnel()
    physical_rate()
    print("figures written: twin_tunnel.svg, physical_rate.svg")
