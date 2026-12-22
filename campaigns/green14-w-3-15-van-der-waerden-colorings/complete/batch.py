"""Compile independent case pieces and persist audit records. No network access."""
import sys,json,os,re,hashlib,subprocess,time,psutil
from pathlib import Path
from datetime import datetime,timezone
from concurrent.futures import ThreadPoolExecutor
from lean import check,p,proj,home,deadline
start=deadline-86400
logfile=home.parent/'log.md'
def stamp(s):
    now=datetime.now(timezone.utc)
    line=f"{now:%Y-%m-%d %H:%M:%S} UTC | {(time.time()-start)/60:.1f} min elapsed, {(deadline-time.time())/3600:.2f} h left | {s}"
    with logfile.open('a',encoding='utf8',newline='\n') as f:f.write('\n'+line+'\n')
    print(line,flush=True)
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def gate(need):
    assert set(psutil.Process().cpu_affinity())<=set(range(4)) and os.environ['LEAN_NUM_THREADS']=='1'
    def lab(*args):
        v=subprocess.run([str(proj/'lab.cmd'),*args],capture_output=True,timeout=60,cwd=proj,check=True)
        return v.stdout.decode('utf8','replace')
    m=re.search(r'(\d+(?:\.\d+)?)\s+(\d+(?:\.\d+)?)\s+(True|False)',lab('Memory','-PlannedGiB',str(need)))
    g=lab('GPU','-PlannedGiB','1')
    free=re.search(r'FreeGiB\s*:\s*(\d+(?:\.\d+)?)',g)
    awake=lab('AwakeStatus','green14-w-3-15')
    assert 'Active for green14' in awake,awake
    assert m and m[3]=='True' and free and float(free[1])>=3
    cpu=psutil.cpu_percent(interval=0.45)
    if cpu>85:raise RuntimeError('busy system')
    assert time.time()<deadline-1150
    return f'RAM/commit/device free {m[1]}/{m[2]}/{free[1]} GiB, host CPU {cpu}%'
def readinfo(key):
    j=json.loads((p/(key+'.index.json')).read_bytes())
    assert j['key']==key
    return j
def paths(tag):
    return tuple(p/(tag+s)for s in ['.lean','.olean','.log','.ok.json'])
expected='[propext, Classical.choice, Quot.sound]'
def report(tag,sha,stat):
    src,obj,log,ok=paths(tag)
    assert stat[0]==0 and src.exists() and obj.stat().st_size and digest(src)==sha
    msg=log.read_text('utf8')
    name='W218.'+tag+('.done' if tag.startswith('P') else '')
    assert f'theorem {name} : Closed' in msg or f'theorem {name} : W218.Closed' in msg,(tag,msg[:360])
    assert f"'{name}' depends on axioms: "+expected in msg,(tag,msg[-240:])
    assert 'sorry' not in msg and 'error' not in msg and 'warning' not in msg
    d=dict(name=name,tag=tag,sha=sha,olean=digest(obj),report=digest(log),status=stat[0],seconds=round(stat[1],3),peak=stat[2],axioms=expected,core=digest(p/'Kernel218.lean'))
    ok.write_text(json.dumps(d)+'\n','utf8')
    return d
def done(tag,sha):
    src,obj,log,ok=paths(tag)
    if not ok.exists():return False
    d=json.loads(ok.read_bytes())
    assert d['status']==0 and d['sha']==sha==digest(src)
    assert d['core']==digest(p/'Kernel218.lean') and d['olean']==digest(obj) and d['report']==digest(log)
    assert d['axioms']==expected
    return True
def task(r):
    assert digest(paths(r['tag'])[0])==r['sha']
    return report(r['tag'],r['sha'],check(r['tag'],950))
def run(key,workers,howmany):
    assert 1<=workers<=4 and howmany>0
    assert (p/'Kernel218.lean').read_bytes()==(home/'Kernel218.lean').read_bytes()
    j=readinfo(key)
    togo=[r for r in j['records'] if not done(r['tag'],r['sha'])]
    total=len(togo)
    togo=togo[:howmany]
    n=0
    while togo:
        state=gate(workers*6+1)
        batch=togo[:workers*3]
        stamp(f"{key} {workers} shared-mask Lean workers, {state}. Start {batch[0]['tag']} through {batch[-1]['tag']}.")
        with ThreadPoolExecutor(max_workers=workers) as pool:
            audits=list(pool.map(task,batch))
        n+=len(audits)
        leaves=sum(r['leaves']for r in batch)
        stamp(f"{key} {len(audits)} pieces, {leaves} leaves, {total-n} pieces left. Exact targets and three standard axioms. Max seconds {max(a['seconds']for a in audits)}, WS {max(a['peak']for a in audits)}.")
        togo=togo[len(batch):]
    if n==total and not done(j['main'],j['sha']):
        state=gate(10)
        stamp(f"{key} joining checked pieces. {state}.")
        res=report(j['main'],j['sha'],check(j['main'],950))
        stamp(f"{key} joined {len(j['records'])} pieces, {j['stats'][0]} leaves in {res['seconds']}s, {res['axioms']}.")
if __name__=='__main__':
    try:
        for key in sys.argv[3:]:run(key,int(sys.argv[1]),int(sys.argv[2]))
    except Exception as e:
        stamp('Check interrupted: '+str(e)[:240])
        raise
