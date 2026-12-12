#!/usr/bin/env python3
"""Build the essay pages of duruunalan.com/circa/ (English) and /circa/tr/ (Turkish).

Usage, from the repository root, after yuvarlak_yillar.py and export_excel.py:
  python3 scripts/build_pages.py

Reads  essay/essay_en.md, essay/essay_tr.md, results/last_digits.csv,
       results/centuries_by_maker.csv, web/circa.js and the Excel file in site/circa/.
Writes site/circa/index.html, site/circa/tr/index.html and site/circa/circa.js.

The charts, the tables and the one formula (MathML) are plain HTML and CSS,
so they show without JavaScript. circa.js only adds tooltips to the charts. The site's Content Security Policy allows no
inline scripts, so the page keeps all JavaScript in that file.
Standard library only.
"""
import argparse
import csv
import hashlib
import html
import json
import re
import sys
import zipfile
from html.parser import HTMLParser
from pathlib import Path

SITE = "https://duruunalan.com"
BASE = SITE + "/circa/"
URL = {"en": BASE, "tr": BASE + "tr/"}
REPO = "https://github.com/mfduru/circa"
XLSX = "museum_circa_dates.xlsx"
PUBLISHED = "2026-12-05"
MODIFIED = {"en": "2026-12-12", "tr": "2026-12-11"}  # rewritten text: Turkish 11 December, English 12 December 2026
DATA_MODIFIED = "2026-12-05"                         # the Excel file
OG_VERSION = "1"
WPM = {"en": 230, "tr": 170}  # reading speed in words a minute; Turkish words are longer

SECTION_IDS = {"en": ["census", "zero", "book", "bce", "nameless", "highlights", "range", "reading", "method",
                      "sources"],
               "tr": ["census", "zero", "book", "bce", "nameless", "highlights", "range", "reading", "method",
                      "sources"]}
CHARTS = {"en": ["digits"], "tr": ["digits"]}  # both texts give the centuries as a table (Table 3, Tablo 3)
NOTES_FROM = "method"            # Method and Sources go in the grey band at the end
HIGHLIGHT = ("Met", 1600)        # the row the essay quotes: 17th century at the Met
PERSON = {"@type": "Person", "name": "Duru Ünalan", "url": SITE + "/"}
MET_DATA = "https://github.com/metmuseum/openaccess"
CMA_DATA = "https://github.com/ClevelandMuseumArt/openaccess"
CITATIONS = [
    "https://unstats.un.org/unsd/demographic/products/dyb/DYBcensus/V1_Notes1c.pdf",
    "https://doi.org/10.1017/S0022050709001120",
    "https://doi.org/10.1080/01621459.1927.10502953",
    "https://www.getty.edu/publications/categories-description-works-art/categories/object-architecture-group/4/",
]
CITATIONS_EXTRA = {"en": ["https://doi.org/10.1287/mnsc.2015.2417"], "tr": ["https://doi.org/10.1287/mnsc.2015.2417"]}
DASHES = "-\u2010\u2011\u2012\u2013\u2014\u2015\u2212"
# visible text the dash and question mark check lets through, each for a reason
ALLOWED = {"Neden mi? Neden olmas\u0131n.": "the author's own aside in the Turkish text",
           "Why? Why not.": "the same aside in the English text",
           "Reference-Dependent Preferences": "a paper title, quoted as published"}

