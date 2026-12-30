#!/usr/bin/env python3
"""Writes script.json, ../shorts/su-csglennmiller.json, caption.txt, title.txt for csglennmiller (CASE SPRINT)."""
import json, re
from pathlib import Path
D = Path(__file__).resolve().parents[1]; NAME = D.name
VI = ("A calm storyteller telling a true case at a steady, quick pace, like someone who knows every detail and wants you "
      "to hear all of it. Clear and close, a touch of urgency, never breathless and never sensational. No long pauses between lines.")
B = [  # id, vo, cap, amber, picture
 ("B01", "America's biggest bandleader boarded a small plane and vanished.", "VANISHED", True,
  "PHOTOGRAPH: Glenn Miller, studio portrait (cigarette in hand) used in a 1943 advertisement (Commons 'Glenn Miller.jpg', PD-US no notice). Plain 9:16 crop, face in the top third."),
 ("B02", "England, December fifteenth, nineteen forty-four.", "DECEMBER 15\n1944", False,
  "PHOTOGRAPH (2005): the Corn Exchange in Bedford, England, where his band played its concerts in 1944 (per the plaque); his bust is in the window and a 1994 plaque below. Framed on the dark ground. A modern photo of a real place in the story, not 1944."),
 ("B03", "His band topped the charts.", "TOPPED\nTHE CHARTS", False,
  "PHOTOGRAPH: Glenn Miller with his trombone, a publicity photo used in a 1942 advertisement. Framed."),
 ("B04", "Then, at thirty-eight, he joined the Army.", "THE ARMY", False,
  "PHOTOGRAPH: Glenn Miller in US Army Air Forces officer's uniform, World War II (PD-USGov-Military-Army). Whole photo, framed at 1.6x."),
 ("B05", "Paris was free again.", "PARIS", False,
  "PHOTOGRAPH (US government, NARA 535757): US soldiers in a jeep look up at the Eiffel Tower, Paris, 25 August 1944, the day the city was liberated. Plain 9:16 crop."),
 ("B06", "His band would play there at Christmas.", "CHRISTMAS", False,
  "Same 25 August 1944 photo: the Eiffel Tower, tighter crop."),
 ("B07", "Miller would fly ahead.", "FLY AHEAD", False,
  "PHOTOGRAPH (2007): the bronze bust of Major Glenn Miller on the Corn Exchange, Bedford. A memorial, not a photo of him. Framed."),
 ("B08", "Bad weather had cancelled his flights twice.", "CANCELLED\nTWICE", False,
  "SATELLITE PHOTOGRAPH (NASA, 2014): fog and low cloud filling the English Channel between England and France. Illustrates Channel fog; NOT the weather of December 1944. Plain 9:16 crop. On-picture label: SATELLITE VIEW · 2014."),
 ("B09", "So he caught a ride on a Norseman.", "NORSEMAN", False,
  "PHOTOGRAPH (US Air Force): a UC-64A Norseman, serial 44-70439, in the Pacific c.1944-45. The SAME TYPE of single-engine plane, NOT Miller's aircraft (his was never found). Framed. On-picture label: SAME TYPE · NOT HIS PLANE."),
 ("B10", "Three men aboard. One engine.", "THREE MEN", False,
  "DRAWING: US military 1944 three-view line drawing of the C-64A Norseman, side view: one engine, a small cabin. Framed."),
 ("B11", "It left Twinwood, near Bedford, bound for Paris.", "TWINWOOD", False,
  "DRAWN BY US: map from public-domain Natural Earth outlines, Twinwood Farm near Bedford to Paris, a straight dashed line explicitly labelled COURSE UNKNOWN (the route actually flown is not known)."),
 ("B12", "After takeoff, it was never seen again.", "NEVER SEEN\nAGAIN", False,
  "Same NASA 2014 satellite photo: fog over the western Channel, closer. Not the 1944 day. On-picture label: SATELLITE VIEW · 2014."),
 ("B13", "Nobody knew Miller was missing for three days.", "THREE\nDAYS", True,
  "DRAWN BY US: card, 3 DAYS: Miller gone, nobody knew; took off 15 Dec, the band found him gone 18 Dec 1944."),
 ("B14", "His orders didn't allow a flight like this.", "HIS ORDERS", False,
  "Same Army portrait of Miller as B04, closer crop, framed."),
 ("B15", "His band reached Paris. He wasn't there.", "WASN'T\nTHERE", False,
  "Same 25 August 1944 Paris photo: the soldiers in the jeep under the tower (not his band)."),
 ("B16", "The Army told the world on Christmas Eve.", "CHRISTMAS\nEVE", False,
  "DRAWN BY US: card, 24 December 1944, Christmas Eve, the Army announces Major Glenn Miller is missing."),
 ("B17", "Then came a stranger theory.", "STRANGER\nTHEORY", True,
  "Same NASA 2014 satellite photo: fog over the eastern Channel and the French coast. On-picture label: SATELLITE VIEW · 2014."),
 ("B18", "That day, RAF bombers dumped bombs at sea.", "DUMPED\nBOMBS", False,
  "PHOTOGRAPH (UK government): an RAF Lancaster releasing its load over Duisburg, 14 October 1944. Shows the bomber type only; NOT the 15 December jettison and not the Channel. Framed. On-picture label: ANOTHER RAID · OCTOBER 1944."),
 ("B19", "Decades later, an airman recalled a plane below.", "A PLANE\nBELOW", False,
  "Same 1944 Norseman drawing, top view: the plane as it would look from above. A drawing of the type, not the sighting."),
 ("B20", "It has never been proved.", "NEVER\nPROVED", False,
  "PHOTOGRAPH (2008): Glenn Miller memorial stone at Grove Street Cemetery, New Haven, Connecticut, with his portrait, 'IN MEMORY Major A. Glenn Miller'. A memorial: there is no grave."),
 ("B21", "His memorial stone reads: missing in action.", "MISSING\nIN ACTION", False,
  "Same stone, framed close-up of the text: 'Missing in Action - Europe, Dec. 15, 1944'."),
 ("B22", "The plane and three men were never found.", "NEVER\nFOUND", True,
  "The B01 portrait again, recropped wider to show the cigarette and smoke (loop back to the opening)."),
]
FACTS = [
 ("Glenn Miller led the best-selling recording band in America from 1939 to 1942 and was among the biggest stars of the era ('America's biggest bandleader'; 'His band topped the charts')",
  ["https://en.wikipedia.org/wiki/Glenn_Miller", "https://www.nationalww2museum.org/war/articles/major-glenn-miller-loss-icon"]),
 ("Born 1 March 1904, he joined the Army in 1942, at 38 ('Then, at thirty-eight, he joined the Army')",
  ["https://en.wikipedia.org/wiki/Glenn_Miller", "https://www.classical-music.com/features/artists/how-did-glenn-miller-die"]),
 ("Paris was liberated in August 1944; Miller's Army Air Force band, based at Bedford, England, was to move to Paris and play there over Christmas, and Miller was to fly ahead ('Paris was free again'; 'His band would play there at Christmas'; 'Miller would fly ahead')",
  ["https://en.wikipedia.org/wiki/Glenn_Miller", "https://www.nationalww2museum.org/war/articles/major-glenn-miller-loss-icon"]),
 ("Bad weather had cancelled the flights planned for 13 and 14 December ('Bad weather had cancelled his flights twice')",
  ["https://en.wikipedia.org/wiki/Glenn_Miller", "https://aerocorner.com/blog/glenn-miller-disappearance/", "https://www.classical-music.com/features/artists/how-did-glenn-miller-die"]),
 ("On 15 December 1944 Lt Col Norman Baessell offered him a seat on a single-engine UC-64A Norseman flown by Flight Officer John Morgan; three men were aboard; it took off from RAF Twinwood Farm near Bedford at 13:55 for Paris ('England, December fifteenth, nineteen forty-four'; 'So he caught a ride on a Norseman'; 'Three men aboard. One engine.'; 'It left Twinwood, near Bedford, bound for Paris')",
  ["https://en.wikipedia.org/wiki/Glenn_Miller", "https://www.nationalww2museum.org/war/articles/major-glenn-miller-loss-icon", "https://www.classical-music.com/features/artists/how-did-glenn-miller-die"]),
 ("The aircraft was never seen again after takeoff; it is presumed lost over the English Channel ('After takeoff, it was never seen again')",
  ["https://en.wikipedia.org/wiki/Glenn_Miller", "https://www.nationalww2museum.org/war/articles/major-glenn-miller-loss-icon", "https://aerocorner.com/blog/glenn-miller-disappearance/"]),
 ("A missing-aircraft report on the Norseman was filed on 16 December, but nobody realised Miller was aboard and missing until 18 December, three days after takeoff, when his band arrived in Paris without him ('Nobody knew Miller was missing for three days'; 'His band reached Paris. He wasn't there.')",
  ["https://en.wikipedia.org/wiki/Glenn_Miller", "https://www.nationalww2museum.org/war/articles/major-glenn-miller-loss-icon", "https://www.dennismspragg.com/wp-content/uploads/2025/03/A-Portrait-of-Glenn-Miller.pdf"]),
 ("Miller's travel orders did not authorise the 'casual' flight he took; he was on no official manifest ('His orders didn't allow a flight like this')",
  ["https://en.wikipedia.org/wiki/Glenn_Miller", "https://aerocorner.com/blog/glenn-miller-disappearance/", "https://www.nationalww2museum.org/war/articles/major-glenn-miller-loss-icon"]),
 ("His disappearance was announced on 24 December 1944 ('The Army told the world on Christmas Eve')",
  ["https://en.wikipedia.org/wiki/Glenn_Miller", "https://www.nationalww2museum.org/war/articles/major-glenn-miller-loss-icon"]),
 ("On 15 December 1944 RAF Lancasters returning from an aborted raid on Siegen jettisoned their bombs in a jettison zone over the Channel; decades later (made public in the 1980s) navigator Fred Shaw said he had seen a small single-engine plane below; the theory has never been proved and is disputed ('That day, RAF bombers dumped bombs at sea'; 'Decades later, an airman recalled a plane below'; 'It has never been proved')",
  ["https://aerocorner.com/blog/glenn-miller-disappearance/", "https://en.wikipedia.org/wiki/Glenn_Miller", "https://www.nationalww2museum.org/war/articles/major-glenn-miller-loss-icon"]),
 ("Miller's memorial stone at Grove Street Cemetery, New Haven, reads 'Missing in Action - Europe, Dec. 15, 1944' ('His memorial stone reads: missing in action')",
  ["https://www.hmdb.org/m.asp?m=49708", "https://commons.wikimedia.org/wiki/File:GlennMillerMonumentGroveStCemeteryNewHavenCT04152008.JPG"]),
 ("The plane and the three men aboard have never been found; status checked 2026-12-30, no confirmed identification of the wreck ('The plane and three men were never found')",
  ["https://en.wikipedia.org/wiki/Glenn_Miller", "https://www.npr.org/2024/12/13/nx-s1-5206680/glenn-miller-disappearance-unsolved-80-years-later", "https://www.classical-music.com/features/artists/how-did-glenn-miller-die"]),
]
src = json.load(open(D / "images_source.json"))
beats = [{"id": i, "vtype": "still", "vo": vo, "cap": cap, "amber": am, "img": i, "picture": pic} for i, vo, cap, am, pic in B]
script = {"title": "Case 09: Glenn Miller", "subtitle": "The bandleader who took off for Paris and was never seen again",
  "voice": "Ara", "voice_instructions": VI, "grade": "real public-domain archival images (see images_source)", "concept": "sprint",
  "beats": beats, "facts": [{"claim": c, "sources": s} for c, s in FACTS], "images_source": src,
  "images_note": ("Real public-domain photographs and drawings from Wikimedia Commons (US Army, US Air Force, NARA, NASA, UK government, 1940s advertisements) "
    "plus two photos released by their authors into the public domain / CC0; licence read from the Commons API extmetadata (LicenseShortName + templates) on 2026-12-30; "
    "no CC-BY/BY-SA. Three beats are code-drawn by us (csglennmiller/drawn/draw.py, own work; map from public-domain Natural Earth outlines). Processing: plain crop + Lanczos only, "
    "no AI, no fill, no colourisation, nothing enlarged past 1.6x; small sources are 'framed' on the builder's dark ground. Stand-ins said plainly: the Norseman photo and drawing show "
    "the same type of plane, not his; the satellite photo of Channel fog is NASA 2014; the Lancaster photo is Duisburg, October 1944; the Corn Exchange (2005), the bust (2007) and the "
    "New Haven memorial stone (2008) are modern photos. Note for the checker: the NASA fog photo's Commons page also carries a Flickr cc-by-2.0 tag beside PD-USGov-NASA; "
    "LicenseShortName reads Public domain (NASA work). B18 Lancaster: API reads PD-UKGov, but the Commons credit is 'own work by the original uploader' on a 1944 RAF photo; untraced to an IWM number, presumed expired Crown copyright. Stand-in beats carry small on-picture labels (SATELLITE VIEW · 2014; SAME TYPE · NOT HIS PLANE; ANOTHER RAID · OCTOBER 1944).")}
