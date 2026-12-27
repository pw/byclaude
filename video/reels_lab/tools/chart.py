#!/usr/bin/env python3
"""Still Unsolved "chart" concept: five code-drawn navigator's charts per film.

    python3 chart.py ~/byclaude/video/<name>/chart.json      -> ~/byclaude/video/<name>/images/B01..B05.png

No photographs, no generated images. Coastlines and land from Natural Earth 10m (public domain), projected
Mercator per frame. Every point, ring and line comes from the film's data file; the renderer invents nothing.

Data file (one per film): see ~/byclaude/video/chartceleste/chart.json for the shape.
  points  : precise positions ("precise": true) get a fix mark; approximate ones ("approx_nmi": r) get a dashed
            ring of that radius and must carry "approx." in their label text.
  lines   : polylines in lon/lat; style amber (recorded), amber_dash (approximate), ivory_dot (unknown / planned)
  frames  : per image: center [lon,lat], span (degrees of longitude across the frame), grid step, which
            lines/points/places/texts/rings/bands/boxes to draw, and where labels sit (dx, dy in px at 1800 wide).
"""
import json, math, sys
from pathlib import Path

import numpy as np
import shapefile
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy import ndimage

NE = Path.home() / "posters/rainpath/cache/ne"
W, H, SS = 1800, 1200, 2                       # output size, supersampling factor
WS, HS = W * SS, H * SS

SEA_DEEP, SEA_LIGHT = (9, 25, 42), (19, 46, 70)
LAND, LAND_EDGE = (232, 224, 206), (214, 202, 178)
COAST = (24, 33, 44)
WATERLINE = (150, 186, 212)
GRID = (128, 166, 198)
AMBER = (243, 172, 62)
IVORY = (238, 230, 212)
PALE = (156, 190, 216)
COORD = (190, 216, 236)                        # brighter pale for text that must read on a phone
INK = (34, 42, 52)

FONT_DIR = Path.home() / ".fonts"
FONTS = {
    # sizes in px at 1800 wide; the reel shows the frame ~390 px wide on a phone (x0.22), so anything a viewer
    # must read is >= ~50 px here (~11 px on the phone). Grid and scale labels may stay small.
    "head": (FONT_DIR / "BarlowSemiCondensed-SemiBold.ttf", 76),
    "date": (FONT_DIR / "BarlowSemiCondensed-SemiBold.ttf", 62),
    "coord": (FONT_DIR / "BarlowSemiCondensed-SemiBold.ttf", 54),
    "note": (FONT_DIR / "XCharter-Italic.otf", 52),
    "place": (FONT_DIR / "XCharter-Italic.otf", 46),
    "placebig": (FONT_DIR / "XCharter-Roman.otf", 54),
    "sea": (FONT_DIR / "XCharter-Italic.otf", 42),
    "grid": (FONT_DIR / "BarlowSemiCondensed-Medium.ttf", 28),
    "ctitle": (FONT_DIR / "XCharter-Bold.otf", 56),
    "cline": (FONT_DIR / "XCharter-Italic.otf", 40),
    "small": (FONT_DIR / "BarlowSemiCondensed-Medium.ttf", 28),
    "box": (FONT_DIR / "BarlowSemiCondensed-Medium.ttf", 50),
    "boxhead": (FONT_DIR / "BarlowSemiCondensed-SemiBold.ttf", 54),
    "linelab": (FONT_DIR / "XCharter-Italic.otf", 44),
}
_font_cache = {}


def font(kind, scale=1.0):
    path, size = FONTS[kind]
    key = (kind, scale)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(str(path), int(size * scale * SS))
    return _font_cache[key]


# ---------- projection ----------

def merc(lat):
    lat = max(-84.0, min(84.0, lat))
    return math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))


class View:
    def __init__(self, center, span):
        self.lon0, self.lat0 = center
        self.k = WS / math.radians(span)          # supersampled px per radian of longitude
        self.y0 = merc(self.lat0)

    def xy(self, lon, lat):
        x = WS / 2 + math.radians(lon - self.lon0) * self.k
        y = HS / 2 - (merc(lat) - self.y0) * self.k
        return x, y

    def xy_np(self, lon, lat):
        lat = np.clip(lat, -84, 84)
        x = WS / 2 + np.radians(lon - self.lon0) * self.k
        y = HS / 2 - (np.log(np.tan(np.pi / 4 + np.radians(lat) / 2)) - self.y0) * self.k
        return x, y

    def lonlat(self, x, y):
        lon = self.lon0 + math.degrees((x - WS / 2) / self.k)
        m = self.y0 + (HS / 2 - y) / self.k
        lat = math.degrees(2 * math.atan(math.exp(m)) - math.pi / 2)
        return lon, lat

    def px_per_nmi(self, lat):
        """supersampled px per nautical mile (1 nmi = 1 minute of latitude) at this latitude."""
        _, y1 = self.xy(self.lon0, lat - 1 / 120)
        _, y2 = self.xy(self.lon0, lat + 1 / 120)
        return abs(y1 - y2)

    def bounds(self):
        lon_w, lat_n = self.lonlat(0, 0)
        lon_e, lat_s = self.lonlat(WS, HS)
        return lon_w, lat_s, lon_e, lat_n


