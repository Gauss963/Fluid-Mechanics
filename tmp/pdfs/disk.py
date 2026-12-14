from scipy.integrate import solve_bvp
import numpy as np
from pathlib import Path
def eq(t,y):
 f,a,g,b,h=y
 return np.array([a,f**2-g**2+h*a,b,2*f*g+h*b,-2*f])
def bc(a,b):
 return np.array([a[0],a[2]-1,a[4],b[0],b[2]])
x=np.linspace(0,20,201)
sol=solve_bvp(eq,bc,x,np.array([.5*x*np.exp(-x),.5*(1-x)*np.exp(-x),np.exp(-x),-np.exp(-x),-1+np.exp(-x)]),tol=1e-7)
assert sol.success
x=np.linspace(0,4.5,46)
f,_,g,_,h=sol.sol(x)
print(f.max(),g[-1],-h[-1])
t=r'''% Rotating disk, numerical solution of (23.2)–(23.3).
\begin{tikzpicture}[mechanics]
\begin{axis}[width=11cm,height=8.3cm,xmin=0,xmax=4.5,ymin=0,ymax=1,
 xtick distance=.5,ytick distance=.1,grid=major,major grid style={Guide!38,thin},
 tick style={Guide},tick label style={font=\footnotesize},xlabel={$z_1$}]
'''
for col,a in zip(['BodyBlue','FieldTeal','ForceRed'],[f,g,-h]):
 t+=r'\addplot[very thick,smooth,'+col+'] coordinates {\n'
 for j,(xx,y) in enumerate(zip(x,a)):t+='(%.1f,%.6f)'%(xx,y)+ ('\n' if j%5==4 else ' ')
 t+='};\n'
t+=r'''\node[BodyBlue,fill=white,inner sep=1pt] at (axis cs:1.58,.226) {$F$};
\node[FieldTeal,fill=white,inner sep=1pt] at (axis cs:4.23,.105) {$G$};
\node[ForceRed,fill=white,inner sep=1pt] at (axis cs:2.63,.765) {$-H$};
\end{axis}
\end{tikzpicture}
'''
Path('figures/fig007.tex').write_text(t)
