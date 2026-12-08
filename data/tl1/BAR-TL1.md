# BAR-TL1: is the divergence of the large-m Proca threshold series on Kerr set by the tunnelling action into the horizon? (DRAFT until sealed)

Lane: TUNNEL-LADDER (the owner's pick 2026-12-07, menu item 1; bar to be sealed 2026-12-08). Prior-art gate: <MENU>2026-12-07/GATE-PHYS.md,
P1: PARTIAL (ingredients published), core OPEN floor on 12-07 (the Borel singularity of the large-m Kerr quasi-bound or
threshold series has not been tied to the well-to-horizon tunnelling action; named as future work by Hatsuda 2019 and
Aminov-Grassi-Hatsuda 2020).

## In plain words
The threshold mass of the S = +1 dark-photon cloud around a spinning black hole has a series in 1/m whose terms
eventually grow without bound. Where such a series "breaks" is set by a hidden number, the location of its nearest Borel
singularity. A blind theory seat, which never saw a coefficient beyond the first, derived from the WKB picture that this
number is A* = A_H: the full (two-way) tunnelling exponent through the barrier from the cloud's well to the outer
horizon. It is a single real positive number per spin. This test measures the breaking point from 41 coefficients
(computed at dps 130) at two spins and asks whether it lands within 1% of A*. If it does, the point where the series breaks
is set by the tunnelling exponent to the horizon. (At exact threshold the horizon flux is zero; the link to the leak rate
off threshold is UNTESTED here.)

## Claim (sealed prediction; theory/PREDICTION.json, theory/RESULT.md)
For the series mu*/m = sum_k c_k m^-k (S = +1 fundamental FKKS Proca mode on Kerr, M = 1, threshold omega = m Omega_H),
the leading Borel singularity (smallest modulus among the supported ones) is real and positive, at

  A* = A_H = 2 int_{r_+}^{r0} sqrt(Q_r(r)) dr,  Q_r = G r (r - r0)^2 / ((r - r_+)(r - r_-)^2), G = g0^2 - w^2,

| spin | A* (30 digits, theory/PREDICTION.json) |
|---|---|
| 9/10 | 4.01195976327423404675028634423 |
| 19/20 | 3.59540143135483811682619263398 |

Runner-ups named by the theory (alternatives the test must separate from A*): the inner-zero pair A_0^+- at relative
distance 8.5% (9/10) and 4.0% (19/20) in modulus (much farther in the scored complex distance), the angular pair A_t^+- (19-24%), the one-way action A*/2 (50%), the FKKS-point
periods A_q (apparent singular points, so predicted absent, though smaller in modulus), sums of actions, and the
residue-shifted real cycle A_H - 2 pi rho. The scorer prints every distance; all exceed 2%.

## Data
- Coefficients c_0..c_40 (= g_0..g_40) at 9/10 and 19/20 from the blind seat's engine
  (DARKPHOTON/splus/blind_c5/run_series.py: Rayleigh-Schroedinger in a harmonic-oscillator basis, exact basis for the
  order, dps 130, N = 270): coeffs/ser_a090_K40_d130.json, coeffs/ser_a095_K40_d130.json.
- Provenance: g_0..g_20 must agree with the earlier run of the same engine at dps 70, N = 150
  (blind_c5/out/ser_*_K20_d70.json) to relative <= 1e-40 (else VOID). This checks precision, not the method; the method
  check is the next line. That seat's c_0..c_6 were also checked against an independent recursion (rel <= 3.2e-30)
  and finite-m solves to m = 512.

## Instrument (borel/borel_locate.py, locate_consensus)
- Borel-Leroy transform B(z) = sum c_k z^k / Gamma(k + 1 + bL), for bL on a grid -3..+1 (step 1/4). Two modes: Pade of B,
  and Pade of B'/B (whose leading singularity is a simple pole at a branch point; zeros of B rejected).
- For each setting, the leading pole is taken over diagonal and near-diagonal Pade orders n >= 2K/3. A setting is
  "self-consistent" if its relative median absolute deviation is <= 1e-3.
- The answer is the cluster of self-consistent settings (complex distance <= 2e-3 relative) with the most support.
- It uses no predicted value or exponent.
- Controls of record (borel/controls_tl1.py -> controls_tl1.out), all scored at 10x stricter than this test (relative
  error <= 1e-3):
  - quartic anharmonic oscillator (own Rayleigh-Schroedinger, -1/3);
  - four single-singularity cases (real and complex, exponents -1/2..2);
  - three Kerr-like cases: real leading singularity with a complex pair only 4-8.5% farther and comparable or larger
    Stokes constants;
  - eight Kerr-like cases with true exponents -5/4..1/2 and a different exponent for the pair;
  - a convergent null.
  Result: 17/17 PASS. Quartic -1/3 to 1.9e-8. Single-singularity cases 1.6e-62 to 4.7e-6. Kerr-like near-pair
  cases 2.8e-5 to 4.0e-4 (worst: beta = -5/4, support 5/7). Convergent null: no answer.
- Development record, disclosed: plain Borel-Pade passed the single-singularity controls but missed the Kerr-like cases
  by 0.2-2% (pulled by the near pair). A "most self-consistent setting" rule locked onto a spurious pole in one of eight
  cases. The consensus rule fixed both. Tuned on synthetic series only, never on Kerr data.

## K = 40 ceiling (referee B3; borel/ceiling_scan.py -> borel/ceiling_scan.out, synthetic only)
- Family: per spin, a real singularity at A* (Gamma(k-1/2), Stokes constant S_r), the inner pair A_0 (Stokes 0.5+0.5i)
  and an angular-like pair at A_t (modulus 1.23 A* at 9/10; Gamma(k+1), so about k^1.5 larger, Stokes T). This pair
  dominates the low orders. Scan: S_r in {1, 0.3, 0.1, 0.03}, T in {1, 3}; the scorer's exact P1 rule.
- Result: 14/16 P1 PASS.
  - 9/10: 8/8, location error 3.8e-5 to 1.1e-3, even where the real term never overtakes the A_t term by k = 40.
  - 19/20: 6/8. The two misses are T = 3 with S_r = 0.3 (support 3/8) and S_r = 0.1 (support 2/4). Location was within
    3.9e-4 in both; only the support rule failed. Non-monotone in S_r (S_r = 0.03 passes), so this is support noise
    near the edge, not a sharp threshold.
  - No case produced a smaller supported cluster (scan run with margin 0.98; at the final 0.998 the result cannot change, because in every case no cluster other than the answer has support >= 3, as the printed cluster lists show). v1 (location only, kept as borel/ceiling_scan_v1.out): 16/16 within
    1.1e-3.
- Reading rule, fixed now: the scorer prints P1_parts (location_ok, support_ok, no_smaller_ok).
  - A FAILED with location_ok and no_smaller_ok but not support_ok reads "not resolved at K = 40 (support; location
    consistent with A*)". It is NOT evidence against the rule. It is the regime the ceiling map shows at 19/20 when the
    angular pair dominates.
  - A FAILED with the answer at the A_0 or A_t pair: in the map no case with S_r >= 0.03 and T <= 3 ever returned a
    pair. So at either spin it counts against "which cycle leads", within the map: S_r/T >= 0.01, exponents -1/2 (real)
    vs +1 (angular pair), A_0 Stokes constant fixed at 0.5+0.5i. A weaker real singularity is outside the map and is
    stated as not excluded.
  - A FAILED with a real answer away from A*, or a smaller supported singularity: against the action rule.

