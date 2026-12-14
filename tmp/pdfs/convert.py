from config import *
from bs4 import BeautifulSoup,NavigableString
import sys,collections
def tex(s):
 for a,b in [('§',r'\S{}'),('–','--'),('—','---'),('…',r'\dots{}'),('“',chr(96)*2),('”',"''"),('’',"'"),('&',r'\&'),('%',r'\%'),('#',r'\#'),('ﬁ','fi'),('ﬂ','fl'),('−','-'),('′',"'"),('\xad',''),('°',r'\textdegree{}'),('×',r'\(\times\)')]:s=s.replace(a,b)
 s=re.sub(r'"([^"]+)"',lambda m:chr(96)*2+m[1]+"''",s)
 return re.sub(r'\b(i\.e\.|e\.g\.|cf\.|Fig\.|Figs\.) ',r'\1~',s)
def equation(s):
 s=s.strip().replace('−','-').replace('′',"'").replace('∂',r'\partial ').replace('⋅',r'\cdot ').replace('×',r'\times ').replace(r'\epsilon',r'\varepsilon')
 if i==11 and s.startswith(r'-\oint'):s=s.replace(r'\rho','p')
 if i==19:s=s.replace(r'- \oint \rho \mathbf{v} \cdot d\mathbf{f}.',r'- \oint p \mathbf{v} \cdot d\mathbf{f}.')
 if i==16:s=s.replace("V(p', s') - V(p, s)","V(p', s') - V(p', s)")
 if i in [17,18]:s=s.replace(r'\mathbf{1}',r'\mathbf{l}')
 if i==12:
  s=re.sub(r'(?<![A-Za-z\\])d?([vrg])(?![a-zA-Z])',lambda m:('d' if len(m[0])==2 else '')+r'\mathbf{'+m[1]+'}',s)
 if i==23:
  s=re.sub(r'\bv\b',r'\\mathbf{v}',s).replace(r'\omega',r'\bm{\omega}')
 for op,sub in [('grad',r'\nabla '),('div',r'\nabla\cdot '),('curl',r'\nabla\times '),('rot',r'\nabla\times ')]:
  s=re.sub(r'\\(?:operatorname|mathbf|mathrm|text|mathop|boldsymbol)\{\s*'+op+r'\s*\}|(?<![A-Za-z])\\?'+op+r'\b',lambda m:sub,s)
 s=re.sub(r'\\(?:mathrm|text)\{\s*d\s*\}',r'\\dd ',s)
 s=re.sub(r'\\(?:mathrm|text)\{i\}',r'\\ii ',s)
 s=re.sub(r'\\(?:mathrm|text)\{e\}',r'\\e ',s)
 s=re.sub(r'\\(?:mathbf|boldsymbol)\{(\\[a-zA-Z]+)\}',r'\\bm{\1}',s)
 s=re.sub(r'(?<![a-zA-Z\\])d(?=\}\{(?:\\dd|d)|\s*[/\\(]|[a-zA-Z]{1,2}(?![a-zA-Z])|\^[{23])',r'\\dd ',s)
 s=re.sub(r'(?<![a-zA-Z\\])([TpVsvw])d(?=[TVpsw]|\\(?:rho|mathbf|varepsilon))',r'\1\\,\\dd ',s)
 s=re.sub(r'(?<![A-Za-z\\])e\^',r'\\e^',s)
 s=re.sub(r'(?<!\\)\b(M|R)\b',lambda m:r'\mathrm{'+m[1]+'}' if i>64 and (i<104 and m[1]=='R' or i>320 and m[1]=='M') else m[1],s)
 s=s.replace(r'\dd iv',r'\nabla\cdot ').replace(r'\dd ot',r'\dot').replace(r'\quad \tag',r'\tag')
 if i>=104:
  from common import mathfix
  s=mathfix(s,i)
 return s.strip()
def span(t):
 if isinstance(t,NavigableString):return tex(str(t))
 if t.name=='math':
  e=equation(t.get_text())
  if e in [r'\dagger',r'\ddagger',r'\uparrow','†','‡']:return '†'
  if t.get('display')=='block':
   e=re.sub(r'\s*(?:\\[q]+uad\s*)?\((\d+(?:\.\d+)?[a-z]?)\)\s*$',r'\\tag{\1}',e)
   return r'\['+e+r'\]'
  return '$'+e+'$' if e else ''
 s=''.join(span(a) for a in t.children)
 if t.name in ('i','em'):return r'\emph{'+s+'}'
 if t.name in ('sup','sub') and s not in ['†','‡']:return r'\text'+('superscript' if t.name=='sup' else 'subscript')+'{'+s+'}'
 return s
def figure(n):
 return r'\begin{figure}[htbp]'+'\n'+r'  \centering\input{figures/fig%03d}'%n+'\n'+r'  \caption{}\label{fig:%d}'%n+'\n'+r'\end{figure}'
