# The fixed fourth root: exclusion of the O template for bases supported on 2 and 3

16 December 2026. Unrefereed proof candidate; endpoint arguments developed with the pointwise lane. This is a restriction on one rational-function parameterization, **not** a failure of the Erdős–Straus conjecture, nor an obstruction to adaptive roots. It does not treat all even bases or the other (T) parameterization.

## Claim

Take a fixed positive even integer \(B=2^u3^v\) with \(u\ge1,\ v\ge0\). Put \(Y=B^{j!/4}\) for \(j\ge4\), \(P=1+15Y^4\). There is no finite menu of rational functions of Y in the O roles A,D,C from the pointwise template-rigidity note that succeeds infinitely often. Success means that A,D,C and
\[
 E=(A+D)/C,\qquad m=(P+E)/(4AD)
\]
are positive integers. Such parameters would give the split \((mAD,PmCA,PmCD)\).

## Preliminaries

On an infinite successful subsequence use one fixed entry. Every resulting rational function taking integer values on this subsequence is a polynomial over \(\mathbb Q\): rational coefficients follow by interpolating a reduced quotient if needed, and division leaves a proper part tending to zero while the polynomial part has bounded fractional denominator. Thus the following hold as identities in Y:
\[
 CE=A+D,\qquad 4ADm=P+E,\qquad 4ADCm=PC+A+D.
\]
All five parameters are positive everywhere on the real axis. Otherwise at their largest real zero all would be nonnegative, the second identity excludes a zero of A,D,m, and the first then excludes zeros of C,E. Thus all degrees are even.

At every fixed prime q, Y tends q-adically to 0 if \(q\mid B\) and to 1 otherwise: this follows from the factorial exponent and Euler's theorem at every fixed prime power. Therefore polynomial values inherit integrality at their applicable endpoint, as well as any fixed congruence imposed on the sequence. In particular P is eventually a unit square modulo every fixed modulus: use 1 at primes dividing B and 16 elsewhere. When we evaluate a rational number modulo an integer we require its denominator to be coprime to that integer. For a positive rational number with odd numerator and denominator we use the multiplicative extension of the Jacobi symbol to the denominator slot, equivalently the product of the symbols for its two odd parts.

We use three elementary observations.

* If \(M,f>0\) are integers and \(-f\) is a unit square modulo \(4M\), then \((-M/f)=-1\). Indeed \(f\equiv3\bmod4\); each odd prime \(q\mid M\) has \((q/f)=+1\) by reciprocity, and if \(2\mid M\) then \(f\equiv7\bmod8\).
* A quartic \(Y^4+c\), \(c>0\) rational, splits over \(\mathbb Q\) into positive quadratics only if \(c=4(a/b)^4\) for coprime positive a,b. Comparing monic coefficients forces factors proportional to \(U_\pm(Y)=(bY\pm a)^2+a^2\); then \(U_+U_-=b^4Y^4+4a^4\). This follows by matching the cubic and linear coefficients, which force opposite nonzero linear terms and equal constant terms, then using the zero quadratic coefficient.
* For \(q\equiv3\bmod4\), \(U_\pm(Y)\equiv0\bmod q\) implies \(q\mid a\) and \(q\mid bY\). In particular if \(q\nmid Y\), neither quadratic can vanish modulo q.

## Degree reduction

Write \(\alpha=\deg A\ge\beta=\deg D,\ \gamma=\deg C,\ \eta=\deg m\), swapping A,D if needed. If A,D are constants, then C,E are fixed and \(-E\equiv P\bmod4AD\) gives \((-AD/E)=-1\), contradicting \(-AD\equiv A^2\bmod E\). If m and E are both constant, the same sign test gives \((-m/E)=-1\), whereas \(P\equiv-4D^2m\bmod E\) makes \(-m\) a square unit modulo E. If \(\beta=\gamma=\eta=0\), the fixed \(f=4DCm-1\) satisfies \(fA=PC+D\); the sign test gives \((-DC/f)=-1\), contradicting \(-DC\equiv P C^2\bmod f\).

Otherwise \(\alpha>0,\ \beta+\gamma+\eta>0\), and
\[
 \alpha+\beta+\gamma+\eta=\max(4+\gamma,\alpha)>\alpha
\]
so \(\alpha+\beta+\eta=4\), and \(\gamma\le\alpha\). Four cases remain.

