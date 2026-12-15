"""narrate.py: one TTS call per line, same route as the Still Unsolved builds (x-ai/grok-voice-tts-1.0 via OpenRouter, voice Ara).
Ledger spend_tts.jsonl (chars + an upper-bound price). -> vo/NN.mp3"""
import json, re, subprocess, os, time
key = re.search(r'^export OPENROUTER_API_KEY=(.+)$', open(os.path.expanduser('~/.config/api-keys/keys.env')).read(), re.M).group(1).strip().strip('"')
lines = json.load(open('narration.json'))
for i, b in enumerate(lines):
    out = f'vo/{i:02d}.mp3'
    if os.path.exists(out) and os.path.getsize(out) > 1000: continue
    payload = json.dumps({"model": "x-ai/grok-voice-tts-1.0", "voice": "Ara", "input": b["vo"], "response_format": "mp3"})
    subprocess.run(["curl", "-s", "https://openrouter.ai/api/v1/audio/speech", "-H", f"Authorization: Bearer {key}",
                    "-H", "Content-Type: application/json", "-d", payload, "-o", out], check=True)
    d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out], capture_output=True, text=True).stdout.strip()
    print(i, os.path.getsize(out), d)
    with open('spend_tts.jsonl', 'a') as f: f.write(json.dumps({"at": time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), "line": i, "chars": len(b["vo"]), "usd_upper": round(len(b["vo"]) * 15 / 1e6, 5)}) + "\n")
