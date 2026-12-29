# csvangogh: crops (plain crop + Lanczos) + four code-drawn beats. Sources in ./src (fetched from Commons) (see script.json images_source).
import sys, calendar
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from cslib import *
D = Path(__file__).parent; S = D / "src"
CROPS = {
 "B01": ("repro", (550, 0, 2278, 3072)),
 "B02": ("arena", (556, 40, 1323, 1404)),
 "B03": ("yellow", (1274, 0, 2950, 2979)),
 "B04": ("repro", (900, 450, 1900, 2228)),
 "B05": ("repro", (1500, 1000, 2175, 2200)),
 "B06": ("gugg", (700, 0, 1987, 2288)),
 "B07": ("zeno", (830, 0, 1623, 1410)),
 "B08": ("zeno", (1350, 166, 2050, 1410)),
 "B09": ("manet", (830, 0, 1697, 1541)),
 "B10": ("kainit", (480, 0, 1044, 1002)),
 "B12": ("kainit", (1000, 0, 1564, 1002)),
 "B16": ("zeno", (0, 0, 793, 1410)),
 "B17": ("luther", (470, 300, 1770, 2611)),
 "B18": ("luther", (720, 600, 1520, 2022)),
 "B19": ("repro", (0, 0, 1000, 1778)),
 "B20": ("repro", (1900, 0, 2760, 1529)),
 "B21": ("repro", (1300, 1116, 2400, 3072)),
 "B22": ("repro", (1050, 700, 1725, 1900)),
}
A = lambda s: F("Anton-Regular.ttf", s); M = lambda s: F("IBMPlexMono-SemiBold.ttf", s); ML = lambda s: F("IBMPlexMono-Medium.ttf", s)
def src_line(d, text):
    d.text((70, 1262), text, font=ML(25), fill=MUTE, spacing=8)
