# The 35% bound for an arbitrary mask

Lean 4.36.0 verified [Binary.arbitrary_neighbours](Proof.lean) using
the greedy definition. See the [statement and axiom report](arbitrary-report.txt).

Let \(K=c(s)\) have \(k\ge2\) ones in its binary expansion. For any \(y\)
write
\[
  o_K(y)=\#\{0\le j<y:j\mathbin{\&}K=0\}.
\]
For either neighbour \(y=c(s-1)\) or \(y=c(s+1)\) we have
\[
                          7k < 20o_K(y).
\]
For \(K=2^n-1\) these two indices are \(m,p\). This is a partial result
for [A352923](https://oeis.org/A352923). The target is to reach \(n\)
for at least one of the two indices in that special case.

For example, \(K=6\) has occupied bits in positions one and two. The
compatible numbers, in order, start \(0,1,8,9,16,17\). Thus \(o_6(16)=4\).
The theorem counts positions in this list starting at zero. It improves
the previous [capacity estimate](Compression.md).

## Counting by the part of the successor inside the mask

Identify masks with their sets of bits. Every \(X\subseteq K\) occurs by
time \(s\), since any strict submask of a chosen word would have been a
smaller compatible option if available. Write \(f(X)\) for the next term.
For \(X\subsetneq X'\) one has \(f(X)<f(X')\), since \(f(X')\) is a later
unused option at \(X\). Write
\[
  d=K\setminus X,\qquad
  y=f(X)\cap K,\qquad u=f(X)\setminus K,\qquad \ell(d)=o_K(u).
\]
Then \(y\subseteq d\). In arithmetic \(f(X)=u+y\). The outside mask \(u\)
is determined by its index among the numbers compatible with \(K\).

Let \(w_q\) be the number of \(d\) with \(\ell(d)\ge q\). At a fixed \(q\)
form two families
\[
 C=\{y:\ell(d)=q\},\qquad D=\{d:\ell(d)>q\}.
\]
In the definition of \(C\), \(y\) is the inside part corresponding to \(d\).
Within a fixed layer \(y\) determines the entire successor. The sequence is
injective, so \(|C|+|D|=w_q\) and \(|D|=w_{q+1}\).

**Every proper subset of an element of \(C\) belongs to \(D\).**
For \(z\subsetneq y\) we have \(z\subsetneq d\). Hence \(K\setminus z\)
strictly contains \(X\). Its successor is larger than \(u+y\), but its
inside part is at most \(z<y\). Its outside part must therefore exceed
\(u\), as must its index compared with \(q\). This proves the assertion
even if the labels themselves fail to be monotone.

The \(k\) occupied bit positions can be relabelled \(0,\ldots,k-1\).
Attach an extra zero bit to \(C\) and an extra one bit to \(D\). These
\(w_q\) distinct words have at most \((k+1)w_{q+1}\) ones in total.
Indeed each immediate deletion from \(C\) lands in \(D\), so
\(\sum_{y\in C}|y|\le\sum_{d\in D}(k-|d|)\). Adding
\(\sum_{d\in D}(|d|+1)\) gives the bound.

## First and last layers

For each complementary pair of submasks, the later one has a successor
with a positive outside part. Otherwise that successor would be a submask
of the earlier member and already used. Thus \(2^{k-1}\le w_1\le2^k\).

For \(t=o_K(f(K))\), every proper \(X\) has smaller successor, hence
smaller outside part than \(f(K)\). Thus \(w_t\le1\).
For \(t=o_K(c(s-1))\), the predecessor is positive and disjoint from \(K\),
so it is outside the subcube. Each proper \(X\) occurs by \(s-2\).
If \(X\) occurs before \(s-2\), the predecessor is available then and the
successor is strictly smaller by injectivity. Thus only \(K\) and possibly
\(c(s-2)\) can contribute, giving \(w_t\le2\).

These are the hypotheses of the [entropy argument](Entropy.md).
It suffices for the first logarithm to be at least \((k-1)\log 2\).
Its upper bound \(k\log 2\) still lies strictly below \((k+1)\log 2\).
The finite certificate also needs only the lower bound. The proof for
\(k=2\) uses the positivity of both neighbouring indices.
