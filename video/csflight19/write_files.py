#!/usr/bin/env python3
"""csflight19: write script.json + ~/byclaude/video/shorts/su-csflight19.json from the beat list, facts and image sources."""
import json, sys
from pathlib import Path
D = Path(__file__).parent; SH = Path.home() / "byclaude/video/shorts"
sys.path.insert(0, str(D))
WIKI = "https://en.wikipedia.org/wiki/Flight_19"
SPOK = "https://www.spokesman.com/further-review/flight-19-bermuda-triangle"
HHIT = "https://www.historyhit.com/the-mysterious-disappearance-of-flight-19/"
AERO = "https://aerocorner.com/blog/flight-19-disappearance/"
HIST = "https://www.history.com/articles/the-mysterious-disappearance-of-flight-19"
NASFL = "https://www.nasflmuseum.com/flight-19.html"
CHART = "https://commons.wikimedia.org/wiki/File:Flight_19_Navigation_Problem-1_-_DPLA_-_17871b539c1345e92cdc55010cdb2701_(page_2).jpg (Navy 'Enclosure #1, small area chart showing over water day navigation problem', NARA via DPLA)"
VI = ("A calm storyteller telling a true case at a steady, quick pace, like someone who knows every detail and wants "
      "you to hear all of it. Clear and close, a touch of urgency, never breathless and never sensational. No long "
      "pauses between lines.")
