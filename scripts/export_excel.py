#!/usr/bin/env python3
"""The cleaned data as one Excel file: site/circa/museum_circa_dates.xlsx

Reads the record file written by yuvarlak_yillar.py (--records) and the result
tables in results/, and writes one workbook:

  README, README_TR   what the file holds, sources, licence, selection rules
  Columns             every column of the Records sheet, in English and Turkish
  Records             every "ca." and "dated" record that passed the selection, one row each
  Bare years          bare year records and units per year, the baseline of the essay
  Last digits         units by last digit of the year (chart 1 of the essay)
  Whipple index       the index with its 95% interval for each group
  Centuries           share ending in 0 by century and maker (chart 2)
  Departments         departments with at least 100 units
  Label counts        exact label counts used in the opening of the essay
  Before common era   rounding step for one year dates before the common era
  Met ranges          the range the Met stores behind a "ca." year

Needs XlsxWriter. Usage:

  python3 scripts/export_excel.py --records data/records.csv --results results \
      --out site/circa/museum_circa_dates.xlsx
"""

import argparse
import csv
import json
import os

import xlsxwriter

ESSAY = {"en": "https://duruunalan.com/circa/", "tr": "https://duruunalan.com/circa/tr/"}
REPO = "https://github.com/mfduru/circa"
SOURCES = [
    ("The Metropolitan Museum of Art, Open Access CSV (MetObjects.csv)",
     "Version of 30 November 2026, commit edaffe3. CC0.", "https://github.com/metmuseum/openaccess"),
    ("The Cleveland Museum of Art, Open Access CSV (data.csv)",
     "Version of 4 December 2026, commit 06d5081. CC0.", "https://github.com/ClevelandMuseumArt/openaccess"),
]

# name, type, English, Turkish
COLUMNS = [
    ("museum", "text", "Met or Cleveland.", "Met ya da Cleveland."),
    ("object_id", "number", "The museum's own record ID (Object ID at the Met, id at Cleveland).",
     "Müzenin kendi kayıt numarası (Met'te Object ID, Cleveland'da id)."),
    ("accession_number", "text", "Accession number as the museum gives it.", "Müzenin verdiği envanter numarası."),
    ("lot", "text", "First two parts of the accession number: 1962.279 for 1962.279.12. Records of one lot came in together.",
     "Envanter numarasının ilk iki parçası: 1962.279.12 için 1962.279. Aynı partinin kayıtları müzeye birlikte girmiş."),
    ("date_text", "text", "The date line exactly as the museum writes it.", "Tarih satırı, müzenin yazdığı biçimde."),
    ("date_kind", "text",
     "exact: a bare year (1853). circa: one year with ca., c. or circa (ca. 1850). dated: the Met's \"dated 1598\", "
     "a year read off the object. circa_bc: one year with ca. before the common era.",
     "exact: yalın yıl (1853). circa: ca., c. ya da circa ile tek yıl (ca. 1850). dated: Met'in \"dated 1598\" "
     "yazdığı, yılı eserin üstünden okunan kayıt. circa_bc: ortak çağdan önce ca. ile tek yıl."),
    ("era", "text", "CE for years 1000 → 1999, BCE for years before the common era.",
     "1000 → 1999 arası yıllar için CE, ortak çağdan önceki yıllar için BCE."),
    ("year", "number", "The year in the date line. For BCE rows, the number as written (1500 means 1500 BCE).",
     "Tarih satırındaki yıl. BCE satırlarında yazılan sayı (1500, MÖ 1500 demek)."),
    ("last_digit", "number", "Last digit of the year.", "Yılın son rakamı."),
    ("ends_in_0_or_5", "TRUE/FALSE", "TRUE when the year is a multiple of five: a round year in the essay.",
     "Yıl beşin katıysa TRUE: yazıdaki anlamıyla yuvarlak yıl."),
    ("counted_unit", "TRUE/FALSE",
     "TRUE for the first record of each date_kind, lot and year. Filter on TRUE to get the units behind the whole "
     "museum numbers. Group numbers (maker, century, department) count each lot and year once inside the group, "
     "so a group filter on this column can differ by a few units.",
     "Her date_kind, parti ve yıl için ilk kayıtta TRUE. Müzenin bütününe ait sayıların birimleri için TRUE süzün. "
     "Grup sayıları (yapan, yüzyıl, bölüm) her parti ve yılı grubun içinde bir kez sayar, bu yüzden bu sütunla "
     "yapılan bir grup süzmesi birkaç birim farklı çıkabilir."),
    ("maker_recorded", "TRUE/FALSE",
     "FALSE when the maker field is empty or holds only phrases such as Unknown, Unidentified or Anonymous. "
     "Workshops and manufacturers count as names.",
     "Yapan alanı boşsa ya da yalnızca Unknown, Unidentified, Anonymous gibi ifadeler taşıyorsa FALSE. "
     "Atölye ve üretici adları isim sayılır."),
    ("maker", "text", "Artist Display Name at the Met, creators at Cleveland.", "Met'te Artist Display Name, Cleveland'da creators."),
    ("department", "text", "Curatorial department.", "Müzedeki bölüm."),
    ("title", "text", "Title of the object.", "Eserin adı."),
    ("begin_year", "number", "Met only: Object Begin Date, the start of the range the Met stores for searching.",
     "Yalnızca Met: Object Begin Date, Met'in aramalar için sakladığı aralığın başı."),
    ("end_year", "number", "Met only: Object End Date, the end of that range.", "Yalnızca Met: Object End Date, o aralığın sonu."),
    ("highlight", "TRUE/FALSE", "Met only: Is Highlight, the Met's flag for popular and important artworks.",
     "Yalnızca Met: Is Highlight, Met'in popüler ve önemli eserler için koyduğu işaret."),
]

