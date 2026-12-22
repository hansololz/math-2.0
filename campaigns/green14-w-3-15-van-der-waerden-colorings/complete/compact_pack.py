"""Partition compact certificates into bounded Lean declarations."""
from compact import *
from pack import dll,c,render
import json,hashlib,psutil
def decode_tree(key):
    assert set(psutil.Process().cpu_affinity())<=set(range(4))
    j=json.loads((work/(key+'.index.json')).read_bytes())
    red=j['red'];blue=j['blue']
    data=(work/(key+'.bin')).read_bytes()
    assert len(data)<6000000 and hashlib.sha256(data).hexdigest()==j['input']
    n=len(data)
    tok=(c.c_uint32*n)()
    ends=(c.c_uint32*n)()
    stats=(c.c_int*4)()
    cols=bytes(1 if i in red else 2 if i in blue else 0 for i in range(218))
    assert dll.annotate(cols,data,n,tok,ends,stats)==0 and list(stats)==j['stats']
    assert ends[0]==n
    pos=(c.c_uint32*(n+1))()
    syms=bytearray()
    for i,x in enumerate(data):
        if x<218:syms.append(x)
        pos[i+1]=len(syms)
    return red,blue,tok,ends,pos,bytes(syms)
def start_state(red,blue):
    blank=sum(1<<(5*i) for i in range(218)if i not in blue)
    start='⟨blankMask,0,0,0,0,0⟩'
    for q in sorted(red):start=render(start,q+1)
    return f'def blankMask : Nat := {hex(blank)}\ndef start : State := {start}\n\n'

def prove(tok,ends,pos,syms,cap=300,chunk=4300,encode=None,skip=0):
    assert chunk>=cap>=10
    if encode is None:encode=lambda b: '0x1'+b[::-1].hex()
    parts=[]; sizes=[]
    def branch(i,s,child):
        p=tok[i]&255
        assert p<218
        left=child(i+1,render(s,p+1))
        if tok[i]>255:
            assert ends[i+1]==ends[i]
            right='(block 0x1 (by decide +kernel))'
        else:
            j=ends[i+1]
            assert ends[j]==ends[i]
            right=child(j,render(s,-p-1))
        return f'(fork {p} {left} {right})'
    def small(i,s):
        lo,hi=pos[i],pos[ends[i]]
        if hi-lo>cap:return branch(i,s,small)
        sizes.append(hi-lo)
        word=encode(syms[lo:hi])
        return '(block '+word+' (by decide +kernel))'
    def mid(i,s):
        if pos[ends[i]]-pos[i]>chunk:return branch(i,s,mid)
        name='c'+str(len(parts))
        parts.append(f'set_option maxHeartbeats 80000000 in\ntheorem {name} : Closed {s} :=\n  '+small(i,s)+'\n\n')
        return name
    s='start'
    for i in range(skip):
        assert tok[i]<218
        s=render(s,tok[i]+1)
    final=mid(skip,s)
    parts.append(f'set_option maxHeartbeats 80000000 in\ntheorem done : Closed {s} :=\n  {final}\n\n')
    print('splits',pos[ends[skip]]-pos[skip],'parts',len(parts)-1,'blocks',len(sizes),'max',max(sizes),flush=True)
    return ''.join(parts)
def pilot(cap):
    red,blue,*t=decode_tree('x166540')
    name='Mini'+str(cap)
    code='import Compact218\n\nnamespace Compact218.'+name+'\n\n'+start_state(red,blue)
    code+=prove(*t,cap=cap,chunk=4200,skip=2)
    code+='#print done\n#print axioms done\nend Compact218.'+name+'\n'
    print(name,len(code.encode()),flush=True)
    (work/(name+'.lean')).write_text(code,'utf8',newline='\n')
if __name__=='__main__':
    for arg in sys.argv[1:]:pilot(int(arg))
