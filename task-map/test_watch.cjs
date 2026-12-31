// Simulated VS Code callbacks with real local subprocesses and disposable backlogs.
const assert=require('node:assert/strict'),fs=require('fs'),path=require('path'),os=require('os'),Module=require('module');
const root=fs.realpathSync(fs.mkdtempSync(path.join(os.tmpdir(),'team-map-')));
const spec=path.join(root,'specs','001-demo'),target=path.join(root,'docs/task-map.html');
fs.mkdirSync(spec,{recursive:true});
fs.writeFileSync(path.join(spec,'tasks.md'),'- [ ] T001 Test [Depends: None]');
for(const f of ['extension.js','events.py','render.py','map.html','product.py','gate.py','product.html','dependencies.html'])fs.copyFileSync(path.join(__dirname,f),path.join(root,f));
fs.writeFileSync(path.join(root,'roots.json'),JSON.stringify({[root]:'standard'}));
const plan={goal:'Learn',target:'M',milestones:[{id:'M',name:'First',exit:'Review',date:'',status:'Current'}],features:[{id:'F',name:'Example',area:'Plan',story:'Demo',proof:'Test',owner:'Probe',milestone:'M',depends:[],tasks:['001-demo'],state:'Track',evidence:'',next:'Verify'}]};
fs.writeFileSync(path.join(root,'specs/product-plan.json'),JSON.stringify(plan));
fs.mkdirSync(path.join(root,'docs'));
const narratives=['executive-summary.html','architecture-and-design.html'];
for(const name of narratives)fs.copyFileSync(path.join(__dirname,'../templates/project-docs',name),path.join(root,'docs',name));
const synced=()=>[...narratives,'roadmap.html','feature-map.html'].every(name=>{
 const file=path.join(root,'docs',name);
 return fs.existsSync(file)&&fs.readFileSync(file,'utf8').includes('"version":'+JSON.stringify(JSON.parse(fs.readFileSync(path.join(root,'docs','roadmap.html'),'utf8').split('id="data" type="application/json">')[1].split('</script>')[0]).version))
});
const both=()=>['feature-map.html','roadmap.html'].every(n=>fs.existsSync(path.join(root,'docs',n))&&fs.readFileSync(path.join(root,'docs',n),'utf8').includes('handoff-2'));
let grant,changed,created,deleted,warning=0,logs=[];
const api={commands:{registerCommand(){}},window:{createOutputChannel:()=>({appendLine:x=>logs.push(x)}),showWarningMessage:()=>warning++},
 RelativePattern:class {},workspace:{isTrusted:false,workspaceFolders:[{uri:{scheme:'file',fsPath:root}}],onDidGrantWorkspaceTrust:f=>grant=f,onDidChangeWorkspaceFolders(){},
 createFileSystemWatcher:()=>({onDidChange:f=>changed=f,onDidCreate:f=>created=f,onDidDelete:f=>deleted=f,dispose(){}})}};
const load=Module._load;Module._load=function(n,...args){return n==='vscode'?api:load.call(this,n,...args)};
require(path.join(root,'extension.js')).activate({subscriptions:[]});Module._load=load;
const wait=async condition=>{for(let i=0;i<100;i++){if(condition())return;await new Promise(r=>setTimeout(r,60))}throw Error('Timeout '+logs)};
(async()=>{
 assert.equal(changed,undefined);api.workspace.isTrusted=true;grant();await wait(()=>fs.existsSync(target));
 const src=path.join(spec,'handoffs.jsonl'),read=()=>fs.readFileSync(target,'utf8');
 const record={date:'2026-12-29',task:'T001',from:'Forge',to:'Probe',state:'progress',done:'handoff-1',next:'Review',evidence:'pending'};
 fs.writeFileSync(src,JSON.stringify(record));created();await wait(()=>read().includes('handoff-1'));
 fs.appendFileSync(src,'\n'+JSON.stringify({...record,done:'handoff-2'}));changed();changed();await wait(()=>read().includes('handoff-2')&&both()&&synced());
 const valid=read();fs.appendFileSync(src,'\n{');changed();await wait(()=>warning===1);assert.equal(read(),valid);
 fs.unlinkSync(src);deleted();await wait(()=>!read().includes('handoff-1'));
 console.log('PASS trust, initial build, create, successive handoffs, invalid record, recovery');
})().catch(e=>{console.error(e);process.exitCode=1}).finally(()=>fs.rmSync(root,{recursive:true,force:true}));
