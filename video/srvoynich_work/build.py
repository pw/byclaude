import json,os,re
B=os.path.expanduser('~/byclaude/video/')
VI=json.load(open(B+'shorts/su-srleprince1.json'))['voice_instructions']
CR=json.load(open(B+'srvoynich_work/crop_report.json'))
W='https://commons.wikimedia.org/wiki/'
def fu(n):
    import hashlib,urllib.parse
    n=n.replace(' ','_'); h=hashlib.md5(n.encode()).hexdigest(); return f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{urllib.parse.quote(n)}"
VPD=("Public domain (PD-Art; PD-US-expired / PD-old-auto-1923)","https://commons.wikimedia.org/wiki/Template:PD-Art")
SRC={
 'v135':("Voynich Manuscript (135).jpg",)+VPD+("Unknown (Voynich manuscript, Beinecke MS 408)","early 15th century (vellum radiocarbon-dated 1404-1438)"),
 'v119':("Voynich Manuscript (119).jpg","Public domain (PD-Art; PD-old-100)","https://commons.wikimedia.org/wiki/Template:PD-old-100","Unknown (Voynich manuscript, Beinecke MS 408)","early 15th century (vellum radiocarbon-dated 1404-1438)"),
 'v032':("Voynich Manuscript (32).jpg","Public domain (PD-Art; PD-Art-100 / PD-old-100)","https://commons.wikimedia.org/wiki/Template:PD-old-100","Unknown (Voynich manuscript, Beinecke MS 408)","early 15th century (vellum radiocarbon-dated 1404-1438)"),
 'v158':("Voynich Manuscript (158).jpg","Public domain (PD-old-100)","https://commons.wikimedia.org/wiki/Template:PD-old-100","Unknown (Voynich manuscript, Beinecke MS 408)","early 15th century (vellum radiocarbon-dated 1404-1438)"),
 'v121':("Voynich Manuscript (121).jpg",)+VPD+("Unknown (Voynich manuscript, Beinecke MS 408)","early 15th century (vellum radiocarbon-dated 1404-1438)"),
 'v016':("Voynich Manuscript (16).jpg",)+VPD+("Unknown (Voynich manuscript, Beinecke MS 408)","early 15th century (vellum radiocarbon-dated 1404-1438)"),
 'v191':("Voynich Manuscript (191).jpg",)+VPD+("Unknown (Voynich manuscript, Beinecke MS 408)","early 15th century (vellum radiocarbon-dated 1404-1438)"),
 'vfore':("Voynich manuscript (fore-edge).jpg","Public domain (PD-Art; PD-US-unpublished)","https://commons.wikimedia.org/wiki/Template:PD-US-unpublished","Photograph of the manuscript (Beinecke Library); manuscript unknown author","manuscript early 15th century; photograph modern"),
 'v003':("Voynich Manuscript (3).jpg",)+VPD+("Unknown (Voynich manuscript, Beinecke MS 408)","early 15th century (vellum radiocarbon-dated 1404-1438)"),
 'rudolf':("AACHEN, Hans von - Portrait of Emperor Rudolf II - WGA.jpg","Public domain (PD-Art; PD-old-auto-expired)","https://commons.wikimedia.org/wiki/Template:PD-Art","Hans von Aachen","1606-08 (dated by the Web Gallery of Art)"),
 'marci':("Jan Marcus Marci 00.jpg","Public domain (PD-old-100)","https://commons.wikimedia.org/wiki/Template:PD-old-100","Johann Balzer (engraver)","1772"),
 'kircher':("Athanasius Kircher.jpg","Public domain (PD-Art; PD-old-100-expired)","https://commons.wikimedia.org/wiki/Template:PD-old-100-expired","Cornelis Bloemaert (engraver)","2 May 1655 (signed 'Romae 2 Maij A. 1655'; Commons metadata says 1665)"),
 'voynich_soho':("Michał Wojnicz wśród książek w swoim antykwariacie na Soho Square.jpg","Public domain (PD-old-70-expired; PD-US-expired)","https://commons.wikimedia.org/wiki/Template:PD-old-70-expired","Unknown (credited on the print 'Campbell & Gray')","circa 1899"),
 'v167':("Voynich Manuscript (167).jpg",)+VPD+("Unknown (Voynich manuscript, Beinecke MS 408)","early 15th century (vellum radiocarbon-dated 1404-1438)"),
 'friedman':("William-Friedman.jpg","Public domain (PD-USGov)","https://commons.wikimedia.org/wiki/Template:PD-USGov","US Government photograph","undated (mid-20th century)"),
 'v144':("Voynich Manuscript (144).jpg",)+VPD+("Unknown (Voynich manuscript, Beinecke MS 408)","early 15th century (vellum radiocarbon-dated 1404-1438)"),
 'v139':("Voynich Manuscript (139).jpg",)+VPD+("Unknown (Voynich manuscript, Beinecke MS 408)","early 15th century (vellum radiocarbon-dated 1404-1438)"),
 'v147':("Voynich Manuscript (147).jpg",)+VPD+("Unknown (Voynich manuscript, Beinecke MS 408)","early 15th century (vellum radiocarbon-dated 1404-1438)"),
 'v001':("Voynich Manuscript (1).jpg",)+VPD+("Unknown (binding of the Voynich manuscript)","binding later than the text (not original)"),
}
WP='https://en.wikipedia.org/wiki/Voynich_manuscript'; BEI='https://beinecke.library.yale.edu/collections/highlights/voynich-manuscript'
HIS='https://www.history.com/articles/voynich-manuscript-mystery'; UA='https://www.sciencedaily.com/releases/2011/02/110210153016.htm'
UA2='https://www.eurekalert.org/news-releases/624074'
UNS=("The manuscript has never been deciphered: no reading of its text has been verified (status checked Dec 2026: 2025-26 claims are self-published or, like the 2025 Naibbe cipher, explicitly not a decipherment)",[BEI,WP,'https://www.theartnewspaper.com/2026/01/07/can-a-new-cipher-help-to-explain-the-mysterious-voynich-manuscript'])
P={}
P[1]=dict(title="The Book No One Can Read (part 1 of 3)",subtitle="Voynich manuscript · early 1400s · part 1 of 3",
 beats=[
 ("B01","No one has ever proved they can read a word of this book. Its pages are about six hundred years old.","NO ONE\nCAN READ IT",True,"MANUSCRIPT FOLD-OUT, Voynich manuscript (Commons image 158, the large 'rosettes' fold-out), early 15th century, unknown maker (Beinecke MS 408): several leaves opened out to show linked circular diagrams, blue and red petal shapes, tiny script in the rings. The book itself; no figures."),
 ("B02","It is the Voynich manuscript: about two hundred and forty pages, in an alphabet no one has identified.","AN UNKNOWN\nALPHABET",False,"MANUSCRIPT PAGE, Voynich manuscript folio 66r (Commons image 119), early 15th century: a full page of the unknown script with marginal words. The book itself."),
 ("B03","Most pages are drawings of plants. Almost none can be matched to a plant anyone can clearly name.","PLANTS FEW\nCAN NAME",False,"MANUSCRIPT PAGE, Voynich manuscript herbal section (page numbered 29 on the leaf; Commons image 32): a plant with one blue and four red star-shaped flowers beside lines of script. The book itself."),
 ("B04","Other pages hold wheels of stars, suns and moons. No one agrees what they mean.","WHEELS OF\nSTARS",False,"MANUSCRIPT PAGES, Voynich manuscript astronomical section (page numbered 67 on the leaf; Commons image 121), early 15th century: a circular diagram with a face in a sun at its centre, blue and red rays, stars and rings of script; a wheel of moon phases on the facing page. The book itself."),
 ("B05","In two thousand nine, its calfskin was carbon dated to between fourteen oh four and fourteen thirty-eight.","1404–1438",False,"MANUSCRIPT PAGE, Voynich manuscript herbal section (Commons image 16), early 15th century: a plant with green leaves and two red leaves below lines of script. A calfskin page of the book itself; NOT the dating laboratory and NOT a sample being taken."),
 ("B06","Who made it is unknown. But a faded name, added long after, sits on page one, and leads toward an emperor.","TOWARD AN\nEMPEROR",True,"MANUSCRIPT PAGE, Voynich manuscript folio 1r, early 15th century: faded leaves drawn in green, red marks and lines of script. The name of Jacobus de Tepenec is NOT visible here (it shows only under ultraviolet light)."),
 ],
 facts=[
 ("No verified reading of the text exists ('No one has ever proved they can read a single word')",[BEI,WP,HIS]),
 ("The vellum (calfskin) was radiocarbon dated by the University of Arizona in 2009 to 1404-1438, from four samples ('about six hundred years old', 'In 2009 ... carbon dated to between 1404 and 1438'); the dating is of the parchment, not the ink",[UA,UA2,WP]),
 ("It is known as the Voynich manuscript (Beinecke MS 408); around 240 pages survive",[WP,HIS,BEI]),
 ("Its script is unidentified ('an alphabet no one has ever identified')",[WP,HIS,BEI]),
 ("The largest section is herbal drawings; most plants have not been convincingly identified ('almost none can be matched to a plant anyone can clearly name')",[WP,HIS]),
 ("Some pages fold out to show large composite circular diagrams (the rosettes fold-out, picture 1), and an astronomical section holds circular diagrams of suns, moons and stars, whose meaning is debated ('wheels of stars, suns and moons')",[WP,HIS]),
 ("Its maker is unknown",[BEI,WP]),
 ("The name of Jacobus Horcicky de Tepenec (born 1575, so written long after the vellum was made, and possibly added later still) is on folio 1r, now faded and legible under ultraviolet light; it is a supposed later owner, not a clue to the maker ('added long after ... leads toward an emperor'); Rudolf II is the emperor named in the book's history",[WP,BEI]),
 UNS,
 ],
 caption="Part 1 of 3. Yale's Beinecke Library holds a handwritten book, the Voynich manuscript, that no one has ever proved they can read. Its roughly 240 pages are written in an alphabet no one has identified, beside drawings of plants almost no one can clearly name, fold-out wheels, circles of stars and pools of bathing figures. In 2009 the University of Arizona carbon dated its calfskin pages to between 1404 and 1438. Who made it is unknown. But a faded name added long after to its first page, legible only under ultraviolet light, leads into the court of an emperor. Part 2 tomorrow. The images are pages of the manuscript itself, all public domain.\n\nFollow for part 2.\n\n#voynichmanuscript #voynich #mystery #unsolvedmystery #history #codebreaking #manuscript #stillunsolved",
 titletxt="Part 1/3: A book dated to the early 1400s. No one has ever proved they can read a word of it.")