# Object pages follow one pattern, so the file leaves the link out to stay small.
LINKS = {
    "en": "Object pages: at the Met https://www.metmuseum.org/art/collection/search/ followed by object_id, at "
          "Cleveland https://clevelandart.org/art/ followed by accession_number. In Excel: "
          "=HYPERLINK(\"https://www.metmuseum.org/art/collection/search/\"&B2) for a Met row.",
    "tr": "Eser sayfaları: Met'te https://www.metmuseum.org/art/collection/search/ ve ardından object_id, "
          "Cleveland'da https://clevelandart.org/art/ ve ardından accession_number. Excel'de bir Met satırı için: "
          "=HYPERLINK(\"https://www.metmuseum.org/art/collection/search/\"&B2).",
}

README = {
    "en": [
        ("title", "Art history's margin of error: cleaned data"),
        ("", f"The records and tables behind the essay Art history's margin of error, {ESSAY['en']} "
             f"(Turkish: {ESSAY['tr']}). The essay applies Whipple's index, a census test for rounded ages, "
             "to the creation dates in the open data of two museums."),
        ("head", "Sources"),
        *[("", f"{name}. {ver} {url}") for name, ver, url in SOURCES],
        ("", "Both datasets are released under CC0. This file is shared under CC0 1.0 as well: "
             "anyone may use it without asking."),
        ("head", "Selection"),
        ("", "Only date lines written as one single year were kept. A bare year (1853) counts as exact. "
             "A year written with ca., c. or circa (ca. 1850) counts as estimated (circa)."),
        ("", "Years 1000 → 1999 only, so every last digit appears in the same number of years. "
             "One year dates before the common era are kept as circa_bc rows."),
        ("", "Date ranges, centuries and other forms were left out."),
        ("head", "Counting unit"),
        ("", "Some objects are catalogued in parts, and some gifts bring hundreds of records with the same date. "
             "So records from the same acquisition lot that carry the same year are counted once. "
             "The lot is the first two parts of the accession number."),
        ("", "Units at the Met: {met_circa} estimated and {met_exact} exact. At Cleveland: {cle_circa} and {cle_exact}."),
        ("", "The Records sheet holds every estimated record, one row each ({rows} rows): circa, dated and circa_bc. "
             "The {exact_rows} bare year records are the baseline. They appear in the Bare years sheet as records "
             "and units per year. The script writes them one by one with its records option."),
        ("head", "Measures"),
        ("", "Whipple's index = 500 × the share of years ending in 0 or 5. 100 means no rounding, 500 means "
             "every year ends in 0 or 5. The UN calls below 105 highly accurate and 175 or more very rough."),
        ("", "Rounded share = (index minus 100) / 400. It assumes rounders always pick a multiple of five "
             "and everyone else has evenly spread last digits."),
        ("", "Intervals are 95% Wilson intervals for the share, carried over to the index."),
        ("", LINKS["en"]),
        ("head", "Sheets"),
        ("", "Columns: every column of the Records sheet. Records: one row per estimated record. Bare years: "
             "the baseline per year. Last digits: chart 1. "
             "Whipple index: the index per group. Centuries: chart 2. Departments, Label counts, "
             "Before common era and Met ranges: the other numbers in the essay."),
        ("head", "Rebuild"),
        ("", f"Code: {REPO}. Analysis: Python 3, standard library only (scripts/yuvarlak_yillar.py). "
             "This file: scripts/export_excel.py with XlsxWriter."),
        ("", "Independent analysis of open data. It is not affiliated with or endorsed by either museum."),
    ],
    "tr": [
        ("title", "Sanat tarihinin hata payı: temizlenmiş veri"),
        ("", f"Sanat tarihinin hata payı yazısının dayandığı kayıtlar ve tablolar, {ESSAY['tr']} "
             f"(İngilizcesi: {ESSAY['en']}). Yazı, nüfus sayımlarında yuvarlanan yaşları ölçen Whipple "
             "endeksini iki müzenin açık verisindeki yapım tarihlerine uyguluyor."),
        ("head", "Kaynaklar"),
        ("", f"The Metropolitan Museum of Art, Open Access CSV (MetObjects.csv). 30 Kasım 2026 sürümü, "
             f"commit edaffe3. CC0. {SOURCES[0][2]}"),
        ("", f"The Cleveland Museum of Art, Open Access CSV (data.csv). 4 Aralık 2026 sürümü, commit 06d5081. "
             f"CC0. {SOURCES[1][2]}"),
        ("", "İki veri seti de CC0 ile yayımlanıyor. Bu dosya da CC0 1.0 ile paylaşılıyor: herkes izin "
             "almadan kullanabilir."),
        ("head", "Seçim"),
        ("", "Yalnızca tek bir yıl olarak yazılmış tarihler alındı. Yalın yıl (1853) kesin sayılır. ca., c. ya da "
             "circa ile yazılan yıl (ca. 1850) tahmini (circa) sayılır."),
        ("", "Yalnızca 1000 → 1999 arası yıllar, böylece her son rakam aynı sayıda yılda görünüyor. Ortak çağdan "
             "önceki tek yıllık tarihler circa_bc satırları olarak duruyor."),
        ("", "Tarih aralıkları, yüzyıllar ve diğer biçimler dışarıda kaldı."),
        ("head", "Sayma birimi"),
        ("", "Bazı eserler parça parça kataloglanıyor, bazı bağışlar aynı tarihli yüzlerce kayıt getiriyor. Bu yüzden "
             "aynı alım partisinden gelip aynı yılı taşıyan kayıtlar bir kez sayıldı. Parti, envanter numarasının "
             "ilk iki parçası."),
        ("", "Met'te {met_circa} tahmini ve {met_exact} kesin birim var. Cleveland'da {cle_circa} ve {cle_exact}."),
        ("", "Records sayfası her tahmini kaydı tek satırda veriyor ({rows} satır): circa, dated ve circa_bc. "
             "{exact_rows} yalın yıl kaydı karşılaştırma tabanı. Bunlar Bare years sayfasında yıl başına kayıt ve "
             "birim sayısı olarak duruyor. Betik, records seçeneğiyle bunları da tek tek yazıyor."),
        ("head", "Ölçüler"),
        ("", "Whipple endeksi = 500 × sonu 0 ya da 5 olan yılların payı. 100 yuvarlama yok, 500 her yıl 0 ya da 5 "
             "ile bitiyor demek. BM 105'in altını yüksek doğrulukta, 175 ve üstünü çok kaba veri sayıyor."),
        ("", "Yuvarlanan pay = (endeks eksi 100) / 400. Yuvarlayanların hep beşin katını seçtiğini, ötekilerin son "
             "rakamının eşit dağıldığını varsayar."),
        ("", "Aralıklar, pay için yüzde 95 Wilson aralığı; endekse aynen taşındı."),
        ("", LINKS["tr"]),
        ("head", "Sayfalar"),
        ("", "Columns: Records sayfasının sütunları. Records: tahmini kayıt başına bir satır. Bare years: yıl başına "
             "karşılaştırma tabanı. Last digits: 1. grafik. "
             "Whipple index: grup başına endeks. Centuries: 2. grafik. Departments, Label counts, Before common era "
             "ve Met ranges: yazıdaki diğer sayılar."),
        ("head", "Yeniden üretmek"),
        ("", f"Kod: {REPO}. Analiz: Python 3, yalnızca standart kütüphane (scripts/yuvarlak_yillar.py). "
             "Bu dosya: XlsxWriter ile scripts/export_excel.py."),
        ("", "Açık veriyle yapılmış bağımsız bir analiz. İki müzeyle de bağı yok, müzelerin onayını taşımıyor."),
    ],
}

