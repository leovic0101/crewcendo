'use strict';
// Run with node --test test_extension.cjs against the internal installation.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),events=require('node:events');
const root='/Users/leo/Documents/Codex/Walk-Local-2.1.7';
const src=fs.readFileSync(__dirname+'/extension.js','utf8').replace('BUILD_DIGEST',require('node:crypto').createHash('sha256').update(fs.readFileSync(root+'/bin/files.json')).digest('hex'));
function mock(){
 const mod={exports:{}},calls=[],commands={},out={markdown(){},progress(){}},token={onCancellationRequested(){return {dispose(){}}}};
 const uri=name=>({scheme:'file',fsPath:'/Volumes/dev/development/'+name});
 const w={isTrusted:true,workspaceFile:uri('forgemind/ForgeMind.code-workspace'),workspaceFolders:['forgemind','shared-copilot'].map(x=>({uri:uri(x)}))};
 let run,finish;
 const vscode={env:{},workspace:w,chat:{createChatParticipant(id,h){run=h}},commands:{registerCommand(id,h){commands[id]=h}}};
 const cp={spawn(exe,args,options){
   const p=new events.EventEmitter();
   p.stdout=new events.EventEmitter();p.stdout.setEncoding=()=>{};p.stderr={resume(){}};
   p.stdin={on(){},end(body){calls.push({exe,args,options,body});finish=()=>p.emit('close',1)}};
   return p;
 }};
 vm.runInNewContext(src,{module:mod,process,require:id=>({vscode,child_process:cp}[id]||require(id))});
 mod.exports.activate({subscriptions:[]});
 return {run:req=>run(req,{},out,token),calls,w,commands,finish:()=>finish()};
}
test('reject references, commands, tool calls and multiline prompts',async()=>{
 const t=mock();
 for(const r of [{prompt:'#file'},{prompt:'@agent'},{prompt:'x\ny'},{command:'run'},{toolReferences:[{}]}])await t.run({prompt:'M0-03',...r});
 assert.equal(t.calls.length,0);
});
test('reject untrusted and unexpected workspaces',async()=>{
 const t=mock();t.w.isTrusted=false;await t.run({prompt:'M0-03'});
 t.w.isTrusted=true;t.w.workspaceFolders.reverse();await t.run({prompt:'M0-03'});
 assert.equal(t.calls.length,0);
});
test('single job, no implicit context, no shell, no automatic retry',async()=>{
 const t=mock();const job=t.run({prompt:'Verify M0-03',get references(){throw Error('context accessed')}});
 await t.run({prompt:'M0-02'});assert.equal(t.calls.length,1);
 const c=t.calls[0];assert.equal(c.body,'{"goal":"Verify M0-03"}');assert.equal(c.options.shell,false);assert.equal(c.args[3],'chat');
 t.finish();await job;assert.equal(t.calls.length,1);
});
test('commands reject injected decisions and path arguments',()=>{
 const t=mock();assert.throws(()=>t.commands['walk217.decision']('ACCEPT'),/no input/);
 assert.throws(()=>t.commands['walk217.report']('../'),/Invalid item/);
});
