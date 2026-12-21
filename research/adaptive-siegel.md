# From perfect powers to algebraic-menu obstructions

December 16, 2026. **Candidate proof, not independently refereed. No priority claim.** The three elementary constructions for 5, 455 and the Proth family, and the elementary positive-quadratic obstruction, do not depend on this note. This adds a stronger lower bound by using Siegel's theorem on integral points.

## What is (and is not) a finite algebraic menu?

Fix finitely many nonzero polynomials \(F_i(N,Y)\) with arbitrary complex coefficients. A denominator at input N may be any positive integer Y satisfying one of these equations. The choice of equation, root, even the combination of three roots from unrelated equations, can vary arbitrarily with N. The menu succeeds if such a triple gives \(4/N=\sum_i1/Y_i\). Ignore finitely many inputs on which some specialized polynomial vanishes identically. Ordinary algebraic-function formulas, wherever defined, are included. A formula that permits a fresh parameter, such as an unbounded root index, is not a fixed algebraic formula. A method using the factors of N or solving a new polynomial with coefficients chosen afresh at every N is also not ruled out.

Factor over \(\mathbb C\), dropping factors of degree zero in Y, which affect at most finitely many inputs. Use the **largest degree in Y of an irreducible factor** as menu degree. Denominator distinctness is not needed in the negative results. In positive results the three denominators are distinct.

### Main conclusions

1. The least menu degree for **all** \(N=24\cdot5^m+1\) is 3. The same holds for **all** \(N=24\cdot455^m+1\), and separately for every fixed base H in the Proth cubic note, in particular **all** \(N=3\cdot2^m+1\), with \(m\ge1\). Here the first denominator is completely free. No finite combination of non-nested square roots of arbitrary rational functions of N suffices either.
2. The same 455 sequence sharply separates **a prescribed first denominator** from an unrestricted triple: on \(m=15j!\), **no** fixed finite algebraic menu of any degree can give a triple containing \((N+23)/4\) infinitely often. Yet a genuinely adaptive construction gives this prescribed denominator on every one of these inputs. The conclusion holds also for B=5 in place of 455.
3. Even **with the first denominator free**, there is an explicit, pointwise solved sequence \(N_j\equiv1\bmod840\) for which **every** fixed finite algebraic menu of any degree succeeds at only finitely many indices:
\[
 u=15j!,\qquad B_j=2^u(2^u-1),\qquad N_j=24B_j^u+1,\qquad j\ge4.
\]
Here the base varies. This is a separate conclusion, not an unrestricted-degree obstruction on the fixed 455 sequence.

No assertion about infinitely many prime values is made. These are statements about the formulas, not lower bounds on the running time of general algorithms, and not a proof of the full Erdős–Straus conjecture.

## 1. Geometric reduction on arbitrarily divisible powers

**Proposition.** Let \(x_j\) be positive integers tending to infinity such that for **every fixed** positive h, all sufficiently late \(x_j\) are perfect h-th powers. Suppose an irreducible
\(G(X,Y)\in\mathbb C[X,Y]\) of degree \(d\ge1\) in Y has an integer solution \(G(x_j,y_j)=0\) at infinitely many indices. Then after restricting to an infinite subsequence of these solutions,
\[
 y_j=A(x_j^{1/d}),\qquad A\in\mathbb Q[T],
\]
where the root is positive. In fact the function field over \(\mathbb C(X)\) is cyclic of degree d. For finitely many equations one can do this simultaneously for three chosen denominators by passing to subsequences.

**Coefficient descent.** The curve can be defined over \(\mathbb Q\) up to scalar. Take a basis over \(\mathbb Q\) of the finite-dimensional rational span of the complex coefficients of G, and express G in this basis. Each rational-coefficient component polynomial vanishes at the same infinite set of rational points. Each nonzero component is divisible by G, since otherwise Bézout's theorem would give only finitely many common points. Its total degree is at most that of G, so it is a scalar multiple. Use any nonzero component as defining equation.

**Prime cover.** Choose one prime \(\ell>\max(d,2)\) and discard the finitely many exceptional indices for the perfect \(\ell\)-th power condition. Then
\[
 G(Z^\ell,Y)=0
\]
has infinitely many ordinary integral points with \(Z=x_j^{1/\ell},\,Y=y_j\). This curve is geometrically irreducible. In fact put \(F=\mathbb C(X)\), \(K=F(Y)\) on G and \(E=F(Z)\), \(Z^\ell=X\), in a common algebraic closure. Then \([K:F]=d,\ [E:F]=\ell\). The degree of KE over F is divisible by each of d and \(\ell\) by the tower law, and at most their product. Thus \([KE:E]=d\); the polynomial is irreducible over \(\mathbb C(Z)\). The coefficients still have gcd one in \(\mathbb C[Z]\), since a common root would give a common root of the coefficients of G after raising it to \(\ell\). This gives irreducibility as a polynomial too.

