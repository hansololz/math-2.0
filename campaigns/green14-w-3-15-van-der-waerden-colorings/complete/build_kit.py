"""Produce a tiny, data-free standalone source distribution for both proofs.
No installation, Git operations or uploads. Source generation is a distinct
local test using the extracted code and the existing compiler.
"""
from batch import stamp,gate,digest,deadline,home,p as work
import os,sys,time,json,zipfile,hashlib,subprocess,re,shutil
from pathlib import Path
from regenerate import plain
from reconstruct import FIXED as fixed_a
from reconstruct217 import FIXED as fixed_b

out=work/'rebuild-test'
kit=out/'kit'
bundle=work.parent/'bundles'/'Green14-rebuild.zip'
def files():
    listed=['REBUILD.md','search.c','upstream/NOTICE','upstream/LICENSE']
    listed+=['complete/'+x for x in ['Guide217.md',
                  'Endpoints.md','prefix217.c','annotate.c','reconstruct.py','reconstruct217.py',
                  'render217.py','verify_sources.py','verify217.py','regenerate.py','lower.py',
                  'sources.tsv','sources217.tsv','cases.tsv','cases217.tsv','seeds218.tsv']]
    for name in sorted(set(fixed_a+fixed_b+('PublicSteps','RootReduction','ViaReduction'))):
        listed.append('complete/'+name+'.lean')
        if name!='Catalogue217':listed.append('complete/'+name+'.report.txt')
    data={('README.md' if rel=='REBUILD.md'else rel):plain(home.parent/rel)for rel in listed}
    assert len(data)==len(listed)
    for path,b in data.items():
        if not path.endswith('.md'):continue
        for target in re.findall(r'\]\(([^)]+)\)',b.decode('utf8')):
            if target.startswith('https:'):continue
            assert (Path(path).parent/target).as_posix()in data,(path,target)
    return data
def build():
    state=gate(2)
    data=files()
    if not bundle.exists():
        with zipfile.ZipFile(bundle,'x')as z:
            for k,v in sorted(data.items()):
                z.writestr(zipfile.ZipInfo(k),v,compress_type=zipfile.ZIP_DEFLATED,compresslevel=8)
    with zipfile.ZipFile(bundle)as z:
        assert sorted(z.namelist())==sorted(data)
        for k in z.namelist():
            b=z.read(k)
            assert b==data[k]
            f=kit/k
            assert f.resolve().is_relative_to(kit.resolve())
            f.parent.mkdir(parents=True,exist_ok=True)
            if f.exists():assert f.read_bytes()==b
            else:f.write_bytes(b)
    stamp(f'Regeneration kit readback {bundle.stat().st_size} bytes, {len(data)} source/credit files, SHA-256 {digest(bundle)}. '+state)
def run(n):
    assert n in (217,218)
    tools=Path.home()/'.elan'/'toolchains'/'leanprover--lean4---v4.36.0'/'bin'
    folder=out/str(n)
    folder.mkdir(exist_ok=True)
    assert all((kit/name).read_bytes()==v for name,v in files().items())
    # Import the actual extracted generator and renderers only in the child.
    driver="""import sys,os,time,pathlib
sys.path.insert(0,str(pathlib.Path.cwd()/'complete'))
import regenerate as lib
import reconstruct,reconstruct217,render217,verify217,verify_sources
assert all(pathlib.Path(q.__file__).resolve().parent==pathlib.Path.cwd()/'complete'for q in (lib,reconstruct,reconstruct217,render217,verify217,verify_sources))
sys.path.append(sys.argv[1])
from batch import stamp,gate,deadline
n=int(sys.argv[2])
folder=pathlib.Path(sys.argv[3])
cc=pathlib.Path(sys.argv[4])
stamp(f'Fresh build from tiny package for {n}. '+gate(3))
obj=folder/('compiler-'+str(os.getpid()))
obj.mkdir()
dll=lib.build(n,obj,cc)
def before(n,r):
    assert time.time()<deadline-1400
    stamp(f'Regenerate {n}, '+r['case']+' with one native worker. '+gate(3))
def after(n,r,s):
    stamp(f'Compiled search {n} '+r['case']+' produced '+r['pieces']+f' pieces and its join. All split and module digests identical, {s}s.')
lib.restore(n,dll,folder/'sources',before,after)
"""
    start=time.monotonic()
    subprocess.run([sys.executable,'-B','-c',driver,str(home),str(n),str(folder),str(tools)],
                   check=True,cwd=kit,timeout=min(6200,deadline-time.time()-100))
    lean=list((folder/'sources').glob('*.lean'))
    assert len(lean)==(976 if n==218 else 1051)
    assert all(f.read_bytes()==(work/f.name).read_bytes()for f in lean)
    record=dict(zip=digest(bundle),count=len(lean),bytes=sum(f.stat().st_size for f in lean),
                seconds=round(time.monotonic()-start,2))
    (folder/'verified.json').write_text(json.dumps(record,sort_keys=True)+'\n','utf8')
    stamp('Kit end-to-end source reproduction '+str(n)+' passed, all generated Lean files compared directly. '+str(record))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run with assertions.')
    try:
        build()
        for n in sys.argv[1:]:run(int(n))
    except Exception as exc:
        stamp('Local regeneration kit interruption '+type(exc).__name__+' '+str(exc)[:166])
        raise
