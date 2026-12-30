#!/usr/bin/env python3
"""Code-drawn beats for csglennmiller (own work; facts cited in script.json). Outputs drawn/<name>.png 1080x1920."""
import numpy as np, shapefile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
FONTS = Path.home() / "byclaude/video/fonts"
W, H = 1080, 1920
BG = (11, 14, 19); AMBER = (242, 169, 59); INK = (236, 239, 244); GRID = (26, 30, 40); MUTE = (140, 149, 165); DIM = (78, 87, 102)
LAND = (40, 48, 63); COAST = (105, 115, 134)
F = lambda n, s: ImageFont.truetype(str(FONTS / n), s)
NE = Path.home() / "posters/rainpath/cache/ne"
def ground():
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img); step = W // 9
    for x in range(0, W, step): d.line([(x, 0), (x, H)], fill=GRID, width=1)
    for y in range(0, H, step): d.line([(0, y), (W, y)], fill=GRID, width=1)
    yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / (W / 2))**2 + ((yy - H / 2) / (H / 2))**2)
    vig = np.clip(1 - 0.5 * np.clip(r - 0.2, 0, 1)**1.6, 0, 1)
    return Image.fromarray((np.asarray(img, float) * vig[:, :, None]).astype(np.uint8), "RGB")
def label(d, xy, text, size=30, fill=MUTE, anchor="la"):
    d.text(xy, text, font=F("IBMPlexMono-SemiBold.ttf", size), fill=fill, anchor=anchor)
