const assert=require('node:assert/strict'),Module=require('module');
let handle,enabled=true,spawned=0;
const w={isTrusted:true,workspaceFile:{scheme:'file',fsPath:'/Volumes/dev/development/forgemind/ForgeMind.code-workspace'},workspaceFolders:['forgemind','shared-copilot','juriscope/juriscope'].map(n=>({uri:{scheme:'file',fsPath:'/Volumes/dev/development/'+n}})),getConfiguration:()=>({inspect:()=>({defaultValue:true}),get:()=>enabled})};
const mock={workspace:w,env:{},chat:{createChatParticipant:(id,h)=>handle=h}};
const load=Module._load;Module._load=function(name,...args){
 if(name==='vscode')return mock;
 if(name==='child_process')return {spawn:()=>{spawned++;throw Error('unwanted dispatch')}};
 return load.call(this,name,...args)};
require('./extension.js').activate({subscriptions:[]});Module._load=load;
(async()=>{
 const deny=async(reason,opts={},t={})=>{let output='';await handle({prompt:'M0-04',...opts},{},{markdown:s=>output+=s},t);assert(output.includes(reason),output);assert.equal(spawned,0)};
 enabled=false;await deny('hooks unavailable');enabled=true;
 await deny('workspace or cancellation',{}, {isCancellationRequested:true});w.isTrusted=false;await deny('workspace or cancellation');w.isTrusted=true;
 enabled=false;await deny('hooks unavailable',{references:['ignored']});enabled=true;await deny('Use one task ID',{toolReferences:['bad']});await deny('Use one task ID',{prompt:'../invalid'});
 w.workspaceFolders.pop();await deny('workspace or cancellation');
 console.log('PASS disabled hooks, cancellation, workspace trust, tool requests, task scope and missing root');
})().catch(e=>{console.error(e);process.exitCode=1});
