# Almost all nonsquare residue classes resist every finite rational menu

16 December 2026. **Proof candidate; no priority claim.** This is a statement about fixed formulas, not a negative answer to Erdős–Straus. Indeed the primes used to separate the methods below have explicit positive splits. Arithmetic inputs: the degree-one polynomial classification (proved in §2 of the companion **pointwise-inert17** note, following [Salez, §§2.1–2.3](https://arxiv.org/pdf/1406.6307)), and the published pointwise Type I and Type II bounds of [Elsholtz–Tao, Proposition 1.7](https://arxiv.org/pdf/1107.1010).

## 1. The claim

Let q tend to infinity through odd primes. Of the \((q-1)/2\) quadratic nonresidues \(a\bmod q\), **at most**
\[
                             O(q^{3/5+o(1)})
\]
can admit a finite list of triples of rational functions of p which supplies a split \(4/p=1/x+1/y+1/z\) on every sufficiently large **prime** \(p\equiv a\bmod q\). Each list can be arbitrarily long but fixed, with no degree bound. Its choice between formulas may depend arbitrarily on the input. The same conclusion holds if we restrict the required primes further by \(p\equiv1\bmod L\) for **any** fixed L coprime to q (even L depending on q), or by requiring q to be their least positive quadratic nonresidue. The exceptional set in this assertion can be taken independent of L.

In the complementary classes we obtain more:

* For **each** finite menu there is a reduced subprogression of the given class on which it fails on every sufficiently large prime, although a **different** single formula supplies splits there.
* There is one increasing sequence of primes in the class, each with an explicit split and with q the least positive quadratic nonresidue, on which **each fixed rational formula** succeeds only finitely often. This quantifier order does not assert a single common cutoff for all formulas.

This differs from the familiar Schinzel obstruction at a locally square progression: the prescribed residue at q is a **nonsquare**, and the failed method may use finitely many different rational functions on finer progressions.

## 2. A local test at a profinite point

Let u be a q-adic unit nonsquare modulo q. Concretely this just means choosing one residue modulo \(q^j\) for every j, compatible on reduction, beginning with a nonsquare. Let \(\xi=\xi(u)\) equal this u at q and 1 at every other prime. Modulo each positive integer m, take the indicated q-power residue and 1 on the complementary factor of m by CRT. All such residues are units. Say there is a **polynomial hit at \(\xi\)** if there is a positive integer \(m\) and a positive \(n\equiv\xi\bmod m\) such that \(4/(mT+n)\) is the sum of reciprocals of three polynomials in \(\mathbb Z[T]\) with positive leading coefficients. We may refine to \(4\mid m\), hence \(n\equiv1\bmod4\), by following the same compatible residues; an integral affine substitution preserves the hit. In fact every finite congruence from a hit holds at \(\xi\), because \((\xi-n)/m\) is a well-defined compatible system of residues.

**Local criterion.** A polynomial hit exists if and only if some **positive odd** e and positive integers \(A,B,C,D\) all prime to q, with \(Q=q^e\), satisfy one of the following rows:
\[
\begin{array}{ll}
\mathrm{I}:&4ABCD=Q(A+B)+C,\qquad u\equiv-A/B\pmod {q^e},\\[2mm]
\mathrm{II}:&4ABCD=QA+B+C,\qquad u\equiv-B/C\pmod {q^{(e+1)/2}}.
\end{array}                                                     \tag{1}
\]
In particular, the distinct exponents for the two precision requirements matter.

**Sufficiency.** In both rows set
\[
               h=ABD,\qquad s=4h-1,\qquad K=(N+s)/4.
\]
A finite list of congruences holding at \(\xi\) may be imposed on the full progression \(N=mT+n\) by choosing m a common multiple and \(n\equiv\xi\bmod m\).

In I, \(sC=Q(A+B)\) gives \(s=Qr\) and \(Cr=A+B\), since \(q\nmid C\). Also \(q\nmid r\), since \(u\not\equiv1\bmod q\). Therefore
\[
                  \xi\equiv-A/B\bmod s :
\]
this holds modulo Q by hypothesis and modulo r because \(\xi=1\bmod r\). Take \(N\equiv1\bmod4h\), so \(h\mid K\). Then \(t=A^2D\mid K^2\) and \(4t\equiv A/B\equiv-N\bmod s\). Both t and K are units modulo s. Thus K2 from the companion note gives the integral-polynomial split
\[
                     K,\qquad N(K+t)/s,\qquad N(K+K^2/t)/s .
\]
One can enlarge m so all coefficient divisibilities also hold: e.g. take \(4hs\mid m\).

In II, \(sC=QA+B\) gives \(q\nmid s\) and \(u\equiv-s\bmod q^{(e+1)/2}\). Thus \(K\) can be made a multiple of \(h q^{(e+1)/2}\) by imposing \(N\equiv1\bmod4h\) and \(N\equiv-s\bmod q^{(e+1)/2}\). Now \(t=Q A^2D\mid K^2\), with \(4t\equiv QA/B\equiv-1\bmod s\). K1 gives the integral-polynomial split
\[
                     K,\qquad N(K+Nt)/s,\qquad (NK+K^2/t)/s.
\]
Again one can take \(4hs q^{(e+1)/2}\mid m\).

## 3. Necessity in the local criterion

Use the companion classification at a hit. There is an \(s\equiv3\bmod4\), \(s>0\), and put \(h=(s+1)/4\). Every positive divisor of a power of h has Jacobi symbol +1 at s: for an odd prime \(p\mid h\), \((p/s)=(-s/p)=1\); a factor 2 gives \(s\equiv7\bmod8\). We need just the following four tests, specialized at \(\xi\):

* D: \(4\xi d\equiv-1\bmod s,\ d\mid h^2\).
* K1: \(4t\equiv-1\bmod s,\ H=(\xi+s)/4\).
* K2: \(4t\equiv-\xi\bmod s,\ H=(\xi+s)/4\).
* J2: \(4t\equiv-1\bmod s,\ H=(s\xi+1)/4\).

In the last three cases, \(F\) is a **fixed** positive divisor of H, \((F,s)=1\), and \(t=d(H/F)^j,\ d\mid F^2,\ j\in\{0,1,2\}\). Divisibility here means at every prime; F may be the content from the polynomial classification. Only the residue of t is needed. For K2 or J2 one may exchange t with \(H^2/t\), since H is a unit modulo s. In both choices of H we have \(H=h\) at every prime other than q.

### 3a. When \(q\mid s\)

Write \(s=q^e r\), \(q\nmid r\), and \(z=\xi\bmod s\), thus \(z=u\bmod q^e,\ z=1\bmod r\). Here \(F\mid h\). It follows that \((z/s)=(-1)^e\) and every divisor of F has symbol +1 at s. Hence D requires e odd, J2 is impossible, K1 requires e odd and \(j=1\), K2 requires e odd and \(j=0\) or 2. These conclusions follow by taking Jacobi symbols, using \(4H\equiv z\) in the K rows and \(4H\equiv1\) in J2.

In each possible case there is a positive \(w\mid h^2\) with \(4w\equiv-z\bmod s\). Indeed:

* D: take \(w=h^2/d\).
* K1 with \(j=1\): take \(w=hF/d\), since \(zd/F\equiv-1\bmod s\); both w and \(h^2/w\) are integral by \(F\mid h,\ d\mid F^2\).
* K2: exchange to \(j=0\) if needed, then \(w=d\).

Write \(w/h=A/B\) in lowest terms, so \(AB\mid h\). Then \(4w\equiv A/B\bmod s\). Put \(D=h/(AB)\) and \(C=(A+B)/r\), integral since \(A/B\equiv-1\bmod r\). All four are q-units: for C this follows from \(A/B\equiv-u\not\equiv-1\bmod q\). Since \(4ABD-1=q^e r\), the first row of (1) follows.

### 3b. When \(q\nmid s\)

Now \(\xi\equiv1\bmod s\), so D is impossible and all remaining tests ask for \(4t\equiv-1\bmod s\). Write \(F=F_0 q^v,\ q\nmid F_0\); \(F_0\mid h\). Necessarily \(v\ge1\), by the Jacobi signs at s. This forces \(u\equiv-s\) (K) or \(u\equiv-1/s\) (J) modulo \(q^v\). Thus \(q\nmid h\), since \(u\not\equiv1\bmod q\), and \((q/s)=(-s/q)=-1\).

We claim that
\[
             4 q^e w\equiv-1\bmod s,\qquad
             w\mid h^2,\quad e\ \text{odd},\quad 1\le e\le2v.
\]
Since \(4H\equiv1\bmod s\), at \(j=2\) exchange divisors to reduce to \(j=0\): a divisor congruent to \(-1/4\) has complement \(H^2/t\equiv-1/4\) as well. This applies to K1 only **after** the present specialization, not at an arbitrary input. For \(j=0\), write \(d=q^e w\); the exponent is odd by the sign test. At \(j=1\) we have \(d/F\equiv-1\bmod s\). Either this ratio or its inverse has the form \(q^e A/B\), \((A,B)=1,\ AB\mid F_0,\ 0\le e\le v\). This follows prime by prime from \(d\mid F^2\). Its sign forces e odd; put \(w=h A/B\). This proves the claim.

Write \(w/h=A/B\) in lowest terms, \(D=h/(AB)\), \(Q=q^e\). Then \(C=(QA+B)/s\) is a positive integer and a q-unit. The identity \(sC=QA+B\) gives row II. Since \((e+1)/2\le v\), its marker is \(-B/C\) for K and \(-C/B\) for J; exchange B,C for the latter. This proves necessity.

## 4. Why almost all first digits fail

Each row yields a genuine positive split of \(4/Q\). In the notation of Elsholtz–Tao these are, respectively,
\[
 \mathrm{I}:\quad (QABD,\ BCD,\ ACD),\qquad
 \mathrm{II}:\quad (BCD,\ QABD,\ QACD).
\]
For I exactly the first denominator is divisible by Q, and the others are coprime to Q. For II exactly the last two are divisible by Q and the first coprime. **Parameter multiplicity is harmless**: the mark of I is minus the third denominator divided by the second, and in II it is minus the second divided by the third **after cancelling Q in each**. A given ordered triple yields at most one mark at the indicated precision. Write \(f_{\rm I}(Q),f_{\rm II}(Q)\) for the ordered counts with the prescribed positions as in that paper. For odd \(Q=q^e\) they bound the numbers of marks. Allowing a constant factor for permutations would make no difference.

A specified residue modulo \(q^j\) is a cylinder of weight \(q^{-j}\) in the uniform space of q-adic digits. This is just independent uniform digits in base q; alternatively use compactness for any proposed covering of a whole first-digit cylinder, take a finite subcover and count residues at the maximum depth. Thus if A first digits \(a\bmod q\) have **every** lift u hit, the union bound gives
\[
 A\le \sum_{\substack{e\ge1\\e\ {\rm odd}}}
       \left(\frac{f_{\rm I}(q^e)}{q^{e-1}}
       +\frac{f_{\rm II}(q^e)}{q^{(e-1)/2}}\right).
\]
By [Elsholtz–Tao, Prop. 1.7](https://arxiv.org/pdf/1107.1010), valid for **every** integer Q, these counts are at most \(O_\epsilon(Q^{3/5+\epsilon})\) and \(O_\epsilon(Q^{2/5+\epsilon})\), respectively. For \(0<\epsilon<1/10\) both tails from \(e=3\) onward are geometric, bounded by \(O_\epsilon(q^{-1/5+3\epsilon}+q^{1/5+3\epsilon})\). In particular
\[
 A\le f_{\rm I}(q)+f_{\rm II}(q)+O(q^{1/5+o(1)})
                       =O(q^{3/5+o(1)}).
\]
The same tail bound controls how many whole first-digit cylinders could be covered **without** a row at \(e=1\). We have not shown that one lift being hit means the whole class is covered, or that coverage on this one profinite slice suffices for a finite menu on the original primes.

## 5. From an unhit lift to primes with known splits

Choose a nonresidue a for which some lift u has **no** hit. Fix L coprime to q. For any increasing j large enough to include every prime dividing L, choose a prime \(r_j\equiv3\bmod4\) with \(r_j>j+q\), and choose \(p_j\) a prime satisfying
\[
 p_j\equiv u\bmod q^j,\quad
 p_j\equiv1\bmod L\prod_{\substack{\ell\le j,\ \ell\text{ prime}\\\ell\ne q}}\ell^j,
 \qquad p_j\equiv-1\bmod r_j .
\]
The three moduli (counting L times the product as one) are pairwise coprime and the class is reduced. Dirichlet's theorem gives arbitrarily large choices; take \(p_j\) strictly increasing and \(>2r_j\). The prime q is the least positive quadratic nonresidue modulo \(p_j\) for large j by reciprocity and \(p_j\equiv1\bmod8\). Yet with \(b_j=(p_j+1)/r_j,\ k_j=(r_j+1)/4\), the triple
\[
                        b_j k_j,\quad p_j k_j,\quad b_jp_j k_j
\]
has distinct positive entries and solves the equation by multiplication. The varying marker \(r_j\) is essential to this particular construction.

Suppose any one rational-function triple worked infinitely often on the sequence. As in §4 of **pointwise-inert17**, interpolation and polynomial division force rational-coefficient polynomials giving an identity. Let D clear their coefficients. For sufficiently large j, \(p_j\equiv\xi\bmod 8D\). At a success there, substituting \(p=p_j+8D T\) yields **integer-coefficient** polynomials, by binomial expansion about that successful input. This is a hit at \(\xi\), a contradiction. This proves the assertion for a single sequence simultaneously against all fixed formulas.

For the stronger per-menu statement, discard any formulas with only finitely many successes, then take a common coefficient denominator D for the remaining polynomial identities. All sufficiently large inputs in \(p\equiv\xi\bmod8D\) must miss every formula in the menu by the same substitution argument. Refine this class through \(\xi\) to impose \(p\equiv a\bmod q,\ p\equiv1\bmod L\), and also \(p\equiv1\bmod\ell\) at all primes \(\ell<q\). Now choose a **new** prime \(r\equiv3\bmod4\) outside this finite modulus and impose \(p\equiv-1\bmod r\). This is a reduced subprogression with infinitely many primes. The displayed split with fixed r solves them all beyond the harmless small boundary. Thus the obstruction concerns fixed menus only, even in a family with explicitly available Egyptian fractions.