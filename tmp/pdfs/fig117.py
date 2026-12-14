from pathlib import Path
p=Path('figures/fig117.tex')
s=p.read_text()
s=s[:s.index(r'\foreach')]+r'''\foreach \r/\sign/\colorname in {0/-1/FieldTeal,90/1/BodyBlue,-20/-1/FieldTeal,-46/-1/FieldTeal,-86/-1/FieldTeal,110/1/BodyBlue,136/1/BodyBlue,176/1/BodyBlue}{
\begin{scope}[rotate={\r},xscale=\sign]
'''+s[s.index(r'\draw[\colorname'):].replace(r'\end{scope}}}',r'\end{scope}}')
p.write_text(s)
