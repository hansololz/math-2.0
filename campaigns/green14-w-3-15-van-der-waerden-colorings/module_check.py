"""Local test of the proof import using an interface with the exact parent definition.

Run under lake env from the local Mathlib checkout. This never contacts upstream.
"""
import os, subprocess, sys, time, psutil, hashlib, shutil, json
from generate import home, temp, inputs
from audit import stage

def run(path, args, log):
    cmd=[shutil.which("lean"),*args]
    t=time.monotonic()
    with log.open('wb') as f:
        proc=psutil.Popen(cmd,cwd=path,stdout=f,stderr=subprocess.STDOUT)
        peak=0
        while proc.poll() is None:
            try:
                peak=max(peak,proc.memory_info().peak_wset)
                proc.wait(timeout=4)
            except psutil.TimeoutExpired:pass
            except psutil.NoSuchProcess:break
            if time.monotonic()-t>1800:
                proc.kill()
                proc.wait()
                raise TimeoutError(log)
    print(log.name,proc.wait(),round(time.monotonic()-t,2),'seconds, peak WS',peak,flush=True)
    if proc.returncode:
        print('\n'.join(x[:170] for x in log.read_text('utf8').splitlines() if 'error' in x)[:1100])
        sys.exit(proc.returncode)

def check(i,root,work=temp):
    path=work/f'module{i}'
    path.mkdir(exist_ok=True)
    os.environ["LEAN_PATH"]=str(path)+os.pathsep+os.environ.get("LEAN_PATH","")
    os.environ["LEAN_NUM_THREADS"]="1"
    assert len(psutil.Process().cpu_affinity())<=4
    assert psutil.virtual_memory().available>18*(1<<30)
    j,ns,h,body,*_=inputs(i)
    stem=j['module'].replace('.','/')
    (path/'OMAReductions').mkdir(exist_ok=True)
    interface=f'import Mathlib\n\nnamespace {ns}\n\ndef {h} : Prop :=\n  {body}\n\nend {ns}\n'
    if i>=100:
        group=home/'groups'/str(i//10)
        parent=json.loads((group/'parent.json').read_text('utf8'))
        upper=parent['module'].replace('.','/')
        parentns='OMA.'+parent['module'].split('.')[1]
        ph='H'+str(parent['k'])
        upperdef=f"import Mathlib\n\nnamespace {parentns}\n\ndef {ph} : Prop :=\n  {parent['statement']}\n\nend {parentns}\n"
        (path/(upper+'.lean')).write_text(upperdef,encoding='utf8',newline='\n')
        run(path,['-o',upper+'.olean',upper+'.lean'],path/'upper.log')
        reduction=(group/'reductions'/(j['reduction']+'.lean')).read_bytes()
        print('reduction',hashlib.sha256(reduction).hexdigest(),flush=True)
        assert reduction.startswith(('import '+parent['module']+'\n').encode())
        interface=reduction.decode('utf8')
        if root==home:root=group
    (path/(stem+'.lean')).write_text(interface,encoding='utf8',newline='\n')
    if i>=100:assert (path/(stem+'.lean')).read_bytes()==reduction
    proof=(root/j['proofFile']).read_bytes()
    assert len(proof)<=524288 and proof.startswith(('import '+j['module']+'\n').encode())
    print(j['id'],hashlib.sha256(proof).hexdigest(),flush=True)
    reports=f'\n#print {ns}.{h}\n#print OMA.solution\n#print axioms OMA.solution\n'
    if i>=100:
        reports+=f'\n#print {parentns}.{ph}\n#check {ns}.main\n#print axioms {ns}.main\n'
    (path/'Trial.lean').write_bytes(proof+reports.encode())
    run(path,['-o',stem+'.olean',stem+'.lean'],path/'interface.log')
    if i>=100:
        test=f"import {j['module']}\n#check {ns}.{h}\n#check {ns}.main\n#print axioms {ns}.main\n"
        (path/'Inspect.lean').write_text(test,encoding='utf8')
        run(path,['Inspect.lean'],path/'inspect.log')
    run(path,['Trial.lean'],path/'trial.log')
    text=(path/'trial.log').read_text('utf8')
    assert 'theorem OMA.solution : '+ns+'.'+h+' :=' in text
    assert "'OMA.solution' depends on axioms: [propext, Classical.choice, Quot.sound]" in text
    print(text[text.index('def '+ns+'.'+h):],flush=True)

if __name__=='__main__':
    variant=sys.argv[2] if len(sys.argv)>2 else 'home'
    if variant in ('home','small'):
        check(int(sys.argv[1]),temp/'small' if variant=='small' else home)
    else:
        assert variant.isalnum()
        check(int(sys.argv[1]),temp/variant,temp/variant)
