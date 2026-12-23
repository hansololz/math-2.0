"""Cross-check excursion rebates against stored f, profile identities and independent traces."""
from audit import lines,named,profiles
import sys

def audit_hh(run='hh27.txt'):
    t,m,u,r,b,p,f=profiles("b")
    base={named(l)['n']:named(l) for l in lines("rebate22.txt") if l.startswith('n=')}
    payments={}
    summary={}
    actual={}
    rows={}
    for l in lines(run):
        if l.startswith('pay '):
            n,q,a,d=map(int,l.split()[1:])
            assert (n,q) not in payments
            payments[n,q]=a,d
        if l.startswith("row "):
            n,q,*data=map(int,l.split()[1:])
            assert (n,q) not in rows
            rows[n,q]=tuple(data)
        if l.startswith("balance "):
            c=named(l)
            assert c['n'] not in summary
            summary[c['n']]=c
        if l.startswith("n="):
            c=named(l)
            actual[c['n']]=c
    assert sorted(summary)==list(range(1,1+max(summary)))
    print('n min_rebate_net final_net required_strictly_above recovered_delays net_after_skips')
    for n,c in sorted(summary.items()):
        N=1<<n
        assert actual[n]==t[n]
        assert {q:l for (j,q),l in rows.items() if j==n}==r[n]
        if n in base:
            assert c.items()<=base[n].items()
        unit=unpaid=unfilled=count=0
        for q,(B,T,I,H,E) in r[n].items():
            a,d=payments.get((n,q),(0,0))
            assert a+d==H and d>=E
            unit+=(a-T+(q==t[n]['p']))<<q
            unpaid+=d<<q
            unfilled+=E<<q
            count+=d
        assert c['unit']==unit and c['raw']==unit+unpaid and c['skip']==count
        assert c['raw']==b[n]['raw']
        assert unit+unpaid-unfilled==(1<<t[n]['p'])-N
        assert c['actual']+c['extra']==unit+unpaid-unfilled
        assert c['floor']==-N//2
        assert c['minB']<=min(c['unit'],c['minA'],0)
        assert c['minA']<=c['actual'] and c['minR']<=c['raw']
        print(n,c['minB'],unit,-N//2,unpaid-unfilled,unit+unpaid-unfilled)
    print("minB <= floor at", [n for n,c in summary.items() if c['minB']<=c['floor']])
    print("unit <= floor at", [n for n,c in summary.items() if c['unit']<=c['floor']])

if __name__=='__main__':
    audit_hh(*sys.argv[1:])
