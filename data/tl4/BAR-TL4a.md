# BAR-TL4a: amendment to BAR-TL4 (sealed 407ce7554d): precision-order fix in the c_0 provenance guard

## What happened
The sealed run finished; the sealed scorer read VERDICT VOID: Xm "VOID (prediction series c_0 != PREDICTION2 g0)",
Xp PASS. Cause (lead's diagnosis, from code only): verdict_tl4.py:229 builds g0 = mp.mpf(<PREDICTION2 string>) and only
then sets mp.mp.dps = 60 (line 230). For the first arm (Xm) the working precision was still mpmath's default 15 digits,
so g0 was truncated to ~15 digits and |c_0 - g0| (~1e-16) exceeded the 1e-25 guard. For Xp, dps was already 60.
This is the import-precision bug class logged in LESSONS.md (TL4 build, 2026-12-08), now in the scorer.
The pre-seal referee measured c_0 - g0 = 8.0e-32 (Xm) and -1.7e-31 (Xp) at full precision (REFEREE_TL4_PRESEAL.md),
both inside 1e-25.

## Amendment (one change, no threshold moved)
tl4/verdict_tl4a.py sets mp.mp.dps = 60 BEFORE calling the sealed verdict_tl4.main unchanged. Every guard, band,
reading and the provenance check are the parent's. The sealed run files tl4/runs/*.jsonl are re-scored as they are.
Outcome rule: the amendment's verdict replaces the parent's VOID only if the Xp arm reproduces its parent reading
(PASS) exactly; otherwise VOID (amendment broken).

## Honesty record
Written AFTER the run. The lead has seen: the run log (all 10 points converged, nodes 0), the parent's VOID line for
Xm and PASS for Xp. The lead has NOT seen any Xm Im omega value, ratio or fit reading.

## Seal fields
claim: the BAR-TL4 sealed readings, scored with the guard at its intended precision.
formula_ref: tl4/verdict_tl4.py:216-243; tl4/verdict_tl4a.py:1-25
depends_on: 407ce7554d
calibrated_on: 407ce7554d (all thresholds are the parent's; this amendment sets none)
null_not_symmetry: the parent's mutants and plants (selftest 36/36) are unchanged; Xp must reproduce its parent PASS
target_form: interval (parent's P1/P2 bands)
parameters: delta = -1/50, +1/50; m = 8, 12, 16, 24, 32; a = 9/10 fixed - parent's spin
instruments: tl4/verdict_tl4a.py; tl4/verdict_tl4.py
kill: VOID if Xp does not reproduce PASS; no tolerance changed.
deterministic, no RNG.
