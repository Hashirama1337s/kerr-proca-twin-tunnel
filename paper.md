# The twin tunnel: the width of a Proca cloud on Kerr is a difference of two tunnelling exponentials spaced by the Hawking temperature

**For the S = +1 massive-vector (Proca) quasi-bound mode of a Kerr black hole with spin a = 0.9, at large azimuthal number m near the superradiant threshold, the width is the difference of two tunnelling exponentials with the same constant and opposite sign, whose actions are predicted to differ by exactly the horizon Boltzmann exponent $`|\omega - m\Omega_H|/T_H`$ (measured: within 1.63e-4), predicted uniformly on both sides of threshold and tested at δ = ±1/50 (mΔA ≥ 2.07; the linear crossover was not sampled). We measured this at finite m (high precision, not certified), replicated it with a blind second solver, and converted it to the physical growth and decay rate.**

Moki & Julio · 2026 · v1.0.1

## In plain words

A spinning black hole can hold a cloud of a hypothetical very light particle, a "dark photon", the way an atom holds
an electron. The cloud is not perfectly trapped. Between the cloud and the hole sits a barrier, and the cloud leaks
through it. If the cloud's waves turn more slowly than the hole spins, the leak runs backwards: the cloud robs the hole
of spin and grows. Exactly at the threshold between the two, nothing flows.

We asked how big the leak is when the cloud is large (many wave crests around the hole, m large) and close to the
threshold. The answer has a simple shape. The leak is one tunnelling factor minus a second, weaker one. The second
path is the same tunnel plus one extra loop around the horizon, and that loop costs exactly a Boltzmann factor at the
black hole's Hawking temperature. Absorption minus re-emission, as for a hot body in equilibrium, but read off a
purely classical wave equation. The same constant multiplies both terms, with opposite signs, and the formula runs
smoothly through the threshold where the leak changes sign.

The thermal factor itself is known (Section 5). What we add is this two-tunnel form for the vector cloud at large m,
with its absolute constant, checked at finite m (the constant to about five digits, the weight of the second term to
about three), plus a series check at $`A_-`$ and, at one detuning, a ratio test consistent with a second singularity
at $`A_+`$ (Sections 3.1 and 3.5).

## 1. Setting

Kerr black hole of mass M = 1 and spin a = 9/10: horizon radius $`r_+ = 1.4358899`$, horizon angular velocity
$`\Omega_H = 0.3133945`$, surface gravity $`\kappa_H = 0.1517839`$, Hawking temperature
$`T_H = \kappa_H/2\pi = 0.02415716`$. The field is a Proca field of mass $`\mu`$, separated with the
Frolov-Krtouš-Kubizňák-Santos ansatz [FKKS]; we follow the S = +1 polarisation and the fundamental (node-free) mode.

We work at **fixed real frequency** $`\omega = m\Omega_H(1+\delta)`$ and let the mass ratio $`g = \mu/m`$ be complex.
Its imaginary part is the width in this proxy. The physical problem (real mass, complex frequency) is treated in
Section 3.4. The sign convention: $`\delta < 0`$ is the superradiant side (growth), $`\delta > 0`$ the decaying side.

## 2. The law

The large-m (WKB) theory gives two tunnelling actions: $`A_-(\delta)`$ through the barrier to the turning point that
splits off the horizon, and $`A_+ = A_- + 4\pi|\varpi|`$, the same path with one extra loop around the horizon's
regular singular point, where $`\varpi = (w - \Omega_H)/(2\kappa_H)`$ and $`w = \omega/m`$. The prediction is

```math
\mathrm{Im}\, g = \mathrm{sgn}(\delta)\, C'(\delta)\, m^{-1/2} \left[ e^{-m A_-(\delta)} - e^{-m A_+(\delta)} \right] \left(1 + O(1/m)\right),
```

```math
m\,(A_+ - A_-) = \frac{2\pi m \Omega_H |\delta|}{\kappa_H} = \frac{|\omega - m\Omega_H|}{T_H}.
```

The constant is a closed expression in leading-order quantities and one quadrature,

```math
C' = \frac{1 + \nu_0^2 r_0^2}{2 g_0 r_0^2}\, \frac{p_0\, \kappa_w^{3/2}\, e^{2J}}{\sqrt{\pi}},
```

