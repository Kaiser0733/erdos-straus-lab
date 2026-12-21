# Algebraic equations do not evade the fixed-menu barrier

16 December 2026. Addendum to **pointwise-profinite-powers**, **pointwise-profinite-dense**, **pointwise-single-marker** and **pointwise-inert17**. This is a formula-class result, **not** a statement that any number lacks an Egyptian split. The proof below is elementary; the displayed counting exponent is chosen for a short proof, not claimed optimal.

## Scope and conclusion

An algebraic menu consists of finitely many triples of fixed nonzero polynomial equations
\[
             F_i(N,x_i)=0\quad (1\le i\le3)
\]
with complex coefficients. The solver can choose any triple and any branches yielding positive integers and the desired reciprocal identity. Roots of fixed index, algebraic functions and finite case distinctions are allowed. Systems with unbounded auxiliary integer searches or an identically unrestricted denominator are **not** included.

For each fixed menu, successes at \(1<N\le X\) are accounted for by finitely many rational-function triples, **apart from \(O_{\rm menu}(X^{4/5})\) inputs**. More precisely the rational triples can be taken from the linear-in-the-denominator factors of the menu itself. Therefore:

* The conclusion of **pointwise-profinite-powers** holds with *finite algebraic menu* in place of *finite rational menu*: at most \(O(q^{3/5+o(1)})\) nonzero nonsquares \(a\bmod q\) can admit such a menu covering all sufficiently large primes in that progression. In each complementary class, any one menu misses a relative density 1 of the primes in some reduced subprogression there on which an explicit rational split exists. This is a density-one miss, not necessarily absence of every sporadic hit on that subprogression.
* There is even one sequence of explicitly split primes in each complementary class on which **every** finite algebraic menu succeeds only finitely often (§3 below). The primes may be required to have q as least quadratic nonresidue.
* For a **single** triple of equations whose three coordinates are individually irreducible over the complex numbers, the single-formula density caps in **pointwise-inert17** and **pointwise-single-marker** still hold, with the same sharpness. A reducible equation can encode multiple rational branches, so it must count as a menu, not as one irreducible formula.

## 1. A small determinant estimate

Let \(F(T,Y)\in\mathbb C[T,Y]\) be irreducible with \(\deg_Y F\ge2\). Then
\[
 \#\{1\le n\le X:\ F(n,b)=0\text{ for some integer } |b|\le2n^2\}
                                     =O_F(X^{4/5}).
\]
If infinitely many real points occur then F is real up to scalar: otherwise F and its complex conjugate are distinct irreducible curves with only finitely many common points. This finiteness follows, for example, by taking a nonzero resultant in Y; only finitely many vertical fibers remain, and F cannot vanish identically on one. Thus assume real coefficients. Beyond the finitely many real zeros of the leading coefficient and discriminant in Y, all real roots are finitely many ordered smooth branches \(f(t)\). This follows from simple roots, local implicit functions, and continuity, as the number of real roots cannot change without a collision or loss of degree.

For a branch contributing unboundedly many inputs in question, \(|f(t)|\le2t^2\) for all sufficiently large t: equality with either boundary polynomial can occur only finitely often. Also \(f^{(4)}\) has fixed sign and is monotone for sufficiently large t. Indeed implicit differentiation represents derivatives of orders four and five as rational functions in \(t,f(t)\) with denominators powers of \(F_Y\). A numerator either vanishes on the entire curve, or has finitely many zeros there by the same resultant argument. If a derivative were identically zero on a branch, f would be polynomial there, giving a factor linear in Y, impossible.

It follows that \(|f^{(4)}(t)|\ll t^{-2}\). For clarity take step \(h=t/8\), using the four forward differences starting at t when \(|f^{(4)}|\) increases, or those starting at \(t-4h\) when it decreases. Their fourth difference is at most \(16\cdot2(3t/2)^2=72t^2\) in absolute value. The mean value theorem for repeated differences writes it as \(h^4 f^{(4)}(\theta)\) at an intermediate point, whose fourth derivative has magnitude at least the one at t. Thus the absolute implied constant \(72\cdot8^4\) suffices.

