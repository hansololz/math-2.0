# Raising the quotient while deleting a bit

Let \(N=2^n,\ M=N-1\). Use \(f\) for the successor of a word in
[the greedy sequence](problem.md), and let \(m,p\) be the quotients of
the predecessor and successor of \(M\), respectively. The following
argument proves the uniform bound
\[
              71n<200\min(m,p)\qquad(n\ge2).
\]
The successor bound also holds at \(n=1\).
The original target is \(n\le\max(m,p)\).

Lean 4.36.0 verified both claims about the coefficient \(71/200\).
See `Binary.Diagonal.both` and `Binary.Diagonal.successor`
in [Proof.lean](Proof.lean) and the [statements and axiom checks](diagonal-report.txt).
The integer certificates are checked by the kernel.

## A smaller set at every step

Write \(f(M-x)=N b(x)+y(x)\) for a missing mask \(0\le x<N\).
The remainder \(y(x)\) is a submask of \(x\). Define
\[
 B(q,d)=\{0\le x<2^d:b(x)\ge q\},\qquad 0\le d\le n.
\]
We start with \(|B(1,n)|=2^{n-1}\). At \(t=m,p\), one has
\(|B(t,n)|\le2\) by the [neighbour argument](Rank.md).

Fix \(d=k+1\le n\). Write \(B=B(q,k+1)\), \(D=B(q+1,k)\),
\(w=|B|\) and \(v=|D|\). Project \(x\in B\) to \(u=x\bmod 2^k\).
At most \(2v\) members project into \(D\). For each of the others,
the word \(M-u\) contains \(M-x\) and consequently
\[
                  f(M-x)\le f(M-u)<(q+1)N.
\]
Both quotients must equal \(q\). In this case \(y(x)\le y(u)\le u<2^k\).
This is where numerical order enters. Clearing the top bit of the
missing mask controls the entire remainder, even if the source
successor was not an exact complement.

Take \(C\) to be the remainders from these other members. They are
distinct by injectivity. Every immediate deletion \(z\) from \(y(x)\)
belongs to \(D\). Indeed \(M-z\) strictly contains \(M-x\), so its
successor is larger but its remainder is at most \(z<y(x)\). Hence
\[
         w\le |C|+2v,\qquad \partial C\subseteq D .
\]
The number of available bits decreases by one at each step.

## A logarithmic inequality

Give the words in \(C\) an additional zero bit and those in \(D\)
an additional one bit. The total rank of the resulting distinct
\(d\)-bit words is at most \(dv\), by counting the deletion edges
as in the [fixed dimension argument](Entropy.md).
For \(w>v\), select any \(w-v\) of the words. For any \(a\ge0\),
the arithmetic and geometric mean inequality for weights
\(\exp(-a\cdot\mathrm{rank})\) gives
\[
      \log(w-v)\le d\log(1+e^{-a}) + adv/(w-v).
\]
Use natural logarithms, set \(L(w)=\log(2w/3)\) for positive \(w\),
and set \(L(0)=0\). At any \(0<x\le1/2\), if \(w>0\) and
\((1+x)v\le xw\), then \(w-v\ge 2w/3\) and \(v/(w-v)\le x\).
Using \(a=\log((1-x)/x)\) gives
\[
        L(w)\le dH(x),\quad H(x)=-x\log x-(1-x)\log(1-x).
\]

## Using lines with rational slope

Let \(Q=68719476736\). Use the line value
\[
        T_{A,B}(d,w)=A L(w)-B d\log 2
\]
where \(A,B\) are nonnegative integers. Say a line is valid when
\(T_{A,B}(d,w)\le rQ\log2\) for every chain of \(r\) steps of the
above kind starting at \((d,w)\) and ending with dimension at least
500 and size at most two. The zero line is valid.

Given a valid line \((a,b)\), choose \(x\in(0,1/2]\) and a new pair
\((A,B)\) satisfying
\[
 a\le A\le1000 B,\quad
 A\log((1+x)/x)\le(Q+B)\log2,\quad
 (A-a)H(x)\le(B-b)\log2 .
\]
The new line is valid by induction on the number of steps.

* At the end, \(L(w)\le (\log2)/2\) since \(w\le2\), so \(T_{A,B}\le0\).
* At \(w=0\) the conclusion is immediate.
* If \((1+x)v\le xw\), the logarithmic inequality makes the new line
  no larger than the old one at this very point.
* Otherwise \(L(w)-L(v)<\log((1+x)/x)\). Thus the new line at
  \((d,w)\) exceeds its value at \((d-1,v)\) by at most \(Q\log2\).

[diagonal.py](diagonal.py) constructs 1200 such lines. For each row
\(x=i/4096\), with \(K=8192\), it checks integers \(l,m,u\) satisfying
\[
   2^l\le i^K,\qquad 2^m\le(4096-i)^K,\qquad (4096+i)^K\le 2^u .
\]
Hence \(\log((1+x)/x)/\log2\le (u-l)/K\) and
\(H(x)/\log2\le 12-(il+(4096-i)m)/(4096K)\).
The line inequalities are checked by cross multiplication with these
upper bounds. The last pair is \(A=75622175865,\ B=51147949242\).

## Applying the last line

Suppose \(n\ge800\) and \(200t\le71n\) for either neighbour quotient.
The positive quotient \(t\) gives a chain from \((1,n)\) to
\((t,n-t+1)\) in the indices of \(B(q,d)\). Its last dimension is
at least 500, and the last size is at most two. The last valid line gives
\[
 (A-B)n\log2 - A\log3 \le (t-1)Q\log2.
\]
Since \(3^5<2^8\),
\[
             t \ge \frac{A-B}{Q}n+1-\frac{8A}{5Q} > \frac{71}{200}n
             \quad(n\ge800).
\]
The first coefficient exceeds \(0.3561468\). This is a contradiction.

For \(3\le n<800\), [the integer calculation](diagonal.txt) uses
the previous [fixed dimension capacity recurrence](Entropy.md)
with starting depth \(\lfloor71n/200\rfloor\). It rules out size at
most two at that depth. Smaller widths use positivity of the required
neighbour quotients.
