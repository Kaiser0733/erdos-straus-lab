# The restricted Type II count has variance asymptotic to its mean

16 December 2026. **Proof candidate; no priority claim.** Strengthening of **pointwise-profinite-concentration**, keeping the exact same box, constants and notation. No full Poisson law, higher moments, or result about the variance of all solutions is claimed.

For every fixed \(J>0\), writing \(L=\log X\), the claim is
\[
 \boxed{\quad
     \mathbb E_q Z_X(q)=\kappa L^3+O_J(L^{-J}),\qquad
     \operatorname{Var}_q Z_X(q)=\kappa L^3+O_J(L^{-J}).
       \quad}                                                       \tag{1}
\]
Consequently for any fixed \(\lambda<\kappa\), at most \(O_\lambda(X/(\log X)^4)\) primes \(X<q\le2X\) have fewer than \(\lambda(\log X)^3\) of the explicit distinct triples in that box, by Chebyshev's inequality and the prime count. This is not a claim that these exceptional primes lack other solutions.

## 1. Uniform finite-modulus approximation

Use the harmonic law from §3 of the companion, and the limiting law at modulus m, namely uniform residues of A,B,D conditional on \((A,B,m)=1\). For every \(m\le X^{0.002}\), the total variation distance between these laws on residues is \(O(X^{-0.004})\). Also
\[
 J_X=\frac{(1/50-1/100)^2(1/8-1/10)}{\zeta(2)} L^3+O(X^{-0.004}).
\]
Here is a direct verification. Before restricting \((A,B)=1\), harmonic mass on a coordinate interval \([X^\alpha,X^\beta]\) is \((\beta-\alpha)L+O(X^{-\alpha})\) by integral comparison. Use Möbius inversion to impose \((A,B)=1\), summing over common divisors r with coefficient \(\mu(r)\). The normalized total variation cost of terms \(r>X^{0.005}\) is \(O(X^{-0.005})\) by the unrestricted probability bound \(O(r^{-2})\) of a simultaneous multiple. For \(r\le X^{0.005}\), the multiples of r in each of the first two coordinates have harmonic mass
\[
  (\beta-\alpha)L/r+O(X^{-\alpha})
\]
before normalization, by considering the shortened interval divided by r and the extra weight \(1/r\). Their conditional residue law modulo m is uniform on multiples of \((r,m)\) up to total variation \(O(mrX^{-\alpha})\): on the shortened interval each class modulo m has harmonic sum equal to the interval's logarithmic length divided by m plus \(O(rX^{-\alpha})\), by partial summation, and pushing residues forward by multiplying by r does not increase the error. For D use \(r=1\). In the joint unrestricted probability sum the error thus costs
\[
    \ll \sum_{r\le X^{0.005}} r^{-2} m r X^{-0.01}
           \ll X^{-0.008}L.
\]
The ideal signed mixture extends to every r with tail \(O(X^{-0.005})\); by CRT its mass is \(1/\zeta(2)\) and its normalization is exactly the stated conditional law. Indeed for each prime dividing m it removes the event where both residues vanish modulo this prime, of probability \(1/p^2\), and the other primes contribute scalar factors \(1-1/p^2\). This proves both estimates after normalization and absorbs all log factors.

Let \(G=X^{0.0004},\ U=G^2\), writing sums with real bounds in the usual integer sense. Set
\[
    W_*(s)=\sum_{\substack{k\mid s\\k\le U}}\frac{\mu^2(k)}{\varphi(k)}.
\]
The full sum is \(W(s)=s/\varphi(s)\). For every fixed small \(\epsilon>0\),
\[
       \mathbf E (W-W_*)\ll_\epsilon X^\epsilon(U^{-1}+X^{-0.10}).             \tag{2}
\]
Indeed a given \(k\mid s\) costs \(O(1/k+X^{-0.10})\) in harmonic probability, and \(1/\varphi(k)\le\tau(k)/k\ll_\epsilon k^{-1+\epsilon}\). In the ideal finite-modulus laws the probability of \(k\mid s\) is at most \(1/k\), by fixing A,B and using uniform D. Therefore the first-moment calculation of the companion now has power-saving error: the truncated sum has coefficient mass \(O_\epsilon(X^\epsilon)\), so replacing each term by its ideal mean costs \(O_\epsilon(X^{-0.004+\epsilon})\), and extending the ideal sum costs \(O_\epsilon(X^\epsilon/U)\). Its limit is the product w of the companion. Since
\(1/\varphi(s)=W(s)(1+O(X^{-0.12}))/(4ABD)\) uniformly, this gives \(M_1=\kappa L^3+O(X^{-c})\) for some absolute \(c>0\).

## 2. An off-diagonal identity

