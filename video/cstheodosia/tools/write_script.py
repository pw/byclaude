#!/usr/bin/env python3
"""Writes script.json, ../shorts/su-cstheodosia.json, caption.txt, title.txt for cstheodosia (CASE SPRINT)."""
import json, re
from pathlib import Path
D = Path(__file__).resolve().parents[1]; NAME = D.name
VI = ("A calm storyteller telling a true case at a steady, quick pace, like someone who knows every detail and wants you "
      "to hear all of it. Clear and close, a touch of urgency, never breathless and never sensational. No long pauses between lines.")
WIKI = "https://en.wikipedia.org/wiki/Theodosia_Burr_Alston"
MEM = "https://archive.org/details/memoirsofaaronbu02burr"
SCH = "https://schistory.org/?p=2796"
BIO = "https://www.biography.com/history-culture/a71798069/theodosia-burr-ship-disappearance"
GG = "https://gardenandgun.com/whatever-happened-to-theodosia-burr-alston-ihamilton-is-most-mysterious-southerner"
ECU = "https://library.ecu.edu/specialcollections/?p=12206"
MQ = "https://maritimequest.com/daily_event_archive/2005/dec/30_patriot.htm"
ATI = "https://allthatsinteresting.com/theodosia-burr-alston"
LOC = "https://blogs.loc.gov/headlinesandheroes/2019/01/the-unsolved-mystery-of-aaron-burrs-daughter/"
VP = "https://en.wikipedia.org/wiki/Aaron_Burr"
B = [
 ("B01", "This woman sailed from South Carolina and vanished.", "VANISHED", True,
  "PAINTING: Theodosia Burr Alston, oil portrait by John Vanderlyn (Yale University Art Gallery; PD-Art). She is exactly the woman the line names. Plain 9:16 crop, face in the top third."),
 ("B02", "Georgetown, the last day of eighteen twelve.", "GEORGETOWN\n1812", False,
  "DRAWN BY US: map from public-domain Natural Earth outlines, Georgetown, South Carolina to New York, the Patriot's intended course past Cape Hatteras, dashed and labelled APPROXIMATE."),
 ("B03", "She was Theodosia, Aaron Burr's daughter.", "AARON BURR'S\nDAUGHTER", False,
  "ENGRAVINGS (19th century, H. Wright Smith): Aaron Burr and his daughter Theodosia on facing pages, each with a signature. Framed."),
 ("B04", "He had been vice president.", "VICE\nPRESIDENT", False,
  "PAINTING: Aaron Burr, official vice-presidential portrait by John Vanderlyn, 1802 (PD-Art). Plain 9:16 crop."),
 ("B05", "That June, her ten-year-old son died.", "HER SON", False,
  "Same Vanderlyn portrait of Theodosia as B01, head-and-shoulders crop. No picture of her son is shown."),
 ("B06", "She sailed north to see her father.", "HER\nFATHER", False,
  "ENGRAVING (published 1881, NYPL): Mrs. Theodosia Burr Alston after Vanderlyn's 1802 portrait, with her signature. Plain 9:16 crop."),
 ("B07", "Her ship was the Patriot, a fast schooner.", "THE\nPATRIOT", False,
  "LITHOGRAPH (N. Currier, 1846; Metropolitan Museum, CC0): the pilot-boat schooner William J. Romer. A schooner of the same pilot-boat build as the Patriot; NOT the Patriot (no picture of the Patriot exists). Framed, cropped below the name pennant. On-picture label: SIMILAR SCHOONER, 1846."),
 ("B08", "But it was no ordinary ship.", "NO ORDINARY\nSHIP", True,
  "Same 1846 lithograph: masts and sails (stand-in, not the Patriot). On-picture label: SIMILAR SCHOONER, 1846."),
 ("B09", "It had been a privateer.", "PRIVATEER", False,
  "Same 1846 lithograph: the flag and foresail, cropped below the name pennant (stand-in, not the Patriot). On-picture label: SIMILAR SCHOONER, 1846."),
 ("B10", "Her husband wrote: its guns were under deck.", "GUNS UNDER\nDECK", False,
  "PAINTING: portrait miniature of Joseph Alston, her husband (PD-Art). Plain 9:16 crop."),
 ("B11", "Her course ran past the Outer Banks.", "OUTER\nBANKS", False,
  "MAP: Cooke's New Map of the State of North Carolina (mid-19th century, PD-US): the Outer Banks, Albemarle and Pamlico Sounds. Later than 1812 (it shows Oregon Inlet, opened 1846). On-picture label: MAP · MID-1800s."),
 ("B12", "Two days out, British ships logged a storm.", "A STORM", False,
  "DRAWN BY US: card, 2 Jan 1813, a severe storm off the Carolina coast, from the logbooks of the British blockading fleet."),
 ("B13", "The Patriot never reached New York.", "NEVER\nREACHED", False,
  "Same Cooke map: Cape Hatteras and Hatteras Inlet. On-picture label: MAP · MID-1800s."),
 ("B14", "Her husband wrote to Burr:", "WROTE\nTO BURR", False,
  "Same Joseph Alston miniature, closer crop."),
 ("B15", "My boy, my wife, gone, both.", "GONE,\nBOTH", False,
  "DRAWN BY US: quote card, Alston's own words, 'My boy - my wife - gone, both!', letter to Aaron Burr of 25 February 1813."),
 ("B16", "Then came the confessions.", "THE\nCONFESSIONS", True,
  "NEWSPAPER: Calhoun Times, 29 January 1880: only the headline 'The Fate of Aaron Burr's Daughter' and an archivist's handwritten note (the body text, which gives the port and date wrongly, is cropped out). Framed."),
 ("B17", "Old sailors later claimed pirates took the ship.", "PIRATES", False,
  "Same 1880 clipping: an old sailor, Benjamin F. Burdick, 'confessed on his death bed' to being one of a 'piratical crew' who overtook the Patriot. A claim never proved. Framed."),
 ("B18", "Burr had rejected the pirate rumors.", "PIRATE\nRUMORS", False,
  "LITHOGRAPH: Aaron Burr around 1834, by J. Vandyke (PD-US-expired). Plain 9:16 crop."),
 ("B19", "Then it got stranger, at Nags Head.", "NAGS\nHEAD", True,
  "Same Cooke map: Nags Head on the Outer Banks. On-picture label: MAP · MID-1800s."),
 ("B20", "In eighteen sixty-nine, a doctor received this portrait.", "1869", False,
  "PAINTING: the Nag's Head Portrait, a Federal-era portrait of an unidentified woman by an unidentified artist (Lewis Walpole Library, Yale; PD-Art). Whole painting, framed at 1.6x (source 396 px)."),
 ("B21", "It came, they said, from a wrecked ship.", "WRECKED\nSHIP", False,
  "Same Cooke map (mid-19th century, later than 1812): Pamlico Sound and the banks south of Nags Head down to Cape Hatteras; a map, not a wreck. On-picture label: MAP · MID-1800s."),
 ("B22", "It was never confirmed as her.", "NEVER\nCONFIRMED", False,
  "Same Nag's Head Portrait (unidentified sitter), head and shoulders, framed at 1.6x: the picture that was never confirmed as her."),
 ("B23", "The Patriot and everyone aboard were never found.", "NEVER\nFOUND", True,
  "The B01 Vanderlyn portrait again, closer on her face (loop back to the opening)."),
]
FACTS = [
 ("Theodosia Burr Alston, only daughter of Aaron Burr, sailed from Georgetown, South Carolina, aboard the schooner Patriot on 31 December 1812, bound for New York to see her father ('This woman sailed from South Carolina and vanished'; 'Georgetown, the last day of eighteen twelve'; 'She was Theodosia, Aaron Burr's daughter'; 'She sailed north to see her father')",
  [WIKI, SCH, MEM + " (vol. 2 p.430: 'I parted with our Theo. near the bar about noon on Thursday, the last of December')"]),
 ("Aaron Burr had been the third vice president of the United States ('He had been vice president')", [VP, WIKI]),
 ("Her ten-year-old son died on 30 June 1812 ('That June, her ten-year-old son died')", [WIKI, SCH, BIO]),
 ("The Patriot was a pilot-boat-built schooner with a reputation for speed that had served as a privateer, and was returning with her guns under deck; her husband Joseph Alston wrote this to Burr on 19 Jan 1813 ('Her ship was the Patriot, a fast schooner'; 'It had been a privateer'; 'Her husband wrote: its guns were under deck')",
  [MEM + " (vol. 2 p.429: 'the privateer Patriot, a pilot-boat-built schooner ... returning home with her guns under deck. Her reputed swiftness')", WIKI, MQ]),
 ("Her route to New York ran up the coast past the Outer Banks and Cape Hatteras ('Her course ran past the Outer Banks')", [GG, WIKI]),
 ("Logbooks of the British blockading fleet record a severe storm off the Carolina coast beginning on the afternoon of 2 January 1813 ('Two days out, British ships logged a storm')", [WIKI, BIO, GG]),
 ("The Patriot never arrived in New York and was never heard from again ('The Patriot never reached New York')", [WIKI, BIO, SCH]),
 ("On 25 February 1813 Joseph Alston wrote to Burr: 'My boy—my wife—gone, both!' ('Her husband wrote to Burr: My boy, my wife, gone, both')",
  [MEM + " (vol. 2 p.431)", ATI]),
 ("Decades later several sailors' 'confessions', some said to be deathbed confessions, claimed pirates had seized the Patriot; none was ever proved ('Then came the confessions'; 'Old sailors later claimed pirates took the ship.)",
  [WIKI, MQ, ECU, "https://commons.wikimedia.org/wiki/File:Newspaper_clipping_about_Theodosia_Burr_Alston_published_January_29,_1880_-_DPLA_-_fe3f20d31130e56d949d9de2ac4337ad.pdf"]),
 ("In his lifetime (he died in 1836) Burr rejected the rumours that pirates had captured her; he said that if she were alive no prison could keep her from her father ('Burr had rejected the pirate rumors')", [WIKI, GG, SCH]),
 ("In 1869 Dr. William G. Pool, treating an elderly woman at Nags Head, North Carolina, was given an oil portrait as payment; she said her first husband had found it on a wrecked ship in the War of 1812 ('Then it got stranger, at Nags Head'; 'In eighteen sixty-nine, a doctor received this portrait'; 'It came, they said, from a wrecked ship')",
  [WIKI, ATI, ECU, GG]),
 ("The Nag's Head Portrait has never been confirmed as Theodosia; Mary Alston Pringle, the one person Pool contacted who had known her, could not recognise it ('It was never confirmed as her')", [WIKI, BIO, GG]),
 ("Neither the Patriot nor anyone aboard was ever found; status checked 2026-12-30, no find reported ('The Patriot and everyone aboard were never found')", [BIO, WIKI, LOC]),
]
FIXED = {"B03": "File:Aaron and Theodosia Burr.jpg"}
src = json.load(open(D / "images_source.json"))
for e in src:
    if e.get("commons_file", "").startswith("File:Cooke"):
        e["note"] = ("crop boxes are in a full-resolution crop of the original (15335x10119) taken at [13577,2795,15335,6189]; "
                     "add x+13577, y+2795 for original pixels. Commons dates the map only as 1818-1947; railroads on it place it mid-19th century.")
    if e.get("commons_file", "").startswith("File:Newspaper"):
        e["note"] = "the Commons file is a one-page PDF; crop boxes are in its embedded scan, extracted losslessly with pdfimages (1818x1206)."
