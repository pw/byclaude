#!/usr/bin/env python3
"""Code-drawn beats for cscooper (own work; data cited in script.json images_source). Style = the Still Unsolved
builder's own: dark ground (11,14,19), faint grid, amber accent, Anton for big type, IBM Plex Mono for labels.
Everything sits in the top ~62% so the builder's bottom scrim + caption never covers it. Outputs drawn/<name>.png 1080x1920."""
import sys, numpy as np, shapefile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent; FONTS = HERE.parents[1] / "fonts"
W, H = 1080, 1920
BG = (11, 14, 19); AMBER = (242, 169, 59); INK = (236, 239, 244); GRID = (26, 30, 40); MUTE = (140, 149, 165); DIM = (78, 87, 102)
F = lambda n, s: ImageFont.truetype(str(FONTS / n), s)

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

def note():
    img = ground(); d = ImageDraw.Draw(img)
    label(d, (W // 2, 250), "THE NOTE  ·  AS LATER REPORTED", 30, MUTE, "ma")
    d.rectangle([140, 320, W - 140, 324], fill=AMBER)
    y = 400; f = F("Anton-Regular.ttf", 150)
    for ln in ["\u201cI HAVE", "A BOMB", "IN MY", "BRIEFCASE\u201d"]:
        y = centered(d, y, ln, f, INK)
    d.rectangle([140, y + 30, W - 140, y + 34], fill=AMBER)
    label(d, (W // 2, y + 60), "NORTHWEST ORIENT FLIGHT 305  ·  24 NOV 1971", 26, DIM, "ma")
    return img

def demands():
    img = ground(); d = ImageDraw.Draw(img)
    label(d, (W // 2, 250), "THE DEMANDS  ·  24 NOV 1971", 30, MUTE, "ma")
    d.rectangle([140, 320, W - 140, 324], fill=AMBER)
    y = 380; y = centered(d, y, "$200,000", F("Anton-Regular.ttf", 230), AMBER)
    y = centered(d, y + 10, "IN $20 BILLS", F("Anton-Regular.ttf", 96), INK)
    d.rectangle([300, y + 40, W - 300, y + 42], fill=DIM)
    y = centered(d, y + 80, "4", F("Anton-Regular.ttf", 230), AMBER)
    y = centered(d, y + 10, "PARACHUTES", F("Anton-Regular.ttf", 96), INK)
    return img

# --- map: Natural Earth 1:10m admin-1 (public domain) ---
NE = Path.home() / "posters/rainpath/cache/ne/ne_10m_admin_1_states_provinces/ne_10m_admin_1_states_provinces.shp"
STATES = ["Washington", "Oregon", "Idaho", "Nevada", "California", "Montana", "Utah", "Arizona"]
PLACES = {"SEATTLE": (47.449, -122.309), "PORTLAND": (45.589, -122.597), "RENO": (39.499, -119.768)}
JUMP = (45.87, -122.60)   # FBI estimate area: La Center / Ariel / Lake Merwin, SW Washington (see facts)

def mapimg(lat0, lat1, lon0, lon1, box, zoom_label=False, route=None, jump=True):
    img = ground(); d = ImageDraw.Draw(img); x0, y0, x1, y1 = box
    k = np.cos(np.radians((lat0 + lat1) / 2))
    sx = (x1 - x0) / ((lon1 - lon0) * k); sy = (y1 - y0) / (lat1 - lat0); s = min(sx, sy)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; mlon, mlat = (lon0 + lon1) / 2, (lat0 + lat1) / 2
    P = lambda lat, lon: (cx + (lon - mlon) * k * s, cy - (lat - mlat) * s)
    r = shapefile.Reader(str(NE))
    fi = [f[0] for f in r.fields[1:]].index("name"); fa = [f[0] for f in r.fields[1:]].index("admin")
    for sr in r.iterShapeRecords():
        if sr.record[fa] != "United States of America" or sr.record[fi] not in STATES: continue
        pts = sr.shape.points; parts = list(sr.shape.parts) + [len(pts)]
        for a, b in zip(parts[:-1], parts[1:]):
            poly = [P(lat, lon) for lon, lat in pts[a:b]]
            d.polygon(poly, fill=(27, 33, 44), outline=(105, 115, 134))
    # route (approximate): Seattle -> south over Portland -> Reno
    if route is None: route = [PLACES["SEATTLE"], (46.6, -122.45), JUMP, PLACES["PORTLAND"], (43.0, -121.2), PLACES["RENO"]]
    rp = [P(*q) for q in route]
    for (ax, ay), (bx, by) in zip(rp[:-1], rp[1:]):
        n = int(np.hypot(bx - ax, by - ay) // 22) + 1
        for i in range(n):
            t0, t1 = i / n, (i + 0.55) / n
            d.line([(ax + (bx - ax) * t0, ay + (by - ay) * t0), (ax + (bx - ax) * t1, ay + (by - ay) * t1)], fill=INK, width=5)
    jx, jy = P(*JUMP); rr = 0.28 * s * k if zoom_label else 0.45 * s * k
    if jump: d.ellipse([jx - rr, jy - rr, jx + rr, jy + rr], outline=AMBER, width=6)
    for name, (lat, lon) in PLACES.items():
        x, y = P(lat, lon)
        if not (x0 - 50 < x < x1 + 50 and y0 - 50 < y < y1 + 50): continue
        d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=INK)
        label(d, (x + 24, y - 20), name, 36, INK)
    if jump:
        label(d, (jx - rr - 20, jy - 18), "JUMP AREA", 34, AMBER, "ra")
        label(d, (jx - rr - 20, jy + 22), "(ESTIMATED)", 24, AMBER, "ra")
    return img, P

def route_map():
    img, P = mapimg(39.0, 48.4, -125.2, -117.0, (60, 200, W - 60, 1220))
    d = ImageDraw.Draw(img)
    label(d, (W // 2, 120), "FLIGHT 305  ·  24 NOV 1971  ·  ROUTE APPROXIMATE", 26, MUTE, "ma")
    return img

def zoom_map():
    img, P = mapimg(44.9, 47.9, -124.6, -120.6, (60, 200, W - 60, 1220), zoom_label=True)
    d = ImageDraw.Draw(img)
    label(d, (W // 2, 120), "SOUTHWEST WASHINGTON  ·  24 NOV 1971", 26, MUTE, "ma")
    lx, ly = P(46.35, -123.95); label(d, (lx, ly), "WASHINGTON", 34, DIM, "ma")
    lx, ly = P(45.15, -123.4); label(d, (lx, ly), "OREGON", 34, DIM, "ma")
    return img

def leg1_map():
    img, P = mapimg(45.0, 48.0, -124.6, -120.2, (60, 470, W - 60, 1260), route=[PLACES["PORTLAND"], PLACES["SEATTLE"]], jump=False)
    g = ground(); band = g.crop((0, 0, W, 440)); img.paste(band, (0, 0))
    d = ImageDraw.Draw(img); d.line([(140, 440), (W - 140, 440)], fill=AMBER, width=4)
    label(d, (W // 2, 120), "24 NOV 1971  ·  ROUTE APPROXIMATE", 26, MUTE, "ma")
    d.text((W // 2, 190), "FLIGHT 305", font=F("Anton-Regular.ttf", 150), fill=AMBER, anchor="ma")
    label(d, (W // 2, 380), "PORTLAND  →  SEATTLE  ·  ABOUT 30 MINUTES", 30, INK, "ma")
    lx, ly = P(46.9, -121.2); label(d, (lx, ly), "WASHINGTON", 34, DIM, "ma")
    lx, ly = P(45.25, -121.2); label(d, (lx, ly), "OREGON", 34, DIM, "ma")
    return img

def reno_map():
    img, P = mapimg(38.0, 43.4, -123.2, -117.6, (60, 200, W - 60, 1220), jump=False)
    d = ImageDraw.Draw(img)
    label(d, (W // 2, 120), "RENO, NEVADA  ·  24 NOV 1971  ·  ROUTE APPROXIMATE", 26, MUTE, "ma")
    lx, ly = P(39.3, -117.95); label(d, (lx, ly), "NEVADA", 34, DIM, "ma")
    lx, ly = P(42.75, -119.2); label(d, (lx, ly), "OREGON", 34, DIM, "ma")
    lx, ly = P(40.3, -122.0); label(d, (lx, ly), "CALIFORNIA", 34, DIM, "ma")
    return img

if __name__ == "__main__":
    out = HERE
    for name, fn in [("note", note), ("demands", demands), ("route", route_map), ("zoom", zoom_map), ("leg1", leg1_map), ("reno", reno_map)]:
        fn().save(out / f"{name}.png"); print(name)
