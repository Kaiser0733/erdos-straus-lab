# No fixed dyadic ceiling: a simultaneous moving-divisor theorem

16 December 2026. **Unrefereed proof candidate.** Independent of all finite grid certificates and the separate shifted-prime abundance note. This is an unbounded family of positive constructions. Its odd period is chosen to suit the dyadic level; it is **not** a proof that every pair or triple of exponents works. No prime-value assertion or priority claim.

## 1. Statement

Fix a nonempty finite list \(\mathcal W\) of positive integers of either kind:

* \(W\equiv0\bmod4\), with \(h_W=W-1\) coprime to 30; or
* \(W\equiv7\bmod8\), with \(h_W=(W-1)/2\) coprime to 30.

Both 15 and 80 are allowed, with odd shifts 7 and 79. Let \(R=\operatorname{lcm}_{W\in\mathcal W}h_W\).

For **every** \(k\ge2\) and \(L\ge1\) there is an effectively findable positive odd M and a list of \(3L\) distinct primes such that, with \(P=2^k M\), the following holds simultaneously:

Choose any integers \(A\ge1,\ B,C\ge0\), not all even. Put
\[
                  X=(2^A3^B5^C Z^4)^P
\]
where Z is any positive integer prime to those \(3L\) primes (one may simply take \(Z=1\)). Then **for each** \(W\in\mathcal W\), the number \(N=1+WX\) admits at least \(2^{L-1}\) distinct unordered splits of \(4/N\) into three distinct positive unit fractions. Each counted split uses one and the same shift \(W-1\) within that input. The same divisor choices work across the list.

For \(Z=1\), the assertion applies to offsets \(a=PA,\ b=PB,\ c=PC\) in the three-generator semigroup, i.e. positive a and nonnegative b,c satisfying
\[
        M\mid a,b,c,\qquad \min(v_2(a),v_2(b),v_2(c))=k
\]
with \(v_2(0)=+\infty\). In particular with \(W=15\) this gives \(N=1+2^a3^{b+1}5^{c+1}\); with \(W=80\) it gives \(N=1+2^{a+4}3^b5^{c+1}\).

An optional coarse quantitative bound with an absolute exponent is
\[
                M\ \le\ (C_{\mathcal W}\,2^{2081k}L^{2084})^L .
\]
The constant depends on the fixed W-list, not on k, L or the input exponents. It is not intended for practical computation. For a fixed finite range of levels one can also take the lcm of the corresponding odd periods to preserve the conclusions throughout that range, using the prime lists appropriate to each level. Crucially, this is not one finite certificate for all levels.

## 2. Three blocks of sign witnesses

We require L primes in each row below, all \(q\equiv-1\bmod R\):

|Row|\(q\) modulo a power of two|\(q\bmod3\)|\(q\bmod5\)|extra condition|
|---|---|---|---|---|
|A|\(1+2^{k+2}\bmod 2^{k+3}\)|1|1|\(2^{(q-1)/4}\equiv-1\bmod q\)|
|B|\(1+2^{k+1}\bmod 2^{k+2}\)|2|1|none|
|C|\(1+2^{k+1}\bmod 2^{k+2}\)|1|2|none|

The blocks are disjoint by their congruences. Existence, including the only non-elementary ingredient in the A row, is proved below. For the moment just assume a checked list. Write \(q-1=2^{v_2(q-1)}m_q\) and take \(M=\operatorname{lcm}_q m_q\), so \(M/m_q\) is odd.

All primes in the table are \(1\bmod8\). Thus \(2\) is a square, and quadratic reciprocity gives the signs of 3 and 5 directly from the columns. In B, they are \(-1,+1\), and in C they are \(+1,-1\), respectively. The exponent P is an odd multiple of \((q-1)/2\) for both rows. Consequently:

* If B is odd, every prime in row B divides \(X+1\).
* If B is even and C is odd, every prime in row C divides \(X+1\).
* If B and C are even, A must be odd. In row A, P is an odd multiple of \((q-1)/4\), and \(2^P\equiv-1\). Both 3 and 5 are squares. Since B and C are even, \(3^{BP}\equiv5^{CP}\equiv1\). Thus all primes in row A divide \(X+1\).

The factor \(Z^{4P}\) is 1 modulo every listed prime because \(q-1\mid4P\). For the chosen row any odd-cardinality subset has product Q satisfying
\[
          Q>1,\quad Q\mid X+1,\qquad
          Q\equiv-1\bmod R,\quad Q\equiv1\bmod8 .
\]
The products are all distinct and number \(2^{L-1}\).

## 3. Exact denominator formulas

For a fixed W write \(s=W-1\).

**If \(4\mid W\):** \(K=(N+s)/4=(W/4)(X+1)\), \(H=K/Q\), \(t=(Q+1)/s\) are positive integers. Use
\[
                          (K,\ NHt,\ NHtQ).
\]
The last two reciprocals add to \(s/(NK)\). Since \(N>s\), one has \(N(Q+1)>sQ\), giving strictly increasing entries. The quotient of the largest two recovers Q.

**If \(W\equiv7\bmod8\):** \(s=2h_W\) and \(s\equiv6\bmod8\). Put \(f=W(X+1)/Q,\ d=(N+f)/(4s)\). The identity
\[
                        Q(N+f)=(Q+1)N+s
\]
has right side divisible by \(h_W\) and by 8, since \(N\equiv1\bmod8,\ Q\equiv1\bmod8\). Also \(\gcd(Q,4s)=1\), so d is a positive integer. The triple is
\[
                         (sd,\ sQd,\ NQd).
\]
The reciprocal identity is precisely \(4sQd=(Q+1)N+s\). The entries increase strictly as \(Q>1,\ N>s\), and the quotient of the smallest two recovers Q.

