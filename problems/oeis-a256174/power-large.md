# Excluding four runs for cofactors through 3,500

**Informal computational proof.** If \(B\) or \(B+1\) is \(m p^e\) for \(1\le m\le3500\), \(p\) prime and \(e\ge1\), no nonempty positive balanced list with at most four runs and subtotal \(s<B\) returns at \(N=B(B+1)\). This extends the [cofactor 100 result](power-check.md) for the same lengths. The extra restrictions in the tracker step are unnecessary for this family.

## Common reduction

Use the proof in [power-check.md](power-check.md) through its two-position projection, with cutoff \(C=5\,000\,000\) instead of 20,000. Here are the parameters and the scope of the two new checks.

1. Absorb factors of \(p\) from \(m\) into \(q=p^e\). Divide all runs, \(s\) and \(N\) by the common power \(g=\gcd(q,a,x,y,b)\), and set \(D=q/g\). Reverse the list and negate the new \(N\) for the \(B+1\) case. Write \(L=mD\), and below use the scaled letters. The signed denominator is \(n=L(1\pm Lg)\), with \(13g<L\). The four positions, numbered from zero, are \([a,x,y,b]=[s-y,x,y,s-x]\). They satisfy \(s<L,\ s/2\le x,y<s\), and
\[
 E n^2=xy((x-y)n+ab),\qquad E=2xy-s^2,\qquad 0<2|E|\le |x-y|.
\]
2. The [two discriminant calculations](band.md) exclude \(s\le C\). Hence \(D>C/m\ge2m\). The two lowest denominator positions \(i,j\) have respective entries \(uD,vD/J\), where \(J\mid D,\ J<D\) and \(p\nmid v\) when \(J>1\). At a position of denominator \(F=1,J\), the positive numerator is less than \(mF\), or less than \(mF/2\) at an endpoint.
3. Write \(\sigma=(-1,0,0,1),\ A=u+\sigma_i m\). The projection requires
\[
 D\mid R=A(v+\sigma_j mJ)+[|i-j|=1]Jm^2,\qquad 0<|R|<3m^2J.
\]
For \(J=1\) take all \(i<j\), allowing every dividing prime power \(D>C/m\) with \(p\nmid m\). For \(J>1\), the singleton projection at \(J\) gives \(J\mid A\). The positions must be adjacent, as otherwise \(D\mid A\) contradicts \(0<|A|<2m\). Write \(D=Jk\) and divide \(R\) by \(J\). Since \(p\mid k\) and \(p\nmid m\), \(p\nmid A/J\). Thus \(J\) is the entire power of \(p\) in \(|A|\). We need \(k\mid R/J\) and \(k<3m^2\).

The CPU and GPU programs both start here. Each pair must pass its own remaining tests for a solution to exist.

## Completing a pair by the size bounds

[PowerBand.cs](PowerBand.cs) enumerates the divisors in step 3. For \(J>1\) it solves
\[
 v\equiv -(A/J)^{-1}m^2-\sigma_j mJ\pmod{k}
\]
for every eligible \(k\), traversing that progression to the numerator cap. To reconstruct the other entries it uses the following rules, allowing a reversal since the square-discriminant test is symmetric.

* Given \(a,y\), the subtotal is \(s=a+y\). The other inner run \(x\) is the nearest integer to \(s^2/(2y)\), because \(|E|\le|x-y|/2<y\).
* Given \(a,b\), put \(h=s-a-b\). Then \(E=h^2-a^2-b^2\). The endpoint bounds give \(h\ge0\). If \(h<\max(a,b)=m\), then \(-E\ge m^2-(m-1)^2+1=2m>|a-b|/2\), impossible by the band. Thus \(h\ge m\) and \(h=\lfloor\sqrt{a^2+b^2+\lfloor|a-b|/2\rfloor}\rfloor\). The radicand is between \(h^2\) and \(h^2+|a-b|<(h+1)^2\).
* Given \(x,y\), recover \(s\) by the square root in [band.md](band.md).
* Given \(a,x\), use \(E=x(x-2a)-b^2\) and \(x-y=a-b\). Both \(a,b\le x\), hence \(|E|\le x/2\). If \(2a>x\) this is impossible. Otherwise try all positive integers \(b\) whose squares are within \(x/2\) of \(x(x-2a)\) and satisfy \(C<x+b<L\).

