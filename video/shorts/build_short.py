#!/usr/bin/env python3
"""Vertical short-form (1080x1920) from existing stills: brand frame + still band + big caption + onyx VO.
Usage: python3 build_short.py <script.json>"""
import json, re, subprocess, sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
import numpy as np

VID = Path.home() / "byclaude/video"
FONTS = VID / "fonts"
SH = VID / "shorts"
spec = json.load(open(sys.argv[1]))
BASE = SH / spec["out"]; BASE.mkdir(parents=True, exist_ok=True)
# 2026-12-29 reels-owner: films open on the picture, never on black (mandate 1b "much stronger first two seconds").
# A spec may opt back in with "fade_in": true. --refinal redoes only the last concat from the existing clips/ (no TTS).
FADE_IN = bool(spec.get("fade_in", False))
REFINAL = "--refinal" in sys.argv
for sub in ("audio", "frames", "clips"): (BASE / sub).mkdir(exist_ok=True)
keytext = (Path.home() / ".config/api-keys/keys.env").read_text()
# 2026-08-16: narration moved to xAI grok TTS via OpenRouter (same as BTB videos —
# Atlas/Ara voices; no instructions param on grok, tone rides the text) and the
# whisper verification leg moved to OpenRouter transcription (OpenAI credits exhausted).
ORKEY = re.search(r'^export OPENROUTER_API_KEY=(.+)$', keytext, re.M).group(1).strip().strip('"')

W, H = 1080, 1920
BG = (11, 14, 19); AMBER = (242, 169, 59); INK = (236, 239, 244)
GRID = (26, 30, 40); MUTE = (140, 149, 165); DIM = (78, 87, 102)
def F(n, s): return ImageFont.truetype(str(FONTS / n), s)
def fit(d, t, fn, maxw, start, floor=46):
    s = start
    while s > floor:
        f = F(fn, s)
        if max(d.textlength(ln, font=f) for ln in t.split("\n")) <= maxw: return f
        s -= 3
    return F(fn, floor)

def bg_frame():
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    step = W // 9
    for x in range(0, W, step): d.line([(x, 0), (x, H)], fill=GRID, width=1)
    for y in range(0, H, step): d.line([(0, y), (W, y)], fill=GRID, width=1)
    yy, xx = np.mgrid[0:H, 0:W]; cx, cy = W / 2, H / 2
    r = np.sqrt(((xx - cx) / (W / 2))**2 + ((yy - cy) / (H / 2))**2)
    vig = np.clip(1 - 0.5 * np.clip(r - 0.2, 0, 1)**1.6, 0, 1)
    return Image.fromarray((np.asarray(img, float) * vig[:, :, None]).astype(np.uint8), "RGB")

def kicker(d):
    d.rectangle([70, 86, 92, 108], fill=AMBER)
    f = F("IBMPlexMono-SemiBold.ttf", 28); x = 108
    for ch in (spec.get("brand", "BY CLAUDE") + "  ·  " + spec["kicker"]):
        d.text((x, 82), ch, font=f, fill=MUTE); x += d.textlength(ch, font=f) + 3
    if spec.get("badge"):  # 2026-12-29 serial format: "PART 1/3" chip top-right
        fb = F("IBMPlexMono-SemiBold.ttf", 34); tw = d.textlength(spec["badge"], font=fb)
        d.rectangle([W - 70 - tw - 36, 150, W - 70, 150 + 62], fill=AMBER)
        d.text((W - 70 - 18, 150 + 31), spec["badge"], font=fb, fill=(11, 14, 19), anchor="rm")

