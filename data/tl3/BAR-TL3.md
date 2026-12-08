# BAR-TL3: is the finite-m width of the off-threshold Proca cloud on Kerr exactly C' m^(-1/2) [e^(-m A_-) - e^(-m A_+)], with the two exponentials spaced by the Hawking temperature? (DRAFT until sealed)

Lane: TUNNEL-LADDER. Follows BAR-TL2 (SEAL 781866276d, HOLD; amendment TL2a c82aeac362). This is the referee's
"single next strike" (referee/REFEREE_TL2_POST.md) and RESULT2 section 8's "cheap independent check", redesigned so that
it can actually see A_+ (see "Why not delta = 1/4, 1/5 alone"). Lane guards LESSONS.md 1-3 are built in, plus the
LADDER-3E lesson (wrong branch captured): the branch-identity guard is the first check on every point.

## In plain words
A dark-photon cloud around a spinning black hole slowly leaks, through a barrier, into the hole (or, on the other side of
the threshold, slowly grows by robbing the hole's spin). TL2 showed that a 40-term series for the cloud "knows" the
size of the barrier: it breaks down exactly where and as strongly as the barrier predicts. TL3 asks the physical question
directly. Solve the cloud exactly at a finite size m (no series) and measure the leak rate, Im g.

The theory seat (theory2/RESULT2.md section 3.4) predicted the leak as the DIFFERENCE of two tunnelling exponentials:
one through the barrier to the new turning point (A_-), one that also winds once around the horizon (A_+). The second
is weaker by exactly a Boltzmann factor, e^(-|omega - m Omega_H|/T_H), with T_H the black hole's Hawking temperature.
In the Borel plane the same two exponentials ADD. TL2 could only see the first; TL3 sees both.

Magic-trick line: from the spin, the frequency offset and two quadratures, predict a black hole's leak rate at every
m, including a correction whose size is set by the Hawking temperature of the hole, in a purely classical wave problem.

## Claim (sealed; every predicted number is read from theory2/PREDICTION2.json, sealed with TL2; nothing new is predicted)
Object: S = +1 fundamental FKKS Proca mode on Kerr (M = 1), a = 9/10, FIXED REAL omega = m Omega_H (1 + delta); the
ingoing mode needs a complex mass, g = mu/m. Formula (RESULT2.md section 3.4; PREDICTION2.json "rule"."width"):

    Im g = sgn(delta) C'(delta) m^(-1/2) [ e^(-m A_-(delta)) - e^(-m A_+(delta)) ] (1 + O(1/m)),
    A_+ - A_- = 4 pi |varpi| = 2 pi Omega_H |delta| / kappa_H,  i.e.  m (A_+ - A_-) = |omega - m Omega_H| / T_H.

Normalised data: Q(m) = sgn(delta) Im g m^(1/2) e^(m A_-) / C'. Prediction: Q(m) = (1 - e^(-m dA)) (1 + O(1/m)), dA = A_+ - A_-.

| arm | delta | role | A_- (PREDICTION2) | dA = 4 pi abs(varpi) | C' | m grid | e^(-m dA) over the grid |
|---|---|---|---|---|---|---|---|
| Xp | +1/50 | gating: A_+ term, sign, constant, spacing | 3.70440052990069132189502329542 | 0.259463082 | 3.28431823289016e-7 | 8,9,10,12,...,20,24,...,48 (15) | 0.125 .. 3.9e-6 |
| Xm | -1/50 | gating: same on the superradiant side (Im g < 0) | 4.06212297056873802707724157251 | 0.259463082 | 2.41207582459625e-7 | same 15 | same |
| W5 | +1/5 | gating: thin-barrier width = Borel constant (A_+ term < 1e-22) | 1.04749672703607618850537727312 | 2.59463082 | 1.79282353602336e-6 | 20,22,24,26,28,32,...,48 (10) | < 3e-23 |
| Y | +1/20 | non-gating: spacing dose (dA x 2.5) | 3.24702251415636094766543954895 | 0.648657705 | 4.16171072144285e-7 | 6,7,8,9,10,12,14,16,20,24,28,32 (12) | 0.020 .. 9.6e-10 |
| W4 | +1/4 | non-gating: very thin barrier (A_- = 0.37) | 0.372127981775294842478491578365 | 3.24328853 | 4.64947596027661e-6 | 56,64,...,128 (10) | negligible |

(dA is computed by the scorer as 4 pi |varpi| from PREDICTION2's varpi; the column is rounded.)

Grid rule (fixed before any Kerr solve): the effective large-order index is k ~ m A_-, so each grid covers m A_- of about
20-180, the range where TL2 (k <= 40) and the toy below resolve 1/m corrections. On Xp/Xm the second exponential runs
from 12.5% down to 4e-6, so the A_+ term is >= 1% of the A_- term on m <= 17 (6 of 15 points: m = 8, 9, 10, 12, 14, 16).

## Why not delta = 1/4, 1/5 alone (the brief's first design)
At delta = 1/4, 1/5 (a = 9/10) A_+ - A_- = 3.24 and 2.59: the A_+ term is >= 1% of the A_- term only for m <= 1.4 and
1.8. Not feasible. The A_+ term needs m (A_+ - A_-) ~ 1-4, i.e. small detuning: delta = +-1/50 (tabled in PREDICTION2,
so no theory extension is needed). delta = 1/5 is kept as W5 (gating; tests the width-Borel constant link at a thin
barrier) and delta = 1/4 as W4 (non-gating; its m grid has to go to 128 and the toy ceiling only reaches A_- = 1.34).

Validity at small delta (coordinator's question). RESULT2 states the formula for all delta (sinh form, and its small-detuning
limit "Im g -> C'(0) m^(-1/2) e^(-m A_H) 2 pi (omega - m Omega_H)/kappa_H"); the factor (1 - e^(-2 pi tau)) comes from an
exact Bessel identity at any order tau = 2 m varpi (RESULT2 3.2), so the crossover regime m varpi = O(1) is inside the
derivation. At delta = 1/50 the grid has 2 pi tau = m dA = 2.1-12.5 and m A_- = 30-178.
NAMED ASSUMPTION (referee item 3): the O(1/m) correction is uniform in tau = 2 m varpi, i.e. no extra tau-dependent
factor F(tau) (for example a Stirling-type 1/(12 tau) = 2/m at delta = 1/50, where tau = 0.33 at m = 8) multiplies
either exponential. RESULT2 does not prove this. If it fails, the readings absorb F(tau) and a0 or s fail their bands
(FAILED, not a false HOLD). The toy, on Kerr's own double-pole radial curve, shows no such factor (a0 = 1.00006). delta = +-1/50 and 1/20, 1/5, 1/4
are TABLED rows of PREDICTION2 (sealed with TL2): no number in this bar was produced by anyone who saw TL2 data, except
the grid and tolerances. A double-scaling design (delta proportional to 1/m, m varpi fixed) was considered and DROPPED: it
needs C'(delta) at untabled delta (a new evaluation), and theory2/kerr_off.py's two quadratures diverge to 1e-39 at
delta = 1/260 (tl3/toy/pred_toy_a085.out).

## Data (after seal)
tl3/run_tl3.py (via tl3/run_tl3.sh), one JSON line per (arm, m) in tl3/runs/<arm>.jsonl:
1. RS series g_0..g_10 at this delta (DARKPHOTON/splus/blind_c5/rs_engine.py, unmodified, horizon patched to
   Omega_H (1 + delta) exactly as TL2), continuation from threshold. Used ONLY as seed and branch guard.
2. Complex ingoing solve (tl3/fm_complex.py -> DARKPHOTON/splus/blind_c5/fm_solve.py, unmodified; its ingoing branch
   reproduces Dolan 1806.01604 Table I, S = +1, a = 0.99, m = 1, complex QBS, blind_c5/RESULT.md): complex secant on
   the radial Wronskian, the angular equation solved for complex nu at every step. Two settings per point: dps1 =
   ceil(m A_-/ln 10) + 45 with matching at r0; dps1 + 15 with matching at r0 + r0/(2 sqrt m).
3. The run prints only convergence, node counts and seconds. The solver seat never sees Im g or Q.
4. Bookkeeping: before any solve the chunk appends a PENDING line for each of its m; each m then appends its completed
   record or, if the solve raises, an ERROR record (converged = false, error string). The scorer reads the last line
   per m. Each chunk runs under a 1200 s timeout (expected 2-5 min).

Cost (timing probe at a = 17/20, off-bar): 5-14 s per setting for m = 10-100; the full plan is about 70 solves x 2,
8 chunks under 10 min each at memcap 3 GB.

## Branch-identity and provenance guards (per point; ANY failure on a gating arm -> VOID; checked first)
0. The last line for this m is a completed record. A PENDING line (chunk killed or timed out) or an ERROR line (the
   solve raised; converged = false with the error string) is an instrument fault -> VOID, never FAILED (coverage).
1. a = 9/10 and delta fields equal the arm's.
2. Series c_0 equals PREDICTION2 g0 to 1e-25 (the right well); series residual <= 1e-15.
3. Both settings converged; nodesR = nodesS = 0 in both (fundamental, LADDER-3E lesson).
4. Re g within 1e-6 (m > 10; 1e-5 for 8 <= m <= 10; 1e-4 for m < 8) of the series sum c_0..c_10 at this m. The overtone gap is about
   0.2/m >= 4e-3, so an overtone or another well fails by a factor >= 4000 (selftest: a 0.01 shift -> VOID).
5. Two settings agree: Im g to 1e-12 relative, Re g to 1e-20 relative.
6. Horizon branch: the exponent rho that fm_solve picked (recorded per setting) equals the ingoing exponent
   -i K(r+)/(r+ - r-), K(r+) = a m delta, to 1e-20 absolute (for a Teukolsky-type horizon the outgoing root is
   +i K(r+)/(r+ - r-), 2|rho_in| >= 0.33 away on every grid; smallest at Xp/Xm m = 8), so an
   outgoing-branch pick is VOID, not "sign wrong". (Off-bar probe at a = 17/20, m = 8: |rho - rho_in| = 4e-41.)
Missing m on a gating arm (no line at all) -> FAILED (coverage). Non-gating arm missing -> NOT RUN.

## Instrument (tl3/width_fit.py; uses no predicted width; given Q(m) and dA)
Log-space fits, linear least squares in the b_j at fixed nonlinear parameters:
    log Q(m) = log(1 + e^(-m dA) (s + t/m)) + sum_{j=0..J} b_j m^(-j),     a0 = e^(b_0).
Developed on the toy (below): the 1/m corrections are large (Q(48) = 0.76 in the toy, a_1 about -14) but log Q is a
fast-converging series in 1/m, while Q itself is not. t lets the A_+ sector carry its own 1/m correction (RESULT2 says
only "(1 + O(1/m))" for each exponential); without it the synthetic plants with a 3/m mismatch in the A_+ sector did
not read cleanly (development record under Selftest; the first-pass output was not kept).
Readings on every (window, J), windows = {full grid, lower two-thirds, grid without its two smallest m} (each >= 8
points; a window with fewer is dropped), J in {4, 5, 6}. On Xp, Xm (15 points) and Y (12) all 3 windows are used (9
fits). On W5 and W4 (10 points) the lower two-thirds window has 7 points and is dropped, so the W arms use 2 windows
(6 fits).
- s, t (logfit2: t by golden section on [-10, 10], s by golden section on [-1.6, 1.6] at each t; rms residual): s is
  the m -> infinity amplitude of the second exponential relative to the first. Predicted -1. Alternatives: 0 (no A_+
  term: width = leading Borel discontinuity), +1 (opposite-sign A_+).
- a0 = e^(b_0) of the same fit (W arms: fit with s = 0, i.e. one exponential): the absolute C' (with A_-). Predicted 1.
- dA_fit (s = -1, the A_+ sector correction set to the measured median t, J = 4, full grid; golden section on
  [dA/3, 3 dA]): the spacing. Predicted 4 pi |varpi|.
Median and spread over the (window, J) set are reported; also t and rms(s = 0)/rms(s = -1) (information).
Sensitivity (selftest): a spacing 10% off already moves s to -0.60 (FAILED "second exponential wrong, other"), so s and
dA are not independent readings; a 1% error in A_- reads as "no supported answer".

## Pass/fail (tl3/verdict_tl3.py)
- Order: anchored seal line "SEAL BAR-TL3 <id>" in LOG.md and tl3/tl3_sha256.txt checks, else VOID with no run file
  read (run_files_read = 0). Then guards, then readings.
- G1 sign (every arm): sgn(Im g) = sgn(delta) at every m. Else FAILED "sign wrong".
- X arms (Xp, Xm gating; Y non-gating):
  - G2: s spread <= 0.5, else FAILED "no supported answer" (instrument-level); s median in [-1.3, -0.7], else FAILED
    "second exponential wrong" with sub-reading "absent (s ~ 0)", "opposite sign (s ~ +1)" or "other".
  - G3: a0 spread <= 0.02 (else "no supported answer"); a0 median in [0.97, 1.03], else "constant wrong".
  - G4: |dA_fit/dA - 1| <= 0.05, else "spacing wrong".
- W arms (W5 gating; W4 non-gating): a0 (s = 0) spread <= 0.02, median in [0.97, 1.03]. Else "no supported answer" /
  "constant wrong".
- HOLD = no VOID, and Xp, Xm, W5 all PASS. Otherwise FAILED (or VOID). Y and W4 are reported (PASS / FAILED / VOID /
  NOT RUN) and never change the overall verdict.

Reading branches, fixed now:
- HOLD (interval statements only): on Xp and Xm the amplitude of the second exponential relative to the first is
  s = -1 within +-0.3 (spread <= 0.5); the absolute constant is a0 = 1 within +-0.03 (C' of TL2 sets the width to 3%)
  on both sides of threshold and, on W5, at a thin barrier; the spacing is |omega - m Omega_H|/T_H per unit m within 5%.
  The s interval excludes s = 0 and s = +1 by >= 0.7, but it does NOT resolve s = -1 from nearby values such as
  -sqrt(A_+/A_-) = -1.034; a HOLD does not claim the two constants are equal beyond +-0.3.
- "second exponential wrong, absent": the width equals the Borel discontinuity's leading term; RESULT2's coth relation
  (disc/width) fails. "opposite sign": the two constants differ in sign (the lead's original flux picture at width level).
- "constant wrong": C' (with A_-) does not set the width. TL2 confirmed S_- = C' sqrt(A_-)/pi in the series only at
  delta = 1/4 and 1/5, on the decaying side (LOG.md:9, "Scope: two points, one mode, decaying side"). On W5 (delta = 1/5)
  "constant wrong" would break the dispersion link TL2 confirmed. On Xp and Xm (delta = +-1/50) TL2 did not test C';
  Xm is the first test on the superradiant side. There "constant wrong" means C' does not set the width at small
  detuning, not that a link TL2 confirmed is broken.
- "spacing wrong": the second exponential exists but its spacing is not the Hawking one.
- "sign wrong": the decaying/superradiant assignment (sgn delta) fails at finite m.
- "no supported answer": instrument-level; nothing for or against.
- VOID: guards (branch, convergence, precision) or provenance.

## Controls and ceiling (all run before sealing; no Kerr finite-m solve at a = 9/10 was run)
1. Exact positive control (tl3/control_exact.py -> tl3/control_exact.out), same shooting routines (frob with the
   ingoing-type branch, integrate, Wronskian, complex secant): z^2 y'' + z y' + (tau^2 + beta z - E z^2) y = 0,
   E_n = beta^2/(2n + 1 - 2 i tau)^2 exact. tau = 3/10 (O(1) imaginary part) and tau = 1e-25 (imaginary part 1e-25
   relative: the TL3 regime); branch identity: seeded near n = 0 returns E_0 with 0 nodes, near n = 1 returns E_1 with
   1 node. RESULT: CONTROL_EXACT PASS 4/4 at dps 60. tau = 3/10: E_0, E_1 to 2e-60 (Re) and 5e-60 (Im). tau = 1e-25
   (Im E/Re E = 4e-25 and 1.3e-25): Re to 1e-61, Im to 5e-38 relative; nodes 0 and 1 as seeded.
   Development record: v1 seeded at Re E_n only and missed both tau = 3/10 roots (Im E/Re E = 1.9 and 0.42; kept as
   tl3/dev/control_exact_v1_realseed.out); v2 seeds at E_n x 1.03 / 0.97. The Re-y node count is applied only to the
   near-real case (tau = 1e-25); for tau = 3/10 the solution is strongly complex and Re y has many sign changes, so it
   is not a node count. The Kerr runs are all in the near-real regime (Im g/Re g < 1e-12).
2. Toy T-FKR (tl3/toy_frozen_fm.py): the frozen-Kerr radial toy of RESULT2 control C7, at FINITE m, with the same
   shooting routines; Kerr's own radial curve, A_-, A_+, J and D at the OFF-BAR spin a = 17/20; one complex eigenvalue
   E; toy formula Im E = -sgn(delta) D m^(1/2) (e^(-m A_-) - e^(-m A_+)). m by continuation downward from m = 48 (seed E
   = 0 at the top, each next seeded by E_prev m_prev/m); nodes 0 at every point; settings agree to 36-39 digits.
   Development record: the first toy pass seeded every m at E = 0 and captured overtones at 8 of 15 m (kept as
   tl3/toy/dev_toy_d1o50_seed0_wrongbranch.jsonl). That is why the Kerr runs seed from the RS series and guard Re g
   against it.
   RESULT (the sealed scorer's decide_arm on the toy, tl3/selftest_tl3_D.out; toy predicted values from
   tl3/toy/pred_toy_a085_fixed.json, i.e. theory2/kerr_off.py at a = 17/20):
   | toy arm (a = 17/20) | points | s (spread) | a0 (spread) | dA_fit/dA - 1 | rms(s=0)/rms(s=-1) | reading |
   |---|---|---|---|---|---|---|
   | delta = +1/50, m 8..48 | 15 | -0.9986 (0.006) | 1.00006 (3e-4) | +0.23% | 75 | PASS |
   | delta = -1/50, m 8..48 | 15 | -0.9988 (0.004) | 1.00005 (2e-4) | +0.17% | 112 | PASS |
   | delta = +1/20, m 6..32 | 12 | -1.012 (0.10) | 1.0002 (8e-4) | +2.2% | 4.1 | PASS (Y analogue, information) |
   | delta = +1/5, m 10..28 | 8 (m = 32 dropped: wrong branch at the top of the continuation) | - | 1.00008 (9e-4) | - | - | PASS |
   | delta = +1/4, m 12..48 | 10 | - | 0.999999 (2e-4) | - | - | PASS |
   The same toy sequences with e^(-m A_+) divided out read "second exponential wrong, absent" (s = 0.001, 0.001, -0.012).
   Raw size of the corrections: the toy's Q(m)/(1 - e^(-m dA)) runs from 0.29 (m = 8) to 0.76 (m = 48) at delta = 1/50;
   the instrument still returns a0 = 1 to 6e-5.
3. Ceiling: on the toy (same shooting code, Kerr's own radial curve/J/D at a = 17/20) s to 0.2% (spread <= 0.6%), a0 to
   1e-4 (spread <= 1e-3), dA to 0.2-0.3% on the +-1/50 grids (2% on the weaker 1/20 grid). Sealed band over toy
   ceiling (+-1/50 toy arms, referee recomputation): s band 0.3/0.0014 = about 200x; s spread 0.5/0.006 = about 80x;
   a0 band 0.03/6e-5 = about 500x; a0 spread 0.02/3e-4 = about 60x (0.02/9e-4 = about 22x against the W5 toy);
   dA 5%/0.23% = about 22x. The bands are set for the Kerr problem's extra ingredients the toy lacks (2x2 angular
   coupling, full m-dependence of nu and g); the real-Kerr spreads at the off-bar spin are measured in F4a below. They
   still exclude the alternatives s = 0 and s = +1 by >= 0.7 and the selftest shows a 10% spacing error or a 10% constant
   error FAILS. The wide s band cannot distinguish s = -1 from nearby values such as -1.034 (see HOLD wording). Precision ceiling: settings agree to 36-39 digits on the toy (Kerr guard requires 12).

## Nulls (null_not_symmetry)
- Xm is not a symmetry image of Xp: delta -> -delta changes A_- (3.704 -> 4.062), C' (3.28e-7 -> 2.41e-7) and the sign
  of Im g (decaying -> superradiant); the predicted Q-curve is the same function of m dA only if the theory is right.
- W5 is the internal null for the A_+ reading: same scorer and normalisation, but the second exponential is < 1e-22, so
  its a0 must come out 1 with s = 0; a pipeline that manufactured a (1 - e^(-m dA))-shaped factor would fail it.
- Scorer nulls: plants with s = 0 and s = +1 must return "second exponential wrong"; the toy sequence with its e^(-m A_+)
  divided out must return "second exponential wrong" (absent); the toy sequence multiplied by (1 + e)/(1 - e),
  e = e^(-m dA) (the twin with the opposite sign, on real solver output) must return "opposite sign".
- Plant caveat (referee item 1): the synthetic plants use corr(m) = exp(cubic in 1/m), which the J >= 4 log-polynomial
  fits exactly, so only the toy nulls are realistic nulls.

## Selftest (tl3/selftest_tl3.py, four parts -> tl3/selftest_tl3_{A,C,B,D}.out; final code)
Synthetic plants: Q(m) = a0 exp(-13.6/m + 29/m^2 - 40/m^3) (1 + s e^(-m dA') (1 + c/m)) (the toy's size of 1/m
correction), turned into Im g with the arm's PREDICTION2 sign, C' and A_-; Re g on the series branch; two settings.

| part | checks | result |
|---|---|---|
| A truth plants, all five arms, c = 0, +3, -3 (A_+ sector with its own 1/m correction); plants carry the ingoing rho | 15 | 15/15 PASS (s = -1.0, spread <= 4e-7; dA_rel <= 3e-8) |
| C alternatives on Xp and Xm: s = 0 -> "absent"; s = +1 -> "opposite sign"; spacing x2 -> "absent" (s = 0.13); x0.5 -> "no supported answer"; x1.10 -> "other" (s = -0.60); constant x1.1 -> "constant wrong"; Im g sign flipped -> "sign wrong"; 2% noise -> not PASS. W5: constant x0.9, x1.05 -> "constant wrong"; 5% noise -> not PASS. Xp with A_- off by 1% -> not PASS ("no supported answer") | 20 | 20/20 |
| B guards and combine: node count 1 -> VOID; not converged -> VOID; Re g shifted 0.01 off the series branch -> VOID; settings disagree 1e-8 -> VOID; series c_0 off g0 by 1e-10 (wrong well) -> VOID; delta field mismatch -> VOID; one m missing -> FAILED coverage; solver crash (ERROR record, converged = false) -> VOID; chunk timeout (PENDING records) -> VOID; rho = outgoing exponent -> VOID; rho not recorded -> VOID; main(): all truth -> HOLD; non-gating Y failing + W4 not run -> HOLD; gating Xm missing -> FAILED; gating guard failure -> VOID; gating Xm crash/timeout at one m -> VOID (not FAILED); bogus seal id -> VOID with run_files_read = 0 | 17 | 17/17 |
| D toy T-FKR (real solver output, a = 17/20) through decide_arm: Xp/Xm analogues PASS, their A_+-removed versions "absent", their twin-sign-flipped versions x(1+e)/(1-e) "opposite sign" (s = 1.001); W5/W4 analogues PASS; Y analogue (information, not counted) PASS, removed "absent", flipped "opposite sign" | 8 (+3 info) | 8/8 |

SELFTEST: 60/60 (A 15, C 20, B 17, D 8; rerun after the pre-seal referee fixes). Exact control: 4/4 (tl3/control_exact.out; not touched).
Development record (corrected after the pre-seal referee, item 5). There were three selftest passes; all on synthetic
plants and the a = 17/20 toy, none on a = 9/10 data.
- Pass 1 (one-parameter s fit, no t term): the c = +-3 truth plants did not read cleanly. Its output was NOT kept; the
  failure description ("no supported answer") is from the build seat's notes only. The s band/spread was widened from
  [-1.25, -0.75]/0.25 to [-1.3, -0.7]/0.5 during this pass, on plants.
- Change 1: the t term (A_+ sector with its own 1/m correction) was added to the s reading.
- Pass 2 (kept: tl3/dev/selftest_prev/selftest_tl3_{A,B,C,D}.out): 14/15 in part A; the only failure was the truth plant
  Y c = -3 (dA_rel = 0.15, "spacing wrong"); B 12/12, C 20/20, D 6/6 (toy readings identical to the final ones).
- Change 2: the spacing reading was given the measured t (c = -t_median), which fixed Y c = -3.
- Pass 3: the final code (53/53 before the referee fixes; the current count is in the line above).
Only change 2 is evidenced by kept output. Tolerances other than the s band/spread were not moved.

## Pipeline dry run (pre-seal, OFF-bar spin a = 17/20; tl3/dev/dry_run.out)
run_tl3.py with TL3_DRY_A=17/20 (output to tl3/dev/DRY_*.jsonl, never to tl3/runs/): delta = 1/50 at m = 8, 16, 32, 48
and delta = 1/4 at m = 20, 40. Series K = 10 residual 1e-53 / 2e-51; every point converged in both settings, nodes 0/0,
the sealed guards (tl3/dev/dry_guards.py -> verdict_tl3.check_point) all OK, settings agree to 42-44 digits in Im g.
20-40 s per m (both settings). No width, Q or reading was computed or printed.

## F4a: real-Kerr spread check at the OFF-BAR spin (stand-in for LESSONS guard 3; pre-seal referee F4)
run_tl3.py (final code) with TL3_DRY_A=17/20 on the full sealed Xp/Xm grid (15 m each, delta = +-1/50; output
tl3/dev/f4a/DRY_F4A_{Xp,Xm}.jsonl, log tl3/dev/f4a/f4a_run.out; 4 chunks, 2.5-4 min each, peak 0.02 GB), scored by
tl3/dev/f4a/f4a_spreads.py through the sealed check_point and decide_arm with the 17/20 predictions
(tl3/toy/pred_toy_a085_fixed.json). The seat printed ONLY guard counts, spreads, t_median and the rms ratio; s, a0,
dA_fit, Q, Im g and the arm status were not printed or looked at (tl3/dev/f4a/f4a_spreads.out):
| arm (a = 17/20) | points | guard failures (all 7 guards incl. rho) | s_spread (limit 0.5) | a0_spread (limit 0.02) | t_median | rms(s=0)/rms(s=-1) min |
|---|---|---|---|---|---|---|
| Xp, delta = +1/50 | 15/15 | 0 | 2.5e-4 (inside, 2000x) | 1.3e-5 (inside, 1500x) | 2.4e-4 | 2.1e3 |
| Xm, delta = -1/50 | 15/15 | 0 | 2.0e-4 (inside, 2500x) | 1.0e-5 (inside, 1900x) | 1.9e-4 | 2.6e3 |
Every point converged in both settings with nodes 0/0 (f4a_run.out). Real Kerr sequences are smoother than the toy
(spreads 20-30x below the toy's). The sealed bands were NOT changed after this check (the optional tightening to
[-1.25, -0.75]/0.25 was left alone).

## F4b: branch-guard margin at a = 9/10, series only (no finite-m solve; tl3/dev/f4a/f4b_lastterm.py -> .out)
RS series K = 10 at a = 9/10 per arm (as run_tl3.py builds it): last term |c_10|/m_min^10 against the Re-g guard 4.
| arm | m_min | series c_0 vs PREDICTION2 g0 | abs(c_10) | abs(c_10)/m_min^10 | guard | margin |
|---|---|---|---|---|---|---|
| Xp | 8 | 3e-33 | 468 | 4.4e-7 | 1e-6 | 2.3x |
| Xm | 8 | 7e-33 | 318 | 3.0e-7 | 1e-6 | 3.4x |
| Y | 6 | 8e-33 | 627 | 1.0e-5 | 1e-4 | 9.7x |
| W5 | 20 | 9e-34 | 622 | 6.1e-11 | 1e-6 | 1.6e4x |
| W4 | 56 | 8e-33 | 1.5e6 | 5.0e-12 | 1e-6 | 2.0e5x |
RISK (recorded, not acted on): on Xp/Xm at m = 8 the last-term margin is only 2.3x / 3.4x (25x at 17/20). At 17/20 the
actual |Re g - series| was 0.29 of the last term at m = 8; the same ratio at 9/10 gives about 1.3e-7, 8x inside the
guard. If it is larger, the point scores VOID (boring), never a false HOLD. LEAD DECISION (pre-seal, no a = 9/10
finite-m data seen): the guard is 1e-5 for 8 <= m <= 10 (margin 23x / 34x), still about 2500x below the 0.2/m overtone
gap, so overtone capture still scores VOID; 1e-6 kept for m > 10.

## Blind rule and honesty record
- No finite-m solve at a = 9/10 was run before sealing. The only Kerr finite-m solves were timing probes at a = 17/20
  (tl3/dev/probe_timing.py) that print timing, convergence and agreement digits only, a pipeline dry run of
  run_tl3.py at a = 17/20 checked with tl3/dev/dry_guards.py (guards and agreement digits only), and the F4a spread run
  at a = 17/20 (spreads, t and rms ratio only). At a = 9/10 only the RS series was computed (F4b; series data only).
- Predicted values come only from theory2/PREDICTION2.json (sealed with TL2 on 12-08). This build seat computed
  pred_tl3.py outputs at a = 9/10 (delta = 1/50, -1/20: tl3/dev/chk_pred_a090.json) only to check that the re-run of
  kerr_off.py reproduces PREDICTION2 (A_- to all printed digits, C' to 15 digits); the scorer does not read them.
- This build seat read referee/REFEREE_TL2_POST.md (TL2 verdict numbers, including POST HOC M = 1 +- 1e-7) and the TL2
  bar; it did not open tl2/coeffs/. Exposure: it knows TL2 confirmed C' through the large-order constant. The grid and
  tolerances were set on the toy and synthetic plants only.
- The toy runs at a = 17/20 were looked at in full (they are toys). They support the two-exponential form at toy level
  (s, a0, dA all as predicted); this is disclosed as prior knowledge of the toy, not of Kerr.
- The where-else input (WHERE-ELSE.md lead 1) suggested the small-detuning design; the coordinator asked for the
  branch-identity guard first.

## Run (after seal)
    bash tl3/make_pins_tl3.sh            # lead, before sealing
    bash tl3/run_tl3.sh <seal id>        # refuses unless seal line, pins, empty tl3/runs/, no verdict.json
    bash tl3/run_tl3.sh <seal id> resume # only after a chunk failed (timeout, memcap kill, solver ERROR)
    bash tl3/run_tl3.sh <seal id> score  # after the resumes
Resume rule (sealed): if any chunk exits nonzero (timeout 1200 s, memcap kill, or an m recorded an ERROR) the runner
does not score. The lead may resume at most twice (logged in tl3/runs/RESUMES.log and LOG.md). A resume re-issues every
chunk with TL3_RESUME=1: it reruns missing m only, i.e. m whose last line is absent, PENDING or ERROR; an m with a
completed record is never rerun. The last line for an m wins (verdict_tl3.load_runs). Then 'score' scores whatever is
there; remaining PENDING/ERROR lines score VOID on a gating arm.

## Seal fields
formula_ref: theory2/RESULT2.md:111-120; theory2/PREDICTION2.json:13; theory2/PREDICTION2.json:172-206; theory2/PREDICTION2.json:243-277; theory2/PREDICTION2.json:278-312; theory2/PREDICTION2.json:383-417; theory2/PREDICTION2.json:418-454
depends_on: 781866276d (BAR-TL2 HOLD: C' confirmed as the large-order constant; TL3 tests the same C' in the physical width)
calibrated_on: toy T-FKR at a = 17/20 (off-bar; tl3/toy/*.jsonl) and synthetic plants (tl3/selftest_tl3.py); exact control tl3/control_exact.py
null_not_symmetry: Xm (delta -> -delta changes A_-, C' and the sign; not a symmetry); W5 (A_+ term < 1e-22, must read s-free a0 = 1); scorer plants s = 0, s = +1, toy with A_+ divided out
target_form: interval - per X arm: s in [-1.3, -0.7] (spread <= 0.5), a0 in [0.97, 1.03], dA within 5%, sign exact; per W arm: a0 in [0.97, 1.03]
parameters: a = 9/10; delta in {+1/50, -1/50, +1/5} gating, {+1/20, +1/4} non-gating; m grids as tabled (8-15 values each); a fixed - one spin per bar (off-bar a = 17/20 used only for calibration: toy T-FKR and F4a)
toy_model: T-FKR frozen-Kerr radial at finite m (tl3/toy_frozen_fm.py), a = 17/20, delta in {1/50, -1/50, 1/20, 1/5, 1/4}
ceiling: toy T-FKR (a = 17/20): s to 0.2%, a0 to 1e-4, dA to 0.3% (+-1/50); exact control to 1e-60 / Im to 5e-38 at relative size 1e-25; sealed band/toy ratios s band ~200x, s spread ~80x, a0 band ~500x, a0 spread ~60x (22x vs W5 toy), dA ~22x; real Kerr at 17/20 (F4a): s spread 2.5e-4, a0 spread 1.3e-5
instruments: tl3/fm_complex.py; DARKPHOTON/splus/blind_c5/fm_solve.py; DARKPHOTON/splus/blind_c5/rs_engine.py; tl3/run_tl3.py; tl3/run_tl3.sh; tl3/width_fit.py; tl3/verdict_tl3.py; tl3/selftest_tl3.py; tl3/control_exact.py; tl3/make_pins_tl3.sh; tl3/tl3_sha256.txt; tl3/dev/f4a/f4a_spreads.py; tl3/dev/f4a/f4b_lastterm.py
