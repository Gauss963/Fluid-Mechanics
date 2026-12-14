from config import *
s=(root/'chapter2.tex').read_text()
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
edit(54,(r'\Omega',r'\bm{\Omega}'),(r'\frac{\partial v_l}{\partial x_i}',r'\frac{\partial v_l}{\partial x_l}'),(r'\nabla  \nabla\cdot  \mathbf{v}',r'\nabla(\nabla\cdot\mathbf{v})'))
s=s[:s.index(r'$\eta$ (g/cm sec)')]+r'''\begin{center}
\renewcommand{\arraystretch}{1.12}
\begin{tabular*}{.72\linewidth}{@{\extracolsep{\fill}}lcc@{}}
\toprule
 & $\eta$ (g/cm sec) & $\nu$ (cm$^2$/sec)\\
\midrule
Water & 0.010 & 0.010\\
Air & 0.00018 & 0.150\\
Alcohol & 0.018 & 0.022\\
Glycerine & 8.5 & 6.8\\
Mercury & 0.0156 & 0.0012\\
\bottomrule
\end{tabular*}
\end{center}

'''+s[s.index('It may be mentioned that the dynamic viscosity'):]
edit(55,(r'\[v = \eta',r'\[\nu = \eta'),('$v$',r'$\nu$'),(r'v \Delta',r'\nu \Delta'),(r'\nabla\times  \cdot \mathbf{v}',r'\nabla\times\mathbf{v}'),(r'\nabla\times\mathbf{v} \cdot',r'(\nabla\times\mathbf{v})\cdot'),(r'\begin{aligned} \frac{\partial}',r'\begin{aligned} &\frac{\partial}'),(r'\\ = \nu',r'\\ &\qquad = \nu'))
edit(56,(r'\mathbf{f}_k','f_k'),(r'\mathbf{f}_i','f'),(r'\mathbf{P}_i','P_i'),(r'- v \Delta',r'- \nu \Delta'))
edit(57,(r'\mathbf{n}_i','n_i'),(r'\mathbf{n}_k','n_k'),('EQUATIONS OF MOTION IN CURVILINEAR COORDINATES',r'\subsection*{Equations of motion in curvilinear coordinates}'))
for i in (57,58):
 page(i,lambda t:t.replace(r'+ v \left',r'+ \nu \left').replace(r'+ v \Delta',r'+ \nu \Delta'))
edit(58,(r'\begin{aligned}\frac{\partial v_r}',r'\begin{aligned}&\frac{\partial v_r}'),(r'\\ = -\frac',r'\\ &\quad = -\frac'),(r'], \\ \frac{\partial v_',r'], \\ &\frac{\partial v_'))
edit(59,(r'\cdot \sigma',r'\cdot \bm{\sigma}'))
edit(60,('_{kin}',r'_{\mathrm{kin}}'),(r'-\frac{1}{2}\eta \left',r'-\frac{1}{2}\eta \int \left'))
edit(62,('8vl',r'8\nu l'))
edit(63,('4vl',r'4\nu l'),('320vl',r'320\nu l'),(r'\sqrt{3a\eta}',r'\sqrt{3}a\eta'),(r'h_3 \cdot h_2',r'h_3 + h_2'),(r'$(v \cdot \nabla  v)',r'$(\mathbf{v} \cdot \nabla )v'))
edit(64,('{3v}',r'{3\nu}'),('the y-direction','the $y$-direction'))
def move(t,st,pos):
 m=re.search(r'\\fn\{'+st+r'.*?\}(?=\s*(?:% Source|\Z))',t,re.S)
 assert m
 return t.replace(m[0],'').replace(pos,pos+m[0])
page(62,lambda t:move(t,'Parallel viscous','Stokes (1845).').replace(r'\fn{Parallel viscous',r'\par Parallel viscous').replace('Poiseuille flow.}}','Poiseuille flow.}'))
page(64,lambda t:move(t,'Flow between rotating',r'\Omega_2$.'))
edit(65,(r']_r &= r_1 =',r']_{r=R_1} &='),('{r=r_1}','{r=R_1}'),(r'\mathrm{R}','R'))
edit(66,('velocity $v$',r'velocity $\mathbf{v}$'),('$v$',r'$\nu$'),(r'\[v = \text{cm}',r'\[\nu = \text{cm}'),('ul/v',r'ul/\nu'),('r/l',r'\mathbf{r}/l'),('v/u',r'\mathbf{v}/u'))
edit(67,(r'\mathbf{\mathrm{R}}',r'\mathrm{R}'),('$v$',r'$\nu$'),(r'\[F = u',r'\[\mathrm F = u'),('and $F$)',r'and $\mathrm F$)'),(r'\[S =',r'\[\mathrm S ='),('$S$',r'$\mathrm S$'))
for i in (68,69):
 page(i,lambda t:re.sub(r'\\text\{(\\nabla[^{}]+)\}',r'\1',t).replace(r'\mathrm{R}','R'))
