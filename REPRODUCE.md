# REPRODUCE

## In plain words
Every number in README.md and paper.md comes from a result file in `data/`. The commands below re-score each sealed
test from its shipped run data in a fresh folder, rebuild the headline numbers and the figures, and compare each
output with the shipped file. Nothing here re-runs the long finite-m solves (hours); it re-runs the scoring and fits.

Requirements: Python 3.11, mpmath (1.3), matplotlib (3.x). Run from the repository root.

| step | command | what it reproduces | expected output | time |
|---|---|---|---|---|
| 0 | `python tools/check_pins.py` | every shipped lab file against its pin (path-patched copies restored in memory), the patch table, MANIFEST.sha256 | last line `check_pins: ALL MATCH` | seconds |
| 1 | `python scripts/headline.py` | `data/headline.json`: every number printed in the README and paper | the JSON, identical to the shipped one | under a second |
| 2 | `python figures/make_figures.py` | `figures/twin_tunnel.svg`, `figures/physical_rate.svg` | byte-identical SVGs | seconds |
| 3 | `python scripts/reproduce.py` | steps 0-2 plus TL2, TL3, TL3B, TL4a and TL5 re-scored from `data/` in `./work` | `MATCH` on every line, last line `ALL CHECKS PASS` | a few minutes |

`scripts/reproduce.py` compares JSON outputs by canonical content (`tools/canon.py`: sorted keys, run-time keys
removed) and SVGs byte for byte. Disclosed difference from the sealed runs: the scorers' own seal-provenance checks
(the lane-log seal line and the lab pin files, which list lab instruments not shipped here) are switched off for the
re-score; step 0 checks the shipped files against their pins instead. The scorers name their project root; the
shipped copies carry the placeholder `<LAB>` (PATCHES.md), which `reproduce.py` replaces by its work folder.

`paper.pdf` is typeset from `paper.md` by `python tools/make_pdf.py --katex <dir>/node_modules/katex` (needs
markdown-it-py, PyYAML, PyMuPDF, Node.js with KaTeX 0.16 and Chrome or Edge); `paper.md` is the reference text.

Not reproduced here: the finite-m solves that produced `data/tl3/runs/*.jsonl` and `data/tl4/runs/*.jsonl`, the
series coefficients in `data/tl2/coeffs/`, `data/tl5/coeffs/` and `data/coeffs/`, and the blind solver that produced
`data/tl3b/blind_tl3b.json`. Their outputs are shipped and pinned.
