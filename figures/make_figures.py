"""make_figures.py -- draw the release figures from data shipped in this repository (no hand-typed numbers).

Run from anywhere:  python figures/make_figures.py
Writes figures/twin_tunnel.svg and figures/physical_rate.svg. Python 3.11, matplotlib, mpmath not needed.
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
    """Normalised width Q(m) with and without the predicted twin bracket (1 - e^{-m dA}), Xp and Xm arms."""
    P2 = load("theory2/PREDICTION2.json")["spins"]["9/10"]["deltas"]
    arms = {a["arm"]: a for a in load("tl3/verdict.json")["arms"]}
    fig, ax = plt.subplots(figsize=(9, 5.2))
    style(ax)
    for i, (arm, label) in enumerate((("Xp", "decaying side, delta = +1/50"), ("Xm", "growing side, delta = -1/50"))):
        a = arms[arm]
        d = P2[a["delta"]]
        dA = float(d["A_plus_30"]) - float(d["A_minus_30"])
        ms = sorted(int(k) for k in a["Q"])
        x = [1.0 / m for m in ms]
        q = [float(a["Q"][str(m)]) for m in ms]
        qb = [qq / (1.0 - math.exp(-m * dA)) for qq, m in zip(q, ms)]
        c = CAT[i]
        ax.plot(x, qb, "-o", color=c, lw=2, ms=8, label=label + ": Q / (1 - e^(-m dA))")
        ax.plot(x, q, "--o", color=c, lw=1.5, ms=8, mfc=BG, mec=c, label=label + ": Q (twin term not divided out)")
        a0, sp = float(a["a0"]), float(a["a0_spread"])
        ax.errorbar([0.0], [a0], yerr=[[sp], [sp]], fmt="s", color=c, ms=8, capsize=4, lw=2)
    spread = max(float(arms[k]["a0_spread"]) for k in ("Xp", "Xm"))
    ax.annotate("fitted limit a0 (bars: spread, at most %.1e)" % spread, xy=(0.0, 1.0), xytext=(0.012, 0.93), color=TXT, fontsize=10,
                arrowprops=dict(arrowstyle="->", color=AX))
    ax.set_xlim(-0.006, 0.135)
    ax.set_xlabel("1/m  (m = azimuthal number; m = 8 at the right, m = 48 at the left)")
    ax.set_ylabel("normalised width  Q = |Im g| m^(1/2) e^(m A_-) / C'")
    ax.set_title("Proca cloud on Kerr (a = 0.9): the width is two tunnelling exponentials", color=TXT, fontsize=12)
    leg = ax.legend(loc="lower left", fontsize=9, frameon=True)
    leg.get_frame().set_facecolor(BG)
    leg.get_frame().set_edgecolor(BORDER)
    fig.tight_layout()
    save(fig, "twin_tunnel.svg")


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
