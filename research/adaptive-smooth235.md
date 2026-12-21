# Four infinite slices of the three-exponent family

16 December 2026. Finite, reproducible covering proof. No novelty claim. See companion Python checker. This is **not** all 5-smooth inputs.

**Statement.** Let u,v be arbitrary nonnegative integers. If \(w>0\) satisfies
\[
 w\equiv2,3,4,\text{ or }5\pmod{77\,837\,760},
\]
then \(N=1+2^u3^v5^w\) admits \(4/N=1/x+1/y+1/z\) with x,y,z distinct positive integers. In particular this solves all four slices w equal to 2, 3, 4 and 5, including their edges. There is no assumption that N is prime.

The checker consists of a short list of shifts harvested in a faster exploratory search and an independent, slower verification of those shifts by the original congruences. The list is only witness data; it need not contain every possible shift. The checker reconstructs the entire covering argument from scratch with Python integers. Its final 900 small checks illustrate reconstruction only; **the proof is exhaustion of periodic classes**, not testing numbers to a cutoff.

## 1. Identities

If a prime q divides N, scale a split for q by \(N/q\). Every q used is at most 15,000. The checker constructs its three denominators and verifies their equality and distinctness by exact multiplication before using this rule.

Rule D: take \(s\equiv3\pmod4,\ k=(s+1)/4\). If \(w'\mid k^2\) and \(4Nw'\equiv-1\pmod s\), set
\[
 g=\gcd(k,w'),\quad a=k/g,\quad c=w'/g,\quad d=g/c,
 \quad b=(Nc+a)/s .
\]
Here \(c\mid g\) because \(w'\mid k^2\), and \(s\mid Nc+a\) by multiplying the congruence by k and using \(4k\equiv1\pmod s,\ (g,s)=1\). The triple is
\((abd,Nacd,Nbcd)\): indeed \(4abcd=sb+b=Nc+a+b\).
The extra search row with index k' simply chooses \(s\mid4k'N+1\) with \(s\equiv-1\pmod{4k'}\) and takes \(w'=k'\); this satisfies D since \(k'\mid k\).

For the other three rules choose \(s\equiv3\pmod4\), \(K=(N+s)/4,\ J=(Ns+1)/4\), with \(N\equiv1\pmod4\). Take \(t\mid H^2\) for H as in the table.
   
|Rule|H|Condition mod s|Triple|
|---|---|---|---|
|K1|K|\(4t=-1\)|\(K,\ N(K+Nt)/s,\ (NK+K^2/t)/s\)|
|K2|K|\(t=-K\)|\(K,\ N(K+t)/s,\ N(K+K^2/t)/s\)|
|J2|J|\(t=-J\)|\(NJ,\ (J+t)/s,\ (J+J^2/t)/s\)|

Except for the special K2 case described next, the selected t is a unit modulo s: for K1 this follows from the congruence; for J2 from \(4J\equiv1\); for K2 it follows when \(s\mid M\) from \((N,M)=1\). **For K2 when \(s\nmid M\), one must not assume t is a unit.** In that case the witness is \(t=dH/F\), where \(F\mid H,\ d\mid F^2,\ (F,s)=1,\ d\equiv-F\pmod s\). Write \(H=FL\). Then \(H+t=(F+d)L\) and \(H+H^2/t=(F+F^2/d)L\), both divisible by s without dividing by L modulo s. These two identities suffice for that rule even if \(L\) and s have common factors. In the other cases modular inversion gives integrality directly.

The sum of the last two reciprocals is \(s/(NK)\) for K1 and K2 and \(s/J\) for J2, precisely the required remainder after the first unit fraction.

## 2. Edges and distinctness

For u zero set \(h=N/2\) and use \((h,h+1,h(h+1))\). For u one let \(k=(N+1)/4\) and take \((k,Nk+1,Nk(Nk+1))\). For u two, \(N\equiv5\pmod8\); use K1 with \(s=3,t=2\), as K is even. For \(v=0,u\ge3\), either \(3\mid N\) or \(N\equiv2\pmod3\); use scaling from 3 or K2 with \(s=3,t=1\), respectively.

Throughout \(N\ge26\). A repeated pair \(a,a\) in any split can be replaced by \(b,c\), with \(h=\lfloor a/2\rfloor,\ b=h+1\), and \(c=ab\) for odd a or \(c=hb\) for even a. This preserves the reciprocal sum. Since \(a\ge N/2\), \(b<c\). If the third original denominator were b, integrality of N would give \(2a+1\mid2a(a+1)\) for odd a, or \(2h+1\mid4h(h+1)\) for even a, both impossible by coprimality. If it were c, one would have \(a+2\mid2a(a+1)\) or \(h+2\mid4h(h+1)\), forcing \(a+2\mid4\) or \(h+2\mid8\), impossible in this range.

## 3. From residues to all exponents

Write \(w_0\in\{2,3,4,5\}\) for the class of w. For a period P on the checker list, let U be the least common multiple of all prime powers \(q^a\le15000,\ q\ge7\) prime, for which both \(2^P,3^P\) are 1 modulo \(q^a\). Put \(M=24\cdot5^{\min(4,w_0)}U\). The checker verifies \(5^{77\,837\,760}\equiv1\bmod U\) at each period. Thus for \(u\ge3,v\ge1\) in class \((r,t)\pmod P\),
\[
 N\equiv n:=1+\big(2^{P+r}3^{P+t}5^{w_0}\bmod M\big)\pmod M .
\]
Indeed both are 1 modulo \(24\cdot5^{\min(4,w_0)}\), and they agree modulo U. The additions of P never replace a genuine small exponent by a false power of a nonunit: the two excluded edges were handled first and only 8 and 3 are required.

Scale if \((n,M)>1\); otherwise D may use any listed \(s\mid M\), and the extra row uses divisors of \(\gcd(4k'n+1,M)\). For every pair shift we know \(H\bmod M/4\) and thus \(F=\gcd(H,M/4)\). Necessarily \((F,s)=1\): for K a shared prime would divide n and M, and for J this follows from \(4J\equiv1\bmod s\).

Every candidate \(t=d(H/F)^j\) with \(d\mid F^2,\ j=0,1,2\) divides \(H^2\). If \(s\mid M\), or if \(H=J\), then H modulo s is known exactly and the checker tests the original K1, K2, J2 conditions. For other K cases it uses only \(j=1,d\equiv-F\) for K2 or \(j=0,4d\equiv-1\) for K1. The former was justified explicitly above. Thus every exit is valid for **every** exponent pair represented, not just for n itself.

Starting from one class modulo 1, each surviving pair modulo P has exactly \((P'/P)^2\) disjoint children modulo the next P'. The verifier lifts them all. Counts left after each stage, with the first zero terminating a column:

|P|w₀=2|3|4|5|
|---:|---:|---:|---:|---:|
|12|24|24|24|24|
|60|66|70|68|86|
|180|38|73|91|37|
|360|62|137|168|41|
|720|43|79|136|43|
|5040|9|8|26|15|
|55,440|9|3|2|4|
|720,720|9|0|1|0|
|2,162,160|2| |0| |
|6,486,480|0| | | |

Running the unmodified checker with assertions enabled must give these survivor counts and no residual class. Its optional solve function reconstructs exact denominators for specific inputs, subject only to practical integer sizes.