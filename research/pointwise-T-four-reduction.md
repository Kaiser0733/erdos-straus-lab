# Fixed fourth-root T: reduction and two more exclusions

16 December 2026. This is a method-limit result for the T parametrization, not an obstruction to the Egyptian-fraction conjecture or to varying root indices. It is separate from **adaptive-O-four.md** and **adaptive-T-four-constant.md**. The all-quadratic \(b,C,m\) case is not settled by this note.

## Scope

Take \(B=2^u3^v,\ u\ge1,\ v\ge0\), and \(Y=B^{j!/4}\) for \(j\ge4\). Put \(P=1+15T^4\). Suppose a fixed rational-function T template succeeds on infinitely many \(Y\); i.e., the parameters
\[
 A,C,F,\qquad b=(PC+A)/F,\quad m=(P+F)/(4AC)
\]
are positive integers there. A finite menu reduces to this by taking an infinite successful subsequence with the same entry. Each parameter is a rational polynomial by long division (the proper part tends to zero and the polynomial part has bounded fractional denominator on integer inputs). All five are positive on the whole real axis: at the largest real zero they would all be nonnegative, yet \(4ACm=P+F\) excludes zeros of \(A,C,m\) and \(Fb=PC+A\) then excludes zeros of \(F,b\).

At every prime q, all five parameter polynomials take q-integral values at the **applicable endpoint**, namely 0 for \(q\mid B\), 1 for \(q\nmid B\). Indeed the factorial exponent forces \(Y\) to converge to this endpoint modulo every fixed prime power. The same applies to congruences of the polynomials with fixed moduli. Thus \(P(Y)\) is eventually a square unit modulo every fixed modulus.

By **small-roots.md**, constant m is impossible (the required irreducibility follows from Eisenstein at 3 for the reciprocal polynomial), and \(\gcd(A(Y),P(Y))=1\) eventually. Thus \(G=(b+C)/A\) is an integer eventually by
\[
 4AbCm=P(b+C)+A,\qquad 4bCm=PG+1.
\]
The first identity permits interchanging b and C if needed: the new \(F'=4Abm-P\) is a positive integer on the subsequence since \(CF'=Pb+A\). Write \(a,k,c,h_0\) for the degrees of \(A,b,C,m\), with \(k\ge c\). All four are even; comparison gives \(a+c+h_0=4\), \(\deg F=4+c-k,\ \deg G=k-a\). For \(a=c=k=0\) the constant-G contradiction in **small-roots.md** applies again. Apart from constant F (separate note), the only rows are:

| a | k | c | \(h_0\) | reason |
|---:|---:|---:|---:|:---|
| 2 | 2 | 0 | 2 | constant G, excluded below |
| 0 | 2 | 0 | 4 | constant A,C, excluded below |
| 0 | 4 | 2 | 2 | excluded by **T-four-quartic.md** |
| 0 | 2 | 2 | 2 | not treated here |

## Constant G

The factorization \(4bCm=GP+1\) splits a binomial quartic into two quadratics. A monic \(T^4+d,\ d>0\), splits into positive rational quadratics only when \(d=4(r/s)^4\) for positive coprime integers \(r,s\). Matching the cubic and linear coefficients forces opposite nonzero linear terms and equal constant terms, and the quadratic coefficient gives the claim. In particular, the factors are proportional to
\[
 Q_\pm(T)=(sT\pm r)^2+r^2.
\]
Here \(G+1=60G(r/s)^4\), so \(G=s^4/g,\ 60r^4-s^4=g,\ g=\gcd(60,s^4)\). As \(G\equiv3\bmod4\) by the 2-adic endpoint, s is odd and \(g=3\) or 15. Odd r gives \(g\equiv11\bmod16\), impossible. Even r gives \(g=15\); but then \(15\mid s\) and \(4r^4-s^4/15=1\) forces \(4r^4\equiv1\bmod5\), also impossible.

## Constant A,C, with F and b quadratic

This is the analogue of Case 3 of **adaptive-O-four.md**, with a different required congruence at endpoint 1. By the same quartic factorization, write
\[
 C=\lambda c_0,\quad A=\lambda d,\quad
 c_0=s^4/g,\quad d=(60r^4-s^4)/g,\quad g=\gcd(60,s^4),
\]
where \(\lambda\) is a positive integer, and \(F=\mu Q_\pm,\ b=\nu Q_\mp,\ \mu\nu=15\lambda/g\). In this section use c for \(c_0\), not a degree. The congruence \(F\equiv-P\bmod4AC\) holds on the successful sequence. Hence \(F\) is 3 modulo 4, and is eventually coprime to AC.

