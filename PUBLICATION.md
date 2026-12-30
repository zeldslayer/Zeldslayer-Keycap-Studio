# GH01–GH07: public import

Authorized project name: Zeldslayer Keycap Studio. Visibility: public. Original material under MIT. This is an allowlisted subset, not a replacement for the private cumulative archive.

Source ZIP SHA-256: `2490e08ed33f63c5952ee624766496d492261a5a17072f4971a3f944d3a7445a`. All 228 entries in its original manifest were checked before import. `ci/baseline.sha256` covers only the exact original files selected for the public tree. It is intentionally not the private full-archive manifest.

Published: original geometric Python engine, all ordinary and diagnostic tests, benchmark programs and three historical v2.7 Linux benchmark tables, historical runtime pins, synthetic calibration SVGs, selected original specification/Wayfinder/audit documents and Unicode repertoire. Historical wording is retained (including prior naming and references to excluded files).

Excluded: third-party GMK reference images and their source inventory, typography directory (font-derived outlines, images and related material), private handoff/history/logs including local paths, example exports, archive/manifests for private files, environment files and caches. No commercial font binaries, assets of uncertain redistribution rights, tokens or credentials are intended for publication. The full source archive remains separate.

Historical evidence: 292 ordinary tests and 13 diagnostic tests passed on Linux per archived candidate log; the user's Windows console in the prior conversation reported two passes of 292 and 13, clean pip check, and matching 29 non-timing benchmark cases. This latter report is historical user-provided evidence, not a fresh execution and no raw Windows transcript is included in this archive. GitHub runner validation remains pending until actual runs complete.

The current-stable lane uses the latest stable Python 3.15 patch selected by setup-python and latest compatible stable releases of Shapely, NumPy, defusedxml and pytest. It records versions and pip freeze. The original pinned requirements remain unchanged. The benchmark comparison is exact for all non-timing columns; differences are reported rather than waived. Source code and prior tests are unchanged. No new geometric functionality, GUI, production export, final certification or independent external audit.

GH08 / 4B.2b.5g.1 remains pending until review of actual CI results.

CI infrastructure correction: the original Ubuntu 26.04 runner lacks Python 3.13.5 in setup-python; historical Linux uses Ubuntu 24.04 to preserve the exact interpreter, while current Linux continues to use ubuntu-latest. No historical version is silently substituted.
