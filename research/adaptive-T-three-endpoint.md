# A cubic-root T constraint: a gap of 32 binary orders

16 December 2026. **Restricted partial result.** This note treats one degree pattern, not all cubic-root formulas or all Egyptian triples. The proof uses a finite modular computation in the companion **adaptive-T-three-endpoint-code.md** and the local-sign argument in **pointwise-T-local-sign.md**. No claim of priority.

Let \(B=2^v,\ v\ge1,\ Y=B^{j!/3}\), and \(P(X)=1+15X^3\). Consider rational polynomials in the T template,
\[
 F b=P C+A,\qquad 4ACm=P+F,\qquad
 A>0\text{ constant},\quad\deg C=1,\quad\deg b=\deg m=2,
\]
with positive integral values at \(X=Y\) for infinitely many j. The same argument applies to their fixed rational-function analogues: integer values infinitely often on this unbounded integer sequence force each to be polynomial by long division. Set
\[
 \alpha=b/A,\qquad \beta=C/A,\qquad
 \gamma=4A^2m,\qquad g=\alpha+\beta,\qquad F'=\gamma\alpha-P.
\]
Primes on F here are labels, **not derivatives**. Then
\[
 \alpha\beta\gamma=1+Pg,\quad F=\gamma\beta-P,\quad
 F\alpha=1+P\beta,\quad F'\beta=1+P\alpha,\quad FF'=P^2+\gamma .
\]
In particular \(\deg F=2\). All these polynomials are positive at every real \(X\ge0\): otherwise take the largest such zero among \(\alpha,\beta,\gamma\). At that point all three are nonnegative, contradicting the first identity. The other identities give positivity of F and \(F'\).

Write \(\nu\) for the minimum coefficient valuation at 2. Then the necessary conditions are
\[
 \boxed{
 \quad t=-\nu(g)\ge33,\qquad
 \nu(\alpha)=\nu(\beta)=-t,\quad \nu(\gamma)=t ,
 \quad}
\]
\[
 2^t\alpha\equiv X^2+X,\qquad
 2^t\beta\equiv X,\qquad 2^{-t}\gamma\equiv X^2+X+1\pmod2.
\]
This is **not** a bound on j, and orders \(t\ge33\) remain open.

## 1. The binary filter

At 2, \(Y\to0\), and at every odd prime \(Y\to1\); hence the original template values are integral at these respective endpoints. Also \(F'=4Abm-P\) is integral there. At zero \(g(0)=4b(0)C(0)m(0)-1\equiv-1\bmod4\). The local-sign lemma gives
\[
 [-\alpha(1),-\beta(1)]_2=[-g(1),-\gamma(1)]_2=-1 .
\]
Indeed \(P(1)=16\) and the second equality follows from \([x,y]=[x+y,-xy]\) and \([-g(1),1+16g(1)]=1\).

Here are full conventions for reproducing the filter; the argument parallels **adaptive-T-four-frontier.md**. Order the pair \(\alpha,\beta\) as \(A_1,A_2\) with \(\nu(A_1)\le\nu(A_2)\). Put \(r=\nu(g)-\nu(A_1),\ e=\nu(A_2)-\nu(A_1)\). Then \(t,r,e\ge0,\ re=0\), and there are primitive 2-integral quadratics (allowing smaller degree)
\[
 A_1=2^{-t-r}U,\quad A_2=2^{-t-r+e}V,\quad
 \gamma=2^{t+2r-e}W,\qquad g=2^{-t}G.
\]
In fact \(\nu\) adds under multiplication by the integral-domain property of the reduced polynomial ring; \(PG+2^t\) is primitive even at \(t=0\) by its positive degree after reduction. Thus
\[
 U+2^e V=2^r G,\quad UVW=PG+2^t,\quad
 G_0\equiv-2^t\bmod 2^{t+2}.
\]
Subscript zero denotes constant terms. With \(h=v_2(A)\ge0\), integrality at zero yields
\[
 h\ge t+r-v_2(U_0),\quad h\ge t+r-e-v_2(V_0),\quad
 v_2(W_0)\ge 2+2h-t-2r+e .
\]
Three lower bounds on \(v_2(W_0)\) follow by substitution; averaging the one from \(h\ge0\) with the one from \(V_0\) also gives \(2-r-v_2(V_0)\).

The checker calls e by the name d. It enumerates coefficient residues modulo 128, requiring the quadratic coefficient of the linear factor to vanish. Each parameter \(t,r,e\ge7\) is represented by 7 or 8 according to parity. This preserves the power-of-two residues and sign parities, while a lower-bound test is discarded if a larger unknown parameter could weaken it. A valuation or sign requiring more bits than currently available is not used. For \(e>0\), take \(G,V,W\) freely and eliminate U; otherwise take \(G,U,W\) and eliminate V. The nine initial bits and their linearized lifts are exhaustive: adding \(2^k E\) changes a polynomial residual modulo \(2^{k+1}\) by \(2^k\) times its differential modulo 2. Each of the 512 lift vectors is assigned to its differential class once per starting bit pattern.

The surviving rows, listing \(U,V,W,G\bmod2\) in order, are exactly:

* \(r=e=0,\ t\ge2\): \(X^2+X,\ X,\ X^2+X+1,\ X^2\), or interchanging U,V and the indicated linear role.
* \(t=r=0,\ e\) odd \(\ge5\): U linear, \(1,X,X^2,1\); or for \(e\ge7\), U linear, \(1,X^2,X,1\); or for \(e\ge7\), V linear, \(1,X,X^2,1\).

All three possibilities in the second bullet are spurious. Indeed \(v_2(W_0)\ge2+e\), hence \(U_0\equiv-1\bmod8\) from \(U_0V_0W_0=G_0+1\). If U is linear and \(V\equiv X\), the top coefficient of \(UVW=PG+1\) gives \(U_1 W_2=15\cdot2^e\), since \(V_2\ne0\). Thus \(-U(1)\equiv1\bmod8\), impossible by the sign. For the other two cases use
\[
                     U(VW-P)=1+2^e P V .
\]
If the degree n of \(PV\) is preserved modulo 2, every root of the right side has valuation \(-e/n\) in an algebraic closure at 2. This follows because at a negative valuation the leading monomial strictly dominates all other monomials of \(PV\), and a nonnegative valuation is impossible. In the U-linear case \(n=5\), so \(v_2(U_1)=e/5\) must be integral and hence at least 3, again impossible by the sign. In the V-linear case \(n=4\) and the product of the two roots of U gives \(v_2(U_2)=e/2\), impossible for odd e.

## 2. Positive integral endpoints

We now keep only the first bullet and write \(N=2^t,\ G=N g(1),\ M=\gamma(1)/N\), where G is **now a number**. These are positive odd integers G and M by the binary pattern and odd-prime endpoint integrality of \(g=4bCm-1\) and \(\gamma\). At 1, suppress evaluation and note
\[
 F\text{ odd},\quad F'\text{ even},\quad FF'=256+NM,\quad
 F+F'+32=GM .
\]
The parities follow by multiplying the primitive factors at 1 and subtracting 16. Both \(GF-N\) and \(GF'-N\) are positive: for example \(Fg-1=\beta(F+16)>0\). Eliminating M gives
\[
              (GF-N)(GF'-N)=(N+16G)^2 .
\]

Here is the complete enumeration for fixed t. Put \(R=\lfloor\sqrt N\rfloor\).

* For odd \(1\le G\le R\), enumerate the positive odd divisors \(GF-N\) of \((N+16G)^2\).
* For larger G, let \(f=\min(F,F'),\ f_*=\max(F,F')\). The product shows \(f\le16+2N/G<18+2R\). For each such f, put \(d=Gf-N>0\). Then \(d f_*=256G+N(f+32)\), so \(d\mid N(f+16)^2\) after multiplying by f. Enumerate its odd part among divisors of \((f+16)^2\). If \(f<N\), then \(v_2(d)=v_2(f)\) since G is odd; otherwise all powers of two dividing the bound are tried.

All retained pairs must have \(FF'-256>0\) of valuation exactly t, and the indicated parity. For \(2\le t\le32\) this leaves 3,688 pairs in total. The trial-division factorization has a built-in assertion that any residual factor lies below the square of the last trial prime.

## 3. Rational chart and prime witnesses

The following checks why the chart from **pointwise-T-O-three-frontier.md** applies here. Divide C and A by the leading coefficient of C to get \(X+y,A_0\), with \(y,A_0>0\). Since \(Fb=PC+A\), factor
\[
 P(X)(X+y)+A_0=15(X^2+sX+U)(X^2-dX+V),
\]
where the factors are monic versions of F and b, ordered so \(s\ge-d\). Here U,V are positive constants. The coefficients give
\[
 s-d=y,\quad U+V=sd,\quad sV-dU=1/15,
 \qquad
 U=\frac{15s^2d-1}{15(s+d)},\quad V=\frac{15sd^2+1}{15(s+d)}.
\]
Indeed \(sd>0,\ s-d>0,\ s\ge-d\) force \(s,d>0\), so no singular denominator is lost. Set
\[
 w=s+d,\quad D=15d^3-1,\quad S=15s^3+1,\quad T=15y^3-1 .
\]
Then \(A_0=SD/(15w^2)>0\); the two monics at \(-y\) are \(D/(15w), S/(15w)>0\). Since \(F(-y)=T\), this also forces \(T>0\). Write
\[
 R_1=15w(1+s)+15s^2d-1,\qquad
 R_2=15w(1-d)+15sd^2+1 .
\]
The two choices give
\[
 \beta=\frac{15w^2(1+y)}{SD},\qquad
 (F,\alpha)=
   \left(\frac{TR_1}D,\frac{R_2}{ST}\right)
 \quad\text{or}\quad
   \left(\frac{TR_2}S,\frac{R_1}{DT}\right)
\]
at 1. The latter is the former with \(s,d\) replaced by \(-d,-s\).

Take a prime \(p\equiv1\bmod3\) for which 15 is not a cube modulo p. Then S,D,T are units when their respective arguments are integral at p. If both endpoint values \(\alpha,\beta\) are p-units, **s and d must be p-integral**. Indeed use the first orientation, allowing the indicated sign swap. If both s,d have negative valuations, \(v_p(\beta)\ge -3\max(v_p(s),v_p(d))>0\). If only s is nonintegral, then \(v_p(R_2)\ge v_p(s)\), while \(v_p(ST)=6v_p(s)\), so \(\alpha\) has positive valuation. If only d is nonintegral, use \(v_p(R_2)\ge2v_p(d),\ v_p(ST)=3v_p(d)\) instead.

Therefore at every such p not dividing
\(FF'(F+16)(F'+16)(FF'-256)\),
the pair must occur in the table over \(\mathbb F_p^2\) of s,d, since
\[
 \alpha=(F'+16)/(FF'-256),\qquad
 \beta=(F+16)/(FF'-256).
\]
The table uses \(\alpha=(1+16\beta)/F,\ F'=(1+16\alpha)/\beta\) to recover the second coordinate. The checker conservatively skips every exceptional prime for the pair under consideration. Every one of the 3,688 pairs fails some necessary table membership, using primes no larger than 313. This proves the stated lower bound on t. No bound for unbounded t is inferred from the finite calculation.