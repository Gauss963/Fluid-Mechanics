from config import *
s=(root/'chapter16.tex').read_text()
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
for i in (525,527):
 edit(i,(r'$v_',r'$\mathbf{v}_'))
edit(529,(r'+ p v_{0i}',r'+ \rho v_{0i}'),('v_{si} j_{0i}','v_{si} j_{0k}'),(r'\mathbf{v}_s^2','v_s^2'))
edit(530,(r'\mathbf{v}_n + \\ & +',r'\mathbf{v}_n \\ & {}+'),(r'\mathbf{v}_n^2','v_n^2'),(r'\rho w V',r'\rho \mathbf{w} V'))
edit(533,(r'\mathbf{v}_s^2','v_s^2'),(r'\Omega \times',r'\bm{\Omega} \times'),(r"(\Pi' \mathbf{v}_n) +",r"(\Pi' \mathbf{v}_n) \} +"),(r'x_k \},\tag',r'x_k,\tag'),(r'\left( \rho_s \mathbf{v}_n',r'\left( \rho s \mathbf{v}_n'))
edit(534,('w_1 w_k','w_i w_k'))
edit(535,(r'T_0 = \frac{\rho_n}{\rho_s}',r'T_0 = \frac{\rho_n}{\rho s}'))
edit(537,(r'c \rho_n)_s',r'c \rho_n)'),(r'c \rho_p)_p',r'c_p \rho)'),(r'\\ \text{and} & a_2',r'\\ \text{and}\quad a_2'),(r'related by $c = 3s',r'related by\fn{These formulae are easily derived from those for the thermodynamic quantities of helium II (SP 2, \S{}\S{}22, 23).} $c = 3s'))
page(537,lambda t:t[:t.rfind(r'\fn{These')].rstrip()+'\n\n')
edit(540,(r'($v_n = 0',r'($\mathbf{v}_n = 0'),(r'\cdot  v_s',r'\cdot  \mathbf{v}_s'),(r'\dot{v}_s',r'\dot{\mathbf{v}}_s'),('eliminating $v_s',r'eliminating $\mathbf{v}_s'),(r"\beta' - u^2",r"\ddot{p}' - u^2"),(r'\frac{\delta}{3}',r'\tfrac{4}{3}'))
edit(534,(r'\[2R = \frac',r'\[\begin{aligned}2R &= \frac'),(r')^2 + 2\zeta_1',r')^2 \\ &\quad {}+ 2\zeta_1'),(r';\tag{140.10}',r';\end{aligned}\tag{140.10}'))
edit(533,(r'\[T \left\{ \frac{\partial (\rho s)}{\partial t} + \nabla\cdot  (\rho s \mathbf{v}_n) \right\} = -',r'\[\begin{aligned}T \left\{ \frac{\partial (\rho s)}{\partial t} + \nabla\cdot  (\rho s \mathbf{v}_n) \right\} &= -'),(r"\} + \phi' \nabla",r"\} \\ &\quad {}+ \phi' \nabla"),(r',\tag{140.4}',r',\end{aligned}\tag{140.4}'))
edit(537,(r'\text{and}\quad a_2','a_2'))
edit(539,(r'\[\left[ -\rho s + U w',r'\[\begin{aligned} &\left[ -\rho s + U w'),(r"+ [\rho_n U -",r"\\ &\quad {}+ [\rho_n U -"),(r'.\tag{141.17}',r'.\end{aligned}\tag{141.17}'))
Path('chapter16.tex').write_text(s)
