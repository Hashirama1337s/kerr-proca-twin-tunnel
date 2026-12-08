# PATCHES: lab paths in the shipped copies

## In plain words
A few lab files name lab folders (a project root in the scorers, folder names in the test records). Each shipped copy has those folder names replaced by placeholders from one fixed table, `tools/path_patch.json`, applied in the order below. The substitution is exactly reversible: `tools/check_pins.py` restores each patched file in memory and checks that the restored bytes have the lab sha256 (`tools/pins.json`). `scripts/reproduce.py` replaces `<LAB>` in the scorers by its own work folder before running them. Nothing was redacted in this release.

## Substitution table (applied in this order; restored in reverse order)

| Entry | Placeholder | What the original names |
|---|---|---|
| R1 | `<LAB>` | lab project folder of this lane (33 characters) |
| R2 | `<BLIND>` | folder of the blind second implementation (29 characters) |
| R3 | `<MEMCAP>` | the lab's memory-cap launcher (38 characters) |
| R4 | `<ENGINE-LANE>` | earlier lab lane holding the series engine (19 characters) |
| R5 | `<MENU>` | lab menu folder name prefix (21 characters) |

## Patched files

| File | Pinned | Original sha256 | Patched sha256 | Entries (count) |
|---|---|---|---|---|
| data/tl1/BAR-TL1.md | yes | `46e2cb817729bd1a4730fad5fcc98a0207008502dea4b91d2bb860b9277d7254` | `7ce180a40ff90fc04cdbcbe5ee1ff9568da8ef22ccf462633ad1d9975b76fde4` | R4: 4, R5: 2 |
| data/tl2/BAR-TL2.md | yes | `bd3af75c8c1c3aa3b80c2d825d766504d55e046d83b70433b9108c09de016697` | `0703064cbb1b8e8bc43886d8eb34d75de8177c1f001534c179f8ec71f16ea808` | R3: 2, R4: 1 |
| data/tl3b/BAR-TL3B.md | yes | `be034b2e64156153891afcc4841cb49e41296964c22163408e6f26cd409927ff` | `a84e9939dfd458693855709cda3613588c758df9ec6e2d536825223a2462f166` | R2: 1 |
| data/tl4/BAR-TL4.md | yes | `8dd7a6445e6ff56fa591efa268218495d617bfede4974eb66424d4f8aafde3db` | `651d5fb94ceb062e1979f975f7b5216dcd5d4ef4a0a01243860b59a1b3b2f8ae` | R2: 2, R4: 1 |
| data/tl5/BAR-TL5.md | yes | `74823e4dcef39d32d5fbe04101e5b49c932375e8eed2a23e6408311e9a383bda` | `ba2858231a72a065e7b49c28274cf6d86343c3de28f4177bb2d4671a9c61cf84` | R3: 3, R4: 1 |
| scripts/tl3/verdict_tl3.py | yes | `83ac546d63e4fa611887f34429730412238d83bd491d4fd6066742e32bcd917f` | `c8d85c03e9f29c1388167257187c6fd49d0408311c647479f97e6df4a2c28f96` | R1: 1 |
| scripts/tl3b/compare_tl3b.py | yes | `1987646a7d197984e8d5f29d5d08331179644dc2dac7f925861e265735284bfd` | `f2f21b9d26e826af185ad01c7b80a3e6dd51e3d8c61004a6afa5bf28208ac711` | R1: 1 |
| scripts/tl4/verdict_tl4.py | yes | `b3067059ab172f57768ce989c50ab431d17c1f5226676d36a40eeea43047d2e3` | `249dcd9c04e43874856147d1a85c6281c4f17b3fe9d6eec8aaf51fbdb3430a60` | R1: 1 |
| scripts/tl5/verdict_tl5.py | yes | `b40ff05714969b0e626ebf9bc6c1c50f94bbc3aab081c0b9072c80af00e98e08` | `9278ade4193de46b18ee16c59d845e84defe8e55daba047bf7191ef23d6684e5` | R1: 1 |
