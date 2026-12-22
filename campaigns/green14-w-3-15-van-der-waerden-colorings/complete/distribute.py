"""Distribution of checked Lean sources. Keep solver data separate from proofs."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,io,json,shutil,sys,zipfile,os
from verify_sources import sha,validate_log,load
from audit_reports import work,home,inspect,labels
from batch import gate,stamp

def csvbytes(head,rows):
    s=io.StringIO()
    f=csv.writer(s,delimiter='\t',lineterminator='\n')
    f.writerows([head]+rows)
    return s.getvalue().encode('utf8')

def units():
    yield 'Kernel218','walk_sound,block,fork'
    yield 'Controls218','twoBranches,wrongSingleton,avoidPartners'
    yield 'Connect218','W218.lower_witness,W218.conclude'
    yield 'Cover218','coverage'
    for k in labels:
        info=json.loads((work/(k+'.index.json')).read_bytes())
        for r in info['records']:yield r['tag'],'done'
        yield 'C'+k,'C'+k
    yield 'GreenFourteen','W_3_15'

def readme(count,total):
    return f"""# A local Lean proof of W(3,15) = 218

The root is Green14.W_3_15 in GreenFourteen.lean. All {count:,} Lean source
files are included. This archive contains no compiled modules. The proof
uses Mathlib for the arithmetic progression definitions and the bridge to W.
The case checker itself imports only Init.

The certificate has {total:,} terminal contradictions in 19 classes. Cover218
proves coverage by orienting a coloring under reversal. Kernel218 proves that
the verifier is sound for an arbitrary stream of hints. A file beginning
with P contains one part of the proof. Its ending theorem is called done.
The corresponding class module C joins the pieces. Connect218 contains the
exact definitions, the 217-cell lower bound, and the translation to the
interval in the problem. Controls218 gives positive and negative tests.
These tests are separate from the root proof.

## Verification

Review the files before executing. Use Python 3.11 or later and an existing
Lean 4.36.0 project with its matching Mathlib. Start in the project root
in a Lake environment. The Windows commands below assume the paths from
the math-2.0 workspace. Replace the example input folder with this extracted
directory. Keep the output directory fresh. The first command only checks
file hashes and structure. The second also compiles each file in order,
records its printed statements and axiom reports, and checks them. This
is a lengthy CPU job. It intentionally uses one Lean worker.

~~~powershell
[Diagnostics.Process]::GetCurrentProcess().ProcessorAffinity = 15
$env:LEAN_NUM_THREADS = '1'
$env:PYTHONUTF8 = '1'
$proof = (Resolve-Path .local/verify218/verify_sources.py).Path
$v = (Resolve-Path .local/venv/Scripts/python.exe).Path
& $v $proof
Push-Location .local/mathlib
try {{ lake env $v $proof --compile ../build218 }} finally {{ Pop-Location }}
~~~

Axiom reports must use only propext, Classical.choice and Quot.sound.
The build target must have no premises. The original statement is at
https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/14.lean#L214
The declarations here are copied from the pinned sources with no import of
the unfinished theorem. This local distribution differs from the 4.33.1
site build and does not establish acceptance or points on Left to Solve.

## Prior work

The numerical value was known. See Ahmed, Kullmann and Snevily, Table 1,
https://arxiv.org/pdf/1102.5433 . For the adapted checker, authors,
definitions and argument about finite intervals see source citations
in Kernel218.lean and Connect218.lean. LICENSE and NOTICE accompany them.
"""

def distribution():
    state=gate(4)
    stamp('Audit and package complete independent certificate. '+state)
    results=[inspect(k)for k in labels]
    assert len(results)==19 and all(r[-1]for r in results)
    stats=csvbytes(['Class','Pieces','Leaves','Units','Depth','Checked pieces',
            'Checked leaves','Worker seconds','Peak working set','Joined'],results)
    refs=list(units())
    listing=[]
    out=work.parent/'bundles'/'Green14-independent-218.zip'
    assert not out.exists(),out
    scratch=work/'final-distribution.part'
    with zipfile.ZipFile(scratch,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=3) as z:
        for mod,rep in refs:
            s=(work/(mod+'.lean')).read_bytes()
            if (home/(mod+'.lean')).exists():assert s==(home/(mod+'.lean')).read_bytes()
            msg=(work/(mod+'.log')).read_text('utf8')
            validate_log(mod,rep,msg)
            listing.append([mod,len(s),sha(s),rep])
            z.writestr(mod+'.lean',s)
        metadata=dict()
        for path in [home.parent/'upstream/LICENSE',home.parent/'upstream/NOTICE',home/'verify_sources.py']:
            metadata[path.name]=path.read_bytes()
        metadata['sources.tsv']=csvbytes(['module','bytes','SHA256','reports'],listing)
        metadata['cases.tsv']=stats
        metadata['README.md']=readme(len(refs),sum(r[2] for r in results)).encode('utf8')
        for f,text in metadata.items():z.writestr(f,text)
    with zipfile.ZipFile(scratch) as z:
        assert len(z.namelist())==len(listing)+len(metadata)
        for mod,n,h,rep in listing:
            blob=z.read(mod+'.lean')
            assert len(blob)==n and sha(blob)==h
        for f,text in metadata.items():assert z.read(f)==text
    scratch.rename(out)
    for name in ('cases.tsv','sources.tsv'):(home/name).write_bytes(metadata[name])
    with out.open('rb') as handle:h=hashlib.file_digest(handle,'sha256').hexdigest()
    stamp(f'Proof sources {out.name} {out.stat().st_size} bytes, {len(refs)} modules, SHA256 {h}')
if __name__=='__main__':distribution()