## 1. A quartic, C quadratic, D and m constant

Here E is quadratic, and
\[
 E(4DmC-1)=P+4D^2m.
\]
A split into quadratics requires \((1+4D^2m)/15=4(a/b)^4\), impossible because its left side has 2-adic valuation zero and the right side has valuation 2 modulo 4.

## 2. A and D quadratic, C and m constant

Set \(M=4C^2m\). Then
\[
 (4CmA-1)(4CmD-1)=MP+1,\qquad M+1=60M(a/b)^4.
\]
The second equality follows from the quartic factorization test. We have \(3\mid M\): otherwise the exponent of 3 in \(M+1\) would be 1 modulo 4, all prime exponents other than 3 and 5 therein multiples of four, and \(M+1\equiv3\bmod4\), impossible.

Let \(F=4CmA-1\equiv3\bmod4\). A prime q that is 3 modulo 4 dividing some successful value of F cannot divide \(Cm\), hence cannot equal 3. Write the two quadratic factors as \(\mu U_+,\nu U_-\), interchanging the signs if needed. Then \(\mu\nu=15M/b^4\). As \(b^4\mid60M\), q does not divide b. Both \(U_\pm(Y)\) are q-units since Y is supported on 2,3. The factors are integral, and \(\mu\nu\) is a q-unit; neither factor can be divisible by q. This contradicts \(F\equiv3\bmod4\).

## 3. A and m quadratic, D and C constant

Set \(F=4DCm-1\equiv-1\bmod4DC\). Then
\[
 FA=CP+D,\qquad C+D=60C(a/b)^4.
\]
In particular, writing \(g=\gcd(60,b^4)\),
\[
 C=\lambda c,\ D=\lambda d,\quad c=b^4/g,\ d=(60a^4-b^4)/g,\quad
 F=\mu U_\pm,\quad A=\nu U_\mp,\quad \mu\nu=15\lambda/g
\]
with \(\lambda\) a positive integer and \(\mu,\nu\) positive rationals.

Every prime \(q\equiv3\bmod4\) dividing some successful value of F must equal 3. Otherwise \(q\nmid CD\) and \(q\nmid60C\); both quadratics are q-units and \(\mu\nu\) is a q-unit, as in case 2. Since F is 3 modulo 4 it follows that \(3\nmid CD,\ 3\nmid b\) and the valuation of F at 3 is odd.

### 3a. Force a,b odd

Put \(f=F(1)\), \(k=-v_2(f)\) and \(G=2^k f\), a positive rational with odd numerator and denominator. Since \(F(0)=2\mu a^2\equiv-1\bmod4\), we have \(k=0\) for b even and \(k=1+2v_2(a)\) for b odd. In both cases \(G\equiv3\bmod4\). For b even, a is odd and \(U_\pm(1)/(2a^2)=1+b(b\pm2a)/(2a^2)\equiv1\bmod4\); for b odd \(U_\pm(1)\equiv1\bmod4\) and the odd part of \(a^2\) is 1 modulo 4.

Let R be the odd part of cd. Every odd prime of the numerator or denominator of G sees \(-R\) as a unit square. Indeed for \(q\ne3\) the endpoint 1 applies, so \(f,A(1)\) are q-integral. A prime in G cannot divide CD because \(f\equiv-1\) at each such odd prime and \(3\nmid CD\). Thus \(q\mid16c+d\) by evaluation of \(FA=CP+D\). Hence \(-cd\equiv16c^2\bmod q\). At \(q=3\), \(c+d\equiv0\bmod3\), with both units. Removing the 2-part makes no difference: \(v_2(cd)\) is zero for b odd, and \(4v_2(b)-2\) for b even.

Therefore \((-R/G)=1\). But \(G\equiv-2^k\bmod R\), so quadratic reciprocity and \(G\equiv3\bmod4\) give
\[
 1=(-R/G)=-(2/R)^k .
\]
This excludes even b. If a were even and b odd, then \(R=cd\equiv7\bmod8\), again impossible. Thus both a,b are odd and \(g=1\) or 5.

### 3b. A size contradiction

