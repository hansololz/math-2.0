"""Replay generated groups from scratch before spending time in Lean."""
import json
import sys
from generate import inputs, home, temp
from replay import verify, get_tree
from controls import check_start, check_board

def check(i):
    root=home/'groups'/str(i)
    for num in json.loads((root/'targets.json').read_text('utf8')):
        j,ns,h,body,pairs,red,blue=inputs(int(num))
        raw=(temp/'small'/j['proofFile']).read_bytes()
        assert len(raw)<=524288 and raw.startswith(('import '+j['module']+'\n').encode())
        src=raw.decode('utf8')
        check_start(j,src)
        print(num,verify(red,blue,get_tree(src)),len(raw),flush=True)

if __name__=='__main__':
    check_board()
    for s in sys.argv[1:]:
        check(int(s))
