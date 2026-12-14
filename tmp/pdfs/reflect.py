import numpy as np
from scipy.optimize import brentq,minimize_scalar
from pathlib import Path
def critical(q,g):
 if q==1:return 90.
 z=(g-1+(g+1)*q)/(g+1+(g-1)*q)
 n=(g-1+(g+1)*q)/(2*g)
 def f(a):
  b=np.arctan(z*np.tan(a))
  w=np.sin(b)**2/n
  if w>=1:return a-b
  def loss(h):return 2/np.tan(h)*(w-np.sin(h)**2)/(g+np.cos(2*h)+2*w)
  return a-b+np.arctan(minimize_scalar(loss,bounds=(np.arcsin(np.sqrt(w)),np.pi/2),method='bounded').fun)
 return np.rad2deg(brentq(f,1e-8,np.arctan(np.sqrt(n/(1-n))/z)))
s=r"""\begin{tikzpicture}[mechanics,x=7cm,y=.11667cm]
\draw[Guide] (0,30)rectangle(1,90);
\foreach \x in {0,.2,...,1} \draw[Guide](\x,31)--(\x,30)node[below]{$\pgfmathprintnumber[fixed]{\x}$};
\foreach \y in {30,40,...,80} \draw[Guide](.02,\y)--(0,\y)node[left]{$\y^\circ$};
\node at (-.2,60){$\alpha_{1k}$};\node at (.5,22){$p_1/p_2$};
"""
for g,c in [(1.4,'BodyBlue'),(5/3,'FieldTeal')]:
 print([round(critical(i/10,g),2) for i in range(11)])
 s+=r'\draw[thick,'+c+'] plot coordinates {\n'+'\n'.join('(%.7f,%.6f)'%(q,critical(q,g)) for q in 1-np.linspace(1,0,141)**2)+'};\n'
Path('figures/fig106.tex').write_text(s+r"""\node[BodyBlue] at (.32,44) {$\gamma=7/5$};
\node[FieldTeal] at (.42,35.3) {$\gamma=5/3$};
\end{tikzpicture}
""")