with $`g_0, \nu_0, r_0`$ the leading-order mass ratio, angular eigenvalue and well radius, $`\kappa_w`$ the well
curvature, $`p_0`$ a normalisation factor at the well, and $`J`$ a regularised barrier integral. Equivalently
$`\mathrm{Im}\,g = \mathrm{sgn}(\delta)\, 2C' m^{-1/2} e^{-m A_{an}} \sinh(2\pi m|\varpi|)`$ with
$`A_{an} = (A_- + A_+)/2`$. All predicted numbers are in `data/theory2/PREDICTION2.json`; they were sealed before any
finite-m solve.

The bracket is absorption minus stimulated re-emission at the horizon. The horizon's local exponents are
$`\mp iK(r_+)/(r_+ - r_-)`$ with $`K(r_+)/(r_+ - r_-) = (\omega - m\Omega_H)/(4\pi T_H)`$, so one loop around the
horizon changes the modulus of a local solution by $`e^{\pm|\omega - m\Omega_H|/2T_H}`$ (half the Boltzmann exponent
on the wave); the full factor $`e^{-|\omega - m\Omega_H|/T_H}`$ multiplies the tunnelling probability (squared
amplitude), equivalently the ratio of the two branches' monodromies. So the spacing is close to forced by the horizon; the
content of the law is that the second term has weight exactly -1 relative to the first and that $`C'`$ is the
absolute constant on both sides of threshold. The law is predicted uniform through threshold; for
$`m\Delta A \ll 1`$ the bracket becomes linear, $`e^{-mA_-}(1 - e^{-m\Delta A}) \approx m\Delta A\, e^{-mA_-}`$, which is
the linear prefactor of [AD]. Our tests sample $`m\Delta A \ge 2.07`$ only; that crossover was not sampled.

One identity of our own (derived, not taken from a source) shows the same horizon factor inside the exact
small-coupling (Detweiler-type) rates: with $`P = (am - 2Mr_+\omega)/(r_+ - r_-)`$ one has
$`2P = (m\Omega_H - \omega)/\kappa_H`$, and
$`2P\prod_{k=1}^{l}(k^2 + 4P^2) = |\Gamma(l+1+2iP)|^2 \sinh(2\pi P)/\pi`$ with
$`\sinh(2\pi P) = \sinh[\pi(m\Omega_H - \omega)/\kappa_H]`$.

## 3. Results

Every number in this section is printed by `scripts/headline.py` from the shipped result files into
`data/headline.json`. Each test was pre-registered (sealed) before its data existed; the records are in `data/`.

### 3.1 The series knows the barrier (TL2)

The real-frequency mass ratio has a divergent 1/m series, $`g = \sum_k c_k(\delta) m^{-k}`$. Off threshold on the
decaying side its large-order growth is set by the nearest Borel singularity, predicted at $`A_-(\delta)`$ with exponent
$`\beta = -1/2`$ (sealed band ±0.4) and large-order constant (Stokes constant under the standard dispersion relation)
$`S_- = C'\sqrt{A_-}/\pi`$. From 41 coefficients at two settings:

| setting | predicted $`A_-`$ | measured location | relative distance | exponent (Borel / ratio method) | constant ratio M (Richardson-3) |
|---|---|---|---|---|---|
| a = 0.9, δ = 1/4 | 0.372127981775 | 0.372167163253 | 1.053e-4 | -0.47426 / -0.51001, -0.49499 | 1.0000195 |
| a = 0.95, δ = 3/20 | 0.572790923372 | 0.572896752489 | 1.848e-4 | -0.46168 / -0.49699, -0.4863 | 1.0000299 |

