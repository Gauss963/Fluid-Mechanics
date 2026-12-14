from pathlib import Path
p=Path('tmp/pdfs/convert.py')
s=p.read_text().replace(' body=[];notes=[];sec=0',r''' body=[];notes=[];sec=0
 if i>=104:
  for sup in d.find_all('sup'):
   if re.fullmatch('[†‡§ ]+',sup.get_text()):sup.unwrap()
  for b in d.find_all('div'):
   if b.get('data-label')=='Footnote':
    for elem in list(b.find_next_siblings('div')):
     if elem.get('data-label')=='Equation-Block':
      elem['data-label']='Footnote'
     else:break''')
a=s.index("   for part in re.split")
b=s.index("   continue",a)
s=s[:a]+r'''   if i>=104:
    head=re.match(r'^(?:[†‡]+|\\S\{\}(?!\\S))\s*',s)
    if not head and notes:notes[-1]+='\n'+s
    else:notes.append(s[head.end():] if head else s)
   else:
    for part in re.split(r'(?=[†‡])',s):
     if part.strip():notes.append(part.strip().lstrip('†‡ '))
'''+s[b:]
s=s.replace(" k=len(re.findall",r''' if i>=104:
  out=re.sub('[†‡](?: ?[†‡])+','†',out)
  out=re.sub(r'(?<!\\S\{\})\\S\{\}(?!\\S|\s*\d)', '†',out)
  if i==105:out=out.replace('$A(t)$ is\n','$A(t)$ is†\n')
  if i==145:out=out.replace('tensor\n','tensor†\n',1)
  if i==117:out=out.replace('locking}†','locking}†')
 k=len(re.findall''')
s=s.replace(" out=out.strip()",r''' out=re.sub(r'\s+\\fn\{',lambda m:r'\fn{',out.strip())
 out=out.replace(r'\mathrm{cr}},1}',r'\mathrm{cr},1}').replace(r'\mathrm{cr}},2}',r'\mathrm{cr},2}')
 out=out.replace(r'\fn{}','')''')
p.write_text(s)
