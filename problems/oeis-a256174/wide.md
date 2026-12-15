# Four balanced runs at smaller denominators

**Informal computational proof.** No nonempty balanced return of at most four positive runs is possible at an integer denominator \(N\) satisfying \(4N\ge s^2\) if the primitive subtotal is at most 60,000,000. In particular the four-run exclusion in the original problem holds for all \(1\le B\le60,000,001\), since \(s<B\) there. This extends the [earlier check](band.md) to a larger range of denominators and subtotals. Use the reverse chronological list convention of [the problem](problem.md).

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

These steps are **Lean-verified** in [Proof.lean](Proof.lean) as `Wide.band` and `Wide.interval`.

## Coverage

The reduction to the integer search is **Lean-verified** in [Proof.lean](Proof.lean). In the namespace `Boomerang.Wide`, `scaled_hit` proves the square and interval conditions after dividing by any positive common scale, allowing either ordering. `coverage` gives this implication directly for a balanced return. `Hit` includes both square formulas, the stricter bound \(|E|\le2d\), and the integer inequalities that identify each rounding operation below. `bounded` excludes a return of subtotal at most \(S\) **assuming** there are no hits up to \(S\). The finite enumeration discharging this assumption is outside Lean.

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

## Extension through 30,000,000

Both passes were continued with \(L=10{,}000{,}001\le s\le S=30{,}000{,}000\). The first walks the new subtotals directly. In the second start at \(x=\lceil 7L/10\rceil\). Since \(|2x(x-d)-s^2|\le x\), a necessary interval for the difference is
\[
 x-\frac{S^2+x}{2x}\le d\le x-\frac{L^2-x}{2x}.
\]
Both bounds increase with \(x>0\), so the lower bound at the first \(x\) in a group and the upper bound at the last cover the whole group. The kernel also checks the lower and upper limits on \(s\) itself. For a split test through 1,300, the two sides at each of six different cut points had counts, modular survivors and exact hits adding up to the unsplit run. On \(1{,}001\le s\le2{,}000\), direct Python enumeration and the split inner-run kernel agreed on 331,461 and the single hit at 1,160.

All active square-root targets are below \(2S^2+S<1.81\cdot10^{15}\). The integer checks bounding the square root and the signed adjustment \(2sE\) fit 64 bits. The latter has absolute value at most \(2S^2\) on selected pairs. Both passes keep the same moduli, with reduced products bounded as in [band.md](band.md). The whole discriminant is evaluated in arbitrary precision on each modular survivor. The second kernel schedules at most 100 million active pairs per launch, the first at most 150 million slots, both well inside the unsigned counter limit.

| New range only | Candidates | Modular survivors | Square hits |
|---|---:|---:|---:|
| [Subtotal pass](gpu-band-1-10000001-30000000.jsonl) | 88,584,343,401,249 | 20,302 | 0 |
| [Inner-run pass](cube-wide-10000001-30000000.jsonl) | 88,584,343,401,249 | 160 | 0 |

Together with the first range this gives **99,657,377,056,548** candidates in each enumeration and just the two out-of-range examples above. Each of the two new searches and the combined saved-file audit exited successfully.

Reproduce the additional searches in separate shells at the project root. Omit `BF_SAVE` to avoid overwriting existing result files.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=12
$env:BF_FROM='10000001'
$env:BF_GPU='30000000'
$env:BF_WIDE='1'
$env:BF_CHUNK='150000000'
$env:BF_SEC='5400'
.\lab.cmd Run oeis-a256174
~~~

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=12
$env:BF_MIN_S='10000001'
$env:BF_CUBE='30000000'
$env:BF_WIDE='1'
$env:BF_SEC='13000'
.\lab.cmd Run oeis-a256174
~~~

To check just the four saved files and replay the hits use `BF_AUDIT_WIDE=30000000` and `.\lab.cmd Run oeis-a256174` under mask 3.

## Extension through 40,000,000

Both searches continued with \(30000001\le s\le40000000\). The inner-run lower cutoff on \(x\) was 21,000,001. The same arithmetic bounds apply with \(S=40000000\). In particular \(2S^2+3S<3.21\cdot10^{15}<2^{52}\), \(2s|E|\le2S^2\) on selected pairs, and \(3d,10x\) fit unsigned 32-bit integers. The kernels check the corresponding floor inequalities for square roots. The prior small controls passed in the two runs.

| Additional range | Candidates | Modular survivors | Square hits |
|---|---:|---:|---:|
| [Subtotal pass](gpu-band-1-30000001-40000000.jsonl) | 77,511,310,480,885 | 17,871 | 0 |
| [Inner-run pass](cube-wide-30000001-40000000.jsonl) | 77,511,310,480,885 | 126 | 0 |

Both enumerations and the saved-file audit completed successfully. The full count through 40 million is **177,168,687,537,433** per method. The two hits at 117 and 1,160 still lie outside the necessary inequalities. The [formal reduction](Proof.lean) leaves the finite no-hit hypothesis to these searches.

Use the two commands immediately above in separate fresh shells, changing the initial subtotal in each to 30000001 and the upper limit to 40000000. Keep the wide and chunk settings. The six-file check uses `BF_AUDIT_WIDE=40000000` and `.\lab.cmd Run oeis-a256174` with mask 12.

## Extension through 60,000,000

The two searches covered \(40000001\le s\le60000000\). The subtotal pass resumed at \(43700001\) after its first 37 complete blocks. The second pass used \(28000001\le x\le60000000\).

For a block \(l\le x\le r\), the inner-run search restricts \(d=x-y\) using
\[
 x-\left\lfloor\frac{S^2+x}{2x}\right\rfloor
 \le d\le
 x-\left\lceil\frac{L^2-x}{2x}\right\rceil
\]
with \(L=40000001,\ S=60000000\). Both sides increase with \(x\), so the lower bound at \(l\) and the upper bound at \(r\) cover the block. These inequalities use only \(-x<E\le x\) and the range of \(s\). Padding the last group of threads can test extra differences. The kernel rechecks the range before counting.

At this size \(2S^2+3S<2^{53}\). The square-root input is exactly representable in binary64, and the kernel checks the result using both integer floor inequalities. The selected signed adjustment satisfies \(2s|E|\le2S^2\). The products \(10x,7s,3d\) fit in 32 bits. The [earlier modular bounds](band.md) remain valid, including \((U\bmod m)(x+y)\le180000\cdot 2S\) in the second kernel. The small square hits and range-splitting controls were recovered.

| Additional range | Candidates | Modular survivors | Square hits |
|---|---:|---:|---:|
| [Subtotal through 43,700,000](gpu-band-1-40000001-60000000.jsonl) | 34,292,112,050,651 | 7,885 | 0 |
| [Subtotal from 43,700,001](gpu-band-1-43700001-60000000.jsonl) | 187,168,786,820,193 | 43,162 | 0 |
| [Inner-run pass](cube-wide-40000001-60000000.jsonl) | 221,460,898,870,844 | 366 | 0 |

The nine-file audit matched the two counts for every subtotal range and replayed both earlier square hits. Each pass now covers **398,629,586,408,277** tuples. The only two hits still violate \(|E|\le 2d\).

To reproduce the extension, use the subtotal and inner-run commands above with the initial subtotal set to 40000001, upper limit set to 60000000 and time budgets of 12000 and 16500 seconds respectively. The subtotal run can equivalently be split after 43700000. To audit the saved files in a fresh shell, use `$env:BF_AUDIT_WIDE='60000000'` and `.\lab.cmd Run oeis-a256174` on mask 12.
