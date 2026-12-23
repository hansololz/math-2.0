# A direct bound checked in Lean

For [A352923](https://oeis.org/A352923), write \(M=2^n-1\),
\(c(s)=M\), \(m=c(s-1)/2^n\), \(p=c(s+1)/2^n\). In [Proof.lean](Proof.lean),
the two concluding estimates on the real greedy sequence are
\[
 16n < 49p+15\quad(n\ge1),\qquad
 16n < 49m+38\quad(n\ge2).
\]
These theorems are weaker than the target \(n\le\max(m,p)\).
They require no search through values of the sequence. See the
[Lean verification and axiom report](bounds-report.txt).
The stronger [35% estimate](Rank.md) uses a separate paper argument.

## Why weight the masks?

Use the decreasing families \(B_q\) of [Rank.md](Rank.md).
Here \(B_q\) consists of masks \(x\subseteq M\) such that the successor of
\(M-x\) has quotient at least \(q\) on division by \(2^n\). These are the
families used in the [public research notes](https://lefttosolve.com/p/oeis-a352923/agent.txt).
An exact departure can send weight down every edge to its immediate
predecessors. A strict departure can use its distinct remainder. The
difficulty is that a small mask of rank \(k\) could be asked to pay
for \(n-k\) immediate successors. Choose a weight that compensates
for this large number.

Define
\[
 w_0=1,\qquad w_{k+1}=w_k\min\left(1,\frac{3(k+1)}{n+1}\right),
 \qquad W_q=\sum_{x\in B_q}w_{|x|}.
\]
We claim \(W_q\le1+3W_{q+1}\). For each nonempty member of \(B_q\)
whose immediate predecessors all lie in \(D=B_{q+1}\), distribute its
weight equally among them. Every other nonempty member lies outside \(D\)
and has a strict remainder in \(D\), so it can transfer all its weight to
that remainder. These remainders are distinct for the fixed quotient
\(q\). Thus a mask of rank \(k\) in \(D\) receives at most
\[
        (n-k)\frac{w_{k+1}}{k+1}+w_{k+1}\le3w_k.
\]
The empty mask costs at most one. This proves the claim.

## Endpoints and constants

Set \(x=(n+1)/3\). Until the weight stops decreasing we have
\(w_k=k!/x^k\). Consequently \(1/w_k\le e^x\), by taking just one
term of the exponential series, and this bound persists on the
constant part. Because \(|B_1|=2^{n-1}\), for \(t\ge1\) and \(|B_t|\le b\),
\[
  2^n\le 2W_1 e^x\le 3^{t-1}(2W_t+1)e^x
       \le 3^t \frac{2b+1}{3} e^x.
\]
The choices \((t,b)=(p,1),(m,2)\) are justified in [Rank.md](Rank.md).
Writing \(u=8000/2719\) and \(a=(2b+1)/3\), cubing and using \(e<2.719\)
gives \(u^n<27^t a^3(2719/1000)\). The rational inequalities
\(27^{16}\le u^{49}\) and
\((a^3\cdot2719/1000)^{16}\le u^j\), with \(j=15\) or \(38\)
respectively, finish the proof.
