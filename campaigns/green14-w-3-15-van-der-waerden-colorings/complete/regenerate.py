"""Generate Green14 Lean sources from a small deterministic search program.
Standard library only. Use the compiler in a reviewed local installation.
No precompiled DLL, proof data, previous object files, or network needed.
"""
import argparse,ctypes as c,os,sys,re,subprocess,shutil,hashlib,time
from pathlib import Path
import reconstruct as direct
import reconstruct217 as prefix
import render217
import verify_sources
import verify217

here=Path(__file__).resolve().parent
def plain(f):
    return f.read_bytes().replace(b'\r\n',b'\n')
def sha(b):
    return hashlib.sha256(b).hexdigest()
def put(f,buf):
    if f.exists():
        assert f.read_bytes()==buf,'Unrelated or altered file: '+str(f)
    else:
        with f.open('xb')as stream:stream.write(buf)
def source(n):
    if n==217:
        return plain(here/'prefix217.c')
    assert n==218
    return plain(here/'annotate.c').replace(b'#include "../search.c"',plain(here.parent/'search.c'))

def build(n,folder,tool_dir=None):
    # Keep generated machine code separate from the exported Lean files.
    data=source(n)
    if os.name=='nt':
        # Clang may lower a copy of a Board value to memcpy even with
        # -ffreestanding. Supply it here to avoid a C runtime dependency.
        data+=b"""
void *memcpy(void *dst, const void *src, __SIZE_TYPE__ length) {
  unsigned char *d = dst;
  const unsigned char *s = src;
  for (__SIZE_TYPE__ i=0; i<length; ++i) d[i]=s[i];
  return dst;
}
"""
    else:data=data.replace(b'__declspec(dllexport) ',b'')
    f=folder/('enumerate'+str(n)+'.c')
    put(f,data)
    if os.name=='nt':
        if tool_dir is None:raise ValueError('Specify --tool-dir containing clang.exe and lld.exe')
        out=f.with_suffix('.dll')
        obj=f.with_suffix('.obj')
        commands=[
           [tool_dir/'clang.exe','--target=x86_64-pc-windows-msvc','-O3','-mpopcnt',
            '-ffreestanding','-fno-builtin','-fno-stack-protector','-c',f,'-o',obj],
           [tool_dir/'lld.exe','-flavor','link','/noentry','/nodefaultlib','/dll','/machine:x64',
            '/out:'+str(out),obj]]
    else:
        cc=(tool_dir/'clang')if tool_dir else (shutil.which('clang')or shutil.which('gcc'))
        if not cc:raise RuntimeError('An existing C compiler is required')
        out=f.with_suffix('.so')
        flags=['-dynamiclib']if sys.platform=='darwin'else ['-shared']
        commands=[[cc,'-O3','-fPIC',*flags,f,'-o',out]]
    assert not out.exists(),'Use a fresh build directory for compiler output'
    for cmd in commands:subprocess.run(cmd,cwd=folder,check=True,timeout=120)
    lib=c.CDLL(str(out))
    i=c.c_int
    buf=c.c_void_p
    if n==218:
        lib.solve.argtypes=[buf,buf,i,buf,i,i]
        lib.solve.restype=i
        lib.annotate.argtypes=[buf,buf,i,buf,buf,buf]
        lib.annotate.restype=i
    else:
        lib.prefixes.argtypes=[buf,buf,i,buf,i,buf]
        lib.prefixes.restype=i
    return lib

def numbers(r,n):
    red=[int(v)for v in r['red'].split()]
    blue=[int(v)for v in r['blue'].split()]
    assert len(set(red+blue))==len(red+blue)and all(0<=i<n for i in red+blue)
    assert all(2*b-a not in red for a in red for b in red if a<b)
    start=bytes(1 if q in red else 2 if q in blue else 0 for q in range(n))
    cap=int(r['nodes'])
    assert 0<cap<=90000000 and 0<int(r['pieces'])<500
    return red,blue,start,cap
def words(data):
    return memoryview(data).cast('B').cast('I')

