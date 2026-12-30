// Offline audit of the published data and downloadable positions after site/build.py.
const assert = require('node:assert/strict')
const fs = require('node:fs')
const vm = require('node:vm')
const read = name => fs.readFileSync(__dirname + '/' + name, 'utf8')
const library = {}
for (const name of ['beyond', 'traces', 'machloket']) {
  const filename = 'dist/data/' + name + '.js'
  vm.runInNewContext(read(filename), {window:{library}}, {filename})
}
const traced = new Set(library.traces.studies.map(s => s.id))
const selected = library.beyond.filter(d => d.review?.views.length && !d.test && !traced.has(d.id))
const ids = selected.map(d => d.id).sort()
const models = structuredClone(library.machloket)
const load = names => Object.assign({}, ...names.map(name => JSON.parse(read('machloket/' + name + '.json'))))
const authors = load(['oc', 'yd', 'civil'])
const extras = load(['oc-resp', 'yd-resp'])
assert.equal(selected.length, 80)
assert.deepEqual(Object.keys(models).sort(), Array.from(ids))
assert.deepEqual(Object.keys(authors).sort(), Array.from(ids))
const needsSource = d => !d.review.sources.some(s => s.category === 'Responsa')
assert.deepEqual(Object.keys(extras).sort(), Array.from(selected.filter(needsSource), d => d.id).sort())

function pair(value, where) {
  assert.equal(value.length, 2, where)
  assert.match(value[0], /[a-z]/i, where)
  assert.match(value[1], /[א-ת]/, where)
}

const layers = [
  {field:'audit', data:load(['open']), theorem:'reviewedAnswers', reviewed:0, resolved:0},
  {field:'deeper', data:load(['deeper']), theorem:'furtherReview', reviewed:0, resolved:0},
  {field:'third', data:load(['third']), theorem:'thirdReview', reviewed:0, resolved:0},
  {field:'fourth', data:load(['fourth']), theorem:'fourthReview', reviewed:0, resolved:0},
  {field:'fifth', data:load(['fifth']), theorem:'fifthReview', reviewed:0, resolved:0},
  {field:'sixth', data:load(['sixth']), theorem:'sixthReview', reviewed:0, resolved:0},
  {field:'seventh', data:load(['seventh']), theorem:'seventhReview', reviewed:0, resolved:0},
]
assert.deepEqual(layers.map(l => Object.keys(l.data).length), [20, 16, 15, 14, 12, 5, 1])
const pending = rules => rules.flatMap(([,,r],j) =>
  Array.from(r,(c,i)=>c==='?'?j+'-'+i:null).filter(Boolean))
