#!/usr/bin/env python3
import json
from pathlib import Path
D = Path(__file__).parent; SH = Path.home() / "byclaude/video/shorts"
WIKI = "https://en.wikipedia.org/wiki/Disappearance_of_Ambrose_Small"
CE = "https://www.thecanadianencyclopedia.ca/en/article/ambrose-small-case"
DCB = "http://www.biographi.ca/en/bio/small_ambrose_joseph_14E.html"
STAR = "https://web.archive.org/web/20220227131813/https://www.thestar.com/news/gta/2022/02/27/with-crackpots-clairvoyants-and-a-cryptic-cipher-how-the-mystery-of-ambrose-small-became-torontos-most-captivating-cold-case.html"
VDT = "https://commons.wikimedia.org/wiki/File:Victoria_Daily_Times_(1920-01-05)_(IA_victoriadailytimes19200105).pdf (page 21: 'Toronto, Jan. 5.-Ambrose J. Small, former owner of the Grand Opera House ... received a cheque for $1,000,000, which he deposited in a bank here on December 2 and then mysteriously disappeared, is still missing.')"
DOUGHTY_FILE = "https://commons.wikimedia.org/wiki/File:John_%22Jack%22_Doughty.png (Toronto Star caption printed on the photo: 'JOHN DOUGHTY, THE DAY AFTER HIS ARREST ... taken specially for The Star in Portland, Ore., the day after his arrest in Oregon City.')"
GOH = "https://en.wikipedia.org/wiki/Grand_Opera_House_(Toronto)"
VI = ("A calm storyteller telling a true case at a steady, quick pace, like someone who knows every detail and wants "
      "you to hear all of it. Clear and close, a touch of urgency, never breathless and never sensational. No long "
      "pauses between lines.")

