# Four balanced runs at smaller denominators

**Informal computational proof.** No nonempty balanced return of at most four positive runs is possible at an integer denominator \(N\) satisfying \(4N\ge s^2\) if the primitive subtotal is at most 10,000,000. In particular the four-run exclusion in the original problem holds for all \(1\le B\le10,000,001\), since \(s<B\) there. This extends the [earlier check](band.md) to a larger range of denominators and subtotals. Use the reverse chronological list convention of [the problem](problem.md).

## Necessary conditions

Suppose a nonempty list of at most four positive integers is balanced, with both parity sums equal to \(s\), and its fold at the positive integer \(N\) returns 1. Suppose
\[
 4N\ge s^2.
\]
Then the list must have the form \([s-y,x,y,s-x]\), where
\[
 0<x,y<s,\qquad 2x,2y\ge s .
\]
Set \(U=xy,\ V=(s-x)(s-y),\ E=2U-s^2,\ d=x-y\). The following two tests are necessary.
\[
  0<|E|\le 2|d|,\qquad
  Z=U(Ud^2+4EV)\text{ is an integer square}.
\]

One run cannot balance. Two balanced runs have equal lengths and cannot return. Three require \(N(c-a)=ac\) with \(a+c=s\). Since \(a\ne c\), \(0<ac<s^2/4\le N\), impossible.

For four, clear denominators to get
\[
 EN^2=U(dN+V).
\]
In particular \(Z=(2EN-Ud)^2\).

If \(d<0\), then \(E\ge0\) would imply \(2x,2y>s\) and \(V<s^2/4\le N\), contradicting the equation. Thus \(2U<s^2\) and \(0<-E<U(-d)/N<2(-d)\). If \(2x\le s-1\), then
\[
 2xy+2(y-x)=2x(y-1)+2y\le(s-1)(s-2)+2(s-1)<s^2,
\]
again impossible. So both inner runs are at least \(s/2\).

If \(d\ge0\), then \(E>0\), so \(2x,2y>s\). Write \(a=s-x,\ b=s-y\). The key estimate follows by expanding
\[
 \begin{aligned}
 P&=s^2(s^2-4d^2-8V)-E(s^2+8V)\\
 &=2E\big(s(a+b)-4ab\big)+2sab\big(3s-2(a+b)\big)\ge0 .
 \end{aligned}
\]
Here \(2a,2b\le s\) and \(ab=V\). Put \(C=s^4-2ds^2-8V\). If \(E\ge2d+1\), then
\[
 C(2d+1)-2s^2(ds^2+4V)=P+(E-2d-1)(s^2+8V)+s^2>0.
\]
In particular \(C>0\). On the other hand \(4N\ge s^2\) in the cleared equation gives
\[
 s^4 E\le4U(ds^2+4V)=2(s^2+E)(ds^2+4V),
\]
or \(CE\le2s^2(ds^2+4V)\), a contradiction. Integrality gives \(E\le2d\). This also rules out \(d=0\).

These steps are **Lean-verified** in [Proof.lean](Proof.lean) as `Wide.band` and `Wide.interval`. The following steps use separate arithmetic and finite enumeration.

## Coverage

Divide \(s,x,y\) by any common factor \(g\). The new \(E,d,Z\) are the old values divided by \(g^2,g,g^6\), respectively. Thus the inequalities persist, and the integer \(Z/g^6\) is a rational square, hence an integer square. This permits a cap on the primitive subtotal. Swap the inner entries if necessary to ensure \(x>y\). This preserves the tests. Now \(2d<x\) since \(2y\ge s>x\), and \(s^2\le2xy+2d=2x^2-2(x-1)d<2x^2\).

In both passes we enumerate the slightly larger set
\[
  2\le s\le S,\quad s>x>y\ge s/2,\quad 10x\ge 7s,\quad
  0<|E|\le3d,\quad -x<E\le x .
\]
This includes two examples outside the required interval. The enumeration must retain them.

* The [subtotal loop](gpu_band.py) chooses \(s,x\), then \(y=\lfloor(s^2+x)/(2x)\rfloor\). This is equivalent to \(-x<E\le x\), including ties.
* The [inner-run loop](cube.py) chooses \(1\le x\le S,\ x/2<y<x\), then \(s=\lfloor\sqrt{2xy+\min(3d,x-1)}\rfloor\). Indeed \(2xy-\min(x,3d)\le s^2\le2xy+\min(3d,x-1)\), an interval of width less than \(2x<2s+1\). The program checks both integer inequalities defining the square root for every active pair.

Both recheck the ranges. The subtotal loop tests the expression for \(Z\) above, and the inner-run loop tests \((U(x+y)-2sE)^2-4(s^2-U)^3=Z\). They use independent sets of moduli and exact final tests as in [the earlier calculation](band.md). For \(S=10^7\), the integer-width analysis there still holds. In particular \(2xy+3d<3\cdot10^{14}\), both sides of the square root test fit 64 bits and the signed adjustment \(2sE\) has magnitude at most \(2\cdot10^{14}\) on selected pairs. All active \(s\) from the square root fit 32 bits even before the cap check. The shared CUDA driver wrapper performs no pruning.

## Reproduction

Run each block in its own fresh PowerShell from the project root. These runs require the Windows GPU environment described in [the earlier check](band.md). The optional BF_SAVE=1 setting writes new files and refuses to overwrite existing ones. Without it, the programs report coverage and hits in the console.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_FROM='2'
$env:BF_GPU='10000000'
$env:BF_WIDE='1'
$env:BF_SEC='1200'
$env:BF_CHUNK='150000000'
.\lab.cmd Run oeis-a256174
~~~

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_CUBE='10000000'
$env:BF_WIDE='1'
$env:BF_SEC='2400'
.\lab.cmd Run oeis-a256174
~~~

## Results

The [first pass](gpu-band-1-2-10000000.jsonl) reported 11,073,033,655,299 candidates, 2,625 modular survivors and two hits. The table gives all signed rational roots for the two sorted triples, computed by `check.roots` and tested with `check.replay` also after reversing the inner entries and changing the sign of \(N\).

| \(s\) | \(x\) | \(y\) | \(\lvert E\rvert/d\) | \(N\) |
| ---: | ---: | ---: | ---: | ---: |
| 117 | 91 | 75 | 39/16 | −70, −2730 |
| 1160 | 1025 | 656 | 800/369 | −309960, −369/2 |

Both ratios are greater than 2. Their absolute roots are all strictly below \(s^2/4\).

The [second pass](cube-wide-10000000.jsonl) independently counted the same 11,073,033,655,299 candidates, with 12 modular survivors and exactly the same two hits. Both runs exited successfully. The [saved-file audit](audit_wide.py) checks the ranges, counts and examples again with integer matrix calculations. Run it with `$env:BF_AUDIT_WIDE='1'` and `.\lab.cmd Run oeis-a256174` under the same CPU controls. Reproducing the exclusion requires the two full enumerations above.
