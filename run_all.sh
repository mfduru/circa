#!/usr/bin/env bash
# Rebuild every number, the Excel file, the link preview images and the two pages.
#
#   ./run_all.sh    download the two museum files into data/ if they are not there yet,
#                   then run steps 1 to 4
#
# Uses python3 from the active environment; override with PYTHON=...
# Step 2 needs XlsxWriter and step 3 needs Pillow: pip install XlsxWriter Pillow
set -euo pipefail
cd "$(dirname "$0")"
export LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8
PY=${PYTHON:-python3}
mkdir -p data/met data/cma results site/circa

fetch() {  # url target: download once, never overwrite a file that is already there
  [ -s "$2" ] && return 0
  echo "download $2"
  curl -fsSL --retry 3 -o "$2.part" "$1" && mv "$2.part" "$2"
}
fetch https://media.githubusercontent.com/media/metmuseum/openaccess/master/MetObjects.csv data/met/MetObjects.csv
fetch https://media.githubusercontent.com/media/ClevelandMuseumArt/openaccess/master/data.csv data/cma/data.csv

echo "== 1 last digits, Whipple's index and the record file"
"$PY" scripts/yuvarlak_yillar.py --met data/met/MetObjects.csv --cma data/cma/data.csv \
    --out results --records data/records.csv | tee results/console.txt
echo "== 2 Excel file"
"$PY" scripts/export_excel.py --records data/records.csv --results results \
    --out site/circa/museum_circa_dates.xlsx
echo "== 3 link preview images"
"$PY" scripts/make_og.py
echo "== 4 site pages"
"$PY" scripts/build_pages.py
