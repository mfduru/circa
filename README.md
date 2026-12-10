# circa: round years in museum dates

**Art history’s margin of error.** On a museum label, “ca.” before a year marks an estimate. This
project counts the last digits of those estimates in the open data of two large museums. Estimated
years pile up on years ending in 0, most of all when the maker of the object is not recorded.

The essay is online at <https://duruunalan.com/circa/> (Turkish: <https://duruunalan.com/circa/tr/>).
The cleaned data is one Excel file,
[`museum_circa_dates.xlsx`](https://duruunalan.com/circa/museum_circa_dates.xlsx) (5.2 MB, CC0). It has
README sheets in English and Turkish and a description of every column.

## Findings

- At the Met, **38.2%** of estimated years end in 0. For bare years (“1853”) the share is 10.3%, close
  to the 10% that an even spread gives.
- **Whipple's index**, the census measure of age heaping, is 276 for estimated years at the Met and 303
  at Cleveland. 100 means no heaping. The UN classes 175 and above as “very rough” data.
- With no recorded maker, **58%** of the Met's estimated years end in 0. With a recorded maker the share
  is 31%. At Cleveland the shares are 80% and 34%. The gap holds in every century from the 15th to the
  20th, in both museums.

## Data

| Source | Version used | Records | Licence |
|---|---|---|---|
| [Met Open Access CSV](https://github.com/metmuseum/openaccess) | commit edaffe3, 30 November 2026 | 503,480 | CC0 |
| [Cleveland Museum of Art Open Access](https://github.com/ClevelandMuseumArt/openaccess) | commit 06d5081, 4 December 2026 | 68,832 | CC0 |

The raw files are large (340 MB and 130 MB), so they are not in this repository. `run_all.sh` downloads
the newest version of each into `data/`. Museums update their records often, so the counts may shift a
little from one version to the next.

## Pipeline

| Step | File | Needs | Writes |
|---|---|---|---|
| 1 | `scripts/yuvarlak_yillar.py` | Python 3 standard library | `results/`, `data/records.csv` |
| 2 | `scripts/export_excel.py` | XlsxWriter | `site/circa/museum_circa_dates.xlsx` |
| 3 | `scripts/make_og.py` | Pillow | `site/circa/og_en.png`, `site/circa/og_tr.png` |
| 4 | `scripts/build_pages.py` | Python 3 standard library | `site/circa/index.html`, `site/circa/tr/index.html`, `site/circa/circa.js` |

`./run_all.sh` runs all four steps. Step 1 reads both files in about 20 seconds. Every number in the
essay is in `results/`, and `results/console.txt` is the printed summary. The object details in the
Turkish text (materials, sizes, museum notes) were read from the museums' own records in December 2026.

The pages need no JavaScript: the charts, the tables and the one formula (MathML) are plain HTML and
CSS, and `web/circa.js` only adds tooltips to the charts. The site does not allow inline scripts, so all
JavaScript lives in that one file.

## Method

- **Selection.** Records whose date is one single year. A bare year (“1853”) counts as exact. A year
  written with “ca.”, “c.” or “circa” (“ca. 1850”) counts as estimated. The window is the years 1000
  to 1999, so every last digit appears in the same number of years.
- **Counting unit.** Records from the same acquisition lot that carry the same year count once. The lot
  is the first two parts of the accession number: 1962.279 for 1962.279.12. A manuscript catalogued
  page by page, or 1,800 cards from one gift, then counts as one unit.
- **Measures.** Last digit shares, and Whipple's index as the UN defines it, with Wilson 95% intervals.
  The share rounded to a multiple of five is (index minus 100) / 400. This assumes that rounders always
  pick a multiple of five and that everyone else's last digits spread evenly.
- **Maker.** An object counts as anonymous when the maker field is empty or holds only phrases such as
  “Unknown”, “Unidentified” or “Anonymous”. Workshops and manufacturers count as names.

The Method section of the essay gives the details and the limits.

## Files

- `essay/`: the essay in English and Turkish (Markdown), the source of the two pages. The Turkish text
  was rewritten on 11 December 2026 and is longer than the English one. Its three tables are checked
  against `results/` cell by cell when the pages are built.
- `results/`: last digit counts, centuries by maker, departments and `results.json`
- `web/circa.js`: tooltips for the charts
- `fonts/`: Bricolage Grotesque for the link preview images

## Licence

The code in `scripts/`, `web/` and `run_all.sh` is under the MIT License (see `LICENSE`). The results and
the cleaned data are released under CC0 1.0, like the museum data they come from. The fonts keep their
own licence, the SIL Open Font License 1.1 (`fonts/OFL.txt`).
