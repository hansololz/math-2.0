# Removing high bits from a possible counterexample

Here is a restriction on the **stronger** assertion about all masks.
It gives the full linear estimate on a class of words of unbounded
weight. The all-ones case can still be exceptional.

Let \(K=c(s)\) have weight \(k\ge2\). Write \(p_K,m_K\) for the ordinals
of its successor and predecessor in the list of compatible words starting
at zero, as in [Arbitrary.md](Arbitrary.md). For a cutoff \(H=2^n\), write
\(X=K\bmod H,\ b=|X|,\ a=k-b,\ r=n-b\). Thus \(r\) zero positions of
\(K\) occur below the cutoff. For \(X=0\) use \(p_0=1\), the position of
\(f(0)=1\). Assume \(a\ge1\). Then
\[
 p_K\ge\min(2^r,p_X+2^a-1),\qquad
 m_K\ge\min(2^r,p_X+2^a-2).                                             \tag{1}
\]

Indeed there are exactly \(2^r\) compatible words below \(H\).
If the neighbour is at least \(H\), its ordinal is at least this much.
For a smaller neighbour its ordinal is unchanged on replacing \(K\)
by \(X\). Every one of the \(2^a\) masks \(Z\) in the interval
\(X\subseteq Z\subseteq K\) has a distinct successor compatible with
\(X\) and at least \(f(X)\). All are at most \(f(K)\) by successor
monotonicity. This proves the first bound. For the second, all except
the final input \(K\) have successors at most the predecessor of \(K\).
That predecessor is positive, disjoint from \(K\) and still an available
option at every proper submask. Counting these \(2^a-1\) outputs proves
the other bound. The successor formula alone also holds at \(a=0\).

Two consequences are useful.

* Take \(n=k\). Then \(r=a\). Thus whenever \(2^a\ge k\) the stronger
  estimates \(p_K\ge k,\ m_K\ge k-1\) both hold. Here \(a\) counts the
  occupied positions at or above bit \(k\). Equivalently these masks
  have at least \(\lceil\log_2 k\rceil\) zeros among their first \(k\)
  bits. The argument uses only \(p_X\ge1\).
* Let \(r=\lceil\log_2 k\rceil\) and stop immediately after the \(r\)-th
  zero of \(K\), reading from the bottom. If \(a>0\) and \(p_X\ge b\),
  then \(p_K\ge k,\ m_K\ge k-1\), since \(2^a-1\ge a\). In particular
  one may use the known range of the [sparse calculation](Sparse.md)
  for \(b\), regardless of how large the remaining occupied positions are.

If \(k\) is the first weight admitting a failure of either bound, take
any failing mask at that weight. Its failing neighbour \(y\) must be
larger than the highest occupied bit of \(K\). Otherwise take \(H\)
equal to that bit value. We have \(a=1\), \(p_X\ge k-1\), and the small
neighbour argument proves both required inequalities for the relevant
side. Equality with the highest bit is impossible by disjointness.
Consequently with \(n=\lfloor\log_2 y\rfloor\) we have
\[
     K=2^n-1-d,\qquad |d|=n-k,\qquad
     y=2^n+v,\quad v\subseteq d,\qquad 2^{n-k}<k.
\]
Thus only this first block above a power of two can contain the offending
neighbour at the first failing weight. Proving the inequalities for this
reduced class would give them for all masks by induction. This reduction
still allows \(d\) with a growing number of bits.
