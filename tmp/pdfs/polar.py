from math import *
from scipy.optimize import brentq,minimize_scalar
from scipy.integrate import solve_ivp
import numpy as np
def save(n,s):
 open(f'figures/fig{n:03}.tex','w').write('\\begin{tikzpicture}[mechanics]\n'+s+'\n\\end{tikzpicture}\n')
def xy(x,y):return f'({x:.5f},{y:.5f})'
def path(pts,sty):return '\\draw['+sty+'] plot coordinates {'+' '.join(xy(*p) for p in pts)+'};\n'
p=.30
def pol(x):return (1-x)*sqrt(max(0,(x-p)/(.8333333333333+p-x)))
ma=minimize_scalar(lambda x:-pol(x)/x,bounds=(p,1),method='bounded').x
b=brentq(lambda x:pol(x)-.325*x,ma,1)
a=brentq(lambda x:pol(x)-.325*x,p,ma)
ph=degrees(atan((1-b)/pol(b)))
def pt(x):return xy(8*x,8*pol(x))
s=r'''\draw[axisline] (0,-2.88)--(0,4.37) node[left] {$v_{2y}$};
\draw[axisline] (-.3,0)--(8.86,0) node[below] {$v_{2x}$};
\node[below left] at (0,0) {$O$};'''+'\n'
for sign in (1,-1):s+=path([(8*x,sign*8*pol(x)) for x in p+(1-p)*np.linspace(0,1,100)**2],'track')
for x,name,anchor in [(p,'P','below left'),(1,'Q','above right'),(a,'A','above left'),(b,'B','above right'),(ma,'C','above')]:
 s+=r'\coordinate ('+name+') at '+pt(x)+r';\node[pt,label='+anchor+':$'+name+'$] at ('+name+') {};\n'
j=8*cos(radians(ph))
s+=r'''\draw[alt] (0,0)--(B);
\draw[guide] (0,0)--(C);
\draw[ForceRed,dashed] (0,0)--(%.4f:%.5f) coordinate (D);
\draw[guide] (Q)--($(Q)!1.08!(D)$);
\draw[Guide] ($(D)!3mm!(Q)$)--++(%.4f:-.3)--($(D)!3mm!(0,0)$);
'''%(ph,j,ph)
for ang,r,lab,anchor in [(degrees(atan(.325)),.78,r'\chi','below'),(degrees(atan(pol(ma)/ma)),1.68,r'\chi_{\max}','below'),(ph,1.23,r'\phi','above left')]:
 s+=r'\draw[ang] (%.3f,0) arc(0:%.4f:%.3f);'%(r,ang,r)+r'\node['+anchor+',AngleInk] at '+('(%s:1.23)'%ang if lab==r'\phi' else xy(r,-.05))+' {$'+lab+'$};\n'
save(64,s)
def chi(m,f):
 f=radians(f)
 return degrees(atan(2*(sin(f)**2-1/m**2)/(tan(f)*(1.4+cos(2*f)+2/m**2))))
def peak(m):return minimize_scalar(lambda a:-chi(m,a),bounds=(degrees(asin(1/m)),90),method='bounded').x
def sonic(m):
 def func(a):
  t=radians(a)
  return (2/m**2+.4)/(2.8*sin(t)**2-.4/m**2)+2*cos(t)**2/(2/m**2+.4*sin(t)**2)-1
 return brentq(func,degrees(asin(1/m)),90)
s=r'''\begin{scope}[x=.129cm,y=.198cm]
\draw[very thin,Guide!22,xstep=10,ystep=5] (0,0) grid (90,45);
\draw[Guide] (0,0) rectangle (90,46);
\foreach \i in {10,20,...,90} \node[below,font=\scriptsize] at (\i,0) {$\i^\circ$};
\foreach \i in {0,5,...,45} \node[left,font=\scriptsize] at (0,\i) {$\i^\circ$};
\node[below=15pt] at (45,0) {Shock angle $\phi$};
\node[rotate=90] at (-10,23) {Deviation angle $\chi$};
'''
for m in [1.2,1.4,1.6,2,3,4,5,10,1.e6]:
 mu=degrees(asin(1/m));pk=peak(m)
 for l,h,sty in [(mu,pk,'track'),(pk,90,'BodyBlue,dashed')]:
  s+=path([(f,chi(m,f)) for f in np.linspace(l,h,65)],sty)
ms=1+np.geomspace(.000001,2.e5,116)
for func,sty in [(sonic,'FieldTeal,very thick'),(peak,'ForceRed,thick,densely dashed')]:
 s+=path([(func(m),chi(m,func(m))) for m in ms],sty)
for m,f in [(1.2,61),(1.4,50),(1.6,44),(2,38),(3,32),(4,34),(5,36),(10,33),(1e6,34)]:
 s+=r'\node[above left,font=\scriptsize,inner sep=1.1pt,text=BodyBlue] at '+xy(f,chi(m,f))+' {$'+(str(m) if m<100 else r'\mathrm M_1=\infty')+'$};\n'
s+=r'''\node[FieldTeal,left,font=\scriptsize] at (60,27) {$\mathrm M_2=1$};
\node[ForceRed,right,font=\scriptsize] at (65,26) {$\chi=\chi_{\max}$};
\node at (44,17) {$\mathrm M_2>1$};
\node at (74,20) {$\mathrm M_2<1$};
\end{scope}'''
save(66,s)
# Taylor-Maccoll flow, integrate inward from the shock to zero polar velocity
def cone(m,b):
 u=1/sqrt(1+5/m**2)
 def ode(t,y):
  r,v=y;w=.2*(1-r*r-v*v)
  return v,(r*v*v-w*(2*r+v/tan(t)))/(w-v*v)
 def event(t,y):return y[1]
 event.terminal=True
 y=[u*cos(b),-u*sin(b)*(.4+2/(m*sin(b))**2)/2.4]
 sol=solve_ivp(ode,(b,.0001),y,events=event,rtol=1e-7,atol=1e-9)
 return degrees(sol.t[-1])
def cl(m):return -minimize_scalar(lambda b:-cone(m,b),bounds=(asin(1/m)+.00001,pi/2-.00001),method='bounded').fun
s=r'''\begin{scope}[x=3.62cm,y=.101cm]
\draw[Guide] (1,0) rectangle (3.5,60);
\foreach \i in {1,1.5,...,3.5} \draw (\i,1)--(\i,0) node[below] {$\i$};
\foreach \i in {0,10,...,60} \draw (1.04,\i)--(1,\i) node[left] {$\i^\circ$};
\node[below=15pt] at (2.25,0) {$\mathrm M_1$};
\node[rotate=90] at (.65,30) {$\chi_{\max}$};
'''
for fn,sty in [(cl,'FieldTeal'),(lambda m:chi(m,peak(m)),'BodyBlue')]:
 s+=path([(1.,0.)]+[(m,fn(m)) for m in 1+2.5*np.linspace(0,1,68)[1:]**2],sty+',thick')
 s+=path([(3,fn(10000)),(3.5,fn(10000))],sty+',dashed')
s+=r'''\node[FieldTeal,rotate=20] at (2.2,46.7) {Cone};
\node[BodyBlue,rotate=23] at (2.24,30.4) {Wedge};
\end{scope}'''
save(65,s)