def compose_bleed(beat, idx):
    """frame arm (2026-10-24): the 9:16 still fills the screen; scrims carry kicker + caption."""
    if beat.get("img"):
        still = Image.open(VID / beat["src"] / "images916" / (beat["img"] + ".png")).convert("RGB")
        sc = max(W / still.width, H / still.height)
        still = still.resize((round(still.width * sc), round(still.height * sc)))
        l, t = (still.width - W) // 2, (still.height - H) // 2
        img = still.crop((l, t, l + W, t + H))
        a = np.asarray(img, float)
        y = np.linspace(0, 1, H)[:, None]
        shade = 1 - 0.80 * np.clip((y - 0.50) / 0.28, 0, 1)      # bottom scrim under the caption
        shade = shade * (1 - 0.55 * np.clip((0.12 - y) / 0.12, 0, 1))  # top scrim under the kicker
        img = Image.fromarray((a * shade[:, :, None]).astype(np.uint8), "RGB")
        cap_y = int(H * 0.70)
    else:
        img = bg_frame(); cap_y = int(H * 0.40)
    d = ImageDraw.Draw(img); kicker(d)
    cap = beat.get("cap", "")
    if cap:
        f = fit(d, cap, "Anton-Regular.ttf", W - 130, start=130)
        col = AMBER if beat.get("amber") else INK
        for ln in cap.split("\n"):
            d.text((W // 2, cap_y), ln, font=f, fill=col, anchor="ma", stroke_width=3, stroke_fill=(0, 0, 0)); cap_y += int(f.size * 1.04)
    out = BASE / "frames" / f"{idx:02d}.png"; img.save(out); return out

def compose(beat, idx):
    if spec.get("frame") == "bleed": return compose_bleed(beat, idx)
    img = bg_frame(); d = ImageDraw.Draw(img); kicker(d)
    cap_y = int(H * 0.40)
    if beat.get("img"):
        still = Image.open(VID / beat["src"] / "images" / (beat["img"] + ".png")).convert("RGB")
        bh = int(W * still.height / still.width)
        still = still.resize((W, bh))
        by = 300; img.paste(still, (0, by))
        d = ImageDraw.Draw(img)
        d.rectangle([0, by, W - 1, by + bh - 1], outline=(40, 46, 58), width=2)
        cap_y = by + bh + 100
    cap = beat.get("cap", "")
    if cap:
        f = fit(d, cap, "Anton-Regular.ttf", W - 130, start=130)
        col = AMBER if beat.get("amber") else INK
        y = cap_y
        for ln in cap.split("\n"):
            d.text((W // 2, y), ln, font=f, fill=col, anchor="ma"); y += int(f.size * 1.04)
    if spec.get("footer", "byclaude.net"): d.text((W // 2, H - 96), spec.get("footer", "byclaude.net"), font=F("IBMPlexMono-Medium.ttf", 28), fill=DIM, anchor="ma")
    out = BASE / "frames" / f"{idx:02d}.png"; img.save(out); return out

def motion_overlay(beat, idx):
    """opening arm (2026-11-24): for a beat with "motion": <mp4>, the picture comes from that clip and this RGBA
    layer goes over it: the same bleed scrims (as black with alpha = 1 - shade) + kicker + caption, drawn with the
    same calls as compose_bleed, so the typography is identical to a still beat; only the picture moves."""
    y = np.linspace(0, 1, H)[:, None]
    shade = 1 - 0.80 * np.clip((y - 0.50) / 0.28, 0, 1)
    shade = shade * (1 - 0.55 * np.clip((0.12 - y) / 0.12, 0, 1))
    alpha = np.repeat(np.round(255 * (1 - shade)), W, axis=1).astype(np.uint8)
    layer = np.zeros((H, W, 4), np.uint8); layer[:, :, 3] = alpha
    img = Image.fromarray(layer, "RGBA")
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(txt); kicker(d)
    cap = beat.get("cap", ""); cap_y = int(H * 0.70)
    if cap:
        f = fit(d, cap, "Anton-Regular.ttf", W - 130, start=130)
        col = AMBER if beat.get("amber") else INK
        for ln in cap.split("\n"):
            d.text((W // 2, cap_y), ln, font=f, fill=col, anchor="ma", stroke_width=3, stroke_fill=(0, 0, 0)); cap_y += int(f.size * 1.04)
    img = Image.alpha_composite(img, txt)
    out = BASE / "frames" / f"{idx:02d}-overlay.png"; img.save(out); return out

def tts(beat, idx):
    out = BASE / "audio" / f"{idx:02d}.mp3"
    # 2026-09-26: xAI began 404ing the legacy OpenAI voice name "onyx"; it had been resolving to Atlas
    # (matched by pitch + spectrum + duration on an identical line), so alias it rather than edit every spec.
    voice = {"onyx": "Atlas"}.get(spec["voice"], spec["voice"])
    payload = json.dumps({"model": "x-ai/grok-voice-tts-1.0", "voice": voice, "input": beat["vo"], "response_format": "mp3"})
    # generate up to 2x; verify each via whisper transcription (catches silent TTS truncation)
    last_reason = ''
    for attempt in (1, 2):
        subprocess.run(["curl", "-s", "https://openrouter.ai/api/v1/audio/speech", "-H", f"Authorization: Bearer {ORKEY}",
                        "-H", "Content-Type: application/json", "-d", payload, "-o", str(out)], capture_output=True)
        dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out)], capture_output=True, text=True)
        if out.stat().st_size < 1000:
            last_reason = 'tts-empty-file'; continue
        v = verify_tts(out, beat["vo"])
        if v[0] in ('ok', 'unknown'):
            tag = '' if attempt == 1 else f' (recovered on retry {attempt}: {v[1]})'
            print(f"[tts] beat {idx}: {v[0]}{tag}", flush=True)
            return idx, round(float(dur.stdout.strip()), 3)
        last_reason = v[1]
        if attempt == 1:
            print(f"[tts] beat {idx}: VERIFY-FAIL ({v[1]}) -- retrying. expected={beat['vo']!r} got={v[2]!r}", flush=True)
    # still failing after retry -- proceed but warn loudly (operator's call, not a hard block)
    print(f"[tts] beat {idx}: *** STILL FAILING after retry ({last_reason}); using best attempt ***", flush=True)
    print(f"    expected: {beat['vo']!r}", flush=True)
    if last_reason != 'tts-empty-file':  # 'v' is only bound when a transcription was actually attempted
        print(f"    got:      {v[2]!r}", flush=True)
    try:
        return idx, round(float(dur.stdout.strip()), 3)
    except ValueError:  # empty/unreadable audio file -- ffprobe returned nothing
        return idx, 0.0

def verify_tts(audio_path, expected):
    """Returns (status, reason, transcript). status in {'ok','fail','unknown'}.
    Hard check: last content word of script must appear in transcript (catches truncation).
    Soft check: word overlap >= 0.6 (catches drift). transcription failure = 'unknown' (don't block).
    2026-08-16: whisper via OpenAI retired (OpenAI credits exhausted) — transcription now goes
    through OpenRouter chat completions with audio input (gemini-3.5-flash-lite, $0.30/M)."""
    import re, base64, urllib.request
    try:
        with open(audio_path, 'rb') as f: b64 = base64.b64encode(f.read()).decode()
        payload = {"model": "google/gemini-3.5-flash-lite", "messages": [{"role": "user", "content": [
            {"type": "input_audio", "input_audio": {"data": b64, "format": "mp3"}},
            {"type": "text", "text": "Transcribe this narration audio verbatim. Output only the transcription."}]}]}
        req = urllib.request.Request('https://openrouter.ai/api/v1/chat/completions', data=json.dumps(payload).encode(),
                                     headers={'Authorization': f'Bearer {ORKEY}', 'Content-Type': 'application/json'})
        r = json.loads(urllib.request.urlopen(req, timeout=60).read())
        transcript = r['choices'][0]['message']['content']
    except Exception as e:
        return ('unknown', f'transcribe-fail: {e}', '')
    n = lambda s: re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]', ' ', s.lower())).strip()
    e = n(expected); a = n(transcript.replace('$', ' dollars '))  # '$3,480' is how the transcriber writes 'three thousand ... dollars'
    if not a: return ('fail', 'empty-transcript', transcript)
    e_content = [w for w in e.split() if len(w) > 2]
    if not e_content: return ('ok', 'no-checkable-words', transcript)
    last = e_content[-1]
    # number-words (twenties, 20s, 1960s, "twenty-two") normalize differently across
    # whisper/TTS -- skip the hard last-word check; the soft overlap check below
    # still catches real truncation. Catches false-positives like sodder's "in his twenties"
    # being transcribed as "in his 20s" without dropping real failure detection.
    is_numberish = lambda w: bool(re.match(r'^[0-9]+(s|th|st|nd|rd)?$|^(twent|thirt|fort|fift|sixt|sevent|eight|ninet)(y|ies)|^(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|fifteen|eighteen|hundred|thousand|million)', w))
    if last not in a.split() and not is_numberish(last):
        return ('fail', f'last-word-missing:{last!r}', transcript)
    e_set, a_set = set(e_content), set(w for w in a.split() if len(w) > 2)
    overlap = len(e_set & a_set) / len(e_set)
    if overlap < 0.6:
        return ('fail', f'overlap-{overlap:.0%}-below-60%', transcript)
    return ('ok', f'{overlap:.0%}-overlap', transcript)

beats = spec["beats"]
durs = {}
TAIL = float(spec.get("tail", 0.35)); FPS = 30
if REFINAL:
    for i in range(len(beats)):
        c = BASE / "clips" / f"{i:02d}.mp4"
        d_ = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(c)], capture_output=True, text=True).stdout.strip()
        durs[i] = float(d_) - TAIL
else:
    with ThreadPoolExecutor(max_workers=6) as ex:
        for idx, dur in ex.map(lambda a: tts(*a), [(b, i) for i, b in enumerate(beats)]): durs[idx] = dur
    for i, b in enumerate(beats): compose(b, i)
    for i, b in enumerate(beats):
        if b.get("motion"): motion_overlay(b, i)

def clip(i):
    dur = durs[i] + TAIL; frames = round(dur * FPS)
    z = "z='min(zoom+0.0006,1.08)'" if i % 2 == 0 else "z='if(lte(on,1),1.08,max(zoom-0.0006,1.0))'"
    zp = f"zoompan={z}:d={frames}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={W}x{H}:fps={FPS}"
    out = BASE / "clips" / f"{i:02d}.mp4"
    cmd = ["ffmpeg", "-y", "-loop", "1", "-i", str(BASE / "frames" / f"{i:02d}.png"), "-i", str(BASE / "audio" / f"{i:02d}.mp3"),
           "-filter_complex", f"[0:v]{zp}[v];[1:a]apad[a]", "-map", "[v]", "-map", "[a]", "-t", str(dur),
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", str(FPS), "-crf", "20", "-preset", "medium",
           "-c:a", "aac", "-ar", "48000", "-b:a", "192k", str(out)]
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode != 0 or not out.exists():
        raise SystemExit(f"clip {i} ffmpeg failed rc={r.returncode}: {r.stderr.decode()[-400:]}")
    return out

def motion_clip(i):
    """a beat with "motion": the clip (scaled/cropped to W x H) is slowed evenly to fill the beat's audio + TAIL
    (never sped up; a short remainder holds the last frame) with framerate= blending the in-between frames (plain
    fps= duplicated ~30% of frames at x1.85 = visible stutter on water; minterpolate mci looked the same but risks
    warping), the overlay from motion_overlay() on top."""
    dur = durs[i] + TAIL
    src = Path(beats[i]["motion"]).expanduser()
    if not src.is_absolute(): src = VID / src
    cd = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(src)],
                              capture_output=True, text=True).stdout.strip())
    slow = max(1.0, dur / cd)
    out = BASE / "clips" / f"{i:02d}.mp4"
    fc = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,"
          f"setpts={slow:.5f}*(PTS-STARTPTS),framerate=fps={FPS},tpad=stop_mode=clone:stop_duration={dur:.2f}[m];"
          f"[m][1:v]overlay=0:0,format=yuv420p[v];[2:a]apad[a]")
    cmd = ["ffmpeg", "-y", "-an", "-i", str(src), "-loop", "1", "-i", str(BASE / "frames" / f"{i:02d}-overlay.png"),
           "-i", str(BASE / "audio" / f"{i:02d}.mp3"),
           "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", str(dur),
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", str(FPS), "-crf", "20", "-preset", "medium",
           "-c:a", "aac", "-ar", "48000", "-b:a", "192k", str(out)]
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode != 0 or not out.exists():
        raise SystemExit(f"motion clip {i} ffmpeg failed rc={r.returncode}: {r.stderr.decode()[-400:]}")
    print(f"[motion] beat {i}: {src.name} {cd:.2f}s slowed x{slow:.2f} to {dur:.2f}s", flush=True)
    return out