The predicted Stokes constant at a = 0.9, δ = 1/4 is $`S_- = 9.02818\times 10^{-7}`$. Here M is the measured
constant divided by the predicted one. The location offset of about 1e-4 was identified as an instrument systematic
of the Borel chain (POST HOC; internal referee note, not shipped): it survives a shift of the data and a subtraction of
the predicted tail unchanged. The series alone could not see $`A_+`$. A complex pair of singularities is farther away
than $`A_+`$ ($`|A_t|`$ = 4.028 against $`A_+`$ = 3.615 at δ = 1/4; 4.868 against 3.964 at δ = 1/50), but its
constant is vastly larger ($`|S_t|`$ = 3987.3996 against $`S_-`$ = 2.01212208288e-7 at δ = 1/50), so it dominates the
coefficients. The second exponential therefore needed a direct solve. TL2 rests on these two points: its sealed third,
out-of-sample point (a = 0.9, δ = 1/5) gave no supported answer (TL2a, Section 4).

### 3.2 The width at finite m: two exponentials, weight -1 (TL3)

We solved the radial and angular equations directly at finite m (no series): the radial equation is integrated from
the horizon with the ingoing exponent and matched by a Wronskian, the angular constant is re-solved at every complex
mass, and the root is found by a complex secant started from real seeds. None of $`C'`$, $`A_+`$ or the spacing
enters the solve. The normalised width is $`Q(m) = \mathrm{sgn}(\delta)\,\mathrm{Im}\,g\; m^{1/2} e^{m A_-}/C'`$,
predicted to be $`(1 - e^{-m\,\Delta A})(1 + O(1/m))`$. The fits are conditional, not free: s and $`a_0`$ come from
$`\log Q = \log(1 + e^{-m\Delta A}(s + t/m)) + \sum_j b_j m^{-j}`$ with $`A_\pm`$ fixed at the prediction (and a t/m
term in the $`A_+`$ sector), $`a_0 = e^{b_0}`$; ΔA is fitted with s = -1 imposed. So the weight is conditional on the
Hawking spacing and the spacing on the weight; only a later, unsealed joint scan frees both. The sealed pass bands were
s in [-1.3, -0.7], $`a_0`$ in [0.97, 1.03] and ΔA within 5%; the spreads below are measured across fit variants, not
sealed thresholds:

| arm | δ | m values | role | s (sealed band [-1.3, -0.7]) | fit-variant spread of s | $`a_0`$ (sealed band [0.97, 1.03]) | fit-variant spread of $`a_0`$ | ΔA fit / pred. (sealed: within 5%) | relative |
|---|---|---|---|---|---|---|---|---|---|
| Xp | +1/50 | 8 to 48 (15) | sealed | -0.999991 | 8.22e-4 | 0.99999959 | 2.09e-5 | 0.25950545 / 0.2594631 | 1.63e-4 |
| Xm | -1/50 | 8 to 48 (15) | sealed | -0.999992 | 7.23e-4 | 0.99999974 | 1.82e-5 | 0.25950232 / 0.2594631 | 1.51e-4 |
| W5 | +1/5 | 20 to 48 (10) | sealed, thin barrier | - | - | 0.99999919 | 9.58e-6 | - | - |
| Y | +1/20 | 6 to 32 (12) | information | -1.0006 | 0.016 | 0.99999835 | 5.38e-5 | 0.64561599 / 0.6486577 | -4.69e-3 |
| W4 | +1/4 | 56 to 128 (10) | information | - | - | 0.99999992 | 2.03e-6 | - | - |

The honest precision is the spread, not the distance of the median from the prediction. On the two arms that straddle
the threshold, all three readings pass their sealed bands by wide margins; measured fit-variant spreads put the weight
at -1 within 8.22e-4 (given the Hawking spacing), the constant at $`C'`$ within 2.09e-5, and the spacing (given
weight -1) within 1.63e-4 of the Hawking value. In the predicted constants, $`A_-`$ is
3.7044005299 (Xp) and 4.06212297057 (Xm), $`C'`$ is 3.2843e-7 (Xp) and 2.4121e-7 (Xm), and $`\Delta A = 0.2594631`$ on both.
At m = 8 the second exponential is 0.1255 times the first; by m = 48 it is 3.901e-6 times the first, so the small-m points carry the
twin term.

![What is left of log Q after its smooth part, against the weight -1 and +1 twin curves](figures/twin_tunnel.svg)

