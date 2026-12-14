from config import *
for i in range(1,17):
 p=Path('chapter%d.tex'%i)
 s=p.read_text()
 s=s.replace('remainderof','remainder of').replace('consideringthe','considering the').replace(r'for all \fn{Except$y',r'for all\fn{Except $y').replace('the $x$-\n% Source PDF 395','the $x$-%\n% Source PDF 395')
 def clean(m):
  if int(m[2]) not in [8,9,14,17,21,23,27,29,30,33,34,35,47,52,54,61,66,70,73,74,75,76,78,79,81,82,83,86,87,88,94,95,103,104,111,112,114,116,119,122,124,125]:return m[0]
  return '\n'+m[1]+'%\n'
 s=re.sub(r'\n+?(\\begin\{figure\}[^%]*?\\input\{figures/fig(\d+)\}[^%]*?\\end\{figure\})\n+',clean,s)
 s=s.replace('meridional cross-\n','meridional cross-%\n')
 p.write_text(s)