def cf(name): return "https://commons.wikimedia.org/wiki/" + name.replace(" ", "_")
U = "https://upload.wikimedia.org/wikipedia/commons/"
SRC = {
 "f01": dict(commons_file="File:Charles C. Taylor.jpg", file_url=U + "b/b0/Charles_C._Taylor.jpg",
   licence="Public domain (PD-USGov-Military-Navy)", author="U.S. Navy (via NAS Fort Lauderdale Museum)", date="unknown (1940s)", orig_size="364x529",
   depicts="PHOTOGRAPH, 1940s, U.S. Navy: Lt. Charles C. Taylor, USNR, the flight leader of Flight 19, in white service uniform and officer's cap, head and shoulders. A portrait, not taken on 5 December 1945."),
 "f02": dict(commons_file="File:Flight 19 Navigation Problem-1 - DPLA - 17871b539c1345e92cdc55010cdb2701 (page 2).jpg", file_url=U + "f/fc/Flight_19_Navigation_Problem-1_-_DPLA_-_17871b539c1345e92cdc55010cdb2701_%28page_2%29.jpg",
   licence="Public domain (PD-US; U.S. Navy record, NARA)", author="U.S. Navy, Naval Air Advanced Training Command (National Archives, via DPLA)", date="1945 (board of investigation enclosure)", orig_size="2978x2437",
   depicts="NAVY CHART (document), 1945: 'Enclosure #1, small area chart showing over water day navigation problem': a chart of the sea between Fort Lauderdale and the Bahamas (Grand Bahama, Little Bahama Bank, Great Abaco), with the practice routes ruled in pencil and ink and one route in red from Fort Lauderdale out and back. The planned exercise, not a track of where the planes actually went."),
 "f04": dict(commons_file="File:TBF's flying in formation. Fort Lauderdale, Fla - NARA - 520767.jpg", file_url=U + "5/54/TBF%27s_flying_in_formation._Fort_Lauderdale%2C_Fla_-_NARA_-_520767.jpg",
   licence="Public domain (PD-USGov; National Archives 520767)", author="Horace Bristol, U.S. Navy", date="January 1943", orig_size="3000x2445",
   depicts="PHOTOGRAPH, January 1943, Horace Bristol (U.S. Navy): four Navy TBF Avenger torpedo bombers in formation over the sea off Fort Lauderdale, Florida, the lead plane marked T-43. The same plane type and the same training base, nearly three years before Flight 19: NOT the planes of Flight 19."),
 "f05": dict(commons_file="File:Grumman TBF-1 Avengers of VGS-29 in flight over Norfolk, Virginia (USA), on 1 September 1942 (80-G-427475).jpg", file_url=U + "f/f6/Grumman_TBF-1_Avengers_of_VGS-29_in_flight_over_Norfolk%2C_Virginia_%28USA%29%2C_on_1_September_1942_%2880-G-427475%29.jpg",
   licence="Public domain (PD-USGov-Military-Navy; photo 80-G-427475)", author="Lt. Comdr. Horace Bristol, U.S. Navy", date="1 September 1942", orig_size="2490x2001",
   depicts="PHOTOGRAPH, 1 September 1942, Horace Bristol (U.S. Navy): five TBF-1 Avengers of squadron VGS-29 stepped down in formation above cumulus cloud over Norfolk, Virginia. Five Avengers of another unit, three years earlier: NOT Flight 19."),
 "f06": dict(commons_file="File:Grumman TBM-3S near Boca Chica FL 80-G-398330 (21233272229).jpg", file_url=U + "3/37/Grumman_TBM-3S_near_Boca_Chica_FL_80-G-398330_%2821233272229%29.jpg",
   licence="Public domain (U.S. Navy photo 80-G-398330; Commons: PD-SDASM / no known copyright restrictions)", author="U.S. Navy (San Diego Air & Space Museum Archives)", date="late 1940s (TBM-3S variant)", orig_size="1000x803",
   depicts="PHOTOGRAPH, U.S. Navy: a single TBM-3S Avenger, tail code XA, in flight near Boca Chica in the Florida Keys, pilot visible in the cockpit. An Avenger over the Keys, not one of Flight 19's planes."),
 "f08": dict(commons_file="File:Martin PBM-3C Mariners of VP-201 at Naval Air Station Banana River, Florida (USA), on 13 January 1943 (80-G-33231).jpg", file_url=U + "8/8f/Martin_PBM-3C_Mariners_of_VP-201_at_Naval_Air_Station_Banana_River%2C_Florida_%28USA%29%2C_on_13_January_1943_%2880-G-33231%29.jpg",
   licence="Public domain (PD-USGov-Military-Navy; photo 80-G-33231)", author="U.S. Navy", date="13 January 1943", orig_size="2812x2208",
   depicts="PHOTOGRAPH, 13 January 1943, U.S. Navy: a row of Martin PBM-3C Mariner flying boats of VP-201 on the ramp at Naval Air Station Banana River, Florida, the base the rescue plane flew from. Mariners at that base in 1943, not the lost PBM-5 (BuNo 59225)."),
 "f09": dict(commons_file="File:PBM Banana River bow line Mar1943.jpg", file_url=U + "c/ce/PBM_Banana_River_bow_line_Mar1943.jpg",
   licence="Public domain (PD-USGov; photo 80-G-472556)", author="U.S. Navy", date="c. March 1943", orig_size="2941x2348",
   depicts="PHOTOGRAPH, c. March 1943, U.S. Navy: the nose of a Martin PBM Mariner flying boat (number 3) at NAS Banana River, its glazed bow turret, a beaching crew in the water holding the bow line. Not the lost plane or its crew."),
 "f10": dict(commons_file="File:PBM Hangar at NAS Banana River, Fla - NARA - 520726.jpg", file_url=U + "7/7e/PBM_Hangar_at_NAS_Banana_River%2C_Fla_-_NARA_-_520726.jpg",
   licence="Public domain (PD-USGov; National Archives 520726)", author="Edward Steichen (U.S. Navy)", date="March 1943", orig_size="2700x2700",
   depicts="PHOTOGRAPH, March 1943, Edward Steichen: a PBM Mariner (number 31) inside a hangar at NAS Banana River, its wing float on struts. The crop leaves out the sailors standing below. Not the lost plane."),
 "f11": dict(commons_file="File:Uss solomons.jpg", file_url=U + "5/5c/Uss_solomons.jpg",
   licence="Public domain (PD-USGov-Military-Navy)", author="U.S. Navy (photographed from USS Kalinin Bay)", date="30 November 1943", orig_size="1024x783",
   depicts="PHOTOGRAPH, 30 November 1943, U.S. Navy: the escort carrier USS Solomons (CVE-67) at Astoria, Oregon, newly built. The ship that reported losing radar contact on 5 December 1945, two years earlier and far from Florida."),
 "f13": dict(commons_file="File:Twin-engine patrol bomber seaplane is hosed down after it was hauled up ramp at Naval Air Station in Banana River... - NARA - 520919.tif", file_url=U + "d/df/Twin-engine_patrol_bomber_seaplane_is_hosed_down_after_it_was_hauled_up_ramp_at_Naval_Air_Station_in_Banana_River..._-_NARA_-_520919.tif",
   licence="Public domain (PD-USGov; National Archives 520919)", author="U.S. Navy (unknown photographer)", date="c. March 1943", orig_size="3000x2426",
   depicts="PHOTOGRAPH, c. March 1943, U.S. Navy: a PBM Mariner flying boat (number 32) seen head-on on the ramp at NAS Banana River, propellers and gull wings, two men hosing it down. A Mariner at the rescue plane's base, not the lost plane."),
 "f14": dict(commons_file="File:General Motors TBM Avenger of VC-68 in flight over the Pacific Ocean, in 1944 (80-G-364254).jpg", file_url=U + "c/ce/General_Motors_TBM_Avenger_of_VC-68_in_flight_over_the_Pacific_Ocean%2C_in_1944_%2880-G-364254%29.jpg",
   licence="Public domain (PD-USGov-Military-Navy; photo 80-G-364254)", author="U.S. Navy", date="1944", orig_size="1627x1190",
   depicts="PHOTOGRAPH, 1944, U.S. Navy: a General Motors TBM Avenger of VC-68, dark against hazy sky over the Pacific, canopy frame in silhouette. A lone Avenger elsewhere, not Taylor's plane."),
}
from make_images import CROPS
FILEKEY = {k + ext: k for k in SRC for ext in (".jpg", ".tif")}
MI = "~/byclaude/video/csflight19/make_images.py"
DRAWN = {
 "B09": {"img": "B09", "drawn": MI + " (map_card)", "data": f"Natural Earth 1:10m coastline (public domain, naturalearthdata.com); NAS Fort Lauderdale 26.07N 80.15W; Taylor 'sure I'm in the Keys' and board finding that the islands he saw were probably the Bahamas: {WIKI} ; {AERO} ; {HIST}", "licence": "own work",
         "depicts": "CODE-DRAWN MAP (our graphic style): south Florida and the Bahamas from Natural Earth coastlines; FORT LAUDERDALE dot; dashed grey ring over the Florida Keys labelled 'HE THOUGHT: THE KEYS'; amber ring over Grand Bahama / Abaco labelled 'PROBABLY: THE BAHAMAS'. Rings mark areas, not exact positions."},
 "B20": {"img": "B20", "drawn": MI + " (card)", "data": f"Tanker SS Gaines Mills reported flames about 100 ft high burning about ten minutes, evening of 5 Dec 1945: {WIKI} ; {AERO}", "licence": "own work",
         "depicts": "CODE-DRAWN CARD (our graphic style): 'SS GAINES MILLS · TANKER', '5 DECEMBER 1945, EVENING', '100 FT', 'FLAMES ON THE SEA / BURNING FOR TEN MINUTES'. Not a document."},
 "B21": {"img": "B21", "drawn": MI + " (card)", "data": f"14 men on Flight 19, 13 on Training 49 (PBM-5 BuNo 59225): {WIKI} ; {NASFL} ; {HIST}", "licence": "own work",
         "depicts": "CODE-DRAWN CARD (our graphic style): 'FLIGHT 19: 14 MEN / TRAINING 49: 13 MEN', '27', 'MEN LOST / NONE FOUND'."},
 "B24": {"img": "B24", "drawn": MI + " (card)", "data": f"Board's finding blamed Taylor; amended in 1947 after his mother's appeal (Board for Correction of Naval Records) to cause unknown: {WIKI} ; {AERO} ; {NASFL}", "licence": "own work",
         "depicts": "CODE-DRAWN CARD (our graphic style): 'NAVY BOARD FINDING / AMENDED 1947', 'CAUSE UNKNOWN', 'AFTER AN APPEAL / BY TAYLOR'S MOTHER'. Not the document itself."},
}
BEATS = [
 ("B01", "Five Navy planes flew this route and vanished.", "NAVY PLANES\nVANISHED", True),
 ("B02", "Fort Lauderdale, December fifth, nineteen forty-five.", "DECEMBER 5\n1945", False),
 ("B03", "Five Avengers took off.", "FIVE\nAVENGERS", False),
 ("B04", "Fourteen men, led by Charles Taylor.", "CHARLES\nTAYLOR", False),
 ("B05", "A practice loop over the Bahamas.", "BAHAMAS", False),
 ("B06", "Ninety minutes in, a radio call.", "NINETY\nMINUTES", False),
 ("B07", "Taylor said: both of my compasses are out.", "COMPASSES\nARE OUT", True),
 ("B08", "He was sure he was in the Keys.", "THE\nKEYS", False),
 ("B09", "He was probably over the Bahamas.", "PROBABLY\nTHE BAHAMAS", False),
 ("B10", "He led them northeast, out to sea.", "NORTHEAST", False),
 ("B11", "One voice said west meant home.", "WEST", False),
 ("B12", "Then came his last words.", "LAST\nWORDS", False),
 ("B13", "When the first plane drops below ten gallons,", "TEN\nGALLONS", False),
 ("B14", "we all go down together.", "GO DOWN\nTOGETHER", False),
 ("B15", "Then a rescue plane went looking.", "RESCUE\nPLANE", True),
 ("B16", "A flying boat, thirteen men aboard.", "THIRTEEN\nMEN", False),
 ("B17", "It radioed once, three minutes out.", "RADIOED\nONCE", False),
 ("B18", "Then it was never heard again.", "NEVER\nHEARD", False),
 ("B19", "A carrier's radar lost a plane.", "RADAR", False),
 ("B20", "A tanker saw hundred-foot flames.", "FLAMES", False),
 ("B21", "All twenty-seven men were lost.", "27\nMEN", False),
 ("B22", "They searched a quarter million square miles.", "QUARTER\nMILLION", False),
 ("B23", "The Navy first blamed Taylor.", "BLAMED\nTAYLOR", False),
 ("B24", "His mother fought it. Cause: unknown.", "CAUSE\nUNKNOWN", False),
 ("B25", "The planes have never been found.", "NEVER\nFOUND", True),
]
PIC_NOTE = {
 "B01": "crop: Fort Lauderdale and the routes fanning east, the red route among them", "B02": "crop: all four planes over the sea",
 "B03": "crop: the three planes behind the leader", "B04": "crop: head and shoulders", "B05": "crop: the Bahamas side, Grand Bahama Island and Great Abaco, the red route's far corner",
 "B06": "crop: the top four planes against cloud", "B07": "crop: the lead plane's cockpit and canopy, the pilot inside", "B08": "crop: nose, cockpit and pilot",
 "B10": "crop: the lowest, nearest plane", "B11": "crop: the tail with code XA and the rear canopy", "B12": "crop: the canopy frame in silhouette against haze",
 "B13": "crop: the top plane of the stack", "B14": "crop: only the sea below the formation, no planes", "B15": "crop: the nearest hull, its star and nose",
 "B16": "crop: the bow turret and the number 3", "B17": "crop: the plane head-on", "B18": "crop: hull, star and wing float, no people",
 "B19": "crop: bow and island", "B22": "crop: the left wing and propeller", "B23": "crop: tighter on the face", "B25": "crop: tighter on Fort Lauderdale and the routes leaving it (loop: ends on the chart it opened on)",
}
FACTS = [
 {"claim": "Flight 19 was five U.S. Navy TBM Avenger torpedo bombers on an overwater navigation training flight from NAS Fort Lauderdale on 5 December 1945; none came back and none has been found ('Five Navy planes flew this route and vanished', 'Fort Lauderdale, December fifth, nineteen forty-five', 'Five Avengers took off')", "sources": [WIKI, SPOK, HHIT, AERO]},
 {"claim": "The route shown in B01/B05/B25 is the Navy's own chart of the over-water day navigation problem, from the records (an enclosure to the investigation): east from Fort Lauderdale, north over Grand Bahama, back to Florida ('flew this route', 'A practice loop over the Bahamas')", "sources": [CHART, WIKI]},
 {"claim": "14 men were on the five planes, led by flight instructor Lt. Charles C. Taylor ('Fourteen men, led by Charles Taylor')", "sources": [WIKI, SPOK, HHIT, NASFL]},
 {"claim": "Takeoff was at 14:10; at about 15:40 another instructor, Lt. Robert Cox, picked up transmissions from the flight ('Ninety minutes in, a radio call')", "sources": [WIKI, AERO, SPOK]},
 {"claim": "Taylor radioed 'Both of my compasses are out' (other sources: 'Both my compasses are out') and 'I am sure I'm in the Keys' ('Taylor said: both of my compasses are out', 'He was sure he was in the Keys')", "sources": [WIKI, AERO, HIST, SPOK]},
 {"claim": "The islands he saw were probably the Bahamas, not the Keys; believing he was in the Keys, he led the flight northeast, out over the Atlantic ('He was probably over the Bahamas', 'He led them northeast, out to sea')", "sources": [WIKI, AERO, HHIT, HIST]},
 {"claim": "Another voice in the flight was heard saying that if they flew west they would get home ('One voice said west meant home')", "sources": [WIKI, HIST]},
 {"claim": "Among Taylor's last heard words: 'when the first plane drops below ten gallons, we all go down together' (time given as about 18:20 by Wikipedia/AeroCorner, 19:04 by the NAS Fort Lauderdale Museum, so the VO gives no time) ('Then came his last words. When the first plane drops below ten gallons, we all go down together.')", "sources": [WIKI, AERO, SPOK, HIST]},
 {"claim": "A PBM-5 Mariner flying boat (BuNo 59225, 'Training 49') with 13 men took off from NAS Banana River to search, at 19:27; it sent one routine radio message at 19:30 and was never heard from again ('Then a rescue plane went looking. A flying boat, thirteen men aboard. It radioed once, three minutes out. Then it was never heard again.')", "sources": [WIKI, AERO, NASFL, SPOK]},
 {"claim": "The escort carrier USS Solomons reported losing radar contact with an aircraft at the same time and place ('A carrier's radar lost a plane')", "sources": [WIKI, AERO]},
 {"claim": "The tanker SS Gaines Mills reported flames about 100 feet high, burning about ten minutes ('A tanker saw hundred-foot flames')", "sources": [WIKI, AERO]},
 {"claim": "All 27 men (14 on Flight 19, 13 on the PBM) were lost ('All twenty-seven men were lost')", "sources": [WIKI, HIST, NASFL]},
 {"claim": "The search covered more than a quarter million square miles over five days (AeroCorner: more than 250,000; History.com, Spokesman-Review, History Hit: 300,000) ('They searched a quarter million square miles')", "sources": [AERO, HIST, SPOK, HHIT]},
 {"claim": "The Navy's board first blamed Taylor ('The Navy first blamed Taylor')", "sources": [WIKI, AERO, HHIT, NASFL]},
 {"claim": "After his mother, Katherine Taylor, challenged it, the finding was amended (1947, Board for Correction of Naval Records) to cause unknown ('His mother fought it. Cause: unknown.')", "sources": [WIKI, AERO, NASFL]},
 {"claim": "None of the five Avengers (nor the PBM) has ever been identified or found; Avenger wrecks found off Florida in 1986 and 1991 were other planes; no 2024-26 identification found in a news search on 2026-12-29 ('The planes have never been found', 'Still unsolved.')", "sources": [WIKI, AERO, HIST, HHIT]},
]

