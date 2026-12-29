'use strict';
const vscode=require('vscode'),fs=require('fs'),crypto=require('crypto'),cp=require('child_process');
const bin='/Users/leo/Documents/Codex/Walk-Local-2.1.7/bin';
const roots=['/Volumes/dev/development/forgemind','/Volumes/dev/development/shared-copilot'];
const python='/usr/bin/python3', release='BUILD_DIGEST';
let busy=false;
function check(){
  const w=vscode.workspace;
  if(!w.isTrusted||vscode.env.remoteName||w.workspaceFile?.scheme!=='file'||w.workspaceFile.fsPath!==roots[0]+'/ForgeMind.code-workspace'||
    w.workspaceFolders?.length!==2||!w.workspaceFolders.every((x,i)=>x.uri.scheme==='file'&&x.uri.fsPath===roots[i]))throw Error('Open the trusted ForgeMind.code-workspace on this Mac.');
  function read(name,hash){
    const p=bin+'/'+name,st=fs.lstatSync(p);
    if(!st.isFile()||st.nlink!==1||st.uid!==process.getuid()||(st.mode&511)!==256||fs.realpathSync(p)!==p)throw Error('Untrusted file');
    const b=fs.readFileSync(p);
    if(crypto.createHash('sha256').update(b).digest('hex')!==hash)throw Error('Build mismatch');
    return b;
  }
  const files=JSON.parse(read('files.json',release));
  if(fs.readdirSync(bin).length!==Object.keys(files).length+1)throw Error('Unexpected file');
  for(const [k,h] of Object.entries(files))read(k,h);
}
const args=op=>['-I','-B',bin+'/intake.py',op,...roots];
async function handle(request,context,out,token){
  // Never read reference values, selected text, the current editor or chat history.
  // Reject explicit inline references. Implicit VS Code context is discarded.
  if(busy||token.isCancellationRequested||request.toolReferences?.length||request.command||/[#@]/.test(request.prompt)||request.prompt.length>750||/[\r\n\x00]/.test(request.prompt)){
    out.markdown('Stopped. Use a fresh single-line goal with one eligible task and no attachments. Only one run can be active.');return;
  }
  busy=true;
  try{
    check();
    out.progress('Checking ForgeMind and the pinned local GPT-OSS 20B model');
    const result=await new Promise((resolve,reject)=>{
      const child=cp.spawn(python,args('chat'),{cwd:bin,env:{HOME:process.env.HOME,PATH:'/usr/bin:/bin',LANG:'en_US.UTF-8'},shell:false});
      const cancel=token.onCancellationRequested(()=>child.kill('SIGTERM'));
      let buffer='',done;
      child.stdout.setEncoding('utf8');
      child.stdout.on('data',chunk=>{
        buffer+=chunk;const lines=buffer.split('\n');buffer=lines.pop();
        for(const line of lines){
          try{
            const msg=JSON.parse(line);
            if(msg.progress)out.progress(msg.progress);
            if(msg.state)done=msg;
          }catch{child.kill('SIGTERM');}
        }
      });
      child.stderr.resume();child.stdin.on('error',()=>{});
      child.on('error',reject);
      child.on('close',()=>{cancel.dispose();resolve(done);});
      child.stdin.end(JSON.stringify({goal:request.prompt.trim()}));
    });
    if(token.isCancellationRequested)return;
    if(!result){out.markdown('Stopped before a verified result. Check the installation and local model. No automatic retry.');return;}
    if(result.error){out.markdown('**Stopped.** '+result.error);return;}
    out.markdown('**Walk 2.1.7 · '+result.state+'**\n\n'+result.route+'\n\n'+result.summary+'\n\nWork item `'+result.key+'` · GPT-OSS 20B on this Mac. No decision recorded.\n\n');
    const text=new vscode.MarkdownString();
    text.appendText(result.detail);
    out.markdown(text);
    out.button({command:'walk217.report',title:'Open Compass review',arguments:[result.key]});
  }catch{out.markdown('Stopped. Use the trusted ForgeMind workspace and verified local installation.');}
  finally{busy=false;}
}
function activate(ctx){
  const participant=vscode.chat.createChatParticipant('walk.compass',handle);
  ctx.subscriptions.push(participant);
  for(const op of ['report','decision']){
    ctx.subscriptions.push(vscode.commands.registerCommand('walk217.'+op,(key)=>{
      check();
      if(busy)throw Error('Work is in progress.');
      if(op==='decision'){
        if(key!==undefined)throw Error('Operator command takes no input.');
        vscode.window.createTerminal({name:'Compass · owner only',shellPath:python,shellArgs:args('operator'),cwd:bin,isTransient:true}).show();
      }else{
        if(key!==undefined&&!/^[a-f0-9]{32}$/.test(key))throw Error('Invalid item');
        cp.execFile(python,args('view').concat(key?[key]:[]),{cwd:bin},err=>{if(err)vscode.window.showErrorMessage('Unable to verify this review. Check the installation and work ID.');});
      }
    }));
  }
}
module.exports={activate};
