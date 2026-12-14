import numpy as np
from pathlib import Path
g=1.4
a,b,c=-(13*g**2-7*g+12)/((3*g-1)*(2*g+1)),5*(g-1)/(2*g+1),3/(2*g+1)
d,e=-a/(2-g),-2/(2-g)
A=np.geomspace(1e-18,1,250)
v=(1+(g-1)/(g+1)*A)/g
B=(g+1)/(7-g)*(5-(3*g-1)*v)
C=(g+1)/(g-1)*(1-v)
x=((.5*(g+1)*v)**-2*B**a*A**b)**.2
y=x*v*(g+1)/2
rho=A**c*B**d*C**e
p=x*x*rho*(1-v)*v**2*(g+1)**3/(4*A*(g-1))
print(x[0],y[-1],p[0],p[-1],rho[-1])
s=r"""\begin{tikzpicture}[mechanics,x=6cm,y=6cm]
\draw[Guide] (0,0)node[below left]{$0$} rectangle (1,1) (1,0)node[below]{$1$};
\draw[guide] (.5,0)node[below]{$0.5$}--(.5,1) (0,.5)node[left]{$0.5$}--(1,.5);
\node at (.5,-.16) {$r/R$};
"""
for val,col,start in zip([rho,p,y],['ForceRed','FieldTeal','BodyBlue'],[0,p[0],0]):
 s+=r'\draw[thick,'+col+'] plot coordinates {(0,%.6f)\n'%start
 s+='\n'.join(' (%.6f,%.6f)'%(xx,yy) for xx,yy in zip(x,val))+'};\n'
Path('figures/fig094.tex').write_text(s+r"""\node[BodyBlue] at (.57,.61){$v/v_2$};
\node[FieldTeal] at (.19,.43){$p/p_2$};
\node[ForceRed] at (.73,.16){$\rho/\rho_2$};
\end{tikzpicture}
""")
k=2*(1-.7172)/(.7172*g)
print(k,np.roots([2,1/.7172-3-k,k]))
