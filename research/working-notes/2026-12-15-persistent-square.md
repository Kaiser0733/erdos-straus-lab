> Working research. Individual sections may be unrefereed, conditional, or superseded; see ../../PROGRESS.md for the verified results and gaps. No priority claim.

# Pointwise square-source forcing (Dec 15 23:44 IST): every base class is occupied, even though the full gate is open

Continuation of persistent-mixed. This is a candidate analytic proof for independent checking, not a solution or originality claim. Motivation: in https://raw.githubusercontent.com/KokunoYumeto/erdos-straus-foundation/main/research/incoming/es-turn04-square-expansion-20260918/full/core.tex the source (1) uses an inert prime q and h=σq, σ=1 for q≡3 mod4 and 3 otherwise. For odd t with h t²<3p write K_t=(p+h t²)/4. In (3),(5)–(6) of that source the two targets are E: 4u+1 divisible by h t², or M: 4u+p divisible by h t², where u|K_t². Divisibility by h alone is the base test; the still essential condition after it is divisibility of the quotient by t². The following concerns genuine divisors of K_t, **not** just prime factors available in a hypothetical alphabet.

**Pointwise candidate.** For every sufficiently large hard prime p (one of the six square classes mod 840), there is a family of primes q with (q/p)=−1, p^δ<q≤p^{0.155} and ∑1/q≫1 for some fixed δ>0, such that the following holds for each q. With h=σq and for EVERY unit a mod h there are at least p^{0.25} distinct positive odd t≤4p^{0.413}, with h t²<p, at whose source K_t there is a divisor n in (p^{0.413},2p^{0.413}] congruent to a mod h. In particular:
* E is occupied at base h by u=n when a=−1/4. M is occupied at base h by u=nK_t when a=−1. This is **not** yet an E/M hit at the full h t².
* The prime factors across these sources generate the full group of units mod h. No common proper subgroup of the base can explain failure, even though any individual source may be sparse.
* When h≡7 mod8, or after replacing h by 5h in the h≡3 case (an enlarged source, not the original h), one can force both base targets on the SAME sources: take n≡−1/4 mod h and 4|K_t, so E uses u=n, M uses u=4nK_t. Both have the same unresolved lift condition h t²|4n+1. The modified choice has the same sign since (5/p)=1. Allow t≤32p^{0.413} in this last variant.

**Analytic lemma.** Take fixed 0<δ<θ=0.155, α=0.413, X=p^α, U=√X. For a fixed odd squarefree σ in {1,3,5,15} put h=σq for primes q∈(Q,2Q] in the range [p^δ,p^θ]. Write χ_j(d)=(d/j) for Jacobi characters and χ=χ_p χ_h. For all but O(Q p^{-c}) such q for some c=c(δ)>0, uniformly for all unit classes a mod h,
    S_q(a)=∑_{X<n≤2X, n odd, n≡a (h)} ∏_{ℓ|n}(1+χ(ℓ))
          = X/(2h) · C_q + O((X/h) p^{-c}),
    C_q= L(1,χ)(1−χ(2)/2) ∏_{ℓ>2}(1−χ(ℓ)²/ℓ²).
Here ℓ denotes primes. The implied constants are uniform for fixed parameters. Since χ is primitive real of conductor ph, Siegel gives C_q≫_ε p^{−ε} for every fixed ε>0 (ineffective). In particular S_q(a)≥(X/h)p^{−ε} for arbitrarily small fixed ε and sufficiently large p. More generally the proof works for α>1/4+θ and α>2θ. The additional requirement α<(1−θ)/2 for the source application leaves a genuine interval for θ<1/6.

**Proof.** Expand ∏(1+χ(ℓ))=∑_{dm=n} μ²(d)χ_p(d)χ_h(d). A power saving below means p^{−c₀} for some positive c₀ depending only on the fixed exponents; logarithmic factors can always be absorbed by decreasing it.

We use the multiplicative large sieve for primes q∼Q:
    ∑_q∑_{ψ≠ψ₀ mod q} |∑_{d≤L} b_d ψ(d)|² ≪ (Q²+L) ∑|b_d|².
