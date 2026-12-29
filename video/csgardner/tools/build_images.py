#!/usr/bin/env python3
"""build_images.py <film dir>: reads <dir>/plan.json and writes images916/Bxx.png (1080x1920), images/Bxx.png,
<dir>/images_source.json and /tmp/<film>_270.png (every beat at 270 px wide, as a phone sees it).
Plan beat: {"img": "B01", "src": "src/x.jpg" | "drawn/x.png", "title": "File:...", "box": [x0,y0,x1,y1] (source px),
"mode": "bleed" | "framed" | "drawn", "depicts": "..."}.
bleed  = the box is widened/narrowed about its centre to exactly 9:16, then Lanczos to 1080x1920 (plain crop + resize).
framed = the box at its own aspect, scaled <=1.6x, on the builder's dark ground in the top two thirds (for sources too
         small to fill a phone screen without blowing them up). No AI, no fill, no retouching in either mode."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
D = Path(sys.argv[1]).resolve(); plan = json.load(open(D / "plan.json"))
W, H = 1080, 1920; BG = (11, 14, 19); GRID = (26, 30, 40)
lic = {}
for f in (D / "tools").glob("*lic*.jsonl"):
    for l in open(f):
        try: d = json.loads(l); lic[d["title"]] = d
        except Exception: pass
def ground():
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img); step = W // 9
    for x in range(0, W, step): d.line([(x, 0), (x, H)], fill=GRID, width=1)
    for y in range(0, H, step): d.line([(0, y), (W, y)], fill=GRID, width=1)
    yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / (W / 2))**2 + ((yy - H / 2) / (H / 2))**2)
    vig = np.clip(1 - 0.5 * np.clip(r - 0.2, 0, 1)**1.6, 0, 1)
    return Image.fromarray((np.asarray(img, float) * vig[:, :, None]).astype(np.uint8), "RGB")
(D / "images916").mkdir(exist_ok=True); (D / "images").mkdir(exist_ok=True)
sources, thumbs, warn = [], [], []
for b in plan["beats"]:
    im = Image.open(D / b["src"]).convert("RGB"); sw, sh = im.size
    entry = {"img": b["img"]}
    if b["mode"] == "drawn":
        out = im.resize((W, H), Image.LANCZOS) if im.size != (W, H) else im
        out.save(D / "images916" / f"{b['img']}.png"); out.save(D / "images" / f"{b['img']}.png")
        entry.update({"drawn": b["drawn"], "data": b["data"], "licence": "own work", "depicts": b["depicts"]})
        sources.append(entry); thumbs.append(out); continue
    x0, y0, x1, y1 = b.get("box", [0, 0, sw, sh])
    if b["mode"] == "bleed":
        cx, cy, bw, bh = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
        if bw / bh > 9 / 16: bw = bh * 9 / 16
        else: bh = bw * 16 / 9
        x0, x1 = cx - bw / 2, cx + bw / 2; y0, y1 = cy - bh / 2, cy + bh / 2
        if x0 < 0: x1 -= x0; x0 = 0
        if y0 < 0: y1 -= y0; y0 = 0
        if x1 > sw: x0 -= x1 - sw; x1 = sw
        if y1 > sh: y0 -= y1 - sh; y1 = sh
        box = [round(max(0, x0)), round(max(0, y0)), round(min(sw, x1)), round(min(sh, y1))]
        out = im.crop(box).resize((W, H), Image.LANCZOS); up = H / (box[3] - box[1])
    else:
        box = [x0, y0, x1, y1]; reg = im.crop(box); rw, rh = reg.size
        up = min(1.6, 1000 / rw, 1180 / rh); nw, nh = round(rw * up), round(rh * up)
        reg = reg.resize((nw, nh), Image.LANCZOS); out = ground()
        top = max(110, 640 - nh // 2); out.paste(reg, ((W - nw) // 2, top))
    if up > 1.6 + 1e-6: warn.append(f"{b['img']} upscale {up:.2f}")
    out.save(D / "images916" / f"{b['img']}.png")
    reg = im.crop(box); s = min(1.6, 2048 / reg.width); reg.resize((round(reg.width * s), round(reg.height * s)), Image.LANCZOS).save(D / "images" / f"{b['img']}.png")
    m = lic.get(b["title"], {})
    entry.update({"commons_file": b["title"], "url": "https://commons.wikimedia.org/wiki/" + b["title"].replace(" ", "_"),
        "file_url": (m.get("orig") or "").split("?")[0], "licence": m.get("lic"), "licence_templates": m.get("tpl"),
        "licence_url": m.get("licurl", ""), "author": m.get("artist", ""), "date": m.get("date", ""), "depicts": b["depicts"],
        "orig_size": m.get("size"), "downloaded_size": f"{sw}x{sh}", "crop916" if b["mode"] == "bleed" else "crop": box,
        "frame": b["mode"], "upscale916": round(up, 2), "note": "crop boxes are in the downloaded copy's pixels (downloaded_size)"})
    sources.append(entry); thumbs.append(out)
json.dump(sources, open(D / "images_source.json", "w"), indent=1, ensure_ascii=False)
# 270-px contact sheet with the builder's bottom scrim simulated
tw, th = 270, 480; cols = 9; rows = (len(thumbs) + cols - 1) // cols
sheet = Image.new("RGB", (cols * (tw + 6), rows * (th + 26)), (0, 0, 0)); dd = ImageDraw.Draw(sheet)
for i, t in enumerate(thumbs):
    a = np.asarray(t.resize((tw, th), Image.LANCZOS), float); y = np.linspace(0, 1, th)[:, None]
    shade = (1 - 0.80 * np.clip((y - 0.50) / 0.28, 0, 1)) * (1 - 0.55 * np.clip((0.12 - y) / 0.12, 0, 1))
    x, yy = (i % cols) * (tw + 6), (i // cols) * (th + 26)
    sheet.paste(Image.fromarray((a * shade[:, :, None]).astype(np.uint8)), (x, yy)); dd.text((x + 4, yy + th + 6), plan["beats"][i]["img"], fill=(255, 255, 0))
sheet.save(f"/tmp/{D.name}_270.png"); print("ok", len(thumbs), "beats;", "WARN " + "; ".join(warn) if warn else "no upscale > 1.6")
