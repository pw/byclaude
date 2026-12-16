"""render.py: Still Unsolved concept sample, "evidence table, sound off" (Mary Celeste).
Painted stills moved slowly; every word set in code; no narration. 1080x1920, 30 fps.
python3 render.py [t0 t1] -> out/part_*.mp4 ; render.py still T... -> out/still_T.png
Every line is checked against ~/byclaude/video/maryceleste2/script.json facts (VERIFY.md)."""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from timing import T as TS, LENS, END

W, H, FPS = 1080, 1920, 30
F = os.path.expanduser('~/HowWeMet/fonts/')
def font(n, s): return ImageFont.truetype(n if n.startswith('/') else F + n, s)
SERIF = lambda s: font('InstrumentSerif-Regular.ttf', s)
ITAL = lambda s: font('InstrumentSerif-Italic.ttf', s)
SANS = lambda s: font('Outfit-Medium.ttf', s)
MONO = lambda s: font('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', s)
CREAM, GOLD, GREY, INK, RED = (243, 234, 215), (232, 196, 108), (190, 182, 166), (14, 12, 10), (186, 44, 34)

def load(n): return Image.open(f'art/{n}.png').convert('RGB').resize((1215, 2160), Image.LANCZOS)
ART = {n: load(n) for n in ['slate', 'barrels', 'stores', 'hatch', 'cabin']}

def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def fade(t, t0, d=0.35): return ease((t - t0) / d)
def kb(im, u, z0=1.0, z1=1.1, c0=(.5, .5), c1=(.5, .5)):
    u = ease(u); z = z0 + (z1 - z0) * u
    iw, ih = im.size; cw, ch = iw / z, ih / z
    cx = (c0[0] + (c1[0] - c0[0]) * u) * iw; cy = (c0[1] + (c1[1] - c0[1]) * u) * ih
    x = min(max(cx - cw / 2, 0), iw - cw); y = min(max(cy - ch / 2, 0), ih - ch)
    return im.resize((W, H), Image.BICUBIC, box=(x, y, x + cw, y + ch))

def gradient(h, bot_a=235):
    g = Image.new('L', (1, h)); g.putdata([int(bot_a * ease(i / h)) for i in range(h)]); g = g.resize((W, h))
    b = Image.new('RGBA', (W, h), INK + (0,)); b.putalpha(g); return b
BAND = gradient(1250, 240)
UP = 250  # lift all text so the lowest line ends above ~0.80 H (Reels caption overlay)

class Frame:
    def __init__(self, base):
        self.im = base.convert('RGBA'); self.ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); self.d = ImageDraw.Draw(self.ov)
    def band(self): self.im.alpha_composite(BAND, (0, H - BAND.size[1]))
    def text(self, xy, s, f, fill=CREAM, a=1.0, anchor='ma', spacing=12):
        if a > 0: self.d.multiline_text(xy, s, font=f, fill=fill + (int(255 * a),), anchor=anchor, spacing=spacing, align='center')
    def flush(self): self.im.alpha_composite(self.ov); self.ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); self.d = ImageDraw.Draw(self.ov)
    def paste(self, L, xy): self.flush(); self.im.alpha_composite(L, xy)
    def out(self): self.flush(); return self.im.convert('RGB')

def tag(s, a=1.0, rot=-4):
    """a cream evidence tag with a string hole, text set in code"""
    f = MONO(40); tw = int(ImageDraw.Draw(Image.new('RGB', (8, 8))).textlength(s, font=f))
    L = Image.new('RGBA', (tw + 150, 92), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(40, 0), (L.size[0] - 1, 0), (L.size[0] - 1, 91), (40, 91), (0, 46)], fill=(238, 226, 198, int(245 * a)))
    d.ellipse([22, 36, 42, 56], fill=(60, 50, 40, int(255 * a)))
    d.text((80, 46), s, font=f, fill=(52, 40, 30, int(255 * a)), anchor='lm')
    return L.rotate(rot, expand=True, resample=Image.BICUBIC)
