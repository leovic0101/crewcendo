const {chromium}=require(process.argv[2]),assert=require('node:assert/strict'),fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
(async()=>{
 const browser=await chromium.launch({headless:true,executablePath:process.argv[3]});
 try{
 const p=await browser.newPage({offline:true,viewport:{width:1300,height:900}});
 const errors=[];p.on('request',req=>{if(!req.url().startsWith('file:'))errors.push(req.url())});p.on('pageerror',e=>errors.push(e.message));p.setDefaultTimeout(4000);
 const goto=f=>p.goto(pathToFileURL(path.resolve(f)).href);
 for(const f of [path.join(process.argv[4],'docs/architecture.html'),'override.html']){
  await p.emulateMedia({reducedMotion:'no-preference'});await goto(f)
  await p.locator('#pause').focus();await p.keyboard.press('Space')
  assert(await p.locator('#pause').isChecked())
  const check=()=>p.locator('.flow li').first().evaluate(el=>[getComputedStyle(el).animationPlayState,getComputedStyle(el).animationName,el.getAnimations().length])
  const paused=await check();await p.emulateMedia({reducedMotion:'reduce'});const reduced=await check()
  console.log(path.basename(f),paused,reduced)
  if(f==='override.html'){assert.equal(paused[0],'running');assert(reduced[2]>0)}
  else{assert.equal(paused[0],'paused');assert.equal(reduced[2],0)}
 }
 for(const f of [path.join(process.argv[4],'docs/architecture.html'),'hidden.html']){
   await goto(f)
   assert.equal(await p.locator('#evidence>li').count(),38)
   const count=await p.locator('#evidence>li:visible').count()
   assert.equal(count,f==='hidden.html'?0:38)
   console.log(f,'visible',count)
 }
 assert.deepEqual(errors,[])
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
