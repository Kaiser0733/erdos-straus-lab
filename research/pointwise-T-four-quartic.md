# Fixed fourth-root T: the quartic b case

16 December 2026. **Method-limit result, not a nonexistence statement about Egyptian fractions.** This proves one row of **T-four-reduction.md**; it does not settle the adjacent all-quadratic row.

The local sign lemma is in **T-local-sign.md**. One finite residue table, specified at the end, is verified by **verify_T_four_quartic.py** using ordinary Python integer arithmetic. All other arguments below are algebraic; no search over a bounded range of polynomial coefficients is assumed.

## Statement

Let \(B>0\) be even with prime factors in \(\{2,3,5\}\), \(Y=B^{j!/4}\), \(P(T)=1+15T^4\). In the T template
\[
 Fb=PC+A,\qquad 4ACm=P+F
\]
with all five parameters positive integers on infinitely many Y, the following polynomial degrees are impossible:
\[
                  \deg A=0,\quad\deg b=4,\quad
                  \deg C=\deg m=\deg F=2.
\]
These degrees refer to a fixed rational-function entry, reduced to polynomials over \(\mathbb Q\) by integer-valuedness on the infinite subsequence as in **T-four-reduction.md**.

Put \(U=C/A,\ W=b/A,\ V=4A^2m\). Thus \(UV=P+F,\ FW=1+PU\). All parameters are positive on the real axis by the largest-real-zero argument in the reduction note. Use \(v=v_2\) for the 2-adic valuation, with \(v(0)=+\infty\). By integrality of the original parameters at the 2-adic endpoint 0,
\[
 v(V(0))\ \ge\ 2+2\max(0,-v(U(0))),\qquad F(0)\equiv-1\bmod4.       \tag{1}
\]
By **T-local-sign.md**, the necessary sign at the other endpoint is
\[
             [-U(1),-F(1)]_2=[-V(1),-F(1)]_2=-1.                  \tag{2}
\]
We will show that (1) forces sign \(+1\). Write \(a\sim b\) when a and b have the same 2-adic square class: equal valuation parity and identical unit parts modulo 8.

## 1. Quadratic normalization

Use lower-case \(b_0,c_0\) for coefficients, not the template parameter b. The cubic coefficients in \(UV=P+F\) cancel, so we may write
\[
 U=(T^2+sT+b_0)/M,\quad V=15M(T^2-sT+c_0),\quad F=f(T^2+gT+h)
\]
with positive rational \(M,b_0,c_0,f,h\); s and g may have either sign. Define
\[
 \begin{split}
 j_0&=2h-g^2,\quad t=15h^2,\quad L=15j_0^2,\quad
 \rho=15g j_0,\quad \sigma=1+15h(h-g^2),\\
 K&=(t-1)^2+L,\quad \omega=2(1-t)+L,\quad
 K'=K+L\omega=(t-1-L)^2+L.
 \end{split}
\]
Modulo \(T^2+gT+h\) we have \(P\equiv\rho T+\sigma\), with norm
\(\sigma^2-g\rho\sigma+h\rho^2=K>0\). The identities imply \(U\equiv-1/P,\ V\equiv-P^2\) in this quotient. Comparing remainders gives
\[
 \frac{s-g}{M}=\frac{\rho}{K},\qquad
 U(0)=\frac hM+\frac{g\rho-\sigma}{K},\qquad
 15M(s+g)=\rho\omega,\qquad
 V(0)=15Mh+K-\omega\sigma.                                         \tag{3}
\]

If \(g=0\), then \(s=0,\ K=(1+t)^2\); positivity would force \(h/M>1/(1+t)\) and \(15Mh>(1+t)^2\), implying \(t>1+t\). If \(j_0=0,\ g\ne0\), the first and third equations force \(s=g=-s\), impossible. Henceforth \(g j_0\ne0\). Put \(R=s/g\). Then
\[
 R^2=K'/K,\qquad M=\frac{(R-1)K}{15 j_0},\qquad
 R^2-1=L\omega/K.                                                 \tag{4}
\]
In particular \(R\ne0,1\). The identity \(R=-1\) would give \(\omega=0\). This cannot occur: \(\omega=2-30h^2+15j_0^2=0\) gives \(j_0^2-2h^2=-2/15\), whose 3-adic valuation is odd, whereas any nonzero left side has even 3-adic valuation since 2 is not a square modulo 3.