def cf(name): return "https://commons.wikimedia.org/wiki/" + name.replace(" ", "_")
SRC = {
 "s01": dict(commons_file="File:Photo of Ambrose Small, Canadian Theater Mogul.jpg", file_url="https://upload.wikimedia.org/wikipedia/commons/e/ed/Photo_of_Ambrose_Small%2C_Canadian_Theater_Mogul.jpg",
   licence="Public domain (PD-Canada; PD-anon-expired)", author="Unknown photographer (as published by the Toronto Star)", date="1919 (per Commons)", orig_size="369x577",
   depicts="PHOTOGRAPH (newspaper halftone), c.1919, unknown photographer, as printed by the Toronto Star: Ambrose J. Small, head and shoulders, pale eyes, heavy moustache, dark suit. A portrait of the man, not a picture of the day he vanished. Newsprint line-screen is real, not damage."),
 "s03": dict(commons_file="File:Grand Opera House in 1921.jpg", file_url="https://upload.wikimedia.org/wikipedia/commons/a/a3/Grand_Opera_House_in_1921.jpg",
   licence="Public domain (PD-Canada; PD-US)", author="James Salmon (City of Toronto Archives, Fonds 1231, Item 843a)", date="1921", orig_size="1050x1522",
   depicts="PHOTOGRAPH, 1921, James Salmon: the Grand Opera House, 11 Adelaide Street West, Toronto: Second Empire facade, vertical GRAND sign, 'THIS WEEK' marquee, early cars at the kerb. Taken about two years AFTER Small vanished: show it as his theatre, not as the night itself."),
 "s00": dict(commons_file="File:Ambrose Small.jpg", file_url="https://upload.wikimedia.org/wikipedia/commons/0/0d/Ambrose_Small.jpg",
   licence="Public domain (PD-old-70-1923; CC-PD-Mark)", author="Unknown photographer (Toronto Star archives, Toronto Public Library)", date="before December 1919", orig_size="1086x739",
   depicts="PHOTOGRAPH (retouched press print), before 1919, unknown photographer: Ambrose Small seated at a roll-top desk with a lamp, papers and a pen. Date and place unknown: do NOT present it as his office on 2 December 1919."),
 "s06": dict(commons_file="File:Grand Opera House Ad.JPG", file_url="https://upload.wikimedia.org/wikipedia/commons/4/4c/Grand_Opera_House_Ad.JPG",
   licence="Public domain (PD-Canada; PD-1923 / PD-US-expired)", author="Unknown (Toronto World newspaper, page 14)", date="1921", orig_size="454x1236",
   depicts="NEWSPAPER ADVERTISEMENT, 1921, Toronto World: 'GRAND Opera House ... Robert Downing ... 'WAY DOWN EAST'. Printed about two years after the sale: shows the kind of theatre he sold, not the sale itself."),
 "s08": dict(commons_file="File:King and Yonge Streets from an Aeroplane (HS85-10-35729) original.tif", file_url="https://upload.wikimedia.org/wikipedia/commons/d/d6/King_and_Yonge_Streets_from_an_Aeroplane_%28HS85-10-35729%29_original.tif",
   licence="Public domain (PD-Canada-photo; PD-1923 / PD-US-expired)", author="Canadian Postcard Company (British Library, HS85/10/35729)", date="1919", orig_size="1865x1272",
   depicts="PHOTOGRAPH (real-photo postcard), 1919, Canadian Postcard Company: downtown Toronto around King and Yonge Streets from the air, an office tower in the centre, the lake beyond. Toronto's banking corner; do NOT say which building is the bank where the cheque was deposited."),
 "s04": dict(commons_file="File:Adelaide Street looking east 1924.jpg", file_url="https://upload.wikimedia.org/wikipedia/commons/5/59/Adelaide_Street_looking_east_1924.jpg",
   licence="Public domain (PD-old-auto-expired; PD-US-expired)", author="William James (City of Toronto Archives, Fonds 1244, Item 7069)", date="1924", orig_size="916x1294",
   depicts="PHOTOGRAPH, 1924, William James: Adelaide Street West looking east from Bay Street, the Grand Opera House's vertical GRAND sign on the south side, parked cars, a tall office block. Five years after the disappearance: the street, not the evening he vanished."),
 "s11": dict(commons_file="File:Business Section of Toronto from an Aeroplane (HS85-10-35730).jpg", file_url="https://upload.wikimedia.org/wikipedia/commons/5/56/Business_Section_of_Toronto_from_an_Aeroplane_%28HS85-10-35730%29.jpg",
   licence="Public domain (PD-Canada-photo; PD-1923 / PD-US-expired)", author="Canadian Postcard Company (British Library, HS85/10/35730)", date="1920", orig_size="1374x1059",
   depicts="PHOTOGRAPH (real-photo postcard), 1920, Canadian Postcard Company: the business section of Toronto from the air, office towers in haze. A city view only."),
 "s02": dict(commons_file='File:John "Jack" Doughty.png', file_url="https://upload.wikimedia.org/wikipedia/commons/3/31/John_%22Jack%22_Doughty.png",
   licence="Public domain (PD-1923 / PD-US-expired)", author="Toronto Star (photographed in Portland, Oregon)", date="1920 (the day after his arrest; Commons gives 1919-12-02, which is the date of the case, not of the photo)", orig_size="1191x1701",
   depicts="NEWSPAPER PHOTOGRAPH (halftone), 1920, Toronto Star: John 'Jack' Doughty, Small's former secretary, in a hat, captioned 'JOHN DOUGHTY, THE DAY AFTER HIS ARREST' (taken in Portland, Ore., after his arrest in Oregon City). He was convicted only of stealing bonds; never present him as the cause of the disappearance."),
 "s05": dict(commons_file="File:Adelaide and Yong 1922.jpg", file_url="https://upload.wikimedia.org/wikipedia/commons/f/fc/Adelaide_and_Yong_1922.jpg",
   licence="Public domain (PD-old-auto-expired; PD-US-expired)", author="William James (City of Toronto Archives, Fonds 1244, Item 1545)", date="1922", orig_size="1030x764",
   depicts="PHOTOGRAPH, 1922, William James: the south-west corner of Adelaide and Yonge Streets, near the Grand Opera House; men relaying streetcar track, shopfronts, a fire escape. Street work, three years later: unrelated to any search for Small; never imply it is."),
 "doyle": dict(commons_file="File:Conan Doyle LCCN2014714598.jpg", file_url="https://upload.wikimedia.org/wikipedia/commons/d/d1/Conan_Doyle_LCCN2014714598.jpg",
   licence="Public domain (PD-Bain; PD-US-expired)", author="Bain News Service (Library of Congress, LCCN 2014714598)", date="June 1922", orig_size="5256x7618",
   depicts="PHOTOGRAPH (glass negative), June 1922, Bain News Service: Sir Arthur Conan Doyle standing on board the liner Adriatic, dark suit, white moustache. Taken during his American visits of the period; not a picture of him being asked about Small."),
 "osgoode": dict(commons_file="File:Osgoode Hall, Toronto (I0001403).tif", file_url="https://upload.wikimedia.org/wikipedia/commons/6/66/Osgoode_Hall%2C_Toronto_%28I0001403%29.tif",
   licence="Public domain (PD-Canada; PD-US-expired)", author="M. O. Hammond (Archives of Ontario, I0001403)", date="1925", orig_size="1127x1425",
   depicts="PHOTOGRAPH, 1925, M. O. Hammond: Osgoode Hall, Toronto, seat of the Supreme Court of Ontario, columns and lawn under trees. The court building two years after the 1923 ruling; not the hearing."),
}
CROPS = json.loads(json.dumps(__import__("make_images").CROPS))
FILEKEY = {"s01.jpg": "s01", "s03.jpg": "s03", "s00.jpg": "s00", "s06.jpg": "s06", "s08big.tif": "s08", "s04.jpg": "s04",
           "s11.jpg": "s11", "s02.png": "s02", "s05.jpg": "s05", "doyle.jpg": "doyle", "osgoode.tif": "osgoode"}
