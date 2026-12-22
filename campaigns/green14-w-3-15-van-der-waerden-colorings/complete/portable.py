"""Assemble and independently test the compact split-only archive."""
import csv,hashlib,io,json,os,sys,time,zipfile
from pathlib import Path
import reconstruct
from batch import gate,stamp,home,p as work,deadline
from verify_sources import load,sha,validate_log
from distribute import csvbytes,labels
from datetime import datetime,timezone

main=work.parent/'bundles'/'Green14-independent-218.zip'
thin=main.with_name('Green14-splits-218.zip')
readback=work/'archive-test'
portable=readback/'small'
restored=readback/'restored'
full=readback/'direct'
guide="""# Restoring this proof

This compact distribution records one byte for each choice of a split.
The Python code recomputes the forced moves and the rows giving contradictions.
No compiled interfaces or external solver are needed to expand it. The full
source manifest checks the restored modules byte for byte. A proof verdict
requires checking those Lean files, as described in README.md.

Use an existing Python 3.11 or later. From the extracted directory run

~~~text
python reconstruct.py ../restored
python ../restored/verify_sources.py
~~~

Use an empty destination name that does not yet exist. The restore takes
time and writes about 1.5 GB of sources. The second command checks file
integrity. See README.md for the separate full Lean build. A standard Lean
4.36.0 installation with matching Mathlib suffices for the Lean build.
The code never uploads, installs, or fetches anything.

The standalone lower.py also checks the coloring on 217 positions and its
reflection by elementary enumeration. This test does not assume a choice
of tree hints.
"""

def file_hash(f):
    with f.open('rb')as handle:return hashlib.file_digest(handle,'sha256').hexdigest()

def unpack(path,folder):
    assert not folder.exists()
    folder.mkdir(parents=True)
    with zipfile.ZipFile(path)as z:
        names=z.namelist()
        assert len(names)==len(set(names))
        assert all(n.isascii() and n.isalnum() or n.isascii() and n.replace('.','').replace('_','').isalnum() for n in names)
        for name in names:
            assert '..' not in name and name not in ('.','..')
            assert (folder/name).resolve().parent==folder.resolve()
            with (folder/name).open('xb')as handle:
                handle.write(z.read(name))

def build():
    assert main.is_file() and not thin.exists()
    state=gate(3)
    stamp('Test complete source archive and produce compact archive. '+state)
    if not full.exists():unpack(main,full)
    rows=load(full)
    assert len(rows)==976
    seeds=[]
    part=work/'compact.part'
    with zipfile.ZipFile(part,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=5)as z:
        for name in list(s+'.lean' for s in reconstruct.FIXED)+['sources.tsv','cases.tsv','README.md','NOTICE','LICENSE','verify_sources.py']:
            z.writestr(name,(full/name).read_bytes())
        for f in ['reconstruct.py','lower.py']:
            z.writestr(f,(home/f).read_bytes())
        z.writestr('RESTORE.md',guide.encode('utf8'))
        for key in labels:
            meta=json.loads((work/(key+'.index.json')).read_bytes())
            data=(work/(key+'.bin')).read_bytes()
            assert sha(data)==meta['input']
            splits=data.translate(None,b'\xfe\xff')
            assert len(splits)+1==meta['stats'][0] and max(splits)<218
            z.writestr(key+'.splits',splits)
            seeds.append([key,' '.join(map(str,meta['red'])),' '.join(map(str,meta['blue'])),
                          len(splits)+1,len(data),meta['stats'][2],len(meta['records']),sha(splits)])
        z.writestr('seeds.tsv',csvbytes(['case','red','blue','leaves','nodes','depth','pieces','SHA256'],seeds))
    unpack(part,portable)
    assert len(list(portable.iterdir()))==5+6+3+19+1
    part.rename(thin)
    stamp(f'Direct distribution audit OK. Compact archive {thin.name} {thin.stat().st_size} bytes SHA256 {file_hash(thin)}. Independent all-case restore pending.')

def trial():
    import json
    assert thin.is_file()
    assert (portable/'reconstruct.py').read_bytes()==(home/'reconstruct.py').read_bytes()
    cases=reconstruct.rows(portable/'seeds.tsv')
    verified=reconstruct.rows(portable/'sources.tsv')
    assert len(cases)==19 and len(verified)==976
    assert (portable/'sources.tsv').read_bytes()==(full/'sources.tsv').read_bytes()
    index={r['module']:r for r in verified}
    restored.mkdir(exist_ok=True)
    def save(mod,text):
        row=index[mod]
        assert int(row['bytes'])==len(text) and row['SHA256']==sha(text),mod
        assert (full/(mod+'.lean')).read_bytes()==text,mod
        f=restored/(mod+'.lean')
        if f.exists():assert f.read_bytes()==text
        else:f.write_bytes(text)
    for mod in reconstruct.FIXED:
        save(mod,(portable/(mod+'.lean')).read_bytes())
    total=0
    for r in sorted(cases,key=lambda a:int(a['nodes'])):
        key=r['case']
        ok=readback/(key+'.restore.json')
        if ok.exists():
            v=json.loads(ok.read_bytes())
            assert v['seed']==r and v['reconstructor']==file_hash(home/'reconstruct.py')
            total+=v['leaves']
            continue
        t=time.monotonic()
        state=gate(3)
        assert deadline-time.time()>2400
        stamp(f'Replay {key} in Python only. {r["nodes"]} nodes. {state}.')
        leaves=reconstruct.one_case(portable,r,save)
        elapsed=time.monotonic()-t
        total+=leaves
        v=dict(seed=r,leaves=leaves,reconstructor=file_hash(home/'reconstruct.py'),seconds=elapsed)
        ok.write_text(json.dumps(v,sort_keys=True)+'\n','utf8')
        stamp(f'Confirmed restore {key}, {leaves} leaves, {total} cumulative. {elapsed:.1f}s.')
    assert total==64111252
    for name in ('sources.tsv','cases.tsv','verify_sources.py','NOTICE','LICENSE','README.md'):
        (restored/name).write_bytes((portable/name).read_bytes())
    assert load(restored)==verified
    stamp('All 976 modules exactly identical, including 64,111,252 terminal contradictions independently recovered.')

if __name__=='__main__':
    assert __debug__
    try:
        if not thin.exists():build()
        if '--trial' in sys.argv:trial()
    except Exception as e:
        stamp('Archive or restore tool interruption '+str(e)[:210])
        raise
