# Two small root indices ruled out separately

16 December 2026. Companion to **template-rigidity.md** and **root-index.md**. A method limit, not a nonexistence claim about Egyptian triples.

## Statement

Let \(B\) be any fixed positive even integer, \(R=j!\), and \(n_j=1+15B^R\). Use the same T and O roles as in **template-rigidity.md**, with any finite menu of triples of rational functions of one argument. A successful arithmetic instance has all parameters positive integers.

If the argument is \(B^{R/d}\), **neither \(d=1\) nor \(d=2\)** can succeed for infinitely many \(j\). In fact one may even use rational functions of both arguments together, since the first is the square of the second. The result does not exclude the other fixed indices \(d\ge3\).

## Reduction and a Jacobi test

Put \(Y=B^{R/2}\) for \(j\ge2\), so \(n_j=P(Y)\) with \(P(T)=1+15T^2\). If infinitely many \(j\) worked, choose one fixed entry working infinitely often. Every chosen or derived parameter is now a rational function of \(T\) taking positive integer values at infinitely many unbounded integer arguments. Long division makes it a polynomial over \(\mathbb Q\) with positive leading coefficient: the polynomial part has a bounded fractional denominator on integers, and the proper part tends to zero, so the latter must vanish identically.

Every fixed modulus eventually sees \(n_j\) as a unit square, since each fixed prime power dividing some power of \(B\) eventually sees 1, and all remaining prime powers are odd and eventually see 16 by Euler's theorem. We will repeatedly use the following consequence of quadratic reciprocity, with \(f\) allowed to vary:
\[
    M,f>0,\quad -f\text{ a unit square modulo }4M
      \quad\Longrightarrow\quad
               \left(\frac{-M}{f}\right)=-1.
\]
Here \((\,\cdot\,/f)\) is the Jacobi symbol. Indeed \(f\equiv3\bmod4\), and for each odd prime \(q\mid M\), \((f/q)=(-1/q)\), hence \((q/f)=1\). If \(2\mid M\), then \(f\equiv7\bmod8\) gives \((2/f)=1\). Multiplying gives the test.

## T

The polynomials satisfy
\[
 F b=PC+A,\qquad 4ACm=P+F,\qquad
                   4AbCm=P(b+C)+A.
\]
They are positive on the entire real axis. Otherwise take the largest real zero among \(A,C,F,b,m\). All five values there are nonnegative. As \(P>0\), the second equation excludes zeros of \(A,C,m\), and the first then excludes zeros of \(F,b\). In particular every nonconstant degree is even.

**Constant \(m\) is impossible.** First \(P\nmid A\): otherwise \(U=A/P\) is a rational polynomial, and \(U(Y)\) is eventually an integer along the successful subsequence. Indeed its fixed coefficient denominator is coprime to \(P(Y)=n_j\) eventually, whereas \(P(Y)U(Y)=A(Y)\) is an integer. Dividing the last identity by \(P\) gives \(4UbCm=b+C+U\), impossible for positive integer values because \(b+C+U\le3UbC\).

Since \(P\) is irreducible and does not divide \(A\), a polynomial Bézout identity, with denominators cleared, shows \(\gcd(A(Y),n_j)=1\) eventually. In detail, fixed integral polynomials \(U_1,U_2\) have \(U_1 A+U_2 P=k\) for a fixed nonzero integer \(k\); every common prime would divide \(k\), which is eventually coprime to \(n_j\). Consequently \(\gcd(F(Y),A(Y))=1\) by the second identity. Suppress evaluation at \(Y\). If \(m\) is constant, \(-F\equiv n_j\bmod4m\) forces \((-m/F)=-1\). But multiplying \(Fb=n_j C+A\) by \(4Am\) gives
\[
                              F\mid n_j^2+4A^2m.
\]
Since \(F\) is odd and coprime to \(A\), \(-m\) is a square modulo \(F\), contradicting the symbol test.

This constant-\(m\) argument also works for any other fixed root index with irreducible \(P\) and the same unit-square limit. In particular \(1+15T^d\) is irreducible for every \(d\ge1\), since its reciprocal \(T^d+15\) is Eisenstein at 3.

**Nonconstant \(m\).** Let \(a,k,c,h\) be the degrees of \(A,b,C,m\). The third identity gives
\[
            a+k+c+h=\max(2+\max(k,c),a).
\]
There is no cancellation on the right. Since \(h\ge2\), \(a+\min(k,c)+h=2\). Thus \(A\) and at least one of \(b,C\) are constants. The equation is symmetric in \(b,C\), so assume \(C\) constant. If a swap is needed, the replacement \(F'=4Abm-P\) obeys \(F'C=Pb+A\) before renaming and is also positive on the real axis. The first identity shows \(Fb\) has degree two, hence \(F\) or \(b\) is constant.

- For \(F\) constant, \(-F\equiv n_j\bmod4AC\) forces \((-AC/F)=-1\). Yet \(-AC\equiv C^2n_j\bmod F\) is a square at this fixed modulus.
- For \(b\) constant, \(g=(b+C)/A\) is a positive integer: \(A\mid n_j(b+C)\) and \(n_j\) is eventually coprime to fixed \(A\). Then \(4bCm=n_jg+1\), so \(-g\equiv n_j^{-1}\bmod4bC\) is a unit square and \((-bC/g)=-1\). But \(g\mid b+C\) makes \(-bC\equiv b^2\bmod g\).

Both cases are impossible.

## O

Here the polynomials satisfy
\[
               CE=A+D,\qquad 4ADm=P+E,\qquad
                        4ADCm=PC+A+D .
\]
The same largest-real-zero argument shows all are positive on the real axis: the second equation excludes a zero of \(A,D,m\), and the first then excludes a zero of \(C,E\).

If \(A,D\) are constants, so are \(C,E\); then \(-E\equiv n_j\bmod4AD\) forces \((-AD/E)=-1\), yet \(-AD\equiv A^2\bmod E\).

Otherwise write \(a,b,c,h\) for the degrees of \(A,D,C,m\) with \(a\ge b,\ a>0\). If \(b=c=h=0\), set \(f=4DCm-1\). This is a positive constant, \(fA=n_j C+D\), and \(-f\equiv1\bmod4DC\). Thus \((-DC/f)=-1\), whereas \(-DC\equiv C^2 n_j\bmod f\) is a square at this fixed modulus.

In the remaining case \(b+c+h>0\), comparison of degrees yields
\[
                          a+b+c+h=\max(2+c,a)>a.
\]
Thus \(a+b+h=2\). Evenness gives \(a=2,b=h=0\), so \(c>0\); since \(C\mid A+D\), this requires \(c=2\) and \(E\) constant. Now \(-E\equiv n_j\bmod4m\) gives \((-m/E)=-1\). But \(E\mid A+D\) and \(4ADm=n_j+E\) imply \(n_j\equiv-4D^2m\bmod E\). Since \(n_j\) is a unit square modulo fixed odd \(E\), \(-m\) is a square there. This final contradiction proves the statement.