def p70(t):
 t=t.replace(r'\mathrm{R}','R').replace('REFINEMENT OF STOKES\' FORMULA',r"\subsection*{Refinement of Stokes' formula}").replace(r'r \ll v/u',r'r \ll \nu/u')
 first=t.index(r'\[F = 8\pi')
 tail=t[first:]
 th=tail.split(r'\fn{')[1][:-1]
 note=r'''\[F=8\pi\eta au.\tag{20.14a}\]
'''+th+r'''
\[F=16\eta Ru,\]
and for a similar disk moving in its plane:
\[F=32\eta Ru/3.\]'''
 return t[:first].replace('undetermined give}', 'undetermined give\n'+note+'}\n')
page(70,p70)
edit(71,(r'v\Delta',r'\nu\Delta'),('uR/v',r'uR/\nu'),('8v',r'8\nu'),('4v',r'4\nu'),(r'4n\eta',r'4\pi\eta'),(r'3 \cdot 70v','3.70\\nu'),(r'\ll v/r',r'\ll \nu/r'),(r'\mathbf{u}^2',r'\mathbf{u}u^2'))
page(71,lambda t:t.replace(r'\mathrm{R}','R').replace(r'$R = uR',r'$\mathrm{R} = uR'))
def p72(t):
 a=t.index(r'\[v_r = \frac{1}{r^2}')
 tail=t[t.index(r'\fn{To determine the numerical',a):].strip()
 t=t[:a].replace(r'\fn{These satisfy identically the continuity equation (15.22).}',tail)
 t=t.replace('coordinates is defined by}',r'''coordinates is defined by
\[
v_r=\frac{1}{r^2\sin\theta}\frac{\partial\psi}{\partial\theta},
\qquad v_\theta=-\frac{1}{r\sin\theta}\frac{\partial\psi}{\partial r},\qquad v_\phi=0.
\]
These satisfy identically the continuity equation (15.22).}''')
 return t.replace(r'\mathbf{\mathrm{R}}',r'\mathrm{R}').replace(r'\mathbf{r}/\mathrm{R}',r'\mathbf{r}/R').replace(r'= \mathbf{v}$ corresponding',r'= \bm{\nu}$ corresponding').replace(r'$\mathbf{v}$ being a unit',r'$\bm{\nu}$ being a unit').replace(r'= \mathbf{v} + \mathbf{v}^{(2)}',r'= \bm{\nu} + \mathbf{v}^{(2)}').replace(r'(\mathbf{v} \times \nabla\times  \mathbf{v}^{(2)}',r'(\bm{\nu} \times \nabla\times  \mathbf{v}^{(2)}')
page(72,p72)
page(73,lambda t:t.replace(r'\triangle',r'\Delta').replace('rR',r'r\mathrm{R}').replace('3R',r'3\mathrm{R}'))
def p74(t):
 t=t.replace(r'\mathrm{R}','R').replace('^2/v',r'^2/\nu').replace(r'$\Delta v',r'$\Delta \mathbf{v}').replace(r'\[v =',r'\[\mathbf{v} =').replace(r'\quad v =',r'\quad \mathbf{v} =').replace('$v = u$',r'$\mathbf{v} = \mathbf{u}$').replace('$v = ',r'$\mathbf{v} = ').replace('$u = ',r'$\mathbf{u} = ').replace(r'\times r',r'\times \mathbf{r}').replace(r'$r \times',r'$\mathbf{r} \times').replace('arbitrary $r$',r'arbitrary $\mathbf{r}$').replace(r'with viscosity $\eta$)',r"with viscosity $\eta'$)")
 t=t.replace(r'\Omega',r'\bm{\Omega}').replace(r'\bm{\Omega}_1 R',r'\Omega_1 R').replace(r'\bm{\Omega}_2 R',r'\Omega_2 R')
 a,b=t.split('we have $v_r')
 return a+'we have $v_r'+b.replace(r'\bm{\Omega}',r'\Omega').replace(r'\Omega_2 \times',r'\bm{\Omega}_2 \times')
