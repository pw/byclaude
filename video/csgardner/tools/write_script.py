import json, re
D='/home/exedev/byclaude/video/csgardner'
VI="A calm storyteller telling a true case at a steady, quick pace, like someone who knows every detail and wants you to hear all of it. Clear and close, a touch of urgency, never breathless and never sensational. No long pauses between lines."
W="https://en.wikipedia.org/wiki/Isabella_Stewart_Gardner_Museum_theft"
PBS="https://www.pbs.org/newshour/arts/what-to-know-about-the-worlds-largest-art-heist-from-a-boston-museum"
HIS="https://www.history.com/articles/historys-biggest-art-heist-remains-unsolved"
CBS="https://www.cbsnews.com/boston/news/boston-isabella-stewart-gardner-museum-theft"
WCVB="https://www.wcvb.com/article/gardner-museum-stolen-art-10-million-reward-36-years/70772960"
KSAT="https://www.ksat.com/gallery/news/2026/04/26/inside-the-worlds-largest-art-heist-when-over-500m-of-paintings-were-stolen-from-a-boston-museum/"
LS="https://www.livescience.com/51808-photos-paintings-stolen-from-gardner-museum.html"
ART="https://news.artnet.com/art-world/the-hunt-vermeer-the-concert-heist-2451948"
HM="https://www.harvardmagazine.com/2013/03/gardner-art-thieves-pinpointed"
B=[("B01","This frame has been empty since the largest art heist in history.","EMPTY",True,
 "PHOTOGRAPH, released by the FBI 18 Mar 2013: the Dutch Room, with the empty frame where Rembrandt's The Storm on the Sea of Galilee hung (identification per the Commons/FBI caption). Plain 9:16 crop. Recent photo, not 1990."),
("B02","Boston, March nineteen ninety.","BOSTON\n1990",False,
 "PHOTOGRAPH, 1903, Thomas E. Marr (Boston Public Library via DPLA): the museum (then Fenway Court) from the south. Shows the building, NOT 1990."),
("B03","Two men dressed as police were buzzed in.","DRESSED\nAS POLICE",False,
 "PHOTOGRAPH, 1903, Thomas E. Marr: the museum's inner courtyard. Not 1990; no people of the night shown."),
("B04","They handcuffed both guards in the basement.","HANDCUFFED",False,
 "The same 1903 courtyard photograph, left side (different crop). It is not the basement."),
("B05","Upstairs, they entered the Dutch Room.","THE DUTCH ROOM",False,
 "PHOTOGRAPH, early 1900s, Thomas E. Marr: the Dutch Room. Hang of the paintings then may differ from 1990."),
("B06","They cut Rembrandt's only seascape from its frame.","ONLY\nSEASCAPE",False,
 "PAINTING: Rembrandt, The Storm on the Sea of Galilee, 1633, one of the stolen works (museum reproduction, PD-Art). Plain 9:16 crop on the boat."),
("B07","They took The Concert, a very rare Vermeer.","THE CONCERT",False,
 "PAINTING: Vermeer, The Concert, c. 1664, stolen (PD-Art reproduction). 9:16 crop, full height."),
("B08","Perhaps the most valuable stolen painting anywhere.","MOST VALUABLE",False,
 "The Concert again, close on the standing singer (different crop, 1.6x)."),
("B09","Another Rembrandt, a couple dressed in black.","ANOTHER\nREMBRANDT",False,
 "PAINTING: Rembrandt, A Lady and Gentleman in Black, 1633, stolen (PD-Art). Framed whole."),
("B10","A Rembrandt the size of a stamp.","A STAMP",False,
 "ETCHING: Rembrandt's small self-portrait etching, stolen; shown hugely enlarged relative to its real size (about 1.75 x 2 in)."),
("B11","But they left Raphael and Botticelli untouched.","UNTOUCHED",True,
 "PAINTING: Botticelli, Virgin and Child with an Angel (c. 1470-74), a Gardner Museum painting that was NOT taken (PD-Art reproduction). 9:16 crop on the Virgin's and the Child's faces."),
("B12","Then it got stranger.","STRANGER",True,
 "DRAWING: Degas, La Sortie de Pesage, one of the five stolen Degas works (PD-Art). 9:16 crop."),
("B13","They took five small Degas sketches,","FIVE DEGAS",False,
 "DRAWING: Degas, Three Mounted Jockeys, stolen (PD-Art). 9:16 crop."),
("B14","a bronze eagle from atop a flagpole,","BRONZE EAGLE",False,
 "CODE-DRAWN CARD (own work): the eagle finial, in type. No picture of the object is used."),
("B15","and an ancient Chinese beaker.","CHINESE BEAKER",False,
 "CODE-DRAWN CARD (own work): the Shang bronze gu, in type."),
("B16","Downstairs, a small Manet.","MANET",False,
 "PAINTING: Manet, Chez Tortoni, c. 1875, the one work taken from the first floor (PD-Art). Framed crop."),
("B17","They even took the security tapes.","THE TAPES",False,
 "The 1903 exterior photograph again, right side (different crop). Not 1990; no tape or equipment shown."),
("B18","Thirteen works in eighty-one minutes.","81 MINUTES",False,
 "CODE-DRAWN CARD (own work): 1:24 a.m. entry, 81 minutes inside."),
("B19","The FBI later said it knew the thieves.","IT KNEW",False,
 "PRINTED POSTER: FBI 'Seeking Information' poster, 2013, showing the stolen Degas works (US government work). Framed whole."),
("B20","But it has never named them.","NEVER NAMED",True,
 "The same 2013 FBI poster, top half (different crop)."),
("B21","The reward is ten million dollars.","$10 MILLION",False,
 "CODE-DRAWN CARD (own work): the museum's $10 million reward, still offered in 2026."),
("B22","The museum still hangs the empty frames.","EMPTY FRAMES",False,
 "PHOTOGRAPH, 2018, Chris Dignes (released PD): the Dutch Room's empty frames of the two stolen Rembrandt paintings, still on the wall. The museum keeps them by its own choice."),
("B23","Not one of the thirteen has been found.","NOT ONE",True,
 "The FBI photograph from B01 again, closer on the empty Storm frame (different crop): last picture beat, so the film loops back to B01."),
]
facts=[
 ("On 18 March 1990 thieves took 13 works from the Isabella Stewart Gardner Museum in Boston, widely called the largest art heist / property theft in history ('Boston, March nineteen ninety'; B01 'the largest art heist in history'; 'Thirteen works')", [W,PBS,HIS]),
 ("The empty frame in B01 is where The Storm on the Sea of Galilee hung; the empty frames still hang in the museum, by the museum's choice ('This frame has been empty'; 'The museum still hangs the empty frames'). NOTE: not because Gardner's will forces it (a long-repeated error; see CBS)", [PBS,CBS,"https://commons.wikimedia.org/wiki/File:Empty_Frames_at_Isabella_Stewart_Gardner_Museum.jpg"]),
 ("At about 1:24 a.m. a guard buzzed in two men dressed as police officers ('Two men dressed as police were buzzed in')", [W,HIS,PBS]),
 ("They handcuffed the two guards and left them in the basement ('They handcuffed both guards in the basement')", [W,PBS]),
 ("They went first to the Dutch Room on the second floor ('Upstairs, they entered the Dutch Room')", [W,HIS]),
 ("The Storm on the Sea of Galilee, Rembrandt's only seascape, was cut from its frame ('They cut Rembrandt's only seascape from its frame')", [W,PBS,"https://en.wikipedia.org/wiki/The_Storm_on_the_Sea_of_Galilee"]),
 ("Vermeer's The Concert was taken; Vermeer left only about 34-37 accepted paintings, and it is thought to be the most valuable stolen/unrecovered painting in the world ('They took The Concert, a very rare Vermeer'; 'Perhaps the most valuable stolen painting anywhere')", [W,LS,ART,"https://en.wikipedia.org/wiki/List_of_paintings_by_Johannes_Vermeer"]),
 ("Rembrandt's A Lady and Gentleman in Black and a postage-stamp-sized Rembrandt self-portrait etching were taken ('Another Rembrandt, a couple dressed in black'; 'A Rembrandt the size of a stamp')", [W,PBS]),
 ("The thieves passed valuable works by Raphael, Botticelli and Michelangelo and left them undisturbed, and never went to the third floor where Titian's Europa hung ('But they left Raphael and Botticelli untouched')", [W,HIS]),
 ("They took five Degas works on paper, a bronze eagle finial from atop the pole of a framed Napoleonic flag, and a Shang-dynasty Chinese bronze gu (beaker) ('five small Degas sketches'; 'a bronze eagle off the top of a flagpole'; 'an ancient Chinese beaker')", [W,PBS,HIS]),
 ("Manet's Chez Tortoni, a small painting, was the only work taken from the first floor ('Downstairs, a small Manet')", [W,HIS]),
 ("They removed the security video recording ('They even took the security tapes')", [W,HIS]),
 ("They were inside 81 minutes ('Thirteen works in eighty-one minutes')", [W,HIS]),
 ("In 2013 the FBI said it had identified the thieves but did not name them, and has never named them ('The FBI later said it knew the thieves'; 'But it has never named them')", [PBS,HM,W]),
 ("The museum's reward is $10 million, still offered in 2026 ('The reward is ten million dollars')", [WCVB,W]),
 ("None of the 13 works has been recovered (status gate 2026-12-29) ('Not one of the thirteen has been found')", [PBS,KSAT,WCVB]),
]
src=json.load(open(D+'/images_source.json'))
beats=[]; su=[]
for img,vo,cap,amb,pic in B:
    beats.append({"id":img,"vtype":"still","vo":vo,"cap":cap,"amber":amb,"img":img,"picture":pic})
    s={"src":"csgardner","img":img,"vo":vo,"cap":cap}
    if amb: s["amber"]=True
    su.append(s)
