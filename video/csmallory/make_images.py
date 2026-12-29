# csmallory: crops (plain crop + Lanczos) + the one code-drawn beat. Sources in ./src (fetched from Commons) (see script.json images_source).
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from cslib import *
D = Path(__file__).parent; S = D / "src"
CROPS = {  # beat: (source key, box x0,y0,x1,y1 in the fetched file's pixels) ; pad=(scale, top) for the un-croppable portrait
 "B01": ("sfa", (1080, 380, 1800, 1660)),
 "B02": ("sfa", (650, 0, 2160, 2685)),
 "B03": ("rol", (960, 100, 1720, 1451)),
 "B04": ("irv", None, (1.6, 230)),
 "B05": ("vpk", (1000, 0, 3200, 3911)),
 "B06": ("g26", (523, 400, 1327, 1830)),
 "B07": ("woll", (1000, 0, 2600, 2844)),
 "B08": ("eur", (1580, 250, 2278, 1490)),
 "B09": ("woll", (300, 2000, 2100, 5200)),
 "B10": ("woll", (2000, 300, 3300, 2611)),
 "B12": ("iss", (1300, 600, 2402, 2559)),
 "B13": ("g10", (580, 385, 1421, 1880)),
 "B14": ("rongbuk", (700, 0, 1418, 1277)),
 "B15": ("rol", (2040, 100, 2740, 1344)),
 "B16": ("eur", (1300, 0, 2116, 1450)),
 "B17": ("g11", (530, 380, 1368, 1870)),
 "B18": ("vpk", (2100, 1390, 3200, 3346)),
 "B19": ("iss", (100, 1300, 850, 2633)),
 "B20": ("merton", (230, 100, 905, 1300)),
 "B21": ("map3d", (1075, 300, 2526, 2880)),
 "B22": ("sfa", (1050, 350, 2050, 2128)),
}
def draw_altitude(out):
    """B11: altitude scale. Data: summit 29,032 ft (8,848.86 m, 2020 China-Nepal survey); Camp VI 8,138 m = c. 26,700 ft (Norton, 1924);
    last sighting about 800 ft below the summit (Odell's reckoning, 8 June 1924)."""
    img, d = ground()
    top_ft, bot_ft, y0, y1 = 29250, 26600, 300, 1230
    Y = lambda ft: y0 + (top_ft - ft) * (y1 - y0) / (top_ft - bot_ft)
    ax = 210
    d.line([(ax, Y(top_ft)), (ax, Y(bot_ft))], fill=MUTE, width=5)
    fs = F("IBMPlexMono-SemiBold.ttf", 30)
    for ft in range(26600, 29251, 200):
        d.line([(ax - 18, Y(ft)), (ax, Y(ft))], fill=MUTE, width=3)
        if ft % 1000 == 0: d.text((ax - 28, Y(ft)), f"{ft//1000},000", font=fs, fill=MUTE, anchor="rm")
    A = lambda s: F("Anton-Regular.ttf", s)
    def mark(ft, l1, l2, col):
        y = Y(ft); d.line([(ax, y), (ax + 90, y)], fill=col, width=6)
        d.text((ax + 110, y + 6), l1, font=A(92), fill=col, anchor="ls")
        d.text((ax + 112, y + 22), l2, font=F("IBMPlexMono-SemiBold.ttf", 34), fill=col, anchor="lt")
    mark(29032, "SUMMIT", "29,032 FT", INK)
    mark(28232, "LAST SEEN", "12:50, 8 JUNE 1924", AMBER)
    mark(26700, "CAMP VI", "c. 26,700 FT", MUTE)
    for dx in (0, 40):
        d.ellipse([ax + 30 + dx, Y(28232) - 70, ax + 62 + dx, Y(28232) - 38], fill=AMBER)
    bx = 850; d.line([(bx, Y(29032)), (bx, Y(28232))], fill=AMBER, width=6)
    for ft in (29032, 28232): d.line([(bx - 30, Y(ft)), (bx, Y(ft))], fill=AMBER, width=6)
    d.text((bx + 14, (Y(29032) + Y(28232)) / 2), "800", font=A(86), fill=AMBER, anchor="lm")
    d.text((bx + 16, (Y(29032) + Y(28232)) / 2 + 58), "FT", font=A(50), fill=AMBER, anchor="lm")
    d.text((70, 1268), "FEET ABOVE SEA LEVEL. SUMMIT: 2020 SURVEY.\nLAST SEEN: ABOUT 800 FT BELOW THE TOP,\nAS NOEL ODELL RECKONED IT.", font=F("IBMPlexMono-Medium.ttf", 26), fill=MUTE, spacing=8)
    img.save(out)
if __name__ == "__main__":
    for b, spec in CROPS.items():
        k, box = spec[0], spec[1]; pad = spec[2] if len(spec) > 2 else None
        sc = crop916(S / f"{k}.img", box, D / "images916" / f"{b}.png", D / "images" / f"{b}.png", pad=pad)
        print(b, k, box, f"scale {sc:.2f}", "OVER 1.6" if sc > 1.6 else "")
    draw_altitude(D / "images916" / "B11.png"); draw_altitude(D / "images" / "B11.png"); print("B11 drawn")