T = {
    "en": {
        "og_locale": "en_US", "og_locale_alt": "tr_TR",
        "title_tag": "Art history\u2019s margin of error: round years in museum dates",
        "description": "On museum labels, \u201cca.\u201d marks an estimated year. Open data from the Met and the "
                       "Cleveland Museum of Art shows that these estimates pile up on years ending in 0.",
        "og_alt": "Art history\u2019s margin of error: an essay on round years in museum dates, by Duru \u00dcnalan.",
        "keywords": "museum dates, circa, age heaping, Whipple's index, art history, open access, "
                    "Metropolitan Museum of Art, Cleveland Museum of Art, data analysis, Python",
        "about": [("Age heaping", "https://en.wikipedia.org/wiki/Age_heaping"),
                  ("Whipple's index", "https://en.wikipedia.org/wiki/Whipple%27s_index")],
        "home": SITE + "/", "home_name": "Duru \u00dcnalan",
        "lang_nav": "Language", "en_title": "English", "tr_title": "T\u00fcrk\u00e7e",
        "eyebrow": "Essay \u00b7 Open museum data",
        "date": "5 December 2026", "read": "{n} min read", "updated": "Updated 12 December 2026",
        "dl": "Download the cleaned data (Excel, {size})", "gh": "See the code on GitHub",
        "cards_aria": "Two dates as the Met\u2019s records write them",
        "cards": [("0", "<b>389</b> records at the Met"), ("1", "<b>1</b> record at the Met")],
        "cards_note": "Date lines in the Met\u2019s open data, version of 30 November 2026",
        "table_view": "Table view",
        "data_code": "**Data and code.** The cleaned data is in an [Excel file]({xlsx}) ({size}, CC0). "
                     "Its README sheet explains every column and cleaning step. The code that produces "
                     "the numbers, the Excel file and this page is on [GitHub]({repo}).",
        "software_extra": "[XlsxWriter](https://xlsxwriter.readthedocs.io/), for the Excel file. "
                          "Script: export_excel.py.",
        "footer": "By Duru \u00dcnalan, December 2026. Independent analysis of open data from the Metropolitan "
                  "Museum of Art and the Cleveland Museum of Art, both released under CC0. It is not "
                  "affiliated with or endorsed by either museum. Built with Python.",
        "ds_name": "Museum circa dates: cleaned data",
        "ds_desc": "Cleaned data behind the essay \u201cArt history\u2019s margin of error\u201d. It holds {rec} "
                   "records from the open data of the Metropolitan Museum of Art and the Cleveland Museum of "
                   "Art whose date is one year written with \u201cca.\u201d or \u201cdated\u201d, yearly counts "
                   "of bare years from 1000 to 1999, and the summary tables behind every number in the "
                   "essay. A README sheet explains each column and cleaning step.",
        "ds_vars": ["last digit of the creation year", "share of years ending in 0", "Whipple's index"],
        "pct": lambda v: v + "%", "dec": ".", "thou": ",",
        "units": "{n} units",
        # chart 1
        "c1_title": "Estimated years pile up on 0 and 5",
        "c1_sub": "Share of years ending in each digit at the Met. Years 1000 \u2192 1999, one unit per acquisition lot.",
        "c1_est": "Estimated (\u201cca.\u201d) years", "c1_bare": "Bare years", "c1_ref": "10%: an even spread",
        "c1_axis": "Last digit of the year",
        "c1_tip": "Years ending in {d}", "c1_tip_est": "Estimated", "c1_tip_bare": "Bare",
        "c1_aria": "Column chart. At the Met, {e0} of estimated years end in 0 and {e5} end in 5. Each "
                   "other digit holds {elo} to {ehi}. For bare years every digit holds {blo} to {bhi}.",
        "c1_head": ["Last digit", "Estimated units", "Estimated share", "Bare units", "Bare share"],
        # chart 2
        "c2_title": "Without a recorded maker, the year ends in 0 more often",
        "c2_sub": "Share of estimated (\u201cca.\u201d) years ending in 0, by century. One unit per acquisition lot.",
        "c2_anon": "No maker recorded", "c2_named": "Maker recorded", "c2_ref": "10%: an even spread",
        "c2_axis": "Century",
        "c2_row": lambda c: {1: "st", 2: "nd", 3: "rd"}.get(c % 10 if c not in (11, 12, 13) else 0, "th"),
        "c2_tip": "{m}, {c} century",
        "c2_aria": "Dot chart in two panels, the Met and Cleveland. In every century from the 15th to the "
                   "20th, in both museums, estimated years end in 0 more often when no maker is recorded.",
        "c2_head": ["Museum", "Century", "Maker", "Units", "Ending in 0", "95% interval", "Whipple's index"],
        "c2_yes": "Recorded", "c2_no": "Not recorded",
    },
    "tr": {
        "og_locale": "tr_TR", "og_locale_alt": "en_US",
        "title_tag": "Sanat tarihinin hata pay\u0131: m\u00fcze tarihlerindeki yuvarlak y\u0131llar",
        "description": "M\u00fcze etiketlerinde \u201cca.\u201d tahmini bir y\u0131l\u0131n i\u015faretidir. Met ve "
                       "Cleveland Sanat M\u00fczesi\u2019nin a\u00e7\u0131k verisi, bu tahminlerin 0 ile biten "
                       "y\u0131llarda y\u0131\u011f\u0131ld\u0131\u011f\u0131n\u0131 g\u00f6steriyor.",
        "og_alt": "Sanat tarihinin hata pay\u0131: m\u00fcze tarihlerindeki yuvarlak y\u0131llar \u00fczerine "
                  "bir yaz\u0131, Duru \u00dcnalan.",
        "keywords": "m\u00fcze tarihleri, circa, ya\u015f y\u0131\u011f\u0131lmas\u0131, Whipple endeksi, sanat "
                    "tarihi, a\u00e7\u0131k eri\u015fim, Metropolitan Sanat M\u00fczesi, Cleveland Sanat "
                    "M\u00fczesi, veri analizi, Python",
        "about": [("Ya\u015f y\u0131\u011f\u0131lmas\u0131", "https://en.wikipedia.org/wiki/Age_heaping"),
                  ("Whipple endeksi", "https://en.wikipedia.org/wiki/Whipple%27s_index")],
        "home": SITE + "/tr", "home_name": "Duru \u00dcnalan",
        "lang_nav": "Dil", "en_title": "English", "tr_title": "T\u00fcrk\u00e7e",
        "eyebrow": "Deneme \u00b7 A\u00e7\u0131k m\u00fcze verisi",
        "date": "5 Aral\u0131k 2026", "read": "{n} dakikal\u0131k okuma",
        "updated": "11 Aral\u0131k 2026\u2019da g\u00fcncellendi",
        "dl": "Temizlenmi\u015f veriyi indir (Excel, {size})", "gh": "Kodu GitHub\u2019da g\u00f6r",
        "cards_aria": "Met kay\u0131tlar\u0131nda yaz\u0131ld\u0131\u011f\u0131 bi\u00e7imiyle iki tarih",
        "cards": [("0", "Met\u2019te <b>389</b> kay\u0131t"), ("1", "Met\u2019te <b>1</b> kay\u0131t")],
        "cards_note": "Met a\u00e7\u0131k verisindeki tarih sat\u0131rlar\u0131, 30 Kas\u0131m 2026 s\u00fcr\u00fcm\u00fc",
        "table_view": "Tablo g\u00f6r\u00fcn\u00fcm\u00fc",
        "data_code": "**Veri ve kod.** Temizlenmi\u015f veri bir [Excel dosyas\u0131nda]({xlsx}) duruyor ({size}, "
                     "CC0). Dosyadaki README sayfas\u0131 her s\u00fctunu ve temizleme ad\u0131m\u0131n\u0131 "
                     "a\u00e7\u0131kl\u0131yor. Say\u0131lar\u0131, Excel dosyas\u0131n\u0131 ve bu sayfay\u0131 "
                     "\u00fcreten kod da [GitHub\u2019da]({repo}).",
        "software_extra": "[XlsxWriter](https://xlsxwriter.readthedocs.io/), Excel dosyas\u0131 i\u00e7in. "
                          "Betik: export_excel.py.",
        "footer": "Haz\u0131rlayan: Duru \u00dcnalan, Aral\u0131k 2026. Metropolitan Sanat M\u00fczesi ile "
                  "Cleveland Sanat M\u00fczesi\u2019nin CC0 lisansl\u0131 a\u00e7\u0131k verisinin "
                  "ba\u011f\u0131ms\u0131z analizi. \u0130ki m\u00fczeyle de ba\u011flant\u0131l\u0131 "
                  "de\u011fildir ve onlar\u0131n onay\u0131n\u0131 ta\u015f\u0131maz. Python ile haz\u0131rland\u0131.",
        "ds_name": "M\u00fcze tarihlerinde \u201cca.\u201d: temizlenmi\u015f veri",
        "ds_desc": "\u201cSanat tarihinin hata pay\u0131\u201d yaz\u0131s\u0131n\u0131n arkas\u0131ndaki "
                   "temizlenmi\u015f veri. Metropolitan Sanat M\u00fczesi ile Cleveland Sanat M\u00fczesi\u2019nin "
                   "a\u00e7\u0131k verisinden, tarihi \u201cca.\u201d ya da \u201cdated\u201d ile tek bir "
                   "y\u0131l olarak yaz\u0131lm\u0131\u015f {rec} kayd\u0131, 1000 ile 1999 aras\u0131ndaki "
                   "yal\u0131n y\u0131llar\u0131n y\u0131ll\u0131k say\u0131lar\u0131n\u0131 ve yaz\u0131daki "
                   "her say\u0131n\u0131n dayand\u0131\u011f\u0131 \u00f6zet tablolar\u0131 i\u00e7eriyor. "
                   "README sayfas\u0131 her s\u00fctunu ve temizleme ad\u0131m\u0131n\u0131 a\u00e7\u0131kl\u0131yor.",
        "ds_vars": ["y\u0131l\u0131n son rakam\u0131", "0 ile biten y\u0131llar\u0131n pay\u0131", "Whipple endeksi"],
        "pct": lambda v: "%" + v, "dec": ",", "thou": ".",
        "units": "{n} birim",
        "c1_title": "Tahmini y\u0131llar 0 ve 5\u2019te y\u0131\u011f\u0131l\u0131yor",
        "c1_sub": "Met\u2019te her son rakam\u0131n pay\u0131. 1000 \u2192 1999 y\u0131llar\u0131, al\u0131m "
                  "partisi ba\u015f\u0131na bir birim.",
        "c1_est": "Tahmini (\u201cca.\u201d) y\u0131llar", "c1_bare": "Yal\u0131n y\u0131llar",
        "c1_ref": "%10: e\u015fit da\u011f\u0131l\u0131m",
        "c1_axis": "Y\u0131l\u0131n son rakam\u0131",
        "c1_tip": "{d} ile biten y\u0131llar", "c1_tip_est": "Tahmini", "c1_tip_bare": "Yal\u0131n",
        "c1_aria": "S\u00fctun grafi\u011fi. Met\u2019te 0 ile biten tahmini y\u0131llar\u0131n pay\u0131 {e0}, "
                   "5 ile bitenlerin pay\u0131 {e5}. Di\u011fer rakamlar\u0131n her biri {elo} ile {ehi} "
                   "aras\u0131nda. Yal\u0131n y\u0131llarda her rakam\u0131n pay\u0131 {blo} ile {bhi} aras\u0131nda.",
        "c1_head": ["Son rakam", "Tahmini birim", "Tahmini pay", "Yal\u0131n birim", "Yal\u0131n pay"],
        "c2_title": "Yapan\u0131n ad\u0131 kay\u0131tl\u0131 de\u011filse y\u0131l daha s\u0131k 0 ile bitiyor",
        "c2_sub": "\u201cca.\u201d ile yaz\u0131lan y\u0131llarda 0 ile bitenlerin pay\u0131, y\u00fczy\u0131la "
                  "g\u00f6re. Al\u0131m partisi ba\u015f\u0131na bir birim.",
        "c2_anon": "Yapan\u0131n ad\u0131 kay\u0131tl\u0131 de\u011fil", "c2_named": "Yapan\u0131n ad\u0131 kay\u0131tl\u0131",
        "c2_ref": "%10: e\u015fit da\u011f\u0131l\u0131m",
        "c2_axis": "Y\u00fczy\u0131l",
        "c2_row": lambda c: ".",
        "c2_tip": "{m}, {c} y\u00fczy\u0131l",
        "c2_aria": "\u0130ki panelli nokta grafi\u011fi, Met ve Cleveland. 15. y\u00fczy\u0131ldan 20. "
                   "y\u00fczy\u0131la her y\u00fczy\u0131lda, iki m\u00fczede de, yapan\u0131n ad\u0131 "
                   "kay\u0131tl\u0131 de\u011filse tahmini y\u0131llar daha s\u0131k 0 ile bitiyor.",
        "c2_head": ["M\u00fcze", "Y\u00fczy\u0131l", "Yapan\u0131n ad\u0131", "Birim", "0 ile biten",
                    "%95 aral\u0131k", "Whipple endeksi"],
        "c2_yes": "Kay\u0131tl\u0131", "c2_no": "Kay\u0131tl\u0131 de\u011fil",
    },
}