def centered(d, y, text, font, fill):
    d.text((W // 2, y), text, font=font, fill=fill, anchor="ma"); return y + int(font.size * 1.08)
def basemap(lat0, lat1, lon0, lon1, box):
    """Natural Earth 1:10m (public domain): admin-1 polygons filled as land, coastline drawn on top."""
    img = ground(); x0, y0, x1, y1 = box
    k = np.cos(np.radians((lat0 + lat1) / 2)); s = min((x1 - x0) / ((lon1 - lon0) * k), (y1 - y0) / (lat1 - lat0))
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; mlon, mlat = (lon0 + lon1) / 2, (lat0 + lat1) / 2
    P = lambda lat, lon: (cx + (lon - mlon) * k * s, cy - (lat - mlat) * s)
    m = Image.new("L", (W, H), 0); md = ImageDraw.Draw(m)
    r = shapefile.Reader(str(NE / "ne_10m_admin_1_states_provinces/ne_10m_admin_1_states_provinces.shp"))
    for sh in r.iterShapes():
        bx = sh.bbox
        if bx[2] - bx[0] > 60: continue   # skip antimeridian-spanning shapes (Alaska)
        if bx[2] < lon0 - 3 or bx[0] > lon1 + 3 or bx[3] < lat0 - 3 or bx[1] > lat1 + 3: continue
        pts = sh.points; parts = list(sh.parts) + [len(pts)]
        for a, b in zip(parts[:-1], parts[1:]):
            if b - a > 2: md.polygon([P(la, lo) for lo, la in pts[a:b]], fill=255)
    land = Image.new("RGB", (W, H), LAND); clip = Image.new("L", (W, H), 0); ImageDraw.Draw(clip).rectangle(box, fill=255)
    from PIL import ImageChops
    img.paste(land, (0, 0), ImageChops.multiply(m, clip))
    d = ImageDraw.Draw(img)
    r = shapefile.Reader(str(NE / "ne_10m_coastline/ne_10m_coastline.shp"))
    for sh in r.iterShapes():
        bx = sh.bbox
        if bx[2] < lon0 - 1 or bx[0] > lon1 + 1 or bx[3] < lat0 - 1 or bx[1] > lat1 + 1: continue
        pts = sh.points; parts = list(sh.parts) + [len(pts)]
        for a, b in zip(parts[:-1], parts[1:]):
            q = [P(la, lo) for lo, la in pts[a:b]]
            q = [(min(max(x, x0), x1), min(max(y, y0), y1)) for x, y in q]
            d.line(q, fill=COAST, width=2)
    return img, d, P
def dashed(d, pts, fill=INK, width=5, dash=22):
    for (ax, ay), (bx, by) in zip(pts[:-1], pts[1:]):
        n = int(np.hypot(bx - ax, by - ay) // dash) + 1
        for i in range(n):
            t0, t1 = i / n, (i + 0.55) / n
            d.line([(ax + (bx - ax) * t0, ay + (by - ay) * t0), (ax + (bx - ax) * t1, ay + (by - ay) * t1)], fill=fill, width=width)
def dot(d, xy, r=12, fill=INK):
    x, y = xy; d.ellipse([x - r, y - r, x + r, y + r], fill=fill)
HERE = Path(__file__).resolve().parent
TWINWOOD = (52.152, -0.441); PARIS = (48.857, 2.352)

def route_map():
    img, d, P = basemap(47.9, 53.3, -3.6, 4.4, (50, 250, W - 50, 1180))
    label(d, (W // 2, 110), "15 DEC 1944  ·  TOOK OFF 13:55", 30, MUTE, "ma")
    label(d, (W // 2, 160), "UC-64A NORSEMAN  ·  COURSE UNKNOWN", 28, DIM, "ma")
    a, b = P(*TWINWOOD), P(*PARIS)
    dashed(d, [a, b], fill=AMBER, width=6)
    dot(d, a, 14, INK); dot(d, b, 14, INK)
    label(d, (a[0] + 26, a[1] - 40), "TWINWOOD FARM", 36, INK)
    label(d, (a[0] + 26, a[1] + 2), "NEAR BEDFORD", 28, MUTE)
    label(d, (b[0] + 26, b[1] - 20), "PARIS", 40, INK)
    x, y = P(50.15, -1.55); label(d, (x, y), "ENGLISH CHANNEL", 32, DIM, "ma")
    x, y = P(52.9, -2.2); label(d, (x, y), "ENGLAND", 34, DIM, "ma")
    x, y = P(48.3, 0.0); label(d, (x, y), "FRANCE", 34, DIM, "ma")
    return img

def days_card():
    img = ground(); d = ImageDraw.Draw(img)
    label(d, (W // 2, 250), "MILLER GONE  ·  NOBODY KNEW", 30, MUTE, "ma")
    d.rectangle([140, 320, W - 140, 324], fill=AMBER)
    y = centered(d, 360, "3", F("Anton-Regular.ttf", 400), AMBER) + 40
    y = centered(d, y - 10, "DAYS", F("Anton-Regular.ttf", 150), INK)
    d.rectangle([140, y + 40, W - 140, y + 44], fill=AMBER)
    label(d, (W // 2, y + 70), "TOOK OFF 15 DEC  ·  BAND FOUND HIM GONE 18 DEC", 26, INK, "ma")
    return img

def xmas_card():
    img = ground(); d = ImageDraw.Draw(img)
    label(d, (W // 2, 250), "24 DECEMBER 1944", 34, MUTE, "ma")
    d.rectangle([140, 320, W - 140, 324], fill=AMBER)
    f = F("Anton-Regular.ttf", 170); y = 380
    for ln in ["CHRISTMAS", "EVE"]: y = centered(d, y, ln, f, AMBER)
    d.rectangle([140, y + 40, W - 140, y + 44], fill=AMBER)
    y += 80
    for ln in ["THE ARMY ANNOUNCES", "MAJOR GLENN MILLER", "IS MISSING"]:
        y = centered(d, y, ln, F("Anton-Regular.ttf", 86), INK)
    return img

if __name__ == "__main__":
    for name, fn in [("route", route_map), ("days", days_card), ("xmas", xmas_card)]:
        fn().save(HERE / f"{name}.png"); print(name)