For the remaining proof abbreviate
\[
 x=v(g),\quad y=v(h),\quad z=v(j_0),\quad
 k=v(K),\quad w=v(\omega),\quad m_0=v(M).
\]
Recall that \(-F(1)=-F(0)(1+(1+g)/h)\).

## 2. Positive y, and easy exclusions

If \(y\ge0,\ x<0\), then \(z=2x\le-2\). The same argument works when \(y<0,\ z<2y\) (then \(z=2x\le2y-2\)). In either situation \(K/L\equiv K'/L^2\equiv1\bmod8\), by expanding the squares. Thus \(R^2\sim L\sim15\), impossible. If \(y\ge0,\ x=0\), then \(j_0\) is odd. For \(y>0\) one has \(k\ge3,\ v(K')=0\), so \(m_0=k/2>0\) and \(K-\omega\sigma\) is a unit; (3) gives \(v(V(0))=0\). For \(y=0\), \(K,\omega,\sigma\) are odd and \(K'\) even; then R is even, \(m_0=0\), and \(V(0)\) is odd again.

Now take \(y>0,\ x>0\). We have \(z\ge2,\ k=0,\ w=1\). Since \(v(R^2-1)=2z+1\), the valuation of \(R-1\) is either 1 or \(2z\), and \(m_0\) is \(1-z\) or z. The term \(K-\omega\sigma\) is odd, so (1) and (3) force \(m_0=-y,\ z=y+1,\ 2x>y+1\). Here \(K\equiv1,\ K-\omega\sigma\equiv-1\bmod4\). Thus
\[
  1\equiv 15Mh=(R-1)Kh/j_0\equiv-\frac1{1-g^2/(2h)}\pmod4 .
\]
This requires \(2x=y+2\), so y is even and \(y\ge2\). Consequently \(U(0)\equiv-1\bmod4\), \(U(1)=U(0)+(1+s)/M\equiv-1\bmod4\), and \(v(F(1))=-y\) is even. The explicit sign formula gives \(+1\), contradicting (2).

## 3. Negative y

Here \(z<2y\) was excluded above.

* If \(z=2y\), then \(x=y,\ k>4y,\ v(K')=8y,\ m_0=2y+k/2\). In (3) the term \(\omega\sigma\) has valuation \(7y\), strictly less than both \(k\) and \(m_0+y=3y+k/2>5y\), violating (1).
* If \(2y<z<y\), then \(k=4y,\ v(K')=4z,\ m_0=z+2y\). The term \(\omega\sigma\) now has valuation \(3z+y<z+3y<4y\), again violating (1).
* If \(z=y\), then \(2x=y\), so y is negative even. Put \(p=j_0/h=2-g^2/h\), an odd unit. As \(L=t p^2\), we have \(k=4y,\ v(K')>4y\), hence \(v(R)>0\) and \(m_0=3y\).
* If \(z>y\), then \(k=4y,\ w=1+2y,\ v(\sigma)=2y\). Thus \(v(R^2-1)=2(z-y)+1\), so \(m_0=1+4y-z\) or \(z+2y\). Since \(v(K-\omega\sigma)=4y\), (1) requires \(m_0=3y\); this forces \(z=y+1,\ 2x>y+1,\ v(R-1)=1\).

In both remaining cases (3) gives \(v(U(0))\ge-2y>0\); hence \(-F(0)=1-U(0)V(0)\sim1\). For \(z=y,\ y\le-6\) or \(z>y,\ y\le-3\), one has \(v((1+g)/h)\ge3\), whence \(-F(1)\sim1\), contradicting (2).

### Small negative valuations

Here is an explicit check of all remaining small valuations, avoiding a floating-point square-root choice. In both remaining cases set
\[
 p=j_0/h,\quad u=1/t,\quad Z=1+(p^2-2)u+u^2,\quad
 Z'=(1-p^2-u)^2+p^2u,
\]
\[
 H=p(p^2-2+2u)(p-1+u)-Z(p-1),\qquad J=ZZ'-H^2 .
\]
Then \(K=t^2Z,\ K'=t^2 Z'\), and (3)–(4) give
\[
 V(0)=t^2(ZR-H)/p,\qquad
 U(0)=\frac{1+p-p^2-u+p/(R-1)}{t Z}.
\]
Thus \(v(ZR-H)\ge2-4y+v(p)\). The factors \(ZR\pm H\) are integral at 2, and their product is J. Three expansions used below follow directly:
\[
 J(p,0)=-p(p-2)(p^2-1)^3,\quad J(2,u)=-8u(u+1)^3,\quad
 [u]J=-p(5p^5-10p^4-8p^3+18p^2+2p-8).
\]
Here \([u]J\) means the coefficient of the first power of u.

* For \(z=y,\ y=-2,-4\), p is odd and \(v(u)=4,8\) respectively. The constant term of J has valuation at least 9 and its linear coefficient is odd. Hence \(v(J)=-2y<2-4y\), impossible.
* For \(z>y,\ y=-1\), one has \(v(p)=1,\ v(p-2)=2x+1\ge3,\ v(u)=2\). Since
  \(J(p,u)-J(p,0)-J(2,u)\) is divisible by \((p-2)u\) as a polynomial, the two displayed specializations give \(v(J)=4\) if \(v(p-2)=3\), and 5 otherwise. Both are below 7, impossible.
* For \(z>y,\ y=-2\), we have \(x\ge0\). If \(x=0\), then \(v((1+g)/h)\ge3\) and \(-F(1)\sim1\). Otherwise \(p\equiv2,\ u\equiv0\bmod16\), so \(Z\equiv1,\ H\equiv3\bmod16\), and \(R\equiv3\bmod16\). The formula for \(U(0)\) gives \(v(U(0))\ge7\) because the numerator is zero modulo 8. Thus \(v(U(1))=6\) from \(m_0=-6,\ v(s)\ge1\). Also \(-F(1)\equiv1\bmod4\). The sign in (2) is therefore \(+1\).

This completes negative y.

## 4. Unit h

We have \(y=0,\ x\ge1,\ z=1\). Write
\[
 \delta=1+t,\quad d=15g^2(4h-g^2),\quad
 K=\delta^2-d,\quad \omega=2\delta-d,\quad
 a=v(\delta)\ge3,\quad k\ge5,\quad w\ge4.
\]
Indeed \(v(d)\ge5\) when \(x=1\), and \(v(d)=2x+2\) when \(x\ge2\). Also \(v(\sigma),v(g\rho-\sigma)\ge2\), since \(\sigma=\delta-15hg^2\). Put \(n=v(R-1)\), so \(m_0=k+n-1\).

### 4a. \(n\ge1\)

Here R is odd, so \(v(R^2-1)\ge3\) and \(w>k\). Thus \(k=v(K-\omega)=a+1\), \(v(d)=k\), and \(m_0\ge k\). Equation (3) gives \(v(U(0))=-m_0\), so (1) requires \(v(V(0))\ge2m_0+2\). The terms in \(V(0)\) force \(m_0=k,\ n=1\), and
\[
                    15Mh\sim-K,\qquad K\sim-d .
\]
For the first equivalence \(v(\omega\sigma)\ge k+3\); for the second \(2a\ge k+3\). Now \(v(s+g)=x+v(R+1)\ge3\). Put \(D=g^2-4h\). We obtain
\[
 -V(1)\sim K(1+g)/h\sim-D(1+g)/h,\qquad
 -F(1)\sim 1+(1+g)/h .
\]
Indeed \(V(1)=V(0)+15M(1-s)\), \(K\sim15g^2D\), \(15\sim-1\), and \(-F(0)\sim1\) by (1). The symbol of D with the second entry is \(+1\): use
\[
 4(1+g+h)=(2+g)^2-D,\qquad 4h=g^2-D
\]
and the identity \([D,z^2-D]_2=1\). The symbol of \(-(1+g)/h\) with the same entry is \(+1\) by \([z,1-z]_2=1\). This contradicts (2).

### 4b. \(n=0\)

Then R is even, \(w=k-2,\ m_0=k-1\). Equation (3) gives \(v(U(0))=-m_0,\ v(V(0))=m_0\), contrary to (1).

### 4c. \(n<0\)

Set \(r=-n>0\). Then \(v(R)=-r,\ m_0=k-r-1\), and
\[
 w=k-2r-2<k,\qquad w=a+1,\qquad k=a+2r+3 .
\]
In particular \(a\ne2x\), for equality would give \(x\ge2,\ v(d)=2x+2<2a\) and \(k=a+2\), impossible. Hence
\[
 e=v(\sigma)=v(g\rho-\sigma)=\min(a,2x).
\]
If \(e>r+1\), (3) gives \(v(U(0))=-m_0,\ v(V(0))=m_0\), impossible. If \(e<r+1\), (3) gives \(v(U(0))=e-k<-m_0,\ v(V(0))=w+e<m_0\), also impossible. Therefore \(e=r+1\).

* If \(e=a<2x\), then \(x\ge2,\ k=3a+1>2a\), so \(v(d)=2a=2x+2\) and \(r=x,\ m_0=2x+3\).
* If \(e=2x<a\), then \(r=2x-1,\ k=a+4x+1\). For \(x\ge2\) this contradicts \(v(d)=2x+2<2a\), which would give \(k=2x+2\). Thus \(x=r=1,\ m_0=a+3\ge6\).

In either case s is odd, and \(b_0=M U(0),\ c_0=V(0)/(15M)\) are 2-integral by (3) and \(e=r+1\). Comparing coefficients yields
\[
 D_0=b_0+c_0-s^2=f/15,\qquad
 g=s(c_0-b_0)/D_0,\qquad h=(b_0c_0-1/15)/D_0 .
\]
Here \(D_0\) is odd because \(F(0)=fh\) is odd. Thus \(b_0,c_0\) have identical parity and \(v(c_0-b_0)=x\). The endpoint bound (1) implies \(2v(b_0)+v(c_0)\ge m_0+2\), so they must both be even. If \(x\ge2\) both are multiples of 4, since both of valuation 1 is impossible. If \(x=1\), either \(v(b_0)=1,\ v(c_0)\ge6\) or \(v(c_0)=1,\ v(b_0)\ge4\).

## 5. Finite residue check for 4c

The coefficient of T in the remainder of \(P(T)(T^2+sT+b_0)\) modulo \(T^2+gT+h\) vanishes:
\[
                  (s-g)\sigma+\rho(b_0-h-g(s-g))=0.                \tag{5}
\]
Consequently \(\omega=\rho(g+2(h-b_0)/(s-g))\), and (3) gives
\[
 M=15g^2 j_0^2\,\frac{j_0+gs-2b_0}{s^2-g^2}.
\]
Define \(Z_0=15(j_0+gs-2b_0)(s^2-g^2)\). Then \(M\sim Z_0\) and \(v(M)=2x+2+v(Z_0)\), since \(s^2-g^2\) is odd. Thus \(v(Z_0)=1\) when \(x\ge2\) and \(v(Z_0)\ge2\) when \(x=1\).

Run **verify_T_four_quartic.py** with ordinary Python 3 (assertions enabled). It enumerates residue triples \(s,b_0,c_0\bmod128\) allowed by the parity restrictions above and (5), computing g,h by the displayed unit-denominator formulas. Put
\[
 X=1+s+b_0,\qquad Y'=1-s+c_0,\qquad F_1=15XY'-16.
\]
Here \(U(1)=X/M,\ V(1)=15MY',\ F(1)=F_1\). The two cases in the verifier are:

1. **small, \(x=1\)**. In 1,600 rows \(-F_1\) is a square: \(F_1\equiv112\bmod128\) or \(28\bmod32\). The other 960 have \(v(Z_0)=2\) or 3, \(v(X)=1,\ v(F_1)=2\); the program computes the sign of \(-X Z_0\) with \(-F_1\) by the explicit formula. This equals the required sign because \(M\sim Z_0\).
2. **large, \(x\ge2\)**. Use \(-X Z_0\) if \(v(X)=1\), and \(-15Y'Z_0\) otherwise; the verifier checks \(v(Y')=1\) in the latter case. Both selected arguments have even valuation. In 5,120 rows that argument is a square, and in the remaining 3,072 \(v(F_1)<5\), allowing direct evaluation of the sign.

Every computed sign is \(+1\). These are exhaustive **residue** classes, not sampled rational coefficients: in each calculation the argument's needed odd part modulo 8 follows from a known valuation at most 4, using the values modulo 128. In the two square shortcuts the omitted argument needs no precision at all. Thus no lift of any row can meet (2).

This completes the quartic-b exclusion.
