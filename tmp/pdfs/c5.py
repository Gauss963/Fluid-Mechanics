from config import *
s=(root/'chapter5.tex').read_text()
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
def maths(n,fn):
 page(n,lambda t:re.sub(r'\$[^$]*\$|\\\[.*?\\\]',lambda m:fn(m[0]),t,flags=re.S))
edit(201,(r'\rho e ',r'\rho \varepsilon '))
edit(204,(r'\rho s v',r'\rho s \mathbf{v}'),(r'v_i}{\partial x_l}',r'v_l}{\partial x_l}'))
edit(206,(r'{v}{2c_p}',r'{\nu}{2c_p}'),(r'$v = \eta',r'$\nu = \eta'))
edit(207,(r'\partial n) \dd \mathbf{f}',r'\partial n) \dd f'))
edit(209,(r"')^2/4\chi t\}",r"')^2]/4\chi t\}"))
edit(210,(r't^{-\frac{1}{2}}',r't^{-3/2}'))
edit(212,(r'\zeta =',r'\xi ='))
maths(212,lambda z:z.replace('v',r'\nu '))
edit(215,(r'(t-\tau)^3} \exp',r'(t-\tau)^{3/2}} \exp'))
edit(216,(r'(t-\tau)^{\frac{1}{2}}',r'(t-\tau)^{3/2}'))
edit(217,(r'-\omega t',r'-\ii\omega t'),('(1-i)',r'(1-\ii)'),(r'+ \mathbf{v} \Delta',r'+ \nu \Delta'),(r'parameters, $\mathbf{v}',r'parameters, $\nu'))
s=re.sub(r'\nAir\n0·733.*?0·044',lambda m:r'''
\begin{center}
\begin{tabular}{@{}l r@{}}
\toprule
Substance & $\mathrm{P}$ at $20\,^\circ\mathrm{C}$\\
\midrule
Air & 0.733\\
Water & 6.75\\
Alcohol & 16.6\\
Glycerine & 7250\\
Mercury & 0.044\\
\bottomrule
\end{tabular}
\end{center}''',s,flags=re.S)
edit(218,(r'$v = \chi',r'$\nu = \chi'),('Ul/v',r'Ul/\nu'),(r'P = v/',r'P = \nu/'),(r'\frac{r}{l}',r'\frac{\mathbf r}{l}'),(r'\frac{v}{U} = f',r'\frac{\mathbf v}{U} = \mathbf f'))
edit(219,(r'\frac{3}{4} \left',r'\frac{3}{4} - \left'),(r'$P = v/',r'$P = \nu/'),(r'well as $v$',r'well as $\nu$'))
s=s.replace(r'\dd eg','deg').replace(r'v_{\text{turb}',r'\nu_{\text{turb}').replace('TURBULENT TEMPERATURE FLUCTUATIONS',r'\subsection*{Turbulent temperature fluctuations}').replace(r'\text{erf}',r'\operatorname{erf}')
for i in [221,224,225]:
 maths(i,lambda z:re.sub(r'(?<![A-Za-z\\{])v(?![A-Za-z_*])',r'\\nu ',z).replace(r'\frac{v}',r'\frac{\nu}'))
