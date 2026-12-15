# The first failure of the long Fibonacci stretch in A355898

Computer-assisted result for a particular orbit of A351871. Use one-based indexing throughout, with a_1=a_2=1. The recurrence is a_(i+2)=g_i+(a_i+a_(i+1))/g_i, with g_i the positive gcd of the preceding two terms.

## Claim and relationship to prior work

For 3775 <= n < 249580077008 we have a_n = 1 + a_(n-2) + a_(n-1). At n=249580077008 this fails, with

    gcd(a_249580077006,a_249580077007) = 195318521017 = P.

This concerns the first of the three proposed formulas in the [A355898 entry](https://oeis.org/A355898). The [OEIS Open paper](https://arxiv.org/pdf/2608.11941#page=16), Appendix A, already gives the prime and index. Its summary assumes the Fibonacci rule to reach a modular contradiction, which is sufficient to disprove the rule for all n. The additional work here is the exclusion of **every earlier failure** in that stretch and the exact gcd, rather than just a divisor of a hypothetical pair. No priority claim. The long stretch is finite and this calculation does not decide divergence.

## Reduction to two product tests

Compute the first 3774 terms directly. Set (A,B)=(a_3773+1,a_3774+1), Q=A^2+AB-B^2. Up to and including the first nonunit pair, shifted pairs are T^j(A,B) with j>=0 and T(x,y)=(y,x+y). The update differs from the unit rule exactly at a nonunit pair since the sum exceeds the gcd.

Use the commutative ring with basis 1,t and t^2=t+1. Multiplication by t implements T in the coordinates sending 1 to (1,1) and t to (1,2). In particular U=(2A-B)+(B-A)t represents the initial shifted pair, and the norm of u+vt is u^2+uv-v^2. Write j=2k+e, e in {0,1}, V=U t^e, R=t^2. Any common divisor d of the two hypothetical unshifted entries satisfies

    V R^k = 1 mod d,       d divides N_e = |Q-(-1)^e|.

Both moduli are 2264 bits. Remove the factor 34501 for e=0 and 151 for e=1. The script batch_order.py verifies these primes by trial division and visits their shifted pairs under T^2 until return in 17250 and 25 steps respectively, never (1,1). Thus d divides the remaining modulus N in either case. No primality or squarefreeness assumption is made about N.

For k from 0 to 124999999999 multiply 1-V R^k modulo N. The gcd of the norm of this product with N is 1 for e=0 and P for e=1 (batch0.txt, batch1.txt). Hence any nontrivial d must equal P, since P is prime, also checked by trial division. This implication only needs the fact that d divides both coordinates of the product. No converse about zeros of norms over composite rings is needed.

For P the order of R is exactly P+1 = 2 * 79 * 317 * 701 * 5563. The independent fast doubling in batch_order.py verifies the power P+1 and excludes all quotients by prime factors, using t^n=F_n t+F_(n-1). It also checks V R^k=1 at k=124790036616 for e=1. Since R is a unit, all solutions have this one residue modulo P+1. The least such k gives index 3773+2k+1=249580077006. The actual sequence agrees up to this pair by induction. This proves the claim subject to the stated finite calculations.

## How the full product is checked

For m=250000 form F(X)=product_(0<=i<m)(1-V R^i X). Writing its coefficients as c_i, the identity

    (1-V X) F(R X) = (1-V R^m X) F(X)

gives c_0=1 and c_(i+1)/c_i in the sense of a multiplicative update

    c_(i+1) = -c_i V R^i (1-R^(m-i)) / (1-R^(i+1)).

Inversion of the product of the denominators using the norm succeeds modulo N, so every division is valid. Prefix products and a backwards pass supply all inverses. With q=R^m and H_i=q^(i(i-1)/2), the recurrence in batch.py stores C_i=c_i/H_i. Its update uses R/q in place of R. For each l from 0 to 499999,

    sum_i C_i H_(l+i) = H_l F(q^l).

Reversing the first array makes this a convolution. The extra H_l are units and do not affect the gcd of the norm. Ring multiplication uses three ordinary convolutions for the two constant components, two linear components and the component sums respectively. If their results are X,Y,Z, the ring result is (X+Y,Z-X).

Each convolution is one exact multiplication of integers in radix 10^w. Inputs are nonnegative representatives below N. The width exceeds the decimal bound for (m+1)N^2, so no digit block carries into another. Python Decimal is given enough precision for the full product, with rounding and inexact arithmetic trapped. Coefficients are extracted as strings. No hashing or probabilistic identity test is used.

## Cross-check by a different projection

The separate script replay.py uses m=250001 odd, h=(m-1)/2 and a centered polynomial with factors 1-R^(i-h) X. The same identity with V=R^(-h) gives a scalar multiplier -B_(m-i)/B_(i+1), where B_j is F_j for even j and the Lucas number L_j for odd j. Indeed factoring 1-t^(2j) as -t^j(t^j-t^(-j)) cancels all exterior powers, while t^j-t^(-j) is sqrt(5) F_j for even j and L_j for odd j. The two indices have the same parity. These identities hold first over the quadratic number field and then after clearing denominators. The scalar denominator product is checked invertible.

For coefficients D_i of that polynomial, let W=V R^h. Convolve D_i W^i t^(m i^2) with t^(-m j^2) for -m<=j<L. Coefficient l is t^(-m l^2) times the original block product. Only its constant coordinate is used, requiring two integer convolutions. Every pair gcd divides this coordinate, so the gcd of the product of these scalars with N is again an upper bound by divisibility. This method shares the Python Decimal multiplication library with the first test but changes the block boundaries, polynomial, coefficient arithmetic, chirp, projection, packing order, and initial-term calculation.

## Reproduction

From this directory use the project interpreter, with assertions enabled. Run the large tests one at a time if memory is limited. Each requires several GB and takes minutes on this machine.

    $py = '..\..\.local\venv\Scripts\python.exe'
    & $py batch_order.py
    & $py batch.py 0 32 41 0 1 1
    & $py batch.py 1 32 40 124790036000 151 1
    & $py replay.py 0 49 60 0 1
    & $py replay.py 1 51 70 124790035111 1
    & $py batch.py 0 250000 500000 0 34501 0
    & $py batch.py 1 250000 500000 0 151 0
    & $py replay.py 0 250001 500000
    & $py replay.py 1 250001 500000

The four smaller runs compare against ordinary multiplication one factor at a time, including blocks containing the reported hit.

## Continuing after the failure

Let J=249580077006. Keep an integer affine inverse map H(x,y)=M(x,y)^T+b taking the current **unshifted** pair back to the **shifted** pair at J. Initially M=I and b=(1,1). For the norm form q(u,v)=u^2+uv-v^2, the current gcd divides

    K = |q(b) - (-1)^(J-3773) Q|.

Whenever K is nonzero, compute the shifted pair at J by fast doubling modulo K |det M|. Subtract b and multiply by the adjugate. The resulting coordinates are divisible by det M and dividing gives the current pair modulo K. Taking the gcd with K is therefore exact. Compose H on the right with (y,z) -> (g(z-g)-y,y) to iterate. This is after.py. A zero K would stop the algorithm, not imply any particular gcd.


## Results of the independent replay and continuation

The two large scalar checks both finished (replay0.txt and replay1.txt). The gcds are respectively 1 and 195318521017 through k<125000500000. This independently reproduces the exclusion of every earlier pair in the stretch.

    & $py after.py 15000 > after.txt
    & $py after_audit.py

The redirection here uses Windows PowerShell 5.1 (UTF-16LE with BOM). The first program logs every nonunit pair and progress at multiples of 500. The 15000 tested pair indices begin at J and end at J+14999. Exactly 4104 have gcd above 1. The first six such indices relative to J are 0,8,14,22,25,32 with gcds P,5,3,3,5,9. The largest subsequent gcd in this sample is 28377 at J+13012. There is another stretch of 1274 unit steps strictly between indices 249580081555 and 249580082830.

The independent check after_audit.py first verifies divisibility of the entire list by carrying the input modulo the product of proposed gcds. It then uses a forward matrix with denominator D, the product of all previous gcds. Its determinant has absolute value D, and solving for the preimage of the origin recovers b in the inverse argument. Modular exponentiation starting at the high bit and direct evaluation of the two forward numerators modulo D K give the test gcd(numerators,D K)=D g at every step. This exit-zero run checked all 15000 entries (after_audit.txt). These computations go beyond what is needed for the first failure. They give no infinite conclusion.

## All three formulas

The [Left to Solve statement and attribution](https://lefttosolve.com/p/oeis-a355898) and the [credited Lean disproof](https://github.com/lefttosolve2/open-math-agents/pull/27882) confirm the prior contradiction argument. This session does not claim the original disproof or a Lean verification of minimality.

In fact **all three formulas** in the cited statement first fail, within their prescribed domain n>=3775, at n=249580077008. The update at 3774 was also a unit update by direct checking. Write delta_n=1+a_(n-1)+a_(n-2)-a_n. The second formula a_n=2 a_(n-1)-a_(n-3) is equivalent to delta_n=delta_(n-1). Thus it holds up to the simultaneous failure and fails there. The third expression, with A0=a_3774, B0=a_3772, is

    (A0+1) F_(n-3772) - (B0+1) F_(n-3774) - 1.

After adding one, it solves the Fibonacci recurrence and agrees at 3774 and 3775 by F_0=0, F_1=F_2=1, F_3=2 and the two unit updates. Thus it predicts exactly the hypothetical unit sequence. From the first failure onward this expression is **strictly larger than the actual term forever**, by induction since every actual update is at most the additive update and the additive map is strictly increasing in each argument.

For a finite continuation check run formulas.py after after.py. Among the next 15000 updates starting at the failure inclusive, the first formula holds 10896 times and the second 8252 times. In this sample the second holds exactly when both associated gcds are one. The script proves unequal defects by distinct residues modulo 10^50+151 (primality unnecessary). It propagates the input modulo this modulus times the product of all unused gcds and divides out one factor at each step. The equalities in the both-unit case hold identically. This does not claim such an equivalence in general.
