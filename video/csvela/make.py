#!/usr/bin/env python3
"""csvela (CASE 07 · THE VELA FLASH): writes images916/, images/, script.json, ~/byclaude/video/shorts/su-csvela.json
and /tmp/csvela_270.png. Sources in _src/ (Wikimedia Commons, licences read from the Commons API 2026-12-30).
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
DOE = "Public domain (PD-USGov-DOE; U.S. Department of Energy Flickr, Commons category PD US DOE)"
SRC = {
 "v927": S("v927.jpg", "File:HD.6D.927 (10405785575).jpg", DOE, "U.S. Department of Energy (historical photo)", "c. 1967", "2502x3200",
   "PHOTOGRAPH, c. 1967, U.S. Department of Energy (historical collection): an Advanced Vela nuclear detection satellite built by TRW, "
   "one of the pair launched in 1967, on its stand in a hangar with two TRW technicians and the launch fairing beside it. The same "
   "Advanced Vela design as satellite 6911 (launched 1969) that recorded the 1979 flash, but NOT that satellite and NOT 1979."),
 "v929": S("v929.jpg", "File:HD.6D.929 (10405786955).jpg", DOE, "U.S. Department of Energy (historical collection)", "c. 1964", "3200x2527",
   "DRAWING (artist's conception), c. 1964, U.S. Department of Energy collection: two early Vela satellites separating from each other in "
   "space, Earth and the Sun's disc behind, drawn in high-contrast negative style. An illustration of an earlier generation, not a photograph "
   "and not the 1979 satellite."),
 "v931": S("v931.jpg", "File:HD.6D.931 (10405827416).jpg", DOE, "U.S. Department of Energy (historical collection)", "1963", "1979x3200",
   "PHOTOGRAPH, 1963, U.S. Department of Energy collection: the first pair of Vela nuclear burst detection satellites stacked one on top of "
   "the other on a test stand before their October 1963 launch. First generation, not the 1979 satellite."),
 "v265": S("v265.jpg", "File:HD.6D.265 (10824400184).jpg", DOE, "U.S. Department of Energy (historical collection)", "1960s", "2547x3200",
   "PHOTOGRAPH, 1960s, U.S. Department of Energy collection: two technicians testing a stacked pair of Vela satellites (stress and strain "
   "test with a duplicate vehicle on top). An early Vela pair, not the 1979 satellite."),
 "v268": S("v268.jpg", "File:HD.6D.268 (10824625493).jpg", DOE, "U.S. Department of Energy (historical collection)", "1960s", "2547x3200",
   "PHOTOGRAPH, 1960s, U.S. Department of Energy collection: a technician leaning in over the open frame and solar panels of a Vela "
   "satellite during assembly (AEC/DOD nuclear detection programme). Not the 1979 satellite."),
 "v267": S("v267.jpg", "File:HD.6D.267 (10824623453).jpg", DOE, "U.S. Department of Energy (historical collection)", "1960s", "3200x2564",
   "PHOTOGRAPH, 1960s, U.S. Department of Energy collection: two technicians working on the open frame of a Vela satellite, its "
   "instruments visible inside (Sandia logic systems, Los Alamos detectors). Not the 1979 satellite."),
 "smc10": S("smc10.jpeg", "File:SMC Receives Northrop Grumman Vela Satellite Model (6639910).jpeg",
   "Public domain (PD-USGov-Military-Space Force; U.S. Space Force photo)", "U.S. Space Force photo by Van Ha", "2021-05-04", "5317x3889",
   "PHOTOGRAPH, 4 May 2021, U.S. Space Force (Van Ha): a full-scale MODEL of a Vela satellite being unveiled at Los Angeles Air Force "
   "Base; the crop shows only the model's solar-cell panels and fittings, no people. A modern model, not a flown satellite."),
 "dflash": S("dflash.png", "File:Vela Double Flash 22 Sep 1979.png", "Public domain (PD-USGov; U.S. Government record)",
   "United States Government", "1979-09-22 (record of that date)", "576x562",
   "DOCUMENT (instrument plot), U.S. Government: the light patterns recorded by the pair of bhangmeter sensors on Vela satellite 6911 on "
   "22 September 1979, two curves of amplitude against time in milliseconds, each with two humps, marked '22 SEP 79' and '6911'. "
   "The actual 1979 record, a photocopy-quality scan."),
 "tumbler": S("tumbler.jpg", "File:Tumbler Snapper rope tricks.jpg", "Public domain (PD-USGov-Military-Air Force)",
   "U.S. Air Force 1352nd Photographic Group, Lookout Mountain Station", "1952", "922x852",
   "PHOTOGRAPH (Rapatronic camera), 1952, U.S. Air Force: the fireball of a U.S. 'Tumbler-Snapper' tower test in Nevada less than a "
   "millisecond after detonation, with 'rope trick' spikes below. An example of a nuclear fireball's first instants, NOT the 1979 event."),
 "asc": S("asc.jpg", "File:Ascension ISS006.jpg", "Public domain (PD-NASA)", "NASA (ISS Expedition 6 crew)", "2003", "2000x1500",
   "PHOTOGRAPH, 2002-03, NASA astronaut photo from the International Space Station: Ascension Island in the South Atlantic, seen from "
   "orbit. A modern view of the island, not 1979."),
 "pei": S("pei.jpg", "File:Prince Edward Islands, EO-1 ALI satellite image, 5 May 2009.jpg", "Public domain (PD-NASA; NASA Earth Observatory)",
   "NASA Earth Observatory image by Jesse Allen, EO-1 ALI data", "2009-05-05", "5000x5000",
   "SATELLITE IMAGE, 5 May 2009, NASA EO-1: the Prince Edward Islands in the southern Indian Ocean, small Prince Edward Island at the top "
   "and larger Marion Island below, under streaks of cloud. A 2009 view of the islands, not 1979."),
 "carter": S("carter.jpg", "File:JimmyCarterPortrait2.jpg", "Public domain (PD-USGov; U.S. Navy Naval Photographic Center)",
   "U.S. Department of Defense, Department of the Navy, Naval Photographic Center", "1977", "1650x2027",
   "PHOTOGRAPH, 1977, official presidential portrait of Jimmy Carter, President of the United States 1977-81, before a flag. "
   "A portrait, not taken during the Vela events."),
}

def map_card(zoom=False):
    import shapefile
    NE = Path("/home/exedev/posters/rainpath/cache/ne")
    lon0, lon1, lat0, lat1 = (-25.0, 65.0, -72.0, 6.0) if not zoom else (14.0, 62.0, -58.0, -30.0)
    X0, X1, Y0 = 40, 1040, (170 if not zoom else 300); lat_c = math.radians(-33 if not zoom else -47)
    kx = (X1 - X0) / ((lon1 - lon0) * math.cos(lat_c)); Y1 = Y0 + (lat1 - lat0) * kx
    def P(lon, lat): return (X0 + (lon - lon0) * math.cos(lat_c) * kx, Y0 + (lat1 - lat) * kx)
    img = ground(); d = ImageDraw.Draw(img)
    s = shapefile.Reader(str(NE / "ne_10m_coastline/ne_10m_coastline.shp"))
    for sh in s.shapes():
        bb = sh.bbox
        if bb[2] < lon0 or bb[0] > lon1 or bb[3] < lat0 or bb[1] > lat1: continue
        pts = sh.points; parts = list(sh.parts) + [len(pts)]
        for i in range(len(parts) - 1):
            seg = [P(x, y) for x, y in pts[parts[i]:parts[i + 1]] if lon0 - 2 <= x <= lon1 + 2 and lat0 - 2 <= y <= lat1 + 2]
            if len(seg) > 1: d.line(seg, fill=(110, 120, 138), width=3)
    mono = F("IBMPlexMono-SemiBold.ttf", 38); small = F("IBMPlexMono-SemiBold.ttf", 30)
    big = F("Anton-Regular.ttf", 64)
    if not zoom:
        d.text(P(22, -2), "AFRICA", font=big, fill=MUTE, anchor="mm")
        d.text(P(22, -69.0), "ANTARCTICA", font=big, fill=MUTE, anchor="mm")
    else:
        d.text(P(24.0, -36.2), "SOUTH AFRICA", font=small, fill=MUTE, anchor="ma")
    # Wikipedia / Vela report location of the flash: about 47 S, 40 E (uncertain; the satellite could only place it within ~3,000 miles)
    f = P(40.0, -47.0); r = 14
    d.ellipse([f[0] - r, f[1] - r, f[0] + r, f[1] + r], fill=AMBER)
    rr = 95 if not zoom else 150      # a loose dashed ring: the place is an estimate, not a measurement
    for k in range(0, 360, 20):
        d.arc([f[0] - rr, f[1] - rr, f[0] + rr, f[1] + rr], k, k + 10, fill=AMBER, width=5)
    d.text((f[0], f[1] - rr - 18), "POSSIBLE SITE", font=mono, fill=AMBER, anchor="md")
    d.text((f[0], f[1] + rr + 14), "NEAR 47°S 40°E", font=small, fill=AMBER, anchor="ma")
    if zoom:
        pe = P(37.7, -46.9); d.ellipse([pe[0] - 9, pe[1] - 9, pe[0] + 9, pe[1] + 9], fill=INK)
        lx = f[0] - rr - 24; d.line([(lx + 8, pe[1]), (pe[0] - 12, pe[1])], fill=INK, width=2)
        d.text((lx, pe[1]), "PRINCE EDWARD IS.", font=small, fill=INK, anchor="rm")
    # Prince Edward Islands (46.9 S, 37.7 E) and Ascension Island (7.9 S, 14.4 W), small markers
    if not zoom:
        a = P(-14.4, -7.9); d.ellipse([a[0] - 9, a[1] - 9, a[0] + 9, a[1] + 9], fill=INK)
        d.text((a[0], a[1] + 18), "ASCENSION I.", font=small, fill=INK, anchor="ma")
    d.text((540, 92 if not zoom else 160), "22 SEPTEMBER 1979 · 00:53 UTC", font=F("IBMPlexMono-SemiBold.ttf", 40), fill=MUTE, anchor="ma")
    d.text((1040, Y1 + 8), "coastline: Natural Earth", font=small, fill=DIM, anchor="ra")
    return img

DRAWN = {
 "map": map_card,
 "map2": lambda: map_card(zoom=True),
 "quote": lambda: card(["PANEL FOR THE PRESIDENT'S", "SCIENCE OFFICE · 1980"], "PROBABLY NOT", ["\"...FROM A NUCLEAR", "EXPLOSION\""]),
}
WIKI = "https://en.wikipedia.org/wiki/Vela_incident"
WIKIV = "https://en.wikipedia.org/wiki/Vela_(satellite)"
NSA = "https://nsarchive.gwu.edu/briefing-book/nuclear-vault/2016-12-06/vela-incident-south-atlantic-mystery-flash-september-1979-raised-questions-about-nuclear-test"
BAS = "https://thebulletin.org/2019/09/double-flash-vela-incident/"
SGS = "https://scienceandglobalsecurity.org/archive/2017/11/the_22_september_1979_vela_inc.html"
EXW = "https://explorersweb.com/exploration-mysteries-the-vela-incident/"
WC = "https://digitalarchive.wilsoncenter.org/document/116758"
BHANG = "https://en.wikipedia.org/wiki/Bhangmeter"
FLASHFILE = "https://commons.wikimedia.org/wiki/File:Vela_Double_Flash_22_Sep_1979.png"
DOEF = "https://commons.wikimedia.org/wiki/File:HD.6D.931_(10405827416).jpg"

MAP_META = {"drawn": "csvela/make.py map_card()", "data": "Natural Earth 10m coastline (public domain, naturalearthdata.com); flash location about 47°S 40°E and time 00:53 UTC from " + WIKI + " (the satellite could only place it within about 3,000 miles: " + WIKIV + ")",
            "depicts": "CODE-DRAWN MAP (our own graphic): the South Atlantic and southern Indian Ocean between Africa and Antarctica, an amber marker at about 47°S 40°E labelled POSSIBLE SITE / NEAR 47°S 40°E (dot in a dashed ring), a small marker for Ascension Island, header 22 SEPTEMBER 1979 · 00:53 UTC. An inferred, unconfirmed position: the satellite optics could only place the flash within an area thousands of km across."}
MAP2_META = {"drawn": "csvela/make.py map_card(zoom=True)", "data": MAP_META["data"] + " ; Prince Edward Islands 46.9°S 37.7°E ; https://scienceandglobalsecurity.org/archive/sgs25wright.pdf",
             "depicts": "CODE-DRAWN MAP (our own graphic), closer view: the southern tip of Africa, the Prince Edward Islands marked, an amber dot in a dashed ring labelled POSSIBLE SITE / NEAR 47°S 40°E. An inferred, unconfirmed position, not a confirmed test site."}
QUOTE_META = {"drawn": "csvela/make.py DRAWN['quote'] (sprintlib.card)", "data": "1980 Ad Hoc Panel (Ruina panel) report, convened by the Office of Science and Technology Policy: 'the September 22 signal was probably not from a nuclear explosion' — " + WIKI + " ; " + BAS,
              "depicts": "CODE-DRAWN CARD (our own graphic): header PANEL FOR THE PRESIDENT'S SCIENCE OFFICE · 1980, big amber PROBABLY NOT, below \"...FROM A NUCLEAR EXPLOSION\" (the report's words). A card, not a document facsimile."}

def B(i, vo, cap, pic, note="", amber=False, dm=None, label=None):
    return {"id": f"B{i:02d}", "vo": vo, "cap": cap, "pic": pic, "note": note, "amber": amber, "drawn_meta": dm, "label": label}
BEATS = [
 B(1, "A satellite like this saw a flash that looked nuclear.", "LOOKED\nNUCLEAR", ("bleed", "v927", [486, 450, 1666, 2548]), "crop: the whole satellite, top to stand, a technician's arm at left", True),
 B(2, "September twenty-second, nineteen seventy-nine. Somewhere off southern Africa.", "SEPTEMBER 22\n1979", ("drawn", "map"), dm=MAP_META),
 B(3, "Velas were launched in pairs.", "IN PAIRS", ("bleed", "v929", [650, 0, 2071, 2527]), "crop: the two drawn satellites drifting apart"),
 B(4, "They watched for banned nuclear tests.", "NUCLEAR\nTESTS", ("bleed", "v931", [290, 50, 1690, 2539]), "crop: the upper satellite of the stacked pair"),
 B(5, "A nuclear blast in the air flashes twice.", "FLASHES\nTWICE", ("framed", "tumbler", [0, 0, 922, 852], 1.17), "whole photograph, framed on the dark ground at 1.17x", label="1952 TEST · NOT 1979"),
 B(6, "One sharp flash, then a slower glow.", "SLOWER\nGLOW", ("framed", "tumbler", [140, 20, 740, 700], 1.6), "tighter: the fireball alone, framed at 1.6x", label="1952 TEST · NOT 1979"),
 B(7, "That night, the satellite's two sensors recorded this.", "TWO\nSENSORS", ("framed", "dflash", [0, 0, 576, 562], 1.6), "whole plot, both sensors' curves, framed at 1.6x"),
 B(8, "The Velas had seen forty-one double flashes before.", "41", ("bleed", "v265", [900, 0, 2547, 2928]), "crop: the stacked satellites under test"),
 B(9, "Every one had been a nuclear test.", "NUCLEAR\nTEST", ("bleed", "v268", [0, 0, 1700, 3022]), "crop: solar panels and the open frame, the technician at right"),
 B(10, "But no country announced a test.", "NO COUNTRY", ("bleed", "smc10", [1100, 1250, 1890, 2654]), "crop: the model's panels and a fitting only, no people", True),
 B(11, "Hydrophones near Ascension Island picked up signals.", "ASCENSION\nISLAND", ("bleed", "asc", [400, 0, 1210, 1440]), "crop: the island's western half and its coast"),
 B(12, "Navy scientists traced them", "NAVY\nSCIENTISTS", ("framed", "pei", [0, 0, 3840, 3840]), "whole image, framed: both islands"),
 B(13, "to near the Prince Edward Islands.", "PRINCE EDWARD\nISLANDS", ("bleed", "pei", [600, 1700, 1800, 3840]), "crop: Marion Island, the larger of the two"),
 B(14, "Then came the doubts.", "DOUBTS", ("bleed", "carter", [260, 0, 1400, 2027]), "crop: head and shoulders", True),
 B(15, "Carter's science adviser called in a panel.", "A PANEL", ("bleed", "carter", [450, 100, 1200, 1433]), "crop: the face"),
 B(16, "In nineteen eighty, it reported: probably not nuclear.", "PROBABLY\nNOT", ("drawn", "quote"), dm=QUOTE_META),
 B(17, "Maybe a tiny meteoroid had hit the satellite.", "METEOROID", ("bleed", "v267", [1050, 0, 2492, 2564]), "crop: the open satellite frame and instruments"),
 B(18, "The satellite was ten years old.", "TEN YEARS\nOLD", ("bleed", "v927", [870, 1250, 1720, 2761]), "crop: the satellite's body with the TRW label (same design as 6911, photographed 1967)"),
 B(19, "But others in government believed it was nuclear.", "BELIEVED\nNUCLEAR", ("framed", "dflash", [40, 225, 576, 562], 1.6), "crop: the second sensor's curve, framed at 1.6x", True),
 B(20, "Many experts now think it was a test.", "A TEST", ("drawn", "map2"), dm=MAP2_META),
 B(21, "No country has ever claimed it.", "NEVER\nCLAIMED", ("bleed", "v931", [400, 1300, 1469, 3200]), "crop: the lower satellite of the stacked pair and its stand legs"),
 B(22, "Officially, what made it was never confirmed.", "NEVER\nCONFIRMED", ("framed", "dflash", [40, 0, 576, 200], 1.6), "crop: the first sensor's curve, framed at 1.6x", True),
]
FACTS = [
 {"claim": "On 22 September 1979 (00:53 UTC) the U.S. Vela satellite 6911 (Vela 5B) recorded a double flash of light; such a double flash is the signature of an atmospheric nuclear explosion ('A satellite like this saw a flash that looked nuclear', 'September twenty-second, nineteen seventy-nine', 'That night')", "sources": [WIKI, NSA, SGS, BAS]},
 {"claim": "B01/B18 picture: the satellite shown is an Advanced Vela photographed c. 1967; Vela 5B/6911 (launched 23 May 1969) was of the same Advanced Vela design ('A satellite like this')", "sources": [WIKIV, "https://commons.wikimedia.org/wiki/File:HD.6D.927_(10405785575).jpg"]},
 {"claim": "The flash was located in the far southern Indian Ocean / South Atlantic, roughly midway between Africa and Antarctica, at about 47°S 40°E ('Somewhere off southern Africa'; the optics could only place it within an area thousands of km across)", "sources": [WIKI, BAS, "https://scienceandglobalsecurity.org/archive/sgs25wright.pdf"]},
 {"claim": "Vela satellites were launched in pairs ('Velas were launched in pairs')", "sources": [WIKIV, DOEF]},
 {"claim": "The Velas were built to detect nuclear explosions banned by the 1963 Partial Test Ban Treaty ('They watched for banned nuclear tests')", "sources": [WIKIV, BAS, WIKI]},
 {"claim": "An atmospheric nuclear explosion produces a double flash: a short, intense first flash (about a millisecond) followed by a longer, slower second emission ('A nuclear blast in the air flashes twice', 'One sharp flash, then a slower glow')", "sources": [BHANG, WIKIV]},
 {"claim": "Vela 6911 carried two bhangmeter (optical) sensors, and both recorded the double flash; the B07/B19/B22 picture is that record ('the satellite's two sensors recorded this')", "sources": [WIKI, SGS, FLASHFILE]},
 {"claim": "The Vela satellites had detected 41 earlier double flashes, all caused by (confirmed) nuclear tests ('The Velas had seen forty-one double flashes before', 'Every one had been a nuclear test')", "sources": [BAS, WIKI]},
 {"claim": "No country announced or claimed a test ('But no country announced a test', 'No country has ever claimed it')", "sources": [EXW, WIKI, BAS]},
 {"claim": "Three MILS hydrophones at Ascension Island recorded acoustic signals matching the time and estimated place of the flash ('Hydrophones near Ascension Island picked up signals')", "sources": [WIKI, WC]},
 {"claim": "The Naval Research Laboratory analysed the hydroacoustic data and placed the source near the Prince Edward Islands ('Navy scientists traced them to near the Prince Edward Islands'; a source area, not the islands themselves)", "sources": [NSA, WIKI, WC]},
 {"claim": "The panel was commissioned by Frank Press, President Carter's science adviser and head of the Office of Science and Technology Policy, and chaired by Jack Ruina ('Carter's science adviser called in a panel')", "sources": [WIKI, NSA]},
 {"claim": "Reporting in 1980 (May-July), the panel judged the signal 'probably not from a nuclear explosion' ('In nineteen eighty, it reported: probably not nuclear')", "sources": [WIKI, BAS, NSA]},
 {"claim": "The panel's leading alternative was a small meteoroid striking the satellite (NSA summary also gives sunlight reflected from a meteoroid or debris) ('Maybe a tiny meteoroid had hit the satellite')", "sources": [BAS, SGS, WIKI]},
 {"claim": "Vela 6911 was about ten years old (launched May 1969), past its design life ('The satellite was ten years old')", "sources": [NSA, WIKIV]},
 {"claim": "Others inside the U.S. government believed it was nuclear: the Naval Research Laboratory, a DIA vice director (Jack Varona: 'the weight of the evidence pointed towards a nuclear event'), Los Alamos scientists, and an October 1979 CIA-sponsored panel ('But others in government believed it was nuclear')", "sources": [NSA, WIKI]},
 {"claim": "Many experts now think it was a nuclear test: 2017 Science & Global Security study (meteoroid much less likely; consistent with a nuclear explosion), 2018 study, and historians' view of a consensus ('Many experts now think it was a test')", "sources": [SGS, WIKI, BAS]},
 {"claim": "The U.S. government has never officially confirmed what caused the flash; the debate remains open; no 2024-26 official confirmation found in a search on 2026-12-30 ('Officially, what made it was never confirmed', 'Still unsolved.')", "sources": [NSA, WIKI, EXW]},
]
NOTE = ("Real public-domain images from Wikimedia Commons (licences read from the Commons API 2026-12-30): U.S. Department of Energy "
        "historical photos of Vela satellites (1963-67; none is satellite 6911 itself), the actual 22 Sep 1979 Vela 6911 sensor record, "
        "a 1952 U.S. Air Force Rapatronic photo of a test fireball (an example, not the 1979 event), a 2021 U.S. Space Force photo of a "
        "Vela model, NASA images of Ascension Island (2003) and the Prince Edward Islands (2009), and Carter's 1977 official portrait. "
        "12 source files cropped (plain crop + Lanczos) into 19 beats; 6 beats are framed on the dark ground (small sources, <=1.6x); "
        "3 code-drawn beats (two Natural Earth maps marking a POSSIBLE SITE, and a quote card). The two 1952 fireball beats carry a burned-in '1952 TEST · NOT 1979' label. No image is upscaled past 1.6x.")

if __name__ == "__main__":
    build(D, "csvela", SRC, BEATS, DRAWN, FACTS, "The Vela Flash", "South Atlantic / southern Indian Ocean · 22 September 1979",
          "CASE 07 · VELA FLASH", "archive images · public domain · maps drawn", NOTE)
