# BAR-TL2: off threshold, is the Proca ladder's leading Borel singularity on Kerr the well-to-turning-point action A_-(delta), with exponent -1/2 and the predicted absolute Stokes constant? (DRAFT until sealed)

Lane: TUNNEL-LADDER (opened on the owner's pick 2026-12-07). Follows BAR-TL1 (SEAL 27e8ece00c, FAILED; corrected reading
"no stable answer, instrument-level: Borel zeros leaked through zero-rejection"). Lane guards: LESSONS.md 1-3, all built in
(see "Guards").

## In plain words
Think of a guitar string that rings on and on but slowly loses energy through one end. The pure tone is easy to describe;
the slow leak is a tiny effect that only shows up if you push the description to very high precision. Here the "string"
is the dark-photon cloud trapped around a spinning black hole, the "description" is a series in 1/m, and the leak is
tunnelling through a barrier. The series' terms eventually blow up, and *where* they blow up (the nearest Borel
singularity) should be set by the size of the tunnelling barrier.

At exact threshold (TL1) that point was predicted at the full barrier to the horizon, A_H, but it carries a very small
weight against a big competing pair of complex singularities, so 40 terms could not show it. A blind theory seat
(theory2/RESULT2.md) worked out what happens when the frequency is pushed a little off threshold, onto the decaying side:
the barrier gets much thinner, so the real singularity moves close to the origin, to A_-(delta), and should dominate
the series by k of about 10-20. The seat also derived the singularity's exponent (beta = -1/2) and its absolute weight
(Stokes constant S_- = C' sqrt(A_-)/pi). Exact-WKB / Borel work on black-hole modes exists (Hatsuda, arXiv:1906.07232;
Hatsuda-Shiga, arXiv:2605.01321, exact WKB for Kerr; neither opened, snippets only); no prior art for this Proca
off-threshold constant was found, which is not a full prior-art check. This test measures all three from 41 coefficients
at two settings.

The magic-trick line: from two numbers per setting (the black-hole spin and the frequency offset) and a quadrature, the
seat predicts *where* a 40-term series breaks, *how fast*, and *by how much*, before anyone has seen a coefficient.

## Claim (sealed predictions; theory2/PREDICTION2.json, theory2/RESULT2.md sections 3-5, 7)
Object: mu/m = sum_k c_k(delta) m^-k for the S = +1 fundamental FKKS Proca mode on Kerr (M = 1) at FIXED real frequency
omega = m Omega_H (1 + delta), delta > 0 (decaying side). Large-order form c_k ~ S Gamma(k + beta) A^-k (1 + O(1/k)).

