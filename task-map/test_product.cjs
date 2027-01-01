const {chromium}=require(process.argv[2]),assert=require('node:assert/strict'),{pathToFileURL}=require('url'),path=require('path');
(async()=>{
const browser=await chromium.launch({executablePath:process.argv[3]});
try{
const p=await browser.newPage({offline:true,reducedMotion:'reduce'});p.setDefaultTimeout(3000);
const failures=[];p.on('pageerror',e=>failures.push(e.message));p.on('request',r=>{if(!r.url().startsWith('file:'))failures.push(r.url())});
for(const root of process.argv.slice(4)){
 let reference;
 for(const name of ['feature-map','roadmap','executive-summary','architecture-and-design']){
  await p.goto(pathToFileURL(path.resolve(root,'docs',name+'.html')).href);
  const graph=await p.locator('#dg-data').evaluate(el=>JSON.parse(el.textContent));
  reference??=graph;assert.deepEqual(graph,reference);
  const cards=p.locator('.dg-card');
  assert.equal(await cards.count(),graph.features.length);
  assert.equal(await p.locator('#dg-board svg>path').count(),graph.features.reduce((n,f)=>n+f.depends.length,0));
  for(const width of [1280,320]){
   await p.setViewportSize({width,height:800});
   assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
   await p.click('#dg-first');
   assert((await p.innerText('#dg-focus')).includes('Requires\nNone'));
   await p.focus('#dg-risk');await p.keyboard.press('Enter');
   const isCrew=graph.features.some(x=>x.id==='MAP');
   const transferred=isCrew&&graph.features.find(x=>x.id==='F12')?.status==='Accepted';
   const delivered=isCrew&&graph.features.find(x=>x.id==='F11')?.status==='Accepted';
   const repaired=isCrew&&graph.features.find(x=>x.id==='F10')?.status==='Accepted';
   const released=isCrew&&graph.features.find(x=>x.id==='F9').status==='Accepted';
   assert((await p.innerText('#dg-focus')).includes(transferred?'1 unfinished downstream':delivered?'2 unfinished downstream':repaired?'3 unfinished downstream':released?'4 unfinished downstream':isCrew?'5 unfinished downstream':'3 unfinished downstream'));
   await p.click('#dg-current');
   assert.equal(await p.locator('.dg-card[aria-pressed=true]').getAttribute('data-key'),transferred?'F13':delivered?'F12':repaired?'F11':released?'F10':isCrew?(graph.features.find(x=>x.id==='MAP').status==='Accepted'?'F9':'MAP'):'P4');
   await p.locator('#dg-focus button').first().click();
   assert.equal(await p.locator('.dg-card[aria-pressed=true]').getAttribute('data-key'),transferred?'F12':delivered?'F11':repaired?'F10':released?'F9':isCrew?'F8':'P3');
   if(transferred){
    assert.equal(graph.features.find(x=>x.id==='F13').status,'Paused');
    await p.locator('#dg-focus button').first().click();
    assert.equal(await p.locator('.dg-card[aria-pressed=true]').getAttribute('data-key'),'F11');
   }
   if(delivered){
    await p.locator('#dg-focus button').first().click();
    assert.equal(await p.locator('.dg-card[aria-pressed=true]').getAttribute('data-key'),'F10');
   }
   if(repaired){
    await p.locator('#dg-focus button').first().click();
    assert.equal(await p.locator('.dg-card[aria-pressed=true]').getAttribute('data-key'),'F9');
   }
   if(released){
    await p.locator('#dg-focus button').first().click();
    assert.equal(await p.locator('.dg-card[aria-pressed=true]').getAttribute('data-key'),'F8');
   }
   if(isCrew)assert.equal(await p.locator('#dg-focus .dg-row').last().locator('button').count(),2);
  }
  if(await p.locator('#search').count()){
   await p.getByText('Open feature details',{exact:true}).click();await p.keyboard.press('Escape');
   await p.fill('#search',graph.features[0].id);assert.equal(await cards.count(),1);
   await p.fill('#search','__missing__');assert.equal(await cards.count(),0);
   await p.click('#dg-current');assert.equal(await cards.count(),graph.features.length)
  }
  console.log('PASS diagram',name,graph.version)
 }
 let ver=reference.version;
 for(const view of ['feature-map','roadmap']){
  await p.goto(pathToFileURL(path.resolve(root,'docs',view+'.html')).href);
  const plan=await p.locator('#data').evaluate(x=>JSON.parse(x.textContent));
  assert.equal(plan.version,ver||plan.version);ver=plan.version;
  assert.deepEqual(failures,[]);
  const key=plan.project==='Crewcendo'?'MAP':'P4';
  assert.equal(await p.locator('#view button[data-id]').count(),plan.features.length);
  for(const width of [1280,320]){
   await p.setViewportSize({width,height:800});assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
   const item=p.locator('#view button[data-id="'+key+'"]');
   await item.focus();await p.keyboard.press('Enter');
   assert(await p.locator('dialog').isVisible());
   assert(await p.locator('dialog').evaluate(x=>x.scrollWidth<=x.clientWidth+1));
   await p.keyboard.press('Escape')
  }
  await p.fill('#search',key);await p.click('#view button[data-id="'+key+'"]');await p.click('#switch');assert.equal(await p.locator('#view button[data-id]').count(),1);
  await p.click('#reset');await p.selectOption('#target',{index:0});await p.uncheck('#all');
  assert.equal(await p.locator('#view button[data-id]').count(),plan.features.filter(x=>x.milestone===plan.milestones[0].id).length);
  await p.fill('#search','__missing__');assert((await p.innerText('#view')).includes('No matching'));
  console.log('PASS',plan.project,view,ver)
 }
}
assert.deepEqual(failures,[])
}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
