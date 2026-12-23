# A minimum cut that would imply A352923

Let \(N=2^n\), \(M=N-1\), and \(f(x)\) be the next term after the
occurrence of \(x\). All the inputs in this note are below \(N\).
Write \(f(x)=q_xN+y_x\) with \(0\le y_x<N\). The remainder \(y_x\)
is a submask of \(M-x\). Use \(z\subseteq y\) to denote submask inclusion.

Take any set \(S\) of low inputs closed under taking submasks, with
\(M\notin S\). For \(0\le z<N\), put
\[
 a_S(z)=\max\big(\{0\}\cup
       \{q_x+[z\ne y_x]:x\in S,\ z\subseteq y_x\}\big),
 \qquad
 H(S)=\sum_{z:\ M-z\notin S}2^{a_S(z)}.
\]
The conjectural strengthening is \(\min_S H(S)\ge N/2\).

## Why this would suffice

For the set of all proper low inputs the only surviving \(z\) is zero.
Its exponent is
\[
       a_S(0)=\max_{0\le x<M}\left\lceil f(x)/N\right\rceil .
\]
The maximum can be taken just over \(x=M-2^i\), \(0\le i<n\), because
successors strictly increase under inclusion. Each \(f(x)\) here is
strictly below \(pN=f(M)\). For \(n\ge2\) it is also at most \(mN\),
the predecessor of \(M\), since that positive multiple is still available
at any earlier low input. Thus \(a_S(0)\le\min(m,p)\).
If \(H(S)\ge N/2\) then both neighbours are at least \(n-1\) in quotient.
They are distinct, so the larger is at least \(n\). At \(n=1\) the
conclusion follows directly from the sequence.

At an actual cut before a low visit \(S\) is the set of earlier low
inputs. Its exponent \(a_S(z)\) is at most \(e_t(z)\) from
[CutPower.md](CutPower.md). All \(jN+z\) with
\(j<q_x+[z\ne y_x]\) and \(z\subseteq y_x\) were compatible with \(x\)
and smaller than its chosen successor. Hence they occurred by the time of
\(x\). The minimum here also includes sets never seen in chronological order.

## Network and exact evaluation

Make one vertex for each low input and use \(M\) as the sink. A new
source has a unit edge to each input, including the sink. Use capacity
\(N+1\) wherever an edge is called unrestricted below, since cutting all
source edges costs only \(N\).

* Put an unrestricted edge from each input to each immediate submask.
* For each \(z\), make vertices \((z,i)\) for \(0\le i<q_{M-z}\).
  Put an edge of capacity \(2^i\) from this vertex to input \(M-z\).
  Use unrestricted edges to \((z,i-1)\) when \(i>0\), and to \((w,i)\)
  when \(w\) is an immediate submask of \(z\).
* For \(x\ne M\), use an unrestricted edge to \((y_x,q_x-1)\) if
  \(q_x>0\). Also use unrestricted edges to \((w,q_x)\) for every
  immediate submask \(w\) of \(y_x\).

All required vertices exist. The quotient is nonincreasing in the
missing mask. Also \(q_{M-y_x}\ge q_x\), and \(q_{M-w}>q_x\) for
\(w\subsetneq y_x\). For the strict comparison, \(M-w\) properly
contains \(x\), and its successor has remainder at most \(w<y_x\).

A minimum cut cannot cross an unrestricted edge. Its low inputs on
the source side form an admissible \(S\). They force all \((z,i)\)
with \(i<a_S(z)\) onto that side. For a fixed \(S\), putting exactly
those vertices on that side respects every unrestricted edge. Each
remaining input \(M-z\) costs one for the edge from the source plus
\(1+2+\cdots+2^{a_S(z)-1}\) from the forced vertices. This is
\(2^{a_S(z)}\), also for exponent zero with the sum empty. The minimum
cut value therefore equals \(\min_S H(S)\).

## Checks

[forced.py](forced.py) mode 0 computes an integral flow by Dinic's
algorithm. It checks capacities and vertex balances and evaluates the
reported minimizing set directly by iterating over all submasks of each
remainder. It also checks all possible admissible sets through \(n=3\).

[ideal.ps1](ideal.ps1) uses the saved successor array and a push-relabel
algorithm. It starts with one unit at each low input and allows unused
supply. A second pass over all arcs checks capacities and recomputes the
balance at each vertex from the reverse residual capacities. Every balance
must be nonnegative. Summing balances on the sink side proves that the
amount collected at the sink is a lower bound on every cut. For the
matching upper bound, the code checks the proposed inclusion ideal and
evaluates its cost without the flow graph. For each \(z\) it uses the
largest quotient at remainder exactly \(z\), and one more than the
largest quotient on a proper supermask. The latter maximum comes from
a downward pass from \(M\) to zero.

The solvers agree on every minimum for \(2\le n\le15\).
[Small Python run](forced11.txt), [larger Python run](forced15.txt),
[second solver through 16](ideal16.txt) and [continuation](ideal22.txt)
contain the integers. A minimizing set need not be unique. Only mode 0
corresponds to the definition above. These are finite calculations.
A uniform flow or a uniform direct lower bound is still needed.
