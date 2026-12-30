#!/usr/bin/env python3
"""csceleste (CASE 08 · MARY CELESTE): writes images916/, images/, script.json, ~/byclaude/video/shorts/su-csceleste.json
and /tmp/csceleste_270.png. Sources in _src/ (Wikimedia Commons, licences read from the Commons API 2026-12-30).
Usage: python3 make.py"""
import sys, math, hashlib, urllib.parse
from pathlib import Path
D = Path(__file__).resolve().parent; sys.path.insert(0, str(D / "tools"))
from sprintlib import *
from PIL import ImageDraw

def up(name):
    n = name.split(":", 1)[1].replace(" ", "_"); h = hashlib.md5(n.encode()).hexdigest()
    return f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{urllib.parse.quote(n)}"
def S(file, commons_file, licence, author, date, orig_size, depicts):
    return dict(file=file, commons_file=commons_file, file_url=up(commons_file), licence=licence, author=author, date=date,
                orig_size=orig_size, depicts=depicts)
OLD = "Public domain (PD-old-100: author died more than 100 years ago)"
SRC = {
 "amazon": S("amazon.jpg", "File:Mary Celeste as Amazon in 1861.jpg", OLD, "Unknown artist (possibly Honoré Pellegrin), Marseille", "November 1861", "1187x900",
   "PAINTING, November 1861, unknown artist in Marseille (possibly Honoré Pellegrin): the brigantine AMAZON under sail entering Marseille, "
   "red ensign flying, caption strip 'Amazon of Parrsboro'. This is the same ship, renamed Mary Celeste in 1868; she was painted eleven years "
   "before 1872 and refitted since, so details differ."),
 "engr": S("engr.jpg", "File:Mary Celeste engraving.jpg", "Public domain (PD-old; engraving 1870-1890, per the Commons file page)",
   "Unknown engraver", "c. 1870-1890", "984x808",
   "ENGRAVING, c. 1870-1890, unknown engraver: a two-masted sailing ship on a rough sea with partly set sails, captioned on Commons as the "
   "Mary Celeste. A period illustration, not a photograph; its exact source is not given on Commons."),
 "briggs": S("briggs.jpg", "File:Benjamin Briggs captain of Mary Celeste.jpg", OLD, "Unknown photographer", "19th century (before 1872)", "334x420",
   "PHOTOGRAPH, before 1872, unknown photographer: Captain Benjamin Spooner Briggs (1835-1872), master of the Mary Celeste."),
 "sarah": S("sarah.jpg", "File:Sarah Briggs wife of Benjamin.JPG", OLD, "Unknown photographer", "19th century (before 1872)", "173x376",
   "PHOTOGRAPH, before 1872, unknown photographer: Sarah Elizabeth Briggs, the captain's wife, standing."),
 "sophia": S("sophia.jpg", "File:Sophia Briggs daughter of Benjamin.JPG", OLD, "Unknown photographer", "c. 1871-72", "189x245",
   "PHOTOGRAPH, c. 1871-72, unknown photographer: Sophia Matilda Briggs, the captain's daughter, as a small child."),
 "richardson": S("richardson.jpg", "File:Albert Richardson first mate Mary Celeste.JPG", OLD, "Unknown photographer", "19th century (before 1872)", "267x440",
   "PHOTOGRAPH, before 1872, unknown photographer: Albert G. Richardson, first mate of the Mary Celeste, one of the seven crew."),
 "desk1": S("desk1.jpg", "File:Lap desk of Captain Benjamin Briggs from the Mary Celeste (PEM M6557) 01.jpg", "CC0 1.0 (Peabody Essex Museum photo, per the Commons file page)",
   "Photo of an object in the Peabody Essex Museum (M6557)", "object: before 1872; photo: modern", "3684x3486",
   "PHOTOGRAPH (modern, museum display): Captain Benjamin Briggs's lap writing desk, recovered from the Mary Celeste in 1872, open in a glass "
   "case at the Peabody Essex Museum with an envelope addressed to Capt Benjamin S. Briggs, letters and small photographs. The desk is the "
   "real one; the museum notes that some of the papers shown with it are reproductions."),
 "desk2": S("desk2.jpg", "File:Lap desk of Captain Benjamin Briggs from the Mary Celeste (PEM M6557) 02.jpg", "CC0 1.0 (Peabody Essex Museum photo, per the Commons file page)",
   "Photo of an object in the Peabody Essex Museum (M6557)", "object: before 1872; photo: modern", "4578x3648",
   "PHOTOGRAPH (modern, museum display), a second view: Captain Briggs's lap writing desk from the Mary Celeste, open in its case at the "
   "Peabody Essex Museum. Some papers displayed with it are reproductions."),
 "cochrane": S("cochrane.jpg", "File:Sir James Cochrane 1841-1877.jpg", "Public domain (PD-old-70)", "Unknown photographer", "19th century", "2223x3040",
   "PHOTOGRAPH, 19th century, unknown photographer: Sir James Cochrane, Chief Justice of Gibraltar, who presided over the 1872-73 Mary "
   "Celeste salvage hearings; seated, white-bearded."),
 "nyt": S("nyt0325.jpg", "File:Mary Celeste NYTimes 1873March25.pdf", "Public domain (PD-US: published 1873)", "The New York Times", "1873-03-25", "PDF page (960 px render)",
   "NEWSPAPER, The New York Times, 25 March 1873: headline 'A MYSTERY OF THE SEA. Fate of the Captain, His Wife, the Mate and Crew of "
   "the Mary Celeste.' Only the headline and subhead are shown (crop); the article body is not."),
 "azores": S("azores.jpg", "File:ISS017-E-5062 - View of the Azores.jpg", "Public domain (PD-NASA)", "NASA (ISS Expedition 17 crew)", "2008", "3032x2008",
   "PHOTOGRAPH, 2008, NASA astronaut photo from the International Space Station: the coast of one of the Azores islands (which island is "
   "not identified on Commons) and open Atlantic with cloud. A modern view, not 1872 and not necessarily Santa Maria."),
 "doyle": S("doyle.jpg", "File:Conan doyle.jpg", "Public domain (PD-old-80)", "Arnold Genthe", "1914", "1403x2238",
   "PHOTOGRAPH, 1914, Arnold Genthe: Arthur Conan Doyle, the author, thirty years after his 1884 Mary Celeste story."),
}

