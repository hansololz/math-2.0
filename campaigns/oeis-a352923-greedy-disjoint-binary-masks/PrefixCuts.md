# The prefix estimate holds on every cut

Use the [network and notation](Flow.md). For every ideal \(S\) of low
inputs with \(M=2^n-1\notin S\), the [prefix method](Prefixes.md) proves
\[
 \log_2 H(S)\ \ge\ \frac{100776742268846}{281474976710656} n
                      -32768(300+2\log_2(n+1)).
\]
This includes ideals that never occur along the greedy path.
A lower bound \(n-1\) on the left would suffice for the conjecture.
The present estimate is a partial result. It also lower bounds
\(\log_2 P\) at chronological cuts through the visit to \(M\), since
each forced column entry precedes the corresponding processed input.

## Extending the labels

Keep \(f(M-x)=Nb(x)+y(x)\), \(y(x)\subseteq x\), with the notation
of [Prefixes.md](Prefixes.md). The pending missing masks
\(U=\{x:M-x\notin S\}\) form a downset containing zero. For \(z\in U\) set
\[
 h(z)=\max\big(\{0\}\cup
    \{b(x)+[z\ne y(x)]: x\notin U,\ z\subseteq y(x)\}\big),
 \qquad H(S)=\sum_{z\in U}2^{h(z)} .
\]
Let \(t=\lfloor\log_2 H(S)\rfloor\). We may assume \(t\le n\).
Define \(W,B_i,D_i\) by using \(h\) on \(U\) and \(b\) on the processed
masks. All these labels are at most \(t\). Indeed the empty mask alone
forces \(b(x)+[y(x)\ne0]\le h(0)\le t\) for every processed \(x\).
There is at most one pending mask of height \(t\), and at most one
processed mask of label \(t\), since its remainder must be zero.
In particular \(W(t,k)\le2\), and \(W(0,n)=2^n\).

Use only **processed** masks to define \(C_i\). Every proper deletion
of a remainder at threshold \(q\) belongs to the next threshold. For a
pending deletion this follows from the definition of \(h\). For a
processed one it follows from successor order. Equations (1) and (2)
of [Prefixes.md](Prefixes.md) therefore hold unchanged.

## The cost of projecting into the pending set

For \(0\le q\le t\), put
\[
      F(q,k)=\min(2^k,2^{t+1-q}),
\]
and set \(F=0\) otherwise. In (3) of the prefix proof, allow an
additional \(17F(q,k)\) on the right. Use only the projections in
that proof, with \(0\in J\).

For \(q<0\) all projections are counted in \(D\), so there is no error.
For \(0\le q<t\), at most \(H(S)2^{-q}\) pending inputs have label at
least \(q\). Count these against the error. For a processed input \(x\)
with label \(r\ge q\), denote its projected mask by \(u\). If the
projection is processed or lies in \(D\), the original argument works.
The other case has \(u\in U,\ h(u)\le q\). If \(r=q\) and the output
prefix belongs to \(J\), count it in \(C\). Otherwise let \(v=y(x)\bmod 2^k\).
It is a submask of \(u\) because the projection keeps the input suffix.
Thus \(v\in U\), and \(h(v)\ge r\).

For fixed \(v,r\) there are at most 16 inputs like this. The quotient
and remainder specify the successor uniquely, and there are at most 16
possible prefixes of the remainder. Hence the number of these inputs is
at most
\[
 16\sum_{v\in U}\max(0,h(v)-q+1)
       \ \le\ 16\,2^{-q}\sum_{v\in U}2^{h(v)}.
\]
All the charged inputs together also number at most \(16\cdot2^k\).
Combining the bounds gives the claimed error. At \(q=t\) use the
endpoint allowance from the original argument.

## Absorbing the additional error

Write \(G=E+F\). All four inequalities in [Prefixes.md](Prefixes.md)
now hold with the single right-side allowance
\[
       2^{42}\big(G(q,k)+G(q+1,k)+G(q+1,k+1)\big).
\]
Indeed each use of (3) costs \(17F\) and at most eight uses of (1)
cost at most \(8E\). The coefficients multiplying a second projection
are at most \(\lambda+2<2^{31}\).

For each certificate line one has \(R\nu>2\), checked explicitly by
[prefix_check.py](prefix_check.py). For \(k\le t-q\) this gives
\(\nu^q R^{-k} F(q,k)\le\nu^t\). For \(k>t-q\) the summand is at most
\(2\nu^t R^{t-q-k}\). Summing gives at most
\(2^{33}(n+1)^2\nu^t\) since \(1/(R-1)<2^{30}\). With the original bound
for \(E\), the full weighted error is now less than
\(2^{84}(n+1)^2\nu^{t+P}\) for old line error \(P\).
Multiplication by \(\nu^2<2^{62}\), the boundary corrections and
division by the margin \(2^{-64}\) still fit within the factor
\(2^{300}\) used there. The rest of the proof is identical. Its final
line bounds \(t\) from below, as required.

In particular, if \(S\) is the set of all proper submasks of \(M\), then
\(U=\{0\}\) and \(h(0)\le\min(m,p)\) for \(n\ge2\), giving another
route to the large-width neighbour bound.

As a finite check, [prefix_ideals.py](prefix_ideals.py) examines every
nonempty pending downset through width 5, including 7580 at width 5.
The [results](prefix-ideals.txt) check the projection charges directly.
