"""Construct a search tree for the 218-cell endpoint extension."""
import ctypes as c
from pathlib import Path
import time, json
home = Path(__file__).resolve().parent
temp = home.parents[1]/'.local'/'lts21'
def visit(red, blue, ratio=25, bias=4, limit=1800000, name='tree'):
    pos = bytearray(218)
    for r in red: pos[r]=1
    for b in blue:
        assert pos[b]!=1
        pos[b]=2
    stats=(c.c_int*4)()
    out=c.create_string_buffer(limit)
    dll=c.CDLL(str(temp/'search.dll'))
    dll.solve.argtypes=[c.c_char_p,c.c_char_p,c.c_int,c.POINTER(c.c_int),c.c_int,c.c_int]
    t=time.monotonic()
    result=dll.solve(bytes(pos),out,limit,stats,ratio,bias)
    print(name,ratio,bias,result,'leaves/forced/depth/bytes',*stats,round(time.monotonic()-t,3),'s',flush=True)
    if result>0:
        assert result==stats[0]*2-1+stats[1]
        (temp/(name+'.bin')).write_bytes(out.raw[:result])
    return result
if __name__=='__main__':
    from replay import verify, get_tree
    from generate import inputs
    # A fully blue initial 15-term progression is an immediate contradiction.
    assert verify([],range(15),b'')==(1,0,0)
    db=json.loads((home/'targets.json').read_text('utf8'))
    for key in db:
        j,ns,h,body,pairs,red,blue=inputs(int(key))
        text=(home/j['proofFile']).read_text('utf8')
        assert text.startswith('import '+j['module']+'\n')
        assert text.count('theorem OMA.solution : '+ns+'.'+h+' :=')==1
        assert len(text.encode())<=524288
        stats=verify(red,blue,get_tree(text))
        print(j['id'], 'leaves/forced/depth', *stats, flush=True)
