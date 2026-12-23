# A 35.8% estimate for large widths

For the two neighbour quotients in [A352923](problem.md), the argument
below gives
\[
 \min(m,p)\ \ge\ \frac{100776742268846}{281474976710656}n
   -32768\big(300+2\log_2(n+1)\big) \qquad(n\ge2).
\]
In particular both quotients exceed \(0.358n\) for \(n\ge2^{39}\), and
their minimum divided by \(n\) has lower limit at least \(0.35803091\).
The very large cutoff comes from coarse estimates that simplify the
certificate. The [uniform 35.5% bound](Diagonal.md) is stronger at
smaller widths. This is a paper proof with an integer certificate.
Only the earlier 35.5% result has been checked in Lean.
The target \(n\le\max(m,p)\) remains open in this work.

The improvement uses a choice of how many leading bits to keep at each
step. One can discard a whole block of prefixes even when its size is
not a power of two. The costs of discarding three or five prefixes are
different from what one gets by treating bits independently.

## The masks and the counts

Write \(N=2^n,\ M=N-1=c(s)\). Let \(f(x)\) denote the term after \(x\),
and write
\[
  f(M-x)=N b(x)+y(x) \quad (0\le x<N,\ 0\le y(x)<N).
\]
Then \(y(x)\subseteq x\) in the order on bit sets. The facts used here
follow from the [greedy comparison](Rank.md). Every proper submask
appears before the mask itself. Its successor is strictly smaller, as
the later successor was an unused compatible option. In particular
\(b\) is nonincreasing under inclusion of \(x\). If \(b(x)=q\), every
proper submask \(z\) of \(y(x)\) satisfies \(b(z)>q\). Indeed the
successor at \(M-z\) is larger but its remainder is at most \(z<y(x)\).

Fix \(t=m\) or \(t=p\), and assume \(t\le n\), since the other case
already satisfies the conclusion. There are at most two masks with
\(b(x)\ge t\). At \(t=p\) only zero is possible by strict successor
order. At \(t=m\), the positive predecessor \(mN\) is still available
at every low input strictly before it, and is compatible with every
such input. Thus their successors are at most \(mN\), with equality
at most once. Allow also the input \(M\).

For any integer \(q\) and \(k\ge0\) put
\[
 W(q,k)=\#\{x<N:x<2^k,\ b(x)\ge q\}.
\]
Set this count to zero for \(q>t\), even if the displayed set is nonempty.
For \(q\le0\), \(W(q,k)=2^{\min(k,n)}\).
At a fixed suffix length \(k\), let \(B_i\) count the members at
threshold \(q\) with prefix \(\lfloor x/2^k\rfloor=i\). Let \(D_i\)
be the count at \(q+1\). Use these counts for \(q<t\), so neither
threshold is truncated. Let \(C_i\) count the remainders \(y(x)\) with
prefix \(i\) from inputs with \(b(x)=q,\ x<2^{k+4}\).
The remainders within this layer are distinct.

Choose \(0<z\le1/2\). Set
\[
 \lambda=1+1/z,\quad c_*=\lambda-2,\quad
 H=-z\log_2 z-(1-z)\log_2(1-z).
\]
Define \(E(q,k)\) to be zero for \(q<0\) or \(q>t\), two at \(q=t\),
and for \(0\le q<t\) set
\[
 E(q,k)=\min\{2^{(1+\min(k,n))H},\ W(q,k+4)\}.
\]

There are two bounds on each output count. First,
\[
                     C_i\le c_* D_i+E(q,k).                    \tag{1}
\]
For fixed prefix \(i\), every immediate deletion of a suffix bit of a
remainder belongs to the family counted by \(D_i\). When \(k>n\) only
prefix zero can occur and one needs just \(n\) suffix bits. Encode the
\(C_i\) suffixes with an extra zero bit and the \(D_i\) suffixes with
an extra one. With \(l=1+\min(k,n)\), their total number of set bits
is at most \(lD_i\), by counting deletion edges from the \(C_i\) side.
If \(C_i>c_*D_i\), the average rank is below \(lz\).
For a word of rank \(r\), give it probability \(z^r(1-z)^{l-r}\).
The geometric mean of these probabilities is at least \(2^{-lH}\).
Their sum is at most one, so \(C_i+D_i\le2^{lH}\). Also
\(C_i\le W(q,k+4)\), proving (1). For \(q<0\), \(C_i=0\).