P[2]=dict(title="The Book No One Can Read (part 2 of 3)",subtitle="Prague · Rome · London · part 2 of 3",
 beats=[
 ("B01","Emperor Rudolf the Second reportedly paid six hundred ducats for the Voynich manuscript, a book no one can read.","600 DUCATS",True,"PAINTING, 1606-08, Hans von Aachen: portrait of Emperor Rudolf II. A portrait of the emperor; not a picture of any purchase."),
 ("B02","Its first page bears a faded name, legible under ultraviolet light: Jacobus de Tepenec, a pharmacist at the emperor's court.","A FADED\nNAME",False,"MANUSCRIPT PAGE (lower part), Voynich manuscript folio 1r, normal light: faded script and red marks. The Tepenec name is NOT legible in this photograph (it shows only under ultraviolet light). Same page as part 1's last picture (the serial's one cross-part reuse)."),
 ("B03","In sixteen sixty-five or six, the scholar Marcus Marci sent it to Rome. His letter is still with it.","SENT TO\nROME",False,"ENGRAVING, 1772, Johann Balzer: portrait of Johannes Marcus Marci in an oval, his name on the plinth. Made a century after his death; NOT his letter."),
 ("B04","It went to Athanasius Kircher, who claimed to read Egyptian hieroglyphs. No reading from him is on record.","NO READING\nON RECORD",False,"ENGRAVING, 1655, Cornelis Bloemaert: portrait of Athanasius Kircher, Jesuit, with Latin caption. A portrait; NOT showing the manuscript."),
 ("B05","In nineteen twelve it surfaced near Rome. A London book dealer, Wilfrid Voynich, bought it from Jesuits.","WILFRID\nVOYNICH",False,"PHOTOGRAPH, circa 1899 (credited Campbell & Gray, from a printed page): Wilfrid Voynich at his desk among books in his Soho Square shop, London. Taken about 13 years BEFORE he bought the manuscript; the large book on his desk is NOT the Voynich manuscript."),
 ("B06","He died in nineteen thirty without ever learning what it said. Could codebreakers do better?","AND THE\nCODEBREAKERS?",True,"MANUSCRIPT PAGE, Voynich manuscript folio 93r (Commons image 167): a tall plant with green leaves and a dotted round flower head beside lines of script. The book itself."),
 ],
 facts=[
 ("Marci's letter (1665 or 1666) reports that Emperor Rudolf II was said to have paid 600 ducats for the book; Marci suspended judgement ('An emperor was said to have paid six hundred ducats')",[WP,BEI,'https://www.nybooks.com/articles/2017/04/20/voynich-manuscript-secret-knowledge-or-hoax/','https://ceur-ws.org/Vol-3313/paper16.pdf']),
 ("The name of Jacobus Horcicky de Tepenec on folio 1r has faded and is legible under ultraviolet light; he was a pharmacist/chemist connected with Rudolf II's court; the name does not match his known signature and may have been added later ('bears a faded name' is not proof he owned it)",[WP,BEI,'https://www.voynich.nu/history.html']),
 ("Johannes Marcus Marci of Prague sent the manuscript to Athanasius Kircher in Rome in 1665 or 1666, with a letter that is still kept with the manuscript",[WP,BEI,'https://www.nybooks.com/articles/2017/04/20/voynich-manuscript-secret-knowledge-or-hoax/']),
 ("Kircher, a Jesuit scholar at the Collegio Romano, claimed to have deciphered Egyptian hieroglyphs; no reading of the manuscript by him is recorded",[WP,HIS,'https://en.wikipedia.org/wiki/Athanasius_Kircher','https://www.nybooks.com/articles/2017/04/20/voynich-manuscript-secret-knowledge-or-hoax/']),
 ("In 1912 Wilfrid Voynich, an antiquarian book dealer with a shop in London's Soho Square, bought the manuscript from the Jesuits near Rome (long assumed to be the college at Villa Mondragone, Frascati; current research places the book at Villa Torlonia, Castel Gandolfo)",[BEI,WP,HIS,'https://en.wikipedia.org/wiki/Wilfrid_Voynich','https://www.voynich.nu/history.html']),
 ("Voynich died in New York on 19 March 1930; the manuscript had not been deciphered",['https://en.wikipedia.org/wiki/Wilfrid_Voynich',BEI,WP]),
 ("Codebreakers kept at it ('Could codebreakers do better?'): Newbold's 1921 claim came while Voynich lived; William Friedman's study group began work in 1944",[WP,'https://ic.unicamp.br/~stolfi/EXPORT/projects/voynich/mirror/reeds/docs/FSGminutes.txt']),
 UNS,
 ],
 caption="Part 2 of 3. The Voynich manuscript is a book no one has ever proved they can read, its pages dated to the early 1400s. A letter kept with it says Emperor Rudolf II was said to have paid 600 ducats for it. On its first page, legible only under ultraviolet light, is the faded name of Jacobus de Tepenec, a pharmacist connected with Rudolf's court. In 1665 or 1666 the Prague scholar Marcus Marci sent it to Athanasius Kircher in Rome, who claimed to read Egyptian hieroglyphs; no reading from him is on record. In 1912 the London book dealer Wilfrid Voynich bought it from the Jesuits near Rome. He died in 1930 without learning what it said. Part 3 tomorrow. The images are portraits from the 1600s, 1655 and 1772, a photograph of Voynich in his shop around 1899, and pages of the manuscript, all public domain.\n\nFollow for part 3.\n\n#voynichmanuscript #voynich #rudolfII #athanasiuskircher #history #mystery #unsolvedmystery #stillunsolved",
 titletxt="Part 2/3: An emperor was said to have paid 600 ducats for the Voynich manuscript. No one can read it.")
