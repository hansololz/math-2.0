"""Collect sparse residues when a block is already in memory.

Records from lower-operand regeneration or a new primary block become
usable only after matching the digest in the two-pass archive. A missing
record merely means the corresponding divisor is unavailable for pruning.
"""
from collections import defaultdict
from math import isqrt
from struct import unpack_from
from threading import Lock
import json

from masks import masks
from stream_records import lines,WORK,B

PATH=WORK/'sparse-three.jsonl'
LOW=2000*B
HIGH=10740*B


def targets():
    f=masks(LOW//B)
    bases=[]
    for p in range(3,1000,2):
        if any(p%i==0 for i in range(2,isqrt(p)+1)):
            continue
        t=p
        while t<=LOW and not f[t]&2:
            t*=p
        if t>LOW:
            bases.append(p)
    todo=defaultdict(list)

    def visit(first,n,divisors):
        if n>LOW:
            todo[(n-1)//B].append(n)
        for j in range(first,len(bases)):
            p=bases[j]
            if p*n>HIGH:
                break
            new={d*p for d in divisors if d*p<=LOW}
            if not any(f[d]&2 for d in new):
                visit(j,n*p,divisors|new)

    visit(0,1,{1})
    return {i:sorted(v) for i,v in todo.items()}


def read():
    result={}
    if PATH.exists():
        for i,digest,v in lines(PATH):
            assert i not in result and len(bytes.fromhex(digest))==32
            assert all(i*B<n<=(i+1)*B and 0<=r<3 for n,r in v)
            result[i]=(digest,v)
    return result


class Collector:
    def __init__(self):
        self.lock=Lock()
        self.todo=targets()
        self.done=read()
        if PATH.exists() and PATH.stat().st_size:
            with PATH.open('rb') as f:
                f.seek(-1,2)
                assert f.read(1)==b'\n','check interrupted sparse ledger'
        print('Sparse targets',sum(map(len,self.todo.values())),
              'in',len(self.todo),'blocks, already seen',len(self.done),flush=True)

    def save(self,i,buf,digest):
        if i not in self.todo:
            return
        out=[]
        for n in self.todo[i]:
            a,b=unpack_from('<II',buf,4*(n-1-i*B))
            assert 4*(B+1)<=a<b<=len(buf)
            x=buf[a:b]
            r=int.from_bytes(x,'little')%3
            assert r==sum(x)%3
            out.append([n,r])
        with self.lock:
            if i in self.done:
                assert (digest,out)==self.done[i]
                return
            with PATH.open('a',encoding='ascii',newline='') as f:
                f.write(json.dumps([i,digest,out],separators=(',',':'))+'\n')
            self.done[i]=(digest,out)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    c=Collector()
    for i,(digest,v) in c.done.items():
        assert [n for n,r in v]==c.todo[i]
