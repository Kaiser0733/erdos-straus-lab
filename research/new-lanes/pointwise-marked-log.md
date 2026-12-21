# Consequences for the marked contour and the three coupled lists

16 December 2026. Companion to the logarithmic character lemma. These are **necessary conditions for failure**, not sufficient evidence of a counterexample. The new bounds target arbitrary multiplicities. For sparse lists they can be weak or completely vacuous; see §4.

## 1. A coset version that avoids the triple-bucket loss

Let \(G\) be finite abelian, \(H\le G\) with \(|H|\ge2\), and suppose the ordinary subset-sum set \(A\) of a list contains **no entire coset** of \(H\). There is a character \(\chi\) nontrivial on \(H\) with
\[
 L(\chi)\le C_{\rm o}\log |A|,\qquad
 C_{\rm o}=\frac{32(1+\log 2)}{\pi^2\log 2}=7.919896\ldots .
\]
Indeed use the ordinary sublist selection of the logarithmic lemma. For any partition into \(U,U^c\), it is impossible for both subset-sum sets to each have a fiber of size \(>|H|/2\) in some \(H\)-coset, even if the two cosets are different: the two fibers would sum to an entire coset in \(A\). Thus with probability at least half, every fiber of \(A_U\) has size \(\le |H|/2\). Use that event instead of the small-total-support event in the ordinary proof. For \(f=\sqrt\mu\), \(\mu\) supported on \(A_U\), the total spectral probability of characters trivial on \(H\) is
\[
   \frac1{|H|}\sum_{X\in G/H}\left(\sum_{x\in X} f(x)\right)^2
   \le\frac12
\]
by orthogonality and Cauchy–Schwarz. The same constant follows.

**Reserving signs.** In multiplicative notation, suppose some reserved occurrences have subset products covering the quotient \(G/H\). If a target is missed in the full list, the subset-product set of the remaining occurrences can contain no full \(H\)-coset, since the reserved signs could translate it onto the target. Apply the preceding result to this remaining set, then add at most \(1/2\) per reserved occurrence to the angle cost. The reserved labels must actually span the needed signs by subset products, not only generate them abstractly.

## 2. Single first denominator and a sparse-list test

For \(p\equiv1\bmod4\) prime, \(0<c<p,\ c\equiv3\bmod4\), set \(K=(p+c)/4\). In \(G=(\mathbb Z/c)^\times\) list the prime factors of \(K\) with multiplicity **and append one occurrence of \(p\)**. Let \(A\) be the resulting subset-product set, \(J\) its stabilizer, \(M=|A|/|J|\) and let \(n\) count entries outside \(J\). If both split channels miss at this \(K\), then \(-1\notin A/A\).

Here is the direct implication. A hit without the appended \(p\) gives two divisors of \(K\) summing to zero modulo \(c\), giving the first triple in the logarithmic lemma. A hit using \(p\) gives \(p b+a\equiv0\bmod c\) for some \(a,b\mid K\), by taking the inverse ratio when necessary. Put \(d=Kb/a\), so \(d\mid K^2\) and \(4d\equiv-1\bmod c\). Set
\[
          y=\frac{pK+p^2d}{c},\qquad z=\frac{pK+K^2/d}{c}.
\]
These are integers since \(4K\equiv p\), \(4d\equiv-1\), and their correction factors in \((c y-pK)(c z-pK)=(pK)^2\) give \(4/p=1/K+1/y+1/z\). Both exceed \(K\) as \(p>c\); equality \(y=z\) would force \(pd=K<p\).

Thus a failure forces an odd character trivial on \(J\) with
\[
               L(\chi)\le C_{\rm s}\log M,\qquad C_{\rm s}=C_{\rm o}/4.
\]
There is also a **second**, possibly different, odd character trivial on \(J\) such that
\[
 \prod_{i\notin J}\cos^2(\pi u_i)\ \ge\ 1/M,\qquad
 L(\chi)\le\frac{n}{\pi}\arccos\big(M^{-1/(2n)}\big)\le n/4,
 \quad u_i=\|\arg\chi(g_i)/(2\pi)\|,
\]
where \(i\notin J\) abbreviates \(g_i\notin J\), and the angle conclusion is 0 if \(n=0\). To see this, work in the quotient and let \(\nu\) be the product law taking each label independently with probability \(1/2\). The Fourier coefficients have squared modulus \(\prod_i\cos^2(\pi u_i)\). The support of \(\nu\) is disjoint from its translate by \(-1\), so the average squared modulus over odd characters is precisely \(\sum_x\nu(x)^2\ge1/M\). Apply Jensen to the concave function \(\log\cos(\pi u)\) on \([0,1/2)\) for any odd character attaining this average or more. The last inequality follows from \(M\le2^n\). In particular this second character cannot send **any** label to \(-1\). If \(c=r\) is an inert odd prime, the appended \(p\) therefore rules out the Legendre character in this second test.

The bound \(n/4\) is sharp in arbitrary groups: let \(G=C_4\times C_2^{n-1}\) with generator \(x\) for \(C_4\), \(t=2x\), and labels \(x\) and \(x+e_i\) for the standard basis of the binary part. A signed word giving \(t\) would have to omit every \(x+e_i\), which is impossible with just \(x\) left. Every character with \(\chi(t)=-1\) has angle distance \(1/4\) on every label. This example is for general finite groups, not an assertion about actual prime lists.

## 3. The coupled contour of the prior note

In the arbitrary-inert-prime trichotomy of the prior contour note, keep the definitions \(h=(r-1)/2,\ c=r\) or \(3r\), \(K=(p+c)/4,\ U=p+4r,\ V=p^2+4r\), and the same basic sign obstructions. One may replace its former \(B_h\) everywhere by
\[
                      B_h=2 C_{\rm o}\log(4h)+1 .
\]
Indeed use \(H\) the squares modulo \(r\) in the positive auxiliary sign (the latter sign is absent for \(c=r\)). Restrict the ambient group to the preimage of the sign subgroup spanned by the factors, including the appended \(p\) for \(K\). The target sign belongs to that subgroup when the basic sign obstruction is absent, as checked in the prior note. Reserve a basis of at most two sign occurrences. Their subset products cover the sign quotient since it is elementary abelian of exponent two. Under a miss, the remaining labels satisfy §1 and their subset set has size at most \(4h\). The resulting character restricted to \(H\) is nontrivial. Define \(\psi(x)=\chi(x^2,+)\) on the units modulo \(r\). This is nontrivial and even, since squaring maps onto the squares. For every remaining label its angle is at most twice the original angle; reserved occurrences add at most 1 total, and the appended \(p\) may then be ignored. The coupling by differences of character powers is unchanged. No triple grouping is needed.

## 4. Scope

If a list has \(n\) active entries, every character already has cost \(\le n/2\). The signed logarithmic bound alone improves on this trivial ceiling only if \(n>2C_{\rm s}\log M\); the analogous ordinary ceiling is even higher. For the coupled contour the cost \(B_h\) can vastly exceed the list length. The sparse signed product test is an additional check, not a promise of nontrivial information for every list: many generic short lists admit low-cost odd characters regardless of a miss. Proving a violation at a shift chosen for an arbitrary \(p\) is still missing.
