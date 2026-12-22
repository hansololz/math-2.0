"""Read exported proof names, declarations and axiom lists. Run only on local exports."""
from batch import stamp,gate,digest,p,home
from pathlib import Path
import json,hashlib,sys
def evidence(txt,keys):
    names={0:''}
    ax=set()
    targets=set(keys)
    proofs=0
    h=hashlib.sha256()
    with txt.open('rb')as f:
        head=f.readline()
        h.update(head)
        meta=json.loads(head)['meta']
        assert meta['lean']['version']=='4.36.0'
        for line in f:
            h.update(line)
            if line.startswith(b'{"in":'):
                d=json.loads(line)
                if 'str'in d:
                    rec=d['str']
                    a=rec['str']
                else:
                    rec=d['num']
                    a=str(rec['i'])
                before=names[rec['pre']]
                assert d['in']not in names
                names[d['in']]=(before+'.' if before else '')+a
            elif line.startswith(b'{"axiom":'):
                a=json.loads(line)['axiom']
                assert not a['isUnsafe']
                ax.add(names[a['name']])
            elif line.startswith(b'{"thm":'):
                d=json.loads(line)['thm']
                targets.discard(names[d['name']])
                proofs+=1
    assert not targets,targets
    assert ax<={'propext','Classical.choice','Quot.sound'},ax
    return dict(meta=meta,sha=h.hexdigest(),proofs=proofs,axioms=sorted(ax))
def audit(mod):
    out=p/'exports'
    report=json.loads((out/(mod+'.accepted.json')).read_bytes())
    d=evidence(out/(mod+'.ndjson'),report['keys'])
    assert d['sha']==report['sha']and report['meta']==d['meta']
    assert report['output']=='Lean default kernel accepts the solution'
    assert report['check']['status']==report['export']['status']==0
    assert report['hashes'][mod+'.olean']==digest(p/(mod+'.olean'))
    assert report['hashes'][mod+'.lean']==digest(p/(mod+'.lean'))
    print(mod,d['proofs'],d['axioms'],flush=True)
    return d
if __name__=='__main__':
    assert __debug__
    for mod in sys.argv[1:]:audit(mod)
