# A cubic O-chart barrier: only a very close 2-adic root remains

16 December 2026. Partial exclusion, not a closure of the third-root problem. Use the first rational chart of **pointwise-T-O-three-frontier**, with \(B=2^u,\ u\ge1\). The argument is independent of the fourth-root exclusions.

Suppose the chart with \(15^{-1/3}<x<z\) works, with fixed rational parameter functions and positive integer values infinitely often. Write \(w=z-x,\ X=15x^3-1,\ Z=15z^3-1\), and use
\[
 E(T)=X(T+z)/w,\quad A_0(T)=(T+x)/w,\quad
 C_0(T)=\frac{Z+15w^2(T-x-z)}{XZ},\quad m_0=Z/4 .
\]
The actual scaling is \(A=vA_0,\ C=vC_0,\ D=CE-A,\ m=m_0/v^2\), where v is a positive rational. The identities are \(4ADm=1+15T^3+E,\ CE=A+D\). All parameters are integral at 0 at the prime 2 and integral at 1 at all odd primes. Only this necessary condition is used. Then
\[
  \boxed{\ v_2(Z)\ge25,\quad v_2(x)=v_2(z)=0,\quad
           v_2(1+z)=4,\quad v_2(x+z)\ge13.\ }
\]
There is **no height bound** in this conclusion. The missing high-valuation strip may still contain solutions.

## 1. Parity

Write \(x=p/r,\ z=q/r\) with positive integers of common gcd 1, and
\(P_0=15p^3-r^3,\ Q=15q^3-r^3,\ H=q-p,\ U_s=Q+15H^2(sr-p-q)\).
At either endpoint \(s=0,1\),
\[
 E(s)=\frac{P_0(q+sr)}{r^3H},\qquad
 mA(s)^2=\frac{Q(p+sr)^2}{4r^3H^2},\qquad
 mC(s)^2=\frac{r^3U_s^2}{4P_0^2Q}.
\tag{1}
\]
All valuations in this subsection are at 2, denoted by \(\nu\). In particular \(E(0)\equiv-1\bmod4\).

If r is even, put \(l=\nu(r)>0\). When p is odd, the unit requirement on \(E(0)\) excludes odd q and forces \(\nu(q)=3l\) for even q. Then \(\nu(Q)=3l\) and \(mA(0)^2\) is not integral, impossible. Thus p is even, q odd. Equation (1) now gives \(\nu(p)\ge(3l+2)/2\).

Necessarily \(l=1\). To verify this, use the elementary signs defined and proved in **pointwise-T-local-sign**. At each odd prime, \([-m,-E(1)]=1\): if the prime divides m, then \(-E(1)\equiv16\); if it divides \(E(1)\), use \(D(1)\equiv-A(1)\) and \(4mA(1)D(1)\equiv16\), so \(-m\) is a square unit there. Otherwise the arguments are units. The product rule then gives \([-m,-E(1)]_2=-1\). But \([-m,-E(0)]_2=1\), since \(-E(0)=1-4mA(0)D(0)\) is 1 modulo 4 and even 1 modulo 8 when m is even. Hence \([-Z,1+1/z]_2=-1\) since \(Z=4m v^2\). For \(l\ge3\) the second entry is 1 modulo 8; for \(l=2\) it is 5 modulo 8 and the first entry has even valuation \(-6\), both impossible.

If r is odd, p and q cannot have opposite parities: odd p and even q make \(E(0)\) even, while even p and odd q give odd \(U_0\) and even Q, contradicting integrality of \(m C(0)^2\). Both even give \(\nu(q)=\nu(H)\) from \(E(0)\), so \(\nu(p)\ge\nu(H)+1\) by \(mA(0)^2\); then \(U_0\) is odd and \(mC(0)^2\) is not integral. Thus p and q are odd. Put \(h=\nu(H)\ge1,\ k=\nu(Q)=\nu(Z)\). The conditions (1) give
\[
 \nu(P_0)=h,\quad k\ge2+2h,\quad \nu(U_0)\ge1+h+\lceil k/2\rceil .
\]
Thus \(p+q\) is divisible by 4 and \(h=1\). In particular \(k\ge4,\ \nu(p+q)\ge\lceil k/2\rceil\). The factorization
\(Z+16=15(z+1)(z^2-z+1)\)
then gives \(\nu(z+1)\ge4\), exactly 4 when \(k>4\). Also \(\nu(x+1)=1\), since \(\nu(z-x)=1\).

## 2. An ordinary finite endpoint equation

At 1 the three positive numbers
\[
                   a=mAD,\quad b=16mCA,\quad c=16mCD
\]
obey \(1/a+1/b+1/c=1/4\). They are integral at all odd primes. Put \(U=mA(1)^2=ab/c,\ E=E(1)=4a-16\).

* In the even-r case, \(l=1,\ \nu(p)\ge3,\ \nu(H)=0\). Here \(\nu(U_1)=1\), using
\(U_1=-r^3+15[q^2(r+p)+pq(p-2r)+p^2(r-p)]\).
Thus \(\nu(E)=0,\ \nu(mA(1)^2)=\nu(mC(1)^2)=-3\). Consequently
\(\nu(a)=-2,\ \nu(b)=1,\ \nu(c)=2\).
* In the odd-r case, \(\nu(U_1)=2\) since \(r-p-q\) is odd. Thus \(\nu(U)=k-2,\ \nu(mC(1)^2)=-k\), and
\(\nu(a)\ge2,\ \nu(b)=3,\ \nu(c)=5+\nu(a)-k\).
For \(k>4\), \(\nu(E)=4\), so \(\nu(a)\ge3\). In particular \(k\le24\) implies \(2^{16}c\) integral.

It remains to check just two ordinary grids:
\[
 (4a,b,c)\in\mathbb Z^3,\quad \nu(a,b,c)=(-2,1,2),
 \qquad
 (a,b,2^{16}c)\in\mathbb Z^3,\quad \nu(a)\ge2,\ \nu(b)=3 .
\]
They are finite, since the smallest denominator is strictly above 4 and at most 12. After selecting it, the residual equation for the two others is
\[
 \frac{c_1}{i}+\frac{c_2}{j}=\frac{p'}{q'},\qquad
 (p'i-c_1q')(p'j-c_2q')=c_1c_2(q')^2
\]
with positive factors. Here \(c_1,c_2\) are the integer grid scales for the remaining two coordinates. The checker uses every divisor of the right side.

## 3. An exact small-prime obstruction for each candidate

The endpoint determines \(z=(Ex+X)/(E-X)\), where \(E-X\ne0\) since \(E=X(1+z)/(z-x)>X\). Then \(4U=Z(E-X)^2/X^2\). Substitution and division by \(X\ne0\) give the sextic in x,
\[
 E^3+3E^2(15x^2+1)+3E(15x-1)X+16X^2-4U X(E-X)=0,\qquad X=15x^3-1 .
\]
For each pair E,U it suffices to exhibit a prime not dividing the coefficient denominators or the leading coefficient \(225(16+4U)\) at which this polynomial has no root. A rational root would necessarily be integral at such a prime.

The companion **adaptive-O-three-endpoint-code** uses exact rational arithmetic, plain Python 3.8 or newer. It finds 16 distinct triples on the first grid and 601 on the second. Every pair has a root-free reduction; the largest first successful prime is 29 and 79 respectively. Thus both grids are impossible. The large-k tail is the precise remaining gap for this chart; other cubic degree rows are separate.
