from config import *
s=(root/'chapter13.tex').read_text()
def page(n,fn):
 global s
 m=re.search(r'% Source PDF '+str(n)+r'\n.*?(?=% Source PDF |\Z)',s,re.S)
 if m:s=s[:m.start()]+fn(m[0])+s[m.end():]
def edit(i,*pairs):
 def replace(t):
  for x,y in pairs:
   if x not in t:print(i,'missing',x[:45])
   t=t.replace(x,y)
  return t
 page(i,replace)
s=s.replace('M_',r'\mathrm{M}_')
edit(479,(r'\frac{k}{2} < k < \frac{1}{2}',r'\frac{3}{4} < k < \frac{11}{12}'))
edit(480,(r'r^{-\frac{1}{2}}',r'r^{-3/4}'))
edit(483,(r'\sqrt{2(8/\pi)(V/3l^4)^{1/2}[x(l-x)]^{3/4}}',r'\sqrt{2}(8/\pi)(V/3l^4)^{1/2}[x(l-x)]^{3/4}'))
edit(486,("and $Bb'$ are shock","and $Bb$ are shock"))
edit(489,(r'\alpha_*^{-1/2}\tag',r'\alpha_*\tag'))
edit(491,(r'v_x(v \cdot',r'v_x(\mathbf{v} \cdot'))
Path('chapter13.tex').write_text(s)
