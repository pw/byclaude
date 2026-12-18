"""timing.py: shot starts shared by render.py and sound.py. Builds like the first film: a held open, quick middle
exhibits, a longer beat on the open stairs, a long hold on the riverbank, a long hold on the stamp."""
LENS = [3.8, 3.0, 3.0, 2.8, 3.8, 6.4, 5.0]   # open(ticket), note, demand, tie, stairs, river, stamp
T = [0.0]
for d in LENS[:-1]: T.append(round(T[-1] + d, 2))
END = round(T[-1] + LENS[-1], 2)
STAMP_AT = T[6] + 0.7
if __name__ == '__main__': print(T, END)
