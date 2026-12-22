"""Process a bounded list of untouched leaves under lake env on Windows.
A single scheduler owns all active Lean workers. Each has its own output.
The Windows affinity mask is shared by the scheduler and its descendants.
This uses no network and does not submit or change the public repository.
"""
import sys,os,re,psutil,subprocess,time,math
from datetime import datetime,timezone
from forest_check import tasks,home,temp,inputs,sha

project=home.parents[1]
gib=1<<30

def report(k):
    return home/'groups'/str(k//10)/'checks'/f'{k}.txt'

def left():
    return float(os.environ['FOREST_STOP'])-time.time()

def available(extra):
    proc=subprocess.run([str(project/'lab.cmd'),'Memory','-PlannedGiB',str(extra)],
        cwd=project,capture_output=True,timeout=45)
    m=re.search(rb'(\d+(?:\.\d+)?)\s+(\d+(?:\.\d+)?)\s+(True|False)',proc.stdout)
    assert proc.returncode==0 and m,proc.stdout[-300:]
    gpu=subprocess.run([str(project/'lab.cmd'),'GPU','-PlannedGiB','1'],
        cwd=project,capture_output=True,timeout=45)
    g=re.search(rb'FreeGiB\s*:\s*(\d+(?:\.\d+)?)',gpu.stdout)
    assert gpu.returncode==0 and g,gpu.stdout[-300:]
    ram,commit,device=float(m[1]),float(m[2]),float(g[1])
    return m[3]==b'True' and device>=3, (ram,commit,device)

def log(s):
    dt=datetime.now(timezone.utc)
    minutes=math.floor((36*3600-left())/60)
    msg=f"\n{dt:%Y-%m-%d %H:%M:%S} UTC | {minutes} min elapsed, {max(0,left()/3600):.2f} h left. {s}\n"
    with (home/'log.md').open('a',encoding='utf8',newline='\n') as f:f.write(msg)
    print(msg.strip(),flush=True)

def run(i,limit,keys):
    assert 1<=limit<=4 and left()>2100
    assert set(psutil.Process().cpu_affinity())<=set(range(4))
    assert os.environ['LEAN_NUM_THREADS']=='1'
    cases=tasks(i)
    assert keys and len(keys)==len(set(keys))
    assert all(cases[k][1]>0 and not report(k).exists() for k in keys)
    root=temp/f'forest{i}'
    assert (root/'index.json').exists()
    active={}
    failures=[]
    def finalize(k):
        proc,out=active.pop(k)
        status=proc.wait()
        out.close()
        file=root/f'worker{k}.txt'
        if status or not report(k).exists():
            failures.append(k)
            text=file.read_text('utf8',errors='replace')
            log(f"Local check of {k} failed, exit {status}. Inspect {file.relative_to(project)}. No refutation. Last lines {text[-245:].strip()}")
            return
        j=inputs(k)[0]
        b=(home/'groups'/str(k//10)/j['proofFile']).read_bytes()
        record=report(k).read_text('utf8')
        assert 'SHA-256 '+sha(b) in record
        line=next(x for x in file.read_text('utf8').splitlines() if x.startswith('PASS '))
        log(f'forest_check.py prove {i} {k} verified exact local type and three standard axioms. Replay {cases[k][1]} leaves. Case, bytes, seconds, peak WS bytes and hash prefix {line}.')
    try:
        while keys or active:
            for k in list(active):
                if active[k][0].poll() is not None:finalize(k)
            if keys and len(active)<limit and left()>2200:
                # Budget 11 GiB commit per Lean trial including Windows mappings.
                # Reservations for running jobs count only the portion still unused.
                outstanding=11.
                for k,(proc,out) in active.items():
                    try:
                        used=sum(q.memory_info().private for q in proc.children(recursive=True) if q.name()=='lean.exe')/gib
                    except (psutil.AccessDenied,psutil.NoSuchProcess):used=0
                    outstanding+=max(0.,11-used)
                extra=math.ceil(outstanding)
                ok,stats=available(extra)
                load=psutil.cpu_percent(interval=0.75)
                if ok and load<68:
                    k=keys.pop(0)
                    log(f'Start {i}/{k}. Host RAM, commit and GPU free GiB {stats}. Planned additional host GiB {extra}. CPU load {load}%, shared mask 15. {len(active)+1} workers.')
                    out=(root/f'worker{k}.txt').open('wb')
                    cmd=[sys.executable,'-u',str(home/'forest_check.py'),'prove',str(i),str(k)]
                    active[k]=(psutil.Popen(cmd,stdout=out,stderr=subprocess.STDOUT),out)
                    continue
                if not active:
                    log(f'Host or device busy {stats}, load {load}. Deferred {keys}.')
                    break
            if not active:break
            psutil.wait_procs([proc for proc,_ in active.values()],timeout=35)
    finally:
        for k in list(active):finalize(k)
    log(f'Batch {i} complete. Failed checks {failures}. Deferred cases {keys}.')
    if failures or keys:sys.exit(1)

if __name__=='__main__':
    run(int(sys.argv[1]),int(sys.argv[2]),list(map(int,sys.argv[3:])))
