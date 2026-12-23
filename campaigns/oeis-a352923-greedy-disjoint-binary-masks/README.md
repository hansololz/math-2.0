# Lower bounds for neighbours in the greedy disjoint binary permutation

**The conjecture remains open in this work.** We prove lower bounds for
both neighbours and check the conjectured inequality in a finite range.
The strongest uniform bound also applies to masks whose set bits have gaps.

Start with $c(0)=0$ and $c(1)=1$. Each next term is the smallest unused
positive integer sharing no set bit with the previous term. This gives
[OEIS A109812](https://oeis.org/A109812). When $c(s)=2^n-1$, disjointness
forces both neighbours to be multiples of $2^n$. Write

```math
m=c(s-1)/2^n,\qquad p=c(s+1)/2^n,\qquad r(n)=\max(m,p).
```

David Broadhurst's [A352923 conjecture](https://oeis.org/A352923) asks
whether $r(n)\ge n$ for every $n\ge1$. For example, $c(4)=3$ has
neighbours 4 and 8, so $m=1$, $p=2$ and $r(2)=2$.

## Results and evidence

| Range | Result | Evidence |
|---|---|---|
| $n\ge2$ | $200\min(m,p)>71n$ | Lean, [Binary.Diagonal.both](Proof.lean#L5302) |
| $1\le n\le16$ | $p\ge n$ and $m\ge n-1$, hence $r(n)\ge n$ | Lean, [Binary.Trace.neighbours](Proof.lean#L5533) and [Binary.Trace.finite](Proof.lean#L5540) |
| $n\ge2$ | $12500\min(m,p)>4459n$ | [Paper argument and integer checks](Uniform.md) |
| $n\ge2^{39}$ | $\min(m,p)>0.358n$ | [Prefix argument and certificate](Prefixes.md) |
| $1\le n\le30$ | Both scans give $p\ge n$ and $m\ge n-1$ | [Enumeration and algorithms](Enumeration.md) |

For a mask $K=c(s)$ with $k\ge2$ set bits, order the nonnegative
integers disjoint from $K$ by size, starting at index zero. Let $t$ be
the index of either neighbour. The [uniform argument](Uniform.md)
gives $12500t>4459k$. The [formal theorem for arbitrary masks](Proof.lean#L2703)
gives $20t>7k$. When $K=2^n-1$, these indices are exactly $m$ and $p$.

The key counting step projects submasks onto their lowest occupied bits.
A projected input counts whenever **some** original input has a successor
meeting the threshold and keeping its bits inside the projection or outside
$K$. Keeping these witnesses makes the argument work even for masks with gaps.
The numerical checks verify inequalities used in the arguments. The paper
proofs still need independent review.

## Candidate sequence extension

The [OEIS table](https://oeis.org/A352923/b352923.txt) checked on
December 23, 2026 ended at $n=18$. Both scans agree with its entries
and give the following [12 additional rows](A352923-extension-check.tsv)
for $19\le n\le30$.

```text
21, 22, 22, 24, 24, 26, 26, 28, 28, 30, 30, 32
```

[OEIS A352920](https://oeis.org/A352920/internal) already discusses
graphical evidence for the first four widths in this range. The trie
scan also reached $n=31$. That observation is listed separately in
the [enumeration](Enumeration.md) and excluded from the extension.

## Reproducing the checks

Run from the project root after [setup](../../README.md). Keep Python
assertions enabled. The first two commands compare the saved outputs.
[Enumeration](Enumeration.md#reproduction) explains how to regenerate
them from scratch.

~~~powershell
$d = 'campaigns/oeis-a352923-greedy-disjoint-binary-masks'
$python = '.\.local\venv\Scripts\python.exe'
& $python "$d/check_extension.py"
& $python "$d/audit.py" 31 30 b
& $python "$d/uniform.py"
& $python "$d/uniform_check.py"
& $python "$d/prefix_check.py"
.\lab.cmd Verify oeis-a352923 -PlannedGiB 10
~~~

The [Lean 4.36.0 report](trace16-report.txt) records 42 axiom checks.
Only `propext`, `Classical.choice` and `Quot.sound` occur. The SHA-256 of
the verified [source](Proof.lean) is
`7F18F536070D0D784CD739DB9462C97ECB6FBD500DE64047E9D47A03E4A49974`.
[Goal](Proof.lean#L33) defines the conjecture.
[Binary.Trace.reduce](Proof.lean#L5545) leaves all widths from 17 onward
to be proved in Lean.

## Prior work and scope

The [formal statement](https://github.com/lefttosolve2/open-math-agents/blob/ba7c801458f368fd65dc5ac5f859456c3543702b/statements/oeis-a352923.lean)
is credited to `max-otc`. The [first reduction](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/oeis-a352923.R1.lean)
by `eoin-or` includes the underlying greedy comparisons. In the
[public research notes](https://lefttosolve.com/p/oeis-a352923/agent.txt),
`wzwzwz9394` reported an earlier asymptotic lower bound of 0.35078687
for $\min(m+1,p)/n$ on December 12, and `vavo` discussed fixed-prefix
comparisons on December 14. These AI-assisted results are offered for
review without a claim of priority or acceptance by OEIS or Left to Solve.
