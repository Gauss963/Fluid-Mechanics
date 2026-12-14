const fs=require('fs'),vm=require('vm'),assert=require('assert');
let html=fs.readFileSync('compare.html','utf8'),doc={},context={document:{getElementById:id=>doc[id]??={options:[],add(o){this.options.push(o)},replaceChildren(...imgs){this.imgs=imgs},append(im){this.imgs.push(im)}},querySelectorAll:()=>[]},Image:class{style={}},location:{hash:''},Option:class{constructor(t,v){this.value=v}},window:{}}
for(let opt of html.split('</select>')[0].matchAll(/<option value="(\d+)">/g))context.document.getElementById("chapter").options.push({value:opt[1]});
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],context)
const rows=fs.readFileSync('proof/pages.tsv','utf8').trim().split('\n')
for(let i=1;i<=547;i++){
 context.go(i)
 let [a,b]=rows[i].split('\t').slice(2).map(Number);assert.equal(doc.right.imgs.length,b-a+1)
 for(let el of [...doc.left.imgs,...doc.right.imgs])assert(fs.existsSync(el.src))
}
for(let j=1;j<=136;j++){
 doc.fig.onchange({target:{value:String(j)}});assert.equal(doc.right.imgs.length,1);assert(fs.existsSync(doc.right.imgs[0].src))
}
doc.back.onclick();doc.forward.onclick();assert.equal(doc.num.value,510)
console.log(doc.chapter.options.length,doc.fig.options.length,rows.length-1,html.match(/href="proof\/plate/g).length)
