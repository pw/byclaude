import json, importlib.util
from PIL import Image
spec = importlib.util.spec_from_file_location("mk", "/home/exedev/byclaude/video/csvangogh/make_images.py"); mk = importlib.util.module_from_spec(spec); spec.loader.exec_module(mk)
meta = json.load(open("/home/exedev/byclaude/video/csvangogh/src/meta.json"))
su = json.load(open("/home/exedev/byclaude/video/shorts/su-csvangogh.json"))
LIC = {"repro": "PD-Art (PD-old-100-1923)", "orsay": "PD-Art", "gugg": "PD-old-auto", "zeno": "PD-Art-Zeno", "kainit": "PD-because (anonymous, 70 years after publication; published before 1925)",
       "arena": "PD-US-expired / PD-1923", "manet": "PD-USGov", "luther": "PD-Art", "straw": "PD-Art", "yellow": "PD-Art"}
AUTH = {"repro": "Vincent van Gogh; colour reproduction scanned from 'In der Provence', R. Piper & Co, Munich, 1977", "orsay": "Vincent van Gogh (Musée d'Orsay; Google Art Project)",
 "gugg": "Vincent van Gogh (Solomon R. Guggenheim Museum, Thannhauser Collection)", "zeno": "Metz & Lautz GmbH, postcard (Zeno.org)", "kainit": "unknown; postcard, Verlag Gebrüder Schenker, Stassfurt",
 "arena": "Photochrom Print Collection, Detroit Publishing Co. (Library of Congress)", "manet": "US Army Signal Corps (NARA 5757184)", "luther": "Lucas Cranach the Elder (Veste Coburg)",
 "straw": "Vincent van Gogh (Metropolitan Museum of Art)", "yellow": "Vincent van Gogh (Van Gogh Museum, Amsterdam)"}
DATE = {"repro": "painting July-Aug 1888; reproduction printed 1977", "orsay": "September 1889", "gugg": "summer 1888", "zeno": "c. 1907", "kainit": "before 1925", "arena": "1890-1900",
        "manet": "25 April 1945", "luther": "1528", "straw": "1887", "yellow": "September 1888"}
DEP = {
 "B01": "A printed colour reproduction (1977 book) of 'The Painter on the Road to Tarascon', the lost 1888 painting itself. It is a COPY of the painting, never the painting; the copy is named a copy at B04.",
 "B02": "The Roman arena at Arles, a photochrom print made between 1890 and 1900. Not 1888; illustrates the town only.",
 "B03": "Van Gogh's own painting 'The Yellow House (The Street)', September 1888 (Van Gogh Museum): the house he rented in Arles.",
 "B04": "Closer crop of the same printed reproduction as B01: the painter walking with his gear. Named in the VO as a printed copy.",
 "B05": "Detail of the same reproduction: the load on his back (canvas, boxes, stick). A copy, not the painting.",
 "B06": "Van Gogh's reed-pen drawing 'The Road to Tarascon', summer 1888 (Guggenheim): the same road, a different work, not the lost painting.",
 "B07": "Postcard of the Kaiser Friedrich Museum, Magdeburg, c. 1907, five years before the 1912 purchase; the museum building only.",
 "B08": "The right wing of the same c. 1907 postcard (a different crop).",
 "B09": "US soldiers with Manet's 'In the Conservatory' found in the Merkers mine, 25 April 1945 (US Army photo). ANOTHER mine and another painting: it illustrates art hidden underground in wartime Germany; it is NOT Stassfurt and NOT the Van Gogh.",
 "B10": "Stassfurt postcard from before 1925: miners working the kainite (potash salt) in a Stassfurt mine. Decades before 1945; not the store, not the paintings. Scaled 1.91x (a bend; no larger PD photo of the Stassfurt mines found).",
 "B12": "The right half of the same pre-1925 Stassfurt mine postcard (a different crop). Not the 1945 fire; nothing is burning in it. Scaled 1.91x (bend).",
 "B16": "Left side of the same c. 1907 Kaiser Friedrich Museum postcard (third, different crop: printed title, left wing, square). The museum, c. 1907; not anything recovered from the mine.",
 "B17": "Lucas Cranach the Elder, portrait of Martin Luther, 1528. A portrait of Luther, NOT the manuscript recovered from the mine.",
 "B18": "Face detail of the same Luther portrait (a different crop). Not the manuscript.",
 "B19": "Left tree and field from the same 1977 printed reproduction of the lost painting (a different crop). A copy, not the painting.",
 "B20": "Right tree and sky from the same 1977 printed reproduction (a different crop). A copy, not the painting.",
 "B21": "Lower part of the same 1977 printed reproduction: the painter's shadow on the road. A copy.",
 "B22": "The figure's head and straw hat from the same 1977 printed reproduction of the lost painting (a different crop). A copy, not the painting.",
}
DR = {"B11": ("draw_depth", "Code-drawn depth diagram: Stassfurt ground level, a shaft, the store about 1,500 ft (460 m) down in shaft six of the Neu-Stassfurt salt mine. A diagram, not to scale across; not a photo.",
              "mmwf.org (1500 ft / 460 m, shaft six, 30 km); theartnewspaper.com 2020-11-27 (460 m, Neu-Stassfurt)"),
      "B13": ("draw_calendar(first)", "Code-drawn April/May 1945 calendar marking the first fire, 12-15 April (four days from 12 April). A diagram.",
              "mmwf.org (US forces at midday 12 April; fire a couple of hours later, four days)"),
      "B14": ("draw_calendar(second)", "Same calendar with the second fire marked from 30 April for about two weeks (to about 13 May; end date approximate). A diagram.",
              "mmwf.org (second fire 30 April, two weeks); theartnewspaper.com 2020-11-27"),
      "B15": ("draw_quote", "Code-drawn quote card: 'Entirely reduced to ashes', Monuments Man Maj. Michael C. Ross on the Neu-Stassfurt store, May 1945, as quoted by the Monuments Men and Women Foundation. Says nothing about the Van Gogh specifically.",
              "mmwf.org")}
