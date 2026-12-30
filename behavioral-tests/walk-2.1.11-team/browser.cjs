const {chromium}=require(process.argv[2]),assert=require('node:assert/strict'),fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
(async()=>{
 const browser=await chromium.launch({headless:true,executablePath:process.argv[3]});
 try{
 const p=await browser.newPage({offline:true,viewport:{width:1300,height:900}});
 const errors=[];p.on('request',req=>{if(!req.url().startsWith('file:'))errors.push(req.url())});p.on('pageerror',e=>errors.push(e.message));p.setDefaultTimeout(4000);
 const goto=f=>p.goto(pathToFileURL(path.resolve(f)).href);
 for(const file of ['overview','architecture']){
  await goto(path.join(process.argv[4],'docs',file+'.html'));
  const n=await p.evaluate(()=>{
   const rows=[...document.querySelectorAll('#evidence>li')];
   if(!rows.every(el=>el.innerText.includes(el.id)&&getComputedStyle(el).listStyleType==='none'))throw Error('ID');
   const links=[...document.querySelectorAll('a')];
   if(!links.every(el=>document.querySelector(el.hash)&&el.textContent.endsWith(el.hash.slice(1))))throw Error('broken link');
   return [rows.length,links.length]
  });
  assert(await p.locator('.flow li').evaluateAll(ls=>ls.length>0&&ls.every(e=>getComputedStyle(e).animationName!=='none'&&e.getAnimations().length>0)));
  const pause=p.locator('#pause');await pause.focus();await p.keyboard.press('Space');assert(await pause.isChecked());
  assert(await p.locator('.flow li').evaluateAll(ls=>ls.every(e=>getComputedStyle(e).animationPlayState==='paused')));
  for(const id of ['E21','E1']){
   const link=p.locator('a[href="#'+id+'"]').first();await link.focus();
   await p.keyboard.press('Tab');await p.keyboard.press('Shift+Tab');
   assert(await link.evaluate(e=>document.activeElement===e&&getComputedStyle(e).outlineStyle!=='none'));
   await p.keyboard.press('Enter');await p.waitForSelector('#'+id+':target');
   assert((await p.innerText('#'+id)).includes(id));
   assert((await p.locator('#'+id).ariaSnapshot()).includes(id));await p.goBack();assert(!p.url().includes('#'));
  }
  await p.emulateMedia({reducedMotion:'reduce'});assert(await p.locator('.flow li').evaluateAll(ls=>ls.every(e=>getComputedStyle(e).animationName==='none')));
  for(const w of [650,390,320]){await p.setViewportSize({width:w,height:800});assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))}
  await p.emulateMedia({reducedMotion:'no-preference'});await p.setViewportSize({width:1300,height:900});
  console.log('PASS',file,n,'IDs, links, Space, Enter, Back, reduced motion, reflow')
 }
 const obs=fs.readFileSync('observed.log','utf8').trim().split('\n').map(JSON.parse).filter(o=>o.revision);
 for(const o of obs){
  await goto('capture-'+o.revision+'.html');
  assert((await p.innerText('#stamp')).includes(o.revision));
  assert.match(await p.innerText('#heading'),/M0-04/);assert.equal(await p.locator('#detail .record').count(),o.notes);
 }
 assert.deepEqual(errors,[]);console.log('PASS snapshots',obs.length,'no remote requests');
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
