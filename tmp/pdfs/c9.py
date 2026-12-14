from config import *
s=(root/'chapter9.tex').read_text()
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
s=s.replace('й','ĭ').replace(r'\mathbf{cn}',r'c\mathbf{n}').replace(r'\mathcal{T}','T').replace(r'\text{im }',r'\operatorname{Im}')
edit(322,(r'$v \sim cl',r'$\nu \sim cl'),('Lu/v',r'Lu/\nu'),('$R',r'$\mathrm R'))
edit(325,(r'\nabla \delta\rho',r'\nabla \delta p'),(r'\mathbf{k} \cdot \delta p',r'\mathbf{k}\delta p'))
edit(328,(r'\frac{v}{c_*^2}',r'\frac{v^2}{c_*^2}'),(r'^{\gamma-1/\gamma}',r'^{(\gamma-1)/\gamma}'))
edit(329,(r'\rho_0/p','p_0/p'))
edit(331,(r"\bar{p}'_2",r"\ddot{p}'_2"),(r'[\frac{1}{2}v^2',r'[\frac{1}{4}v^2'),(r'$v \cdot \nabla',r'$\mathbf{v} \cdot \nabla'),(r'$(v \cdot \nabla  v)',r'$(\mathbf{v} \cdot \nabla  \mathbf{v})'),(r'between $v$ and $q$',r'between $\mathbf{v}$ and $\mathbf{q}$'))
edit(332,(r'ik_z z + A \exp(-ik_z z))',r'ik_z z) + A \exp(-ik_z z)'),(r'\cos \theta - 1',r'\csc \theta - 1'),(r'\cos \theta + 1',r'\csc \theta + 1'))
def split86(t):
 a,b=t.split(r'\[w_2 - w_1 = ',1)
 expr,b=b.split(r'\]',1)
 left,right=expr.split(r'+ \frac{1}{2}',1)
 return a+r'\[\begin{aligned} w_2-w_1 &='+left+r'\\ &+ \frac{1}{2}'+right+r'\end{aligned}\]'+b
page(336,split86)
edit(337,(r'\partial p/\partial p',r'\partial p/\partial \rho'))
s=re.sub(r'(?<![A-Za-z{])M(?=_[12*])',lambda m:r'\mathrm{M}',s)
edit(341,(')_x < 0',')_s < 0'))
edit(343,(r'\sqrt{(2 V_1)(p_2',r'\sqrt{2 V_1}(p_2'),(r'p_2]}}.\tag{89.5}',r'p_2]}.\tag{89.5}'))
edit(344,(r'\[\mathrm{M}_1 - 1',r'\[\left.\begin{gathered}\mathrm{M}_1 - 1'),(r'\quad \} \\ \rho_2',r'\\ \rho_2'),(r'\quad \}\tag{89.12}',r'\end{gathered}\right\}\tag{89.12}'))
edit(345,(r'\delta v = \delta v^{(\text{ent})} + \delta v^{(s)}',r'\delta\mathbf{v} = \delta\mathbf{v}^{(\text{ent})} + \delta\mathbf{v}^{(s)}'))
def note347(t):
 a,*b=t.split(r'\fn{')
 for z in b:
  note,rest=z.split('}',1)
 a,*notes=re.split(r'(\\fn\{.*?\}(?=\\fn|\n))',t)
 t=''.join([a]+notes[1::2])
 for st,k in zip(notes[::2],['quantities','final result.',r'$V_1$.','in motion.']):
  if k=='quantities':k='compatibility condition'
  if k not in t:print('miss',k)
  t=t.replace(k,k+st.replace(')_x < 0',')_s < 0'),1)
 return t
page(347,note347)
edit(352,(r'\sqrt{[2\gamma(\gamma - 1)]} p_1',r'\sqrt{[2\gamma(\gamma - 1)]}}\frac{p_2}{p_1'))
edit(357,(r'\right)^{\frac{1}{2}}',r'\right)^{3/2}'),(r'1)^{\frac{1}{2}}',r'1)^{3/2}'))
edit(359,('jdV',r'j\dd V'),('vdv',r'v\dd v'))
edit(362,(r'$v \sim lv',r'$\nu \sim lv'),(r'\partial^2 p/\partial p^2',r'\partial^2 \rho/\partial p^2'))
edit(363,(r'get $\alpha_v',r'get $\alpha_p'))
edit(365,(r'\chi \gg v',r'\chi \gg \nu'),(r'$v$ may be',r'$\nu$ may be'))
page(366,lambda t:t.replace(')_v',')_V'))
page(347,lambda t: re.sub(r' The compatibility condition(\\fn\{All these.*?factors\.\})',r'\1 The compatibility condition',t))
Path('chapter9.tex').write_text(s)