Write \(X=16c+d=(15/g)(b^4+4a^4)\), with \(v_3(X)=1\). Set \(e=v_3(a)\) if \(3\mid B\), and \(e=0\) otherwise. At 3 the applicable endpoint of \(U_\pm\) has valuation \(2e\), and that of \(FA\) has valuation \(1+4e\). The valuation \(\delta=v_3(f)\) is therefore odd with \(1-2e\le\delta\le1+2e\): subtract \(2e\) from the odd valuation of F at the applicable endpoint. Define \(W=3^{\max(0,\delta-1)},\ V=3^{\max(0,1-\delta)}\). These are odd squares and \(WV\le a^2\).

For every \(q\ge5\) dividing the numerator of f we have \(q\nmid\lambda\), so \(v_q(f)\le v_q(X)\) by \(fA(1)=\lambda X\). There is no such denominator prime. Consequently
\[
 f=\frac{WX}{2VJ},\qquad J\mid X/3 .
\]
Every prime in J is 1 modulo 4, by \(X/3=(5/g)(b^4+4a^4)\) and coprimality of a,b. The denominator \(2VJ\) is coprime to cd because \((X,cd)=1\) (c,d coprime and odd), \(3\nmid cd\). Since \(f\equiv-1\bmod cd\),
\[
 cdJ\mid WX+2VJ .
\]
It follows that
\[
 cd\le(W/J)(16c+d)+2V,\quad 2d\le16Wc+2VJ,\quad 3c\le Wd+2VJ .
\]
For the second inequality the positive multiple of odd d is even. For the third, \(Wd+2VJ\) is odd and cannot equal c: \(d\equiv3/g,\ c\equiv1/g\bmod8\), \(W,V\equiv1\bmod8,\ J\equiv1\bmod4\).

If \(a=1\), the constraint \(b^4<60\) gives \(b=1\) and \(c=1,d=59,X=75,W=V=1\); none of \(J=1,5,25\) works. Otherwise put \(L=a^2\ge9\), so \(c+d\ge12L^2\).

* If \(d\ge c\), initially \(d\ge6L^2\). The first inequality gives \(c\le(L+2L/d)/(1-16L/d)<1.5L\), hence \(d>11L^2\). Substituting this stronger bound gives \(c<1.2L\). Also \(J\le W(1+16c/d)/(c-2V/d)<1.3W\). Thus \(d\le8Wc+VJ<9.6L^2+1.3L<11L^2\), impossible.
* If \(c>d\), then \(c\ge6L^2\) and \(d\le17L+2L/c<18L\), so \(c\ge10L^2\). Also \(J\le17W/(d-2V/c)<18W\). Hence \(3c\le Wd+2VJ<18L^2+36L<30L^2\), impossible.

This completes the nonconstant-E case.

## 4. A and m quadratic, E and D constant

Here \(15Y^4+1+E=4ADm\). Quartic factorization forces \(E=60t^4-1\) for a **positive integer** t (a fourth power denominator dividing 60 is 1), and for some signs
\[
 A=\frac{\lambda}{2}(Y^2\pm2tY+2t^2),\qquad
 m=\frac{\mu}{2}(Y^2\mp2tY+2t^2),\qquad
 \lambda\mu D=15 .
\]
The constant E is coprime to B, so \(A(1)\equiv-D\bmod E\), and D is a unit there since \(4A(1)D m(1)=16+E\).

If t is even, this is already impossible. Every numerator or denominator prime of \(A(1)D\) belongs to \(\{2,3\}\) or divides \(15(1+4t^4)=E+16\), by endpoint integrality of the three factors at primes \(\ge5\). Every such prime has Jacobi symbol \(+1\) modulo E: \(E\equiv7\bmod8\), \(E\equiv-1\bmod3\), and \(E\equiv-16\) at the other odd primes, so use reciprocity. But \(A(1)D\equiv-D^2\bmod E\) has symbol \(-1\).

Now take t odd, \(Q=3^e\), where \(e=v_3(t)\) if \(3\mid B\) and e is zero otherwise. Write \(t=QT\). In reduced form
\[
 \frac{2A(1)}D=3^j\frac ab,\qquad
 -6e-1\le j\le 2e+1,\qquad ab\mid L=5(1+4t^4)=\frac{E+16}{3}.
\]
Here a,b are odd positive integers prime to 3. To check these conditions:

* At 2, \(A(0)=\lambda t^2,\ m(0)=\mu t^2\) are integral at 2 and \(\lambda\mu D=15\), so all three of \(\lambda,\mu,D\) are 2-units. The two quadratics in parentheses are odd at 1.
* At 3 both quadratics at 1 are units (they are norms and the two entries cannot both vanish at 1). At the applicable endpoint their valuations are \(2e\). Thus \(v_3(A(1)),v_3(m(1))\ge-2e\), with sum \(1-v_3(D)\). As \(v_3(D)\ge0\), the claimed bounds on \(j=v_3(A(1))-v_3(D)\) follow.
* At all remaining primes use integrality at 1 and \(4A(1)D m(1)=15(1+4t^4)\).

The congruence to exclude is therefore
\[
                           3^j a+2b\equiv0\pmod E.                 \tag{*}
\]
At \(t=1\) this is checked directly: \(E=59,\ L=25,\ j\in\{-1,0,1\}\); no pair with \(ab\mid25\) works. Assume henceforth \(t\ge3\), so \(E\ge4859\).

**A short bound.** If positive integers z,w satisfy \(E\mid za+wb\) and \(za\ge E/2\), multiplying by \(3L/a\) gives a positive multiple \(16z+3w b L/a\) of E. Since \(b\le L/a\le 2zL/E\),
\[
 E\le16z+\frac43wz^2(1+16/E)^2 .                              \tag{1}
\]
The exchanged bound holds if \(wb\ge E/2\).

For \(j\ge0\) use \(z=3^j\le3Q^2,\ w=2\). At least one side is at least \(E/2\), but the two upper bounds are at most \(48Q^2+24Q^4(1+16/E)^2\) and \(32+16Q^2(1+16/E)^2\), respectively. Both are less than \(E=60t^4-1\) for \(t\ge3,\ Q\le t\).

For \(j<0\) put \(R=3^{-j}\), so \(E\mid a+2Rb\). If \(R\le3Q^4\), then \(2R\mid E+1\) and \(E\mid ((E+1)/(2R))a+b\) as well. Since both a,b are at most L, these two positive multiples force
\[
 ab\ge (E-L)^2/(E+1)>L,
\]
the strict inequality holding for \(E\ge4859\).

Finally \(R>3Q^4\). Write \(R=3Q^4 W\), so \(3\le W\le Q^2\) by the bound on j, and \(Q\ge3\). For positive integers h,k we have
\[
 a+6Q^4 W b=Eh,\qquad 10T^4 a+W b=Ek,\qquad a+h=6Q^4 k.
\]
The second equation follows by multiplying the first by \(10T^4\) and using \(60Q^4T^4=E+1\); the last follows by elimination. If \(Wb\ge E/2\), bound (1) applied to the second equation, with the sides exchanged, gives
\[
 E\le16 W+\tfrac{40}3 T^4 W^2(1+16/E)^2<E,
\]
a contradiction. Thus \(10T^4 a>E/2\), whence \(a\ge3Q^4\) by integrality. Using \(b\le L/a\) we obtain \(h\le (1+2W)L/E<2W\).

Since \(ab\mid L\) and \(E=3L-16\), the first and second equations imply \(b\mid a+16h\) and \(a\mid Wb+16k\). Consequently
\[
 \left(\frac{a+16h}b\right)\left(\frac{Wb+16k}a\right)
   =W+16\left(\frac kb+\frac{Wh}a+\frac{16hk}{ab}\right).
\]
The parentheses on the right contain a **positive integer**: multiplying by 16 gives an integer and the denominator is odd. Yet \(a\le Wb+16k\) and \(a+h=6Q^4 k\) give \(k/b\le3W/(6Q^4-16)\). Therefore that integer is at most
\[
 \frac{3Q^2}{6Q^4-16}+\frac23+\frac{32}{6Q^4-16}<1
 \quad(Q\ge3).
\]
This last contradiction excludes (*) and finishes case 4.

## Limit

All four degree cases are excluded for the stated base support. The proof uses that no extra odd endpoint except possibly 3 is zero rather than one. It does not automatically extend to bases containing 5. Nor is the arithmetic split problem itself obstructed: adaptive methods can leave this fixed-index rational template.