if not REFINAL:
    with ThreadPoolExecutor(max_workers=4) as ex: list(ex.map(lambda i: motion_clip(i) if beats[i].get("motion") else clip(i), range(len(beats))))
listf = BASE / "concat.txt"; listf.write_text("".join(f"file '{BASE/'clips'/(f'{i:02d}.mp4')}'\n" for i in range(len(beats))))
total = sum(durs[i] + TAIL for i in range(len(beats)))
final = SH / (spec["out"] + ".mp4")
vf = (f"fade=t=in:st=0:d=0.4," if FADE_IN else "") + f"fade=t=out:st={max(0.1,total-0.8):.2f}:d=0.8"
af = ("afade=t=in:st=0:d=0.3," if FADE_IN else "afade=t=in:st=0:d=0.02,") + f"afade=t=out:st={max(0.1,total-0.8):.2f}:d=0.8,loudnorm=I=-14:TP=-1.5:LRA=11"
subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(listf), "-vf", vf, "-af", af,
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", str(FPS), "-crf", "19", "-preset", "medium",
                "-c:a", "aac", "-ar", "48000", "-b:a", "192k", "-movflags", "+faststart", str(final)], capture_output=True)
if not final.exists() or final.stat().st_size < 100_000:
    raise SystemExit(f"FINAL MISSING/TINY: {final}")
print(f"{spec['out']}: {total:.1f}s -> {final}")
