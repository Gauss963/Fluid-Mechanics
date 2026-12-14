from config import *
from collections import Counter
text='\n'.join(Path('chapter%d.tex'%i).read_text() for i in range(1,17))
words=Counter(re.findall(r'(?<!\\)\b[a-zA-Z]+\b',text.lower()))
dic=set(Path('/usr/share/dict/words').read_text().lower().splitlines())
seen=set()
for i,t in re.findall(r'% Source PDF (\d+)\n(.*?)(?=% Source PDF|\Z)',text,re.S):
 for m in re.finditer(r'(?<!\\)\b[a-zA-Z]{4,}\b',t):
  w=m[0].lower()
  if w in dic or w in seen:continue
  if any(words[w[:k]]>=2 and words[w[k:]]>=2 and (w[k:] not in ('es','ed','ly','ing')) for k in range(2,len(w)-1)):
   print(i,w,end=' ');seen.add(w)
print()