end={"vo":"Still unsolved.","cap":"STILL\nUNSOLVED","amber":True}
beats.append(dict(id="END",vtype="end",**end)); su.append(end)
note=("Real public-domain images from Wikimedia Commons, licence read from the Commons API extmetadata (LicenseShortName + templates) on 2026-12-29; PD only: museum reproductions of the stolen works (PD-Art), 1903-04 Thomas E. Marr photographs of the museum, a Botticelli the thieves left (B11) (Boston Public Library via DPLA), the FBI's 2013 photo and poster, and Chris Dignes's 2018 photo (Public Domain Mark on Flickr). Four beats are code-drawn by us (csgardner/drawn/draw.py, own work). "
 "Processing: plain crop + Lanczos only, no AI, no fill, no colourisation, no upscaler, nothing enlarged past 1.6x. LOOP VARIANT: B23 is a new, closer crop of B01's picture (the empty Storm frame), so the end runs back into the opening. "
 "Not used on purpose: the FBI suspect sketches (no suspects named or shown), a Commons 'Rape of Europa' file dated 17th century (may be a copy, not the Gardner painting), and the Blue Room motion-sensor detail (sources disagree). The empty frames are kept by the museum's choice; the film does not say Gardner's will forces it.")
json.dump({"title":"Case 04: The Gardner Museum theft","subtitle":"Thirteen works, eighty-one minutes, none ever found","voice":"Ara","voice_instructions":VI,
 "grade":"real public-domain archival images (see images_source)","concept":"sprint","loop":True,"beats":beats,
 "facts":[{"claim":c,"sources":s} for c,s in facts],"images_source":src,"images_note":note},open(D+'/script.json','w'),indent=1,ensure_ascii=False)