Recheck the sizes and the exact band. The discriminant must be a square. Test it first modulo the listed moduli and then by integer square root. The program uses checked arithmetic. With \(m\le1500,\ J<2m,\ k<3m^2\) we have \(L<6m^4\). For \(L\le 2^{30}\), the pair-recovery products fit signed 64 bits. Larger products fit the 96-bit integer significand of a decimal at scale zero, since \(2(6\cdot1500^4)^2<2^{96}\). Square root guesses are adjusted against both exact bounding squares, and the rounded division is checked by multiplication. The modular operations use signed 64-bit arithmetic with each residue below 221,761 in magnitude and products bounded by five times the cube of that bound. The final exact test uses arbitrary precision.

## Testing the exact signed denominator

[power_gpu.py](power_gpu.py) instead tries all \(v\) up to the appropriate bound, and finds the allowed \(k\) by repeated division of \(|R/J|\) by \(p\) for \(J>1\). For \(J=1\) it factors \(|R|\) with an independently generated divisor table. The remaining possible \(g\) are all powers \(p^z,\ z\ge0,\ 13g<L\). Both signs of \(n\) are tested. For equal parity positions the two fixed runs sum to the subtotal, so the checker first tests \(C<s<L\) in this case.

Take the earlier of the two remaining positions as variable and determine the last by balance. Substitution in \(E n^2-xy((x-y)n+ab)\) gives a polynomial of degree at most two. Only two factors in the fourfold product can vary. If both inner factors vary their difference is constant. An integer root requires the discriminant to be an integer square, including when the leading coefficient is zero. For the modular test divide *all* runs and the denominator by \(k\), obtaining the fixed values \(uJ,v\) and denominator \(mJ(1\pm Lg)\). The variable after scaling may be rational. By homogeneity the discriminant scales by \(k^{-6}\), so it must still be a square as it is integral.

The six factorizations in the function residue can be checked by expanding the quadratic and computing its discriminant. In every placement take the fixed values in order of position. The code reduces these and the denominator modulo products below 50,000 before evaluating factors of degree at most three, reducing again between products. All these operations fit signed 64 bits. In the pair generator \(|R/J|<3m^2\), and \(D=Jk\) and \(L=mD\) are computed in 64 bits. A job covers at most 131,072 values of \(v\). At most \(65\,000\,000+131\,072\) values occur in a batch. For each, there are at most 22 prime-power divisors counting exponents, since \(|R/J|<2^{23}\). Thus the candidate count fits unsigned 32 bits. Oversized batches are split and rechecked. At most three million pairs enter one screening launch, with fewer than 96 signed tests per pair. A full output buffer cannot silently discard a witness. Surviving equations would be interpolated and tested by Python in the original integer units.

## Audit and reproduction

For the small subtotals see [band.md](band.md). For the remaining calculation use a fresh PowerShell process per block from the project root, after the readiness checks. The first uses the installed Windows C# compiler and the second the same GPU setup as the small-subtotal check.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_POWER_BAND='1500'
$env:BF_CUT='5000000'
$env:BF_SEC='900'
.\lab.cmd Run oeis-a256174
~~~

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_POWER_GPU='1500'
$env:BF_CUT='5000000'
$env:BF_SEC='1800'
.\lab.cmd Run oeis-a256174
~~~

Both checks require zero exit status and the final Completed line. The CPU run on 2026-12-14 was split at 350, using BF_MFROM=351 for the rest. GPU [counts by groups of 25](power-gpu-1-1500-5000000.jsonl) were saved with BF_SAVE=1. The six columns are first and last cofactor, pairs, pairs with \(J=1\), signed quadratics, and modular survivors.

