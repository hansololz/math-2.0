# Both neighbour positions exceed 35.672% of the number of set bits

Let \(K=c(s)\) have \(k\ge2\) set bits. Count from zero in the ordered
list of nonnegative numbers disjoint from \(K\). If \(t\) is the
position in this list of **either** neighbour \(c(s-1),c(s+1)\), then
\[
                    12500t>4459k.                                      \tag{1}
\]
In particular for \(K=2^n-1\) we have \(12500\min(m,p)>4459n\) when
\(n\ge2\). This is a paper proof with a reproducible integer calculation.
It improves the [35.5% Lean result for consecutive bits](Diagonal.md) and
the [35% Lean result for arbitrary bits](Arbitrary.md). A separate
[prefix estimate](Prefixes.md) gives a better asymptotic coefficient
for consecutive bits. None of these proves the full conjecture.

## Projecting the input and restricting the output

Regard words as sets. Use \(f\) for the successor and \(D(j)\) for
the \(j\)-th number disjoint from \(K\). Every submask of \(K\) occurs
by time \(s\). A strictly larger mask under inclusion has a strictly
larger successor, since that successor was an unused compatible option
at the smaller mask. For each \(z\subseteq K\) write
\[
                 f(K-z)=D(b(z))+y(z),\qquad y(z)\subseteq z ,
\]
where \(y(z)\) consists of the successor bits in \(K\). The two terms
are disjoint. The indices \(b\) need not be monotone when the occupied
bits of \(K\) have gaps.

Let \(K_d\) consist of the lowest \(d\) occupied bits of \(K\). Define
\[
 G(q,d)=\{z\cap K_d:z\subseteq K,\ b(z)\ge q,\ y(z)\subseteq K_d\}.
\]
A projected input may have several witnesses. Requiring the output bits
in \(K\) to survive the projection is important.

By [the endpoint arguments](Arbitrary.md),
\[
 |G(1,k)|\ge2^{k-1},\qquad |G(t,d)|\le2\quad (0\le d\le k).
\]
Indeed in each complementary pair the later input has an outside bit
in its successor. At the other end, every proper submask of \(K\) has a
successor below \(D(t)\) if \(D(t)=f(K)\). If \(D(t)\) is the predecessor,
a proper submask has a successor at most \(D(t)\), with equality at
most once. In the latter case \(s>1\), and the predecessor is a positive
word disjoint from \(K\). In both cases \(t\ge1\).

Write \(w=|G(q,d)|\), \(v=|G(q+1,d-1)|\) for \(d\ge1\). Project each
member of the first family to \(u\subseteq K_{d-1}\). At most \(2v\)
project into the second family. For any other member choose a witness \(z\).
Taking \(u\) itself as a prospective witness gives \(b(u)\le q\). Hence
\[
 D(q)+y(z)\le f(K-z)\le f(K-u)\le D(q)+u.
\]
The middle inequality uses \(u\subseteq z\). Now \(y(z)\le u\)
numerically, so \(y(z)\) cannot use the highest bit of \(K_d\). The
same \(z\) witnesses the lower-dimensional projection at threshold \(q\).
It follows that \(b(z)=q\), since a higher label would put \(u\) in
the second family.

The resulting remainders form a family \(C\) of distinct masks by
injectivity. Each proper submask \(a\subsetneq y(z)\) satisfies
\(b(a)>q\), since \(f(K-a)>f(K-z)\) and \(y(a)\le a<y(z)\).
It therefore belongs to \(G(q+1,d-1)\). This proves
\[
              w\le 2v+|C|,\qquad S(C)\subseteq G(q+1,d-1),                 \tag{2}
\]
where \(S(C)\) denotes the proper subsets. Only projections at consecutive
dimensions are needed. Equation (2) also allows the use of the
[exact colex bound](Colex.md) at the smaller dimension.

For a finite control, [projection_check.py](projection_check.py) tests
all masks with at least two occupied bits below \(2^{12}\), all their
dimensions and all thresholds up to their largest label. It checks
the proper subsets of each remainder and the endpoint counts directly.
In [the results](projection12.txt) the projected set differs from
ordinary restriction in 40079 instances. For example, \(K=22\) has
\(K_2=6\). At threshold 1 the witness \(z=22\) contributes the projection
6 because \(f(0)=1\), whereas \(f(16)=6\) has outside index zero.
This example explains the use of witnesses in (2).

