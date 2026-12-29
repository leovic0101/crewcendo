const scenes=SCENES,all=q=>[...document.querySelectorAll(q)],buttons=all('[data-scene]'),steps=all('.step'),play=document.querySelector('#play');
let timer,scene=0;
function stop(){clearInterval(timer);timer=null;play.textContent='▶ Replay';steps.forEach(s=>s.classList.remove('on'))}
function show(n,animate){
 stop();scene=n;
 buttons.forEach((b,i)=>b.setAttribute('aria-pressed',i===n));
 steps.forEach((s,i)=>s.querySelector('span').textContent=scenes[n][1][i]);
 document.querySelector('#outcome').textContent=scenes[n][2];
 if(!animate)return;
 let i=0;play.textContent='■ Stop';steps[0].classList.add('on');
 timer=setInterval(()=>{if(++i===4)return stop();steps[i-1].classList.remove('on');steps[i].classList.add('on')},1050);
}
buttons.forEach((b,i)=>b.onclick=()=>show(i,!matchMedia('(prefers-reduced-motion: reduce)').matches));
play.onclick=()=>timer?stop():show(scene,true);
function recalc(){
 const cards=all('#model article'),values=cards.map(c=>[...c.querySelectorAll('input')].map(i=>i.value!==''&&i.validity.valid?Number(i.value):NaN)).map(([a,b])=>a+36*b);
 const ok=values.every(Number.isFinite),max=Math.max(1,...values);
 cards.forEach((c,i)=>{c.querySelector('output').textContent=ok?values[i].toFixed(1)+' h':'—';c.querySelector('.bar').style.width=ok?values[i]/max*100+'%':'0%'});
 document.querySelector('#compare').textContent=ok?'Lowest modeled effort: '+cards.filter((c,i)=>values[i]===Math.min(...values)).map(c=>c.querySelector('h3').textContent).join(' / '):'Enter hours between 0 and 10000.';
}
all('input').forEach(i=>i.oninput=recalc);recalc();
window.addEventListener('beforeprint',()=>all('details').forEach(d=>d.open=true));
