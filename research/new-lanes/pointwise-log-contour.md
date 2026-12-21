# Logarithmic character obstruction to missed subset products

16 December 2026. Candidate proof for independent review. This sharpens the \(O(\log h\,\log\log(4h))\) character obstruction in the previous contour note to \(O(\log |A|)\), with explicit constants. It does **not** prove the Erdős–Straus conjecture. No priority claim.

## Statement

Use additive notation first. Let \(G\) be a finite abelian group of order \(h\ge2\), and \(g_1,\ldots,g_n\) be arbitrary elements with repetitions allowed. Write
\[
 A_S=\left\{\sum_{i\in T}g_i:T\subseteq S\right\},
 \quad A=A_{[n]},\quad M=|A|,
 \quad L(\chi)=\sum_i\left\|\frac{\arg\chi(g_i)}{2\pi}\right\|,
\]
where \(\|x\|\) is distance to the nearest integer and \(\log\) is natural.

1. **Signed omission.** If \(t\) has order two and \(t\notin A-A\), some character \(\chi\) with \(\chi(t)=-1\) satisfies
\[
 L(\chi)\le \frac{8(1+\log 2)}{\pi^2\log 2}\log M< 2\log M\quad (M>1).
\]
2. **Ordinary omission.** If \(A\ne G\), some nontrivial character satisfies
\[
 L(\chi)\le \frac{32(1+\log 2)}{\pi^2\log 2}\log M< 8\log M\quad (M>1).
\]
The non-strict bounds include \(M=1\). Both statements also hold with \(\log M\) replaced by \(\log(M/|H|)\) for \(H=\{x:A+x=A\}\), and with the selected character trivial on \(H\). Indeed apply the claims in \(G/H\); in case 1 the image of \(t\) still has order two and is missed in the difference set, and in case 2 the quotient is nontrivial.

The ordinary statement need not give a character taking any specified value at a missing element. The two versions are different.

## 1. Splitting into two sets with small total boundary

