from config import *
s=(root/'chapter11.tex').read_text()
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
s=s.replace('M_',r'\mathrm{M}_').replace('$R$',r'$\mathrm{R}$').replace('i. e. ','i.e.~').replace('(i.e upstream','(i.e.~upstream')
edit(424,('curl v = 0',r'$\nabla\times\mathbf v=0$'))
edit(425,(r"$\rho' = c^2",r"$p' = c^2"))
edit(441,(r'\phi - \alpha_1 = \frac{1}{2}',r'\phi - \alpha_1 = \frac{1}{4}'))
Path('chapter11.tex').write_text(s)
