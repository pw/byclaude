"""gen.py: painted evidence-table frames for the D. B. Cooper film (Nano Banana 3 via nb3, spend ledger + cap).
Generic 1971 objects painted as illustrations, never the real artifacts; no lettering, numbers, logos or people."""
import sys, os
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.expanduser('~/HowWeMet/engine'))
import nb3
STYLE = (" Muted hand-painted gouache illustration, visible brushwork, low warm light from one side, deep shadows, "
         "an archival evidence-room feel, objects of 1971 only, nothing modern. Vertical composition with calm, dark, empty "
         "space in the lower third. No people. One unified scene, not a collage. Absolutely no lettering, no writing, no "
         "numbers, no labels, no logos, no airline markings, no portraits on money, nothing printed that can be read anywhere "
         "in the picture.")
P = {
 'ticket': "Looking down at the worn wooden top of an airport ticket counter at dusk in 1971: a single thin pale paper airline ticket "
           "booklet lies open, with soft pink and pale-blue carbon-paper flight coupons, blank and faded, nothing legible on it, and "
           "a cheap 1970s ballpoint pen beside it. Nothing else on the counter. Big dark window behind with the deep blue glow of "
           "evening and a few blurred runway lights.",
 'note': "Close view of the armrest and aisle seat of a 1971 airliner cabin, rear row, dim warm reading-light glow: a small "
         "folded slip of white paper rests on the armrest, folded shut so nothing on it can be seen. Coarse woven seat fabric in "
         "muted 1970s ochre and brown, a small oval window showing grey dusk cloud. Quiet and tense.",
 'demand': "On the dark patterned carpet of a 1971 airliner aisle between seat rows: a heavy pale canvas bank bag, cinched shut "
           "with a drawstring and bulging full, its contents hidden, and beside it four bulky sage-green military-style canvas "
           "parachute packs with harness webbing and steel buckles, stacked and leaning. Overhead cabin light falling on them.",
 'tie': "Close view looking down at an empty airliner seat of 1971 upholstered in muted ochre and brown woven fabric: a narrow "
        "black clip-on necktie lies across the seat cushion, with a small plain gold tie clip on it set with one round white "
        "pearl. Nothing else on the seat. Dim cabin light.",
 'stairs': "Full-bleed painting, edge to edge, no border, no paper margin. Inside the narrow rear cabin of a 1970s jet airliner at "
           "night, looking aft down the empty aisle between the last seat rows: at the very back the rear door stands open and a "
           "narrow staircase goes steeply down out of the tail into pitch-black night air, with ragged grey cloud and wind beyond. "
           "Seat backs in muted ochre fabric, dim cabin lights, cold blue night pouring in. Empty. Frightening.",
 'river': "Full-bleed painting, edge to edge, no border. A low winter riverbank of wet grey-brown sand at dusk, a wide calm grey "
          "river beyond with dark wooded hills on the far side: half buried in the sand in the foreground lie three small rotten "
          "clumps of matted, decayed paper, grey-green pulp fused into lumps like wet papier-mache, crumbling at the edges, each "
          "held by a perished rubber band; decayed beyond recognition, no faces, no numbers, no printing of any kind visible on "
          "them. A few bits of driftwood. Bleak, still, overcast light.",
}
def via_openrouter(name, prompt):
    """Same model (google/gemini-nano-banana-3) through OpenRouter when Google's prepaid key is empty (402), as on 12-16.
    Uses nb3's ledger + cap: refuses past the cap, records usage.cost, one attempt."""
    import json, base64, time, subprocess, urllib.request
    worst = 1680 * nb3.P_IMG_OUT / 1e6 + 0.03
    if nb3.spent('spend.jsonl') + worst > nb3.CAP: raise SystemExit(f"REFUSED: cap ${nb3.CAP:.2f}")
    key = subprocess.run(["bash", "-c", "source ~/.config/api-keys/keys.env && printf %s \"$OPENROUTER_API_KEY\""],
                         capture_output=True, text=True).stdout.strip()
    body = {"model": "google/gemini-nano-banana-3", "messages": [{"role": "user", "content": prompt}],
            "modalities": ["image", "text"], "image_config": {"aspect_ratio": "9:16", "image_size": "2K"}, "usage": {"include": True}}
    req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=json.dumps(body).encode(),
                                 headers={"Authorization": "Bearer " + key, "Content-Type": "application/json", "User-Agent": "curl/8.5.0"})
    t0 = time.time(); r = json.loads(urllib.request.urlopen(req, timeout=600).read())
    m = r["choices"][0]["message"]; imgs = [base64.b64decode(i["image_url"]["url"].split(",", 1)[1]) for i in m.get("images") or []]
    usd = float((r.get("usage") or {}).get("cost") or 0.0)
    nb3.record('spend.jsonl', name + " (OpenRouter nano-banana-3; Google prepaid key 402)", usd,
               dict(images=len(imgs), size="2K", basis="openrouter usage.cost", seconds=round(time.time() - t0, 1)))
    print(f"  {name}: {len(imgs)} image(s), ${usd:.4f}, total ${nb3.spent('spend.jsonl'):.4f}", flush=True)
    return imgs

def make(name):
    prompt = P[name] + STYLE
    if os.environ.get('VIA') == 'openrouter': imgs = via_openrouter(name, prompt)
    else: imgs = nb3.image('spend.jsonl', [("text", prompt)], size="2K", aspect="9:16", what=name)
    if imgs: open(f'art/{name}.png', 'wb').write(imgs[0]); return name
names = sys.argv[1:] or [n for n in P if not os.path.exists(f'art/{n}.png')]
with ThreadPoolExecutor(6) as ex:
    for r in ex.map(make, names): print('done', r)
