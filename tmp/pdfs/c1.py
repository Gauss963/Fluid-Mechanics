from config import *
s=(root/'chapter1.tex').read_text()
def edit(i,*pairs):
 global s
 a=s.index('% Source PDF '+str(i)+'\n')
 b=s.find('% Source PDF ',a+1)
 if b<0:b=len(s)
 t=s[a:b]
 for x,y in pairs:
  if x not in t:print(i,'missing',x[:50])
  t=t.replace(x,y)
 s=s[:a]+t+s[b:]
edit(20,(r'\rho v$',r'\rho \mathbf{v}$'),(r'\partial(\rho v)',r'\partial(\rho \mathbf{v})'))
edit(21,('$d$',r'$\dd$'))
edit(22,(r'\[\mathbf{v} \cdot \frac{\dd \mathbf{r}',r'\[\mathbf{v} \cdot \frac{\dd \delta \mathbf{r}'))
edit(27,(r'grad $w$',r'$\nabla w$'),(r'\emph{two-}',r'\emph{two-dimensional or plane flow.}'))
edit(28,(r'\emph{dimensional or plane flow.} ',''), (r'\oint_A',r'\int_A'))
edit(29,('idy',r'\ii\,\dd y'),('ve^{-i',r'v\e^{-\ii '),(r'\pi i',r'\pi \ii '),('iv_y',r'\ii v_y'),('iy$',r'\ii y$'),(r'i\psi',r'\ii\psi'),('+ i ',r'+ \ii '))
edit(31,(r'\mathbf{d}\mathbf{u}',r'\dd \mathbf{u}'),(r'= \Omega \times',r'= \bm{\Omega} \times'))
edit(32,('5 a^2 + b^2','5(a^2 + b^2)'),('can be written\n\\[\\phi = Ar',r'can be written\fn{We take the solution which involves the lowest positive power of $r$, since $r$ is small.}'+'\n'+r'\[\phi = Ar'),(r'$w = Az^n$.',r'$w = Az^n$.\fn{If the boundary planes are supposed infinite, Problems 5 and 6 involve degeneracy, in that the values of the constants $A$ and $B$ in the solutions are indeterminate. In actual cases of flow past finite bodies, they are determined by the general conditions of the problem.}'),('filling all space. Determine the\n','filling all space. Determine the time taken for the hole to be filled with fluid (Besant 1859; Rayleigh 1917).\n'),('$v_r$ becomes','$v$ becomes'))
if '% Source PDF 34\n' in s:
 edit(34,(r'\sqrt{\frac{3a^2\rho\pi\Gamma(5/6)}{2p_0}} \Gamma(1/3)',r'\sqrt{\frac{3a^2\rho\pi}{2p_0}} \frac{\Gamma(5/6)}{\Gamma(1/3)}'),('the x-axis in the xy-plane','the $x$-axis in the $xy$-plane'),('the w-plane','the $w$-plane'),('upper half of th\n',r'''upper half of the $u$-plane into the strip in the $w$-plane. With the above correspondence of points, this transformation is
\[w=-\frac{Q}{\rho\pi}\log u.\tag{2}\]
'''),(r'}i\pi',r'}\ii\pi'),('+ i(',r'+ \ii('))
 edit(35,('-i ',r'-\ii '),('= i(',r'= \ii('),(' i ',r' \ii '),('{i',r'{\ii '),('{-i',r'{-\ii '))
 edit(36,(r'\triangle \phi',r'\Delta\phi'))
