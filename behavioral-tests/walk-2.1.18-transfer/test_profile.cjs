const fs=require('fs'),vm=require('vm'),a=require('assert/strict')
const code=fs.readFileSync(__dirname+'/extension.js','utf8')
for(const profile of [require('./profile.json'),{workspace:'Crewcendo.code-workspace',roots:['Crewcendo']}]){
 const paths=profile.roots.map(x=>'/Volumes/dev/development/'+x)
 const w={isTrusted:true,workspaceFile:{scheme:'file',fsPath:paths[0]+'/'+profile.workspace},workspaceFolders:paths.map(fsPath=>({uri:{scheme:'file',fsPath}}))}
 const run=(changes={},cancel=false,hooks=true)=>vm.runInNewContext(code.slice(code.indexOf('const profile='),code.indexOf('const hash='))+code.slice(code.indexOf('function need'),code.indexOf(' function read'))+'}check(token)',{WORKSPACE_PROFILE:profile,vscode:{workspace:{...w,...changes},env:{}},token:{isCancellationRequested:cancel},enabled:()=>hooks})
 run()
 for(const bad of [{isTrusted:false},{workspaceFolders:w.workspaceFolders.concat(w.workspaceFolders)},{workspaceFile:{scheme:'file',fsPath:'/wrong'}},{workspaceFolders:[]}])a.throws(()=>run(bad),/workspace/)
 a.throws(()=>run({},true),/cancellation/);a.throws(()=>run({},false,false),/hooks/)
 console.log(profile.workspace,'matched. Denied untrusted, extra, wrong, missing, cancelled and hooks off.')
}
const crypto=require('crypto'),hash=b=>crypto.createHash('sha256').update(b).digest('hex')
const enrolled=require('./profile.json'),paths=enrolled.roots.map(x=>'/Volumes/dev/development/'+x)
const policy=paths[0]+'/.github/copilot-instructions.md'
const snapshot=Buffer.from('approved test policy'),pins=JSON.stringify({[policy]:hash(snapshot)}),manifest=JSON.stringify({'inputs.json':hash(pins)})
const w={isTrusted:true,workspaceFile:{scheme:'file',fsPath:paths[0]+'/'+enrolled.workspace},workspaceFolders:paths.map(fsPath=>({uri:{scheme:'file',fsPath}})),getConfiguration:()=>({get:()=>true,inspect:()=>({defaultValue:true})})}
const guard=code.slice(code.indexOf('const profile='),code.indexOf('function identity'))
const simulate=(workspace,content)=>{
 const files={'bin/files.json':manifest,'bin/inputs.json':pins,[policy]:content}
 const f={existsSync:()=>false,realpathSync:x=>x,readFileSync:x=>files[x],readdirSync:()=>['inputs.json','files.json'],lstatSync:()=>({isFile:()=>true,uid:1,nlink:1,mode:256})}
 vm.runInNewContext(guard+'check({isCancellationRequested:false})',{WORKSPACE_PROFILE:enrolled,vscode:{workspace,env:{}},fs:f,crypto,process:{getuid:()=>1,env:{}},bin:'bin',build:hash(manifest)},{timeout:500})
}
simulate(w,snapshot)
a.throws(()=>simulate(w,'changed'),/project drift/)
a.throws(()=>simulate({...w,workspaceFolders:w.workspaceFolders.slice().reverse()},snapshot),/workspace/)
a(code.indexOf('check(t);',code.indexOf('async function infer'))<code.indexOf('await m.sendRequest'))
console.log('TR-01 full check with simulated VS Code and memory files: approved policy passed, changed policy rejected with project drift, reversed roots rejected. check(t) precedes sendRequest. No live policy mutation.')