*Figure 1.* Both detunings (blue circles: δ = +1/50, orange squares: δ = -1/50; they lie on top of each other). Left: log Q
minus its smooth 1/m part, the part taken from the TL3 fit with the twin weight left free (all 15 m, J = 4; this fit
variant reads s = -0.9992 and -0.9993); solid: the predicted twin term $`\log(1 - e^{-m\Delta A})`$ (weight -1),
dashed: $`\log(1 + e^{-m\Delta A})`$ (weight +1), dotted: one exponential (weight 0). The left panel shows the size and
sign of the term; the right panel is the test: the rms residual of the best fit of log Q with the weight fixed at -1, 0
or +1, each with its own smooth part. Weight -1 leaves 1.8e-7 and 1.6e-7; one exponential leaves 2.5e-4, about
1.4e3 and 1.6e3 times more, and weight +1 leaves 5.5e-4.

### 3.3 Blind replica (TL3B)

A second seat, blind to the first solver's code and numbers, solved the same mode with a different formulation (a
Leaver-type continued fraction for the radial and angular equations). At four points (δ = -1/50 with m = 12, 20, 32 and
δ = +1/50 with m = 16) the two imaginary parts agree to at most 2.25e-43 relative; the sealed bar was 1e-20. The blind
seat recorded one trap for anyone repeating this: a single-row continued-fraction condition has a pole next to each
tunnelling-suppressed root, so the pivot product must be used.

### 3.4 The physical rate (TL4, amended as TL4a)

Nature fixes the mass and lets the frequency be complex. To first order in the tiny width,

```math
\mathrm{Im}\,\omega = -\frac{m\,\mathrm{Im}\,g}{G'(m)}\left(1 + O\!\left((m A_w \mathrm{Im}\,g)^2\right)\right), \qquad G'(m) = \sum_k c_k'(w)\, m^{-k},
```

so the ratio to the leading form, $`R(m) = 1 + d_1/m + \dots`$ with $`d_1 = -c_1'/c_0'`$, is predicted from the real
series alone. We solved the physical problem directly with the blind seat's continued fraction at the real masses of
the TL3 modes. Measured against predicted R, the deviation runs from 2.73e-6 (δ = +1/50, m = 8) down to 4.93e-13
(δ = -1/50, m = 32), inside the sealed tolerance (ten times the series truncation) at all ten points; the sign is
growth below threshold and decay above. The fitted $`r_0`$ medians are 1.000526696 and 1.000531232; the fitted 1/m
coefficients are 1.0449593 and 1.2100253 against predicted $`d_1`$ = 1.076549 and 1.241549 (δ = -1/50, +1/50).
These two fit readings sit at the ceiling the sealed bar measured for the same fits on the exact predicted curve
(about 5e-4 in $`r_0`$ and 0.03 in the 1/m coefficient, `data/tl4/BAR-TL4.md`); the point-by-point deviation above
(P2) is the decisive reading.

The first scoring of this test (TL4) was VOID: the scorer built a 60-digit constant before raising its working
precision, so a provenance guard compared a 15-digit value with a 1e-25 tolerance on the first arm. The amendment
(TL4a) set the precision first and changed nothing else; it was written after the run but before any value of that arm
was seen, and it required the other arm to reproduce its original PASS, which it did.

![Physical-rate deviation against tolerance](figures/physical_rate.svg)

*Figure 2.* Deviation of the directly solved physical rate from the rate converted from the width, at m = 8 to 32 on
both sides of threshold (log scale). Dotted lines: the sealed tolerance at each m.

**Erratum to our theory notes.** The derivation printed "dg0/dw = 1.2818766 at threshold" (field
`dg0_dw_at_threshold` in `data/theory2/PREDICTION2.json`). That number is the secant slope between δ = -1/50 and
δ = +1/50, not the slope at threshold. The conversion needs the local slope $`c_0'(\delta)`$: 1.2615773852 at
δ = -1/50 and 1.3034241691 at δ = +1/50 (`data/tl4/PREDICTION_TL4.json`), which differ from the secant by about 1.6% (1.61% and 1.65%).
TL4 used the local slopes; the secant was used only as a planted wrong answer, which fails.

### 3.5 The jump-to-width ratio matches $`\coth(m\Delta A/2)`$ at m = 8-10 (TL5)

