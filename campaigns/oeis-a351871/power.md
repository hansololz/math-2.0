# A power saving for bounded gcds, and a stronger varying threshold

13 December 2026. This strengthens bounded.md. All claims here are informal mathematical arguments. The residue graph and affine group arguments in sections 1 to 4 of bounded.md are prerequisites. Its earlier numerical exponents remain valid but are superseded.

## Result

Fix B>=2. There exists epsilon_B>0 such that, among all positive ordered pairs with both entries at most N, at most

    O_B(N^(2-epsilon_B))

have every gcd at most B and infinitely many nonunit gcds. For at least one even input the nonunit condition is automatic. The conclusion applies in particular to all seeds that end up in a cycle without ever exceeding the gcd cap.

More strongly, take L=log N, and B=floor((log log L)/4). For every fixed eta in (0,1) and sufficiently large N, apart from at most

    N^2 exp(-L^(1-eta))

ordered seeds, **every** seed with at least one even input has a gcd greater than B within the first floor(L) states. For any fixed B the analogous finite-time error is O_B(N^(2-epsilon_B)). Odd inputs in the finite-time claim have the additional alternative of entering an auxiliary unit cycle as in bounded.md.

## 1. The reduction of the modulus forces a nonunit loop

Let M=lcm(1,...,B), and let C be any live closed communicating class of the residue chain mod M of bounded.md. Write g(s)=gcd(x,y,M) at s=(x,y) and

    m = lcm { g(s) : s in C }.

Since there is no all-unit cycle in C, m>1. Consider the ordinary residue chain modulo m with labels gcd(x,y,m), without either form of killing. For s in C the label of its projection equals g(s) because g(s) divides m and m divides M. Every edge of C projects to an allowed edge. Thus the projected set S is strongly connected, and at every projected state the label is unambiguous.

We claim C contains a directed cycle all of whose labels are at least two. Suppose otherwise. Then every path in C has a unit among any |C| consecutive steps. In S choose a vertex with label divisible by a full prime power p^a exactly dividing m. Such a vertex exists by the definition of m. From a state whose two coordinates are divisible by p^a one can prescribe the new last coordinate to be zero modulo p^a. Indeed the label h is divisible by p^a and the equation for the new coordinate only fixes it modulo m/h, coprime to p. Thus one can continue for |C| consecutive nonunit steps in the mod m graph, whether or not the resulting path remains in S.

From any vertex of S a path within S of length less than |S| reaches the chosen vertex. Consequently, from any such state there is a probability bounded below by a fixed positive number of leaving S or seeing |C| consecutive nonunit steps within |S|+|C| transitions. This uses only finitely many transitions with strictly positive probabilities (at least 1/m). Iterating in blocks shows that the probability, from uniform input residues with uniform lifts modulo m, of staying in S and avoiding such a run tends to zero.

On the other hand every initial integer pair whose mod M residue is in C stays in C for the M process, and at every subsequent step the m process follows the very same integer trajectory because the labels agree. Thus for every finite horizon k the survival probability in the projected process is at least |C|/M^2. Formally take uniform initial pairs modulo M m^(k+1), with positive representatives. Their reduction mod m^(k+1) is uniform and suffices for k mod m transitions, while their reduction mod M is uniform as well. This contradiction proves the claim. The reasoning does not assume that arbitrary projected paths lift to paths in C.

## 2. No common fixed point

If the loops at a base vertex have a common rational fixed point, transport it to each vertex s via a path from the base. The resulting points c_s are well-defined by appending a return path, which is invertible. They satisfy c_t=T_g(c_s) on every edge.

Consider the all-nonunit cycle from Section 1. Each linear part A_g has nonnegative entries and row sums <=1 for g>=2. If all labels are 2, the common left eigenvector (1,2) for eigenvalue one gives a strictly positive increment at each step, contradicting return to the same c_s. If one label exceeds two, the product P has spectral radius strictly below one. To see this, apply the repeated cycle to (1,1). The step with g>2 makes the second coordinate strictly below one and the next step makes both strictly below one. The maximum cannot increase afterwards, so a power of P has maximum row sum below one.

The cycle composition P x+h therefore has unique fixed point sum_(j>=0) P^j h, with both coordinates strictly positive. This follows from positivity of the last entry of h and of the upper-right entry of P. By strong connectivity and positivity of every step, every c_s is now strictly positive.

Take any positive integer lift at a state of C distinct from its c_s. Along its infinite auxiliary integer orbit, measure deviations from c_s by the maximum of the two absolute coordinate differences divided by the corresponding positive center coordinates. Each step copies the old second coordinate into the new first, preserving its relative deviation. The new second relative deviation is at most the former maximum times

    (u+v)/(u+v+g^2) < 1,       c_s=(u,v).

The finitely many such ratios have maximum rho<1, so every two steps the maximum drops by a factor at most rho. This is impossible since the c_s are a finite collection of rational pairs and the orbit is integral, and no deviation can vanish identically by invertibility. Hence there is no common rational fixed point.

## 3. Eliminate the exceptional vector modulo primes

The claim of bounded.md Section 3 gives either transitivity or a common fixed point over the prime field outside a finite exceptional set. The latter alternative is impossible for all sufficiently large primes. The affine fixed point equations are linear over the rationals and inconsistent by Section 2. The finite generating loops in bounded.md Section 6 suffice for these equations. Some at most three augmented rows already witness the inconsistency (choose a basis of the row span). An augmented minor of rank greater than the coefficient rank is nonzero, and the smaller coefficient rank remains an upper bound on reduction. Protect denominators and that minor.

This also preserves the uniform cost in Section 6 of bounded.md. Each row comes from a loop of length <=2S+1, now using S=M^2 as there. Protecting the minor and denominators costs O(S log(B+1)) in logarithm per class, hence at most O(S^2 log(B+1)) in total. This argument avoids any size estimate for the positive-probability path in Section 1 above.

## 4. Counting

For fixed B choose a single prime r>B outside all exceptional sets. Over each closed live class the entire lifted chain modulo r is strongly connected and contains the zero vector. It hits a zero vector with exponentially decreasing probability of avoidance in the number of steps (Section 4 of bounded.md, or simply positive paths in a fixed finite graph). The base chain likewise has exponentially decreasing probability of not entering a closed class or dying. Use k=floor(log N/(4 log M)), as before, with modulus M^(2k+1) r<=N for all sufficiently large N. These exponential bounds and the factor four for rounding prove the power saving.

For the varying B the base size S satisfies S log B=o(log L), and S^2 log(B+1)=L^o(1). There exists a good prime r<=L^o(1). Indeed by the elementary lower bound for the log product of primes from Section 5 of bounded.md it suffices to look up to a sufficiently large absolute multiple of B log B + S^2 log(B+1)+1. Section 6 gives a worst mean hitting time <=2 S^2 B^(S+1) r^4=L^o(1) and a time of the same order to reach a closed class or death. With k=L^(1-o(1)) the two block arguments give error exp(-L^(1-o(1))) including all constants, proving the stated form. A mixed seed cannot enter an all-unit cycle, and 2k+1<=floor(L) for large N.

## What this leaves open

The conclusion concerns the maximum of the gcds starting at time zero. It cannot be applied after an arbitrary unbounded transient by taking a countable union. In particular the mixed-seed statement is compatible both with very late periodicity and with an escaping orbit. The reduction-of-modulus argument only forces an abstract cycle in a residue chain. It does not assert that a true orbit can sustain an infinite nonunit tail.