def map_card():
    import shapefile
    NE = Path("/home/exedev/posters/rainpath/cache/ne")
    lon0, lon1, lat0, lat1 = -32.5, -4.0, 29.5, 44.5
    X0, X1, Y0 = 40, 1040, 300; lat_c = math.radians(37)
    kx = (X1 - X0) / ((lon1 - lon0) * math.cos(lat_c)); Y1 = Y0 + (lat1 - lat0) * kx
    def P(lon, lat): return (X0 + (lon - lon0) * math.cos(lat_c) * kx, Y0 + (lat1 - lat) * kx)
    img = ground(); d = ImageDraw.Draw(img)
    s = shapefile.Reader(str(NE / "ne_10m_coastline/ne_10m_coastline.shp"))
    for sh in s.shapes():
        bb = sh.bbox
        if bb[2] < lon0 or bb[0] > lon1 or bb[3] < lat0 or bb[1] > lat1: continue
        pts = sh.points; parts = list(sh.parts) + [len(pts)]
        for i in range(len(parts) - 1):
            seg = [P(x, y) for x, y in pts[parts[i]:parts[i + 1]] if lon0 - 1 <= x <= lon1 + 1 and lat0 - 1 <= y <= lat1 + 1]
            if len(seg) > 1: d.line(seg, fill=(110, 120, 138), width=3)
    mono = F("IBMPlexMono-SemiBold.ttf", 34); small = F("IBMPlexMono-SemiBold.ttf", 28); big = F("Anton-Regular.ttf", 56)
    d.text(P(-7.6, 40.0), "PORTUGAL", font=big, fill=MUTE, anchor="mm")
    d.text(P(-27.5, 39.6), "AZORES", font=mono, fill=MUTE, anchor="mm")
    g = P(-5.35, 36.14); d.ellipse([g[0] - 8, g[1] - 8, g[0] + 8, g[1] + 8], fill=INK)
    d.text((g[0] - 6, g[1] + 16), "GIBRALTAR", font=small, fill=INK, anchor="ra")
    # last log entry 8 am 25 Nov 1872: 37°01'N 25°01'W off Santa Maria; found 4 Dec 1872: 38°20'N 17°15'W (Wikipedia, Mary Celeste)
    L = P(-25.017, 37.017); Fd = P(-17.25, 38.333)
    n = 22
    for i in range(n):
        if i % 2: continue
        a = (L[0] + (Fd[0] - L[0]) * i / n, L[1] + (Fd[1] - L[1]) * i / n)
        b = (L[0] + (Fd[0] - L[0]) * (i + 1) / n, L[1] + (Fd[1] - L[1]) * (i + 1) / n)
        d.line([a, b], fill=MUTE, width=4)
    d.ellipse([L[0] - 12, L[1] - 12, L[0] + 12, L[1] + 12], fill=INK)
    d.text((L[0], L[1] + 24), "LAST LOG ENTRY", font=small, fill=INK, anchor="ma")
    d.text((L[0], L[1] + 58), "25 NOV", font=small, fill=INK, anchor="ma")
    r = 20; d.ellipse([Fd[0] - r, Fd[1] - r, Fd[0] + r, Fd[1] + r], fill=AMBER)
    for rr in (52, 84): d.ellipse([Fd[0] - rr, Fd[1] - rr, Fd[0] + rr, Fd[1] + rr], outline=AMBER, width=5)
    d.text((Fd[0], Fd[1] - 100), "FOUND ADRIFT", font=mono, fill=AMBER, anchor="md")
    d.text((Fd[0], Fd[1] + 96), "4 DEC 1872", font=small, fill=AMBER, anchor="ma")
    d.text(P(-31.8, 43.4), "← FROM NEW YORK", font=small, fill=MUTE, anchor="la")
    d.text((540, 150), "MARY CELESTE · 1872", font=F("IBMPlexMono-SemiBold.ttf", 42), fill=MUTE, anchor="ma")
    d.text((1040, Y1 + 8), "coastline: Natural Earth", font=small, fill=DIM, anchor="ra")
    return img

