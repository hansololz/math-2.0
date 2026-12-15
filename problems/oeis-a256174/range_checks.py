"""Match both row preparations and partition the checked intervals exactly."""
from collections import Counter,defaultdict
from time import monotonic
import os

from audit_cost import costs
from audit_sieve import factors
from batch import rows
from mid import collect


def partition285(fresh, options, fs, stop):
    """Count the documented disjoint sets. This does not replay the word searches."""
    from audit_moment6 import bound
    from fractions import Fraction
    from math import prod
    from moment6 import row as circle
    from envelope285 import transfer385
    transfers=transfer385([x[:5]+(0,0,0)+x[5:] for x in fresh])
    N=285*286
    selected=Counter()
    extended=Counter()
    remaining=[]
    assert list(fs)==[2,3,5,11,13,19]
    for x in fresh:
        if monotonic()>stop:raise TimeoutError('285 partition')
        s,k,K=x[:3]
        if 2*s-k<=315:
            selected['word']+=1
            continue
        vec=x[5:11]
        z=dict(zip(fs,vec))
        n,p=max((abs(z[q]),q) for q in (11,13,19))
        slack=K-n
        op=options[(s,*vec)]
        a=prod(q**i for q,i in z.items() if i>0)
        b=prod(q**(-i) for q,i in z.items() if i<0)
        trace=Fraction((N*N*(a-b))**2,a*b)-(s*N)**2
        good=[d2 for d,d2,h in op if bound(s,d,d2,h,N,trace)]
        assert good==circle(285,s,z,op)
        if slack<=6:
            group='individual'
        elif slack<=8:
            group='group78'
        elif p==13 and slack==9:
            group='group13'
        elif p==19 and slack<=10:
            group='group19'
        elif p==11 and slack==9:
            group='positive11' if z[11]>0 else 'negative11'
        elif good and abs(z[2])+2>K:
            # even_cap, applied only after the circular test
            assert N%4==2 and K==572-2*s and k==K and abs(z[2])==K-1
            group='even'
        else:
            group='remaining' if good else 'circle'
        if group=='remaining':
            if 2*s-k<=335:
                group='word335'
            elif 2*s-k<=345:
                group='word345'
            elif 2*s-k<=365:
                group='word365'
            elif 2*s-k<=385:
                group='word385'
            elif (s,*vec) in transfers:
                group='transfer385'
            elif (abs(z[19])>=11 and 336<=2*s-k<=502
                  and 386<=2*s-max(k,n+8)<=398):
                group='climb398'
            elif p==19 and slack==11 and z[19]<0:
                group='loss11'
            elif p in (11,13) and slack==10 and z[p]<0:
                group='negative10at'+str(p)
            else:
                remaining.append((slack,p,s,vec,k,K,good))
        if 2*s-k<=335:
            extended[group]+=1
        selected[group]+=1
    assert selected['word']==3000 and selected['individual']==74
    assert selected['group78']==31 and selected['group13']==4 and selected['group19']==10
    assert selected['circle']==62 and selected['even']==9
    assert selected['loss11']==2 and selected['remaining']==137
    assert selected['negative10at11']==selected['negative10at13']==1
    assert selected['climb398']==43
    assert selected['transfer385']==5
    assert selected['word385']==101
    assert selected['word345']==89 and selected['word365']==145
    assert sum(extended.values())==249 and selected['word335']==195
    print('285 extra word coverage',dict(extended),flush=True)
    assert selected['positive11']==5 and selected['negative11']==2
    print('285 partition',dict(selected),flush=True)
    ordered=sorted(remaining)
    print('285 next by loss, prime, subtotal, exponents, k0, k1, |d2|',ordered[:3],flush=True)
    if os.getenv('BF_LIST285')=='1':
        for item in ordered:print('remaining',item)


def main():
    assert __debug__
    start=monotonic()
    stop=start+int(os.getenv("BF_SEC", "60"))
    end=int(os.environ["BF_RANGE_CHECKS"])
    first=int(os.getenv("BF_FROM", "230"))
    assert 230<=first<=end<=300
    grouped=defaultdict(list)
    for row in rows(first,end):
        grouped[row[0]].append(row)
    summary=Counter()
    for b,data in sorted(grouped.items()):
        if monotonic()>stop:raise TimeoutError(b)
        fs=factors(b*(b+1))
        p=max(fs)
        count,selected=collect(b)
        assert count==len(data)
        fresh=[]
        for B,s,z,k,K,E,op in data:
            result=costs(B,s,z,k,K,fs,E,p)
            if result:
                assert list(z)==list(fs) and list(fs)[-1]==p and fs[p]==1
                fees=result[2]
                fresh.append((s,k,K,z[p],E,*z.values(),*(fees[q] for q in fs if q!=p)))
        assert fresh==[x[:5]+x[8:] for x in selected]
        print('Counts',b,count,len(fresh),flush=True)
        summary['input']+=count
        summary['after']+=len(fresh)
        if b==285:
            from moment6 import row as circle
            options={(s,*z.values()):op for B,s,z,k,K,E,op in data}
            assert len(options)==count
            partition285(fresh, options, fs, stop)
            ordered=[]
            for x in fresh:
                s,k=x[:2]
                exps=x[5:5+len(fs)]
                op=options[(s,*exps)]
                kept=circle(b,s,dict(zip(fs,exps)),op)
                ordered.append((2*s-k,bool(kept)))
            assert len(ordered)==3916 and sum(ok for _,ok in ordered)==3390
            for cap in [204,276,300,310,315,320,325,330,340,348,360,380,400,420,440,460,480,500,502]:
                inside=sum(c<=cap for c,ok in ordered)
                outside=sum(c>cap and ok for c,ok in ordered)
                print('285 cap',cap,'through',inside,'outside after circle',outside,flush=True)
        if b==299:
            rest=[(x[0],x[3]) for x in fresh if 2*x[0]-x[1]>381]
            assert len(fresh)==41 and sorted(rest)==[(230,14),(249,-35),
                (251,-20),(256,-20),(258,18)]
            print('299 partition',len(fresh)-len(rest),rest,flush=True)
        if b==230:
            ids=Counter()
            for x in fresh:
                s,k,K,z=x[:4]
                c=2*s-k
                bands=[j for j,(a,h) in enumerate([(0,250),(251,315),(316,345),(346,380)]) if a<=c<=h]
                if c>380:
                    assert s in (201,206,210,215) and not bands
                    ids[s]+=1
                else:
                    assert len(bands)==1
                    ids[bands[0]]+=1
            assert ids==Counter({0:935,1:307,2:58,3:21,201:1,206:1,210:1,215:1})
            for s,n,k in [(158,1,13),(189,-1,35),(201,1,8),(206,0,24),(210,-7,30),(215,30,31)]:
                assert [x[1] for x in fresh if x[0]==s and x[3]==n]==[k]
            print('230 partition',ids,flush=True)
    print('Completed price comparison',end,dict(summary),round(monotonic()-start,2),flush=True)
