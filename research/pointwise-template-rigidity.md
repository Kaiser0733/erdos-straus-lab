# A rigidity test for two fixed-polynomial split templates

16 December 2026. **Proof candidate for review; method limit only.** The cyclotomic conjugation idea was developed jointly with the adaptive lane. No claim of priority; none of the positive coverage certificates depends on this note.

## 1. Summary in ordinary language

For \(n=1+15Y^d\), two useful ways to make a three-fraction identity involve choosing a few numbers and letting divisibility determine the others. Suppose the chosen numbers each come from a fixed polynomial in \(Y\), while the exponent \(d\) varies without bound. If the divisibilities are polynomial identities, the only nonconstant surviving patterns have a very particular ratio: **14 to 1**. The proof below treats both orientations, including a case where the divisor is not a reciprocal polynomial.

There is also an arithmetic consequence, without assuming those polynomial identities. Set \(Y_j=B^{j!}\) and \(n_j=1+15Y_j^j\), for any fixed even \(B\) not divisible by 7. No finite list of fixed rational functions of the supplied root \(Y_j\), filling the precise parameter slots below, succeeds for infinitely many \(j\). This is a restriction on formulas, not on the existence of a split. For example, the companion **proth15** construction solves all sufficiently large members at \(B=30\) by choosing a different, adaptive root.

## 2. The two templates

Let \(n\) be an odd positive integer. All parameters in a successful arithmetic instance must be positive integers.

- **T.** Choose \(A,C,F\), with \(F\mid Cn+A,\ 4AC\mid n+F\). Define \(b=(Cn+A)/F,\ m=(n+F)/(4AC)\). The triple
  \[
                           (nbCm,\ ACm,\ Abm)
  \]
  has reciprocal sum \(4/n\), since \(A+nb+nC=b(n+F)=4ACbm\).
- **O.** Choose \(A,D,C\), with \(C\mid A+D\). Define \(E=(A+D)/C\) and require \(4AD\mid n+E\). Put \(m=(n+E)/(4AD)\). The triple
  \[
                           (mAD,\ nmCA,\ nmCD)
  \]
  has reciprocal sum \(4/n\), since \(nC+A+D=C(n+E)=4mADC\).

No distinctness condition is imposed in this negative test, so excluding an instance also excludes a distinct one of this form.

## 3. Algebraic rigidity statement

Let \(L\ge3\) be an odd integer, \(P_d(T)=1+LT^d\), and \(\mathcal D\) an infinite set of positive integers. Throughout this section all chosen letters are **fixed nonzero polynomials in \(\mathbb Q[T]\) with positive leading coefficients**, independent of \(d\). Divisibility is in \(\mathbb Q[T]\), so nonzero constant factors are ignored. Assume at least one chosen polynomial is nonconstant.

**T classification.** If, for every \(d\in\mathcal D\),
\[
                      F\mid CP_d+A,\qquad AC\mid P_d+F,
\]
then either:

1. \(F=L-1\) is constant; or
2. \(A,C\) are constants with \(A=(L-1)C\), and \(F\mid T^d+1\) for every \(d\in\mathcal D\).

**O classification.** If \(C\mid A+D,\ E=(A+D)/C\), and for every \(d\in\mathcal D\)
\[
                              AD\mid P_d+E,
\]
then either:

1. \(E=L-1\) is constant; or
2. after possibly exchanging \(A,D\), both \(A,C\) are constants with \(A=(L-1)C\), and \(D\mid T^d+1\) for every \(d\in\mathcal D\).

In either classification the first option cannot give an integral arithmetic instance at even \(T\): \(P_d(T)\) is odd, \(L-1\) even, and their sum would be divisible by 4. The classifications do **not** permit arbitrary coefficient changes as \(d\) varies.

### Elementary facts used below

A root of a divisor of \(T^{d'}-T^d\), \(d'>d\), is zero or a root of unity, and every nonzero root is simple. A monic rational polynomial with nonzero roots of unity only, none equal to 1, is an integral product of cyclotomic polynomials by Gauss's lemma. In our squarefree setting this also follows directly by dividing \(T^{d'-d}-1\). Its constant term is 1 and it is reciprocal: complex roots occur in inverse pairs and the only possible real root is \(-1\). A positive scalar multiple is still reciprocal.

