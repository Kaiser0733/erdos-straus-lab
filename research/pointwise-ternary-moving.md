# Moving-marker primes: adaptive solutions but no fixed rational menu, at any first denominator

16 December 2026. Companion to the ternary fixed-marker note, §§1–2 of which supply the explicit arithmetic certificate. Candidate for independent review. No priority claim. This is a constructive family and a method limitation, **not** a proof of all cases or a counterexample.

## Statement and exact model

There are increasing sequences of primes \(p_j,c_j\), \(c_j\equiv3\bmod8\), and positive integers \(W_j=B_j^{u_j}\), with these properties:

- For every prime \(\ell<c_j\), \(p_j\equiv1\bmod\ell\); indeed \(p_j\equiv1\bmod8\) for large \(j\). But \(p_j\equiv2\bmod c_j\), so \(c_j\) is the first odd prime at which \(p_j\) is a quadratic nonresidue.
- The ternary construction gives three distinct positive denominators for \(4/p_j\), starting with \((p_j+c_j)/4\).
- Fix finitely many triples of rational functions with rational coefficients. Allow as inputs \(p_j\) and any finite selection of positive integer roots \(W_j^{1/k}\) (the positive real \(k\)-th roots, integers eventually) and \((p_j+t)^{1/k}\), for fixed positive integers \(k\) and fixed integers \(t\). None of the triples gives integral positive denominators summing reciprocally to \(4/p_j\) for infinitely many \(j\). Here **no first denominator is prescribed**, and repeated denominators are allowed in the impossibility statement.

The claim does not allow the moving marker \(c_j\), the base \(B_j\), the index \(j\), or the evolving exponent \(u_j\) as additional independent variables. It is not a restriction on arbitrary algorithms. The actual split below uses the varying marker and an unbounded extraction, and therefore does not contradict the third assertion.

## 1. Constructing the progression

Take successively increasing primes \(c=c_j>\max(j,7)\) congruent to \(3\bmod8\), possible by Dirichlet's theorem. Let \(h=(c-1)/2,\ q=2c-3\), and let \(a\) be the least nonnegative integer with \(3^a\ge\lfloor h/2\rfloor\). Choose \(B=B_j>c\) congruent to \(2\bmod c\) and divisible by every other prime \(\le c^j\), by CRT. Put
\[
 u=u_j=j!\,(2h)\,3^a q,\qquad W=W_j=B^u,\qquad
 N=N_j=1+(c+1)W,\qquad K_0=K_j=(N+c)/4,\qquad R=R_j=W^j.
\]
In particular \(N\equiv2\bmod c\) by \(c-1\mid u\), and \(N\equiv1\bmod\ell\) at every other prime \(\ell\le c^j\). Thus \(N\) has **no** prime factor \(\le c^j\). The seeds \(N\) need not be prime.

Let \(M=M_j\) be the lcm of all positive integers \(\le R\) coprime to \(N\). Require
\[
                               p_j\equiv N\bmod M.                                  \tag{1}
\]
In particular \(c,\,4K_0=N+c\) both divide \(M\) for sufficiently large \(j\), because their gcds with \(N\) are 1 and they are below \(R\). For the optional root extension of §5, choose distinct auxiliary primes \(L_{j,t}>R+2j\) for the integers \(0<|t|\le j\), and also require
\[
                       p_j\equiv-t+L_{j,t}\pmod{L_{j,t}^2}.                         \tag{2}
\]
These moduli are pairwise coprime and coprime to \(M\); their residues are units since \(0<|t|<L_{j,t}\). The residue in (1) is also a unit by the definition of \(M\). CRT followed by Dirichlet gives primes in the combined class arbitrarily large. Choose \(p_j\) greater than \(R\), than all auxiliary primes, and than every preceding \(p_i\).

Then \((p_j+c)/4=K_0D_j\) for some positive integer \(D_j\), because \(p_j\equiv -c\bmod4K_0\). This is the actual first denominator, distinct from the seed denominator \(K_0\). Condition (2.1) of the fixed-marker note applies. In particular \(Z=B^{2^{v_2(u)}}\), the integer blocks \(F_i\) jointly dividing \(K_0\), and their residues \(Z^{-1},Z^{-2},Z^{-6},Z^{-18},\ldots\) give a signed divisor ratio \(-1/p_j\bmod c\), and the mixed triple there verifies the identity and distinctness. The least-marker property follows from (1) at primes below \(c\) and from \(p_j\equiv2\bmod c\), \((2/c)=-1\). Also \(8\mid M\) and \(N\equiv1\bmod8\) for large \(j\).

