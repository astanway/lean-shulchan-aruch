// Rebuild the joins from Explorer exports, independent of the Python compiler.
const assert=require('node:assert/strict')
const fs=require('node:fs')
const books={}
const volumes=['oc','yd','eh','cm','get','halitzah']
global.window={library:books}
for(const p of [...volumes,'cross','meta'])require('./dist/data/'+p+'.js')
const {tests,rows,matches,refs}=books.cross
const index=books.meta.cross
const source=name=>require('./cross/'+name+'.json')
const page=ref=>{
 const [p,s,k]=ref.split('-')
 return books[p][s-1][(Number(k)||1)-1]
}
const models=['experience','evidence','intent','loss'].flatMap(source)
const four=source('four')
const projections=four.projections.map(([id,n])=>models.find(m=>m.id===id).sides[n])
models.unshift({...four,sides:[...projections.map(s=>({...s,answers:s.answers.repeat(2)})),four.sale]})
assert.deepEqual(tests['words-and-intent'].rows,['ynnn','yyyy','ynny','yyyy'])
assert.deepEqual(tests['preventing-loss'].rows,['nn','yn','nn','yy'])
assert.equal(index.count,models.length)
assert.deepEqual(Object.keys(tests),models.map(d=>d.id))
const byRef={},pairs=new Set()
let settings=0,holds=0
for(const {id,facts,sides} of models){
 const d=tests[id]
 assert.deepEqual(index.titles[id],d.title)
 assert.deepEqual(d.facts,facts)
 assert.deepEqual(d.sides,sides)
 if(sides.length===2)pairs.add(sides.map(s=>s.ref.split('-')[0]).sort().join('/'))
 for(const side of sides){
  for(const {quote,ref} of [side,...(side.also||[])]){
   assert.equal(page(ref).text.split(quote).length,2,ref)
   const links=byRef[ref]??=[]
   if(!links.includes(id))links.push(id)
  }
 }
 const expected=Array.from({length:2**facts.length},(_,i)=>sides.map(s=>s.answers[i]).join(''))
 assert.deepEqual(d.rows,expected)
 settings+=expected.length
 const types=expected.map(r=>r.includes('n')&&r.includes('y')?'split':r.includes('?')?'open':'same')
 assert.equal(d.status,types.includes('split')?'split':types.includes('open')?'open':'same')
 holds+=Number(d.status==='same')
 for(const [i,type] of types.entries()){
  const dist=j=>facts.filter((_,b)=>(i^j)&(1<<b)).length
  const target=type==='split'||!types.includes('split')?'same':'split'
  const ranked=types.map((_,j)=>j).filter(j=>types[j]===target&&target!==type)
   .sort((a,b)=>dist(a)-dist(b)||a-b)
  assert.equal(d.nearest[i],ranked[0]??null,id+' '+i)
 }
 const proof=fs.readFileSync(__dirname+'/dist/cross/'+id+'.lean','utf8')
 assert(proof.includes('theorem published')&&!/\bsorry\b/.test(proof))
 assert(proof.includes('theorem '+(d.status==='same'?'restrictedAgreement':'counterexample')))
}
assert.deepEqual(index.byRef,byRef)
assert.deepEqual([pairs.size,models.length,settings,holds],[6,14,40,5])
const volume=p=>volumes.indexOf(p)>=4?'eh':p
const expectedRefs=[],expectedPairs=new Set(),seen=new Map()
let readings=0
for(const p of volumes)books[p].forEach((chapter,s)=>chapter.forEach((entry,k)=>{
 const ref=[p,s+1,k+1].join('-')
 for(const [phrase,q,a,b,valid] of entry.refs||[]){
  if(volume(p)!==volume(q))expectedRefs.push({ref,phrase,target:[q,a,b].join('-'),valid})
 }
 entry.rows.forEach(({when},i)=>{
  readings++
  if(!when)return
  const previous=seen.get(when)||[]
  for(const [v,key] of previous)if(v!==volume(p))expectedPairs.add(key+'/'+ref+':'+i)
  previous.push([volume(p),ref+':'+i])
  seen.set(when,previous)
 })
}))
assert.deepEqual(refs.map(({before,after,...r})=>r),expectedRefs)
for(const r of refs){
 assert(page(r.ref).text.includes(r.before+r.phrase+r.after))
 assert(r.valid&&page(r.target).text)
}
assert.deepEqual([refs.length,refs.filter(r=>!r.target.endsWith('-0')).length],[189,38])
for(const {ref,index,guard,outcome,layer,role} of rows){
 const r=page(ref).rows[index]
 assert.deepEqual([guard,outcome,layer,role],[r.when,r.outcome,r.layer,r.role])
}
const reviews=source('reviews')
for(const {left,right,review} of matches){
 const a=rows[left],b=rows[right]
 assert.equal(a.guard,b.guard)
 assert(expectedPairs.delete(a.ref+':'+a.index+'/'+b.ref+':'+b.index))
 const word=r=>r.outcome.split(' ')[0].replace(/^ו/,'')
 const opposites={מותר:'אסור',אסור:'מותר',חייב:'פטור',פטור:'חייב'}
 assert.equal(!!review,opposites[word(a)]===word(b))
 if(review)assert.deepEqual(review,reviews[a.ref+'/'+b.ref])
}
assert.equal(expectedPairs.size,0)
assert.deepEqual([readings,new Set(rows.map(r=>r.guard)).size,matches.length,matches.filter(m=>m.review).length],[61140,145,747,6])
console.log('Cross-book checks passed for 14 models, 40 settings, 747 matches and 189 citations')
