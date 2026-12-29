import json, re
D='/home/exedev/byclaude/video/cscooper'
VI="A calm storyteller telling a true case at a steady, quick pace, like someone who knows every detail and wants you to hear all of it. Clear and close, a touch of urgency, never breathless and never sensational. No long pauses between lines."
plan={b['img']:b for b in json.load(open(D+'/plan.json'))['beats']}
B=[("B01","A hijacker leapt from a jet with two hundred thousand dollars.","$200,000",True,
 "DRAWING: FBI composite sketch B of the hijacker, dated 2 Jan 1973 on Commons; an artist's conception from witness descriptions, NOT a photograph and NOT a confirmed likeness. Whole sketch, framed on the dark ground (source 506 px, shown at 1.46x)."),
("B02","Portland. Thanksgiving Eve, nineteen seventy-one.","PORTLAND\n1971",False,
 "PHOTOGRAPH (FBI, 2016) of the hijacker's actual Northwest Orient ticket: right part, PORTLAND, USED NOV 24 '71, flight 305. Plain 9:16 crop."),
("B03","He paid cash, as Dan Cooper.","DAN COOPER",False,
 "The same FBI photograph of the ticket, left part: Northwest Orient header and the handwritten passenger name. Plain 9:16 crop."),
("B04","Flight three-oh-five, thirty minutes to Seattle.","FLIGHT 305",False,
 "CODE-DRAWN MAP (own work, Natural Earth outlines): Flight 305's scheduled first leg, Portland to Seattle, with the flight number set large; the line is approximate, not a flight track."),
("B05","In the air, he passed a note.","A NOTE",False,
 "DRAWING: FBI composite sketch A of the hijacker, released 28 Nov 1971; artist's conception, not a photograph. Framed whole at 1.6x."),
("B06","It said he had a bomb.","A BOMB",False,
 "CODE-DRAWN CARD (own work): the note's words as later reported by the FBI, set in type. Not the note itself (the hijacker took the note back)."),
("B07","He wanted two hundred thousand dollars, four parachutes.","4\nPARACHUTES",False,
 "CODE-DRAWN CARD (own work): the demands, $200,000 in $20 bills and four parachutes."),
("B08","In Seattle, he swapped the passengers for them.","PASSENGERS",False,
 "PRINTED BULLETIN, c. 1971-72: FBI wanted bulletin with both sketches and the written description. Framed whole at 1.6x."),
("B09","He sent the jet south, low and slow.","LOW AND SLOW",False,
 "CODE-DRAWN MAP (own work, Natural Earth outlines): Seattle to Reno second leg with an estimated jump area; the route line is approximate, not a flight track."),
("B10","Air Force jets trailed behind.","AIR FORCE JETS",False,
 "PHOTOGRAPH, 1969, US Air Force: F-106 Delta Darts of the 318th Fighter-Interceptor Squadron (based at McChord AFB) in formation. Same type and squadron base as the jets that followed, NOT a photo from that night. Framed crop."),
("B11","Over southwest Washington, the rear stairs came down.","THE STAIRS",False,
 "CODE-DRAWN MAP (own work, Natural Earth outlines): southwest Washington with the FBI's estimated jump area circled; approximate."),
("B12","He's believed to have jumped into the night.","INTO\nTHE NIGHT",False,
 "DRAWING: colour FBI composite sketch, c. 1971; artist's conception. Framed whole at 1.6x."),
("B13","The jet landed in Reno without him.","WITHOUT HIM",False,
 "CODE-DRAWN MAP (own work, Natural Earth outlines): the second leg's end at Reno, Nevada (same style as B09, cropped on Reno); the line is approximate."),
("B14","But he was never found.","NEVER FOUND",True,
 "Composite sketch B again, close on the face (different crop from B01)."),
("B15","A spy plane retraced his route.","SPY PLANE",False,
 "PHOTOGRAPH, Dec 1994, USAF/NASA (Judson Brohmer): NASA's SR-71B over the Sierra Nevada. Same aircraft type as the five search flights of Dec 1971, NOT those flights. Plain 9:16 crop."),
("B16","Then it got stranger.","STRANGER",True,
 "DRAWING: the FBI's revised composite sketch B, winter 1972-73, two versions side by side (with and without dark glasses). Framed whole at 1.6x."),
("B17","In nineteen eighty, by the Columbia River,","COLUMBIA RIVER",False,
 "PHOTOGRAPH (FBI, undated): some of the decayed $20 ransom bills found in 1980. Framed whole."),
("B18","a boy raked up crumbling twenty-dollar bills.","$20 BILLS",False,
 "The same FBI photograph, left group of bills."),
("B19","About six thousand dollars of the ransom.","ABOUT\n$6,000",False,
 "The same FBI photograph, right group of bills."),
("B20","The rest of the money never surfaced.","THE REST",False,
 "The FBI bulletin from B08, top part: the two sketches (different crop)."),
("B21","In twenty sixteen, the FBI stopped actively investigating.","2016",False,
 "Composite sketch A again, closer on the whole face, chin included (different crop from B05)."),
("B22","His real name has never been known.","HIS REAL NAME",True,
 "Composite sketch B, lower face with collar and tie (third distinct crop)."),
]
facts=[
 ("On 24 Nov 1971 (Thanksgiving Eve) a man bought a one-way ticket for cash at Portland as 'Dan Cooper' for Northwest Orient Flight 305 to Seattle, about 30 minutes ('Portland. Thanksgiving Eve, nineteen seventy-one'; 'He paid cash, as Dan Cooper'; 'Flight three-oh-five, thirty minutes to Seattle')",
  ["https://en.wikipedia.org/wiki/D._B._Cooper","https://komonews.com/news/local/50-years-ago-this-week-db-cooper-jumped-in-history-and-mystery","https://www.historylink.org/file/1997"]),
 ("After takeoff he handed a flight attendant a note saying he had a bomb in his briefcase ('In the air, he passed a note'; 'It said he had a bomb')",
  ["https://en.wikipedia.org/wiki/D._B._Cooper","https://komonews.com/news/local/50-years-ago-this-week-db-cooper-jumped-in-history-and-mystery"]),
 ("He demanded $200,000 (in $20 bills) and four parachutes ('He wanted two hundred thousand dollars, four parachutes'; B01 $200,000)",
  ["https://en.wikipedia.org/wiki/D._B._Cooper","https://www.historylink.org/file/1997","https://komonews.com/news/local/50-years-ago-this-week-db-cooper-jumped-in-history-and-mystery"]),
 ("At Seattle-Tacoma he released the 36 passengers once the money and parachutes were delivered ('In Seattle, he swapped the passengers for them')",
  ["https://en.wikipedia.org/wiki/D._B._Cooper","https://komonews.com/news/local/50-years-ago-this-week-db-cooper-jumped-in-history-and-mystery"]),
 ("He ordered a course toward Mexico City (refuel at Reno) at minimum speed, low altitude (≤10,000 ft), gear down, flaps 15° ('He sent the jet south, low and slow')",
  ["https://en.wikipedia.org/wiki/D._B._Cooper","https://www.historylink.org/file/1997"]),
 ("Two F-106 fighters from McChord AFB (and a T-33) followed the 727 out of his view ('Air Force jets trailed behind')",
  ["https://en.wikipedia.org/wiki/D._B._Cooper","https://www.historylink.org/file/1997"]),
 ("He lowered the aft airstair; he is believed to have jumped around 8:13 pm over a remote wooded area of southwest Washington, at night in rain ('Over southwest Washington, the rear stairs came down'; 'He is believed to have jumped into the night')",
  ["https://en.wikipedia.org/wiki/D._B._Cooper","https://www.historylink.org/file/1997","https://idahonews.com/news/local/who-was-db-cooper-skyjacking-took-place-between-portland-and-seattle-on-nov-24-1971"]),
 ("The 727 landed at Reno with the stairs down and he was not aboard ('The jet landed in Reno without him')",
  ["https://en.wikipedia.org/wiki/D._B._Cooper","https://www.historylink.org/file/1997"]),
 ("Neither he nor his equipment was found in the ground searches ('But he was never found')",
  ["https://en.wikipedia.org/wiki/D._B._Cooper","https://komonews.com/news/local/50-years-ago-this-week-db-cooper-jumped-in-history-and-mystery"]),
 ("Hoover approved an SR-71 to retrace and photograph the flight path; it flew five times without success ('A spy plane retraced his route')",
  ["https://en.wikipedia.org/wiki/D._B._Cooper","https://citizensleuths.com/flightpath.html"]),
 ("On 10 Feb 1980 eight-year-old Brian Ingram, raking sand at Tena Bar on the Columbia River, found packets of disintegrating ransom bills, about $6,000 (often given as $5,800) ('In nineteen eighty, by the Columbia River, a boy raked up crumbling twenty-dollar bills'; 'About six thousand dollars of the ransom')",
  ["https://en.wikipedia.org/wiki/D._B._Cooper","https://komonews.com/news/local/50-years-ago-this-week-db-cooper-jumped-in-history-and-mystery","https://www.kiro7.com/news/local/46-years-ago-today-boy-finds-5800-d-b-coopers-ransom-money-near-columbia-river/RYDDPLUW4BEBZNY3GJGAREXYOU/"]),
 ("The rest of the ransom has never been recovered ('The rest of the money never surfaced')",
  ["https://en.wikipedia.org/wiki/D._B._Cooper","https://www.historylink.org/file/1997"]),
 ("On 8 July 2016 the FBI suspended its active investigation ('In twenty sixteen, the FBI stopped actively investigating')",
  ["https://en.wikipedia.org/wiki/D._B._Cooper","https://www.cbsnews.com/sanfrancisco/news/fbi-no-longer-actively-investigating-d-b-cooper-case/"]),
 ("The hijacker has never been identified; 'D. B.' came from a reporter's error, his ticket said Dan Cooper ('His real name has never been known'). Status gate 2026-12-29: still unidentified (no identification reported in 2026)",
  ["https://en.wikipedia.org/wiki/D._B._Cooper","https://cowboystatedaily.com/2026/02/22/fbis-one-in-a-billion-parachute-returns-and-revives-d-b-cooper-mystery/","https://www.pressherald.com/2026/02/21/fbi-investigated-mainer-in-infamous-1971-airplane-hijacking-case/"]),
]
src=json.load(open(D+'/images_source.json'))
beats=[]; su=[]
for i,(img,vo,cap,amb,pic) in enumerate(B):
    x={"id":img,"vtype":"still","vo":vo,"cap":cap,"amber":amb,"img":img,"picture":pic}
    beats.append(x)
    s={"src":"cscooper","img":img,"vo":vo,"cap":cap}
    if amb: s["amber"]=True
    su.append(s)