## A sharper estimate for a small mean rank

Encode \(C\) with an additional zero bit, and \(G(q+1,d-1)\) with an
additional one. Counting immediate deletions bounds the sum of ranks
in the first group by \(\sum_{a\in G(q+1,d-1)}(d-1-|a|)\).
The encoded words are distinct, with total rank at most \(dv\).
When \(w>v\) select any \(w-v\) of them.

Write \(H(x)=-x\log_2 x-(1-x)\log_2(1-x)\) and \(L(w)=\log_2(2w/3)\)
for \(w>0\), \(L(0)=0\). Suppose \(d\ge2048,\ w>0,\ 0<x\le1/2\) and
\((1+x)v\le xw\). Then
\[
 L(w)\le dH(x)-g(x),\qquad
 g(x)=\begin{cases}2&1/32\le x\le3/8,\\0&\text{otherwise}.\end{cases}        \tag{3}
\]
In fact \(u=w-v\ge2w/3\), and the selected words have average rank at
most \(dx\). Giving a word of rank \(r\) probability
\(x^r(1-x)^{d-r}\) proves \(u\le 2^{dH(x)}\) by the geometric mean
inequality. We explain the factor four improvement in the indicated band.

Let \(a=\ln((1-x)/x)>0\), and let \(R\) have the binomial distribution
with parameters \(d,x\). With \(b_+=\max(b,0)\) we have
\[
 u\le\sum_{r=0}^d\binom dr(1+a(dx-r))_+
 =2^{dH(x)}\,\mathbb E\big[e^{a(R-dx)}(1-a(R-dx))_+\big].
\]
The first inequality follows by summing the untruncated affine expression
over the selected words and then discarding negative contributions.
The function \(h(z)=e^{az}(1-az)_+\) increases up to zero, decreases
afterwards, and has maximum one and integral \(e/a\). Its sum on any
translate of the integers is at most \(1+e/a\). For example, integrate
the counts in its superlevel intervals, each at most its length plus one.

Put \(\sigma^2=dx(1-x)\). Every point mass of \(R\) is at most
\(2/(3\sigma)\). Indeed integrating the polynomial
\((1-x+xe^{iu})^d e^{-iru}\) on \([-\pi,\pi]\) and dividing by \(2\pi\)
extracts that point mass. Its modulus is bounded by
\[
 (1-4x(1-x)\sin^2(u/2))^{d/2}
 \le e^{-2\sigma^2u^2/\pi^2}.
\]
Integrating the last expression over the whole real line gives the bound
\(\sqrt{\pi/8}/\sigma<2/(3\sigma)\) after division. On the three
subintervals below the displayed lower bounds suffice.

| Interval | Lower bound on \(\sigma^2\) | Lower bound on \(a\) |
|---|---:|---:|
| \([1/32,1/16]\) | 62 | \(5/2\) |
| \([1/16,1/4]\) | 120 | 1 |
| \([1/4,3/8]\) | 384 | \(1/2\) |

Using \(e<11/4\) gives \(2(1+e/a)/(3\sigma)<1/4\) in each row,
as required for (3).

## Lines bounding every possible chain

Suppose \(k\ge3200\) and \(12500t\le4459k\). Follow the counts from
\((1,k)\) to \((t,k-t+1)\), increasing the threshold and decreasing
the dimension on each step. The final dimension is at least 2048.
Call \((A,B,C)\) valid when
\[
                 A L(w)-Bd+C\le j
\]
at every point, with \(j\) the number of steps still to go.
The starting line \((0,0,-1/16)\) is valid. From a valid \((a,b,c)\)
pass to a line with
\[
\begin{split}
 0\le a<A,\qquad &0\le b\le B,\qquad A/2+C\le2048B,\\
 A\log_2((1+x)/x)&\le1+B,\qquad (A-a)H(x)\le B-b,\\
 C&=c+(A-a)g(x).
\end{split}
\]
Induct backwards along the chain. At the endpoint \(w\le2\), so
\(L(w)\le1/2\). The case \(w=0\) also follows directly.
If \((1+x)v\le xw\), inequality (3) makes the new line no larger
than the old line at this point. Otherwise \(v>0\) and
\(L(w)-L(v)<\log_2((1+x)/x)\). The new line increases by at most one
going from the next point back to this point. This proves validity.

