# One rational formula, one fixed nonsquare marker

16 Dec 2026. Candidate theorem; no novelty claim. This strengthens the obstruction side of the elementary formula search, **not** the unsolved existence claim. The background obstruction for integral-polynomial identities on square progressions is Schinzel's theorem, as in [Salez, §2.2](https://arxiv.org/pdf/1406.6307). Here we allow one rational-function triple with arbitrary degrees, any denominators, and success on just a subset, not necessarily on a whole progression.

## 1. Statement

Let \(m>0,\ 8\mid m,\ \gcd(m,n)=1\), and suppose n is a square modulo m. Put \(P(T)=mT+n\), \(T\in\mathbb Z_{\ge0}\), excluding \(P(T)\le1\). Fix **one** triple \(x,y,z\) of rational functions of T. Success means all three take positive integer values and
\[
                  4/P=1/x+1/y+1/z .
\]
If there are infinitely many successes, there exist **one fixed odd prime** \(q\nmid m\) and **one fixed quadratic nonresidue** \(a\bmod q\) such that **every** success satisfies
\[
                        P(T)\equiv0\ \text{or}\ a\bmod q .
\]
These markers may depend on the formula. In particular one formula cannot choose a new prime independently for each successful input. For primes \(P(T)>q\), only the single nonsquare class is available.