page(74,p74)
def p75(t):
 t=t.replace(r'\mathrm{R}','R').replace(r'\frac{3}{4}\pi R^3',r'\frac{4}{3}\pi R^3')
 t=t.replace(r'f = \frac{1}{2}',r'f = \frac{1}{4}')
 last=t.rfind(r'\[R \ll')
 assert last>0
 return t[:last].replace(r'\eta$,} the following',r'\eta$,'+'\n'+t[last:].strip()+'\n} the following')
page(75,p75)
edit(76,(r'\mathrm{R}','R'))
edit(77,(r'\mathbf{\dd f}_k',r'\dd f_k'),(r'\mathbf{\dd f}',r'\dd\mathbf{f}'),(r'\mathbf{d}',r'\dd '),(r'\iint_{x_1}^{x_2}',r'\iint'))
edit(78,(r'v \Delta v',r'\nu \Delta \mathbf{v}'),(r'U/v',r'U/\nu'),(r'x/v',r'x/\nu'),(r'vx',r'\nu x'),(r'v \partial^2',r'\nu \partial^2'),(r'vv/Y',r'\nu v/Y'),(r'(v \cdot \nabla )v',r'(\mathbf{v} \cdot \nabla )\mathbf{v}'),(r'(U \cdot \nabla )v',r'(\mathbf{U} \cdot \nabla )\mathbf{v}'),('FLOW INSIDE THE WAKE',r'\subsection*{\textsc{Flow inside the wake}}'))
edit(79,(r'\triangle',r'\Delta'),(r'v \left',r'\nu \left'),(r'viscosity $v$',r'viscosity $\nu$'),(r'vx',r'\nu x'),(r'vr}',r'\nu r}'),('4v',r'4\nu '))
edit(80,(r'\triangle',r'\Delta'),('FLOW OUTSIDE THE WAKE',r'\subsection*{\textsc{Flow outside the wake}}'),('v_x}',r'\nu x}'),('/4v_x',r'/4\nu x'),('/4v',r'/4\nu '),(r'\frac{v}{U}',r'\frac{\nu}{U}'),('(v/U',r'(\nu/U'))
edit(81,('(v/Ur',r'(\nu/Ur'))
for n in [78,80]:page(n,lambda t:t.replace(r'\textsc{Flow',r'Flow').replace('wake}}','wake}'))
edit(82,(r'\mathrm{R}','R'),(r'n_l n_k n_l','n_i n_k n_l'),(r'(\alpha \cdot',r'(\bm{\alpha} \cdot'))
def p83(t):
 a=t.index(r'\[\overline{n_in_k}')
 t=t[:a].replace('easily find}',r'''easily find
\[\begin{gathered}
\overline{n_i n_k}=\tfrac13\delta_{ik},\\
\overline{n_i n_k n_l n_m}=\tfrac1{15}(\delta_{ik}\delta_{lm}+\delta_{il}\delta_{km}+\delta_{im}\delta_{kl}).
\end{gathered}\]}''')
 t=t.replace(r'\mathrm{R}','R').replace(r'\sigma_{ii}',r'\sigma_{il}').replace(r'_{il}/\partial x_i',r'_{il}/\partial x_l').replace(r'x_k)/\partial x_i',r'x_k)/\partial x_l').replace(r'x_k \dd f_i',r'x_k \dd f_l')
 g=r'\frac{\partial v_i}{\partial x_k} + \frac{\partial v_k}{\partial x_i}'
 t=t.replace(r'\bar{\sigma}_{ik} = \eta_0 \left( '+g,r'\bar{\sigma}_{ik} = \eta_0 \left( \overline{'+g.replace(' + ',r'} + \overline{')+'}')
 t=t.replace(r'\alpha_{im}n_in_kn_ln_m - \alpha_{ii}n_kn_l',r'\alpha_{lm}\overline{n_i n_k n_l n_m} - \alpha_{il}\overline{n_k n_l}').replace('$v_0$',r'$\mathbf{v}_0$')
 return t
page(83,p83)
def p84(t):
 t=t[:t.index('$a/b$\n')]+r'''\begin{center}
\begin{tabular}{@{}lrrrrrrr@{}}
\toprule
$a/b$ & 0.1 & 0.2 & 0.5 & 1.0 & 2 & 5 & 10\\
$A$ & 8.04 & 4.71 & 2.85 & 2.5 & 2.91 & 5.81 & 13.6\\
\bottomrule
\end{tabular}
\end{center}
'''+t[t.index('The correction increases'):]
 return t.replace('ENTRAINMENT OF FLUID BY A ROTATING DISK',r'\subsection*{Entrainment of fluid by a rotating disk}').replace(r'(v\Omega)H(z_1)}',r'\nu\Omega}\,H(z_1)').replace(r'\rho v\Omega',r'\rho \nu\Omega').replace(r'(\Omega/v)z}',r'\Omega/\nu}\,z')
