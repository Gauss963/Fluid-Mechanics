from config import *
s=(root/'chapter14.tex').read_text()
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
edit(495,('v_1/v_1',r'v_1l/\nu_1'),('v_2/v_2',r'v_2l/\nu_2'))
edit(497,(r'\text{re }',r'\operatorname{Re}'),(r'\right] - 1,',r'-1\right],'),('{iky',r'{\ii ky'))
edit(498,(r'\text{im }',r'\operatorname{Im}'))
edit(502,(r'\sqrt{q})] \pm',r'\sqrt{q})]} \pm'),(r'\sqrt{q})]}}.',r'\sqrt{q})]}.'))
edit(513,('c_r T_1','c_v T_1'))
for k in (9,11):
 def split(t):
  return re.sub(r'\\\[(v_[12]) = (.+?) \+ (\\(?:sqrt|frac).+?)(\\tag\{129\.'+str(k)+r'\})',r'\\[\\begin{aligned}\1&= \2\\\\ &\\quad{}+ \3\\end{aligned}\4',t)
 page(502,split)
Path('chapter14.tex').write_text(s)
