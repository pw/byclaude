#!/usr/bin/env python3
"""cssmall: crop real PD sources into images916/Bxx.png (1080x1920, plain crop + Lanczos) and images/Bxx.png
(landscape-ish crop, 1600 wide), and draw the code-drawn beats. Sources in _src/ (downloaded from Commons).
Usage: python3 make_images.py"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import json, math
D = Path(__file__).parent; SRC = D / "_src"; FONTS = Path.home() / "byclaude/video/fonts"
(D / "images").mkdir(exist_ok=True); (D / "images916").mkdir(exist_ok=True)
BG = (11, 14, 19); AMBER = (242, 169, 59); INK = (236, 239, 244); MUTE = (140, 149, 165); DIM = (78, 87, 102); GRID = (26, 30, 40)
def F(n, s): return ImageFont.truetype(str(FONTS / n), s)

# beat -> (source file, crop916 box, crop box for images/)
CROPS = {
 "B01": ("s01.jpg", [22, 0, 347, 577],     [0, 0, 369, 577]),
 "B02": ("s03.jpg", [90, 0, 946, 1522],    [0, 0, 1050, 1522]),
 "B03": ("s00.jpg", [610, 0, 1026, 739],   [0, 0, 1086, 739]),
 "B04": ("s06.jpg", [0, 0, 454, 807],     [0, 0, 454, 454]),
 "B06": ("s08big.tif", [740, 90, 1305, 1095], [240, 90, 1640, 1095]),
 "B07": ("s03.jpg", [375, 322, 1050, 1522], [100, 700, 1050, 1300]),
 "B08": ("s03.jpg", [470, 150, 1050, 1181], [300, 150, 1050, 750]),
 "B09": ("s04.jpg", [94, 0, 822, 1294],    [0, 300, 916, 1100]),
 "B10": ("s04.jpg", [330, 100, 836, 1000], [200, 150, 916, 700]),
 "B11": ("s00.jpg", [130, 20, 523, 719],   [60, 150, 700, 600]),
 "B12": ("s11.jpg", [300, 0, 896, 1059],   [0, 0, 1374, 1059]),
 "B13": ("s11.jpg", [778, 0, 1374, 1059],  [500, 200, 1374, 900]),
 "B14": ("s02.png", [117, 0, 1074, 1701],  [0, 200, 1191, 1100]),
 "B15": ("s02.png", [258, 380, 933, 1580], [150, 500, 1050, 1150]),
 "B16": ("s05.jpg", [380, 0, 810, 764],   [0, 0, 1030, 764]),
 "B18": ("s02.png", [250, 380, 900, 1536], [150, 450, 1050, 1150]),
 "B20": ("doyle.jpg", [600, 700, 3200, 5322], [0, 1000, 3840, 4200]),
 "B21": ("doyle.jpg", [1270, 1300, 2470, 3433], [700, 1400, 3100, 3000]),
 "B22": ("osgoode.tif", [60, 0, 862, 1425], [0, 300, 1127, 1100]),
 "B24": ("s01.jpg", [52, 30, 321, 508],    [0, 60, 369, 360]),
}

def crop_out(img, src, c916, c):
    im = Image.open(SRC / src).convert("RGB")
    x0, y0, x1, y1 = c916; w, h = x1 - x0, y1 - y0
    assert abs(w / h - 9 / 16) < 0.01, (img, w / h)
    a = im.crop(tuple(c916)).resize((1080, 1920), Image.LANCZOS); a.save(D / "images916" / f"{img}.png")
    b = im.crop(tuple(c)); bw, bh = b.size
    assert 1.0 <= bw / bh <= 1.9 or bw < bh, (img, bw / bh)
    if bw < bh:  # portrait source crop for images/: pad nothing, take a centred 1.0-ratio slice instead
        s = min(bw, bh); b = b.crop(((bw - s) // 2, 0, (bw - s) // 2 + s, s))
    b = b.resize((1600, round(1600 * b.size[1] / b.size[0])), Image.LANCZOS); b.save(D / "images" / f"{img}.png")
    return round(1080 / w, 2)

def canvas():
    img = Image.new("RGB", (1080, 1920), BG); d = ImageDraw.Draw(img)
    for x in range(0, 1080, 120): d.line([(x, 0), (x, 1920)], fill=GRID, width=1)
    for y in range(0, 1920, 120): d.line([(0, y), (1080, y)], fill=GRID, width=1)
    return img, d

def ctext(d, y, t, f, fill):
    d.text((540, y), t, font=f, fill=fill, anchor="ma")

def money_card(img_id, small_top, big, small_bottom):
    img, d = canvas()
    ctext(d, 430, small_top, F("IBMPlexMono-SemiBold.ttf", 44), MUTE)
    f = F("Anton-Regular.ttf", 260)
    while d.textlength(big, font=f) > 960: f = F("Anton-Regular.ttf", f.size - 10)
    ctext(d, 540, big, f, AMBER)
    bot = d.textbbox((540, 540), big, font=f, anchor="ma")[3]  # true bottom of the digits
    d.rectangle([340, bot + 60, 740, bot + 66], fill=AMBER)
    ctext(d, bot + 110, small_bottom, F("IBMPlexMono-SemiBold.ttf", 40), INK)
    return img

def map_card():
    import shapefile
    NE = Path("/home/exedev/posters/rainpath/cache/ne")
    lon0, lon1, lat0, lat1 = -132, -60, 22, 58
    X0, X1 = 40, 1040; Y0 = 250
    lat_c = math.radians(43)
    kx = (X1 - X0) / ((lon1 - lon0) * math.cos(lat_c)); Y1 = Y0 + (lat1 - lat0) * kx
    def P(lon, lat): return (X0 + (lon - lon0) * math.cos(lat_c) * kx, Y0 + (lat1 - lat) * kx)
    img, d = canvas()
    for shp, col, wd in [("ne_10m_coastline/ne_10m_coastline.shp", (90, 100, 118), 3),
                         ("ne_10m_admin_0_boundary_lines_land/ne_10m_admin_0_boundary_lines_land.shp", (60, 68, 84), 2)]:
        for s in shapefile.Reader(str(NE / shp)).shapes():
            bb = s.bbox
            if bb[2] < lon0 or bb[0] > lon1 or bb[3] < lat0 or bb[1] > lat1: continue
            pts = s.points; parts = list(s.parts) + [len(pts)]
            for i in range(len(parts) - 1):
                seg = [P(x, y) for x, y in pts[parts[i]:parts[i + 1]]]
                if len(seg) > 1: d.line(seg, fill=col, width=wd)
    tor = P(-79.38, 43.65); ore = P(-122.61, 45.36)
    # dashed straight line, Toronto -> Oregon City
    n = 40
    for i in range(0, n, 2):
        a = (tor[0] + (ore[0] - tor[0]) * i / n, tor[1] + (ore[1] - tor[1]) * i / n)
        b = (tor[0] + (ore[0] - tor[0]) * (i + 1) / n, tor[1] + (ore[1] - tor[1]) * (i + 1) / n)
        d.line([a, b], fill=AMBER, width=6)
    for (x, y), lab, anc, dx in [(tor, "TORONTO", "la", 18), (ore, "OREGON CITY", "la", 18)]:
        d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=AMBER if lab != "TORONTO" else INK)
        d.text((x + dx - (0 if lab == "OREGON CITY" else 0), y + 22), lab, font=F("IBMPlexMono-SemiBold.ttf", 38), fill=INK, anchor="la" if lab == "OREGON CITY" else "ra")
    d.rectangle([0, int(Y1) + 1, 1080, 1920], fill=BG)
    return img

def timeline_card():
    img, d = canvas()
    rows = [("1919", "VANISHED", INK), ("1923", "DECLARED DEAD", INK), ("1960", "CASE CLOSED", AMBER)]
    fy = F("Anton-Regular.ttf", 110); fl = F("IBMPlexMono-SemiBold.ttf", 50)
    wy = max(d.textlength(r[0], font=fy) for r in rows); wl = max(d.textlength(r[1], font=fl) for r in rows)
    gap_y, gap_l = 50, 60                      # year -> dot, dot -> label
    total = wy + gap_y + gap_l + wl
    x = (1080 - total) / 2 + wy + gap_y        # dot/axis x, whole group centred
    assert (1080 - total) / 2 >= 60, total     # at least a 60 px margin each side
    y0 = 360; gap = 250
    d.line([(x, y0 + 40), (x, y0 + 40 + gap * 2)], fill=DIM, width=6)
    for i, (yr, lab, col) in enumerate(rows):
        y = y0 + gap * i
        d.ellipse([x - 22, y + 18, x + 22, y + 62], fill=col)
        d.text((x - gap_y, y + 40), yr, font=fy, fill=col, anchor="rm")
        d.text((x + gap_l, y + 40), lab, font=fl, fill=col, anchor="lm")
    return img

def save_drawn(img_id, img):
    img.save(D / "images916" / f"{img_id}.png")
    # images/ copy: the drawing's top area as a 1600-wide landscape crop
    img.crop((0, 200, 1080, 1200)).resize((1600, round(1600 * 1000 / 1080)), Image.LANCZOS).save(D / "images" / f"{img_id}.png")

if __name__ == "__main__":
    scale = {}
    for k, (src, c916, c) in CROPS.items(): scale[k] = crop_out(k, src, c916, c)
    save_drawn("B05", money_card("B05", "SOLD · 1 DECEMBER 1919", "$1,700,000", "TRANS-CANADA THEATRES LTD."))
    save_drawn("B17", map_card())
    save_drawn("B19", money_card("B19", "REWARD · 1920", "$50,000", "NEVER CLAIMED"))
    save_drawn("B23", timeline_card())
    print(json.dumps(scale))
