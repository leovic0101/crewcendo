'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const js=fs.readFileSync(__dirname+'/extension.js','utf8');
const route=JSON.parse(fs.readFileSync(__dirname+'/permit.py','utf8').match(/^ROUTE=(.*)$/m)[1].replaceAll("'",'"'));
const team=JSON.parse(js.match(/team=(\[.*?\])/)[1].replaceAll("'",'"'));
assert.deepEqual(['Compass',...team],route);
const predicate=js.match(/need\((choice==='Owner'.*),'incomplete'\)/)[1];
const context={choice:'Owner',route,executed:2,calls:19,seen:18,msg:{id:'0123456789ab',final:'NEXT Owner\nRECOMMEND REVIEW'},key:'0123456789abcdef'};
const valid=x=>!!vm.runInNewContext(predicate,{...context,...x},{timeout:200});
assert(valid({}));
for(const bad of [{choice:'Forge'},{route:route.slice(0,-2)},{route:route.filter(r=>r!=='Sentinel')},{executed:1},{seen:17},{calls:18},{key:'bad'}])assert(!valid(bad));
console.log('PASS extension route, complete delivery and seven rejection controls')
