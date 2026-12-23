# A352923 enumeration and checks

For \(N=2^n\) let \(s\) be the index of \(N-1\) in the greedy sequence,
with zero at index zero. The two neighbours, in order, are \(mN,pN\).
The table uses the original numerical greedy rule. Both implementations
agree through 30, including the independent row checks below.
The final row is from the trie alone.

| \(n\) | \(s\) | \(m\) | \(p\) |
|---:|---:|---:|---:|
| 1 | 1 | 0 | 1 |
| 2 | 4 | 1 | 2 |
| 3 | 16 | 4 | 3 |
| 4 | 28 | 3 | 4 |
| 5 | 76 | 6 | 5 |
| 6 | 162 | 6 | 7 |
| 7 | 418 | 8 | 7 |
| 8 | 650 | 8 | 9 |
| 9 | 1892 | 10 | 9 |
| 10 | 3555 | 10 | 11 |
| 11 | 7252 | 11 | 12 |
| 12 | 20059 | 14 | 13 |
| 13 | 39786 | 14 | 13 |
| 14 | 84653 | 16 | 15 |
| 15 | 174566 | 18 | 15 |
| 16 | 343911 | 18 | 17 |
| 17 | 690189 | 18 | 17 |
| 18 | 1688099 | 20 | 19 |
| 19 | 3366971 | 20 | 21 |
| 20 | 7131089 | 22 | 21 |
| 21 | 14446268 | 22 | 21 |
| 22 | 31036955 | 24 | 23 |
| 23 | 62485240 | 24 | 23 |
| 24 | 145444358 | 26 | 25 |
| 25 | 290692248 | 26 | 25 |
| 26 | 624275567 | 28 | 27 |
| 27 | 1249228894 | 28 | 27 |
| 28 | 2543827507 | 30 | 29 |
| 29 | 5050954020 | 30 | 29 |
| 30 | 10328226235 | 32 | 31 |
| 31 | 20440401051 | 31 | 32 |

All these widths satisfy the stronger successor inequality \(p\ge n\)
and the sufficient condition \(\min(m,p)\ge n-1\).
Through width 30 the first term with \(n\) set bits is \(2^n-1\) except
when \(n=3\), where it is 14 at index 14. These are finite observations.
No priority claim is being made for the table.

## Two algorithms

Both algorithms store visited terms and rely on the fact that every
submask of a visited number has been visited. Otherwise that smaller
submask would have been a compatible unused choice when the number was
first selected. Each implementation also checks a literal greedy scan
at the beginning.

[trie.ps1](trie.ps1) keeps the first unused power of two \(H\).
For current term \(x\), try \(H-1-x\). If this has appeared, every
compatible number below \(H\) has appeared and \(H\) itself is next.
Otherwise, from the highest bit down, clear each set bit if the remaining
mask is unused. A previously seen maximum for a block of suffixes
excludes that whole block by submask order. See [the output](rows31b.txt).
The literal control covers 4096 steps. The potential measurement uses
the step accounting in [Excursions.md](Excursions.md).

[bracket.ps1](bracket.ps1) independently uses the least unseen number
\(g\) and the two most recent terms \(w,x\). Its lower endpoint is
the least compatible number at least \(g\), obtained by setting all bits
of \(x\) in \(g-1\), adding one, then clearing those bits. This increments
at the least zero bit outside \(x\) and clears the lower bits.
If the endpoint is unused, take it. Otherwise an upper endpoint is \(w\)
plus the lowest bit absent from both \(w,x\). This is disjoint from \(x\)
and properly contains \(w\), so it is unused since the only term after
\(w\) is \(x\), which cannot equal this positive compatible endpoint
when \(w>0\). The initial cases finish at the lower endpoint.

