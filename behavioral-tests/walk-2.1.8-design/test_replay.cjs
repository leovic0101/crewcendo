const fs=require('node:fs'), vm=require('node:vm'), assert=require('node:assert/strict'), path=require('node:path')
const file='VAL-0024_2026-12-28_walk-218-forgemind_v03.html'
const html=fs.readFileSync(fs.existsSync('validation.html')?'validation.html':path.join(__dirname,'../../docs/validation',file),'utf8')
const controls={play:{},output:{},trace:{},clean:{},crash:{}}
const roles=Array.from({length:6},(_,i)=>({classList:{toggle(){}},dataset:{note:String(i)}}))
const steps=Array.from({length:4},()=>({style:{}}))
let tick
const document={querySelectorAll:s=>s==='#steps b'?steps:roles,querySelector:s=>controls[s.replace('#','')],getElementById:id=>controls[id]}
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document,clearInterval(){tick=null},setInterval(fn){tick=fn;return 1}},{timeout:1000})
for(const name of ['play','crash','clean']){
  controls[name].onclick()
  for(let i=0;i<7&&tick;i++)tick()
  assert.equal(tick,null)
  if(name==='play')assert.equal(controls.output.textContent,'5')
  else assert.ok(controls.trace.textContent.includes(name==='crash'?'Freeze inspection':'Reauthenticate'))
}
console.log('PASS simulated controls for six handoffs and both restart paths')
