// Run after build.py. Check the published graph against Rule Lab, the edition
// and the source models without calling the Python compiler.
const fs=require('node:fs')
const vm=require('node:vm')
const assert=require('node:assert/strict')
global.window={library:{}}
const volumes=['oc','yd','eh','get','halitzah','cm']
for(const code of [...volumes,'meta','cross','premises','dependencies'])require('./dist/data/'+code+'.js')
const {library}=window
const code=name=>fs.readFileSync(__dirname+'/src/'+name+'.js','utf8')
const engine=vm.runInThisContext('(function(library){'+code('editions')+'\n'+code('rule-engine')+'\nreturn ruleEngine})')(library)
const groups=['experience','evidence','intent'].map(k=>require('./dependencies/'+k+'.json'))
const {premises,dependencies:{principles,links,calendar}}=library
const page=ref=>{
 const [v,s,k]=ref.split('-')
 return library[v][s-1][k-1]
}

// Index every typed input once per operational reading, including alternatives
// inside a negation and repeated numeric tests on the same input.
const edges=new Map()
let readings=0,passages=0,uses=0
for(const v of volumes)library[v].forEach((chapter,s)=>chapter.forEach((page,k)=>{
 const ref=[v,s+1,k+1].join('-')
 const {rules}=engine.compile(page)
 if(rules.length)passages++
 for(const {index,groups} of rules){
  readings++
  const terms=new Set(groups.flatMap(g=>g.tests.map(t=>JSON.stringify([t.label,!!t.op]))))
  for(const term of terms){
   if(!edges.has(term))edges.set(term,[])
   edges.get(term).push([ref,index])
   uses++
  }
 }
}))
const multibook=[...edges.values()].filter(refs=>new Set(refs.map(([r])=>r.split('-')[0]).map(v=>['get','halitzah'].includes(v)?'eh':v)).size>1).length
const numeric=[...edges.keys()].filter(k=>JSON.parse(k)[1]).length
assert.deepEqual([passages,readings,uses,edges.size,multibook,numeric],[10515,30138,51855,33576,449,393])
assert.equal(premises.length,edges.size)
for(const [label,num,targets] of premises){
 const key=JSON.stringify([label,num])
 assert(edges.has(key),key)
 assert.deepEqual([...targets].sort(),edges.get(key).sort(),key)
 assert(edges.delete(key))
}
assert.equal(edges.size,0)

assert.equal(library.meta.inputs,premises.length)
assert.deepEqual(library.meta.citationNodes,[...new Set(links.flatMap(r=>[r.ref,r.target]))].sort())

// Follow the exact Rule Lab links supplied by the input browser and check
// every mode without assuming an unknown operand is false.
const map=vm.runInThisContext('(function(library,ruleEngine,href){'+code('premises')+'\nreturn premiseMap})')(library,engine,s=>s)
let changes=0,unknown=0,flags=0
const cache=new Map()
for(const [label,numeric,targets] of premises){
 for(const [ref,index] of targets){
  const example=map.prepare([ref,index],cache,label)
  const model=cache.get(ref)
  const read=state=>{
   const [tab,p,s,k,code]=state.url.split('/')
   assert.equal(tab,'lab')
   assert.equal([p,s,k].join('-'),ref)
   const facts=engine.decode(model,code)
   assert.equal(engine.evaluate(model,facts).find(r=>r.index===index).status,state.status)
   assert.deepEqual(engine.exclusions(model.page,facts),state.flags)
   return facts
  }
  const start=read(example.initial)
  assert.equal(example.initial.status,'supported')
  const auto=example.after('auto')
  const next=read(auto)
  if(auto.flags.length)flags++
  if(start[label]==null)unknown++
  if(auto.status!=='supported')changes++
  if(start[label]!=null&&!numeric)assert.equal(next[label],!start[label])
  const cleared=read(example.after('clear'))
  if(numeric&&start[label]!=null)assert.equal(read(example.after(7))[label],7)
  delete next[label]
  delete start[label]
  assert.deepEqual(start,next)
  assert.deepEqual(start,cleared)
 }
}
assert.deepEqual([changes,unknown,flags],[48693,3162,8])

// Check the citation joins against the exact edition targets. An uncertain
// reference remains on the page that the edition actually names.
const exact=library.cross.refs.filter(r=>!r.target.endsWith('-0'))
const notes=groups.flatMap(g=>g.links)
assert.deepEqual([links.length,notes.length,exact.length],[38,38,38])
for(const e of exact){
 const same=r=>r.ref===e.ref&&r.target===e.target
 const review=notes.find(same)
 assert(review&&e.valid&&page(e.target).text)
 assert(page(e.ref).text.includes(e.before+e.phrase+e.after))
 assert.deepEqual(links.filter(same),[{...e,...review}])
}
assert.equal(links.find(e=>e.ref==='cm-73-6'&&e.target==='yd-228-42').kind,'uncertain')
assert.deepEqual(['parallel','application','contrast','uncertain'].map(k=>links.filter(e=>e.kind===k).length),[11,12,8,7])