def draw_depth(out):
    """B11: depth of the Neu-Stassfurt salt mine store. Data: paintings stored about 460 m (1,500 ft) down, shaft six,
    Neu-Stassfurt, about 30 km from Magdeburg (Monuments Men and Women Foundation; The Art Newspaper, 27 Nov 2020)."""
    img, d = ground()
    gy = 330; d.line([(60, gy), (1020, gy)], fill=INK, width=5)
    d.text((70, gy - 20), "STASSFURT", font=A(70), fill=INK, anchor="ls")
    d.text((1010, gy - 24), "GROUND LEVEL", font=M(28), fill=MUTE, anchor="rs")
    sx0, sx1, by = 560, 640, 1120
    d.rectangle([sx0, gy, sx1, by], outline=MUTE, width=4)
    for y in range(gy + 40, by, 60): d.line([(sx0, y), (sx1, y)], fill=GRID, width=2)
    d.rectangle([sx1, by - 90, 960, by], outline=AMBER, width=5)
    for i in range(4):  # stacked crates
        x = sx1 + 30 + i * 75; d.rectangle([x, by - 70, x + 60, by - 12], fill=(60, 48, 30), outline=AMBER, width=2)
    d.line([(300, gy), (300, by)], fill=AMBER, width=5)
    for y in (gy, by): d.line([(280, y), (320, y)], fill=AMBER, width=5)
    d.text((280, (gy + by) // 2 - 40), "1,500", font=A(110), fill=AMBER, anchor="rm")
    d.text((280, (gy + by) // 2 + 50), "FEET", font=A(60), fill=AMBER, anchor="rm")
    d.text((280, (gy + by) // 2 + 110), "(460 M)", font=M(30), fill=AMBER, anchor="rm")
    d.text((sx0 - 10, gy + 30), "SHAFT SIX", font=M(28), fill=MUTE, anchor="rt")
    src_line(d, "NEU-STASSFURT SALT MINE, ABOUT 30 KM FROM MAGDEBURG.\nSOURCE: MONUMENTS MEN AND WOMEN FOUNDATION;\nTHE ART NEWSPAPER (2020). NOT TO SCALE ACROSS.")
    img.save(out)
def month(d, x0, y0, yr, mo, fire, cell=70):
    d.text((x0, y0), calendar.month_name[mo].upper() + f" {yr}", font=A(76), fill=INK)
    for i, w in enumerate("MTWTFSS"): d.text((x0 + i * cell + cell // 2, y0 + 120), w, font=M(28), fill=MUTE, anchor="mm")
    for r, wk in enumerate(calendar.Calendar(0).monthdayscalendar(yr, mo)):
        for c, day in enumerate(wk):
            if not day: continue
            cx, cy = x0 + c * cell + cell // 2, y0 + 180 + r * cell
            on = fire(mo, day)
            if on: d.rectangle([cx - cell // 2 + 3, cy - cell // 2 + 3, cx + cell // 2 - 3, cy + cell // 2 - 3], fill=on)
            d.text((cx, cy), str(day), font=M(32), fill=(20, 16, 10) if on else MUTE, anchor="mm")
def draw_calendar(out, second):
    """B13/B14: the two 1945 fires. Data: US troops reached the mine at noon on 12 April 1945; a fire broke out hours later
    and lasted four days (12-15 April); a second fire began on 30 April and lasted two weeks (to about 13 May)
    (Monuments Men and Women Foundation; The Art Newspaper, 27 Nov 2020)."""
    img, d = ground()
    DIM = (120, 84, 32)
    def fire(mo, day):
        if mo == 4 and 12 <= day <= 15: return DIM if second else AMBER
        if second and ((mo == 4 and day == 30) or (mo == 5 and day <= 13)): return AMBER
        return None
    month(d, 30, 240, 1945, 4, fire); month(d, 30 + 7 * 70 + 40, 240, 1945, 5, fire)
    lab = "SECOND FIRE: 30 APRIL, ABOUT TWO WEEKS" if second else "FIRST FIRE: 12 APRIL, FOUR DAYS"
    d.text((40, 930), lab, font=M(36), fill=AMBER)
    if second: d.text((40, 990), "FIRST FIRE: 12-15 APRIL", font=M(32), fill=(170, 120, 50))
    src_line(d, "NEU-STASSFURT SALT MINE, 1945.\nSOURCE: MONUMENTS MEN AND WOMEN FOUNDATION;\nTHE ART NEWSPAPER (2020). DATES OF THE SECOND FIRE APPROXIMATE.")
    img.save(out)
def draw_quote(out):
    """B15: Monuments Man Maj. Michael C. Ross visited the mine in May 1945 and noted the contents were 'entirely reduced to ashes' (MMWF)."""
    img, d = ground()
    d.text((80, 300), "\u201c", font=A(260), fill=AMBER)
    y = 520
    for ln in ("ENTIRELY", "REDUCED", "TO ASHES"):
        d.text((90, y), ln, font=A(150), fill=INK); y += 175
    d.text((92, y + 40), "MAJ. MICHAEL C. ROSS, MONUMENTS MAN,\nON THE NEU-STASSFURT STORE, MAY 1945.\nQUOTED BY THE MONUMENTS MEN AND\nWOMEN FOUNDATION.", font=M(28), fill=MUTE, spacing=10)
    img.save(out)
DRAWN = {"B11": draw_depth, "B13": lambda o: draw_calendar(o, False), "B14": lambda o: draw_calendar(o, True), "B15": draw_quote}
if __name__ == "__main__":
    for b, spec in CROPS.items():
        k, box = spec[0], spec[1]; pad = spec[2] if len(spec) > 2 else None
        sc = crop916(S / f"{k}.img", box, D / "images916" / f"{b}.png", D / "images" / f"{b}.png", pad=pad)
        print(b, k, box, f"scale {sc:.2f}", "OVER 1.6" if sc > 1.6 else "")
    for b, fn in DRAWN.items():
        fn(D / "images916" / f"{b}.png"); fn(D / "images" / f"{b}.png"); print(b, "drawn")
