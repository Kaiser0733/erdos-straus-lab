# Candidate square-root bound for three unit fractions

16 December 2026. This is an upper bound and a complete enumeration method, **not** a proof that any particular rational has a representation. No claim of priority, peer review, or a solution of Erdős–Straus is made.

## Statement

Let \(F_3(m,n)\) count positive integers \(X\le Y\le Z\) satisfying
\[
m/n=1/X+1/Y+1/Z.
\]
Repeated denominators are allowed. For all integers \(m,n>0\), the proposed bound is
\[
 F_3(m,n) \ll_\varepsilon n^\varepsilon \sqrt{n/m}\qquad(\varepsilon>0).
\]
In particular the number of representations of \(4/n\), even at composite inputs, is at most \(n^{1/2+o(1)}\). The proof also gives an expected \(O_\varepsilon(n^\varepsilon\sqrt{n/m})\) enumeration method when \(m\le3n\), using the classical randomized subpower-time integer factoring theorem. The bound for the number of triples does **not** use randomized factoring. Ordering or requiring distinct denominators only costs an absolute factor or reduces the count.

For comparison, [Elsholtz–Tao, Proposition 1.7](https://doi.org/10.1017/S1446788712000468) give exponents \(3/5,2/5\) on Types I and II and thus \(3/5+o(1)\) for prime inputs. [Elsholtz–Planitzer, Theorem 1 and Corollary 2](https://arxiv.org/pdf/1805.02945) give an upper bound and corresponding expected-time enumeration at \(n^\varepsilon(n^3/m^2)^{1/5}\) for general inputs; their paper also recalls the earlier \(n^\varepsilon(n/m)^{2/3}\) bound. The relative gcd and divisor reductions below are of that same classical kind. The key additional argument here is to anchor a two-variable congruence in a box and count the possible *differences* over all coefficient choices together.

## Normalization

Reduce \(m/n\) first; this preserves \(n/m\) and never increases \(n\). We may assume \(m\le3n\), else no solution exists. Write \(L=\sqrt{n/m}\ge1/\sqrt3\). All integers being factored will have size \(n^{O(1)}\), up to absolute constants. Indeed \(X\le3n/m\), the positive residual after \(1/X\) is at least \(1/(nX)\), hence \(Y\le2nX\), and \(Z\le nXY\). The ordinary divisor bound therefore permits \(n^{o(1)}\) choices from factoring any one of them.

For each triple put \(A=n/\gcd(n,X)\), \(X=nx/A\), and similarly \(B,y\) and \(C,z\). Fix the pattern \(A,B,C\), of which there are at most \(\tau(n)^3=n^{o(1)}\). We have \((A,x)=(B,y)=(C,z)=1\) and
\[
 mxyz=Ayz+Bxz+Cxy.
\]
At each prime the maximum valuation among \(x,y,z\) occurs at least twice: a strict maximum at \(x\), for instance, would make \(Ayz\) the unique term of lowest valuation among the four terms, impossible. Thus, for \(D=\gcd(x,y,z)\), removal of \(D\) leaves each prime occurring in exactly two entries with equal exponents, if it occurs at all. This gives the unique decomposition
\[
 x=Das,\quad y=Dbs,\quad z=Dab,
\]
where \(a,b,s\) are pairwise coprime positive integers. Consequently
\[
 mDabs=Ab+Ba+Cs,\qquad Ab\ge Ba\ge Cs
\]
by the ordering of the original denominators. In particular
\[
 A<mDas\le3A.
\]
Set
\[
 f=mDas-A,\qquad g=mDab-C.
\]
Both are positive, and
\[
 fb=Ba+Cs,\quad gs=Ab+Ba,\quad fg=mDBa^2+AC.
\]
For the last identity multiply \(fb=Ba+Cs\) by \(mDa\) and subtract \(Cf\). Since \(mDas>A\) and \(Ba\ge Cs\), we have \(mDBa^2\ge AC\), so \(fg\le2mDBa^2\).

Let \(U=\gcd(A,B)\), \(V=\gcd(B,C)\). We do **not** assume \(A,B,C\) pairwise coprime. From \(s\mid x\), \(b\mid z\) and the coprimalities above, \(U\mid g\) and \(V\mid f\). Also \(\gcd(ma,AC)=1\) since \(a\mid x,z\) and \((m,n)=1\). In particular \(ma\) is coprime to \(UV\).

## Four small cases

Each fixed value of any one of \(as,Ds,f,g\) costs at most \(n^{o(1)}\) completions with \(A,B,C\) fixed:

1. For \(as\), factor it into \(a,s\), then use \(f\mid Ba+Cs\). This gives \(b\) and \(D=(A+f)/(mas)\).
2. For \(Ds\), factor it into \(D,s\), then use \(f\mid AB+mDCs^2\), obtained by multiplying \(fb=Ba+Cs\) by \(mDs\). Recover \(a=(A+f)/(mDs)\), then \(b\).
3. For \(f\), factor \(mDas=A+f\), then recover \(b\) from \(fb=Ba+Cs\).
4. For \(g\), factor \(mDab=C+g\), then recover \(s\) from \(gs=Ab+Ba\).

Thus \(as\le L\) or \(Ds\le L\) contributes \(O(Ln^{o(1)})\). The same holds for \(f\le3mVL\) or \(g\le3mUL\) since
\(f\equiv-A\pmod m,\ V\mid f\) and \(g\equiv-C\pmod m,\ U\mid g\), each one class modulo \(mV\) or \(mU\) by CRT.

## Large case and lattice argument

We now have \(as,Ds>L,\ f>3mVL,\ g>3mUL\). Then
\[
 a<3A/(mL)\le3L,\qquad
 \frac{DB}{mUV}\le\frac{3AB}{m^2asUV}\le\frac{3n}{m^2as}<3L,
\]
using \(AB/U=\operatorname{lcm}(A,B)\le n\). In particular
\[
 f>maV,\quad g>maU,\quad fg\le 2mDBa^2.
\]

Partition \(f,g\) into dyadic boxes \([F,2F)\times[G,2G)\), only \(O(\log^2(2n))\) in total. For each \(a<3L\) in a box with at least one solution, choose one anchor \((f_0,g_0)\) there. For the count it may be a genuine solution. The algorithm below uses an easier anchor. Differences to any solution in the box have the form
\[
 f=f_0+maVv,\qquad g=g_0+maUw,\qquad v,w\in\mathbb Z,
\]
since \(f\equiv-A,\ g\equiv-C\pmod{ma}\) and \(V\mid f,\ U\mid g\). Subtract \(fg\equiv f_0g_0\equiv AC\pmod{ma^2}\), divide by \(ma\), and reduce modulo \(a\). This gives the **key divisor condition**
\[
  a\mid CVv+AUw.
\]
The coefficients \(CV,AU\) do not depend on \(a\). Moreover
\[
 (1+|v|)(1+|w|)\le\frac{4fg}{m^2a^2UV}
 \le\frac{8 DB}{mUV}\le24L.
\]
Here the dyadic intervals give \(|f-f_0|<F\le f\) and similarly for \(g\), while \(f>maV,\ g>maU\). There are \(O(L\log(2L+2))\) signed pairs in this hyperbolic box, including both coordinate axes.

For \(CVv+AUw\ne0\), each fixed pair gives \(n^{o(1)}\) choices of \(a\) by the divisor bound. Once \(a\), the box, and the pair are known, the designated anchor recovers \(f,g\). They in turn recover
\[
 D=(fg-AC)/(mBa^2),\quad s=(f+A)/(mDa),\quad b=(g+C)/(mDa).
\]
No extra multiplicity is lost.

The zero linear form must be treated separately. For each \(a\) and its anchor, every such solution has \(H=Cf+Ag=Cf_0+Ag_0\) fixed. But
\[
 H+2AC=mDa(Cs+Ab)=mDa^2(mDbs-B)>0.
\]
Thus \(D\mid H+2AC\) and there are \(n^{o(1)}\) choices for \(D\). For each choice \(fg=mDBa^2+AC\) is fixed and factoring gives at most \(n^{o(1)}\) choices for \((f,g)\). The zero form therefore costs \(O(Ln^{o(1)})\) over all \(a\), even if the anchor lies on a long line of integer pairs.

Summing over boxes and patterns proves the asserted estimate. Only divisor bounds and polylogarithmic losses occur. In particular, there is no assumption about the randomness of the prime, the factors, or the positions of the anchors.

## Enumeration, including how to find the anchors

First enumerate the divisor patterns and the four small cases above by the indicated divisor searches and CRT progressions. In every branch, reject nonpositive or nonintegral parameters and verify the original equation, ordering, pattern and required ranges exactly. Deduplicate outputs. All sizes and dyadic boxes can be bounded by the elementary polynomial bounds on \(X,Y,Z\); one can also use \(f\le 2A\) and \(g+C\le m z\le m Z\).

For a large-case box and a fixed \(a<3L\) coprime to \(AC\), we need only a **relaxed anchor** in this box satisfying
\[
 f_0\equiv-A\pmod{ma},\quad V\mid f_0,\quad
 g_0\equiv-C\pmod{ma},\quad U\mid g_0,\quad
 f_0 g_0\equiv AC\pmod{ma^2}.
\]
There is no requirement that it give a genuine triple. If no such pair exists, there cannot be a solution for this \(a\) in this box. If one exists, every argument above still holds: the difference bounds use the box and the genuine \(f,g\), and \(H\) in the zero case only uses the anchor's two coordinates.

By CRT choose any representatives \(F_*,G_*\) of the first four conditions, not necessarily in the box. Set \(f_0=F_*+maVt,\ g_0=G_*+maUz\); the box restricts \(t,z\) to integer intervals. The product condition becomes
\[
 CVt+AUz\equiv(F_*G_*-AC)/(ma)\pmod a.
\]
The right side is integral. As \((AU,a)=1\), this is \(z\equiv Rt+S\pmod a\) for computable integers \(R,S\); when \(a=1\) the congruence is vacuous. The number of pairs in \(l\le t\le h,\ l'\le z\le h'\) is
\[
 \sum_{t=l}^h\left(
 \left\lfloor\frac{h'-Rt-S}{a}\right\rfloor-
 \left\lfloor\frac{l'-1-Rt-S}{a}\right\rfloor\right).
\]
Both floor sums take polylogarithmic time. In detail, translate the lower index to zero, put \(T(N,M,P,Q)=\sum_{i=0}^{N-1}\lfloor(Pi+Q)/M\rfloor\), and reduce \(P,Q\) modulo \(M\), adding their quotient contributions using \(\sum i=N(N-1)/2\). For \(0<P<M,\ 0\le Q<M,\ N>0\), let \(J=\lfloor(P(N-1)+Q)/M\rfloor\). Counting the levels \(1,\ldots,J\) gives
\[
 T(N,M,P,Q)=NJ-T(J,P,M,M-Q+P-1).
\]
After reductions the cases \(N=0,\ P=0\) or \(J=0\) give zero. The moduli follow Euclid's algorithm. Binary search the first \(t\) with a nonempty prefix of pairs, and choose the first permitted \(z\). This supplies a deterministic anchor in polylogarithmic time.

Store the anchors indexed by \(a\) for this box. For each stored anchor, enumerate the zero case from divisors of \(H+2AC\) as above. Then **just once per box and pattern**, not once per anchor, enumerate signed differences with \((1+|v|)(1+|w|)\le24L\). If \(CVv+AUw\ne0\), enumerate divisors \(a\) of its absolute value having stored anchors. Reconstruct and verify. This exhausts the large case.

There are \(O_\varepsilon(Ln^\varepsilon)\) elementary candidates and factorizations of integers of size \(n^{O(1)}\) throughout, allowing any fixed \(\varepsilon>0\) and absorbing polylogarithms. The usual unconditional expected \(n^{o(1)}\) factoring bound (H. W. Lenstra Jr. and C. Pomerance, *A rigorous time bound for factoring integers*, JAMS 5 (1992), 483–516; also the algorithmic input of Elsholtz–Planitzer's Corollary 2) proves the claimed expected-time estimate. All checks can use integer arithmetic; compare squared positive quantities to handle \(L\). This is an asymptotic enumeration result, not necessarily a competitive constant-factor implementation.

## Finite implementation check

The accompanying Python 3.9+ script, `2026-12-16-anchor-audit.py`, uses trial factoring for small test inputs. It compares two independent searches:

* Directly loop over the first denominator \(X\), reduce the remaining two-term fraction to \(r/R\), and enumerate factors of \((rY-R)(rZ-R)=R^2\).
* Enumerate the four small cases and all admissible large-case boxes using the relaxed anchors, the zero-form reconstruction and the signed nonzero-form search. The direct calculation does not supply the boxes.

For the 5,208 reduced inputs \(1\le n\le75,\ 1\le m\le3n\), both methods returned exactly the same 41,857 sorted triples. The second method visited 12,689 boxes and found 42 large-case triples: 40 identical to their relaxed anchor and two with nonzero difference forms. Example: \(1/37=1/64+1/88+1/26048\) has \((a,f,g)=(8,27,703)\) with relaxed anchor \((19,999)\) and \((v,w)=(1,-1)\). The form is \(1-37^2=-1368\).

To test branches normally absorbed by small cases, the script also forces both signed axes and a shifted-zero solution through the box routine. For instance \(1/15=1/36+1/40+1/72\) gives \((f,g)=(7,19)\), \((f_0,g_0)=(4,22)\) and \((v,w)=(1,-1)\), but this time \(CVv+AUw=0\). The finite audit tests the implementation, not the proof or runtime exponent.

## Optional refinement: a parallel-line bound

Fix a pattern, a particular \(a\), and a dyadic box for \(f,g\). Let \(D\le D_{\max}\) throughout the solutions under consideration. In this box the number of solutions is
\[
 \ll_\varepsilon n^\varepsilon\left(1+\sqrt{\frac{D_{\max}B}{maUV}}\right).
\]
This argument is independent of the large-case cutoffs. It can save substantially when a single \(a\) has a large admissible area, but it does not by itself improve the worst-case exponent.

Proof. If nonempty, choose an anchor. The differences \(v,w\) satisfy the lattice congruence \(CVv+AUw\equiv0\pmod a\), with each coefficient a unit mod \(a\), and lie in a rectangle of side lengths \(P=F/(maV)\) and \(Q=G/(maU)\). Write \(R=\sqrt{PQ/a}\). There is a cover by \(O(1+R)\) parallel lines of polynomially bounded integer coefficients:

* If \(P\le R\) or \(Q\le R\), use lines of constant first or second coordinate.
* Otherwise consider the integer box from \((0,0)\) to \((\lfloor P/R\rfloor,\lfloor Q/R\rfloor)\). It contains more than \(a\) points, since \((P/R)(Q/R)=a\). Two give the same residue of the linear form modulo \(a\). Subtract to get a nonzero vector \((v_*,w_*)\) in the lattice with \(|v_*|\le P/R,\ |w_*|\le Q/R\). For any lattice point \((v,w)\), its determinant \(v_*w-w_*v\) is a multiple of \(a\) by the congruence and invertibility of \(AU\). In the solution rectangle it ranges over an interval of length at most \(2PQ/R=2aR\), as required.

On each line \(r f+t g=h\), with integer coefficients and \((r,t)\ne(0,0)\), we have \(D\mid h+rA+tC\). If nonzero, the divisor bound and \(fg=mDBa^2+AC\) give \(n^{o(1)}\) completions. If zero then \(rs+tb=0\); coprimality fixes the positive pair \(s,b\) uniquely if it exists, and then the original equation fixes \(D\). Finally \(PQ/a\le 2D_{\max}B/(maUV)\) by the product bound. This proves the refinement.

## Additional comparison and four-term corollary

[Elsholtz–Planitzer (2021), equations (3)–(4)](https://arxiv.org/pdf/2012.05984) restate the two earlier three-term estimates. Their paper focuses on four or more terms. A more recent public [Lean project on Erdős problem 148](https://github.com/abc1203/lean-math-results/blob/b6005e248d46ae803d9696d3b3f914c91ae4751c/erdos-148/below-3-16/WRITEUP.md) concerns four, five and longer sums. Its authors describe its status as unrefereed. Neither source is evidence that this candidate is new.

For four terms put \(u_*=m-(n\bmod m)\), the first positive value of \(mX-n\). The three-term candidate immediately implies
\[
 F_4(m,n)\ll_\varepsilon n^\varepsilon
 \left((n/m)^{3/2}+\frac{n}{\sqrt{m u_*}}\right).
\]
Indeed the first denominator satisfies \(n/m<X\le4n/m\). The three remaining terms represent \((mX-n)/(nX)\), so their count is bounded by \(O_\varepsilon(n^\varepsilon n/\sqrt{m(mX-n)})\). Summing \(mX-n=u_*+jm\) yields a first term \(u_*^{-1/2}\) and remaining sum \(O(\sqrt n/m)\) before multiplication by \(n/\sqrt m\). This corollary is not uniformly stronger than the later four-term Lean estimate.