With endpoints \(a,b\), let \(r\) be the highest differing bit value.
The largest compatible integer in the lower half is obtained by setting
the bits below \(r\) in \(a\) and clearing the bits of \(x\). If used,
skip the lower half and move to the next compatible number. Otherwise
use this maximum as the new upper endpoint. When both endpoints lie in
the same aligned group of 64, a word operation finds the first unused
compatible bit. The search checks its answer against both endpoints.
The implementation uses the binary exponent of an exactly representable
positive integer for the highest bit. All inputs to that operation are
below \(2^{38}\) or single powers of two. The literal control covers
8192 steps. See [the output](bracket30b.txt).

An interruption ended the initial processes after widths 30 and 27.
The new processes ran from zero. [audit.py](audit.py) compares the
overlap with [the first trie run](rows31.txt) and
[the first bracket run](bracket30.txt), and compares the two restarted
enumerations. See [the audit through 30](audit30.txt).

## What the two algorithms compare

For \(q\ge1\) let \(B_q\) count low inputs whose successor quotient is
at least \(q\), including the input \(N-1\). Among those with quotient
exactly \(q\), let \(T_q\) count those for which the input and the
successor residue sum to \(N-1\). Write \(I_q\) for the number of
row-\(q\) words followed by a low term, \(H_q\) for those among them
preceded by a high term. The low terms are precisely the ones below \(N\).

* \(B_1=N/2\) since in each complementary pair the later low term
  has high successor and the earlier one has low successor.
* \(E_q=I_q-B_{q+1}\ge0\) by the [column criterion](Timing.md).
  The count \(E_q\) is the number of visits in this row before the
  opposite low term despite a gap in an earlier row.
* The single-high runs give \(B_q-B_{q+1}-T_q=I_q-H_q\), so
  \(B_q=2B_{q+1}+T_q-H_q+E_q\).

The bracket implementation counts runs of at least two high terms
between consecutive lows by their first and last quotients \((q,h)\).
The outgoing counts must equal \(T_q-[q=p]\), and the incoming counts
must equal \(H_q\). The row totals reported by the other program
allow a further check. Multiplying the displayed recurrence by \(2^q\)
and telescoping gives
\[
       \sum_{\text{long runs}}(2^h-2^q)=2^p-N+\sum_{q\ge1}2^q E_q.
\]
At width 30 the left side is 14302145280 from 51443242 runs.
The audit also checks the locations and neighbours of the multiples
of \(N\) before the target, and the endpoint of the weighted potential.
Only the trie program checks the intermediate potential at low returns.

The three bracketed fields in each audit row list failures of
\(B_q\ge2^{n-q}\) for odd \(q\le n\), of
\(\sum_{j\ge q} I_j+[p\ge q]\ge2^{n-q}\) for \(1\le q\le n\),
and of \(E_q=0\) for odd \(q\), respectively. They are empty through
30. A different guess, \(h\ge q-2+(q\bmod 2)\) on every long run,
fails at widths 23, 25, 26, 29 and 30. The last case starts at index
9989634431 with first quotient 27 and ends the high run at index
9992338394 with quotient 25. None of these failures is a counterexample
to the original conjecture.

## Reproduction

Run from the project root on Windows with sufficient time and memory.
Use fresh filenames for a repeat to preserve prior outputs. The audit
takes the common suffix of the two files as its final argument.
The following commands illustrate a new pair through 30, run sequentially.

~~~powershell
$d = 'campaigns/oeis-a352923-greedy-disjoint-binary-masks'
powershell.exe -NoProfile -NonInteractive -ExecutionPolicy Bypass -File "$d/trie.ps1" -MaxN 30 -StoreN 0 -Seconds 17200 -Name rows31repeat -Potential > "$d/rows31repeat.txt"
powershell.exe -NoProfile -NonInteractive -ExecutionPolicy Bypass -File "$d/bracket.ps1" -MaxN 30 -Seconds 17200 > "$d/bracket30repeat.txt"
.\.local\venv\Scripts\python.exe "$d/audit.py" 30 30 repeat
~~~

The stored evidence uses suffix **b**. The trie completed width 31,
with final low step \(2147483639\to31\cdot2^{31}\) before \(M\).
The [updated audit](audit31.txt) includes that single-solver row.
For this scope use 31 for the trie limit and run the audit with
arguments 31, 30 and the common suffix.