DRAWN = {
 "map": map_card,
 "boat": lambda: card(["THE SHIP'S ONE LIFEBOAT"], "MISSING", ["A SMALL YAWL, APPARENTLY", "STOWED ACROSS THE MAIN HATCH"]),
 "food": lambda: card(["ON BOARD WHEN FOUND"], "PROVISIONS", ["FOOD AND WATER FOR", "ABOUT SIX MONTHS"]),
 "log": lambda: card(["SHIP'S LOG · LAST ENTRY"], "25 NOV", ["8 AM · OFF SANTA MARIA,", "THE AZORES"]),
}
WIKI = "https://en.wikipedia.org/wiki/Mary_Celeste"
RMG = "https://www.rmg.co.uk/stories/maritime-history/mystery-mary-celeste"
HIST = "https://www.history.com/articles/what-happened-to-the-mary-celeste"
EXW = "https://explorersweb.com/exploration-mysteries-the-mary-celeste/"
IFL = "https://www.iflscience.com/new-experiment-may-have-finally-solved-the-mystery-of-the-mary-celeste"
JEPH = "https://en.wikipedia.org/wiki/J._Habakuk_Jephson%27s_Statement"
NYTF = "https://commons.wikimedia.org/wiki/File:Mary_Celeste_NYTimes_1873March25.pdf"
DESKF = "https://commons.wikimedia.org/wiki/File:Lap_desk_of_Captain_Benjamin_Briggs_from_the_Mary_Celeste_(PEM_M6557)_01.jpg"
COCH = "https://commons.wikimedia.org/wiki/File:Sir_James_Cochrane_1841-1877.jpg"

MAP_META = {"drawn": "csceleste/make.py map_card()", "data": "Natural Earth 10m coastline (public domain); last log position 37°01'N 25°01'W (8 am, 25 Nov 1872) and found position 38°20'N 17°15'W (4 Dec 1872) from " + WIKI,
            "depicts": "CODE-DRAWN MAP (our own graphic): the Azores, Portugal and Gibraltar; a white marker LAST LOG ENTRY 25 NOV off Santa Maria, a dashed line east to an amber marker FOUND ADRIFT 4 DEC 1872 midway between the Azores and Portugal, an arrow FROM NEW YORK. The dashed line joins two positions; her real track between them is unknown."}