beats = [{"id": i, "vtype": "still", "vo": vo, "cap": cap, "amber": am, "img": i, "picture": pic} for i, vo, cap, am, pic in B]
script = {"title": "Case 10: Theodosia Burr", "subtitle": "Aaron Burr's daughter sailed for New York in 1812 and was never seen again",
  "voice": "Ara", "voice_instructions": VI, "grade": "real public-domain archival images (see images_source)", "concept": "sprint",
  "beats": beats, "facts": [{"claim": c, "sources": s} for c, s in FACTS], "images_source": src,
  "images_note": ("Real public-domain paintings, engravings, a lithograph, a 19th-century map and an 1880 newspaper clipping from Wikimedia Commons (PD-Art, PD-US, PD-US-expired, CC0); "
    "licence read from the Commons API extmetadata (LicenseShortName + templates) on 2026-12-30; no CC-BY/BY-SA. Three beats are code-drawn by us (cstheodosia/drawn/draw.py, own work; "
    "map from public-domain Natural Earth outlines). Processing: plain crop + Lanczos only, no AI, no fill, no colourisation, nothing enlarged past 1.6x; small sources are 'framed' on the "
    "builder's dark ground. Stand-ins said plainly: no picture of the Patriot exists, so B07-B09 show an 1846 lithograph of another pilot-boat schooner; the Cooke map is mid-19th century; "
    "the 1880 clipping (a later retelling) is shown only as its headline and, in B17, the sailor's claim, cropped above its description of how she supposedly died; the Nag's Head Portrait shows an unidentified woman. "
    "Stand-in beats carry small on-picture labels (SIMILAR SCHOONER, 1846; MAP · MID-1800s). No pirate or wrecker is named; the confessions are said to be claims never proved.")}
