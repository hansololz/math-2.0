"""Independent replay in unordered positive pairs, without the solver."""
import json
from collections import defaultdict,Counter
from pathlib import Path
from math import isqrt

def obs(w,pete):
    x,y=w
    return x*y if pete else x+y

def cell(v,pete):
    if pete:
        return {(v//y,y) for y in range(1,isqrt(v)+1) if v%y==0}
    return {(v-y,y) for y in range(1,v//2+1)}

def verify(K,actual,pete,changed,node,depth,cnt):
    # Claims encoded 0 (knew), 1 (didn't know), 2 (ignorant).
    # Announce numbers unconditionally on determining their values.
    assert actual<=K
    groups=defaultdict(set)
    for w in K:groups[obs(w,pete)].add(w)
    pending=defaultdict(set)
    for w in actual:
        v=obs(w,pete)
        if len(groups[v])==1:
            cnt[depth+1]+=1
        else:
            assert node is not None
            label,node2=node
            b=int(v in changed)
            if label=='pass':
                assert b==0 and not changed
                code=0
            else:
                assert label in (0,1,2,3)
                code=2 if (label >> b)&1 else b
            pending[code].add(w)
    for code,T in pending.items():
        label,node2=node
        if label=='pass':
            # Two passes, each with determination always taking priority.
            nxt=[0,{'0':node2}]
        else:nxt=node2[str(code)]
        new=set()
        for v,C in groups.items():
            true=(len(C)>1) if code==2 else (int(v in changed)==code)
            if true:new.update(C)
        assert T<=new
        losses={obs(w,not pete) for w in K-new}
        verify(new,T,not pete,losses & {obs(w,not pete) for w in new},nxt,depth+1,cnt)

def replay(last):
    # The cofinite state after the five initial ignorance claims consists
    # exactly of pairs with a composite product greater than six.
    blockedS=set()
    blockedP=set()
    def allowed(w):
        x,y=w
        if x+y in blockedS or x*y in blockedP or x*y<=6:return False
        if y>1:return True
        return len(cell(x,True))>1
    frontier={(6,1)}
    covered=set()
    for j in range(last+1):
        pete=bool(j%2)
        earlier={obs(w,pete) for w in frontier}
        K={v for u in earlier for v in cell(u,pete) if allowed(v)}
        assert covered.isdisjoint(K)
        covered.update(K)
        changed=set()
        for u in {obs(w,not pete) for w in K}:
            test=(u-u//2,u//2)
            if (pete and test not in K and allowed(test)) or any(v not in K and allowed(v) for v in cell(u,not pete)):
                changed.add(u)
        file=Path(__file__).with_name(f'layer{j}.json')
        path=json.loads(file.read_text(encoding='ascii'))
        cnt=Counter()
        verify(K,K,not pete,changed,path,0,cnt)
        assert sum(cnt.values())==len(K)
        print(j,'pairs',len(K),'turns',max(cnt),'proof bytes',file.stat().st_size,flush=True)
        (blockedP if pete else blockedS).update(earlier)
        frontier=K
    def found(v,pete):
        return all(w in covered or w[0]*w[1]<=6 or len(cell(w[0]*w[1],True))==1 for w in cell(v,pete))
    firstS=next(n for n in range(2,400) if not found(n,False))
    firstP=next(n for n in range(1,600) if not found(n,True))
    print('total',len(covered),'first uncovered sum',firstS,'first uncovered product',firstP)
    if last==7:assert (len(covered),firstS,firstP)==(83598,60,218)

if __name__=='__main__':
    replay(7)