BOAT_META = {"drawn": "csceleste/make.py DRAWN['boat'] (sprintlib.card)", "data": "The ship's single lifeboat, a small yawl apparently stowed across the main hatch, was missing — " + WIKI + " ; " + RMG,
             "depicts": "CODE-DRAWN CARD (our own graphic): header THE SHIP'S ONE LIFEBOAT, big amber MISSING, below A SMALL YAWL, APPARENTLY STOWED ACROSS THE MAIN HATCH."}
LOG_META = {"drawn": "csceleste/make.py DRAWN['log'] (sprintlib.card)", "data": "Final log entry 8 am, 25 November 1872, off Santa Maria Island in the Azores, nine days before she was found — " + WIKI + " ; " + RMG,
            "depicts": "CODE-DRAWN CARD (our own graphic): header SHIP'S LOG · LAST ENTRY, big amber 25 NOV, below 8 AM · OFF SANTA MARIA, THE AZORES. A card, not a facsimile of the log."}

def B(i, vo, cap, pic, note="", amber=False, dm=None, label=None):
    return {"id": f"B{i:02d}", "vo": vo, "cap": cap, "pic": pic, "note": note, "amber": amber, "drawn_meta": dm, "label": label}
FOOD_META = {"drawn": "csceleste/make.py DRAWN['food'] (sprintlib.card)", "data": "Amply provisioned when found; about six months' food and water — " + WIKI + " ; " + HIST + " ; " + EXW,
             "depicts": "CODE-DRAWN CARD (our own graphic): header ON BOARD WHEN FOUND, big amber PROVISIONS, below FOOD AND WATER FOR ABOUT SIX MONTHS."}
