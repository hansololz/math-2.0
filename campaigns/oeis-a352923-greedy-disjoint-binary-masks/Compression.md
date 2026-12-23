# A bound on both neighbouring ordinals at an arbitrary mask

For the [greedy binary sequence](https://oeis.org/A352923), write \(K=c(s)>0\)
and \(k=\operatorname{popcount}(K)\). List all **nonnegative** integers disjoint
from \(K\) in increasing order, starting with index zero. For either neighbour of
\(K\), call its index on this list its ordinal. Both neighbours are disjoint
from \(K\). Equivalently, delete from a neighbour's binary expansion the
positions occupied by the ones of \(K\).

**Partial result.** When \(k\ge2\), each neighbouring ordinal \(t\) satisfies
\[
                              125t>39k.
\]
The same is true of the successor when \(k=1\), since it is positive.
For \(K=2^n-1\) the ordinals are exactly \(m,p\) in [Rank.md](Rank.md),
where a stronger estimate is available using the consecutive bit positions.
The argument here is a paper proof with a small rational certificate.
It does not show that the successor ordinal is at least \(k\).

## A capacity recurrence

Write \(D(u)\) for the integer of ordinal \(u\) disjoint from \(K\).
Let \(d\) range over all submasks of \(K\), writing \(y\subseteq d\)
for inclusion of sets of one bits. Every \(K-d\) has appeared by time \(s\)
because all proper submasks must precede a mask. Write
\[
                f(K-d)=D(\ell(d))+y(d),\qquad y(d)\subseteq d,
\]
where \(f\) is the successor map and \(y(d)\) consists of the bits in \(K\).
As in [Rank.md](Rank.md), \(f\) strictly increases under proper submask
inclusion. Thus for nonempty \(d\) the following rules hold.

* If \(y(d)\subsetneq d\), send \(d\) to \(y(d)\). This increases the label
  \(\ell\) strictly. Indeed \(f(K-y(d))\) is larger than \(f(K-d)\) and its
  part in \(K\) is at most \(y(d)\). The sent masks arriving at the same
  destination have pairwise different labels by injectivity of \(f\).
* If \(y(d)=d\), split \(d\)'s contribution equally among all masks obtained
  by removing one bit. The same comparison proves strict increase of the
  label on each of these edges.

For the successor ordinal \(t\), the empty mask has label \(t\). For the
predecessor ordinal \(t\), change just the label of the empty mask to \(t\).
The rules are still true with at most **one** exception. To see this, note
that \(k\ge2\) implies \(s>1\), so the predecessor is positive and cannot
be a submask of \(K\). Each \(K-d\) with \(d\ne0\) occurs at or before
\(s-2\). At an earlier position, \(c(s-1)\) is an available compatible
candidate, so \(f(K-d)<c(s-1)=D(t)\), the inequality being strict by
injectivity. At \(s-2\) equality is possible and then \(y(d)=0\),
\(\ell(d)=t\). This gives one unsplit contribution to the empty mask.

Define \(U(k,h)=1\) and \(U(j,0)=1\) for \(0\le j\le k\). For \(j<k,\ h>0\)
put
\[
 U(j,h)=1+\frac{k-j}{j+1}U(j+1,h-1)+\sum_{i=0}^{h-1} U(j+1,i).
\]
These numbers are increasing in \(h\) and nonincreasing in \(j\) by
induction. Give each mask of rank \(j\) and label \(h\) weight \(U(j,h)\)
and send its weight according to the rules above. The empty mask sends
nothing. For each recipient, at most \(k-j\) split contributions arrive,
each at most \(U(j+1,h-1)/(j+1)\) if \(h>0\), and none if \(h=0\).
Unsplit senders have rank at least \(j+1\) and distinct labels below \(h\),
apart from the possible exception. Thus ordinary receipts are at most
\(U(j,h)-1\). A mask of rank \(k\) receives nothing. Summing and cancelling
the weights of all nonempty masks gives
\[
                   2^k\le U(0,t)+U(1,t).
\]
For the successor one can drop the second summand.

## Estimating the capacity

For \(k=2,\ldots,16\), the [exact recurrence check](capacity.py) gives
\(U(0,t_0)+U(1,t_0)<2^k\) at \(t_0=\lfloor39k/125\rfloor\).
See the [transcript](capacity.txt).

For \(k\ge17\), put \(r=15/4,\ b=r(r-1)=165/16,\ u=1-1/b=149/165\),
and \(a=\lceil(r-1)(k+1)\rceil\ge50\). Use weights
\[
 w_0=1,\qquad w_{j+1}=w_j\min\left(1,\frac{b(j+1)}{a+j+1}\right),
 \qquad w_* = w_k .
\]
Then
\[
 U(j,h)\le \frac{r-1}{w_*} w_j r^h.
\]
Indeed this holds for \(j=k\) and \(h=0\). Inserting the bound in the
recurrence and summing the geometric series gives a constant term
\(1-w_{j+1}/w_*\le0\). The remaining terms are bounded as claimed since
\[
 w_{j+1}\left(\frac{k-j}{r(j+1)}+\frac1{r-1}\right)
 \le w_{j+1}\frac{a+j+1}{b(j+1)}\le w_j .
\]

Because the ratios before truncation increase, \(w_*\) is the minimum of
\(b^i/\binom{a+i}{i}\) over \(0\le i\le k\). A binomial law with \(a+i\)
trials and success probability \(1/b\) has mass \(\binom{a+i}{i}b^{-i}u^a\)
at \(i\). Its maximum point mass is below \(19/100\). This holds at 50
trials by integer arithmetic, and each further trial gives a convex
combination of adjacent masses. Hence \(w_*>u^a/(19/100)\).
Using \(a\le11k/4+4\) and \(w_1\le b/51\), we get
\[
 2^k \le U(0,t)+U(1,t)
 <\frac{(19/100)(11/4)(1+b/51)}{u^4}u^{-11k/4}r^t
 <u^{-11k/4}r^t.
\]
The prefactor comparison and \(2^{500}u^{1375}>r^{156}\) are included
in [capacity.py](capacity.py). Taking powers now gives \(t>39k/125\).

## Why the argument uses two rules

There is no general monotonicity of the projected label itself.
For \(K=6\), the label drops from 1 to 0 on deleting the bit of value 2
from \(d=6\). The recurrence uses only the edges for which a strict
increase is proved. It therefore applies without requiring the occupied
bits of \(K\) to be consecutive.
