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

const audits = load(['open'])
assert.equal(Object.keys(audits).length, 20)
let reviewed = 0, resolved = 0
let positions = 0, states = 0, splits = 0
for (const {id, review} of selected) {
  const {ask, facts, limit, rules, extra, nearest, split} = models[id]
  const original = structuredClone(authors[id])
  const audit = models[id].audit
  const open = original.rules.flatMap(([,,r],j)=>Array.from(r,(c,i)=>c==='?'?j+'-'+i:null).filter(Boolean))
  assert.equal(Boolean(audit),open.length>0,id)
  if (audit) {
    const {sources,scans,notes}=audit
    assert.deepEqual({sources:sources.map(({ref,he,quote,url})=>({ref,he,quote,url})),scans,notes}, audits[id])
    assert(sources.some(s=>s.category==='Responsa') && scans.length)
    assert(sources.every(s=>s.ref!==extra?.ref&&!review.sources.some(v=>v.ref===s.ref)))
    const cells=notes.flatMap(n=>n.cells.map(pair=>pair.join('-')))
    assert.deepEqual(cells.sort(),open.sort(),id)
    for(const note of notes){
      pair([note.en,note.he],id)
      assert(note.texts.every(i=>sources[i])&&note.pages.every(i=>scans[i]))
      for(const [j,i] of note.cells){
        const r=original.rules[j]
        reviewed++
        if(note.answer){
          r[2]=r[2].slice(0,i)+note.answer+r[2].slice(i+1)
          resolved++
        }
      }
    }
  }
  assert.deepEqual({ask, facts, limit, rules}, original, id)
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
  if (audit) {
    const checks=audit.notes.flatMap(n=>n.cells.map(([j,i])=>
      '(run '+i+')['+j+']? = some '+answersInLean[rules[j][2][i]]))
    assert.ok(proof.includes('theorem reviewedAnswers :\n    '+checks.join(' ∧\n    ')+' := by decide'),id)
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
assert.equal(row('eh-17-26',3),'?nn')
assert.equal(row('cm-312-7',1),'n?y')
assert.equal(row('cm-334-4',0),'yyyyny')
assert.equal(row('cm-334-4',1),'n?nnn?')
assert.ok(read('dist/machloket/cm-334-4.lean').includes(read('machloket/Teacher.lean.inc').trim()))
assert.equal(row('cm-334-4',5),'??yy??')
assert.deepEqual(Array.from(ids).filter(id=>!models[id].split),[])
assert.equal(reviewed,56)
assert.equal(resolved,21)
assert.equal(row('oc-658-9',2),'ny')
assert.equal(row('yd-87-3',7),'yyyyy')
assert.equal(row('yd-87-3',5),'?yynn')
assert.ok(read('dist/machloket/yd-87-3.lean').includes(read('machloket/Almonds.lean.inc').trim()))
assert.equal(row('cm-333-4',0),'nn')
assert.equal(row('cm-333-4',2),'nn')
assert.equal(row('cm-312-7',3),'yyy')
assert.equal(positions, 176)
console.log('Review verified',reviewed,'answers,',resolved,'inferences,',reviewed-resolved,'still open')
assert.equal(splits, 80)
assert.equal(states, 328)
console.log('Machloket verified', ids.length, 'models,', positions, 'positions,', states, 'states,', splits, 'opposing cases')
