# Candidate power saving for three, four and longer unit-fraction counts

16 December 2026. **Research draft for checking, not a refereed theorem or a priority claim.** The statements concern upper bounds on the number of representations, not whether a representation exists. They do not prove Erdős–Straus. This is a companion to the anchor-lattice note; the main long-sum improvement below can alternatively use a previously published estimate in place of the anchor bound, as explained at the end.

## 1. Statements and notation

Let \(F_k(m,n)\) count nondecreasing positive integer \(k\)-tuples with reciprocal sum \(m/n\), allowing repeats. With
\[
 \delta=1/5000,\qquad Y=n^2/m,
\]
the candidate bounds, for every \(\varepsilon>0\), are:

1. For **reduced** \(m/n\), \(F_3(m,n)\ll_\varepsilon n^\varepsilon(1+n^{2/3}/m)\).
2. For **reduced** \(m/n\) with \(n^{1/10}\le m\le n^{51/100}\),
\[
 F_3(m,n)\ll_\varepsilon n^\varepsilon n^{2/3-\delta}/m.
\]
3. For all positive \(m,n\),
\[
 F_4(m,n)\ll_\varepsilon n^\varepsilon Y^{2/3-\delta},
 \qquad
 F_4(m,n)\ll_\varepsilon n^\varepsilon
 \bigl(Y^{1/2}+Y^{2/3-\delta/2}m^{-1/2}\bigr).
\]
4. For each fixed \(k\ge5\) and any \(m,n>0\),
\[
 F_k(m,n)\ll_{\varepsilon,k} n^\varepsilon
 Y^{(4/3-\delta)2^{k-5}}.
\]
5. For \(u_0=1,\ u_{j+1}=u_j(u_j+1)\) and \(c_0=\lim_j u_j^{1/2^{j+1}}\),
\[
 \limsup_{k\to\infty}\frac{\log F_k(1,1)}{2^k\log c_0}
 \le \frac16-\frac1{40000}.
\]
This last estimate would apply also with distinct denominators. The public [December 2026 one-sixth project](https://github.com/abc1203/lean-math-results/blob/b6005e248d46ae803d9696d3b3f914c91ae4751c/erdos-148/one-sixth/README.md) is the comparison point for the proposed constant. That project labels itself Lean-verified, unrefereed. **This draft is not a Lean proof.**

Throughout, finitely many bounded inputs can be absorbed into constants. The divisor bound at polynomial height and logarithmic factors are absorbed into \(n^\varepsilon\); one starts with appropriately smaller auxiliary epsilons in individual steps. As usual \(F_k=0\) when \(m>kn\).

## 2. An elementary three-coordinate product estimate

Use the anchor-lattice normalization for reduced \(m/n\). To recap, for ordered denominators \(X,Y_1,Z\), put \(A=n/(n,X)\), \(x=AX/n\), similarly \(B,y,C,z\). Then \((A,x)=(B,y)=(C,z)=1\) and \(mxyz=Ayz+Bxz+Cxy\). The maximum prime exponent among \(x,y,z\) cannot occur once, by taking the term with smallest valuation in this equation. Removing their common gcd \(D\) therefore gives
\[
 x=Das,\qquad y=Dbs,\qquad z=Dab,
\]
with \(a,b,s\) pairwise coprime. We have
\[
 mDabs=Ab+Ba+Cs,\quad Ab\ge Ba\ge Cs,\quad A<mDas\le3A.
\]
There are only \(n^{o(1)}\) patterns \(A,B,C\mid n\). All parameters have polynomial height from \(X\le3n/m,\ Y_1\le2nX,\ Z\le nXY_1\).

Use the integers
\[
 f=mDas-A,\quad g=mDab-C,\quad h=mDbs-B,
 \quad U=(A,B),\ V=(B,C),\ W=(A,C).
\]
Direct substitution gives
\[
 fb=Ba+Cs,\quad gs=Ab+Ba,\quad ha=Ab+Cs,
 \qquad
 fg=mDBa^2+AC\le2mDBa^2,\quad
 fh=AB+mDCs^2.
\]
For the inequality use \(mDas>A,\ Ba\ge Cs\). From these identities and the coprimalities, \(V\mid f,\ U\mid g,\ W\mid h\). Each of \(f/(mV),g/(mU),h/(mW)\) ranges in one fixed translate of the integers, since \(m\) is coprime to \(UVW\).

Fixing \(f,g\) or \(h\) **individually** costs \(n^{o(1)}\) completions: factor \(f+A=mDas,\ g+C=mDab\) or \(h+B=mDbs\) respectively and use the other equations. Fixing \(Ds\) also costs \(n^{o(1)}\): split it into \(D,s\) and factor \(fh=AB+mDCs^2\), then recover \(a,b\). Thus for any \(R>0\), solutions with any of \(Ds,f/(mV),g/(mU)\) at most \(R\) cost \(O_\varepsilon(n^\varepsilon(1+R))\).

Put \(T=n^{2/3}/m\). The central product bound is
\[
 (Ds)\frac{f}{mV}\frac{g}{mU}
 \le \frac{2D^2s a^2 B}{mUV}
 \le \frac{18 A^2 B}{m^3UVs}
 = 18 T^3\,\frac{A}{n}\,\frac{AB}{nU}\,\frac{1}{Vs}.
\]
All three final factors are at most 1, since \(A\mid n\) and \(AB/U=\operatorname{lcm}(A,B)\mid n\). This proves statement 1. **Reduction matters:** replacing \(m,n\) by a common multiple shrinks \(n^{2/3}/m\). We do not apply statement 1 to unreduced inputs.

## 3. Uniform reciprocal near-integer estimate

Write \(e(t)=\exp(2\pi i t)\), and \(\|t\|\) for distance to the nearest integer. Here is the analytic ingredient, with details of the elementary derivative estimates.

Suppose \(X\) is large, \(0\le\theta,\phi<1\), \(M=\lfloor X^{1/192}\rfloor\),
\[
 X^{1/2}\le Q/X,\qquad M Q/X\le X^{11/2}.
\]
Then
\[
 \#\left\{x\in\mathbb Z: X\le x+\theta<2X,\ 
 \left\|\frac{Q}{x+\theta}-\phi\right\|\le\frac1{2M}\right\}
 \ll X^{1-1/192}.
\]

