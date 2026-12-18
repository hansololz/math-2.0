# Two isolated multiples of 101

Let \(A\) denote [A211384](problem.md). The earlier
[101-smooth reduction](tail101-results.md) left two isolated indices
in addition to the infinite families. The smaller one can be excluded
using just one of its prime factors. The larger one reduces to an
exact congruence on an unknown multiplier.

## An exclusion at 4,989,502,919

Put \(n=4\,989\,502\,919=71\cdot83^2\cdot101^2\) and
\(q=2\,494\,751\,459\). We have
\[
    n-1=2q,\qquad A(83)=18544=61\cdot304,\qquad 61\mid A(q).
\]
The last input comes from the [computed term](singleton-1.json).
Thus both \(A(n)\) and \(A(n-1)\) are multiples of 61, so
\(A(n)-A(n-1)\ge61\). The same exclusion holds throughout
\(n\equiv4\,989\,502\,919\bmod 83q\) at positive indices \(n>1\).
This does not determine the exact gap.

The local [Lean theorems](lean-audit.md) **singleton_progression**
and **singleton_exclusion** prove the no-jump conclusion under
the sole numerical premise \(61\mid A(2\,494\,751\,459)\).
The calculation of this premise is outside Lean. Lean checks
the factor at 83 and the two index divisibilities itself.

## Recovering the term at q

We start from the [binary bridge](bridges.md) at \(2\,147\,500\,000\),
where the term has 38,940 bits. The extended continuous scan supplies
all proper divisor terms through \(2\,494\,800\,000\) because their
indices are at most \(1\,247\,400\,000\). We need no assumption
about whether jumps occur in the intervening gap.

Use the [shared cofactor construction](bridges.md#bounding-the-missed-increments)
to bound the modulus \(L(i)\) by \(2^{s(i)}\). For the skipped
indices up to \(S=2\,469\,800\,000\), take \(T=40900\).
An initial sieve computed on the RTX 5080 agrees with a segmented CPU
sieve by SHA-256 for the 100,000 entries in each block.
The CPU refined 22,406,034 candidates in two orders. Both gave
exactly the same 3,183 pairs \((i,s(i))\) at or above \(T\).
Let \(H_b\) be the count of retained pairs with \(s(i)=b\), and
let \(K=S-2\,147\,500\,000-\sum H_b\). Then
\[
  1\le A(S) \le
      2^{38940}+K\,2^{T-1}+\sum_{b\ge T} H_b\,2^b .
\]
This follows from \(A(i)-A(i-1)\le L(i)\) and \(s(i)\le T-1\)
for every omitted index. The upper bound has 41,561 bits.
The saved histogram is sufficient to verify this sum. Reproducing
the histogram itself requires the earlier operands and the sieve.

From these two initial values use the nondecreasing maps \(x\mapsto L(i)(1+\lfloor x/L(i)\rfloor)\).
The two trajectories meet at 2,476,948,110. The lower calculation
uses smallest prime factors, an explicit gcd and a quotient. The upper
calculation uses segmented factorization, reverse order LCM and
a remainder. The earlier inputs are shared. We compare the terms
at the first meeting, hash the suffix from that point in its block,
and check every subsequent block digest. The true term is trapped
between equal endpoints after the meeting.

The complete blocks from **2,477,000,001 through 2,494,800,000**
contain 16,977,350 composites. Their minimum gap has 202 bits.
No coverage is claimed for the skipped interval. At the target,
the 41,638-bit integer \(A(q)\) is \(61\bmod72\) and \(0\bmod61\).
The code also checks \(A(q)=A(q-1)+1\), the recurrence at \(q-1\),
and the gcd of \(A(q)\) with each of the three terms at \(n/p\)
for primes \(p\mid n\). Each gcd is 61.

See the [reproduction commands](reproduce.md) for the two upper
estimates and recurrences and the [archive checker](singleton_records.py)
for the arithmetic on the saved records.

## A congruence at 5,832,799,187

Put \(n=83^3\cdot101^2=5\,832\,799\,187\) and
\(q=(n-1)/2=2\,916\,399\,593\), a prime. Let
\[
 L=\operatorname{lcm}(A(70\,274\,689),A(57\,750\,487)),\qquad
 D=3A(q).
\]
The two indices in \(L\) are \(n/83,n/101\), so every proper
divisor of \(n\) divides one of them. The proper divisors of \(2q\)
are \(1,2,q\). Since \(A(2)=3\) and \(A(q)\equiv1\bmod3\),
their term LCM is \(D\), and \(D\mid A(n-1)\). The
[calculation](singleton-2.json) gives \(\gcd(L,D)=1\). Thus **no
pair of proper divisors** gives a common factor. This says nothing
about new factors at the predecessor itself.

Define \(r\) to be the least nonnegative inverse of \(-D\bmod L\).
Then
\[
 \begin{aligned}
  A(n)=A(n-1)+1
     &\iff L\mid A(n-1)+1\\
     &\iff A(n-1)/D\equiv r\pmod L .
 \end{aligned}
\]
The multiplier is a positive integer. The modulus \(L\) has 13,985
bits and the nonzero \(r\) has 13,981. Consequently a jump would
require \(A(n-1)\ge Dr\), a lower bound with 58,338 bits.
The actual multiplier, or its residue modulo \(L\), remains unknown.
[check_singletons.py](check_singletons.py) computes the inverse and
checks the divisibility, the bit lengths and the small literal terms
independently of the search. A [Python replay](replay_operands.py)
checked the three 100,000-term blocks containing the maximal
index divisors above 50 million across both isolated cases. It
used the preceding block and the earlier authenticated terms as
inputs and compared each complete block with its saved hash.
The [local Lean proof](lean-audit.md)
**singleton_residue** checks both directions given the two LCM
inputs, coprimality and the defining divisibility for \(r\). It does
not evaluate the large integers.

For this second reconstruction we start at 2,494,800,000 with the
41,638-bit bound from the first recovery. All required operands
are in the continuous prefix through 1,458,200,000. Use the same
upper sum with \(S=2\,853\,900\,000\), \(T=43500\) and
359,100,000 skipped increments. Of 27,196,427 refinements,
29,440 bounds were retained. The upper seed has 44,344 bits.
The two trajectories first agree at 2,862,219,360. All complete
blocks from **2,862,300,001 through 2,916,400,000** agree, with
51,616,881 composite indices and a minimum composite gap of 215 bits.
The 44,355-bit term at \(q\) is \(37\bmod72\). The archive check
verifies the step at \(q-1\) from its cofactor terms and the unit
step at \(q\). The two reconstructed ranges are separated by a gap
for which no enumeration is claimed.
