// Optional, with Playwright Chromium. Set MACHLOKET_BASE to a deployed URL ending in #.
const {chromium}=require('playwright')
const assert=require('node:assert/strict')
const {pathToFileURL}=require('node:url')
const base=process.env.MACHLOKET_BASE||pathToFileURL(__dirname+'/dist/index.html').href+'#'
;(async()=>{
 const browser=await chromium.launch({headless:true})
 try{
  const errors=[]
  for(const [width,lang] of [[1280,'en'],[390,'he'],[360,'en'],[1000,'he']]){
   const page=await browser.newPage({viewport:{width,height:900}})
   page.on('pageerror',e=>errors.push(e.message))
   page.setDefaultTimeout(15000)
   await page.route('https://api.github.com/**',r=>r.abort())
   const go=async(path,selector)=>{
    await page.goto(base+lang+'/'+path)
    await page.waitForSelector(selector)
    await page.evaluate(()=>document.fonts.ready)
   }
   const fits=async()=>assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),page.url()+' '+width)
   await go('home','.mk-invite')
   await page.click('.mk-invite')
   await page.waitForSelector('#mk-query')
   await fits()
   assert.equal(await page.locator('.mk-grid a').count(),80)
   await page.selectOption('#mk-mode','review')
   assert.equal(await page.locator('.mk-grid a').count(),20)
   await page.selectOption('#mk-mode','open')
   assert.equal(await page.locator('.mk-grid a').count(),16)
   assert.equal(await page.locator('.mk-grid a[href*="cm-334-4"]').count(),1)
   await page.selectOption('#mk-mode','complete')
   assert.equal(await page.locator('.mk-grid a').count(),64)
   await page.selectOption('#mk-mode','')
   await page.fill('#mk-query','OC 12:1')
   await page.locator('.mk-grid a').first().click()
   await page.waitForSelector('#mk-apply')
   await fits()
   await page.click('#mk-apply')
   assert(page.url().endsWith('machloket/oc-12-1/1'))
   assert.equal(await page.locator('.mk-positions [data-answer=n]').count(),1)
   await page.click('[data-fact="0"]')
   assert(page.url().endsWith('/0'))
   await page.click('.mk-states>summary')
   await page.click('[data-row="3"]')
   await page.click('a.lang')
   await page.waitForSelector('html[lang="'+(lang==='en'?'he':'en')+'"] [data-fact="1"]:checked')
   assert(page.url().endsWith('/3'))
   await page.click('#mk-reset')
   assert.equal(await page.locator('[data-fact]:checked').count(),0)
   await go('machloket/yd-87-3/3','.mk-positions article:nth-child(5)')
   await page.click('.mk-evidence>summary')
   await page.click('.mk-states>summary')
   await fits()
   for(const [id,count] of [['cm-312-7',4],['eh-17-26',5],['cm-334-4',36]]){
    await go('machloket/'+id+'/1','.mk-evidence:not([open])')
    await page.click('#mk-sources')
    await page.waitForSelector('.mk-evidence[open] .bx-recheck')
    assert.equal(await page.locator('.bx-recheck a').count(),count)
    await fits()
   }
   assert.equal(await page.locator('.bx-study details').count(),7)
   await page.locator('.bx-study summary').nth(4).click()
   await page.waitForSelector('.bx-study details:nth-of-type(5) blockquote')
   await fits()
   assert.equal(await page.locator('.mk-positions [data-answer="?"]').count(),2)
   await page.waitForSelector('#mk-answer-1 [data-answer="?"]')
   await page.click('[data-teacher="0"]')
   assert(page.url().endsWith('/0'))
   await page.waitForSelector('#mk-answer-4 [data-answer=n]')
   await page.waitForSelector('#mk-answer-5 [data-answer=y]')
   await page.click('[data-teacher="1"]')
   assert(page.url().endsWith('/1'))
   await page.waitForSelector('#mk-answer-1 [data-answer="?"]')
   await page.waitForSelector('#mk-answer-2 [data-answer=n]')
   await page.click('[data-setting="5"]')
   await page.waitForSelector('#mk-answer-2 [data-answer=y]')
   await page.click('.mk-findings article:first-child summary')
   await page.waitForSelector('.mk-findings .bx-excerpts blockquote')
   await fits()
   await go('machloket/review','#mk-query')
   assert.equal(await page.locator('.mk-grid a').count(),20)
   await page.fill('#mk-query','OC 658:9')
   await page.locator('.mk-grid a').first().click()
   await page.waitForSelector('.mk-findings [data-answer=n]')
   assert(page.url().endsWith('/oc-658-9/2'))
   await go('read/oc/12/1','.reader-labs a[href*="machloket/"]')
   await page.click('.reader-labs a[href*="machloket/"]')
   await page.waitForSelector('.mk-evidence')
   await fits()
   if(width===390||width===1280){
    const stats=await page.evaluate(async()=>{
     const errors=[]
     let rows=0,reviewed=0
     for(const [id,m] of Object.entries(library.machloket)){
      await machloket.open(['machloket',id],token)
      for(const el of document.querySelectorAll('.mk>details'))el.open=true
      if(document.documentElement.scrollWidth>innerWidth)errors.push(id+' overflow')
      if(!document.querySelector('.mk-evidence .bx-cite a'))errors.push(id+' sources')
      for(const b of document.querySelectorAll('[data-row]')){
       b.click()
       rows++
       const i=Number(b.dataset.row)
       const values=Array.from(document.querySelectorAll('.mk-positions [data-answer]'),v=>v.dataset.answer)
       if(values.join('')!==m.rules.map(r=>r[2][i]).join(''))errors.push(id+' answers '+i)
       const findings=document.querySelectorAll('.mk-findings article')
       const expected=m.audit?.notes.filter(n=>n.cells.some(c=>c[1]===i))||[]
       if(findings.length!==expected.length)errors.push(id+' findings '+i)
       findings.forEach((el,j)=>{
        const n=expected[j]
        reviewed+=n.cells.filter(c=>c[1]===i).length
        el.querySelector('details').open=true
        if(el.querySelectorAll('a').length!==n.texts.length+n.pages.length||
           el.querySelector('[data-answer]').dataset.answer!==(n.answer||'?'))errors.push(id+' evidence '+i)
       })
       if(findings.length&&document.documentElement.scrollWidth>innerWidth)errors.push(id+' expanded '+i)
       const apply=document.querySelector('#mk-apply')
       if(apply)apply.click()
       if(!route.endsWith('/'+m.nearest[i]))errors.push(id+' witness '+i)
      }
     }
     return {errors,rows,reviewed}
    })
    assert.deepEqual(stats,{errors:[],rows:328,reviewed:56})
   }
   console.log(lang,width,'passed')
   await page.close()
  }
  assert.deepEqual(errors,[])
 } finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
