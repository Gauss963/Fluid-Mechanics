from config import *
from zipfile import ZipFile
import fitz,hashlib,os,shutil
q=root;t=Path((q/'extracted').read_text())
a=fitz.open(t/'main.pdf')
b=fitz.open('main.pdf')
assert len(a)==len(b)
with ZipFile('fluid-mechanics-latex.zip') as z:
 for n in z.namelist():assert z.read(n)==Path(n).read_bytes()
for x,y in zip(a,b):
 assert x.get_text()==y.get_text(),x.number
 assert x.get_pixmap().digest==y.get_pixmap().digest,x.number
print('Rebuild verified',len(a),flush=True)
r=json.loads((q/'md5.json').read_text())
diff=[]
for label,doc in (('new',b),('old',fitz.open('Fluid Mechanics note.pdf'))):
 for i in range(1,len(doc)+1):
  name='%03d.png'%i
  p=q/'render'/label/name
  if label=='new' and hashlib.md5(p.read_bytes()).hexdigest()!=r.get(name):diff.append(i)
  dest=Path('proof')/label/name
  if not dest.exists() or not p.samefile(dest):
   shutil.copyfile(p,dest)
print('changed',diff)
for n in range(1,137,20):shutil.copyfile(q/f'plate{n}.png',f'proof/plate{n}.png')
print('warnings',[(str(p),m[0]) for p in [Path('main.log')]+list((q/'chapters').glob('ch[0-9]*.log')) for m in re.finditer(r'Overfull|Underfull|Missing character|Warning:',p.read_text())])
