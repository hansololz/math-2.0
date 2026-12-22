"""Prepare and recheck compact data for the 217-coloring proof, locally."""
import json,hashlib,re,time,sys,csv,shutil
from batch import gate,stamp,home,p as work,deadline,digest
from distribute import csvbytes
from verify217 import load,validate_log,sha
from reconstruct217 import FIXED,one_case,rows
from prefixes import cases217,prefix
from batch217 import raw,validate_info
scratch=work/'archive217'
seeds=scratch/'small'
unpacked=scratch/'restored'
def write(f,data):
    if f.exists():assert f.read_bytes()==data,f
    else:f.write_bytes(data)
def modules():
    for name in FIXED[:-4]:
        yield name,None
    for key in cases217():
        info=raw(key)
        validate_info(info)
        for item in info['records']:
            yield item['tag'],item['sha']
        yield info['main'],info['sha']
    for name in FIXED[-4:]:
        yield name,None

def case(key):
    d=json.loads((prefix/(key+'.json')).read_bytes())
    info=raw(key)
    assert info['input']==d['hash'] and info['stats']==d['stats']
    assert (d['red'],d['blue'])==cases217()[key]
    n,c,u,h,m=d['stats']
    assert n==len(d['wins']) and 2*(n+c)-1+u==m
    f=seeds/(key+'.splits')
    tape=(prefix/(key+'.raw')).read_bytes()
    assert len(tape)==4*m and sha(tape)==d['hash']
    assert sys.byteorder=='little'
    data=bytes(x for x in memoryview(tape).cast('I')if x<217)
    assert len(data)+1==c+n
    write(f,data)
    return [key,' '.join(map(str,d['red'])),' '.join(map(str,d['blue'])),len(info['records']),m,n,c,u,h,' '.join(d['wins']),sha(data)]
def source_table():
    result=[]
    for name,expected in modules():
        f=work/(name+'.lean')
        s=f.read_bytes()
        if name in FIXED:
            assert s==(home/f.name).read_bytes()
            write(seeds/f.name,s)
            reports=','.join(re.findall(r'^#print axioms (\S+)',s.decode('utf8'),re.M))
        else:
            assert sha(s)==expected
            reports='done'if name.startswith('U')else name
        result.append([name,len(s),sha(s),reports])
    assert len(result)==len({v[0]for v in result})==1051
    return csvbytes(['module','bytes','SHA256','reports'],result)
def prepare():
    stamp('Prepare compact 217 reconstruction test. '+gate(3))
    seeds.mkdir(parents=True,exist_ok=True)
    for f in ('verify217.py','render217.py','reconstruct217.py'):
        write(seeds/f,(home/f).read_bytes())
    for f in ('LICENSE','NOTICE'):write(seeds/f,(home.parent/'upstream'/f).read_bytes())
    table=source_table()
    write(seeds/'sources.tsv',table)
    write(home/'sources217.tsv',table)
    write(work/'sources.tsv',table)
    m=load(work,exact=False)
    for r in m:
        name=r['module']
        if name in FIXED[:-4]:
            validate_log(name,r['reports'],(work/(name+'.log')).read_text('utf8'))
    result=[]
    for key in cases217():
        assert time.time()<deadline-1200
        result.append(case(key))
    assert len(result)==24
    assert [sum(r[i] for r in result)for i in range(3,8)]==[1015,323163144,1,62704211,197754744]
    tsv=csvbytes('case red blue pieces nodes wins conflicts units depth masks SHA256'.split(),result)
    write(seeds/'cases.tsv',tsv)
    write(home/'cases217.tsv',tsv)
    stamp('217 split tape prepared. 24 classes, 62704188 split indices, 1051 sources, static dependency and hash checks passed.')

def test(keys=None):
    unpacked.mkdir(parents=True,exist_ok=True)
    for f in ('verify217.py','render217.py','reconstruct217.py'):assert digest(seeds/f)==digest(home/f)
    for n in FIXED:
        f=n+'.lean'
        assert digest(home/f)==digest(seeds/f)==digest(work/f)
        write(unpacked/f,(seeds/f).read_bytes())
    table={r['module']:r for r in rows(seeds/'sources.tsv')}
    for r in sorted(rows(seeds/'cases.tsv'),key=lambda v:int(v['nodes'])):
        k=r['case']
        if keys and k not in keys:continue
        done=scratch/(k+'.ok.json')
        expected=dict(helpers={f:digest(seeds/f)for f in ('render217.py','reconstruct217.py')},
                    splits=digest(seeds/(k+'.splits')),row=r,table=digest(seeds/'sources.tsv'))
        if done.exists():
            old=json.loads(done.read_bytes())
            assert old['input']==expected
            continue
        stamp(f'Reconstruct length 217 class {k} in Python, {r["nodes"]} nodes. '+gate(3))
        t=time.monotonic()
        found=set()
        def save(name,s):
            assert name not in found
            found.add(name)
            assert len(s)==int(table[name]['bytes']) and sha(s)==table[name]['SHA256']
            assert s==(work/(name+'.lean')).read_bytes()
            write(unpacked/(name+'.lean'),s)
        c,w=one_case(seeds,r,save)
        assert len(found)==int(r['pieces'])+1
        secs=round(time.monotonic()-t,2)
        write(done,json.dumps(dict(input=expected,seconds=secs),sort_keys=True).encode())
        stamp(f'Restored class {k}, {len(found)} modules, {c} conflicts and {w} surviving masks in {secs}s.')
    if not keys:
        for f in ('sources.tsv','cases.tsv','verify217.py','NOTICE','LICENSE'):
            write(unpacked/f,(seeds/f).read_bytes())
        assert len(load(unpacked))==1051
        stamp('Reconstructed and compared all 1051 modules, 217 classification plus alternate upper bound.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    try:
        if sys.argv[1]=='prepare':prepare()
        else:
            assert sys.argv[1]=='trial'
            test(sys.argv[2:])
    except Exception as exc:
        stamp('217 proof packaging tool interruption '+type(exc).__name__+' '+str(exc)[:180])
        raise
