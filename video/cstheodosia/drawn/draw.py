#!/usr/bin/env python3
"""Code-drawn beats for cstheodosia (own work; facts cited in script.json). Outputs drawn/<name>.png 1080x1920."""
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
GEORGETOWN = (33.376, -79.294); HATTERAS = (35.226, -75.529); NEWYORK = (40.700, -74.010)

def route_map():
    img, d, P = basemap(31.9, 41.4, -82.3, -70.6, (50, 250, W - 50, 1180))
    label(d, (W // 2, 110), "31 DEC 1812  ·  SCHOONER PATRIOT", 30, MUTE, "ma")
    label(d, (W // 2, 160), "INTENDED COURSE  ·  APPROXIMATE", 28, DIM, "ma")
    course = [GEORGETOWN, (33.0, -78.6), (34.2, -76.6), (35.0, -75.1), (36.6, -74.7), (38.8, -73.9), (40.3, -73.6), NEWYORK]
    dashed(d, [P(*q) for q in course], fill=AMBER, width=6)
    for (lat, lon), name, dx, anc in [(GEORGETOWN, "GEORGETOWN", -26, "ra"), (NEWYORK, "NEW YORK", -26, "ra")]:
        x, y = P(lat, lon); dot(d, (x, y), 14, INK); label(d, (x + dx, y - 22), name, 38, INK, anc)
    x, y = P(*HATTERAS); dot(d, (x, y), 9, MUTE); label(d, (x - 22, y + 6), "CAPE HATTERAS", 28, MUTE, "ra")
    x, y = P(33.0, -81.4); label(d, (x, y), "S. CAROLINA", 28, DIM, "ma")
    x, y = P(35.9, -78.6); label(d, (x, y), "N. CAROLINA", 28, DIM, "ma")
    x, y = P(33.6, -73.3); label(d, (x, y), "ATLANTIC", 34, DIM, "ma")
    return img

def storm_card():
    img = ground(); d = ImageDraw.Draw(img)
    label(d, (W // 2, 250), "LOGBOOKS OF THE BRITISH BLOCKADING FLEET", 28, MUTE, "ma")
    d.rectangle([140, 320, W - 140, 324], fill=AMBER)
    y = centered(d, 380, "2 JAN", F("Anton-Regular.ttf", 230), AMBER)
    y = centered(d, y - 10, "1813", F("Anton-Regular.ttf", 150), AMBER)
    d.rectangle([300, y + 30, W - 300, y + 32], fill=DIM)
    y += 70
    for ln in ["A SEVERE STORM", "OFF THE CAROLINA COAST"]:
        y = centered(d, y, ln, F("Anton-Regular.ttf", 84), INK)
    return img

def quote_card():
    img = ground(); d = ImageDraw.Draw(img)
    label(d, (W // 2, 250), "JOSEPH ALSTON TO AARON BURR", 30, MUTE, "ma")
    d.rectangle([140, 320, W - 140, 324], fill=AMBER)
    y = 390; f = F("Anton-Regular.ttf", 150)
    for ln in ["\u201cMY BOY \u2014", "MY WIFE \u2014", "GONE,", "BOTH!\u201d"]:
        y = centered(d, y, ln, f, INK)
    d.rectangle([140, y + 30, W - 140, y + 34], fill=AMBER)
    label(d, (W // 2, y + 60), "LETTER OF 25 FEBRUARY 1813", 28, DIM, "ma")
    return img

if __name__ == "__main__":
    for name, fn in [("route", route_map), ("storm", storm_card), ("quote", quote_card)]:
        fn().save(HERE / f"{name}.png"); print(name)
