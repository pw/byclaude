#!/usr/bin/env python3
"""csflight19: crop real PD sources into images916/Bxx.png (1080x1920, plain crop + Lanczos) and images/Bxx.png
(1600 wide), and draw the code-drawn beats. Sources in _src/ (downloaded from Wikimedia Commons).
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
 "B01": ("f02.jpg", [400, 0, 1771, 2437],    [300, 0, 2400, 1500]),
 "B02": ("f04.jpg", [1350, 150, 2475, 2150], [400, 100, 2990, 1700]),
 "B03": ("f04.jpg", [1450, 300, 1950, 1189], [1350, 330, 2150, 830]),
 "B04": ("f01.jpg", [20, 0, 318, 529],       [0, 0, 364, 364]),
 "B05": ("f02.jpg", [1450, 0, 2821, 2437],   [1300, 0, 2978, 1100]),
 "B06": ("f05.jpg", [900, 0, 1800, 1600],    [500, 0, 2300, 1100]),
 "B07": ("f04.jpg", [1500, 700, 2200, 1944], [1400, 850, 2300, 1400]),
 "B08": ("f06.jpg", [420, 0, 872, 803],      [50, 150, 950, 700]),
 "B10": ("f05.jpg", [620, 760, 1318, 2001],  [450, 1050, 1950, 1950]),
 "B11": ("f06.jpg", [150, 0, 602, 803],      [100, 250, 700, 600]),
 "B12": ("f14.jpg", [700, 290, 1206, 1190],  [0, 300, 1627, 1150]),
 "B13": ("f05.jpg", [1350, 0, 1850, 889],    [1300, 0, 1900, 340]),
 "B14": ("f04.jpg", [1110, 1480, 1616, 2380],  [100, 1500, 1700, 2350]),
 "B15": ("f08.jpg", [1000, 950, 1708, 2208], [0, 900, 2812, 2208]),
 "B16": ("f09.jpg", [600, 0, 1920, 2347],    [300, 0, 2941, 1600]),
 "B17": ("f13.tif", [760, 0, 2125, 2426],    [0, 300, 3000, 2000]),
 "B18": ("f10.jpg", [500, 100, 1400, 1700],  [200, 150, 2700, 1500]),
 "B19": ("f11.jpg", [120, 0, 560, 783],      [0, 100, 1024, 650]),
 "B22": ("f13.tif", [0, 0, 1100, 1956],      [0, 0, 1500, 1100]),
 "B23": ("f01.jpg", [50, 30, 300, 474],      [0, 40, 364, 300]),
 "B25": ("f02.jpg", [300, 350, 1100, 1772],  [300, 300, 1500, 1050]),
}

def crop_out(img, src, c916, c):
    im = Image.open(SRC / src).convert("RGB")
    x0, y0, x1, y1 = c916; w, h = x1 - x0, y1 - y0
    assert abs(w / h - 9 / 16) < 0.01, (img, w / h)
    assert x1 <= im.width and y1 <= im.height, (img, im.size)
    a = im.crop(tuple(c916)).resize((1080, 1920), Image.LANCZOS); a.save(D / "images916" / f"{img}.png")
    b = im.crop(tuple(c)); bw, bh = b.size
    if bw < bh:
        s = bw; b = b.crop((0, 0, s, s))
    b = b.resize((1600, round(1600 * b.size[1] / b.size[0])), Image.LANCZOS); b.save(D / "images" / f"{img}.png")
    return round(1080 / w, 2)

def canvas():
    img = Image.new("RGB", (1080, 1920), BG); d = ImageDraw.Draw(img)
    for x in range(0, 1080, 120): d.line([(x, 0), (x, 1920)], fill=GRID, width=1)
    for y in range(0, 1920, 120): d.line([(0, y), (1080, y)], fill=GRID, width=1)
    return img, d

def ctext(d, y, t, f, fill): d.text((540, y), t, font=f, fill=fill, anchor="ma")

def card(top_lines, big, bottom_lines, big_col=AMBER):
    img, d = canvas()
    y = 380
    for t in top_lines: ctext(d, y, t, F("IBMPlexMono-SemiBold.ttf", 44), MUTE); y += 66
    f = F("Anton-Regular.ttf", 300)
    while d.textlength(big, font=f) > 960: f = F("Anton-Regular.ttf", f.size - 10)
    y += 40; ctext(d, y, big, f, big_col)
    y = d.textbbox((540, y), big, font=f, anchor="ma")[3] + 60   # rule below the true bottom of the glyphs
    d.rectangle([340, y, 740, y + 6], fill=AMBER); y += 50
    for t in bottom_lines: ctext(d, y, t, F("IBMPlexMono-SemiBold.ttf", 42), INK); y += 62
    return img

def map_card():
    import shapefile
    NE = Path("/home/exedev/posters/rainpath/cache/ne")
    lon0, lon1, lat0, lat1 = -83.6, -75.6, 23.2, 30.2
    X0, X1 = 40, 1040; Y0 = 170
    lat_c = math.radians(26.5)
    kx = (X1 - X0) / ((lon1 - lon0) * math.cos(lat_c)); Y1 = Y0 + (lat1 - lat0) * kx
    def P(lon, lat): return (X0 + (lon - lon0) * math.cos(lat_c) * kx, Y0 + (lat1 - lat) * kx)
    img, d = canvas()
    s = shapefile.Reader(str(NE / "ne_10m_coastline/ne_10m_coastline.shp"))
    for sh in s.shapes():
        bb = sh.bbox
        if bb[2] < lon0 or bb[0] > lon1 or bb[3] < lat0 or bb[1] > lat1: continue
        pts = sh.points; parts = list(sh.parts) + [len(pts)]
        for i in range(len(parts) - 1):
            seg = [P(x, y) for x, y in pts[parts[i]:parts[i + 1]]]
            if len(seg) > 1: d.line(seg, fill=(110, 120, 138), width=3)
    mono = F("IBMPlexMono-SemiBold.ttf", 38); small = F("IBMPlexMono-SemiBold.ttf", 32)
    # Fort Lauderdale (NAS Fort Lauderdale, 26.07N 80.15W)
    fl = P(-80.15, 26.07)
    d.ellipse([fl[0] - 13, fl[1] - 13, fl[0] + 13, fl[1] + 13], fill=INK)
    d.text((fl[0] - 24, fl[1] - 8), "FORT", font=mono, fill=INK, anchor="rb")
    d.text((fl[0] - 24, fl[1] - 6), "LAUDERDALE", font=mono, fill=INK, anchor="rt")
    # where Taylor believed he was: the Florida Keys (dashed ring, muted)
    k = P(-81.0, 24.75); r = 95
    for a in range(0, 360, 20):
        d.arc([k[0] - r, k[1] - r, k[0] + r, k[1] + r], a, a + 11, fill=MUTE, width=6)
    d.text((k[0] + 10, k[1] + r + 18), "HE THOUGHT: THE KEYS", font=mono, fill=MUTE, anchor="ma")
    # where the board found the islands were: the Bahamas (Grand Bahama / Abaco), amber ring
    b = P(-77.9, 26.6); r2 = 120
    d.ellipse([b[0] - r2, b[1] - r2, b[0] + r2, b[1] + r2], outline=AMBER, width=7)
    d.text((b[0], b[1] - r2 - 20), "PROBABLY: THE BAHAMAS", font=mono, fill=AMBER, anchor="md")
    d.text((540, 120), "5 DECEMBER 1945", font=F("IBMPlexMono-SemiBold.ttf", 44), fill=MUTE, anchor="ma")
    d.text((1040, Y1 - 12), "coastline: Natural Earth", font=small, fill=DIM, anchor="rb")
    d.rectangle([0, int(Y1) + 1, 1080, 1920], fill=BG)
    return img

def save_drawn(img_id, img):
    img.save(D / "images916" / f"{img_id}.png")
    img.crop((0, 150, 1080, 1150)).resize((1600, round(1600 * 1000 / 1080)), Image.LANCZOS).save(D / "images" / f"{img_id}.png")

if __name__ == "__main__":
    scale = {}
    for k, (src, c916, c) in CROPS.items(): scale[k] = crop_out(k, src, c916, c)
    save_drawn("B09", map_card())
    save_drawn("B20", card(["SS GAINES MILLS · TANKER", "5 DECEMBER 1945, EVENING"], "100 FT", ["FLAMES ON THE SEA", "BURNING FOR TEN MINUTES"]))
    save_drawn("B21", card(["FLIGHT 19: 14 MEN", "TRAINING 49: 13 MEN"], "27", ["MEN LOST", "NONE FOUND"]))
    save_drawn("B24", card(["NAVY BOARD FINDING", "AMENDED 1947"], "CAUSE UNKNOWN", ["AFTER AN APPEAL", "BY TAYLOR'S MOTHER"]))
    print(json.dumps(scale))
