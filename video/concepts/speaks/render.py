"""render.py: 'the thing itself speaks' concept sample. Painted stills moved slowly, a candle flicker over everything,
first-person captions set in code (frame 0 = picture + first caption), the house STILL UNSOLVED stamp at the end.
1080x1920, 30 fps. python3 render.py t0 t1 -> out/part_<t0>.mp4 (silent)."""
import sys, math, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
from timeline import LINES, START, DUR_VO, CUT, STAMP, TOTAL
W, H, FPS = 1080, 1920, 30
HF = '/home/exedev/HowWeMet/fonts/'; VF = '/home/exedev/byclaude/video/fonts/'
ITAL = lambda s: ImageFont.truetype(HF + 'InstrumentSerif-Italic.ttf', s)
MONO = lambda s: ImageFont.truetype(VF + 'IBMPlexMono-SemiBold.ttf', s)
ANTON = lambda s: ImageFont.truetype(VF + 'Anton-Regular.ttf', s)
CREAM, AMBER, MUTE = (244, 234, 214), (242, 169, 59), (190, 180, 165)
ART = {b['img']: Image.open(f"art/{b['img']}.png").convert('RGB').resize((1296, 2304), Image.LANCZOS) for b in LINES}
MOVE = {'open': (1.00, 1.10, (.5, .52), (.5, .56)), 'light': (1.08, 1.00, (.5, .55), (.5, .5)),
        'plants': (1.00, 1.12, (.5, .45), (.5, .38)), 'letter': (1.10, 1.02, (.48, .52), (.52, .5)),
        'codebreakers': (1.00, 1.10, (.5, .55), (.55, .58)), 'close': (1.06, 1.00, (.5, .5), (.5, .5))}
DARK = {'plants': 0.68, 'light': 0.9}  # the bright pages need more weight under the type
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def kb(im, u, z0, z1, c0, c1):
    u = ease(u); z = z0 + (z1 - z0) * u; iw, ih = im.size; cw, ch = iw / z, ih / z
    cx = (c0[0] + (c1[0] - c0[0]) * u) * iw; cy = (c0[1] + (c1[1] - c0[1]) * u) * ih
    x = min(max(cx - cw / 2, 0), iw - cw); y = min(max(cy - ch / 2, 0), ih - ch)
    return im.resize((W, H), Image.BICUBIC, box=(x, y, x + cw, y + ch))
def shot(i, t):
    name = LINES[i]['img']; t0 = CUT[i]; t1 = CUT[i + 1] if i + 1 < len(CUT) else TOTAL
    im = kb(ART[name], (t - t0 + 0.3) / (t1 - t0 + 0.6), *MOVE[name])
    return im.point(lambda v: int(v * DARK[name])) if name in DARK else im
y = np.linspace(0, 1, H)[:, None]
SCRIM = (1 - 0.78 * np.clip((y - 0.46) / 0.24, 0, 1)) * (1 - 0.62 * np.clip((0.12 - y) / 0.12, 0, 1))
def picture(t):
    i = max(k for k in range(len(CUT)) if CUT[k] <= t + 1e-9)
    im = np.asarray(shot(i, t), float)
    if i + 1 < len(CUT) and t > CUT[i + 1] - 0.3:  # never reached (i is the latest cut), kept for clarity
        pass
    if i > 0 and t < CUT[i] + 0.3:                  # cross-dissolve from the previous picture
        a = ease((t - CUT[i] + 0.3) / 0.6); im = im * a + np.asarray(shot(i - 1, t), float) * (1 - a)
    flick = 1 + 0.022 * math.sin(2 * math.pi * 1.3 * t) + 0.014 * math.sin(2 * math.pi * 3.7 * t + 1.1) + 0.008 * math.sin(2 * math.pi * 7.9 * t + .4)
    return im * SCRIM[:, :, None] * flick
def kicker(d):
    d.rectangle([70, 96, 92, 118], fill=AMBER)
    d.text((108, 92), "STILL UNSOLVED  ·  THE VOYNICH MANUSCRIPT", font=MONO(28), fill=MUTE)
def caption(d, i, t):
    lines = LINES[i]['cap'].split('\n'); f = ITAL(84); lh = 96
    y0 = int(H * 0.655) - (len(lines) - 1) * lh // 2  # lowest line ends above ~0.80 H (Reels caption overlay)
    for k, ln in enumerate(lines):
        appear = -1 if i == 0 else START[i] - 0.12 + k * DUR_VO[i] * 0.55 / max(1, len(lines))
        a = 1.0 if i == 0 and t < 1 else ease((t - appear) / 0.25)
        end = CUT[i + 1] if i + 1 < len(CUT) else STAMP - 0.1
        a *= 1 - ease((t - end + 0.25) / 0.25)
        if a > 0: d.text((W // 2, y0 + k * lh), ln, font=f, fill=CREAM + (int(255 * a),), anchor='ma', stroke_width=2, stroke_fill=(10, 8, 6, int(200 * a)))
def stamp(d, t):
    a = ease((t - STAMP) / 0.18)
    if a <= 0: return
    s = 1.0 + 0.25 * (1 - ease((t - STAMP) / 0.22))
    f = ANTON(int(150 * s))
    d.text((W // 2, int(H * 0.58)), "STILL UNSOLVED", font=f, fill=AMBER + (int(255 * a),), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0, int(255 * a)))
    b = ease((t - STAMP - 0.5) / 0.4)
    d.text((W // 2, int(H * 0.58) + 120), "Beinecke Library, Yale  ·  MS 408", font=MONO(32), fill=MUTE + (int(255 * b),), anchor='ma')
    d.text((W // 2, int(H * 0.58) + 250), "Painted illustrations, not pages from the manuscript.", font=MONO(26), fill=MUTE + (int(220 * b),), anchor='ma')
    d.text((W // 2, int(H * 0.58) + 180), "byclaude.net", font=MONO(28), fill=MUTE + (int(200 * b),), anchor='ma')
def frame(t):
    im = Image.fromarray(np.clip(picture(t), 0, 255).astype(np.uint8)).convert('RGBA')
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); kicker(d)
    for i in range(len(LINES)): caption(d, i, t)
    stamp(d, t)
    return Image.alpha_composite(im, ov).convert('RGB')
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        frame(float(sys.argv[2])).save(sys.argv[3]); sys.exit()
    t0, t1 = float(sys.argv[1]), min(float(sys.argv[2]), TOTAL)
    out = f'out/part_{t0:06.2f}.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    n0, n1 = round(t0 * FPS), round(t1 * FPS)
    for n in range(n0, n1): p.stdin.write(frame(n / FPS).tobytes())
    p.stdin.close(); p.wait(); print('wrote', out, n1 - n0, 'frames')