def regenerate218(lib,r,save):
    red,blue,start,cap=numbers(r,218)
    stats=(c.c_int*4)()
    tape=(c.c_ubyte*cap)()
    n=lib.solve(start,tape,cap,stats,23,12)
    assert n==cap,(r['case'],n,cap)
    leaves=int(r['leaves'])
    assert list(stats)==[leaves,cap-2*leaves+1,int(r['depth']),cap]
    splits=bytes(tape).translate(None,b'\xfe\xff')
    assert len(splits)==leaves-1 and sha(splits)==r['SHA256']
    tok=(c.c_uint32*cap)()
    ends=(c.c_uint32*cap)()
    check=(c.c_int*4)()
    assert lib.annotate(start,tape,cap,tok,ends,check)==0 and list(check)==list(stats)
    assert direct.expand(r['case'],red,blue,words(tok),words(ends),save)==int(r['pieces'])
    return leaves,0

def regenerate217(lib,r,save):
    red,blue,start,cap=numbers(r,217)
    stats=(c.c_int*5)()
    tok=(c.c_uint32*cap)()
    mask=(c.c_ubyte*32)()
    n=lib.prefixes(start,tok,cap,mask,1,stats)
    assert n==cap,(r['case'],n,cap)
    assert list(stats)==[int(r[k])for k in ('wins','conflicts','units','depth','nodes')]
    values=[hex(int.from_bytes(bytes(mask),'little'))]if stats[0]else []
    assert values==r['masks'].split()
    tape=words(tok)
    splits=bytes(x for x in tape if x<217)
    assert len(splits)+1==stats[0]+stats[1] and sha(splits)==r['SHA256']
    ends,wins=render217.scan(tape,values)
    result=render217.render(r['case'],red,blue,tape,ends,wins,save)
    assert len(result['records'])==int(r['pieces'])
    return stats[1],stats[0]

def restore(n,lib,out,before=None,after=None,only=None):
    assert n in (217,218)
    out.mkdir(exist_ok=True,parents=True)
    assert sys.byteorder=='little' and c.sizeof(c.c_uint32)==c.sizeof(c.c_int)==4
    is217=n==217
    fixed=prefix.FIXED if is217 else direct.FIXED
    ledger=here/('sources217.tsv' if is217 else 'sources.tsv')
    rows=prefix.rows(ledger)
    wanted={d['module']:d for d in rows}
    assert len(wanted)==len(rows)==(1051 if is217 else 976)
    def save(name,buf):
        assert re.fullmatch('[A-Za-z][A-Za-z0-9]*',name)
        item=wanted.pop(name)
        assert int(item['bytes'])==len(buf) and sha(buf)==item['SHA256'],name
        put(out/(name+'.lean'),buf)
    for mod in fixed:save(mod,plain(here/(mod+'.lean')))
    entries=prefix.rows(here/('cases217.tsv' if is217 else 'seeds218.tsv'))
    assert len(entries)==(24 if is217 else 19)
    total=survivors=0
    for r in sorted(entries,key=lambda d:int(d['nodes'])):
        if only and only!=r['case']:continue
        if before:before(n,r)
        t=time.monotonic()
        a,b=(regenerate217 if is217 else regenerate218)(lib,r,save)
        total+=a
        survivors+=b
        sec=round(time.monotonic()-t,2)
        print(f"{n} {r['case']}: {a:,} contradictions, {b} representatives, {sec}s",flush=True)
        if after:after(n,r,sec)
    if only:
        assert total>0,'Unknown case'
        print('One case only. The output is incomplete.')
        return
    assert not wanted
    assert (total,survivors)==((62704211,1)if is217 else (64111252,0))
    verifier='verify217.py' if is217 else 'verify_sources.py'
    put(out/'sources.tsv',plain(ledger))
    put(out/'cases.tsv',plain(here/('cases217.tsv'if is217 else 'cases.tsv')))
    put(out/verifier,plain(here/verifier))
    for f in ['LICENSE','NOTICE']:put(out/f,plain(here.parent/'upstream'/f))
    assert (verify217 if is217 else verify_sources).load(out)==rows
    print(f'{len(rows)} sources reproduced. Check these files separately with Lean.',flush=True)
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('board',type=int,choices=[217,218])
    parser.add_argument('dest',type=Path,help='new output folder')
    parser.add_argument('--tool-dir',type=Path)
    parser.add_argument('--only',help='single case for a quick build test')
    args=parser.parse_args()
    dest=args.dest.resolve()
    dest.mkdir(parents=True,exist_ok=False)
    obj=dest/'compiler'
    obj.mkdir()
    lib=build(args.board,obj,args.tool_dir.resolve() if args.tool_dir else None)
    restore(args.board,lib,dest/'sources',only=args.only)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions are required.')
    main()
