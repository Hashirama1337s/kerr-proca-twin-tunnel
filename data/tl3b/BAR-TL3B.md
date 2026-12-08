# BAR-TL3B: blind second implementation of the TL3 finite-m complex eigenvalues (doctrine #31)

Amendment-type follow-up to BAR-TL3 (sealed 0461469ddc, HOLD; referee/REFEREE_TL3_POST.md "single next strike").
Sealed before the blind seat starts. The blind seat is fenced from tl3/, tl2/, theory2/, referee/, seats/, LOG.md,
WHERE-ELSE.md (fence e6ca1879) and from DARKPHOTON/splus/ (the first solver). It gets the object only, never mu values.

## Object
Proca field of mass mu on Kerr (M = 1, a = 9/10), FKKS separation, S = +1 polarisation, l = m fundamental (no radial
nodes), quasi-bound boundary conditions (ingoing at the horizon, decaying at infinity), at REAL frequency
omega = m Omega_H (1 + delta), eigenvalue = complex mu; g = mu/m. Points: delta = -1/50 at m = 12, 20, 32;
delta = +1/50 at m = 16.

## Method required of the blind seat
A formulation different from the first solver (Frobenius + Taylor-step shooting + Wronskian): a Leaver-type continued
fraction (or spectral/Chebyshev collocation) for the coupled radial + angular problem, with its own convergence check
(two truncations/precisions agreeing). Calibration: reproduce the published S = +1 values of Dolan, arXiv 1806.01604
Table I (or another published Proca Kerr table) before the Kerr points.

## Pass rule (scored by tl3b/compare_tl3b.py against tl3/runs/{Xm,Xp}.jsonl, after the seat reports)
- For each of the 4 points: |Im g_blind / Im g_first - 1| <= 1e-20 and |Re g_blind / Re g_first - 1| <= 1e-30.
- HOLD if all 4 agree; FAILED if any point disagrees beyond tolerance while the blind seat's own convergence check
  passes at that point; VOID if the blind seat's convergence check fails or it lands on another branch (nodes != 0).
- Blind seat's self-reported precision must be >= 25 digits in Im g, else that point is VOID.

## Seal fields
claim: the TL3 finite-m Im g values are reproduced by an independent formulation to 1e-20 relative.
formula_ref: tl3/BAR-TL3.md:1-40; referee/REFEREE_TL3_POST.md:1-20
depends_on: 0461469ddc
calibrated_on: none - tolerances set from the first solver's two-setting agreement (~1e-42) and the 25-digit floor, before any blind output
null_not_symmetry: the outgoing-horizon branch (rho of opposite sign) and the first overtone give different mu; a blind value on either would fail Re g at 1e-30
target_form: interval
parameters: delta = -1/50 (m = 12, 20, 32), +1/50 (m = 16); a = 9/10 fixed - the TL3 gating spin
instruments: tl3b/compare_tl3b.py; the blind seat's own code in <BLIND>/
positive control: blind seat reproduces a published Proca Kerr table (Dolan 1806.01604 Table I).
null: compare script must flag a planted 1e-15 shift in Im g (selftest in compare_tl3b.py).
kill: VOID on branch error or failed convergence; no tolerance retuning.
deterministic, no RNG.
