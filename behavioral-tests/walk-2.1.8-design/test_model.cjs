const fs=require('fs'),vm=require('vm'),crypto=require('crypto'),assert=require('assert/strict');
class Text{constructor(value){this.value=value}}
class Tool{}
let enabled=true;
const vscode={workspace:{getConfiguration:()=>({inspect:()=>({globalValue:true}),get:()=>enabled})},
 LanguageModelChatMessage:{User:x=>x},LanguageModelTextPart:Text,LanguageModelToolCallPart:Tool,
 CancellationTokenSource:class{token={};cancel(){this.token.isCancellationRequested=true}dispose(){}}};
const src=fs.readFileSync(__dirname+'/extension.js','utf8');
const box={process,Buffer,setTimeout,clearTimeout,module:{},require:n=>n==='vscode'?vscode:require(n)};
vm.runInNewContext(src+'\ncheck=()=>{};module.exports={complete,identity}',box);
const {complete,identity}=box.module.exports;
const token={isCancellationRequested:false,onCancellationRequested:()=>({dispose(){}})};
const id='copilot/test',infer=JSON.stringify({model:id,messages:[{content:'role'},{content:'fixture'}],format:{}});
const grant={build:'BUILD_DIGEST',task:'M0-02',role:'Probe',ordinal:1,nonce:'a',input:crypto.createHash('sha256').update(infer).digest('hex'),tools:[],expires:(Date.now()+10000)*1e6};
let sent=0,parts=[new Text('{}')];
const model={vendor:'copilot',id:'test',sendRequest:async(msg,options)=>{sent++;assert.equal(msg.length,1);assert(!('tools' in options));return {stream:parts}}};
const run=(patch={},m=model)=>complete({infer,grant:{...grant,...patch}},m,id,token,()=>true);
(async()=>{
 for(const m of [{vendor:'other',id:'test'},{vendor:'copilot',id:'auto'}])assert.throws(()=>identity(m));
 for(const p of [{input:'wrong'},{task:'M0-04'},{tools:['read']},{expires:0},{build:'wrong'}])await assert.rejects(run(p));
 await assert.rejects(run({},{...model,id:'different'}));
 enabled=false;await assert.rejects(run());enabled=true;
 token.isCancellationRequested=true;await assert.rejects(run());token.isCancellationRequested=false;
 assert.equal(sent,0);
 assert.equal((await run()).text,'{}');
 for(const bad of [[new Tool()],[new Text('x'.repeat(30001))],[]]){parts=bad;await assert.rejects(run())}
 assert.equal(sent,4);
 console.log('PASS mock transport · provider, Auto, grant, cancellation, settings, output limit, tools, missing answer, no retries')
})().catch(e=>{console.error(e);process.exitCode=1});

// Run the actual participant input gate with no filesystem or process bindings.
const isolated={module:{},require:()=>({})}
vm.runInNewContext(src+'\nmodule.exports=handle',isolated)
;(async()=>{
 for(const prompt of ['export(x)','export(../target)','checkHandoff(x)','print','approve','M0-02 export','M0-02\nprint']){
   let result=''
   await isolated.module.exports({prompt,get model(){throw Error('accessed model')}},{},{markdown:s=>result+=s},{})
   assert.match(result,/^Stopped · unsupported input/)
 }
 console.log('PASS participant denies export, traversal, handoff, print, approval and compound prompts before model access')
})().catch(e=>{console.error(e);process.exitCode=1})
