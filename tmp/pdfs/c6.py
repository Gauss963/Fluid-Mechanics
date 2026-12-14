from config import *
s=(root/'chapter6.tex').read_text()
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
page(237,lambda t:re.sub(r'(?<![a-zA-Z\\])v(?![\^a-zA-Z])',lambda m:r'\mathbf{v}',t).replace(r'\dd f',r'\dd \mathbf{f}'))
s=s.replace(r'\dot{i}',r'\mathbf{i}').replace(r'\dot{q}',r'\mathbf{q}').replace(r'\bm{\sigma}\'_',r'\sigma\'_').replace(r'\int_a \sum_a',r'\int \sum_a').replace(r'\dot{\mathbf{i}}',r'\mathbf{i}').replace(r'grad $p$',r'$\nabla p$').replace(r'\bar{r}^2',r'\overline{r^2}').replace(r'\mathbf{bf}',r'b\mathbf{f}').replace(r'\text{erf}',r'\operatorname{erf}')
edit(240,(r'\begin{aligned}\mathbf{i}',r'\left.\begin{aligned}\mathbf{i}'),(r'\end{aligned}\tag{59.5}',r'\end{aligned}\right\}\tag{59.5}'),(r'\end{aligned}\tag{59.6}',r'\end{aligned}\right.\tag{59.6}'))
edit(243,(r'v_T U/L',r'v_T U l/L'),(r'$v \sim v_T',r'$\nu \sim v_T'),(r'\rho v U',r'\rho \nu U'),(r'\rho \lambda_1 / \rho v D',r'p \lambda_1 / \rho \nu D'))
edit(246,(r'[[\partial w/\partial x]_x]_x',r'[\partial w/\partial x]_{x=0}'))
edit(240,(r'\left.\begin{aligned}\mathbf{i} &= -\alpha T',r'\begin{aligned}\mathbf{i} &= -\alpha T'))
Path('chapter6.tex').write_text(s)