For a nonempty set \(B\) define
\[
 \beta_i(B)=1-\frac{|B\cap(B+g_i)|}{|B|},
 \qquad \beta(B)=\sum_i\beta_i(B).
\]
Adjoining index \(i\) to a sublist replaces its subset-sum set \(B\) by \(B'=B\cup(B+g_i)\). Then \(|B'|/|B|=1+\beta_i(B)\) and \(\beta_i(B')\le\beta_i(B)\). For the latter, \(B'\cap(B'+g_i)\) contains \(B+g_i\), so in fact \(\beta_i(B')\le\beta_i(B)/(1+\beta_i(B))\).

Let \(S_p\) contain each index independently with probability \(p\), and put \(F(p)=\mathbb E\log|A_{S_p}|\). Differentiating this finite multilinear average along its diagonal gives
\[
 F'(p)=\sum_{i=1}^n \mathbb E\log(1+\beta_i(A_{S_p\setminus\{i\}})).
\]
This follows by conditioning first on all the other bits for each partial derivative. Since \(\log(1+x)\ge x\log 2\) on \([0,1]\), the boundary inequality gives
\[
 \mathbb E\beta(A_{S_p})\le F'(p)/\log 2.
\]
Here \(F(0)=0,\ F(1)=\log M\), and \(F\) is nondecreasing.

For signed omission, choose \(p\) uniformly on \([0,1]\), \(S=S_p\), \(T=[n]\setminus S\). By symmetry and integration there is a partition such that \(B=A_S,\ C=A_T\) obey
\[
                  \beta(B)+\beta(C)\le 2\log M/\log 2,\qquad B+C=A .
\]
For ordinary omission, choose \(p\) uniformly on \([0,1/2]\) and assign each index independently to \(S,T,\) or neither with probabilities \(p,p,1-2p\). The expected boundary sum is at most \(4\log M/\log 2\). The union \(U=S\cup T\) has the same distribution as its complement, since \(2p\) is uniform on \([0,1]\). If \(A\ne G\), it is impossible that \(|A_U|>h/2\) and \(|A_{[n]\setminus U}|>h/2\) simultaneously, since two sets that large sum to \(G\) and the sum is \(A\). Hence with probability at least \(1/2\) the first set has size at most \(h/2\). Conditioning on that event yields a pair with
\[
              \beta(B)+\beta(C)\le 8\log M/\log 2,\qquad |B+C|\le h/2 .
\]

## 2. Smoothing in every direction at the same time

For a probability law \(\mu\) on \(G\) or \(\mathbb Z\) put
\[
 \delta_x(\mu)=1-\sum_y\sqrt{\mu(y)\mu(y+x)}
             =\tfrac12\sum_y\big(\sqrt{\mu(y)}-\sqrt{\mu(y+x)}\big)^2 .
\]
This squared Hellinger distance is convex in the law: for a mixture, the square-root product sum is at least the mixture of the individual sums, by Cauchy–Schwarz at each \(y\). It also cannot increase when pushing a law and its translate forward under a homomorphism, with \(x\) mapped accordingly: use Cauchy–Schwarz in each fiber. Overall translations do not affect it.

Write \(\mu=\mathrm{Unif}(B)*\mathrm{Unif}(C)\) for the law of a sum of two independent uniform points. For each \(g=g_i\) we claim
\[
 \sum_{d\ge1}\frac{\delta_{dg}(\mu)}{d^2}
       \le (1+\log 2)(\beta_i(B)+\beta_i(C)).                                    \tag{1}
\]
To prove this, split each set into runs of consecutive translates by \(g\) on each coset of the cyclic subgroup it generates. A whole coset counts as one full run. Choose a run with probability proportional to its length, then choose uniformly on it; this gives exactly the original uniform law. For a run of length \(L\) assign a cost \(1/L\) for a non-full run and 0 for a full one. The expected cost in \(B\) is \(\beta_i(B)\): each non-full run contributes exactly one point whose next translate is outside \(B\). Likewise for \(C\). If either run is full, their sum law is invariant under \(g\) and contributes nothing to the left side of (1). For two non-full runs the sum law is a translate of the image under \(j\mapsto jg\) of the sum law for two integer intervals. Thus by convexity and contraction it suffices to prove for integer interval lengths \(1\le L\le R\)
\[
 \sum_{d\ge1}\frac{\delta_d(\nu)}{d^2}\le(1+\log 2)(1/L+1/R),
 \qquad
 \nu=\mathrm{Unif}(\{0,\ldots,L-1\})*\mathrm{Unif}(\{0,\ldots,R-1\}).
\]

This is where the extra logarithmic loss disappears. The square root of the trapezoidal mass profile, multiplied by \(\sqrt{LR}\) and shifted by one site, is
\[
 \min\{f(j),f(L+R-j)\},\qquad f(j)=\sqrt{\min(\max(j,0),L)} .
\]
The squared change of a minimum of two numbers is bounded by the sum of the squared changes of the two arguments. By reflection the two sums coincide and cancel the factor \(1/2\) in \(\delta\). For \(1\le d\le L\),
\[
 \delta_d(\nu)\le\frac{1}{LR}\sum_j(f(j+d)-f(j))^2
 \le \frac{d^2}{LR}\left(1+\log(1+L/d)\right).
\]
Indeed the indices \(j\le0\) together cost at most \(d^2\), and for \(1\le j<L\) each squared difference is at most \(d^2/(j+d)\). Summing after division by \(d^2\) and using
\(\sum_{d=1}^L\log(1+L/d)=\log\binom{2L}L\le 2L\log 2\)
gives at most \((1+2\log 2)/R\). The tail \(d>L\) costs at most \(1/L\) by \(\delta_d\le1\). Their sum is at most \((1+\log 2)(1/L+1/R)\) since \(L\le R\), proving (1).

## 3. Character selection

Take \(f=\sqrt{\mu}\) on \(G\), so \(\sum f^2=1\), and sample a character with probabilities
\[
                  \Pr(\chi)=\frac1h\left|\sum_x f(x)\chi(x)\right|^2.
\]
Orthogonality gives \(\mathbb E(1-\Re\chi(x))=\delta_x(\mu)\). For \(0\le u\le1\) the elementary Fourier identity
\[
  \sum_{d\ge1}\frac{1-\cos(2\pi d u)}{d^2}
                   =\pi^2u(1-u)\ge(\pi^2/2)\|u\|
\]
follows, for example, by integrating the Fourier series of \(1/2-u\), or by computing the absolutely summable coefficients of \(u(1-u)\). Consequently (1) implies
\[
                  \mathbb E L(\chi)\le\frac{2(1+\log 2)}{\pi^2}
                                             \big(\beta(B)+\beta(C)\big).
\]
For signed omission the support is \(A\), disjoint from \(A+t\); hence \(\mathbb E\chi(t)=0\) and exactly half the probability has \(\chi(t)=-1\). For ordinary omission the support has size at most \(h/2\), so the trivial character has probability \((\sum f)^2/h\le1/2\) by Cauchy–Schwarz. In either case conditioning on the required event costs at most a factor 2. Substitution of the appropriate bounds from §1 proves both statements.

## 4. Interpretation for the fraction problem

Take a prime \(p\equiv1\bmod4\), and \(s\equiv3\bmod4\) with \(0<s<p\). For either
\[
 N=\frac{p+s}{4}\quad\text{or}\quad N=\frac{ps+1}{4}
\]
take the unit group modulo \(s\) and the list of prime factors of \(N\) counted **with** multiplicity. All are units. Its subset products \(A\) are exactly the residues of divisors of \(N\). If \(-1\in A/A\), there are two divisors with sum divisible by \(s\). Divide both by their gcd (a unit modulo \(s\)) to get coprime \(a,b\), so \(m=N/(ab)\) and \(u=(a+b)/s\) are positive integers. Then the triples
\[
       (mab,\;p m u a,\;p m u b)\quad\text{or}\quad
       (m u a,\;m u b,\;p m a b),
\]
respectively, give \(4/p\) by substitution. Here \(a\ne b\) since otherwise \(a=b=1\) and \(s\mid2\); in the first case \(N<p\) separates the first denominator, and in the second \(u=(a+b)/s<\max(a,b)\) and \(u< p\min(a,b)\) whenever \(N=(ps+1)/4\), since \(a+b\le N+1\) and \((N+1)/s=(p+5/s)/4<p\). Thus all three are distinct.

So at **every** such missed shift and in either channel there must be an odd character modulo \(s\) (meaning \(\chi(-1)=-1\)) with
\[
  \sum_{\ell^e\parallel N} e\,\left\|\frac{\arg\chi(\ell)}{2\pi}\right\|
                  \le \frac{8(1+\log 2)}{\pi^2\log 2}
                       \log\!\left(\frac{|A|}{|\operatorname{Stab} A|}\right).
\]
In particular there are at most \(2\log(\phi(s))/\varepsilon\) prime factors counted with multiplicity at angle distance at least \(\varepsilon\) for one such odd character. The character can depend on the shift and on the channel. The analogous ordinary-omission bound applies to a missing ordinary target with a nontrivial character, not necessarily an odd one.

**The unresolved step is substantial.** A typical sparse list can satisfy the inequality trivially. It does not follow that some shift violates it, and one may not combine lists from different shifts as if their divisors belonged to a common \(N\).

## 5. Order of magnitude

For the finite-group question alone the logarithm cannot generally be removed. An elementary example uses cyclic groups of order \(h=2r\), \(r\) tending to infinity through odd primes. Let \(n=\lfloor0.6\log_2 h\rfloor\) and choose independent uniform labels. A nonzero signed word, with coefficients in \(\{-1,0,1\}\), is uniform, so the probability that \(t=r\) is hit is at most \(3^n/h=o(1)\). For any character of order \(r\) or \(2r\), the probability that one label has angle distance \(\le1/64\) is at most \(1/32+1/r\le1/16\) for large \(r\). Thus the probability that at least \(0.95 n\) such labels are that close is at most \(2^n16^{-0.95 n}\). Multiplication by \(h\) still gives \(o(1)\). For the sole order-two character, the probability of the same event is \(o(1)\) by the law of large numbers for independent fair bits. Hence with positive probability signed and ordinary omission both hold and **every** nontrivial character has \(L(\chi)\ge n/1280\). This proves the logarithmic order in \(h\), and therefore in \(M\le h\), is sharp up to constants. It is not a construction of exceptional primes for the fraction problem.

## Review checklist

The proof needs no independence between translates, no independence of the selected two sublists, and no hypotheses on multiplicities, prime factors, or aperiodicity. Independence enters only in (i) the Bernoulli derivative, (ii) forming the sum law of two uniforms after the sublists are fixed, and (iii) the optional sharpness example. The disjointness of the sublists is essential to keep the convolution's support inside the actual subset-sum set. The Fourier weight is the spectrum of a **square root** of a probability law; using the raw convolution in its place would change the normalization and invalidate the mixture estimate.
