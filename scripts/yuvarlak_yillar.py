#!/usr/bin/env python3
"""Round years in museum object dates.

Applies the demographers' age heaping test (Whipple's index) to the
creation dates in two open museum datasets:

  * The Metropolitan Museum of Art Open Access CSV (CC0)
    https://github.com/metmuseum/openaccess
  * The Cleveland Museum of Art Open Access CSV (CC0)
    https://github.com/ClevelandMuseumArt/openaccess

Standard library only. Usage:

  python3 -I scripts/yuvarlak_yillar.py --met MetObjects.csv --cma data.csv --out results \
      --records data/records.csv

Writes results/last_digits.csv, results/centuries_by_maker.csv,
results/departments.csv and results/results.json, and prints a summary.
With --records it also writes every record that passed the selection,
one row per record, which export_excel.py turns into the Excel file.

Method in short:
  1. Keep the dates written as one single year, in two groups:
     "exact" : the label is a bare year, e.g. "1853"
     "circa" : the label is "ca." or "c." plus one year, e.g. "ca. 1850"
  2. Look only at years 1000 to 1999: whole decades, so every last digit
     has the same number of chances.
  3. Count units two ways:
     objects : every record once
     lots    : every (acquisition lot, year) pair once. The lot is the
               first two parts of the accession number (1962.279.12 gives
               1962.279). One manuscript catalogued page by page, or
               1,800 cards from one gift, then counts once.
  4. Whipple's index = 100 * (dates ending in 0 or 5) / (all dates / 5).
     100 means no preference for 0 and 5, 500 means only 0 and 5.
     UN Demographic Yearbook, notes to table 1c, gives the bands:
     below 105 highly accurate, 175 and more very rough.
  5. Share rounded beyond chance: p = (s minus 0.2) / 0.8 = (W minus 100) / 400,
     where s is the share ending in 0 or 5. Assumes rounders always pick
     a multiple of 5 and everyone else has evenly spread last digits.
  6. 95% intervals: Wilson score interval for the share, carried to W.
  7. Met only: share of circa years whose stored range (Object Begin Date
     to Object End Date) runs from five years before to five years after.
"""

import argparse
import collections
import csv
import datetime
import json
import math
import os
import re
import sys

csv.field_size_limit(sys.maxsize)

YEAR_MIN, YEAR_MAX = 1000, 1999

# Bare single year, e.g. "1853". 3 or 4 digits.
RE_EXACT = re.compile(r"^\s*(\d{3,4})\s*$")
# A year read off the object, e.g. "dated 1598" (Met wording).
RE_DATED = re.compile(r"^\s*dated\s+(\d{3,4})\s*$", re.IGNORECASE)
# One year with a circa word, e.g. "ca. 1850", "c. 1850", "c.1850", "circa 1850".
RE_CIRCA = re.compile(r"^\s*(?:ca\.|c\.|ca|c|circa)\s*(\d{3,4})\s*$", re.IGNORECASE)
# One year before the common era with a circa word, e.g. "ca. 1500 BCE", "ca. 1500 B.C.".
RE_CIRCA_BC = re.compile(
    r"^\s*(?:ca\.|c\.|ca|c|circa)\s*(\d{1,5})\s*(?:B\.\s?C\.(?:E\.)?|BCE|BC)\s*$",
    re.IGNORECASE,
)


def classify(date_text):
    """Return (kind, year) for a display date string; year is an int or None."""
    s = (date_text or "").strip()
    for kind, rx in (("exact", RE_EXACT), ("dated", RE_DATED), ("circa", RE_CIRCA), ("circa_bc", RE_CIRCA_BC)):
        m = rx.match(s)
        if m:
            return kind, int(m.group(1))
    return "other", None


# Artist fields that only say the maker is unknown count as anonymous.
RE_NO_NAME = re.compile(r"unknown|unidentified|anonymous|anonym", re.IGNORECASE)


def has_name(artist, sep):
    """True when at least one listed maker is a real name."""
    parts = [p.strip() for p in (artist or "").split(sep) if p.strip()]
    return any(not RE_NO_NAME.search(p) for p in parts)


def lot_of(number):
    parts = (number or "").strip().split(".")
    return ".".join(parts[:2])