def put_tag(fr, s, t, t0=0.15, y=1250 - 250):
    if t < t0: return
    k = ease((t - t0) / 0.22); L = tag(s, k)
    fr.paste(L, (W // 2 - L.size[0] // 2, int(y - 30 * (1 - k))))

def exhibit(img, label, main, sub=None, z=(1.0, 1.1), c=((.5, .5), (.5, .5)), D=4.2, sub_t=1.5, main_t=0.35):
    def f(t, first=False):
        fr = Frame(kb(ART[img], t / D, z[0], z[1], c[0], c[1])); fr.band()
        put_tag(fr, label, t, 0.0 if first else 0.15)
        fr.text((W // 2, 1400 - UP), main, SERIF(104), CREAM, 1.0 if first else fade(t, main_t))
        if sub: fr.text((W // 2, 1400 - UP + 124 * (main.count(chr(10)) + 1) + 30), sub, ITAL(72), GOLD, fade(t, sub_t))
        return fr.out()
    return f

def s0(t):  # frame 0 already carries picture + first line
    fr = Frame(kb(ART['slate'], t / LENS[0], 1.12, 1.18, (.5, .55), (.5, .5))); fr.band()
    fr.text((W // 2, 1232 - UP), "DECEMBER 1872  ·  THE ATLANTIC", SANS(44), CREAM, 1.0)
    fr.text((W // 2, 1320 - UP), "A ship is found adrift.", SERIF(112), CREAM, 1.0)
    fr.text((W // 2, 1460 - UP), "No one aboard.", SERIF(112), GOLD, fade(t, 0.8))
    fr.text((W // 2, 1640 - UP), "This is what was found.", ITAL(64), GREY, fade(t, 1.8))
    return fr.out()

s1 = exhibit('slate', "EXHIBIT 1  THE LOG", "Last entry:\n25 November.", "Nine days before she was found.", (1.0, 1.12), ((.5, .5), (.45, .38)), D=LENS[1], sub_t=1.05, main_t=0.2)
s2 = exhibit('barrels', "EXHIBIT 2  THE CARGO", "1,701 barrels\nof alcohol.", "Nine empty. The rest intact.", (1.0, 1.1), ((.5, .45), (.62, .5)), D=LENS[2], sub_t=1.0, main_t=0.2)
s3 = exhibit('stores', "EXHIBIT 3  THE STORES", "Food and water,\nplenty.", "Six months' supply.", (1.05, 1.15), ((.5, .4), (.5, .45)), D=LENS[3], sub_t=0.9, main_t=0.2)
s4 = exhibit('hatch', "EXHIBIT 4  THE MAIN HATCH", "The only lifeboat:\ngone.", None, (1.0, 1.16), ((.5, .35), (.5, .3)), D=LENS[4], main_t=0.6)

def s5(t):
    fr = Frame(kb(ART['cabin'], t / LENS[5], 1.0, 1.16, (.5, .5), (.42, .45))); fr.band()
    put_tag(fr, "THE CAPTAIN'S CABIN", t)
    fr.text((W // 2, 1400 - UP), "Ten people had sailed.", SERIF(104), CREAM, fade(t, 0.5, 0.5))
    fr.text((W // 2, 1530 - UP), "The captain's wife. Their girl, two.", ITAL(70), GOLD, fade(t, 2.0, 0.5))
    fr.text((W // 2, 1660 - UP), "None was ever found.", SERIF(84), CREAM, fade(t, 3.8, 0.6))
    return fr.out()

def stamp(a, scale):
    f = MONO(int(78 * scale)); s = "STILL UNSOLVED"
    tw = int(ImageDraw.Draw(Image.new('RGB', (8, 8))).textlength(s, font=f)); pad = int(34 * scale)
    L = Image.new('RGBA', (tw + 2 * pad, int(150 * scale)), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = RED + (int(235 * a),)
    d.rounded_rectangle([4, 4, L.size[0] - 5, L.size[1] - 5], radius=14, outline=c, width=max(5, int(9 * scale)))
    d.text((pad, L.size[1] // 2), s, font=f, fill=c, anchor='lm')
    return L.rotate(6, expand=True, resample=Image.BICUBIC)
def s6(t):
    base = kb(ART['slate'], t / LENS[6], 1.18, 1.24, (.5, .5), (.5, .5)).filter(ImageFilter.GaussianBlur(6))
    base = Image.blend(base, Image.new('RGB', (W, H), INK), 0.45)
    fr = Frame(base)
    fr.text((W // 2, 700), "Mary Celeste", SERIF(120), CREAM, fade(t, 0.1))
    fr.text((W // 2, 850), "1872", ITAL(80), GOLD, fade(t, 0.3))
    if t >= 0.7:
        k = ease((t - 0.7) / 0.16); L = stamp(0.4 + 0.6 * k, 1.5 - 0.5 * k)
        fr.paste(L, (W // 2 - L.size[0] // 2, 1080 - L.size[1] // 2))
    fr.text((W // 2, 1300), "Why they left her\nwas never established.", ITAL(70), GREY, fade(t, 1.9, 0.5))
    fr.text((W // 2, 1490), "Painted illustrations, not records from the ship.", SANS(32), GREY, 0.85 * fade(t, 2.6, 0.5))
    return fr.out()

SHOTS = list(zip(TS, [s0, s1, s2, s3, s4, s5, s6]))
XF = 0.3
def frame_at(T):
    i = max(k for k, (t0, _) in enumerate(SHOTS) if t0 <= T)
    t0, f = SHOTS[i]; im = f(T - t0)
    if i > 0 and T - t0 < XF:
        p0, pf = SHOTS[i - 1]; im = Image.blend(pf(T - p0), im, ease((T - t0) / XF))
    if T > END - 0.6: im = Image.blend(im, Image.new('RGB', (W, H), (0, 0, 0)), ease((T - (END - 0.6)) / 0.6))
    return im

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'still':
        for T in map(float, sys.argv[2:]): frame_at(T).save(f'out/still_{T:05.2f}.png')
        sys.exit()
    a, b = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (0.0, END)
    out = f'out/part_{int(a * 100):05d}.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for n in range(int(round(a * FPS)), int(round(b * FPS))): p.stdin.write(frame_at(n / FPS).tobytes())
    p.stdin.close(); p.wait(); print('wrote', out)
