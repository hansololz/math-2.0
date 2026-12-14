# A351871 continuation report

14 December 2026 UTC. [Original statement](problem.md) / [Proof notes and files](inventory.md) / [Reproduction](verification.md) / [Research log](log.md) / [Next questions](queue.md)

## Executive summary

**The conjecture remains unresolved.** No odd cycle and no escaping mixed trajectory were found. The two remaining denominator-13 cases are now excluded at every height. On the mixed side, one of the two possible long-term patterns under a gcd cap of three is ruled out. The other admits arbitrarily long runs of a particular gcd pattern with suitably chosen seeds. A lattice argument estimates the smallest seeds needed for these runs.

The following table describes progress relative to commit ef7f44d. The evidence refers to this workspace. There is no claim of publication priority.

| Question | Conclusion | Evidence |
|---|---|---|
| Odd maximum M with predecessor y | M/gcd(y,M)>=15, with no height or period bound | [Computer-assisted exclusion](scale.md), two full replays of the outstanding cases |
| Unbounded maxima with one fixed y/M | Would require an aperiodic backward path with unbounded determinants | [Proof candidate](backward.md) with the phase choice corrected and checked algebraically |
| Mixed orbit with all sufficiently late gcds <=3 | Eventually all triple-block marks lie in the 02 and 01 residue classes modulo 3 | [Computer-assisted argument](cap.md), separate graph certificates |
| Duration of the other component starting at 20 | Maximum time in complete returns is asymptotic to 36 log_192 N updates for seed height <=N | [Graph proof](cap.md) and [word theorem](words.md) |
| Mixed seeds with a long prefix of gcds <=3 | O(N^(17/14)) ordered seeds in the N-square for a prefix of 3 ceil(log_2 N)+5 gcds | [Weighted counting argument](cap.md), two integer computations |
| Repeating a prescribed gcd word of product >1 | A finite local test when the inverse lap has no eigenvalue 1, and a sharp exponential height law in the irreducible case, except at a positive periodic point | [Mathematical proof candidate](words.md) and [213 specialization](balanced.md) |

The analytic conclusions rely on the written mathematical arguments, with independent computational support for their finite components. This session added no Lean-verified declarations. For a short check of the saved witnesses and numerical summaries see [continuation_check.py](continuation_check.py) and [its output](continuation_check.txt).

## What remains to prove

For each ordered positive pair use g=gcd(X,Y) and the update

    (X,Y) -> (Y, g+(X+Y)/g).

Odd-odd and mixed (at least one even) are invariant classes. If a value Z occurs, its two inputs satisfy X+Y=g(Z-g)<=Z^2/4. Infinitely many bounded outputs therefore force an ordered pair to repeat. Determinism implies that any trajectory either eventually cycles or tends to infinity. Thus an odd cycle or an escaping mixed orbit would refute the corresponding assertion.