## Pass/fail (tl1/verdict_tl1.py)
- PROV (VOID if broken):
  - the "SEAL BAR-TL1 <id>" line is in TUNNEL-LADDER LOG.md;
  - every pinned file matches tl1/tl1_sha256.txt;
  - the coefficient files have K = 40 and 41 terms;
  - the g_0..g_20 provenance agreement holds.
- P1, at each spin:
  - the instrument returns an answer supported by >= 3 settings and by at least half the self-consistent settings;
  - |A_meas - A*| / A* <= 1e-2 (complex distance, so a complex answer fails unless |Im A_meas| / A* <= 1e-2; Im/A is
    printed);
  - no other (distinct) cluster of modulus < 0.998 |A_meas| has support >= 3 (the answer is also the smallest supported
    singularity; referee B2, margin tightened from 0.98 by referee N4).
  - Pre-read, fixed now (referee N4): at 9/10 the combination A_0^- + A_t has modulus 0.981 A* (complex distance 1.96 A*).
    A supported cluster there means A* is not the smallest supported singularity: FAILED, against "which cycle leads".
- A bad seal id or pin mismatch gives VOID before any coefficient is read.
- P2 (DIAGNOSTIC ONLY, not a sealed prediction, does NOT gate HOLD): is there a cluster with support >= 3 within 1e-2
  (complex distance, relative to |A_0|) of the blind inner-zero pair A_0 (9/10: 0.07373 + 4.35100i; 19/20:
  -0.95329 + 3.61422i, from theory/PREDICTION.json)?
  - The self-test shows P2 has NO power when the real singularity leads: on the plant with the pair present it returned
    false at both spins, because the instrument reports leading poles only.
  - It fires only when the pair leads (pair-only plant: true at both spins), and gives no false positive without the
    pair.
  - A second-singularity search (fit of the real pole plus the pair after the verdict) is post-verdict work, labelled
    POST HOC.
