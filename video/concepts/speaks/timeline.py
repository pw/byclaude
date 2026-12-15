"""timeline.py: shared timing from the voice files. Line i plays at START[i]; the stamp follows the last line."""
import json, subprocess
LINES = json.load(open('narration.json'))
def dur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
DUR_VO = [dur(f'vo/{i:02d}.mp3') for i in range(len(LINES))]
GAP, LEAD = 0.32, 0.12
START = []; t = LEAD
for d in DUR_VO: START.append(round(t, 3)); t += d + GAP
STAMP = round(START[-1] + DUR_VO[-1] + 0.25, 3)
TOTAL = round(STAMP + 2.0, 3)
# picture i is on screen from CUT[i] (a little before its line) to CUT[i+1]
CUT = [0.0] + [round(s - 0.35, 3) for s in START[1:]]
if __name__ == '__main__': print(START, STAMP, TOTAL)