end={"vo":"Still unsolved.","cap":"STILL\nUNSOLVED","amber":True}
beats.append(dict(id="END",vtype="end",**end)); su.append(end)
note=("Real public-domain FBI/US-government photographs, composite sketches and a NASA/USAF photo from Wikimedia Commons, licence read from the Commons API extmetadata (LicenseShortName + templates) on 2026-12-29; PD only, no CC-BY/BY-SA. Six beats are code-drawn by us (cscooper/drawn/draw.py, own work; maps from public-domain Natural Earth outlines). "
 "Processing: plain crop + Lanczos only, no AI, no fill, no colourisation, no upscaler model, no image enlarged past 1.6x. The Cooper sketches are tiny originals (309-506 px), so they are 'framed': shown at their own aspect at ≤1.6x on the builder's dark grid ground instead of being blown up to fill the phone. "
 "Stand-ins said plainly: No photograph of an airliner is used: the flight legs are drawn maps. B10 F-106s are a 1969 squadron photo; B15 is NASA's SR-71B in 1994. No crew or passenger is shown (a public-domain photo of the crew was deliberately not used). No suspect is named.")
json.dump({"title":"Case 01: D. B. Cooper","subtitle":"He jumped with the ransom and was never identified","voice":"onyx","voice_instructions":VI,
 "grade":"real public-domain archival images (see images_source)","concept":"sprint","beats":beats,
 "facts":[{"claim":c,"sources":s} for c,s in facts],"images_source":src,"images_note":note},open(D+'/script.json','w'),indent=1,ensure_ascii=False)