Any prime \(q\equiv3\bmod4\) dividing such a value of F must equal 3. Otherwise \(q\nmid 60 C\), so \(q\nmid s\), and the two norms \(Q_\pm(Y)\) are q-units since \(q\nmid Y\). The product of the scalars is a q-unit and both factors are q-integral, so F cannot be divisible by q. It follows that \(3\nmid AC,\ 3\nmid s\) and the valuation at 3 of F is odd.

### Forced parity

Write \(f=F(1),\ k=-v_2(f),\ H=2^kf\). Thus H is a positive rational with odd numerator and denominator. As \(F(0)=2\mu r^2\equiv-1\bmod4\), k is zero when s is even and \(1+2v_2(r)\) when s is odd. In both cases \(H\equiv3\bmod4\): for even s use \(Q_\pm(1)/(2r^2)=1+s(s\pm2r)/(2r^2)\equiv1\bmod4\); for odd s use \(Q_\pm(1)\equiv1\bmod4\).

Let R be the odd part of cd. Every odd numerator or denominator prime of H sees \(-R\) as a unit square. Indeed at \(q\ge5\) use \(f b(1)=\lambda(16c+d)\), endpoint integrality, and \(f\equiv-16\) at the odd prime powers of AC. Such a q must divide \(16c+d\), not AC, so \(-cd\equiv16c^2\) there. At 3 use \(c+d\equiv0\) and \(3\nmid cd\). The removed 2-power in cd is a square: its exponent is 0 for odd s, \(4v_2(s)-2\) for even s.

Extend odd Jacobi symbols multiplicatively to odd rational denominators. Then \((-R/H)=1\). But \(H\equiv-16\cdot2^k\bmod R\), so reciprocity gives
\[
 1=(-R/H)=-(2/R)^k.
\]
This excludes even s. For odd s and even r, \(R=cd\equiv7\bmod8\), again impossible. Hence both r,s are odd and \(g=1\) or 5.

### Endpoint size

Set \(X=16c+d=(15/g)(s^4+4r^4)\), so \(v_3(X)=1\); let \(e=v_3(r)\) if \(3\mid B\), and \(e=0\) otherwise. At the 3-adic applicable endpoint \(Q_\pm\) have valuation \(2e\) and \(Fb\) has valuation \(1+4e\). Since \(Q_\pm(1)\) are always 3-units, \(\delta=v_3(f)\) is odd with \(1-2e\le\delta\le1+2e\). Put
\[
 W=3^{\max(0,\delta-1)},\qquad V=3^{\max(0,1-\delta)},\qquad L=r^2 .
\]
These are odd squares with \(WV\le L\). At every \(q\ge5\), f is q-integral, and if q divides f then \(q\nmid\lambda\), so \(v_q(f)\le v_q(X)\). As \(v_2(f)=-1\), we obtain
\[
 f=\frac{WX}{2VJ},\qquad J\mid X/3.
\]
Since \(3\nmid cd,\ (X,cd)=1\) and \(f\equiv-16\bmod cd\), this implies
\[
 cdJ\mid WX+32VJ.
\]
Here J divides the right side and is coprime to cd. Therefore
\[
 cd\le (W/J)(16c+d)+32V,\qquad d\le Wc+2VJ,\qquad 3c\le Wd+32VJ .
\]
For the second inequality cancel 16 modulo odd d. For the third, \(Wd+32VJ\) is an odd multiple of c and cannot equal c: \(d\equiv3/g,\ c\equiv1/g\bmod8,\ W\equiv1\bmod8\).

If \(r=1\), then \(s=1,\ d=59,\ c=1,\ X=75,\ W=V=1\), and none of \(J=1,5,25\) gives \(59\mid75+32J\). Otherwise \(L\ge9,\ c+d\ge12L^2\), and \(d\ge7\) since \(d\equiv3\bmod4,\ 3\nmid d\).

* If \(d\ge c\), initially \(d\ge6L^2\). The first inequality gives \(c\le(L+32L/d)/(1-16L/d)<1.6L\), hence \(d>11L^2\). Substitution gives \(c<1.25L\). Also \(J\le W(1+16c/d)/(c-32V/d)<2W\). Now \(d\le Wc+2VJ<1.25L^2+4L<11L^2\), impossible.
* If \(c>d\), then \(c\ge6L^2\) and \(d\le17L+32L/c<18L\), so \(c>10L^2\). Then \(J\le17W/(d-32V/c)<3W\) since \(d\ge7\). Hence \(3c\le Wd+32VJ<18L^2+96L<30L^2\), impossible.

This proves both exclusions and the degree reduction. No finite search limit is imposed on the coefficients of the templates.
