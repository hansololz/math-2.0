"""Generate a temporary kernel benchmark for finite greedy verification."""
from pathlib import Path
from audit import profiles
from escapes import data
import sys
def mk(n,mode):
    root=Path(__file__).resolve().parent
    assert 1<=n<=12 and mode in ('binary','packed','narrow')
    source=(root/"Proof.lean").read_text(encoding="utf8").split('namespace Binary.Trace')[-1]
    code='import Mathlib.Data.Nat.Bitwise\nnamespace Binary.Trace\ndef free '+source.split('def free ')[1].split('lemma covers')[0]
    code+='''
def index : ℕ → ℕ → ℕ
  | 0, _ => 0
  | k+1, x =>
    let y := x >>> (2^k : ℕ)
    if y == 0 then index k x else (2^k : ℕ) + index k y

def pick (w x a : ℕ) :=
  let b := free x w
  let u := b ^^^ (b &&& a)
  index w (u ^^^ (u &&& (u-1)))

def valid (w x a y : ℕ) : Bool :=
  decide (y < 2^w) && (y &&& x == 0) && !(a.testBit y) &&
    (((free x w &&& (((1 : ℕ) <<< y) - 1)) ||| a) == a)

def run (w goal : ℕ) : ℕ → ℕ → ℕ → ℕ → ℕ → Bool
  | 0, n, _, _, _ => decide (goal < n)
  | l+1, n, prev, x, a =>
    let y := pick w x a
    if valid w x a y then
      if x+1 == 2^n then
        if decide (n ≤ y / 2^n) && decide (n ≤ prev / 2^n + 1)
        then run w goal l (n+1) x y (a ||| ((1 : ℕ) <<< y)) else false
      else run w goal l n x y (a ||| ((1 : ℕ) <<< y))
    else false
'''
    t,*_=profiles()
    size=t[n]['s']+1
    w=t[n]['max'].bit_length()
    extra=''
    if mode=='packed':
        f=data(22);a=[0];value=0
        for i in range(size):
            y=f[a[-1]]
            assert y<1<<w
            a.append(y)
            value|=y<<(i*w)
        assert a[-2]==(1<<n)-1
        extra=f' 0x{value:x}'
        code=code.replace('ℕ → Bool','ℕ → ℕ → Bool').replace('_, _, _ =>','_, _, _, _ =>').replace('prev, x, a =>','prev, x, a, bits =>').replace('let y := pick w x a','let y := bits % 2^w').replace('<<< y))','<<< y)) (bits >>> w)')
    if mode=='narrow':
        code=code.replace('let y := pick w x a','let y := pick (min w ((Nat.log2 a).log2 + 2)) x a').replace('free x w &&&','free x (Nat.log2 y + 1) &&&')
    code+=f'''
set_option maxHeartbeats 80000000 in
set_option maxRecDepth 50000 in
example : run {w} {n} {size} 1 0 0 1{extra} = true := by decide +kernel
end Binary.Trace
'''
    (root.parents[1]/'.local'/'a352923'/f'bench{n}{mode}.lean').write_text(code,encoding='utf8')
if __name__=='__main__':mk(int(sys.argv[1]),sys.argv[2])