This proves the count without any permutation multiplicity.

## 4. Existence of the primes

Take a fixed prime \(\ell\nmid30R\) and a positive power J of \(\ell\) with \(\varphi(J)\ge L\), choosing the smallest such positive power so \(J\ll_{\mathcal W}L\). Impose L distinct reduced residue classes modulo J as extra labels in each row. This guarantees distinct primes. For B,C Dirichlet's theorem immediately applies to the combined reduced classes by CRT.

For A, let \(D=2^{k+3}\cdot15 RJ\), and let \(d\bmod D\) be the combined CRT class, so \(d\equiv1\bmod8\). Put
\[
  K_0=\mathbb Q(i),\quad \alpha=\sqrt[4]2>0,\qquad
  E_0=\mathbb Q(i,\alpha),\quad F=\mathbb Q(\zeta_D),\quad \mathcal L=E_0 F .
\]
The splitting field \(E_0\) of \(T^4-2\) has degree 8 over \(\mathbb Q\) by Eisenstein and reality of \(\mathbb Q(\alpha)\). Its group is nonabelian: complex conjugation inverts the order-four map \(\rho:\alpha\mapsto i\alpha,\ i\mapsto i\). Its central involution \(\rho^2\) fixes \(\mathbb Q(i,\sqrt2)=\mathbb Q(\zeta_8)\). This degree-four field is exactly \(E_0\cap F\): it is contained in both, and a larger intersection would make \(E_0\) a subfield of an abelian extension, impossible.

Thus \(\rho^2\) on \(E_0\) and \(\zeta_D\mapsto\zeta_D^d\) on F agree on the intersection and extend jointly to an automorphism \(\sigma\) of \(\mathcal L\). Its conjugacy class is a singleton because both restrictions are central and the restrictions determine the automorphism. Chebotarev gives an unramified rational prime q with this Frobenius. It has the requested CRT class. At a prime above q the Frobenius action gives \(\alpha^q\equiv-\alpha\); cancelling and using \(\alpha^4=2\) gives \(2^{(q-1)/4}\equiv-1\bmod q\). This proves the A condition. Searching the table by increasing q with exact primality and power tests therefore terminates for every k,L.

## 5. Optional growth bound

We use [J. Thorner and A. Zaman, *An explicit bound for the least prime ideal in the Chebotarev density theorem*, Algebra & Number Theory 11 (2017), Theorem 1.1 and equations (1-3), (1-6)](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-s.pdf#page=4). For a conjugacy class meeting an abelian subgroup with **fixed** fixed field K, their bound specializes to \(q\ll_K \mathcal Q^{521}\), where \(\mathcal Q\) is the maximum absolute norm of a character conductor of the abelian extension over K. This is unconditional. We work over \(\mathbb Q\) as ground field in that theorem; q is an ordinary rational prime.

In B,C the cyclotomic group itself is abelian and \(\mathcal Q\le D\), so \(q\ll_{\mathcal W}(2^k L)^{521}\). In A take the abelian subgroup \(\operatorname{Gal}(\mathcal L/K_0)\). It is abelian because its restrictions embed it in the product of the cyclic group of \(E_0/K_0\) and the abelian group of \(F/K_0\); it contains \(\sigma\). Its fixed field is \(K_0=\mathbb Q(i)\), independent of k,L.

For clarity on the conductor bound, let \(\mathfrak f_0\) be a fixed conductor modulus for \(E_0/K_0\). The compositum over \(K_0\) has conductor dividing \(\mathfrak f_0\, D\mathcal O_{K_0}\). Indeed a principal ray generator congruent to 1 modulo this product acts trivially on \(E_0\) by definition of \(\mathfrak f_0\). Its norm is 1 modulo D, so the corresponding principal ideal acts trivially on \(\zeta_D\) as well, by the cyclotomic Artin map over \(K_0\). Hence it acts trivially on \(\mathcal L\); there are no real-place conditions. Thus \(\mathcal Q\ll D^2\), giving \(q\ll_{\mathcal W}(2^kL)^{1042}\) in A.

Bounding the lcm M by the product of the odd parts \(m_q\), the three bounds contribute exponents \(1042+521+521=2084\) on L per three primes. Removing \(2^{k+2},2^{k+1},2^{k+1}\) from the corresponding \(q-1\)'s leaves exponent \(2084-3=2081\) on \(2^k\), with fixed factors absorbed into the constant. This proves the optional bound. The basic existence and split formulas in §§1–4 do not require these numerical exponents.

## 6. Small verifiable instance

For \(\mathcal W=\{15,80\}\), \(k=2,\ L=2\), a simultaneous sign certificate is

|row|primes|
|---|---|
|A|1699921, 3027121|
|B|129401, 262121|
|C|147097, 279817|

The odd lcm is \(M=225553600318950284484825\). The separate **adaptive-unbounded-signs-code.md** checks trial primality, the signs for all 56 nontrivial normalized exponent classes modulo 4 (those not all even), and the lcm without constructing these enormous inputs. It illustrates the sign certificate, not the proof of arbitrary k.