## 2. Rigidity at the large prime

First allow only the inputs \(p_j,W_j^{1/k}\); a finite selection of root indices collapses to one via their lcm. Write \(X_j=W_j^{1/k}=B_j^{u_j/k}\), an integer for all large \(j\). Along every unbounded subsequence,
\[
              c_j\longrightarrow\infty,\qquad
              X_j>c_j^j,\qquad p_j>W_j^j\ge X_j^j
\]
eventually. Suppose rational functions \(Y_1,Y_2,Y_3\) of \(P,X\) give such denominators at \((P,X)=(p_j,X_j)\) for infinitely many \(j\). Work on that subsequence. No nonzero polynomial in \(\mathbb Q[P,X]\) vanishes on infinitely many of these points, by the dominant power of \(P\): its leading coefficient in \(P\) is a nonzero polynomial in \(X\), eventually bounded below in modulus, and the lower terms are at most a fixed power of \(X_j\) times a smaller power of \(p_j\). Consequently the cleared split equation is a polynomial identity after rational denominators are cleared.

Each \(Y_i\) is actually a polynomial in \(P\) with coefficients rational in \(X\). To see this, perform division over \(\mathbb Q(X)\). At the evaluation points the polynomial part has denominator at most \(X_j^A\) for some fixed \(A\) after clearing finitely many coefficient denominators. A proper rational remainder, after clearing its coefficients, is \(O(X_j^{A'}/p_j)\) by leading-power dominance in \(P\). This cannot shift a different rational number of that denominator to an integer. Hence the remainder vanishes on infinitely many points, so vanishes identically. In particular poles in the \(P\)-variable are excluded.

## 3. Integral specialization to the seed

Write each polynomial-in-\(P\) function as \(Y_i(P,X)=T_i(P,X)/R_i(X)\) for integer polynomials \(T_i,R_i\), \(R_i\ne0\). We need \(R_i(X_j)\) invertible at all primes of \(N_j\). This does not follow merely from the size separation.

Fix a nonzero \(R_0(X)\in\mathbb Z[X]\). The polynomial
\[
       G(C)=\operatorname{Res}_{X}\!\left(R_0(X),\,1+(C+1)X^k\right)
\]
is a nonzero integer polynomial: at every complex root \(\alpha\) of \(R_0\), \(1+(C+1)\alpha^k\) is not identically zero in \(C\), including at \(\alpha=0\). Equivalently use a Bézout identity over \(\mathbb Q(C)[X]\) and clear denominators to obtain a nonzero integer polynomial \(G(C)\) in the ideal, which suffices. At \(C=c_j\) it is eventually nonzero and has magnitude at most a fixed power of \(c_j\), hence \(<c_j^j\). Any common prime of \(R_0(X_j)\) and \(N_j\) would divide \(G(c_j)\), impossible by the lower bound for prime factors of \(N_j\). Applying this to each \(R_i\), the integers \(|R_i(X_j)|\) are eventually positive, coprime to \(N_j\) and below \(W_j^j\). Therefore they divide \(M_j\). By (1), \(Y_i(N_j,X_j)\) is an integer whenever \(Y_i(p_j,X_j)\) is.

There is no sign change under this substitution. Fix \(X=X_j\). The three functions are polynomials in the real variable \(P\) and obey the cleared split identity. On the connected component of their simultaneous positivity containing \(p_j\) in \((0,\infty)\), the identity implies each \(Y_i(P,X_j)>P/4\). A finite boundary point \(P_0>0\) of that component would retain all three values \(\ge P_0/4>0\), contradicting maximality by continuity. Hence they are positive for every \(P>0\), including \(P=N_j\).

## 4. A common positive integer specialization at zero

Write
\[
         V_i(C,X)=Y_i\big(1+(C+1)X^k,X\big)
                  =T_i\big(1+(C+1)X^k,X\big)/R_i(X).
\]
Divide in \(X\). Since \(R_i\) depends only on \(X\), its leading coefficient is a fixed nonzero integer, and the polynomial part belongs to \(\mathbb Q[C,X]\), with a **fixed** common denominator. The remainder quotient has size \(O((1+c_j)^A/X_j)\) at \((c_j,X_j)\) for some fixed \(A\), hence tends to zero. It must vanish there by the integrality just proved and the fixed denominator of the polynomial part. A nonzero remainder numerator in \(\mathbb Q[C,X]\) cannot vanish infinitely often, by \(X_j>c_j^j\) and the dominant power of \(X\), as before. Thus **all \(V_i\) belong to \(\mathbb Q[C,X]\)**. This also rules out Laurent tails such as \(X^{-1}\), or any hidden poles at zero.

Fix a sufficiently large \(j\) on the subsequence and set \(C=c_j\). At \(X_j\) all three values are positive integers. As polynomials in the real variable \(X\), they satisfy the cleared split identity at the positive denominator \(1+(c_j+1)X^k\) on \(X\ge0\). On the simultaneous positivity component containing \(X_j\), each is \(>(1+(c_j+1)X^k)/4\ge1/4\). No boundary point on \([0,X_j]\) can lose positivity by continuity; in particular all three values at the **same** \(X=0\) are positive. This argument uses the cleared identity, so original rational expressions need not have been defined at zero.

For the fixed common coefficient denominator \(b\) of all \(V_i\), we have \(b\mid X_j\) for large \(j\) since every prime of \(b\) is eventually below \(c_j\), divides \(B_j\), and \(u_j/k\to\infty\). Hence \(V_i(c_j,X_j)-V_i(c_j,0)\) is an integer, so each \(V_i(c_j,0)\) is a positive integer as well. The identity at zero now says
\[
                           4=\sum_{i=1}^3\frac1{V_i(c_j,0)}\le3,
\]
a contradiction. This proof never specified a first denominator. A finite menu cannot avoid the contradiction since some entry would recur infinitely often.

## 5. Optional extension to roots of fixed additive shifts

Take a common positive integer root index \(d\) and a fixed finite set of distinct integers \(t_1,\ldots,t_b\). Put \(V_r=(p_j+t_r)^{1/d}\). For sufficiently large \(j\), the \(d^b\) monomials \(\prod_r V_r^{e_r}\), \(0\le e_r<d\), are linearly independent over \(\mathbb Q\). Here is an elementary verification of the successive irreducibility, included to specify what the radical claim uses.

At step \(r\), let \(\ell\) be \(p_j\) if \(t_r=0\), and \(L_{j,t_r}\) otherwise. Then \(v_\ell(p_j+t_r)=1\) by (2), or trivially at \(p_j\) itself. The prime \(\ell\) does not divide \(d\) or any earlier \(p_j+t_s\), by the choice of distinct large primes and the bounded nonzero differences \(t_r-t_s\). By induction the prior monomials are a basis. The ring of their linear combinations with coefficients in \(\mathbb Z_{(\ell)}\) (rationals with denominators not divisible by \(\ell\)) is closed under products by \(V_s^d=p_j+t_s\). Modulo \(\ell\) this ring is reduced: it is the polynomial ring over \(\mathbb F_\ell\) in the earlier variables with precisely those monic power relations, since the basis remains free. After extending scalars to a splitting field it is a product of fields by separability of each power polynomial. Thus a nonzero residue cannot have zero \(d\)-th power.

If \(T^d-(p_j+t_r)\) had a monic factor of degree \(0<m<d\) over the earlier field, its constant term \(v\) would satisfy \(v^d=\pm(p_j+t_r)^m\) by multiplying roots. Write \(v=\ell^a v_0\), taking \(a\in\mathbb Z\) to be the minimum \(\ell\)-valuation of its nonzero rational basis coefficients. Then \(v_0\) is in the localized ring with nonzero residue. The rational number \(v_0^d\) must have nonnegative valuation as it belongs to this free ring, and valuation zero by reducedness. Hence \(m-da=0\), impossible. This proves the induction.

In any purported rational-function formula with these roots, reduce numerator and denominator using the monomial power relations. Their coefficients are polynomials in \(P,X\) after clearing scalar denominators. If the value is an integer, basis independence implies it equals the ratio of the corresponding numerator and denominator coefficients at any index with nonzero denominator coefficient. There are only finitely many such indices; along an infinite subsequence one fixed choice for each of the three formulas works. This reduces to §§2–4, giving the same contradiction. Taking lcms handles different fixed root indices, including those of \(W_j\).

## Limitation

This is an obstruction for each fixed menu of the stated input type, not a proof that the underlying fractions are difficult for every algorithm. The phrase “any first denominator” refers only to this formula model. In particular the construction uses an existence theorem for primes in progressions with extremely large steps. It does not claim realistic sizes, a positive density, an upper bound for the first such prime, or that a naturally occurring hard prime belongs to one of these progressions.
