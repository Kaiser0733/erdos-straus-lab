# The exceptional 3-adic branch of the all-quadratic T calculation

16 December 2026. **Partial, not an exclusion.** The ordinary proof in *adaptive-T-four-denominators.md* applies to bases supported on 2, and more generally whenever \(F(1),F'(1),\gamma(1)\) are integral at all odd primes. For \(B=2^u3^v\) with \(u,v>0\), the applicable 3-adic endpoint is **0**, not 1. This note classifies the possible pole at 1; no step transfers integrality there by assumption.

## Definitions

Use *adaptive-T-four-frontier.md* and its residual all-quadratic T row. Thus
\[
 P=1+15T^4,\quad \alpha=\lambda B_1,\quad\beta=\mu B_2,\quad
 B_i=T^2-r_iT+s_i,\quad \gamma=4A^2m,\quad g=\alpha+\beta,
\]
\[
 \alpha\beta\gamma=Pg+1,\qquad F=\gamma\beta-P,\quad F'=\gamma\alpha-P.
\]
Here \(A>0\) is the fixed integral parameter, and \(\alpha,\beta,\gamma\) are positive quadratics on the real axis. We allow interchanging the labels 1 and 2, so \(d=r_1-r_2\) may be signed. Only its absolute value enters estimates. Use
\[
 H_i=r_i(r_i^2-2s_i),\quad J_i=r_i^4-3r_i^2s_i+s_i^2,\quad
 \eta=(s_1-s_2)/d,\quad x_i=r_i-\eta,\quad c=B_i(\eta),\quad u=x_1+x_2 .
\]
The identities established in the frontier note are
\[
 J_i+1/15=\eta H_i,\quad
 c r_i^2=(x_i^2-c)^2+1/15,\quad
 \lambda=-1/(15dc H_2),\qquad \mu=1/(15dc H_1).
\]
Write \(v=v_3\), using \(v(0)=+\infty\), and \(\nu\) for the minimum valuation of polynomial coefficients. For the integer surface coordinates use
\[
 u=2a/L,\quad d=2b/L,\quad c=4C/L^2,\qquad L>0,\quad \gcd(a,b,L)=1,
\]
\[
 CL^4=15(a^2-C)Z,\quad
 Z=(a^2+b^2-4C)^2-4Cb^2,\quad D=|a^2-C|/\gcd(a^2,C).
\]
The integrality of C follows as in the denominator note, independent of the choice of 3-adic endpoint.

## 1. Gauss valuation reduction

The valuation \(\nu(g)\) is nonnegative and the coefficients of positive degree of g are divisible by 3. To see this, give T weight \(-1/4\), so \(P\) has two terms of equal minimal weight 0. In each nonzero quadratic the minimal-weight monomial is unique, since the three degrees have distinct fractional weights modulo 1. A product of such quadratics also has a unique lowest-weight monomial. If the minimum weight of g were negative, \(Pg+1\) would instead have two distinct lowest-weight terms. This proves the claim.

Consequently \(\nu(Pg+1)=0\) unless \(g\equiv-1\bmod3\) coefficientwise, when it equals 1 (look at the fourth-degree term). If either \(\nu(\alpha)\) or \(\nu(\beta)\) is negative, then both are equal and negative since g is integral, and \(\nu(\gamma)\ge-2\nu(\alpha)\). Thus \(\gamma,F,F'\) are integral polynomials at 3. Otherwise both \(\alpha,\beta\) are integral polynomials at 3. If \(\gamma\) is also integral there, we have the ordinary case.

Only \(\nu(\gamma)<0\) can remain. At least one of \(\alpha,\beta\) has strictly positive valuation; choose it to be \(\beta\). If \(g\not\equiv-1\bmod3\), the reduction of \(Pg+1\) is a nonzero constant. Normalizing the three factors by their Gauss powers would then force \(\gamma\) to have constant normalized reduction, contradicting integrality of \(\gamma(0)\). Hence \(g\equiv-1,\ \alpha\equiv-1\bmod3\). The reduction of \((Pg+1)/3\) has degree four, so both \(\beta,\gamma\) retain degree two after normalization. We therefore have
\[
 \nu(\alpha)=0,\qquad \nu(\beta)=v(\mu)=B_0\ge2,\qquad
 \nu(\gamma)=1-B_0 .
\]
In particular \(r_2,s_2\) are integral at 3, and \(k=v(\lambda)=-v(s_1)\ge1,\ \rho=v(r_1)\ge1-k\).

## 2. Denominator relations

First \(2\rho\ge-k\). Otherwise \(\rho<0,\ v(d)=\rho\), and \(\eta=(J_1+1/15)/H_1\) has valuation \(\rho\), conflicting with \(-k-\rho\) from \(\eta=(s_1-s_2)/d\). Thus \(v(J_1)=-2k\), including the tie \(2\rho=-k\): the middle term vanishes after normalized reduction, and the two remaining unit squares do not sum to zero modulo 3.

In the tie case \(v(d)=\rho\) immediately, so the two formulas for \(\eta\) give \(v(H_1)=\rho-k\). In the strict case \(v(H_1)=\rho-k\) directly, giving \(v(d)=\rho\). In both cases, put \(l_0=k+\rho>0\). Then \(v(\eta)=-l_0,\ v(c)=-2l_0\) from \(c=B_2(\eta)\), and
\[
 B_0=3k-1,\qquad v(H_2)=l_0-1.
\]
Also \(l=v(L)=l_0\): in the strict case \(\eta\) dominates the other terms of u, while in the tie \(v(d)=-l_0\) and no term in u has smaller valuation. Thus \(v(C)=0,\ e=v(b)=k+2\rho\). In fact \(v(a)=0\) too: in the tie \(s_1/r_1^2\equiv1\bmod3\) by \(v(H_1)=\rho-k\), hence \(\eta/r_1\equiv1\) and \(u/r_1\equiv-1\bmod3\).

Write \(n=v(r_2)\). From the definitions,
\[
 \frac{r_2}{r_1}=
 \frac{(r_1^2-s_1)(r_1^2-3s_1)+s_2(r_1^2-2s_1)+1/15}{J_1+1/15}.
\]
If \(k=1\), the numerator has valuation at least \(-1\), forcing \(n\ge\rho+1\). This contradicts \(v(H_2)=l-1=\rho\). Thus \(k\ge2\). If \(e\ge2\), the same quotient has valuation **exactly** 1: the first term in its numerator has valuation \(1-2k\), strictly below the other two. Hence \(n=\rho+1\) in that case.

The constant coefficient from the Laurent expansion
\(\gamma=P(1/\alpha+1/\beta)+1/(\alpha\beta)\) at infinity is
\[
 \gamma(0)=15\big((r_1^2-s_1)/\lambda+(r_2^2-s_2)/\mu\big).
\]
As \(\gamma(0)\) is integral at 3, multiplying by \(\mu/15\) gives \(v(r_2^2-s_2)\ge k-1\). We must have \(2n<k-1\): otherwise \(v(H_2)\ge n+k-1\), so \(n\le\rho\), impossible both for \(e\ge2\) and for \(e\le1\) (where \(\rho<0\)). Therefore \(v(H_2)=3n\), i.e. \(l=3n+1\).

## 3. Table

All remaining branches have the following necessary valuations (not sufficiency):
\[
\begin{array}{c|c|c|c|c}
 & k & l & e & v(D)\\\hline
 e=0,\ n\ge0&6n+2&3n+1&0&8n+2\\
 e=1,\ n\ge1&6n+1&3n+1&1&4n\\
 e\ge2,\ n\ge1&2n+2&3n+1&4n&1
\end{array}
\]
The first three columns follow immediately from \(l=k+\rho,\ e=k+2\rho,\ l=3n+1\) and the additional identity \(n=\rho+1\) for \(e\ge2\).

For the last column use \(R_i=Lr_i,\ S_i=L^2s_i,\ E=L\eta,\ K=4C,\ Q_i=(R_i-E)^2-K,\ J=L^4/15\). Then
\[
 Q_i^2=K R_i^2-J,\qquad 2 Z=Q_1Q_2+K R_1R_2-J
\]
by substitution. We have \(v(R_1)=e,\ v(R_2)=l+n,\ v(E)=0,\ v(S_2)=2(l+n)\), and \(K=E^2-E R_2+S_2\). Hence \(Q_2/R_2\equiv-E\bmod3\).

* When \(e=0\), \(E/R_1\equiv1\bmod3\) as above, so \(Q_1/R_1\equiv-E\) too. It follows that \(v(Z)=l+n\).
* When \(e=1\), we instead have \(Q_1/R_1\equiv-2E\equiv E\bmod3\). Then \(v(Q_1Q_2-K R_1R_2)=1+l+n\). The identity
\[
 (Q_1Q_2+K R_1R_2)(Q_1Q_2-K R_1R_2)
    =J\big(J-K(R_1^2+R_2^2)\big)
\]
gives \(v(Q_1Q_2+K R_1R_2)=3l-n<4l-1\), hence \(v(Z)=3l-n\).
* When \(e\ge2\), the expression
\(4(a^2-C)=(R_1+R_2-2E)^2-K\)
has valuation 1 from its leading \(3E^2\) term.

The first two values of \(v(D)\) now follow from \(v(D)=4l-1-v(Z)\).

## 4. A real sign restriction

One also has
\[
      a^2<C\quad(e=0,1),\qquad a^2>C\quad(e\ge2).
\]
Here are details, since the sign cannot simply be assumed by reflecting the variables. Put \(C_0=C/\gcd(a^2,C)\). It is odd and \(a^2/\gcd(a^2,C)\) is a multiple of 4 by the 2-adic frontier conditions. We know \(3\nmid C_0\).

For any prime \(q\equiv3\bmod4,\ q\ne3\), now write \(v_q\) for its valuation. If \(q\mid C_0\), then \(v_q(C)>2v_q(a)\). The denominator proof shows \(q\nmid L\) whenever \(q\mid C\): it uses only integrality at 1 at this q. Since \(-1\) is not a square modulo q, \(v_q(Z)=4\min(v_q(a),v_q(b))\). Equation (2) of the denominator note gives \(v_q(C_0)=v_q(Z)\), an even number.

For D, every such prime q dividing D divides L, and \(q\nmid C\). If \(q\mid b\), then \(Z\equiv9a^4\not\equiv0\bmod q\), so \(v_q(D)=4v_q(L)\). Otherwise the first case of the denominator note applies, with a refinement. Put \(l_q=v_q(L)\). One of the two quadratics, say \(\alpha\), has Gauss valuation \(6l_q\); \(\beta\) has constant normalized reduction, is a q-unit there, and \(\beta(1)\equiv-1/16\). Since \(F\alpha=1+P\beta\), the normalized product reduces to a nonzero scalar times \(T^4-1\). The normalized reduction of F is proportional to that of \(\gamma\), since \(F=\gamma\beta-P\) and \(\nu_q(F)=-6l_q\). It vanishes at 1 by endpoint integrality. Since both factors are quadratic after normalization and \(T^2+1\) is irreducible over this residue field, the normalized reduction of \(\alpha\) must be a scalar multiple of \(T^2+1\).

Use the scaled coordinates of §3, interchanging labels here if necessary so \(\alpha\) has root data \(R_1,S_1\). Thus \(v_q(R_1)>l_q,\ v_q(S_1)=2l_q\). In particular \(E\) is a q-unit from \(K=E^2-E R_1+S_1\). Also \(R_2\) is a q-unit by \(q\nmid b\). Then \(S_2=K+E(R_2-E)\equiv E R_2\) is a unit. The expression for \(\beta\) in (4) of the denominator note gives \(v_q(R_1(R_1^2-2S_1))=4l_q\), hence \(v_q(R_1)=2l_q\). The product identity from §3 shows
\[
 v_q\!\left((Q_1Q_2+K R_1R_2)(Q_1Q_2-K R_1R_2)\right)=4l_q,
\]
since \(K,R_2\) are units. Each factor has valuation at least \(2l_q\) by \(Q_i^2=K R_i^2-J\), so both have valuation exactly \(2l_q\). Hence \(v_q(Z)=2l_q\) and \(v_q(D)=2l_q\), as required.

We have proved \(C_0\equiv1\bmod4\) and \(D\equiv(-1)^{v_3(D)}\bmod4\). Since \((a^2-C)/\gcd(a^2,C)\equiv-1\bmod4\), the table now gives the signs claimed.

## 5. Remaining arithmetic gap

Put \(N=2^t,\ G=Ng(1),\ W=G+N/16,\ Q=3^k\), and let \(A'\) be the prime-to-6 part of A. The Gauss argument above gives integrality of G and W also at 3. The following are positive integers:
\[
 X=N A'\alpha(1),\qquad Y=3N A'\beta(1)/Q^3,\qquad
 Z'=\frac{Q^3\gamma(1)}{72N(A')^2}.
\]
Indeed \(v_3(\mu)=3k-1\), \(v_3(\gamma(1))\ge2-3k\); use the 2-adic frontier and ordinary endpoint integrality elsewhere. Directly,
\[
 3XYZ'=2W,\qquad X+(Q^3/3)Y=G A'.
\]
These are extra constraints, **not** a contradiction. In particular \(F'(1)\) may have denominator as large as \(Q^3/9\), so the ordinary positive-integer lower bound for \(\min(\alpha(1),\beta(1))\) is not available. The same issue prevents silently using the ordinary q=3 bound for \(L^4/b^2\): here its 3-part is \(3^{4l-2e}=Q^2\). Establishing an exclusion or a genuine positive example in this branch remains open in these notes.
