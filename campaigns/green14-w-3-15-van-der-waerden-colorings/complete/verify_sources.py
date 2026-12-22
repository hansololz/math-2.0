"""Audit the W(3,15) proof-source distribution with the Python standard library.
By default, validate the manifest only. --compile checks the modules in order.
Run under lake env in an existing Lean and Mathlib project. One Lean process at
a time, no package installation or network access. Use a fresh output folder.
"""
import argparse
import csv
import hashlib
import os
import re
import shutil
import subprocess
from pathlib import Path

def sha(data):
    return hashlib.sha256(data).hexdigest()

def load(root):
    """Require exactly the listed Lean files with unique names and backwards imports."""
    with (root/'sources.tsv').open('r',encoding='utf8',newline='') as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    assert rows and rows[0]['module']=='Kernel218' and rows[-1]['module']=='GreenFourteen'
    assert len(rows)>19
    seen=set()
    for r in rows:
        mod=r['module']
        assert re.fullmatch('[A-Za-z][A-Za-z0-9]+',mod),mod
        assert mod not in seen
        f=root/(mod+'.lean')
        data=f.read_bytes()
        assert len(data)==int(r['bytes']) and sha(data)==r['SHA256'],mod
        text=data.decode('utf8')
        deps=re.findall(r'(?m)^import (\S+)$',text)
        assert deps and set(deps)<=seen|{'Init','Mathlib'},mod
        assert not re.search(r'\b(?:sorry|admit|axiom|native_decide|unsafe|run_cmd|elab|macro)\b',text),mod
        assert all('#print axioms '+name in text for name in r['reports'].split(',')),mod
        if mod=='GreenFourteen':
            assert 'theorem W_3_15 : W 3 15 = 218 :=' in text
            assert r['reports']=='W_3_15'
        seen.add(mod)
    assert {f.stem for f in root.glob('*.lean')}==seen
    return rows

def validate_log(mod,reports,log):
    assert 'declaration uses' not in log and 'error:' not in log
    for r in reports.split(','):
        name={'Kernel218':'W218.','Controls218':'W218.Tests.',
              'Cover218':'W218.','Connect218':'W218.','GreenFourteen':'Green14.'}.get(mod)
        if name is None:name='W218.'+(mod+'.' if mod.startswith('P') else '')
        key=r if r.startswith('W218.') else name+r
        out=re.findall(r"^'"+re.escape(key)+r"' depends on axioms: \[([^\]]+)\]",log,re.M)
        assert len(out)==1 and set(out[0].split(', '))<={'propext','Classical.choice','Quot.sound'},key
        if mod!='Controls218':
            assert 'theorem '+key+' :' in log,key
    if mod=='GreenFourteen':
        assert re.search(r'theorem Green14\.W_3_15 : (?:Green14\.)?W 3 15 = 218 :=',log)

def compile_all(root,rows,out):
    lean=shutil.which('lean')
    if not lean:raise RuntimeError('Start in the environment of an existing Mathlib project.')
    assert not out.exists(), 'Use a fresh folder to prevent stale build artifacts.'
    out.mkdir(parents=True)
    env=os.environ.copy()
    env['LEAN_PATH']=str(out)+os.pathsep+env.get('LEAN_PATH','')
    env['LEAN_NUM_THREADS']='1'
    print(subprocess.check_output([lean,'--version'],env=env,text=True).strip(),flush=True)
    for i,r in enumerate(rows):
        mod=r['module']
        data=(root/(mod+'.lean')).read_bytes()
        assert sha(data)==r['SHA256']
        (out/(mod+'.lean')).write_bytes(data)
        log=out/(mod+'.log')
        print(i+1,len(rows),mod,flush=True)
        with log.open('wb') as f:
            status=subprocess.run([lean,'-j1','-DautoImplicit=false',mod+'.lean','-o',mod+'.olean'],
                                  cwd=out,stdout=f,stderr=subprocess.STDOUT,env=env,timeout=1800)
        if status.returncode:raise RuntimeError('Lean failed. Inspect '+str(log))
        validate_log(mod,r['reports'],log.read_text('utf8'))
    print(log.read_text('utf8'))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Do not disable assertion checks.')
    parser=argparse.ArgumentParser()
    parser.add_argument('--compile',type=Path,metavar='NEW_BUILD_DIRECTORY')
    args=parser.parse_args()
    root=Path(__file__).resolve().parent
    rows=load(root)
    print(len(rows),'source files match the local manifest. No compiler verdict from this step.')
    if args.compile:compile_all(root,rows,args.compile.resolve())
