from front import *
import fitz
d=fitz.open('Fluid Mechanics note.pdf');d[2].get_pixmap(clip=(216,522,262,565),matrix=fitz.Matrix(4,4),colorspace=fitz.csGRAY).save('figures/imprint.png')
def table(v):
 return '\\\\\n'.join(re.sub(r'^(Volume \d+):? ',r'\1 & ',l) for l in v)
v=re.sub(r'(Volume \d+:?)\n',r'\1 ',tx(1)).splitlines()
t=tx(4).splitlines()
pub=r'''\thispagestyle{empty}
\vspace*{.1\textheight}
\noindent{\Large\bfseries Other Titles in the Series}
\bigskip

\noindent\textsc{Landau and Lifshitz\quad Course of Theoretical Physics}
\medskip

{\renewcommand{\arraystretch}{1.4}
\noindent\begin{tabular}{@{}ll@{}}
'''+table(v[2:11])+r'''
\end{tabular}

\bigskip
\noindent Also by L.~D.~Landau and E.~M.~Lifshitz (based on the \emph{Course of Theoretical Physics})
\medskip

\noindent\textsc{A Shorter Course of Theoretical Physics}
\medskip

\noindent\begin{tabular}{@{}ll@{}}
'''+table(v[-2:])+r'''
\end{tabular}}
\clearpage
\thispagestyle{empty}
\vspace*{\fill}
\begin{center}\input{figures/portrait}\end{center}
\vspace*{\fill}
\clearpage
\thispagestyle{empty}
\begin{center}
{\Huge\bfseries FLUID MECHANICS\par}
\bigskip
{\Large\bfseries Second Edition\par}
\bigskip
by\par\medskip
{\LARGE L.~D.~LANDAU and E.~M.~LIFSHITZ\par}
\medskip
\emph{Institute of Physical Problems, U.S.S.R. Academy of Sciences}\par
\vspace{2cm}
{\large\bfseries Volume 6 of Course of Theoretical Physics\\
Second English Edition, Revised\par}
\bigskip
\emph{Translated from the Russian by}\par
\medskip
{\large J.~B.~SYKES and W.~H.~REID\par}
\vfill
\input{figures/imprint}\par\bigskip
{\Large PERGAMON PRESS\par}
\medskip
OXFORD $\cdot$ NEW YORK $\cdot$ BEIJING $\cdot$ FRANKFURT\\
SÃO PAULO $\cdot$ SYDNEY $\cdot$ TOKYO $\cdot$ TORONTO
\end{center}
\clearpage
\thispagestyle{empty}
\begingroup\footnotesize\setlength{\parindent}{0pt}
\begin{tabular}{@{}>{\raggedright\arraybackslash\scshape}p{.27\linewidth}p{.68\linewidth}@{}}
'''
for i,label in enumerate(["U.K.","U.S.A.","People's Republic of China","Federal Republic of Germany","Brazil","Australia","Japan","Canada"]):
 pub+=label+' & '+' '.join(t[10+i*2:12+i*2])+r'\\[4pt]'+'\n'
pub+=r'''\bottomrule
\end{tabular}
\medskip

Copyright \copyright\ 1987 Pergamon Press plc
\medskip

\emph{'''+ ' '.join(t[27:31])+r'''}
\medskip

'''+ '\\\\\n'.join(t[31:36])+r'''
\bigskip

\textbf{Library of Congress Cataloging in Publication Data}\par\smallskip
Landau, L.~D. (Lev Davidovich), 1908--1968.\\
Fluid mechanics.\\
(Volume 6 of Course of theoretical physics)\\
Includes index.\\
Translation of: Mekhanika sploshnykh sred.\\
1. Fluid mechanics.\qquad I. Lifshits, E.~M. (Evgeniĭ Mikhaĭlovich)\qquad II. Title.\qquad III. Series:\\
Teoreticheskaia fizika. English; v.~6.\\
QA901.L283 1987\qquad 532\qquad 86--30498
\bigskip

\textbf{British Library Cataloguing in Publication Data}\par\smallskip
Landau, L.~D.\\
Fluid mechanics.---2nd ed.---(Course of theoretical physics; v.~6)\\
1. Fluid mechanics\\
I. Title\qquad II. Lifshits, E.~M.\qquad III. Series\\
532\qquad QC145.2
\medskip

ISBN 0-08-033933-6 (Hardcover)\\
ISBN 0-08-033932-8 (Flexicover)
\vfill

\emph{Printed in Great Britain by BPCC Wheatons Ltd, Exeter}
\endgroup
\clearpage
'''
Path('publication.tex').write_text(pub.replace(' pic,',' plc,').replace('OBW','0BW').replace('Sào','São'))