DRAWN = {
 "B05": {"img": "B05", "drawn": "~/byclaude/video/cssmall/make_images.py (money_card)", "data": f"$1,700,000 sale to Trans-Canada Theatres Ltd., 1 December 1919: {CE} ; {DCB}", "licence": "own work",
         "depicts": "CODE-DRAWN CARD (our graphic style): 'SOLD · 1 DECEMBER 1919', '$1,700,000', 'TRANS-CANADA THEATRES LTD.' Not a document or photograph."},
 "B17": {"img": "B17", "drawn": "~/byclaude/video/cssmall/make_images.py (map_card)", "data": f"Natural Earth 1:10m coastline + land boundaries (public domain, naturalearthdata.com); Toronto 43.65N 79.38W; Oregon City 45.36N 122.61W; arrest in Oregon: {CE} ; {DOUGHTY_FILE}", "licence": "own work",
         "depicts": "CODE-DRAWN MAP (our graphic style): North America outline, dashed amber line from TORONTO to OREGON CITY. The line is a straight connector, not the route he travelled."},
 "B19": {"img": "B19", "drawn": "~/byclaude/video/cssmall/make_images.py (money_card)", "data": f"$50,000 reward (if found alive), unclaimed: {WIKI} ; {CE} ; {STAR}", "licence": "own work",
         "depicts": "CODE-DRAWN CARD (our graphic style): 'REWARD · 1920', '$50,000', 'NEVER CLAIMED'. Not a reproduction of the real reward notice."},
 "B23": {"img": "B23", "drawn": "~/byclaude/video/cssmall/make_images.py (timeline_card)", "data": f"1919 vanished, 1923 declared dead, 1960 case closed: {CE} ; {WIKI} ; {DCB}", "licence": "own work",
         "depicts": "CODE-DRAWN TIMELINE (our graphic style): 1919 VANISHED · 1923 DECLARED DEAD · 1960 CASE CLOSED (amber)."},
}
BEATS = [
 ("B01", "This man vanished the day after he sold his theatres.", "THIS MAN\nVANISHED", True),
 ("B02", "Toronto, December nineteen nineteen.", "TORONTO\n1919", False),
 ("B03", "Ambrose Small owned theatres across Ontario.", "AMBROSE\nSMALL", False),
 ("B04", "On December first, he sold them all.", "SOLD THEM\nALL", False),
 ("B05", "For one point seven million dollars.", "$1.7\nMILLION", False),
 ("B06", "A million-dollar cheque was banked next morning.", "MILLION-DOLLAR\nCHEQUE", False),
 ("B07", "That afternoon, he met his lawyer here.", "HIS\nLAWYER", False),
 ("B08", "The lawyer left at half past five.", "5:30", False),
 ("B09", "Nobody is known to have seen him since.", "NOBODY", False),
 ("B10", "But that was not the strange part.", "STRANGE\nPART", True),
 ("B11", "He took no money with him.", "NO\nMONEY", False),
 ("B12", "For weeks, no one called the police.", "FOR\nWEEKS", False),
 ("B13", "His wife feared a scandal.", "SCANDAL", False),
 ("B14", "Then it got stranger.", "STRANGER", True),
 ("B15", "His secretary was gone too.", "HIS\nSECRETARY", False),
 ("B16", "So were a hundred thousand dollars in bonds.", "$100,000\nIN BONDS", False),
 ("B17", "He was arrested in Oregon.", "OREGON", False),
 ("B18", "He was convicted only of stealing the bonds.", "ONLY THE\nBONDS", False),
 ("B19", "A fifty thousand dollar reward went unclaimed.", "$50,000\nREWARD", False),
 ("B20", "Reporters asked Sherlock Holmes's creator.", "SHERLOCK\nHOLMES", False),
 ("B21", "Conan Doyle stayed out of it.", "CONAN\nDOYLE", False),
 ("B22", "In nineteen twenty-three, he was declared dead.", "DECLARED\nDEAD", False),
 ("B23", "In nineteen sixty, police closed the case.", "CASE\nCLOSED", False),
 ("B24", "His body has never been found.", "NEVER\nFOUND", True),
]
PIC_NOTE = {  # per-beat picture line: what this crop shows
 "B01": "crop: face and shoulders", "B02": "crop: the whole facade", "B03": "crop: Small at the desk",
 "B04": "crop: the top of the ad, 'GRAND Opera House' and ''WAY DOWN EAST'", "B06": "crop: the central office tower and the streets below",
 "B07": "crop: street level, the 'THIS WEEK' marquee, entrance and cars", "B08": "crop: the upper facade and the vertical GRAND sign",
 "B09": "crop: the whole street view", "B10": "crop: the GRAND sign and the street below it", "B11": "crop: the desk, lamp, papers and his hand",
 "B12": "crop: the central towers", "B13": "crop: the right-hand towers and rooftops", "B14": "crop: the whole portrait with the printed caption",
 "B15": "crop: the face", "B16": "crop: the shopfronts, fire escape and the men on the street",
 "B18": "crop: chin, collar and tie, with the bottom of the printed caption", "B20": "crop: standing figure", "B21": "crop: head and shoulders",
 "B22": "crop: the columned front and the lawn", "B24": "crop: tighter on the face (loop: the film ends on the face it opened on)",
}
FACTS = [
 {"claim": "Ambrose Small, Toronto theatre owner, was last seen on 2 December 1919, the day after he sold his theatres; he vanished from Toronto (B01 'This man vanished the day after he sold his theatres', B02 'Toronto, December nineteen nineteen')", "sources": [WIKI, CE, DCB]},
 {"claim": "Small owned theatres in several Ontario cities (Toronto, Hamilton, London, St. Thomas, Kingston, Peterborough...) ('owned theatres across Ontario')", "sources": [WIKI, STAR, DCB]},
 {"claim": "On 1 December 1919 he sold his theatre chain to Trans-Canada Theatres Ltd. for $1.7 million ('On December first, he sold them all. For one point seven million dollars.'). The Star (2022) gives $1.75 million; Wikipedia calls the $1.7M a profit; we say the sale was for $1.7M, as CE and DCB do.", "sources": [CE, DCB, WIKI]},
 {"claim": "A $1,000,000 cheque from the sale was deposited at the bank (the Dominion Bank) the next morning, 2 December ('A million-dollar cheque was banked next morning'; passive because sources differ on whether Small or his wife deposited it)", "sources": [CE, DCB, VDT]},
 {"claim": "On the afternoon of 2 December he met his lawyer, E. W. M. Flock, in his office at the Grand Opera House ('That afternoon, he met his lawyer here', over a 1921 photo of the Grand)", "sources": [WIKI, DCB, CE]},
 {"claim": "The lawyer left at 5:30 p.m. and is the last person known for certain to have seen Small ('The lawyer left at half past five. Nobody is known to have seen him since.'; a newsstand man's claim to have seen him later was discounted by police, so we say 'known')", "sources": [CE, WIKI]},
 {"claim": "He took no money with him ('He took no money with him'): the $1M had just been deposited and was left in the bank", "sources": [WIKI, STAR]},
 {"claim": "His disappearance was not reported to police for weeks (CE: two weeks before associates reported him missing; Wikipedia: not reported for several weeks, police notified in January 1920) ('For weeks, no one called the police')", "sources": [CE, WIKI, DCB]},
 {"claim": "His wife Theresa did not report him missing because she feared a scandal ('His wife feared a scandal')", "sources": [CE, DCB]},
 {"claim": "His former secretary, John (Jack) Doughty, also disappeared at the same time, with about $100,000 in Victory Bonds from Small's bank box ('His secretary was gone too. So were a hundred thousand dollars in bonds.'; the Star gives $105,000; DCB dates the bond theft 2 December)", "sources": [WIKI, CE, DCB, STAR]},
 {"claim": "Doughty was arrested in Oregon (Oregon City) ('He was arrested in Oregon')", "sources": [CE, DOUGHTY_FILE]},
 {"claim": "Doughty was convicted only of stealing the bonds; kidnapping charges were dropped / never pressed; no evidence tied him to the disappearance ('He was convicted only of stealing the bonds'; we do not call him a suspect)", "sources": [CE, WIKI, DCB]},
 {"claim": "Theresa Small offered a $50,000 reward (if he was found alive; $15,000 if dead; earlier $500); it went unclaimed ('A fifty thousand dollar reward went unclaimed')", "sources": [WIKI, CE, STAR]},
 {"claim": "Toronto reporters contacted Sir Arthur Conan Doyle, creator of Sherlock Holmes, during his American tour; he politely ignored the case / declined to pursue it ('Reporters asked Sherlock Holmes's creator. Conan Doyle stayed out of it.')", "sources": [WIKI, STAR]},
 {"claim": "In 1923 the Supreme Court of Ontario declared Small legally dead ('In nineteen twenty-three, he was declared dead'; B22 shows Osgoode Hall, the court's seat, in 1925)", "sources": [CE, DCB, WIKI]},
 {"claim": "Toronto police officially closed the case, unsolved, in 1960 ('In nineteen sixty, police closed the case')", "sources": [CE, WIKI]},
 {"claim": "Small's body has never been found; the case is unsolved (2022 Star: 'The case remains unsolved'; no 2024-26 report of a solution found in a news search on 2026-12-29) ('His body has never been found', 'Still unsolved.')", "sources": [WIKI, DCB, CE, STAR]},
]

