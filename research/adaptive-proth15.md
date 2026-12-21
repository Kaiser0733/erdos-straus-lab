# A 15-channel adaptive split and an all-exponent Proth family

16 December 2026. Elementary construction. No priority claim and no claim about infinitely many primes. The optional all-degree formula obstruction uses a separate, unrefereed proposition. None of the positive results uses it.

## Exact statements

* **Moving-root gate.** If B is positive, even and not \(0,\pm1\pmod7\), then every
  \(N=1+15B^u\) with \(15\mid u,\ u>0\) has a split into three distinct positive unit fractions. This is independent of the sizes of u and B.
* **Every exponent.** If B is positive and even, \(B\equiv2,4\pmod7\), and for some \(r\in\{1,2,3,4\}\)
  \[
  B^3\equiv 2^r\pmod {31},\qquad B^3\equiv\pm 2^r\pmod {11},
  \]
  then \(N=1+15B^u\) has a distinct positive split for **every** \(u\ge1\). This includes \(B=2\), with \(r=3\); for \(u=0\) the value \(16\) has the triple \((5,21,420)\). The displayed hypotheses give 48 residue classes modulo 4774, since each \(2^r\) has three cube roots modulo 31 (2 has order 5) and the cube map is bijective modulo 11.
* **Boundary.** For \(N=1+2^u3^v5^w\), \(u,v,w\ge1\), let \(g=\gcd(u,v-1,w-1)\). The first result applies with \(B=2^{u/g}3^{(v-1)/g}5^{(w-1)/g}\) when \(15\mid g\) and \(B\not\equiv0,\pm1\pmod7\). This does **not** establish the full three-exponent family, nor the general conjecture.

## The moving-root proof

For any positive N, a positive-integer triple of the prescribed form
\[
 (Nbd,\ 14d,\ 14bd)
\]
solves the reciprocal equation exactly when \(56bd=14+Nb+N\), or \((56d-N)b=N+14\). Thus there is a bijection between the parameter pairs \((b,d)\) and positive divisors f of \(N+14\) with \(f\equiv -N\pmod{56}\):
\[
 f=56d-N,\qquad b=(N+14)/f,\quad d=(N+f)/56.
\]
For \(N>14\) and \(b>1\) one has \(14d<14bd<Nbd\). This is a bijection within the displayed form, not a uniqueness claim for all Egyptian splits.

Take \(m=5\cdot3^{v_3(u)}\), \(Y=B^{u/m}\). Then m is an odd multiple of 15 dividing u, and \(3\nmid u/m\). Thus \(Y\) is even, and \(Y\bmod7\in\{2,3,4,5\}\). If \(Y\equiv3,5\) then \(Y^3\equiv-1\pmod7\), hence \(7\mid N\) since \(m/3\) is odd. Scale \((2,21,42)\), a triple for 7, by \(N/7\).

If \(Y\equiv2,4\) then \(Y^3\equiv1\pmod7\), so \(N\equiv2\pmod7\). Set
\[
 F=Y^2-Y+1,\qquad G=Y^4-Y^3+Y^2-Y+1,\qquad f=15FG.
\]
The factors \(F=\Phi_6(Y)\), \(G=\Phi_{10}(Y)\) both occur in
\(Y^{15}+1=(Y+1)\Phi_6(Y)\Phi_{10}(Y)\Phi_{30}(Y)\), and \(Y^{15}+1\mid Y^m+1\). Thus \(f\mid N+14=15(Y^m+1)\).
Modulo 8 one has \(G\equiv F\), both odd, giving \(f\equiv7\equiv-N\). Modulo 7 the pairs \((F,G)\) are \((3,4)\) at 2 and \((6,2)\) at 4. Both products are \(5\equiv-N\), and \(15\equiv1\). This proves the required divisibility modulo 56. Since \(FG<Y^6<Y^m+1\), one has \(b>1\).

Crucially, the root index m can grow with u. A fixed choice \(m=15\) need not give the required residue of Y.

### A prime example that uses the change of index

Let \(p=1+15\cdot2^{900}\), a 273-digit number with \(p\equiv121\pmod{840}\). Exact modular powering gives \(17^{(p-1)/2}\equiv-1\pmod p\). For any prime divisor q of p the order of 17 modulo q must divide \(15\cdot2^{900}\) but not \(15\cdot2^{899}\). Thus \(q\equiv1\pmod{2^{900}}\) and \(q>\sqrt p\), proving primality without any probabilistic primality test.

The fixed index 15 would give \(Y=2^{60}\equiv1\pmod7\), so the displayed f would be 1 modulo 7, not 5. Taking \(m=45\) gives \(Y=2^{20}\equiv4\pmod7\), and the formula works. This illustrates the distinction for this rule; no claim is made that some different method could not easily split this prime.

## Filling every other exponent

For \(3\nmid u\), \(X=B^u\equiv2,4\pmod7\), so \(N\equiv3,5\pmod7\). The first two elementary rows below apply. For \(3\mid u,\ 5\nmid u\), put \(j\equiv r(u/3)\pmod5,\ 1\le j\le4\). Then
\[
 N\equiv 2\pmod7,\quad N\equiv1\pmod8,\quad
 X\equiv2^j\pmod{31},\quad X\equiv\pm2^j\pmod{11}.
\]
Here \(2^5\equiv1\pmod{31}\) and \(2^5\equiv-1\pmod{11}\). Use the following rows:

|Condition|Triple or rule|
|---|---|
|\(N\equiv3\pmod7\)|\(b=(2N+1)/7:\ (b,2N,2bN)\)|
|\(N\equiv5\pmod7\)|\(b=(N+2)/7:\ (2b,2N,bN)\)|
|\(j=1:\ N\equiv0\pmod{31}\)|Scale a triple for 31 by \(N/31\).|
|\(j=2:\ N\equiv-1\pmod{31}\)|\(b=(N+1)/31:\ (8b,8N,8bN)\)|
|\(j=3:\ N\equiv-3\pmod{31},\ N\equiv0,2\pmod {11}\)|If \(11\mid N\) scale from 11. Otherwise use row I below.|
|\(j=4:\ N\equiv-7\pmod{31}\)|Use row II below.|

For q equal to 11 or 31, \(k=(q+1)/4\) gives the triple \((k,qk+1,qk(qk+1))\) for q since \(4/q-1/k=1/(qk)\). Direct substitution proves each b row, whose entries are strictly increasing since \(2<b<N\) in the ranges used (for \(j=2\), \(N\ge121\)).

For the last two rules set \(K=(N+s)/4\). One has \(4/N-1/K=s/(NK)\).

* I. Take \(s=31,\ w=11K/2\). Here \(22\mid K\) by \(N\equiv1\pmod8,\ N\equiv2\pmod{11}\), so \(w\mid K^2\). Also \(4w\equiv11N/2\equiv-1\pmod{31}\). Use
\[
 \left(K,\ \frac{N(K+Nw)}s,\ \frac{NK+K^2/w}s\right).
\]
* II. Take \(s=7,\ w=31\). Since \(N\equiv-7\pmod{31}\), \(31\mid K\). Since \(N\equiv2\pmod7\), \(w\equiv-K\pmod7\). Use
\[
 \left(K,\ \frac{N(K+w)}s,\ \frac{NK+NK^2/w}s\right).
\]

In each row \(N\equiv4K\pmod s\) and w is a unit mod s. The displayed congruences make both final entries integral. Denote them by P,Q: then \((sP-NK)(sQ-NK)=(NK)^2\), proving the reciprocal identity. Both exceed K since \(N>s\); \(P/Q=Nw/K>1\) in I and \(P/Q=w/K\ne1\) in II (the latter congruence would give \(2w\equiv0\pmod7\)). This proves the theorem.

## Optional restricted-channel obstruction

Consider **only** triples of the prescribed shape \((Nbd,14d,14bd)\), up to permutation, for \(N_j=1+15\cdot 2^{j!}\), \(j\ge5\). The positive moving-root construction supplies one at every j since \(2^{j!/m}\equiv2\) or 4 modulo 7.

No finite menu of rational functions of **bounded roots of \(2^{j!}\)** can supply such triples infinitely often. Even allowing a finite list of unrelated complex algebraic equations in N for the denominators, the same conclusion follows **conditional on the geometric reduction** of the separate Siegel note. This is not a statement about unrestricted triples, polynomial-time algorithms, changing root indices, or prime values.

Indeed, for a rational-function menu take h a common multiple of the fixed indices, \(T_j=2^{j!/h}\). On a subsequence each required denominator is a fixed rational function of T; its integer values force rational coefficients by interpolation of a normalized reduced quotient (the unique rational function of the given degree bounds with sufficiently many exact input-output pairs). It then has to be a polynomial, since its proper part tends to zero and its polynomial part has bounded fractional denominator. For an algebraic menu the cited geometric reduction supplies the polynomial conclusion after passing to a subsequence and taking a common multiple h of the degrees. The substitution \(N=1+15X\) is affine and causes no loss.

Thus \(f=56d-N\) is polynomial, as is \(b=(15T^h+15)/f\) by the same integer-value argument. Their product is identically \(15(T^h+1)\), since this holds on infinitely many T. Monic rational factors of \(T^h+1\) are products of distinct cyclotomic polynomials with constant coefficient 1 and positive leading coefficient. Their values at 1 are positive integers dividing 2. Hence \(f=\lambda H(T)\), \(b=(15/\lambda)J(T)\), where \(\lambda>0\) is rational and \(H(0)=J(0)=1,\ H(1),J(1)\in\{1,2\}\).

For every fixed power of 2, all late \(T_j\) vanish modulo it. For every fixed odd prime power they equal 1 eventually, since \(j!/h\) is eventually a multiple of its totient. So \(H(T_j),J(T_j)\) are units at any fixed prime for all large j. Integrality forces both \(\lambda,15/\lambda\) to be integers. Modulo 8, \(f\equiv-N\equiv7\) forces \(\lambda=15\). Modulo 7 the same test demands \(f\equiv-16\equiv5\), but \(\lambda H(1)\) is 1 or 2 modulo 7, impossible.

This last obstruction is independently elementary for rational menus of bounded root index. The only use of the geometric result is the separately labelled algebraic extension.