json.dump(script, open(D / "script.json", "w"), indent=1, ensure_ascii=False)
su = {"out": f"short-su-{NAME}", "concept": "sprint", "tail": 0.12, "kicker": "CASE 10 · THEODOSIA", "frame": "bleed", "voice": "Ara",
      "voice_instructions": VI, "brand": "STILL UNSOLVED", "footer": "archive images · public domain · maps drawn", "beats": []}
for i, vo, cap, am, _ in B:
    b = {"src": NAME, "img": i, "vo": vo, "cap": cap}
    if am: b["amber"] = True
    su["beats"].append(b)
su["beats"].append({"vo": "Still unsolved.", "cap": "STILL\nUNSOLVED", "amber": True})
json.dump(su, open(D.parent / "shorts" / f"su-{NAME}.json", "w"), indent=1, ensure_ascii=False)
open(D / "caption.txt", "w").write(
 "On 31 December 1812, Theodosia Burr Alston, the daughter of former vice president Aaron Burr, sailed from Georgetown, South Carolina, for New York on the schooner Patriot. "
 "The fast pilot-boat schooner had been a privateer and was carrying its guns below deck. "
 "Two days out, ships of the British blockade logged a severe storm off the Carolina coast, and the Patriot never reached New York. "
 "Decades later, sailors' confessions claimed pirates had taken the ship, and in 1869 a doctor at Nags Head was given a portrait said to come from a wreck, but none of it was ever proved. "
 "No trace of the ship or anyone aboard has ever been found. "
 "The images are public-domain portraits of Theodosia, Aaron Burr and her husband Joseph Alston, the Nag's Head Portrait, an 1846 lithograph of a similar schooner, a 19th-century map and an 1880 newspaper; the route map and cards are drawn by us.\n\n"
 "Still unsolved.\n\n#theodosiaburr #aaronburr #1812 #lostatsea #outerbanks #history #unsolved #stillunsolved\n")
open(D / "title.txt", "w").write("Case 10: Theodosia Burr, December 1812. Aaron Burr's daughter sailed for New York and vanished.\n")
words = sum(len(vo.split()) for _, vo, *_ in B) + 2
print("VO words incl end:", words)
nums = {"1812": "TWELVE", "1869": "SIXTY-NINE"}
for i, vo, cap, am, _ in B:
    n = len(vo.split()); lim = 12 if i == "B01" else 8
    vw = set(re.sub(r"[^A-Z0-9' -]", " ", vo.upper()).split())
    miss = [w for w in re.sub(r"[^A-Z0-9' ]", " ", cap.upper()).split() if w not in vw and w not in nums]
    if n > lim or n < 4 or miss: print("CHECK", i, n, miss)