For completeness: by the Gauss sum formula for nonprincipal characters modulo a prime and orthogonality, the left side is at most the sum of |F(r/q)|² over reduced fractions, F(x)=∑ b_d e(dx). They are ≥1/(4Q²) separated on the circle. Average over disjoint intervals of that length and bound variation by 2∫|FF′|; Parseval and Cauchy give the result. The same estimate for the maximum over subintervals of [1,L], taken inside each square, costs O(log²(2L)) by dyadic subdivision, Cauchy and summing over disjoint blocks at each scale.

For d≤U, counting odd m in the progression gives
    X/(2h)∑_{d≤U, d odd} μ²(d)χ(d)/d + O(U).
Since h≪p^θ, U=p^{0.2065}≫h by a power. To replace the truncated series by C_q, sum the square error over q: on a dyadic block D≥U use the large sieve with b_d=1_{d odd} μ²(d)χ_p(d)χ_σ(d)/d and ψ=χ_q to get a bound ≪1+Q²/D. Up to D=p⁴ the sum over blocks, including Cauchy losses, is ≪log²p·(1+Q²/U), saving a power compared with Q. The rest is uniformly negligible: expanding μ² as a square-divisor sum, the partial sums through Y>ph are ≪∑_{j≤√Y}min(Y/j²,2ph)≪√(Yph), by periodic cancellation of the odd-restricted χ. Partial summation gives a tail ≪√(ph/p⁴). The absolutely convergent square factors give the displayed Euler expression by factoring out L(s,χ) for s>1 and letting s↓1.

For d>U, use χ_h(d)=χ_h(a)χ_h(m). Write b_d=1_{d odd} μ²(d)χ_p(d). Restrict to dyadic M<m≤2M (including m=1 in the first block), m odd and coprime to h, M≪U, d in I_m=(max(U,X/m),2X/m]⊂[1,L] where L≍X/M, L≫U. The task is to bound the sum over q of the maximum over a of the absolute tail by ≪X p^{-c₀}.

If M≤p^γ, γ=0.001, apply Burgess directly to ∑_{d∈I_m, d≡a/m (h)} b_d. Its bound is ≪(L/Q)p^{-c₀}, because L/Q≫p^{α−θ−γ}=p^{0.257}. Explicitly expand μ²(d) by j²|d, use individual Burgess in the progression for j≤p^γ, with interval budget ≍L/(h j²)≫p^{0.255} (odd j coprime to h, step 2h invertible mod p), and trivially bound shorter partial intervals if necessary. The tail j>p^γ costs ≪ L/(Q p^γ)+√L, negligible by a power. This sums to the desired bound.

For M>p^γ, subtract the principal average over the q-component only. For b a unit mod h put
    Δ_b(I,h)=∑_{d∈I,d≡b (h)} b_d − (1/(q−1))∑_{d∈I,d≡b (σ),q∤d} b_d.
Then
    ∑_q ∑_{b mod h}* max_I |Δ_b(I,h)|² ≪_σ log²(2L) (Q²+L)L/Q.
For each fixed dyadic subinterval this is orthogonality over q for the finitely many fixed classes mod σ, followed by the large sieve. For the maximum over I apply the dyadic decomposition to the discrepancies **before** orthogonality, so the optimizing interval can depend on the residue. Each b=a/m occurs O(1+M/Q) times. Cauchy therefore bounds the total discrepancy error, even after taking the maximizing a for each q, by
    ≪ log(2L) · √(Q M (1+M/Q) (Q²+L)L/Q).
Relative to X≍ML its square, ignoring logs, is O(Q²/X + 1/M + Q/L + 1/Q), a power saving in this range.

For the subtracted principal average, if M≤Q p^γ then L≫p^{0.257}. Apply the same μ²–Burgess estimate now in a fixed progression modulo σ (and odd), deleting multiples of q trivially; the unaveraged bound is ≪L p^{-c₀}, enough after the 1/(q−1). If M>Q p^γ switch the m,d order. For each d the allowed m are in an interval and fixed class modulo 2σ, carrying χ_h(m)=χ_σ(m)χ_q(m). A complete q-period sums to zero and the residual costs O(q). Thus the principal term per q is ≪L and the sum over q is ≪QL≪X p^{−γ}. Markov on the total large-d bound and the preceding small-d second moment proves the lemma (decrease c as needed).