- HOLD = P1 at both spins and no VOID. Otherwise FAILED. Missing coefficients (run not finished) = FAILED (coverage).
- Nulls: the 1% band excludes every alternative listed above (each > 2% in complex distance; the scorer prints both the
  complex and the modulus distance, and any alternative it cannot parse makes the run VOID). A HOLD therefore rejects the inner-zero pair
  as the leading singularity, as well as the one-way action, the apparent-point periods and the sums. At 19/20 the
  nearest alternative in modulus is 4.0% away, four band-widths; in the scored complex distance the nearest is A*/2
  (50%).
- Secondary (reported, not part of HOLD):
  - "sharp": relative distance <= 1e-3;
  - every cluster found (the theory expects the A_0 pair next);
  - signs of c_36..c_40 (the theory predicts S > 0, positive at large k, at moderate confidence; ripple from the pair);
  - a ratio estimate of beta at A fixed to A* (the theory predicts beta = -1/2).
- Scorer self-test (tl1/selftest_tl1.py), with synthetic files built from the predicted A*, A_0 and A_t:
  - real at A* with the pair: HOLD;
  - the same with beta = +1/2: HOLD;
  - pair only, no real singularity: FAILED;
  - real only, no pair: HOLD with P2 false at both spins (no false positive);
  - an extra weak real singularity at 0.85 A*: FAILED (location; the instrument's answer moves to 0.85 A*);
  - B2 stubs through the scorer's own p1(): A* (support 8/10) plus a cluster at 0.85 A* with support 3 -> P1 false,
    no_smaller_ok false; mirror with support 2 -> P1 true;
  - real at A*/2: FAILED;
  - real at 1.03 A*: FAILED;
  - provenance mismatch: VOID;
  - missing file: FAILED;
  - a bogus seal id: VOID, with no coefficient read.
  Result (final scorer): 12/12 PASS (10 planted files + 2 B2 stubs; tl1/selftest_tl1.out). Run 1 (tl1/selftest_tl1_run1.out) failed only the old P2 want, which led to P2 being demoted to a diagnostic. Earlier version (7 plants): 7/7 PASS. On the HOLD plants the instrument returned A* to 5.6e-5 and 7.5e-5 (beta -1/2) and to
  3.1e-5 and 6.8e-6 (beta +1/2) at 9/10 and 19/20, even with the pair's Stokes constant about 2.4x the real one's.
  On the pair-only plant it returned the A_0 pair itself (rel 1.46 and 1.62 from A*): FAILED, as required.

## Honesty record (before sealing)
- **Theory seat.**
  - It was blind: fenced from all coefficient data and analyses; computed no Kerr c_k with k >= 2.
  - The harness injected the owner's memory index into its context. Its one line on this lane carries no numbers, and it
    disclosed this.
  - Its rule is supported by textbook controls (quartic, cubic, double well to 9-10 digits) and nine toy families with
    Kerr's singularity types.
  - Its own weakest steps: which cycles are active (toy-based, not a theorem), and whether the A_H Stokes constant is
    large enough against the near pair to show at 40 orders.
- **What the lead has seen.**
  - The earlier blind seat's 20-term growth note: signs stop alternating at k = 6..8, quasi-period about 6, a local
    two-term recurrence giving roots at arg about +-0.85 pi with |z| 2.3-4.2 rising. That note does not by itself point
    to a real singularity.
  - Its c_0..c_20 tables at all three spins (blind_c5/out).
  - Progress lines of the K = 40 runs. These logs print every g_k (the finished 9/10 log ends with c_0..c_40), so the
    data were on disk and readable. The lead read single progress lines at k = 10, 20, 25, 30, 35, 36 (9/10) and
    k = 10, 14, 20 (19/20). At 9/10, k = 35 and 36 are consecutive, so one ratio estimate was available. They were read
    during instrument development, before borel/borel_locate.py was frozen. No ratio was computed, and no line was used
    in any choice. Signs looked mixed.
  - No Borel, Pade or ratio analysis of any Kerr coefficient was run before sealing.
  - So the sign secondary (c_36..c_40) is NOT blind: the lead saw c_35 and c_36 at 9/10.
- **The pre-seal referee's exposure.** A mis-patterned grep printed coefficient lines: 9/10 g_1..g_8 and c_39, c_40 with
  signs; 19/20 g_1..g_8, g_21..g_23 (paused log) and g_34..g_36. The referee ran no analysis and gave no recommendation
  on the sign item.
- **Tolerance choice.**
  - 1e-2 is 25x the worst instrument error on the Kerr-like controls (4e-4).
  - It is 4x below the nearest alternative's modulus distance (4.0% at 19/20), and fixed before any analysis.
  - A tighter "sharp" level 1e-3 is reported as secondary.
- **What a FAILED would mean** (read with the K = 40 ceiling section above).
  - If the answer lands at the A_0 or A_t pair: "not resolved at K = 40" when the ceiling map says a real singularity of
    that size would not have been seen; a failure of the rule's "which cycle leads" step only where the map says it
    would have been seen.
  - If it lands at a real point away from A*, or at a smaller supported singularity: the action rule fails for Kerr.
  - If no stable answer comes back: 40 orders are not enough, an instrument-level FAILED that says nothing about the
    physics.
- **What a HOLD establishes, and what it does not.** It places the leading supported Borel singularity within 1% of A*
  at two spins, with no smaller supported singularity. It does not establish resurgence, the Stokes constant, beta, the
  sign of S, or the off-threshold leak rate.

## Run (after seal)
    bash tl1/run_tl1.sh <seal id>
The runner refuses unless all of these hold:
- the seal line is in LOG.md;
- tl1_sha256.txt checks;
- both coefficient runs have finished;
- tl1/verdict.json does not exist yet.

## Seal fields

formula_ref: theory/PREDICTION.json:1-159; theory/RESULT.md:24-212; tl1/verdict_tl1.py:1-178; borel/borel_locate.py:1-181
calibrated_on: borel/controls_tl1.py and borel/ceiling_scan.py (synthetic and textbook series only); theory toy controls (theory/RESULT.md section 3)
depends_on: none - no earlier sealed bar's output is used; data provenance is checked inside this bar (g_0..g_20 vs the dps-70 run of the same engine; engine files pinned). Context only: <MENU>2026-12-07/GATE-PHYS.md; theory/RESULT.md; <ENGINE-LANE>/splus/blind_c5/RESULT.md; <ENGINE-LANE>/splus/blind_c5/COMPARE-LEAD.txt
instruments: tl1/tl1_sha256.txt; tl1/make_pins_tl1.sh; tl1/run_tl1.sh; tl1/verdict_tl1.py; tl1/selftest_tl1.py; borel/borel_locate.py; borel/controls.py; borel/controls_tl1.py; borel/ceiling_scan.py; <ENGINE-LANE>/splus/blind_c5/run_series.py; <ENGINE-LANE>/splus/blind_c5/rs_engine.py
parameters: spins 9/10, 19/20; K = 40 (c_0..c_40; fixed - 40 is the full computed depth, and the K = 40 ceiling map is the resolution study for it); dps 130; tolerance 1e-2 relative (sharp 1e-3 secondary); instrument grid bL in -3..1 step 1/4; stability 1e-3; cluster 2e-3; Pade n >= 2K/3
ceiling: the K = 40 resolution map (borel/ceiling_scan.out, section 'K = 40 ceiling'); worst Kerr-like control error 4e-4; A* known to 30 digits
toy_model: controls_tl1.py (quartic AHO, synthetic single and Kerr-like multi-singularity series, convergent null) and the scorer self-test with planted synthetic files
null_not_symmetry: the alternatives (inner-zero pair, angular pair, one-way action, apparent-point periods, sums, residue-shifted cycle) are distinct WKB cycles of the same curve, not symmetries of A*; the pair-only plant shows the scorer FAILS when the real singularity is absent
target_form: a single real positive number per spin (A*), compared with the instrument's leading Borel singularity at relative tolerance 1e-2