In the width the two exponentials subtract; in the jump J between the two lateral Borel sums of the real-frequency
1/m series they should add, $`J \propto e^{-mA_-} + s_B\, e^{-mA_+}`$ with $`s_B = +1`$. Equivalently
$`J/|\mathrm{Im}\,g| = \coth(m\,\Delta A/2)`$. At a = 0.9, δ = +1/50 we took the series to K = 40, formed the jump at
36 instrument settings per m, and read $`s_B`$ against the exact TL3 width at the same m:

| m | role | median $`s_B`$ (pred. +1) | IQR of $`s_B`$ | $`\lvert\mathrm{Im}\,g\rvert/J`$ (median) | $`\tanh(m\Delta A/2)`$ | reading |
|---|---|---|---|---|---|---|
| 8 | sealed | 0.8532 | 0.219 | 0.78996272 | 0.77703855 | supported, sum |
| 9 | sealed | 1.02 | 0.177 | 0.82204893 | 0.82349607 | supported, sum |
| 10 | sealed | 1.177 | 0.702 | 0.85059425 | 0.86103046 | supported, sum |
| 12 | information | 2.447 | 2.97 | 0.86181576 | 0.91489701 | unsupported (IQR above the sealed 0.8) |

The pooled median over the supported points is 1.018; the sealed verdict is PASS (ledger HOLD). This is a modest
supporting result, with four caveats. The readout cannot locate $`A_+`$ on its own: it tests the coth ratio given
$`A_+ - A_- = 4\pi|\varpi|`$. The scatter at m = 10 is wide. It covers one spin and one detuning only. The instrument
was validated on share-matched hybrid controls (synthetic series built from settled data), and that dependence is
disclosed in the sealed bar (`data/tl5/BAR-TL5.md`). On those controls the bar calibrated a downward drift of the
medians with m (about 0.1-0.17 per unit m), so a true $`s_B = +1`$ was expected to read about 0.8-1.0, and it named the
trend in m as the only handle on a foreign jump at another location. The real data drift upward instead (0.8532, 1.02,
1.177, then 2.447 at the unsupported m = 12), and m = 10 lies above that expected window. This is within the scatter
of the jump itself (relative IQR of J at m = 10: 0.04818), but it is the reading to watch.

## 4. Scorecard

Every sealed test in this line, including the failures (`SCORECARD.md`, written from the lab ledger):

- **TL1 FAILED** as sealed (P1 failed at both spins); post-verdict reading: no stable answer. At exact threshold the
  series' Borel singularity was predicted at the full barrier, but it is tiny against a complex pair, and spurious
  zeros leaked through the instrument.
- **TL2 HOLD.** Location, exponent and absolute constant of the off-threshold Borel singularity (Section 3.1).
- **TL2a FAILED.** It scored TL2's sealed third, out-of-sample point (a = 0.9, δ = 1/5) with the parent's code,
  together with the dose-response check; that point gave no supported answer (instrument level). TL2 therefore rests
  on two points.
- **TL3 HOLD.** The finite-m width (Section 3.2). Corrected after the referee round: precision is the spread.
- **TL3B HOLD.** Blind replica (Section 3.3).
- **TL4 VOID, TL4a HOLD.** Physical rate (Section 3.4).
- **TL5 HOLD.** The jump-to-width ratio matches the coth prediction at m = 8, 9, 10; m = 12 unsupported (Section 3.5).

## 5. What is known and what is new (Fairness)

Known, and not claimed here:
- The horizon detailed-balance factor. Kerr absorption carries $`\sinh[(\omega - m\Omega_H)/2T_H]`$ and is negative in
  the superradiant regime [BHSS, eq. (1.2)]; the emission rate divides the absorption cross-section by
  $`e^{(\omega - m\Omega)/T_H} - 1`$ [MS, Sec. 2.9]. Amplification as the classical counterpart of stimulated emission,
  by Einstein's A and B argument, is reviewed in [BS]. The tunnelling
  probability $`e^{-\beta_{Kerr}(\omega - \Omega_H J)}`$ from the horizon pole is in [VAD, eqs. (2.84)-(2.85)]. The
  origin of both is older: [BM] (as reported in [BS]) and [DR] (as reported in [VAD]). The same sinh also sits inside
  the exact small-coupling rates (our identity, Section 2).
