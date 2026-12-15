# Excluding small values of the four-run quotient

**Informal computational proof.** For a balanced four-run return at an integer \(N>s^2\), the integer \(C=xy(ab)^2/N^2\) from [the divisor argument](outer-index.md) exceeds 100,000. In particular,
\[
  5200 N < s^3.
\]
Indeed \(x+y>\sqrt2 s>140s/99\), so \(w=a+b=2s-x-y<58s/99\). The function \((2s-w)w^2\) increases on this interval. Consequently
\[
 8\sqrt C N=8\sqrt{xy}\,ab\le (2s-w)w^2<
     \frac{140\cdot58^2}{99^3}s^3.
\]
Now \((5200\cdot140\cdot58^2)^2<100000(8\cdot99^3)^2\). This argument applies to every integer denominator above \(s^2\).

## Finite reduction

The [wide search](wide.md) already excludes \(s\le S=40000000\). For \(s>S\) we use the notation \(r,K,K_0,J,J_0,q,q_0\) of [outer-index.md](outer-index.md). Only its divisor construction and error estimates are needed, independently of its resultant argument.

For \(1\le C\le100000\), enumerate all positive \(u<v\) with \(uv=C^3\). Here the smaller divisor is called \(u\), so \(K=v/u\). This enumeration covers both orientations because \(D-A\) has the sign of \(d\), which is also the sign of \(E\). If \(E>0\), use the pair in this order for the two endpoint identities. If \(E<0\), use it in the opposite order. Skip \(2C\) a square.

For the two-sided error bounds use either row of the following table. In the second row choose an integer \(R>0\) with \(R^6\ge4K\) and an integer \(Z\ge R\sqrt C\). Then \(r<R\).

| Bound | \(\lambda\) | \(\delta\) |
|---|---|---|
| Uniform | \(1+500C/S^2\) | \(352C^2/S^2\) |
| Using \(R\) | \(1+250Z/S^2\) | \(96CR^2/S^2\) |

We need
\[
 K/\lambda\le K_0\le K\lambda,\qquad
 J/\lambda\le J_0\le J\lambda,\qquad
 \big|\,|E|-\sqrt{Cq_0}\,\big|\le\delta .
\]
For the uniform bounds, \(1<L^2<1+384C/S^2\) and each of \(g(h)/g(h_0)\), \(g(h_0)/g(h)\) is at most \(1+80C/S^2\), since \(g>1\). Multiply the two factors using \(384\cdot80C\le36S^2\). The bounds on \(1/K_0\) give those on \(J_0\) by addition. The bound on the square roots is the one already shown.

For the second row keep \(r<R\) in \(V>s^2/(16r)\) and \(|E|<5\sqrt C\,r\). These give \(L-1<64Z/S^2\), \(|h-h_0|<10Z/s\), and \(|g(h)-g(h_0)|<40Z/S^2\). Multiply as above using \(192\cdot40Z\le18S^2\), checked in each run. For the last error use the unrounded \(|h-h_0|<10\sqrt C R/s\) and \(|d|/V<4R/s\). They give
\[
 \sqrt C|\sqrt q-\sqrt{q_0}|
 \le\sqrt C\left(\frac{|d|}V\cdot2|h-h_0|+\frac{\sqrt C}V\right)
 \le (80CR^2+16CR)/S^2 .
\]

## First search by endpoint ratio

[outer_gap.py](outer_gap.py) factors \(C\) by trial division. With \(z=\sqrt{1+r^2}\),
\[
 K_0=r^6\frac{r+z}{1+z},\qquad
 \sqrt{Cq_0}=\frac{r-1}{r}\sqrt{C(r+z)(1+z)}.
\]
Both increase with \(r\ge1\). For the fraction in the first formula, the derivative has the sign of \(1+z-(r-1)r/z>0\). All factors in the second formula are nonnegative and increasing.

The code uses floating point only to suggest where to start an interval. Integer comparisons prove that its ends at multiples of \(2^{-52}\) bracket every allowed value of \(r\). At a fixed input replace \(z\) by its rounded lower or upper value from integer square root. The first fraction decreases with \(z\), and the second formula increases. Round outward at each division. If the bracket fails, expand it. Evaluate the second formula at the resulting endpoints and widen by \(\delta\) to enclose the positive integer \(|E|\). The sharper row is applied to the remaining candidates.

## Independent search by the integer error

[inverse_gap.py](inverse_gap.py) generates all pairs using a prime factor sieve and discards a branch once its growing divisor is at least the square root of \(C^3\). Write \(t=w-2\ge0\) with \(w=r+1/r\). Solving the quadratic for the comparison values gives
\[
 t=\frac{q_0}{3+\sqrt{8+2q_0}},\qquad
 J_0=q_0(t^4+8t^3+21t^2+20t+5)+2t^3+10t^2+12t+2.
\]
Indeed \(q_0=t(t+3+\sqrt{(t+2)(t+4)})\), and squaring gives \((1-2q_0)t^2-6q_0t+q_0^2=0\). The displayed solution is the smaller positive branch when there are two, equivalently the branch with \(q_0\ge3t\). Both displayed functions are strictly increasing for positive input. The program rounds on a grid of spacing \(10^{-18}\), using bounding integer square roots and the positive coefficients in \(t\).

For \(e\ge1\), if the upper estimate for \(J_0\) at \(q_0=(e+\delta)^2/C\) is below \(J/\lambda\), every integer at most \(e\) is impossible. If \(e>\delta\) and the lower estimate at \((e-\delta)^2/C\) exceeds \(J\lambda\), every integer at least \(e\) is impossible. Binary search in floating point suggests these two cutoffs. They are then checked exactly and moved outward as needed. The program tries every intervening integer. It uses the smaller of each pair of error estimates, choosing \(R\) as a power of two.

