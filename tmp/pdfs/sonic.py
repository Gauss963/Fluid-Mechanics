import numpy as np
from pathlib import Path
s=r"""\begin{tikzpicture}[mechanics,x=1.35cm,y=2.1cm]
\draw[Guide!35,thin] (-2.5,-2.5) grid[xstep=.5,ystep=.5] (2.5,2.5);
\draw[Guide](-2.5,-2.5) rectangle(2.5,2.5) (-2.5,0)--(2.5,0) (0,-2.5)--(0,2.5);
\foreach \x in {-2,-1,0,1,2}\node[below] at (\x,-2.5) {$\x$};
\foreach \y in {-2.5,-2,...,2.5}\node[left] at (-2.5,\y) {$\pgfmathprintnumber[fixed]{\y}$};
\node[below]at(0,-2.78){$xy^{-4/5}$};
\node[above]at(-2.03,2.58){$\eta y^{2/5},\ \theta y^{3/5}$};
"""
for k,t in [(1,np.linspace(.015,(5*np.sqrt(3)+8)/6,285)),(-1,np.geomspace((5*np.sqrt(3)-8)/6,.012,112))]:
 a=1 if k==1 else (9*np.sqrt(3)+1)/(9*np.sqrt(3)-1)
 x=a**.2*(2*t-k)/(2*t**.4)
 eta=a**.4*t**.2*(t-k)
 theta=a**.6*t**.8*(3*k-2*t)/3
 print(x[0],x[-1],eta[-1],theta[-1])
 for y,col in [(eta,'BodyBlue'),(theta,'FieldTeal')]:
  s+=r'\draw[thick,'+col+'] plot coordinates {\n'+'\n'.join('(%.6f,%.6f)'%(i,j) for i,j in zip(x,y) if abs(i)<2.53)+'};\n'
  if k==1:s+=r'\draw[dashed,'+col+'](%.6f,%.6f)--(%.6f,%.6f);\n'%(x[-1],y[-1],x[-1],.745 if col=='BodyBlue' else -.184)
Path('figures/fig124.tex').write_text(s+r"""\node[BodyBlue] at (-1.32,-.81){$\eta y^{2/5}$};
\node[FieldTeal] at (-1.24,.28){$\theta y^{3/5}$};
\end{tikzpicture}
""")
