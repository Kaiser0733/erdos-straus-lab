# Constructive companion to the eight-column bound

16 December 2026. A proposed exact enumeration algorithm; no implementation speed or priority claim. This note uses the notation of the eight-column determinant draft. The earlier anchor-audit script checks the square-root search, not this acceleration.

## Why the unknown points do not prevent enumeration

For reduced \(m/n\) with \(m\le3n\), the goal is an expected-time bound
\[
 O_\varepsilon\left(n^\varepsilon\min\{\sqrt{n/m},\,1+n^{11/17}/m\}\right)
\]
for listing all sorted triples. When \(m\le n^{5/17}\) use the separate anchor-lattice algorithm. In the other range enumerate the small cases as usual, and in the large case replace \(R\) by the integer \(\lceil n^{11/17}/m\rceil\). This can only strengthen the determinant inequalities since \(mR\ge n^{11/17}\). It costs at most an absolute factor. The ceiling is obtained by integer power comparisons, with no floating-point decisions. Dyadic \(X\) and each left endpoint \(I_0\) can be chosen rational with polynomial height.

We must produce the block relation \(A_0(f)+B_0(f)h=0\) without being given any actual solution pairs. The following fixed-dimensional lattice reduction does so.

Write \(x=I-\theta,\ z=K-\phi\), where \(\theta,\phi\) are the fixed fractional parts from the pattern; compute them by CRT. Define the row of monomials
\[
 B=(1,x,x^2,x^3,x^4,z,xz,x^2z).
\]
For a true solution the row is integral. Set \(t=I-I_0,\ w=IK-Q\) and let
\[
 E=K-Q\sum_{j=0}^4(-t)^j/I_0^{j+1}
       -w(1/I_0-t/I_0^2),\qquad
 C_0=(1,t,t^2,t^3,t^4,E,w,tw).
\]
The two rows are related by \(B=C_0 M\) for a computable rational matrix \(M\) with determinant 1. Indeed translation of powers is triangular unipotent, \(IK=w+Q,\ I^2K=tw+I_0w+QI\), and solving for \(K\) from \(E\) only adds other columns. All entries have polynomial height. Use the positive diagonal matrix
\[
 \Lambda=\operatorname{diag}\left(1,H,H^2,H^3,H^4,
 QH^5/X^6+2\eta H^2/X^2,\ 2X\eta,\ 2X\eta H\right).
\]
Its diagonal entries bound the absolute values of the corresponding coordinates of \(C_0\). By the same arithmetic as in the eight-column draft at \(c=1/100\),
\[
 \det(\Lambda M)=\det\Lambda
 \le18^{10}(4 c^{16}+8 c^{13})<10^{-12}.
\]
This estimate concerns only the **input data** and is available even for an empty block.

Apply [Lenstra–Lenstra–Lovász, Propositions 1.6 and 1.26](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf) with the standard \(3/4\) reduction to the lattice with basis **columns** of \(\Lambda M\), multiplying first by a common denominator and scaling the output back. Keep the unimodular transformation, or solve for its integer coefficient vector \(v\) afterwards. The reduced first vector \(b=\Lambda Mv\ne0\) satisfies
\[
 \|b\|_1\le\sqrt8\,\|b\|_2\le\sqrt8\,2^{7/4}(\det\Lambda)^{1/8}<1.
\]
The last inequality follows on taking eighth powers, since \(8^4 2^{14}10^{-12}<1\). Hence \(|Bv|=|C_0Mv|\le\|\Lambda Mv\|_1<1\) for every actual solution in the block. The integer \(Bv\) must vanish.

The coefficients of \(v\) are of polynomial height: \((\Lambda M)^{-1}\) has polynomial height by bounded dimension and the rational input heights, and the coordinates of \(b\) are bounded. The monomials in \(B\) are independent as polynomials, so \(Bv\) gives a nonzero polynomial in \(x,z\), hence in \(f,h\) after the affine substitutions and clearing denominators. Its bidegree is at most \((4,1)\) with the coefficient of \(h\) of degree at most 2 in \(f\).

## Recovering the actual points

Use Section 6 of the determinant draft as an algorithm:

