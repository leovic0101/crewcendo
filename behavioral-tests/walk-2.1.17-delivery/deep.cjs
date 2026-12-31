const {chromium}=require(process.argv[2]),assert=require('node:assert/strict'),url=require('node:url'),fs=require('node:fs');
(async()=>{const b=await chromium.launch({executablePath:process.argv[3]});try{
const p=await b.newPage({offline:true}),errors=[];p.setDefaultTimeout(3500);
p.on('pageerror',e=>errors.push(e.message));p.on('request',r=>{if(!r.url().startsWith('file:'))errors.push(r.url())});
await p.goto(url.pathToFileURL(process.argv[4]).href);
const rows=JSON.parse(fs.readFileSync(process.argv[5],'utf8'));
let checks=0;
for(const who of ['',...new Set(rows.flatMap(r=>[r.from,r.to]))]){
 await p.selectOption('#role',who);
 for(const dir of who?['both','in','out']:['both']){
 if(who)await p.selectOption('#direction',dir);
 for(const word of ['','INDEPENDENTLY','review','fictional','no-match']){
 await p.fill('#query',word);
 const want=rows.filter(r=>(!who||(dir!=='out'&&r.to===who)||(dir!=='in'&&r.from===who))&&Object.values(r).join(' ').toLowerCase().includes(word.toLowerCase())).map(r=>r.evidence);
 assert.deepEqual(await p.locator('article code').allTextContents(),want);checks++
 }
 }}
await p.click('#reset');await p.selectOption('#role','Probe');await p.selectOption('#direction','out');await p.fill('#query','independently');await p.click('summary');
const before=await p.innerHTML('main');
for(const value of ['{}','{',' '.repeat(1048577),Array(501).fill(JSON.stringify(rows[0])).join('\n'),Buffer.from([255]),'null','{"to":"A","from":"B","task":"C","done":"\\u202e"}']){
 await p.evaluate(()=>document.getElementById('error').textContent='');
 await p.setInputFiles('#file',{name:'bad.jsonl',mimeType:'text/plain',buffer:Buffer.from(value)});
 await p.waitForSelector('#error:not(:empty)');assert.equal(await p.innerHTML('main'),before);
 assert.deepEqual(await p.evaluate(()=>['role','direction','query'].map(x=>document.getElementById(x).value)),['Probe','out','independently']);
}
const sample=[['Probe','Probe','APPROVED'],['Probe','Forge','dispatch Forge'],['Anchor','Probe','APPROVED'],['Anchor','Forge','dispatch Forge']].map(([from,to,done],i)=>({from,to,done,task:'TEST',evidence:'fake-'+i}));
await p.setInputFiles('#file',{name:'synthetic.jsonl',mimeType:'text/plain',buffer:Buffer.from(sample.map(x=>JSON.stringify(x)).join('\n'))});
await p.waitForSelector('article:nth-child(4)');
assert.match(await p.innerText('body'),/Nothing shown here authorizes an action/);
assert.match(await p.innerText('main'),/APPROVED/);assert.match(await p.innerText('main'),/dispatch Forge/);
assert.equal(await p.locator('main a,main button,main form').count(),0);
await p.selectOption('#role','Probe');
for(const [direction,ids] of [['both',[0,1,2]],['out',[0,1]],['in',[0,2]]]){
 await p.selectOption('#direction',direction);
 for(const term of ['','APPROVED']){
  await p.fill('#query',term);
  assert.deepEqual(await p.locator('article code').allTextContents(),ids.filter(i=>sample[i].done.includes(term)).map(i=>'fake-'+i));
 }
}
console.log('PASS counterfeit labels inert, self-transfers and six search intersections');
assert.deepEqual(errors,[]);console.log('PASS',checks,'UI combinations and seven invalid file retention cases',b.version())
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1})