| item | prim1: a = 9/10, delta = 1/4 | prim2: a = 19/20, delta = 3/20 | third (optional): a = 9/10, delta = 1/5 |
|---|---|---|---|
| P1 location A_- | 0.372127981775294842478491578365 | 0.572790923372043855360755431153 | 1.04749672703607618850537727312 |
| P2 exponent beta | -1/2 | -1/2 | -1/2 |
| P3 constant (C', S_-) | C' = 4.64947596027661e-6, S_- = 9.02818e-7 | C' = 6.3918902876432e-6, S_- = 1.53985e-6 | C' = 1.79282353602336e-6, S_- = 5.84069e-7 |
| P4 sign (secondary) | c_k > 0 for all k >= 24 | c_k > 0 for all k >= 26 | c_k > 0 for all k >= 32 |

Second real singularity A_+ = A_- + 4 pi |varpi| (3.615, 3.440, 3.642), angular pair A_t (|A_t| = 4.028, 3.756, 4.210),
inner-zero pair A_0 (|A_0| = 3.058, 2.910, 3.373) are all far beyond A_- (factor 3.5 or more); the scorer prints the
relative distance of each, and of A_- - 4 pi |varpi| and A_-/2 (all > 2x tolerance, else VOID).

Null N1: at a = 9/10, delta = 0 (the TL1 threshold coefficients), the instrument returns NO supported real positive
singularity (predicted relative size of the real term at k = 40 about 2e-7 against the angular pair).

## Data
- prim1, prim2 (and optional third): c_0..c_40 from the TL2 coefficient runs (tl2/run_series_off.py: the TL1 engine
  DARKPHOTON/splus/blind_c5/rs_engine.py, unmodified on disk, with horizon(a) patched to return Omega_H (1 + delta), the
  one change RESULT2 section 2 specifies; seeds r0, nu0 from theory2/kerr_off_a0XX.json). Files:
  tl2/coeffs/ser_a090_d1o4_K40.json, tl2/coeffs/ser_a095_d3o20_K40.json, tl2/coeffs/ser_a090_d1o5_K40.json.
- N1: coeffs/ser_a090_K40_d130.json (TL1's threshold run; read only by the scorer at run time; its sha256 must equal the
  TL1 pin 59cc757b...d4c4 in tl1/tl1_sha256.txt).
- Provenance (each VOID if broken): K = 40; exactly 41 finite real coefficients; the a and delta fields equal the run's
  (a missing delta is accepted only for N1, whose engine predates it); resid <= 1e-5 (sanity only, see below); c_0 and c_1
  agree with the analytic leading orders g0, g1 of PREDICTION2 to 1e-25 and 1e-20 relative, and the r0 field (if present)
  to 1e-20. The last check is the wrong-branch guard: a run that converged to another well fails it before any Borel
  quantity is computed. These are checks of the object, not of the sealed predictions (P1-P3 involve only the large-order
  behaviour).
- **Precision control (referee TL2 B1).** The engine's residual is an absolute quantity through order 2K-1. Off threshold it
  grows much faster than the coefficients' own error (referee measurement at a = 9/10, delta = 1/4: residual 1.3e-36 at
  K = 14, 9.2e-50 at K = 22 (dps 100), extrapolating to about 1e-12 at K = 40, while the coefficients lose only about 2
  digits per order). So the residual is kept only as a sanity bound (<= 1e-5), and precision is gated directly:
  - every scored off-threshold run has a reference run of the same script at K = 24, dps = 170, N_extra = 30:
    tl2/coeffs/ref_a090_d1o4_K24_d170.json, ref_a095_d3o20_K24_d170.json (third: ref_a090_d1o5_K24_d170.json);
  - the reference must have K = 24, 25 real coefficients, matching a and delta, resid <= 1e-5;
  - gate: max_{k <= 24} |c_k(K = 40 file) / c_k(reference) - 1| <= 1e-60. The scorer prints ONLY that maximum.
  - Primary: reference missing or failing -> VOID. Third: reference missing or unpinned -> NOT SCORED; failing -> third
    VOID (reported, non-gating).
  - Its logs (tl2/coeffs/ref_<tag>_K24_d170.log) must show "memcap: exit 0" before pinning and before the run.
- Noise: every selftest plant is noise-free at 110 digits. The precision control requires >= 60 good digits through
  k = 24, and the referee's extrapolation gives about 50-65 good digits at k = 40, dps 130; the instrument's Pade orders
  use far fewer digits than that, so coefficient noise is not expected to matter. Not tested with planted noise.

## Instrument (tl2/borel_v2.py read_series; uses no predicted value)
Reading 1, Borel chain (primary):
- Borel-Leroy transform at INTEGER index only, B_bL(z) = sum_{k >= 18} c_k z^k / Gamma(k + bL), bL = -8..2.
- For c_k ~ S Gamma(k + beta) A^-k, B_bL ~ (1 - z/A)^p with p = bL - beta - 1. Its log-derivative has a simple pole at A
  with residue p when p < 0. The pole does not move with bL; its residue moves by exactly +1 per unit bL; beta = bL - 1 - p.
  A zero of B_bL is also a log-derivative pole, but with residue +1, and it moves with bL.
- Per bL: near-diagonal Pade of the log-derivative over all orders n in [2N/3, N-1]. A pole is stable if it recurs within
  3e-3 (relative) in at least 60% of the orders. Froissart doublets (|residue| < 0.05) are dropped. A stable pole matched
  within 1e-4 by a root of B_bL's own Pade numerator is flagged as a zero of B.
- Chain: consecutive bL with a stable pole at one position (within 5e-3 of the first member) and residues stepping by
  1 +- 0.3. Members with residue within 0.3 of a positive integer, or flagged as zeros, cannot be in a chain. A chain of at
  least 3 bL is a SUPPORTED singularity; its beta is the median of bL - 1 - residue.
- The answer is the supported singularity of smallest modulus. No chain -> explicit output "no supported answer".
- Every stable pole that is not in a chain is listed with the reason it was rejected.

