const {chromium}=require(process.argv[2]),assert=require('node:assert/strict'),url=require('node:url'),fs=require('node:fs'),crypto=require('node:crypto');
(async()=>{
const path=process.argv[4],digest=()=>crypto.createHash('sha256').update(fs.readFileSync(path)).digest('hex');
assert.equal(digest(),process.argv[5]);
const b=await chromium.launch({executablePath:process.argv[3]});
try{
 const p=await b.newPage({offline:true}),errors=[],out={};p.setDefaultTimeout(3200);
 p.on('pageerror',e=>errors.push(e.message));p.on('request',r=>{if(!r.url().startsWith('file:'))errors.push('external')});
 await p.goto(url.pathToFileURL(path).href);
 const count=()=>p.locator('article').count(),select=(s,v)=>p.selectOption('#'+s,v);
 out.matrix=await p.evaluate(()=>{
 let tested=0;
 for(const a of [true,false])for(const s of [true,false])for(const r of [true,false])for(const d of ['both','in','out'])for(const f of [true,false]){
 const expected=f&&(a||(d==='both'?(s||r):d==='in'?r:s));
 if(match(a,s,r,d==='both',d==='in',d==='out',f)===expected)tested++;
 }
 return tested
 });
 await p.keyboard.press('Tab');assert.equal(await p.evaluate(()=>document.activeElement.id),'pick');
 assert.match(await p.innerText('body'),/Unverified history/);
 out.example=await count();
 await select('role','Probe');out.probe=await count();
 await select('direction','in');out.received=await count();
 await select('direction','out');out.sent=await count();
 await p.fill('#query','independently');out.intersection=await count();
 await p.click('summary');out.evidence=await p.locator('details[open] code').isVisible();
 await p.fill('#query','no-such-result');out.empty=await count();
 await p.click('#reset');out.reset=await count();
 const item={from:'One',to:'Two',task:'T019',done:'<img src=x onerror=alert(1)>',next:'Read',evidence:'signed off?'};
 const set=async t=>{await p.setInputFiles('#file',{name:'local.jsonl',mimeType:'text/plain',buffer:Buffer.from(t)})};
 await set(JSON.stringify(item));await p.waitForSelector('article:has-text("T019")');
 out.literal=(await p.innerText('article p'))===item.done&&await p.locator('img').count()===0;
 const many=Array.from({length:500},(_,i)=>JSON.stringify({...item,task:'T'+i,from:i%2?'Three':'One'})).join('\n');
 await set(many.padEnd(1048576,' '));await p.waitForSelector('article:nth-child(500)');
 assert.deepEqual(await p.locator('article small').allTextContents(),Array.from({length:500},(_,i)=>'#'+(i+1)+'　T'+i+'　·　Undated'));
 await p.click('#reset');assert.equal(await count(),500);await select('role','One');await select('direction','out');await p.fill('#query','T498');
 assert.equal(await count(),1);
 await set('bad');await p.waitForSelector('#error:not(:empty)');
 assert.equal(await count(),1);assert.equal(await p.inputValue('#query'),'T498');
 assert.equal(await p.inputValue('#role'),'One');assert.equal(await p.inputValue('#direction'),'out');
 assert.match(await p.innerText('article small'),/T498/);
 await p.evaluate(async()=>{
  function send(name,content,ms){
   const f=new File([content],name);
   const read=f.arrayBuffer.bind(f);
   const dt=new DataTransfer();dt.items.add(f);const input=document.getElementById('file');input.files=dt.files;
   input.files[0].arrayBuffer=async()=>{await new Promise(done=>setTimeout(done,ms));return read()};
   return input.onchange()
  }
  const data=task=>JSON.stringify({task,from:'A',to:'B',done:'Review'});
  await Promise.all([send('old',data('OLD'),80),send('new',data('NEW'),0)])
 });
 assert.match(await p.innerText('article small'),/NEW/);
 out.boundaries='500 events in order at 1 MiB';out.recovery='filters preserved, latest selection wins';
 out.rejected=0;
 for(const bad of ['{','{}','x'.repeat(1048577),Array(501).fill(JSON.stringify(item)).join('\n')]){
  await p.click('#sample');await set(bad);await p.waitForSelector('#error:not(:empty)');
  if(await count()===8)out.rejected++
 }
 for(const w of [320,1280]){await p.setViewportSize({width:w,height:740});out['fits'+w]=await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)}
 await p.reload();out.reload=await count();out.storage=await p.evaluate(()=>localStorage.length+sessionStorage.length);
 assert.equal(digest(),process.argv[5]);assert.deepEqual(errors,[]);out.errors=errors;
 console.log(JSON.stringify(out))
}finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
