# Why the factor \(\log\log X\) can occur in the counting bound

Let \(B\) be a strictly increasing sequence of positive integers
starting at 1, with index divisibility and with unit steps at all
odd primes. Write \(H_B(X)\) for the number of \(n\le X\) of the form
\(n=pq\) with distinct odd primes \(p<q\) for which
\[
             B(n)=B(n-1)+1\quad\text{is a prime power}.
\]
The [finite interval sieve](interval-sieve.md) gives
\(H_B(X)\ll X\log\log X/\log X\). After **any** finite prefix of
[A211384](problem.md) there is such an extension with
\[
 \limsup_{X\to\infty}
       \frac{H_B(X)\log X}{X\log\log X}\ \ge\ \frac{1}{64\log2}.
                                                               \tag{1}
\]
This is separate from the [reciprocal sum example](mixed-example.md).
Here many products fall into a single interval \([X/4,X]\).
The result concerns a relaxed recurrence. We use the freedom to take
larger multiples at earlier composite indices, even though at each
counted product the step itself is the least possible. It leaves
the actual H3 question open.

## Prime groups

Fix a large integer \(X\), to be chosen after the given prefix.
Write \(L=\log\log X,\ R=\exp((\log X)/L^3)\).
For each power of two \(P\) with \(\log X\le P\le R\), set
\(Q=X/(4P)\). Take all primes in the following two sets.
\[
 \begin{aligned}
  \mathcal P_P&=\{P\le p<2P:\ p\equiv5\bmod12\},\\
  \mathcal Q_P&=\{Q\le q<2Q:\ q\equiv7\bmod12\}.
 \end{aligned}
\]
Only primes are included. All these sets are disjoint. In particular
\(Q=X^{1-o(1)}\), uniformly in the groups. A group starts with all
pairs \((p,q)\in\mathcal P_P\times\mathcal Q_P\).
Delete pairs under any of these conditions.

1. Some prime \(q_0\) from **any** large-prime set, smaller than
   \(q\), satisfies \(q_0-1\mid q-1\).
2. Some \(p_0\in\mathcal P_P\) divides \(q-1\) or \(pq-1\).
3. Some \(q_0\in\mathcal Q_P\) divides \(pq-1\).

Only primes participating in at least one remaining pair will be used.
The key distinction is that condition 1 ranges across groups while 2
and 3 concern a single group.

## Counting the deletions

We give details of the uniform estimates. In an interval of length
\(H\asymp X^{1-o(1)}\), the number of integers making two linear
forms simultaneously prime, both values above \(H^{1/2}\), is
\[
 \ll \frac{H}{(\log X)^2}
           \prod_{s\mid D,\ s\ {\rm prime}} (1+2/s)
\]
if outside the primes dividing \(2D\) the two forms each have one
root and the roots are distinct. Indeed, discard both roots at the
remaining odd primes through \(H^{1/256}\). Translate the interval
to the origin and use the [second moment sieve](all-factors.md)
with squarefree cutoff \(\lfloor H^{1/5}\rfloor\).
The mean of \(\log d\) under the full product weights is at most
\(16\log H/256\), so at least half the weight survives truncation.
The full unexceptional product over odd primes is
\(\gg(\log H)^2\) by Mertens' estimate. Omitting primes dividing
\(D\) gives the displayed cost. One root instead of two gives
\(\ll H/\log X\) if at most one additional prime is omitted.
All constants are uniform. For \(1\le D\le X^3\) the product cost
is \(O(L^2)\), by Mertens up to \(\log X\) and the bound
\(O(\log X)\) on the number of larger prime factors.

For deletion 1, write \(q=k(q_0-1)+1\). Here \(2\le k\le 4R\)
for large \(X\) since \(q_0\ge X/(4R)\). Sieve \(q_0\) and
\(kq_0+1-k\) over an interval of length \(Q/k\), taking
\(D=k(k-1)\). Both required primes exceed \(X^{2/3}\). The total
number of deleted \(q\)'s in this group is
\[
   \ll \frac{Q L^2}{(\log X)^2}\sum_{2\le k\le4R}\frac1k
    \ll \frac{Q}{L\log X}=o(Q/\log X).
\]

For deletion 2, fix \(p\). Each \(p_0\) gives at most two reduced
residue classes for \(q\) modulo \(p_0\), even when \(p=p_0\).
Sieve the progression parameter for primality of \(q\), omitting
\(p_0\). This costs
\[
   \ll \frac{Q}{\log X}\sum_{p_0\in\mathcal P_P}\frac1{p_0}
   \ll \frac{Q}{\log X\log P}=o(Q/\log X).
\]