Put \(F(g)=\varphi(g)1_{g\mid\Delta}\), with \(\Delta=BA'-B'A\). By Möbius inversion in the common divisor g define the truncation
\[
      F_*(g)=\sum_{\substack{d\mid g\\d\le G}} H_d,\qquad
      H_d=\sum_{e\mid d}\mu(d/e)\varphi(e)1_{e\mid\Delta}.
\]
Thus \(F_*=F\) at \(g\le G\); \(|H_d|\le d\) by \(\sum_{e\mid d}\varphi(e)=d\). In particular
\[
                |F_*(g)|\le\tau(g)\min(G,g).
\]
We have
\[
 \mathbf E\!\left[W(s)W(s') F(g)\,1_{t\ne t'}\right]
        =\mathbf E[W_*(s)W_*(s') F_*(g)] +O(X^{-c})                        \tag{3}
\]
for some absolute \(c>0\), which may decrease from line to line.

Here are all truncation details. Throughout, any fixed number of factors \(W(s),W(s'),\tau(s),\tau(g)\) etc. is \(O_\epsilon(X^\epsilon)\) by the elementary divisor bound.

* For unequal ratios \(\Delta\ne0,\ g>G\), the contribution with F has power saving by the explicit bound \(O(G^{-3/4}+X^{-1/400})\) in §4 of the companion. To handle \(F_*\) there, put \(h=(g,\Delta)\). Then \(|F_*|\le\tau(g)h\) by summing \(\varphi(e)\) over \(e\mid h\) for each d. If \(h\le\sqrt G\), use
\[
           \mathbf P(g>G)\ll_\epsilon X^\epsilon(1/G+X^{-0.10}),
\]
because after fixing \(A,B,D,A',B'\) we sum the one-class bound for \(D'\) over \(d\mid s,\ d>G\). If \(h>\sqrt G\), then \(h\le X^{0.04}\) and
\[
 \mathbf E[h\,1_{\Delta\ne0,\ h>\sqrt G}]
  \ll\sum_{\sqrt G<d\le X^{0.04}} d\cdot d^{-2}(d^{-1}+X^{-0.01})
   \ll G^{-1/2}+X^{-0.01}L
\]
using the joint divisibility estimate of §4. Both bounds absorb the divisor factors with \(\epsilon\) sufficiently small.
* Equal ratios off the exact diagonal contribute \(O_\epsilon(X^{-0.02+\epsilon})\) to either expectation by the \(D'>D\) argument and symmetry in §4, since both weights are at most \(g X^{O(\epsilon)}\). The exact diagonal is absent on the left and negligible on the right: its probability is \(O(X^{-0.12})\) by the largest harmonic point mass, and the truncated weight costs \(O_\epsilon(GX^\epsilon)\).
* Replacing both W's by \(W_*\) alongside \(F_*\) costs \(O_\epsilon(GX^\epsilon (U^{-1}+X^{-0.10}))\) by (2). As \(U=G^2\), this proves (3).

Expand the right side of (3) over \(d\le G,\ k,k'\le U\) with indicators \(d\mid s,s'\), \(k\mid s,\ k'\mid s'\). Each term depends only on residues modulo \([d,k,k']\le GU^2=X^{0.002}\). Its expectation can be replaced by the two independent ideal finite-modulus laws: the total cost is
\[
      \ll_\epsilon X^{-0.004+\epsilon}\sum_{d\le G}d
                        \ll_\epsilon X^{-0.004+\epsilon}G^2 ,
\]
using \(|H_d|\le d\) and the coefficient sums for k and \(k'\). Under the ideal laws, condition on the two residues of s and \(s'\). When d divides both, the ratio \(B/A\) modulo every \(e\mid d\) is uniform among the units and likewise for the other tuple independently, precisely as in §3 of the companion. Hence
\[
                  \mathbf E_{\rm ideal}(H_d\mid s,s')
                           =\sum_{e\mid d}\mu(d/e)=1_{d=1}.
\]
All \(d>1\) terms vanish. The \(d=1\) terms give the square of the truncated ideal first moment, i.e. \(w^2+O(X^{-c})\). Thus (3) and the uniform replacement of \(1/\varphi(s)\) give \(M_2-M_1=M_1^2+O(X^{-c})\), since the exact diagonal in \(M_2\) is \(M_1\).

## 3. Return to primes

In the weighted Bombieri–Vinogradov step of the companion, the log power of saving is arbitrary by choosing the original log power sufficiently large. The same is true of \(b_X-1\) there by the modulus-one term. Thus the prime first and second moments differ from \(M_1,M_2\) by \(O_J(L^{-J})\) for each fixed J, using \(M_1=O(L^3), M_2=O(L^6)\). Applying this with spare powers when squaring the first moment proves (1).
