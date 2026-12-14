from config import *
s=(root/'chapter12.tex').read_text()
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
s=s.replace(r'\mathbf{\mathrm{M}}',r'\mathrm{M}').replace('M_',r'\mathrm{M}_')
edit(445,(r'_{zz} - \\ & -',r'_{zz}\\ &\quad{}-'))
edit(446,('*)$ ($\\dd','*)(\\dd'),('v)$ [$1','v)[1'),('c_*}$].','c_*}].$'))
edit(454,('by $v$, and $r$', 'by $v_r$ and $r$'))
edit(455,(r' - \right. \\ & \left. -',r' \right. \\ & \left. {}-'),(r'1)]c_*}',r'1)]}c_*'))
edit(456,(r'\dd v^',r'\dd \mathbf{v}^'),(r'\dd r^',r'\dd \mathbf{r}^'),(r'*)^{\frac{1}{2}}',r'*)^{1/3}'))
edit(457,(r'*)^{\frac{1}{2}}',r'*)^{1/3}'),(r'*)^{-\frac{1}{2}}',r'*)^{-1/3}'))
edit(458,(r' + \right. \\ & \left. +',r' \right. \\ & \left. {}+'))
edit(459,(r'\Gamma(-2k) \Gamma(-2k + \frac{5}{6})',r'\Gamma(-2k) \Gamma(-2k + \frac{2}{3})'))
edit(460,(r'\sqrt{\eta Z_{\frac{3}{4}}(\frac{2}{3}v\eta^{3/2})}',r'\sqrt{\eta}Z_{1/3}(\tfrac23\nu\eta^{3/2})'),(r'Z_{\frac{3}{4}}',r'Z_{1/3}'),('_v',r'_{\nu}'),('iv\\theta',r'i\nu\theta'),('where $v$',r'where $\nu$'),('v^2',r'\nu^2'))
edit(461,('c_i','C_z'))
edit(461,(r"3 \int_{C_z}",r"3 \int_{C_\zeta}"),(r")]_{C_z}",r")]_{C_\zeta}"))
edit(464,(r'\gamma = -\alpha',r'\gamma - \alpha'),(r'- 1 \right) F \left( \frac{1}{3}, \frac{5}{6}; \frac{2}{3}',r'- 1 \right)} F \left( \frac{1}{3}, \frac{5}{6}; \frac{3}{2}'),(r'\right)},\tag{119.13}',r'\right),\tag{119.13}'))
edit(466,(r'degree $k - \frac{1}{2}',r'degree $k - \frac{1}{3}'),(r'have $k < \frac{1}{2}',r'have $k < \frac{1}{3}'),(r'\frac{5}{2}',r'\frac{5}{6}'))
edit(470,(r'\sqrt{3+1}',r'\sqrt{3}+1'),(r'\sqrt{3-1}',r'\sqrt{3}-1'),(r'\frac{1}{8}(5\sqrt{3-8})',r'\frac{1}{6}(5\sqrt{3}-8)'),(r'\frac{1}{12}, \frac{1}{12}',r'\frac{13}{12}, \frac{19}{12}'),('REFLECTION AS A WEAK DISCONTINUITY',r'\subsection*{Reflection as a weak discontinuity}'))
edit(471,('2^9.3^4',r'2^9\cdot 3^4'))
edit(472,(r'\sqrt{3B\theta^{11/6}}',r'\sqrt{3}B\theta^{11/6}'),(r'\sqrt{3BA^{-5/6}x^{5/6}}',r'\sqrt{3}BA^{-5/6}x^{5/6}'),(r'A^{\frac{1}{4}} x^{\frac{1}{2}}',r'A^{1/3} x^{2/3}'),(r'-\frac{1}{6}$. $6.25',r'-\frac{11}{6}\cdot 6.25'))
edit(473,('REFLECTION AS A SHOCK WAVE',r'\subsection*{Reflection as a shock wave}'),(r'|\theta + \frac{3}{2}',r'|\theta + \frac{2}{3}'))
edit(474,(r'\sqrt{\eta\delta\eta}',r'\sqrt{\eta}\,\delta\eta'))
edit(475,(r'\sqrt{\eta} \dd \eta',r'\sqrt{\eta}\,\delta\eta'))
Path('chapter12.tex').write_text(s)
