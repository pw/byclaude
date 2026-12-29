import json, re, sys
sys.path.insert(0, "/home/exedev/byclaude/video/csmallory")
from PIL import Image
import importlib.util
spec = importlib.util.spec_from_file_location("mk", "/home/exedev/byclaude/video/csmallory/make_images.py"); mk = importlib.util.module_from_spec(spec); spec.loader.exec_module(mk)
meta = json.load(open("/home/exedev/byclaude/video/csmallory/src/meta.json"))
su = json.load(open("/home/exedev/byclaude/video/shorts/su-csmallory.json"))
def lic(k):
    t = " ".join(meta[k]["tpl"])
    if meta[k]["lic"] == "CC0": return "CC0", "https://creativecommons.org/publicdomain/zero/1.0/"
    for tag in ["PD-USGov-NASA", "PD-US-expired", "PD-1996", "PD-old-70", "PD-self", "PD-US"]:
        if tag in t: return f"Public domain ({tag})", "https://commons.wikimedia.org/wiki/Template:" + tag
    return meta[k]["lic"], ""
AUTH = {"sfa": "unknown press photographer (Spaarnestad collection, Nationaal Archief)", "rol": "Agence Rol / BnF (press photograph)", "irv": "unknown photographer",
 "vpk": "Daderot (photo of a museum object, released to the public domain)", "g26": "1922 Mount Everest expedition photographers, Gaumont print (BnF)", "g10": "1922 Mount Everest expedition photographers, Gaumont print (BnF)", "g11": "1922 Mount Everest expedition photographers, Gaumont print (BnF)",
 "woll": "A. F. R. (Sandy) Wollaston, 1921 reconnaissance (Getty Museum, Open Content)", "eur": "1924 expedition photograph, plate in 'The Epic of Mount Everest' (Younghusband, 1926)",
 "iss": "NASA, Expedition 22 crew, International Space Station", "rongbuk": "Wikimedia Commons user (own work, PD-self)", "merton": "Kaihsu Tai (own work, PD-self)", "map3d": "Tom Patterson (CC0)"}
DATE = {"sfa": "1924", "rol": "1924", "irv": "c. 1920", "vpk": "camera 1914; photographed 2016", "g26": "1922", "g10": "1922", "g11": "1922", "woll": "1921",
 "eur": "1924 (published 1926)", "iss": "2010", "rongbuk": "May 2005", "merton": "2009", "map3d": "2020"}
DEP = {
 "B01": "Tight crop of a 1924 Dutch press photo in which the press marked George Mallory with a painted white circle round his head. Shows Mallory in a pith helmet. Must NOT be presented as a photo taken on 8 June 1924 or on the climb.",
 "B02": "Wider crop of the same 1924 press photo: Mallory (circled) between other expedition members on the march to Everest. Must NOT be presented as 8 June or as the summit day; it is an earlier 1924 expedition photo.",
 "B03": "Mallory, standing, from a 1924 Agence Rol press photo of the expedition members (BnF caption names him second from left). Not taken on the climb.",
 "B04": "The only public-domain portrait of Andrew 'Sandy' Irvine, c. 1920, small source shown whole on a dark ground (scaled 1.6x; no larger PD photo exists). Not taken on Everest.",
 "B05": "A 1914 Vest Pocket Kodak in the Fox Talbot Museum, England: the same type of camera, NOT the camera the climbers carried.",
 "B06": "'The approach to the Chang La' (the Chang La is the North Col), a 1922 expedition photograph, Gaumont print. Two years earlier than 1924; must NOT be presented as Mallory and Irvine leaving.",
 "B07": "Everest's north-east arête and summit photographed by Sandy Wollaston on the 1921 reconnaissance. Not 1924; no climbers visible.",
 "B08": "Noel Odell seated (front right) in a 1924 group plate of the expedition's European members, from 'The Epic of Mount Everest'. Not taken on 8 June.",
 "B09": "Lower part of the same 1921 Wollaston photograph: cloud lying across the face below a peak. Illustrates cloud on the mountain; NOT a photo of the 12:50 moment.",
 "B10": "Upper north-east ridge from the same 1921 Wollaston photograph (a different crop). No figures are visible in it; NOT a photo of the sighting.",
 "B12": "The north-east ridge photographed from the International Space Station in 2010 (NASA). Modern; not 1924.",
 "B13": "'Sunset from Camp II', 1922 expedition photograph (Gaumont print): cloud around peaks. Not 8 June 1924.",
 "B14": "Everest's north face from the Rongbuk side, a colour photograph from May 2005. Modern landscape only.",
 "B15": "Noel Odell standing, from the same 1924 Agence Rol press photo as B03 (BnF caption names him). A different crop.",
 "B16": "Wider crop of the 1924 European-members plate (B08): Odell seated at right with other members. Not taken on 8 June.",
 "B17": "'Mount Everest from below the snout of the Rongbuk Glacier', 1922 expedition photograph (Gaumont print). Not a photo of the 1999 find; nothing of the find is shown.",
 "B18": "Lens and shutter of the same 1914 Vest Pocket Kodak museum camera (B05), a different crop: the type of camera, NOT theirs.",
 "B19": "Glacier and rock seen from above: a detail of the same 2010 ISS photograph as B12 (a different crop). Modern; not the place or moment of the 2024 find; the boot is not shown.",
 "B20": "Andrew Irvine's memorial at Merton College, Oxford, photographed 2009: inscription 'Andrew Comyn Irvine 1902 1924 perished near the summit of Mount Everest'. A memorial, NOT the sock or boot; the inscription's word 'perished' is partly visible above the caption.",
 "B21": "3D terrain map of Everest by Tom Patterson (2020, CC0): a rendered map, not a photograph.",
 "B22": "LOOP: a medium crop of the B01 press photo, Mallory (circled) with Edward Norton beside him. 1924, not taken on the climb.",
}
names = {b: v[0] for b, v in mk.CROPS.items()}
beats = []
for b in su["beats"][:-1]:
    i = b["img"]; e = {"id": i, "vtype": "still", "vo": b["vo"], "cap": b["cap"], "amber": bool(b.get("amber")), "img": i}
    if i == "B11":
        e["picture"] = "Code-drawn altitude scale (own work, csmallory/make_images.py draw_altitude): summit 29,032 ft (2020 survey), Camp VI c. 26,700 ft (8,138 m, Norton 1924), 'last seen' about 800 ft below the summit as Odell reckoned it. A diagram, not a photo; the 800 ft is Odell's estimate."
        e["drawn"] = "/home/exedev/byclaude/video/csmallory/make_images.py#draw_altitude"; e["data"] = "en.wikipedia.org/wiki/Mount_Everest; cbsnews.com (29,032 ft, Xinhua 2020); en.wikipedia.org/wiki/George_Mallory (Camp VI 8,138 m); en.wikipedia.org/wiki/1924_British_Mount_Everest_expedition"; e["licence"] = "own work"
    else:
        e["picture"] = DEP[i]
    beats.append(e)
