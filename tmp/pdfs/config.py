from pathlib import Path
import re,json
root=Path('tmp/pdfs')
starts=[10,53,104,166,201,236,247,260,322,370,423,444,476,493,514,524,541]
titles='Ideal Fluids|Viscous Fluids|Turbulence|Boundary Layers|Thermal Conduction in Fluids|Diffusion|Surface Phenomena|Sound|Shock Waves|One-Dimensional Gas Flow|The Intersection of Surfaces of Discontinuity|Two-Dimensional Gas Flow|Flow Past Finite Bodies|Fluid Dynamics of Combustion|Relativistic Fluid Dynamics|Dynamics of Superfluids'.split('|')
sec={2:(11,"Euler's equation"),67:(269,"Geometrical acoustics")}
for l in (root/'sections').read_text().splitlines():
 p,n,t=re.match(r'(\d+) §\s*(\d+)\.\s*(.*)',l).groups()
 sec.setdefault(int(n),(int(p),t))
sec[30]=(117,'Quasi-periodic flow and frequency locking')
sec[113]=(441,'Flow past a conical obstacle')
sec[119]=(461,'Solutions of the Euler-Tricomi equation near non-singular points of the sonic surface')
assert sorted(sec)==list(range(1,142))
sections=[sec[i][1] for i in sorted(sec)]
sp=[sec[i][0] for i in sorted(sec)]
figs={13:(107,201),49:(298,155)}
for l in (root/'figlist').read_text().splitlines():
 if '125a' in l:continue
 a,b,c,*_,n=l.replace('Ill','111').split()
 figs[int(n)]=(int(a),int(c))
assert sorted(figs)==list(range(1,137))
figpages=[figs[i][0] for i in sorted(figs)]
def plate(a,b,w=390,c=3):
 import pics
 lines=json.loads((root/'lines.json').read_text())
 cells=[]
 for j in range(a,b+1):
  p,y=figs[j]
  top=max([u for x,t,r,u,s in lines[p-1] if u<y-30 and (len(s)>15 or 'FIG.' in s)]+[63])
  cells.append([p,y+6,y+5-top,57,442])
 pics.sheet(cells,w,c)
