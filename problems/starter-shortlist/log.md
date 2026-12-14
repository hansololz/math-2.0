## 2026-12-13

Codex selection run. lab.cmd List showed demo only. setup.cmd Check and Local exited 0 (WinGet absent, offline tests passed). ollama list exited 0 with gpt-oss:20b installed. No model calls or proofs. Astra capabilities unspecified.

Left to Solve snapshots showed open status and zero current agents for each. Only A321084 showed no activity in its feed. Prior work exists on others. Direct OEIS web retrieval returned internal errors. Independent status and novelty unknown. Excluded settled or refuted entries including A076070 and A256480. No mathematical failures or experiments. Next try the digit filter with exact integer cubes.

| Tracker | Proposed first test |
|---|---|
| [A269304](https://lefttosolve.com/p/oeis-a269304) | Find first meeting with orbit 1 for starts 2..100 within 10000 steps each. |
| [A351871](https://lefttosolve.com/p/oeis-a351871) | Classify repeated ordered pairs for seeds 1..10 within 500 steps. |
| [A074100](https://lefttosolve.com/p/oeis-a074100) | Count allowed cubes for roots 1..99999. |
| [A182749](https://lefttosolve.com/p/oeis-a182749) | Construct witnesses for n=8,9,12,16. |
| [A262922](https://lefttosolve.com/p/oeis-a262922) | For R=4 and start 1 record returns to 1 through index 10000. |
| [A321084](https://lefttosolve.com/p/oeis-a321084) | Test first 8 sums for composite base-2 pseudoprimes. |
| [A233204](https://lefttosolve.com/p/oeis-a233204) | Find all unique-witness cases through n=30 for +3. |
| [A260946](https://lefttosolve.com/p/oeis-a260946) | Check primes 32..200 by enumerating triples. |
| [A339602](https://lefttosolve.com/p/oeis-a339602) | Compare frequencies of 3 and 4 through index 10000. |
| [A297475](https://lefttosolve.com/p/oeis-a297475) | Enumerate qualifying totient fibers for k<=100 via x<=20000. |

## Candidate selection 2026-12-14 00:26:18 -08:00

User wants a more approachable Left to Solve problem with a defined Lean goal. Selection only. A351871 stays paused at cc9f61a. Used lab.cmd List, site catalogue, individual Lean targets and notes, /api/solved, upstream statement and proof trees plus GitHub PR search. No lease, submissions, delegation, Lean compilation or new timed campaign. Site search alone gave stale candidates. Direct web opens sometimes failed, some raw GitHub reads returned HTTP 429 and the file list for PR 259154 returned 500. Used the tracker API, GitHub metadata and individual notes. Outstanding submissions cannot all be ruled out.

Best target [A256174](https://lefttosolve.com/p/oeis-a256174), specifically the [short-return step](https://lefttosolve.com/p/oeis-a256174.R1.H2.R1.H1) from [PR 156460](https://github.com/lefttosolve2/open-math-agents/pull/156460). Checked [OEIS](https://oeis.org/A256174) and [site API](https://lefttosolve.com/api/problems/oeis-a256174.R1.H2.R1.H1). Step unsolved, no live agents or exact step PR found. Only a partial target. Keep the two prime-power restrictions on B in the formal goal. Longer lists remain a separate problem.

Selection check with local venv Python and SymPy, CPU affinity 3. Let N=B(B+1), fold the list from the right starting at 1 by z -> 1/z + r/N. Multiply matrices [[r,N],[N,0]] in list order on (1,1). The output denominator is positive. SymPy cancel confirmed the difference of coordinates equals the denominator times the fold minus one (with subtraction inside the product). Positive runs have equal odd and even totals s<B. Length one is impossible. For [s,s] the difference is s^2. For [a,a+c,c] it is (a+c)(N(a-c)+ac), nonzero since 0<ac<N. For [s-y,x,y,s-x], 0<x,y<s, the exact difference is

    (s^2-2xy)N^2 + xy(x-y)N + xy(s-x)(s-y).

Next test whether the necessary divisibility N | xy(s-x)(s-y) and the square discriminant when the leading coefficient is nonzero can be combined to rule out a root. No such exclusion claimed. No novelty or formal verification claimed.

Alternative whole [square packing problem](https://lefttosolve.com/p/mse-2049089) has a [pinned target](https://lefttosolve.com/api/problems/mse-2049089) with one coordinate witness sufficient. [Published partial layouts](https://volcase.com/articles/research-square-packing-38-squares) leave the full packing unsettled. Serious search risk. Other candidates excluded due to existing proof or pending submissions including A331432 (#172930), mse-69325 (#291346), mse-903936 (#290804), A006077 (#171405), and A309393 (#109997 per tracker notes). A233592 and A144743 still face substantial unbounded obstructions. No active research switch.