# ── small helpers ─────────────────────────────────────────────────────────

def esc(s):
    return html.escape(s, quote=True)


def num(x, lang, d=1):
    s = f"{x:,.{d}f}"
    if lang == "tr":
        s = s.replace(",", "\x00").replace(".", ",").replace("\x00", ".")
    return s


def pct(share, lang, d=1):
    return T[lang]["pct"](num(share * 100, lang, d))


def units(n, lang):
    return T[lang]["units"].format(n=num(n, lang, 0))


def century(start, lang):
    c = start // 100 + 1
    return f"{c}{T[lang]['c2_row'](c)}"


# ── markdown subset: headings, paragraphs, links, bold, italic, lists ─────

LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")


def md_text(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\*(.+?)\*", r"<i>\1</i>", s)
    return s.replace("'", "\u2019")


def md_inline(s):
    s = s.replace("\\_", "_").replace("\\]", "]").replace("\\[", "[").replace("&#91;", "[")
    out, pos = [], 0
    for m in LINK.finditer(s):
        out.append(md_text(s[pos:m.start()]))
        out.append(f'<a href="{esc(m.group(2))}">{md_text(m.group(1))}</a>')
        pos = m.end()
    out.append(md_text(s[pos:]))
    return "".join(out)


def parse_md(text):
    doc = {"title": None, "dek": None, "blocks": []}
    for b in re.split(r"\n\s*\n", text.strip()):
        b = b.strip("\n")
        if b.startswith("# "):
            doc["title"] = b[2:].strip()
        elif re.fullmatch(r"[A-Z][a-z]{2} \d{1,2}, \d{4}", b):
            continue                                   # date line of the doc export
        elif doc["dek"] is None and b.startswith("*") and b.endswith("*") and not b.startswith("**"):
            doc["dek"] = b[1:-1]
        elif b.startswith("## "):
            doc["blocks"].append(("h2", b[3:].strip()))
        elif b.startswith("```latex\n") and b.endswith("\n```"):
            doc["blocks"].append(("math", b[len("```latex\n"):-len("\n```")].strip()))
        elif b.startswith("::: ") and b.endswith("\n:::"):
            doc["blocks"].append(fenced(b))
        elif b.startswith("&#91;embedded content:"):
            cap = b[len("&#91;embedded content:"):].strip()
            doc["blocks"].append(("fig", re.sub(r"\\?\]$", "", cap).strip()))
        elif all(line.startswith("- ") for line in b.split("\n")):
            doc["blocks"].append(("ul", [line[2:] for line in b.split("\n")]))
        elif re.fullmatch(r"\*\*[^*]+\*\*", b):
            doc["blocks"].append(("refh", b[2:-2]))
        else:
            doc["blocks"].append(("p", " ".join(b.split("\n"))))
    return doc


def fenced(b):
    """'::: chart <id>' with its source line, or '::: table <id>' with a bold title, | rows | and a source line."""
    lines = b.split("\n")[:-1]
    kind, fid = lines[0][4:].split()
    if kind == "chart":
        return ("chart", {"id": fid, "note": " ".join(lines[1:])})
    assert kind == "table", lines[0]
    title = lines[1]
    assert title.startswith("**") and title.endswith("**"), title
    rows = [[c.strip() for c in ln.strip()[1:-1].split("|")] for ln in lines[2:] if ln.startswith("|")]
    assert len({len(r) for r in rows}) == 1, f"table {fid}: rows of different length"
    note = " ".join(ln for ln in lines[2:] if not ln.startswith("|"))
    return ("table", {"id": fid, "title": title[2:-2], "rows": rows, "note": note})


def latex_mathml(src):
    """The small LaTeX subset of the essay's formula, written out as MathML, so the page needs no script."""
    toks = re.findall(r"\\text\{[^}]*\}|\\[A-Za-z]+|\d+|[A-Za-z]|\S", src)
    pos = 0

    def atom():
        nonlocal pos
        t = toks[pos]
        pos += 1
        if t.startswith("\\text{"):
            return f"<mtext>{esc(t[6:-1])}</mtext>"
        if t == "{":
            return "<mrow>" + run("}") + "</mrow>"
        if t == "\\frac":
            num_, den = atom(), atom()
            return f"<mfrac>{num_}{den}</mfrac>"
        if t in ("\\left", "\\right"):
            return atom()                      # the fence that follows
        if t in ("\\dots", "\\cdots"):
            return "<mo>\u22ef</mo>"
        if t == "\\times":
            return "<mo>\u00d7</mo>"
        if t.isdigit():
            return f"<mn>{t}</mn>"
        if t.isalpha():
            return f"<mi>{t}</mi>"
        if t in "+=()":
            return f"<mo>{t}</mo>"
        raise ValueError(f"formula: no MathML for {t!r}")

    def run(end=None):
        nonlocal pos
        out = []
        while pos < len(toks) and toks[pos] != end:
            a = atom()
            while pos < len(toks) and toks[pos] in ("_", "^"):
                op = toks[pos]
                pos += 1
                a = f"<msub>{a}{atom()}</msub>" if op == "_" else f"<msup>{a}{atom()}</msup>"
            out.append(a)
        if end:
            assert pos < len(toks), "formula: missing }"
            pos += 1
        return "".join(out)

    return f'<math display="block"><mrow>{run()}</mrow></math>'


def link_scripts(h):
    """Link the script names in the text to their files on GitHub."""
    for name in ("yuvarlak_yillar.py", "export_excel.py"):
        h = h.replace(name, f'<a href="{REPO}/blob/main/scripts/{name}"><code>{name}</code></a>')
    return h


# ── data ──────────────────────────────────────────────────────────────────

def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_data(root):
    digits = {}
    for r in read_csv(root / "results" / "last_digits.csv"):
        if r["museum"] == "Met" and r["unit"] == "lots":
            digits.setdefault(r["group"], {})[int(r["digit"])] = (int(r["count"]), float(r["share"]))
    cent = {}
    for r in read_csv(root / "results" / "centuries_by_maker.csv"):
        key = (r["museum"], int(r["start"]))
        g = "anon" if r["group"].startswith("no ") else "named"
        cent.setdefault(key, {})[g] = {
            "n": int(r["n"]), "s": float(r["share_end_0"]), "lo": float(r["share_end_0_lo"]),
            "hi": float(r["share_end_0_hi"]), "w": float(r["whipple"])}
    assert set(digits) == {"circa", "exact"} and all(len(v) == 10 for v in digits.values()), "digit table"
    assert len(cent) == 12 and all(len(v) == 2 for v in cent.values()), "century table"
    for key, v in cent.items():                     # the essay says the gap holds in every century
        assert v["anon"]["s"] > v["named"]["s"], key
    return digits, cent


def xlsx_records(path):
    """Number of data rows on the Records sheet, read from the sheet's dimension."""
    with zipfile.ZipFile(path) as z:
        wb = z.read("xl/workbook.xml").decode()
        rels = z.read("xl/_rels/workbook.xml.rels").decode()
        rid = re.search(r'<sheet name="Records" sheetId="\d+" r:id="(rId\d+)"', wb).group(1)
        target = re.search(rf'Id="{rid}"[^>]*Target="([^"]+)"', rels) or \
            re.search(rf'Target="([^"]+)"[^>]*Id="{rid}"', rels)
        sheet = z.read("xl/" + target.group(1).lstrip("/").replace("xl/", "")).decode()
        ref = re.search(r'<dimension ref="A1:[A-Z]+(\d+)"', sheet).group(1)
    return int(ref) - 1


def load_tables(root, cent):
    """What each table of the Turkish text must say, cell by cell, from the result files (None: not checked)."""
    res = json.loads((root / "results" / "results.json").read_text(encoding="utf-8"))
    counts = {}
    for r in read_csv(root / "results" / "last_digits.csv"):
        if r["unit"] == "lots":
            counts.setdefault((r["museum"], r["group"]), {})[int(r["digit"])] = int(r["count"])
    cols = [("Met", "exact"), ("Met", "circa"), ("Cleveland", "exact"), ("Cleveland", "circa")]

    def digit_rows(lang):
        rows = [[], [], [], [], []]
        for m, g in cols:
            c = counts[(m, g)]
            n = sum(c.values())
            lots = res["museums"][m]["lots"][g]
            assert n == lots["n"], (m, g)
            rows[0].append(num(c[0] / n * 100, lang, 1))
            rows[1].append(num(c[5] / n * 100, lang, 1))
            rows[2].append(num((n - c[0] - c[5]) / n / 8 * 100, lang, 1))
            rows[3].append(num(lots["whipple"], lang, 0))
            rows[4].append(num(n, lang, 0))
        return [[None] + r for r in rows]

    def neighbour_rows(lang):
        lab = res["museums"]["Met"]["label_counts"]
        return [[str(y)] + [num(lab[f"ca. {y + d}"], lang, 0) for d in (-1, 0, 1)]
                for y in (1600, 1700, 1750, 1800, 1850, 1900)]

    def exact(v):  # the CSV keeps four decimals; go back to the count first, so 139/179 shows as 77,7
        return round(v["s"] * v["n"]) / v["n"]

    def century_rows(lang):
        return [[century(s, lang)] + [num(exact(cent[(m, s)][g]) * 100, lang, 1)
                                      for m in ("Met", "Cleveland") for g in ("named", "anon")]
                for s in (1400, 1500, 1600, 1700, 1800, 1900)]

    return {"digits": digit_rows, "neighbours": neighbour_rows, "centuries": century_rows}


def essay_table(lang, spec, expect):
    """A table of the text, checked against the result files, with its title and source line."""
    head, rows = spec["rows"][0], spec["rows"][1:]
    want = expect[spec["id"]](lang)
    assert len(want) == len(rows), f"{lang}: table {spec['id']} has {len(rows)} rows, expected {len(want)}"
    for r, w in zip(rows, want):
        assert len(r) == len(w), f"{lang}: table {spec['id']}, row {r[0]}: {len(r)} cells, expected {len(w)}"
        for got, exp in zip(r, w):
            assert exp is None or got == exp, f"{lang}: table {spec['id']}, row {r[0]}: {got} in the text, {exp} in the data"
    return f'''<figure class="fig tab" id="t-{spec["id"]}">
  <figcaption><span class="ft">{md_inline(spec["title"])}</span></figcaption>
  {table(head, rows, right=set(range(1, len(head))))}
  <p class="src">{md_inline(spec["note"])}</p>
</figure>'''


# ── charts ────────────────────────────────────────────────────────────────

def tip_attr(title, rows):
    return esc(json.dumps({"t": title, "r": rows}, ensure_ascii=False))


def legend(items):
    out = []
    for cls, label in items:
        out.append(f'<span><i class="sw {cls}" aria-hidden="true"></i>{esc(label)}</span>')
    return '<div class="lg">' + "".join(out) + "</div>"


def table(head, rows, right):
    th = "".join(f'<th{" class=r" if i in right else ""}>{esc(h)}</th>' for i, h in enumerate(head))
    body = "".join("<tr>" + "".join(f'<td{" class=r" if i in right else ""}>{esc(v)}</td>'
                                    for i, v in enumerate(r)) + "</tr>" for r in rows)
    return f'<div class="scroll"><table class="numtab"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def figure(fid, lang, title, sub, legend_html, plot_html, note, table_html):
    t = T[lang]
    return f'''<figure class="fig" id="{fid}">
  <figcaption><span class="ft">{esc(title)}</span><span class="fs">{esc(sub)}</span></figcaption>
  {legend_html}
  {plot_html}
  <p class="src">{md_inline(note)}</p>
  <details class="tv"><summary>{esc(t["table_view"])}</summary>{table_html}</details>
</figure>'''


def chart_digits(lang, digits, note):
    t = T[lang]
    est, bare = digits["circa"], digits["exact"]
    ymax = 40.0
    assert max(s for _, s in est.values()) * 100 < ymax
    grid = "".join(f'<span class="gl{" ref" if y == 10 else ""}" style="--y:{y / ymax * 100:g}"></span>'
                   for y in (10, 20, 30, 40))
    ylab = "".join(f'<span style="--y:{y / ymax * 100:g}">{esc(pct(y / 100, lang, 0))}</span>'
                   for y in (0, 10, 20, 30, 40))
    groups = []
    for d in range(10):
        (ne, se), (nb, sb) = est[d], bare[d]
        tip = tip_attr(t["c1_tip"].format(d=d), [
            [t["c1_tip_est"], f"{pct(se, lang)} \u00b7 {units(ne, lang)}"],
            [t["c1_tip_bare"], f"{pct(sb, lang)} \u00b7 {units(nb, lang)}"]])
        lab_e = f'<span class="vl{" st" if d == 0 else ""}">{esc(pct(se, lang))}</span>' if d in (0, 5) else ""
        lab_b = f'<span class="vl st">{esc(pct(sb, lang))}</span>' if d == 0 else ""
        groups.append(
            f'<div class="grp" data-tip="{tip}">'
            f'<span class="bar s1" style="--v:{se * 100 / ymax * 100:.2f}">{lab_e}</span>'
            f'<span class="bar s2" style="--v:{sb * 100 / ymax * 100:.2f}">{lab_b}</span></div>')
    others = [s for d, (_, s) in est.items() if d not in (0, 5)]
    aria = t["c1_aria"].format(e0=pct(est[0][1], lang), e5=pct(est[5][1], lang),
                               elo=pct(min(others), lang), ehi=pct(max(others), lang),
                               blo=pct(min(s for _, s in bare.values()), lang),
                               bhi=pct(max(s for _, s in bare.values()), lang))
    xl = "".join(f"<span>{d}</span>" for d in range(10))
    plot = (f'<div class="plot cols" role="img" aria-label="{esc(aria)}">'
            f'<div class="yl" aria-hidden="true">{ylab}</div>'
            f'<div class="area">{grid}{"".join(groups)}</div>'
            f'<div class="xl" aria-hidden="true">{xl}</div>'
            f'<div class="xt" aria-hidden="true">{esc(t["c1_axis"])}</div></div>')
    rows = [[str(d), num(est[d][0], lang, 0), pct(est[d][1], lang), num(bare[d][0], lang, 0),
             pct(bare[d][1], lang)] for d in range(10)]
    lg = legend([("s1", t["c1_est"]), ("s2", t["c1_bare"]), ("ref", t["c1_ref"])])
    return figure("digits", lang, t["c1_title"], t["c1_sub"], lg, plot, note,
                  table(t["c1_head"], rows, right={1, 2, 3, 4}))


def chart_centuries(lang, cent, note):
    t = T[lang]
    panels, rows = [], []
    for museum in ("Met", "Cleveland"):
        ticks = "".join(f'<span style="--x:{x}">{esc(pct(x / 100, lang, 0))}</span>' for x in (0, 25, 50, 75, 100))
        lines = [f'<div class="drow xt" aria-hidden="true"><span class="lab">{esc(t["c2_axis"])}</span>'
                 f'<span class="ticks">{ticks}</span></div>']
        for start in (1400, 1500, 1600, 1700, 1800, 1900):
            v = cent[(museum, start)]
            a, n = v["anon"], v["named"]
            c = century(start, lang)
            tip = tip_attr(t["c2_tip"].format(m=museum, c=c), [
                [t["c2_anon"], f"{pct(a['s'], lang)} \u00b7 {units(a['n'], lang)}"],
                [t["c2_named"], f"{pct(n['s'], lang)} \u00b7 {units(n['n'], lang)}"]])
            lo, hi = sorted((a["s"] * 100, n["s"] * 100))
            notes = ""
            if (museum, start) == HIGHLIGHT:
                notes = (f'<span class="an l" style="--x:{n["s"] * 100:.2f}">{esc(pct(n["s"], lang, 0))}</span>'
                         f'<span class="an r" style="--x:{a["s"] * 100:.2f}">{esc(pct(a["s"], lang, 0))}</span>')
            lines.append(
                f'<div class="drow" data-tip="{tip}"><span class="lab">{esc(c)}</span><span class="trk">'
                f'<span class="ref10"></span>'
                f'<span class="rng" style="--a:{lo:.2f};--b:{hi:.2f}"></span>'
                f'<span class="dot s2" style="--x:{n["s"] * 100:.2f}"></span>'
                f'<span class="dot s1" style="--x:{a["s"] * 100:.2f}"></span>{notes}</span></div>')
            for g, label in (("anon", t["c2_no"]), ("named", t["c2_yes"])):
                x = v[g]
                rows.append([museum, c, label, num(x["n"], lang, 0), pct(x["s"], lang),
                             f"{pct(x['lo'], lang)} \u2192 {pct(x['hi'], lang)}", num(x["w"], lang, 1)])
        panels.append(f'<div class="pn"><p class="pt">{museum}</p><div class="db">{"".join(lines)}</div></div>')
    plot = f'<div class="plot duo" role="img" aria-label="{esc(t["c2_aria"])}">{"".join(panels)}</div>'
    lg = legend([("s1 dot", t["c2_anon"]), ("s2 dot", t["c2_named"]), ("ref", t["c2_ref"])])
    return figure("centuries", lang, t["c2_title"], t["c2_sub"], lg, plot, note,
                  table(t["c2_head"], rows, right={3, 4, 5, 6}))


# ── page ──────────────────────────────────────────────────────────────────

CSS = r"""
:root{color-scheme:light;
  --page:#fff5ec;--surface:#fffaf6;--ink:#2a1320;--ink-2:#6b5560;--s1:#d92a6b;--s2:#5b45d6;
  --grid:#efdfdc;--axis:#d6c3c8;--line:rgba(42,19,32,.12);--wash:rgba(217,42,107,.10);
  --tipbg:#2a1320;--tipink:#fff5ec;--plum:#2a1320;
  --serif:"Fraunces",Georgia,"Times New Roman",serif;
  --sans:"Bricolage Grotesque",system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;
  --mono:"Space Mono",ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
@media (prefers-color-scheme:dark){:root{color-scheme:dark;
  --page:#160d12;--surface:#21141b;--ink:#f6e9ee;--ink-2:#b9a3ad;--s1:#f2558c;--s2:#8f8cff;
  --grid:#33232c;--axis:#4a3742;--line:rgba(255,255,255,.12);--wash:rgba(242,85,140,.14);
  --tipbg:#f6e9ee;--tipink:#21141b}}
*{box-sizing:border-box;min-width:0}
[hidden]{display:none!important}
body{margin:0;background:var(--page);color:var(--ink);font:18px/1.65 var(--sans);overflow-x:clip;-webkit-font-smoothing:antialiased;text-size-adjust:100%}
a{color:inherit;text-decoration-color:var(--s1);text-decoration-thickness:1.5px;text-underline-offset:3px}
a:hover{text-decoration-thickness:2.5px}
:focus-visible{outline:2px solid var(--s1);outline-offset:2px;border-radius:4px}
.wrap{max-width:1080px;margin:0 auto;padding:0 max(5vw,18px)}
.col{max-width:700px;margin:0 auto}
code{font:.86em var(--mono);overflow-wrap:anywhere}
/* top bar and hero: plum in both themes */
.topbar,.hero{--ink:#f6e9ee;--ink-2:#cdb7c1;--s1:#f2558c;--line:rgba(255,255,255,.16);background:var(--plum);color:var(--ink)}
.topbar .wrap{display:flex;justify-content:space-between;align-items:center;gap:16px;min-height:56px}
.brand{font-weight:700;text-decoration:none;font-size:16px;padding:10px 0}
.langs{display:flex;gap:4px}
.langs a{display:inline-flex;align-items:center;justify-content:center;font-size:14px;font-weight:650;text-decoration:none;border:1px solid var(--line);border-radius:999px;min-width:48px;min-height:40px;padding:0 12px}
.langs a[aria-current=page]{background:var(--ink);color:var(--plum);border-color:var(--ink)}
.hero{padding:clamp(28px,5vw,64px) 0 clamp(44px,6vw,80px)}
.hero .wrap{display:grid;grid-template-columns:minmax(0,1.55fr) minmax(0,1fr);gap:clamp(32px,6vw,80px);align-items:center}
.eyebrow{font:400 13px/1.4 var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--ink-2);margin:0 0 18px}
h1{font:500 clamp(40px,6.4vw,72px)/1.02 var(--serif);letter-spacing:-.02em;margin:0 0 22px;text-wrap:balance}
.dek{font:italic 400 clamp(19px,2.2vw,23px)/1.45 var(--serif);margin:0 0 18px;max-width:42ch}
.meta{font:13px/1.5 var(--mono);color:var(--ink-2);margin:0 0 28px}
.get{display:flex;flex-wrap:wrap;gap:10px;margin:0}
.dl{display:inline-flex;align-items:center;gap:10px;min-height:44px;padding:8px 18px;line-height:1.3;text-wrap:balance;border:1px solid var(--line);border-radius:999px;background:rgba(255,255,255,.06);font-weight:650;font-size:15px;text-decoration:none}
.dl:hover{border-color:var(--s1)}
.dl svg{flex:none}
.labels{display:grid;gap:16px;margin:0;align-content:center}
.lbl{background:#fff5ec;color:#2a1320;border-radius:3px;padding:18px 20px 16px;box-shadow:0 1px 0 rgba(0,0,0,.3),0 16px 32px rgba(0,0,0,.3)}
.lbl .d{font:700 clamp(21px,5.6vw,38px)/1 var(--mono);letter-spacing:-.02em;white-space:nowrap;margin:0 0 12px}
.lbl .d em{font-style:normal;color:#d92a6b}
.lbl .n{font-size:15px;line-height:1.4;margin:0}
.lnote{font:12px/1.5 var(--mono);color:var(--ink-2);margin:0}
@media (max-width:860px){.hero .wrap{grid-template-columns:minmax(0,1fr)}
  .labels{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.lnote{grid-column:1/-1}}
/* essay */
main{padding-top:clamp(44px,6vw,84px)}
.essay p{margin:0 0 1.15em}
.essay h2{font:500 clamp(28px,3.6vw,38px)/1.14 var(--serif);letter-spacing:-.015em;margin:2.2em 0 .7em;text-wrap:balance}
.notes{background:var(--surface);margin-top:clamp(52px,7vw,96px);padding:clamp(44px,6vw,80px) 0;font-size:16px;line-height:1.6}
.notes h2{font:500 32px/1.15 var(--serif);letter-spacing:-.01em;margin:0 0 .8em}
.notes section+section{margin-top:3em}
.notes p{margin:0 0 1em}
.refh{font:700 12.5px/1.3 var(--mono);letter-spacing:.07em;text-transform:uppercase;color:var(--ink-2);margin:2em 0 .8em}
.refs{list-style:none;padding:0;margin:0}
.refs li{padding-left:1.4em;text-indent:-1.4em;margin:0 0 .6em;color:var(--ink-2)}
.refs a,.refs i{color:var(--ink)}
/* figures */
.fig{--figbg:var(--surface);margin:2.2em 0 2.4em;padding:20px 20px 4px;background:var(--figbg);border-radius:16px}
@media (min-width:900px){.fig{margin-inline:-30px;padding-inline:30px}}
.ft{display:block;font-size:18px;font-weight:700;line-height:1.3;margin:0 0 4px}
.fs{display:block;font-size:15px;line-height:1.5;color:var(--ink-2);margin:0 0 12px}
.lg{display:flex;flex-wrap:wrap;gap:4px 18px;font-size:14px;color:var(--ink-2);margin:0 0 8px}
.lg span{display:inline-flex;align-items:center;gap:7px}
.sw{display:inline-block;width:12px;height:12px;border-radius:3px;flex:none}
.sw.s1{background:var(--s1)}.sw.s2{background:var(--s2)}.sw.dot{border-radius:50%}
.sw.ref{width:0;height:14px;border-radius:0;border-left:1.5px dashed var(--ink-2)}
.src{font:12px/1.55 var(--mono);color:var(--ink-2);margin:14px 0 0}
.src a{color:inherit}
.plot{position:relative}
details.tv{border-top:1px solid var(--line);margin-top:12px}
details.tv summary{cursor:pointer;font-size:14px;color:var(--ink-2);min-height:44px;display:flex;align-items:center;gap:8px;list-style:none}
details.tv summary::-webkit-details-marker{display:none}
details.tv summary::before{content:"";width:7px;height:7px;border-right:1.5px solid currentColor;border-bottom:1.5px solid currentColor;transform:rotate(-45deg);transition:transform .15s}
details.tv[open] summary::before{transform:rotate(45deg)}
details.tv[open] summary{color:var(--ink)}
.scroll{overflow-x:auto;padding-bottom:14px}
.numtab{border-collapse:collapse;width:100%;font-size:14px}
.numtab th,.numtab td{padding:7px 10px;border-bottom:1px solid var(--line);text-align:left;white-space:nowrap}
.numtab th{font-weight:650;color:var(--ink-2);font-size:13px}
.numtab .r{text-align:right;font-variant-numeric:tabular-nums}
/* chart 1: columns */
.cols{--h:250px;display:grid;grid-template-columns:42px minmax(0,1fr);grid-template-rows:var(--h) auto auto;margin:26px 0 0}
.cols .yl{position:relative;grid-area:1/1}
.cols .yl span{position:absolute;right:8px;bottom:calc(var(--y) * 1%);transform:translateY(50%);font:12px/1 var(--mono);color:var(--ink-2)}
.cols .area{position:relative;grid-area:1/2;display:grid;grid-template-columns:repeat(10,minmax(0,1fr));border-bottom:1px solid var(--axis)}
.cols .gl{position:absolute;left:0;right:0;bottom:calc(var(--y) * 1%);border-top:1px solid var(--grid)}
.cols .gl.ref{border-top:1.5px dashed var(--ink-2);opacity:.7}
.grp{position:relative;z-index:1;display:flex;align-items:flex-end;justify-content:center;gap:2px;height:100%;padding:0 14%;border-radius:6px 6px 0 0}
.grp.on{background:var(--wash)}
.bar{position:relative;flex:1 1 0;max-width:24px;height:calc(var(--v) * 1%);border-radius:4px 4px 0 0}
.bar.s1{background:var(--s1)}.bar.s2{background:var(--s2)}
.vl{position:absolute;bottom:calc(100% + 3px);left:50%;transform:translateX(-50%);padding:2px 3px;border-radius:3px;background:var(--figbg);font:12px/1 var(--mono);color:var(--ink);white-space:nowrap}
.vl.st{left:-3px;transform:none}
.cols .xl{grid-area:2/2;display:grid;grid-template-columns:repeat(10,minmax(0,1fr));text-align:center;font:13px/1 var(--mono);color:var(--ink-2);padding-top:8px}
.cols .xt{grid-area:3/2;text-align:center;font-size:13px;color:var(--ink-2);padding-top:8px}
@media (max-width:520px){.cols{--h:210px;grid-template-columns:36px minmax(0,1fr)}.grp{padding:0 8%}.vl{font-size:11px}}
/* chart 2: dots */
.duo{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px 36px;margin:20px 0 0}
@media (max-width:640px){.duo{grid-template-columns:minmax(0,1fr)}}
.pt{font:700 13px/1.2 var(--mono);letter-spacing:.07em;text-transform:uppercase;margin:0 0 6px}
.db{display:grid;gap:2px}
.drow{display:grid;grid-template-columns:52px minmax(0,1fr);align-items:center;gap:6px;min-height:34px;border-radius:6px}
.drow.on{background:var(--wash)}
.drow .lab{font:13px/1 var(--mono);color:var(--ink-2);text-align:right}
.drow.xt{min-height:24px}
.drow.xt .lab{font-size:11px;letter-spacing:.04em;text-transform:uppercase}
.ticks{position:relative;height:16px;margin:0 12px}
.ticks span{position:absolute;left:calc(var(--x) * 1%);transform:translateX(-50%);font:11.5px/1 var(--mono);color:var(--ink-2);white-space:nowrap}
.ticks span:first-child{transform:none}.ticks span:last-child{transform:translateX(-100%)}
.trk{position:relative;height:34px;margin:0 12px;background:
  linear-gradient(var(--grid),var(--grid)) 0 0/1px 100% no-repeat,
  linear-gradient(var(--grid),var(--grid)) 25% 0/1px 100% no-repeat,
  linear-gradient(var(--grid),var(--grid)) 50% 0/1px 100% no-repeat,
  linear-gradient(var(--grid),var(--grid)) 75% 0/1px 100% no-repeat,
  linear-gradient(var(--grid),var(--grid)) 100% 0/1px 100% no-repeat}
.ref10{position:absolute;left:10%;top:0;bottom:0;border-left:1.5px dashed var(--ink-2);opacity:.55}
.rng{position:absolute;top:50%;height:2px;margin-top:-1px;left:calc(var(--a) * 1%);width:calc((var(--b) - var(--a)) * 1%);background:var(--ink-2);opacity:.5}
.trk .dot{position:absolute;top:50%;left:calc(var(--x) * 1%);width:12px;height:12px;margin:-6px 0 0 -6px;border-radius:50%;box-shadow:0 0 0 2px var(--figbg)}
.dot.s1{background:var(--s1)}.dot.s2{background:var(--s2)}
.an{position:absolute;top:50%;transform:translateY(-50%);font:12px/1 var(--mono);color:var(--ink);white-space:nowrap}
.an.l{right:calc(100% - var(--x) * 1% + 12px)}.an.r{left:calc(var(--x) * 1% + 12px)}
/* tooltip */
#tip{position:fixed;z-index:60;pointer-events:none;background:var(--tipbg);color:var(--tipink);font:13px/1.4 var(--sans);padding:9px 11px;border-radius:9px;max-width:300px;box-shadow:0 8px 28px rgba(20,5,12,.25)}
#tip b{display:block;margin-bottom:4px;font-size:13.5px}
#tip table{border-collapse:collapse}#tip td{padding:1px 0;vertical-align:top}
#tip td+td{padding-left:14px;text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
/* lists, tables and the formula in the text */
.items{margin:0 0 1.15em;padding-left:1.3em}
.items li{margin:0 0 .6em;padding-left:.2em}
.items li::marker{color:var(--s1)}
.fig.tab{padding-bottom:18px}
.fig.tab .ft{margin-bottom:12px}
.tab .numtab th{white-space:normal;vertical-align:bottom}
.tab .numtab td:first-child{white-space:normal;min-width:7.5em}
.formula{overflow-x:auto;margin:1.4em 0 1.6em;padding:6px 0}
math{font-family:"STIX Two Math","Cambria Math","Latin Modern Math",math}
.formula math{font-size:1.25em}
@media (max-width:700px){.formula math{font-size:min(1em,3.6vw)}}
footer{padding:36px 0 56px;font-size:14px;color:var(--ink-2);border-top:1px solid var(--line)}
footer p{margin:0;max-width:80ch}
@media (max-width:600px){body{font-size:17px}.fig{padding-inline:14px}.numtab{font-size:13px}}
@media print{.topbar,.get,details.tv,#tip{display:none}.hero{background:none;color:#000}.fig{break-inside:avoid}}
"""

ICON_DL = ('<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 2.5v8M4.5 7 8 10.5 '
           '11.5 7M3 13.5h10" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" '
           'stroke-linejoin="round"/></svg>')
ICON_GH = ('<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M5.5 4.5 2 8l3.5 3.5M10.5 '
           '4.5 14 8l-3.5 3.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" '
           'stroke-linejoin="round"/></svg>')


def words(md_blocks):
    n = 0
    for kind, payload in md_blocks:
        if kind == "p":
            n += len(LINK.sub(r"\1", payload).split())
    return n


def build_body(lang, doc, digits, cent, size_text, expect):
    t = T[lang]
    ids = SECTION_IDS[lang]
    sections, cur, charts = [], None, []
    for kind, payload in doc["blocks"]:
        if kind == "h2":
            cur = {"id": ids[sum(1 for s in sections if s["id"])], "title": payload, "html": []}
            sections.append(cur)
            continue
        if cur is None:
            cur = {"id": None, "title": None, "html": []}
            sections.append(cur)
        if kind == "p":
            cur["html"].append(f"<p>{link_scripts(md_inline(payload))}</p>")
        elif kind == "refh":
            cur["html"].append(f'<p class="refh">{md_inline(payload)}</p>')
        elif kind == "ul":
            items = list(payload)
            if cur["id"] == "sources" and cur["html"] and "refh" in cur["html"][-1] and items[0].startswith("Python 3"):
                items.append(t["software_extra"])
            lis = "".join(f"<li>{link_scripts(md_inline(i))}</li>" for i in items)
            cls = "refs" if cur["id"] == "sources" else "items"
            cur["html"].append(f'<ul class="{cls}">{lis}</ul>')
        elif kind in ("fig", "chart"):            # fig: the doc export's placeholder, charts in CHARTS order
            cid = CHARTS[lang][len(charts)] if kind == "fig" else payload["id"]
            note = payload if kind == "fig" else payload["note"]
            charts.append(cid)
            maker, data = {"digits": (chart_digits, digits), "centuries": (chart_centuries, cent)}[cid]
            cur["html"].append(maker(lang, data, note))
        elif kind == "table":
            cur["html"].append(essay_table(lang, payload, expect))
        elif kind == "math":
            cur["html"].append(f'<div class="formula">{latex_mathml(payload)}</div>')
    titled = [s for s in sections if s["id"]]
    assert len(titled) == len(ids), f"{lang}: expected {len(ids)} sections, got {len(titled)}"
    assert charts == CHARTS[lang], f"{lang}: expected charts {CHARTS[lang]}, got {charts}"
    # the Method section ends with where to find the data and the code
    method = next(s for s in sections if s["id"] == "method")
    method["html"].append("<p>" + md_inline(t["data_code"].format(
        xlsx=URL["en"] + XLSX, repo=REPO, size=size_text)) + "</p>")

    def render(s, level_cls=""):
        head = f'<h2>{md_inline(s["title"])}</h2>' if s["title"] else ""
        sid = f' id="{s["id"]}"' if s["id"] else ""
        return f'<section{sid}{level_cls}>{head}\n' + "\n".join(s["html"]) + "\n</section>"

    split = next(i for i, s in enumerate(sections) if s["id"] == NOTES_FROM)
    essay = "\n".join(render(s) for s in sections[:split])
    notes = "\n".join(render(s) for s in sections[split:])
    return essay, notes


def head(lang, doc, size_text, records, n_words, js_name):
    t = T[lang]
    url, other = URL[lang], URL["tr" if lang == "en" else "en"]
    og = f"{BASE}og_{lang}.png?v={OG_VERSION}"
    article = {
        "@type": "Article", "@id": url + "#article", "url": url, "mainEntityOfPage": url,
        "headline": doc["title"].replace("'", "\u2019"), "name": t["title_tag"], "description": t["description"],
        "keywords": t["keywords"], "inLanguage": lang, "datePublished": PUBLISHED, "dateModified": MODIFIED[lang],
        "wordCount": n_words,
        "image": {"@type": "ImageObject", "url": f"{BASE}og_{lang}.png", "width": 1200, "height": 630},
        "author": PERSON, "publisher": PERSON,
        "isPartOf": {"@type": "WebSite", "name": "Duru \u00dcnalan", "url": SITE + "/"},
        "isBasedOn": [MET_DATA, CMA_DATA], "citation": CITATIONS + CITATIONS_EXTRA[lang],
        "about": [{"@type": "Thing", "name": n, "sameAs": s} for n, s in t["about"]],
        "mentions": [{"@type": "Museum", "name": "The Metropolitan Museum of Art", "url": "https://www.metmuseum.org/"},
                     {"@type": "Museum", "name": "Cleveland Museum of Art", "url": "https://www.clevelandart.org/"}],
    }
    if lang == "en":
        article["workTranslation"] = {"@id": URL["tr"] + "#article"}
    else:
        article["translationOfWork"] = {"@id": URL["en"] + "#article"}
    dataset = {
        "@type": "Dataset", "@id": url + "#data", "url": url, "name": t["ds_name"],
        "description": t["ds_desc"].format(rec=num(records, lang, 0)), "keywords": t["keywords"],
        "inLanguage": lang, "creator": PERSON, "dateModified": DATA_MODIFIED, "isAccessibleForFree": True,
        "license": "https://creativecommons.org/publicdomain/zero/1.0/",
        "isBasedOn": [MET_DATA, CMA_DATA], "variableMeasured": t["ds_vars"],
        "distribution": [{"@type": "DataDownload", "contentUrl": BASE + XLSX, "contentSize": size_text,
                          "encodingFormat": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"}],
    }
    code = {"@type": "SoftwareSourceCode", "@id": REPO, "name": "circa", "codeRepository": REPO,
            "programmingLanguage": "Python", "license": "https://opensource.org/licenses/MIT", "author": PERSON}
    crumbs = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": t["home_name"], "item": t["home"]},
        {"@type": "ListItem", "position": 2, "name": doc["title"].replace("'", "\u2019"), "item": url}]}
    ld = json.dumps({"@context": "https://schema.org", "@graph": [article, dataset, code, crumbs]},
                    ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    title = doc["title"].replace("'", "\u2019")
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(t["title_tag"])}</title>
<meta name="description" content="{esc(t["description"])}">
<meta name="author" content="Duru Ünalan">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta name="theme-color" content="#2a1320">
<meta name="color-scheme" content="light dark">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{URL["en"]}">
<link rel="alternate" hreflang="tr" href="{URL["tr"]}">
<link rel="alternate" hreflang="x-default" href="{URL["en"]}">
<link rel="icon" href="{SITE}/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="{SITE}/apple-touch-icon.png">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Duru Ünalan">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(t["description"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(t["og_alt"])}">
<meta property="og:locale" content="{t["og_locale"]}">
<meta property="og:locale:alternate" content="{t["og_locale_alt"]}">
<meta property="article:published_time" content="{PUBLISHED}">
<meta property="article:modified_time" content="{MODIFIED[lang]}">
<meta property="article:author" content="{SITE}/">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(t["description"])}">
<meta name="twitter:image" content="{og}">
<meta name="twitter:image:alt" content="{esc(t["og_alt"])}">
<link rel="stylesheet" href="/fonts/fonts.css?v=1">
<script type="application/ld+json">{ld}</script>
<style>{CSS}</style>
<script src="/circa/{js_name}" defer></script>
</head>'''


def page(lang, doc, digits, cent, size_text, records, js_name, expect):
    t = T[lang]
    essay, notes = build_body(lang, doc, digits, cent, size_text, expect)
    blocks = doc["blocks"]
    split = [i for i, b in enumerate(blocks) if b[0] == "h2"][SECTION_IDS[lang].index(NOTES_FROM)]
    n_words = words(blocks)
    minutes = max(1, round(words(blocks[:split]) / WPM[lang]))
    cards = "".join(
        f'<div class="lbl"><p class="d">ca. 170<em>{d}</em></p><p class="n">{n}</p></div>' for d, n in t["cards"])
    title = md_inline(doc["title"])
    updated = (f' \u00b7 <time datetime="{MODIFIED[lang]}">{esc(t["updated"])}</time>' if t["updated"] else "")
    en_cur = ' aria-current="page"' if lang == "en" else ""
    tr_cur = ' aria-current="page"' if lang == "tr" else ""
    return head(lang, doc, size_text, records, n_words, js_name) + f'''
<body>
<header class="topbar">
  <div class="wrap">
    <a class="brand" href="{t["home"]}">duruunalan.com</a>
    <nav class="langs" aria-label="{esc(t["lang_nav"])}">
      <a href="/circa/" hreflang="en" lang="en" title="{t["en_title"]}"{en_cur}>EN</a>
      <a href="/circa/tr/" hreflang="tr" lang="tr" title="{t["tr_title"]}"{tr_cur}>TR</a>
    </nav>
  </div>
</header>

<section class="hero">
  <div class="wrap">
    <div>
      <p class="eyebrow">{esc(t["eyebrow"])}</p>
      <h1>{title}</h1>
      <p class="dek">{md_inline(doc["dek"])}</p>
      <p class="meta"><time datetime="{PUBLISHED}">{esc(t["date"])}</time>{updated} \u00b7 {esc(t["read"].format(n=minutes))}</p>
      <p class="get"><a class="dl" href="/circa/{XLSX}" download>{ICON_DL}<span>{esc(t["dl"].format(size=size_text))}</span></a><a class="dl" href="{REPO}">{ICON_GH}<span>{esc(t["gh"])}</span></a></p>
    </div>
    <aside class="labels" aria-label="{esc(t["cards_aria"])}">{cards}<p class="lnote">{esc(t["cards_note"])}</p></aside>
  </div>
</section>

<main>
<article class="essay">
<div class="wrap"><div class="col">
{essay}
</div></div>
<div class="notes"><div class="wrap"><div class="col">
{notes}
</div></div></div>
</article>
</main>

<footer><div class="wrap"><div class="col">
  <p>{esc(t["footer"])} <a href="{t["home"]}">duruunalan.com</a></p>
</div></div></footer>

<div id="tip" role="tooltip" hidden></div>
</body>
</html>
'''


# ── checks ────────────────────────────────────────────────────────────────

class Visible(HTMLParser):
    """Collects text a reader can see or hear: text nodes and the attributes that show."""
    SHOWN = {"title", "aria-label", "alt", "data-tip", "placeholder"}
    SHOWN_META = {"description", "author", "og:site_name", "og:title", "og:description", "og:image:alt",
                  "twitter:title", "twitter:description", "twitter:image:alt"}

    def __init__(self):
        super().__init__()
        self.skip, self.parts, self.ld, self.in_ld = 0, [], [], False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("style", "script"):
            self.skip += 1
            self.in_ld = a.get("type") == "application/ld+json"
        if tag == "meta" and (a.get("name") or a.get("property")) in self.SHOWN_META:
            self.parts.append(a.get("content") or "")
        for k, v in attrs:
            if k in self.SHOWN and v:
                self.parts.append(v)

    def handle_endtag(self, tag):
        if tag in ("style", "script"):
            self.skip -= 1

    def handle_data(self, data):
        if self.skip and self.in_ld:
            self.ld.append(data)
        elif not self.skip:
            self.parts.append(data)


def json_strings(x):
    if isinstance(x, dict):
        for v in x.values():
            yield from json_strings(v)
    elif isinstance(x, list):
        for v in x:
            yield from json_strings(v)
    elif isinstance(x, str):
        yield x


def check(page_html, where):
    v = Visible()
    v.feed(page_html)
    text = " ".join(v.parts)
    for allowed in ALLOWED:
        text = text.replace(allowed, "")
    problems = []
    for ch in DASHES + "?":
        for m in re.finditer(re.escape(ch), text):
            problems.append(f"{where}: {ch!r} in ...{text[max(0, m.start() - 40):m.end() + 40]}...")
    for s in json_strings(json.loads("".join(v.ld).replace("<\\/", "</"))):
        if s.startswith("http") or re.fullmatch(r"\d{4}-\d{2}-\d{2}", s) or "/" in s and " " not in s:
            continue
        for ch in DASHES:
            if ch in s:
                problems.append(f"{where}: dash in structured data: {s[:80]}")
    for bad in ("\\_", "**", "](", "&#91;"):
        if bad in text:
            problems.append(f"{where}: markdown left over: {bad}")
    if re.search(r"<script(?![^>]*\bsrc=)(?![^>]*application/ld\+json)", page_html):
        problems.append(f"{where}: inline script")
    return problems


# ── main ──────────────────────────────────────────────────────────────────

def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=".", help="repository root (default: current folder)")
    args = ap.parse_args()
    root = Path(args.root).resolve()
    out = root / "site" / "circa"
    xlsx = out / XLSX
    if not xlsx.exists():
        sys.exit(f"missing {xlsx}: run scripts/export_excel.py first")
    mb = xlsx.stat().st_size / 1e6
    records = xlsx_records(xlsx)
    digits, cent = load_data(root)
    expect = load_tables(root, cent)

    js = (root / "web" / "circa.js").read_bytes()
    js_name = f"circa.js?v={hashlib.sha256(js).hexdigest()[:10]}"
    (out / "circa.js").write_bytes(js)

    problems = []
    for lang in ("en", "tr"):
        doc = parse_md((root / "essay" / f"essay_{lang}.md").read_text(encoding="utf-8"))
        size_text = num(mb, lang, 1) + " MB"
        html_text = page(lang, doc, digits, cent, size_text, records, js_name, expect)
        dest = out / ("index.html" if lang == "en" else "tr/index.html")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(html_text, encoding="utf-8")
        problems += check(html_text, dest.relative_to(root).as_posix())
        print(f"wrote {dest.relative_to(root)} ({len(html_text.encode()):,} bytes)")
    print(f"wrote site/circa/circa.js; Excel: {records:,} records, {mb:.1f} MB")
    if problems:
        print("\n".join(problems))
        sys.exit(1)
    print(f"checks: no dashes or question marks apart from {len(ALLOWED)} allowed phrases, no markdown left, no inline scripts")


if __name__ == "__main__":
    main()