s=re.sub(r'\\begin\{figure\}\[htbp\]\n  (\\centering\\input\{figures/fig003\}.*?\\label\{fig:3\})\n\\end\{figure\}\s*\\begin\{figure\}\[htbp\]\n  (\\centering\\input\{figures/fig004\}.*?\\label\{fig:4\})\n\\end\{figure\}',lambda m:r'\begin{figure}[htbp]\centering'+'\n'+r'\begin{minipage}[b]{.48\linewidth}'+m[1]+r'\end{minipage}\hfill'+'\n'+r'\begin{minipage}[b]{.48\linewidth}'+m[2]+r'\end{minipage}'+'\n'+r'\end{figure}',s,flags=re.S)
s=s.replace(r'\int_{S+S_0} v^2',r'\int v^2')
m=re.search(r'(\\\[\\overline\{\(\\mathbf\{A\}.*?\\\])\\fn\{(It should be noticed that it would not be possible.*?which cer)\}',s)
if m:
 s=s.replace(m[0],'').replace('we notice that} and multiplying','we notice that\n'+m[1].replace('B_k n_i n_k',r'B_k \overline{n_i n_k}')+'\n} and multiplying')
 s=s.replace(r'in the energy of the fluid.} $\dd E',r'in the energy of the fluid.\par '+m[2].replace(r'\rho v \,',r'\rho \mathbf{v} \,')+r'tainly satisfies the physical relation between the rate of change of the momentum and the forces acting on the body.} $\dd E')
if "% Source PDF 40" in s:edit(40,(r"\delta\theta",r"\delta\bm{\theta}"))
if '% Source PDF 41' in s:
 edit(41,(r')_z = \zeta',r')_{z=\zeta}'),(r')_z = 0.',r')_{z=0}=0.'),(r'\triangle \phi',r'\Delta \phi'))
 edit(42,('LONG GRAVITY WAVES',r'\subsection*{Long gravity waves}'),('Ae^',r'A\e^'),('Ake^',r'Ak\e^'))
 edit(44,(r'\e^{kx}',r'\e^{kz}'),(r'\e^{-kx}',r'\e^{-kz}'))
if '% Source PDF 49' in s:
 m=re.search(r'(\\\[\\nabla  p = \(\\partial p .*?\\\])\\fn\{The density and pressure gradients are related by\}\\fn\{(where \$c\$ is the speed of sound.*?)\}\n',s)
 assert m
 s=s.replace(m[0],'').replace(r' $\dot{\gamma}$;',r'\fn{The density and pressure gradients are related by'+ '\n'+m[1]+'\n'+m[2].replace(r'\rho g$',r'\rho \mathbf{g}$')+'};')
 edit(47,('^{i(',r'^{\ii('))
 edit(48,(r'\partial s} \right) \frac{\dd s}',r'\partial s} \right)_p \frac{\dd s}'),(r'\sqrt{\frac{T g}{c_p \rho}}',r'\sqrt{\frac{T}{c_p}}\frac{g}{\rho}'),(r'i\omega',r'\ii\omega'),(r'{i\mathbf{k}',r'{\ii\mathbf{k}'),(r'\[ik^2',r'\[\ii k^2'),(r'\mathbf{v}/k',r'\bm{\nu}/k'))
 a,b=s.split(r'\section{Waves in a rotating fluid}')
 pre,z=a.split('% Source PDF 49\n')
 a=pre+'% Source PDF 49\n'+z.replace(r'\mathbf{v}',r'\bm{\nu}')
 s=a+r'\section{Waves in a rotating fluid}'+b
 edit(49,(r'\Omega',r'\bm{\Omega}'),(r'2\bm{\Omega} \frac{\partial',r'2\Omega \frac{\partial'),('^{i(',r'^{\ii('))
if '% Source PDF 50' in s:
 edit(50,(r'2i\Omega',r'2\ii\Omega'),(r'i\mathbf',r'\ii\mathbf'),(r'$n = \mathbf{k}',r'$\mathbf{n} = \mathbf{k}'),(r'$\Omega$',r'$\bm{\Omega}$'),(r'2\Omega \times',r'2\bm{\Omega} \times'))
 a,b=s.split('The wave propagation velocity is\n')
 x,y=b.split('These waves are called',1) if 'These waves are called' in b else b.split('Since the Coriolis',1)
 s=s.replace(x,x.replace(r'\mathbf{v}',r'\bm{\nu}'))
edit(51,(r'parallel to $\Omega$',r'parallel to $\bm{\Omega}$'),('i(',r'\ii('),(r'-i\omega',r'-\ii\omega'),('ik/',r'\ii k/'),('+ ik ',r'+ \ii k '))
edit(52,(r'along $\Omega$',r'along $\bm{\Omega}$'))
Path('chapter1.tex').write_text(s)