If an algebraic integer in a cyclotomic field has all its conjugates of absolute value strictly less than 1, it is zero: otherwise its norm would be a nonzero integer with absolute value less than 1. In particular, for roots of unity \(z,r\),
\[
             r=\frac{1+Lz}{1+Lz^{-1}}
          \quad\Longrightarrow\quad r=1,\quad z=\pm1.
\]
Indeed \(1-r=L(rz^{-1}-z)\), so every conjugate of the algebraic integer in parentheses has absolute value at most \(2/L<1\).

## 4. Proof for T

First \(AC\) is coprime to \(F\). A common root would be a zero of \(P_d\) for every \(d\in\mathcal D\). This is impossible, since a common zero of two different \(P_d\)'s would have modulus 1 and also a power of modulus \(1/L\). Taking differences and canceling \(C\) in the first divisibility now shows that both \(F\) and \(AC\) divide \(T^{d'}-T^d\).

None of their roots is 0 or 1. In detail, all three polynomials are positive for real \(T>1\), because no roots are possible there and their leading coefficients are positive. Their values at 1 are nonnegative. A zero of \(AC\) at 1 contradicts \(P_d(1)+F(1)>0\); then a zero of \(F\) there contradicts \(C(1)P_d(1)+A(1)>0\). The same argument works at 0 after observing positivity on \((0,1)\). Thus \(AC,F\) are squarefree with reciprocal factors.

Write \(a,c,f\) for the degrees of \(A,C,F\). If \(f=0\), a root of the nonconstant \(AC\) gives \(-1-F=L\zeta^d\) and positivity gives \(F=L-1\).

Suppose \(f>0\). At every root \(\zeta\) of \(AC\) we have \(F(\zeta)=-P_d(\zeta)\). The ratio of this value to its complex conjugate is \(\zeta^f\) by reciprocity, hence 1 by the elementary fact with \(z=\zeta^d\). So \(a+c\le f-1\): there are at most \(f-1\) nontrivial \(f\)-th roots of unity. At every root \(\eta\) of \(F\), \(A(\eta)/C(\eta)=-P_d(\eta)\); now the ratio to its conjugate is \(\eta^{a-c}\), again 1. If \(a\ne c\) this would give \(f\le|a-c|-1\), impossible.

Consequently \(a=c\). The same conjugation argument gives \(\eta^d=\pm1\), so
\[
                    (A+(L+1)C)(A-(L-1)C)
\]
vanishes at every root of \(F\). Its degree is at most \(2a<f\), and \(F\) has \(f\) distinct roots. The product is identically zero. Positivity excludes the first factor, and \(A=(L-1)C\) forces \(A,C\) constant by squarefreeness of \(AC\). The remaining divisibility says \(F\mid T^d+1\), as claimed.

## 5. Proof for O

Write \(a,b,h,e\) for the degrees of \(A,D,C,E\), exchanging \(A,D\) to make \(a\le b\). Since \(A+D=CE\) and the leading coefficients of \(A,D,C\) are positive, \(e=b-h\) and \(E\) has positive leading coefficient. Necessarily \(b>0\).

