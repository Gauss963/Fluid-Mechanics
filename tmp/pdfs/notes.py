from config import *
from bs4 import BeautifulSoup
import sys
for i in range(104,541):
 a=BeautifulSoup((root/'pages'/f'{i:03}.html').read_text(),'html.parser')
 f=[b for b in a.find_all('div') if b['data-label']=='Footnote']
 if not f:continue
 z=' '.join(b.get_text().strip() for b in a.find_all('div') if b['data-label'] not in ['Footnote','Page-Header'])
 k=re.findall(r'[†‡]+(?: [†‡])?|§(?!\d|\s*\d)',z)
 if len(k)!=len(f) or any(len(m)>1 or m=='§' for m in k): print(i,''.join(k),*[''.join(t.get_text().strip().split())[:9] for t in f])
