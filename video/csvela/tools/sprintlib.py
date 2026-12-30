#!/usr/bin/env python3
"""sprintlib: shared CASE SPRINT image + file writer (csvela / csceleste).
A film's make.py defines SRC (key -> metadata + local file), BEATS (id, vo, cap, amber, pic) and FACTS, then calls build().
pic = ("bleed", key, [x0,y0,x1,y1]) -> box widened/narrowed about its centre to 9:16, plain crop + Lanczos to 1080x1920
      ("framed", key, [x0,y0,x1,y1], cap_scale) -> box at its own aspect, scaled <= cap (default 1.6x), on the dark ground,
                                                  centred in the top two thirds (for sources too small to fill the phone)
      ("drawn", fn_name) -> a code-drawn 1080x1920 card from the film's DRAWN dict
No AI, no fill, no retouching, no colourisation in any mode."""
import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
BG = (11, 14, 19); GRID = (26, 30, 40); AMBER = (242, 169, 59); INK = (236, 239, 244); MUTE = (140, 149, 165); DIM = (78, 87, 102)
FONTS = Path.home() / "byclaude/video/fonts"
VI = ("A calm storyteller telling a true case at a steady, quick pace, like someone who knows every detail and wants "
      "you to hear all of it. Clear and close, a touch of urgency, never breathless and never sensational. No long "
      "pauses between lines.")
def F(n, s): return ImageFont.truetype(str(FONTS / n), s)

def ground():
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img); step = W // 9
    for x in range(0, W, step): d.line([(x, 0), (x, H)], fill=GRID, width=1)
    for y in range(0, H, step): d.line([(0, y), (W, y)], fill=GRID, width=1)
    yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / (W / 2))**2 + ((yy - H / 2) / (H / 2))**2)
    vig = np.clip(1 - 0.5 * np.clip(r - 0.2, 0, 1)**1.6, 0, 1)
    return Image.fromarray((np.asarray(img, float) * vig[:, :, None]).astype(np.uint8), "RGB")