beats = []
for b in su["beats"][:-1]:
    i = b["img"]; e = {"id": i, "vtype": "still", "vo": b["vo"], "cap": b["cap"], "amber": bool(b.get("amber")), "img": i}
    if i in DR:
        fn, pic, data = DR[i]; e.update({"picture": pic, "drawn": f"/home/exedev/byclaude/video/csvangogh/make_images.py#{fn}", "data": data, "licence": "own work"})
    else: e["picture"] = DEP[i]
    beats.append(e)
beats.append({"id": "END", "vtype": "end", "vo": "Still unsolved.", "cap": "STILL\nUNSOLVED", "amber": True})
srcs = []
for b, spec in mk.CROPS.items():
    k = spec[0]; v = meta[k]; fs = Image.open(f"/home/exedev/byclaude/video/csvangogh/src/{k}.img").size
    srcs.append({"beat": b, "commons_file": v["title"], "url": "https://commons.wikimedia.org/wiki/" + v["title"].replace(" ", "_"), "file_url": v["url"].split("?")[0],
                 "licence": "Public domain (" + LIC[k] + ")", "licence_url": "https://commons.wikimedia.org/wiki/" + v["title"].replace(" ", "_") + "#Licensing",
                 "author": AUTH[k], "date": DATE[k], "depicts": DEP[b], "orig_size": [v["w"], v["h"]], "fetched_size": list(fs), "crop916": list(spec[1]),
                 "note": "crop916 box is in the pixels of the fetched file (fetched_size); Lanczos to 1080x1920"})
for b, (fn, pic, data) in DR.items():
    srcs.append({"beat": b, "commons_file": None, "drawn": f"/home/exedev/byclaude/video/csvangogh/make_images.py#{fn}", "licence": "own work", "depicts": pic, "data": data})