For \(1\le j\le M\) set \(P(t)=jQ/(t+\theta)\), \(R=jQ/X\). Choose \(k\in\{2,3,4,5,6\}\) so \(X^{k-3/2}\le R\le X^{k-1/2}\). On the interval,
\[
 |P^{(k)}|\asymp_k R X^{-k},\qquad
 X^{-3/2}\le R X^{-k}\le X^{-1/2}.
\]
The derivative has constant sign. Take \(r=k-2\le4\) successive positive finite differences, each of integer step \(1\le q_i\le H=\lfloor X^{1/12}\rfloor\), on the common interval of definition. Its second derivative is the integral of \(P^{(k)}\) over the difference rectangle of side lengths \(q_i\). Thus it has constant sign and size comparable to
\[
 \lambda=(q_1\cdots q_r)R X^{-k},\qquad X^{-3/2}\le\lambda\le X^{-1/6}.
\]
For \(r=0\) take the empty product. The usual second derivative estimate gives
\[
 \left|\sum e(\Delta_{q_1}\cdots\Delta_{q_r}P(x))\right|
 \ll X\sqrt\lambda+\lambda^{-1/2}\ll X^{11/12}.
\]

For completeness, if \(G''\) has constant sign and size comparable to \(\lambda\) on an interval of length at most \(X\), then \(G'\) is monotonic and crosses \(O(1+X\lambda)\) integer strips. Set \(\rho=\sqrt\lambda<1/4\). Within distance \(\rho\) of an integer, the preimages contain \(O((1+X\lambda)(1+\rho/\lambda))\) integer points. On each remaining interval \(G'\in[q+\rho,q+1-\rho]\). Consecutive differences \(d_i=G(i+1)-G(i)\) are monotonic in that strip, and
\[
 e(G(i))=\frac{e(G(i+1))-e(G(i))}{e(d_i)-1}.
\]
The reciprocal factor has supremum and total variation \(O(1/\rho)\), since its real part is constant and its imaginary part is proportional to a monotonic cotangent. Summation by parts bounds each remaining interval by \(O(1/\rho)\), including a possible last endpoint. This proves the displayed estimate.