if __name__ == "__main__":
    beats, isrc = [], []
    for bid, vo, cap, amber in BEATS:
        b = {"id": bid, "vtype": "still", "vo": vo, "cap": cap}
        if amber: b["amber"] = True
        b["img"] = bid
        if bid in DRAWN:
            b["picture"] = DRAWN[bid]["depicts"]
            isrc.append({k: v for k, v in DRAWN[bid].items() if k != "depicts"})
        else:
            src, c916, c = CROPS[bid]; s = SRC[FILEKEY[src]]
            b["picture"] = s["depicts"] + " [" + PIC_NOTE[bid] + "]"
            isrc.append({"img": bid, "commons_file": s["commons_file"], "url": cf(s["commons_file"]), "file_url": s["file_url"],
                         "licence": s["licence"], "licence_url": "", "author": s["author"], "date": s["date"], "depicts": s["depicts"],
                         "orig_size": s["orig_size"], "crop": c, "crop916": c916})
        beats.append(b)
    script = {"title": "Flight 19", "subtitle": "Fort Lauderdale · 5 December 1945", "voice": "onyx", "voice_instructions": VI,
              "grade": "real public-domain archival images (see images_source)", "concept": "sprint", "beats": beats, "facts": FACTS,
              "images_source": isrc,
              "images_note": "Real public-domain U.S. Navy photographs and one Navy chart from Wikimedia Commons (licences read from the Commons API 2026-12-29): National Archives, Naval History and Heritage Command 80-G series, NAS Fort Lauderdale Museum; 11 source files cropped (plain crop + Lanczos) into 21 beats; 4 code-drawn beats (a Natural Earth map and three cards). Only the Taylor portrait and the navigation chart are of Flight 19 itself; every plane photo is the same type (Avenger / Mariner) at the same bases or elsewhere, never the lost aircraft, and the caption says so. The Taylor portrait is a small scan, so B04 (3.6x) and B23 (4.3x) are upscaled well beyond 1.6x; B03, B08, B11, B12, B13, B14, B19 are 2.1-2.5x."}
    json.dump(script, open(D / "script.json", "w"), indent=1, ensure_ascii=False)
    su = {"out": "short-su-csflight19", "concept": "sprint", "tail": 0.12, "kicker": "CASE 06 · FLIGHT 19", "frame": "bleed",
          "voice": "onyx", "voice_instructions": VI,
          "beats": [dict({"src": "csflight19", "img": b["id"], "vo": b["vo"], "cap": b["cap"]}, **({"amber": True} if b.get("amber") else {})) for b in beats]
                   + [{"vo": "Still unsolved.", "cap": "STILL\nUNSOLVED", "amber": True}],
          "brand": "STILL UNSOLVED", "footer": "archive images · public domain · maps drawn"}
    json.dump(su, open(SH / "su-csflight19.json", "w"), indent=1, ensure_ascii=False)
    words = sum(len(b["vo"].split()) for b in beats)
    from collections import Counter
    print("beats", len(beats), "words", words, "distinct files", len({FILEKEY[CROPS[b][0]] for b in CROPS}), "drawn", len(DRAWN))
    print(Counter(FILEKEY[CROPS[b][0]] for b in CROPS))
