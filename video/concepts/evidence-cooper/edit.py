"""edit.py: one image edit (same model via OpenRouter, Google prepaid key 402), into nb3's ledger + cap.
python3 edit.py <in.png> <out.png> "<instruction>" <what>"""
import sys, os, json, base64, time, subprocess, urllib.request
sys.path.insert(0, os.path.expanduser('~/HowWeMet/engine')); import nb3
src, dst, instr, what = sys.argv[1:5]
if nb3.spent('spend.jsonl') + 0.08 > nb3.CAP: raise SystemExit("REFUSED: cap")
key = subprocess.run(["bash", "-c", "source ~/.config/api-keys/keys.env && printf %s \"$OPENROUTER_API_KEY\""], capture_output=True, text=True).stdout.strip()
b64 = base64.b64encode(open(src, 'rb').read()).decode()
body = {"model": "google/gemini-nano-banana-3", "modalities": ["image", "text"], "image_config": {"aspect_ratio": "9:16", "image_size": "2K"},
        "messages": [{"role": "user", "content": [{"type": "text", "text": instr}, {"type": "image_url", "image_url": {"url": "data:image/png;base64," + b64}}]}]}
req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=json.dumps(body).encode(),
                             headers={"Authorization": "Bearer " + key, "Content-Type": "application/json", "User-Agent": "curl/8.5.0"})
t0 = time.time(); r = json.loads(urllib.request.urlopen(req, timeout=600).read())
m = r["choices"][0]["message"]; imgs = [base64.b64decode(i["image_url"]["url"].split(",", 1)[1]) for i in m.get("images") or []]
usd = float((r.get("usage") or {}).get("cost") or 0.0)
nb3.record('spend.jsonl', what + " (OpenRouter nano-banana-3 edit; Google prepaid key 402)", usd, dict(images=len(imgs), size="2K", basis="openrouter usage.cost", seconds=round(time.time() - t0, 1)))
print(f"{what}: {len(imgs)} image(s), ${usd:.4f}, total ${nb3.spent('spend.jsonl'):.4f}")
if imgs: open(dst, 'wb').write(imgs[0])