To undo the differences, if \(B_s\) is the maximum normalized sum (absolute value divided by \(X\)) at difference depth \(s\), then
\[
 B_s^2\ll H^{-1}+B_{s+1}.
\]
Indeed zero-extend each sequence \(z_x\) outside its summation interval and apply Cauchy–Schwarz to \(H\sum z_x=\sum_x\sum_{h=1}^H z_{x+h}\). The diagonal costs \(O(HX)\) inside the expanded square; each off-diagonal correlation is a higher difference sum on the intersection interval. Thus \(B_r\ll X^{-1/12}\) gives \(B_0\ll X^{-1/(12\cdot2^r)}\ll X^{-1/192}\), uniformly in the shifts and \(j\).

Finally on \(\|t\|\le1/(2M)\), \(|\sum_{j=0}^{M-1}e(jt)|^2\gg M^2\) by the sine formula. Sum this square at \(t=Q/(x+\theta)-\phi\), expand, and apply the exponential sum bound at each nonzero frequency. After division by \(M^2\) this is \(O(X/M+X^{1-1/192})\), proving the near-integer estimate.

## 4. Applying the near-integer estimate to three terms

Assume \(n^{1/10}\le m\le n^{51/100}\) and the fraction is reduced. Here
\[
 n^{47/300}\le T\le n^{17/30}.
\]
The small-coordinate argument in Section 2 already saves \(n^{-\delta}\) unless all three coordinates \(Ds,\ f/(mV),\ g/(mU)\) exceed \(T n^{-\delta}\). In this remaining range, the product bound gives
\[
 Ds,\ f/(mV),\ g/(mU)\le18 T n^{2\delta},
 \qquad n/A,\ s,\ C/W\le18 n^{3\delta}.
\]
Indeed the product of the three final factors in that bound exceeds \(n^{-3\delta}/18\), so each factor does. Also \(C/W\le n/A\) because \(AC/W\mid n\).

Write
\[
 f/(mV)=x+\theta,\quad h/(mW)=z+\phi,\quad Q=AB/(m^2VW)
\]
with integer \(x,z\) and fixed fractional parts \(\theta,\phi\) for the pattern. The second product identity in Section 2 says
\[
 0< z+\phi-\frac{Q}{x+\theta}
 =\frac{Ds}{x+\theta}\frac{Cs}{mVW}
 \le 18^3 n^{9\delta}/m\le n^{-2/25}
\]
for sufficiently large \(n\).

Use dyadic \(X\le x+\theta<2X\), so \(T n^{-\delta}/2<X\le18 T n^{2\delta}\), hence \(n^{0.155}\le X\le n^{0.57}\) eventually. If \(Q/X\le X^{1/2}\), then \(z+\phi\le X^{1/2}+1\), so enumerating \(h\) gives \(O_\varepsilon(n^\varepsilon X^{1/2})\) solutions. Otherwise
\[
 M Q/X\le X^{1/192}\frac{n^2}{m^2 X}
 = X^{1/192} n^{2/3} T^2/X
 \le4 X^{1+1/192}n^{2/3+2\delta}
 \le X^{11/2}
\]
eventually, using \(X\ge n^{0.155}\). Also \(n^{-2/25}\le1/(2M)\) by \(X\le n^{0.57}\). Section 3 gives \(O(X^{1-1/192})\) possible values of \(x\) and hence of \(f\). For either branch the count after divisor bounds is \(O_\varepsilon(n^\varepsilon X^{1-1/192})\), and
\[
 X^{1-1/192}\le18T n^{2\delta-0.155/192}\ll T n^{-\delta},
\]
since \(3\delta<0.155/192\). This proves statement 2 after summing over boxes and patterns.

## 5. Four terms: care with unreduced residuals

