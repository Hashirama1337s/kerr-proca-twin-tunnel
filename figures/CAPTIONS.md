# Figure captions and sources

## In plain words
Both figures are drawn by `python figures/make_figures.py` from result files shipped under data/; no number is typed
into a plot by hand. For each figure: the point, the caption as printed, the alt text, and the source of every plotted
series and caption number.

## figures/twin_tunnel.svg

- **Point.** The measured width only becomes a smooth 1/m curve heading to 1 once the second (twin) exponential is
  divided out; at small m the twin term is visible as the gap between hollow and filled markers.
- **Caption.** Normalised width Q(m) on both sides of threshold (blue: δ = +1/50, orange: δ = -1/50). Hollow: Q
  itself; filled: Q divided by the predicted twin bracket 1 - e^(-m ΔA). The square at 1/m = 0 is the fitted limit a0
  with its spread (at most 2.1e-5) as bars.
- **Alt text.** Normalised width with and without the twin bracket.
- **Sources.** Q(m): data/tl3/verdict.json, arms[Xp|Xm].Q. ΔA = A_plus_30 - A_minus_30 from
  data/theory2/PREDICTION2.json, spins["9/10"].deltas["1/50" | "-1/50"]. a0 and its bars: data/tl3/verdict.json,
  arms[*].a0 and a0_spread; "at most 2.1e-5" = max a0_spread (2.09e-5, Xp), printed by the script.

## figures/physical_rate.svg

- **Point.** The directly solved physical rate agrees with the rate converted from the width far inside the sealed
  tolerance at every m, on both sides of threshold.
- **Caption.** Deviation of the directly solved physical rate from the rate converted from the width, at m = 8 to 32
  on both sides of threshold (log scale). Dotted lines: the sealed tolerance at each m.
- **Alt text.** Physical-rate deviation against tolerance.
- **Sources.** data/tl4/verdict_tl4a.json, arms[Xm|Xp].points[m].dev_P2 (solid) and tol_P2 (dotted), m = 8, 12, 16,
  24, 32.
