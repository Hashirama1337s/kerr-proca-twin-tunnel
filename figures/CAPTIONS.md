# Figure captions and sources

## In plain words
Both figures are drawn by `python figures/make_figures.py` from result files shipped under data/ (the hero figure also re-runs the TL3 fits of scripts/tl3/width_fit.py); no number is typed
into a plot by hand. For each figure: the point, the caption as printed, the alt text, and the source of every plotted
series and caption number.

## figures/twin_tunnel.svg

- **Point.** Once the smooth 1/m part of log Q is removed, what is left sits on the predicted twin curve
  log(1 - e^(-m ΔA)) (weight -1) on both sides of threshold, not on log(1 + e^(-m ΔA)) (weight +1) or on zero (one
  exponential); and with the weight fixed, -1 fits log Q about a thousand times better than 0 or +1.
- **Why it replaced the first version.** The first hero figure plotted Q with and without the twin bracket against 1/m;
  the two differ by a factor 1/(1 - e^(-m ΔA)), 14% at m = 8 and 4e-6 at m = 48, on a curve dominated by the 1/m rise,
  so the contrast was weak. This version plots the twin term itself.
- **Caption.** Both detunings (blue circles: δ = +1/50, orange squares: δ = -1/50; they lie on top of each other). Left: log Q
  minus its smooth 1/m part, the part taken from the TL3 fit with the twin weight left free (all 15 m, J = 4; this fit
  variant reads s = -0.9992 and -0.9993); solid: the predicted twin term log(1 - e^(-m ΔA)) (weight -1),
  dashed: log(1 + e^(-m ΔA)) (weight +1), dotted: one exponential (weight 0). The left panel shows the size and
  sign of the term; the right panel is the test: the rms residual of the best fit of log Q with the weight fixed at -1, 0
  or +1, each with its own smooth part. Weight -1 leaves 1.8e-7 and 1.6e-7; one exponential leaves 2.5e-4, about
  1.4e3 and 1.6e3 times more, and weight +1 leaves 5.5e-4.
- **Honest reading.** The left panel is not independent of the fit: its smooth part comes from a fit in which the
  weight s is free, so the points sit where that fit put the twin term. The right panel is the test: three fits, each
  with its own smooth part, differing only in the fixed weight.
- **Alt text.** What is left of log Q after its smooth part, against the weight -1 and +1 twin curves.
- **Sources.** Q(m): data/tl3/verdict.json, arms[Xp|Xm].Q (12 digits). ΔA = 4π|varpi| from
  data/theory2/PREDICTION2.json, spins["9/10"].deltas["1/50" | "-1/50"].varpi, as in the sealed scorer (equal on both
  arms; asserted). Fits: scripts/tl3/width_fit.py, logfit2 (free weight s with its t/m correction) and logfit (weight
  fixed at -1, 0, +1), all 15 m, J = 4, 30 digits; one of the nine window/degree variants the sealed scorer uses.
  Every number in the caption (s = -0.9992 and -0.9993, the rms values 1.8e-7, 1.6e-7, 2.5e-4, 5.5e-4 and the ratios
  1.4e3 and 1.6e3) is printed by `python figures/make_figures.py`. The 14% and 4e-6 above are
  1/(1 - e^(-m ΔA)) - 1 at m = 8 and 48 from the same ΔA (paper section 3.2 prints the m = 8 and 48 ratios 0.1255 and
  3.901e-6).

## figures/physical_rate.svg

- **Point.** The directly solved physical rate agrees with the rate converted from the width far inside the sealed
  tolerance at every m, on both sides of threshold.
- **Caption.** Deviation of the directly solved physical rate from the rate converted from the width, at m = 8 to 32
  on both sides of threshold (log scale). Dotted lines: the sealed tolerance at each m.
- **Alt text.** Physical-rate deviation against tolerance.
- **Sources.** data/tl4/verdict_tl4a.json, arms[Xm|Xp].points[m].dev_P2 (solid) and tol_P2 (dotted), m = 8, 12, 16,
  24, 32.