srcs.sort(key=lambda s: s["beat"])
W = "https://en.wikipedia.org/wiki/"; MM = "https://www.mmwf.org/wwii-most-wanted/van-gogh/the-painter-on-the-way-to-tarascon"
AN = "https://www.theartnewspaper.com/2020/11/27/hunt-still-on-for-a-van-gogh-self-portrait-lost-deep-in-a-salt-mine-during-the-second-world-war"
facts = [
 {"claim": "Van Gogh painted 'The Painter on the Road to Tarascon' in Arles in summer 1888; it shows him on his way to work.", "sources": [W + "The_Painter_on_the_Road_to_Tarascon", MM, AN]},
 {"claim": "He described it to Theo as 'a quick sketch I made of myself laden with boxes, sticks, a canvas, on the sunny Tarascon road' (Letter 660, c. 13 August 1888).", "sources": ["https://vangoghletters.org/vg/letters/let660/letter.html", W + "The_Painter_on_the_Road_to_Tarascon"]},
 {"claim": "He rented the Yellow House in Arles as his studio in 1888 ('He worked in this yellow house').", "sources": [W + "The_Yellow_House", "https://www.vangoghmuseum.nl/en/collection/s0032V1962"]},
 {"claim": "He also drew 'The Road to Tarascon' (reed pen, summer 1888, Guggenheim).", "sources": ["https://commons.wikimedia.org/wiki/File:GUGG_The_Road_to_Tarascon.jpg", "https://en.wikipedia.org/wiki/List_of_drawings_by_Vincent_van_Gogh"]},
 {"claim": "The Kaiser Friedrich Museum in Magdeburg bought it in 1912; it was one of the first Van Gogh paintings to enter a public collection.", "sources": [W + "The_Painter_on_the_Road_to_Tarascon", MM, AN]},
 {"claim": "Fearing bombing, over 400 of Magdeburg's paintings were moved to the Neu-Stassfurt salt mine, about 30 km away, stored about 460 m (1,500 ft) down.", "sources": [MM, AN]},
 {"claim": "US forces reached the mine at midday on 12 April 1945; a fire broke out a couple of hours later and lasted four days; a second fire broke out on 30 April and lasted two weeks.", "sources": [MM, AN]},
 {"claim": "Monuments Man Maj. Michael C. Ross visited in May 1945 and noted the contents had been 'entirely reduced to ashes'.", "sources": [MM, W + "The_Painter_on_the_Road_to_Tarascon"]},
 {"claim": "Not everything was lost: a Martin Luther manuscript recorded as stored in the mine later turned up after the war (returned to Magdeburg in 1996).", "sources": [AN, MM]},
 {"claim": "No one has proved the painting burned: the devastation gave no clues as to what had burned or been removed; it is believed destroyed, but some think it may have been looted and survive.", "sources": [MM, AN, W + "The_Painter_on_the_Road_to_Tarascon"]},
 {"claim": "It is on the Monuments Men and Women Foundation's WWII Most Wanted list (reward up to $25,000).", "sources": [MM, "https://www.theartnewspaper.com/2022/05/13/have-you-seen-these-lost-van-goghs-which-disappeared-during-the-nazi-period"]},
 {"claim": "It is known from photographs (photographed in colour in the 1930s) and printed reproductions.", "sources": [W + "The_Painter_on_the_Road_to_Tarascon", MM, "https://commons.wikimedia.org/wiki/File:Vincent_Van_Gogh_0013.jpg"]},
 {"claim": "Status gate 2026-12-29: no recovery reported; still on the MMWF Most Wanted list. (2026 'Tarascon Stagecoach' coverage is a different painting.)", "sources": [MM, "https://www.theartnewspaper.com/2026/08/07/van-goghs-exuberant-tarascon-stagecoach-is-donated-to-los-angeles"]},
]
out = {"title": "Case 03: Van Gogh's lost self-portrait", "subtitle": "The Painter on the Road to Tarascon went into a salt mine in 1945 and has never been found.", "voice": "onyx", "voice_instructions": su["voice_instructions"],
 "grade": "real public-domain archival images (see images_source)", "beats": beats, "facts": facts, "images_source": srcs,
 "images_note": "8 different real public-domain files (licences read from the Commons API) + 4 code-drawn beats (B11 depth, B13/B14 fire calendar, B15 quote card). Below the brief's 10-file floor on purpose: after the blind check, surviving self-portraits were removed from lines about the missing painting (truth over the source rules). The lost painting appears ONLY as a 1977 printed colour reproduction, in 7 visibly different crops (B01 whole, B04 figure, B05 load, B19 left tree, B20 right tree, B21 shadow, B22 head and hat), named a printed copy in the VO; this breaks the 4-beats-per-source rule, accepted by reels-owner. Other pictures: Van Gogh's own Yellow House painting and Road to Tarascon drawing (both surviving works, shown only under lines about them), an 1890s photochrom of Arles, a c. 1907 museum postcard (3 crops), a pre-1925 Stassfurt mine postcard, a 1945 US Army photo from ANOTHER mine (Merkers), and Cranach's Luther portrait; none is presented as the painting, the store or the fires. B10/B12 kainit postcard scaled 1.91x (bend, above 1.6x). Not a loop variant."}
json.dump(out, open("/home/exedev/byclaude/video/csvangogh/script.json", "w"), indent=1, ensure_ascii=False)
from collections import Counter; print(Counter(s.get("commons_file") for s in srcs if s.get("commons_file")).most_common(3), len(beats))
