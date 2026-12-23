# A uniform bound at every cut, including masks with gaps

For a central word \(K\) with \(k\ge2\) occupied bits and **any** ideal
of already processed proper submasks, the forced sum defined below obeys
\[
                  H\ \ge\ 2^{\lfloor4459k/12500\rfloor+1}.                \tag{1}
\]
This extends the [35.672% argument](Uniform.md) to intermediate cuts.
It is a paper proof. For \(K=2^k-1\) this is the objective of the
[flow problem](Flow.md) and bounds the [potential](CutPower.md) from
below at every chronological low cut. The goal \(H\ge2^{k-1}\)
would suffice for the original conjecture in that case.

## The forced entries

Use \(D,b,y,K_d\) as in [Uniform.md](Uniform.md), so that
\(f(K-z)=D(b(z))+y(z)\) and \(y(z)\subseteq z\).
Represent the still pending submasks by their missing masks
\(U=\{z:K-z\text{ is pending}\}\), a downset containing zero.
For \(u\in U\) put
\[
 h(u)=\max\left(\{0\}\cup\{b(z)+[u\ne y(z)]:
             z\notin U,\ u\subseteq y(z)\}\right),\qquad
 H=\sum_{u\in U} 2^{h(u)} .
\]
At a chronological cut, all entries \(D(i)+u\) with \(i<h(u)\)
have been used. Each was compatible with the input certifying the
maximum and smaller than its successor. This proves the comparison
with the potential. The proof of (1) works without a chronological
realization.

For \(0\le d\le k\), form \(G(q,d)\) as the union of two sets.

* Include \(z\cap K_d\) for each processed witness \(z\notin U\)
  with \(b(z)\ge q\) and \(y(z)\subseteq K_d\).
* Include \(u\in U\) with \(u\subseteq K_d\) and \(h(u)\ge q\).

Then \(|G(0,k)|=2^k\) and \(|G(1,k)|\ge2^{k-1}-H\), since
at most \(|U|\le H\) entries were lost from the uncut first threshold.
If \(H<2^{T+1}\) for an integer \(T\ge0\), then \(|G(T,d)|\le2\)
for every \(d\). At most one pending mask can have height at least
\(T\). A processed witness at this threshold has \(b(z)=T\)
and \(y(z)=0\), by the bound on \(h(0)\). There is at most one by
injectivity.

## The cost of a projection

For \(w=|G(q,d)|,\ v=|G(q+1,d-1)|,\ d\ge1\), one has
\[
          w\le 2v+|C|+e,\qquad 2^q e\le H,                              \tag{2}
\]
where \(C\) is a family on \(K_{d-1}\) with every proper subset of its
members in \(G(q+1,d-1)\).

Project each counted input to \(u\subseteq K_{d-1}\). At most \(2v\)
land in the next family. Of the rest, charge pending entries from the
second bullet to \(e\). Otherwise choose a processed witness \(z\).
If \(y(z)\subseteq K_{d-1}\), then \(b(z)=q\), since a greater label
would qualify \(u\) via the same witness. Include \(y(z)\) in \(C\).
Each such remainder is distinct. Every proper subset \(a\) of it is
counted at the next threshold. For pending \(a\) this follows from
\(h(a)\), and for processed \(a\) it follows from the strict increase
of \(f\) and the bound \(y(a)\le a\).

In the other case \(y(z)\) uses the highest bit of \(K_d\). The mask
\(u\) must be pending. If it were processed, \(b(u)\le q\) would give
\(D(q)+y(z)\le f(K-u)\le D(q)+u\), an impossibility. Consequently
\(a=y(z)\cap K_{d-1}\subseteq u\) is pending and \(h(a)>b(z)\).
Charge this instance to \(e\) at \(a\). For each \(a\) there is at most
one such charge per label \(q\le b(z)<h(a)\), since the label and
\(a\) determine the successor. Adding at most one charge at \(a\) from
the pending bullet gives at most \(1+h(a)-q\le2^{h(a)-q}\) whenever
\(h(a)\ge q\), and none otherwise. Summing proves (2).

