"""Small, bounded Lean runner, called under lake env from .local/mathlib."""
import os,sys,shutil,time,subprocess
from pathlib import Path
from datetime import datetime,timezone
import psutil
home=Path(__file__).resolve().parent
p=home.parents[2]/'.local'/'lts21'/'full24'
p.mkdir(exist_ok=True)
proj=home.parents[2]
deadline=datetime(2026,12,23,5,48,44,tzinfo=timezone.utc).timestamp()
os.environ["LEAN_PATH"]=str(p)+os.pathsep+os.environ.get('LEAN_PATH','')
os.environ['LEAN_NUM_THREADS']='1'
lean=shutil.which('lean')
def check(target,limit=1200,emit=True):
    assert set(psutil.Process().cpu_affinity())<=set(range(4))
    assert psutil.virtual_memory().available>17*2**30
    span=min(limit,deadline-time.time()-90)
    assert span>20
    t=time.monotonic()
    log=p/(target+'.log')
    cmd=[lean,'-j1','-DautoImplicit=false',target+'.lean']
    if emit:cmd+=['-o',target+'.olean']
    with log.open('wb') as out:
        proc=psutil.Popen(cmd,cwd=p,stdout=out,stderr=subprocess.STDOUT)
        peak=0
        try:
            while proc.poll() is None:
                try:
                    mem=proc.memory_info()
                    peak=max(peak,mem.peak_wset)
                    if peak>10*2**30 or time.monotonic()-t>span:
                        raise TimeoutError(str(target))
                    proc.wait(timeout=2)
                except psutil.NoSuchProcess:break
                except psutil.TimeoutExpired:pass
        finally:
            if proc.poll() is None:proc.kill()
            status=proc.wait()
    sec=time.monotonic()-t
    print(target,'exit',status,'peak',peak,'time',round(sec,2),flush=True)
    msg=log.read_text('utf8')
    if status:print('\n'.join(line[:180] for line in msg.splitlines() if 'error' in line or 'failed' in line)[:1300],flush=True)
    return status,sec,peak
if __name__=='__main__':
    for k in sys.argv[1:]:
        status,sec,peak=check(k)
        if status:sys.exit(status)
