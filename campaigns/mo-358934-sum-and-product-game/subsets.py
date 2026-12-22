"""Prune by failing subsets and successful supersets in the finite game.
The current turn is at depth 0, so a success value h uses at most h+1 turns.
"""
from check import *

def play(E,s,D,limit=1250000):
    count=Counter()
    @lru_cache(36000)
    def data(K,i,neg,passed):
        degrees=degree(K,i)
        unk=frozenset(e for e in K if degrees[e[i]]>1)
        stable=unk==K and not neg and min(degree(K,1-i).values())>1
        targets=unk
        if not neg:
            other=degree(K,1-i)
            targets=frozenset(e for e in unk if other[e[1-i]]>1)
        return unk,stable,[],[],{},targets
    def rec(K,i,neg,passed,B):
        count['states']+=1
        if count['states']>limit:raise OverflowError
        unk,stable,win,fail,cache,targets=data(K,i,neg,passed)
        # When every speaker knows the prior announcement, two passes can
        # dispatch all leaves of both types without any public deletion.
        live=B & targets
        offset=2 if targets!=unk else 0
        if not live:return offset,K-targets, ['pass', None] if offset else None
        if stable:
            count['stable']+=1
            return -1,frozenset([min(live)]),None
        for W,h,proof in win:
            if live<=W:
                count['win']+=1
                return h,W,proof
        for F in fail:
            if F<=live:
                count['fail']+=1
                return -1,F,None
        def child(a):
            if a not in cache:
                kept=unk if a==2 else frozenset(e for e in K if (e[i] in neg)==a)
                lost=frozenset(projection(K-kept,1-i)&projection(kept,1-i))
                cache[a]=(kept,lost)
            return cache[a]
        negLive=frozenset(e for e in live if e[i] in neg)
        posLive=live-negLive
        # Each assignment on occupied profiles extends to the unused ones.
        choices=([0,3,1,2] if negLive and posLive else [0,3])
        if not neg:choices=[3,0]
        overall=set()
        failures={}
        for a in choices:
            assignments=[]
            if a==3: assignments=[(2,live)]
            if a==0: assignments=[(0,posLive),(1,negLive)]
            if a==1: assignments=[(2,posLive),(1,negLive)]
            if a==2: assignments=[(0,posLive),(2,negLive)]
            height=0
            combos=[]
            tree={}
            for claim,actual in sorted(assignments,key=lambda t:len(t[1])):
                if not actual:continue
                if claim in failures and failures[claim]<=actual:
                    overall.update(failures[claim])
                    break
                kept,lost=child(claim)
                # A universally true claim with no previous distinction passes
                # control. Two such passes reproduce the state after removing
                # all determined actual worlds. The same turns can be skipped.
                skip=kept==K and not neg
                if skip and passed:
                    overall.update([min(actual)])
                    break
                h,w,childproof=rec(kept,1-i,lost,skip,actual)
                if h<0:
                    assert w and w<=actual
                    overall.update(w)
                    failures[claim]=w
                    break
                height=max(height,h+1)
                tree[str(claim)]=childproof
                combos.append((claim,w))
            else:
                result=set(K-targets)
                height+=offset
                for claim,w in combos:
                    if a==1 and claim==2:result.update(e for e in w if e[i] not in neg)
                    elif a==2 and claim==2:result.update(e for e in w if e[i] in neg)
                    else:result.update(w)
                W=frozenset(result)
                assert B<=W<=K
                win[:]=[(v,t,u) for v,t,u in win if not v<=W]
                proof=[a,tree]
                if offset:proof=['pass',proof]
                win.append((W,height,proof))
                return height,W,proof
        F=frozenset(overall)
        assert F and F<=live
        fail[:]=[w for w in fail if not F<=w]
        fail.append(F)
        return -1,F,None
    try:out,w,proof=rec(E,s,D,False,E)
    except (OverflowError,RecursionError):out,w,proof='budget',set(),None
    count['miss']=data.cache_info().misses
    data.cache_clear()
    return out,w,dict(count),proof

if __name__=='__main__':
    for j,K,i,D in layers(8):
        start=perf_counter()
        h,w,c,proof=play(K,i,D)
        if type(h)==int and h>=0:
            import json,pathlib
            file=pathlib.Path(__file__).with_name(f'layer{j}.json')
            file.write_text(json.dumps(proof,separators=(',',':'))+'\n',encoding='ascii',newline='\n')
        print(j,h,len(w),c,round(perf_counter()-start,3),flush=True)