P[3]=dict(title="The Book No One Can Read (part 3 of 3)",subtitle="The codebreakers · 1921 to 2026 · part 3 of 3",
 beats=[
 ("B01","William Friedman, whose team broke Japan's Purple cipher, spent decades on the Voynich manuscript. He admitted defeat.","DECADES\nNO ANSWER",True,"PHOTOGRAPH, undated, US Government: portrait of William F. Friedman in a bow tie. A portrait; NOT taken while working on the manuscript."),
 ("B02","Back in nineteen twenty-one, a professor announced that tiny marks inside each letter hid a Greek shorthand.","A SECRET\nSHORTHAND?",False,"MANUSCRIPT PAGE (detail), Voynich manuscript (Commons image 144, bathing section): lines of the unknown script. NOT a microscope view."),
 ("B03","His method was later taken apart. The marks were only cracks in the ink as it dried.","ONLY\nCRACKS",False,"MANUSCRIPT PAGE (detail), Voynich manuscript folio 77r (Commons image 139): lines of the unknown script. NOT a magnified image of the cracks."),
 ("B04","In twenty twenty-five, a playing-card cipher was shown to make text much like this. It still unlocks no page.","A CARD\nCIPHER",False,"MANUSCRIPT PAGE, Voynich manuscript recipes section (Commons image 191): a dense page of the unknown script in short paragraphs, each marked by a small star in the margin. The book itself; NOT output of the 2025 cipher."),
 ("B05","The book is at Yale now, its pages perhaps bound out of order. Who wrote it, and what it says, are still unknown.","AT YALE",False,"PHOTOGRAPH, the limp vellum front cover of the Voynich manuscript, shown whole on black. The cover is NOT original to the book."),
 ],
 facts=[
 ("William F. Friedman led the US Army team (with Frank Rowlett) that broke Japan's Purple cipher in 1940",['https://en.wikipedia.org/wiki/William_F._Friedman',HIS,'https://www.mentalfloss.com/article/62439/most-secretive-book-history']),
 ("Friedman studied the Voynich manuscript for decades and failed to decipher it ('after four decades of study he finally had to admit defeat')",['https://en.wikipedia.org/wiki/William_F._Friedman','https://www.mentalfloss.com/article/62439/most-secretive-book-history',HIS]),
 ("In 1921 William Romaine Newbold, a University of Pennsylvania professor, claimed the letters were built from tiny marks forming an ancient Greek shorthand",[WP,'https://en.wikipedia.org/wiki/William_Romaine_Newbold',HIS]),
 ("His method was refuted (John Manly, 1931); the marks were artefacts of ink cracking as it dried on the vellum",[WP,'https://media.defense.gov/2021/Jul/13/2002761428/-1/-1/0/PROCEEDINGS-OF-A-SEMINAR-30-NOVEMBER-1976.PDF']),
 ("In 2025 Michael Greshko published the Naibbe cipher (Cryptologia), which uses playing cards to encrypt Latin or Italian into Voynich-like text; he says it cannot be exactly how the manuscript was made and it decodes nothing in it",['https://www.theartnewspaper.com/2026/01/07/can-a-new-cipher-help-to-explain-the-mysterious-voynich-manuscript','https://tandfonline.com/doi/full/10.1080/01611194.2025.2566408',WP]),
 ("The manuscript has been at Yale's Beinecke Library since 1969 (given by H. P. Kraus)",[BEI,WP,HIS]),
 ("Many leaves were reordered during the book's history; a 2026 study (Layfield and Davis, Digital Medievalist) argues it was bound out of its original order ('perhaps bound out of order')",[WP,'https://www.livescience.com/archaeology/undeciphered-voynich-manuscript-may-have-been-bound-out-of-order-study-finds','https://www.smithsonianmag.com/smart-news/this-mysterious-medieval-manuscript-has-stumped-scholars-for-well-over-a-century-could-its-pages-have-been-bound-out-of-order-this-whole-time-180989737/']),
 ("Its author and the meaning of its text are unknown ('still unknown', 'Still unsolved.')",[BEI,WP]),
 UNS,
 ],
 caption="Part 3 of 3. William Friedman, whose team broke Japan's Purple cipher in 1940, spent decades on the Voynich manuscript and admitted defeat. Back in 1921, the professor William Newbold announced that tiny marks inside each letter hid a Greek shorthand; his method was later taken apart, and the marks proved to be cracks in the drying ink. In 2025 a researcher showed that a cipher worked with playing cards can produce text much like it, but that cipher reads none of its pages. The book has been at Yale's Beinecke Library since 1969, and its pages may have been bound out of order. Who wrote it, and what it says, are still unknown. The images are a US Government portrait of Friedman, and pages and the cover of the manuscript, all public domain.\n\nStill unsolved.\n\n#voynichmanuscript #voynich #williamfriedman #codebreaking #cryptography #history #mystery #stillunsolved",
 titletxt="Part 3/3: The codebreakers took on the Voynich manuscript. No one has proved what a word of it says.")
