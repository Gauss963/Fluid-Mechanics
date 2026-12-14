from pathlib import Path
import re
q=Path('tmp/pdfs')
s=Path('../Mechanics/main.tex').read_text().split('\\input{publication}')[0].replace('Vol. 1','Vol. 6').replace('MECHANICS','FLUID MECHANICS').replace('Third English','Second English').replace('{2.6em}','{3.3em}').replace('{2.5em}','{3.1em}').replace('xt@2.5em','xt@3.1em')
s=s.replace(r'\begin{document}',r'''\hypersetup{pdftitle={Fluid Mechanics, Second Edition},pdfauthor={L. D. Landau and E. M. Lifshitz}}
\newcommand{\frontchapter}[1]{\chapter*{#1}\markboth{#1}{#1}\addcontentsline{toc}{chapter}{#1}}
\begin{document}''')
Path('main.tex').write_text(s+r'''\hypersetup{pageanchor=true}
\setcounter{page}{1}
\input{publication}
\tableofcontents
\input{preface}
\input{biography}
\input{notation}

\mainmatter
'''+''.join('\\input{chapter%d}\n'%i for i in range(1,17))+r'''\backmatter
\input{index}
\end{document}
''')
Path('index.tex').touch()
s=Path('cover/Fluid-Mechanics.tex').read_text()
t=Path('../Mechanics/cover.tex').read_text()
Path('cover.tex').write_text(t[:t.index(r'\def\coColors')].replace('Vol. 1','Vol. 6').replace('cover/Mechanics','cover/Fluid-Mechanics')+s[s.index(r'\def\coColors'):s.index(r'\input{cover-layout}')]+t[t.index(r'\newfontfamily'):])
def tx(i):
 return (q/f'{i}.txt').read_text().replace(' \n','\n').strip()
def paragraphs(s,firsts):
 for first in firsts.split('|'):
  assert '\n'+first in s,first
  s=s.replace('\n'+first,'@'+first)
 s=s.replace('com-\nponents','components').replace('-\n','-').replace('\n',' ').replace('@','\n\n').replace('§§30-32',r'\S\S\,30--32').replace('1954-1959','1954--1959').replace('revisé','revise').replace('Evgeniî','Evgeniï').replace('E.M.','E. M.').replace('—','---')
 s=re.sub('"([^"]*)"',"“"+r"\1"+"”",s)
 return re.sub(r'\b([A-Z])\. (?=[A-Z])',r'\1.~',s)
a=paragraphs(tx(5).split('\n',1)[1].split('\nInstitute')[0],'Despite|In recent|There is|There have|This book|In the revision')
b=paragraphs(tx(6).split('\n',1)[1].split('\nMoscow')[0],'The nature|In a field|We should')
Path('preface.tex').write_text(r'''\frontchapter{Preface to the second English edition}
'''+a+r'''

\bigskip
\noindent\emph{Institute of Physical Problems}\hfill E.~M.~\textsc{Lifshitz}\\
\emph{August 1984}

\frontchapter{Preface to the first English edition}
'''+b+r'''

\bigskip
\noindent\emph{Moscow 1958}\hfill L.~D.~\textsc{Landau}\\
\null\hfill E.~M.~\textsc{Lifshitz}
''')
c=paragraphs(tx(7).split('\n',1)[1].split('\nf By')[0]+'\n'+tx(8).split('\n',2)[-1],'Lifshitz was|Lifshitz\'s scientific|Modern ferro|In a 1937|A paper|A most|A decisive|A new approach|E. M. Lifshitz made|His life-long|The Course of Theoretical Physics became|The Course of Theoretical Physics remains|A versatile|A tremendous|E. M. Lifshitz accomplished')
Path('biography.tex').write_text(r'''\frontchapter{Evgenii Mikhailovich Lifshitz (1915--1985)}
\noindent '''+c.replace('Lifshitz.',r'''Lifshitz.\footnote{By A.~F.~Andreev, A.~S.~Borovik-Romanov, V.~L.~Ginzburg, L.~P.~Gor'kov, I.~E.~Dzyaloshinskiï, Ya.~B.~Zel'dovich, M.~I.~Kaganov, L.~P.~Pitaevskiï, E.~L.~Feïnberg, and I.~M.~Khalatnikov; published in Russian in \emph{Uspekhi fizicheskikh nauk} \textbf{148}, 549--550, 1986. This translation is by J.~G.~Adashko (first published in \emph{Soviet Physics Uspekhi} \textbf{29}, 294--295, 1986), and is reprinted by kind permission of the American Institute of Physics.}''',1)+'\n')