Second, for every proper submask \(j\) of the prefix \(i\),
\[
                            C_i\le D_j .                        \tag{2}
\]
Clear the appropriate prefix bits, keeping each distinct suffix. This
time there is no entropy loss.

## Projecting a set of prefixes

Take input prefixes \(I\subseteq\{0,\ldots,15\}\) and output prefixes \(J\).
For each \(i\in I\) select a submask \(u_i\subseteq i\) such that all
submasks of \(i\) numerically at most \(u_i\) belong to \(J\). Then
\[
                 \sum_{i\in I}B_i
                  \le \sum_{i\in I}D_{u_i}+\sum_{j\in J} C_j .   \tag{3}
\]
Replace prefix \(i\) by \(u_i\), keeping the suffix. The projection is
injective for each \(i\). If the projected mask is outside the next
threshold then the old and new labels both equal \(q\).
Successor order implies that the old remainder is at most the new one,
so its prefix is at most \(u_i\) and belongs to \(J\). Injectivity on the
whole layer proves (3).

Use \(W_{jh}=W(q+j,k+h)\). The following inequalities omit additive
errors for readability. In each one the right side may be increased by
\[
 L(q,k)=2^{36}\big(E(q,k)+E(q+1,k)+E(q+1,k+1)\big).
\]
For the numerical certificate \(\lambda<2^{30}\). There are at most eight
uses of (1) in the first projection and at most two subsequent projections
to prefix zero, each with coefficient at most \(\lambda+2\).
When a projection would start at threshold \(t\), its input count is
at most two and may be charged to \(E(t,\cdot)\) instead. This gives the
stated allowance, including \(q=t-1,t\). Above \(t\) both sides vanish.

* **Type 0.** Project prefixes \(0,1\) to zero in (3), using (1).
  This gives \(W_{01}\le\lambda W_{10}\).
* For later use put \(T=D_0+D_1+D_2,\ U=T+D_4\).
  Projecting their three or four input prefixes at threshold \(q+1\)
  to zero gives \(T\le(\lambda+1)W_{20}\) and
  \(U\le(\lambda+2)W_{20}\), each with error \(E(q+1,k)\).
* **Type 1.** Project the eight prefixes \(0,\ldots,7\) to the largest
  submask in \(J=\{0,1,2\}\). Multiplicities are \(2,2,4\).
  Equation (1) gives \(W_{03}\le(\lambda+2)T-2W_{11}\), hence
  \[
            W_{03}+2W_{11}\le(\lambda+1)(\lambda+2)W_{20}.
  \]
* **Type 2.** Project the same inputs by removing the top bit.
  The first sum on the right of (3) is \(2W_{12}\). Use
  \(C_3\le D_2\) and (1) on the other three prefixes. The output sum
  is at most \((\lambda-1)T-W_{11}\), giving
  \[
            W_{03}+W_{11}\le2W_{12}+(\lambda^2-1)W_{20}.
  \]
* **Type 3.** Project sixteen prefixes to eight by removing the top bit.
  For prefixes \(3,5,6,7\) use (2) with \(2,4,4,5\) respectively.
  Use (1) for the others. The output sum is at most
  \[
             (\lambda-1)U-W_{11}+D_4+D_5.
  \]
  At suffix length \(k+1\), \(D_4+D_5\) is now the count in prefix 2.
  The bound on \(T\) with this longer suffix gives
  \(D_4+D_5\le(\lambda+1)W_{21}-W_{12}\). Thus
  \[
      W_{04}+W_{11}+W_{12}
       \le 2W_{13}+(\lambda-1)(\lambda+2)W_{20}+(\lambda+1)W_{21}.
  \]

## Averaging in two directions

We say a line with coefficients \(a,b\) and error \(P\ge0\) is valid if
for every \(q\le t,\ k\ge0\) with \(W(q,k)>0\),
\[
                   a\log_2 W(q,k)-bk\le t-q+P.
\]
The zero line with error zero is valid. To go to \(A,B\) require
\[
  0\le a<A<2,\quad 0<B<A,\quad (A-a)H\le B-b.
\]
Let \(R=2^{B/A},\ \nu=2^{1/A}\), and suppose
\(1+2^{-30}<R<2,\ 3/2<\nu<2^{31}\).
Select a type whose expression in this table is greater than \(2^{-64}\).