CROPS=json.load(open(B+'srvoynich_work/crops.json'))
for n,p in P.items():
    film=f'srvoynich{n}'; beats=[];src=[]
    for (bid,vo,cap,amb,pic) in p['beats']:
        b=dict(id=bid,vtype="still",vo=vo,cap=cap,img=bid,picture=pic)
        if amb: b['amber']=True
        beats.append(b)
        k=CROPS[film][bid][0]; f,lic,licu,auth,date=SRC[k]; r=CR[f'{film}/{bid}']
        c916=r['c916']
        if film=='srvoynich3' and bid=='B05': c916="letterbox: full cover scaled x0.975 (Lanczos) to 1080x1497, pasted at y=80 on black 1080x1920"
        src.append(dict(img=bid,commons_file="File:"+f,url=W+"File:"+f.replace(' ','_'),file_url=fu(f),licence=lic,licence_url=licu,author=auth,date=date,depicts=pic,orig_size=f"{r['orig'][0]}x{r['orig'][1]}",crop=r['band'],crop916=c916))
    end={"vo":"Part two, tomorrow. Follow so you see it.","cap":"PART 2\nTOMORROW","amber":True} if n==1 else ({"vo":"Part three, tomorrow. Follow so you see it.","cap":"PART 3\nTOMORROW","amber":True} if n==2 else {"vo":"Still unsolved.","cap":"STILL\nUNSOLVED","amber":True})
    sj=dict(title=p['title'],subtitle=p['subtitle'],voice="Ara",voice_instructions=VI,grade="real public-domain archival images (see images_source)",concept="serial",series="srvoynich",part=n,beats=beats,end_beat=end,
            facts=[dict(claim=c,sources=s) for c,s in p['facts']],images_source=src,
            images_note="Real public-domain pictures from Wikimedia Commons (licences read from the Commons API 2026-12-30; files fetched from upload.wikimedia.org); plain crop + Lanczos resize only, no AI fill, no retouching; images916 = hand-chosen 9:16 crops (scale <= 1.6x).")
    json.dump(sj,open(B+film+'/script.json','w'),indent=1,ensure_ascii=False)
    su=dict(out=f"short-su-{film}",concept="serial",series="srvoynich",part=n,badge=f"PART {n}/3",kicker="VOYNICH MANUSCRIPT",frame="bleed",voice="Ara",voice_instructions=VI,
            beats=[dict(src=film,img=b['id'],vo=b['vo'],cap=b['cap'],**({'amber':True} if b.get('amber') else {})) for b in beats]+[end],brand="STILL UNSOLVED",footer="archive images · public domain")
    json.dump(su,open(B+f'shorts/su-{film}.json','w'),indent=1,ensure_ascii=False)
    open(B+film+'/caption.txt','w').write(p['caption']+'\n'); open(B+film+'/title.txt','w').write(p['titletxt']+'\n')
    words=sum(len(b['vo'].split()) for b in beats)
    print(film,'VO words',words,[len(b['vo'].split()) for b in beats],'title',len(p['titletxt']))