**Application.** The positive reciprocal mass of inert q in this range was proved in persistent-cross, §pointwise paired-direction, from the rough-number form of Burgess–Vinogradov, since 1/(4√e)<0.155. Taking a union over O(log p) dyadic intervals and the four σ removes o(1) of that mass. For each n counted with nonzero weight, all primes ℓ|n satisfy χ(ℓ)=1. When h≡3 mod4, quadratic reciprocity identifies χ(ℓ)=(−p h/ℓ). Thus t²≡−p/h mod n has exactly ∏(1+χ(ℓ)) roots by Hensel and CRT (n odd and coprime to ph). Each has a positive odd representative t≤2n, and h t²≪p^{θ+2α}=p^{0.981}<p. To require 4|K_t when h≡7 mod8, combine the root with one prescribed odd class modulo 16 solving t²≡−p/h mod16, possible since p≡1 mod8. This may multiply the representative bound by 8. Each t can have arisen from at most τ(K_t)=p^{o(1)} different n. Thus each class has at least p^{0.25} distinct sources since α−θ=0.258. Divisibility by the base h is literal for the stated u; full divisibility by h t² remains unresolved.

Standard input references: Burgess prime-modulus interval theorem, https://people.kth.se/~kurlberg/expsum/burgess.pdf Thm. 1; Siegel lower bound as stated at https://arxiv.org/pdf/1907.11745 p. 11. No density assumption on the input prime p.



## A carry obstruction that survives any independently varied second divisor (Dec15 23:51 IST)

Here is why mass of base placements, even with choice of extra divisors or characters, cannot automatically force the missing t². A candidate unconditional theorem:

For 2≤Y≤√(3X), count all decompositions at primes p≤X, p≡1 mod4, marked by a denominator K=(p+f)/4<p with f≡3 mod4 and t²|f for some integer t≥Y. Then the total is
    ≪_ε X^{1+ε} Y^{-2/11}    in Type I,      ≪_ε X^{1+ε}/Y    in Type II.
In particular outside O_δ(X^{1−δ/6}) exceptional primes, no shift with a square multiplier t≥p^δ can possibly work, for each fixed 0<δ<1/2 (apply dyadically). This also controls any smaller marked-shift range such as f<p. It is a statement about where solutions can occur, NOT a statement that solutions do occur. It shows that a positive-power collection of genuinely occupied base selectors per p generally contains almost exclusively unliftable states. A universal approach via those selectors must either control t=p^{o(1)} or change the shift rather than just improve the second divisor at the same large t.

Type II proof. The usual parametrization gives p=4mab−f, f=(a+b)/s, K=mab<X. Order a≤b. In dyadic blocks M,A,B with MAB≪X, for given a and t, t²|a+b has O(B/t²) choices of b because t²≤a+b≪B. Sum t≥Y. Each (m,a,b) allows at most τ(a+b) choices of s and then p is determined. This gives the claimed bound.

Type I proof. Use (m s a,m s b,p m a b), with K=m s a the marked denominator, g=(a+b)/s, f=4m s a−p. Here f g=4m a²+1 and m s a<X; a need not be the smaller coordinate. For fixed m,a, at most X/(ma) choices of s and τ(4m a²+1) choices of f suffice, since p and b are then determined. It remains to prove, with m≈M,a≈A,t≈Z, Z≥Y/2, the dyadic bound
    #{(a,m,t,v): t² v−4a² m=1} ≪_ε X^ε M A Z^{-2/11}.          (∗)
Write P=MA, R=max(M,A), and η=2/11. All variables are polynomially bounded in X.

