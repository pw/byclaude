"""gen.py: painted evidence-table frames for the Mary Celeste concept sample (Nano Banana 3, ledger + cap)."""
import sys, os
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.expanduser('~/HowWeMet/engine'))
import nb3
STYLE = (" Muted hand-painted gouache illustration, visible brushwork, dim warm lamplight from one side, deep shadows, "
         "an archival evidence-room feel, 1870s objects only, nothing modern. Vertical composition with calm empty dark table "
         "surface in the lower third. One unified scene, not a collage. Absolutely no lettering, no writing, no numbers, no labels, "
         "no logos anywhere in the picture.")
P = {
 'slate': "Looking straight down at a dark worn wooden table: a small old wooden-framed writing slate of the kind used as a ship's log in the 1870s, its dark grey surface covered in faint smudged chalk marks that cannot be read, a stub of chalk beside it, a brass ship's lamp at the upper edge of the picture casting warm light.",
 'barrels': "Looking down from above at the dim cargo hold of a wooden sailing ship of the 1870s: many rows of oak barrels with iron hoops packed tightly side by side, lit by a single lantern hanging at the top of the frame, a few barrels in the corner with their lids off and dark empty inside.",
 'stores': "Looking straight down at a dark scarred plank table in the stores room of an 1870s wooden sailing ship: a small open wooden cask filled with thick, plain, pale grey-tan hardtack ship's biscuits, rough and irregular hand-cut slabs with no pattern of holes and no decoration, a few loose slabs on the bare planks; beside it a battered dented tin canister with its lid off, a coarse salt-glazed stoneware water crock with a wooden bung, a chipped white ironstone mug, and a heavy oak water breaker (a small barrel-shaped cask lying on its side). Rope and tarred canvas at one edge. Weathered, practical, sailors' provisions, nothing tidy or pretty, warm lantern light at the top edge.",
 'hatch': "Looking straight down at the wooden deck of an 1870s two-masted sailing ship around a large square cargo hatch with a closed wooden cover: across the hatch sit two empty curved wooden boat chocks, the cradles a ship's boat rests in, with a loose coil of old rope beside them and nothing in them. Grey overcast light, damp planks.",
 'cabin': "Looking down at an angle into a small empty captain's cabin of an 1870s wooden sailing ship: a narrow bunk with a rumpled blanket, a small wooden table, an unlit oil lamp swinging on a hook, a porthole showing grey sea. Nobody in the room. Quiet and still.",
}
def make(name):
    imgs = nb3.image('spend.jsonl', [("text", P[name] + STYLE)], size="2K", aspect="9:16", what=name)
    if imgs: open(f'art/{name}.png', 'wb').write(imgs[0]); return name
names = sys.argv[1:] or [n for n in P if not os.path.exists(f'art/{n}.png')]
with ThreadPoolExecutor(5) as ex:
    for r in ex.map(make, names): print('done', r)
