# shared helpers for csmallory / csvangogh builds (crop 9:16, draw graphics, 270-px preview)
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np
VID = Path.home() / "byclaude/video"; FONTS = VID / "fonts"
W, H = 1080, 1920
BG = (11, 14, 19); AMBER = (242, 169, 59); INK = (236, 239, 244); MUTE = (140, 149, 165); GRID = (26, 30, 40)
def F(n, s): return ImageFont.truetype(str(FONTS / n), s)

def crop916(src, box, out916, outband=None, pad=None):
    """plain crop + Lanczos to 1080x1920. pad=(scale, top) puts an un-croppable small photo on the dark ground."""
    im = Image.open(src).convert("RGB")
    if pad:
        sc, top = pad
        p = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
        can = Image.new("RGB", (W, H), BG); can.paste(p, ((W - p.width) // 2, top)); can.save(out916)
        if outband: can.save(outband)
        return sc
    x0, y0, x1, y1 = box
    assert x0 >= 0 and y0 >= 0 and x1 <= im.width and y1 <= im.height, (src, box, im.size)
    r = (x1 - x0) / (y1 - y0)
    assert abs(r - 9 / 16) < 0.012, (src, box, r)
    c = im.crop(box).resize((W, H), Image.LANCZOS); c.save(out916)
    if outband: c.save(outband)
    return W / (x1 - x0)

def ground():
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    step = W // 9
    for x in range(0, W, step): d.line([(x, 0), (x, H)], fill=GRID, width=1)
    for y in range(0, H, step): d.line([(0, y), (W, y)], fill=GRID, width=1)
    return img, d

def preview(beats, film_dir, out, cols=8):
    """simulate the bleed frame (scrims + caption) at 270 px wide, as the viewer sees it in the first second."""
    tiles = []
    for b in beats:
        if not b.get("img"): continue
        im = Image.open(Path(film_dir) / "images916" / (b["img"] + ".png")).convert("RGB").resize((W, H))
        a = np.asarray(im, float); y = np.linspace(0, 1, H)[:, None]
        shade = 1 - 0.80 * np.clip((y - 0.50) / 0.28, 0, 1); shade = shade * (1 - 0.55 * np.clip((0.12 - y) / 0.12, 0, 1))
        im = Image.fromarray((a * shade[:, :, None]).astype(np.uint8)); d = ImageDraw.Draw(im)
        cap = b.get("cap", ""); cy = int(H * 0.70)
        s = 130
        while s > 46 and max(d.textlength(l, font=F("Anton-Regular.ttf", s)) for l in cap.split("\n")) > W - 130: s -= 3
        f = F("Anton-Regular.ttf", s)
        for ln in cap.split("\n"):
            d.text((W // 2, cy), ln, font=f, fill=AMBER if b.get("amber") else INK, anchor="ma", stroke_width=3, stroke_fill=(0, 0, 0)); cy += int(s * 1.04)
        d.text((20, 20), b["img"], font=F("IBMPlexMono-SemiBold.ttf", 60), fill=(255, 60, 60))
        tiles.append(im.resize((270, 480), Image.LANCZOS))
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 274, rows * 484), (60, 60, 60))
    for i, t in enumerate(tiles): sheet.paste(t, ((i % cols) * 274, (i // cols) * 484))
    sheet.save(out)
