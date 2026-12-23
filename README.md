# The twin tunnel: how fast a dark-photon cloud leaks into a spinning black hole

**A cloud of dark photons around a spinning black hole leaks through two tunnels, not one. The second is weaker by the hole's Hawking-temperature factor, and it subtracts from the first. Measured at one spin to high precision, not proved: the gap matches the Hawking value to 0.02%.**

![The twin tunnel: A dark-photon cloud leaks into a black hole, minus a weaker tunnel back. 0.02% match, to the hole's Hawking factor, at spin 0.9.](brand/header.svg)

[![DOI 10.5281/zenodo.24983124](brand/doi.svg)](https://doi.org/10.5281/zenodo.24983124) ![Licence: text and data CC BY 4.0, code MIT](brand/licence.svg) [![Moki & Julio lab map](brand/lab.svg)](https://github.com/Hashirama1337s)

Moki & Julio · 2026 · v1.0.1

**Read** [paper.md](paper.md) · **PDF** [paper.pdf](paper.pdf) · **DOI** [10.5281/zenodo.24983124](https://doi.org/10.5281/zenodo.24983124)

## In plain words

**The question.** A spinning black hole can hold a cloud of a hypothetical very light particle, a "dark photon", the
way an atom holds an electron. The cloud is not perfectly trapped: it leaks through a barrier into the hole. If the
cloud's waves turn more slowly than the hole spins, the leak runs backwards and the cloud steals spin and grows.
Exactly at the threshold between the two, nothing flows. So: how fast does a big cloud leak, or grow, near that
threshold?

**The analogy.** Think of a revolving door into a warm shop. People are pushed in from the street, but the warm shop
also pushes some of them back out through the same door. What you count at the door is *in minus out*, and how many
come back out is set by how warm the shop is. A black hole behaves like that warm shop: its warmth is its Hawking
temperature. The leak is one tunnel into the hole (in) minus the same tunnel taken with one extra lap around the
horizon (out), and that extra lap costs exactly the hole's temperature factor. Walk with the door faster than it turns
and more goes in; slower, and more comes out: that is the threshold where the cloud flips from leaking to growing.

**The surprise.** The textbook answer for heavy clouds is a single tunnelling factor (Zouros and Eardley, 1979). The
full answer is two factors with equal and opposite weight, and the gap between them is a *thermal* number, the Hawking
factor, appearing in a purely classical wave calculation with no quantum physics put in.

**What nobody knew.** The thermal factor itself is classical physics of horizons, and for the simpler scalar cloud the
two-term form was found in 2019 (Eperon, Ganchev and Santos). For the vector cloud (the dark photon) at large m, the
two-tunnel law with its absolute constant, holding on both sides of the threshold, had not been written down or
measured, as far as our dated search found.

**Where we are.** We wrote the law and its pass bands down and sealed them before computing anything, then measured at
spin 0.9 on both sides of the threshold (high precision, not certified). The second tunnel's weight came out at -1 (to
about three digits), the constant at the predicted value (to about five), and the gap at the Hawking value to 0.02%.
A blind second solver, written separately, agreed to better than one part in 10^42, and the result converts to the
physical growth and decay rate. The misses stay on the record: the test exactly at the threshold gave no stable
answer, a third series point gave no answer, and one test was voided by a bug in our own scoring script, then redone.
It is one spin and two tested points, not a proof.

**Why it matters.** Clouds like this are one of the ways astronomers search for new light particles: a cloud that grows
spins a black hole down and hums in gravitational waves. Those searches need the growth rate right through the
threshold, and here it comes as one closed formula with a thermal fingerprint you can read off the horizon.

**Magic-trick line.** A black hole's temperature, a quantum idea, shows up as the exact gap between two classical
tunnels, and the second tunnel subtracts with weight -1.

**Ceiling line.** One spin, one mode, two tested points; the crossover right at threshold and the other polarisations
are open. If you want to build on this: rerun `scripts/reproduce.py`, then point the finite-m solver at a second spin.

![What is left of log Q after its smooth part, against the weight -1 and +1 twin curves](figures/twin_tunnel.svg)

*Both detunings (blue circles: δ = +1/50, orange squares: δ = -1/50; they lie on top of each other). Left: log Q
minus its smooth 1/m part, the part taken from the TL3 fit with the twin weight left free (all 15 m, J = 4; this fit
variant reads s = -0.9992 and -0.9993); solid: the predicted twin term $`\log(1 - e^{-m\Delta A})`$ (weight -1),
dashed: $`\log(1 + e^{-m\Delta A})`$ (weight +1), dotted: one exponential (weight 0). The left panel shows the size and
sign of the term; the right panel is the test: the rms residual of the best fit of log Q with the weight fixed at -1, 0
or +1, each with its own smooth part. Weight -1 leaves 1.8e-7 and 1.6e-7; one exponential leaves 2.5e-4, about
1.4e3 and 1.6e3 times more, and weight +1 leaves 5.5e-4.*

## The result

**In one paragraph.** A cloud of dark photons around a spinning black hole leaks through two tunnels, not one: the second, one extra lap around the horizon, is predicted to be weaker by exactly the black hole's Hawking-temperature factor and to subtract from the first. Sealed before computing and measured at spin 0.9 on both sides of the threshold where the cloud flips from leaking to growing (high precision, not certified), the second tunnel's weight came out at -1 and the gap matched the Hawking value to 0.02%; a blind second solver agrees.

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
  assistance, checked by strict internal referee rounds and one blind second implementation; not yet reviewed by a
  human expert.

## Scorecard

![Scorecard: of eight sealed tests, five held, two failed and one was void](SCORECARD.svg)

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

## How we would take the next step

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

- [schrodinger-newton-ripples-unstable](https://github.com/Hashirama1337s/schrodinger-newton-ripples-unstable): a blob held by its own gravity is unstable as soon as it has ripples
- [large-d-gregory-laflamme](https://github.com/Hashirama1337s/large-d-gregory-laflamme): black-hole instability masses from a large-dimension series
- [certified-page-time](https://github.com/Hashirama1337s/certified-page-time): certified Page evaporation constants of a Schwarzschild black hole
- All projects: [the Moki & Julio lab map](https://github.com/Hashirama1337s)

## How to cite

Moki & Julio (2026). The twin tunnel: the width of a Proca cloud on Kerr is a difference of two tunnelling
exponentials spaced by the Hawking temperature. Version 1.0.1 (adds paper.pdf, CITATION.cff, a redrawn Figure 1 and full reference titles; no claim changed). DOI: [10.5281/zenodo.24983124](https://doi.org/10.5281/zenodo.24983124) (all versions; v1.0.1 is 10.5281/zenodo.24983827, v1.0 is 10.5281/zenodo.24983125).

## License

Text, data and figures: CC BY 4.0 (LICENSE). Code: MIT (LICENSE-CODE).
