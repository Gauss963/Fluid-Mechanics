from config import *
s=(root/'chapter3.tex').read_text()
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
edit(105,(r'ud/v',r'ud/\nu'))

def p107(t):
 def sub(m):
  return re.sub(r'(?<![\\a-zA-Z])([vrf]|A(?=_p))(?![a-zA-Z])',r'\\mathbf{\1}',m[0]).replace(r'-i(',r'-\ii(')
 return re.sub(r'\$[^$]*\$|\\\[.*?\\\]',sub,t,flags=re.S)
page(107,p107)
def maths(n,fn):
 page(n,lambda t:re.sub(r'\$[^$]*\$|\\\[.*?\\\]',lambda m:fn(m[0]),t,flags=re.S))
def vector(n,letters):
 maths(n,lambda z:re.sub(r'(?<![a-zA-Z\\{])(['+letters+r'])(?![a-zA-Z])',r'\\mathbf{\1}',z))
for i in range(108,118):
 page(i,lambda t:t.replace(r'\mathrm{R}_1','R_1').replace(r'\mathrm{R}_2','R_2').replace('k_{cr}',r'k_{\mathrm{cr}}').replace(' im $',r' $\Imag ').replace(r'\text{im }',r'\Imag ').replace(r'\text{re }',r'\Real ').replace('$kR$',r'$k\mathrm{R}$'))
 maths(i,lambda z:re.sub(r'(?<=/)2?v(?![a-zA-Z_])',lambda m:m[0][:-1]+r'\nu ',z))
def p108(t):
 a,b=t.split(r'\section')
 a=a.replace(r'\frac{1}{R}',r'\frac{1}{\mathrm R}').replace('$v_1$ ($r$)',r'$v_1(\mathbf{r})$')
 a=re.sub(r'(?<!\w)v_([01])(?!\^)',r'\\mathbf{v}_\1',a)
 a=a.replace(r'\[\frac{\partial}{\partial t}',r'\[\begin{aligned}\frac{\partial}{\partial t}').replace(r'v_1^2 \right) =',r'v_1^2 \right) &=').replace(r' + \frac{\partial}{\partial x_k} \left\{',r'\\ &\quad + \frac{\partial}{\partial x_k} \left\{').replace(r'\right\}.\]',r'\right\}.\end{aligned}\]')
 return a+r'\section'+b
page(108,p108)
edit(109,('$v_0$',r'$\mathbf{v}_0$'),('$v_1 =',r'$\mathbf{v}_1 ='))
edit(110,(r'\ll \mathrm{R} =',r'\ll R ='))
edit(111,('$v_1$',r'$\mathbf{v}_1$'),(r'(\mathrm{R}/h)','(R/h)'),('$v = 0$',r'$\nu=0$'))
edit(112,('$v_0$',r'$\mathbf{v}_0$'))
edit(114,(r'\frac{1}{3} U',r'\frac{2}{3} U'),('^{-3/1}','^{-3/11}'),(r'\[v_1 =',r'\[\mathbf{v}_1 ='),(' f(r),',r' \mathbf{f}(r),'))
edit(116,('$v = 0$',r'$\nu=0$'),(r'i\rho_1',r'\ii\rho_1'))
edit(117,(r'i\zeta',r'\ii\zeta'),(r'i\sqrt',r'\ii\sqrt'))
edit(118,(r'\Pi',r'\bm{\Pi}'),(r'\alpha i',r'\alpha\ii'))
edit(119,(r'-i \sum',r'-\ii \sum'))
edit(120,(r'($\delta\phi$)\textsuperscript{N}',r'$(\delta\phi)^N$'),(r'($2\pi$)\textsuperscript{N}',r'$(2\pi)^N$'))
edit(121,(r'\pi i \omega',r'\pi\ii\omega'))
edit(126,(r'\xi = \mathbf{x}',r'\bm{\xi} = \mathbf{x}'),(r'\partial \mathbf{x}^{(k)}',r'\partial x^{(k)}'),(r'\nabla\cdot  \xi',r'\nabla\cdot\bm{\xi}'))
edit(127,(r'\mathbf{x}',r'x'),(r'\zeta',r'\xi'))
edit(128,(r'as $|\mu|$,',r'as $|\mu|^r$,'))
edit(129,(r'\frac{R -',r'\frac{\mathrm{R} -'))
edit(132,(r'2\textsuperscript{m}',r'$2^m$'))
edit(134,(r'\frac{1}{T_{m+1}} \int_0^{T_m}',r'\frac{1}{T_{m+1}} \int_0^{T_{m+1}}'))
edit(136,(r'\sqrt{(1+4\lambda)-1}',r'\sqrt{1+4\lambda}-1'))
edit(137,('TRANSITION TO TURBULENCE BY ALTERNATION',r'\subsection*{Transition to turbulence by alternation}'))
edit(139,("by $u$. The difference $v' = v - u$",r"by $\mathbf{u}$. The difference $\mathbf{v}' = \mathbf{v} - \mathbf{u}$"))
for n in [140,141,142,143]:
 maths(n,lambda z:z.replace(r'v_{\text{turb}',r'\nu_{\text{turb}').replace('/ v',r'/ \nu').replace('/v',r'/\nu').replace('$v$',r'$\nu$').replace('(v^3',r'(\nu^3'))
