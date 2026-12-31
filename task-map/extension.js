'use strict';
const vscode=require('vscode'),path=require('path'),fs=require('fs'),{execFile}=require('child_process');
const roots=require('./roots.json');
exports.activate=function(context){
 const log=vscode.window.createOutputChannel('Team Task Maps');
 context.subscriptions.push(log);
 const tracked=new Map();
 function attach(folder){
  const root=folder.uri.fsPath;
  if(!vscode.workspace.isTrusted||folder.uri.scheme!=='file'||!Object.hasOwn(roots,root)||tracked.has(root))return;
  let timer,busy=false,again=false,closed=false;
  const special=roots[root]==='forgemind';
  function refresh(){
   if(closed||!vscode.workspace.isTrusted)return;
   if(busy){again=true;return}
   try{if(fs.realpathSync(root)!==root)throw Error('Moved root')}
   catch{log.appendLine('Unavailable '+root);return}
   busy=true;
   execFile('/usr/bin/python3',['-IB',path.join(__dirname,special?'fm/task_map.py':'product.py'),root,...(special?[]:['--with-tasks'])],
    {cwd:__dirname,timeout:20000,env:{PATH:'/usr/bin:/bin',LANG:'en_US.UTF-8'}},(err,out,stderr)=>{
     busy=false;
     if(err){log.appendLine(root+' '+stderr.slice(-550));vscode.window.showWarningMessage('Task map may be stale for '+path.basename(root)+'. See Team Task Maps output.')}
     else log.appendLine(root+' · '+out.trim());
     if(again){again=false;queue()}
    });
  }
  function queue(){clearTimeout(timer);timer=setTimeout(refresh,350)}
  const watch=vscode.workspace.createFileSystemWatcher(new vscode.RelativePattern(folder,'{specs/*/tasks.md,specs/*/handoffs.jsonl,specs/*/plan.md,specs/product-plan.json,specs/closure/*.json,docs/executive-summary.html,docs/architecture-and-design.html}'));
  watch.onDidChange(queue);watch.onDidCreate(queue);watch.onDidDelete(queue);
  const dispose=()=>{closed=true;clearTimeout(timer);watch.dispose();tracked.delete(root)};
  tracked.set(root,{queue,dispose});context.subscriptions.push({dispose});queue();
 }
 const init=()=>{for(const f of vscode.workspace.workspaceFolders||[])attach(f)};
 context.subscriptions.push(vscode.workspace.onDidGrantWorkspaceTrust(init),
  vscode.workspace.onDidChangeWorkspaceFolders(e=>{for(const f of e.removed)tracked.get(f.uri.fsPath)?.dispose();init()}),
  vscode.commands.registerCommand('sharedTaskMap.refresh',()=>{for(const t of tracked.values())t.queue()}));
 init();
};