First suppose \(m/n\) is reduced and \(m\le4n\). The smallest denominator \(X\) satisfies \(n/m<X\le4n/m\). The residual fraction is \(u/N\) with
\[
 u=mX-n,\qquad N=nX,\qquad
 1\le u\le3n,\qquad Y<N\le4Y.
\]
Its common factor \(d=(u,N)\) is **exactly** \((u,n^2)\), since \((u,m)=1\) and \(mN=n(u+n)\). Group by \(d\mid n^2\), and put \(v=u/d,\ N'=N/d,\ Z=Y/d\). Then \(Z<N'\le4Z\), \(v\le3n/d\), the residual \(v/N'\) is reduced, and for each \(d\) the possible \(v\)'s lie in one progression modulo \(m\) by \(dv\equiv-n\pmod m\). Each \(v\) fixes \(X\) and hence \(N'\).

First an estimate for **all** reduced inputs. The first allowed positive \(v\) in each progression costs \(O_\varepsilon(n^\varepsilon\sqrt Z)\) by the anchor-lattice three-term bound, since \(v\ge1\). On the rest use statement 1:
\[
 \sum_v F_3(v,N')\ll_\varepsilon
 n^\varepsilon\left(\sqrt Z+\frac{n}{md}+\frac{Z^{2/3}}m\right)
\]
for a fixed \(d\). Indeed the later \(v\)'s are at least \(jm\) at index \(j\ge1\), and the harmonic sum costs a logarithm. If the theoretical first positive term does not occur, this estimate still applies by omitting it. Sum over \(d\mid n^2\), using \(n/m\le\sqrt Y\):
\[
 F_4(m,n)\ll_\varepsilon n^\varepsilon\left(\sqrt Y+Y^{2/3}/m\right). \tag{A}
\]

For \(m\le n^{1/100}\), \(Y\ge n^{1.99}\) and \(Z\ge n^{0.99}/3\). Thus \(v\le3n/d\le Z^{0.51}\) for sufficiently large \(n\); this follows from \(Z\ge n^{1.99}/d\) and \(d\ge1\). At \(v<(N')^{1/10}\), summing the anchor-lattice bound over all \(v\le (4Z)^{1/10}\) gives \(O_\varepsilon(n^\varepsilon Z^{11/20})\). At \(v\ge(N')^{1/10}\) the hypotheses of statement 2 hold, and its harmonic sum is \(O_\varepsilon(n^\varepsilon Z^{2/3-\delta})\). Sum over \(d\) to get
\[
 F_4(m,n)\ll_\varepsilon n^\varepsilon Y^{2/3-\delta}. \tag{B}
\]
For larger \(m>n^{1/100}\), (A) already implies (B), as \(Y\le n^2\). Taking the smaller of (A) and (B), and using \(\min(R,S)\le\sqrt{RS}\) on the last terms, yields
\[
 F_4(m,n)\ll_\varepsilon n^\varepsilon
  \left(Y^{1/2}+Y^{2/3-\delta/2}/m^{1/2}\right). \tag{C}
\]
Although (A) is used only for reduced inputs, (B) and (C) survive arbitrary common factors. Reducing by \(q=(m,n)\) replaces \(Y\) by \(Y/q\); the second term of (C) is multiplied by \(q^{-1/6+\delta/2}\le1\), and every other term decreases. This proves statement 3.

## 6. Five terms and the lift

No coprimality assumption is needed here. With five terms the smallest \(X\) gives \(1\le u=mX-n\le4n,\ N=nX\le5Y\). Apply (C) to \(u/N\) and sum over \(X\):
\[
 F_5(m,n)\ll_\varepsilon n^\varepsilon
 \left(Y\sum_u u^{-1/2}
       + Y^{4/3-\delta}\sum_u u^{-7/6+\delta/2}\right).
\]
The second sum is bounded absolutely; the first uses the progression of step \(m\) and is \(O(1+\sqrt n/m)\). Since \(\sqrt n/m\le Y^{1/4}\), the first contribution is \(O(Y+Y^{5/4})\), absorbed for \(m\le5n\). Thus statement 4 holds at \(k=5\).

If at a fixed \(k\) the exponent on \(Y\) is \(b>1\), the same first-denominator step bounds \(F_{k+1}\) by
\[
 O_{\varepsilon,k}\left(n^\varepsilon Y^{2b}\sum_{u\ge1} u^{-b}\right)
 =O_{\varepsilon,k}(n^\varepsilon Y^{2b}).
\]
Here \(N\le(k+1)Y\le(k+1)n^2\), so one may start the induction step with half the desired epsilon. This proves statement 4.

## 7. The asymptotic constant

Fix \(r\ge5\) while \(k\to\infty\). For any sorted \(k\)-term representation of 1, [Soundararajan's Egyptian fraction inequality](https://arxiv.org/pdf/math/0502247) shows the remainder after \(j<k\) terms is at least \(1/u_j\), including with repeated denominators. Thus the next denominator is at most \(k u_j\), because the remaining \(k-j\) terms are all bounded above by its reciprocal.

Consequently the initial \(k-r\) denominators have product at most
\[
 P=k^{k-r}\prod_{j=0}^{k-r-1}u_j,
\]
and their number of possible prefixes is also at most \(P\). For each prefix the remaining rational has denominator at most \(P\). By statement 4 with fixed \(r\), the number of completions for that prefix is \(O_{r,\varepsilon}(P^{2(4/3-\delta)2^{r-5}+\varepsilon})\). We may ignore the ordering restriction between prefix and tail for this upper bound.

The quantities \((\log u_j)/2^{j+1}\) increase to \(\log c_0\) by the recurrence (the increments are bounded by \(2^{-j-2}\log2\)). Hence
\[
 \log P\le k\log k+(2^{k-r+1}-2)\log c_0.
\]
Taking the limsup in \(k\) for fixed \(r\) bounds the normalized logarithm in statement 5 by
\[
 (1+2(4/3-\delta)2^{r-5}+\varepsilon)\,2^{1-r}.
\]
Let \(r\to\infty\), obtaining \((4/3-\delta)/8=1/6-1/40000\). In particular there is no uniform-in-\(k\) assumption about the constants in statement 4.

## 8. Independent route around the anchor-lattice input for statements 4–5

The [published Elsholtz–Planitzer three-term bound, Theorem 1](https://arxiv.org/pdf/1805.02945), namely \(F_3(v,N')\ll_\varepsilon (N')^{3/5+\varepsilon}v^{-2/5}\), is enough for the long-sum constant. Section 2 and the reciprocal near-integer estimate require only the elementary gcd normalization, not the anchor argument.

If using this published estimate, make the following adjustments.

* At \(v<(N')^{1/10}\) in Section 5 the sum is now \(O_\varepsilon(n^\varepsilon Z^{33/50})\), since \(3/5+(1/10)(3/5)=33/50<2/3-\delta\).
* Write \(u_*=m-(n\bmod m)\in[1,m]\). The first \(v\) in each progression satisfies \(v=u/d\ge u_*/d\). Its cost by the published estimate is \(O_\varepsilon(n^\varepsilon Y^{3/5}d^{-1/5}u_*^{-2/5})\). Thus (A) acquires the additional term \(Y^{3/5}u_*^{-2/5}\); this is still absorbed in (B). Carry it as an additional term in (C), with no interpolation applied to this extra term. It extends to all inputs since dividing \(m,n\) by \(q\) divides both \(Y\) and \(u_*\) by \(q\), making the term smaller by a factor of \(q^{1/5}\).
* Lifting from four to five, the extra term at \(u/N\) is \(O_\varepsilon(n^\varepsilon Y^{6/5}u^{-3/5}t^{-2/5})\) with \(t=u-(N\bmod u)\in[1,u]\). We use the divisor summation in the [December four-term work, Section 3](https://github.com/abc1203/lean-math-results/blob/b6005e248d46ae803d9696d3b3f914c91ae4751c/erdos-148/below-3-16/WRITEUP.md): since \(u\mid N+t\) and \(mN=n(u+n)\), necessarily \(u\mid n^2+mt\). For each \(t\) there are \(O_\varepsilon(n^\varepsilon)\) values of \(u\), each fixing \(X\). As \(u\ge t\), the new sum costs at most \(O_\varepsilon(n^\varepsilon Y^{6/5})\) after a harmonic sum over \(t\le4n\). It is absorbed by \(Y^{4/3-\delta}\).

Statements 4 and 5 follow just as before. The version of the second bound of statement 3 **without** this extra term uses the anchor-lattice input.

## Scope and cautions

This is a proposed bound for counts, not an existence result or a general formula for individual Egyptian fractions. Even if accepted, the gain in the asymptotic constant is small. The derivative and divisor arguments have not been formalized or externally refereed. The cited public Lean project reports a 1/6 bound; it does not check the arguments in this note. A literature search is not proof of priority.
