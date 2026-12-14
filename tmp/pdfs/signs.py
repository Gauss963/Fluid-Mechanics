from pathlib import Path
import re
for i in range(1,17):
 p=Path('chapter%d.tex'%i);s=p.read_text()
 for n,l in enumerate(s.splitlines(),1):
  for m in re.finditer(r'([+\-=])\s*\\\\(?:\[[^]]*\])?\s*&?\s*(?:\\q?quad\s*)?(?:\{\})?([+\-=])',l):
   print(i,n,l[max(m.start()-16,0):m.end()+13])
