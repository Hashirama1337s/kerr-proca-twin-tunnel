# The twin tunnel: how fast a dark-photon cloud leaks into a spinning black hole

**For the S = +1 massive-vector (Proca) quasi-bound mode of a Kerr black hole with spin a = 0.9, at large azimuthal number m near the superradiant threshold, the width is the difference of two tunnelling exponentials with the same constant and opposite sign, whose actions are predicted to differ by exactly the horizon Boltzmann exponent $`|\omega - m\Omega_H|/T_H`$ (measured: within 1.63e-4), predicted uniformly on both sides of threshold and tested at δ = ±1/50 (mΔA ≥ 2.07; the linear crossover was not sampled). We measured this at finite m (high precision, not certified), replicated it with a blind second solver, and converted it to the physical growth and decay rate.**

[![DOI 10.5281/zenodo.24983124](brand/doi.svg)](https://doi.org/10.5281/zenodo.24983124) ![Licence: text and data CC BY 4.0, code MIT](brand/licence.svg) [![Moki & Julio lab map](brand/lab.svg)](https://github.com/Hashirama1337s)

Moki & Julio · 2026 · v1.0.1

**Read** [paper.md](paper.md) · **PDF** [paper.pdf](paper.pdf) · **DOI** [10.5281/zenodo.24983124](https://doi.org/10.5281/zenodo.24983124)

## In plain words

A spinning black hole can hold a cloud of a hypothetical very light particle, a "dark photon", the way an atom holds
an electron. The cloud leaks through a barrier into the hole. If the cloud's waves turn more slowly than the hole
spins, the leak runs backwards: the cloud steals spin and grows. Exactly at the threshold, nothing flows.

How big is the leak for a large cloud near that threshold? It is one tunnelling factor minus a second, weaker one.
The second path is the same tunnel with one extra loop around the horizon, and that loop costs exactly a Boltzmann
factor at the black hole's Hawking temperature: absorption minus re-emission, like a hot body in balance, read off a
classical wave equation. Both terms carry the same constant with opposite signs, and the formula runs straight through
the threshold where the leak changes sign.

The thermal factor itself is known, and for a scalar cloud the two-term sinh form is known too. What is new here is
the two-tunnel form for the vector cloud at large m, with its absolute constant, checked at finite m (the constant to
about five digits, the weight of the second term to about three), plus a series check at A_- and, at one detuning, a
ratio test consistent with a second singularity at A_+.

![What is left of log Q after its smooth part, against the weight -1 and +1 twin curves](figures/twin_tunnel.svg)

*Both detunings (blue circles: δ = +1/50, orange squares: δ = -1/50; they lie on top of each other). Left: log Q
minus its smooth 1/m part, the part taken from the TL3 fit with the twin weight left free (all 15 m, J = 4; this fit
variant reads s = -0.9992 and -0.9993); solid: the predicted twin term $`\log(1 - e^{-m\Delta A})`$ (weight -1),
dashed: $`\log(1 + e^{-m\Delta A})`$ (weight +1), dotted: one exponential (weight 0). The left panel shows the size and
sign of the term; the right panel is the test: the rms residual of the best fit of log Q with the weight fixed at -1, 0
or +1, each with its own smooth part. Weight -1 leaves 1.8e-7 and 1.6e-7; one exponential leaves 2.5e-4, about
1.4e3 and 1.6e3 times more, and weight +1 leaves 5.5e-4.*

## The result

At fixed real frequency $`\omega = m\Omega_H(1+\delta)`$ the mass ratio $`g = \mu/m`$ of the ingoing mode is complex, and

```math
\mathrm{Im}\, g = \mathrm{sgn}(\delta)\, C'\, m^{-1/2} \left[ e^{-m A_-} - e^{-m A_+} \right] \left(1 + O(1/m)\right), \qquad m\,(A_+ - A_-) = \frac{|\omega - m\Omega_H|}{T_H}.
```

What was measured (a = 0.9, T_H = 0.02415716; every number is printed by `scripts/headline.py` from `data/`):

TL3 fits are conditional: s and a0 are fitted with A_± fixed at the prediction (plus a t/m term in the A_+ sector);
ΔA is fitted with s = -1 imposed. Spreads are measured across fit variants; the sealed pass bands are given beside them.

| test | what | result |
|---|---|---|
| TL3, δ = +1/50 and -1/50, m = 8 to 48 | weight s of the second exponential (predicted -1; sealed band [-1.3, -0.7]) | -0.999991 and -0.999992, fit-variant spreads 8.22e-4 and 7.23e-4 |
| same | absolute constant a0 (predicted 1, in units of C'; sealed band [0.97, 1.03]) | 0.99999959 and 0.99999974, fit-variant spreads 2.09e-5 and 1.82e-5 |
| same | spacing ΔA (predicted 0.2594631, the Hawking value; sealed: within 5%) | relative offsets 1.63e-4 and 1.51e-4 |
| TL3B | blind continued-fraction solver, 4 points | agrees to at most 2.25e-43 relative (bar 1e-20) |
| TL4a | physical rate Im ω, m = 8 to 32, both sides | matches the converted width with its predicted 1/m term; deviations 4.93e-13 to 2.73e-6, all inside tolerance |
| TL5, δ = +1/50, m = 8, 9, 10 | jump-to-width ratio against coth(mΔA/2): twin weight s_B in the series jump (predicted +1, a sum where the width has a difference) | medians 0.8532, 1.02, 1.177 (IQR 0.219, 0.177, 0.702), all supported; m = 12 (information only) unsupported at 2.447. Tests the coth ratio given the Hawking spacing; it cannot locate A_+ on its own; one spin, one detuning; validated on hybrid controls, whose calibration expected a downward drift (true +1 reading 0.8-1.0) while the data drift upward, m = 10 above that window but within the jump's scatter |
| TL2 | Borel singularity of the 1/m series at A_- (a = 0.9 and 0.95) | location within 1.053e-4 and 1.848e-4; exponent near -1/2; constant ratio 1.0000195 and 1.0000299. Two points; the sealed third point gave no supported answer (TL2a) |

## Limits

- One spin (a = 0.9; TL2 also a = 0.95), one mode (S = +1, fundamental), m from 6 to 128.
- High precision, not certified: multiple-precision arithmetic, two numerical settings and a blind second formulation;
  no interval enclosures and no proof of the law. The law is derived by WKB with one named assumption (no extra
  detuning-dependent factor), which the data support at the 1e-5 level on the tested points.
- The spacing is close to forced by the horizon's local exponents; the new content is the weight -1 and the absolute
  constant. s = -1 against the alternative $`-\sqrt{A_+/A_-}`$ was separated only in an unsealed later look.
- Uniformity through threshold is predicted, but tested only at δ = ±1/50 (mΔA ≥ 2.07); the linear crossover was not
  sampled, and the exact-threshold test (TL1) failed.
- The width is measured at real frequency; the physical rate was tested on two arms, m = 8 to 32.
- An erratum to our own theory notes: a slope printed "at threshold" (1.2818766) is the secant between δ = ±1/50; the
  physical rate uses the local slope (paper, Section 3.4).
- Method: the derivation, the solvers, the sealed tests and the referee rounds were done by the authors with AI
  assistance, checked by hostile internal referee rounds and one blind second implementation; not yet reviewed by a
  human expert.

## Scorecard

Every pre-registered test in this line, failures included, is in [SCORECARD.md](SCORECARD.md): TL1 FAILED (as sealed; post-verdict
reading: no stable answer at exact threshold), TL2 HOLD, TL2a FAILED (its sealed third point gave no supported answer), TL3 HOLD, TL3B HOLD, TL4 VOID (scorer
precision bug), TL4a HOLD, TL5 HOLD (series jump, m = 8 to 10; m = 12 unsupported). The sealed records are in `data/` and the ledger lines in `data/LEDGER-EXCERPT.md`.

## Reproduce

See [REPRODUCE.md](REPRODUCE.md): `python scripts/reproduce.py` re-scores every sealed test from the shipped data in a
fresh folder and compares each output with the shipped one (a few minutes, Python 3.11 + mpmath + matplotlib).

## Fairness

The horizon detailed-balance factor is classical: Bekenstein-Meisels 1977 and Damour-Ruffini 1976 (as reported in the
reviews by Bekenstein-Schiffer and Vanzo-Acquaviva-Di Criscienzo), Maldacena-Strominger 1997 and
Bredberg-Hartman-Song-Strominger 2009. The same sinh sits inside the exact small-coupling rates (an identity we state
in the paper, Section 2). The sinh form of a large-angular-number width for the massive scalar is due to Eperon,
Ganchev and Santos (2019), and that sinh already is two exponentials split by the Boltzmann exponent. What is ours: the
Proca field with the mass growing in proportion to m, the WKB-action form, the sampled points on both sides, and C'. Zouros and Eardley (1979) gave the single
tunnelling exponential for heavy scalar clouds on the growing side; Arvanitaki-Dubovsky and Hod added the linear
prefactor. Full citations and locators are in [paper.md](paper.md), Section 5, and [CITED-WORKS.tsv](CITED-WORKS.tsv).

## How we would attack the next level

The next question is whether the picture holds beyond one mode: the other polarisations (S = -1, 0) and the scalar,
where the weight -1 is expected on horizon grounds but the constant should change. It reuses the series and Borel
instrument (TL2), the finite-m solver and its blind check (TL3, TL3B), the rate conversion (TL4) and the lateral-jump
readout (TL5). The first test: S = -1 at a = 0.9, δ = -1/50, three values of m, constant predicted first. On the
series side, the sum rule needs more detunings and larger m, where the present readout loses support (m = 12).

## Open doors

- **The series jump at more detunings and larger m.** At one detuning and m = 8 to 10 the jump of the divergent series
  carries the twin exponential with weight +1 while the width carries -1; at m = 12 our readout lost support. Does the
  coth ratio hold across detunings and as m grows, and can the jump locate the second action on its own? *Status:*
  open as far as our dated search found (2026-12-08; arXiv, Zenodo, web; Borel structure of Kerr quasi-bound series).
  *Start here:* `data/tl5/verdict.json`, `data/tl5/coeffs/` and `data/tl3/runs/*.jsonl`. *Ceiling:* a finite-m identity
  tying the Hawking temperature to how a divergent series fails.
- **Other polarisations of the same cloud.** Is the weight -1 universal across S = -1, 0 and the scalar, while the
  constant changes? *Status:* UNTESTED observation from this work (not yet searched: no dated prior-art search for this question). *Start here:* the constant formula in paper Section 2 and the
  fit `scripts/tl3/width_fit.py`. *Ceiling:* a closed-form polarisation ratio for vector clouds.
- **Joining the scalar large-l result to this regime.** The scalar sinh law of Eperon, Ganchev and Santos holds at
  fixed mass and large angular number; ours holds with the mass growing with m. Does one formula cover both, overtones
  included? *Status:* open as far as our dated search found (2026-12-08; citers of that paper). *Start here:* paper
  Section 2 and their eq. (6b). *Ceiling:* one uniform large-m width law with a published endpoint as a control.
- **Two horizons, two temperatures.** A black hole in de Sitter space has two horizons; is the width a sum of two
  absorb-minus-re-emit pairs, one per horizon? *Status:* UNTESTED observation from this work (not yet searched: no dated prior-art search for this
  question). *Start here:* the horizon-loop argument in paper Section 2. *Ceiling:* a growth criterion for clouds in
  an expanding universe.

## Related projects

- [large-d-gregory-laflamme](https://github.com/Hashirama1337s/large-d-gregory-laflamme): black-hole instability masses from a large-dimension series
- [certified-page-time](https://github.com/Hashirama1337s/certified-page-time): certified Page evaporation constants of a Schwarzschild black hole
- All projects: [the Moki & Julio lab map](https://github.com/Hashirama1337s)

## How to cite

Moki & Julio (2026). The twin tunnel: the width of a Proca cloud on Kerr is a difference of two tunnelling
exponentials spaced by the Hawking temperature. Version 1.0.1 (adds paper.pdf, CITATION.cff, a redrawn Figure 1 and full reference titles; no claim changed). DOI: [10.5281/zenodo.24983124](https://doi.org/10.5281/zenodo.24983124) (all versions; v1.0.1 is 10.5281/zenodo.24983827, v1.0 is 10.5281/zenodo.24983125).

## License

Text, data and figures: CC BY 4.0 (LICENSE). Code: MIT (LICENSE-CODE).