def ctext(d, y, t, f, fill): d.text((W // 2, y), t, font=f, fill=fill, anchor="ma")

def card(top_lines, big, bottom_lines, big_col=AMBER, y=330):
    img = ground(); d = ImageDraw.Draw(img)
    for t in top_lines: ctext(d, y, t, F("IBMPlexMono-SemiBold.ttf", 44), MUTE); y += 66
    f = F("Anton-Regular.ttf", 300)
    while d.textlength(big, font=f) > 960: f = F("Anton-Regular.ttf", f.size - 10)
    y += 40; ctext(d, y, big, f, big_col)
    y = d.textbbox((W // 2, y), big, font=f, anchor="ma")[3] + 60      # rule below the true bottom of the glyphs
    d.rectangle([340, y, 740, y + 6], fill=AMBER); y += 50
    for t in bottom_lines: ctext(d, y, t, F("IBMPlexMono-SemiBold.ttf", 42), INK); y += 62
    return img

def render(D, SRC, pic, DRAWN):
    mode = pic[0]
    if mode == "drawn": return DRAWN[pic[1]](), None, None, None
    key, box = pic[1], list(pic[2]); im = Image.open(D / "_src" / SRC[key]["file"]).convert("RGB"); sw, sh = im.size
    if mode == "bleed":
        x0, y0, x1, y1 = box; cx, cy, bw, bh = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
        if bw / bh > 9 / 16: bw = bh * 9 / 16
        else: bh = bw * 16 / 9
        x0, x1, y0, y1 = cx - bw / 2, cx + bw / 2, cy - bh / 2, cy + bh / 2
        if x0 < 0: x1 -= x0; x0 = 0
        if y0 < 0: y1 -= y0; y0 = 0
        if x1 > sw: x0 -= x1 - sw; x1 = sw
        if y1 > sh: y0 -= y1 - sh; y1 = sh
        box = [round(max(0, x0)), round(max(0, y0)), round(min(sw, x1)), round(min(sh, y1))]
        out = im.crop(box).resize((W, H), Image.LANCZOS); up = H / (box[3] - box[1])
    else:
        capx = pic[3] if len(pic) > 3 else 1.6
        reg = im.crop(box); rw, rh = reg.size
        up = min(capx, 1000 / rw, 1180 / rh); nw, nh = round(rw * up), round(rh * up)
        reg = reg.resize((nw, nh), Image.LANCZOS); out = ground()
        top = max(110, 640 - nh // 2); out.paste(reg, ((W - nw) // 2, top))
    return out, box, up, (sw, sh)

def small_copy(D, SRC, pic, out):
    """images/<img>.png as the archival brief asks: the crop region, 1600-2048 wide, aspect 1.0-1.9 (no upscale past 1.6x)."""
    if pic[0] == "drawn":
        return out.crop((0, 150, W, 1150)).resize((1600, round(1600 * 1000 / W)), Image.LANCZOS)
    im = Image.open(D / "_src" / SRC[pic[1]]["file"]).convert("RGB")
    x0, y0, x1, y1 = pic[2]; bw, bh = x1 - x0, y1 - y0
    if bw / bh < 1.0:                     # too tall: take a centred landscape-ish band (aspect 1.2) from the top part
        nh = round(bw / 1.2); y1 = y0 + nh
    reg = im.crop((x0, y0, x1, y1)); s = min(1.6, 2048 / reg.width, max(1600 / reg.width, 0))
    s = min(s, 1.6)
    return reg.resize((max(1, round(reg.width * s)), max(1, round(reg.height * s))), Image.LANCZOS)

def sheet270(thumbs, caps, path):
    tw, th = 270, 480; cols = 8; rows = (len(thumbs) + cols - 1) // cols
    S = Image.new("RGB", (cols * (tw + 6), rows * (th + 26)), (0, 0, 0)); dd = ImageDraw.Draw(S)
    fcap = F("Anton-Regular.ttf", 30); flab = F("IBMPlexMono-SemiBold.ttf", 16)
    for i, (t, c) in enumerate(zip(thumbs, caps)):
        a = np.asarray(t.resize((tw, th), Image.LANCZOS), float); y = np.linspace(0, 1, th)[:, None]
        shade = 1 - 0.80 * np.clip((y - 0.62) / 0.12, 0, 1)
        im = Image.fromarray((a * shade[:, :, None]).astype(np.uint8)); d = ImageDraw.Draw(im)
        lines = c[0].split("\n"); yy = 345
        for ln in lines: d.text((tw // 2, yy), ln, font=fcap, fill=AMBER if c[1] else INK, anchor="ma"); yy += 36
        x = (i % cols) * (tw + 6); yb = (i // cols) * (th + 26); S.paste(im, (x, yb))
        dd.text((x + 4, yb + th + 4), f"B{i+1:02d}", font=flab, fill=(255, 255, 0))
    S.save(path)

def burn_label(img, text):
    """small plain label at the top (out of the bottom 35% caption zone): white on a dark band."""
    d = ImageDraw.Draw(img); f = F("IBMPlexMono-SemiBold.ttf", 40)
    tw = d.textlength(text, font=f); x0 = (W - tw) / 2 - 26
    d.rectangle([x0, 34, x0 + tw + 52, 100], fill=(8, 10, 14)); d.text((W // 2, 67), text, font=f, fill=INK, anchor="mm")
    return img

def build(D, name, SRC, BEATS, DRAWN, FACTS, title, subtitle, kicker, footer, images_note, fname_key=None):
    D = Path(D); (D / "images916").mkdir(exist_ok=True); (D / "images").mkdir(exist_ok=True)
    beats, isrc, thumbs, caps, warn = [], [], [], [], []
    for b in BEATS:
        bid = b["id"]; pic = b["pic"]
        out, box, up, size = render(D, SRC, pic, DRAWN)
        if b.get("label"): out = burn_label(out, b["label"])
        out.save(D / "images916" / f"{bid}.png"); small_copy(D, SRC, pic, out).save(D / "images" / f"{bid}.png")
        thumbs.append(out); caps.append((b["cap"], b.get("amber", False)))
        e = {"id": bid, "vtype": "still", "vo": b["vo"], "cap": b["cap"]}
        if b.get("amber"): e["amber"] = True
        e["img"] = bid
        if pic[0] == "drawn":
            dm = b["drawn_meta"]; e["picture"] = dm["depicts"]
            isrc.append({"img": bid, "drawn": dm["drawn"], "data": dm["data"], "licence": "own work", "depicts": dm["depicts"]})
        else:
            s = SRC[pic[1]]; e["picture"] = s["depicts"] + " [" + b["note"] + (("; label burned in at top: '" + b["label"] + "'") if b.get("label") else "") + "]"
            if up > 1.6 + 1e-6: warn.append(f"{bid} {pic[1]} upscale {up:.2f}")
            isrc.append({"img": bid, "commons_file": s["commons_file"], "url": "https://commons.wikimedia.org/wiki/" + s["commons_file"].replace(" ", "_"),
                         "file_url": s["file_url"], "licence": s["licence"], "licence_url": s.get("licence_url", ""), "author": s["author"],
                         "date": s["date"], "depicts": s["depicts"], "orig_size": s["orig_size"], "downloaded_size": f"{size[0]}x{size[1]}",
                         ("crop916" if pic[0] == "bleed" else "crop"): box, "frame": pic[0], "upscale916": round(up, 2),
                         "note": "crop boxes are in the downloaded copy's pixels (downloaded_size)"})
        beats.append(e)
    script = {"title": title, "subtitle": subtitle, "voice": "onyx", "voice_instructions": VI,
              "grade": "real public-domain archival images (see images_source)", "concept": "sprint", "beats": beats, "facts": FACTS,
              "images_source": isrc, "images_note": images_note}
    json.dump(script, open(D / "script.json", "w"), indent=1, ensure_ascii=False)
    su = {"out": f"short-su-{name}", "concept": "sprint", "tail": 0.12, "kicker": kicker, "frame": "bleed", "voice": "onyx", "voice_instructions": VI,
          "beats": [dict({"src": name, "img": b["id"], "vo": b["vo"], "cap": b["cap"]}, **({"amber": True} if b.get("amber") else {})) for b in beats]
                   + [{"vo": "Still unsolved.", "cap": "STILL\nUNSOLVED", "amber": True}],
          "brand": "STILL UNSOLVED", "footer": footer}
    json.dump(su, open(Path.home() / "byclaude/video/shorts" / f"su-{name}.json", "w"), indent=1, ensure_ascii=False)
    sheet270(thumbs, caps, f"/tmp/{name}_270.png")
    from collections import Counter
    words = sum(len(b["vo"].split()) for b in beats)
    used = Counter(b["pic"][1] for b in BEATS if b["pic"][0] != "drawn")
    print("beats", len(beats), "words", words, "distinct files", len(used), "drawn", sum(1 for b in BEATS if b["pic"][0] == "drawn"))
    print("per file", dict(used)); print("upscale >1.6:", warn)
    # consecutive-run check (max 3 from one file)
    run, last = 0, None
    for b in BEATS:
        k = b["pic"][1] if b["pic"][0] != "drawn" else "drawn:" + b["id"]
        run = run + 1 if k == last else 1; last = k
        if run > 3: print("WARN >3 consecutive from", k)
    for k, n in used.items():
        if n > 4: print("WARN >4 beats from", k)
