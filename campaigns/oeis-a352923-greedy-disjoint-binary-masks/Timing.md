# Two timing criteria for A352923

The notation and the original question are in [problem.md](problem.md).
Write \(N=2^n\), \(M=N-1=c(s)\) and let the two neighbours be \(mN,pN\)
in that order. The results in the next two sections are in [Proof.lean](Proof.lean).
See the [Lean statements and axiom reports](cuts-report.txt).

## Stopping one low term early

Let \(t\) be the last time at which a number below \(M\) appears. It exists,
since all these numbers precede \(M\) by submask order. It is enough to
look at the \(n\) terms \(M-2^i\) for \(0\le i<n\). Every proper submask of
\(M\) is contained in one of them.

For every \(k\ge0\) the following three conditions are equivalent.

* Both \(m\) and \(p\) are at least \(k\).
* For every \(0\le q<k\), the sequence visits \(qN\) and takes a step from
  there to a number strictly below \(M\).
* Every \(qN\), \(0\le q<k\), appears strictly before time \(t\).

Indeed \(p\ge k\) iff all these multiples appear before time \(s\), which is
equivalent to each going to a number at most \(M\). To go to \(M\) itself
the multiple would have to be exactly \(mN\). This proves the first
equivalence. If a multiple arrives before \(t\), the still available
\(c(t)\) is a compatible option, giving the strict inequality in the
second condition. Conversely a step with output below \(M\) ends by \(t\).

Since the neighbours are distinct, taking \(k=n-1\) suffices for the
original question. For that implication it is enough to find **any** term
below \(M\) after all the indicated multiples. This sufficient condition
is stronger than the target. The lemmas are \(\texttt{strict_column_iff}\),
\(\texttt{last_proper_iff}\) and \(\texttt{sufficient_cut}\).

## Which steps can cross a boundary?

For any three consecutive terms \(x,y,z\) and any block size \(N=2^n\),
including \(n=0\),
\[
 \lfloor z/N\rfloor>\lfloor x/N\rfloor
 \quad\Longleftrightarrow\quad
 z>x \ \text{ and }\ (x\bmod N)+(y\bmod N)=N-1.
\]
If there is a free low bit, the number
\(u=N\lfloor x/N\rfloor+(N-1)-(y\bmod N)\)
strictly contains \(x\) as a submask and is disjoint from \(y\). It is
still unused, so \(z\le u\). This rules out any rise in quotient.
With all low bits filled, the low part of \(z\) is a submask of the low
part of \(x\), so a numerical rise must leave that block. This is
\(\texttt{rise_iff}\).

## A stronger experimental condition

For a mask \(K>0\) with \(k\) one bits, list all nonnegative compatible
integers \(D(0),D(1),\ldots\) in increasing order. Let \(t_j\) be the time
by which all terms \(D(0),\ldots,D(j)\) have appeared, taking the first
such time. Count the masks obtained by removing one bit from \(K\) that
occur strictly before \(t_j\).

[facets.py](facets.py) checked that the count is at most \(j\) for
\(1\le j\le k\) and \(1\le K<2^{22}\), with exactly two exceptions.
The check uses one-based positions through the occurrence of \(2^{22}-1\).
A missing position can be treated as infinity because all the submasks
being counted have already occurred. The [results](facets.txt) include
independent CPU controls through \(K<4096\).

| \(K\) | \(j\) | Count | Last immediate submask | Next three terms |
|---|---|---|---|---|
| 3 | 1 | 2 | 2 | 4, 3, 8 |
| 15 | 3 | 4 | 13 | 48, 15, 64 |

Both exceptions concern \(j=k-1\). For \(K=M\) and \(n\ge3\), even
a count below \(n\) at \(j=n-2\) suffices by the first criterion.
The time \(t_j\) then cannot equal the time of a proper one-bit deletion,
since it is a positive multiple of \(N\). The universal estimate for this
count remains open here.
