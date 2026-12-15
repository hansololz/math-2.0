"""Time-independent upper rectangles. A deterministic finite induction."""
import sys
from high_weight import options,bands,H
from time import perf_counter
def run(A=597,B=1301):
    scale=10**22
    E={(i,a,b,0):[(scale,scale)] for i in range(len(bands)) for a in range(3) for b in range(3)}
    work=[(k,scale,scale) for k in E]
    steps=0
    t=perf_counter()
    while work:
        key,x,y=work.pop()
        if (x,y) not in E[key]:continue
        steps+=1
        for g,j,l,lc,u,uc in options(*key):
            w=A if g==1 else B
            if isinstance(g,int):
                v=y*w//1000+1
                z=(x+y)*w*(H+g*g)//(1000*g*H)+1
            else:
                e,f=g
                d=min(x*w//(1000*e),y*w//(1000*f))+1
                v=f*d
                z=d*(H+(e+f)**2)//H+1
            X=min(v,z*lc//l+1) if l else v
            Y=min(z,v*u//uc+1) if uc else z
            assert max(X,Y)<=4*scale
            L=E.setdefault(j,[])
            if any(x1>=X and y1>=Y for x1,y1 in L):continue
            E[j]=[(x1,y1) for x1,y1 in L if x1>X or y1>Y]+[(X,Y)]
            work.append((j,X,Y))
        if steps%50000==0:print(steps,len(work),perf_counter()-t,flush=True)
        assert steps<3000000
    print('closed',steps,len(E),sum(map(len,E.values())),max(max(v) for L in E.values() for v in L),scale,perf_counter()-t,flush=True)
    import json
    with open('envelope.json','w') as f:
        json.dump([[list(k),v] for k,v in E.items()],f,separators=(',',':'))
if __name__=='__main__':
    assert H==10000
    run()