Partition \([R,2R]\), for R sufficiently large, into intervals of length at most \(H=R^{1/5}/4\). For five distinct integer arguments of integral points on this branch in one interval, consider the determinant with rows
\[
                           (1,n,n^2,n^3,f(n)).
\]
Its absolute value is the Vandermonde product times the absolute fourth divided difference. By polynomial interpolation and Rolle's theorem it is at most
\[
 H^{10}\frac{72\cdot8^4}{24R^2}<1.
\]
It is an integer, so it is zero. Consequently if there are at least four points in the interval, the cubic-or-lower interpolant through any four contains all the others. Substituting that interpolant g into F gives a nonzero polynomial \(F(T,g(T))\) of degree at most \(\deg_T F+3\deg_Y F\). Thus only \(O_F(1)\) points per interval. Summing the \(O(R^{4/5})\) intervals and then the dyadic blocks proves the claim.

## 2. Applying the estimate

Sort a split as \(x\le y\le z\); there are only six possible permutations of the equations. Then
\[
 x\le3N/4,\qquad
 y\le\frac{2Nx}{4x-N}\le\frac32N^2,
\]
since the positive integer \(4x-N\) is at least 1. Factor each equation over \(\mathbb C[T,Y]\), ignoring factors in T alone that affect finitely many inputs. If either of the first two selected factors has Y-degree at least two, §1 applies. Otherwise x and y are fixed rational functions and
\[
                         z=\frac{Nxy}{4xy-N(x+y)}
\]
is fixed rationally as well. A zero denominator cannot occur at a successful evaluation. Unless the last selected factor is also linear in Y and agrees identically with that value, only finitely many successful inputs occur by substitution. This proves the menu decomposition, including arbitrary branch choices. Any rational function here giving integer values infinitely often is in fact a rational-coefficient polynomial by the interpolation and division argument of the earlier notes.

In any single fixed reduced progression, the \(O(X^{4/5})\) exceptions have zero relative density both among ordinary inputs and among primes by the [prime number theorem in arithmetic progressions](https://math.mit.edu/classes/18.785/2021fa/LectureNotes18.pdf#page=8). The density assertions thus follow directly from the rational-menu results.

## 3. One sequence against every fixed menu

There are only countably many irreducible complex curves with infinitely many integer points, up to scalar. Indeed the space of polynomials of total degree at most \(\deg F\) vanishing on all those points is one-dimensional: a nonproportional member would share infinitely many points with F but could not be divisible by F. That space is defined by linear equations with integer coefficients in a finite-dimensional space, so a finite subset suffices by rank, and its generator can be taken rational. This proves countability, without having to enumerate all complex coefficients.

Fix an unhit lift u supplied by **pointwise-profinite-powers**. Enumerate the relevant irreducible curves with Y-degree at least two. At step j choose the prime \(p_j\) in the reduced class specified in §5 of that note (or the class in **pointwise-profinite-dense**). In addition insist that none of the first j curves have an integer root of size at most \(2p_j^2\) at that prime. For this fixed j the excluded set is \(O_j(X^{4/5})\), whereas the eligible primes up to X are asymptotic to a positive constant depending on j times \(X/\log X\). Thus the primes can still be taken strictly increasing and large enough for the earlier explicit, distinct splits. This is a diagonal existence proof, not a fast prime generator.

If any fixed algebraic menu succeeded infinitely often, one fixed ordering and factor choice would succeed on an infinite subsequence. Neither of the two smaller denominators could lie on a nonlinear component: that component would have infinitely many integer points and so occur at a finite position in the enumeration. Thus the smaller two denominators, and hence the third, give one fixed rational triple on infinitely many terms. This contradicts the unhit-lift construction.