NUM = {"object_id", "year", "last_digit", "begin_year", "end_year"}
BOOL = {"ends_in_0_or_5", "counted_unit", "maker_recorded", "highlight"}
WIDTH = {"museum": 10, "object_id": 10, "accession_number": 18, "lot": 12, "date_text": 14, "date_kind": 10,
         "era": 6, "year": 7, "last_digit": 9, "ends_in_0_or_5": 13, "counted_unit": 12, "maker_recorded": 14,
         "maker": 34, "department": 26, "title": 48, "begin_year": 10, "end_year": 9, "highlight": 9}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--records", required=True)
    ap.add_argument("--results", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)

    res = json.load(open(os.path.join(a.results, "results.json"), encoding="utf-8"))
    bare = {}  # (museum, year) -> [records, units]
    total = exact_rows = 0
    with open(a.records, encoding="utf-8", newline="") as f:
        for rec in csv.DictReader(f):
            if rec["date_kind"] == "exact":
                exact_rows += 1
                b = bare.setdefault((rec["museum"], int(rec["year"])), [0, 0])
                b[0] += 1
                b[1] += rec["counted_unit"] == "TRUE"
            else:
                total += 1
    lots = lambda museum, kind: res["museums"][museum]["lots"][kind]["n"]
    counts = {"rows": total, "exact_rows": exact_rows, "met_circa": lots("Met", "circa"), "met_exact": lots("Met", "exact"),
              "cle_circa": lots("Cleveland", "circa"), "cle_exact": lots("Cleveland", "exact")}
    as_text = {"en": lambda v: f"{v:,}", "tr": lambda v: f"{v:,}".replace(",", ".")}
    table = lambda name: list(csv.DictReader(open(os.path.join(a.results, name), encoding="utf-8")))

    wb = xlsxwriter.Workbook(a.out, {"strings_to_urls": False, "strings_to_formulas": False,
                                     "strings_to_numbers": False})
    wb.set_properties({"title": "Art history's margin of error: cleaned data", "author": "Duru Ünalan",
                       "subject": "Rounded circa dates in the Met and Cleveland open access data",
                       "keywords": "museum data, circa dates, Whipple index, age heaping, open access",
                       "comments": f"{ESSAY['en']} · {REPO}"})
    F = {
        "title": wb.add_format({"bold": True, "font_size": 16}),
        "head": wb.add_format({"bold": True, "font_size": 12, "top": 1, "top_color": "#d6c3c8"}),
        "wrap": wb.add_format({"text_wrap": True, "valign": "top"}),
        "th": wb.add_format({"bold": True, "bg_color": "#2a1320", "font_color": "#fff5ec", "border": 0,
                             "text_wrap": True, "valign": "vcenter"}),
        "int": wb.add_format({"num_format": "#,##0"}),
        "pct": wb.add_format({"num_format": "0.0%"}),
        "w": wb.add_format({"num_format": "0.0"}),
        "plain": wb.add_format({}),
    }

    for lang, sheet in (("en", "README"), ("tr", "README_TR")):
        ws = wb.add_worksheet(sheet)
        ws.set_column(0, 0, 120, F["wrap"])
        ws.hide_gridlines(2)
        filled = {k: as_text[lang](v) for k, v in counts.items()}
        for i, (kind, text) in enumerate(README[lang]):
            ws.write_string(i, 0, text.format(**filled), F[kind] if kind else F["wrap"])

    ws = wb.add_worksheet("Columns")
    ws.set_column(0, 0, 18)
    ws.set_column(1, 1, 11)
    ws.set_column(2, 3, 70, F["wrap"])
    for c, h in enumerate(("column", "type", "meaning", "anlamı")):
        ws.write_string(0, c, h, F["th"])
    for r, row in enumerate(COLUMNS, start=1):
        for c, v in enumerate(row):
            ws.write_string(r, c, v, F["wrap"] if c >= 2 else F["plain"])
    ws.freeze_panes(1, 0)

    # Records: one row per record, typed cells.
    ws = wb.add_worksheet("Records")
    fields = [c[0] for c in COLUMNS]
    for c, h in enumerate(fields):
        ws.write_string(0, c, h, F["th"])
        ws.set_column(c, c, WIDTH[h])
    n = 0
    with open(a.records, encoding="utf-8", newline="") as f:
        for rec in csv.DictReader(f):
            if rec["date_kind"] == "exact":
                continue
            n += 1
            for c, h in enumerate(fields):
                v = rec[h]
                if v == "":
                    continue
                if h in NUM:
                    ws.write_number(n, c, int(v))
                elif h in BOOL:
                    ws.write_boolean(n, c, v == "TRUE")
                else:
                    ws.write_string(n, c, v)
    ws.freeze_panes(1, 0)
    ws.autofilter(0, 0, n, len(fields) - 1)
    ws.ignore_errors({"number_stored_as_text": f"C1:D{n + 1}"})

    def sheet(name, header, rows, fmts, widths):
        w = wb.add_worksheet(name)
        for c, h in enumerate(header):
            w.write_string(0, c, h, F["th"])
            w.set_column(c, c, widths[c])
        for r, row in enumerate(rows, start=1):
            for c, v in enumerate(row):
                if v is None or v == "":
                    continue
                if isinstance(v, (int, float)):
                    w.write_number(r, c, v, F[fmts[c]])
                else:
                    w.write_string(r, c, str(v))
        w.freeze_panes(1, 0)
        w.autofilter(0, 0, max(len(rows), 1), len(header) - 1)
        return w

    museums = list(res["museums"])
    sheet("Bare years", ["museum", "year", "last_digit", "records", "units"],
          [[m, y, y % 10, *bare.get((m, y), [0, 0])] for m in museums for y in range(1000, 2000)],
          ["plain", "plain", "plain", "int", "int"], [11, 7, 10, 9, 8])

    num = lambda v: float(v) if "." in v else int(v)
    digits = table("last_digits.csv")
    sheet("Last digits", ["museum", "unit", "date_kind", "last_digit", "count", "share"],
          [[d["museum"], d["unit"], d["group"], int(d["digit"]), int(d["count"]), float(d["share"])] for d in digits],
          ["plain", "plain", "plain", "plain", "int", "pct"], [11, 9, 10, 10, 10, 9])

    rows = []
    for museum, m in res["museums"].items():
        for unit in ("lots", "objects"):
            for key, w in m[unit].items():
                kind, _, group = key.partition("_")
                group = {"": "all", "named": "maker recorded", "anonymous": "no maker recorded"}[group]
                rows.append([museum, unit, kind, group, w["n"], w["share_end_0"], w["share_end_0_or_5"],
                             w["share_mult_100"], w["whipple"], w["whipple_lo"], w["whipple_hi"], w["rounded_share"]])
    for label, w in res["museums"]["Met"]["circa_highlight"].items():
        rows.append(["Met", "lots", "circa", "highlights" if label == "highlight" else "not highlights", w["n"],
                     w["share_end_0"], w["share_end_0_or_5"], w["share_mult_100"], w["whipple"], w["whipple_lo"],
                     w["whipple_hi"], w["rounded_share"]])
    sheet("Whipple index",
          ["museum", "unit", "date_kind", "group", "units", "share ending in 0", "share ending in 0 or 5",
           "share multiple of 100", "Whipple's index", "interval low", "interval high", "rounded share"],
          rows, ["plain", "plain", "plain", "plain", "int", "pct", "pct", "pct", "w", "w", "w", "pct"],
          [11, 9, 10, 16, 9, 12, 13, 13, 11, 10, 10, 10])

    cent = table("centuries_by_maker.csv")
    sheet("Centuries", ["museum", "century", "start", "group", "units", "share ending in 0", "interval low",
                        "interval high", "Whipple's index"],
          [[c["museum"], c["century"], int(c["start"]), c["group"], int(c["n"]), float(c["share_end_0"]),
            float(c["share_end_0_lo"]), float(c["share_end_0_hi"]), float(c["whipple"])] for c in cent],
          ["plain", "plain", "plain", "plain", "int", "pct", "pct", "pct", "w"], [11, 13, 7, 18, 8, 12, 11, 11, 11])

    deps = table("departments.csv")
    sheet("Departments", ["museum", "department", "units", "Whipple's index", "share ending in 0", "units, maker recorded",
                          "index, maker recorded", "units, no maker recorded", "index, no maker recorded"],
          [[d["museum"], d["department"], int(d["n"]), float(d["whipple"]), float(d["share_end_0"]),
            num(d["n_named"]) if d["n_named"] else None, num(d["whipple_named"]) if d["whipple_named"] else None,
            num(d["n_anonymous"]) if d["n_anonymous"] else None,
            num(d["whipple_anonymous"]) if d["whipple_anonymous"] else None] for d in deps],
          ["plain", "plain", "int", "w", "pct", "int", "w", "int", "w"], [11, 40, 8, 11, 12, 12, 12, 14, 14])

    rows = []
    for museum, m in res["museums"].items():
        for label, count in m["label_counts"].items():
            rows.append([museum, label, count])
    sheet("Label counts", ["museum", "date line", "records"], rows, ["plain", "plain", "int"], [11, 14, 10])

    rows = []
    for museum, m in res["museums"].items():
        if "circa_bc" in m:
            b = m["circa_bc"]
            rows.append([museum, "all departments", "records", b["n"], b["share_mult_10"], None, b["share_mult_100"]])
    for dep, b in res["museums"]["Met"]["circa_bce_by_department_lots"].items():
        rows.append(["Met", dep, "lots", b["n"], b["share_mult_10"], b["share_mult_50"], b["share_mult_100"]])
    sheet("Before common era", ["museum", "department", "unit", "count", "share multiple of 10",
                                "share multiple of 50", "share multiple of 100"],
          rows, ["plain", "plain", "plain", "int", "pct", "pct", "pct"], [11, 22, 9, 8, 14, 14, 15])

    rows = []
    for unit, r in res["museums"]["Met"]["circa_range"].items():
        widths = "; ".join(f"{w} years: {c:,}" for w, c in r["most_common_widths"])
        rows.append([unit, r["n"], r["share_plus_minus_5"], widths])
    sheet("Met ranges", ["unit", "ca. years", "share stored as year ± 5", "most common range widths"],
              rows, ["plain", "int", "pct", "plain"], [9, 10, 16, 70])

    wb.close()
    print(f"{a.out}: {n:,} records, {os.path.getsize(a.out) / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
