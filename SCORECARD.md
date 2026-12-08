# Scorecard

| Test | Verdict | Measured | Sealed |
|---|---|---|---|
| TL1: bar-tl1.md, verdict_tl1.py, tl1_sha256.txt | 🔴 FAILED<br>⚠ corrected from FAILED: post-verdict referee: reading is 'no stable answer' (instrument-level), not 'answer away from A*' | BAR-TL1 (27e8ece00c) FAILED, scored as sealed (pins 22/22, provenance 6.97e-50 a | 2026-12-08 `27e8ece00c` |
| TL2: bar-tl2.md, verdict_tl2.py, tl2_sha256.txt | 🟢 HOLD | prim1 A_meas 0.3721672 vs A_- 0.3721280 (rel 1.05e-4), beta -0.474 (ratio -0.510 | 2026-12-08 `781866276d` |
| TL2a: bar-tl2a.md, verdict_tl2a.py | 🔴 FAILED | third point (9/10,1/5): FAILED (no supported answer, instrument-level): Borel ch | 2026-12-08 `c82aeac362` |
| TL3: bar-tl3.md, verdict_tl3.py, tl3_sha256.txt, width_fit.py | 🟢 HOLD<br>⚠ corrected from HOLD: post-verdict referee: HOLD with scope changes; headline precision is the spread, not the median | HOLD (high precision, not certified; a=9/10, S=+1 fundamental): s = -1 with spre | 2026-12-08 `0461469ddc` |
| TL3B: bar-tl3b.md, compare_tl3b.py, tl3b_sha256.txt | 🟢 HOLD | blind Leaver-type continued fraction (Dolan 1806.01604 eqs 11-12, 41; calibrated | 2026-12-08 `c4455c8370` |
| TL4: bar-tl4.md, verdict_tl4.py, tl4_sha256.txt, prediction_tl4.json | 🟠 VOID | scorer precision-order bug: verdict_tl4.py:229 parsed PREDICTION2 g0 at default  | 2026-12-08 `407ce7554d` |
| TL4a: bar-tl4a.md, verdict_tl4a.py | 🟢 HOLD | PASS both sides: physical Im omega (complex omega, real mass, TL3B continued fra | 2026-12-08 `4f9079cd4f` |
| TL5: bar-tl5.md, verdict_tl5.py, tl5_sha256.txt, prediction_tl5.json, lateral_tl5.py | 🟢 HOLD | PASS: Borel jump carries twin with s_B=+1; s_B medians 0.853/1.02/1.177 (IQR 0.2 | 2026-12-08 `41f1f14cf1` |

5 HOLD · 2 FAILED · 1 VOID · 0 open. Every row was sealed (hashed) before its run; FAILED rows are results, not deletions. Verify: `python lab.py verify`.
