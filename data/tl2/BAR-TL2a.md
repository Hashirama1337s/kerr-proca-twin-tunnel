# BAR-TL2a: amendment to BAR-TL2 (sealed 781866276d, HOLD): score the optional third point

Written and sealed BEFORE the third-point coefficient files exist (the runs were launched minutes earlier; no output yet).

## Why
BAR-TL2 sealed a third, non-gating point (a = 9/10, delta = 1/5; blind A_- = 1.04749672703607618850537727312 from
theory2/PREDICTION2.json) with wider tolerances, scored only if its files were pinned at seal time. They did not exist at
seal time, so the parent records it as NOT RUN. This amendment scores it with the parent's sealed code, unchanged.
It is a third blind, out-of-sample point (different delta, A_- about 2.8 times prim1's), and the dose-response check
(A_meas rises from delta = 1/4 to delta = 1/5) the parent defined.

## What is sealed here (nothing new is predicted; all thresholds are the parent's)
- Runs: tl2/run_series_off.py (parent-pinned engine) at (9/10, 1/5): K = 40, dps 130, N_extra 30 ->
  tl2/coeffs/ser_a090_d1o5_K40.json; precision reference K = 24, dps 170 -> tl2/coeffs/ref_a090_d1o5_K24_d170.json.
- Scorer: tl2/verdict_tl2a.py (wrapper; see its docstring). It calls the parent's verdict_tl2.main unchanged and only
  answers the parent's "pinned at seal time" test True for these two files. Third-point rules (parent, sealed):
  P1 real and within 2.5% of A_-, supported ratio reading agreeing; P2 beta in -0.5 +- 0.4; P3 M Richardson 2 and 3 in
  [0.7, 1.4]; precision control <= 1e-60 vs the reference; P4 sign from k >= 32 reported.
- Reproducibility check: the re-scored primaries and N1 must give the parent's branches and overall HOLD, else VOID.
- Outcomes: PASS / FAILED (<branch>) / VOID / NOT RUN, plus dose-response holds / not. The parent's verdict is never
  changed by this amendment.

## Readings fixed now
- PASS: the blind formula holds at a third decaying-side point, with the parent's wider tolerances.
- FAILED (supported answer elsewhere / exponent wrong / constant wrong): against the formula at delta = 1/5 (the parent
  flagged this point as the weakest-resolved: sign settles later, P4 from k >= 32).
- FAILED (no supported answer / readings disagree): instrument-level at this point; nothing for or against.
- VOID: provenance, precision or reproducibility broken.

## Honesty record
- The lead has seen the parent's HOLD and its measured numbers (prim1, prim2) before writing this amendment. Nothing in the
  third point's rules was changed; they were sealed in the parent before any data.
- The lead has not seen any third-point output.

## Seal fields
claim: the blind A_- / beta / C' prediction (theory2/RESULT2.md) also holds at (a, delta) = (9/10, 1/5) under BAR-TL2's sealed third-point rules.
formula_ref: tl2/verdict_tl2a.py:1-70; tl2/verdict_tl2.py:202-232; tl2/verdict_tl2.py:258-315; tl2/verdict_tl2.py:365-458; theory2/PREDICTION2.json:390-410
calibrated_on: 781866276d (all third-point tolerances were sealed in the parent bar before any data; this amendment sets none)
null_not_symmetry: the parent's N1 (threshold, delta = 0) changes the answer: there the predicted A_- term is suppressed below the angular pair at K = 40, so a supported real positive pole there would contradict the size prediction; re-scored here, must reproduce 'N1 not violated'
target_form: A_- = 1.04749672703607618850537727312 (theory2/PREDICTION2.json:396, exact to the printed 30 digits); pass if |A_meas/A_- - 1| <= 0.025 and beta in [-0.9, -0.1] and M Richardson 2, 3 in [0.7, 1.4]
parameters: (a, delta) = (9/10, 1/4), (19/20, 3/20) [parent, re-scored], (9/10, 1/5) [new data]; K = 40; dps = 130, 170 (reference)
toy_model: parent's C7 frozen-Kerr toy at 9/10 (M R2 0.99744, R3 1.00005) and selftest plants 64/64
ceiling: parent's K = 40 ceiling section; the third point is the parent's lowest-confidence point (sign settles later, P4 from k >= 32), tolerances widened accordingly
instruments: tl2/verdict_tl2a.py; tl2/verdict_tl2.py; tl2/borel_v2.py; tl2/run_series_off.py
depends_on: 781866276d
positive control: parent's selftest_tl2.out (64/64), incl. third-point plants C19 and D-series stubs; the reproducibility check on prim1/prim2/N1.
null: parent's N1 (re-scored, must reproduce "N1 not violated").
kill: VOID if the reproducibility check or the precision control fails; no retuning of any tolerance.
deterministic, no RNG.