- The sinh form of a quasi-bound width at large angular number for the **massive scalar** at fixed mass, with the sign
  flip exactly at superradiant onset [EGS, eq. (6b)]. That sinh already is two exponentials split by the Boltzmann
  exponent; the two-term structure is not ours.
- Single-exponential WKB widths for heavy fields: Zouros and Eardley [ZE, Sec. IV, eq. (41)] (scalar, superradiant side
  only; one exponential times a normalisation integral, no horizon factor, no temperature); the linear prefactor
  $`(m\Omega_H - \omega)e^{-2I}`$ [AD, eq. (25)] and its near-extremal analogue [Hod, eq. (52)]; Hod's eq. (50) also
  carries a subleading factor $`[1 + e^{-2\pi(k-\delta)}]`$, which we have not compared with our form.
- Large-order growth of a metastable-state series encoding the tunnelling action and Stokes constant is a classical
  mechanism [Mariño].
- The Proca separation and spectra [FKKS], [Dolan]; our solver reproduces Dolan's tabulated value as a control.

New, as far as our dated search found (arXiv, Zenodo and web, 2026-12-08):
- For the Proca field with the mass growing in proportion to m, the large-m width as two WKB actions with weight -1
  and one absolute constant $`C'`$, predicted uniform through threshold and checked at finite m on both sides
  (δ = ±1/50). A recent quasi-bound WKB study states that its method does
  not describe the transition from decay to growth [KSZ].
- The off-threshold Borel singularity of the Proca 1/m series at $`A_-`$, with exponent -1/2 and absolute Stokes
  constant (Section 3.1), and, at one detuning, the sum form of its lateral jump against the difference form of the
  width (Section 3.5).

## 6. Limits and method

- **One spin, one mode.** a = 0.9 for the width (TL2 also uses a = 0.95), S = +1 fundamental mode only, m from 6 to 128.
- **High precision, not certified.** Every number comes from multiple-precision floating-point arithmetic, with two
  numerical settings and a blind second formulation; there are no interval enclosures and no proof of the law.
- **The law is derived by WKB**, with one named assumption: no extra factor that depends on the detuning beyond
  $`C'`$. At the tested points the data show no such factor at the 1e-5 level; that is evidence, not proof. The
  sealed reading of TL3 does not separate s = -1 from the alternative $`-\sqrt{A_+/A_-}`$ (-1.0344 on the decaying arm, -1.0314 on the growing arm); a later
  look separates them by more than 40 spreads, but that reading was not sealed.
- **The width is measured at real frequency** (complex mass). The physical rate was tested on two arms, m = 8 to 32.
- **Seal timing in TL2** (internal referee note, not shipped). The TL2 seal was written 8 s after the last
  coefficient run finished; the predictions are attested earlier by a pre-seal referee report that quotes them. File
  times are not cryptographic.
- **Uniformity.** Tested at δ = ±1/50 only, where $`m\Delta A \ge 2.07`$; the linear crossover near threshold was not
  sampled, and the exact-threshold test (TL1) failed.
- **Method.** The derivation, the solvers, the sealed tests and the referee rounds were done by the authors with AI
  assistance; results were checked by hostile internal referee rounds and one blind second implementation, and are
  not yet reviewed by a human expert.

## 7. How we would attack the next level

The next open question is whether the picture holds beyond the one mode: other polarisations (S = -1, 0) and the
scalar, where s = -1 is expected on horizon grounds but the constant should change. The engine it reuses: the TL2
series and Borel instrument, the TL3 finite-m solver with its branch guards, the TL3B continued fraction as the blind
check, the TL4 conversion and the TL5 lateral-jump readout. The first test is S = -1 at a = 0.9, δ = -1/50, three
values of m, with the constant predicted first by a separate theory seat. On the series side, the sum rule of
Section 3.5 needs more detunings and larger m, where the present readout loses support (m = 12).

## Open doors

