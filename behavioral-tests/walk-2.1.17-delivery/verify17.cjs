const {chromium}=require(process.argv[2]),assert=require('node:assert/strict'),url=require('node:url'),fs=require('node:fs');
(async()=>{
const b=await chromium.launch({executablePath:process.argv[3]});
try{
 const p=await b.newPage({offline:true}),errors=[];p.setDefaultTimeout(3500);
 p.on('pageerror',e=>errors.push(e.message));p.on('request',r=>{if(!r.url().startsWith('file:'))errors.push('external')});
 await p.goto(url.pathToFileURL(process.argv[4]).href);
 const count=()=>p.locator('article').count(),tab=async()=>p.keyboard.press('Tab');
 const file=process.argv[5];
 const lines=fs.readFileSync(file,'utf8').trim().split('\n').map(x=>JSON.parse(x));
 assert.equal(await count(),8);
 for(const id of ['pick','sample','role','query','reset']){await tab();assert.equal(await p.evaluate(()=>document.activeElement.id),id)}
 await tab();await p.keyboard.press('Enter');assert.equal(await p.locator('details[open]').count(),1);
 await p.setInputFiles('#file',file);await p.waitForSelector('article:nth-child('+lines.length+')');
 assert.deepEqual(await p.locator('article b').allTextContents(),lines.map(x=>x.from+' → '+x.to));
 assert.deepEqual(await p.locator('article code').allTextContents(),lines.map(x=>x.evidence));
 await p.fill('#query',process.argv[6]);assert.equal(await count(),18);
 await p.selectOption('#role','Probe');assert.equal(await count(),4);
 await p.selectOption('#direction','in');assert.equal(await count(),2);
 await p.click('#reset');assert.equal(await count(),lines.length);
 await p.setViewportSize({width:320,height:650});assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
 assert.deepEqual(errors,[]);
 console.log('PASS',b.version(),lines.length,'ordered records with exact evidence, 18 final transfers, 4 Probe, 2 inbound, keyboard, narrow layout')
}finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