| Type | Expression |
|---|---|
| 0 | \(R\nu-\lambda\) |
| 1 | \(R^3\nu^2+2R\nu-(\lambda+1)(\lambda+2)\) |
| 2 | \(R^3\nu^2+(R-2R^2)\nu-(\lambda^2-1)\) |
| 3 | \(R^4\nu^2+(R+R^2-2R^3)\nu-(\lambda-1)(\lambda+2)-R(\lambda+1)\) |

We claim that the new line is valid with error
\[
                    P+A\big(300+2\log_2(n+1)\big).
\]
For the interpolation step put \(e=\min(k,n)\). When \(0\le q<t\),
bound \(E\) by the geometric interpolation of its two upper bounds
with exponent \(a/A\) on \(W(q,k+4)=W(q,e+4)\).
By the old line and the condition on \(H\),
\[
       \nu^q R^{-k} E(q,k)
           \le 2^5\,\nu^{t+P}R^{e-k}.
\]
Here \(4b/A\le4\), and \((1-a/A)H\le1\). Zero counts are harmless.
The inequality holds at \(q=t\) as well. Since \(t\le n\) and
\(\sum_{k\ge0}R^{e-k}\le n+1+2^{30}\), the sum over all integers
\(q\) and all \(k\ge0\) is at most \(2^{37}(n+1)^2\nu^{t+P}\).

Now set
\[
                 Z=\sum_{q\in\mathbb Z,\ k\ge0}\nu^qR^{-k}W(q,k).
\]
It is finite by truncation and geometric convergence. Using all negative
\(q\) avoids a lower boundary term in that direction. In the weighted
sum each \(W_{jh}\) contributes \(R^h\nu^{-j}Z\) minus
\[
       R^h\nu^{-j}\sum_{q\le t,\ 0\le l<h}\nu^q R^{-l} W(q,l).
\]
The latter is at most \(2^{10}\nu^t\) for \(0\le h\le4\), since
\(W(q,l)\le2^l\) and \(\nu>3/2\). Discard the subtractions on the right
of the chosen inequality. The weighted sum of \(L\) is at most
\(2^{76}(n+1)^2\nu^{t+P}\) by shifting its three terms.
Multiply by \(\nu^2\) for types 1 to 3 or by \(\nu\) for type 0.
The coefficient of \(Z\) is exactly the table entry. Its positive
margin, the boundary estimates and \(\nu<2^{31}\) give
\[
                    Z\le 2^{300}(n+1)^2\nu^{t+P}.
\]
Bounding each individual summand by \(Z\), taking logarithms and
multiplying by \(A\) proves the claim.

## Checking the lines and applying the last one

[The numerical file](prefix.txt) starts with \(T=16384,\ Q=2^{48}\).
Each remaining row lists \(i,AQ,BQ\) and the type, with
\(z=i^2/(2T^2)\). [The search](prefix_find.py) uses floating point to
propose rows. The independent [integer checker](prefix_check.py) uses
intervals with denominator \(2^{100}\) to check all line conditions.
For the logarithm of \(a/b\in[1,2]\) it doubles the series for
\(\operatorname{atanh}((a-b)/(a+b))\) through degree 55 and allows
\(3/3^{57}\) for the tail. For the exponential on \([0,1]\) it sums
through degree 26 and allows \(2/27!\) for the tail. Both bounds follow
by a geometric series. All arithmetic in the check uses integers.
See [the check output](prefix-check.txt).

The last coefficients are \(AQ=319537162665889,\ BQ=218760420397043\).
Apply the last line to \(q=0,k=n\), where \(W=2^n\).
Each of the 16384 steps increases the error by at most
\(2(300+2\log_2(n+1))\). This gives the bound at the start.
Since \(A-B>0.35803\), for \(n\ge2^{39}\) the error is less than
\(0.00003n\). At the cutoff use \(\log_2(n+1)<40\), and thereafter
\((300+2\log_2(n+1))/n\) decreases.

## Checks separate from the numerical certificate

[prefix_cases.py](prefix_cases.py) evaluates the raw projections on
saved successors through width 18 for both choices of \(t\).
It checks all four recurrences with their individual errors for
\(\lambda=3,4,6,11\), using integer roots for the entropy allowances.
It separately checks the shift formula with \(R=5/4,\ \nu=7/3\),
summing the geometric tails explicitly. See [the output](prefix-cases.txt).
These are finite controls for the algebra. The projection proof above
is what allows the argument to apply to arbitrary widths.
