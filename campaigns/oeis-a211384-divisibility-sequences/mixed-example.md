# Why the mixed-index condition alone does not improve the order of the bound

Take any finite prefix of [A211384](problem.md). There exists an extension
\(B\) with strict increase, \(d\mid n\Rightarrow B(d)\mid B(n)\)
and \(B(p)=B(p-1)+1\) at every odd prime, such that
\[
 \sum_{\substack{n\le X,\ n=pq,\ p<q\ {\rm primes}\\
             B(n)=B(n-1)+1\ {\rm a\ prime\ power}}}\frac1n
                 \gg\log\log X.                                \tag{1}
\]
Thus the order of the [upper bound](jump-mass.md) for prime-power
jumps, even restricted to mixed indices, is sharp for these properties.
The lower example even has \(B(p),B(q),B(pq)\) powers of one prime
at each selected pair. It relaxes the least-multiple rule at some
earlier composite indices. It cannot be used to refute the original
conjecture or infer a lower bound for the actual sequence.

## Selecting many pairs

Choose a sufficiently large integer \(M\), and take all primes
\(\mathcal P\) between \(M\) and \(M^{3/2}\). By Mertens' estimate
\(\sum_{p\in\mathcal P}1/p=\log(3/2)+o(1)\). The weight of unordered
pairs \(p<q\) with weight \(1/(pq)\) therefore tends to
\((\log(3/2))^2/2\). Discard the pairs with \(p\mid q-1\).
At most one such \(p\) occurs per \(q\), since \(q-1<M^2\).
This costs \(O(1/M)\).

Mark each prime independently with probability \(1/2\). Retain in
\(S\) the marked primes \(p\) with no marked divisor of \(p-1\).
Use all the remaining pairs \(p,q\) with both endpoints in \(S\)
and with no marked divisor of \(pq-1\). For each eligible pair at
most four primes have to be left unmarked, one each from \(p-1,q-1\)
and at most two from \(pq-1<M^3\). None is an endpoint. Thus each
pair is used with probability at least \(2^{-6}\). There is a choice
for which the used pairs have weight bounded below by a positive
absolute constant. The construction ensures that no \(s\in S\)
divides the predecessor of any selected prime or any used product.

## Realization in disjoint intervals

Start with the true sequence through an odd \(K\ge25\) beyond the
prescribed prefix. Choose \(M>K+2\) odd, fill normally through
\(M-2\), and choose a prime \(r>B(M-2)\). Work through \(M^3\)
in even-odd pairs, with selected primes and used products as the
forced odd endpoints \(b\). Require that any index not divisible by
a prime of \(S\) have term coprime to \(r\) for the duration of the
stage. This already holds up to \(M-2\) by the size of \(r\).

Use the [pair construction](fixed-cofactor.md#realizing-the-powers)
with \(r\) in place of 7 and this new protection condition. In detail,
for forced \(b\), all terms at proper divisors of \(b-1\) are
coprime to \(r\), since no selected prime divides \(b-1\).
Take a sufficiently large power \(r^j\) congruent to 1 modulo their
LCM. Set \(B(b-1)=r^j-1,\ B(b)=r^j\). At a used product the two
proper prime terms are already smaller powers of \(r\). At any other
even step choose a multiple avoiding zero modulo \(r\) when protected
and avoiding \(-1\) when followed by an ordinary prime. At ordinary
primes add one, and at other odd composites use a multiple avoiding
zero when protected. Protection passes to divisors, and \(r>3\), so
the first three strictly larger multiples always suffice at ordinary
composite steps. All required divisibilities follow by induction.

Repeat with \(M\) replaced by \(M^4\), filling intervening pairs
normally and choosing a fresh prime at each stage. The number of
stages completed by \(X\) is \((\log\log X)/\log4+O(1)\). Unique
factorization makes all used products distinct, proving (1).

This is a self-reviewed informal argument. The
[fixed-cofactor example](fixed-cofactor.md) has a stronger restriction
on where the least-multiple rule may fail and a smaller reciprocal
sum. The two examples use different sequences.
