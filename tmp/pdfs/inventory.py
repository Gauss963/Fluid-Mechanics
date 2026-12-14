from pathlib import Path
import fitz,re
d=fitz.open('Fluid Mechanics note.pdf')
q=Path('tmp/pdfs')
fitz.Pixmap(d,21).save('figures/lifshitz.png')
d[2].get_pixmap(clip=(213,505,277,560),matrix=fitz.Matrix(4,4),colorspace=fitz.csGRAY).save('figures/imprint.png')
lines=[]
with (q/'figlist').open('w') as f,(q/'sections').open('w') as g:
 for n,p in enumerate(d,1):
  ls=[]
  for b in p.get_text('dict',flags=0)['blocks']:
   for l in b['lines']:
    s=''.join(t['text'] for t in l['spans']).strip()
    x,y,r,u=map(round,l['bbox'])
    ls.append([x,y,r,u,s])
    if re.match(r'(?i)f[i1l]g[. ]',s) and len(s)<23:print(n,x,y,s,file=f)
    if re.match(r'§\s*\d{1,3}\.\s*\w',s) and y>60:print(n,s,file=g)
  lines.append(ls)
import json
(q/'lines.json').write_text(json.dumps(lines,ensure_ascii=False))
from render import renders,grid
grid(renders('old','Fluid Mechanics note.pdf'),'old')
