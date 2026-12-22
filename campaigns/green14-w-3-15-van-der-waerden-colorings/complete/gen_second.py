"""Generate the alternate one-stage proof package. All output stays in scratch."""
from second import *
from batch import deadline
import time
codes=[str(i)+str(a) for i in (42,43,44,45)for a in range(1,4 if i==43 else 5)]
def generate(code):
    assert code in codes
    state=gate(4)
    stamp(f'Generate candidate single-stage proofs for {code}. {state}.')
    children=reductions(code,blocks(code))
    created=[]
    for child in children:
        a=child['k']
        key=code+str(a)
        stat=stage/('Bundle'+key+'.json')
        path=stage/'proofs'/(child['id']+'.lean')
        if stat.exists():
            s=json.loads(stat.read_bytes())
            assert s['target']==child['id'] and path.stat().st_size==s['bytes']
            assert s['parts']==child['paths']
        else:
            assert time.time()<deadline-1250
            assert all((work/(key+'.dp.json')).exists()for key in child['paths'])
            # Use a more conservative penalty on the largest trees if needed.
            for lam in [1.,.66,.35]:
                s=create(code,a,penalty=lam)
                if s['bytes']<=524288:break
            assert s['bytes']<=524288,key
        created.append(s)
    stamp(f'{code} built {len(created)} files plus one reduction, {sum(r["base_leaves"]for r in created)} prior leaves, largest {max(r["bytes"]for r in created)} bytes.')
if __name__=='__main__':
    try:
        for k in (sys.argv[1:] or codes):generate(k)
    except Exception as e:
        stamp('Build interrupted '+str(e)[:240])
        raise