Reading 2, ratio test (independent): invA_k = c_{k+1}/c_k - c_k/c_{k-1} (k = 8..39), Richardson orders 2 and 3 at the last
point give 1/A; beta_o = Richardson_o of (A_o c_{k+1}/c_k - k). Same formulae as theory2/frozen_kerr_toy.py, so control C7
calibrates it. It returns "no supported answer" if an A_o is not positive or A_2, A_3 differ by more than 5%.

Utility (not a reading): M_k = c_k A^(k + beta) / (norm Gamma(k + beta)), raw M_40 and Richardson 2, 3 at k = 40. The
scorer calls it with the PREDICTED A_-, beta = -1/2 and norm = C'/pi, which is exactly RESULT2's
M_k = c_k pi A_-^(k-1/2) / (C' Gamma(k-1/2)).

Development record (all on synthetic series; no Kerr coefficient seen):
- First draft followed RESULT2 section 7 literally: K0 = 1, bL in -3..2, order stability 1e-3, position 2e-3, residue step
  +-0.15. It found NO supported singularity on either frozen-Kerr toy (theory2/toy_frozen_a090_p25, a095_p15).
- Diagnosis: the toys' Stokes constants are ~1e-6 against O(1) early terms. The analytic background then swamps the
  log-derivative pole except within ~1e-12 of A. With K0 = 1 the pole was invisible at every bL in -12..1. Starting the
  sum at K0 = 14-18 (a polynomial change of B, which moves no singularity) makes it clean.
- Second finding, against RESULT2's sketch: a simple log-derivative pole exists only for p = bL - beta - 1 < 0. For
  beta = -1/2 that is bL <= 0, NOT bL = 0, 1, 2 with residues -1/2, +1/2, +3/2 as RESULT2 section 7 states. For p > 0, B is
  finite at A and the log-derivative has a (1 - z/A)^(p-1) branch point, with no simple pole. At p = -1/2 the analytic
  background adds a (1 - z/A)^(-1/2) term at the same point, so the bL = 0 residue is distorted (-0.98 instead of -0.5 on
  plant 1). The grid was therefore extended to bL = -8..2, and the chain in practice lives at bL <= -1.
- Tolerances loosened to 3e-3 / 5e-3 / +-0.3 so the weakest toy (a = 19/20) and the third point chain over at least 3 bL.
  They are still 3x to 5x tighter than the P1 band, and the residue-step test (a zero has step 0; Pade noise has random
  residues) together with the position test reject zeros and noise in every plant.
- Frozen after this; the selftest below is the final record.

## Pass/fail (tl2/verdict_tl2.py)
- Order (non-selftest): the anchored seal line "SEAL BAR-TL2 <id>" must be a full line of LOG.md, and tl2/tl2_sha256.txt
  must check. Otherwise VOID with NO coefficient file opened (output field coefficient_files_read = 0). Then provenance,
  then the instrument, then the decisions.
- P1 (location), per primary: the Borel-chain answer is real (|Im|/|A| <= 0.015) and within 1.5% of A_-. If the ratio
  reading is supported, its A_2 and A_3 must also lie within 1.5%: a supported second reading that disagrees vetoes, an
  unsupported one does not.
- P2 (exponent): Borel-chain beta within -0.5 +- 0.4. If the ratio reading is supported, its beta_2 and beta_3 must also
  lie within -0.5 +- 0.4. Borel beta out of band -> "exponent wrong"; Borel beta in band but a supported ratio beta out
  of band -> "readings disagree (exponent)", instrument-level (referee TL2 B3; same logic as P1's veto).
- P3 (constant): Richardson-2 and -3 of M_k at k = 40 both inside [0.85, 1.15]. Raw M_40 is reported (RESULT2 expects
  0.4-0.9). M at the MEASURED A is reported as information only. P3 is a JOINT test of C' and A_-: ln(1.15)/39.5 = 0.35%
  in A already leaves the band, so a "constant wrong" can be a location error of 0.35-1.5% that P1 passes.
- P4 (sign): reported, NOT gating. Reasons: (i) RESULT2 itself marks it "lower confidence: depends on the pair constant",
  the ingredient it rates least (MEDIUM); (ii) RESULT2 lists it apart from the tolerances it derived from control C7;
  (iii) on the gating side it adds little, since a P3 pass already makes M_k about 1 > 0 at k = 40. Gating on it would
  add risk from the weakest input without adding power.
- Third point (9/10, 1/5): scored only if its file AND its precision reference exist AND are pinned (make_pins pins them
  only when both logs show "memcap: exit 0"). Tolerances 2.5% / -0.5 +- 0.4 / [0.7, 1.4]. Reported as PASS / FAILED /
  VOID / NOT RUN / NOT SCORED. It NEVER changes the overall verdict. Absent -> "NOT RUN", no effect. Present but unpinned
  (finished after sealing) or without its reference -> "NOT SCORED". Dose-response (reported only): A_meas(1/5) >
  A_meas(1/4), with the third point's P1 holding; computed from the measured numbers, never from printed strings, and an
  unparsable value is recorded as "dose-response unparsed" instead of stopping the scorer (referee TL2 B2).
- N1 (gating): no supported real positive singularity (Re > 0, |Im|/|z| <= 0.015) on the threshold coefficients.
- N1 sealed INFO reading (non-gating): N1 prints its supported chains of every sign. A supported negative-real chain in
  [-3.9, -3.3] (where TL1's leaked zeros sat, referee TL2 report) means v2's zero rejection failed on real data; the
  verdict then carries "instrument_suspect_info" and the primaries are to be read as instrument-suspect. It does not
  change HOLD/FAILED. Its own power is limited: with the angular pair present at its table constant, v2 did not resolve
  a planted negative singularity at -3.6 in development; without the pair it does (plant C20).
- **HOLD = no VOID, and P1, P2, P3 at prim1 and prim2, and N1 not violated.** Otherwise FAILED. A missing primary file =
  FAILED (coverage). A missing or re-hashed N1 file = VOID. A missing or failing primary precision reference = VOID.
- Sealed reading branches. Every branch is implemented in decide_run / decide_null, and each failure carries a
  fail_reading:
  - "P1-P3 pass".
  - "no supported answer": instrument-level. 40 orders or this instrument cannot resolve it. Nothing for or against the
    rule (LESSONS guard 1).
  - "supported answer elsewhere": against the location rule. Three sub-readings are printed: a smaller supported
    singularity leads (with or without one also at A_-); a real one away from A_-; a complex or negative one.
  - "readings disagree": Borel at A_-, but a supported ratio reading lies outside 1.5%. Not resolved; instrument-level.
  - "readings disagree (exponent)": P1 holds, Borel beta in band, a supported ratio beta out of band. Not resolved;
    instrument-level.
  - "exponent wrong": P1 holds, the Borel-chain beta is out of band. Against beta = -1/2.
  - "constant wrong": P1 and P2 hold, P3 fails. Fail reading: "constant wrong: C' off, or A_- off by > ~0.35% (joint
    test; see M_at_measured_A)". Most exposed on the C' side: the epsilon normalisation (m^1 vs m^2 index shift), not
    checked by a finite-m solve; the 2x2 coupling bracket was re-derived independently by the referee. Location and
    exponent are then reported as results, without a HOLD.
  - N1 "N1 not violated".
  - N1 "null violated at A_H": a real singularity is visible at threshold, so the size prediction (k* about 117) is
    wrong; the location is consistent with A_H.
  - N1 "null violated elsewhere": a supported real positive pole away from A_H. Instrument or rule problem.

## Nulls and what they can see
- N1 (above). Its power is limited, and the selftest measures how (informational probe A5). With the angular pair present
  at its table constant, v2 does NOT see a real singularity at A_H even at 1e4 times the predicted constant, for
  a_1 = -1 or -20 (it does in one case, 1e4 with a_1 = -10). With the pair absent it sees one cleanly (plant C08).
  - So N1 tests one thing only: that v2 does not manufacture a supported real positive pole out of real Kerr threshold
    data. TL1's leaked zeros sat on the NEGATIVE real axis, which the gating N1 ignores by construction; the info reading
    above covers that window, non-gating.
  - It does NOT confirm the theory's "present but too small to see at K = 40".
  - N1 data are TL1 development data, not a blind null (see Honesty record).
- Within the primaries, the pair-only plant (C04) is the null for P1: with the real singularity removed, the scorer
  returns "supported answer elsewhere" (the pair), never A_-.
- Not a null, and not tested here: "a sign flip of delta flips the sign of the Stokes constant". The theory predicts no
  flip, and the superradiant side is out of reach at K = 40 (k* about 110). The sign question is settled only at toy level
  (RESULT2 C5).

## Scorer self-test (tl2/selftest_tl2.py -> tl2/selftest_tl2.out; synthetic series only)
Plant 1 = S_- Gamma(k-1/2) A_-^-k (1 - 20/k) + 2 Re[S_t Gamma(k-1/2) A_t^-k] + S_+ Gamma(k-1/2) A_+^-k, with table values.
c_0, c_1 are set to the analytic g0, g1.

| check | want | got |
|---|---|---|
| A1 plant 1 at prim1 / prim2 / third | A_- within tolerance, beta in band | A rel 1.5e-5 / 3.1e-5 / 4.2e-4; beta -0.496 / -0.493 / -0.435; chains bL -8..-1 / -6..-1 / -3..-1 |
| A2 pair only, three points | no supported real pole | only the pair itself supported (-2.52+3.14i etc.) |
| A3 Borel ZERO at 0.6 A_- planted in the instrument's own B_bL (bL = -2 and 0), prim1 and prim2 | zero rejected; answer still A_- | 4/4: zero rejected as "zero of B", answer A_- |
| A4 weak clusters only (prim1, prim2 seeds) | "no supported answer" | 2/2 (11 stable poles, none chained; ratio also unsupported) |
| B toy a = 9/10, delta = 1/4 (beta = +1/2, scored with centre +1/2 and norm -D/pi) | P1-P3 pass | A rel 1.6e-4, beta 0.537, ratio A -7e-4 / 2.8e-4, M R2 0.9974, R3 1.00005 |
| B toy a = 19/20, delta = 3/20 | P1-P3 pass | A rel 2.8e-4, beta 0.559, ratio A -1.5e-3 / 7.2e-4, M R2 0.9919, R3 0.99991 |
| C01 hold, third absent | HOLD, third NOT RUN | yes |
| C02 hold, third passing | HOLD, third PASS, dose-response holds | yes |
| C03 third with real at 1.1 A_- | HOLD (third non-gating), third FAILED | yes |
| C04 pair only | FAILED, "supported answer elsewhere" x2 | yes |
| C05 weak only | FAILED, "no supported answer" x2 | yes |
| C06 real at 1.05 A_- (prim1) | FAILED, "elsewhere" | yes |
| C07 constant x2 (prim2) | FAILED, "constant wrong" | yes |
| C08 / C08b N1 with a clean real at A_H / at 0.6 A_H | FAILED, "null violated at A_H" / "elsewhere" | yes |
| C09, C16 delta / a field mismatch | VOID | yes |
| C10 residual 1e-3 (above the 1e-5 sanity bound) | VOID | yes |
| C10b residual 1e-12 (honest off-threshold size) | HOLD | yes |
| C11 c_0 off by 1e-10 (wrong branch) | VOID | yes |
| C12 N1 hash not the TL1 pin | VOID | yes |
| C13 bogus seal id | VOID, coefficient_files_read = 0 | yes |
| C14 missing primary | FAILED (coverage) | yes |
| C15 missing N1 | VOID | yes |
| C17 precision reference disagrees at 1e-50 (prim1) | VOID | yes |
| C18 precision reference missing (prim2) | VOID | yes |
| C19 third present without its reference | HOLD, third NOT SCORED | yes |
| C20 N1 with a clean negative-real singularity at -3.6 (no pair) | HOLD, instrument_suspect info set | yes |
| D1-D9, D8b stubs through decide_run (pass, pass with unsupported ratio, no supported answer, elsewhere complex, elsewhere real, readings disagree, exponent wrong (Borel out), readings disagree (exponent) (Borel in, ratio out), exponent wrong (Borel out, ratio in), constant wrong) | each its branch | 10/10 |
| D10-D14 stubs through decide_null (nothing, complex only, negative real only, real at A_H, real elsewhere) | each its branch | 5/5 |
| D14b / D14c negative-real chain at -3.5 / -2.0 | info flag set / not set | 2/2 |
| D21-D23 precision control: reference agreeing / disagreeing at 1e-50 / missing | pass / fail / fail | 3/3 (max dev printed: 4.2e-80, 1.0e-50) |
| D24 dose-response with Im = 1e-5 (numbers, not strings) / D25 unparsable input | computed / recorded "dose-response unparsed", no crash | 2/2 |
| D15-D19 combine (pass, null violated, primary missing, void, null absent) | HOLD / FAILED / FAILED / VOID / FAILED | 5/5 |
| D20 third scored only if pinned | pinned -> True, unpinned -> False | yes |

Result: SELFTEST PASS, 64/64 checks (after the referee TL2 fixes; the pre-referee run was 51/51). The final run is the one in tl2/selftest_tl2.out, 2026-12-08. Informational lines
(not counted):
- A5: the N1 power probe described under "Nulls".
- The sign-settling order of the passing plants and toys: 20, 21, 21 (plant 1) and 11, 16 (toys).

Observed in development and kept as a record: the ratio reading returns "no supported answer" on plant 1. Its exact
(1 - 20/k) factor (a_1 = -20) defeats Richardson, because the residual (20/k)^(N+1) is about 0.06-0.5 at k = 40. The C7
toys, with the same order-1 correction size but a natural 1/k series, pass. That is why an unsupported ratio reading does
not veto.

## Blind statistic (LESSONS guard 3; before sealing)
tl2/blind_stat_tl2.py prints only the order at which the sign of c_k settles, per TL2 file, and whether it lies in the
accepted range 11..26. It must be run by a seat that does not see any result field, not by the lead. The passing plants
and toys settle at 11..21; the range is widened to 26 because P4 itself allows settling up to 24 (prim1) and 26 (prim2),
and C7's third point settles at 22 (referee TL2 G3). Not run by this build seat (fence).

Disclosure: the statistic hands the lead the sign-settling order of each primary. That partly reveals P4 (non-gating),
and nothing about P1-P3 beyond "the terms settle by k = ...".

**Pre-committed response (fixed now, no post-look fork).** If a primary falls outside 11..26:
1. add plant-1 variants with the angular-pair constant scaled x10, x100, ... (and, for an early settle, /10, /100) until
   the plants' settling orders bracket the observed one;
2. rerun the selftest with ALL instrument and scorer tolerances UNCHANGED;
3. if v2 passes those plants, seal as is; if it fails them, write that ceiling (which settling orders v2 cannot resolve)
   below this bar before sealing. Never retune the instrument on this information.

## Ceiling
- Instrument on Kerr-like synthetic series at K = 40: A_- to 1.5e-5 to 4.2e-4; beta to 0.01-0.07; toys' M to 0.3-0.8%
  at Richardson 2.
- RESULT2 C7 at K = 40, the same radial physics without the pair or the 2x2 coupling: A to 0.07% / 0.15% / 0.5%,
  constant to 0.3% / 0.8% / 3% at the three points.
- P3 is evaluated at the predicted A_-. An error dA/A in A_- changes M_40 by about (1 + dA/A)^39.5. So 0.4% in A already
  moves M by 17%: P3 also acts as a location test about 4x tighter than P1. That is RESULT2's design, kept unchanged.
  The scorer also prints M at the measured A.
- A_- is known to 30 digits (two quadratures, two precisions).

## Guards (LESSONS.md)
1. Every sealed reading branch, including "no supported answer", is explicit in decide_run / decide_null / combine. Plant
   A4/C05 is weak clusters only, and stubs D1-D20 cover each branch.
2. Borel zeros:
   - (a) a pole is kept only if it is fixed across integer bL and its residue steps by 1;
   - (b) poles matched by B_bL's own Pade numerator roots are rejected, and so are residues near a positive integer;
   - (c) the plants include a real Borel ZERO at 0.6 A_- inside the leading radius, planted in the instrument's own
     transform: A3, 4/4 rejected.
3. Blind statistic: tl2/blind_stat_tl2.py with accepted range 11..26 and the pre-committed response above. It must run
   before sealing, by a blind seat.

## Honesty record (before sealing)
- **Theory seat (RESULT2 section 0, verbatim in substance).**
  1. Fence kept: it did not open census/, tl1/verdict.json, coeffs/, referee/REFEREE_TL1_POST.md or referee/post_scratch/.
  2. From the brief's wording it inferred that TL1 did not find a real singularity at A_H and did see something like the
     angular pair. It was given no measured number.
  3. It read LESSONS.md, and the harness injected the owner's memory index, which has no TL1 numbers.
  4. It ran the Kerr engine only as a smoke test (K = 2 once, K = 3 twice), used g_1 and nu_1 only as a cross-check, and
     computed no Kerr coefficient with k >= 4 and no Borel analysis.
  5. It found and fixed a bug in its own transport integrals. kerr_off_a090_dps30.json has stale J/S columns, not used.
- **The lead's hypothesis was contradicted by the theory seat.**
  - The lead expected the Stokes constant to be proportional to the horizon flux: vanishing at threshold and flipping
    sign with delta.
  - The theory seat predicts two real singularities, A_- and A_+, with Stokes constants of the same sign, a non-zero
    doubled constant at threshold, and no sign flip.
  - It supports this at toy level: threshold multiplier 2.0000000 (C2/C3), second-singularity coefficient +1.000, not
    -1 (C5).
  - TL2 does not test the flux question at Kerr level. Its predictions are the seat's own.
- **Toy controls were run and seen before this bar** (RESULT2 section 6). Plant values come from PREDICTION2.json.
- **This build seat.**
  - Did not open tl2/coeffs/ (not even a listing), census/, referee/post_scratch/, or coeffs/ser_a090_K40_d130.json. The N1
    hash constant was copied from tl1/tl1_sha256.txt.
  - Read: RESULT2, PREDICTION2, LESSONS, the TL1 bar and scripts, borel/borel_locate.py, tl2/run_series_off.py (prints no
    values), the theory2 toy series (synthetic), and the tail of LOG.md.
  - Exposure to disclose: LOG.md's TL1 settle lines say that on the TL1 threshold data the old instrument had "4 and 3
    self-consistent settings of 34; best clusters on the negative real axis", and that Borel zeros leaked. That is
    qualitative knowledge of the N1 data. No v2 design choice was made on it: v2's settings were fixed on the toys and
    plant 1 only, and N1's prediction (no supported real POSITIVE pole) comes from RESULT2.
  - It did NOT read referee/REFEREE_TL1_POST.md (it saw only that file's name, in LOG.md's CORRECT line). It did read the
    TL2 pre-seal referee report (referee/REFEREE_TL2_PRESEAL.md) when applying its fixes; that report states, from the TL1
    POST report, that TL1's leaked zeros sat on the negative real axis at -3.338 to -3.892. That window was taken over as
    the N1 info reading, which is non-gating; no instrument setting was changed on it.
  - The harness injected the owner's memory index. Its lane lines carry no TL2 numbers.
- **The lead and the TL1 census.** The lead saw the TL1 census results (census/CENSUS.md: A_H absent at K=40 with injection floors; growth carried by complex pairs near A_t) before N1 was made gating; N1 data are TL1 development data, not a blind null.
- **Blind statistic exposure.** Running tl2/blind_stat_tl2.py reveals the primaries' sign-settling order to the lead
  (partly P4, non-gating; see "Blind statistic").
- **Instrument departs from RESULT2's sketch** in three places, all on synthetic evidence (see Development record):
  - start index K0 = 18;
  - bL grid -8..2 instead of 0..2;
  - residues expected bL - 1/2 only for bL <= 0.
- **What HOLD establishes.** At two decaying-side settings, two independent readings place the leading supported Borel
  singularity within 1.5% of the blind A_-(delta), on the real axis. The exponent comes out within 0.4 of -1/2. The
  absolute Stokes multiplier, measured against the blind C' at the blind A_-, is within 15%. And the instrument
  manufactures no real positive pole from the TL1 threshold data.
- **What HOLD does not establish.** It does not establish:
  - the second singularity A_+ or the equal-sign structure;
  - the doubling at threshold;
  - that the threshold singularity is present-but-small (N1 cannot see it);
  - the width formula;
  - anything on the superradiant side;
  - the lead's sign question;
  - the Hawking-temperature spacing (RESULT2 section 9, UNTESTED).
- **What a FAILED means.** Read by branch, as listed above. "no supported answer", "readings disagree" and "readings
  disagree (exponent)" are instrument-level. "elsewhere", "exponent wrong" and "constant wrong" count against the corresponding prediction.
  "null violated" counts against the instrument or the size prediction.

## Run (after seal)
Precision reference runs (before pinning; one per off-threshold run, same script, K = 24, dps = 170, N_extra = 30):

    py -3.11 <MEMCAP> 4 py -3.11 tl2/run_series_off.py 9 10 1 4 24 170 30 tl2/coeffs/ref_a090_d1o4_K24_d170.json > tl2/coeffs/ref_a090_d1o4_K24_d170.log 2>&1
    py -3.11 <MEMCAP> 4 py -3.11 tl2/run_series_off.py 19 20 3 20 24 170 30 tl2/coeffs/ref_a095_d3o20_K24_d170.json > tl2/coeffs/ref_a095_d3o20_K24_d170.log 2>&1
    (third, only if the third K = 40 run exists: ... 9 10 1 5 24 170 30 tl2/coeffs/ref_a090_d1o5_K24_d170.json > ..._d1o5_K24_d170.log 2>&1)

Then:

    bash tl2/make_pins_tl2.sh        # lead, when the runs and references have finished, before sealing
    bash tl2/run_tl2.sh <seal id>
The runner refuses unless all of these hold:
- the anchored seal line is in LOG.md;
- tl2_sha256.txt checks;
- both primary runs AND both precision references have finished (JSON present and log "memcap: exit 0"; log names
  tl2/coeffs/ser_<tag>_K40.log and tl2/coeffs/ref_<tag>_K24_d170.log; the K = 40 log names are to be confirmed by the
  lead, and so is that memcap's "memcap: exit 0" line reaches the log);
- tl2/verdict.json does not exist yet.

## Seal fields

formula_ref: theory2/PREDICTION2.json:1-779; theory2/RESULT2.md:65-273; tl2/verdict_tl2.py:1-461; tl2/borel_v2.py:1-333
calibrated_on: synthetic series only - theory2/toy_frozen_a090_p25.json and toy_frozen_a095_p15.json (control C7 toys), plant 1 / pair-only / Borel-zero / weak-cluster plants built from PREDICTION2 table values (tl2/selftest_tl2.py); theory toy controls C1-C7 (theory2/RESULT2.md section 6)
depends_on: none - no earlier sealed bar's verdict or reading is used. N1 reuses TL1's threshold coefficient FILE as data, identified by its TL1 sha256 pin, not TL1's verdict (which was an instrument-level FAILED and is not an input). Context only: tl1/BAR-TL1.md, LESSONS.md, theory/RESULT.md
instruments: tl2/tl2_sha256.txt; tl2/make_pins_tl2.sh; tl2/run_tl2.sh; tl2/verdict_tl2.py; tl2/borel_v2.py; tl2/selftest_tl2.py; tl2/selftest_tl2.out; tl2/blind_stat_tl2.py; tl2/run_series_off.py; <ENGINE-LANE>/splus/blind_c5/rs_engine.py
parameters: (a, delta) = (9/10, 1/4), (19/20, 3/20) gating, (9/10, 1/5) optional non-gating; N1 at (9/10, 0); K = 40 (c_0..c_40; fixed - RESULT2 section 5 sized the runs at K = 40 from control C7, and the runs were launched at that depth before this bar); P1 1.5% (2.5% third), P2 -0.5 +- 0.4, P3 [0.85, 1.15] ([0.7, 1.4] third) at Richardson 2 and 3; real-axis |Im|/|A| <= 0.015; instrument K0 = 18, bL = -8..2, order stability 3e-3 in >= 60% of orders, bL position 5e-3, residue step 1 +- 0.3, chain >= 3, Froissart 0.05, zero match 1e-4, ratio k >= 8, ratio agreement 5%; provenance resid <= 1e-5 (sanity), c_0 1e-25, c_1 1e-20, r0 1e-20; precision control: reference K = 24, dps 170, N_extra 30, max_{k<=24} relative deviation <= 1e-60; N1 info window [-3.9, -3.3]; blind statistic accepted range 11..26
ceiling: instrument on Kerr-like synthetic series: A_- to 1.5e-5..4.2e-4, beta to 0.07, toy M to 0.8% (selftest_tl2.out); C7 at K = 40: A 0.07-0.5%, constant 0.3-3%; A_- known to 30 digits; N1 cannot see a real singularity at A_H behind the angular pair (probe A5)
toy_model: theory2/frozen_kerr_toy.py control C7 (Kerr's own radial curve and transport at the design points) and the planted synthetic files of tl2/selftest_tl2.py
null_not_symmetry: N1 is a different physical setting (threshold, where the real singularity is predicted too small to see), not a symmetry image of the primaries; the pair-only plant is the P1 null (scorer returns "elsewhere", never A_-); the excluded alternatives (A_+, A_- - 4 pi |varpi|, A_-/2, A_t, A_0) are distinct WKB cycles, each > 2x tolerance away
target_form: per primary setting, one real positive number A (vs A_- at 1.5%), one exponent beta (vs -1/2 at +-0.4), one dimensionless multiplier M (vs 1 at +-15%); per null, the absence of a supported real positive singularity
