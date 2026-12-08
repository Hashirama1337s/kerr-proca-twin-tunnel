# BAR-TL5: the finite-m coth sum rule - does the Borel jump of the Proca 1/m series carry the second tunnelling exponential with weight +1 (SUM) while the exact width carries it with weight -1 (DIFFERENCE)? (DRAFT until sealed; pre-seal referee fixes F1-F10 applied)

Lane: TUNNEL-LADDER. Where-else lead 2 of TL3 (WHERE-ELSE.md, "TL3 (0461469ddc)" section). Builds on TL2 (781866276d,
HOLD: the series' leading Borel singularity is A_- with the blind constant), TL3 (0461469ddc, HOLD: exact width
= C' m^-1/2 (e^-mA_- - e^-mA_+), s = -1) and TL3B (c4455c8370, HOLD: blind continued-fraction replica of TL3's Im g).
Lane guards LESSONS.md 1-3 and the two precision-ordering lessons are built in (see "Guards"). Pre-seal referee:
referee/REFEREE_TL5_PRESEAL.md (SEAL AFTER FIXES); the fix map is at the end.

## In plain words
A leaky cloud has two numbers that both "know" about the leak. One is physical: how fast it really leaks (the width,
Im g), which TL3 measured exactly. The other is mathematical: how badly the 1/m series for the cloud refuses to add up
(the Borel jump). For a single escape route the two are the same number (the classic one-exit rule). Here there are
two routes - straight through the barrier, and through the barrier plus one loop round the horizon - and theory says
the physical leak takes their DIFFERENCE (absorb minus re-emit) while the series' jump takes their SUM. So

    (half the jump) / width = J / |Im g| = (1 + q) / (1 - q) = coth(m dA / 2),   q = e^(-m dA) = e^(-|omega - m Omega_H|/T_H).

TL3 sealed the difference side. TL5 measures the sum side directly from the series and compares the two at the same m.

Magic-trick line: "How badly the series refuses to be summed, divided by how fast the cloud really leaks, is a
hyperbolic cotangent of the black hole's Boltzmann factor - read off one 40-term series and one exact solve."

What a PASS is worth (referee 7, F10): the coth is the Hankel-type Stokes multiplier 2 cos(pi nu) of RESULT2's local
Bessel model (RESULT2.md:90), and the detailed-balance factor is already credited (hep-th/9702015, TL3 CORRECT line). A
PASS is the FIRST FINITE-m CHECK that the Kerr-Proca 1/m series' jump carries the same-sign A_+ term, to about +-0.2 in
s_B. It is a confirmation of the 2x2 coupling and of the multiplier, not new mathematics. "No supported answer" is a
live outcome (see Ceiling).

## Can K = 40 see the A_+ part? (the where-else seat's obstacle, answered with measurements)
Honest answer: **yes at delta = +1/50 for m = 8, 9, 10, on share-matched hybrid controls; not by the TL2 instrument, and
not by optimal truncation.** Measured in tl5/dev/ (synthetic plants and settled data only; no coefficient at +-1/50 exists):
1. *The TL2 Borel-chain instrument cannot.* At +1/50 the real singularities' share of c_40 is about 1.4e-6 (pair
   constant 3987 at |A_t| = 4.868 against S_- = 2.0e-7 at A_- = 3.704; PREDICTION2 crossing order k* = 89). TL2's own
   probe A5 could not see a real singularity behind the pair at 2e-3 share, and even at delta = 1/5 the chain read
   "no supported answer" (TL2a). Locating A_+ as a separate chained pole at K = 40 is out.
2. *Optimal truncation cannot.* The pair's terminant at m = 8 is about |S_t| e^(-m|A_t|) ~ 5e-14 against a real-axis
   effect of 4e-20; it stays larger for all m < ~20, where the optimal order (~m|A_t|) is far above 40. It is also real,
   while the jump is imaginary.
