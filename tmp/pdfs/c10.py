from config import *
s=(root/'chapter10.tex').read_text()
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
def note(n,k):
 def f(t):
  a,b=t.rsplit(r'\fn{',1)
  st,tail=b.rsplit('}',1)
  return a.replace(k,k+r'\fn{'+st+'}',1)+tail
 page(n,f)
edit(370,(r'\rho_0)[2',r'\rho_0)}[2'),(r'S_{\min}}.',r'S_{\min}.'))
note(371,'as a function of $p$')
edit(373,(r'\right) \right]',r'\right)_p \right]'),(r'\geqslant',r'\gtrless'))
edit(374,(r'\gtrsim',r'\gtrless'),(r'\lesssim',r'\lessgtr'))
edit(375,(r'^\dagger',''))
note(375,'i.e.~$s = \\text{constant}$')
edit(378,(r']^{2/(\gamma-1)}.\tag{99.16}',r']^{2\gamma/(\gamma-1)}.\tag{99.16}'))
edit(379,(r'\left[1 \frac{1}{16}',r'\left[\frac{1}{16}'))
def arrows(n,*codes):
 def f(t):
  it=iter(codes)
  return re.sub(r'[RS]_[+-]',lambda m:m[0][0]+'_{\\'+('left' if next(it)=='l' else 'right')+'arrow}',t)
 page(n,f)
arrows(383,*'lrlr')
arrows(384,*'lrlr')
arrows(385,*'lrlr')
arrows(386,*'lr'+'rllr'+'rrlr'+'rrlr'+'rlr'+'rlr')
edit(387,('p_1 < p_2','p_1 < p_{2\\prime}'),('V_1, V_2','V_1, V_{2\\prime}'),('(p_2 - p_2)(V_2 - V_2)','(p_2 - p_{2\\prime})(V_{2\\prime} - V_2)'),(r'\frac{V_2}{(\gamma_2',r'\frac{V_{2\prime}}{(\gamma_2'))
edit(388,(r'\frac{\partial \rho}{\partial \rho} \frac{\partial t}{\partial x}',r'\frac{\partial \rho/\partial t}{\partial \rho/\partial x}'))
edit(389,(r'\[\rho = \rho_0',r'\[\left.\begin{aligned}\rho &= \rho_0'),(', \\quad \\left. \\right\\}\\tag{101.7}\\]\n\\[p = p_0',r',\\ p &= p_0'),(r'^{2\gamma/(\gamma - 1)}.\]',r'^{2\gamma/(\gamma - 1)}.\end{aligned}\right\}\tag{101.7}\]'))
edit(391,("-2f''","-2f'"),("-f''","-f'"))
edit(393,(r'\bar{v}^2',r'\overline{v^2}'),(r'\bar{v} = \bar{v}^\xi',r'\bar{v}^t = \bar{v}^\xi'))
edit(395,(r'/ \partial p) \dd p}',r'/ \partial p)} \dd p'))
edit(396,('v_0 p',r'\nu_0 p'),(r'\quad v = \alpha p/\rho c^2;\]}',r'\quad \nu = \alpha p/\rho c^2;\] for a polytropic gas, $\nu = \frac{1}{2}(\gamma + 1)/\gamma$.}'),(r'for a polytropic gas, $v = \frac{1}{2}(\gamma + 1)/\gamma$.',''))
edit(397,(r'v_1/\sqrt{(r_1/r)}',r'v_1\sqrt{(r_1/r)}'))
edit(398,(r'\sqrt{r_1(\Delta v)_1/\delta r}',r'\sqrt{r_1}(\Delta v)_1/\delta r'),(r'\sqrt{r_1(\Delta v)_1}',r'\sqrt{r_1}(\Delta v)_1'),(r'l\sqrt{r\Delta v}',r'l\sqrt{r}\Delta v'))
edit(399,('v_i','v_t'))
edit(402,(r'\frac{3 - \gamma x}{\gamma + 1}',r'\frac{3 - \gamma}{\gamma + 1}\frac{x}{t}'))
def fix405(t):
 a,b=t.split(r'\fn{')
 h,k=b.strip()[:-1].split('\n  ‡ ')
 return a.replace('each point of it.','each point of it.\\fn{'+h+'}').replace('given arbitrarily.','given arbitrarily.\\fn{'+k+'}')+'\n\n'
page(405,fix405)
edit(408,(r'\frac{7}{3}',r'\frac{5}{3}'))
def fix409(t):
 a,b=t.split('\nwhere the integral is taken')
 return a.replace(r'\]} is useful',r'\] where the integral is taken'+b.strip()+'} is useful').replace(r'\sqrt{z+u}',r'\sqrt{z}+u').replace(r'\sqrt{z(z-c^2)^n}',r'\sqrt{z}(z-c^2)^n').replace(r'\sqrt{2(2n+1)w}]',r'\sqrt{2(2n+1)w}')+'\n'
page(409,fix409)
edit(411,(r'\left\{ 1 \left[',r'\left\{ \frac{1}{c} \left['))
note(411,'constant velocity $v = -U$.')
edit(409,('takenalong','taken along'))
edit(413,(r'\zeta = r/R',r'\xi = r/R'))
edit(414,(r'\text{any constant (not only 1), must remain constant; the radial velocity of points on this sphere is } v_n = 2r/5t \text{ (cf. (106.2)).}$',r'\text{any constant}$ (not only 1), must remain constant; the radial velocity of points on this sphere is $v_n = 2r/5t$ (cf.~(106.2)).'))
for i in (414,415):
 page(i,lambda t:re.sub(r'v_([1-5])',r'\\nu_\1',t.split(r'\tag{106.10}')[0])+(r'\tag{106.10}'+t.split(r'\tag{106.10}')[1] if i==415 else ''))
edit(415,('5/v_2',r'5/\nu_2'),('5v_3/v_2',r'5\nu_3/\nu_2'))
edit(420,('$32/7$','32.7'))
edit(421,(r'\bar{\rho} = ph',r'\bar{\rho} = \rho h'),(r'\bar{\rho} \propto',r'\bar{p} \propto'))
edit(422,('q_2 = j (','q_2 = gj ('))
note(422,'depth coordinate $z$')
edit(403,('$(C_+, C_-, C_0)$',r'$(C_+,\allowbreak C_-,\allowbreak C_0)$'))
edit(421,('Long gravity waves are',r'Long gravity waves are'))
Path('chapter10.tex').write_text(s)
