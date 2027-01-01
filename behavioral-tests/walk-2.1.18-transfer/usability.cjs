const {chromium}=require(process.argv[2]),assert=require('node:assert/strict'),url=require('node:url');
(async()=>{const b=await chromium.launch({executablePath:process.argv[3]});try{
 const p=await b.newPage({offline:true,viewport:{width:320,height:740}}),errors=[];p.setDefaultTimeout(3500);
 p.on('pageerror',e=>errors.push(e.message));p.on('request',r=>{if(!r.url().startsWith('file:'))errors.push('external')});
 await p.goto(url.pathToFileURL(process.argv[4]).href);
 const set=t=>p.setInputFiles('#file',{name:'local.jsonl',mimeType:'text/plain',buffer:Buffer.from(t)});
 const status=p.getByRole('status'),error=p.getByRole('alert');
 assert.equal(await p.locator('#count').getAttribute('aria-live'),'polite');
 const long='X'.repeat(4096);
 await set(JSON.stringify({from:long,to:'Probe',task:'TEST',done:long,next:long,evidence:long}));
 await p.waitForSelector('#status:not(:empty)');assert.match(await status.innerText(),/Filters reset/);
 await p.locator('summary').focus();await p.keyboard.press('Enter');
 assert.equal(await p.locator('details[open]').count(),1);
 for(const scale of ['100%','200%']){
  await p.evaluate(scale=>document.body.style.zoom=scale,scale);
  assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
 }
 await set('{');await p.waitForSelector('#error:not(:empty)');assert.match(await error.innerText(),/retained/);
 assert.equal(await p.innerText('article code'),long);
 const storage=await p.context().storageState({indexedDB:true});assert.deepEqual(storage.cookies,[]);
 assert(storage.origins.every(o=>!o.localStorage.length&&!o.indexedDB?.length));
 assert.equal(await p.evaluate(()=>sessionStorage.length),0);assert.deepEqual(errors,[]);console.log('PASS 320px long fields, keyboard, CSS zoom, status and alert text, storage')
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1})