- **The series jump at more detunings and larger m.** At one detuning and m = 8 to 10 the jump of the divergent series
  carries the twin exponential with weight +1 while the width carries -1; at m = 12 our readout lost support. Does the
  coth ratio hold across detunings and as m grows, and can the jump locate the second action on its own? *Status:*
  open as far as our dated search found (2026-12-08; arXiv, Zenodo, web; Borel structure of Kerr quasi-bound series).
  *Start here:* `data/tl5/verdict.json`, `data/tl5/coeffs/` and `data/tl3/runs/*.jsonl`. *Ceiling:* a finite-m identity
  tying the Hawking temperature to how a divergent series fails.
- **Other polarisations of the same cloud.** Is the weight -1 universal across S = -1, 0 and the scalar, while the
  constant changes? *Status:* UNTESTED observation from this work (not yet searched: no dated prior-art search for this question). *Start here:* the constant formula in Section 2 and the scorer
  `scripts/tl3/width_fit.py`. *Ceiling:* a closed-form polarisation ratio for vector clouds.
- **Joining the scalar large-l result to this regime.** The scalar sinh law of [EGS] holds at fixed mass and large
  angular number; ours holds with the mass growing with m. Does one formula cover both, overtones included? *Status:*
  open as far as our dated search found (2026-12-08; citers of [EGS]). *Start here:* Section 2 and [EGS, eq. (6b)].
  *Ceiling:* one uniform large-m width law with a published endpoint as a control.
- **Two horizons, two temperatures.** On a black hole in de Sitter space there are two horizons; is the width a sum
  of two absorb-minus-re-emit pairs, one per horizon? *Status:* UNTESTED observation from this work (not yet searched: no dated prior-art search for this
  question). *Start here:* the horizon-loop argument of Section 2. *Ceiling:* a growth criterion for clouds in an
  expanding universe.

## References

- [AD] A. Arvanitaki, S. Dubovsky, "Exploring the string axiverse with precision black hole physics", arXiv:1004.3558, eq. (25) and App. A.
- [BM] J. D. Bekenstein, A. Meisels, "Einstein A and B coefficients for a black hole", Phys. Rev. D 15, 2775 (1977), doi:10.1103/PhysRevD.15.2775. Not opened by us; as reported in [BS].
- [BHSS] I. Bredberg, T. Hartman, W. Song, A. Strominger, "Black hole superradiance from Kerr/CFT", arXiv:0907.3477, eq. (1.2).
- [BS] J. D. Bekenstein, M. Schiffer, "The many faces of superradiance", arXiv:gr-qc/9803033.
- [Dolan] S. R. Dolan, "Instability of the Proca field on Kerr spacetime", arXiv:1806.01604.
- [DR] T. Damour, R. Ruffini, "Black-hole evaporation in the Klein-Sauter-Heisenberg-Euler formalism", Phys. Rev. D 14, 332 (1976), doi:10.1103/PhysRevD.14.332. Not opened by us; as reported in [VAD].
- [EGS] F. C. Eperon, B. Ganchev, J. E. Santos, "Weak cosmic censorship conjecture meets its fate", arXiv:1906.11257, eq. (6b).
- [FKKS] V. P. Frolov, P. Krtouš, D. Kubizňák, J. E. Santos, "Massive vector fields in rotating black-hole spacetimes: separability and quasinormal modes", arXiv:1804.00030.
- [Hod] S. Hod, "Analytic treatment of the system of a Kerr-Newman black hole and a charged massive scalar field", arXiv:1609.07146, eq. (52).
- [KSZ] R. A. Konoplya, Z. Stuchlík, A. Zhidenko, "WKB approximation for quasi-bound states and trapped modes", arXiv:2609.10880.
- [Mariño] M. Mariño, "Lectures on non-perturbative effects in large N gauge theories, matrix models and strings", arXiv:1206.6272.
- [MS] J. Maldacena, A. Strominger, "Universal low-energy dynamics for rotating black holes", arXiv:hep-th/9702015, Sec. 2.9.
- [VAD] L. Vanzo, G. Acquaviva, R. Di Criscienzo, "Tunnelling methods and Hawking's radiation: achievements and prospects", arXiv:1106.4153, Sec. 2.6.1.
- [ZE] T. J. M. Zouros, D. M. Eardley, "Instabilities of massive scalar perturbations of a rotating black hole", Ann. Phys. 118, 139 (1979), doi:10.1016/0003-4916(79)90237-9, Sec. IV.
