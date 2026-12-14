# A prime obstruction to proportional returns

This concerns the [mixed proportional-return subproblem](https://lefttosolve.com/p/oeis-a351871.R1.H2.R3.H2) and uses the parity and slope lemmas in rays.md and slopes.md. No bound on period or slopes is imposed. The result below is an informal proof candidate, separate from the Lean statements.

## Theorem

Suppose a,b are coprime positive integers and t,d,P are positive integers, with at least one of at,bt even. Suppose for every T=t+kd with k>=0 the state (aT,bT) advances in P steps to (a(T+d),b(T+d)). Then

* a,b are odd, t,d are even, and b>1.
* Every prime dividing b divides d.
* Some odd prime dividing d does **not** divide b. Hence d has at least two distinct odd prime factors and d>=30.

The proof does not assume a fixed gcd word. In particular it is essential to check more than one possible value of the first gcd after the reset.

## First two constant steps

Use any infinite arithmetic subprogression of scales within the prescribed progression. Apply the finite-window slope reduction there, with buffered blocks on either side, and pass to an infinite subset as needed. In this reduction the parameter is still the actual scale T. The results in rays.md and slopes.md imply that the reset slopes a,b are odd, the scale even and the actual terms opposite in parity to their primitive slopes. The first assertion about t,d follows by considering both parity classes of k. Two consecutive slopes 1,1 cannot occur in the interior. They would force an even-even state and either a reset or a constant step of gcd 2, giving another slope 1 and repeating. At a reset on (1,1) the actual pair (V,V) gives V+2, then V+3, odd, contrary to the slope parity. Without a reset, an arbitrarily long continued string of slopes 1 would still reach the next prescribed reset, necessarily on (1,1). It suffices to include the next block boundary plus a buffer in the reduction. In particular b=1 is impossible since the first reset outputs slope 1.

Write S=a+b. The next pair and its gcd are

    (bT,T+S),         h=gcd(T+S,bS).

This is a constant step after passing to a subprogression. We must have h dividing b+1. It follows that h is coprime to b and h divides S. The next slope is c_h=(b+1)/h and it must be >=2, since the preceding slope is 1. These conclusions hold for **every** possible h, since the displayed gcd is periodic in T.

For each prime p dividing b, if p did not divide d one could choose a subprogression with p dividing T+S, contradicting coprimality of h to b. Thus rad(b) divides d. In particular bT contributes no additional factor to h beyond gcd(T+S,S), since any shared prime with b is forbidden.

The next pair is

    (T+S, c_h T + S/h + h).

Its gcd is j=gcd(T+S,D_h) where D_h=bS/h-h>0. Positivity follows from S>=b+1, b>=3 and h<=(b+1)/2. The next step therefore also has constant gcd on any suitable subprogression and

    j divides c_h+1.                                            (1)

## Assume every odd prime of d divides b

Write S=2^r l with l odd. Since S is coprime to b, its entire odd part is coprime to d. If the progression allowed T divisible by 2^r, one could impose l dividing T as well, giving h=S, impossible. Consequently v2(t)=s<min(r,v2(d)), and all T have valuation s>=1. Put H=2^s. Both h=H and h=H l occur on subprogressions, by prescribing T+S to be coprime to l or divisible by l. Put c=(b+1)/H. Then l divides c and c/l>=2. The term c_h T+S/h+h is even for both choices since r>s. By opposite slope parity both c and c/l are odd. Hence c>=3l.

For each of these choices let odd(D_h) be the odd part of D_h. It is coprime to b because h divides b+1. It is also coprime to l. For h=H reduce D_h modulo primes of l, obtaining -H. For h=Hl obtain b 2^(r-s) modulo such primes. Thus, **without changing h**, the Chinese remainder theorem permits imposing odd(D_h) dividing T+S. By (1),

    odd(D_h) divides c_h+1.                                    (2)

In fact when H divides D_h one can include the whole factor H on the left, since H always divides T+S.

Take h=H first. If r is different from 2s then v2(D_H)=min(r-s,s)<=s. Hence

    odd(D_H) >= D_H/H = b S/H^2 - 1
               >= (c-1/H)c - 1 > c+1,

using c>=3 and H>=2. This contradicts (2).

## The cancellation case r=2s

Now S=H^2 l, hence c<=Hl. Together with c>=3l this implies H>=4. We have

    D_H=H(bl-1),      D_(Hl)=H(b-l).

Consequently H odd(bl-1) divides c+1 and H odd(b-l) divides c/l+1. If l>1 and A,B are the largest powers of two dividing bl-1 and b-l respectively, then

    A >= H(bl-1)/(c+1),     B >= Hl(b-l)/(c+l).

Both right sides exceed 2(l+1). Indeed bl-1 >= l(b-l), and b-l=Hc-1-l >=3c since c>=3l. Thus both bounds are at least 9l, using c+l<=4c/3. But min(A,B) divides (bl-1)-l(b-l)=l^2-1. For odd l>1 its power of two is at most 2(l+1) because one of the adjacent even factors has valuation exactly one. Contradiction.

Finally if l=1, H divides c+1, where 3<=c<=H. Thus c=H-1 and odd(b-1)=1. But b-1=H^2-H-2=(H-2)(H+1) has the odd divisor H+1>1. This last contradiction proves the assertion.

## Limitation

The proof uses freedom to impose extra congruences on T at primes outside d. If a further odd prime divides d but not b, it may obstruct the choices of either h or j. It remains necessary to handle that case, including higher intervening steps.

