"""Recreate an independent local Lean file using the exact pinned hypothesis."""
from pathlib import Path
from hashlib import sha256
from generate import inputs,home
import sys,re

def stage(i, path):
    j, ns, h, body, _, _, _=inputs(i)
    proof=(home/j['proofFile']).read_bytes()
    assert len(proof)<=524288
    first,rest=proof.decode('utf8').split('\n',1)
    assert first=='import '+j['module']
    assert rest.count('OMA.solution')==1
    assert 'theorem OMA.solution : '+ns+'.'+h+' :=' in rest
    assert 'OMA.disproof' not in rest and '"' not in rest
    assert not re.search(r'\b(?:sorry|axiom|admit|native_decide|unsafe|partial|sorryAx|run_cmd|implemented_by)\b|^#',rest,re.M)
    local=f'import Mathlib\n\nnamespace {ns}\n\ndef {h} : Prop :=\n  {body}\n\nend {ns}\n'
    local+=rest+f'\n#print {ns}.{h}\n#print OMA.solution\n#print axioms OMA.solution\n'
    path.write_text(local,encoding='utf8',newline='\n')
    print(i,j['id'],len(proof),sha256(proof).hexdigest())

if __name__=='__main__':
    stage(int(sys.argv[1]),home/'Proof.lean')
