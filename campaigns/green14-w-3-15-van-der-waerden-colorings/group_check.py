"""Audit a *complete* local group from the files in groups/<number>.
Verify public parent metadata, the exhaustive split, proof fingerprints, the
saved Lean reports and every search hint. To re-run Lean use module_check.py.
"""
import hashlib,json,re,sys
from generate import home,inputs
from controls import check_start,check_board
from replay import verify,get_tree

def check_group(num,replay=True):
    root=home/'groups'/str(num)
    parent=json.loads((root/'parent.json').read_text('utf8'))
    targets=json.loads((root/'targets.json').read_text('utf8'))
    assert 2<=len(targets)<=4
    assert list(targets)==[str(num*10+i) for i in range(1,len(targets)+1)]
    prefix,post=parent['statement'].split('(∀ a d',1)
    blue=[]
    total=0
    reduction=None
    for k,val in targets.items():
        j,ns,h,body,pairs,red,mask=inputs(int(k))
        assert j==val
        split=j['reduction']
        assert split.rsplit('.',1)[0]==parent['id']
        path=root/'reductions'/(split+'.lean')
        if reduction is None:reduction=path.read_bytes()
        assert path.read_bytes()==reduction and len(reduction)<=524288
        assert reduction.startswith(('import '+parent['module']+'\n').encode())
        assert len(body)<2000
        pre,end=body.split('(∀ a d',1)
        assert end==post and pre.startswith(prefix)
        extra=pre[len(prefix):]
        conditions=re.findall(r'r \(Fin.ofNat 217 (\d+)\) = (true|false) →\s*',extra)
        assert ''.join(f'r (Fin.ofNat 217 {p}) = {v} →\n    ' for p,v in conditions)==extra
        if j['k']<len(targets):
            assert conditions[:-1]==blue and conditions[-1][1]=='true'
            q=conditions[-1][0]
            assert int(q)<217 and q not in [p for p,v in blue]
            blue.append((q,'false'))
        else:assert conditions==blue
        proof=(root/j['proofFile']).read_bytes()
        assert len(proof)<=524288 and proof.startswith(('import '+j['module']+'\n').encode())
        report=(root/'checks'/(k+'.txt')).read_text('utf8')
        assert 'exit code 0' in report
        assert 'SHA-256 '+hashlib.sha256(proof).hexdigest() in report
        assert 'Reduction SHA-256 '+hashlib.sha256(reduction).hexdigest() in report
        assert 'theorem OMA.solution : '+ns+'.'+h+' :=' in report
        assert "'OMA.solution' depends on axioms: [propext, Classical.choice, Quot.sound]" in report
        assert "'"+ns+".main' depends on axioms: [propext]" in report
        src=proof.decode('utf8')
        check_start(j,src)
        if replay:
            stats=verify(red,mask,get_tree(src))
            print(k,stats,flush=True)
            total+=stats[0]
    detail=f'terminal contradictions replayed {total}' if replay else 'integrity only'
    print('Group',num,'split points',blue,'steps',len(targets),detail,flush=True)
    return total

if __name__=='__main__':
    check_board()
    for s in sys.argv[1:]:check_group(int(s))