json.dump({"out":"short-su-cscooper","concept":"sprint","tail":0.12,"kicker":"CASE 01 · D. B. COOPER","frame":"bleed","voice":"onyx","voice_instructions":VI,
 "brand":"STILL UNSOLVED","footer":"archive images · public domain · maps drawn","beats":su},open('/home/exedev/byclaude/video/shorts/su-cscooper.json','w'),indent=1,ensure_ascii=False)
open(D+'/caption.txt','w').write("""On 24 November 1971, Thanksgiving Eve, a man calling himself Dan Cooper bought a ticket in Portland for Northwest Orient Flight 305 to Seattle. In the air he passed a note saying he had a bomb, and in Seattle he traded the passengers for $200,000 and four parachutes. He then had the jet fly south, low and slow, and somewhere over southwest Washington he went out the rear stairs into the night. In 1980 a boy found about $6,000 of the decaying ransom on a Columbia River beach; the rest has never turned up. The FBI stopped actively investigating in 2016, and he has never been identified. The images are FBI composite sketches, the FBI's photos of his ticket and the recovered bills, and public-domain Air Force and NASA photos of the same aircraft types; the maps are drawn by us and approximate.

Still unsolved.

#dbcooper #hijacking #1971 #pacificnorthwest #truecrime #history #unsolved #stillunsolved
""")
open(D+'/title.txt','w').write("Case 01: D. B. Cooper, November 1971. He jumped with the ransom and has never been identified.\n")
n=sum(len(re.findall(r"[A-Za-z0-9$'’,-]+",v)) for _,v,*_ in B)
print("beats",len(B),"VO words",n)
for _,v,*_ in B: print(len(v.split()),v)
