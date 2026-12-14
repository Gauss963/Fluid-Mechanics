from config import *
for i in range(1,17):
 s=Path('chapter%d.tex'%i).read_text()
 for m in re.finditer(r'\\begin\{figure\}.*?\\end\{figure\}',s,re.S):
  a,b=[re.sub(r'(?:% Source PDF \d+\s*\\origpage\{.*?\}%?\s*)','',t).strip() for t in [s[:m.start()],s[m.end():]]]
  if a[-1] not in '.:!?]' or b[:1].islower():print(i,m[0].split('figures/fig')[-1][:3],a[-43:],'|',b[:41])