edit(222,(r'P_D = v/',r'P_D = \nu/'))
page(222,lambda t:t[:t.index(r'\solution')]+t[t.index(r'\solution'):].replace(r'v_\lambda',r'v_x').replace(r' \frac{\partial T}{\partial y} =',r' \frac{\partial T}{\partial y} ='))
page(222,lambda t:re.sub(r'found to be \$.*?\$\.\n(.*?)\\fn(\{.*\})',lambda m:r'found to be\fn'+m[2]+'\n'+m[1],t))
edit(223,(r'\sim v(y/',r'\sim \nu(y/'),(r'\frac{3}{4} r',r'\frac{4}{3} r'),(r'r^{\frac{3}{2}}',r'r^{2/3}'),(r'P^{-\frac{1}{2}}',r'P^{-1/4}'),(r'\kappa P^{\frac{1}{2}}',r'\kappa P^{1/4}'),(r'qP^{\frac{1}{2}}',r'qP^{3/4}'),(r'times $P^{\frac{1}{2}}',r'times $P^{3/4}'))
edit(225,(r'9\pi^2',r'9u^2'))
for i in range(218,226):
 def dims(z):
  for k in ('N','P','R') if i not in (219,225) else ('N','P'):
   z=re.sub(r'(?<![a-zA-Z\\{])'+k,lambda m:r'\mathrm{'+k+'}',z).replace(r'\mathbf{'+k+'}',r'\mathrm{'+k+'}').replace(r'\sqrt{'+k+'}',r'\sqrt{\mathrm{'+k+'}}')
  return z
 maths(i,dims)
for n in [227,230]:
 page(n,lambda t:t.replace(r'+ \mathbf{v} \Delta',r'+ \nu \Delta').replace(r'parameters, $\mathbf{v}',r'parameters, $\nu'))
maths(228,lambda z:re.sub(r'(?<![A-Za-z\\{])v(?![A-Za-z_])',r'\\nu ',z).replace('2v/h',r'2\nu/h').replace(r'\frac{1}{2}','1/4'))
edit(228,(r"\sqrt{(Gx) \phi'(\xi)}",r"\sqrt{Gx}\,\phi'(\xi)"))
edit(229,(r'\right)_y',r'\right)_{y=0}'),(r"T'^2 \sim \beta g Q / \rho",r"T'l^2 \sim \beta g Q / "),(r'number $\theta',r'number $\mathcal{R}'))
def fn230(t):
 a,b=t.split(r'\fn{We are considering')
 return a.replace('satisfied there:',r'satisfied there:\fn{We are considering'+b.strip()).replace(r'$v/h',r'$\nu/h').replace(r'\rho v^2/h',r'\rho \nu^2/h').replace(r'Ahv/',r'Ah\nu/').strip()+'\n\n'
page(230,fn230)
edit(233,(r'the curl $\nabla\times  = \nabla  \nabla\cdot  - \Delta$',r'$\nabla\times(\nabla\times\,\cdot\,)=\nabla(\nabla\cdot\,\cdot\,)-\Delta$'),(r'ik \cdot \tau',r'\ii\mathbf{k} \cdot \mathbf{r}'),(r'\mathcal{R}^2 k^2 \sqrt{3}/1',r'\mathcal{R}^{1/3} k^{2/3}\sqrt[3]{1}'))
edit(234,(r'h^3 / v \chi',r'h^3 / \nu \chi'),(r'$v$ has',r'$\nu$ has'),(r'/ \chi v$',r'/ \chi \nu$'),(r'($v \cdot \nabla  v$ and $v \cdot \nabla  \tau$',r'$(\mathbf{v}\cdot\nabla)\mathbf{v}$ and $\mathbf{v}\cdot\nabla\tau$'))
edit(235,(r'\frac{J_0(k) - I_0(k)}{J_1(k) + I_1(k)}',r'\frac{J_0(k)}{J_1(k)}+\frac{I_0(k)}{I_1(k)}'))
s=s.replace(r'\nabla\times(\nabla\times\,\cdot\,)=\nabla(\nabla\cdot\,\cdot\,)-\Delta',r'\nabla\times\nabla\times=\nabla\nabla\cdot{}-\Delta').replace(r'\text{im }',r'\operatorname{Im}').replace(r're \, \omega',r'\operatorname{Re}\omega').replace(r'\mathbf{P}',r'\mathrm{P}')
for i in range(226,236):
 maths(i,lambda z:re.sub(r'(?<![a-zA-Z{\\])P',r'\\mathrm{P}',z))
edit(219,('f(R,',r'f(\mathrm R,'))
edit(225,('f(' +r'\mathrm{P}, R',r'f(\mathrm{P}, \mathrm{R}'))
Path('chapter5.tex').write_text(s)
