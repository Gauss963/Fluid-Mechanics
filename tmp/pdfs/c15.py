from config import *
s=(root/'chapter15.tex').read_text()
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
edit(514,(r'\dd \mathbf{f}_',r'\dd f_'))
edit(515,(r'\rho v +',r'\rho \mathbf{v} +'),(r'v^2) v',r'v^2) \mathbf{v}'),(r'$\rho v$',r'$\rho \mathbf{v}$'),(r'\rho c^2 v$',r'\rho c^2 \mathbf{v}$'))
edit(517,(r'\text{non-}\tau',r'\mathrm{non\text{-}r}'))
edit(518,(r'(\sigma u^i)_{,i}',r'(\sigma u^i)_{;i}'))
def fixnote(t):
 a,b=t.rsplit(r'\fn{',1)
 return a.replace(r'Td\sigma',r'T\dd \sigma').replace(r'\dd p$; these',r'\dd p$;'+r'\fn{'+b.strip().replace(r'\frac{1}{2}e',r'\frac{1}{3}e')+' these')
page(519,fixnote)
edit(520,('nme +',r'nm\varepsilon +'),('where $e$ is the non',r'where $\varepsilon$ is the non'))
edit(521,(r'\sigma_V',r'\sigma V'),(r'\dd V_i \dd (wV)',r'\dd V$, $\dd (wV)'))
for i in (521,522,523):
 page(i,lambda t:re.sub(r'(?<![A-Za-z])v(?=[_^](?:i|\\alpha))',r'\\nu',t))
edit(522,(r'u_k u^i \frac{\partial u_i}{\partial x^i} - u_i u^i \frac{\partial u_k}{\partial x^i}',r'u_k u^l \frac{\partial u_i}{\partial x^l} - u_i u^l \frac{\partial u_k}{\partial x^l}'),(r'\eta) \frac{\partial u^i}{\partial x^i}',r'\eta) \frac{\partial u^l}{\partial x^l}'))
edit(523,('cwv_',r'cw\nu_'))
Path('chapter15.tex').write_text(s)