def page():
 raw=(root/'pages'/f'{i:03}.html').read_text()
 if i==23:raw=raw.split('restrictions on th')[0]+'restrictions on the choice of contours would have to be made in the derivation.</p></div>'
 if not raw.rstrip().endswith('</div>'):print(i,'truncated:',raw[-48:])
 d=BeautifulSoup(raw,'html.parser')
 body=[];notes=[];sec=0
 if i>=104:
  for sup in d.find_all('sup'):
   if re.fullmatch('[†‡§ ]+',sup.get_text()):sup.unwrap()
  for b in d.find_all('div'):
   if b.get('data-label')=='Footnote':
    for elem in list(b.find_next_siblings('div')):
     if elem.get('data-label')=='Equation-Block':
      elem['data-label']='Footnote'
     else:break
 figs=[j+1 for j,p in enumerate(figpages) if p==i]
 for b in d.find_all('div'):
  label=b.get('data-label')
  s=span(b).strip()
  if label in ['Page-Header','Page-Footer','Image','Picture','Figure','Diagram']:continue
  if label=='Caption' or re.fullmatch(r'FIG\.\s*\d+\.?',s):
   if not figs:print(i,'extra caption',s[:45]);continue
   s=figure(figs.pop(0))
  elif label=='Footnote':
   if i>=104:
    head=re.match(r'^(?:[†‡]+|\\S\{\}(?!\\S))\s*',s)
    if not head and notes:notes[-1]+='\n'+s
    else:notes.append(s[head.end():] if head else s)
   else:
    for part in re.split(r'(?=[†‡])',s):
     if part.strip():notes.append(part.strip().lstrip('†‡ '))
   continue
  elif label=='Section-Header' or re.match(r'^\\S\{\}\s*\d+\.',s) or s.upper() in ['PROBLEM','PROBLEMS']:
   if s.upper().strip('†‡. ')=='PROBLEMS':s=r'\problems'+('†' if '†' in s else '')
   elif s.upper().strip('†‡. ')=='PROBLEM':s=r'\par\medskip\centerline{\scshape Problem}\par\nobreak\smallskip'
   elif s.startswith(r'\S{}') or (i in sp and sections[sp.index(i)].lower() in s.lower() and not s.isupper()):
    if i not in sp:print(i,'section mismatch',s[:65]);body.append(s);continue
    sec+=1;s=r'\section{'+sections[sp.index(i)]+'}'+''.join(re.findall('[†‡]',s))
   elif i in starts and not s.upper().startswith('PROBLEM'):continue
   else:print(i,'header?',s[:60])
  elif label not in ['Equation-Block','Text']:print(i,label,s[:50])
  s=re.sub(r'^(?:\\emph\{)?PROBLEM\s+\d+[\.:]\}?\s*',r'\\problem ',s,flags=re.I)
  s=re.sub(r'^(?:\\emph\{)?SOLUTION[\.:,]\}?\s*',r'\\solution ',s,flags=re.I)
  s=re.sub(r'^ANSWER\.\s*',r'\\problemtitle{Answer.} ',s,flags=re.I)
  if s:body.append(s)
 if i in sp and sec!=1:print(i,'section',sec,body[0][:60] if body else None)
 if figs:print(i,'unplaced figures',figs);body.extend(figure(n) for n in figs)
 out=''
 for s in body:
  if out and not (s.startswith(r'\[') or out.endswith(r'\]') or s.startswith(r'\end{')):out+='\n'
  out+='\n'+s
 if i>=104:
  out=re.sub('[†‡](?: ?[†‡])+','†',out)
  out=re.sub(r'(?<!\\S\{\})\\S\{\}(?!\\S|\s*\d)', '†',out)
  if i==105:out=out.replace('$A(t)$ is\n','$A(t)$ is†\n')
  if i==145:out=out.replace('tensor\n','tensor†\n',1)
  if i==117:out=out.replace('locking}†','locking}†')
 k=len(re.findall('[†‡]',out))
 if k!=len(notes):print(i,'note count',k,len(notes))
 def foot(m):
  if notes:return r'\fn{'+notes.pop(0)+'}'
  return ''
 out=re.sub('[†‡]',foot,out)
 for n in notes:out+=r'\fn{'+n+'}'
 out=re.sub(r'\s+\\fn\{',lambda m:r'\fn{',out.strip())
 out=out.replace(r'\mathrm{cr}},1}',r'\mathrm{cr},1}').replace(r'\mathrm{cr}},2}',r'\mathrm{cr},2}')
 out=out.replace(r'\fn{}','')
 out=r'\origpage{'+str(i-9)+'}%\n'+out
 if i in starts:out=r'\chapter{'+titles[starts.index(i)]+'}\n'+out
 return out
if __name__=='__main__':
 for c in map(int,sys.argv[1:]):
  out=''
  for i in range(starts[c-1],starts[c]):
   if not (root/'pages'/f'{i:03}.html').exists():print('waiting',i);break
   body=page()
   if out and out.rstrip().endswith(('.',r'.\]','}')):out+='\n'
   out+='% Source PDF '+str(i)+'\n'+body+'\n'
  (root/f'chapter{c}.tex').write_text(out)
