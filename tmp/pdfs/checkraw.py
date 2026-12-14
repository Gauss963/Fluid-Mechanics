import re,fitz,sys,collections,unicodedata,difflib
from pathlib import Path
from convert import *
d=fitz.open('Fluid Mechanics note.pdf')
new=fitz.open('main.pdf')
def words(s):
 s=unicodedata.normalize('NFKD',s.lower())
 s=re.sub(r'[\xad-]\s*\n','',s)
 return re.findall('[a-z]{3,}',s)
def diff(a,b,n):
 m=difflib.SequenceMatcher(None,a,b,autojunk=False)
 for op,i,j,k,l in m.get_opcodes():
  if op=='equal' or (max(j-i,l-k)<4):continue
  if ' '.join(a[i:j]) in ' '.join(b) and ' '.join(b[k:l]) in ' '.join(a):continue
  print(n,' '.join(a[i:j])[:92],'>>',' '.join(b[k:l])[:92])
def read(p):
 return '\n'.join(''.join(s['text'] for s in l['spans']) for b in p.get_text('dict',flags=0)['blocks'] for l in b['lines'] if l['bbox'][1]>61)
def strip(s):
 s=re.sub(r'\$[^$]*?\$|\\\[.*?\\\]|\\begin\{figure\}.*?\\end\{figure\}',' ',s,flags=re.S)
 s=re.sub(r'\\(problem|solution)\b',r' \1 ',s)
 return words(re.sub(r'\\[a-zA-Z]+','',s))
def tags(n):
 return [m.group(1) for b in d[n-1].get_text('dict',flags=0)['blocks'] for l in b['lines'] if l['bbox'][0]>350 for m in [re.fullmatch(r'\((\d+\.\d+[a-z]?)\)',''.join(s['text'] for s in l['spans']).strip())] if m]
def check(c):
 text=Path(f'chapter{c}.tex').read_text()
 pages={int(i):s for i,s in re.findall(r'% Source PDF (\d+)\s*(.*?)(?=% Source PDF |\Z)',text,re.S)}
 assert list(pages)==list(range(starts[c-1],max(pages)+1))
 labs=re.findall(r'\\tag\{(\d+\.\d+[a-z]?)\}',text)
 for sec in set(a.split('.')[0] for a in labs):
  b=[int(a.split('.')[1]) for a in labs if a.startswith(sec+'.') and a[-1].isdigit()]
  if b and b!=list(range(1,max(b)+1)):print('gap',sec,b)
 for n,s in pages.items():
  a=words(read(d[n-1]));b=strip(s)
  diff(a,b,n)
  for z in tags(n):
   if z not in labs:print('tag absent',n,z)
  for z in ['problem','solution']:
   if a.count(z)>b.count(z) and z=='solution':print('solutions?',n,a.count(z),b.count(z))
 print(c,'sections',text.count(r'\section{'),'labels',len(labs),'solutions',text.count(r'\solution'))
if __name__=='__main__':
 for c in map(int,sys.argv[1:]):check(c)