beats.append({"id": "END", "vtype": "end", "vo": "Still unsolved.", "cap": "STILL\nUNSOLVED", "amber": True})
srcs = []
for b, spec in mk.CROPS.items():
    k = spec[0]; v = meta[k]; L, LU = lic(k); fs = Image.open(f"/home/exedev/byclaude/video/csmallory/src/{k}.img").size
    srcs.append({"beat": b, "commons_file": v["title"], "url": "https://commons.wikimedia.org/wiki/" + v["title"].replace(" ", "_"), "file_url": v["url"].split("?")[0],
                 "licence": L, "licence_url": LU, "author": AUTH[k], "date": DATE[k], "depicts": DEP[b], "orig_size": [v["w"], v["h"]], "fetched_size": list(fs),
                 "crop916": list(spec[1]) if spec[1] else f"whole image padded on dark ground at scale {spec[2][0]}x, top {spec[2][1]}px",
                 "note": "crop916 box is in the pixels of the fetched file (fetched_size); Lanczos to 1080x1920"})
srcs.append({"beat": "B11", "commons_file": None, "drawn": "/home/exedev/byclaude/video/csmallory/make_images.py#draw_altitude", "licence": "own work", "depicts": "altitude scale, see beat B11"})
srcs.sort(key=lambda s: s["beat"])
W = "https://en.wikipedia.org/wiki/"
facts = [
 {"claim": "Mallory and Irvine were last seen by Noel Odell at 12:50 on 8 June 1924, high on Everest's north-east ridge ('nearing base of final pyramid'), after which cloud closed in.", "sources": [W + "Andrew_Irvine_(mountaineer)", W + "Noel_Odell", W + "1924_British_Mount_Everest_expedition", "https://www.history.com/this-day-in-history/final-sighting-george-mallory-mount-everest-1924"]},
 {"claim": "They were about 800 feet below the summit when last seen (Odell's reckoning).", "sources": ["https://www.history.com/this-day-in-history/final-sighting-george-mallory-mount-everest-1924", "https://www.nationalgeographic.com/magazine/article/our-team-climbed-everest-to-try-to-solve-its-greatest-mystery-feature"]},
 {"claim": "Odell reported them 'going strongly for the top'.", "sources": [W + "Noel_Odell", W + "Andrew_Irvine_(mountaineer)"]},
 {"claim": "Mallory was 37 (born 18 June 1886) and 1924 was his third Everest expedition (1921, 1922, 1924).", "sources": [W + "George_Mallory", "https://www.history.com/this-day-in-history/final-sighting-george-mallory-mount-everest-1924"]},
 {"claim": "Andrew 'Sandy' Irvine was 22 (born 8 April 1902).", "sources": [W + "Andrew_Irvine_(mountaineer)", "https://www.nationalgeographic.com/adventure/article/sandy-irvine-body-found-everest"]},
 {"claim": "They left the North Col on 6 June and reached Camp VI by the end of the next day; on 8 June they made for the summit.", "sources": [W + "Andrew_Irvine_(mountaineer)", W + "1924_British_Mount_Everest_expedition"]},
 {"claim": "Neither man came back (both died on the mountain; said once, passive, no detail).", "sources": [W + "George_Mallory", W + "Andrew_Irvine_(mountaineer)"]},
 {"claim": "Odell later grew unsure of what he saw: at first certain it was the Second Step, in 1925 he allowed it might have been the First Step, later said he could not be certain, and later still went back to his first account ('changed his answer more than once').", "sources": [W + "Noel_Odell", "https://www.merton.ox.ac.uk/everest-timeline/mallory-and-irvine-disappear"]},
 {"claim": "Mallory's body was found on 1 May 1999 (said once, plain, no detail, never shown).", "sources": [W + "George_Mallory", W + "Mallory_and_Irvine_Research_Expedition"]},
 {"claim": "They are believed to have carried a Vest Pocket Kodak; it was not found with Mallory and has never been recovered.", "sources": ["https://www.nationalgeographic.com/magazine/article/our-team-climbed-everest-to-try-to-solve-its-greatest-mystery-feature", "https://fstoppers.com/originals/camera-lost-mount-everest-1924-and-photograph-it-might-still-hold-903732", "https://www.pbs.org/wgbh/nova/everest/lost/search/camera.html"]},
 {"claim": "In September 2024 a National Geographic team found a boot containing a sock labelled 'A.C. Irvine' on the Central Rongbuk Glacier (believed Irvine's; no DNA result published).", "sources": ["https://www.nationalgeographic.com/adventure/article/sandy-irvine-body-found-everest", "https://www.nbcnews.com/news/world/sandy-irvine-everest-mallory-remains-found-rcna175344"]},
 {"claim": "The camera's film could show whether they reached the summit (Kodak experts say it might still be developable).", "sources": ["https://www.nationalgeographic.com/magazine/article/our-team-climbed-everest-to-try-to-solve-its-greatest-mystery-feature", "https://fstoppers.com/originals/camera-lost-mount-everest-1924-and-photograph-it-might-still-hold-903732", "https://www.pbs.org/wgbh/nova/everest/lost/search/camera.html"]},
 {"claim": "Status gate 2026-12-29: no report of the camera being found or of summit proof; coverage still says the pair's summit is unproven and the camera missing.", "sources": ["https://www.nationalgeographic.com/adventure/article/sandy-irvine-body-found-everest", "https://www.nbcnews.com/news/world/sandy-irvine-everest-mallory-remains-found-rcna175344"]},
 {"claim": "Chart data: summit 29,032 ft / 8,848.86 m (2020 China-Nepal survey); Camp VI 1924 at 8,138 m (c. 26,700 ft).", "sources": [W + "Mount_Everest", "https://www.cbsnews.com/news/mount-everest-height-agreed-china-nepal-worlds-highest-mountain-even-taller/", W + "George_Mallory", W + "1924_British_Mount_Everest_expedition"]},
]
out = {"title": "Case 02: Mallory and Irvine", "subtitle": "Last seen 800 feet below the summit; the camera has never been found.", "voice": "onyx", "voice_instructions": su["voice_instructions"],
 "grade": "real public-domain archival images (see images_source)", "beats": beats, "facts": facts, "images_source": srcs,
 "images_note": "13 different real files (PD or CC0, licences read from the Commons API) + 1 code-drawn beat (B11). No source used more than 3 times in all or 3 in a row; repeats are visibly different crops. Plain crop + Lanczos; B04 (Irvine portrait, 500x628, the only PD portrait) is shown whole on dark ground at 1.6x. After the blind check B19 was changed from a second Gaumont crop (too close to B17) to a detail of the ISS photo. 1921/1922 photographs, a 2005 photo, a 2010 ISS photo and a 2020 terrain map are used as landscape and are never presented as 8 June 1924. The camera shown is the same model in a museum, not theirs. B22 is a re-crop of the B01 picture (loop variant). Gaumont and Rongbuk crops were made from Commons 1920px thumbnails (originals rate-limited)."}
json.dump(out, open("/home/exedev/byclaude/video/csmallory/script.json", "w"), indent=1, ensure_ascii=False)
from collections import Counter; print(Counter(s.get("commons_file") for s in srcs).most_common(4)); print(len(beats))
