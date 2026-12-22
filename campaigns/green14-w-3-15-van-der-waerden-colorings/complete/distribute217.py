"""Package the alternate proof only after the 24 cases, roots and reconstruction pass."""
import json,zipfile,time,hashlib,sys
from batch import gate,stamp,digest,home,p as work,deadline
from prepare217 import seeds,unpacked,scratch,write
from batch217 import audit
from reconstruct217 import FIXED,rows,sha
from verify217 import validate_log,load

def file_sha(f):
    with f.open('rb')as handle:return hashlib.file_digest(handle,'sha256').hexdigest()

def package(target,files):
    assert all('/'not in name and '\\'not in name and '..'not in name for name in files)
    if not target.exists():
        tmp=target.with_suffix('.partial')
        with zipfile.ZipFile(tmp,'w')as out:
            for k,v in sorted(files.items()):
                assert time.time()<deadline-300
                data=v.read_bytes() if not isinstance(v,bytes)else v
                out.writestr(zipfile.ZipInfo(k),data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=4)
        tmp.rename(target)
    with zipfile.ZipFile(target)as check:
        assert sorted(check.namelist())==sorted(files)
        for k,v in files.items():
            assert time.time()<deadline-150
            assert check.read(k)==(v.read_bytes()if not isinstance(v,bytes)else v)
    stamp(f'{target.name} {target.stat().st_size} bytes, {len(files)} items compared against all originals. SHA-256 {file_sha(target)}.')

def inspect():
    stamp('Audit 217 classification archives against compiled sources. '+gate(3))
    assert len(list(scratch.glob('*.ok.json')))==24
    a=load(unpacked)
    assert len(a)==1051 and a==rows(home/'sources217.tsv')
    assert (seeds/'sources.tsv').read_bytes()==(home/'sources217.tsv').read_bytes()
    assert (seeds/'cases.tsv').read_bytes()==(home/'cases217.tsv').read_bytes()
    assert sum(int(r['wins'])for r in rows(seeds/'cases.tsv'))==1
    for key in rows(seeds/'cases.tsv'):
        assert key['SHA256']==digest(seeds/(key['case']+'.splits'))
    for file in ['reconstruct217.py','verify217.py','render217.py']:
        assert (seeds/file).read_bytes()==(home/file).read_bytes()
    for r in a:
        mod=r['module']
        lean=work/(mod+'.lean')
        assert sha(lean.read_bytes())==r['SHA256'] and lean.read_bytes()==(unpacked/lean.name).read_bytes()
        assert (work/(mod+'.olean')).stat().st_size
        txt=(work/(mod+'.log')).read_text('utf8')
        validate_log(mod,r['reports'],txt)
        if mod in FIXED:
            assert (home/lean.name).read_bytes()==lean.read_bytes()==(seeds/lean.name).read_bytes()
            if txt:write(home/(mod+'.report.txt'),txt.encode())
    stamp(f'Checked all 1051 matching file hashes and reports, total {sum(int(r["bytes"])for r in a)} source bytes.')
    return a
def run():
    table=inspect()
    base={name:seeds/name for name in ['cases.tsv','sources.tsv','verify217.py','LICENSE','NOTICE']}
    base['README.md']=(home/'Guide217.md').read_bytes()
    dest=work.parent/'bundles'
    thin=base.copy()
    thin.update({k:seeds/k for k in ['render217.py','reconstruct217.py']})
    thin.update({k+'.lean':seeds/(k+'.lean')for k in FIXED})
    thin.update({f.name:f for f in seeds.glob('*.splits')})
    assert len(thin)==44
    package(dest/'Green14-splits-217.zip',thin)
    stamp('Create complete length 217 source archive. '+gate(3))
    full=base.copy()
    full.update({r['module']+'.lean':unpacked/(r['module']+'.lean')for r in table})
    assert len(full)==1057
    package(dest/'Green14-classification-217.zip',full)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required.')
    try:run()
    except Exception as exc:
        stamp('217 distribution tool interruption '+type(exc).__name__+' '+str(exc)[:190])
        raise
