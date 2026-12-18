"""Compare exact #print types and #print axioms to the local Lean audit.
Pass the saved full output after the launcher has exited successfully.
"""
from hashlib import sha256
from pathlib import Path
import re
from sys import argv

HERE=Path(__file__).resolve().parent


def read_output(path):
    raw=path.read_bytes()
    s=raw.decode('utf-16' if raw[:2]==b'\xff\xfe' else 'utf-8-sig').replace('\r\n','\n')
    assert not re.search(r'error:|warning:|sorryAx|failed',s)
    reports=re.findall(r"^'Lowell\.(\w+)' (depends on axioms: \[[^\]]+\]|does not depend on any axioms)",s,re.M)
    statements=re.findall(r'^theorem Lowell\.(\w+) : (.*?) :=\n',s,re.M|re.S)
    names={n for n,value in reports}
    assert names=={n for n,value in statements} and len(names)==len(reports)==len(statements)
    for n,value in reports:
        expected='depends on axioms: [propext, Classical.choice, Quot.sound]'
        if n=='value625':
            expected='does not depend on any axioms'
        if n in ('small_three_blocks','covered_progression'):
            expected='depends on axioms: [propext]'
        assert expected==value,(n,value)
    return dict(statements)


def source_digest():
    return sha256((HERE/'Proof.lean').read_text(encoding='utf-8').encode('utf-8')).hexdigest()


def compare(path,preview=False):
    actual=read_output(path)
    doc=(HERE/'lean-audit.md').read_text(encoding='utf-8')
    printed=dict(re.findall(r'^### (\w+)\n\n```lean\n(.*?)\n```',doc,re.M|re.S))
    assert len(printed)>=116
    for n,value in printed.items():
        assert actual[n]==value,n
    print('Matched',len(printed),'statements. Axiom reports',len(actual))
    digest=source_digest()
    print('LF source SHA-256',digest)
    if preview:
        for n,value in actual.items():
            if n not in printed:
                print('###',n)
                print('\n```lean\n'+value+'\n```\n')
    else:
        assert printed==actual and digest in doc


if __name__=='__main__':
    assert __debug__ and len(argv) in (2,3)
    compare(Path(argv[1]),argv[2:]==['--preview'])
