"""Build the 24 proof families from read-only traversal data. No compilation."""
from render217 import render,scan
from prefixes import cases217,prefix,work,stamp,gate,json,digest,sys,hashlib,time,deadline
from pathlib import Path
import mmap

def make(key):
    assert key in cases217()
    old=prefix/(key+'.parts.json')
    if old.exists():
        m=json.loads(old.read_bytes())
        assert m['key']==key and digest(work/(m['main']+'.lean'))==m['sha']
        for r in m['records']:assert digest(work/(r['tag']+'.lean'))==r['sha']
        return m
    t=time.monotonic()
    state=gate(4)
    assert time.time()<deadline-1500
    stamp(f'Generate 217 certificate {key}. {state}.')
    red,blue=cases217()[key]
    m=json.loads((prefix/(key+'.json')).read_bytes())
    assert (red,blue)==(m['red'],m['blue'])
    def save(name,blob):
        f=work/(name+'.lean')
        if f.is_file():assert f.read_bytes()==blob
        else:f.write_bytes(blob)
    with (prefix/(key+'.raw')).open('rb')as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)as raw:
        assert hashlib.sha256(raw).hexdigest()==m['hash']
        with memoryview(raw).cast('I')as tok:
            assert len(tok)==m['stats'][4]
            ends,wins=scan(tok,m['wins'])
            idx=render(key,red,blue,tok,ends,wins,save)
            assert sum(r['wins']for r in idx['records'])==len(wins)
    idx.update(dict(red=red,blue=blue,stats=m['stats'],input=m['hash']))
    old.write_text(json.dumps(idx,indent=1)+'\n','utf8')
    n=sum(r['bytes']for r in idx['records'])
    stamp(f'{key} {len(idx["records"])} prefix pieces and join. {n} bytes, {time.monotonic()-t:.1f} seconds.')
    return idx
if __name__=='__main__':
    try:
        for k in (sys.argv[1:] or list(cases217())):make(k)
    except Exception as e:
        stamp('Prefix generator interrupted '+str(e)[:196])
        raise
