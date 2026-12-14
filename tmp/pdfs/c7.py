from config import *
s=(root/'chapter7.tex').read_text()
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
edit(250,('-- grad $p$',r'$-\nabla p$'))
edit(252,(r"(1 + z'^2)^{\frac{1}{2}}",r"(1 + z'^2)^{3/2}"),(r'\sqrt{2a}',r'\sqrt{2}a'))
edit(253,(r'\frac{1}{2}gz(3',r'\frac{1}{6}gz(3'),(r'\frac{1}{2}\rho \frac{\dd \zeta',r'\frac{1}{3}\rho \frac{\dd \zeta'),(r'\frac{1}{2}\zeta^2 \frac',r'\frac{1}{4}\zeta^2 \frac'),(r'\frac{4}{3}',r'\frac{3}{4}'),(r'\rho^{-\frac{1}{2}}',r'\rho^{-1/4}'))
def note(t):
 a,b=t.split(r'\fn{In the remainder')
 return a.replace(r'coordinates $r,',r'coordinates\fn{In the remainder'+b.strip()+r' $r,')+'\n'
page(254,note)
edit(255,('= 0\\]\nfor $r = R$. (62.6)',r'=0\quad\text{for }r=R.\tag{62.6}\]'))
edit(258,(r'\eta\pi^2} \dd x \sum',r'\eta\pi^2}\frac{\dd\alpha}{\dd x} \sum'))
edit(259,(r'\bar{E}_{\text{kin}}',r'\overline{\dot E}_{\text{kin}}'),(r'\sqrt{\left(\frac{1}{2}\rho\eta\omega\right)|k\phi_0|^2}',r'\sqrt{\tfrac18\rho\eta\omega}\,|k\phi_0|^2'),(r'\int v^2',r'\int \overline{v^2}'),(r'\sqrt{2\alpha^{1/3}\rho^{1/6}}',r'\sqrt{2}\alpha^{1/3}\rho^{1/6}'),(r'\sqrt{2\rho^{3/4}}',r'\sqrt{2}\rho^{3/4}'))
Path('chapter7.tex').write_text(s)
