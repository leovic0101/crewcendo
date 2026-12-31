"""A single capability. No paths, code, arguments or commands from a model."""
from pathlib import Path
import re,hashlib,json,os,subprocess,time,secrets
B=Path(__file__).resolve().parent
def digest(b):return hashlib.sha256(b).hexdigest()
def require(value):
    if not value:raise ValueError('verification refused')
def order(line):
    require(line in ('RUN A B','RUN B A'))
    return line.split()[1:]
CASES=[
 ('unique XP','progress([2,0,1,2,-1,"3"]).xp',300),
 ('replay','complete([0],0,true,{hits:[true],safe:true,pass:true}).xp',100),
 ('locked','complete([],3,true,{hits:[true],safe:true,pass:true}).xp',0),
 ('unsafe','complete([],0,true,{hits:[true],safe:false,pass:true}).xp',0),
 ('badges','progress([0,1,2]).badges[0]',0),
 ('nonconsecutive','progress([3,4,5]).unlocked',1),
 ('privacy','assess("design test learner@example.test",[["design"]]).safe',False),
 ('word boundary','assess("Design a quiz contest today",[["test"]]).pass',False)]
def worker(source):
    p=subprocess.run([str(B/'worker')],input=source,cwd='/',env={},timeout=4,
                     stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,close_fds=True)
    require(p.returncode==0 and 0<len(p.stdout)<=4096)
    return json.loads(p.stdout)
def defect(engine):
    token=b'normalized.length * 100'
    require(engine.count(token)==1)
    return engine.replace(token,b'normalized.length * 99')
def repair(broken,line):
    require(re.fullmatch(r'xp: normalized[.]length [*] [1-9][0-9]{0,2},',line) is not None)
    old=b'xp: normalized.length * 99,'
    require(broken.count(old)==1 and line.encode()!=old)
    return broken.replace(old,line.encode())
def execute(engine,command,candidate=None):
    labels=order(command)
    mutant=defect(engine)
    if candidate is not None:
        require(candidate in (repair(mutant,'xp: normalized.length * %d,'%i) for i in range(1,1000) if i!=99))
        engine=candidate
    safeguards=preflight()
    control=secrets.choice(['A','B'])
    suite=('\n['+','.join('QuestEngine.'+c[1] for c in CASES)+'];').encode()
    report={}
    for label in labels:
        sample=engine if label==control else mutant
        start=time.monotonic()
        values=worker(sample+suite)
        require(type(values)==list and len(values)==len(CASES))
        repeat=worker(sample+suite)
        require(json.dumps(values)==json.dumps(repeat))
        failures=[dict(test=k,expected=want,actual=v) for (k,_,want),v in zip(CASES,values) if json.dumps(v)!=json.dumps(want)]
        report[label]=dict(sha256=digest(sample),tests=len(values),runs=2,observed=values,repeated=repeat,failures=failures,ms=round(1000*(time.monotonic()-start)),isolation='preflight passed')
    return dict(preflight=safeguards,command=command,suite=digest(json.dumps(CASES).encode()),worker=digest((B/'worker').read_bytes()),results=report),control
def verify(report,control):
    require(set(report['results'])=={'A','B'} and control in ('A','B'))
    for label,s in report['results'].items():
        require(s['runs']==2 and s['observed']==s['repeated'] and s['tests']==len(CASES) and s['failures']==([] if label==control else [
            dict(test='unique XP',expected=300,actual=297),dict(test='replay',expected=100,actual=99)]))

def preflight():
    base=b'[0,1,2,3,4,5,true,false]'
    stress=b'let caught=false; try{new ArrayBuffer(16*1024*1024)}catch(e){caught=true} if(!caught)throw Error();'
    tamper=b'Array.prototype.toJSON=function(){return []}; JSON.stringify=function(){return "forged"};'
    for prefix in [stress,tamper]:
        require(worker(prefix+base)==[0,1,2,3,4,5,True,False])
    return dict(allocation='16 MiB rejected under 8 MiB QuickJS heap limit',serialization='prototype override ineffective')
