# An exact single-formula sieve at 17, and sharp density bounds

16 December 2026. Candidate proof with a small independent-of-CAS certificate. **Not** a proof of the unrestricted Erdős–Straus conjecture, a claim that the remaining numbers have no split, or a priority claim. The polynomial classification below is a divisor-test reformulation of the degree-one analysis in S. E. Salez, [arXiv:1406.6307](https://arxiv.org/pdf/1406.6307), §§2.1–2.3; we include the argument and the finite search bounds so the exact scope is checkable. The support bound in §4 is a further argument, needed because a rational formula can work on some inputs of an arithmetic progression without working on all.

## 1. What the certificate proves

Set \(M=4\,084\,080=16\cdot3\cdot5\cdot7\cdot11\cdot13\cdot17\). Say that \(N\) is **inert at 17** here if \(N^8\equiv-1\bmod17\), i.e. it is a quadratic nonresidue modulo 17. No primality assumption on N. Consider each progression
\[
                   P(T)=M T+r,\qquad T=0,1,2,\ldots,
\]
with \(1\le r<M\), \((r,M)=1\), \(r\) inert at 17. There are **368,640** such reduced progressions.

* On **368,604** of them there is one fixed triple of polynomials in \(\mathbb Z[T]\) giving positive integer denominators for \(4/P\) throughout the progression.
* The remaining **36** progressions (exactly 1 in 10,240 of these reduced classes) have no such triple. In fact the **maximum fraction** of their inputs solved by one fixed triple of rational functions, optimized separately on each progression, is as follows:
  * maximum **1/2** on 12 classes:
    \(168169,539449,825049,1461769,1833049,2090089,2395849,2461369,2681449,3052729,3095401,3723721\);
  * maximum **1/3** on 22 classes:
    \(231001,353809,416641,419329,602281,639409,1010689,1053361,1681681,1801801,1901761,1987441,2173081,2210209,2273041,2458681,2581489,2867089,3843841,3875089,3943801,4029481\);
  * maximum **1/5** on the two classes \(48049,3503809\).
* These maxima are the same for natural density in T and for relative natural density among the **prime** values \(P(T)\). A formula may be any single triple of rational functions in T (equivalently in N); no denominators need be prescribed. The success criterion is positive integers satisfying the reciprocal identity. Requiring distinctness gives the same maxima.
* Six of the 12 half-classes have splits on **both** parities, so two fixed formulas suffice, and one cannot do it. They are \(1461769,1833049,2090089,2461369,3095401,3723721\). The class \(231001\) needs exactly three fixed formulas; one per residue of T modulo 3 works. On the other 29 classes the minimal number of formulas to cover all inputs, **if finite**, is strictly greater than the reciprocal of the indicated maximum.
* Consequently **every** N inert at 17 has a split except possibly when \(N\bmod M\) belongs to those 29 classes. Even the initial 36 require
\[
 N\equiv1\bmod7,\quad N\bmod17\in\{5,7\},\quad
 N\text{ a nonzero square modulo both }11\text{ and }13 .
\]
In particular, being a nonsquare at 17 and at **either** 11 or 13 suffices, as does being a nonsquare at 17 with \(N\not\equiv1\bmod7\). These are only sufficient conditions. No assertion concerns density among **all** integers, nor are the remaining classes alleged to be counterexamples.

The counts refer only to reduced residues. For \((N,M)>1\), an even N is handled by \((h,h+1,h(h+1))\) with \(h=N/2\); \(N=2\) is not inert at 17. Otherwise scale a checked split for an odd prime divisor of M by \(N/q\). The small seeds and distinctness are addressed below.

Run the accompanying plain Python with assertions enabled:

    python3 2026-12-16-pointwise-verify_inert17.py

## 2. A finite criterion for integral polynomials

In this section allow any \(P=mT+n\) with \((m,n)=1,\ 4\mid m,\ n\equiv1\bmod4,\ m,n>0\). We seek a triple with coefficients in \(\mathbb Z\) and positive leading coefficients.

**D.** For \(s\equiv3\bmod4,\ s\mid m\), let \(k=(s+1)/4\). If \(d\mid k^2\) and \(4nd\equiv-1\bmod s\), set
\[
 g=(k,d),\quad A=k/g,\quad C=d/g,\quad D=g/C,\quad B=(PC+A)/s .
\]
Here \(C\mid g\) by prime exponents; \(PC+A\equiv0\bmod s\) since \(4k\equiv1\), so \(B\in\mathbb Z[T]\). Use \((ABD,PACD,PBCD)\), by \(4ABCD=A+B+PC\).

**K1, K2, J2.** Put \(K=(P+s)/4,\ J=(sP+1)/4\), with \(s>0,\ s\equiv3\bmod4\). For the K rules take H=K, for J take H=J. For any positive-leading divisor \(t\mid H^2\) in \(\mathbb Z[T]\), put \(v=H^2/t\). The rules are polynomial congruences, i.e. divisibility of all coefficients.
\[
\begin{array}{c|l|l}
&\text{condition mod }s&\text{denominators}\\ \hline
K1&4t=-1 & K,\ P(K+Pt)/s,\ (PK+v)/s\\
K2&t=v=-K& K,\ P(K+t)/s,\ P(K+v)/s\\
J2&t=v=-J& PJ,\ (J+t)/s,\ (J+v)/s
\end{array}
\]
In K1 the first condition implies \(v\equiv-4K^2\equiv-PK\). For each row the congruences give integrality. For the K rows the last two denominators y,z satisfy \((sy-PK)(sz-PK)=(PK)^2\), giving the required remainder \(s/(PK)\); for J, \((sy-J)(sz-J)=J^2\), giving \(s/J\). All displayed constructions are positive at every \(T\ge0\).

### Why nothing is missing for polynomial identities

The primitive linear P is prime in the unique-factorization domain \(\mathbb Z[T]\). Clearing a split shows P divides at least one denominator. It cannot divide all three, since then 4 would be a sum of three positive unit fractions for large T. Remove one P from each divisible denominator. In the equivalent identity for 4 the three new numerators are 1 where this happened and P elsewhere; each numerator is coprime to its own new denominator.

Take L the positive-leading lcm of the new denominators, and \(a,b,c\) the quotients of L by them, ordered so the first two have equal numerators. These quotients are pairwise coprime: a prime dividing two cannot divide the third by the lcm, and the cleared identity forces it to divide the third numerator, whereas it divides the third denominator. Write \(L=abcd\), and interchange the first two so \(\deg a\ge\deg b\). Then
\[
 4abcd=a+b+Pc\quad(O),\qquad\text{or}\qquad
 4abcd=P(a+b)+c\quad(T).
\]
In either case \(c\mid a+b\); for (T), P cannot divide L since the first two denominators are coprime to P, so otherwise both a and b would be divisible by P.

In (O), \((4bcd-1)a=b+Pc\). If b,c,d are constant then \(s=4bcd-1\mid m\) since \((c,s)=1\); row D applies with its test divisor \(c^2d\). Otherwise, taking degrees gives \(\deg(abd)=1\): the right-hand degree must be \(1+\deg c\), since the alternative \(\deg b\) would force a,c,d constant and hence also b constant. Thus b is constant and \(\deg a+\deg d=1\). Since \(\deg c\le\deg a\) and bcd is not constant, \(\deg c=\deg a\). Hence \(s=(a+b)/c=4abd-P\) is positive constant, \(K=abd\), giving K2 with \(t=a^2d\).

In (T), set \(E=(a+b)/c,\ F=4bcd-P\), so
\[
 4abd=PE+1,\quad Fa=Pb+c,\quad FE=4b^2d+1.
\]
Since \(\deg c\le\deg a\), degrees give \(\deg(bcd)=1\), so F is constant or linear. If constant, take \(s=F\), K1 with \(K=bcd,\ t=b^2d\). If linear, evaluating the last identity at the real root of F forces d to be negative there; hence d is linear, b,c constant. Then a also is constant from \(Fa=Pb+c\). Take \(s=E\), J2 with \(J=abd,\ t=a^2d\). Each of these s is \(3\bmod4\) by the defining identity.

### Making those tests finite

For H=K or J its content is \(B=\gcd(H(0),m/4)\); in J the extra factor s in the slope is coprime to \(H(0)\). Always \((B,s)=1\): for K use \((m,n)=1\), and for J use \(4J\equiv1\bmod s\). By primitive factorization, every divisor t is \(d(H/B)^j,\ d\mid B^2,\ j=0,1,2\).

1. For \(s\mid m\), both \(H\bmod s\) and \(H/B\bmod s\) are constant units since s is odd. Test all d,j directly at \(T=0\); in K2 and J2 testing t suffices by inversion. Include \(B=1\) as well.
2. For \(s\nmid m\) in K1, \(j=1,2\) are impossible: the constant coefficient of \(4t\equiv-1\) forces d and \(H(0)/B\) to be units, and the coefficient of T then forces \(s\mid m/(4B)\). Thus \(j=0,\ s\mid4d+1\). In K2 and J2 exchange t,v to assume \(j=0\) or 1. At \(j=0\), K2 would force \(s\mid m/4\) and J2 gives \(s\mid4d+1\). At \(j=1\), primitivity of \(H/B\) gives \(s\mid B+d\).
3. For a constant d with \(s\mid4d+1\), reduce B to \(A=(B,d)\). Then \(d=A b\), \(b\mid A\), by prime exponents. In K1 we have \(P\equiv-s\bmod4A\); in J2, \(P^{-1}\equiv-s\bmod4A\). If \(s>2A\), set \(s'=(4d+1)/s\). This is \(3\bmod4\), at most \(2A\), and \(ss'\equiv1\bmod4A\). Exchanging K1 and J2 thus yields a valid new test with the same d. If \(s'\mid m\) it is already included in step 1; otherwise this gives the smaller bound.
4. For \(s\mid B+d\), write \(d/B=b/c\) in lowest terms, so \(A=bc\mid B,\ b\mid A,\ s\mid b+c\) and \(s\le A+1\le2A\). The divisor \(t=b^2(H/A)\) and its complement have sums with H divisible by s, since after factoring \(H/A\) the coefficients become \(b(b+c)\), \(c(b+c)\). This does not assume \(H/A\) is invertible modulo s.

Therefore after step 1 try each \(A\mid m/4\) and \(b\mid A\), with s the least positive residue of \(-n\) or \(-n^{-1}\bmod4A\), only when \(s\le2A\). Check \(s\mid4Ab+1\) or \(s\mid b+A/b\). This is exactly the checker's second stage. No unbounded search is hidden here.

## 3. The exact computation and distinctness

If \(n\equiv3\bmod4\), take \(k=(P+1)/4\) and the split \((k,Pk+1,Pk(Pk+1))\). Otherwise, among 96 reduced residues \(1\bmod4\) modulo 840, the tests at that modulus solve all but \(1,121,169,289,361,529\). These polynomials remain integral after refining the progression. On the resulting \(6\cdot2\cdot10\cdot12\cdot8=11\,520\) reduced classes modulo M inert at 17, the checker solves 9,856 by D, 801 by K1, 250 by K2, 577 by J2, leaving exactly the 36 listed. It explicitly includes **every** shift \(3\bmod4\) dividing M and the finite alternatives in §2. For each of these 36, it tests \(P(dT+j)\), \(0\le j<d\), in order \(d=2,3,4,5\) through the first d admitting any polynomial. Those d are precisely the denominators of the maxima in §1; the reason is §4, not just a finite guess.

For example, \(r=1461769\) uses K2 at \(s=119,t=96\) for even T and K1 at \(s=231,t=27200\) for odd T. At \(r=231001\), inputs \(T\equiv0,1,2\bmod3\) use, respectively, K2 with \(s=63,t=68\); K1 with \(s=63,t=17(K/34)^2\); K2 with \(s=1287,t=272\). Here K refers to the actual input and that row's shift.

For \(P\equiv1\bmod4\), polynomial identities on our reduced progressions cannot have identically equal denominators. Indeed a repeated denominator X, with third Y, gives
\[
             (4X-2P)(4Y-P)=2P^2 .
\]
The positive-leading second factor must be \(P^j\) or \(2P^j\), \(0\le j\le2\). Modulo 4 this is impossible if \(P\equiv1\), while the explicit \(P\equiv3\) triple above is distinct at every positive input. Thus the formulas attain distinctness apart from at most finitely many inputs. In the two- and three-formula examples the displayed rows are always distinct: \(N>s\); in K1, \(y/z=Nt/K>1\), and K2 equality would force \(t=K\) and then \(s\mid2K\), impossible for the known unit K.

For numerical existence even at an isolated equality, suppose a split uses \(a,a\) when \(N\ge26\), so \(a\ge N/2\). Let \(h=\lfloor a/2\rfloor,\ b=h+1\), and put \(c=ab\) for odd a or \(c=hb\) for even a. Then \(2/a=1/b+1/c\), \(b<c\). The other original denominator cannot be b: otherwise \(2a+1\mid2a(a+1)\) or \(2h+1\mid4h(h+1)\). It cannot be c either: \(a+2\mid4\) or \(h+2\mid8\) would follow, impossible in this range. For small inputs just use the even rule or scale a checked odd prime split; the code finds and cross-multiplies distinct triples for every odd prime up to 23.

## 4. Why no single rational formula can cover a larger fraction

This argument works on **any** reduced linear progression \(P=mT+n\) whose slope is a positive multiple of M. The input T runs through nonnegative integers. A success at T means that a single fixed triple of rational functions is defined there and evaluates to a split in positive integers. Measure the fraction by upper natural density either among T or among those T for which \(P(T)\) is prime. For primes we use the standard [prime number theorem for arithmetic progressions](https://math.mit.edu/classes/18.785/2021fa/LectureNotes18.pdf#page=8), at the end of its discussion of Dirichlet density, **not** merely the infinitude of primes. In either setting each eligible residue of T modulo any fixed prime q has equal limiting weight: there are q for ordinary T, and for prime values there are q if \(q\mid m\), otherwise \(q-1\) (exclude \(P=0\bmod q\), up to a finite exception).

**Support lemma.** If the fraction is at least \(1/5\), either the given triple consists of integral polynomials, or all its successes, apart from at most finitely many, lie in one residue of T modulo **one** of \(2,3,5\).

Proof. Infinitely many successes make the equation an identity. One can assume each function has rational coefficients even if arbitrary constant coefficients were allowed: interpolate it in reduced numerator/denominator degrees using sufficiently many successful integer points. The associated equations are rational and define the reduced coefficient pair up to scalar by cross multiplication. Each function is polynomial, because the proper fraction in polynomial division tends to 0, whereas the polynomial part has bounded fractional denominator at integers. Thus a nonzero proper part would forbid all sufficiently large successes. The three polynomials are eventually positive and have degree at least 1 since every denominator exceeds \(P/4\) on successes. Some x has degree 1 by comparison at infinity.

If x has a coefficient denominator divisible by q in lowest common terms, its nonzero linear-or-constant numerator modulo q must vanish at successes. This gives one class, and density at least \(1/5\) forces \(q\in\{2,3,5\}\), since every prime below 19 divides M. So suppose \(x=\ell x_0\in\mathbb Z[T]\), with \(\ell>0\) its content and \(x_0\) primitive. Set
\[
 S=4x-P,\qquad U=Sy-Px,\qquad V=Sz-Px .
\]
Then \(UV=(Px)^2\), and U,V are positive at successes. Over \(\mathbb Q[T]\), therefore,
\[
 U=\kappa P^i x_0^j,\qquad
 V=\kappa' P^{2-i}x_0^{2-j},\qquad
 0\le i,j\le2,\qquad\kappa\kappa'=\ell^2 .
\]
This also holds for \(x_0=P\) by splitting an exponent from 0 to 4 between i,j. If either scalar has denominator divisible by q, integrality forces a zero of \(P x_0\bmod q\). At \(q\mid m\) there is at most one such residue, since P is a unit there. At \(q\nmid m\), \(q\ge19\), at most two residues are possible, too few even with denominator \(q-1\). We are thus done in that case. Assume both scalars integral.

If a remaining denominator polynomial, say y, has a coefficient denominator divisible by q, then \(S y=Px+U\) is integral. Gauss's lemma (or reduction modulo q after clearing the least common denominator) forces q to divide every coefficient of S. In particular q is odd since P is odd modulo 2. Also \(q\nmid\ell\) by primitivity of P, so both \(\kappa,\kappa'\) are q-units. Factor
\[
 S y=P^{\min(1,i)}x_0^{\min(1,j)} R,\qquad
 R=\ell P^{(1-i)_+}x_0^{(1-j)_+}
       +\kappa P^{(i-1)_+}x_0^{(j-1)_+}.
\]
Here \(u_+=\max(u,0)\), so \(\deg R\le2\). Write \(S_0,Y_0,R_0\) for primitive parts with positive leading coefficients. By Gauss,
\[
 S_0 Y_0=P^{\min(1,i)}x_0^{\min(1,j)} R_0 .
\]
Success requires \(Y_0(T)=0\bmod q\). Since \(4\ell x_0\equiv P\bmod q\), the right-hand product has at most three distinct roots modulo q. If \(q\nmid m\), even \(3/(q-1)\le1/6\) is too small.

Now \(q\mid m\), so P and \(x_0\) are constant units modulo q. We claim there is at most one zero of \(Y_0\) modulo q.

* If S is linear and not proportional to P, its primitive part is coprime to \(Px_0\) over the rationals and divides \(R_0\). Cancelling it leaves a polynomial of degree at most one times constant units modulo q. The quotient is primitive, so cannot reduce to zero identically.
* If S is constant or proportional to P, it suffices to see \(R_0\) has degree at most one after reduction modulo q. This is immediate except for the two shapes \(\ell P x_0+\kappa,\ \ell+\kappa P x_0\). In the constant case \(P x_0=P(P+S)/(4\ell)\). Its linear coefficient has q-adic valuation exactly \(v_q(m)\), since \(2n+S\) is a unit modulo q; its quadratic coefficient has valuation \(2v_q(m)\). In the proportional case \(x_0=P\), so the same valuations hold for \(P^2\). Multiplication by either q-unit scalar leaves these valuations unchanged. Removing the content therefore kills the quadratic coefficient modulo q.

This again forces one residue and \(q\in\{3,5\}\). The case of z follows by exchange. This proves the lemma.

Apply the lemma repeatedly, each time substituting \(T=qT'+j\) for the single allowed class. Because \(q\mid M\), the new progression is still reduced, the new slope still a multiple of M, and the relative density is multiplied by q in **either** setting. Since density starts at least \(1/5\), the product d of the extracted primes cannot exceed 5. Thus after finitely many steps the substituted triple consists of integral polynomials. The identity and eventual positivity then give success on that entire lifted class apart from finitely many points. In particular the original density is **exactly \(1/d\)**, and such a polynomial hit must occur in §2 for the lift \(P(dT+j)\).

Conversely a polynomial split on one such lift supplies rational functions of the original T by substituting \((T-j)/d\); the class has relative density \(1/d\) in either setting. This proves the maxima from the computed smallest d. If d formulas suffice to cover all large inputs when the maximum is \(1/d\), each must attain its maximum and they must cover all d residue classes, since each is supported on one such class up to finite exceptions. The checker records precisely when all d lifts work, proving the menu statements. A formula using additional nonrational operations, indexed root extraction, or an algorithmic search is **not** restricted by this conclusion.