let remaining = 0, openCases = 0
let positions = 0, states = 0, splits = 0
for (const {id, review} of selected) {
  const {ask, facts, limit, rules, extra, nearest, split} = models[id]
  const original = structuredClone(authors[id])
  const priorRefs = new Set([...review.sources.map(s => s.ref), extra?.ref])
  // Replay in order. Each round must cover exactly the cells still open at its start.
  for (const layer of layers) {
    const where = id + ' ' + layer.field
    const audit = models[id][layer.field]
    const open = pending(original.rules)
    assert.equal(Boolean(audit), open.length > 0, where)
    assert.equal(Object.hasOwn(layer.data,id), Boolean(audit), where)
    if (!audit) continue
    const {sources,scans,notes} = audit
    assert.deepEqual({...audit,sources:sources.map(({ref,he,quote,url})=>({ref,he,quote,url}))}, layer.data[id], where)
    assert(sources.some(s=>s.category==='Responsa') && scans.length, where)
    assert(sources.some(s=>['Commentary','Quoting Commentary'].includes(s.category)), where)
    for (const {ref} of sources) {
      assert(!priorRefs.has(ref), where + ' repeated ' + ref)
      priorRefs.add(ref)
    }
    for (const [field,items] of [['texts',sources],['pages',scans]]) {
      assert.deepEqual(new Set(notes.flatMap(n=>n[field])), new Set(items.keys()), where + ' ' + field)
    }
    const cells=notes.flatMap(n=>n.cells.map(pair=>pair.join('-')))
    assert.deepEqual(cells.sort(),open.sort(),where)
    for(const note of notes){
      pair([note.en,note.he],where)
      if(['fifth','sixth','seventh'].includes(layer.field)){
        const categories=note.texts.map(i=>sources[i].category)
        assert(categories.includes('Commentary')&&categories.includes('Responsa'),where)
      }
      if(['fourth','fifth','sixth','seventh'].includes(layer.field)){
        assert.equal(note.cells.length,1,where)
        pair(note.test,where)
      }
      assert(note.cells.length && note.texts.length && note.pages.length, where)
      assert([undefined,'y','n'].includes(note.answer), where)
      for(const [j,i] of note.cells){
        const r=original.rules[j]
        layer.reviewed++
        if(note.answer){
          r[2]=r[2].slice(0,i)+note.answer+r[2].slice(i+1)
          layer.resolved++
        }
      }
    }
  }
  assert.deepEqual({ask, facts, limit, rules}, original, id)
  const left = pending(rules).length
  remaining += left
  if (left) openCases++
  assert.ok(facts.length >= 2 && facts.length <= 4, id)
  for (const value of [ask, limit, ...facts]) pair(value, id)
  if (extras[id]) {
    const {url, ...metadata} = extra
    assert.deepEqual(metadata, extras[id], id)
    assert.match(url, /^https:\/\/www\.sefaria\.org\/.+/, id)
    pair(extra.note, id)
    pair([extra.ref,extra.he], id)
    assert.match(extra.quote, /[א-ת]/, id)
    assert.match(extra.sha256, /^[a-f0-9]{64}$/, id)
  } else assert.equal(extra, null, id)

  // Each downloadable position should cite its own view, including shared source indices.
  const proof = read('dist/machloket/' + id + '.lean')
  assert.equal(rules.length, review.views.length, id)
  assert.ok(rules.length >= 2, id)
  const size = 2 ** facts.length
  rules.forEach(([en, he, table], i) => {
    const where = id + ' position ' + i
    pair([en, he], where)
    assert.match(table, /^[yn?]+$/, where)
    assert.equal(table.length, size, where)
    const v = review.views[i]
    assert.ok(Number.isInteger(v.source) && review.sources[v.source], where)
    const source = review.sources[v.source]
    pair([source.ref, source.he], where)
    pair([v.en, v.he], where)
    assert.match(source.url, /^https:\/\//, where)
    assert.match(v.quote, /[א-ת]/, where)
    assert.ok(['direct','reported'].includes(v.kind), where)
    const citation = '-- ' + en + ' / ' + he + ' (' + v.kind + ') · ' + source.ref
    assert.ok(proof.includes(citation + '\n-- ' + v.quote + '\ndef position' + i + ' '), where)
    positions++
  })

  // Compare each row and the mask order against the downloadable Lean certificate.
  const answersInLean = {y:'.yes', n:'.no', '?':'.unknown'}
  // Every theorem certifies current answers, including later refinements of earlier gaps.
  for (const {field,theorem} of layers) {
    const audit = models[id][field]
    const header = 'theorem ' + theorem + ' :\n    '
    assert.equal(proof.includes(header), Boolean(audit), id + ' ' + theorem)
    if (!audit) continue
    if(audit.supplement)for(const value of Object.values(audit.supplement))assert(proof.includes('-- '+value+'\n'),id)
    if(['fourth','fifth','sixth','seventh'].includes(field))for(const note of audit.notes)
      for(const part of note.test)assert(proof.includes('-- '+part+'\n'),id+' missing second test')
    const checks=audit.notes.flatMap(n=>n.cells.map(([j,i])=>
      '(run '+i+')['+j+']? = some '+answersInLean[rules[j][2][i]]))
    assert.ok(proof.includes(header+checks.join(' ∧\n    ')+' := by decide'),id + ' ' + theorem)
  }
  for(const cell of pending(rules)){
    const [j,i]=cell.split('-').map(Number)
    const other=rules.filter((_,k)=>k!==j).map(r=>r[2][i])
    assert(proof.includes('theorem openEffect_'+j+'_'+i+' :'),id)
    for(const [value,opposite] of [['.yes','n'],['.no','y']])
      assert(proof.includes('opposition ((run '+i+').set '+j+' '+value+') = '+other.includes(opposite)),id)
  }
  const certified = []
  const rows = Array.from({length:size}, (_, mask) => {
    const flags = facts.map((_, bit) => Boolean(mask & (1 << bit)))
    const answers = rules.map(r => r[2][mask])
    certified.push('[' + answers.map(a => answersInLean[a]).join(', ') + ']')
    return {mask, flags, answers:new Set(answers)}
  })
  const opposed = rows.filter(r => r.answers.has('y') && r.answers.has('n'))
  const targets = opposed.length ? opposed : rows.filter(r => r.answers.size > 1)
  assert.ok(targets.length, id)
  assert.equal(split, opposed.length > 0, id)
  assert.equal(nearest.length, size, id)
  for (const row of rows) {
    // Ascending mask order makes the first minimum the tie-breaker, including distance zero.
    const distances = targets.map(t => t.flags.filter((f, i) => f !== row.flags[i]).length)
    const best = targets[distances.indexOf(Math.min(...distances))]
    assert.equal(nearest[row.mask], best.mask, id + ' nearest from ' + row.mask)
    states++
  }
  const theorem = 'theorem checked : certificate ' + facts.length + ' run\n    [' +
    certified.join(',\n     ') + ']\n    ' + split + ' [' + nearest.join(', ') + '] = true := by decide'
  assert.ok(proof.includes(theorem), id + ' certificate')
  if (split) splits++
}
// Test the actual source distinctions independently of the aggregate totals.
function row(id,i){return models[id].rules.map(r=>r[2][i]).join('')}
assert.equal(row('eh-17-26',1),'yyn')
assert.equal(row('eh-17-26',3),'nnn')
for(const [id,layer,copy] of [['eh-17-26','fifth','beit-ephraim-1818.pdf'],['eh-119-7','seventh','terumat-hadeshen-venice.pdf']]){
  assert.deepEqual(fs.readFileSync(__dirname+'/dist/'+copy), fs.readFileSync(__dirname+'/src/'+copy))
  const label = models[id][layer].notes.find(n=>n.facsimile).facsimile
  pair(label,copy)
  const proof=read('dist/machloket/'+id+'.lean')
  for(const part of label)assert(proof.includes('-- '+part+'\n'))
  assert(proof.includes('-- https://matanpaul.github.io/lean-shulchan-aruch/'+copy+'\n'))
}
assert.equal(row('cm-312-7',1),'nyy')
assert.equal(row('cm-334-4',0),'yyyyny')
assert.equal(row('cm-334-4',1),'nnnnnn')
assert.ok(read('dist/machloket/cm-334-4.lean').includes(read('machloket/Teacher.lean.inc').trim()))
assert.equal(row('cm-334-4',4),'yyyyny')
assert.equal(row('cm-334-4',5),'yyyyny')
assert.ok(read('dist/machloket/cm-67-20.lean').includes(read('machloket/Prozbul.lean.inc').trim()))
// Pin current answers for all positions reviewed in rounds five through seven.
assert.equal(row('yd-87-3',4)[0],'n')
assert.equal(row('yd-87-3',5)[0],'n')
assert.equal(row('yd-94-1',2)[0],'y')
assert.equal(row('yd-201-71',2)[1],'y')
assert.equal(row('yd-331-89',2)[0],'y')
assert.equal(row('yd-331-89',2)[1],'n')
assert.equal(row('yd-331-89',3)[1],'n')
assert.equal(row('cm-67-20',2)[0],'y')
assert.equal(row('cm-67-20',3)[0],'y')
assert.equal(row('cm-67-20',2)[1],'y')
assert.equal(row('cm-67-20',3)[1],'y')
assert.equal(row('cm-321-1',0)[1],'y')
assert.equal(row('cm-334-4',5)[1],'y')
assert.equal(row('eh-2-11',2)[1],'y')
assert.equal(row('eh-17-26',3)[0],'n')
assert.equal(row('eh-22-8',1)[0],'n')
assert.equal(row('eh-64-3',3)[0],'n')
assert.deepEqual([0,1,2,3].map(i=>row('eh-119-7',i)),['nn','yn','nn','yn'])
assert.equal(models['eh-119-7'].sixth.notes[0].answer,undefined)
assert.equal(models['eh-119-7'].seventh.notes[0].answer,'y')
assert.ok(read('dist/machloket/eh-119-7.lean').includes(read('machloket/Residence.lean.inc').trim()))
assert.deepEqual(Array.from(ids).filter(id=>!models[id].split),[])
assert.deepEqual(layers.map(l => [l.reviewed,l.resolved]), [[56,21],[35,5],[30,4],[26,8],[18,13],[5,4],[1,1]])
assert.equal(remaining,0)
assert.equal(openCases,0)
// The additional distance study has its own facts and never fills the §243 variant.
const residential = models['eh-119-7'].residence
const distanceProof=read('dist/machloket/eh-119-7.lean')
const witness='eh-119-witnesses.pdf'
assert.deepEqual(fs.readFileSync(__dirname+'/dist/'+witness),fs.readFileSync(__dirname+'/src/'+witness))
assert.deepEqual(Object.keys(models).filter(id=>models[id].residence),['eh-119-7'])
assert.deepEqual({...residential,sources:residential.sources.map(({ref,he,url,quote})=>({ref,he,url,quote}))},
                 load(['residence'])['eh-119-7'])
assert.equal(residential.notes.length,5)
assert.equal(residential.sources.length,26)
assert.equal(residential.scans.length,19)
for(const [list,field] of [['sources','texts'],['scans','pages']]){
  const used=residential.notes.flatMap(n=>n[field])
  assert.deepEqual(used.sort((a,b)=>a-b),Array.from(residential[list].keys()))
  for(const item of residential[list])assert(distanceProof.includes(' · '+item.quote))
}
for(const n of residential.notes){
  for(const part of [...n.title,n.en,n.he,...n.test])assert(distanceProof.includes('-- '+part+'\n'))
}
assert.equal(residential.results,'????ny?ny')
assert(distanceProof.includes('distances = [.unknown, .unknown, .unknown, .unknown, .no, .yes, .unknown, .no, .yes] := by decide'))
assert(distanceProof.includes('theorem leaseBoundary'))
assert(distanceProof.includes('homes true true .independentConcern = .unknown'))
assert.deepEqual(fs.readFileSync(__dirname+'/dist/eh-119-evidence.pdf'),fs.readFileSync(__dirname+'/src/eh-119-evidence.pdf'))
const threshold=models['eh-119-7'].threshold
assert.deepEqual(Object.keys(models).filter(id=>models[id].threshold),['eh-119-7'])
assert.deepEqual({...threshold,sources:threshold.sources.map(({ref,he,url,quote})=>({ref,he,url,quote}))},
                 load(['threshold'])['eh-119-7'])
const checks={pursuit:'yn',neighbors:'yn',reputation:'yy',eyewitness:'yy',stigma:'?n',retelling:'?n',entry:'?n',lock:'?n',
              bypass:'?n',warning:'?y',familiarity:'?n',meals:'?n'}
assert.deepEqual(threshold.notes.map(n=>n.id),Object.keys(checks))
for(const n of threshold.notes){
  assert.equal(n.results,checks[n.id])
  const answers=Array.from(n.results,v=>({y:'.yes',n:'.no','?':'.unknown'})[v])
  assert(distanceProof.includes('outcomes .'+n.id+' = ['+answers.join(', ')+'] := by decide'))
  for(const part of [...n.title,n.en,n.he,...n.label,...n.question,...n.test]){
    assert(distanceProof.includes('-- '+part+'\n'))
  }
}
for(const [list,field] of [['sources','texts'],['scans','pages']]){
  const used=threshold.notes.flatMap(n=>n[field])
  assert.deepEqual(used.sort((a,b)=>a-b),Array.from(threshold[list].keys()))
  for(const item of threshold[list])assert(distanceProof.includes(' · '+item.quote))
}
assert(distanceProof.includes('theorem changeInBurden'))
assert.equal(row('cm-209-2',0),'nn')
assert.equal(row('cm-209-2',2),'ny')
assert.equal(row('oc-587-2',2),'ny')
assert.ok(read('dist/machloket/oc-587-2.lean').includes(read('machloket/Shofar.lean.inc').trim()))
assert.equal(row('yd-201-71',2)[0],'y')
assert.equal(row('yd-201-71',3),'yn')
assert.equal(row('oc-658-9',2),'ny')
assert.equal(row('yd-84-12',3),'nn')
assert.equal(row('yd-87-3',4),'nyyny')
assert.equal(row('yd-87-3',7),'yyyyy')
assert.equal(row('yd-87-3',5),'nyynn')
assert.ok(read('dist/machloket/yd-87-3.lean').includes(read('machloket/Almonds.lean.inc').trim()))
assert.equal(row('cm-333-4',0),'nn')
assert.equal(row('cm-333-4',2),'nn')
assert.equal(row('cm-312-7',3),'yyy')
assert.equal(positions, 176)
for (const {field,reviewed,resolved} of layers)
  console.log(field,reviewed,'answers checked,',resolved,'inferences')
console.log('Open answers',remaining,'Affected cases',openCases)
assert.equal(splits, 80)
assert.equal(states, 328)
console.log('Machloket verified', ids.length, 'models,', positions, 'positions,', states, 'states,', splits, 'opposing cases')