1. Fixing t, count m modulo t² for each a, or a modulo t² for each m (at most 2^{ω(t)} roots for the latter, since t is odd and units are required). Taking the better bound gives ≪ X^{o(1)}(P/Z+Z min(M,A)), enough for R≥Z^{1+η}.
2. For fixed m,v there are O(log X) possible a,t. Sort the positive numbers t√v+2a√m; the ratio of a larger to a smaller is an algebraic unit C+D√(mv) with integers C,D and norm 1, by t²v−4a²m=1. Its inverse is the positive conjugate, so C≥2; hence successive numbers grow at least geometrically. The argument also holds if mv is square, and equality of two values gives equality of t,a. Since v≪MA²/Z² the resulting bound is ≪ (P²/Z²)log X, enough if P≤Z^{2−η}.
3. In the remaining balanced case R<Z^{1+η}, P>Z^{2−η}, use Thomas Reuss, Theorem 1 in https://arxiv.org/pdf/1212.3150, with k=2, l=1, h=1 there; d=2a, e=t, u=m, v=v, x≈MA², D≈A, E≈Z, U≈M, V≈MA²/Z². Constant-factor dyadic ranges can be partitioned into finitely many narrow boxes satisfying U=x/D²,V=x/E² exactly as a parameter convention: center d₀,e₀,u₀ at ratios 3/2 to D,E,U and set x=d₀²u₀/(3/2)³, so v₀≈d₀²u₀/e₀² is also centered at 3/2 to V, with negligible +1. Bounded Z is trivial. Write α=log A/log Z, S=log P/log Z. Then 1−2η≤α,S−α≤1+η, 2−η≤S≤2+2η, and
    log_Z(DE)=α+1+o(1),    log_Z(UV)=2S−2+o(1),    log_Z x=α+S+o(1).
Both products have logarithms comparable to log x, and DE≫√x since S−α<2. The determinant parameter of Reuss has log_Z asymptotic exponent
    μ=(9/8)(α+1)(2S−2)/(α+S).
The better square-root term has exponent F=min((α+1)/2,S−1)+μ/2. For fixed α, S−F is minimized at S=(α+3)/2: below there it equals 1−(9/8)(α+1)(S−1)/(α+S), decreasing; above there its derivative is 1−(9/8)(α+1)²/(α+S)²>0. At this junction the gap is
    S−F=1−(3/8)(α+1) ≥ 1/4−3η/8=η.
The additive D+E or U+V terms also have exponent ≤S−η: for D,E this follows from S≥2−η and α≤1+η; for U,V the respective gaps are α and 2−α. Hence (∗) follows, absorbing the arbitrarily small ε loss. Summation over dyads proves the theorem.

This proof uses the actual dyadic determinant estimate for consecutive square-divisor structures, not a signed squarefree-pair asymptotic. It does not exclude individual large-t solutions; in particular it is compatible with polynomially large individual examples. Need independent referee before treating as a result.


Audit note. The Type I tail can avoid any parametrization issue: write the marker w=m a² with m squarefree. Since w|K², we have K=m a s, f|4m a²+1 and p=4mas−f. This directly gives the counting weight used above. A viable base E placement that avoids the immediate size failure of 4n+1 when t≈n is n≡−p²/4 mod h, u=K_t²/n. Then E holds at h; the exact unresolved lift is h t²|p²+4n since 4n(4u+1)=(p+h t²)²+4n. A different destination f instead of h t² amounts to a factor f|p²+4n with f≡−p mod4n. In particular taking n from a large square source supplies h|p²+4n and a square root of −p/h modulo n but NOT the needed divisor in the prescribed residue class.

