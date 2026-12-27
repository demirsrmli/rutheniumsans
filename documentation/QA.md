# Ruthenium Sans 1.002 · QA

## Ordinal letters

[Compare 1.001 and 1.002](qa/ordinals.png) at the five named weights and at three text sizes in Light. The new drawings for ª º ᵃ ᵉ ᵒ ʳ ˢ ᵘ use heavier stems before scaling. The correction tapers toward Bold to keep the small openings in ᵃ and ᵉ clear.

All seven exports retain the glyph IDs and horizontal metrics of 1.001. Only the eight letters above changed shape. The other 432 outlines, including Ḥ ḥ Ḷ ḷ, are unchanged. The [feedback](https://github.com/demirsrmli/rutheniumsans/issues/1#issuecomment-8123922228) came from @tooclassyforthisworld. Codex assisted with the implementation and tests.

## Asturian coverage

The [comparison sheet](qa/asturian.png) shows the same text in 1.000 and 1.001 without fallback fonts. Version 1.001 adds Ḥ ḥ Ḷ ḷ, the combining dot below (U+0323) and six modifier letters (ᵃ ᵉ ᵒ ʳ ˢ ᵘ). The modifiers follow the proportions of ª and º. The drawings use only the existing Ruthenium Sans sources. Codex assisted with this change and its tests.

On 27 December 2026, all seven exports passed OpenType Sanitizer 9.2.0 and [the shaping tests](../sources/check.py). Each file maps 421 characters and contains 440 glyphs.

- All 319 GF Latin Core code points are present. The fonts also cover all 188 distinct characters in the combined set of `ast_Latn` exemplars from gflanguages 0.7.12 and the [requested examples](https://github.com/demirsrmli/rutheniumsans/issues/1). The six modifiers are additional to the exemplar set.
- HarfBuzz gave identical results for precomposed and decomposed Asturian samples in the five static TTFs and at 17 weights from 300 to 700 in both variable formats. The tests also check mark attachment, kerning, Turkish, Catalan and figure features.
- Rebuilding from the drawing scripts reproduced the [checksums](SHA256SUMS) for all seven fonts and three UFOZ masters. Building from those masters reproduced the fonts again.

For Fontspector results by commit, see the [build workflow](https://github.com/demirsrmli/rutheniumsans/actions/workflows/fonts.yml). The archived reports below describe version 1.000.

## Archived Fontspector results for 1.000

Tests run on 24 December 2026 with Fontspector 1.9.3 and the googlefonts profile. The two families of binaries were tested separately with network checks enabled. No checks were excluded by ID.

| Input | Pass | Info | Skip | Warn | Fail | Fatal | Error |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [Variable TTF](qa/variable.json) | 134 | 14 | 61 | 3 | 0 | 0 | 0 |
| [Five static TTFs](qa/static.json) | 498 | 59 | 310 | 25 | 0 | 0 | 0 |

The linked JSON files contain the summaries and warning details. Skipped checks do not count as passes. Google runs its own checks on the catalog package during review.

### Findings in 1.000

- The project uses the provisional vendor ID `RUTH`. It is unregistered. Confirm availability and register an identifier with Microsoft if appropriate.
- The variable font interpolates linearly. No custom axis mapping is intended, so there is no `avar` table.
- Some code points fall outside the inferred API subsets. Review the final serving subsets with Google Fonts during packaging. All characters are included in the downloadable fonts.
- Static overlap removal introduces short segments, collinear points and near-alignment warnings. Inspect the entries in the static report before preparing a new release. The intended catalog binary is the variable TTF.

## Reproduce the checks

Run from the repository root after building. Install [Fontspector](https://github.com/fonttools/fontspector/releases/tag/fontspector-v1.9.3) separately.

```sh
python sources/check.py
fontspector -p googlefonts --full-lists fonts/variable/*.ttf
fontspector -p googlefonts --full-lists fonts/ttf/rutheniumsans/*.ttf
sha256sum -c documentation/SHA256SUMS
```

The checksums refer to version 1.002. When intentionally updating the design, regenerate them after reviewing the changes. Review screen rendering on target devices and seek independent type-design feedback before submission.
