# Ruthenium Sans 1.000 · QA

Tests run on 24 December 2026 with Fontspector 1.9.3 and the googlefonts profile. The two families of binaries were tested separately with network checks enabled. No checks were excluded by ID.

| Input | Pass | Info | Skip | Warn | Fail | Fatal | Error |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [Variable TTF](qa/variable.json) | 134 | 14 | 61 | 3 | 0 | 0 | 0 |
| [Five static TTFs](qa/static.json) | 498 | 59 | 310 | 25 | 0 | 0 | 0 |

The linked JSON files contain the summaries and warning details. Skipped checks do not count as passes. Google runs its own checks on the catalog package during review.

## Open findings

- The project uses the provisional vendor ID `RUTH`. It is unregistered. Confirm availability and register an identifier with Microsoft if appropriate.
- The variable font interpolates linearly. No custom axis mapping is intended, so there is no `avar` table.
- Some code points fall outside the inferred API subsets. Review the final serving subsets with Google Fonts during packaging. All characters are included in the downloadable fonts.
- Static overlap removal introduces short segments, collinear points and near-alignment warnings. Inspect the entries in the static report before preparing a new release. The intended catalog binary is the variable TTF.

## Additional tests

All seven font files passed OpenType Sanitizer 9.2.0. The variable TTF and WOFF2 were each shaped at 17 weight positions from 300 through 700 in steps of 25. HarfBuzz tests cover Turkish precomposed and decomposed text, four distinct I forms, Catalan middle dot, soft-dotted letters, kerning, tabular figures and slashed zero. The static fonts use the same checks at their own weights.

Each binary maps 410 Unicode characters and has 429 glyphs. The [GF Latin Core Unicode list](https://github.com/googlefonts/glyphsets/blob/main/data/results/nam/GF_Latin_Core.nam) matched glyphsets 1.1.3 and all 319 code points are present. A second build reproduced the same checksums for all fonts and UFOZ masters. The reference environment was Linux x86-64 with Python 3.12.

Run from the repository root after building. Install [Fontspector](https://github.com/fonttools/fontspector/releases/tag/fontspector-v1.9.3) separately.

```sh
python sources/check.py
fontspector -p googlefonts --full-lists fonts/variable/*.ttf
fontspector -p googlefonts --full-lists fonts/ttf/rutheniumsans/*.ttf
sha256sum -c documentation/SHA256SUMS
```

The checksums refer to this release. When intentionally updating the design, regenerate them after reviewing the changes. Review screen rendering on target devices and seek independent type-design feedback before submission.