## Large masks

Let \(T=\lfloor4459k/12500\rfloor\) and suppose \(H<2^{T+1}\).
For \(k\ge3200\), follow \(q=1,\ldots,T\) with \(d=k-q+1\) and use
the enlarged, capped counts
\[
       W(q,d)=\min\{2^{d-1},\ |G(q,d)|+4\cdot 2^{T-q}\}.
\]
The first is \(2^{k-1}\), since \(4\cdot 2^{T-1}>H\).
The last is at most six. Every dimension is at least 2048.

Take successive enlarged counts \(W,V\) and put \(a=4\cdot 2^{T-q-1}\).
We need the entropy estimate (3) of [Uniform.md](Uniform.md) only if
\(W\ge3V\). In this case \(V\) cannot equal its cap \(2^{d-2}\),
so \(V=v+a\). Equation (2) gives \(e\le a\) and
\[
           W-V\le |C|+v+e+a .
\]
As before the \(|C|+v\) encoded words have total rank at most \(dv\).
Keep only as many as needed, or add up to \(e+a\) unused words of
rank at most \(d/2\). At least half of the cube has such rank and
\(W-V\le2^{d-1}\), so the required words exist. Total rank is at
most \(dv+(e+a)d/2\le dV\). This is precisely the input to (3).

Shift each constant \(C\) of the lines in [Uniform.md](Uniform.md) down
by \(3/16\), including the starting constant. With the shifted constants
the checks are \(2A+C\le2048B\) and \(1+C>8A/5\) at the last line for
the latter inequality. This suffices since \(L(6)=2\). The same backwards
induction now yields \(T>4459k/12500\), a contradiction.

## Small masks and controls

For \(4\le k<3200\), begin at \(q=T,d=k-T\) with bound two. Proceed
backwards to \(q=0,d=k\) by the rank interpolation in
[Uniform.md](Uniform.md), adding \(2^{T-q+1}-1\) to each new bound
at threshold \(q\). Equation (2) justifies this allowance. The result
is strictly less than \(2^k=|G(0,k)|\) in every case.
[uniform_cuts.py](uniform_cuts.py) checks both numerical parts.
See [the output](uniform-cuts.txt). The margin printed by the shared
line generator is before the shift. The shifted inequalities are checked
separately by the callback.

For \(k=2,3\) an empty processed family gives \(H=2^k\). Otherwise
\(h(0)\ge1\), since no successor is zero, giving the result for \(k=2\).
At \(k=3\), if \(H\le3\) then \(|U|\le2\) and \(|G(1,3)|\le2\).
At most one processed label is positive. A processed label-zero
remainder is nonempty and must be a singleton, since any larger set
has at least three proper subsets in \(G(1,3)\). There are at most
three such remainders and hence at most six masks in total, impossible.

[uniform_check.py](uniform_check.py) gives a second arithmetic check.
It starts with \(2^k\) at threshold zero. In the forward rank calculation
of [Uniform.md](Uniform.md) substitute \(w-(2^{T-q+1}-1)\) for \(w\)
at each step, flooring at zero. Even allowing that many losses the
[independent calculation](uniform-audit.txt) requires at least three
members at the last threshold in all 3196 cases. It also checks the
shifted line conditions using binary squaring.

[cut_projection.py](cut_projection.py) checks (2) directly on small
examples, building nonempty downsets by splitting at a bit into two
nested downsets. The [control](cut-proj8.txt) includes 424480 cuts for
weight five and all placements in eight bits. Run the following from
the project root.

~~~powershell
$d = 'campaigns/oeis-a352923-greedy-disjoint-binary-masks'
.\.local\venv\Scripts\python.exe "$d/uniform_cuts.py"
.\.local\venv\Scripts\python.exe "$d/uniform_check.py"
.\.local\venv\Scripts\python.exe "$d/cut_projection.py" 8 5
~~~
