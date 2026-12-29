#!/usr/bin/env python3
"""Code-drawn beats for csgardner (own work; data cited in script.json images_source). Style = the Still Unsolved
builder's own: dark ground (11,14,19), faint grid, amber accent, Anton for big type, IBM Plex Mono for labels.
Everything sits in the top ~62% so the builder's bottom scrim + caption never covers it. Outputs drawn/<name>.png 1080x1920."""
import sys, numpy as np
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


def oddities():
    img = ground(); d = ImageDraw.Draw(img)
    label(d, (W // 2, 250), "ALSO TAKEN  ·  18 MARCH 1990", 30, MUTE, "ma")
    d.rectangle([140, 320, W - 140, 324], fill=AMBER)
    y = 390; fb = F("Anton-Regular.ttf", 120); fs = F("IBMPlexMono-SemiBold.ttf", 30)
    y = centered(d, y, "A BRONZE EAGLE", fb, INK)
    y = centered(d, y + 34, "FROM THE TOP OF A NAPOLEONIC FLAG", fs, AMBER) + 80
    d.rectangle([300, y - 30, W - 300, y - 28], fill=DIM)
    y = centered(d, y + 20, "A CHINESE", fb, INK)
    y = centered(d, y, "BRONZE BEAKER", fb, INK)
    y = centered(d, y + 34, "SHANG DYNASTY  ·  OVER 3,000 YEARS OLD", fs, AMBER)
    return img

def eagle():
    img = ground(); d = ImageDraw.Draw(img)
    label(d, (W // 2, 250), "ALSO TAKEN  ·  18 MARCH 1990", 30, MUTE, "ma")
    d.rectangle([140, 320, W - 140, 324], fill=AMBER)
    fb = F("Anton-Regular.ttf", 150); fs = F("IBMPlexMono-SemiBold.ttf", 30)
    y = centered(d, 430, "A BRONZE", fb, INK)
    y = centered(d, y, "EAGLE", fb, AMBER)
    y = centered(d, y + 40, "10 INCHES TALL", fs, MUTE)
    centered(d, y + 10, "FROM THE TOP OF A NAPOLEONIC FLAG", fs, MUTE)
    return img

def beaker():
    img = ground(); d = ImageDraw.Draw(img)
    label(d, (W // 2, 250), "ALSO TAKEN  ·  18 MARCH 1990", 30, MUTE, "ma")
    d.rectangle([140, 320, W - 140, 324], fill=AMBER)
    fb = F("Anton-Regular.ttf", 150); fs = F("IBMPlexMono-SemiBold.ttf", 30)
    y = centered(d, 430, "A CHINESE", fb, INK)
    y = centered(d, y, "BEAKER", fb, AMBER)
    y = centered(d, y + 40, "BRONZE  ·  SHANG DYNASTY", fs, MUTE)
    centered(d, y + 10, "OVER 3,000 YEARS OLD", fs, MUTE)
    return img

def clock():
    img = ground(); d = ImageDraw.Draw(img)
    label(d, (W // 2, 250), "INSIDE THE MUSEUM  ·  18 MARCH 1990", 30, MUTE, "ma")
    d.rectangle([140, 320, W - 140, 324], fill=AMBER)
    ft = F("Anton-Regular.ttf", 120); fl = F("IBMPlexMono-SemiBold.ttf", 30)
    x0, x1, yb = 170, W - 170, 560
    d.text((x0, 400), "1:24", font=ft, fill=INK, anchor="ma"); d.text((x1, 400), "GONE", font=ft, fill=INK, anchor="ma")
    label(d, (x0, 540), "A.M.  LET IN", 28, MUTE, "ma")
    yb = 640
    d.rectangle([x0, yb, x1, yb + 18], fill=AMBER)
    for i in range(0, 82, 10):
        x = x0 + (x1 - x0) * i / 81; d.rectangle([x - 2, yb + 18, x + 2, yb + 44], fill=DIM)
    centered(d, 760, "81", F("Anton-Regular.ttf", 330), AMBER)
    centered(d, 1120, "MINUTES", F("Anton-Regular.ttf", 110), INK)
    return img

def reward():
    img = ground(); d = ImageDraw.Draw(img)
    label(d, (W // 2, 250), "THE MUSEUM'S REWARD  ·  STILL OFFERED IN 2026", 30, MUTE, "ma")
    d.rectangle([140, 320, W - 140, 324], fill=AMBER)
    y = centered(d, 430, "$10", F("Anton-Regular.ttf", 380), AMBER)
    y = centered(d, y - 10, "MILLION", F("Anton-Regular.ttf", 170), INK)
    centered(d, y + 40, "FOR THE SAFE RETURN OF THE WORKS", F("IBMPlexMono-SemiBold.ttf", 30), MUTE)
    return img

if __name__ == "__main__":
    for name, fn in [("eagle", eagle), ("beaker", beaker), ("clock", clock), ("reward", reward)]:
        fn().save(HERE / f"{name}.png"); print(name)
