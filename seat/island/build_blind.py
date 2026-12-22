import sys, glob, re
n = int(sys.argv[1])
out = []
for f in sorted(glob.glob('fiction/ch*-draft1.md'))[:n]:
    t = open(f).read()
    title = t.split('\n',1)[0]
    body = t.split('\n---\n',1)[1]
    body = re.split(r'\n---\n+\*\*Note on the draft', body)[0]
    out.append(title + '\n\n' + body.strip() + '\n')
open(f'seat/island/blind-ch1-{n}.md','w').write('\n\n'.join(out))
print(len(out), sum(len(o.split()) for o in out))
