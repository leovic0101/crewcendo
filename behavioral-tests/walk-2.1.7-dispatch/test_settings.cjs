'use strict';
const test=require('node:test'),assert=require('node:assert/strict'),vm=require('node:vm'),fs=require('node:fs'),path=require('node:path');
const code=fs.readFileSync(path.join(__dirname,'extension.js'),'utf8');
function config({effective=true,globalValue,defaultValue=true,known=true,settings={}}={}){
 const workspace={getConfiguration:key=>{assert.equal(key,'chat');return {inspect:k=>known&&{globalValue,defaultValue},get:k=>{assert.equal(k,'useHooks');return effective}}}};
 const io={existsSync:()=>true,readFileSync:()=>JSON.stringify(settings)};
 const context={module:{exports:{}},process,require:id=>id==='vscode'?{workspace}:id==='fs'?io:require(id)};
 return vm.runInNewContext(code+'\nenabled()',context);
}
test('enabled default and explicit user setting',()=>{assert.equal(config(),true);assert.equal(config({globalValue:true}),true)});
test('effective disabled or unknown',()=>{assert.equal(config({effective:false}),false);assert.equal(config({known:false}),false)});
test('workspace cannot override disabled user setting',()=>assert.equal(config({globalValue:false}),false));
test('managed-only and disabled sources stop',()=>{for(const key of ['disableAllHooks','allowManagedHooksOnly','strictPluginOnlyCustomization'])assert.equal(config({settings:{[key]:true}}),false)});
