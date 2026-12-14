from pathlib import Path
import numpy as np
from scipy.optimize import brentq
r=.94;R=2.68;b=.618;h=np.sqrt(1-b*b);N=13
def xy(u,v):
 return ((R+r*np.cos(v))*np.cos(u),b*(R+r*np.cos(v))*np.sin(u)+h*r*np.sin(v))
def pos(u):return xy(u,N*u+.68)
def side(u):return -h*np.sin(u)*np.cos(N*u+.68)+b*np.sin(N*u+.68)
def outline(u):
 v=np.arctan2(h*np.sin(u),b)
 return xy(u,v),xy(u,v+np.pi)
x=np.linspace(0,2*np.pi,701)
s=r'''% Orthographic projection of a winding on a torus. The sign of the
% surface normal along the viewing direction separates the hidden arcs.
\begin{tikzpicture}[mechanics]
'''
def path(a):
 return '--\n  '.join('--'.join('(%.4f,%.4f)'%p for p in a[j:j+5]) for j in range(0,len(a),5))
ext,inner=zip(*map(outline,x[::10]))
s+=r'\fill[even odd rule,BodyBlue!4] '+path(ext)+'--cycle\n  '+path(inner)+'--cycle;\n'
s+=r'\draw[AngleInk,dash dot] (0,0) ellipse (2.68 and 1.656);'+'\n'
pts=[0]+[brentq(side,a,b1) for a,b1 in zip(x,x[1:]) if side(a)*side(b1)<0]+[x[-1]]
for a,c in zip(pts,pts[1:]):
 if c-a<.001:continue
 style='FieldTeal,motion=.52' if side((a+c)*.5)>0 else 'Guide!72,thin,dashed'
 s+=r'\draw['+style+'] '+path(list(map(pos,np.linspace(a,c,21))))+';\n'
for a in (inner,ext):s+=r'\draw[track] '+path(a)+'--cycle;\n'
Path('figures/fig018.tex').write_text(s+r'\end{tikzpicture}'+'\n')