if __name__ == "__main__":
    beats, isrc = [], []
    for bid, vo, cap, amber in BEATS:
        b = {"id": bid, "vtype": "still", "vo": vo, "cap": cap}
        if amber: b["amber"] = True
        b["img"] = bid
        if bid in DRAWN:
            b["picture"] = DRAWN[bid]["depicts"]
            e = {k: v for k, v in DRAWN[bid].items() if k != "depicts"}; isrc.append(e)
        else:
            src, c916, c = CROPS[bid]; k = FILEKEY[src]; s = SRC[k]
            b["picture"] = s["depicts"] + " [" + PIC_NOTE[bid] + "]"
            isrc.append({"img": bid, "commons_file": s["commons_file"], "url": cf(s["commons_file"]), "file_url": s["file_url"],
                         "licence": s["licence"], "licence_url": "", "author": s["author"], "date": s["date"], "depicts": s["depicts"],
                         "orig_size": s["orig_size"], "crop": c, "crop916": c916})
        beats.append(b)
    script = {"title": "Ambrose Small", "subtitle": "Toronto · 2 December 1919", "voice": "Ara", "voice_instructions": VI,
              "grade": "real public-domain archival images (see images_source)", "concept": "sprint", "beats": beats, "facts": FACTS,
              "images_source": isrc,
              "images_note": "Real public-domain photographs and newspaper scans from Wikimedia Commons (licences read from the Commons API 2026-12-29): Toronto Star prints, City of Toronto Archives, British Library postcards, Library of Congress (Bain), Archives of Ontario; 11 source files, cropped (plain crop + Lanczos) into 20 beats; 4 code-drawn beats (two money cards, a map from Natural Earth, a timeline). Several sources are small scans, so B01/B03/B04/B11/B16/B24 are upscaled beyond 1.6x (newsprint texture shows)."}
    json.dump(script, open(D / "script.json", "w"), indent=1, ensure_ascii=False)
    su = {"out": "short-su-cssmall", "concept": "sprint", "tail": 0.12, "kicker": "CASE 05 · AMBROSE SMALL", "frame": "bleed",
          "voice": "Ara", "voice_instructions": VI,
          "beats": [dict({"src": "cssmall", "img": b["id"], "vo": b["vo"], "cap": b["cap"]}, **({"amber": True} if b.get("amber") else {})) for b in beats]
                   + [{"vo": "Still unsolved.", "cap": "STILL\nUNSOLVED", "amber": True}],
              "brand": "STILL UNSOLVED", "footer": "archive images · public domain · maps drawn"}
    json.dump(su, open(SH / "su-cssmall.json", "w"), indent=1, ensure_ascii=False)
    words = sum(len(b["vo"].split()) for b in beats)
    print("beats", len(beats), "words", words, "distinct files", len({FILEKEY[CROPS[b][0]] for b in CROPS}), "drawn", len(DRAWN))
    from collections import Counter
    print(Counter(FILEKEY[CROPS[b][0]] for b in CROPS))
