"""gen.py: painted key frames for the 'thing itself speaks' concept (Voynich in the first person).
Nano Banana 3 via ~/HowWeMet/engine/nb3.py, own ledger spend.jsonl, cap NB3_CAP_USD (1.00).
usage: NB3_CAP_USD=1.00 python3 gen.py [name ...]   (no names = all missing)"""
import sys, os
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.expanduser('~/HowWeMet/engine'))
import nb3
STYLE = (" Dark hand-painted gouache, visible brushwork, deep shadows and warm candlelight, rich and strange, like a frame from "
         "a hand-painted animated film for adults. Tall vertical composition. One unified scene, not a collage. "
         "Any writing on pages is only soft, faded, illegible looping marks, never readable letters or words. "
         "No lettering, no labels, no logos anywhere.")
P = {
 'open': "A very old small book lies open on a dark wooden table at night, lit by a single candle. Its pale vellum pages are crowded "
         "with strange hand-painted plants in faded green and red, with impossible tangled roots, and lines of tiny soft faded looping marks "
         "in brown ink around them. The book fills the middle of the picture, seen slightly from above. Darkness all around, the candle flame "
         "at the upper left, wax dripping. The upper third of the picture is mostly warm darkness.",
 'light': "Close view: a single page of thin old vellum held up in front of a candle flame by two careful gloved hands, the candlelight "
          "glowing through the parchment so its texture and faint veins show, a tiny thin rectangular sliver neatly cut out of the bottom margin. "
          "Faint faded looping brown marks on the page, unreadable. Darkness behind.",
 'plants': "Extreme close view of an old vellum page: a hand-painted plant no botanist could name, with blue and green leaves, a red flower "
           "like an eye, and roots that coil into strange shapes, surrounded by lines of tiny faded brown looping marks that look almost like "
           "writing but are not any alphabet. Candlelight raking across the page so the vellum surface shows. No readable letters.",
 'letter': "On a dark wooden table by candlelight: an old folded letter on yellowed paper with a broken red wax seal, lying half tucked inside "
           "the open cover of a small ancient book, and beside it a small heap of six old gold coins glinting. The letter's writing is faint, "
           "faded and unreadable. Deep shadows, warm gold light.",
 'codebreakers': "A 1940s office at night: a desk lamp with a green shade throws a cone of light onto an old open book with strange plant "
                 "drawings. Around it, stacks of paper covered in pencil grids and columns of unreadable faint scribbles, a pencil, a magnifying "
                 "glass, a cold cup of coffee. A man's hand in a shirt cuff hovers above the page holding the magnifier, not touching it. "
                 "Nobody's face visible. Darkness beyond the lamp.",
 'close': "The same very old small book now closed, lying alone on a dark wooden table, a candle burned down to a stub beside it, a thin "
          "thread of smoke rising from the just-extinguished wick. Only a faint glow remains on the worn leather-and-vellum cover. "
          "The lower half of the picture is calm deep darkness.",
}
def make(name):
    imgs = nb3.image('spend.jsonl', [("text", P[name] + STYLE)], size="2K", aspect="9:16", what=name)
    if imgs: open(f'art/{name}.png', 'wb').write(imgs[0]); return name
names = sys.argv[1:] or [n for n in P if not os.path.exists(f'art/{n}.png')]
with ThreadPoolExecutor(6) as ex:
    for r in ex.map(make, names): print('done', r)