3. *A lateral Borel-Pade sum can.* The pair sits in the LEFT half-plane (arg A_t = 2.44) and the inner-zero pair near the
   imaginary axis, so neither lies in the integration sector |arg z| < 0.3. The imaginary part of the lateral sum picks
   up only the approximant's singularities in that sector:
   - real-data calibration (tl5/dev/calib_w5.py -> tl5/dev/calib_w5.out; settled delta = 1/5 K = 40 series vs settled TL3
     W5 exact Im g, where q < 1e-22 so the ratio must be 1): |Im g| / J - 1 between -7.5e-10 and 7e-8 on all 12
     bL = -1/2 settings at m = 20..48 (referee re-ran it: same). It does NOT transfer to the 1e-6-share regime (referee 3);
   - share-matched hybrid controls (referee F1; selftest section H; tl5/dev/selftest_H_matched.out): the settled TL1
     threshold coefficients rescaled by (3987/3779) x 1.0159244^k, which moves the background angular pair to the +1/50
     modulus and constant, plus a planted real pair with the +1/50 table weights and a sector correction
     1 - 6.5/m + 16/m^2 (TL3 Xp's |Im g|/LO shows a ~+16/m^2 term), s = +1 / 0 / -1. Table below.
4. So TL5 needs ONE new K = 40 run, at (9/10, +1/50), plus its K = 24 precision reference. The -1/50 arm is NOT part of
   this bar (see Ceiling: its readability depends on how the background is matched).

### F1 table: share-matched hybrids, median s (IQR of s; relative IQR of J), 36 settings each
| plant | m = 8 | m = 9 | m = 10 | decide() |
|---|---|---|---|---|
| Xp s = +1 | 1.00 (0.269; 0.030) | 0.934 (0.269; 0.024) | 0.828 (0.244; 0.017) | PASS |
| Xp s = 0 | -0.034 (0.272; 0.034) | -0.107 (0.248; 0.024) | -0.147 (0.198; 0.015) | FAILED single |
| Xp s = -1 | -1.06 (0.185; 0.027) | -1.10 (0.150; 0.016) | -1.12 (0.177; 0.014) | FAILED difference |
| Xm s = +1 (info) | 0.833 (0.252) | 0.506 (0.708) | 0.11 (1.88, unsupported) | (sum) |
| Xm s = 0 (info) | -0.215 (0.181) | -0.323 (0.451) | -0.245 (1.43, unsupported) | (single) |
| Xm s = -1 (info) | -1.16 (0.145) | -1.15 (0.186) | -0.868 (0.858, unsupported) | (difference) |

Gates set from this table (F1): m window {8, 9, 10} kept gating (every Xp plant supported at every m, max IQR 0.272);
IQR_MAX = 0.8 kept (about 3x the largest Xp IQR; it rejects the Xm m = 10 rows at 0.86-1.88). m = 12 scored as
information only (INFO_M). Medians drift downward with m by about 0.1-0.17 per unit m at m = 10 for every plant (an
instrument bias that grows as q falls), so a true s_B = +1 is expected to read about 0.8-1.0, inside [0.5, 1.5].

Sensitivity the referee measured and this table does not remove (referee/tl5pre_scratch/probe_matched.out): with the same
share-matched background but a planted sector 1 - 5/m (no 1/m^2 term), the IQRs roughly double: m = 8: 0.55 / 0.44 /
0.40, m = 10: 0.43 / 0.69 / **0.88** (s = +1 / 0 / -1), so s = -1 at m = 10 loses support. Readability therefore depends
on the unknown subleading structure of the real Kerr sector. **The support gate is asymmetric: a true "difference" (s = -1)
loses support first (largest IQR at m = 10 in that variant), so it is more likely than a true "sum" to read "no supported
answer" instead of FAILED.** With two of three m still supported, decide() still classifies it; with only one, it does not.

## Claim and prediction (written before any coefficient at +-1/50 exists; tl5/PREDICTION_TL5.json from tl5/pred_tl5.py)
Object: g = mu/m = sum_k c_k m^-k, S = +1 FKKS Proca fundamental on Kerr (M = 1), a = 9/10, fixed real omega =
m Omega_H (1 + delta), delta = +1/50 (decaying side). Exact width: TL3 arm Xp (tl3/runs/Xp.jsonl, pinned in TL4's
tl4_sha256.txt as 187fb448...8c85).
RESULT2 (theory2/RESULT2.md:89-93, 115, 119; PREDICTION2 "second_singularity", "width", "relation"): with
W_+/W_- = q = e^(-m dA), dA = A_+ - A_- = 4 pi |varpi| = 0.25946308229244,
- half Borel jump J(m) = W_- + W_+ (constants of the SAME sign),
- width |Im g| = W_- - W_+ (TL3: s = -1, t ~ 1e-3, i.e. no extra 1/m in the A_+ sector),
- **claim as sealed (referee F8): J/|Im g| = coth(m dA/2) = (1 + q)/(1 - q) at m = 8, 9, 10**, i.e. the measured weight
  s_B = [(J/|Im g|)(1 - q) - 1]/q = +1.
The ratio is predicted EXACT in m in the local model (both sides multiply the same decaying solution; the loop factor
is the exact horizon monodromy), so no 1/m drift is allowed for: the band is set by the instrument, not by theory.

**What the readout cannot do (F8).** It does not locate A_+. Any extra real-axis jump in the sector of size ~q W_-
would read as s_B = +1 (referee: the s = 0 hybrid scored WITHOUT subtracting the background's own jump reads 1.49).
RESULT2 predicts no other real singularity below about 2A_-, so the claim is the coth ratio, not "A_+ located". The
scorer prints s_B per m (m = 8, 9, 10 gating, 12 information) as a location trend: a weight that belongs to A_+ follows
q = e^(-m dA); a foreign jump at another location would make s_B drift with m.

| m | q = e^(-m dA) | J/|Im g| predicted coth(m dA/2) | if single exponential 1/(1 - q) | if jump = difference: 1 | J leading order C' m^-1/2 (e^-mA_- + e^-mA_+) | ds_B per 1% error in J |
|---|---|---|---|---|---|---|
| 8 | 0.1254679843 | 1.2869374 | 1.1434687 | 1 | 1.76e-20 | 0.090 |
| 9 | 0.0967942448 | 1.2143349 | 1.1071674 | 1 | 3.98e-22 | 0.113 |
| 10 | 0.0746734387 | 1.1613991 | 1.0806996 | 1 | 9.11e-24 | 0.144 |

(The reciprocal R = |Im g|/J = tanh(m dA/2) = 0.7770385546, 0.8234960745, 0.8610304563 is in PREDICTION_TL5.json.)
Predicted readings: s_B = +1 at m = 8, 9, 10. Alternatives the bar separates: s_B = 0 (single exponential: the jump
carries only A_-; the one-exit rule) and s_B = -1 (the jump is the difference, i.e. "Im g = half the jump" holds with two
exits). J's absolute size (column 6) is printed but NOT gated.

## Data
- New (after seal): tl2/run_series_off.py (parent-pinned engine, unmodified; TL2's one-line horizon patch) at
  (9/10, +1/50), K = 40, dps 130, N_extra 30 -> tl5/coeffs/ser_a090_d1o50_K40.json; precision reference K = 24, dps 170
  -> tl5/coeffs/ref_a090_d1o50_K24_d170.json. Seeds from theory2/kerr_off_a090.json (key "1/50" present). The engine
  already converged at +-1/50 to K = 10 inside TL3 (series residual 7.9e-52), so no seed probe was needed.
- Existing, pinned: tl3/runs/Xp.jsonl (m = 8, 9, 10, 12 records), tl3/runs/W5.jsonl and tl2/coeffs/ser_a090_d1o5_K40.json
  (calibration; hashes hard-coded in verdict_tl5.py DEFAULT), theory2/PREDICTION2.json.
- Provenance (VOID if broken; tl5/verdict_tl5.py check_series, tl3_point): K = 40 with 41 real coefficients; reference
  K = 24 with 25; a, delta fields equal 9/10, 1/50 to 1e-40; resid <= 1e-5 (sanity, TL2 B1); c_0, c_1 equal PREDICTION2
  g0, g1 to 1e-25, 1e-20 (wrong-branch guard); max_{k<=24} |c_k/c_k(ref) - 1| <= 1e-60; both logs show "memcap: exit 0";
  TL3 records completed, a = 9/10, delta = 1/50, both settings converged, nodesR = nodesS = 0; TL3 file hash as pinned.
  verdict.json records the sha256 of the new series and reference.

## Instrument (tl5/lateral_tl5.py; uses no predicted value)
Per m and setting: Borel-Leroy B(z) = sum_{k=K0..40} c_k z^(k-K0)/Gamma(k + bL); [L/M] Pade; upper lateral sum along the
ray arg t = +0.3 (head c_0..c_{K0-1} summed directly); J = Im of it (= half the jump for a real series). Fixed grid of 36
settings: bL in {-1/2, -3/2, +1/2} x K0 in {2, 4, 6, 8} x M in {n/2 - 1, n/2, n/2 + 1} (n = 40 - K0). dps 80;
quadrature breakpoints at fixed multiples of m. Failed settings (exception, or non-finite J / Re: F4) are counted,
never dropped silently. No Froissart-doublet removal (F3 option; not validated on the hybrids, so not used).
Pole census (F3, information only, lateral_tl5.pole_census): per setting, the smallest positive real Pade pole and the
number of off-axis poles inside the sector, written to verdict.json. The referee found spurious in-sector poles (24-34
over 36 settings) and real poles below A_- (3.34-3.53, and 0.988 / 1.483 in two bL = +1/2 settings) on the hybrids:
these are the per-setting outliers; the median + IQR gate tolerates them at m = 8-10 and the census records them.

## Pass/fail (tl5/verdict_tl5.py)
- Order: anchored line "SEAL BAR-TL5 <id>" (full line) in LOG.md and tl5/tl5_sha256.txt checks; else VOID with
  files_read = 0. Then TL3 hash, provenance, the calibration guard, then the readings. Any exception anywhere -> VOID
  verdict.json with the traceback (F4).
- Calibration guard (VOID if it fails): on the settled delta = 1/5 series vs TL3 W5, median over settings of
  ||Im g|/J - 1| <= 1e-5 at m = 20, 24, 28 (selftest B1: 6.6e-9, 2.9e-9, 3.0e-9), with >= 24 settings succeeding.
- Per gating m in {8, 9, 10}: s per setting; SUPPORTED if >= 24 of 36 settings succeed and IQR(s) <= 0.8. Class (F2):
  if the median J <= 0 -> "negJ" (wrong sign; its own reading); else by the median s: sum [0.5, 1.5]; single
  [-0.5, 0.5); difference [-1.5, -0.5); other = anything else.
- m = 12 is scored for information only (s trend, F8); it never gates.
- PASS (HOLD) = no VOID, >= 2 supported gating m, all of them in class "sum", and the pooled median (all settings at
  the supported m) in [0.5, 1.5].

## Readings fixed in advance
- **PASS**: J/|Im g| = coth(m dA/2) at m = 8-10 to the instrument's resolution: the Borel jump of the K = 40 series
  carries the second exponential with weight +1 while the exact width carries -1. First finite-m check of the same-sign
  A_+ term in the Kerr-Proca jump (local Bessel multiplier). It does not locate A_+ (F8).
- **FAILED (sum-rule wrong: single exponential)**: all supported m read s_B ~ 0: the jump carries only A_-, against
  RESULT2's two-singularity, same-sign structure.
- **FAILED (sum-rule wrong: difference instead of sum)**: s_B in [-1.5, -0.5): the jump equals the width; against the
  same-sign Stokes constants.
- **FAILED (sum-rule wrong: other)**: s_B outside every band (above 1.5 or below -1.5): e.g. an extra real-axis jump, an
  F(tau) factor, or an instrument failure that the gates did not catch. Not read as evidence for any alternative.
- **FAILED (sum-rule wrong: Borel jump of the wrong sign)**: median J <= 0 at all supported m (would give s ~ -17; F2).
- **FAILED (no supported answer)**: fewer than 2 supported gating m, per-m classes disagree, or pooled median out of band
  while per-m in band. Instrument-level: nothing for or against the rule (LESSONS 1). This is a LIVE outcome: on the
  referee's 1 - 5/m variant the hybrid IQRs reach 0.88 at m = 10, and a true "difference" is the most exposed (see the
  asymmetric-support note above).
- **VOID**: order, pins, TL3 hash, provenance, precision control, calibration guard, or a scorer exception. Missing
  TL3 gating m -> FAILED (coverage).

## Controls, null, selftest (tl5/selftest_tl5.py -> tl5/selftest_tl5.out; fresh process)
Final run on the final code, fresh process (tl5/selftest_tl5.out): **SELFTEST PASS 39/39** (plus 4 information lines).
Earlier record: tl5/dev/selftest_tl5_run1.out (35/35, pre-referee plants); tl5/dev/selftest_H_matched.out (the F1 run).

| check | want | got |
|---|---|---|
| A1 synthetic +1/50 series, two real singularities s = +1 (known weights), angular + inner-zero pairs at table constants, sector 1 - 6.5/m + 16/m^2 | PASS | PASS, s_B 1.0 |
| A2 same, s = 0 (single exponential) | FAILED single | yes, s_B -3e-7 |
| A3 same, s = -1 (difference instead of sum) | FAILED difference | yes, s_B -1.0 |
| A4 c_0 off 1e-10 / A5 reference off 1e-50 / A6 delta field / A7 TL3 hash / A8 log without exit 0 / A9 nodes = 1 | VOID each | 6/6 |
| A10 width side planted as the SUM (ratio 1) | FAILED (not PASS) | FAILED difference, s_B -1.0 |
| A12 scorer exception (unparsable coefficient) (F4) | VOID with traceback in verdict.json | yes |
| A12b that traceback carries no user home path (privacy; redacted to <home>) | no "Users" | yes |
| A11 (info) pair constant x100 on the synthetic series | - | PASS, s_B 1.0: the clean synthetic family is too kind; H is the realistic control |
| B1 real-data calibration (delta = 1/5 series vs TL3 W5) | pass, A1 PASS | median R-1: 6.6e-9, 2.9e-9, 3.0e-9 at m = 20, 24, 28 |
| B2 calibration width corrupted by 1e-3 | VOID | yes (median R-1 = 1e-3) |
| C1-C4 bogus id / unanchored seal / absent seal / pins missing | VOID, files_read = 0 | 4/4 |
| D1-D12 stubs: support rules and every decide() branch | each its branch | 12/12 |
| D13-D17 (F2) s ~ -3 and s ~ -17 -> other; class bounds at -1.5 / -1.51 / 1.51; median J < 0 -> negJ -> "wrong sign" | each | 5/5 |
| H Xp share-matched hybrid s = +1 / 0 / -1 | PASS / single / difference | 3/3 (F1 table above) |
| H Xm share-matched hybrid (info) | - | readable at m = 8, 9; m = 10 unsupported (F1 table above) |
| F1 A1 re-scored in a fresh process at default dps | PASS | PASS |

## Nulls and what they can see
- The difference plant (A3, H s = -1) is the null for "sum": same data, same width, only the Borel weight flipped; it must
  read "difference instead of sum". The single plant (A2, H s = 0) is the null for "the A_+ term is in the series at all".
- A10 plants the WIDTH side wrong (width = sum): the scorer must not call that a pass.
- The real-data calibration at delta = 1/5 is a positive control in a different physical setting (A_+ invisible,
  q < 1e-22, the ratio must be 1), not a symmetry image of the test point.
- What no control here can exclude (F8): a foreign real-axis jump of size ~q W_- in the sector. Only the s-trend in m
  (printed) and RESULT2's statement that none exists below ~2A_- speak to it.

## Ceiling
- Share-matched hybrids (the realistic control): median s_B within about 0.2 of the planted value at m = 8-10 (worst:
  s = +1 at m = 10 reads 0.83; s = 0 reads -0.15), IQR <= 0.27. With a 1 - 5/m sector (referee) IQRs double and s = -1
  at m = 10 becomes unsupported. So: s_B to about +-0.2-0.4, J to roughly 3-5%.
- Hybrids carry the background's own threshold jump, removed by per-setting differencing (the referee checked median and
  per-setting subtraction agree); the real run has no such term.
- Real-data calibration reaches 7e-8 only where the real singularity dominates the series (delta = 1/5).
- m >= 12 at +1/50 is not readable at K = 40 on the first-pass hybrids (IQR ~3); it is printed, not gated.
- delta = -1/50 (superradiant side): unreadable on the threshold-background hybrids (IQR 2-13,
  tl5/dev/feas_hybrid2_m1o50.out) but readable at m = 8, 9 on the share-matched hybrids (table above). The background
  match decides it; not part of this bar. A later arm would need its own K = 40 run (~100 min).

## Guards (LESSONS.md)
1. Every reading branch, incl. "no supported answer" and the wrong-sign branch, is explicit in decide(); stubs D1-D17 cover
   each; the referee's 1 - 5/m variant and the Xm info lines exercise unsupported m with real-shaped data.
2. Borel zeros: the measurable is a lateral integral, not a pole location, so a leaked zero changes nothing unless it lies
   in the sector with a large residue; the bL x K0 x M grid (bL moves zeros, not branch points) plus the IQR gate is the
   zero/Froissart guard; the pole census (F3) records what sits in the sector; the calibration on real data checks the
   chain end to end.
3. Blind statistic (LESSONS 3; F7): tl5/blind_stat_tl5.py prints ONLY the relative IQR of J over the 36 settings at m = 8,
   IQR(J)/|median J| - blind to |Im g| and to the centre. Pre-registered maximum 0.089: the s-gate IQR_MAX = 0.8 at
   m = 8 mapped by dJ/J = q ds/(1+q) (referee map: 8.9% at m = 8, 5.6% at m = 10). The share-matched hybrids read
   0.027-0.034 at m = 8. It must run before scoring, by a seat that does not see J's centre or Im g. If it is above 0.089
   the bar is expected to read "no supported answer" at m = 8; no tolerance is changed on this information.
4. Precision ordering: verdict_tl5._main sets mp.dps = 140 before building any mpf from a string, and again before every
   TL3 g string is parsed (F5); lateral_all and pole_census set their own dps first; the selftest re-scores plant A1 in
   a fresh process at default dps (F1 check). JSON is written from strings only (no default=str).

## Honesty record
- This build seat read WHERE-ELSE.md, RESULT2, PREDICTION2, BAR-TL2/TL2a/TL3, borel_v2.py, LESSONS, LOG, the TL5
  pre-seal referee report and its scratch outputs. It saw settled data: the TL2a delta = 1/5 series (calibration, and a
  look at c_k against the pair form), the TL1 threshold coefficients (hybrid background; their 1/k behaviour was printed
  in tl5/dev/look_pair.py), and the TL3 W5 and Xp record structure (W5 Im g used for calibration; Xp's Im g at m = 8 was
  visible in a structure print, digits not used for any design choice; the Xp width is TL3's sealed, settled output and
  is an input, not a prediction). The 1/m^2 = +16 sector shape comes from the referee's reading of TL3 Xp |Im g|/LO.
- No coefficient at delta = +-1/50 beyond K = 10 (TL3's seed series, not opened) has been computed. The design choices
  (m window, 36-setting grid, IQR 0.8, bands) were fixed on hybrid and synthetic plants.
- tl5/dev/selftest_H_matched.out is the F1 run itself; it ends "SELFTEST FAIL 3/6" because its Xm expectations were
  written BEFORE the run ("no supported answer"), and the share-matched Xm hybrids turned out readable at m = 8, 9. The Xm
  lines were then made information-only (Xm is not an arm of this bar). No Xp expectation or gate was changed after it.
- The theory (RESULT2) is the TL2 seat's; this bar adds no prediction beyond the algebra J/|Im g| = (1 + q)/(1 - q).
- Prior art (from the where-else pass, not re-gated here): Im E = half the Borel discontinuity is classical for one exit
  (Bender-Wu; UNVERIFIED in this pass); the two-exit thermal sum/difference form for a Kerr cloud: OPEN floor (GATE-TL3 (f)).
  Neighbour to OPEN in the prior-art gate (F10; ABSTRACT only, via the referee): arXiv 2503.17245 (exact WKB for QNMs;
  "logarithmic spirals of Stokes curves and branch cuts arising at the horizon").
- Not a full gate: a prior-art scout should search "lateral Borel sum" + "quasi-bound"/"superradiant" + "detailed balance"
  before release.

## Run (after seal; ONE heavy job, sequential; another lane's ~2 h run is live - start only when there is room)
    bash tl5/make_pins_tl5.sh          # BEFORE sealing (refuses if the series file exists)
    # seal, then:
    py -3.11 <MEMCAP> 4 py -3.11 tl2/run_series_off.py 9 10 1 50 24 170 30 tl5/coeffs/ref_a090_d1o50_K24_d170.json > tl5/coeffs/ref_a090_d1o50_K24_d170.log 2>&1
    py -3.11 <MEMCAP> 6 py -3.11 tl2/run_series_off.py 9 10 1 50 40 130 30 tl5/coeffs/ser_a090_d1o50_K40.json > tl5/coeffs/ser_a090_d1o50_K40.log 2>&1
    # blind seat: py -3.11 <MEMCAP> 3 py -3.11 tl5/blind_stat_tl5.py tl5/coeffs/ser_a090_d1o50_K40.json
    bash tl5/run_tl5.sh <seal id>       # scorer, about 5 min
Runtime estimate: reference ~10 min (TL2a's at delta = 1/5: 572 s), K = 40 ~95-100 min (TL2a's: 5758 s, 0.15 GB peak).
memcap writes "memcap: exit 0" to stdout; with the redirection above it lands in the log (as in TL2).

## Referee fix map (referee/REFEREE_TL5_PRESEAL.md)
F1 share-matched hybrids + 1 - 6.5/m + 16/m^2 sector: selftest_tl5.py A1C/A2C, real_part, W, section_H; gates above.
F2 bounded classes + wrong-sign branch: verdict_tl5.py classify, reading_at_m, decide; stubs D13-D17.
F3 pole census (info): lateral_tl5.py pole_census; verdict.json "pole_census_info"; no doublet removal.
F4 exception -> VOID with traceback; non-finite J fails the setting: verdict_tl5.py main/_main; lateral_tl5.py lateral_all;
   plant A12.
F5 dps before the TL3 parse: verdict_tl5.py _main loop. F6 dev evidence pinned: make_pins_tl5.sh (32 files).
F7 blind statistic: tl5/blind_stat_tl5.py. F8 claim as coth + s trend: this file, verdict "s_median_trend_by_m".
F9 pred_tl5.py:2 cites RESULT2:119. F10 header, ceiling wording, 2503.17245.

## Seal fields
formula_ref: theory2/RESULT2.md:89-93; theory2/RESULT2.md:115-119; theory2/PREDICTION2.json:9-14; tl5/pred_tl5.py:1-34; tl5/verdict_tl5.py:95-138; tl5/verdict_tl5.py:270
depends_on: 0461469ddc c4455c8370 781866276d
calibrated_on: settled real data tl2/coeffs/ser_a090_d1o5_K40.json + tl3/runs/W5.jsonl (instrument accuracy, tl5/dev/calib_w5.py -> tl5/dev/calib_w5.out); share-matched hybrid plants on coeffs/ser_a090_K40_d130.json (tl5/dev/selftest_H_matched.out; first pass tl5/dev/feas_hybrid2_p1o50.out, feas_hybrid2_m1o50.out); synthetic plants from PREDICTION2 table values (tl5/selftest_tl5.py); all tl5/dev files pinned
null_not_symmetry: the difference plant (s = -1) and single plant (s = 0) change the answer with the same width and the same instrument; the delta = 1/5 calibration is a different physical setting (A_+ invisible, ratio must be 1); none is a symmetry image of the test point
target_form: per gating m in {8, 9, 10}: one dimensionless weight s_B (median over 36 settings) vs +1, band [0.5, 1.5]; alternatives 0 (single) and -1 (difference); equivalently J/|Im g| vs coth(m dA/2) = 1.28694, 1.21433, 1.16140
parameters: m = 8, 9, 10 gating (three values; the window where K = 40 resolves the A_+ weight on share-matched hybrids), m = 12 information; delta = +1/50 only - fixed: -1/50 readability depends on the background match (not this bar), larger |delta| makes q < 1e-3 at readable m; a = 9/10 fixed (TL3's Xp data exist only there); instrument grid bL {-1/2,-3/2,1/2} x K0 {2,4,6,8} x M {n/2-1,n/2,n/2+1}, theta 0.3, dps 80; MIN_OK 24, IQR_MAX 0.8, bands sum [0.5, 1.5], single [-0.5, 0.5), difference [-1.5, -0.5); calibration tol 1e-5 at m 20, 24, 28; precision control 1e-60; blind statistic max 0.089
toy_model: synthetic two-real-singularity series with known weights (S_-, s S_+ at A_-, A_+, spacing 0.259, sector 1 - 6.5/m + 16/m^2) plus angular and inner-zero pairs at table constants (selftest A); share-matched hybrid plants on real threshold Kerr coefficients (selftest H)
ceiling: first finite-m check of the same-sign A_+ in the Kerr-Proca jump (local Bessel multiplier), not new mathematics; s_B to about +-0.2-0.4 (J to ~3-5%) at m = 8-10 on share-matched hybrids; "no supported answer" live (IQR 0.88 at m = 10 on the 1 - 5/m variant; asymmetric against s = -1); does not locate A_+; real-data instrument accuracy 7e-8 only where the real singularity dominates (delta = 1/5)
instruments: tl5/tl5_sha256.txt; tl5/make_pins_tl5.sh; tl5/run_tl5.sh; tl5/verdict_tl5.py; tl5/lateral_tl5.py; tl5/selftest_tl5.py; tl5/selftest_tl5.out; tl5/blind_stat_tl5.py; tl5/pred_tl5.py; tl2/run_series_off.py; <ENGINE-LANE>/splus/blind_c5/rs_engine.py
