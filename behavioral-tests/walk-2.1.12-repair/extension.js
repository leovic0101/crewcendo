'use strict';
const vscode=require('vscode'),fs=require('fs'),cp=require('child_process'),crypto=require('crypto'),readline=require('readline');
const bin=process.env.HOME+'/Documents/Codex/Walk-Copilot-2.1.12-1201/bin',build='BUILD_HASH';
const roots=['forgemind','Crewcendo','juriscope/juriscope'].map(n=>'/Volumes/dev/development/'+n);
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
let busy=false;
function need(x,s){if(!x)throw Error(s)}
function check(token){
 const w=vscode.workspace;
 need(!token.isCancellationRequested&&w.isTrusted&&!vscode.env.remoteName&&w.workspaceFile?.scheme==='file'&&w.workspaceFile.fsPath===roots[0]+'/ForgeMind.code-workspace'&&w.workspaceFolders?.length===3&&w.workspaceFolders.every((x,i)=>x.uri.scheme==='file'&&x.uri.fsPath===roots[i]),'workspace or cancellation');
 need(enabled(),'hooks unavailable');
 function read(n,h){
  const p=bin+'/'+n,st=fs.lstatSync(p),b=fs.readFileSync(p);
  need(fs.realpathSync(p)===p&&st.isFile()&&st.uid===process.getuid()&&st.nlink===1&&(st.mode&511)===256&&hash(b)===h,'installation drift');
  return b;
 }
 const files=JSON.parse(read('files.json',build));
 for(const [k,v] of Object.entries(files))read(k,v);
 need(fs.readdirSync(bin).length===Object.keys(files).length+1,'extra file');
 const inputs=JSON.parse(read('inputs.json',files['inputs.json']));
 for(const [p,h] of Object.entries(inputs))need(fs.realpathSync(p)===p&&hash(fs.readFileSync(p))===h,'project drift');
}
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
function identity(m){
 if(m?.vendor!=='copilot'||!/^[a-z0-9._:-]{1,100}$/i.test(m.id)||/auto/i.test(m.id))throw Error('Choose a named GitHub Copilot model.');
 return 'copilot/'+m.id;
}
async function infer(m,id,g,prompt,t){
 const src=new vscode.CancellationTokenSource(),listener=t.onCancellationRequested(()=>src.cancel());
 let timer;
 const abort=new Promise((_,reject)=>{timer=setTimeout(()=>{src.cancel();reject(Error('timeout'))},110000)});
 try{
  return await Promise.race([abort,(async()=>{
   check(t);
   need(identity(m)===id&&g.expires/1e6>Date.now(),'authorization expired');
   const r=await m.sendRequest([vscode.LanguageModelChatMessage.User(prompt)],{justification:'One supervised M0-04 repair with no model tools using your selected Copilot model.'},src.token);
   let text='';
   for await(const part of r.stream){
    need(!src.token.isCancellationRequested&&!(part instanceof vscode.LanguageModelToolCallPart)&&!part?.callId,'tool blocked');
    if(part instanceof vscode.LanguageModelTextPart)text+=part.value;
    need(Buffer.byteLength(text)<24000,'reply size');
   }
   check(t);need(text&&identity(m)===id,'empty answer');
   return {text,model:id,token:g.token};
  })()]);
 }finally{clearTimeout(timer);listener.dispose();src.cancel();src.dispose()}
}
async function handle(request,context,out,t){
 const line=request.prompt.trim(),task=line.split(' ')[0];
 if(task!=='M0-04'||busy||request.command||request.toolReferences?.length||!(/^[A-Z][A-Z0-9_-]{0,39}$/.test(task))||line.length>641||/[\r\n]/.test(line)){out.markdown('Stopped. Use M0-04 and optional objective without tools or commands.');return}
 busy=true;
 let child,listener,timeout,stage='workspace check';
 try{
  // Never access request.references, chat history or active editor data.
  check(t);
  const model=request.model,id=identity(model);
  child=cp.spawn('/usr/bin/python3',['-IB',bin+'/controller.py',id,build],{cwd:bin,stdio:['pipe','pipe','ignore'],env:{PATH:'/usr/bin:/bin',LANG:'en_US.UTF-8'}});
  listener=t.onCancellationRequested(()=>child.kill());
  timeout=setTimeout(()=>child.kill(),720000);
  child.stdin.on('error',()=>{});child.on('error',()=>child.kill());
  const route=['Compass'],team=['Forge','Probe','Lens','Bastion','Scribe','Sentinel','Atlas','Anchor','Scout'];let choice='';
  let calls=0,seen=0,ready=false,key='',previous='';
  const tokens=new Set();
  const reply=m=>child.stdin.write(JSON.stringify(m)+'\n');
  reply({request:line});
  for await(const line of readline.createInterface({input:child.stdout})){
   check(t);const msg=JSON.parse(line);
   if(msg.error){out.markdown('Stopped · '+String(msg.error).replace(/[^a-z0-9 .-]/gi,'')+' · no automatic retry or approval.');return}
   if(msg.grant){
    const g=msg.grant;
    need(!ready&&g.index===calls&&calls===seen&&g.receipts===seen&&calls<11&&g.task===task&&g.role===route[calls]&&JSON.stringify(g.route)===JSON.stringify(route)&&g.build===build&&g.model===id&&g.tools.length===0&&!tokens.has(g.token)&&(!key||g.run===key)&&hash(msg.prompt)===g.input,'grant mismatch');
    tokens.add(g.token);key=g.run;calls++;
    stage='request '+calls+' '+g.role;
    out.progress(stage+' · '+id);
    const result=await infer(model,id,g,msg.prompt,t);
    choice='Compass';
    if(g.role==='Compass'){
      const value=result.text.trim();
      if(route.includes('Sentinel')){choice=value.startsWith('NEXT Owner\n')?'Owner':'DENIED'}
      else {const match=/^DISPATCH (Probe|Lens|Bastion|Scout|Anchor|Atlas|Scribe|Forge|Sentinel)$/.exec(value);
        choice=match?match[1]:'DENIED'}
    }
    reply(result);
   }else if('ready' in msg){
    need(msg.ready===seen&&calls===seen+1&&!ready&&seen<10,'out of sequence');
    if(seen%2===0){
      need(team.includes(choice)&&!route.includes(choice)&&!route.includes('Sentinel')&&(choice!=='Forge'||route.includes('Probe'))&&(choice!=='Sentinel'||route.includes('Forge'))&&(seen!==8||choice==='Sentinel')&&(seen<4||route.includes('Probe')||choice==='Probe')&&(seen<6||route.includes('Forge')||choice==='Forge'),'invalid route');
    }else need(choice==='Compass','bad return');
    route.push(choice);
    ready=true;reply({ok:seen});
   }else if(msg.receipt){
    const r=msg.receipt;
    need(ready&&r.event.from===route[seen]&&r.event.to===route[seen+1]&&(!previous||r.prior===previous)&&r.revision!==r.prior&&/^[0-9a-f]{12}$/.test(r.revision),'receipt mismatch');
    previous=r.revision;ready=false;
    out.markdown('✓ '+route[seen]+' → '+route[seen+1]+' · map `'+previous+'`\n\n');
    reply({seen:seen++});
   }else{
    need(choice==='Owner'&&route.at(-2)==='Sentinel'&&calls===seen+1&&seen>=6&&msg.id===key.slice(0,12)&&msg.final,'incomplete');
    out.markdown('**'+task+ ' · awaiting one human decision** · '+id+' · '+msg.id+'\n\n');
    const text=new vscode.MarkdownString();text.appendText(msg.final);out.markdown(text);return;
   }
  }
  throw Error('controller ended');
 }catch(e){out.markdown('Stopped at '+stage+' · '+(/^(workspace or cancellation|hooks unavailable|installation drift|project drift|Choose a named|timeout|authorization expired)/.test(e.message)?e.message:'Check installation and Copilot model access.')+' No retry or approval.')}
 finally{clearTimeout(timeout);listener?.dispose();child?.kill();busy=false}
}
exports.activate=ctx=>ctx.subscriptions.push(vscode.chat.createChatParticipant('walk.fix',handle));