page(84,p84)
edit(85,(r'\mathrm{R}','R'),(r'(v\Omega',r'(\nu\Omega'),('FLOW IN DIVERGING AND CONVERGING CHANNELS',r'\subsection*{Flow in diverging and converging channels}'))
edit(86,(r'+ v \left',r'+ \nu \left'),('2v',r'2\nu'),('6v',r'6\nu'))
edit(87,('6v',r'6\nu'),(r'/v\rho',r'/\nu\rho'))
def p89(t):
 for k in ['23.14','23.15']:
  a,b=t.split(r'\tag{'+k+r'}\]'+'\n'+r'\[')
  x,y=a.rsplit(r'\[',1);z,w=b.split(r'\]',1)
  t=x+r'\[\left.\begin{aligned}'+y.replace(' = ',' &= ',1)+r'\\'+z.replace(' = ',' &= ',1)+r'\end{aligned}\right\}\tag{'+k+r'}\]'+w
 return t.replace(r'R_{\max}',r'\mathrm{R}_{\max}')
page(89,p89)
edit(90,(r'\mathbf{\mathrm{R}}',r'\mathrm{R}'),('2vf',r'2\nu f'),('SUBMERGED JET',r'\subsection*{Submerged jet}'),(")$ ($u + u_0'$) ($u + u_0''$)",")(u + u_0')(u + u_0'')$"))
page(91,lambda t:re.sub(r'\bv(?!_)|(?<=2)v',r'\\nu ',t) if False else re.sub(r'(?<![a-zA-Z\\])v(?![_a-zA-Z])',r'\\nu ',t))
def p92(t):
 t,b=t.split(r'\fn{The submerged')
 return t.rstrip().replace('16, 255, 1952.}',r'16, 255, 1952. The submerged'+b.rstrip().replace('LoňsyanskiÏ','Loitsyanskiĭ').replace(r'}\fn{',' '))+'\n'
page(92,p92)
def cmplx(t):
 def change(m):
  x=m[0]
  x=re.sub(r'(?<![\\a-zA-Z])i(?![a-zA-Z_])',r'\\ii ',x)
  x=re.sub(r'(?<![\\a-z])e\^',r'\\e^',x)
  return x.replace('Ae^',r'A\e^').replace(r'\text{re}',r'\operatorname{re}')
 return re.sub(r'\$[^$]+\$|\\\[.*?\\\]',change,t,flags=re.S)
page(93,cmplx)
edit(93,(r'\mathbf{v} \Delta',r'\nu \Delta'),(r't = v \partial^2',r't = \nu \partial^2'),('vk^2',r'\nu k^2'),('2v/',r'2\nu/'),(r'\rho)(\ii -1)}u',r'\rho)}(\ii-1)u'),('$e$',r'$\e$'))
edit(94,(r'\rho)u_0}',r'\rho)}\,u_0'),(r'\overline{\sigma_{xy}}u',r'\overline{\sigma_{xy}u}'),(r'curl grad $p$',r'$\nabla\times\nabla p$'),(r'curl $\mathbf{v}',r'$\nabla\times\mathbf{v}'),(r'\mathbf{v} \triangle',r'\nu \Delta'))
def p95(t):
 t=t.replace(r'\ll v',r'\ll \nu').replace(r'\gg v',r'\gg \nu').replace('al/v',r'al/\nu').replace(r'v\Delta',r'\nu\Delta').replace(r'v \Delta',r'\nu\Delta')
 t=re.sub(r'(?<![A-Za-z\\])v(?![A-Za-z^\\])',r'\\mathbf{v}',t)
 return t