For deletion 3, still fixing \(p\), write \(pq-1=kq_0\), where
\(p/3<k<2p\) and \(\gcd(k,p)=1\). Choose \(a\) with
\(pa\equiv1\bmod k\). The forms in \(u\) are
\[
              q=ku+a,\qquad q_0=pu+(pa-1)/k .
\]
Their determinant is \(-1\). Use \(D=kp\) in an interval of length
\(Q/k\). Summing over these \(k\) costs
\(O(QL^2/(\log X)^2)=o(Q/\log X)\) since their reciprocal sum
is bounded. All three estimates are uniform in \(P,p\).

By the [prime number theorem for fixed progressions, p. 2](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf#page=2)
with modulus 12, the two sets have sizes asymptotic to \(P/(4\log P)\)
and \(Q/(4\log X)\), uniformly as their smallest endpoints tend
to infinity. Thus the number of retained pairs is
\[
 (1+o(1))\frac{X}{64\log X}
           \sum_{\log X\le 2^i\le R}\frac{1}{i\log2}
       \sim\frac{X L}{64\log2\log X}.
\]
Indeed \(\log\log R=L-3\log L\) and \(\log\log\log X=\log L\).
Their products are distinct by unique factorization.

## Realization

Extend the true prefix to an odd endpoint at least 25. Take \(X\)
so large that the first \(P\) exceeds that endpoint by at least 3.
Process the indices in pairs \(a,b=a+1\), with \(a\) even.
Call \(b\) forced if it is a retained prime \(p\) or \(q\), or a
retained product \(pq\). Each has a unique group \(P\).
Immediately before processing \(a=P\), choose a fresh prime
\(r_P>B(P-1)\), distinct from all bases already chosen.

Write \(M_d\) for the LCM of the terms at the proper divisors of
\(d\). For each chosen base \(r_P\), maintain the following restriction
on any \(d\) processed so far with \(r_P\mid B(d)\).

* Either \(d\) is divisible by a retained prime in group \(P\),
* or \(d\) is divisible by a forced even predecessor \(a'\ge P\)
  from **any** group, meaning \(a'+1\) was forced.

At an ordinary pair choose \(B(a)\) a multiple of \(M_a\) above
the preceding value, avoiding zero modulo every chosen base that
does not divide \(M_a\), and also avoiding \(-1\) for those bases
when \(b\) is prime. The Chinese remainder theorem permits this,
since the bases exceed 3. If \(b\) is prime add 1. Otherwise
take a multiple of \(M_b\) above \(B(a)\) avoiding zero modulo
each chosen base not dividing \(M_b\). Any base inherited from
an LCM already satisfies the restriction by divisibility.

At a forced \(b\) in group \(P\), we claim \(r_P\nmid M_a\).
By the restriction it suffices to check two things about \(a=b-1\).

* No retained prime of this group divides \(a\). At \(b=p\) this
  follows from \(p-1<2P\) and parity. At \(b=q\) the large primes
  of the group are ruled out the same way, and deletion 2 handles
  the small ones. At \(b=pq\) use deletions 2 and 3.
* No earlier forced predecessor \(a'\ge P\) divides \(a\).
  At \(b=p\) we have \(a<2P\). At \(b=q\) we have
  \(a\equiv6\bmod12\), ruling out the predecessors of small primes
  which are multiples of 4. No product has yet occurred, and
  deletion 1 handles earlier large primes. At \(b=pq\) we have
  \(a\equiv10\bmod12\), divisible by neither 4 nor 3. If an earlier
  product predecessor \(a'\) divides \(a\), then \(a/a'\equiv1\bmod6\)
  since both are 10 modulo 12. This would give \(a/a'\ge7\), whereas
  the products lie in \([X/4,X)\) and \(X\) is large.

Choose \(j\ge2\) a sufficiently large multiple of \(\varphi(M_a)\)
and set \(B(a)=r_P^j-1,\ B(b)=r_P^j\). Euler's theorem supplies
divisibility at \(a\), and the choice of \(j\) gives strict increase.
The even index itself is an allowed forced predecessor for every
base already chosen. The odd term has only its own base and is at
a multiple of a retained prime of its group. Its required proper
divisor terms are 1 and, in the product case, earlier smaller powers
of that same base. Thus the restriction and index divisibility
hold by induction.

Finish through the first odd index at least \(X\), then repeat with
a larger \(X\), releasing the old restrictions and choosing fresh
bases. This proves (1). The proof is informal and self-reviewed.
The use of an arbitrarily large exponent at a forced predecessor
is essential to this construction. It gives no jump at a new index
of the true sequence.
