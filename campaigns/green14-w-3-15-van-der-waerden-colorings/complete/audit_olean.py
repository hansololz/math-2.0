"""Match module replay records to the two Lean source releases and original logs."""
import csv,hashlib,json,shutil,sys
from pathlib import Path
from batch import gate,stamp,digest,home,p
from check_olean import filecheck
from distribute import csvbytes
from verify_sources import validate_log as verify_a
from verify217 import validate_log as verify_b
def rows(f):return list(csv.DictReader(f.read_text('utf8').splitlines(),delimiter='\t'))
def inspect(final=False):
    stamp('Checking module replay evidence. '+gate(3))
    tool='replayFromImports'
    reports=p/'replay'/tool
    lean_dir=Path.home()/'.elan'/'toolchains'/'leanprover--lean4---v4.36.0'
    pins=[lean_dir/'bin/lean.exe',home/'ReplayOne.lean',lean_dir/'lib/lean/LeanChecker.olean']
    rev=':'.join(map(digest,pins))
    seen={}
    order={}
    cases={}
    for part,table,total in [('218','sources.tsv',976),('217','sources217.tsv',1051)]:
        keys=rows(home/table)
        assert len(keys)==total
        for i,r in enumerate(keys):
            m=r['module']
            if m in seen:assert r==seen[m] and m in ('Kernel218','Connect218')
            else:seen[m]=r
            order.setdefault(m,[]).append(part+'#'+str(i))
        cases[part]=[r['module']for r in keys]
    assert len(seen)==2025
    drawn={q.stem for q in reports.glob('*.json')}
    assert drawn<=set(seen)
    if final:assert drawn==set(seen)
    release=[]
    for name,r in seen.items():
        if name not in drawn:continue
        d=json.loads((reports/(name+'.json')).read_bytes())
        src=r['SHA256']
        assert d['source']==src and d['name']==name and d['exe']==rev
        assert d['tool']==tool and d['status']==0
        out=reports/(name+'.txt')
        assert d['output']==digest(out)
        assert out.read_text('utf8').strip()=='replaying '+name
        if final:
            assert d['olean']==filecheck(name,src)
            log=p/(name+'.log')
            assert (p/(name+'.lean')).stat().st_size==int(r['bytes'])
            ok=p/(name+'.ok.json')
            if ok.is_file():
                meta=json.loads(ok.read_bytes())
                assert meta['sha']==src and meta.get('log',meta.get('report'))==digest(log)
            else:
                assert (home/(name+'.lean')).read_bytes()==(p/(name+'.lean')).read_bytes()
            validator=verify_a if name in cases['218'] else verify_b
            validator(name,r['reports'],log.read_text('utf8'))
            release.append([name,','.join(order[name]),src,d['olean'],digest(log),d['output'],d['seconds'],d['peak']])
    count={k:len(set(v)&drawn)for k,v in cases.items()}
    stamp(f'Serialized module replays {len(drawn)}/2025, {count}. Final object hashes and original proof reports checked={final}.')
    if final:
        assert count=={'218':976,'217':1051}
        path=home/'replay.tsv'
        data=csvbytes(['Module','Source table and zero-based row','Source SHA-256','Object SHA-256','Compiler log SHA-256','Replay log SHA-256','Wall seconds','Peak bytes'],release)
        if path.exists():assert path.read_bytes()==data
        else:path.write_bytes(data)
        stamp('Object ledger '+digest(path)+'. Engine, driver and LeanChecker SHA-256 '+rev)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run with assertions')
    try:inspect(sys.argv[1:]==['--final'])
    except Exception as e:
        stamp('Object audit tool interruption '+type(e).__name__+' '+str(e)[:160])
        raise