edit(142,(r'(\varepsilon\tau)^{\frac{1}{3}}',r'(\varepsilon\tau)^{\frac{1}{2}}'),(r'$v_\tau \ll',r"$v'_\tau \ll"),(r'\begin{aligned} v_\lambda',r'\left.\begin{aligned} v_\lambda'),(r'\end{aligned}\tag{33.9}',r'\end{aligned}\right\}\tag{33.9}'))
edit(144,(r'$v(v_\lambda',r'$\nu(v_\lambda'))
tay=r'\fn{The concept is due to G. I. Taylor (1935).}'
edit(145,(tay,''),('and homogeneous turbulence can','and homogeneous turbulence'+tay+' can'),('by $v_r$.','by $v_t$.'),('axis by $v$,','axis by $v_r$,'),('where $v_2$ and $v_1$',r'where $\mathbf{v}_2$ and $\mathbf{v}_1$'))
def p146(t):
 a=t.index(r'\[\left\langle \frac{\partial v_{1i}}')
 b=t.index('Since these hold',a)
 t=t[:a]+r'''\[\left\langle\frac{\partial v_{1i}}{\partial x_{1l}}\frac{\partial v_{2i}}{\partial x_{2l}}\right\rangle=15a,\qquad
 \left\langle\frac{\partial v_{1i}}{\partial x_{1l}}\frac{\partial v_{2l}}{\partial x_{2i}}\right\rangle=0.\]
'''+t[b:]
 return t.replace("B_{rr'}", "B_{rr}'").replace('B_{ii}','B_{tt}').replace(r'(\partial v_i/\partial x_i)^2',r'(\partial v_i/\partial x_l)^2').replace(r'(\partial v_i/\partial x_i)(\partial v_i/\partial x_i)',r'(\partial v_i/\partial x_l)(\partial v_l/\partial x_i)').replace(r'v \left',r'\nu \left').replace('15av',r'15a\nu')
