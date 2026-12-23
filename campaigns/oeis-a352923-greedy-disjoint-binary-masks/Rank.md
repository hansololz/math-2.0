# A uniform bound for both neighbours in A352923

For the [Broadhurst conjecture](https://oeis.org/A352923), define \(m,p\) by
\(c(s-1)=2^n m\) and \(c(s+1)=2^n p\) when \(c(s)=2^n-1\).
The full conjecture asks for \(\max(m,p)\ge n\).

**Partial result.** For \(n\ge2\) we have
\[
                   20\min(m,p)>7n .
\]
Also \(p=1\) for \(n=1\), when \(m=0\).
This is a mathematical argument with a finite integer check. The rank
recurrence and its endpoint estimates are checked in [Proof.lean](Proof.lean).
The integral estimate and the long certificate below are a paper argument.
The same strict 35% conclusion now has a separate [Lean proof via binary
entropy](Entropy.md) with its own shorter certificate.

The [public research notes](https://lefttosolve.com/p/oeis-a352923/agent.txt)
already report an asymptotic rank estimate (note 2451690) and a different finite
encoding bound from @vavo. The argument below gives an explicit finite recurrence,
an error bound for the integral, and a certificate covering small dimensions.
The estimate concerns each neighbour separately.

## The masks

Write \(N=2^n\), \(M=N-1\). Prefix the sequence with zero and let \(f(y)\)
be the successor of \(y\). Only successors of numbers at most \(M\) are needed.
We can condition on the occurrence of \(M\) as in the conjecture. Every proper
submask of a number occurs earlier, since it would have been an available smaller
choice whenever the number was taken. In particular every \(y\le M\) occurs by
time \(s\). If \(y\) is a proper submask of \(z\le M\), then \(f(z)\) was
available and disjoint from \(y\) at its turn. Thus \(f(y)<f(z)\), using
injectivity. These statements include \(y=0\) since \(f(0)=1\).

For \(0\le x<N\), put
\[
 f(M-x)=N b(x)+d(x),\qquad 0\le d(x)<N,\qquad
 B_q=\{x:b(x)\ge q\}.
\]
Here \(d(x)\) is a submask of \(x\). The \(B_q\) are decreasing downsets.
If \(d(x)\ne x\), then \(b(d(x))>b(x)\). Indeed the successor for
\(M-d(x)\) is larger and its remainder is at most \(d(x)\).
If \(d(x)=x\), the same strict jump holds for every proper submask of \(x\).

We have \(|B_1|=N/2\). In each complementary pair \(x,M-x\), the earlier member
can take a successor below \(N\) because the other is available. The later member
cannot because every eligible low mask is a submask of the earlier one.
Also \(B_p=\{0\}\) by strict monotonicity and \(f(M)=pN\).
For \(n\ge2\), \(s>1\) and \(m\ge1\). If \(x\in B_m\), then the position of
\(M-x\) is at least \(s-2\), since otherwise \(mN\) was still available
and disjoint, and equality of the successor to \(mN\) would be too early.
The position \(s-1\) itself is occupied by \(mN\ge N\).
Thus \(|B_m|\le2\).

## One step of growth

For a downset \(D\), let \(C(D)\) consist of the empty mask and every mask
all of whose immediate predecessors belong to \(D\). This includes \(D\).
With \(D=B_{q+1}\), each member of \(B_q\setminus C(D)\) has \(b(x)=q\)
and \(d(x)\ne x\). The map to \(d(x)\) injects those members into \(D\)
because the successors are distinct and the quotient is fixed. Hence
\[
                  |B_q|\le |D|+|C(D)|.
\]

Let \(a_k=\binom nk\), \(A_k=\sum_{i=0}^k a_i\), \(A_{-1}=0\).
Define \(L\) by linear interpolation between
\((A_{k-1},A_k)\) for \(0\le k\le n+1\), with \(A_{n+1}=N\).
A mask of size \(k+1\) in \(C(D)\) has all \(k+1\) lower neighbours in \(D\).
Counting edges gives
\[
 |C(D)|\le 1+\sum_{k=0}^n \frac{n-k}{k+1}|D_k|\le L(|D|),
\]
where \(D_k\) is rank \(k\). The coefficients decrease, so at fixed total
the maximum fills the ranks of capacity \(a_k\) from the bottom, allowing
a partial last rank. This gives exactly the indicated interpolation.

Consequently \(g(v)=v+L(v)\) bounds growth from one threshold to the previous
one. Starting at \(v=2\), at least as many iterations as needed to reach
\(N/2\) must fit within \(t-1\) steps, for either \(t=m\) or \(t=p\).
This also holds if \(B_m\) is empty, since \(g\) is increasing.

## A bound valid in arbitrary dimension

On \([1,N]\) write \(h(v)=\log(g(v)/v)\). Concavity of \(g\) and
\(g(0)=1\) imply that \(h\) decreases, and \(L(v)\ge v\) gives \(h\ge\log2\).
Consider
\[
 F=\int_1^{N/2}\frac{dv}{v h(v)} .
\]
The part up to 2 contributes at most 1. Advance from 2 in steps
\(v\mapsto w=\min(g(v),N/2)\). A step contributes at most
\[
 \frac{\log(w/v)}{h(w)}
 \le \frac{h(v)}{h(w)}
 \le 1+\frac{h(v)-h(w)}{\log2}.
\]
Telescoping over at most \(t-1\) steps gives
\(F\le t+\log_2(n+2)-1\), since \(h(1)=\log(n+2)\).

For \(1\le j\le\lfloor(n-1)/2\rfloor\), put \(R_j=A_j/A_{j-1}\).
The interval \([A_{j-1},A_j]\) contributes at least
\(\log R_j/\log(1+R_j)\). We have \(R_j\ge(n-j)/j\)
by summing \(a_{i+1}\ge ((n-j)/j)a_i\) for \(0\le i<j\).
The function \(\log u/\log(1+u)\) increases for \(u\ge1\). Thus each
contribution is at least \(\alpha(j/n)\), where
\[
 \alpha(x)=\frac{\log((1-x)/x)}{\log(1/x)},\qquad
 I=\int_0^{1/2}\alpha(x)\,dx .
\]
With \(\alpha(0)=1\), the function decreases from 1 to 0. Upper rectangles
of width \(1/n\), shortening the last one if needed, give \(F\ge nI-1\).
It follows that
\[
                      t\ge nI-\log_2(n+2).
\]
The integer check below gives \(I>0.3505\). For \(n\ge32768\),
\(\log_2(n+2)<n/2000\) by comparison at 32768 and differentiation.
This proves the strict bound in the stated large range.

## Finite certificate

Run [rank_certificate.py](rank_certificate.py) with the project Python.
The integral lower sum uses right endpoints \(j/D\) with \(D=P=8192\),
\(1\le j\le D/2\). The comparison
\((D-j)^P\ge j^{P-k}D^k\) certifies \(\alpha(j/D)\ge k/P\).
The sum of the accepted \(k\)'s was 23534780, giving
\(I\ge23534780/67108864>0.3505\). Floating point only proposes each \(k\).

For \(2\le n<32768\), [rank_bound.py](rank_bound.py) gives the direct
integer recurrence with growth rounded down. A faster upper bound on growth
uses the current rank \(k\), \(a=A_{k-1}/a_k\), \(y=(v-A_{k-1})/a_k\).
Start at \(k=1\), \(a=y=1/n\). On applying \(g\) advance to rank \(k+1\)
by replacing the pair with
\[
  \left((a+1)/r,\ y+(a+y)/r\right),\qquad r=(n-k)/(k+1).
\]
While \(y>1\) and the middle rank has not been reached, re-express the
same number at the next rank using \(((a+1)/r,(y-1)/r)\), recalculating
\(r\) each time. Round all quantities upwards to multiples of \(2^{-30}\).
Monotonicity of each formula and of \(g\) preserves an upper bound. If a
rounding crosses a rank boundary, the new rank simply represents a larger
upper endpoint. At \(k=\lfloor n/2\rfloor\), reaching \(N/2\) means
\(y\ge1/2\) for even \(n\) and \(y\ge1\) for odd \(n\).

The accelerated [GPU calculation](rank_cuda.py) checked every integer
in the finite range. It uses 64-bit unsigned intermediates. The factors
in a product are bounded by \((n+4)2^{30}\) and \(n+1\), with less than
\(n+1\) added for rounding. Runtime guards reject larger inputs.
[Results](rank-gpu.txt) include Python comparisons and the minimum of
\(20t-7n\) for the returned lower bounds on \(t\). The overall minimum
was 6, attained at \(n=2\). The [CPU replay](rank-cpu.txt) with Python
integers covered the same range. This proves the finite part.
