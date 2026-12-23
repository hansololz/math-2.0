"""Boolean comparison experiment, for partial maps with a row cap.
Use the project interpreter. Arguments: n cap prefix [json output].
For prefix h>=2 also pin all low endpoints below N-2^h.
"""
from bisect import bisect_right
from pathlib import Path
import json, sys
from inverse import immediate, verify, stability, fast, first_diff, rises
from stable import compat
import z3


class CNF:
    def __init__(self):
        self.n=1
        self.body=['1 0\n']
    def var(self):
        self.n+=1
        return self.n
    def add(self,*args):
        if 1 not in args:
            self.body.append(' '.join(str(x) for x in args if x!=-1)+' 0\n')
    def cumulative(self,choices):
        w=-1
        result=[-1]
        for u in choices:
            if w==-1:w=u
            else:
                v=self.var()
                self.add(-w,-u)
                self.add(-w,v)
                self.add(-u,v)
                self.add(w,u,-v)
                w=v
            result.append(w)
        return result
    def solve(self):
        print('vars',self.n,'clauses',len(self.body),flush=True)
        s=z3.Tactic('sat').solver()
        s.set(timeout=60000)
        s.from_string('p cnf %d %d\n'%(self.n,len(self.body))+''.join(self.body))
        self.body.clear()
        r=s.check()
        print('verdict',r,flush=True)
        if r!=z3.sat:return None
        m=s.model()
        return {int(k.name()[2:]) for k in m if z3.is_true(m[k])}


def search(n,cap,prefix=1,save=''):
    print('search',n,cap,prefix,flush=True)
    N=1<<n
    M=N-1
    end=(cap+1)*N
    seq=fast(M)
    f=dict(zip(seq,seq[1:]))
    inv={y:x for x,y in f.items()}
    pinned={}
    if prefix:
        for x,y in zip(seq,seq[1:]):
            if x>=N and y>=N:break
            pinned[x]=y
    for x,y in f.items():
        cut=N-(1<<prefix) if prefix>=2 else N//2
        if min(x,y)<max(cut,N//2) or max(x,y)<N:pinned[x]=y
    used=set(pinned.values())
    S=CNF()
    source=[{} for _ in range(end)]
    output=[[] for _ in range(end)]
    cum=[]
    keys=[]
    for x in range(end):
        if x in pinned:
            options=[pinned[x]]
        elif x<N:
            options=[y for y in compat(x,min(n*N,end)) if y>=N and y not in used]
        else:
            options=[y for y in compat(x,N) if y and y not in used and (y<M or x<n*N)]
        for y in options:
            if y>=end:continue
            e=S.var()
            source[x][y]=e
            output[y].append(e)
            if x in pinned:S.add(e)
        cum.append(S.cumulative(source[x].values()))
        keys.append(list(source[x]))
        if x<N:S.add(cum[-1][-1])
    if any(max(x,y)>=end for x,y in pinned.items()):S.add()
    for y in range(1,end):
        v=S.cumulative(output[y])[-1]
        if y<N:S.add(v)
    def le(x,y):return cum[x][bisect_right(keys[x],y)]
    for x in range(end):
        for z in immediate(x):
            for i,y in enumerate(keys[x]):
                S.add(-cum[x][i+1],le(z,y-1))
        if x<N:
            for y in compat(x,end):
                if y:
                    S.add(le(x,y),le(y,x))
                    if x<y and y in source[x] and x in source[y]:
                        S.add(-source[x][y],-source[y][x])
            for y,e in source[x].items():
                S.add(-e,-le(y//N*N+M-x,M))
    # At any power P>=N reached before M, the next step is low.
    # Thus a source at or above P returning low also forces P to return low.
    # If P itself goes to M, no larger source can return low.
    for i in range(n,end.bit_length()):
        a=1<<i
        if a>=end:break
        for x in range(a+1,end):
            S.add(-le(x,M),le(a,M-1))
    model=S.solve()
    if model is None:return
    g={x:y for x,opts in enumerate(source) for y,b in opts.items() if b in model}
    m,p=verify(n,g,f)
    print('neighbours',m,p,'first',first_diff(g,f),'cycles',sum(g.get(y)==x for x,y in g.items())//2)
    assert max(m,p)<n
    assert stability(n,g) is None and not rises(n,g)
    assert not any(g.get(y)==x for x,y in g.items())
    assert all(g[x]==y for x,y in pinned.items())
    for i in range(n,end.bit_length()):
        a=1<<i
        if any(x>a and y<N for x,y in g.items()):assert g[a]<M
    if save:
        Path(__file__).with_name(save).write_text(json.dumps(
            {'n':n,'cap':cap,'prefix':prefix,'edges':sorted(g.items())})+'\n')


if __name__=='__main__':
    search(*map(int,sys.argv[1:4]),*sys.argv[4:])