PAINT = "PAINTED 1861 · AS AMAZON"
BEND = "framed at 2.5x, plain Lanczos (BENT past 1.6x: the only portrait is a tiny scan)"
BEATS = [
 B(1, "This ship was found at sea with no one aboard.", "NO ONE\nABOARD", ("framed", "amazon", [180, 80, 1110, 700], 1.6), "crop: the whole ship, sails to hull, framed at 1.08x", True, label=PAINT),
 B(2, "December eighteen seventy-two, between the Azores and Portugal.", "DECEMBER\n1872", ("drawn", "map"), dm=MAP_META),
 B(3, "She was the Mary Celeste.", "MARY\nCELESTE", ("framed", "amazon", [0, 230, 720, 800], 1.6), "crop: the stern half, the red ensign and the open water, framed at 1.39x", label=PAINT),
 B(4, "Captain Benjamin Briggs sailed from New York.", "CAPTAIN\nBRIGGS", ("framed", "briggs", [0, 0, 334, 420], 2.5), BEND),
 B(5, "His wife Sarah came,", "SARAH", ("framed", "sarah", [0, 0, 173, 376], 2.5), BEND),
 B(6, "and their two-year-old, Sophia.", "SOPHIA", ("framed", "sophia", [0, 0, 189, 245], 2.5), BEND),
 B(7, "Seven crew. Ten people in all.", "TEN\nPEOPLE", ("framed", "richardson", [0, 0, 267, 440], 2.5), BEND + "; the first mate, standing for the crew"),
 B(8, "In the hold: seventeen hundred barrels of alcohol.", "1,700\nBARRELS", ("framed", "amazon", [200, 300, 1110, 700], 1.6), "crop: the hull, deck and lower sails, framed at 1.10x", label=PAINT),
 B(9, "Weeks later, a ship found her drifting.", "DRIFTING", ("framed", "engr", [0, 0, 984, 808], 1.6), "whole engraving (partly set sails, rough sea), framed at 1.02x"),
 B(10, "Nobody on deck. Two men rowed over.", "ROWED\nOVER", ("framed", "engr", [380, 300, 984, 700], 1.6), "crop: the deck rail and mainmast, framed at 1.6x"),
 B(12, "But the ship was deserted.", "DESERTED", ("framed", "engr", [0, 300, 520, 740], 1.6), "crop: the bow, headsails and sea, framed at 1.6x", True),
 B(13, "Belongings were left behind,", "LEFT\nBEHIND", ("framed", "desk2", [2350, 1980, 3550, 2900], 1.6), "crop: the desk's wooden rim, brass hinge and green writing surface only, no papers, framed at 0.83x"),
 B(14, "even the captain's writing desk.", "WRITING\nDESK", ("bleed", "desk1", [900, 0, 2944, 3634]), "crop: the whole open desk in its museum case (some papers shown are reproductions)", label="HIS DESK · MUSEUM DISPLAY"),
 B(15, "Food and water were plentiful.", "PLENTIFUL", ("drawn", "food"), dm=FOOD_META),
 B(16, "Also gone: the ship's only lifeboat.", "THE\nLIFEBOAT", ("drawn", "boat"), amber=True, dm=BOAT_META),
 B(17, "The last log entry was nine days old.", "NINE\nDAYS", ("drawn", "log"), dm=LOG_META),
 B(18, "It placed her off the Azores,", "THE AZORES", ("bleed", "azores", [480, 0, 1196, 1272]), "crop: an Azores island's coast and the sea below"),
 B(19, "hundreds of miles from where she was found.", "HUNDREDS\nOF MILES", ("bleed", "azores", [1204, 0, 1920, 1272]), "crop: open sea and cloud beside the island"),
 B(20, "A Gibraltar court looked for foul play.", "GIBRALTAR", ("bleed", "cochrane", [0, 0, 1920, 2626]), "crop: the chief justice seated, full figure"),
 B(21, "It found no convincing proof.", "NO\nPROOF", ("bleed", "cochrane", [520, 80, 1240, 1360]), "crop: the face"),
 B(22, "Newspapers called it a mystery of the sea.", "MYSTERY\nOF THE SEA", ("framed", "nyt", [120, 35, 845, 110], 1.6), "crop: the headline only, framed at 1.38x"),
 B(23, "Conan Doyle later wrote a story about it.", "CONAN\nDOYLE", ("bleed", "doyle", [72, 0, 1331, 2238]), "crop: head and shoulders"),
 B(24, "The lifeboat and all ten were never found.", "NEVER\nFOUND", ("framed", "amazon", [600, 80, 1150, 720], 1.6), "crop: the foremast's square sails, the bow and the sea ahead, framed at 1.6x", True, label=PAINT),
]
BEATS = [dict(b, id=f"B{i + 1:02d}") for i, b in enumerate(BEATS)]     # renumber after the 2026-12-30 fix pass dropped a beat
FACTS = [
 {"claim": "The Mary Celeste, an American-registered brigantine, was found adrift and deserted in the Atlantic off the Azores on 4 December 1872, at 38°20'N 17°15'W, midway between the Azores and mainland Portugal ('This ship was found at sea with no one aboard', 'December eighteen seventy-two, between the Azores and Portugal.')", "sources": [WIKI, RMG, HIST]},
 {"claim": "B01/B03/B08/B24 picture (labelled PAINTED 1861 · AS AMAZON): the 1861 painting shows the ship as Amazon, the same vessel renamed Mary Celeste in 1868 ('This ship')", "sources": [WIKI, "https://commons.wikimedia.org/wiki/File:Mary_Celeste_as_Amazon_in_1861.jpg"]},
 {"claim": "Captain Benjamin Briggs sailed from New York (left Pier 50 on 5 November, put to sea 7 November 1872) bound for Genoa ('Captain Benjamin Briggs sailed from New York')", "sources": [WIKI, RMG, HIST]},
 {"claim": "Aboard were Briggs, his wife Sarah, their two-year-old daughter Sophia Matilda and seven crew: ten people ('His wife Sarah came, and their two-year-old, Sophia. Seven crew. Ten people in all.')", "sources": [WIKI, RMG, IFL]},
 {"claim": "The cargo was 1,701 barrels of (denatured) alcohol ('seventeen hundred barrels of alcohol')", "sources": [WIKI, RMG]},
 {"claim": "About four weeks after sailing, the brigantine Dei Gratia sighted her heading unsteadily, discovered adrift ('Weeks later, a ship found her drifting')", "sources": [WIKI, RMG, EXW]},
 {"claim": "Captain Morehouse could see nobody on deck and sent first mate Oliver Deveau and second mate John Wright over in a ship's boat ('Nobody on deck. Two men rowed over.')", "sources": [WIKI, EXW]},
 {"claim": "No one was aboard: deserted, though cargo and provisions were still there ('But the ship was deserted')", "sources": [WIKI, RMG, HIST]},
 {"claim": "The captain's and crew's personal belongings were left aboard (Wikipedia: 'undisturbed'; Deveau found personal items scattered in Briggs's cabin) ('Belongings were left behind')", "sources": [WIKI, HIST]},
 {"claim": "Captain Briggs's lap writing desk was recovered from the ship and is held by the Peabody Essex Museum ('even the captain's writing desk')", "sources": [DESKF, WIKI]},
 {"claim": "The ship was amply provisioned: food and water aboard for about six months ('Food and water were plentiful')", "sources": [WIKI, HIST, EXW]},
 {"claim": "The ship's single lifeboat, a small yawl apparently stowed across the main hatch, was missing; the captain's navigational instruments and most ship's papers were also gone ('Also gone: the ship's only lifeboat')", "sources": [WIKI, RMG, HIST]},
 {"claim": "The final log entry was dated 8 am, 25 November, nine days before she was found ('The last log entry was nine days old')", "sources": [WIKI, RMG]},
 {"claim": "That entry placed her off Santa Maria Island in the Azores, nearly 400 nautical miles from where Dei Gratia found her ('It placed her off the Azores, hundreds of miles from where she was found')", "sources": [WIKI, RMG]},
 {"claim": "Salvage hearings in Gibraltar, presided over by Chief Justice Sir James Cochrane, considered foul play (mutiny, piracy, fraud); no convincing evidence supported those theories ('A Gibraltar court looked for foul play. It found no convincing proof.')", "sources": [WIKI, HIST, RMG]},
 {"claim": "Newspapers ran it as a mystery: The New York Times, 25 March 1873, 'A Mystery of the Sea' ('Newspapers called it a mystery of the sea')", "sources": [NYTF, WIKI]},
 {"claim": "Arthur Conan Doyle wrote 'J. Habakuk Jephson's Statement' (Cornhill Magazine, January 1884), a story based on the case ('Conan Doyle later wrote a story about it')", "sources": [WIKI, JEPH, RMG]},
 {"claim": "The lifeboat and the ten people were never found; what happened has never been established (2026 IFLScience on a new experiment still calls their fate unknown) ('The lifeboat and all ten were never found', 'Still unsolved.')", "sources": [RMG, IFL, WIKI]},
]
NOTE = ("Real public-domain / CC0 images from Wikimedia Commons (licences read from the Commons API 2026-12-30): the 1861 painting of the "
        "ship as Amazon, a c. 1870-90 engraving captioned as the Mary Celeste, period photographs of Captain Briggs, Sarah Briggs, Sophia "
        "Briggs and first mate Albert Richardson, the captain's lap desk at the Peabody Essex Museum (CC0; some papers shown are reproductions), "
        "Sir James Cochrane, The New York Times of 25 March 1873 (headline only), a 2008 NASA photo of an Azores island and Arnold Genthe's 1914 "
        "photo of Conan Doyle. 12 source files cropped (plain crop + Lanczos) into 19 beats; 4 code-drawn beats (a Natural Earth map and three "
        "cards). The four beats from the 1861 painting carry a burned-in 'PAINTED 1861 · AS AMAZON' label, the desk beat 'HIS DESK · MUSEUM DISPLAY'. The four portraits are enlarged 2.5x (plain Lanczos, bent past 1.6x because the scans are tiny); everything else <=1.6x.")

if __name__ == "__main__":
    build(D, "csceleste", SRC, BEATS, DRAWN, FACTS, "The Mary Celeste", "The Atlantic off the Azores · 4 December 1872",
          "CASE 08 · MARY CELESTE", "archive images · public domain · maps drawn", NOTE)