## Dec 16 IST, pointwise square-source escape: logarithmic instead of square-root logarithmic (candidate)
Comparison confined to [Turn 4 public workbench](https://github.com/KokunoYumeto/erdos-straus-foundation/blob/main/research/incoming/es-turn04-square-expansion-20260918/README.md) and [its setup](https://raw.githubusercontent.com/KokunoYumeto/erdos-straus-foundation/main/research/incoming/es-turn04-square-expansion-20260918/full/core.tex). The given workbench obtains an at-most-five finite exit theorem (still stronger at small p) and an arbitrary-size p<16^(m²) bound for closed sets of m nonresidue prime vertices. The candidate below reaches p<20^m for every m. No priority claim; this is a forced factor-supply theorem, NOT a full selector and NOT Erdős–Straus.

Take a prime p ≡ 1,121,169,289,361,529 (mod 840) and vertices q<p prime with (q/p)=−1. Then q≥11 because 2,3,5,7 are residues; there is at least one vertex by factoring any nonresidue. Write σ_q=1 when q≡3 mod4 and 3 otherwise. For every positive odd t<T_q:=√(3p/(σ_q q)) draw an edge from q to each nonresidue prime ℓ dividing A=(p+σ_q q t²)/4. We have p/4<A<p, (A/p)=−1 and ℓ≠q, hence at least one such edge per t. Let S be a nonempty set closed under these edges, m=|S|≥2 and r=min S. In fact it suffices that one successor in S exist for each valid pair (q,t). Let b_q be the number of allowed t; b_q≥1 and T_q≤2b_q+1.

**Weighted directed cycle lemma.** Suppose a finite loopless directed graph has at least one edge per vertex, distinct successors among outgoing edges of each vertex, and costs C_e≥1. Put Z_v=∑_{e:v→w} C_e^(−1/2). A directed simple cycle exists with
  ∏_{e on cycle} C_e ≤ ∏_{v in graph}(1+1/Z_v)².
Proof. Give each vertex an independent exponential random variable X_v of mean one. At v choose an edge e:v→w minimizing X_w/P_e with P_e=C_e^(−1/2)/Z_v. Let Y_v be this minimum. Its tail is exp(−x∑P_e)=exp(−x) by distinct successors; Y_v is independent of X_v since no self-loop. No joint independence of the various Y_v is required. On a cycle of the resulting functional graph,
  ∑_{e on cycle} log √C_e = ∑_{v on cycle} log(Y_v/(Z_v X_v))
                          ≤ ∑_{v in graph} [log(Y_v/(Z_v X_v))]_+,
because the successor X_w factors permute on the cycle and √C_e=Y_v/(Z_v X_w). The minimum log-cost of a cycle is bounded by this random sum on every realization (ties arbitrary). The mean at each vertex is ∫_0^∞(1+Z_v exp(s))^(−1) ds=log(1+1/Z_v). Sum and exponentiate.

**Case r>(3p)^(1/3).** At every q∈S choose one successor ℓ in S per t. These successors are distinct: two labels with the same ℓ imply t≡±t′ mod ℓ since ℓ∤σ_q q. Both are odd, <T_q≤√(3p/r)<r≤ℓ. Their sum is even <2ℓ so cannot equal ℓ. Use C_{q,t}=p/q+σ_q t². On a cycle q_1,…,q_j,q_1 put d_i=(p+σ_i q_i t_i²)/(4q_{i+1}). Then ∏ C_i=∏4d_i>∏ σ_i t_i², and ∏4d_i≡∏ σ_i t_i² mod p by cancellation of nonzero q_i. Thus every cycle cost product is >p. On the other hand for b=b_q, the mean of the b outgoing costs equals
  p/q+σ_q(4b²−1)/3 ≤ σ_q((2b+1)²+4b²−1)/3 ≤ 8b²+4b ≤12b².
Jensen therefore gives Z_q≥1/√12. The cycle lemma yields p<(1+√12)^(2m)<20^m.

**Case r≤(3p)^(1/3).** Put T=T_r, b=b_r, so p≤r T² and p≤√3 T³. Each ℓ in S except r covers at most two residue classes of j with t=2j−1, since ℓ∤σ_r r. Together they cover 1,…,b.
If r<4m then m≥3. By CRT inclusion–exclusion the count left after deleting all classes equals b times the product of (1−number of deleted classes/ℓ), with absolute error ≤3^(m−1): each intersection of k primes has at most 2^k classes, each contributing error at most 1. The remaining count vanishes, so b≤3^(m−1)∏_{ℓ≠r}(1−2/ℓ)^(−1) ≤3^(m−1)(2m+9)/11, since the j-th ℓ≥13+2(j−1) and the comparison product telescopes. Consequently
  p<4m[2·3^(m−1)(2m+9)/11+1]² <20^m.
The second inequality holds at m=3 (ratio 0.979 rounded), and its ratio after dividing by 20^m drops by a factor at most ((m+1)/m)(9/20)((2m+11)/(2m+9))²<1 at each step.
If r≥4m then b≤(m−1)(2b/r+2), giving b≤4m(m−1)/(m+1). For m=2,3 this implies b≤2,6 respectively and p≤√3(2b+1)³<20^m. For m≥4, T≤2b+1<8m, giving p≤√3(8m)³<20^m, first true at m=4 and decreasing relative to 20^m thereafter. The numerical inequalities also passed independent exact-fraction checks through m=100.

**Consequence.** From any one starting vertex, the reachable set has size >log p/log 20. Any S of size ≤log p/log 20 admits a label (q,t) for which ALL nonresidue prime factors leave S. This does not assert that an arbitrary neighboring prime, arbitrary t, or any resulting A passes E/M. It forces repeated exits even under a hostile choice of one actual successor per source; it does not defeat the large-square carry obstruction above. To seek a full selector, change destination away from the original expensive source rather than assume its carry lifts.

## Dec16 00:08 IST. Selector transposition and a profinite obstruction beyond quadratic residues (candidate)
This changes the destination instead of trying to lift a large square. Use [Elsholtz–Tao](https://arxiv.org/pdf/1107.1010), notably Propositions 1.7 and 1.9 (all seven polynomial congruence families). No novelty claim. Statements here concern polynomial congruence methods and literal transfers; no global ES assertion.

For odd n, a Type I or II source in the following normalized coordinates is given by coprime a,b>0 and m,s>0, g=(a+b)/s an integer, with
    I:   4mab−1=n g,    gcd(n,msab)=1;      (m s a, m s b, n m a b);
    II:  4mab−g=n,      gcd(n,mab)=1;       (m a b, n m s a, n m s b).
In fact the II identities are still a valid decomposition without gcd(n,m)=1. Keep that distinction when counting. The actual selector letter is u=−a/b mod n, allowing interchanging a,b. For an odd prime power n=r^j it is always a nonsquare mod r, and j is odd. Indeed gcd(g,ab)=1; in I, n g≡−1 mod4ab; in II, n g≡−g² mod4ab. The odd quadratic character t↦(−ab/t) has conductor dividing 4ab and takes −1 to −1. Thus (−ab/(n g))=−1 while (−ab/g)=1 since b≡−a mod g. Hence (−ab/r)^j=−1 as claimed; in particular r∤a+b. In II, even without the gcd condition on m, this forces r∤m since otherwise r|g. These coordinates with gcd(a,b)=1 are uniquely recovered from the ordered displayed triples: reduce the ratio of the same-type pair to get a,b; the remaining denominator fixes m; then s. Consequently the source counts are bounded by ET Prop.1.7.

**Two constructive changes of destination.**
* If type I holds at n and p≡1 mod g, p≡−a/b mod n with gcd(g,n)=1, then p has a split of the type-II form. Indeed F=4mab−1=n g, p≡−4ma² mod F; B=(p b+a)/F is integral and (a+B)/b is integral. The new triple is (m a B,p m b a,p m b B).
* If type II holds at n, R|n|R², gcd(n,4ms)=1, p≡1 mod4ms and p≡−a/b mod R, then p has a split of the type-I form. Put f=4msa−1, f'=4msb−1. Then f f'=4ms² n+1 and f b≡a mod n. Write A=s(n/R), D=m(R²/n), so f|4A²D+1, 4AD=4msR and p≡−f mod4AD. Thus S=(p+f)/(4AD)>0, B=(p f'+1)/(4AD)=S f'−A>0 are integers. The new triple is (D S A,D S B,p D A B). The integrality and positivity follow directly even when one ignores coprimality at the new target. The first rule uses 4mab≡1 mod n; the second uses f b=a+n s.
The displayed congruences on p can be tested at any prime, independent of the following local obstruction.

**Exact one-prime transposition.** Fix an odd prime r. Consider a profinite unit P with component u∈Z_r^× a nonsquare and component 1 at every other prime. This just means that for every finite modulus, select the CRT class with the indicated residues. P lies in some polynomially solvable primitive class iff u lies in at least one of the following cylinders:
    source I at r^j:    u≡−a/b mod r^j;
    source II at r^j:   u≡−a/b mod r^((j+1)/2),
where j runs through positive odd integers. No actual prime equals this formal unit. The two constructions above prove sufficiency; the cylinders apply because g and 4ms respectively are prime to r. Each gives a polynomial class by the ET classification or the literal formulas.

Necessity: ET Prop.1.9 and Dirichlet reduce to membership in one of its seven families. Indeed if a primitive polynomially solvable class contains P but P avoids every listed class in a given finite covering, the combined CRT residue of P gives arbitrarily large actual primes in the class outside that covering. Label the ET families in the order printed I1,…,I4, II1,…,II3.
* I1: P≡−f mod4ad, f|4a²d+1. Put 4ad=M r^k, M=4b d₀, a=b r^i, d=d₀ r^(k−i), r∤M. Then f=Mx−1 and (4a²d+1)/f=My−1 with positive x,y. Subtract 1 in their product and divide by M to obtain
     r^(k+i)=4d₀ x y−(x+y)/b.
If k=0 this is impossible since the RHS≥4xy−x−y≥2. Else neither x nor y is divisible by r because u≠1 mod r, f≡−u and the other factor≡−1/u mod r. Here b|(x+y), and we normalize the pair as explained below. The selector is −x/y≡−f≡u mod r^k since f y≡x mod r^(k+i). Thus we get a II cylinder with j=k+i≤2k.
* II1: P≡−e mod4ab, e|(a+b), gcd(e,4ab)=1. Write a=x r^i,b=y r^(k−i) with i≤k/2, r∤xy. Then e=4xy m−1 and e|(x+r^(k−2i)y). Set j=k−2i, z=(x+r^j y)/e. The case j=0 is impossible as e≥4xy−1>x+y. Now r^j=4m x z−(x+z)/y, r∤xz, and u≡−e≡−x/z mod r^j, a II cylinder. I4 is II1 by inversion, with both letters allowed.
* II2: P≡−4a²d mod f, 4ad|f+1. Write b=(f+1)/(4ad), f=r^k g, r∤g. Since 4abd≡1 mod f, g|(a+b). If k=0, f≥4ab−1>a+b, impossible. Otherwise r∤ab and u≡−a/b mod r^k, yielding a I source at r^k (r∤a+b as u≠1). Normalize as below.
* I2: P≡−f mod4ac, P≡−c/a mod f with coprime moduli. If r∤f then f|a+c, reducing to II1. Else 4ac|f+1, so −c/a≡−4c²((f+1)/(4ac)) mod f, reducing to II2. I3: P≡−f mod4cd, P²≡−4c²d mod f with coprime moduli. If r∤f reduce to I1, else 4cd|f+1, which makes the square congruence impossible: (−4c²d/f)=−1 by the odd character of conductor dividing 4d. II3: P≡−4a²d−e mod4ade, gcd(4ad,e)=1. If r∤e reduce to I1 with f=e; else 4ad|e+1, reducing to II2.

**Normalization (essential).** In the just-derived parameter pairs, gcd(a,b)=1 need not hold before normalization. In I, if h=gcd(a,b), then gcd(g,h)=1 since g|4mab−1, so h|s. Replace a,b by a/h,b/h and m,s by m h²,s/h. In II, h is coprime to n and hence coprime to g by the same equation. Thus again h|s and the same substitution works. In both cases the selector −a/b is unchanged since h is coprime to r; II countability by ET now follows from r∤m, derived above from reciprocity or directly from u≠1.

**Obstruction.** By ET Prop.1.7 the number of possible letters at level j is ≪ r^(j(3/5+ε)) in I and ≪ r^(j(2/5+ε)) in II. For random nonsquare u the weight of each cylinder mod r^k is ≤3 r^(−k) for r≥3. (For r=3 the exact probability equals 3·3^(−k).) Summing geometric series over odd j yields
    proportion covered ≪ r^(−2/5+o(1)),  and by j≥3 alone ≪ r^(−4/5+o(1)).
In particular, for every sufficiently large prime r and all but O(r^(3/5+o(1))) of its nonsquare residues, there is NO finite collection of positive polynomial formulas covering all large primes in that nonsquare residue, even allowing arbitrary auxiliary residue tests. If such a finite list covered the primes, each rational-polynomial identity's integrality classes are periodic after clearing denominators, and all sufficiently large valid inputs for that identity lie in finitely many solvable primitive classes except for finitely many primes dividing the periods. A CRT lift outside the union has arbitrarily large primes. These primes can simultaneously be taken ≡1 mod any prescribed r-coprime modulus, hence even with least nonresidue exactly r (take r>7 and prescribe 8 and every smaller odd prime). This strengthens the method obstruction from formal local squares to formal units with a prescribed nonsquare. The same argument applies to finitely many rational-function triples taking positive integral values infinitely often: divide numerator by denominator, clear fixed denominators in the polynomial quotient; the remainder tends to zero and hence must vanish at all large integral evaluations. This does not exclude nonpolynomial adaptive choices.


### Precision and a converse density surprise, 00:11 IST
In I1, j=k+i≤2k is odd by the normalized II character argument, hence (j+1)/2≤k. In I4 inversion is harmless because interchanging the same-type pair interchanges a,b and inverts −a/b. In the obstruction, each mod-r nonsquare residue whose ENTIRE r-adic fibre is covered costs mass 2/(r−1) in the normalized nonsquare measure. Thus at most O(r^(3/5+o(1))) residues have every lift covered. This does **not** assert any residue has no covered lift; for every other residue, at least one profinite lift remains outside every polynomial class. The j≥3 part can fully cover at most O(r^(1/5+o(1))) additional whole fibres, by its mass bound.

In fact the covered part is **open dense among nonsquare r-adic units for every odd prime r**, although its measure there tends to zero as r grows. Given any prescribed nonsquare unit v mod r^L, construct a normalized II source at r^j with b=1, −a≡v mod r^L, j odd and j≥2L+1. All choices of primes below follow by Dirichlet and the CRT.
* If r≡3 mod4, take a prime a≡3 mod4, a≡−v mod r^L. Then (a/r)=+1, (r/a)=−1. Take j a sufficiently large odd multiple of (a−1)/2. Euler gives r^j≡−1 mod a. As r^j≡−1 mod4, set m=(r^j+1)/(4a), s=a+1, g=1.
* If r≡1 mod4, set a=2C, s=1, g=a+1. We need C≡−v/2 mod r^L and C≡−(r+1)/2 mod4, along with r^j≡−1 mod C. For r≡1 mod8 the desired class of C is a nonsquare mod r; take one prime C≡3 mod4 in that class. For r≡5 mod8 the desired class is a square mod r; express it mod r^L as a product of two nonsquare unit classes (divide by any chosen nonsquare), and take two distinct primes ≡3 mod4 in those classes. Their product C≡1 mod4 as required. In either case each prime ℓ|C has (r/ℓ)=−1, so take j a sufficiently large odd multiple of all (ℓ−1)/2. This gives r^j≡−1 mod C. Since r^j≡r mod8, r^j+2C+1 is divisible by 8C. Thus m=(r^j+a+1)/(4a) is integral.
In both cases m,s are coprime to r since a≡−v≠−1 mod r, and the II cylinder of radius r^(−(j+1)/2) sits inside the prescribed fibre. There is therefore no single letter missing entirely, even to any fixed finite depth. For all sufficiently large r this gives a closed nowhere-dense survivor of positive measure, not an actual prime and not an ES counterexample.

Arithmetic sanity check: enumerated 1,522 normalized un-oriented sources with odd primes 3≤r≤211, odd j≥1 and r^j≤10,000. Split counts I,II: (700,282) at j=1 and (380,160) thereafter. Verified all selector symbols, source identities and 1,718 literal cross-destination identities (one congruent positive target per orientation retained, all allowed R for II) by integer cross-products. Small r mod-r letters absent at j=1 include {5,7} at r=17 and {2,3,10,13} at r=19; these are NOT absent after projection from all higher levels.
