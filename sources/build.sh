#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
export SOURCE_DATE_EPOCH=1798070400
export PYTHONHASHSEED=0
mkdir -p fonts/{variable,ttf/rutheniumsans,webfonts}
if [[ "${1:-}" != "--from-ufo" ]]; then python sources/generate.py; fi
fontmake -m sources/RutheniumSans.designspace -o variable --output-path 'fonts/variable/RutheniumSans[wght].ttf' --no-production-names
python sources/finish.py
