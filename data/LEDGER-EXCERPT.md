# Ledger excerpt (verbatim SEAL / SETTLE / CORRECT lines of the lane log)

```
SEAL BAR-TL1 27e8ece00c
SETTLE BAR-TL1 27e8ece00c FAILED (P1 fails both spins; instrument unstable on the data: 4 and 3 self-consistent settings of 34; best clusters on the negative real axis; see tl1/verdict.json)
CORRECT BAR-TL1 27e8ece00c reading -> no stable answer (instrument-level; Borel zeros leaked through zero-rejection); referee/REFEREE_TL1_POST.md
SEAL BAR-TL2 781866276d
SETTLE BAR-TL2 781866276d HOLD (prim1 rel 1.05e-4, prim2 rel 1.85e-4; beta ~-1/2; M 1.0000+-3e-5 both; N1 not violated)
SEAL BAR-TL2a c82aeac362
CORRECT BAR-TL2 781866276d post-verdict referee: HOLD real (re-run byte-identical; 1% shift fails P3; subtracting predicted tail -> beta -3/2); POST HOC R5 M = 1 +- 1e-7; not circular. Scope: two points, one mode, decaying side.
SETTLE BAR-TL2a c82aeac362 FAILED (no supported answer; instrument-level; ratio reading agrees to 5e-4 but not gating). Parent HOLD unchanged.
SEAL BAR-TL3 0461469ddc
SETTLE BAR-TL3 0461469ddc HOLD (twin A_+ term seen: s=-0.99999 both sides, a0=1 to 4e-7, Hawking spacing to 1.6e-4)
CORRECT BAR-TL3 0461469ddc: headline precision = spreads (s 8e-4, a0 2e-5), not medians; scope: Im g at real omega; detailed-balance factor known (hep-th/9702015); new content = s=-1, a0=1 at large m. Blind Leaver-CF replica required before any release.
SEAL BAR-TL3B c4455c8370 (blind Leaver/spectral replica of TL3 Im g at 4 points, 1e-20)
SETTLE BAR-TL3B c4455c8370 HOLD (blind continued fraction agrees with TL3 Im g to ~1e-43 at 4 points). Blind trap noted: single-row CF condition has a pole near each tunnelling-suppressed root (use pivot product).
SEAL BAR-TL4 407ce7554d
SETTLE BAR-TL4 407ce7554d VOID (scorer precision-order bug in c_0 guard; Xp PASS; Xm unscored)
SEAL BAR-TL4a 4f9079cd4f
SETTLE BAR-TL4a 4f9079cd4f HOLD (physical rate = converted TL3 width with predicted 1/m term, both sides; P2 dev 2e-6..5e-13)
SEAL BAR-TL5 41f1f14cf1
2026-12-08 13:27 SETTLE BAR-TL5 41f1f14cf1 HOLD (s_B=+1 at m=8,9,10; m=12 unsupported, info only)
```
