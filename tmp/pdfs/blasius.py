from scipy.integrate import solve_ivp
import numpy as np
from pathlib import Path
a=solve_ivp(lambda t,v:[v[1],v[2],-v[0]*v[2]/2],(0,5),[0,0,.332057336215],atol=1e-11,rtol=1e-10,t_eval=np.linspace(0,5,51))
s=r"""% Blasius profile, f''(0) = 0.332057336215.
\begin{tikzpicture}[mechanics]
\begin{axis}[width=10cm,height=6cm,xmin=0,xmax=5,ymin=0,ymax=1,
 xtick distance=1,ytick distance=.2,tick align=outside,tick pos=left,
 tick style={Guide},tick label style={font=\footnotesize},xlabel={$\xi$},ylabel={$f'(\xi)$}]
\addplot[very thick,BodyBlue,smooth] coordinates {
"""
for j,(x,y) in enumerate(zip(a.t,a.y[1])):s+='(%.1f,%.6f)'%(x,y)+ ('\n' if j%5==4 else ' ')
Path('figures/fig027.tex').write_text(s+'};\n\\end{axis}\n\\end{tikzpicture}\n')
