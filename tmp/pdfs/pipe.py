import numpy as np
from scipy.optimize import brentq
from pathlib import Path
r=np.geomspace(4000,1e7,48)
f=[100*brentq(lambda a:1/np.sqrt(a)-.88*np.log(x*np.sqrt(a))+.85,.003,.07) for x in r]
s=r'''\begin{tikzpicture}[mechanics]
\begin{loglogaxis}[width=10.6cm,height=7.1cm,xmin=1000,xmax=1e7,ymin=.7,ymax=10,
 xtick={1e3,1e4,1e5,1e6,1e7},minor xtick num=8,ytick={.7,1,1.5,2,3,4,6,8,10},
 yticklabels={$0.7$,$1$,$1.5$,$2$,$3$,$4$,$6$,$8$,$10$},
 tick style={Guide},tick label style={font=\footnotesize},tick pos=left,
 xlabel={$\mathrm R$},ylabel={$100\,\lambda$}]
% Equations (43.6) and (43.5), respectively.
\addplot[BodyBlue,very thick] coordinates {(1000,6.4) (5200,1.230769)};
\addplot[FieldTeal,very thick] coordinates {
'''
for j,(x,y) in enumerate(zip(r,f)):s+='(%.4f,%.6f)'%(x,y)+ ('\n' if j%4==3 else ' ')
Path('figures/fig032.tex').write_text(s+'};\n\\end{loglogaxis}\n\\end{tikzpicture}\n')
print(f[0],f[-1])
