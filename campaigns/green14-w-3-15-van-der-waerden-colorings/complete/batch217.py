"""Schedule and audit the 217-prefix classification, keeping the earlier runs separate."""
import os,re,sys,time,json,hashlib
from batch import home,p,gate,stamp,deadline,digest,check,paths
from prefixes import cases217,prefix
from audit_reports import printed_state,stated_state
from concurrent.futures import ThreadPoolExecutor

def raw(key):
    return json.loads((prefix/(key+'.parts.json')).read_bytes())
def groups(n):
    assert 1<=n<=4
    bins=[[]for _ in range(n)]
    sizes=[0]*n
    rows=[(json.loads((prefix/(k+'.json')).read_bytes())['stats'][4],k)for k in cases217()]
    for nodes,key in sorted(rows,reverse=True):
        i=sizes.index(min(sizes))
        bins[i].append(key)
        sizes[i]+=nodes
    return bins
def dependencies():
    out={}
    for name in ['Core217','Catalogue217']:
        src,obj,log,_=paths(name)
        assert src.read_bytes()==(home/src.name).read_bytes()
        for f in [src,obj,log]:out[f.name]=digest(f)
    return out
def final(info):
    return dict(tag=info['main'],target=info['target'],sha=info['sha'],bytes=info['bytes'])
def verify_report(r,status=None):
    tag=r['tag']
    src,obj,log,ok=paths(tag)
    if not ok.exists()and status is None:return None
    name='W217.'+tag+('.done'if tag.startswith('U')else '')
    assert digest(src)==r['sha'] and src.stat().st_size==r['bytes']
    assert obj.stat().st_size
    text=log.read_text('utf8')
    assert not re.search('error:|warning:|sorry|failed',text),(tag,text[:260])
    assert 'theorem '+name+' : Accounted catalogue'in text,tag
    signature=text.replace(' : Accounted catalogue',' : Closed',1)
    assert printed_state(signature,name)==stated_state(r['target']),tag
    ax=re.findall(r"^'"+re.escape(name)+r"' depends on axioms: \[([^\]]+)\]",text,re.M)
    assert len(ax)==1 and set(ax[0].split(', '))<={'propext','Classical.choice','Quot.sound'}
    d=dict(tag=tag,name=name,sha=r['sha'],olean=digest(obj),log=digest(log),axioms=ax,
           deps=dependencies(),status=0)
    if status is not None:
        assert status[0]==0 and not ok.exists()
        d.update(seconds=round(status[1],3),peak=status[2])
        ok.write_text(json.dumps(d,sort_keys=True)+'\n','utf8')
    else:
        saved=json.loads(ok.read_bytes())
        assert all(saved.get(k)==v for k,v in d.items())
        d=saved
    return d

def task(r):
    assert digest(paths(r['tag'])[0])==r['sha']
    return verify_report(r,check(r['tag'],970))
def validate_info(info):
    k=info['key']
    r,b=cases217()[k]
    assert r==info['red'] and b==info['blue']
    assert stated_state(info['target'])==((1<<217)-1-sum(1<<x for x in b),[('choose',x) for x in sorted(r)])
    assert info['main']=='A'+k
    at=0
    for i,x in enumerate(info['records']):
        assert x['tag']=='U'+k+'V'+str(i) and at<=x['start']<x['end']<=info['stats'][4]
        at=x['end']
    assert sum(r['wins']for r in info['records'])==info['stats'][0]
def run(key,workers):
    assert workers in (1,2,3,4)
    info=raw(key)
    validate_info(info)
    planned=[r for r in info['records'] if verify_report(r)is None]
    # Prioritize the module with a successful terminal to exercise identify early.
    planned.sort(key=lambda r:-r['wins'])
    while planned:
        state=gate(1+3*workers)
        batch=planned[:workers*3]
        stamp(f'Classify 217 prefix {key} with {workers} checks, {len(planned)} pieces still needed. {state}.')
        with ThreadPoolExecutor(max_workers=workers)as pool:
            good=list(pool.map(task,batch))
        assert len(good)==len(batch)
        planned=planned[len(batch):]
        stamp(f'Checked {key} through {batch[-1]["tag"]}. {len(planned)} pieces left. Max {max(v["seconds"]for v in good)}s, WS {max(v["peak"]for v in good)}, exact Accounted statement and standard axioms.')
    if verify_report(final(info))is None:
        state=gate(5)
        stamp(f'Attach {len(info["records"])} proofs for 217 class {key}. {state}.')
        d=task(final(info))
        stamp(f'Done {key} in {d["seconds"]}s for join. {info["stats"][0]} examples and {info["stats"][1]} contradictions. {d["axioms"]}.')
def audit():
    total=0
    for key in cases217():
        info=raw(key);validate_info(info)
        assert all(verify_report(r)for r in info['records']+[final(info)])
        total+=len(info['records'])
    print('audited',total,'pieces and 24 case joins')
if __name__=='__main__':
    try:
        if sys.argv[1]=='audit':audit()
        elif sys.argv[1]=='example':
            r,=[x for x in raw('D00')['records'] if x['wins']]
            if verify_report(r)is None:
                state=gate(3)
                stamp('Test actual success-containing piece '+r['tag']+'. '+state)
                d=task(r)
                stamp(f'Success-containing module {r["tag"]} accepted in {d["seconds"]}s. {d["axioms"]}.')
        else:
            workers=int(sys.argv[1])
            keys=sys.argv[2:]
            if keys and keys[0]=='group':
                keys=groups(int(keys[1]))[int(keys[2])]
            assert keys
            for key in keys:run(key,workers)
    except Exception as e:
        stamp('217 classification interrupted '+str(e)[:251])
        raise