// Reconstruct the original decisions from the unmodified model files.
const {study,...custom}=require('./dependencies/calendar.json')
const broad=require('./dependencies/intent-wide.json')
const switches=groups.flatMap(g=>g.switches)
const pairs=['experience','evidence','intent','loss'].flatMap(k=>require('./cross/'+k+'.json'))
const four=require('./cross/four.json')
const columns=Object.fromEntries([...pairs,study].map(d=>[d.id,d.sides.map(s=>s.answers)]))
const transpose=cols=>Array.from(cols[0],(_,i)=>cols.map(col=>col[i]).join(''))
// In the four-way experiment, the first three questions depend on speech.
// The sale uses evidence only if the seller did not declare the purpose.
const combine=cols=>[...four.projections.map(([k,j])=>cols[k][j].repeat(2)),
 Array.from([0,1,2,3],m=>m&1?'y':cols['proof-of-intent'][0][m>>1]).join('')]
assert.equal(combine(columns)[3],four.sale.answers)
columns[four.id]=combine(columns)
const baseline={...library.cross.tests,[study.id]:calendar}
assert.deepEqual(Object.keys(columns).sort(),Object.keys(baseline).sort())
for(const [key,cols] of Object.entries(columns)){
 const d=baseline[key]
 assert.deepEqual(d.sides.map(s=>s.answers),cols,key)
 assert.deepEqual(d.rows,transpose(cols),key)
 assert.equal(d.rows.length,2**d.facts.length)
}
assert.deepEqual(calendar.sides,study.sides)
assert.deepEqual(calendar.rows,['yyyn'])
assert.deepEqual(calendar.sides.slice(0,3).map(s=>s.ref),links.filter(e=>e.target===custom.ref).map(e=>e.ref))
assert.deepEqual(switches.map(p=>p.id).sort(),pairs.map(d=>d.id).sort())
assert.deepEqual([Object.keys(principles).length,library.meta.dependencies],[15,15])
const proof=fs.readFileSync(__dirname+'/dist/Dependencies.lean','utf8')
assert(proof.includes('theorem preserves_unrelated'))
assert(!/\bsorry\b/.test(proof))
const lean=id=>id.replaceAll('-','_')
const agrees=row=>/^(y+|n+)$/.test(row)
let routes=0,settings=0,changedRows=0,changedAnswers=0,flips=0
for(const p of [broad,custom,...switches]){
 const {effects,...definition}=principles[p.id]
 assert.deepEqual(definition,p)
 assert.equal(page(p.ref).text.split(p.quote).length,2)
 const ns='DependencyGraph.'+lean(p.id)
 const body=proof.split('namespace '+ns+'\n')[1]?.split('end '+ns+'\n')[0]
 assert(body&&body.includes(p.quote),ns)
 // Each intervention starts afresh and changes a single premise at fixed facts.
 const next=structuredClone(columns)
 if(p.id===broad.id){
  next['silent-commitment'][1]='yy'
  next['spoken-reservation'][1]='yy'
  next['proof-of-intent'][0]='yy'
 }else if(p.id===custom.id){
  next[study.id]=['n','n','n','n']
 }else{
  next[p.id][p.side]=p.answers
 }
 next[four.id]=combine(next)
 const targets=Object.keys(next).filter(k=>next[k].some((v,i)=>v!==columns[k][i]))
 assert.deepEqual(effects.map(e=>e.id).sort(),targets.sort(),p.id)
 for(const e of effects){
  const id=e.id,where=p.id+' → '+id
  const rows=transpose(next[id]),before=baseline[id].rows
  const changed=rows.map((row,i)=>[...row].flatMap((v,j)=>v===before[i][j]?[]:[j]))
  const flipped=rows.flatMap((row,i)=>agrees(row)===agrees(before[i])?[]:[i])
  const impacted=next[id].flatMap((v,j)=>v===columns[id][j]?[]:[j])
  assert.deepEqual(e,{id,columns:impacted,rows,changes:changed,flips:flipped},where)
  assert(body.includes('theorem impact_'+lean(id)+' : verified '+baseline[id].facts.length+' '),where)
  routes++
  settings+=rows.length
  changedRows+=changed.filter(c=>c.length).length
  changedAnswers+=changed.flat().length
  flips+=flipped.length
 }
}
assert.equal(proof.match(/^theorem impact_/gm).length,routes)
assert.deepEqual([routes,settings,changedRows,changedAnswers,flips],[21,59,24,29,22])
console.log('Dependency graph checks passed for 15 principles, 21 routes, 59 settings, 38 citations and 51,855 input dependencies')