page(95,p95)
for j in [96,97,98]:page(j,cmplx)
edit(96,(r'\omega/2v',r'\omega/2\nu'),(r'\bar{E}',r'\overline{\dot E}'))
edit(97,(r'\mathrm{R}','R'),(r'\eta k u \cot kh,',r'\eta k u \cot kh,'),(r'= \eta k u \cot kh,',r'= \eta k u \operatorname{cosec} kh,'),(r'(v \cdot \nabla )v',r'(\mathbf{v}\cdot\nabla)\mathbf{v}'),(r'\partial v / \partial t',r'\partial\mathbf{v} / \partial t'),(r'= v\partial^2',r'= \nu\partial^2'))
edit(98,(r'\mathrm{R}','R'),(r')_z = 0 \quad',r')_{z=0}\,'),(r'\eta) R^4}',r'\eta)} R^4'),(r'+ v \partial^2',r'+ \nu \partial^2'),(r'12v',r'12\nu'),(r'\omega/v',r'\omega/\nu'),(r'\nabla\times  / \mathbf{u}_0',r'\nabla\times\nabla\times(f\mathbf{u}_0)'),(r'ia',r'ia'),(r'\omega) \left( 1 + \frac{2R}',r'\omega)} \left( 1 + \frac{2R}'),(r'\dd t}}.\tag{3}',r'\dd t}.\tag{3}'),(r'\omega)u}',r'\omega)}u'))
page(98,lambda t:re.sub(r'(?<![a-zA-Z\\])i(?=a|k)',r'\\ii ',t))
def p99(t):
 t=t.replace(r'\mathrm{R}','R').replace(r'\[v =',r'\[\mathbf{v} =').replace('[2n',r'[2\mathbf{n}').replace(r'\tilde{E}',r'\overline{\dot E}').replace('6v',r'6\nu').replace('2v',r'2\nu').replace(r'\frac{3}{2} (\dot',r'\frac{2}{3} (\dot')
 t=t.replace(r'\begin{aligned} \frac{1}{\pi}',r'\begin{aligned} &\frac{1}{\pi}').replace(r'\right\} &= ',r'\right\} \\ &= ').replace(r'\dd \tau + (1+i)',r'\dd \tau \right.\\ &\qquad\left. + (1+i)')
 return cmplx(t)
page(99,p99)
def p100(t):
 a,b=t.replace(r'\mathrm{R}','R').split(r'\problem Determine the moment of the forces on a sphere')
 a=re.sub(r'(?<![a-zA-Z\\])v|(?<=\{t)v',r'\\nu ',a)
 b=b.replace(r'v \Delta v',r'\nu\Delta \mathbf{v}').replace(r'\partial v /',r'\partial \mathbf{v} /').replace(r'v = ',r'\mathbf{v} = ').replace(r'ikr/r}',r'ikr}/r').replace(r'\omega)(i-1)\Omega}',r'\omega)}(i-1)\Omega')
 b=b.replace(r'\Omega',r'\bm{\Omega}').replace(r'u = \bm{\Omega}',r'u = \Omega').replace(r'_{0}',r'_0')
 b=re.sub(r'(?<![a-zA-Z\\])i(?=k)',r'\\ii ',b)
 return cmplx(a+r'\problem Determine the moment of the forces on a sphere'+b)
page(100,p100)
edit(101,(r'\frac{8}{5}',r'\frac{8}{3}'),(r'\mathrm{R}','R'),(r'35 v',r'35\nu'),(r'\gg v',r'\gg \nu'),(r'\Omega',r'\bm{\Omega}'))
page(101,lambda t:t.replace(r'\left( i -',r'\left( \ii -'))
edit(100,(r'\nu alue','value'))
edit(102,(r'\bar{\phi}^2',r'\overline{\phi^2}'),(r'\bar{v}^2',r'\overline{v^2}'),(r'\[\bar{E}_{\text{mech}} = -8',r'\[\overline{\dot E}_{\text{mech}} = -8'),(r'|\bar{E}',r'|\overline{\dot E}'),('2v',r'2\nu '),('(v/',r'(\nu/'),(r'(v\omega',r'(\nu\omega'),(r'-l\omega',r'-\ii\omega'),(r'|^2/(\eta\rho\omega/8)',r'|^2\sqrt{\eta\rho\omega/8}'),(r'S\rho v^2',r'S\rho \overline{v^2}'),(r'v \gtrsim',r'\nu \gtrsim'))
def p103(t):
 t=t.replace('vk',r'\nu k').replace(r'= v \left',r'= \nu \left').replace(r'\omega/v',r'\omega/\nu').replace('{v^2 k',r'{\nu^2 k').replace(r'\sqrt{(gk) - i.2\nu k^2}',r'\sqrt{gk}-2\ii\nu k^2')
 t=t.replace('ikx',r'\ii kx').replace('{ik}',r'{\ii k}').replace('Be^',r'B\e^').replace('-iA',r'-\ii A').replace('-ig/',r'-\ii g/')
 return cmplx(t)
page(103,p103)
Path('chapter2.tex').write_text(s)