**Geometric input.** We use the classical theorem of Siegel as stated by Alvanos, Bilu and Poulakis, [Characterizing algebraic curves with infinitely many integral points, §1, pp. 1–2](https://arxiv.org/pdf/0907.2097). Applied over \(\mathbb Q\) with just the archimedean place, it implies that the smooth projective model of this integral-points curve has genus zero, and the union of the geometric pole sets of the affine coordinates Z,Y contains at most two points. This counts places on the normalization, not just points of a possibly singular plane compactification. No bound or effectivity is required. In this prime-cover proof both Z and Y are integers, and no fixed prime support of the \(x_j\) is assumed.

Over \(\mathbb C\) this smooth model is a projective line. The function Z has degree d, so both its zero set and its pole set are nonempty and each has at most d points. The curve has an automorphism of order \(\ell\),
\((Z,Y)\mapsto(\zeta_\ell Z,Y)\),
where \(\zeta_\ell\) is a primitive \(\ell\)-th root of unity. This induces an automorphism on the smooth model. Each of the two sets just mentioned is invariant, so all its points are fixed: orbits can have size only 1 or \(\ell\). A nonidentity finite-order Möbius transformation in characteristic zero has exactly two fixed points (its matrix up to scalar has two distinct eigenlines). Thus Z has exactly one zero and one pole, of order d each. Every pole of Y is fixed as well, because its invariant pole set has at most two points and \(\ell>2\).

Choose a coordinate t on the line with the zero at 0 and pole at infinity, scaled so \(Z=t^d\). Then \(Y\) is Laurent polynomial in t, and the automorphism acts by \(t\mapsto\alpha t\) with \(\alpha\) of order \(\ell\). Invariance of Y forces every nonzero term exponent to be a multiple of \(\ell\). Hence for \(s=t^\ell\),
\[
 X=s^d,\qquad Y=L(s),\qquad L\in\mathbb C[s,s^{-1}].
\]
Moreover \(\mathbb C(X,Y)\subseteq\mathbb C(s)\) and both fields have degree d over \(\mathbb C(X)\). They coincide, proving cyclicity. These parameter identities are on the smooth model; at the integral points used here \(Z\ne0,\infty\), so the parameter is neither 0 nor infinity. One can omit all singular affine points, of which there are at most finitely many.

Finally along sufficiently late successful indices \(W_j=x_j^{1/d}\) is an integer. The d possible values of s at \(X=x_j\) have form \(\xi W_j\), \(\xi^d=1\). Keep a repeated choice. \(L(\xi W_j)\) is an integer infinitely often, so its Laurent coefficients are rational: multiply by a large enough fixed power of \(W_j\) to obtain a polynomial and interpolate at distinct integer values. The negative-degree part must vanish, since it tends to zero whereas the polynomial part evaluated at integers has bounded fractional denominator. This proves the proposition.

**A shorter fixed-base route.** When \(x_j=B^{m_j}\) for one fixed integer \(B>1\), adjoining \(V=1/X\) to G also works: take S to consist of infinity and **all primes dividing B**. Both X and V are S-integral and so is Y. The affine curve given by \(G=0,\ XV=1\) is irreducible by localization. Its infinitely many S-integral points imply genus zero and at most two points at infinity. Every zero and pole of X is among these places, hence there is just one of each, and the Laurent-polynomial argument follows immediately. This shorter argument cannot simply be applied to unbounded varying sets of primes. The prime-cover argument above avoids that restriction.

## 2. Exact degree three on three elementary families

Fix \(k,B\) and write \(N=kx+1,\ x=B^m\). Use \(m=2j!\), so the proposition applies after the linear substitution \(N=kX+1\). A hypothetical finite menu of degree at most two succeeding infinitely often would produce, after subselection, three rational polynomials in \(T=B^{j!}\): if d=1 use \(X=T^2\), and if d=2 use \(X^{1/2}=T\). These would give positive integral splits for \(P(T)=kT^2+1\) infinitely often.

Apply the elementary positive-quadratic obstruction proved in the accompanying index-three note. Its hypotheses hold for k=24 and any \(5\mid B\), and for k=3 and any even B. Indeed \(P>0\) everywhere; at each fixed prime power \(T\equiv0\) eventually when the prime divides B, giving \(P\equiv1\), and otherwise \(T\equiv1\) eventually by Euler's theorem, giving \(P\equiv25\) or \(4\) respectively. The only primes dividing these latter squares, 5 or 2 respectively, were required to divide B and hence occur only in the first case. Thus all these squares are **units**, including at 2. The limiting residues of T can differ among primes. This proves impossibility for degree two.

The argument also excludes rational combinations, over \(\mathbb C(N)\), of **any finite list of non-nested square roots of rational functions of N**. The resulting field is Galois with abelian group of exponent dividing two. Any denominator generates a Galois subextension of the same group exponent, while the proposition forces the extension for an infinitely successful branch to be cyclic. Such a cyclic group has order at most two. This does not exclude nested radicals of higher degree, e.g. fourth roots.

For the matching upper bounds use the explicit constructions in the index-three, 455 index-three, and Proth cubic notes respectively. Every output there is rational in \(((N-1)/k)^{1/3}\), thus algebraic of degree at most three. This proves conclusion 1 using those independent elementary results.

## 3. The fixed-shift lower bound at 455 and 5

Fix any positive integer B divisible by 5 with \(23\nmid B\), and take \(x=B^{15j!}\), \(N=24x+1,\ K=(N+23)/4\). Suppose a finite algebraic menu gives a triple \((K,Y,Z)\) infinitely often, up to permutation. By the proposition, on a further infinite subsequence Y and Z are rational polynomials in \(T=x^{1/L}\), where L is a fixed common multiple of their two degrees. Write
\[
 P=24T^L+1,\quad K=6(T^L+1),\quad
 D=23Y-PK,\quad E=23Z-PK.
\]
The identity \(1/Y+1/Z=23/(PK)\) implies \(D,E>0\) at the successful inputs and \(DE=(PK)^2\) as a polynomial identity, by infinitely many inputs. The reverse of P is \(T^L+24\), Eisenstein at 3. Also P is coprime to \(T^L+1\). Factorization over \(\mathbb Q[T]\) therefore gives
\[
 D=\lambda P^i R,\quad E=\mu P^{2-i}S,\quad
 i\in\{0,1,2\},\quad RS=(T^L+1)^2,\quad\lambda\mu=36,
\]
where R,S are monic integer polynomials by Gauss's lemma and the scalars are positive rationals. Positivity follows from the leading terms; \(R(0),S(0)=\pm1\). Also \(D(1),E(1)>0\) since the product has no zero for \(T\ge0\).

For any fixed prime p dividing B, \(T=B^{15j!/L}\) tends to 0 modulo every fixed power of p. Hence \(D(0),E(0)\) are p-integral, by integrality at the successful inputs and continuity (or by clearing coefficient denominators). Thus \(\lambda,\mu\) are p-integral and, in particular, 5-adic units since \(5\nmid36\). It follows that \(D(1),E(1)\) are p-integral at all such p. At all other fixed primes, \(T\) tends to 1 modulo each prime power by Euler's theorem, since \(15j!/L\) is eventually divisible by every fixed positive integer. Thus \(D(1),E(1)\) are integral at those primes too. Also \(Y(1)\) is 23-integral by \(23\nmid B\).

Now \(D(1),E(1)\) are positive integers of product \(300^2\). Since \(R(1)S(1)=4\), the valuation \(v_5(D(1))=2i\) is even. The primes 2 and 3 are squares modulo 23, so \(D(1)\) must be a nonzero square modulo 23. But
\(D(1)=23Y(1)-300\equiv-1\bmod23\), a nonsquare. This proves conclusion 2's negative statement. The positive adaptive construction for 455 and 5 follows in §4.

## 4. An adaptive split and the varying-base obstruction

For every positive u divisible by 15, put \(v=v_{11}(u)\). First take a fixed positive base b with \(b\not\equiv0,\pm1\bmod23\). Write
\[
 y=b^{u/(15\cdot11^v)},\quad
 A=y+1,\quad C=(y^5+1)/A,\quad F=(y^3+1)/A,\quad
 G=(y^{15}+1)/(ACF).
\]
These are positive integral cyclotomic factors \(\Phi_2,\Phi_{10},\Phi_6,\Phi_{30}\). The order of b modulo 23 contains 11 and the exponent defining y is prime to 11. Thus \(y\bmod23\) is among \(2,\ldots,21\). For each of these 20 residues, one of the 64 products
\[
 w=2^a3^h A^c C^d F^e G^f,\qquad a,h,c,d,e,f\in\{0,1\}
\]
is \(17\bmod23\). This finite check is reproduced below. Since the factors are integer polynomials the check depends only on \(y\bmod23\). Then \(w\mid6(y^{15}+1)\mid6(b^u+1)\) since \(11^v\) is odd. This applies to b=5 and 455, establishing the adaptive assertion of §3.

For the varying base \(B_j=2^u(2^u-1)\) take b=2 **in the cyclotomic recipe**, not \(B_j\). Here
\(B_j\equiv2\bmod(2^u+1)\).
Consequently \(2^u+1\mid B_j^u+1\), so again \(w\mid6(B_j^u+1)\). Also \(35\mid B_j\) because \(12\mid u\) at \(u=15j!,\ j\ge4\), giving \(N_j\equiv1\bmod840\).

In either setting, with N as stated and \(K=(N+23)/4\), the promised split is
\[
 \left(K,\ \frac{N(K+Nw)}{23},\ \frac{NK+K^2/w}{23}\right).
\]
Indeed \(N\equiv4K,\ 4w\equiv-1\bmod23\) and \(w\mid K\), giving integrality. If the last two entries are P,Q, then \((23P-NK)(23Q-NK)=(NK)^2\), the required identity, and \(P/Q=Nw/K>1,\ Q>K\).

For the negative result take \(x_j=B_j^u\). Suppose any fixed finite algebraic menu succeeded infinitely often for a split with **unrestricted** denominators. As u is eventually divisible by every fixed positive integer, the proposition gives, on one infinite subsequence, three rational polynomials \(Y_i\) in \(T=B_j^{u/L}\) for a fixed common multiple L of the three degrees. The identity
\[
 \frac4{24T^L+1}=\sum_{i=1}^3\frac1{Y_i(T)}
\]
holds identically. Each \(Y_i\) is positive on the whole nonnegative real axis: above the largest nonnegative zero of any denominator all are positive, hence each is at least \((24T^L+1)/4\ge1/4\), contradicting that zero by continuity. This explicitly excludes zeros at 0.

For each fixed prime p, eventually \(p\mid B_j\): obvious for 2, and for odd p use \(p-1\mid u\) and Fermat's theorem. Also \(u/L\to\infty\), so T is eventually divisible by every fixed positive integer. Taking that integer to clear all coefficient denominators of the \(Y_i\), integrality at the successful T implies that \(Y_i(0)\) are integers as well. Evaluating the identity at 0 now gives
\(4=\sum_i1/Y_i(0)\le3\), impossible. This proves conclusion 3 without a prescribed shift.

## 5. Reproducible finite checks

Python 3, standard library only. The 20 residue checks are part of the adaptive proof. The exact sample triples, including the actual index j=4, are sanity tests, not a substitute for either infinite argument. Some additional odd multiples r are tested because the same transfer works with \(B_j^{ur}\) for odd r. Output: '20 modular cases and 20 exact triples passed'.

```python
from math import factorial, prod
from itertools import product
def w(y):
    A=y+1
    C=(y**5+1)//A
    F=(y**3+1)//A
    G=(y**15+1)//(A*C*F)
    assert A*C*F*G==y**15+1
    for e in product(range(2), repeat=6):
        d=prod(p**i for (p,i) in zip((2,3,A,C,F,G),e))
        if d%23==17:
            return d
    raise AssertionError(y%23)
for h in range(2,22):
    assert 6*(h**15+1)%w(h)==0
def oddpart11(u):
    while u%11==0: u//=11
    return u
def test(B,m,u):
    assert u%15==0
    y=2**(oddpart11(u)//15)
    d=w(y)
    N=24*B**m+1; K=(N+23)//4
    assert K%d==0 and d%23==17
    P=N*(K+N*d)//23; Q=(N*K+K*K//d)//23
    assert K<Q<P and 4*K*P*Q==N*(P*Q+K*P+K*Q)
for u in (15,30,60,165,330,15*factorial(4)):
    B=2**u*(2**u-1)
    for r in (1,3):
        test(B,u*r,u)
    if u%12==0: assert (24*pow(B,u,840))%840==0
for B in (5,455):
    for m in (15,30,165,330):
        y=B**(oddpart11(m)//15)
        d=w(y); N=24*B**m+1; K=(N+23)//4
        assert K%d==0 and d%23==17
        P=N*(K+N*d)//23; Q=(N*K+K*K//d)//23
        assert K<Q<P and 4*K*P*Q==N*(P*Q+K*P+K*Q)
print("20 modular cases and 20 exact triples passed")
```
