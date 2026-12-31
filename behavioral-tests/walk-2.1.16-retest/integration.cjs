const {chromium}=require(process.argv[2]),assert=require('node:assert/strict'),url=require('node:url'),fs=require('node:fs'),crypto=require('node:crypto');
const read=n=>fs.readFileSync(process.argv[4]+'/'+n),hash=b=>crypto.createHash('sha256').update(b).digest('hex');
(async()=>{
 const page=read('PromptQuest.html'),engine=read('engine.js'),app=read('app.js');
 assert(page.includes(engine)&&page.includes(app));
 const b=await chromium.launch({executablePath:process.argv[3]});
 try{
 const p=await b.newPage({offline:true});p.setDefaultTimeout(3500);
 const errors=[];p.on('pageerror',e=>errors.push(e.message));p.on('request',r=>{if(!r.url().startsWith('file:'))errors.push(r.url())});
 await p.goto(url.pathToFileURL(process.argv[4]+'/PromptQuest.html').href);
 const click=s=>p.locator(s).first().click(),has=async s=>assert((await p.innerText('body')).includes(s));
 const stored=()=>p.evaluate(()=>[Object.entries(localStorage),Object.entries(sessionStorage)]);
 await click('[data-do="guide"]');await has('warning can miss sensitive information');await click('.brand');
 await click('.hero button');
 const [correct,example]=await p.evaluate(()=>[lessons[0][6],lessons[0][10]]);
 await p.locator('.options button').nth(correct).click();
 await p.fill('#draft','x'.repeat(4800));assert.equal((await p.inputValue('#draft')).length,1200);
 await click('#check');assert.deepEqual(await stored(),[[],[]]);
 for(const sample of ['learner@example.test','4111 1111 1111 1111','sk-Abcdef123456']){
  await p.fill('#draft',example+' '+sample);await click('#check');await has('Possible private data');assert.deepEqual(await stored(),[[],[]]);
 }
 await p.fill('#draft',example+' synthetic-marker');await click('#check');await has('+100 XP');
 assert.deepEqual(await stored(),[[['promptquest-v1-0','[0]']],[]]);
 await p.reload();await has('100 XP');assert.deepEqual(await stored(),[[['promptquest-v1-0','[0]']],[]]);
 assert.deepEqual(errors,[]);
 console.log(JSON.stringify({engine:hash(engine),html:hash(page),app:hash(app),test:hash(fs.readFileSync(__filename)),result:'Offline Chromium fresh profile. 4800 x characters truncated to 1200, no credit for this input. Email, test card and synthetic key triggered warning, no storage. Successful synthetic example persisted only [0] across reload. No session storage or external requests. UI warns that sensitive data can be missed. No blanket privacy claim.'},null,2))
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
