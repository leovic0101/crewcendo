'use strict';
const vscode=require('vscode'),fs=require('fs'),crypto=require('crypto'),cp=require('child_process');
const bin='/Users/leo/Documents/Codex/Walk-Dispatch-2.1.7/bin';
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
const example='ForgeMind M0-03. Remove only VER-01 from the task row. VER-02 and AT-29 remain partial. Compare the verification result using a test case, an algorithm analysis and an operator explanation in different words. Use three perspectives.';
function enabled(){
  const config=vscode.workspace.getConfiguration('chat');
  const setting=config.inspect('useHooks');
  if(!setting||config.get('useHooks')!==true||(setting.globalValue??setting.defaultValue)!==true)return false;
  for(const file of [process.env.HOME+'/.copilot/settings.json',...roots.flatMap(r=>['/.github/copilot/settings.json','/.github/copilot/settings.local.json'].map(p=>r+p))]){
    if(fs.existsSync(file)){
      const s=JSON.parse(fs.readFileSync(file,'utf8'));
      if(s.disableAllHooks||s.allowManagedHooksOnly||s.strictPluginOnlyCustomization)return false;
    }
  }
  return true;
}
function dispatch(mode,goal,progress,token){
  check();
  return new Promise((resolve,reject)=>{
    const child=cp.spawn(python,args(mode),{cwd:bin,env:{HOME:process.env.HOME,PATH:'/usr/bin:/bin',LANG:'en_US.UTF-8'},shell:false});
    const cancel=token?.onCancellationRequested(()=>child.kill('SIGTERM'));
    let buffer='',done,bad=false;
    const watch=vscode.workspace.onDidChangeConfiguration(e=>{if(e.affectsConfiguration('chat.useHooks'))bad=true;});
    child.stdout.setEncoding('utf8');
    child.stdout.on('data',chunk=>{
      buffer+=chunk;const lines=buffer.split('\n');buffer=lines.pop();
      for(const line of lines){
        try{
          const msg=JSON.parse(line);
          if(msg.check){
            check();
            const ok=!bad&&!token?.isCancellationRequested&&enabled()&&mode!=='disabled';
            if(!ok)bad=true;
            child.stdin.write(JSON.stringify({nonce:msg.check,enabled:ok})+'\n');
          }else if(msg.progress)progress(msg.progress);
          else if(msg.state)done=msg;
          else throw Error();
        }catch{child.kill('SIGTERM');}
      }
    });
    child.stderr.resume();child.stdin.on('error',()=>{});
    child.on('error',reject);
    child.on('close',code=>{watch.dispose();cancel?.dispose();resolve(code===0&&(!bad||done?.error)?done:undefined);});
    child.stdin.write(JSON.stringify({goal})+'\n');
  });
}
async function handle(request,context,out,token){
  if(busy||token.isCancellationRequested||request.toolReferences?.length||request.command||/[#@\r\n\x00]/.test(request.prompt)||request.prompt.length>750){
    out.markdown('Stopped. Use one M0-03 goal without inline references and only one active run.');return;
  }
  busy=true;
  try{
    out.progress('Checking the workspace, hook policy and model on this Mac');
    const r=await dispatch('live',request.prompt.trim(),p=>out.progress(p),token);
    if(token.isCancellationRequested)return;
    if(!r||r.error){out.markdown('**Stopped** · '+(r?.error||'No verified result')+'. No automatic retry or decision.');return;}
    out.markdown('**Walk Guard · '+r.state+'**\n\n'+r.route+'\n\n'+r.summary+'\n\nWork item `'+r.key+'` · GPT-OSS 20B on this Mac. No decision recorded.\n\n');
    const text=new vscode.MarkdownString();text.appendText(r.detail);out.markdown(text);
    out.button({command:'dispatch217.report',title:'Open guarded review',arguments:[r.key]});
  }catch{out.markdown('Stopped. Verify the trusted ForgeMind workspace and installation.');}
  finally{busy=false;}
}
function activate(ctx){
  const channel=vscode.window.createOutputChannel('Walk Guard');
  ctx.subscriptions.push(channel,vscode.chat.createChatParticipant('walk.guard',handle));
  ctx.subscriptions.push(vscode.commands.registerCommand('dispatch217.verify',async()=>{
    if(busy)return;
    busy=true;channel.show();const say=s=>channel.appendLine(s);
    try{
      check();say('Independent controller · ForgeMind M0-03 · effective hook setting '+enabled());
      for(const [mode,expected,count] of [['disabled','hooks disabled or unavailable',0],['timeout','authorization hook timed out',0],['lost','hooks disabled or unavailable',1]]){
        const r=await dispatch(mode,example,say);
        if(!r||r.error!==expected||r.calls!==count)throw Error('Unexpected result for '+mode+' · '+(r?.error||'installation check failed'));
        say('PASS · '+mode+' · '+r.error+' · '+count+' coordinator calls · 0 specialists · '+r.key);
      }
      say('All fault checks passed. Start a new Local Ask chat with @walkguard for live work.');
    }catch(e){say('STOP · '+e.message);}
    finally{busy=false;}
  }));
  for(const op of ['report','decision']){
    ctx.subscriptions.push(vscode.commands.registerCommand('dispatch217.'+op,(key)=>{
      check();
      if(busy)throw Error('Work is in progress.');
      if(op==='decision'){
        if(key!==undefined)throw Error('Operator command takes no input.');
        vscode.window.createTerminal({name:'Walk Guard · owner only',shellPath:python,shellArgs:args('operator'),cwd:bin,isTransient:true}).show();
      }else{
        if(key!==undefined&&!/^[a-f0-9]{32}$/.test(key))throw Error('Invalid item');
        cp.execFile(python,args('view').concat(key?[key]:[]),{cwd:bin},err=>{if(err)vscode.window.showErrorMessage('Unable to verify this review. Check the installation and work ID.');});
      }
    }));
  }
}
module.exports={activate};
