from config import *
import sys,collections
for c in map(int,sys.argv[1:]):
 s=(root/f'chapter{c}.tex').read_text()
 p=0
 for j,l in enumerate(s.splitlines(),1):
  if l.startswith('% Source'): p=l.split()[-1]
  t=l.replace(r'\{','').replace(r'\}','')
  diff=t.count('{')-t.count('}')
  if diff: print(c,p,j,diff,' '.join(re.findall(r'.{0,14}cr.{0,26}',l))[:110] or l[:65])
