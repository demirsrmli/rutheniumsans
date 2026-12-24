# Ruthenium Sans

![Ruthenium Sans in Turkish, with five weights and lining figures](documentation/specimen.png)

Ruthenium Sans is a variable sans serif for interface labels, headlines and short text. Its name comes from element 44, ruthenium. Look for the kicked leg on **R**, the open curve of **e**, the single-storey **g** and the small foot on **l**. In Turkish, compare **I İ ı i** with **l 1**.

[Download the variable TTF](https://github.com/demirsrmli/rutheniumsans/raw/refs/heads/main/fonts/variable/RutheniumSans%5Bwght%5D.ttf) · [Static TTFs](fonts/ttf/rutheniumsans) · [Webfont and CSS](fonts/webfonts) · [Download the project](https://github.com/demirsrmli/rutheniumsans/archive/refs/heads/main.zip)

## Use

Install the variable TTF or choose individual static weights. Installing both sets at once may create duplicate menu entries. To try the family locally, extract the project and open [documentation/tester.html](documentation/tester.html). The page uses the bundled WOFF2 and works offline.

| Axis | Range | Named instances |
| --- | --- | --- |
| Weight (`wght`) | 300–700 | Light 300, Regular 400, Medium 500, SemiBold 600, Bold 700 |

The 1.000 release has 429 glyphs and 410 encoded characters. It covers GF Latin Core and includes Turkish, the Turkish lira sign, proportional figures, tabular figures (`tnum`), a slashed zero (`zero`), localized forms, kerning and mark positioning. This release is upright only.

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

## Design and provenance

Demir Sürmeli initiated the project, chose the name and set the design brief. The brief drew on DM Sans, Google Sans and Inter for geometric proportions, open forms and interface legibility. No outline, source font or metric file from those families was imported.

**AI disclosure.** OpenAI ChatGPT / Codex generated the initial letter drawings in code, spacing, kerning, feature definitions, build tooling, specimen layout and documentation in response to that brief. The specimen is typeset with the resulting font. The project welcomes independent review, especially of spacing, diacritics and small-size rendering.

## Contributing

Use [Issues](https://github.com/demirsrmli/rutheniumsans/issues) for feedback. Include the text, language, weight, point or pixel size, application and a screenshot if possible. For design changes, include a before-and-after proof and run the build and test commands. Contributions must be available under the same [SIL Open Font License 1.1](OFL.txt). Disclose any external source material and use of generative tools.

See [the Google Fonts submission notes](documentation/SUBMISSION.md) for the proposed catalog name and application materials. Inclusion is subject to Google’s review.

## License

Copyright 2026 The Ruthenium Sans Project Authors (https://github.com/demirsrmli/rutheniumsans)

This project, including its font binaries, design sources, scripts and documentation, is distributed under the [SIL Open Font License 1.1](OFL.txt). No Reserved Font Names are declared. Retain the copyright notice and license when redistributing the font software.