The [OEIS entry](https://oeis.org/A351871) attributes the conjecture to Robert Gerbicz, 18 September 2022. The [indexed internal text](https://oeis.org/A351871/internal), [Santi's original discussion, equation (2)](https://math.stackexchange.com/questions/4387881/a-singular-variant-of-the-oeis-sequence-a349576) and [Left to Solve](https://lefttosolve.com/p/oeis-a351871) agree on the intended update and examples, resolving a typo in the prose. Left to Solve still reported the problem open on 14 December 2026 UTC. Its [odd reduction](https://lefttosolve.com/p/oeis-a351871.R1.H1) credits prior work on coprime returns. A repeat at a coprime pair is the remaining odd obstruction there. The direct OEIS page and revision history were unavailable through the browser tool. Searches by identifier, related gcd sequences, formula and author did not locate a complete resolution. The search is not evidence of novelty.

## Odd peaks

At a maximum M write y=ut and M=mt in lowest terms, with t=gcd(y,M). Necessarily y<M and t>1. The pair that produces M must be coprime. Equal inputs would produce y+2 coprime to odd y. Distinct odd inputs of gcd h>=3 and larger input L give output at most h+2L/h-2<L, since L>=3h. The preceding pair is consequently ((m-u)t-1,ut).

As explained in [scale.md](scale.md), every predecessor of a pair (X,Y) has form h(Y-h)-X with h dividing X and gcd(X/h,Y-h)=1. The upper bound M on both inputs forces either h or Y-h to be small along sufficiently large affine branches. Keeping both possibilities reduces the unbounded values of t to finitely many exceptional arithmetic progressions at m=13. All six numerators were checked. The two large residual sets had 13323037026 and 142078575253 positions respectively at u=1 and u=11. All overshot M. Each was tested in ascending order by a binary gcd kernel, then in descending order by a different Euclidean kernel. The full step totals and maxima agreed. The [CPU audit](scale13_audit.txt) also covered every smaller t with 13t<=1000000 directly.

Together with the previous exclusion through 11 this gives the denominator bound 15. At 15, the existing method leaves more than four quadrillion positions for the numerator 1 alone. No inference about these positions follows from the completed search.

For an arbitrary fixed reduced peak fraction, [backward.md](backward.md) gives a separate obstruction. Normalize consecutive slopes to coprime x,y once their gcd stabilizes, and form D=xY-yX. A bounded D gives only finitely many records when the two actual residues are tracked modulo a suitable least common multiple. Repeated records would force positive translation indefinitely, incompatible with a cycle. Forward contraction then forces exponential growth of |D| toward the remote past in any infinite compatible branch. For a periodic backward label tail, full laps give D -> aD+d, with |a|>1 and d nonzero at some phase. Infinitely many primes occur in this sequence. At a suitable such prime an iterate of the inverse lap translates along the slope line, forcing a simultaneous zero modulo that prime in a pair whose prescribed gcd is coprime to it.

This excludes eventual periodicity of the backward labels under the stated limiting hypothesis. One still has to exclude infinite aperiodic compatible paths, then account for varying peak fractions and individual finite exceptional cases.

## Mixed marks, repeated words and the remaining obstacle

Use a mark whenever both entries are even. The name 20 means residues (2,0) modulo three, and similarly for 02. A word such as 213 denotes three consecutive gcds. The mark table in [cap.md](cap.md) gives two long-term components if every sufficiently late gcd is at most three.

In the component at 20, complete first returns have words 231 and W=231(211)^5. Testing for forbidden simultaneous divisibility by 5, 11 or 13 yields a graph modulo 715. Its eight simple cycles have no other recurrent edges. Two further primes, 17 and 19, prevent long stays on the five nonconstant cycles. The remaining cycles force repeated W, up to bounded ends. The [independent check](cap_audit.txt) rebuilt edges by inverse maps and verified acyclicity after merging the listed cycles. Each repetition has product 192 and 18 steps. The sharp seed estimate for this word gives the stated logarithmic duration and rules out this component on an infinite capped tail.

In the component at 02, the two complete return words are 213 and 213211. Both must occur infinitely often if the cap holds forever. The longer word cannot repeat indefinitely even with variable seeds, by a modulo-5 obstruction. The shorter word can repeat arbitrarily many times with different seeds, and its minimum required height for k repeats satisfies

    log H(k) = (k/2) log 6 + O(k/log k).

For example (3024452256,2435598974) has the first 60 gcds equal to 20 copies of 213. The [longer examples](balanced_crt.txt) include 1000 copies. For W there is also a [120-copy check](long_control.txt). These finite stretches do not settle the long-term behavior of the seeds.

The height law comes from the inverse affine lap J(V)=TV+b. If T has irreducible characteristic polynomial and |det T|=G>1, then the nonzero integer form det(v,Tv) forces every nonzero vector of the lattice T^k Z^2 to have length at least a constant times G^(k/2). The lattice also has a basis at that scale. A rational fixed point away from a finite list of primes supplies admissible local data, and the finitely many remaining prime powers give a directed-cycle test. A translated box of lattice coordinates satisfying the local tests can be sieved against all larger primes with only exp(O_w(k/log k)) overhead. The [full proof](words.md) handles the positive periodic point exception. For 213 the fixed point is (-24,-10) and the quadratic form is 2x^2+xy-9y^2. The [specialized proof](balanced.md) spells out the entire sieve.

For the count in an N-square, assign a word of product G the weight G^(-3/14). These weights have a finite sum over admissible stopped words, using the 20 result and a contracting matrix power on the 02 graph. Stop at the first complete block where G>=N. Then G<=18N, giving O(N^(3/14)) possible words. Each inverse lattice has at most 1+3N points in the square. This gives O(N^(17/14)), improving the earlier O(N^(4/3)) estimate. It is a prefix count and does not bound arbitrary prior transients.

An infinite 02 path in a modular graph need not lift to one positive pair for every length. An actual such pair under the cap would grow exponentially by the earlier [mixed result](mixed.md) and refute the conjecture. Even excluding all such pairs would still leave mixed trajectories with larger gcds.

## Time, tools and evidence limits

The requested three-hour window ran from 05:09:08 to 08:09:08 UTC on 14 December 2026. Verification was reserved from 07:54:08 UTC. The [log](log.md) records actual clock readings. An approval wait for an isolated local critique interrupted tool access for about 2 hours 16 minutes. The three hours include this gap, leaving roughly 44 minutes outside it. There were no intermediate results or checkpoints during the gap.

Only A351871 was active. The host had 16 logical processors. Substantial local jobs used affinity mask 3, which allows two logical processors, and bounded nested threads. The CUDA runs used the RTX 5080 and already installed NVRTC 13, after a missing built-ins DLL lookup was corrected. The GPU pilot matched exact CPU controls. Both kernels used the same GPU and driver. This was affinity-based resource control without a system-wide quota on separate services. No package or model was installed, no paid request was made and no result was submitted.

The sole delegated reviewer was local Ollama gpt-oss:20b at high effort. It challenged a possible zero shift in the backward proof. The revised proof uses cyclic conjugation to choose a suitable phase and the [identity check](identity_audit.txt) illustrates why not every phase works. The sandboxed private server had not exposed the installed model. The approved external run completed and its temporary service was closed. The other arguments received adversarial self-review and alternate exact implementations. No second external approval wait was started. The calculations and informal proofs remain open to independent review. Neither the earlier Lean results nor any model response certify this continuation.

See [verification](verification.md) for exact commands, [resume](resume.md) for the restart point, and [queue](queue.md) for research priorities.

## Assessment

The odd half looks more approachable to me. There is a clear obstruction to seek, an actual closed orbit, and the backward arithmetic eliminates a specific way an unbounded family might arise. A general proof still needs control of aperiodic branches and varying fractions. For mixed seeds, arbitrarily long finite stretches can mimic escape. The essential challenge is a theorem about one fixed initial pair. I see no basis for estimating how many more hours either part will take.
