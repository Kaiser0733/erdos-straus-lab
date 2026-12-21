# Ternary divisor certificate on genuine primes: fixed-marker version

16 December 2026. Candidate proof for independent checking. No priority claim. This constructs infinitely many primes with an adaptive split and a rigorous limitation on fixed formula menus. It does **not** prove that an arbitrary prime has a split. The primes are obtained by Dirichlet's theorem, not by hoping that a sparse exponential sequence contains primes.

## What is proved

For every prime \(c>3,\ c\equiv3\bmod8\), the construction gives infinitely many primes \(p_j\) with least odd prime of quadratic nonresiduosity equal to \(c\), with a ternary divisor split at \(K=(p_j+c)/4\), but no finite rational formula menu using \(p_j\) and bounded roots of the exponential seed parameter can split at **this same first denominator** for infinitely many \(j\). It does not rule out menus using a different first denominator. A separate varying-marker note addresses all first denominators on a different sequence.

## 1. The elementary gate

Let \(n>c\ge3\) be positive, \(c\equiv3\bmod4,\ n\equiv1\bmod4,\ (n,c)=1\), and \(K=(n+c)/4\). Suppose \(A,B'\) are positive divisors of \(K\) such that
\[
                        n A+B'\equiv0\pmod c .
\]
Write \(d=KA/B'\). Then \(d\mid K^2\), because \(B'\mid K\) and \(A\mid K\); also \(4d\equiv-1\bmod c\). The triple is
\[
 x=K,\qquad y=\frac{nK+n^2d}{c},\qquad z'=\frac{nK+K^2/d}{c}.
\]
All entries are positive integers: \(4K\equiv n\) and \(4d\equiv-1\bmod c\) make the numerators vanish modulo \(c\). The identity
\((cy-nK)(cz'-nK)=(nK)^2\) implies \(c y z'=nK(y+z')\). Hence
\(4xyz' = n(yz'+xy+xz')\), since \(4K=n+c\).
Both \(y,z'>K\) as \(n>c\), and \(y=z'\) would give \(nd=K<n\), impossible.

This is the mixed marked divisor test, not a new parametrization of all solutions. The role of the next step is to force a hit rather than assume such divisors.

## 2. Ternary blocks

Let \(c>3\) be a prime congruent to \(3\bmod8\), and put
\[
 h=(c-1)/2,\quad m=(c+1)/4,\quad
 q=2c-3,\quad a=\min\{b\ge0:3^b\ge\lfloor h/2\rfloor\}.
\]
Then \(h\) is odd, \(q\equiv-1\bmod(c-1)\), and \((q,6)=1\). Choose an integer \(B>1\) with \(B\equiv2\bmod c\), and a positive integer \(u\) divisible by \(2h\) and by \(3^a q\). Write \(u=2^e V\) with \(V\) odd, and \(Z=B^{2^e}\). Then
\[
 N=1+(c+1)B^u\equiv2\pmod c,\qquad
 K_0=\frac{N+c}{4}=m(Z^V+1).
\]
Indeed \(c-1\mid u\). The same certificate works at **every** positive integer \(n>c\) with
\[
              n\equiv2\bmod c,\qquad n\equiv-c\bmod 4K_0.                       \tag{2.1}
\]
The second condition says exactly \(K=K_0D\) for a positive integer \(D\), and implies \(n\equiv1\bmod4\). At \(n=N\) the multiplier \(D\) is 1.

Define the polynomials \(H_0(X)=X+1\) and
\[
 H_i(X)=X^{2\cdot3^{i-1}}-X^{3^{i-1}}+1\quad (i=1,\ldots,a).
\]
They are the cyclotomic polynomials \(\Phi_{2\cdot3^i}(X)\); this follows from factoring \(X^{3^i}+1\) by \(X^{3^{i-1}}+1\). Their degrees are \(w_0=1\), \(w_i=2\cdot3^{i-1}\). Set
\[
                        F_i=\frac{H_i(Z^q)}{H_i(Z)}.
\]
Every \(F_i\) is a positive integer: a primitive \(2\cdot3^i\)-th root raised to the \(q\)-th power stays primitive, so the monic polynomial \(H_i(X)\) divides \(H_i(X^q)\) in \(\mathbb Z[X]\). Their **joint** product divides \(K_0\), hence \(K\), since
\[
                 \prod_{i=0}^a F_i=\frac{Z^{3^a q}+1}{Z^{3^a}+1}
                 \ \mid\ Z^V+1
\]
by \(3^a q\mid V\) and oddness of the quotient \(V/(3^a q)\). Pairwise coprimality is unnecessary.

The order of \(Z\bmod c\) divides \(h\) since \(e\ge1\), so no power of \(Z\) is \(-1\bmod c\). Thus all \(H_i(Z)\) are units modulo \(c\), by their product \(Z^{3^a}+1\). Since \(Z^q\equiv Z^{-1}\) and all the \(H_i\) are reciprocal, we obtain the exact label residues
\[
                            F_i\equiv Z^{-w_i}\pmod c .                       \tag{2.2}
\]
All integers in \([-3^a,3^a]\) are signed sums \(\sum_{i=0}^a\epsilon_i w_i\) with \(\epsilon_i=0,\pm1\). The initial interval is \([-1,1]\); at step \(i\) the prior interval of radius \(3^{i-1}\) and its two shifts by \(\pm2\cdot3^{i-1}\) cover the new interval.

Finally \((2/c)=-1\) by the supplement to quadratic reciprocity, so \(2^h\equiv-1\bmod c\) by Euler's criterion. Choose the unique centered residue \(b\bmod h\) with
\[
                   2^{e-1} b\equiv -(h-1)/2\pmod h.
\]
Then \(|b|\le\lfloor h/2\rfloor\le 3^a\), and \(Z^{-b}\equiv2^{h-1}=-1/2=-1/n\bmod c\). Write \(b\) as the signed sum above. Taking \(A=\prod_{\epsilon_i=+1}F_i\) and \(B'=\prod_{\epsilon_i=-1}F_i\) gives actual divisors of \(K\) with \(A/B'\equiv-1/n\), by (2.2). This proves the hit required in §1.

Equivalently, the marked list \((n,F_0,\ldots,F_a)\) cannot have the signed-omission property at the involution \(-1\). No heuristic on prime-factor independence or on spectral mixing is involved.

## 3. Transfer to primes with a large auxiliary cofactor

Fix \(c\) as above. Choose \(B>1\) divisible by all primes below \(c\), with \(B\equiv2\bmod c\), by CRT. For sufficiently large \(j\), put
\[
    u_j=j!,\quad W_j=B^{u_j},\quad N_j=1+(c+1)W_j,\quad
    K_j=(N_j+c)/4,\quad R_j=W_j^j .
\]
Section 2 applies for all sufficiently large \(j\). We choose \(p_j=4K_j D_j-c\) prime, where \(D_j>R_j\) is free of prime divisors \(\le R_j\), and \(D_j\equiv1\bmod c\).

Indeed, for every prime \(\ell\le R_j\) impose \(D_j\equiv1\bmod\ell\) if \(\ell\nmid N_j\), and \(D_j\equiv2\bmod\ell\) if \(\ell\mid N_j\). The latter primes are odd and different from \(c\). In the first case \(4K_jD_j-c\equiv N_j\not\equiv0\bmod\ell\); in the second \(4K_jD_j-c\equiv c\not\equiv0\bmod\ell\). At primes of \(4K_j\) it is automatically \(-c\), a unit because \(4K_j=N_j+c\equiv2\bmod c\). Thus the progression in \(p_j\) obtained via CRT has residue coprime to its step \(4K_j\prod_{\ell\le R_j}\ell\), so Dirichlet's theorem supplies arbitrarily large such primes. Choose them strictly increasing. At every prime below \(c\) their residue is 1, whereas modulo \(c\) it is 2, a quadratic nonresidue. They satisfy (2.1); their first denominator is \(K_j D_j\), **not** the seed \(K_j\).

## 4. Why fixed menus at this first denominator fail

Fix an integer \(k\ge1\), and let \(X_j=B^{u_j/k}\), integral eventually since \(u_j=j!\). No two fixed rational functions \(Y(P,X),Z'(P,X)\in\mathbb Q(P,X)\) can supply the other two positive integer denominators of a split at \((p_j+c)/4\), evaluated at \((P,X)=(p_j,X_j)\), for infinitely many \(j\). This immediately applies to finite menus of triples by choosing a recurrent entry and ordering, and to finitely many bounded roots of \(W_j\) by taking the lcm of their root indices.

**Rigidity observation.** The evaluation points have \(X_j\to\infty\) and \(p_j>X_j^j\). A nonzero polynomial in \(P,X\) cannot vanish at infinitely many: the leading coefficient in \(P\) is a nonzero polynomial in \(X\), eventually bounded below in modulus, and lower terms are bounded by a fixed power of \(X_j\) times a strictly smaller power of \(p_j\). Any fixed rational function integer-valued at infinitely many points must be a polynomial in \(P\) with coefficients in \(\mathbb Q(X)\). Indeed divide over \(\mathbb Q(X)\). The polynomial part at those integer points has denominator \(\le X_j^L\) for some fixed \(L\), by clearing its finitely many coefficient denominators. The proper fraction has size \(O(X_j^{L'}/p_j)\) by the same leading-term dominance after clearing denominators. It is too small to shift a distinct rational number with that denominator to an integer, hence is zero on infinitely many points and identically zero.

Let \(K(P)=(P+c)/4\). Apply the observation and clear the split identity. It is an identity over \(\mathbb Q(X)[P]\):
\[
       (cY-PK(P))(cZ'-PK(P))=(P K(P))^2.
\]
The two factors on the left are positive at the evaluation points, by \(1/Y+1/Z'=c/(p_j K(p_j))\). Since \(P,K(P)\) are distinct linear factors,
\[
        cY-PK(P)=\rho(X)P^\alpha K(P)^\beta,\quad
        cZ'-PK(P)=\rho(X)^{-1}P^{2-\alpha}K(P)^{2-\beta}
\]
for \(\alpha,\beta\in\{0,1,2\}\) and a nonzero rational function \(\rho(X)\). At the points, \(\rho(X_j)>0\) and numerator and denominator in lowest terms are each \(<R_j\) for all large \(j\). Neither \(D_j\) nor \(p_j\) has any prime divisor that small. As the two displayed factors are integers, this implies
\[
                 d_j=\rho(X_j) K_j^\beta\in\mathbb Z_{>0},\qquad
                 K_j^2/d_j\in\mathbb Z_{>0}.
\]
There is no assumption that the two factors of the split themselves are coprime. We only removed factors \(p_j,D_j\) which are coprime to both numerator and denominator of \(\rho(X_j)\). Reduction of the first factor modulo \(c\) gives
\[
                     2^\alpha d_j\equiv-1\bmod c
\]
because \(p_j\equiv2,\ D_j\equiv1,\ K_j\equiv1/2\bmod c\).

Now \(K_j=m(1+X_j^k)\). Each of \(\rho(X)m^\beta(1+X^k)^\beta\) and its complementary divisor in \(m^2(1+X^k)^2\) is a polynomial in \(\mathbb Q[X]\), by the elementary univariate version of the rigidity observation (a proper rational remainder tends to zero and a polynomial part has bounded denominator). Hence
\[
           d_j=\lambda\prod_{\substack{r\mid2k\\r\nmid k}}\Phi_r(X_j)^{e_r},
                   \qquad e_r\in\{0,1,2\},\quad \lambda\in\mathbb Q_{>0}.
\]
Here we use the standard irreducibility of cyclotomic polynomials. For every fixed prime \(\ell\), \(1+X_j^k=1+B^{j!}\) is eventually a unit modulo \(\ell\): it is 1 if \(\ell\mid B\), and otherwise 2 since \(B\) is even and \(\ell-1\mid j!\). All the displayed cyclotomic values are therefore units at every fixed prime for sufficiently large \(j\) depending on that prime. The two integrality statements force \(\lambda\) to be an integer divisor of \(m^2\).

Modulo \(c\), eventually \(X_j\equiv1\) because \(k(c-1)\mid j!\). The product of the positive integers \(\Phi_r(1)\) in this factorization of \(1+X^k\) is 2. Thus one is 2 and all others are 1. Consequently \(d_j\equiv\lambda 2^e\bmod c\) for some \(0\le e\le2\). We have produced a divisor
\[
                     T=\lambda 2^{e+\alpha}\ \mid\ 16m^2=(c+1)^2
              \quad\text{with}\quad T\equiv-1\bmod c .
\]
Its complement is also \(-1\bmod c\). Both are at least \(c-1\), and if either exceeds \(c-1\), their product is at least \((c-1)(2c-1)>(c+1)^2\) for \(c>5\). Both equal to \(c-1\) are also impossible. This proves the fixed-marker obstruction.

**Boundary.** The moving blocks are permitted operations, not finite fixed-root formulas in \(p_j,W_j\). In particular \(Z=B^{2^{v_2(u_j)}}\) is extracted by a root of order \(u_j/2^{v_2(u_j)}\), which is unbounded. The obstruction here is at the displayed first denominator only; the special congruences do not prevent a different easy solution elsewhere.