## Modular checks

At a remaining signed \(E\) the first program enumerates \((a,b,h,N)\) modulo small integers, the second \((s,x,y,N)\). Both include zero residues and require the defining equations for \(E,C\), the four-run return equation and the two endpoint identities for the assigned divisor pair. The second uses
\[
 A=(N-a)^2-(N^2-x(N-a)),\qquad D=N^2+y(N+b)-(N+b)^2.
\]
It also tests \(CN^2=UV^2\). One modulus with no surviving tuple is sufficient. Control values \(a=b=2,\ h=3,\ N=10,\ C=4\) with assigned divisors \(4,16\) solve these identities outside the target range. The tests explicitly require a surviving modular tuple for that control at every modulus.


## Reproduction and counts

The interval and modular reductions were checked by a separate self-review. The local model reached its token limit without an assessment. The two implementations use distinct enumerations, interval inversions and modular variables. The finite result relies on the computations, independently of the Lean proof of the exponent bound.

Both programs exhausted **8,248,761** unordered divisor pairs. The first gave 15,824 absolute candidates before the extra checks. Among the 31,648 sign choices, the square test excluded 164, sharpening the ratio bound excluded 30,054 and modular tests excluded 1,430. The second program applied the improved interval immediately, using powers of two for the bound on the ratio. It reached 1152 sign choices, excluding 94 by the square test and 1058 by modular tests. The different interval widths allow different intermediate counts. Each program used moduli through 29 for its exclusions. Neither left any candidates.

Run in separate fresh PowerShell shells from the project root. Both use the default lower cutoff on the subtotal and require exit status zero.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=12
$env:OMP_NUM_THREADS='1'
$env:OPENBLAS_NUM_THREADS='1'
$env:BF_OUTER_GAP='100000'
.\lab.cmd Run oeis-a256174
~~~

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=12
$env:OMP_NUM_THREADS='1'
$env:OPENBLAS_NUM_THREADS='1'
$env:BF_INV_GAP='100000'
.\lab.cmd Run oeis-a256174
~~~

## Strengthening the bound on the denominator

**Informal computational proof.** The same integer and subtotal hypotheses imply
\[
        32768N<s^3.
\]
This result uses the small-quotient and wide computations above. It is independent of the [exclusion of primes](prime-exclusion.md).

Suppose instead \(s^3\le TN\) with \(T=32768\). The first estimate in this note gives
\[
 100000<C\le\left\lfloor\left(\frac{140\cdot58^2 T}{8\cdot99^3}\right)^2\right\rfloor=3952544.
\]
Let \(r=M/m>1\). Since \(h>M\), we have \(s>(2r+1)m\) and \(V<rs^2/(2r+1)^2\). The thin bound gives \(2U\le s^2+s/2\), hence \(\sqrt U<3s/4\). Using \(\sqrt C N=\sqrt U V\) yields
\[
   (4r+4+1/r)\sqrt C<3T/4,\qquad
   (r+1)\sqrt C<Z=3T/16=6144 .
\]
For the ordered positive divisors \(u<v\), the ratio identity gives
\[
    C^3/u^2=K<(9/4)r^6 ,
\]
since \((M+h)/(m+h)<2\) and \(L^2<(1+2/s)^2<9/8\). Therefore
\[
  \frac{2C^3}{3(Z-\lfloor\sqrt C\rfloor)^3}<u<\sqrt{C^3}.
\]
In the second row of the error table take \(R=Z/\sqrt C\), a real upper bound on \(r\). The proof of that row requires only \(r<R,\ R\sqrt C\le Z\), and the displayed numerical condition on \(Z\). The earlier condition \(R^6\ge4K\) was one way of obtaining an upper bound on \(r\). We now use \(\lambda=1+250Z/S^2,\ \delta=96Z^2/S^2\) with \(S=40000000\).

[strong_gap.py](strong_gap.py) lists factors in the new interval by splitting the prime factors into two groups and matching products. [inverse_strong.py](inverse_strong.py) uses least prime factors and prunes partial products whose maximum completion cannot reach the strict lower bound. The two programs then use the respective ratio and inverse enclosures and modular checks already described. The inverse calculation uses a floating-point initial bracket up to \(5Z\), expanding either end until exact inequalities exclude the entire omitted part of the positive integer range.

In the [first log](strong-32768-100001-3952544.jsonl) and [second log](inverse-32768-100001-3952544.jsonl), all 39 cumulative counts agree. The two calculations each skipped 1182 indices with \(2C\) square and considered 211,284,886 divisor pairs. They reached 5650 and 2888 signed candidates respectively, all excluded by modular tests. The variation in counts comes from the different enclosures. Both logs have empty survivor lists throughout.

To repeat from fresh PowerShell shells use the following two commands separately. The saved logs are preserved when the optional save flag is omitted.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:OMP_NUM_THREADS='1'
$env:OPENBLAS_NUM_THREADS='1'
$env:BF_STRONG='32768'
$env:BF_SEC='5400'
.\lab.cmd Run oeis-a256174
~~~

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=12
$env:OMP_NUM_THREADS='1'
$env:OPENBLAS_NUM_THREADS='1'
$env:BF_INV_STRONG='32768'
$env:BF_SEC='7200'
.\lab.cmd Run oeis-a256174
~~~
