"""timing.py: shot starts shared by render.py and sound.py. The film builds: quick early exhibits, a slower beat on the
empty boat chocks, a long hold in the cabin, a long hold on the stamp."""
LENS = [3.4, 3.0, 3.0, 2.8, 3.4, 6.6, 4.6]   # open, log, cargo, stores, hatch, cabin, stamp
T = [0.0]
for d in LENS[:-1]: T.append(round(T[-1] + d, 2))
END = round(T[-1] + LENS[-1], 2)
STAMP_AT = T[6] + 0.7
if __name__ == '__main__': print(T, END)