json.dump(script, open(D / "script.json", "w"), indent=1, ensure_ascii=False)
su = {"out": f"short-su-{NAME}", "concept": "sprint", "tail": 0.12, "kicker": "CASE 09 · GLENN MILLER", "frame": "bleed", "voice": "Ara",
      "voice_instructions": VI, "brand": "STILL UNSOLVED", "footer": "archive images · public domain · maps drawn", "beats": []}
for i, vo, cap, am, _ in B:
    b = {"src": NAME, "img": i, "vo": vo, "cap": cap}
    if am: b["amber"] = True
    su["beats"].append(b)
su["beats"].append({"vo": "Still unsolved.", "cap": "STILL\nUNSOLVED", "amber": True})
json.dump(su, open(D.parent / "shorts" / f"su-{NAME}.json", "w"), indent=1, ensure_ascii=False)
open(D / "caption.txt", "w").write(
 "On 15 December 1944, Major Glenn Miller, America's top bandleader, took off from RAF Twinwood Farm near Bedford, England, in a small single-engine Norseman bound for Paris. "
 "His Army band was to play in newly freed Paris over Christmas, and bad weather had already cancelled his flights twice. "
 "The plane, with three men aboard, was never seen again, and nobody realised Miller was missing until the band reached Paris three days later. "
 "Years afterwards an RAF navigator said bombers dumping bombs over the Channel that day may have brought down a small plane below, but that has never been proved. "
 "No trace of the plane or the men has ever been found. "
 "The images are public-domain photos of Miller, wartime Paris and the same type of plane, a NASA satellite photo of Channel fog, and modern photos of his memorials; the map and cards are drawn by us.\n\n"
 "Still unsolved.\n\n#glennmiller #1944 #ww2 #bigband #missing #history #unsolved #stillunsolved\n")
open(D / "title.txt", "w").write("Case 09: Glenn Miller, December 1944. His plane left for Paris and was never seen again.\n")
# checks
words = sum(len(vo.split()) for _, vo, *_ in B) + 2
print("VO words incl end:", words)
for i, vo, cap, am, _ in B:
    n = len(vo.split()); lim = 12 if i == "B01" else 8
    vw = set(re.sub(r"[^A-Z0-9' ]", " ", vo.upper()).split())
    nums = {"15": "FIFTEENTH", "1944": "FORTY-FOUR"}
    miss = [w for w in re.sub(r"[^A-Z0-9' ]", " ", cap.upper()).split() if w not in vw and w not in nums]
    if n > lim or n < 4 or miss: print("CHECK", i, n, miss)
