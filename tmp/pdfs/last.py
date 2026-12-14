from pathlib import Path
import re
for i in (5,6,8,9,15,16):
 p=Path('chapter%d.tex'%i);s=p.read_text()
 s=re.sub(r' ([+\-])\s*(\\\\\s*&?\s*(?:\\q?quad\s*)?)\1 ',r' \2{}\1 ',s)
 s=s.replace(r"\bm{\sigma}'_{ik}",r"\sigma'_{ik}").replace('cdT_{01}',r'c\,\dd T_{01}')
 if i==16:
  s=s.replace('At very low temperatures, where nearly',r'\enlargethispage{1pt}At very low temperatures, where nearly')
  s=s.replace(r"\rho s \nabla  T$"+'\n% Source PDF 536\n'+r'\origpage{527}%'+ '\n+ $'+r'\rho \nabla  \mu$',r"\rho s \nabla T + \rho \nabla \mu$"+'\n% Source PDF 536\n'+r'\origpage{527}%'+ '\n')
 p.write_text(s)