For the smallest prime \(q_0\nmid m\), this bounds the success fraction by \(2/q_0\) among all T and \(1/(q_0-1)\) among prime inputs in the progression. **Both maxima are attained by the same triple** if \(q_0\equiv5\bmod6\). More generally this holds if \(q_0+1\) has a divisor \(s\equiv3\bmod4\). The counting claims concerning primes use the standard [prime number theorem for arithmetic progressions](https://math.mit.edu/classes/18.785/2021fa/LectureNotes18.pdf#page=8) with fixed moduli. They concern natural densities relative to the indicated progression.

## 2. Initial reductions

Infinitely many successful evaluations force an identity. Rational functions with arbitrary constant coefficients can be taken over \(\mathbb Q\): interpolate from sufficiently many rational points of known numerator and denominator degree, using cross multiplication and the uniqueness of the reduced pair up to scale. They must be polynomials: in long division the proper part tends to zero but the polynomial part has bounded fractional denominator at integers. A nonzero proper part would forbid all sufficiently large successes. At any originally excluded removable poles we need not claim success. The polynomials are eventually positive. Every denominator exceeds \(P/4\) on successes; comparison at infinity shows one, say x, has degree 1.

Take a positive common denominator D of all coefficients of x,y,z. If some prime \(q\nmid m\) divides P at **all** successes, the theorem is trivial with any nonsquare a for that q. Otherwise there is a successful \(T_0\) with \(\gcd(P(T_0),D)=1\). Indeed, integrality of each polynomial is the simultaneous vanishing of its numerator after multiplication by D modulo each prime power exactly dividing D. For each such prime choose a successful argument where P is a unit; combine the choices by CRT, and take a sufficiently large representative so that positivity and definition hold. The same argument allows \(P(T_0)\) to be coprime to any additional fixed finite collection of primes.

Now \(P(T_0+DJ)=mD J+P(T_0)\) is reduced, and the substituted denominators have **integer coefficients**, by expansion about the successful \(T_0\). The constant \(P(T_0)\) cannot be a square modulo \(mD\), by Schinzel's obstruction. For self-containment, here is that step using the UFD reduction in §2 of the accompanying **inert17** note. Write \(L=mD J+P(T_0)\). A square constant residue would allow L to take arbitrarily large square values. At such a value, the positive integer parameters \(a,b,c,d\) of equation (O) or (T) there would give
\[
 \begin{array}{ll}
 (O):& L\equiv-4b^2d\pmod{4bcd-1},\\
 (T):& LE^2\equiv-4b^2dE\pmod{4bcdE-1},\qquad E=(a+b)/c .
 \end{array}
\]
The second follows by multiplying \(LE=4abd-1\) by E and inserting \(a=cE-b\). In either line the Jacobi symbol of the right-hand side is −1: each odd prime \(p\mid d\) (or \(p\mid dE\)) has \((p/s)=(-s/p)=1\) for the indicated odd modulus \(s\equiv3\bmod4\); a factor 2 there gives \(s\equiv7\bmod8\) so \((2/s)=1\). Both right sides are units. This contradicts a square.

At all primes dividing m, the unit \(P(T_0)\) is a square modulo arbitrarily high powers by lifting: an odd-prime unit square lifts by the invertible derivative, and a 2-adic unit square is characterized by the residue 1 modulo 8. At an odd prime outside m the same lifting applies to a unit square. Hence there is some **odd \(q\mid D,\ q\nmid m\)** where \(P(T_0)\) is nonsquare. For definiteness choose D the least common multiple of the reduced coefficient denominators, so some polynomial has a nonintegral coefficient at q.

It remains to prove the crucial strengthening: the successful arguments cannot spread over many nonzero residues at q, or else a different fixed prime provides the desired marker.

## 3. Local rigidity and the one exceptional shape

Write \(x=\ell x_0\) with positive rational \(\ell\) and primitive integral linear \(x_0\). Put
\[
 S=4x-P,\qquad U=Sy-Px,\qquad V=Sz-Px.
\]
Then \(UV=(Px)^2\). These polynomials are positive at successes: e.g. \(S/(Px)=1/y+1/z\) gives \(U=Pxy/z>0\). Consequently
\[
 U=\kappa P^i x_0^j,\quad V=\kappa'P^{2-i}x_0^{2-j},
 \qquad 0\le i,j\le2,\quad\kappa,\kappa'>0,\quad\kappa\kappa'=\ell^2.
\]
If \(x_0=P\), distribute the power from 0 to 4 between i and j.

Use q-integral to mean no factor q in the reduced denominator. A nonzero polynomial over the rationals has a normalized reduction modulo q: divide by the power of q at the minimum coefficient valuation and then reduce. This is a nonzero polynomial, and normalized reductions multiply by Gauss's lemma.

* If \(\ell\) is not q-integral, all successes have \(x_0=0\bmod q\), a single class since \(x_0\) is primitive and there is a successful argument. If either scalar \(\kappa,\kappa'\) is not q-integral, integrality of U,V on successes similarly forces \(x_0=0\bmod q\) whenever P is a unit. In either case that one allowed class must give \(P\equiv P(T_0)\), a nonsquare.
* Otherwise x, U, V have q-integral coefficients, and one of y,z, say y after exchange, has a nonintegral coefficient. Since \(Sy=Px+U\) has q-integral coefficients, S must vanish coefficientwise modulo q. Then \(\ell,\kappa,\kappa'\) are q-units, and \(4\ell x_0\equiv P\bmod q\). At a success the normalized reduction of y must vanish. Set
\[
 R=\ell P^{(1-i)_+}x_0^{(1-j)_+}+\kappa P^{(i-1)_+}x_0^{(j-1)_+},\qquad
 Sy=P^{\min(i,1)}x_0^{\min(j,1)}R ,
\]
where \(u_+=\max(u,0)\), so \(\deg R\le2\). At arguments with P a unit, neither P nor \(x_0\) can contribute a zero.
* If S is linear and not proportional to P, it divides R over the rationals because it is coprime to \(P x_0\). After cancellation only the normalized reduction of \(R/S\), of degree at most one, can vanish. If S is proportional to P then \(x_0=P\), and \(U=\kappa P^k\) with \(1\le k\le3\) by polynomiality of y and z. Thus y is a constant times \(\ell P+\kappa P^{k-1}\); removing a power of P leaves degree at most one. If S is constant and \(\deg R\le1\) the same one-class conclusion holds. In each of these cases the unique possible **nonzero** class of P at successes is the nonsquare \(P(T_0)\bmod q\), since \(q\nmid m\).

The only remaining shape is constant \(S=s\) and \(\deg R=2\), so \((i,j)=(0,0)\) or \((2,2)\). After exchanging y,z we have
\[
 x=(P+s)/4,\qquad U=k,\qquad V=P^2x^2/k,\qquad
                   s y=Px+k
\]
for a **positive integer** k; s is also a positive integer by any success, and \(s\equiv3\bmod4\). At this point use a success \(*\) where \(P_*\) is coprime to k, possible by the CRT step (or the theorem was trivial). Then \(k\mid x_*^2\), so \((k,s)=1\). As \(P_*^2\equiv-4k\bmod s\), the Jacobi symbol satisfies
\[
                             (k/s)=-1.
\]
If \(2\mid k\) then \(2\mid x_*\), so \(s\equiv7\bmod8\) because \(P_*\equiv1\bmod8\). Thus a factor 2 cannot be responsible. There exists an odd prime \(r\mid k\) with \((r/s)=-1\), i.e. \((-s/r)=-1\). Since \(P_*\equiv-s\bmod r\), this r does not divide m. At **every** success \(k\mid P^2x^2\); hence \(P\equiv0\) or \(P\equiv-s\bmod r\). This supplies the required one marker, possibly different from q. The proof is complete.

## 4. Sharpness and menus

Suppose \(s\mid q_0+1,\ s\equiv3\bmod4\). Write \(b=(q_0+1)/s\) and \(H=(P+s)/4\). The fixed rational triple
\[
                       H,\qquad bPH/q_0,\qquad bPH
\]
is a split exactly when \(P\equiv0\) or \(-s\bmod q_0\), since \(b<q_0\), \(4H=P+s\), and the last two reciprocals sum to \(s/(PH)\). The classes are distinct, and \((-s/q_0)=(q_0/s)=-1\) by reciprocity and \(q_0\equiv-1\bmod s\). Here \((q_0/s)\) is a Jacobi symbol even if s is composite. The denominators are distinct for all sufficiently large P. If \(q_0\equiv5\bmod6\), take \(s=3\). This proves the asserted sharp maxima.

For any finite menu of k fixed triples, finitely many sporadic successes may be ignored. Let \(c_q\) count distinct marked nonsquares for q among the remaining formulas. For each active q (\(c_q>0\)), \(c_q\le(q-1)/2\), and \(\sum c_q\le k\). By CRT and equidistribution at fixed moduli, the fractions **not covered** by the menu are at least
\[
 \prod_{\text{active }q}\!\left(1-\frac{c_q}{q-1}\right)
 \quad\text{among primes},\qquad
 \prod_{\text{active }q}\!\left(1-\frac1q\right)
 \prod_{\text{active }q}\!\left(1-\frac{c_q}{q-1}\right)
 \quad\text{among all inputs}.
\]
Finite sporadic successes cannot change this conclusion; the density exists since integral values of fixed rational-coefficient polynomials are periodic in the argument and positivity is eventual.

For a uniform version, list the primes outside m increasingly as \(q_1,q_2,\dots\); here \(q_1=q_0\) of the statement. Let \(w_i=q_i-1\), and choose r maximal with \(\sum_{i\le r}w_i/2\le k\). Put \(b=k-\sum_{i\le r}w_i/2\). The prime lower bound is at least
\[
                    2^{-r}\left(1-b/w_{r+1}\right).
\]
Indeed writing \(u_i=c_{q_i}/w_i\in[0,1/2]\), the bound \(\sum w_i u_i\le k\) forces \(\sum u_i\le r/2+b/w_{r+1}\): move mass into the cheapest weights up to capacity. For fixed total mass the product \(\prod(1-u_i)\) is minimized by concentrating it into entries of size \(1/2\) and at most one remainder, by pairwise transfer. For ordinary inputs multiply the bound by at least \(2/(k+2)\), since \(q_i\ge i+2\) and at most k primes are active.

For fixed m, \(q_i\sim i\log i\) implies \(r\sim\sqrt{8k/\log k}\). Hence in **both** settings the missed fraction is bounded below by
\[
                \exp\!\left[-(2\sqrt2\log2+o(1))\sqrt{k/\log k}\right].
\]
Here k tends to infinity **after** taking the relative density for each fixed menu; this is not a uniform finite-interval estimate for templates whose coefficients can change with the cutoff. The optimized lower bound is a relaxation to residue sets, not a claim that each allowed set can be realized by actual formulas.