Taking differences shows \(AD\mid T^{d'}-T^d\). The roots 0 and 1 are impossible: on \(T>1\), \(A,D>0\), hence \(CE=A+D>0\), with \(C,E\) individually positive by their leading coefficients. A root of \(AD\) at 1 would give \(P_d(1)+E(1)=0\), impossible. The same positivity then holds on \((0,1)\), ruling out a root at 0. Therefore \(AD\) is squarefree and reciprocal up to scaling to monic. Also \(\gcd(A,C)=\gcd(D,C)=1\) up to constants, since any common root would be shared by \(A,D\). Both \(C(0),E(0)\) are positive, since their product is positive and each is nonnegative there.

If \(E\) is constant, a root of \(AD\) gives \(E=L-1\) exactly as above. If \(a=h=0\), at a root of \(D\) we have \(E=A/C=-1-L\zeta^d\), so \(A=(L-1)C\) by positivity. Then \(D\mid T^d+1\). We rule out every other case.

### 5a. The integral remainder and a degree constraint

Assume \(e>0,\ a+h>0\). We have \(e<a+b\). Let \(M\) be the monic normalization of \(AD\). It is integral. The polynomial
\[
                                 U=(E+1)/L
\]
is the remainder of \(-T^d\) modulo \(M\), hence \(U\in\mathbb Z[T]\) by monic long division. In particular \(E=LU-1\) is integral, its constant term is \(-1\bmod L\), and its positive leading coefficient is divisible by \(L\).

For a polynomial \(J\) of degree \(k\) with nonzero constant term write \(J^*(T)=T^kJ(1/T)\). At each root \(\zeta\) of \(M\), \(U(\zeta)=-\zeta^d\). Thus
\[
                  M\mid UU^*-T^e,\qquad 2e\ge a+b,
                  \qquad 2h\le b-a.
\]
The degree inequality is valid because \(UU^*-T^e\) has degree exactly \(2e\) with nonzero leading coefficient \(U(0)\operatorname{lc}(U)\).

If \(a=b\), then \(h=0\) and \(E=(A+D)/C\) is reciprocal, which would make its leading and constant coefficients equal, impossible modulo \(L\). So \(a<b\).

### 5b. Why \(h\ge a\)

This is automatic for \(a=0\). Otherwise write \(A,D\) as rational scalars times their monic integral normalizations \(A_0,D_0\). Scale both by the same constant to obtain \(\alpha A_0,\beta D_0\) with relatively prime positive integers \(\alpha,\beta\). Let \(E_0\) be the primitive integral part of \(E\) (divide by the gcd of its integer coefficients).

Choose any prime \(\ell\mid L\). The content of \(E\) is prime to \(\ell\), so \(E_0\) has leading coefficient divisible by \(\ell\) and reduces to a nonzero constant modulo \(\ell\). Since \(E_0\mid\alpha A_0+\beta D_0\) over the rationals, the quotient is integral by Gauss's lemma and has degree \(h\). The leading coefficient of the sum is \(\beta\) since \(a<b\); thus \(\ell\mid\beta\), \(\ell\nmid\alpha\). Reduction modulo \(\ell\) now leaves a polynomial of degree \(a\) on the left and a nonzero constant times a polynomial of degree at most \(h\) on the right. Hence \(h\ge a\).

### 5c. The case \(b>2h\)

In this case \(A+C\) has degree \(h\) since \(h\ge a\). At every root \(\eta\) of \(D\) we have \(A=CE\), so \(A+C=-L\eta^d C\) at that root. Consequently
\[
                 D\mid (A+C)(A+C)^* - L^2 CC^* .
\]
The right side has degree at most \(2h<b\), so it vanishes identically. As \(A+C\) is coprime to \(C\) and has degree \(h\), it is a constant multiple of \(C^*\). Evaluating at 1 gives the positive multiple \(L\). Thus \(A=LC^*-C\). Reversing this equality with padding to degree \(h\), and using reciprocity of \(A\), gives
\[
              (L^2-1)C=A(1+L T^{h-a}).
\]
If \(a>0\) this contradicts coprimality. Therefore \(a=0,\ h>0\).

At every root \(\eta\) of \(D\), substitute this formula for \(C\) into \(A+C=-L\eta^d C\). After canceling constants it gives
\[
                      L(1+\eta^{h+d})=-(\eta^h+\eta^d).
\]
The algebraic integer \(1+\eta^{h+d}\) has every conjugate of absolute value at most \(2/L<1\), so it vanishes. Then \(\eta^d=-\eta^h\) and \(\eta^{2h}=1\). This permits at most \(2h\) distinct roots, fewer than \(b\). Thus this case cannot occur.

### 5d. The borderline \(b=2h\)

The degree constraint \(2h\le b-a\) forces \(a=0,\ e=h>0\). The polynomial
\[
               (E+1)(E^*+T^h)-L^2T^h
\]
is \(L^2(UU^*-T^h)\), hence is divisible by \(D\) and has the same degree. It equals \(\lambda D\) for some \(\lambda>0\), by the positive leading coefficients. Reducing modulo \(E\), and using \(D=CE-A\), yields
\[
               E^*-(L^2-1)T^h=\mu E-\lambda A
\]
for a constant \(\mu\), since the left side has degree at most \(h\).

Suppose \(E\) has a nonzero interior coefficient, i.e. at some degree \(i\) with \(0<i<h\). Comparing the coefficients at \(i\) and \(h-i\) gives \(\mu^2=1\). The constant coefficient gives \(\operatorname{lc}(E)=\mu E(0)-\lambda A>0\), so \(\mu=1\). The top and constant terms now imply \(\lambda A=L^2-1\). Thus \(E^*=E+(L^2-1)(T^h-1)\). At every root \(\eta\) of \(D\) this implies
\[
                   L(1-\eta^h)=\eta^{h-d}-\eta^d
\]
by \(E(\eta)=-1-L\eta^d\). Again the norm argument forces \(\eta^h=1\), impossible for \(2h\) distinct roots.

It remains that \(E+1=L(m+kT^h)\) for positive integers \(m,k\), by integrality of \(U\). At every root \(\eta\) of \(D\) we have \(|m+k\eta^h|=1\). Thus \(|m-k|\le1\). Equality would force \(\eta^h=-1\) for every root, again impossible. Hence \(m=k\). Then \(1/m^2=2+\eta^h+\eta^{-h}\) is a rational algebraic integer, so \(m=k=1\). Now \(\eta^h\) is a primitive cube root of unity. Counting roots gives
\[
          D=\delta(T^{2h}+T^h+1),\quad \delta>0,\qquad
          E=L-1+LT^h.
\]
But \(E\mid A+D\) would force \(A+\delta(t^2+t+1)=0\) at \(t=-(L-1)/L\), impossible since this is a positive real number. This eliminates the last case and proves the O classification.

## 6. Arithmetic consequence, with no formal identity assumption

Fix an even positive integer \(B\) not divisible by 7. For \(j\ge1\), put
\[
            Y_j=B^{j!},\qquad n_j=1+15Y_j^j.
\]
No finite menu of triples of **fixed rational functions over \(\mathbb Q\) of \(Y_j\) alone**, chosen as the \(A,C,F\) of T or the \(A,D,C\) of O, succeeds arithmetically for infinitely many \(j\). One may select any menu entry at each \(j\), and the complementary quantities \(b,m\) or \(E,m\) are computed using the full \(n_j\) as in Section 2. Only the three chosen slots per entry are restricted. In particular this does not address menus taking other roots, \(j\), or \(n_j\) as additional arguments.

### 6a. From evaluated divisions to polynomial divisions

If the conclusion failed, one entry would succeed at infinitely many \(j\). Each chosen rational function would be a polynomial with positive leading coefficient. Indeed long division writes it as a rational-coefficient polynomial plus a remainder tending to zero. The polynomial values at integers have bounded denominator, so an integer value of the function at sufficiently large arguments requires the remainder to be zero. Infinitely many such zeros imply the remainder vanishes identically. In O the same reasoning applies to \(E=(A+D)/C\), since its evaluated values are integers.

We need the following elementary uniformity observation. For fixed rational polynomials \(H\ne0,U,V\), suppose
\[
                 \frac{U(Y_j)+Y_j^j V(Y_j)}{H(Y_j)}
\]
is integral for infinitely many \(j\). Then \(H(T)\mid U(T)+T^jV(T)\) over \(\mathbb Q[T]\) for all sufficiently large \(j\) in that subsequence.

For constant \(H\) this is automatic. Otherwise clear fixed denominators from numerator and denominator by a common factor and divide polynomials over the rationals. There is a single constant \(K>1\), depending only on the three fixed polynomials, such that the quotient and remainder have a common denominator at most \(K^j\), and the numerators of the remainder coefficients after that common scaling have absolute values at most \(K^j\). To see this, use fraction-free long division on integral polynomials: at each step multiply by the fixed leading coefficient of \(H\) and subtract the current top coefficient times a shifted copy of \(H\). The largest absolute residual coefficient grows by a factor at most \(|\operatorname{lc}(H)|+\max_i|H_i|\) per step; the number of steps is at most \(j+O(1)\). The accumulated power of the leading coefficient is the common scaling factor, also exponentially bounded.

Write this scaled division as \(D_j(U+T^jV)=H Q_j+R_j\) with integers after the initial clearing, \(\deg R_j<\deg H\). Then the integral evaluation forces \(H(Y_j)\mid R_j(Y_j)\). But \(Y_j\) grows faster than every fixed exponential in \(j\), so \(|R_j(Y_j)|<|H(Y_j)|\) eventually. Hence \(R_j(Y_j)=0\). A nonzero integer polynomial with coefficients bounded by \(K^j\) cannot vanish at \(Y_j>1+K^j\), by the elementary root bound. Thus \(R_j=0\) as a polynomial, as required.

Apply this observation with \(H=F,AC\) in T, and \(H=AD\) in O. After discarding finitely many indices all the hypotheses on divisibilities in Section 3 hold, with \(L=15,\ d=j\).

### 6b. Excluding all-constant entries

For any **fixed** modulus, \(n_j\) is eventually a unit square modulo it. Indeed at each prime power over a prime dividing \(B\) it approaches 1, and at each fixed prime power coprime to \(B\) it eventually equals 16 modulo that prime power by Euler's theorem. The latter primes are odd, since \(B\) is even.

Here is the elementary obstruction used in both templates. For \(R>0\), if \(f\) is a positive integer and \(-f\) is a unit square modulo \(4R\), then
\[
                            \left(\frac{-R}{f}\right)=-1
\]
using the Jacobi symbol. Indeed \(f\equiv3\bmod4\), and for every odd prime \(q\mid R\) we have \((f/q)=(-1/q)\), so \((q/f)=1\) by quadratic reciprocity. If \(2\mid R\) then \(f\equiv7\bmod8\) and \((2/f)=1\) as well. Thus \((R/f)=1,\ (-1/f)=-1\).

For constant T data use \(R=AC,\ f=F\). Then \(-F\equiv n_j\bmod4AC\) is a unit square, but \(F\mid Cn_j+A\) gives \(-AC\equiv C^2 n_j\bmod F\), also a unit square, a contradiction. Here \(n_j\) is eventually a unit square at the two fixed moduli, and \(\gcd(F,AC)=1\) follows from the first. For constant O data take \(R=AD,\ f=E\); since \(E\mid A+D\), we have \(-AD\equiv A^2\bmod E\), the same contradiction.

### 6c. Excluding nonconstant entries

The parity remark excludes option 1 in each classification. Hence \(A=14C\) with \(A,C\) constants, after exchanging \(A,D\) if needed.

Let \(Q_j=Y_j^j+1\). For every fixed prime \(q\), we have \(q\nmid Q_j\) for all sufficiently large \(j\): at \(q\mid B\) the residue is 1, and at every other fixed prime it is eventually 2, with \(q\) odd. Also \(Y_j\equiv0\bmod8,\ Y_j\equiv1\bmod7\) eventually. For a monic rational factor \(H_0\mid T^j+1\), Gauss's lemma makes \(H_0\) integral. It and its complementary monic factor are positive on the nonnegative real axis, since the product has no zeros there. Thus \(H_0(0)=1,\ H_0(1)\in\{1,2\}\), so
\[
           H_0(Y_j)\equiv1\bmod8,\qquad H_0(Y_j)\equiv1\ \text{or}\ 2\bmod7.
\]
If \(c\) is a fixed positive rational for which \(cH_0(Y_j)\) is an integer dividing \(15Q_j\) along the subsequence, then \(c\) is an integer divisor of 15. A prime in a reduced denominator would have to divide \(H_0(Y_j)\mid Q_j\), impossible eventually; the same absence of fixed primes in \(Q_j\) bounds the numerator by divisibility into 15.

- **T.** At successful evaluations \(C\) is a fixed positive integer. Eventually \(\gcd(C,n_j)=1\), hence \(\gcd(C,F(Y_j))=1\) by \(4AC\mid n_j+F(Y_j)\). Consequently \(F(Y_j)\mid n_j+14=15Q_j\). Write \(F=cH_0\) as above. We have \(F(Y_j)\equiv-n_j\bmod56\), since \(4AC=56C^2\). As \(n_j\equiv1\bmod8\), this requires \(c\equiv7\bmod8\), hence \(c=15\). But \(n_j\equiv2\bmod7\) and \(15H_0(Y_j)\equiv1\) or \(2\bmod7\), not 5.
- **O.** Write \(b=D(Y_j)/C=E(Y_j)-14\), a positive integer. The equation \(4ADm=n_j+E(Y_j)\) becomes \(56C^2 b m=n_j+14+b\), proving \(b\mid15Q_j\). Here \(D/C=cH_0\) is again a fixed rational scalar times a monic factor of \(T^j+1\). Reduction modulo 8 forces \(b\equiv1\bmod8\), hence \(c=1\). Reduction modulo 7 requires \(b\equiv5\bmod7\), again impossible.

This proves the arithmetic consequence. The same proof permits exponents \(d_j\to\infty\) in place of \(j\) when \(d_j=o(j!)\), keeping \(Y_j=B^{j!}\), since \(Y_j\) still dominates every fixed exponential in \(d_j\). The proof does **not** rule out formulas with parameters growing in degree, additional observations of \(n_j\), or another choice of root.
