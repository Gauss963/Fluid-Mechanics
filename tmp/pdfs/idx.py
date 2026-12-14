from config import *
from collections import Counter
d=json.loads((root/'lines.json').read_text())
allpages=[]
for n in range(541,548):
 p=[]
 for j in range(2):
  x0=[(62,253),(64,255),(62,254),(64,257),(61,253),(64,256),(62,253)][n-541][j]
  entries=sorted([(y,x,s) for x,y,r,b,s in d[n-1] if (x>=250)==j and (150 if n==541 else 66)<=y<640])
  lines=[]
  for y,x,s in entries:
   if not lines or y-lines[-1][0]>4:lines.append((y,[]))
   lines[-1][1].append((x,s))
  for y,a in lines:
   a.sort()
   x=a[0][0];ind=round((x-x0)/7.5)
   s=' '.join(t for x,t in a)
   if ind>4 or len(s)>60:print(n,j,y,x,ind,s)
   p.append(' '*max(0,ind)+s)
 (root/f'i{n}').write_text('\n'.join(p))
 allpages.append(p)
(root/'idx').write_text('\n'.join('\n'.join(p) for p in allpages))
s=(root/'idx').read_text()
for a,b in [('95η.','95n.'),('1 16','116'),('25Iff','251ff'),('—','-'),('503-^','503-4'),('239^40','239-40'),('492^4','492-4'),('336^1','336-41'),('53 In.','531n.'),('30In.','301n.'),('15In.','151n.'),('101 n.','101n.'),('poly tropic','polytropic'),('Dissipation lange','Dissipation range'),('29. 68','29, 68'),('471.478','471, 478'),('45. 214','45, 214'),('Eulers equation',"Euler's equation"),("ZhukovskiT's","Zhukovskiï's"),('ZhukovskiTs',"Zhukovskiï's"),("Zhukovskflf's","Zhukovskiï's"),('LoïtsyanskiTs',"Loïtsyanskiï's"),('Kârmân','Kármán'),('ofsupensions','of suspensions'),('A-point',r'$\lambda$-point'),('Shockwaves,','Shock waves,'),('Dampling','Damping'),('\n   equation',' equation'),(',\n  453',', 453'),('Sound waves (contd.)\n','')]:
 s=s.replace(a,b)
s=re.sub(r'(?<=\d) *- *(?=\d)','--',s)
s=re.sub(r'(?<=\d),(?=\d)',', ',s)
q=r'''\titlespacing*{\chapter}{0pt}{8pt}{16pt}
\frontchapter{Index}
\begingroup
\setlength{\parindent}{0pt}
\setlength{\columnsep}{7mm}
\newcommand{\entry}[2]{\par\hangindent=\dimexpr#1em+1em\relax\noindent\hspace*{#1em}#2\par}
\newcommand{\iref}[2]{\hyperlink{original.#1}{#2}}
\footnotesize
\centerline{\itshape Page numbers refer to the original edition. Click a number to open the corresponding text.}
\medskip
\fontsize{9.5}{11.6}\selectfont
\raggedright
\begin{multicols}{2}
'''
prev='A'
def ref(m):
 a,b,c=m.groups()
 n=int(a)
 assert n<=531
 t=r'\iref{'+a+'}{'+a+(c or '')+'}'
 if b:
  z=int(a[:-len(b)]+b)
  assert n<=z<=531,(m[0],z)
  t+='--'+r'\iref{'+str(z)+'}{'+b+'}'
 return t
for l in s.splitlines():
 for n,phrase in enumerate(['Absolute instability','Critical','  exact solutions of','Kolmogorov and Obukhov','Rays, sound',' mean pressure change','Vibrations'],541):
  if l.startswith(phrase):q+=r'\hypertarget{indexpage.'+str(n)+'}{}%\n' 
 a=len(l)-len(l.lstrip())
 if not a and l[0].upper()!=prev and l[0].isalpha():
  prev=l[0].upper()
  q+=r'\vspace{.65\baselineskip}'+'\n'
 t=re.sub(r'(?<!^)(\d+)(?:--(\d+))?(ff?\.|n\.)?',ref,l.strip()).replace('xiii',r'\iref{xiii}{xiii}').replace('see also ',r'\emph{see also} ').replace('see ',r'\emph{see} ')
 q+=r'\entry{'+str(a)+'}{'+t+'}\n'
q+=r'''\end{multicols}
\endgroup
'''
Path('index.tex').write_text(q)
print(q.count(r'\iref{'),q.count(r'\entry{'))