[uniform.py](uniform.py) constructs 65536 such lines with
\(x=i^2/(2\cdot65536^2)\) and coefficients in units of \(2^{-64}\).
The [integer computation](uniform.txt) gives \(A-B>4459/12500\)
and \(1+C-8A/5>0\). At the first point \(L(w)\ge k-\log_2 3>k-8/5\).
Consequently \(t\ge1+A L(w)-Bk+C>4459k/12500\), a contradiction.

## Checking small dimensions

Let \(T=\lfloor4459k/12500\rfloor\). Under the contrary assumption,
\(t\le T\), so \(|G(T,k-T+1)|\le2\). If \(T=0\) positivity suffices.
Otherwise start at \(v=2,d=k-T+1\). A backwards step from dimension
\(d\) to dimension \(d+1\) in (2) gives the following upper bound.
Choose \(r\) with \(a=\sum_{i<r}\binom di\le v<a+\binom dr=a+b\).
Then take
\[
              v'=2v+a+b+\left\lfloor\frac{(v-a)(d-r)}{r+1}\right\rfloor .
\]
Indeed each nonempty rank-\((i+1)\) output has \(i+1\) immediate
deletions, each rank-\(i\) mask covers at most \(d-i\) of them, and
\((d-i)/(i+1)\) decreases. Filling the lower ranks first maximizes the
resulting linear bound, which is nondecreasing in \(v\). The empty
output contributes at most one. This argument needs no extremal theorem.

For \(2\le k<3200\) the integer program checks \(v<2^{k-1}\) upon
reaching dimension \(k\), a contradiction. It advances the binomial
sums by Pascal's identity and compares to a direct rational computation
through \(k=60\). The large calculation uses the integer logarithm
enclosures from [prefix_check.py](prefix_check.py), explained in
[Prefixes.md](Prefixes.md). Run both parts from the project root.

~~~powershell
$d = 'campaigns/oeis-a352923-greedy-disjoint-binary-masks'
.\.local\venv\Scripts\python.exe "$d/uniform.py"
.\.local\venv\Scripts\python.exe "$d/uniform_check.py"
~~~

## Independent numerical checks

[uniform_check.py](uniform_check.py) traverses the small cases in the
opposite direction, beginning with the lower bound \(2^{k-1}\).
For any integer \(j\ge0\), the encoded words give
\[
       (d+j)v\ge jw-\sum_{i<j}(j-i)\binom di .
\]
This is the sum of \(j\) minus the rank over the selected words, bounded
above by retaining only positive terms from the full cube. It holds
trivially if \(w\le v\). The [second calculation](uniform-check.txt)
forces at least four members at the final threshold in every contrary
case. For the larger dimensions it checks all proposed line transitions
with a different integer logarithm algorithm. Normalize the argument
to \([1,2)\), square repeatedly, and divide by two whenever the square
reaches two. The branch decisions give the binary digits of the logarithm.
Both endpoints are rounded outwards on a grid of spacing \(2^{-272}\).
At an ambiguous comparison use the upper endpoint of the remaining
binary interval. The calculation requests 122 digits.

## A logarithmic gain for larger masks

For \(k\ge3200\) one can keep the dependence of the point-mass estimate
on dimension. In fact put \(u=k/3200\) and apply the same argument if
the chain stays in dimensions at least \(2048u\). On the middle band the
factor four improves to \(4\sqrt u\), so replace each \(C\) by
\(C+(C+1/16)\log_2(u)/4\). Indeed \(C+1/16\) is exactly twice the sum
of the increments in \(A\) on the band. The base condition remains true.
Before the band the extra term is zero, and thereafter \(A\ge1/8\)
and \(C+1/16\le2048B\). Use \(\log_2(u)/4\le u-1\).
The final coefficients therefore give
\[
             t>0.356725k+0.26+0.27\log_2(k/3200).
\]
If the last dimension is below \(2048u\), then \(t>0.36k+1\), already
stronger since \(\log_2 u\le2(u-1)\).
