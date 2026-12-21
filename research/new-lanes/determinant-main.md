# Candidate elementary determinant bound for unit-fraction counts

**16 December 2026. Main version for independent review.** This draft strengthens the earlier reciprocal-lift argument. It uses an integer determinant, not an exponential sum. The two estimates for three terms are upper bounds. They **do not prove** that every \(4/n\) has a decomposition. No claim of priority, independent verification, or formal proof is made.

## 1. Target statements

Let \(F_j(m,n)\) be the number of nondecreasing \(j\)-tuples of positive integer denominators with reciprocal sum \(m/n\). Repeats are allowed. For fixed \(j\) the tuple count is finite, since the first denominator lies in \(n/m<X\le jn/m\) when \(j\ge2\), and every further positive remainder gives the same reduction. Use \(Y=n^2/m\).

The candidate estimates, for arbitrary \(\varepsilon>0\), are:

* For **reduced** \(m/n\),
\[
 F_3(m,n)\ll_\varepsilon n^\varepsilon
 \min\left\{\sqrt{n/m},\,1+\frac{n^{13/20}}m\right\}.
 \tag{1}
\]
* For reduced \(m/n\),
\[
 F_4(m,n)\ll_\varepsilon n^\varepsilon
 \left(Y^{1/2}+\frac{Y^{13/20}}m\right).
 \tag{2}
\]
For general \(m,n\), the second term can be replaced by \((Y/m)^{13/20}\).
* For arbitrary positive \(m,n\), for each fixed \(j\ge5\),
\[
 F_j(m,n)\ll_{\varepsilon,j} n^\varepsilon
 Y^{(13/10)\,2^{j-5}}. \tag{3}
\]
* Define \(u_0=1,\ u_{i+1}=u_i(u_i+1)\) and \(c_0=\lim_i u_i^{1/2^{i+1}}\). Then
\[
 \limsup_{j\to\infty}\frac{\log F_j(1,1)}{2^j\log c_0}\le\frac{13}{80}=0.1625. \tag{4}
\]
This also upper-bounds the distinct-denominator count in Erdős problem 148. For comparison, the [December 2026 one-sixth project](https://github.com/abc1203/lean-math-results/blob/b6005e248d46ae803d9696d3b3f914c91ae4751c/erdos-148/one-sixth/README.md) reports \(1/6\) and describes itself as Lean-verified but unrefereed. That project does not check this note.

In what follows, divisor bounds at polynomial height and powers of logarithms are absorbed in \(n^\varepsilon\). Each step may start with a smaller epsilon. Constants need not be uniform in the fixed number of summands in (3). There is nothing to count when \(m>jn\).

## 2. Normalization and three small coordinates

Take \((m,n)=1\) and a triple \(X_1\le X_2\le X_3\). Put \(A=n/\gcd(n,X_1),\ x=AX_1/n\), similarly \(B,y,C,z\). Then \((A,x)=(B,y)=(C,z)=1\) and \(mxyz=Ayz+Bxz+Cxy\). The maximum valuation of \(x,y,z\) at each prime occurs at least twice: if \(x\) alone had maximal valuation, \(Ayz\) would be the unique term of lowest valuation. Removing \(D=(x,y,z)\) therefore gives the unique decomposition
\[
 x=Das,\qquad y=Dbs,\qquad z=Dab
\]
with \(a,b,s\) pairwise coprime. For a fixed divisor pattern \(A,B,C\mid n\) we have
\[
 mDabs=Ab+Ba+Cs,\quad Ab\ge Ba\ge Cs,\quad A<mDas\le3A.
\]
There are \(n^{o(1)}\) patterns. All coordinates have polynomial height since \(X_1\le3n/m,\ X_2\le 2nX_1,\ X_3\le n X_1 X_2\) by bounding nonzero rational remainders from below.

Set
\[
 f=mDas-A,\qquad g=mDab-C,\qquad h=mDbs-B,\qquad
 U=(A,B),\quad V=(B,C),\quad W=(A,C).
\]
Then
\[
 fb=Ba+Cs,\quad gs=Ab+Ba,\quad ha=Ab+Cs,
\]
\[
 fg=mDBa^2+AC\le2mDBa^2,\qquad fh=AB+mDCs^2.
 \tag{5}
\]
The inequality follows from \(mDas>A,\ Ba\ge Cs\). Also \(V\mid f,\ U\mid g,\ W\mid h\), by cancellation using the coprimalities. In particular
\[
 P=Ds,\qquad I=f/(mV),\qquad J=g/(mU),\qquad K=h/(mW)
\]
each range in a fixed translate of the integers: the residues of \(f,g,h\) modulo \(m\) are fixed and \(m\) is coprime to \(UVW\).

Each single value of \(P,I,J,K\) has at most \(n^{o(1)}\) completions. For \(P\), factor it as \(Ds\) and use \(fh=AB+mDCs^2\), then recover \(a,b\). For \(I,J,K\), respectively, factor \(A+f=mDas,\ C+g=mDab,\ B+h=mDbs\); then recover the missing parameter by the other equations. Thus any one of these coordinates bounded by \(R\) costs \(O_\varepsilon((1+R)n^\varepsilon)\) solutions. The same one-value statement holds for \(as\): split it into \(a,s\), use \(f\mid Ba+Cs\), and recover \(D,b\).

We will need
\[
 PIJ\le\frac{2D^2s a^2B}{mUV}
 \le \frac{18 A^2B}{m^3UVs}
 =\frac{18 n^2}{m^3}\frac An\frac{AB}{nU}\frac1{Vs}.
 \tag{6}
\]
The last three factors are at most 1 since \(AB/U=\operatorname{lcm}(A,B)\mid n\). This already gives \(F_3(m,n)\ll_\varepsilon n^\varepsilon(1+n^{2/3}/m)\).

## 3. Square-root estimate, summarized here for completeness

Put \(L=\sqrt{n/m}\ge1/\sqrt3\). Remove \(as\le L,\ Ds\le L,\ I\le3L,\ J\le3L\) by Section 2. For the remainder
\[
 a<3A/(mL)\le3L,\qquad DB/(mUV)\le3AB/(m^2asUV)\le3L.
\]
Also \(f>maV,\ g>maU\). Partition \(f,g\) into dyadic boxes. For each \(a\) in each occupied box choose a fixed anchor solution \((f_0,g_0)\). Differences are \(f=f_0+maVv,\ g=g_0+maUw\) with integers \(v,w\), since \((ma,UV)=1\). Subtracting \(fg\equiv f_0g_0\equiv AC\pmod{ma^2}\) and dividing by \(ma\) gives
\[
 a\mid CVv+AUw,\qquad
 (1+|v|)(1+|w|)\le\frac{4fg}{m^2a^2UV}\le24L.
\]
The size bound uses \(|f-f_0|<f,\ |g-g_0|<g\) in the box and (5).

There are \(O(L\log(2L+2))\) such signed pairs **in total per box**, including axes. For nonzero linear form, each pair gives \(n^{o(1)}\) divisors \(a\) of that form; the designated anchor then gives \(f,g\), hence \(D=(fg-AC)/(mBa^2)\), then \(s,b\). For zero form, at each \(a\) the value \(Cf+Ag\) is fixed and \(D\mid Cf+Ag+2AC>0\), so there are \(n^{o(1)}\) choices of \(D\) and then of the factors of \(fg=mDBa^2+AC\). Summing over \(a<3L\), boxes and patterns proves the square-root estimate. The longer anchor-lattice note gives a constructive enumeration too.

## 4. A hyperbola and the decisive divisibility

For \(m\le n^{3/10}\), \(n^{13/20}/m\ge\sqrt{n/m}\), so suppose \(m\ge n^{3/10}\). Put
\[
 R=\max(1,n^{13/20}/m).
\]
By Section 2 only the region \(P,I,J>R\) remains. In particular
\[
 I\le18n^2/(m^3 R^2)\le18n^{7/10}/m.
\]
Take a dyadic range \(X\le I<2X\). From (5) with \(Q=AB/(m^2VW)\),
\[
 0<K-Q/I=\frac{PCs}{mVW I}\le \eta,
 \qquad
 \eta=\frac{18n^{27/20}}{m^3 X^2}. \tag{7}
\]
Indeed, using (6) before discarding its factors, the error is at most
\[
 \frac{18 A^2 B C}{m^4 U V^2 W I^2 J}
 \le\frac{18n^2}{m^4 X^2 R},
\]
since \(AB/U\le n\) and \(AC/W\le n\). Crucially also
\[
 0<fh-AB\mid C(f+A)^2,\qquad
 \frac{C(f+A)^2}{fh-AB}=mDa^2. \tag{8}
\]

## 5. Integer determinant on a short interval

Divide the dyadic interval into blocks of length at most \(H=cX/R\), for an absolute \(0<c<1\) chosen below. There are \(O(R)\) blocks. Choose
\[
 k=1\quad(n^{3/10}\le m\le n^{7/20}),\qquad
 k=2\quad(m\ge n^{7/20}).
\]
For any \(5+k\) solution pairs in a block form a determinant with the columns
\[
 1,I,I^2,I^3,\quad K, IK,\ldots,I^k K.
\]
It is an integer. Indeed \(I\) and \(K\) each have fixed fractional part; shifting both to integers preserves the determinant by triangular column operations. Put \(w=IK-Q\), so \(|w|\le2X\eta\). Replace \(IK\) by \(w\), and \(I^2 K\) by \(Iw\) if present. Translate the powers to the block's left endpoint \(I_0\), so the optional \(Iw\) becomes \((I-I_0)w\). Subtract from the \(K\)-column the degree-three Taylor polynomial of \(Q/I\) at \(I_0\); the remaining column is \(O(\eta+QH^4/X^5)\) by (7). Hence the determinant is bounded in absolute value by
\[
 \ll
 \begin{cases}
 H^6(X\eta)(\eta+QH^4/X^5),&k=1,\\
 H^7(X\eta)^2(\eta+QH^4/X^5),&k=2.
 \end{cases}
\]
Substitute \(H\le c m X/n^{13/20},\ Q\le n^2/m^2,\ X\le18n^{7/10}/m\). For clarity, the two terms of each bound become
\[
 \begin{array}{c|c|c}
 k&\text{error column term}&\text{Taylor remainder term}\\ \hline
 1&\ll c^6 X^3 n^{-6/5}\ll c^6 n^{9/10}/m^3&
 \ll c^{10}m^5 X^4 n^{-63/20}\ll c^{10}m/n^{7/20}\\
 2&\ll c^7 X^3 n^{-1/2}m^{-2}\ll c^7 n^{8/5}/m^5&
 \ll c^{11}m^3 X^4 n^{-49/20}\ll c^{11}n^{7/20}/m .
 \end{array}
\]
The factors multiplying powers of \(c\) are bounded in the stated ranges. Therefore some sufficiently small absolute \(c\) makes every determinant smaller than 1, including at the endpoints. The determinants vanish. This reasoning also allows \(H<1\), when the block has at most one possible \(I\).

The matrix on the whole block now has dependent columns. Rescaling \(I,K\) back to the integer values \(f,h\) preserves ranks. Since the dimension is bounded, integer minors give a nontrivial common relation
\[
 A_0(f)+B_0(f)h=0,\qquad \deg A_0\le3,\quad \deg B_0\le k,
 \tag{9}
\]
with integer coefficients bounded by \(n^{O(1)}\). This is true also when the block contains fewer rows than columns.

## 6. Why a rational relation has only divisor-many completions

If \(B_0\equiv0\), there are at most three \(f\)'s in (9). Otherwise discard its at most two roots, which cost \(n^{o(1)}\) completions, and write \(h=P_0(f)/S_0(f)\) in lowest terms over the rationals with integer polynomials. The degrees are bounded and the coefficients remain \(n^{O(1)}\), for example by the polynomial Euclidean algorithm in bounded degree followed by clearing denominators. If \(S_0\) is nonconstant, a Bézout identity with integer polynomial coefficients gives
\[
 L_1 P_0+L_2 S_0=N_0
\]
for a nonzero integer \(N_0\) of polynomial height. Since \(S_0(f)\mid P_0(f)\), it divides \(N_0\). Each such divisor gives at most \(\deg S_0\) choices of \(f\).

It remains to check polynomial graphs \(q h=P_0(f)\) with \(q>0\) a fixed integer of polynomial height. Set \(T(t)=tP_0(t)-qAB\). By (8),
\[
 0<T(f)\mid q C(f+A)^2,\qquad T(0)=-qAB<0.
\]
Cancel the largest power \((t+A)^j\) dividing \(T(t)\) with \(0\le j\le2\), leaving \(T_0(t)\in\mathbb Z[t]\). This polynomial is nonconstant whenever a positive solution is present: a constant would be negative from \(T(0)<0\), contradicting \(T(f)>0\). For \(j=2\), \(T_0(f)\mid q C\). Otherwise \(T_0(-A)\ne0\) and
\[
 T_0(f)\mid q C\,T_0(-A)^{2-j},
\]
because \(T_0(-A)-T_0(f)\) is a multiple of \(f+A\), and \(T_0(f)\mid q C(f+A)^{2-j}\). Again every divisor of a fixed nonzero integer of polynomial height gives only boundedly many \(f\)'s. This handles all degeneracies of (9).

Consequently each block costs \(n^{o(1)}\) solutions by Section 2. There are \(O(R)\) blocks per dyadic interval, \(O(\log(2n))\) such intervals and \(n^{o(1)}\) patterns. Together with the small cases and Section 3 this proves (1).

## 7. Lifting to four terms with the reduction factor tracked

First suppose \((m,n)=1,\ m\le4n\). The first denominator satisfies \(n/m<X\le4n/m\). The residual is \(u/N\), where
\[
 u=mX-n,\quad N=nX,\quad 1\le u\le3n,\quad Y<N\le4Y.
\]
Now \(d=(u,N)=(u,n^2)\), since \((u,m)=1\) and \(mN=n(u+n)\). Group first denominators by \(d\mid n^2\), put \(v=u/d,\ N'=N/d,\ Z=Y/d\). The fraction \(v/N'\) is reduced. For a fixed \(d\), \(dv\equiv-n\pmod m\) restricts \(v\) to a single progression of step \(m\), since \((d,m)=1\). Each \(v\le3n/d\) fixes \(X\) and hence \(Z<N'\le4Z\).

For the first \(v\), the square-root estimate costs \(O_\varepsilon(n^\varepsilon\sqrt Z)\). Later \(v\)'s are at least \(jm\), \(j\ge1\), so the second estimate in (1) gives, including the first term separately,
\[
 \sum_v F_3(v,N')\ll_\varepsilon
 n^\varepsilon\left(\sqrt Z+\frac n{md}+\frac{Z^{13/20}}m\right)
\]
after absorbing a harmonic sum. Summing over \(d\mid n^2\) proves (2), since \(n/m\le\sqrt Y\).

For a general input divide \(m,n\) by \(q=(m,n)\), so \(Y\) is divided by \(q\) and the second term becomes \(Y^{13/20}q^{7/20}/m\le(Y/m)^{13/20}\). Thus the all-input estimate asserted after (2) follows. In particular, the non-reduced version of the second bound in (1) is **never** assumed.

## 8. Five terms and longer sums

No coprimality hypothesis is now needed. With five terms, for each first denominator \(X\) the residual \(u/N\) has \(1\le u=mX-n\le4n,\ N=nX\le5Y\). The general four-term estimate yields
\[
 F_5(m,n)\ll_\varepsilon n^\varepsilon
 \left(Y\sum_u u^{-1/2}+Y^{13/10}\sum_u u^{-13/10}\right).
\]
The second sum converges absolutely when extended to all positive integers. The first sum, over one progression of step \(m\), is \(O(1+\sqrt n/m)\). Since \(\sqrt n/m\le Y^{1/4}\), the first contribution is \(O(Y+Y^{5/4})\), absorbed by \(Y^{13/10}\) for \(m\le5n\). This proves the base case of (3).

For fixed \(j\ge5\), if the exponent of \(Y\) is \(b>1\), the next first-denominator split costs
\[
 \ll_{\varepsilon,j} n^\varepsilon Y^{2b}\sum_{u\ge1}u^{-b}
 \ll_{\varepsilon,j} n^\varepsilon Y^{2b}.
\]
Here the new denominator is at most \((j+1)n^2\), so start with a smaller epsilon. This proves (3).

## 9. Passing to the asymptotic constant

Fix \(r\ge5\) while \(j\to\infty\). For a sorted \(j\)-term representation of 1, [Soundararajan's bound for approximation from below](https://arxiv.org/pdf/math/0502247) gives remainder at least \(1/u_i\) after any \(i<j\) terms, even with repetitions. Thus the next denominator is at most \(j u_i\). The product of the first \(j-r\) denominators and the number of possible prefixes are both at most
\[
 P_j=j^{j-r}\prod_{i=0}^{j-r-1}u_i.
\]
Each remaining fraction has denominator at most \(P_j\). Dropping the ordering constraint at the join and using (3) with \(r\) fixed yields
\[
 F_j(1,1)\ll_{\varepsilon,r}
 P_j^{1+2(13/10)2^{r-5}+\varepsilon}.
\]
The numbers \(2^{-i-1}\log u_i\) increase to \(\log c_0\) by the recurrence; their increments are at most \(2^{-i-2}\log2\). Hence
\[
 \log P_j\le j\log j+(2^{j-r+1}-2)\log c_0.
\]
After taking the limsup in \(j\), the normalized logarithm in (4) is at most
\((1+2(13/10)2^{r-5}+\varepsilon)2^{1-r}\). Let \(r\to\infty\), giving \(13/80\). This order of limits uses no uniformity in the fixed-length constants.

## 10. Comparison and audit targets

* The three-term baseline [Elsholtz–Planitzer, Theorem 1](https://arxiv.org/pdf/1805.02945) has \(n^\varepsilon(n^3/m^2)^{1/5}\). For overall prime inputs \(4/p\), [Elsholtz–Tao, Proposition 1.7](https://doi.org/10.1017/S1446788712000468) gives exponent \(3/5\) through Type I and a stronger \(2/5\) for Type II alone. The present \(1/2\) overall is **not** an improvement on their Type II estimate.
* For four and more terms, compare [Elsholtz–Planitzer 2021](https://arxiv.org/pdf/2012.05984) and the [December one-sixth project](https://github.com/abc1203/lean-math-results/blob/b6005e248d46ae803d9696d3b3f914c91ae4751c/erdos-148/one-sixth/README.md). These comparisons do not establish that no stronger result exists elsewhere.
* Suggested independent review: check the signs and gcd cancellations in (5), the small-coordinate fibers, the shared-anchor multiplicity in Section 3, the coupled \(n^2\) bound in (7), the two determinant rows including their endpoint powers of \(c\), the polynomial-graph cancellation when \(T(-A)=0\), and the treatment of unreduced residuals in Sections 7 and 8.
* The earlier reciprocal-lift note contains a weaker, separate exponential-sum route. The finite anchor script verifies the constructive square-root search only; it is **not** a proof of the determinant bound or asymptotic constants.
