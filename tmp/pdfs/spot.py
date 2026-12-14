from config import *
pages=json.loads((root/'lines.json').read_text())
s='\n'.join(Path('chapter%d.tex'%i).read_text() for i in range(1,17))
for n,w in [(85,'cross'),(111,'section'),(150,'right'),(164,'known'),(173,'except'),(253,'uniform'),(254,'remainder'),(300,'averaged'),(400,'radial')]:
 t=' '.join(t for x,y,r,b,t in pages[n-1] if y>61)
 u=s.split('%% Source PDF %d\n'%n)[1].split('% Source PDF ')[0]
 a=t.lower().index(w);print(n,t[a-56:a+88])
 for f in re.findall(r'\b[a-z]{5,}',t[a-32:a+53]):
  b=u.find(f)
  if b>0:print(u[max(0,b-55):b+164]);break
