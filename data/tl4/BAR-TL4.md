# BAR-TL4: does the physical growth/decay rate Im omega (real mass, complex frequency) follow from TL3's Im g by Im omega = -m Im g/(dg0/dw) (1 + O(1/m)), with the O(1/m) term predicted? (DRAFT until sealed)

Lane: TUNNEL-LADDER. Follows BAR-TL3 (SEAL 0461469ddc, HOLD) and its blind replica BAR-TL3B (SEAL c4455c8370, HOLD).
Tests referee item S4 (referee/REFEREE_TL3_POST.md:60, "That conversion was not tested. Label it, or test it.") and
where-else lead 1 of TL3 (WHERE-ELSE.md:229-247). Lane guards LESSONS.md 1-3 and the TL3B traps are built in.

## In plain words
TL3 measured the leak of a dark-photon cloud in a proxy: the frequency was held real and the MASS was allowed to be
complex. Nature does it the other way round: the mass of the field is a fixed real number and the FREQUENCY becomes
complex; its imaginary part is the number of e-folds per unit time that a cloud grows (below threshold) or decays (above).
RESULT2 (theory2/RESULT2.md:117) converts one into the other with one derivative: Im omega = -m Im g/(dg0/dw) at leading
order. TL4 solves the physical problem directly, with a different instrument (the TL3B continued fraction, not TL3's
shooting code), at real masses copied from TL3's own modes, and checks that (a) it is the same mode, (b) the sign is
growth below threshold and decay above, (c) the leading conversion holds with no hidden O(1) prefactor (generic class;
note the factor of two in the old WKB literature, Arvanitaki-Dubovsky 1004.3558 Sec. 2.2, was in the tunnelling
EXPONENT, not a prefactor, so it is not what this plant models), and (d) the 1/m
correction is exactly the one the real-frequency series predicts.

Magic-trick line: from a proxy computed at real frequency and one derivative of a real series, predict the physical
growth rate of the cloud (a number of size 1e-21 to 1e-63 per unit time) before the solve, checked to the P2 tolerance 10 x series truncation: 8e-5 at m = 8 down to 7e-11 at m = 32
(about 4 to 10 digits). P2 is the decisive reading; P1 (fit r0, c1) is implied by P2 and kept as a readable summary.

Honest ceiling: the conversion is implicit-function algebra (first order in the tiny Im g); the content is (i) no hidden
O(1) factor, (ii) the 1/m correction is the predicted one, (iii) TL3's proxy and the physical problem are the same
analytic mode, seen by two different instruments. It does not test C' or A_+ again (TL3 did that); a theory-only ratio
is reported as information.

## Claim (sealed numbers: tl4/PREDICTION_TL4.json, written by tl4/pred_tl4.py before any TL4 Kerr solve)
Object: S = +1 fundamental FKKS Proca mode on Kerr (M = 1), a = 9/10, delta = -1/50 (Xm, superradiant) and +1/50
(Xp, decaying). TL3 point: real omega0 = m Omega_H (1 + delta), complex mu0 = m g_TL3 (tl3/runs/<arm>.jsonl, sealed run;
last completed line per m, setting 2). TL4 point: REAL mu_r = m Re g_TL3 (the same real mass), complex omega.