| Cofactors | Pairs | \(J=1\) | CPU discriminants in the band | GPU signed quadratics |
|---|---:|---:|---:|---:|
| 1–350 | 13,873,429 | 4,699,607 | 10,790,850 | 117,457,860 |
| 351–1,500 | 6,269,058,616 | 1,212,100,932 | 3,042,015,442 | 93,457,555,768 |
| Total | 6,282,932,045 | 1,216,800,539 | 3,052,806,292 | 93,575,013,628 |

Neither calculation had a modular survivor. Both matched the earlier 1,717,540 pairs when run with cutoff 20,000 through cofactor 100. The GPU reproduced all 20,169,670 signed quadratics from the previous checker and all 30 positive placement controls from five examples outside the target.

## Larger cofactors with the 40-million cutoff

The additional checks use \(C=40000000\) from [the wide search](wide.md). This proof uses only its necessary conditions, which apply after scaling. As before, absorb any prime factors shared with the cofactor into the prime power. Thus reducing an original cofactor to at most 1500 is covered separately above. For \(m\le3500\) the inequality \(C>2m^2\) still holds.

For the CPU search \(L<6m^4<2^{50}\). Up to \(L=2^{46}\) the scale-zero decimal expressions for the larger squares fit 96 bits since \(2L^2+L<2^{96}\). Above this threshold the code uses arbitrary-precision integers for the square and root calculations. Only adjacent placements are possible there since \(J=1\) implies \(L<3m^3\). A guard aborts if this fails. Any guess for a square root is corrected using exact integer comparisons.

The GPU search uses \(|R/J|<3m^2<2^{26}\), permitting at most 25 prime factors counted with multiplicity. Consequently \(25(65000000+131072)<2^{32}\) bounds the generated pair counter before splitting. Since \(13g<L<6\cdot3500^4\), at most 46 successive powers of a given prime, including 1, occur for either sign. The screen allows 96 tests per pair and the earlier bounds on modular intermediates still apply. The [saved GPU groups](power-gpu-1501-3500-40000000.jsonl) record 25 cofactors each.

| Cofactors | Pairs | \(J=1\) | CPU discriminants in the band | GPU signed quadratics |
|---|---:|---:|---:|---:|
| 1,501–2,000 | 5,158,456,012 | 1,334,193,768 | 4,570,980,048 | 51,903,124,184 |
| 2,001–2,500 | 11,759,483,280 | 2,487,627,397 | 8,614,966,180 | 153,105,747,440 |
| 2,501–3,000 | 24,080,995,837 | 4,059,090,917 | 14,288,025,579 | 374,984,389,162 |
| 3,001–3,325 | 23,276,392,263 | 3,686,200,329 | 13,150,837,613 | 374,464,766,932 |
| 3,326–3,500 | 15,448,802,775 | 2,380,362,035 | 8,547,573,204 | 246,213,706,006 |

Both methods matched the first two counts at every boundary of a group of 25 in these rows. In the last three rows, respectively 1, 3 and 5 discriminants passed the CPU modular filters. All failed the exact square test. To reproduce, run the earlier commands with `BF_CUT=40000000`, `BF_MFROM=1501` and the desired upper cofactor. The CPU run can be split by rows. Allow `BF_SEC=7000` per CPU row and `BF_SEC=2500` for the GPU run.

The GPU screened 1,501 through 3,500 with 79,724,130,167 pairs and 1,200,671,733,724 signed quadratics. Exactly one reached the final test. Use `BF_POWER_DETAIL=1 BF_MFROM=3401 BF_POWER_GPU=3425 BF_CUT=40000000` to replay that group. Its inner positions were \(x=27262976,\ y=5853568\), with signed denominator \(n=-819695171996811444224\). Already \(2y<x\) rules it out. Independently, twice the polynomial in \(a\), with \(s=a+y,\ b=s-x\), has coefficients
\[
 -2(n^2+xy),\quad -4yn^2-2xy(y-x),\quad 2(2xy-y^2)n^2-2xy(x-y)n.
\]
Its discriminant lies strictly between \(r^2\) and \((r+1)^2\) for \(r=48014975092486201459762400614443357237154696963198\).
