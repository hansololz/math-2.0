# Large jumps, elementary version

Theorem Merge.unboundedCofactor in Proof.lean states that for every start a and natural K,N, there exists n>=N with q(f^n(a))>K. This gives arbitrarily large individual increments. No merging conclusion follows.

Suppose a tail starting at b has q bounded by K. Put t=b+K+1 and H=(2t)! (t+1). The increments are positive and at most t. Therefore some visited integer n lies in [H+t,H+2t]. Write n=H+i where t<=i<=2t. Since i divides (2t)!, this gives a factorization n=i j with both factors at least t. The largest prime of their product divides one of the two factors, hence n/P(n) is at least the other factor and at least t>K, impossible.

The stronger estimate in thinning.md concerns average spacing and has a separate informal proof.
