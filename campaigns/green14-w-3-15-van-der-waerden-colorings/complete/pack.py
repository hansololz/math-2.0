"""Convert byte search trees to small kernel-checkable arithmetic witnesses.
This runs no Lean. Data and generated leaves are kept in local work space.
"""
from mirror import Path,sys,work,hashlib,json,time,cases
import ctypes as c
import re,os,psutil
home=Path(__file__).resolve().parent
dll=c.CDLL(str(work/'annotate.dll'))
dll.annotate.argtypes=[c.c_char_p,c.c_char_p,c.c_int,c.c_void_p,c.c_void_p,c.c_void_p]
dll.encode.argtypes=[c.c_void_p,c.c_int,c.c_char_p]
def initial(red,blue):
    mask=(1<<218)-1-sum(1<<q for q in blue)
    st=f'(⟨{hex(mask)},0,0,0,0⟩ : State)'
    for q in sorted(red):st=f'(choose {st} {q})'
    return st

def render(s,k):
    return '('+('choose' if k>0 else 'erase')+' '+s+' '+str(abs(k)-1)+')'

def save(tag,text):
    f=work/(tag+'.lean')
    b=text.encode('utf8')
    if f.exists() and f.read_bytes()!=b and f.with_suffix('.olean').exists():
        raise RuntimeError('Existing compiled proof differs for '+tag)
    f.write_bytes(b)
    return hashlib.sha256(b).hexdigest()

def pack(key,red,blue,data,outer=600000,chunk=29000,cap=1360):
    assert re.fullmatch('[A-Za-z0-9]+',key)
    assert set(psutil.Process().cpu_affinity())<=set(range(4))
    assert len(data)<=450000000 and psutil.virtual_memory().available>14*2**30
    assert sorted(set(red))==sorted(red) and sorted(set(blue))==sorted(blue)
    assert not set(red)&set(blue)
    assert outer>=chunk>=cap>=1
    t=time.monotonic()
    cols=bytes(1 if i in red else 2 if i in blue else 0 for i in range(218))
    size=len(data)
    tok=(c.c_uint32*size)()
    ends=(c.c_uint32*size)()
    stats=(c.c_int*4)()
    code=dll.annotate(cols,data,size,tok,ends,stats)
    assert code==0 and stats[3]==ends[0]==size,(code,list(stats))
    assert stats[0]==data.count(255) and stats[1]==data.count(254)
    print('annotated',key,*stats,round(time.monotonic()-t,3),flush=True)
    buffer=c.create_string_buffer(5*cap+2)
    blocks=0
    records=[]
    def lit(i):
        nonlocal blocks
        blocks+=1
        assert 0<ends[i]-i<=cap
        n=dll.encode(c.addressof(tok)+4*i,ends[i]-i,buffer)
        assert n<=5*cap+1 and n>1
        return buffer.raw[:n].decode('ascii')
    def term(i,s,child):
        # A forced node is split with an immediate blue contradiction.
        # The same progression that certified the unit supplies that conflict.
        p=tok[i]&255
        assert p<218
        l=child(i+1,render(s,p+1))
        if tok[i]>255:
            assert ends[i+1]==ends[i]
            r=f'(block 0x1{tok[i]:05x} (by decide +kernel))'
        else:
            j=ends[i+1]
            assert ends[j]==ends[i]
            r=child(j,render(s,-1-p))
        return f'(fork {p} {l} {r})'
    def small(i,s):
        if ends[i]-i<=cap:return '(block 0x'+lit(i)+' (by decide +kernel))'
        return term(i,s,small)
    def module(i,s):
        tag='P'+key+'N'+str(len(records))
        out=['import Kernel218\n\nnamespace W218.'+tag+'\n\n']
        def mid(i,s):
            if ends[i]-i>chunk:
                return term(i,s,mid)
            name='c'+str(len(out))
            out.append(f'set_option maxHeartbeats 80000000 in\ntheorem {name} : Closed {s} :=\n  '+small(i,s)+'\n\n')
            return name
        final=mid(i,s)
        out.append(f'set_option maxHeartbeats 80000000 in\ntheorem done : Closed {s} :=\n  {final}\n\n')
        out.append(f'#print done\n#print axioms done\nend W218.{tag}\n')
        text=''.join(out)
        digest=save(tag,text)
        records.append(dict(tag=tag,target=s,start=i,end=ends[i],leaves=data.count(255,i,ends[i]),sha=digest))
        return tag+'.done'
    def top(i,s):
        if ends[i]-i>outer:return term(i,s,top)
        return module(i,s)
    start=initial(red,blue)
    fin=top(0,start)
    main='C'+key
    out=''.join('import '+x['tag']+'\n'for x in records)
    out+=f'\nnamespace W218\nset_option maxHeartbeats 80000000 in\ntheorem {main} : Closed {start} :=\n  {fin}\n\n#print {main}\n#print axioms {main}\nend W218\n'
    digest=save(main,out)
    info=dict(key=key,red=red,blue=blue,stats=list(stats),input=hashlib.sha256(data).hexdigest(),
         main=main,sha=digest,target=start,records=records,blocks=blocks)
    (work/(key+'.index.json')).write_text(json.dumps(info,indent=1)+'\n','utf8')
    print(main,'modules',len(records),blocks,'blocks,',round(time.monotonic()-t,3),'s',flush=True)
    return info

def make(key):
    data=(work/(key+'.bin')).read_bytes()
    if key=='x166540':
        return pack(key,[108,111,134,217],[109,110],data,outer=1100000)
    elif key=='x169822':
        return pack(key,[107,120,217],[108,*range(109,120),106],data)
    meta=json.loads((work/(key+'.json')).read_bytes())
    assert hashlib.sha256(data).hexdigest()==meta['sha256']
    red,blue=cases(4)[key]
    assert red==meta['red'] and blue==meta['blue']
    return pack(key,red,blue,data)
if __name__=='__main__':
    for k in sys.argv[1:]:make(k)