def offset_nmi(lon, lat, bearing_deg, nmi):
    """point nmi nautical miles from (lon, lat) on a bearing (flat-earth, fine for tens of miles)."""
    b = math.radians(bearing_deg)
    dlat = nmi * math.cos(b) / 60
    dlon = nmi * math.sin(b) / 60 / math.cos(math.radians(lat))
    return lon + dlon, lat + dlat


# ---------- shapefiles (read once) ----------
_shapes = {}


def shapes(name):
    if name not in _shapes:
        r = shapefile.Reader(str(NE / name / name))
        _shapes[name] = r.shapes()
    return _shapes[name]


def ring_area(pts):
    a = 0.0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
        a += x1 * y2 - x2 * y1
    return a / 2


def land_mask(view):
    """True where land. Rasterised from the Natural Earth ocean polygon (outer rings = sea, holes = islands)."""
    m = Image.new("L", (WS, HS), 255)
    d = ImageDraw.Draw(m)
    lon_w, lat_s, lon_e, lat_n = view.bounds()
    outers, holes = [], []
    for shp in shapes("ne_10m_ocean"):
        parts = list(shp.parts) + [len(shp.points)]
        pts_all = np.array(shp.points)
        for a, b in zip(parts, parts[1:]):
            ring = pts_all[a:b]
            if len(ring) < 3:
                continue
            bx0, by0 = ring.min(0)
            bx1, by1 = ring.max(0)
            area = ring_area([tuple(p) for p in ring[:: max(1, len(ring) // 2000)]])
            is_outer = area < 0          # shapefile outer rings are clockwise
            if not is_outer and (bx1 < lon_w - 1 or bx0 > lon_e + 1 or by1 < lat_s - 1 or by0 > lat_n + 1):
                continue
            (outers if is_outer else holes).append(ring)
    for ring in outers:
        x, y = view.xy_np(ring[:, 0], ring[:, 1])
        d.polygon(list(zip(x.tolist(), y.tolist())), fill=0)
    for ring in holes:
        x, y = view.xy_np(ring[:, 0], ring[:, 1])
        d.polygon(list(zip(x.tolist(), y.tolist())), fill=255)
    return np.array(m) > 127


def coast_lines(view):
    lon_w, lat_s, lon_e, lat_n = view.bounds()
    out = []
    for shp in shapes("ne_10m_coastline"):
        b = shp.bbox
        if b[2] < lon_w - 1 or b[0] > lon_e + 1 or b[3] < lat_s - 1 or b[1] > lat_n + 1:
            continue
        pts = np.array(shp.points)
        parts = list(shp.parts) + [len(pts)]
        for a, c in zip(parts, parts[1:]):
            x, y = view.xy_np(pts[a:c, 0], pts[a:c, 1])
            out.append(list(zip(x.tolist(), y.tolist())))
    return out


def border_lines(view):
    lon_w, lat_s, lon_e, lat_n = view.bounds()
    out = []
    for shp in shapes("ne_10m_admin_0_boundary_lines_land"):
        b = shp.bbox
        if b[2] < lon_w or b[0] > lon_e or b[3] < lat_s or b[1] > lat_n:
            continue
        pts = np.array(shp.points)
        x, y = view.xy_np(pts[:, 0], pts[:, 1])
        out.append(list(zip(x.tolist(), y.tolist())))
    return out


# ---------- drawing helpers ----------

def rgba(c, a):
    return (c[0], c[1], c[2], int(a))


def dashed(d, pts, fill, width, dash, gap):
    """dashed polyline through pts (supersampled px); the dash pattern runs on across vertices."""
    carry, on = 0.0, True
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        seg = math.hypot(x2 - x1, y2 - y1)
        if seg == 0:
            continue
        pos = 0.0
        while True:
            step = (dash if on else gap) - carry
            end = pos + step
            last = end >= seg
            if last:
                end = seg
            if on and end > pos:
                d.line([(x1 + (x2 - x1) * pos / seg, y1 + (y2 - y1) * pos / seg),
                        (x1 + (x2 - x1) * end / seg, y1 + (y2 - y1) * end / seg)], fill=fill, width=width)
            if last:
                carry += end - pos
                break
            carry, on, pos = 0.0, not on, end


def dotted(d, pts, fill, r, gap):
    carry = 0.0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        seg = math.hypot(x2 - x1, y2 - y1)
        pos = gap - carry if carry else 0.0
        while pos <= seg:
            x, y = x1 + (x2 - x1) * pos / seg, y1 + (y2 - y1) * pos / seg
            d.ellipse([x - r, y - r, x + r, y + r], fill=fill)
            pos += gap
        carry = seg - (pos - gap)


def dashed_circle(d, cx, cy, r, fill, width, n=None):
    n = n or max(16, int(2 * math.pi * r / (14 * SS)) // 2 * 2)
    for i in range(0, n, 2):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
        d.arc([cx - r, cy - r, cx + r, cy + r], math.degrees(a0), math.degrees(a1), fill=fill, width=width)


def text(d, xy, s, kind, fill, anchor="la", halo=None, spacing=0, scale=1.0):
    f = font(kind, scale)
    if spacing:
        s = (" " * 0).join(s)
    kw = dict(font=f, fill=fill, anchor=anchor)
    if halo:
        kw.update(stroke_width=int(halo[1] * SS), stroke_fill=halo[0])
    d.text(xy, s, **kw)
    return d.textbbox(xy, s, font=f, anchor=anchor)


def tracked(s, n=1):
    """letter-spaced caps using thin spaces."""
    return ("\u2009" * n).join(s)


def fmt_deg(v, axis, step):
    if abs(v) < 1e-9:
        return "0°"
    hemi = ("N" if v >= 0 else "S") if axis == "lat" else ("E" if v >= 0 else "W")
    v = abs(v)
    deg = int(math.floor(v + 1e-9))
    mins = round((v - deg) * 60)
    if mins == 60:
        deg, mins = deg + 1, 0
    if step >= 1 or mins == 0:
        return f"{deg}°{hemi}"
    return f"{deg}°{mins:02d}′{hemi}"


def sea_only(layer, land):
    a = np.array(layer)
    a[..., 3] = (a[..., 3] * (~land)).astype(np.uint8)
    return Image.fromarray(a, "RGBA")


def line_label(base, view, ln, lab):
    """italic label set along a line, at fraction `at` of its length, offset `off` px to one side."""
    pts = [view.xy(lo, la) for lo, la in ln["pts"]]
    segs = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])]
    target, acc = sum(segs) * lab.get("at", 0.5), 0.0
    for (a, b), L in zip(zip(pts, pts[1:]), segs):
        if acc + L >= target and L > 0:
            t = (target - acc) / L
            x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
            ang = math.atan2(b[1] - a[1], b[0] - a[0])
            break
        acc += L
    if "at_ll" in lab:                               # anchor at the nearest point of the line to a lon/lat
        qx, qy = view.xy(*lab["at_ll"])
        best = None
        for a, b in zip(pts, pts[1:]):
            dx_, dy_ = b[0] - a[0], b[1] - a[1]
            L2 = dx_ * dx_ + dy_ * dy_ or 1.0
            t = max(0.0, min(1.0, ((qx - a[0]) * dx_ + (qy - a[1]) * dy_) / L2))
            px_, py_ = a[0] + dx_ * t, a[1] + dy_ * t
            dd = (px_ - qx) ** 2 + (py_ - qy) ** 2
            if best is None or dd < best[0]:
                best = (dd, px_, py_, math.atan2(dy_, dx_))
        _, x, y, ang = best
    if math.cos(ang) < 0:
        ang += math.pi
    off = lab.get("off", -34) * SS
    x, y = x - math.sin(ang) * off, y + math.cos(ang) * off
    f = font("linelab", lab.get("scale", 1.0))
    tmp = Image.new("RGBA", (WS // 2, 300 * SS), (0, 0, 0, 0))
    td = ImageDraw.Draw(tmp)
    col = AMBER if lab.get("amber") else IVORY
    td.text((WS // 4, 150 * SS), lab["text"], font=f, fill=rgba(col, 245), anchor="mm",
            stroke_width=int(4 * SS), stroke_fill=rgba(SEA_DEEP, 235))
    rot = tmp.rotate(-math.degrees(ang), resample=Image.BICUBIC, expand=True)
    layer = Image.new("RGBA", (WS, HS), (0, 0, 0, 0))
    layer.paste(rot, (int(x - rot.width / 2), int(y - rot.height / 2)), rot)
    return Image.alpha_composite(base, layer)


# ---------- the frame ----------

def render_frame(data, fr, out_path):
    view = View(fr["center"], fr["span"])
    land = land_mask(view)

    # sea: radial ink gradient + grain
    yy, xx = np.mgrid[0:HS, 0:WS].astype(np.float32)
    rr = np.hypot((xx - WS * 0.55) / WS, (yy - HS * 0.45) / HS)
    t = np.clip(rr / 0.75, 0, 1)[..., None]
    sea = np.array(SEA_LIGHT, np.float32) * (1 - t) + np.array(SEA_DEEP, np.float32) * t
    rng = np.random.default_rng(7)
    sea += rng.normal(0, 2.2, (HS, WS, 1)).astype(np.float32)

    # land: ivory, slightly deeper tint along the coast, faint grain
    dist_land = ndimage.distance_transform_edt(land)            # inside land: distance to sea
    dist_sea = ndimage.distance_transform_edt(~land)            # inside sea: distance to land
    edge = np.clip(1 - dist_land / (14 * SS), 0, 1)[..., None]
    landc = np.array(LAND, np.float32) * (1 - edge * 0.55) + np.array(LAND_EDGE, np.float32) * (edge * 0.55)
    landc = landc + rng.normal(0, 3.0, (HS, WS, 1)).astype(np.float32)
    img = np.where(land[..., None], landc, sea)

    # waterlines: the old engraver's lines that follow the coast out to sea
    if not fr.get("no_waterlines"):
        for i, dpx in enumerate((7, 15, 26, 40)):
            dd = dpx * SS * fr.get("waterline_scale", 1.0)
            a = np.clip(1 - np.abs(dist_sea - dd) / (0.9 * SS), 0, 1) * (~land)
            alpha = (0.42, 0.30, 0.20, 0.12)[i]
            img = img * (1 - a[..., None] * alpha) + np.array(WATERLINE, np.float32) * (a[..., None] * alpha)

    base = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    over = Image.new("RGBA", (WS, HS), (0, 0, 0, 0))
    d = ImageDraw.Draw(over)

    # graticule
    step = fr["grid"]
    lon_w, lat_s, lon_e, lat_n = view.bounds()
    glines = []
    lon = math.ceil(lon_w / step) * step
    while lon < lon_e:
        x, _ = view.xy(lon, 0)
        d.line([(x, 0), (x, HS)], fill=rgba(GRID, 62), width=int(1.4 * SS))
        glines.append(("lon", lon, x))
        lon += step
    lat = math.ceil(lat_s / step) * step
    while lat < lat_n:
        _, y = view.xy(0, lat)
        d.line([(0, y), (WS, y)], fill=rgba(GRID, 62), width=int(1.4 * SS))
        glines.append(("lat", lat, y))
        lat += step

    # borders between countries (very faint, on land)
    for pl in (border_lines(view) if data.get("borders", True) and fr.get("borders", True) else []):
        dashed(d, pl, rgba(INK, 70), int(1.2 * SS), 6 * SS, 5 * SS)

    # coastline
    for pl in coast_lines(view):
        if len(pl) > 1:
            d.line(pl, fill=rgba(COAST, 255), width=int(1.8 * SS), joint="curve")

    base = Image.alpha_composite(base, over)
    over = Image.new("RGBA", (WS, HS), (0, 0, 0, 0))
    d = ImageDraw.Draw(over)

    # compass rose (decorative, true north up)
    if fr.get("rose"):
        rx, ry, rr_ = [v * SS for v in fr["rose"]]
        draw_rose(d, rx, ry, rr_)

    # sea / area labels
    for tx in fr.get("texts", []):
        x, y = view.xy(tx["lon"], tx["lat"])
        style = tx.get("style", "sea")
        if style == "sea":
            text(d, (x, y), tracked(tx["text"].upper(), 2), "sea", rgba(PALE, 175), anchor="mm", scale=tx.get("scale", 1.0))
        elif style == "land":
            text(d, (x, y), tx["text"], "place", rgba(INK, 200), anchor="mm", scale=tx.get("scale", 1.0))
        elif style == "note":
            text(d, (x, y), tx["text"], "note", rgba(IVORY, 220), anchor=tx.get("anchor", "mm"),
                 halo=(rgba(SEA_DEEP, 230), 3), scale=tx.get("scale", 1.0))

    # bands (e.g. a stretch of coast where a sighting was reported, no exact point)
    for bd in fr.get("bands", []):
        pts = [view.xy(lo, la) for lo, la in bd["pts"]]
        w = int(bd.get("width", 34) * SS)
        glow = Image.new("RGBA", (WS, HS), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)
        gd.line(pts, fill=rgba(AMBER, 150), width=w, joint="curve")
        for p in (pts[0], pts[-1]):
            gd.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2], fill=rgba(AMBER, 150))
        glow = glow.filter(ImageFilter.GaussianBlur(w * 0.35))
        over = Image.alpha_composite(over, glow)
        d = ImageDraw.Draw(over)
        dashed(d, pts, rgba(AMBER, 255), int(4 * SS), 16 * SS, 11 * SS)
        for p in (pts[0], pts[-1]):
            d.ellipse([p[0] - 7 * SS, p[1] - 7 * SS, p[0] + 7 * SS, p[1] + 7 * SS], outline=rgba(AMBER, 255), width=int(3 * SS))

    # areas: a soft amber wash along a stretch of sea where a report places her, no line, no edge (never a track)
    for ar in fr.get("areas", []):
        pts = [view.xy(lo, la) for lo, la in ar["pts"]]
        w = ar["width_nmi"] * view.px_per_nmi(fr["center"][1])
        glow = Image.new("RGBA", (WS, HS), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)
        gd.line(pts, fill=rgba(AMBER, 255), width=int(w), joint="curve")
        for p in (pts[0], pts[-1]):
            gd.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2], fill=rgba(AMBER, 255))
        glow = glow.filter(ImageFilter.GaussianBlur(w * 0.28))
        a = np.array(glow)
        keep = ~land
        if ar.get("close_inlets_px"):              # morphological closing of the land: inlets and lagoons stay clear
            R = ar["close_inlets_px"] * SS
            land_dil = land | (dist_sea < R)
            keep = ~((ndimage.distance_transform_edt(land_dil) >= R) | land)
        if ar.get("clip_poly"):                    # e.g. the seaward side of a coast, so inlets stay clear
            cm = Image.new("L", (WS, HS), 0)
            ImageDraw.Draw(cm).polygon([view.xy(lo, la) for lo, la in ar["clip_poly"]], fill=255)
            cm = cm.filter(ImageFilter.GaussianBlur(ar.get("clip_blur_px", 0) * SS))
            keep = keep * (np.array(cm, np.float32) / 255)
        a[..., 3] = (a[..., 3].astype(np.float32) * ar.get("alpha", 0.42) * keep).astype(np.uint8)
        over = Image.alpha_composite(over, Image.fromarray(a, "RGBA"))
        d = ImageDraw.Draw(over)

    # rings (approximate areas / distances); "sea_only" hides the parts that fall on land
    for rg in fr.get("rings", []):
        cx, cy = view.xy(*rg["center"])
        col = AMBER if rg.get("amber") else IVORY
        layer = Image.new("RGBA", (WS, HS), (0, 0, 0, 0)) if rg.get("sea_only") else over
        ld_ = ImageDraw.Draw(layer)
        for rn in rg["r_nmi"]:
            r = rn * view.px_per_nmi(rg["center"][1])
            if rg.get("fill"):
                ld_.ellipse([cx - r, cy - r, cx + r, cy + r], fill=rgba(col, rg["fill"]))
            dashed_circle(ld_, cx, cy, r, rgba(col, rg.get("alpha", 200)), int(rg.get("width", 2.2) * SS))
        if rg.get("sea_only"):
            over = Image.alpha_composite(over, sea_only(layer, land))
            d = ImageDraw.Draw(over)
        for lb in rg.get("ring_labels", []):          # small text on a ring, e.g. "45 mi"
            r = lb["r_nmi"] * view.px_per_nmi(rg["center"][1])
            ang = math.radians(lb["angle"])
            text(d, (cx + r * math.sin(ang), cy - r * math.cos(ang)), lb["text"], "coord", rgba(col, 255),
                 anchor="mm", halo=(rgba(SEA_DEEP, 235), 4), scale=lb.get("scale", 0.8))
        if rg.get("label"):
            draw_label(d, cx, cy, rg["label"], AMBER if rg.get("amber") else IVORY)

    base = Image.alpha_composite(base, over)

    # voyage lines (amber with a soft glow)
    for lid in fr.get("lines", []):
        ln = data["lines"][lid]
        pts = [view.xy(lo, la) for lo, la in ln["pts"]]
        upto = None
        style = ln["style"]
        glow = Image.new("RGBA", (WS, HS), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)
        if style == "amber":
            gd.line(pts, fill=rgba(AMBER, 150), width=int(14 * SS), joint="curve")
        glow = glow.filter(ImageFilter.GaussianBlur(9 * SS))
        base = Image.alpha_composite(base, glow)
        lo_ = Image.new("RGBA", (WS, HS), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lo_)
        if style == "amber":
            ld.line(pts, fill=rgba(AMBER, 255), width=int(5 * SS), joint="curve")
        elif style == "amber_dash":
            dashed(ld, pts, rgba(AMBER, 235), int(4 * SS), 18 * SS, 12 * SS)
        elif style == "ivory_dot":
            dotted(ld, pts, rgba(IVORY, 215), 3.2 * SS, 17 * SS)
        elif style == "bearing":
            dashed(ld, pts, rgba(IVORY, 230), int(2.6 * SS), 10 * SS, 8 * SS)
        base = Image.alpha_composite(base, lo_)
        if ln.get("arrow"):
            a = Image.new("RGBA", (WS, HS), (0, 0, 0, 0))
            draw_arrow(ImageDraw.Draw(a), pts[-2], pts[-1], AMBER if style.startswith("amber") else IVORY)
            base = Image.alpha_composite(base, a)

    for lab in fr.get("line_labels", []):
        base = line_label(base, view, data["lines"][lab["line"]], lab)

    over = Image.new("RGBA", (WS, HS), (0, 0, 0, 0))
    d = ImageDraw.Draw(over)

    # places (towns / capes): small ink dot + italic name
    for pl in fr.get("places", []):
        p = data["places"][pl["id"]]
        x, y = view.xy(p["lon"], p["lat"])
        on_land = pl.get("on_land", True)
        if p.get("kind", "town") == "town":
            d.ellipse([x - 7 * SS, y - 7 * SS, x + 7 * SS, y + 7 * SS], fill=rgba(INK, 255),
                      outline=rgba(IVORY, 255), width=int(2 * SS))
        else:  # cape / point: a small tick
            d.line([(x - 6 * SS, y), (x + 6 * SS, y)], fill=rgba(INK, 255), width=int(2 * SS))
        tx_, ty_ = x + pl.get("dx", 14) * SS, y + pl.get("dy", 0) * SS
        kind = "placebig" if pl.get("big") else "place"
        if pl.get("sea_side"):
            text(d, (tx_, ty_), pl.get("name", p["name"]), kind, rgba(IVORY, 240), anchor=pl.get("anchor", "lm"),
                 halo=(rgba(SEA_DEEP, 230), 3))
        else:
            text(d, (tx_, ty_), pl.get("name", p["name"]), kind, rgba(INK, 255), anchor=pl.get("anchor", "lm"),
                 halo=(rgba(LAND, 220), 3))

    # points and their labels
    for pr in fr.get("points", []):
        p = data["points"][pr["id"]]
        x, y = view.xy(p["lon"], p["lat"])
        col = AMBER if pr.get("focus") else IVORY
        if p.get("precise"):
            draw_fix(d, x, y, col, big=pr.get("focus"))
        else:
            r = max(p["approx_nmi"] * view.px_per_nmi(p["lat"]), (30 if pr.get("focus") else 20) * SS)
            layer = Image.new("RGBA", (WS, HS), (0, 0, 0, 0)) if pr.get("sea_only") else over
            pd_ = ImageDraw.Draw(layer)
            pd_.ellipse([x - r, y - r, x + r, y + r], fill=rgba(col, 26))
            dashed_circle(pd_, x, y, r, rgba(col, 255), int(3 * SS))
            if pr.get("sea_only"):
                over = Image.alpha_composite(over, sea_only(layer, land))
                d = ImageDraw.Draw(over)
        if pr.get("label"):
            draw_label(d, x, y, pr["label"], col)

    # boxes (a note panel, e.g. sightings without a position)
    occupied = [draw_box(d, bx) for bx in fr.get("boxes", [])]

    # scale bar
    if fr.get("scale", True):
        occupied.append(draw_scale(d, view, fr))

    # cartouche
    if fr.get("cartouche", True):
        occupied.append(draw_cartouche(d, data["cartouche"], fr.get("cartouche_pos", "tr")))

    # graticule labels (inside the neatline band)
    def grid_label(xy, s, anchor):
        if s in fr.get("grid_skip", []):
            return                                   # label would sit under a line or mark
        bb = d.textbbox(xy, s, font=font("grid"), anchor=anchor)
        m = 10 * SS
        if any(bb[0] < r[2] + m and bb[2] > r[0] - m and bb[1] < r[3] + m and bb[3] > r[1] - m for r in occupied):
            return                                   # never print a degree label under a box
        on_land = land[int(min(HS - 1, max(0, xy[1]))), int(min(WS - 1, max(0, xy[0] + (20 * SS if anchor == "lm" else 0))))]
        if on_land:
            text(d, xy, s, "grid", rgba(INK, 235), anchor=anchor, halo=(rgba(LAND, 230), 3))
        else:
            text(d, xy, s, "grid", rgba(PALE, 235), anchor=anchor, halo=(rgba(SEA_DEEP, 220), 3))

    for axis, v, pos in glines:
        s = fmt_deg(v, axis, step)
        if axis == "lon" and 150 * SS < pos < WS - 150 * SS:
            grid_label((pos, HS - 86 * SS), s, "mm")
        if axis == "lat" and 130 * SS < pos < HS - 150 * SS:
            grid_label((98 * SS, pos), s, "lm")

    # neatline: thin double rule + alternating degree bar
    draw_neatline(d, view, step)

    base = Image.alpha_composite(base, over)
    # a faint vignette so the edges sit back
    vg = np.clip((rr - 0.45) / 0.5, 0, 1) * 0.28
    vimg = Image.fromarray((vg * 255).astype(np.uint8), "L")
    dark = Image.new("RGBA", (WS, HS), (4, 12, 22, 255))
    dark.putalpha(vimg)
    base = Image.alpha_composite(base, dark)

    out = base.convert("RGB").resize((W, H), Image.LANCZOS)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out.save(out_path, optimize=True)
    return out_path


def draw_fix(d, x, y, col, big=False):
    s = SS * (1.25 if big else 1.0)
    d.ellipse([x - 22 * s, y - 22 * s, x + 22 * s, y + 22 * s], outline=rgba(col, 255), width=int(3 * s))
    d.ellipse([x - 7 * s, y - 7 * s, x + 7 * s, y + 7 * s], fill=rgba(col, 255))
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        d.line([(x + dx * 28 * s, y + dy * 28 * s), (x + dx * 40 * s, y + dy * 40 * s)], fill=rgba(col, 255), width=int(3 * s))


def draw_label(d, x, y, lab, col):
    """a block of lines placed at (x+dx, y+dy); leader line from the mark to the block."""
    styles = {
        "head": ("head", None),
        "date": ("date", IVORY),
        "coord": ("coord", COORD),
        "note": ("note", IVORY),
    }
    bx, by = x + lab["dx"] * SS, y + lab["dy"] * SS
    align = lab.get("align", "left")
    anchor = "la" if align == "left" else "ra"
    cy = by
    boxes = []
    for s, kind in lab["lines"]:
        fk, fc = styles[kind]
        fill = col if fc is None else fc
        s2 = tracked(s, 1) if kind == "head" else s
        sc = lab.get("scale", 1.0) * (lab.get("head_scale", 1.0) if kind == "head" else 1.0)
        bb = text(d, (bx, cy), s2, fk, rgba(fill, 255), anchor=anchor, halo=(rgba(SEA_DEEP, 235), 4), scale=sc)
        boxes.append(bb)
        cy = bb[3] + (12 if kind == "head" else 8) * SS
    if lab.get("leader", True):
        top = boxes[0]
        lx = top[0] - 12 * SS if align == "left" else top[2] + 12 * SS
        ly = (top[1] + top[3]) / 2
        # stop the leader short of the mark
        ang = math.atan2(ly - y, lx - x)
        gap = lab.get("gap", 46) * SS
        sx, sy = x + math.cos(ang) * gap, y + math.sin(ang) * gap
        if math.hypot(lx - sx, ly - sy) > 10 * SS:
            d.line([(sx, sy), (lx, ly)], fill=rgba(col, 230), width=int(2 * SS))


def draw_box(d, bx):
    x, y = bx["x"] * SS, bx["y"] * SS
    sc = bx.get("scale", 1.0)
    pad = 30 * SS
    lines = bx["lines"]
    f_head, f_body = font("boxhead", sc), font("box", sc)
    hs, bs = FONTS["boxhead"][1] * sc * SS, FONTS["box"][1] * sc * SS
    widths = [d.textbbox((0, 0), tracked(lines[0], 1), font=f_head)[2]] + [d.textbbox((0, 0), s, font=f_body)[2] for s in lines[1:]]
    w = max(widths) + 2 * pad
    head_step, body_step = hs * 1.32, bs * 1.28
    hgt = pad * 2 + hs * 1.05 + (len(lines) - 1) * body_step + (hs * 0.27 if len(lines) > 1 else 0)
    if bx.get("anchor") == "right":                # x is the right edge
        x -= w
    d.rectangle([x, y, x + w, y + hgt], fill=rgba(SEA_DEEP, 228), outline=rgba(IVORY, 170), width=int(2 * SS))
    d.rectangle([x + 7 * SS, y + 7 * SS, x + w - 7 * SS, y + hgt - 7 * SS], outline=rgba(IVORY, 70), width=int(1 * SS))
    d.text((x + pad, y + pad), tracked(lines[0], 1), font=f_head, fill=rgba(AMBER if bx.get("amber") else IVORY, 255))
    for i, s in enumerate(lines[1:]):
        d.text((x + pad, y + pad + head_step + i * body_step), s, font=f_body, fill=rgba(IVORY, 245))
    return (x, y, x + w, y + hgt)


def nice_nmi(target):
    for v in (1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000):
        if v >= target:
            return v
    return 1000


def draw_scale(d, view, fr):
    lat = fr["center"][1]
    statute = fr.get("scale_unit") == "mi"          # statute miles when the story is told in miles
    ppn = view.px_per_nmi(lat) * (0.868976 if statute else 1.0)
    total = nice_nmi(330 * SS / ppn)
    n = 4 if total in (1, 2, 20, 100, 200, 1000) else 5
    seg = total / n
    x0 = fr.get("scale_x", 150) * SS
    x0 = min(x0, WS - 70 * SS - total * ppn)          # never run off the right edge
    y0 = HS - fr.get("scale_y", 190) * SS
    h = 12 * SS
    rect = (x0 - 26 * SS, y0 - 50 * SS, x0 + total * ppn + 30 * SS, y0 + h + 52 * SS)
    d.rectangle(list(rect),
                fill=rgba((10, 27, 44), 200), outline=rgba(IVORY, 90), width=int(1 * SS))
    for i in range(n):
        xa, xb = x0 + i * seg * ppn, x0 + (i + 1) * seg * ppn
        d.rectangle([xa, y0, xb, y0 + h], fill=rgba(IVORY if i % 2 == 0 else SEA_DEEP, 255), outline=rgba(IVORY, 255), width=int(2 * SS))
    for i in range(n + 1):
        v = seg * i
        lab = f"{v:g}"
        text(d, (x0 + i * seg * ppn, y0 - 8 * SS), lab, "small", rgba(IVORY, 240), anchor="md", halo=(rgba(SEA_DEEP, 220), 3))
    lat_s = fmt_deg(lat, "lat", 1)
    text(d, (x0, y0 + h + 10 * SS), f"{'STATUTE MILES' if statute else 'NAUTICAL MILES'}  ·  at {lat_s}", "small", rgba(PALE, 230), anchor="la",
         halo=(rgba(SEA_DEEP, 220), 3))
    return rect


def draw_cartouche(d, c, pos):
    f_t, f_l = font("ctitle"), font("cline")
    title = tracked(c["title"], 1)
    tw = d.textbbox((0, 0), title, font=f_t)[2]
    lw = max(d.textbbox((0, 0), s, font=f_l)[2] for s in c["lines"])
    w = max(tw, lw) + 64 * SS
    h = 40 * SS + 70 * SS + len(c["lines"]) * 50 * SS + 14 * SS
    margin_x, margin_y = 110 * SS, 80 * SS
    if pos == "tr":
        x, y = WS - margin_x - w, margin_y
    elif pos == "tl":
        x, y = margin_x, margin_y
    elif pos == "br":
        x, y = WS - margin_x - w, HS - margin_y - h - 40 * SS
    else:
        x, y = margin_x, HS - margin_y - h - 40 * SS
    d.rectangle([x, y, x + w, y + h], fill=rgba((12, 30, 48), 228), outline=rgba(IVORY, 200), width=int(2 * SS))
    d.rectangle([x + 7 * SS, y + 7 * SS, x + w - 7 * SS, y + h - 7 * SS], outline=rgba(IVORY, 90), width=int(1 * SS))
    cx = x + w / 2
    d.text((cx, y + 26 * SS), title, font=f_t, fill=rgba(IVORY, 255), anchor="ma")
    yy = y + 26 * SS + 74 * SS
    d.line([(cx - 60 * SS, yy - 8 * SS), (cx + 60 * SS, yy - 8 * SS)], fill=rgba(AMBER, 230), width=int(2 * SS))
    for s in c["lines"]:
        d.text((cx, yy + 6 * SS), s, font=f_l, fill=rgba(PALE, 245), anchor="ma")
        yy += 50 * SS
    return (x, y, x + w, y + h)


def draw_neatline(d, view, step):
    m1, m2 = 22 * SS, 34 * SS
    d.rectangle([m1, m1, WS - m1, HS - m1], outline=rgba(IVORY, 170), width=int(2 * SS))
    d.rectangle([m2, m2, WS - m2, HS - m2], outline=rgba(IVORY, 170), width=int(1.5 * SS))
    # alternating bar between the rules, divided at tenths of the grid step
    lon_w, lat_s, lon_e, lat_n = view.bounds()
    sub = step / (5 if step >= 1 else 4)
    i0 = math.floor(lon_w / sub)
    i = i0
    while i * sub < lon_e:
        xa, _ = view.xy(i * sub, 0)
        xb, _ = view.xy((i + 1) * sub, 0)
        if i % 2 == 0:
            xa2, xb2 = max(xa, m1), min(xb, WS - m1)
            if xb2 > xa2:
                for yb in (m1, HS - m2):
                    d.rectangle([xa2, yb, xb2, yb + (m2 - m1)], fill=rgba(IVORY, 150))
        i += 1
    i = math.floor(lat_s / sub)
    while i * sub < lat_n:
        _, ya = view.xy(0, i * sub)
        _, yb_ = view.xy(0, (i + 1) * sub)
        if i % 2 == 0:
            ya2, yb2 = max(min(ya, yb_), m1), min(max(ya, yb_), HS - m1)
            if yb2 > ya2:
                for xb in (m1, WS - m2):
                    d.rectangle([xb, ya2, xb + (m2 - m1), yb2], fill=rgba(IVORY, 150))
        i += 1


def draw_arrow(d, p1, p2, col):
    ang = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
    L = 26 * SS
    a1, a2 = ang + math.radians(150), ang - math.radians(150)
    d.polygon([p2, (p2[0] + L * math.cos(a1), p2[1] + L * math.sin(a1)),
               (p2[0] + L * math.cos(a2), p2[1] + L * math.sin(a2))], fill=rgba(col, 240))


def draw_rose(d, cx, cy, r):
    col = rgba(PALE, 120)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=int(1.5 * SS))
    d.ellipse([cx - r * 0.86, cy - r * 0.86, cx + r * 0.86, cy + r * 0.86], outline=col, width=int(1 * SS))
    for i in range(32):
        a = math.radians(i * 11.25)
        r0 = r * (0.86 if i % 2 else 0.80)
        d.line([(cx + r0 * math.sin(a), cy - r0 * math.cos(a)), (cx + r * math.sin(a), cy - r * math.cos(a))], fill=col, width=int(1 * SS))
    for i in range(8):
        a = math.radians(i * 45)
        L = r * (0.78 if i % 2 == 0 else 0.5)
        w = r * 0.08
        tip = (cx + L * math.sin(a), cy - L * math.cos(a))
        left = (cx + w * math.sin(a - math.pi / 2), cy - w * math.cos(a - math.pi / 2))
        right = (cx + w * math.sin(a + math.pi / 2), cy - w * math.cos(a + math.pi / 2))
        d.polygon([tip, left, (cx, cy)], fill=rgba(PALE, 150 if i % 2 == 0 else 90))
        d.polygon([tip, right, (cx, cy)], outline=rgba(PALE, 150), fill=rgba(SEA_DEEP, 120))
    text(d, (cx, cy - r - 10 * SS), "N", "grid", rgba(PALE, 200), anchor="md")


def main():
    data_path = Path(sys.argv[1]).expanduser()
    data = json.loads(data_path.read_text())
    out_dir = data_path.parent / "images"
    only = set(sys.argv[2:])
    for fr in data["frames"]:
        if only and fr["img"] not in only:
            continue
        p = render_frame(data, fr, out_dir / f"{fr['img']}.png")
        print("wrote", p)


if __name__ == "__main__":
    main()
