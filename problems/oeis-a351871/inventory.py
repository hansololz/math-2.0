"""Index local research artifacts. Run with --update to refresh, otherwise check."""
from pathlib import Path
from hashlib import sha256
from collections import defaultdict
import ast
import sys
import re

def digest(p):
    h=sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(1048576),b''):h.update(chunk)
    return h.hexdigest()

def files():
    return sorted((p for p in Path('.').iterdir() if p.is_file()),key=lambda p:p.name.lower())

def generate():
    groups=defaultdict(list)
    sums=[]
    names={'.md':'Notes, reports and handoff','.lean':'Formal proof','.py':'Python programs',
           '.cs':'Managed C# sources','.ps1':'Native Windows runners','.txt':'Transcripts and computation logs',
           '.json':'Certificate data','.sha256':'Checksums','.gitignore':'Workspace settings'}
    for p in files():
        if p.name in ('inventory.md','artifacts.sha256'):continue
        if p.name=='todo.txt':continue  # regenerable, deliberately optional
        if p.suffix!='.md':sums.append(digest(p)+'  '+p.name)
        groups[names.get(p.suffix or p.name,'Other files')].append(p)
    Path('artifacts.sha256').write_text('\n'.join(sums)+'\n',encoding='ascii')
    groups['Checksums'].append(Path('artifacts.sha256'))
    out=['# A351871 local artifact index','',
         'Start with [report](report.md), [verification](verification.md), [log](log.md) and [resume](resume.md).',
         'All retained top-level files except this index and the optional generated scratch file are linked below. The interpreter cache is omitted. Exploratory and failed runs remain here for provenance. Consult the report for accepted bounds.',
         'The scratch file [todo.txt](todo.txt) is optional and ignored by Git. Regenerate it as described in [scale.md](scale.md). Its hash is in [windows.sha256](windows.sha256).',
         'The [manifest](artifacts.sha256) covers code, transcripts, certificates and settings. It excludes evolving Markdown notes, itself and the optional scratch file. Run the project Python on inventory.py without flags to check it. The --update option recreates the manifest and this page, so do not use it to test file integrity.','']
    for label in names.values():
        if not groups[label]:continue
        out.extend(['## '+label,''])
        for p in groups[label]:
            out.append('* ['+p.name+']('+p.name+')')
        out.append('')
    Path('inventory.md').write_text('\n'.join(out),encoding='ascii')

def check():
    names=set()
    for line in Path('artifacts.sha256').read_text(encoding='ascii').splitlines():
        h,f=line.split('  ')
        assert f not in names
        assert digest(Path(f))==h,f
        names.add(f)
    assert names=={p.name for p in files() if p.suffix!='.md' and p.name not in ('todo.txt','artifacts.sha256')}
    count=links=0
    for p in files():
        if p.suffix=='.py':
            ast.parse(p.read_text(encoding='utf-8-sig'),filename=p.name)
            count+=1
        if p.suffix=='.md':
            for link in re.findall(r'\]\(([^\s)]+)\)',p.read_text(encoding='utf-8-sig',errors='replace')):
                if '://' in link or link=='todo.txt':continue
                assert Path(link.split('#')[0]).exists(),(p,link)
                links+=1
    print('verified',len(names),'hashes',count,'Python syntax checks',links,'local links')
if __name__=='__main__':
    assert __debug__ and Path('Proof.lean').exists() and Path('scale.md').exists()
    if sys.argv[1:]==['--update']:generate()
    else:assert len(sys.argv)==1
    check()