page(146,p146)
edit(147,(r'15v',r'15\nu'),(r'\varepsilon/v',r'\varepsilon/\nu'),('B_{ii}','B_{tt}'),('b_{ik,i}','b_{kl,i}'),("F')]",'F)]'),('B_{rrl} = -2','B_{rtt} = -2'),('B_{rrl} = B_{ill}','B_{rrt} = B_{ttt}'))
edit(148,('B_{rit}','B_{rtt}'),('B_{rr}$ are','B_{rrr}$ are'),('r B_{rr}).','r B_{rrr}).'),('b_{ik,i}','b_{ik,l}'),("B_{rr'}", "B_{rrr}'"),(r'\rangle - \\',r'\rangle \\'),(r'v \Delta_',r'\nu \Delta_'),(r'\Delta_i b',r'\Delta b'),(r'x_i} (b_{il',r'x_l} (b_{il'),(r'\frac{v}{r^4}',r'\frac{\nu}{r^4}'),(r'\nabla\cdot _2',r'\nabla_2\cdot'),('v_2 ',r'\mathbf{v}_2 '),('f(r)n',r'f(r)\mathbf{n}'),(r'\times n/',r'\times \mathbf{n}/'))
edit(149,(r'\frac{4}{3}\varepsilon',r'\frac{4}{5}\varepsilon'),('6v ',r'6\nu '),('B_{ll}','B_{tt}'),('2vr^4',r'2\nu r^4'),('LOÝTSYANSKIÝS INTEGRAL',r"\subsection*{Loïtsyanskiĭ's integral}"))
edit(150,(r'Loîtsyanski\textsuperscript{2}', 'Loïtsyanskiĭ'),('b_{ii}','b_{tt}'),('B_{ii}','B_{tt}'),('b_{ik,i}','b_{ik,l}'),('^3(x_1 - x_2)',r'^3(\mathbf{x}_1 - \mathbf{x}_2)'))
edit(151,('Loïtsyanskii','Loïtsyanskiĭ'),(r'\sim v(v/l)',r'\sim \nu(v/l)'),(r'\sim (vt)',r'\sim (\nu t)'),('CORRELATION FUNCTION SPECTRUM',r'\subsection*{Correlation function spectrum}'),('$ik_i$',r'$\ii k_i$'))
edit(152,(r'= i F',r'= \ii F'),(r'\delta_{kl} k_l',r'\delta_{kl} k_i'),('2k_l k_k','2k_i k_k'),('$i$ has',r'$\ii$ has'),('= i k_l',r'= \ii k_l'),('2v k^2',r'2\nu k^2'),(r'v_{\mathbf{k}} v_{\mathbf{k}',r'v_{i\mathbf{k}} v_{l\mathbf{k}'),(r'\e^{i(',r'\e^{\ii('),(r'v_i v_k)_{\mathbf{k}}',r'v_i v_l)_{\mathbf{k}}'),(r'^3 k (2\pi)^3',r'^3 k/(2\pi)^3'),(r'particular, $b_{il}',r'particular, $b_{ii}'))
edit(153,(r'\mathbf{v}_k \mathbf{v}_k',r'\mathbf{v}_{\mathbf{k}}\mathbf{v}_{-\mathbf{k}}'),(r'|\mathbf{v}_k|',r'|\mathbf{v}_{\mathbf{k}}|'),('v_{1l} v_{1l}','v_{1i} v_{1l}'),(r'\langle v_{1l}',r'\langle v_{1i}'))
edit(154,(r'\[2v ',r'\[2\nu '),('2B_{ii}','2B_{tt}'),(r'-ik \cdot r',r'-\ii\mathbf{k}\cdot\mathbf{r}'),('k^{1/3}', 'k^{11/3}'),(r'\e^{i\xi}',r'\e^{\ii\xi}'))
edit(155,('ik_1x + ik_2y',r'\ii k_1x + \ii k_2y'),('k^2 z}','kz}'))
for i in (158,159):edit(i,(r'\mathrm{R}','R'))
edit(159,(r'\sqrt{(P/\rho)(1/x)}',r'\sqrt{P/\rho}\,(1/x)'),('R/v',r'R/\nu'),(r'\rho a v',r'\rho a \nu'))
edit(160,(r'component $u_\theta$ of',r'component $u_\phi$ of'),(r'v_{\text{turb}}',r'\nu_{\text{turb}}'))
edit(161,(r'\mathrm{R}^2','R^2'),('uY/v',r'uY/\nu'),(r'\frac{1}{2}}.\tag{37.3}',r'\frac{1}{3}}.\tag{37.3}'))
edit(162,('au/v',r'au/\nu'),('F/v',r'F/\nu'),('Uxv^3',r'Ux\nu^3'),(r'$x^{\frac{1}{3}}$',r'$x^{\frac{2}{3}}$'))
edit(164,('Yu/v',r'Yu/\nu'),(r'\rho Uv',r'\rho U\nu'))
Path('chapter3.tex').write_text(s)