1. Test the finitely many integer roots of the coefficient of \(h\), or of the remaining polynomial if that coefficient vanishes identically. Cancel common polynomial factors only after accounting for exceptional roots.
2. For a rational function with nonconstant denominator, use the polynomial Euclidean algorithm to compute a nonzero integer Bézout constant. Factor its absolute value. For every signed divisor, solve the bounded-degree equation that sets the denominator equal to that divisor.
3. For a polynomial graph use the exact cancellation of \((f+A)^j\) in Section 6. Enumerate divisors of \(qC\) or \(q C T_0(-A)^{2-j}\) as appropriate; handle the impossible negative-constant case by rejection.
4. For each recovered positive \(f\), factor \(A+f=mDas\), recover \(b\) from \(fb=Ba+Cs\), and check the pattern, ordering, original equation and block bounds exactly. Deduplicate results. Integer roots of bounded-degree polynomials of polynomial height can be found in polynomial bit time by standard polynomial factorization, or by the integer-root test against the nonzero constant term after removing any factors of the variable.

There are \(O(R)\) blocks per dyadic box, and only \(n^{o(1)}\) patterns and boxes. Every lattice has dimension 8 and costs \(\operatorname{polylog}(2n)\) bit operations. Integer factorizations of polynomial-height numbers use the unconditional expected subpower bound of [Lenstra–Pomerance, main theorem, p. 483](https://math.dartmouth.edu/~carlp/PDF/paper85.pdf). This gives the stated expected running time. No random assumption about solution positions is involved.

The lifts in the main proof also enumerate four or more terms in the corresponding upper-bound time for fixed length. In particular, iterating through the possible first denominators costs at most the corresponding bound; the first-term progressions and reductions are the same as in the counting argument. For very large \(m\) relative to \(n\), an implementation should reject \(m>jn\) after reading the input; the displayed bit complexities assume that trivial input-length issue is accounted for.

## Nonvacuous critical-range fixtures and exact audit

The companion `2026-12-16-determinant-audit.py` uses Python 3.9+ with SymPy 1.14 for exact matrices. It includes its own rational Gram–Schmidt and exact-rounding LLL loop in dimension eight. It verifies the determinant translation on 64 nonsingular integer matrices with different rational shifts, then tests genuine large-case solutions constructed as follows.

For sufficiently large multiples \(t\) of 3 put
\[
 c=t^2-1,\quad a=2t^{12}-t^{11}-t^{10}+t,\quad
 G=(a^2-1)/c,\quad m=3t^{10},\quad D=(G-1)/m,
\]
\[
 b=G-a,\quad s=1,\quad f=a^2-c,\quad n=(G-1)a-f.
\]
Here \(a\equiv1\pmod c\) and \(G-1=(a-t)(a+t)/c\). Since \(t^{10}\mid a-t,\ 3\mid a+t\) and \((c,3t^{10})=1\), \(D\) is integral. The identity
\[
 mDab-n(a+b)=fG-(G-1)a^2=a^2-cG=1
\]
proves that the ordered triple \((Da,Db,nDab)\) represents \(m/n\) and that \((n,mDab)=1\). Also \((a,b)=1\). Thus \(A=B=n,C=1\) is exact. These are general-numerator examples; they need not be primes or examples with numerator 4.

We have \(n\sim8t^{34}\), \(m>n^{5/17}\) eventually,
\[
 P=D\sim(4/3)t^{12},\qquad J=G/m\sim(4/3)t^{12},\qquad
 R\sim(8^{11/17}/3)t^{12},\qquad I\sim(4/3)t^{14}.
\]
Since \(8^{11/17}<4\), the difficult \(P,I,J>R\) case is nonempty for infinitely many input ratios. In fact \(I/R\) grows quadratically in \(t\).

The exact test at \(t=30,60,120,300\) produced denominators \(n\) of respectively 52, 62, 72, 86 decimal digits and block lengths with integer parts 8, 35, 139, 612. Each relation was produced from the block's public numerical data, without supplying the point coordinates to the LLL algorithm. In each selected block, one exact proximity hit was found by a direct scan and recovered via the relation, giving the expected \(s=1\) triple. The fixtures determine **which block to test**; this does not claim an end-to-end search over all blocks of such large inputs. The audit deliberately scans the recovered block's \(x\)-interval rather than implementing the fast resultant/divisor stage. It is evidence for the algebra and the lattice construction, not a proof of the asymptotic runtime.