json.dump({"out":"short-su-csgardner","concept":"sprint","tail":0.12,"kicker":"CASE 04 · GARDNER THEFT","frame":"bleed","voice":"Ara","voice_instructions":VI,
 "brand":"STILL UNSOLVED","footer":"archive images · public domain · cards drawn","beats":su},open('/home/exedev/byclaude/video/shorts/su-csgardner.json','w'),indent=1,ensure_ascii=False)
open(D+'/caption.txt','w').write("""In the early hours of 18 March 1990, two men dressed as police officers talked their way into the Isabella Stewart Gardner Museum in Boston. They handcuffed the two guards in the basement and spent 81 minutes inside. They cut Rembrandt's only seascape from its frame and took Vermeer's The Concert, along with eleven other works, from Degas sketches to a bronze eagle off a flagpole, while leaving paintings by Raphael and Botticelli on the walls. The FBI said in 2013 that it knew who the thieves were but has never named them, and the museum's $10 million reward still stands. Not one of the thirteen works has been recovered, and the empty frames still hang. The images are public-domain reproductions of the stolen works and a Botticelli that stayed, early-1900s museum photographs, FBI photographs and posters, and a 2018 photo of the frames; the title cards are drawn by us.

Still unsolved.

#gardnermuseum #artheist #boston #vermeer #rembrandt #history #unsolved #stillunsolved
""")
open(D+'/title.txt','w').write("Case 04: The Gardner Museum theft, March 1990. Thirteen works in 81 minutes. Not one has been found.\n")
print("beats",len(B),"VO words",sum(len(v.split()) for _,v,*_ in B))
for _,v,*_ in B: print(len(v.split()),v)
