const {chromium}=require(process.argv[2]),assert=require('node:assert/strict'),{pathToFileURL}=require('node:url'),fs=require('fs'),path=require('path');
(async()=>{
const browser=await chromium.launch({headless:true,executablePath:process.argv[3]});
try{
const p=await browser.newPage({offline:true,viewport:{width:1350,height:850}});
const errors=[],remote=[];
p.on('pageerror',e=>errors.push(e.message));p.on('request',r=>{if(/^https?:/.test(r.url()))remote.push(r.url())});
const revisions=fs.readFileSync('observed.log','utf8').trim().split('\n').map(JSON.parse).filter(e=>e.revision).map(e=>e.revision);
for(const [i,rev] of revisions.entries()){
 await p.goto(pathToFileURL(path.resolve('capture-'+rev+'.html')).href);
 assert((await p.innerText('#stamp')).includes(rev));
 if(i){assert.match(await p.innerText('#heading'),/M0-04/);assert.equal(await p.locator('#detail .record').count(),i+1)}
 console.log('PASS revision',rev,i);
}
for(const name of ['overview','architecture']){
 await p.goto(pathToFileURL(path.join(process.env.F,'docs',name+'.html')).href);
 const links=await p.evaluate(()=>[...document.querySelectorAll('a[href^="#"]')].map(a=>document.getElementById(a.hash.slice(1))!==null));
 assert(links.length&&links.every(Boolean));
 console.log(name,links.length,'resolved');
 if(name==='architecture'){
 const items=await p.locator('#evidence>li').evaluateAll(ls=>ls.map(el=>[el.id,el.innerText.slice(0,25),getComputedStyle(el).listStyleType,getComputedStyle(el,'::before').content]));
 console.log('first',items[0],'E1 position',items.findIndex(x=>x[0]==='E1')+1);
 await p.locator('a[href="#E21"]').first().click({timeout:3000});
 assert.equal(await p.locator(':target').getAttribute('id'),'E21');
 }
}
assert.deepEqual(errors,[]);assert.deepEqual(remote,[]);console.log('No HTTP requests or page errors');
}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
