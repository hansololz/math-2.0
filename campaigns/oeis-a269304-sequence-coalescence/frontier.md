# A finite certificate method for a prefix

Let B>=3. Every trajectory starting at or below B must cross the cut B because every step strictly increases. Write the integer just before crossing as n=pq with p prime, p>=P(q), P(1)=1. The exceptional n=1 cannot cross. Its next value is (p+1)q+1. Thus the set of possible first values above B is exactly

    { (p+1)q+1 : p prime, p>=P(q), pq<=B<=(p+1)q }.

Necessity follows from the preceding calculation. Sufficiency holds by taking pq itself as the starting value. For each q the candidate p is floor(B/q), plus the second possibility B/q-1 if q divides B. The second case always contributes B+1 if it is legal. It is essential to retain this endpoint.

Two implementations:

* frontier.py enumerates p<47 by smooth cofactors with all prime factors <=p. For larger p it enumerates q<=B//47 by a greatest-prime-factor sieve. The equality case uses divisors of B.
* tree.py visits q=1 and then q with sorted, nondecreasing prime factors. Extend q by prime l at least its last prime exactly when l*l*q<=B. This enumerates each q with qP(q)<=B exactly once, since the stated condition is precisely (ql)P(ql)<=B and dropping the last prime preserves feasibility. It uses only primes through sqrt(B) for branching and tests candidate p separately.

Maintain a set S of the crossing values. Repeatedly advance its minimum by one step, discarding duplicates. Every initial value <=B has some member of S on its trajectory. When only one remains every start has visited or will visit that value. Conversely the procedure cannot pass a common value without collapsing: if all current paths pass through J and start at most J, the minimum stays below J until all are J. The final value is the earliest universal meeting strictly above B. No conclusion follows from a resource cutoff. All reported finite searches use integer arithmetic. SymPy isprime is used in the deterministic range below 2^64. The separate trial division run has its own explicit size limit.

The frontier may be much smaller than B, but there is no proved uniform coalescence bound. The problem is equivalent to termination for arbitrarily large B.

## Current finite conclusions, December 13

The first cut computation at B=336798559 in before.py has 28806 values above the cut. They collapse in 275334 minimum advances to 1302124531. The control run at B=60000000 independently gave the same terminal integer via the sieve method. At B=10^9 the two implementations give 60251 first-crossing values. At B=10^10 the recursive method gives 291508, and 3455525 heap advances leave only 1000125989545 and 1000512031393 at the cut 10^12. The latter is reached by seed 1 after 191736 transitions, the former by 336798560 after 169177. See witness.txt and big.txt. Thus 336798560 is the **least** positive seed failing to meet the orbit of 1 by value 10^12. The bisection in split.py located the candidate, while before.py verifies the entire preceding prefix positively. Two identical first points above a threshold would not by themselves imply a meeting below it.

Proof.lean uses the library greatest prime factor Nat.maxPrimeFac on positive inputs. Merge.crossing, Merge.twoChoices and Merge.criterion passed Lean with standard axioms. The finite calculations are separate. witness.py checks the two specific paths, verifies every supplied factorization by multiplication, and checks every factor by strong probable-prime tests to the first twelve prime bases below 318665857834031151167461, using Sorenson and Webster, https://arxiv.org/pdf/1509.00864 page 2. This is a deterministic range theorem. The progress columns are individual transition counts, current values from seeds 1 and 336798560, hash of successive (n,P(n)) lines, and elapsed seconds. Advancing only the smaller value cannot pass a meeting unnoticed. Each unequal line excludes a meeting below the smaller current value.

Scripts run from the campaign directory with ..\..\.local\venv\Scripts\python.exe followed by the filename. frontier.py produces pending1000000000.txt used by continuation.py. Run tree.py for the separate trial division control, before.py and split.py for the witness threshold, big.py for 10^10, witness.py for the two individual trajectories. wide.py starts at 10^11, saving completed groups of five million updates or a final group in wide-state.txt. If present the state file is resumed rather than regenerated. Read the final progress line before inferring any result.
## Stopped checkpoint, 2026-12-13 20:15 PST

At the user's request all further research is on A351871. No universal merging proof or counterexample. The strongest theoretical candidates are width.md (distinct first crossings), sieve.md (uniform orbit sparsity), upper.md (subexponential growth), delay.md (time to join). Lean verifies the five named results in Proof.lean, including the frontier criterion and a tuple lemma, not those analytic estimates.

independent.py confirmed the complete preceding prefix through 336798559 by trial division. witness.py checked the pair 1 and 336798560 through 10^17. deep.py then ran 6444037 combined minimum advances from the sorted pair, ending at 1000025844920236615 (336798560) and 1000000983047613877 (1). Thus the least seed failing to meet 1 by 10^18 is 336798560. The extra deep_audit.py replay was deliberately interrupted after 1500000 logged advances. The original run checked each factorization. No statement about eventual nonmeeting.

For all starts <=10^11 the first crossings numbered 1458900, then 9 at 10^13 and 7 at 10^15. The independent labelled runs labels.txt and labels-final.txt both matched, 19188213 and 6511387 advances. seven.txt gives witnesses. All seven still distinct at 10^16, see the cut 16 lines of path*.txt. The extension to 10^17 was stopped intentionally. For future reproduction only, use the project interpreter from here on independent.py, witness.py, deep.py (resumes deep-state.json), deep_audit.py, labels.py and -c "from labels import final;final()", then seven.py. Archive existing path logs before repeating seven.py as it writes fresh logs. Process pool interruption errors are expected.
