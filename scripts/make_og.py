#!/usr/bin/env python3
"""Draw the two link preview images (1200 x 630) for duruunalan.com/circa/.

Usage, from the repository root:
  python3 scripts/make_og.py

Reads results/last_digits.csv and the Bricolage Grotesque fonts in fonts/
(SIL Open Font License, see fonts/OFL.txt). Writes site/circa/og_en.png
and site/circa/og_tr.png. Needs Pillow.
"""
import csv
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
BG, INK, INK2, PINK, PINK2, TRACK = "#2a1320", "#f6e9ee", "#cdb7c1", "#f2558c", "#f78db3", "#5c4050"

TEXT = {
    "en": {"eyebrow": "ESSAY  ·  OPEN MUSEUM DATA",
           "title": "Art history’s margin of error",
           "sub": "Museum dates written with “ca.” pile up on years ending in 0.",
           "chart": "Last digit of “ca.” years at the Met",
           "pct": lambda v: f"{v:.0f}%"},
    "tr": {"eyebrow": "DENEME  ·  AÇIK MÜZE VERİSİ",
           "title": "Sanat tarihinin hata payı",
           "sub": "Müze tarihlerinde “ca.” ile yazılan tahminler 0 ile biten yıllarda "
                  "yığılıyor.",
           "chart": "Met’te “ca.” yıllarının son rakamı",
           "pct": lambda v: f"%{v:.0f}"},
}


def wrap(draw, text, font, width):
    lines, line = [], ""
    for word in text.split():
        test = f"{line} {word}".strip()
        if draw.textlength(test, font=font) <= width:
            line = test
        else:
            lines.append(line)
            line = word
    return lines + [line]


def main():
    root = Path(".").resolve()
    fonts = root / "fonts"
    f = {k: str(fonts / f"Bricolage-{k}.ttf") for k in ("Regular", "SemiBold", "ExtraBold")}
    shares = {}
    with open(root / "results" / "last_digits.csv", newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["museum"] == "Met" and r["unit"] == "lots" and r["group"] == "circa":
                shares[int(r["digit"])] = float(r["share"]) * 100
    assert len(shares) == 10

    for lang, t in TEXT.items():
        img = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(img)
        x0, colw = 72, 600
        d.text((x0, 62), "duruunalan.com", font=ImageFont.truetype(f["SemiBold"], 26), fill=INK2)
        d.text((x0, 150), t["eyebrow"], font=ImageFont.truetype(f["SemiBold"], 22), fill=PINK)
        size = 76
        while True:
            ft = ImageFont.truetype(f["ExtraBold"], size)
            lines = wrap(d, t["title"], ft, colw)
            if len(lines) <= 2 or size <= 56:
                break
            size -= 4
        y = 196
        for line in lines:
            d.text((x0, y), line, font=ft, fill=INK)
            y += int(size * 1.08)
        fs = ImageFont.truetype(f["Regular"], 31)
        y += 22
        for line in wrap(d, t["sub"], fs, colw):
            d.text((x0, y), line, font=fs, fill=INK2)
            y += 42

        # chart: last digit of "ca." years, Met, one unit per acquisition lot
        cx, base, bw, gap, top = 720, 520, 30, 11, 40.0
        maxh = 300
        d.text((cx, 128), t["chart"], font=ImageFont.truetype(f["SemiBold"], 22), fill=INK2)
        ref = base - 10 / top * maxh
        for xx in range(cx, cx + 10 * (bw + gap) - gap, 12):
            d.line([(xx, ref), (xx + 6, ref)], fill=INK2, width=2)
        fl = ImageFont.truetype(f["SemiBold"], 24)
        fv = ImageFont.truetype(f["ExtraBold"], 30)
        for k in range(10):
            h = shares[k] / top * maxh
            x = cx + k * (bw + gap)
            color = PINK if k == 0 else PINK2 if k == 5 else TRACK
            d.rounded_rectangle([x, base - h, x + bw, base], radius=5, fill=color, corners=(True, True, False, False))
            lw = d.textlength(str(k), font=fl)
            d.text((x + (bw - lw) / 2, base + 12), str(k), font=fl, fill=INK2)
            if k in (0, 5):
                label = t["pct"](shares[k])
                vw = d.textlength(label, font=fv)
                d.text((x + (bw - vw) / 2 if k == 5 else x, base - h - 42), label, font=fv, fill=INK)
        d.line([(cx, base), (cx + 10 * (bw + gap) - gap, base)], fill=INK2, width=1)
        out = root / "site" / "circa" / f"og_{lang}.png"
        img.save(out, optimize=True)
        print(f"wrote {out.relative_to(root)}")


if __name__ == "__main__":
    main()
