# An endpoint constraint on the fifth count

**Informal proof.** Use the notation of [path.md](path.md). For any balanced binary word with \(s\ge1\) letters of each type put \(M=2s\), \(E=2s^3-6D_3\). Suppose \(0\le j\le|d_3|\). Then for every \(0\le h\le s\)
\[
 D_5\ \ge\ \frac{s^5}{60}-\frac{s^2 E}{12}+\frac{E^2}{216M}
       +\frac12\left(h^2 j-\frac{M h^4}{4}+\frac{4 h^5}{15}\right).
\]

Indeed put \(u(\tau)=Z(\tau)-Z(M)/2\), with \(Z(\tau)=\int_0^\tau z\). Its integral is \(d_3\) by the centered first moment formula in [arc.md](arc.md). Its endpoints sum to zero and its derivative vanishes at both ends. For \(v(\tau)=(u(\tau)+u(M-\tau))/2\) we have \(\int v=d_3\), \(\int v^2\le\int u^2\), and
\[
 |v(\tau)|\le \tfrac12\min(\tau,M-\tau)^2
\]
because the height has speed one. Take \(a=\pm h^2/2\) with the sign chosen so that \(a d_3\ge0\). The two end intervals of length \(h\) have disjoint interiors, so
\[
 \int u^2\ge 2a d_3-M a^2+\int (v-a)^2
 \ge h^2 j-\frac{Mh^4}{4}+2\int_0^h\frac{(h^2-\tau^2)^2}4\,d\tau .
\]
Use the formula for \(D_5\) in [path.md](path.md) and Cauchy–Schwarz on \(z^2\), giving \(\int z^4\ge E^2/(9M)\). This proves the bound. The derivative of its variable term is \(h(j-sh^2+2h^3/3)\). The best integer \(h\) is obtained by testing the two neighbors of the turning point, or a domain endpoint.

At \(B=220,\ s=196,\ D_3=2359850,\ |d_2|=18\), the determinant identity forces \(D_4=93583417\). Hence \(E=899972\), and [the row-sum bound](arc.md) yields \(j=873197\), rounding the tolerance down since the counts are integers. At \(h=78\), the new lower bound is \(16811892302521/5292>3176000000\). For the multiplier with exponents \((-59,22,-12,-1,13)\) at \(2,5,11,13,17\), the odd expansion gives \(D_5\le\lfloor N^2(N^3(L-1/L)-2sN^2-D_3)\rfloor=3087033234\). These constraints are incompatible. The same test leaves \(|d_2|=14,16\) undecided.

[endpoint5.py](endpoint5.py) evaluates the application with rational arithmetic. It checks every integer \(h\) on all 17,576 balanced words through \(s=8\), compares with a direct alternating-subsequence count, and checks the optimization over \(h\). In a fresh PowerShell from the project root run

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_ENDPOINT5='8'
$env:BF_SEC='30'
.\lab.cmd Run oeis-a256174
~~~