def whipple(years):
    """Whipple's index and related shares for a list of years."""
    n = len(years)
    if n == 0:
        return None
    n05 = sum(1 for y in years if y % 5 == 0)
    n0 = sum(1 for y in years if y % 10 == 0)
    s05 = n05 / n
    z = 1.96
    centre = (s05 + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(s05 * (1 - s05) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    s0 = n0 / n
    c0 = (s0 + z * z / (2 * n)) / (1 + z * z / n)
    h0 = z * math.sqrt(s0 * (1 - s0) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return {
        "n": n,
        "share_end_0": s0,
        "share_end_0_lo": c0 - h0,
        "share_end_0_hi": c0 + h0,
        "share_end_0_or_5": s05,
        "share_mult_50": sum(1 for y in years if y % 50 == 0) / n,
        "share_mult_100": sum(1 for y in years if y % 100 == 0) / n,
        "whipple": 500.0 * s05,
        "whipple_lo": 500.0 * (centre - half),
        "whipple_hi": 500.0 * (centre + half),
        "rounded_share": (s05 - 0.2) / 0.8,
    }


def in_window(y):
    return y is not None and YEAR_MIN <= y <= YEAR_MAX


def truthy(v):
    return str(v).strip().lower() in ("true", "1", "yes")


def to_int(v):
    try:
        return int(str(v).strip())
    except ValueError:
        return None


def read_met(path):
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            kind, year = classify(r.get("Object Date"))
            rows.append({
                "id": r.get("Object ID"),
                "number": (r.get("Object Number") or "").strip(),
                "date": (r.get("Object Date") or "").strip(),
                "kind": kind,
                "year": year,
                # Machine readable range the Met keeps behind every display date.
                "begin": to_int(r.get("Object Begin Date")),
                "end": to_int(r.get("Object End Date")),
                "artist": (r.get("Artist Display Name") or "").strip(),
                "named": has_name(r.get("Artist Display Name"), "|"),
                "highlight": truthy(r.get("Is Highlight")),
                "timeline": truthy(r.get("Is Timeline Work")),
                "department": (r.get("Department") or "").strip(),
                "classification": (r.get("Classification") or "").strip(),
                "title": (r.get("Title") or "").strip(),
                "credit": (r.get("Credit Line") or "").strip(),
                "link": (r.get("Link Resource") or "").strip(),
                "metadata_date": (r.get("Metadata Date") or "").strip(),
            })
    return rows


def read_cma(path):
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            kind, year = classify(r.get("creation_date"))
            creators = (r.get("creators") or "").strip()
            rows.append({
                "id": r.get("id"),
                "number": (r.get("accession_number") or "").strip(),
                "date": (r.get("creation_date") or "").strip(),
                "kind": kind,
                "year": year,
                # creators is a "; " separated list; empty means no maker.
                "artist": "" if creators in ("", "[]") else creators,
                "named": creators not in ("", "[]") and has_name(creators, ";"),
                "department": (r.get("department") or "").strip(),
                "type": (r.get("type") or "").strip(),
                "title": (r.get("title") or "").strip(),
                "link": (r.get("url") or "").strip(),
                "updated_at": (r.get("updated_at") or "").strip(),
            })
    return rows


def years_of(rows, kind, unit, keep=lambda r: True):
    """Years of one kind in the window; unit 'objects' or 'lots'."""
    out, seen = [], set()
    for r in rows:
        if r["kind"] != kind or not in_window(r["year"]) or not keep(r):
            continue
        if unit == "lots":
            k = (lot_of(r["number"]), r["year"])
            if k in seen:
                continue
            seen.add(k)
        out.append(r["year"])
    return out


def digits(years):
    c = collections.Counter(y % 10 for y in years)
    n = len(years)
    return [{"digit": d, "count": c.get(d, 0), "share": c.get(d, 0) / n} for d in range(10)]


def write_csv(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def rnd(d, k=4):
    return {key: (round(v, k) if isinstance(v, float) else v) for key, v in d.items()}


RECORD_FIELDS = ["museum", "object_id", "accession_number", "lot", "date_text", "date_kind", "era", "year",
                 "last_digit", "ends_in_0_or_5", "counted_unit", "maker_recorded", "maker", "department",
                 "title", "begin_year", "end_year", "highlight", "link"]


def records_of(data):
    """Every record that passed the selection, one row each, in file order.

    date_kind is exact, circa or dated for years 1000 to 1999 (era CE), and
    circa_bc for one year before the common era (era BCE, any department).
    counted_unit is TRUE for the first record of each (date_kind, lot, year):
    the units behind the whole museum numbers. Group numbers (maker, century,
    department) count each lot and year once inside the group.
    """
    flag = lambda v: "TRUE" if v else "FALSE"
    blank = lambda v: "" if v is None else v
    out = []
    for museum, rows in data.items():
        seen = set()
        for r in rows:
            kind = r["kind"]
            if kind in ("exact", "circa", "dated") and in_window(r["year"]):
                era = "CE"
            elif kind == "circa_bc":
                era = "BCE"
            else:
                continue
            key = (kind, lot_of(r["number"]), r["year"])
            out.append({
                "museum": museum, "object_id": r["id"], "accession_number": r["number"],
                "lot": lot_of(r["number"]), "date_text": r["date"], "date_kind": kind, "era": era,
                "year": r["year"], "last_digit": r["year"] % 10, "ends_in_0_or_5": flag(r["year"] % 5 == 0),
                "counted_unit": flag(key not in seen), "maker_recorded": flag(r["named"]),
                "maker": r["artist"], "department": r["department"], "title": r["title"],
                "begin_year": blank(r.get("begin")), "end_year": blank(r.get("end")),
                "highlight": flag(r["highlight"]) if "highlight" in r else "", "link": r["link"],
            })
            seen.add(key)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--met", required=True)
    ap.add_argument("--cma", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--records", help="also write every selected record to this CSV file")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)

    data = {"Met": read_met(a.met), "Cleveland": read_cma(a.cma)}
    res = {"window": [YEAR_MIN, YEAR_MAX], "museums": {}}

    digit_rows, century_rows, dept_rows = [], [], []
    named = lambda r: r["named"]
    anonymous = lambda r: not r["named"]

    for museum, rows in data.items():
        m = {"rows": len(rows), "kinds": dict(collections.Counter(r["kind"] for r in rows))}
        for unit in ("objects", "lots"):
            u = {}
            for kind in ("exact", "circa", "dated"):
                ys = years_of(rows, kind, unit)
                if ys:
                    u[kind] = rnd(whipple(ys))
                    if kind in ("exact", "circa"):
                        for d in digits(ys):
                            digit_rows.append({"museum": museum, "unit": unit, "group": kind, **rnd(d)})
            for label, keep in (("named", named), ("anonymous", anonymous)):
                for kind in ("exact", "circa"):
                    ys = years_of(rows, kind, unit, keep)
                    if ys:
                        u[f"{kind}_{label}"] = rnd(whipple(ys))
            m[unit] = u

        # Named against anonymous inside each century (circa, lots).
        for c0 in range(1400, 2000, 100):
            for label, keep in (("maker recorded", named), ("no maker recorded", anonymous)):
                ys = years_of(rows, "circa", "lots", lambda r, c0=c0, keep=keep: c0 <= r["year"] < c0 + 100 and keep(r))
                if ys:
                    w = whipple(ys)
                    century_rows.append({"museum": museum, "century": f"{c0 // 100 + 1}th century", "start": c0,
                                         "group": label, "n": w["n"],
                                         "share_end_0": round(w["share_end_0"], 4),
                                         "share_end_0_lo": round(w["share_end_0_lo"], 4),
                                         "share_end_0_hi": round(w["share_end_0_hi"], 4),
                                         "whipple": round(w["whipple"], 1)})

        # Departments (circa, lots), named against anonymous inside each.
        depts = sorted({r["department"] for r in rows if r["kind"] == "circa"})
        better = 0
        compared = 0
        for dep in depts:
            ys = years_of(rows, "circa", "lots", lambda r, dep=dep: r["department"] == dep)
            if len(ys) < 100:
                continue
            w = whipple(ys)
            row = {"museum": museum, "department": dep, "n": w["n"], "whipple": round(w["whipple"], 1),
                   "share_end_0": round(w["share_end_0"], 4)}
            yn = years_of(rows, "circa", "lots", lambda r, dep=dep: r["department"] == dep and named(r))
            ya = years_of(rows, "circa", "lots", lambda r, dep=dep: r["department"] == dep and anonymous(r))
            if len(yn) >= 50 and len(ya) >= 50:
                wn, wa = whipple(yn), whipple(ya)
                row.update({"n_named": wn["n"], "whipple_named": round(wn["whipple"], 1),
                            "n_anonymous": wa["n"], "whipple_anonymous": round(wa["whipple"], 1)})
                compared += 1
                better += wa["whipple"] > wn["whipple"]
            dept_rows.append(row)
        m["departments_anonymous_rounder"] = [better, compared]

        # Counts by exact label text, for the opening (objects).
        labels = collections.Counter(r["date"] for r in rows)
        prefix = "ca. " if museum == "Met" else "c. "
        m["label_counts"] = {f"{prefix}{y}": labels.get(f"{prefix}{y}", 0)
                             for y in (1599, 1600, 1601, 1699, 1700, 1701, 1749, 1750, 1751,
                                       1799, 1800, 1801, 1849, 1850, 1851, 1899, 1900, 1901)}
        circa_objects = collections.Counter(r["year"] for r in rows if r["kind"] == "circa")
        m["top_circa_years_objects"] = circa_objects.most_common(10)
        top = []
        for y, n in circa_objects.most_common(5):
            lots = collections.Counter(lot_of(r["number"]) for r in rows if r["kind"] == "circa" and r["year"] == y)
            top.append({"year": y, "objects": n, "largest_lot": lots.most_common(1)[0]})
        m["top_circa_years_lots"] = top
        # Every circa date for 1701, whatever the circa word (objects).
        m["circa_1701_any_form"] = [{"date": r["date"], "title": r["title"], "number": r["number"]}
                                    for r in rows if r["kind"] == "circa" and r["year"] == 1701]
        bc = [r["year"] for r in rows if r["kind"] == "circa_bc"]
        if bc:
            m["circa_bc"] = {"n": len(bc),
                             "share_mult_10": round(sum(1 for y in bc if y % 10 == 0) / len(bc), 4),
                             "share_mult_100": round(sum(1 for y in bc if y % 100 == 0) / len(bc), 4)}
        res["museums"][museum] = m

    # Met only: highlights and the oldest window.
    met = data["Met"]
    hl = {}
    for label, keep in (("highlight", lambda r: r["highlight"]), ("other", lambda r: not r["highlight"])):
        ys = years_of(met, "circa", "lots", keep)
        hl[label] = rnd(whipple(ys))
        # Share of these units with no maker's name (same lot rule).
        seen, n, anon = set(), 0, 0
        for r in met:
            if r["kind"] != "circa" or not in_window(r["year"]) or not keep(r):
                continue
            k = (lot_of(r["number"]), r["year"])
            if k in seen:
                continue
            seen.add(k)
            n += 1
            anon += not r["named"]
        hl[label]["share_anonymous"] = round(anon / n, 4)
    res["museums"]["Met"]["circa_highlight"] = hl

    # Met, dates before the common era: the size of the rounding step by department (lots).
    bce = {}
    for dep in ("Greek and Roman Art", "Egyptian Art"):
        seen, ys = set(), []
        for r in met:
            if r["kind"] == "circa_bc" and r["department"] == dep:
                k = (lot_of(r["number"]), r["year"])
                if k not in seen:
                    seen.add(k)
                    ys.append(r["year"])
        if ys:
            bce[dep] = {"n": len(ys),
                        "share_mult_10": round(sum(1 for y in ys if y % 10 == 0) / len(ys), 4),
                        "share_mult_50": round(sum(1 for y in ys if y % 50 == 0) / len(ys), 4),
                        "share_mult_100": round(sum(1 for y in ys if y % 100 == 0) / len(ys), 4)}
    res["museums"]["Met"]["circa_bce_by_department_lots"] = bce
    stamps = []
    for r in met:
        try:
            stamps.append(datetime.datetime.strptime(r["metadata_date"], "%m/%d/%Y %I:%M:%S %p"))
        except ValueError:
            pass
    res["museums"]["Met"]["metadata_date_max"] = max(stamps).isoformat() if stamps else ""

    # Met: the range kept behind a circa year. Share stored as year - 5 to year + 5.
    rng = {}
    for unit in ("objects", "lots"):
        seen, n, pm5 = set(), 0, 0
        widths = collections.Counter()
        for r in met:
            if r["kind"] != "circa" or not in_window(r["year"]):
                continue
            if unit == "lots":
                k = (lot_of(r["number"]), r["year"])
                if k in seen:
                    continue
                seen.add(k)
            n += 1
            pm5 += r["begin"] == r["year"] - 5 and r["end"] == r["year"] + 5
            if r["begin"] is not None and r["end"] is not None:
                widths[r["end"] - r["begin"]] += 1
        rng[unit] = {"n": n, "share_plus_minus_5": round(pm5 / n, 4), "most_common_widths": widths.most_common(5)}
    res["museums"]["Met"]["circa_range"] = rng

    res["museums"]["Met"]["vermeer"] = [
        {"date": r["date"], "begin": r["begin"], "end": r["end"], "title": r["title"], "link": r["link"]}
        for r in met if "Vermeer" in r["artist"] and r["department"] == "European Paintings"]
    res["museums"]["Met"]["only_circa_1701"] = [
        {"date": r["date"], "begin": r["begin"], "end": r["end"], "title": r["title"], "artist": r["artist"],
         "number": r["number"], "link": r["link"]}
        for r in met if r["date"] == "ca. 1701"]

    write_csv(os.path.join(a.out, "last_digits.csv"), digit_rows, ["museum", "unit", "group", "digit", "count", "share"])
    write_csv(os.path.join(a.out, "centuries_by_maker.csv"), century_rows,
              ["museum", "century", "start", "group", "n", "share_end_0", "share_end_0_lo", "share_end_0_hi", "whipple"])
    write_csv(os.path.join(a.out, "departments.csv"), dept_rows,
              ["museum", "department", "n", "whipple", "share_end_0", "n_named", "whipple_named",
               "n_anonymous", "whipple_anonymous"])
    with open(os.path.join(a.out, "results.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    if a.records:
        os.makedirs(os.path.dirname(os.path.abspath(a.records)), exist_ok=True)
        recs = records_of(data)
        write_csv(a.records, recs, RECORD_FIELDS)
        print(f"== records: {len(recs)} rows written to {a.records}")

    for museum, m in res["museums"].items():
        print(f"== {museum}: {m['rows']} rows, kinds {m['kinds']}")
        for unit in ("objects", "lots"):
            for k in ("exact", "circa", "circa_named", "circa_anonymous", "dated"):
                w = m[unit].get(k)
                if w:
                    print(f"  {unit:7} {k:16} n={w['n']:6d} W={w['whipple']:6.1f} [{w['whipple_lo']:.1f}, {w['whipple_hi']:.1f}]"
                          f" end0={w['share_end_0']:.3f} x50={w['share_mult_50']:.3f} x100={w['share_mult_100']:.3f}"
                          f" rounded={w['rounded_share']:.3f}")
        print("  departments where anonymous is rounder:", m["departments_anonymous_rounder"])
        print("  label counts:", m["label_counts"])
        print("  top circa years:", m["top_circa_years_lots"])
        print("  circa 1701, any form:", m["circa_1701_any_form"])
    met_res = res["museums"]["Met"]
    print("== Met circa range behind the label:", met_res["circa_range"])
    print("  highlights (n, W, lo, hi, share anonymous):",
          {k: (v["n"], round(v["whipple"], 1), round(v["whipple_lo"], 1), round(v["whipple_hi"], 1), v["share_anonymous"])
           for k, v in met_res["circa_highlight"].items()})
    print("  BCE by department (lots):", met_res["circa_bce_by_department_lots"])
    print("  Vermeer:", [(v["date"], v["begin"], v["end"], v["title"]) for v in met_res["vermeer"]])
    print("  ca. 1701:", [(v["date"], v["begin"], v["end"], v["title"]) for v in met_res["only_circa_1701"]])


if __name__ == "__main__":
    main()
