# Ruthenium Sans

![Ruthenium Sans with five weights, sample letters and lining figures](documentation/specimen.png)

Ruthenium Sans is a variable sans serif for interface labels, headlines and short text. Its name comes from element 44, ruthenium. Look for the kicked leg on **R**, the open curve of **e**, the single-storey **g** and the small foot on **l**. In Turkish, compare **I İ ı i** with **l 1**.

[Download the variable TTF](https://github.com/demirsrmli/rutheniumsans/raw/refs/heads/main/fonts/variable/RutheniumSans%5Bwght%5D.ttf) · [Static TTFs](fonts/ttf/rutheniumsans) · [Webfont and CSS](fonts/webfonts) · [Download the project](https://github.com/demirsrmli/rutheniumsans/archive/refs/heads/main.zip)

## Use

Install the variable TTF or choose individual static weights. Installing both sets at once may create duplicate menu entries. To try the family locally, extract the project and open [documentation/tester.html](documentation/tester.html). The page uses the bundled WOFF2 and works offline.

| Axis | Range | Named instances |
| --- | --- | --- |
| Weight (`wght`) | 300–700 | Light 300, Regular 400, Medium 500, SemiBold 600, Bold 700 |

Version 1.002 has 440 glyphs and 421 encoded characters. It covers GF Latin Core and includes Turkish, the Turkish lira sign, proportional figures, tabular figures (`tnum`), a slashed zero (`zero`), localized forms, kerning and mark positioning. This release is upright only.

For Asturian, try **Ḥablar, guaḥe, Ḷḷarín, ḷḷobu** and **1.ᵘ 1.ᵃ 1.ᵒˢ 1.ᵉˢ 1.ᵉʳ**. The four letters with a dot below also work when typed as a base letter followed by U+0323. Select **Asturian** in the [type tester](documentation/tester.html) or [compare the ordinal letters before and after the 1.002 update](documentation/qa/ordinals.png).

For the web, copy the entire `fonts/webfonts` directory into your project. Keep the CSS file beside the WOFF2.

```html
<link rel="stylesheet" href="./fonts/webfonts/ruthenium-sans.css">
<style>
  body { font-family: "Ruthenium Sans", sans-serif; }
  h1 { font-weight: 620; }
  .price { font-variant-numeric: tabular-nums slashed-zero; }
</style>
```

## Build and test

Use Python 3.12 and Bash from the repository root.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
bash sources/build.sh
python sources/check.py
python sources/specimen.py
```

- [draw.py](sources/draw.py) contains the original parametric outlines. [generate.py](sources/generate.py) builds accented forms, feature code and anchors and writes three zipped UFO masters plus a designspace.
- The default build **regenerates the UFOZ files**. To test direct edits in a UFO editor without overwriting them, run `bash sources/build.sh --from-ufo`. Port lasting changes back to the drawing or generation code so that they survive regeneration.
- Fontmake compiles the designspace. [finish.py](sources/finish.py) writes OpenType metadata and builds the static and web fonts. The build does not download or read another typeface.
- See [the QA report](documentation/QA.md) for test results, checksums, remaining warnings and Fontspector commands.

## Design

Ruthenium Sans is a project by [Demir Sürmeli](https://github.com/demirsrmli). DM Sans, Google Sans and Inter informed its geometric proportions and open forms. The drawings in this repository use no imported font outlines.

Compare the [letterforms](documentation/article/letterforms.png), see [tabular figures in a timetable](documentation/article/figures.png), or read the [design notes](documentation/article/ARTICLE.en_us.html). The [square specimen](documentation/social-assets/ruthenium-square.png) is available for sharing.

## Contributing

Use [Issues](https://github.com/demirsrmli/rutheniumsans/issues) for feedback. Include the text, language, weight, point or pixel size, application and a screenshot if possible. For design changes, include a before-and-after proof and run the build and test commands. Contributions must be available under the same [SIL Open Font License 1.1](OFL.txt). Disclose any external source material and use of generative tools.

See [the Google Fonts submission notes](documentation/SUBMISSION.md) for the proposed catalog name and application materials. Inclusion is subject to Google’s review.

## License

Copyright 2026 The Ruthenium Sans Project Authors (https://github.com/demirsrmli/rutheniumsans)

The font software, sources, scripts and project documentation are available under the [SIL Open Font License 1.1](OFL.txt). No Reserved Font Names are declared. Retain the copyright and license notices when redistributing the fonts.

The specimen images are available under [CC BY-SA 4.0](documentation/image-license.txt).