Exact first-order relation (this bar, derived; mu(omega) analytic along real omega, mu' = mu_R' + i mu_I'):
    omega_TL4 = omega0 - i Im(mu0)/mu'(omega0) + O(Im(mu0)^2)
    =>  Im omega = -m Im g_TL3 / G'(m) (1 + O((m A_w Im g)^2)),   Re omega = omega0 + O(m^2 A_w (Im g)^2),  A_w = dA/dw,
    G'(m) = d Re g/dw at fixed m = sum_k c_k'(w) m^-k  (the real-frequency RS series differentiated in w = omega/m).
RESULT2's form (RESULT2.md:117) keeps k = 0 only. Hence, with Im omega_lead = -m Im g_TL3 / c0':
    R(m) := Im omega_meas / Im omega_lead = R_pred(m) = c0'/G'(m) = 1 + d1/m + d2/m^2 + ...,   d1 = -c1'/c0'.

How dg0/dw is obtained (independent of any omega solve): the RS series c_0..c_10 at delta + j h, j = -2..2,
h = 1e-9 (exact rationals), from rs_engine via tl3/fm_complex.series (unmodified; real omega, real coefficients; residual
3.6e-52 / 7.9e-52), five-point stencil in delta, divided by Omega_H. Stencil check: 3-point vs 5-point differ by
7e-19 (c0') .. 3e-13 (c10'), i.e. the 3-point error; the 5-point error is O(h^4) ~ 1e-36. c_0 equals PREDICTION2 g0
to 1e-25 (checked by the scorer). Note: RESULT2's printed "dg0/dw = 1.2818766 at threshold" is the secant slope between
delta = +-1/50 (theory2/make_pred2.py:10); it is not the slope AT delta = +-1/50 and is used here only as a mutant.

| arm | delta | dg0/dw = c0' (at this delta) | c1' | d1 = -c1'/c0' |
|---|---|---|---|---|
| Xm | -1/50 | 1.2615773852231522628 | -1.3581509 | 1.0765498530 |
| Xp | +1/50 | 1.3034241691413465731 | -1.6182657 | 1.2415495639 |

Predictions per point (truncation = |c10'| m^-10/|G'|, the last kept term):
| arm | m | mu_r (real mass) | Im g_TL3 | Im omega_lead (RESULT2:117) | Im omega_pred (finite m) | R_pred | truncation |
|---|---|---|---|---|---|---|---|
| Xm | 8 | 2.55508031226080904258... | -2.5641957231e-22 | +1.62602516699e-21 | +1.78955949999474e-21 | 1.10057306389 | 8.0e-6 |
| Xm | 12 | 3.85856559944117572257... | -2.59504515062e-29 | +2.46838142251e-28 | +2.65017825621969e-28 | 1.07365021955 | 1.4e-7 |
| Xm | 16 | 5.16544764463205796723... | -2.32070383852e-36 | +2.94324088647e-35 | +3.11386919062172e-35 | 1.05797293213 | 7.5e-9 |
| Xm | 24 | 7.78338049082101209347... | -1.69601906882e-50 | +3.22647331257e-49 | +3.35744772542991e-49 | 1.04059367618 | 1.3e-10 |
| Xm | 32 | 10.4036930663819493401... | -1.21479566530e-64 | +3.08133783507e-63 | +3.17750491452032e-63 | 1.03120952151 | 7.2e-12 |
| Xp | 8 | 2.67104828341132900901... | +5.98764914523e-21 | -3.67502723180e-20 | -4.10481198016058e-20 | 1.11694736426 | 1.2e-5 |
| Xp | 12 | 4.03721000139403984983... | +2.55056445555e-27 | -2.34818213373e-26 | -2.54893471369709e-26 | 1.08549276356 | 1.9e-7 |
| Xp | 16 | 5.40743795137605515108... | +9.57145847586e-34 | -1.17493091842e-32 | -1.25390398965537e-32 | 1.06721507622 | 1.1e-8 |
| Xp | 24 | 8.15289032666128493311... | +1.22774679619e-46 | -2.26065495839e-45 | -2.36689918923763e-45 | 1.04699710164 | 1.8e-10 |
| Xp | 32 | 10.9011965989490137797... | +1.54089666783e-59 | -3.78301204918e-58 | -3.91958792805028e-58 | 1.03610241709 | 1.0e-11 |
(Full-precision strings in tl4/PREDICTION_TL4.json; this table is rounded.) Signs: Im omega > 0 (growth) for delta < 0,
< 0 (decay) for delta > 0, with time dependence e^{-i omega t}. The O(1/m) correction is 3-12% on this grid (R_pred - 1), so
"no 1/m term" (R = 1) and "the predicted 1/m term" are far apart in the c1 reading (d1 = 1.08 / 1.24 vs band 0.25).

Same-mode prediction (paired check): Re omega_TL4 = omega0 to O(m (Im g)^2) (< 1e-38 relative on this grid);
Re nu_TL4 = Re nu_TL3 likewise; node count 0 at both points (TL3: nodesR = 0 in both settings; TL4: series count);
ingoing exponent p = -i K_r(r+)/(r+ - r-) at the complex omega (built into the CF ansatz; recorded and checked).

Points: m in {8, 12, 16, 24, 32} on each side (5 per side, >= 3 required by the brief; the small m carry the 1/m trend,
the large m the finite-m identity at 1e-11). Why reuse TL3's Re mu rather than a "cleaner" real-mass grid: with
mu_r = m Re g_TL3 the TL4 root sits at Re omega = omega0 to 1e-38, so the same-mode check is a 20-digit identity and
no interpolation in mass is needed; a free mass grid would need TL3 Im g at untabled omega.

## Instrument
tl4/cf_omega.py: secant in omega at fixed real mu on the TL3B continued fraction (<BLIND>/work/
proca_cf.py, unmodified, pinned): radial Leaver series with the ingoing exponent in the ansatz, pivot-product condition
K = 200 / 400 (TL3B trap: never the single-row condition), ptrim'd coefficients (inside proca_cf), angular nu re-solved
at every omega (equatorial CF). Seeds: two REAL omegas (omega0, omega0 (1 + 1e-10)), so Im omega comes only from the CF
condition. Node count: series-based (TL3B nodes3.py logic, a and omega general), with an ODE-residual validity window.
Settings per point (tl4/run_tl4.py):
- S1: dps1 = ceil(m A_-/ln 10) + 50, NR = 1000 + 50 m, NA = 100 + 5 m, K = 200
- S2: dps1 + 20, 2 NR, NA + 150, K = 400 (both precision and truncation change)
The run prints only convergence, nodes and seconds; it never reads the predicted Im omega fields.
Runner bookkeeping as TL3: PENDING line per m before any solve, completed or ERROR record after; last line per m wins.

## Guards (per point; any failure -> the arm is VOID; checked first)
0. Last line for m is a completed record (PENDING = timeout/kill, ERROR = solver raised) -> else VOID.
1. a = 9/10, delta = arm value; mu_r = the PREDICTION_TL4 string.
2. Both settings converged (secant step < 10^-(dps-12) relative).
3. nodes = 0 and the series node scan complete (|R| decayed below 1e-6 of the lobe inside the validity window).
4. Two settings agree: Im omega to 1e-25 relative, Re omega to 1e-40 relative.
5. Horizon exponent used = -i K_r(r+)/(r+ - r-) at the complex omega, to 1e-30.
6. Same mode: |Re omega - omega0|/omega0 <= 1e-20 and |Re nu - Re nu_TL3|/|nu| <= 1e-20 (an overtone is 1e-3 away).
Missing m (no line) -> FAILED (no supported answer, coverage).

## Readings (tl4/verdict_tl4.py), fixed now
Per arm, with R_meas(m) = Im omega_meas(S2)/Im omega_lead(m):
- G1 sign: sgn Im omega = -sgn(delta) at every m, else FAILED (conversion wrong: sign).
- Trend fits (P1 input): R_meas = r0 + c1/m + c2/m^2 (V1, all 5 m), + c3/m^3 (V2, all 5), V1 form on m >= 12 (V3).
  Spread over V1-V3: r0 spread > 0.005 or c1 spread > 0.25 -> FAILED (no supported answer).
- P1 (RESULT2:117 leading form and its 1/m term): median r0 in [0.995, 1.005] AND median c1 within d1 +- 0.25.
  r0 outside: FAILED (conversion wrong) with sub-reading "O(1) factor" if |r0 - 1| > 0.1 (factor-two class, wrong
  sign of the derivative, d/ddelta instead of d/dw), else "leading conversion off (wrong-derivative class)".
  c1 outside: FAILED (conversion wrong: 1/m coefficient).
- P2 (finite-m identity): |R_meas/R_pred - 1| <= 10 x truncation(m) + 1e-20 at every m, else FAILED (conversion wrong:
  finite-m identity).
- Overall: PASS (ledger HOLD) iff both arms PASS. Any VOID arm -> VOID. Else FAILED (conversion wrong) if any arm reads
  conversion wrong, else FAILED (no supported answer).
- Information only (never gating): Im omega_meas / Im omega_theory, Im omega_theory = -(m/c0') sgn(delta) C' m^-1/2
  (e^{-m A_-} - e^{-m A_+}) from PREDICTION2 (the fully theoretical rate; TL3 showed its Im-g analogue has 1/m
  corrections of 20-56% on the m = 8-32 grid (Q/(1 - e^{-m dA}) = 0.44 at m = 8, referee table), so this ratio is not expected near 1 at small m).
Reading branches: PASS = the physical rate is RESULT2's form with the LOCAL slope c0'(delta) (not RESULT2.md:117's printed
1.2818766, which is the secant between delta = +-1/50 and is 1.5-1.7% off the local slope here; RESULT2 needs an erratum
line whatever the outcome), with the predicted 1/m term, same mode, both sides. A PASS does not show other spins or
deltas, a closed form for Im g, or nonlinear effects; "conversion wrong" = a hidden factor, wrong derivative or wrong 1/m term; "no supported answer" = the trend
is not readable (instrument-level, nothing for or against); VOID = branch, convergence, precision or crash.

Ceiling of the readings (exact R_pred curve through the same fits; tl4/dev/fit_ceiling.out): r0 - 1 = 1.0e-3 (V1),
3e-5 (V2), 5e-4 (V3), median 5e-4 (band 0.005: 10x); c1 - d1 = -0.05 / -0.002 / -0.03, median 0.03 (band 0.25: 8x);
spreads 1.0e-3 (limit 0.005: 5x) and 0.05 (limit 0.25: 5x). P2 ceiling: measurement precision (>= 25 digits) and
TL3 Im g precision (~1e-42) far below the truncation tolerance (1e-4 .. 1e-10). Mutant separation: the threshold-slope
mutant reads r0 - 1 = -0.015 (Xm) / +0.017 (Xp), 3x outside the band.

## Controls (all run before sealing; no a = 9/10 complex-omega solve was run)
1. Positive control, Dolan 1806.01604 Table I (S = +1, n = 0, m = 1, a = 0.99, M mu = 0.4; real mu, complex omega)
   through the TL4 wrapper (tl4/control_dolan.py -> .out): CONTROL_DOLAN PASS 2/2. omega = 0.39606599000359780639 +
   2.56520155344e-10 i; Im omega matches all 7 printed Dolan digits, Re omega 1.0e-8 off Dolan's 8th decimal (same as
   TL3B, which attributes it to Dolan's r+ + 1e-4 start); vs TL3B: Re to 1.5e-19 / 3.6e-21, Im to 2.2e-12 / 5e-15.
   Development record: v1 required Im to 1e-12 vs TL3B and setting 1 read 2.2e-12 (tl4/dev/control_dolan_v1_tol1e-12.out);
   relaxed to 1e-11 (TL3B prints 14 digits of Im). Rerun after the spin fix (below): PASS 2/2.
2. Exact-conversion toy T-CONV (tl4/toy_tl4.py -> tl4/toy_tl4.out, records tl4/toy/TOY_{Xm,Xp}.jsonl): analytic
   dispersion with the Kerr series structure (c_k, c_k' from PREDICTION_TL4, quadratic w-terms, a w-dependent
   two-exponential width with PREDICTION2's C', A_-, dA, A1 = -3), solved in the TL4 direction with the SAME secant from
   real seeds and scored by the sealed decide_arm. TOY_TCONV 12/12: truth PASS both arms with max |R_meas/R_pred - 1| =
   3.5e-30 (the conversion is exact to first order), r0 = 1.00053, c1 = 1.045 / 1.210 (d1 1.077 / 1.242); mutants all
   FAIL: sign flipped (O(1) factor, r0 = -1), threshold dg0/dw (off by 0.017), d/ddelta instead of d/dw (r0 = 3.19),
   factor 2 (r0 = 0.50), leading-only prediction (c1 = 1.04 vs d1 = 0).
3. Two-setting convergence: guard 4 (>= 25 digits Im omega); off-bar probe shows 37-43 digits (below).

## Nulls (null_not_symmetry)
- Xm is not the image of Xp: c0' (1.2616 vs 1.3034), d1 (1.077 vs 1.242), TL3 Im g magnitudes and the sign all differ;
  a pipeline that got one side right by symmetry would still have to reproduce the other's c0' and d1.
- Prediction mutants on real (toy) solver output must FAIL (control 2): wrong sign, wrong derivative (threshold slope,
  d/ddelta), factor 2, no 1/m term.
- Measured-side plants (selftest C): sign flipped, threshold slope, factor 2, d/ddelta, R = 1 (no 1/m), 1e-6 off, 1%
  jagged noise (-> no supported answer).

## Selftest (tl4/selftest_tl4.py -> tl4/selftest_tl4.out): SELFTEST 36/36
Synthetic records from PREDICTION_TL4 (Im omega = the finite-m prediction with 1e-30 jitter, two settings agreeing to
1e-35, Re omega = omega0 + 1e-45). A: truth both arms PASS, main() PASS, verdict JSON serialises without default=str
(3). C: 7 alternatives x 2 arms, each with the right reading (14). B: nodes 1, scan incomplete, not converged, Im disagree
1e-20, Re disagree 1e-35, Re omega shifted 1e-3, Re nu shifted, outgoing exponent, mu_r changed, delta mismatch, ERROR
record (crash), PENDING (timeout) -> VOID; missing m -> FAILED no supported answer; combine (VOID wins; conversion wrong;
no supported answer); scorer crash on malformed data -> VOID; bogus seal id and absent seal line -> VOID with
run_files_read = 0 (19).

## Pipeline dry run and runtime probe (OFF-bar spin a = 17/20 only)
- tl4/dev/probe_a085.py (delta = -1/50, real mu = series sum): m = 8 / 12 / 32: S1 1.3 / 1.4 / 2.3 s, S2 2.8 / 2.9 / 4.7 s,
  node count 2-3 s; total 16-20 s per m incl. a 10 s series; settings agree 42 / 42 / 38 digits in Im omega, 64-105 in
  Re; nodes 0 complete; sgn Im omega = +1 (growth) at delta < 0. Full bar estimate: 10 points x ~6-10 s = 1-2 min per
  arm, two chunks under a 1200 s timeout each, memcap 3 GB, peak 0.03 GB.
- run_tl4.py dry run (TL4_DRY_A=17/20, inputs from TL3's own off-bar F4a roots tl3/dev/f4a/DRY_F4A_Xm.jsonl, m = 8, 12;
  tl4/dev/dry_run.out, dry_guards.out): all sealed guards OK, Im agreement 43 digits, same-mode |Re omega - omega0|/omega0
  = 2e-45 (m = 8; the predicted O(m (Im g)^2) size) and 3e-60 (m = 12).
  Development record (bug found by this dry run): v1 built the spin as mp.mpf(17)/20 at the default 15 digits, which
  perturbed a by ~1e-17 and moved Re omega by 5e-20, tripping the same-mode guard (tl4/dev/dry_v1_spinbug/). Fix:
  cf_omega.spin() rebuilds a from the exact string at the working precision. Same bug would have hit a = 9/10 (VOID).
  Exposure: tl4/dev/dry_diag.py printed, at the off-bar spin, |Im g/Re g| and |Im omega/omega0| (17/20, m = 8, 12). No
  a = 9/10 complex-omega quantity was computed.

## Blind rule and honesty record
- No complex-omega solve at a = 9/10 was run before sealing. The TL3 values (Im g, Re g, Re nu) at the bar points were
  read by this build seat: they are the INPUTS of the prediction, from the sealed TL3 run.
- The 9/10 series (real omega) was computed for dg/dw (as TL3's F4b did); no width was involved.
- Tolerances: P1 bands set from the fit ceiling on the exact predicted curve and from the threshold-slope mutant; P2 from
  the series truncation; the Dolan Im tolerance moved once (recorded above).

## Run (after seal)
    bash tl4/make_pins_tl4.sh            # lead, before sealing (writes tl4/tl4_sha256.txt; pins TL3B files by absolute path)
    bash tl4/run_tl4.sh <seal id>        # refuses unless seal line, pins, empty tl4/runs/, no verdict.json
    bash tl4/run_tl4.sh <seal id> resume # only after a chunk failed (at most 2; completed m never rerun)
    Before any resume the lead confirms by PID that no solver from a timed-out chunk is still running (own PIDs only).
    Note: pred_tl4.py builds Omega_H at dps 60, so omega0 digits past ~60 are not meaningful; harmless (omega0 is only a seed;
    the same-mode guard is 1e-20).
    bash tl4/run_tl4.sh <seal id> score

## Risks
- The finite-m identity is close to forced by first-order perturbation theory once both roots are the same mode; its
  real content is the same-mode identity across two instruments and the absence of an O(1) factor. Stated above.
- P2 depends on the K = 10 series derivative; if the real derivative carries a non-series piece larger than 10x the last
  term (not expected: corrections are e^{-m A}), P2 fails while P1 passes: that would read "conversion wrong (finite-m)"
  and needs a referee look before being called physics.
- TL3 Im g is used as truth (TL3B agrees to 1e-43 at Xm 12, 20, 32 and Xp 16; m = 8 and 24 rest on TL3 alone, two
  settings agreeing to 1e-42).

## Seal fields
formula_ref: theory2/RESULT2.md:113-119; theory2/PREDICTION2.json:13; theory2/PREDICTION2.json:65; theory2/PREDICTION2.json:172-206; theory2/PREDICTION2.json:243-277; tl4/PREDICTION_TL4.json:1-244; referee/REFEREE_TL3_POST.md:60
depends_on: 0461469ddc c4455c8370
calibrated_on: Dolan 1806.01604 Table I (a = 0.99, m = 1, real mu, complex omega; tl4/control_dolan.out); toy T-CONV (tl4/toy_tl4.py); off-bar a = 17/20 probe and dry run (tl4/dev/probe_a085_*.out, tl4/dev/dry_*.out); synthetic plants (tl4/selftest_tl4.py)
null_not_symmetry: Xm vs Xp differ in c0', d1, |Im g| and sign; prediction mutants (sign, threshold slope 1.2818766, d/ddelta, factor 2, leading-only) must FAIL on toy output; measured plants must FAIL
target_form: interval - per arm: sgn Im omega = -sgn(delta) at all 5 m; fitted r0 in [0.995, 1.005] (spread <= 0.005), c1 within d1 +- 0.25 (spread <= 0.25); |R_meas/R_pred - 1| <= 10 x truncation(m) + 1e-20 at every m
parameters: a = 9/10 fixed - one spin per bar, the only spin with a sealed TL3 width (17/20 used only off-bar); delta in {-1/50, +1/50}; m in {8, 12, 16, 24, 32} per side
toy_model: T-CONV analytic two-exponential dispersion with the Kerr series derivative structure (tl4/toy_tl4.py), both arms
ceiling: fit ceiling on the exact curve r0 5e-4 (band 10x), c1 0.03 (band 8x), spreads 1e-3 / 0.05 (limits 5x); toy T-CONV finite-m identity to 3.5e-30; off-bar settings agree 37-43 digits in Im omega (guard 25); Dolan Im to all printed digits
instruments: tl4/cf_omega.py; <BLIND>/work/proca_cf.py; tl4/pred_tl4.py; tl3/fm_complex.py; <ENGINE-LANE>/splus/blind_c5/rs_engine.py; tl4/run_tl4.py; tl4/run_tl4.sh; tl4/verdict_tl4.py; tl4/selftest_tl4.py; tl4/toy_tl4.py; tl4/control_dolan.py; tl4/make_pins_tl4.sh; tl4/tl4_sha256.txt
