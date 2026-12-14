from config import *
import fitz,shutil
D=fitz.open('main.pdf')
P=Path('proof')
toc=D.get_toc()
names=D.resolve_names()
def target(s):return names[s]['page']+1
last=max(int(k[9:])+9 for k in names if re.fullmatch('original[.]\\d+',k))
index=toc[-1][2]
pg={1:3,2:4,3:5,4:6,5:toc[0][2],6:toc[1][2],7:toc[2][2],8:toc[2][2]+1,9:toc[3][2]}
for i in range(10,last+1):pg[i]=target('original.'+str(i-9))
for n in range(541,548):
 pg[n]=target('indexpage.'+str(n)) if 'indexpage.'+str(n) in names else index
ranges=[]
for n in range(1,548):
 if n not in pg:ranges.append([0,0]);continue
 a=pg[n]
 b=pg.get(n+1,index-1 if n<=540 else len(D))
 if n<7 or n+1 in starts or n==9:b=max(a,b-1)
 if n==4:b=6
 if n==8:b=toc[3][2]-1
 ranges.append([a,max(a,b)])
fig={}
for p in D:
 for b in p.get_text('dict',flags=0)['blocks']:
  for ln in b['lines']:
   m=re.fullmatch(r'Fig\. (\d+)', ''.join(s['text'] for s in ln['spans']).strip())
   if m:fig[int(m[1])]=p.number+1
print('new',len(D),'last original',last,'figures',len(fig),'index',index)
assert sorted(fig)==list(range(1,len(fig)+1))
if last==540:assert len(fig)==136
for i,p in fig.items():
 a,b=ranges[figpages[i-1]-1]
 ranges[figpages[i-1]-1]=[min(p,a),max(p,b)]
# Include the start of the second biography page, and displaced footnotes.
ranges[7][0]=toc[2][2]
for n,phrase in [(169,"integral converges rapidly at the lower limit"),(400,"the radial coordinate r (the characteristics"),(401,"occupied by three sets of characteristics"),(411,"piston which begins to move out of a pipe")]:
 ranges[n-1][1]=max(ranges[n-1][1],next(p.number+1 for p in D if phrase in p.get_text()))
t=(root/'viewer').read_text().replace('Mechanics','Fluid Mechanics').replace('199','547').replace('168 頁',str(len(D))+' 頁').replace("n>29?","n>9?").replace('(n-29)','(n-(n>=541?8:9))')
t=t.replace('MAPDATA',json.dumps(ranges)).replace('FIGDATA',json.dumps(figpages[:len(fig)])).replace('FIGNEW',json.dumps([0]+[fig[i] for i in sorted(fig)]))
cn='書前資料 序言 生平 符號表 理想流體 黏性流體 湍流 邊界層 流體熱傳導 擴散 表面現象 聲音 震波 一維氣體流動 間斷面的相交 二維氣體流動 繞有限物體的流動 燃燒流體力學 相對論流體力學 超流體動力學 索引'.split()
opts=''.join(f'<option value="{n}">'+(str(k-3)+'　' if 4<=k<20 else '')+c+'</option>' for k,(n,c) in enumerate(zip([1,5,7,9]+starts,cn)) if n in pg)
t=re.sub(r'<option value="1">.*?</select>',opts+'</select>',t,count=1)
t=re.sub('<span>圖版</span>.*?</nav>',''.join(f'<a href="proof/plate{i}.png">{i}–{min(i+19,len(fig))}</a>' for i in range(1,len(fig)+1,20) if (P/f'plate{i}.png').exists())+'</nav>',t)
t=t.replace('let [a,b]=ranges[n-1];','let [a,b]=ranges[n-1];').replace("for(let j=a;j<=b;j++)","if(a===0)$('r').textContent='尚未排版';else for(let j=a;j<=b;j++)")
Path('compare.html').write_text(t)
(root/'ranges.json').write_text(json.dumps(ranges))
(P/'pages.tsv').write_text('scan\toriginal\tnew_first\tnew_last\n'+''.join('%d\t%s\t%d\t%d\n'%(i,('i ii iii iv ix x xi xii xiii'.split()[i-1] if i<10 else str(i-(9 if i<541 else 8))),a,b) for i,(a,b) in enumerate(ranges,1)))
