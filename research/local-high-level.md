# High prime powers do not rescue a whole local class

**Status:** candidate method-limit theorem pending independent review. No priority claim. This is a negative result about a fixed class of proof strategies, not an Erdős–Straus proof or counterexample. Companion notes used: *A local barrier even after arbitrary finite refinements*, *Exact local duality behind the finite-menu barrier*, and (only for the final example) *Defect-two profiles at the first local level*.

## Statement

Fix an odd prime r and c in (Z/rZ)*. Let H*(r) consist of those c for which **there exist** an integer M≥1 coprime to r and a fixed finite list of triples of rational functions over Q in z, such that every sufficiently large prime

    z = c mod r,      z = 1 mod M

gets a positive integer three-unit-fraction decomposition of 4/z by some member of the list. M and the list may depend on r,c. Arbitrary finite residue refinements and arbitrary choices among the list are allowed. Without the possibility of choosing M the equivalence below is not asserted.

For all sufficiently large primes r, H*(r) is exactly the set of the following residues, with both orientations allowed:

    I.   −u/v mod r,     4D u v=r e+1,   u+v=e s,
         gcd(u,v)=gcd(r,D s u v)=1.

    II.  −b/d mod r,     4D b d=r+e,     b+d=e s,
         gcd(b,d)=gcd(r,D b d)=1.

All variables are positive integers. In words, a finite menu works on some such restricted progression exactly when the class is a negative ratio from an ordinary primitive split of 4/r itself. The conclusion rules out attempts to rescue an entire failed first-level class by passing to higher powers. It does not prohibit hitting some, or even infinitely many, individual lifts.

## Reduction to two bounds

By local duality each listed residue gives a single polynomial construction with an appropriate M. Conversely, a finite menu as above forces **all** compatible r-adic lifts of c to be supported in the sense of that note, by CRT and Dirichlet. If c is absent at K=1, then the whole cylinder must be covered by levels K≥3 odd.

Normalize the weight of all lifts of c to 1. A class mod r^j lying above c has weight r^(1−j). The elementary bounds proved in the finite-menu note and the exact moduli of local duality give

* for type I at odd K≥3, total weight at most O_ε(Σ r^(1−(2/5−ε)K));
* for type II at odd K≥7, total weight at most O_ε(Σ r^(1/2−(1/10−ε)K)).

Both are o(1) for sufficiently small fixed ε. Thus it suffices to prove the following saving for K=3,5. Here and below all estimates are uniform in the nonzero residue.

**Fixed-residue lemma.** Write K=2m+1 with m=1 or 2, N=r^K. For a fixed ξ in (Z/rZ)* other than 1, the number of tuples D,b,d,s,e with

    b≤d,   N=4D b d−e,   b+d=e s,   gcd(b,d)=gcd(r,D b d)=1,
    −b/d=ξ mod r

is O(r^(m−δ)) for some absolute δ>0. Considering the two orientations only doubles the bound. The excluded residue 1 cannot occur in the normalized tuples by the nonsquare sign check in local duality.

Indeed, this lemma bounds the two remaining weights by O(r^(−δ)), since their support modulus is r^(m+1). This contradicts weight 1.

## Reduction of the lemma to narrow boxes

Put q=4D s b−1. The key simultaneous identities are

    q d=N s+b,    q e=N+4D b²,    q=−ξ mod r.

In particular 4D s b=1−ξ mod r is a unit. As 2D b d≤N and b≤d, we have N<q e≤3N. All variables have polynomial size in r.

Argue by contradiction along a sequence r→∞ on which the count is at least r^(m−o(1)); such a sequence exists if no uniform power saving holds. Dyadically subdivide D,b,s,e and take a box containing at least r^(m−o(1)) solutions. This costs only a power of log r. Pass to a subsequence on which the logarithms to base r of the sizes converge, and denote the exponents of D,b,s,e by A,B,S,E. For example, s=r^(S+o(1)) uniformly in the box.

* Fixing e gives r^o(1) possibilities by 4D b d=N+e. Hence E≥m.
* Fixing q gives r^o(1) possibilities by factoring q+1=4D s b. The progression q=−ξ mod r and q e comparable to N imply A+B+S≥m+1, so E=m and A+B+S=m+1.
* Fixing any pair among D,b,s leaves r^o(1) possibilities. For D,s use q(4D s d−1)=4D s² N+1; for D,b use q|N+4D b²; for b,s use q|Ns+b. Thus each pair of exponents sums to at least m and every single exponent is at most 1.

Here and below r^o(1) factors follow from the ordinary divisor bound or the convergent choices of box exponents. When m=2 the three exponents A,B,S must all equal 1.

## Reciprocal phase estimate used twice

Let L→∞. Suppose a real phase on an interval of length O(L) has the form

    F(j)=T/(j+β),    j+β comparable to L,    T=L^(α+o(1))

for a fixed real α≥2. For any fixed γ>0 the number of integers j there with distance from F(j) to an integer ≤L^(−γ) is O(L^(1−δ')) for some δ'>0 depending only on α,γ and the comparison constants. The claim allows uniformly bounded shifts at the endpoints and arbitrary real β subject to the displayed range.

Here are details of the exponential-sum estimate to make the power saving explicit in principle. Write e(x)=exp(2πi x), put k=ceil(α), and choose a sufficiently small fixed η>0. For 1≤h≤L^η the absolute kth derivative of hF is comparable on the interval to

    λ=h T/L^(k+1),      L^(−2+η) ≤ λ ≤ L^(−η),

after reducing η if necessary: α−k−1 lies in (−2,−1]. Its sign is constant. Such a derivative gives a power saving in Σ_j e(hF(j)). For clarity, one elementary proof follows.

For order two with derivative of constant sign and size comparable to λ, the bound is O(L√λ+1/√λ). To see this, set ρ=√λ. Split where the monotone first derivative lies within ρ of an integer and on the complementary intervals. There are O(1+Lλ) components of each kind. Each near-integer component has length O(ρ/λ). On each remaining component the exponential sum is O(1/ρ): the consecutive phase differences are monotone and stay between consecutive integers at distance ≥ρ, so telescope by dividing consecutive differences of exponentials by e(difference)−1 and sum by parts (the reciprocal factor has size and total variation O(1/ρ), by the cotangent formula). Endpoints cost O(1) per component. This yields the stated bound.

For higher k use k−2 rounds of elementary van der Corput differencing with shifts 1≤a≤H=floor(L^(η/(4k))). Each such difference reduces the derivative order by one and multiplies its size by a up to fixed constants, by integration; the sign is preserved. At the final order two the parameter stays between L^(−2+η) and L^(−η/2), up to constants. The order-two bound saves a fixed power of L. To propagate it backwards, use

    |Σ z_j|² << L²/H + (L/H) Σ_{a=1}^H |Σ z_(j+a) conjugate(z_j)|

on overlapping intervals with |z_j|≤1. This follows by extending by zero, averaging H shifts, expanding the square and applying Cauchy–Schwarz. Each of the fixed number of rounds retains a positive power saving. No lower bound for that power uniform in α is needed.

Lastly take J=floor(L^min(η/2,γ/2)). The Fejér kernel J^(−1)|Σ_{h=0}^{J−1} e(hx)|² is ≥a positive constant times J when ||x||≤1/(2J). Summing it at F(j), expanding and applying the uniform exponential bound gives the asserted count.

## First two cases of the fixed-residue lemma

**S<m.** For each fixed s put a=4D b. Then a has exponent A+B=m+1−S>1 and lies in one residue class mod r because a s=1−ξ mod r. Also

    d=(N s+b)/(a s−1),      || N/(a−1/s) || ≤ b/q << 1/(Ds).

Here || || denotes distance to the nearest integer. Since A+S≥m, the error is ≤r^(−m+o(1)). Take the dyadic product range of a and write a=a_0+r j. The phase on the left is r^(K−1)/(j+β) with j+β=(a−1/s)/r comparable to L, where L has exponent m−S>0 in base r. Thus α=2m/(m−S)≥2 in the reciprocal estimate. The estimate saves a fixed power on the O(L) possible values for each s. Recover D,b by divisors of a, then d,e by the identities. Since there are r^(S+o(1)) choices of s and L=r^(m−S+o(1)), this contradicts a box of size r^(m−o(1)). In particular m=2 is finished.

**m=1, S=1, B<1.** Fix b instead, and put a=4D s. Again a lies in one residue class mod r, now with exponent 2−B>1. The second identity gives

    || N/(a b−1) || ≤ 4D b²/q << b/s = r^(B−1+o(1)).

With a=a_0+r j this is the reciprocal phase having numerator r²/b, L of exponent 1−B, and α=(2−B)/(1−B)≥2. The same saving after summing over b and factoring a contradicts the assumed box size.

## Last case: an elementary six-moment estimate

**m=1, S=B=1, A=0.** Here b,s,e=r^(1+o(1)), D=r^o(1). For each D, in the finite field of r elements we have

    s=C/b,   e=H b²,   C=(1−ξ)/(4D),   H=−4D/ξ,

with C,H nonzero. On the other hand the real identity q e=r³+4D b² implies

    e/r = 1/(4D (b/r)(s/r)) + O(r^(−1+o(1))).

We first count the finite-field triples (x,C/x,H x²), x≠0, in any box I×J×K' of intervals modulo r. The count is

    (r−1)|I||J||K'|/r³ + O(r^(5/6) (log(2r))³).

To prove it write ψ(t)=exp(2πi t/r) and

    T(a,b,c)=Σ_{x≠0} ψ(a x+b/x+c x²).

By orthogonality Σ_{a,b,c}|T(a,b,c)|^6 equals r³ times the number of pairs of ordered triples of nonzero elements having the same three sums of x, x² and 1/x. We show the number of such pairs is O(r³). The first two sums determine the elementary symmetric functions σ1 and σ2 since r is odd. If σ2≠0, the last sum σ2/σ3 also determines σ3, so there are at most six ordered matches per triple by the cubic with those coefficients. If σ2=0, for each fixed σ1 there are at most 2r triples: fix the first entry and solve for the remaining two by their sum and product. The pairs in this exceptional case therefore number at most r(2r)². This proves the moment bound O(r^6), including the zero frequency.

For any nonzero frequency triple, the changes x→λx give at least (r−1)/2 distinct frequencies (aλ,b/λ,cλ²) with identical T. Thus |T| << r^(5/6). Fourier expanding the three interval indicators proves the box estimate: each normalized Fourier transform has ℓ¹ norm O(log(2r)) by the geometric-series bound, and scaling the second and third coordinates by C,H merely permutes their frequencies.

Now divide the b/r,s/r range into squares of side r^(−θ), θ=1/30. At most r^(2θ+o(1)) squares are needed. Both normalized coordinates lie between r^(−o(1)) and r^o(1), so the gradient of 1/(4D x y) on the relevant ranges has size r^o(1). The real identity puts e/r in an interval of length at most r^(−θ+o(1)) for each square. Passing modulo 1 gives a bounded number of boxes in the finite field, each having interval lengths at most r^(1−θ+o(1)). For fixed square and D each residue triple has at most one lift in the indicated short real intervals, and d=e s−b is then determined.

After applying the box bound, summing over the squares and over r^o(1) choices of D yields

    O(r^(1−θ+o(1)) + r^(5/6+2θ+o(1))),

which saves a positive power relative to r. This contradicts the last possible box, completing the proof of the fixed-residue lemma and the candidate classification.

## Consequences and limits

Combining with the companion Pell estimate gives an explicit family of failures of finite menus. For fixed y≥5 with y=1 mod 4, y≠221, among primes r≤X satisfying

    r=3 mod 4,   4r+1=0 mod y,

only O_(y,ε)(X^(1/2+ε)) can have −y in H*(r). Here r>y is understood and removing finitely many smaller primes does not affect the bound. In particular for almost every prime r=11 mod 20, the nonsquare −5 mod r is not in H*(r). For y=221 all the admissible primes r>221 go the other way by the explicit type I split from the Pell note.

These statements do not imply the full conjecture or its negation. They do not rule out proofs using an unbounded choice of parameters, another family of auxiliary restrictions not containing 1, or a single algorithm making infinitely many different arithmetical choices. The compactness argument for the uniform power saving is qualitative; no practical threshold for “sufficiently large” is claimed.

**Independent review targets:** (i) the passage from failure of a uniform δ to one limiting dyadic box, (ii) uniformity of the high derivative bound when the limiting positive exponent of L is arbitrarily small, (iii) the boundary simultaneous real and finite-field identities, particularly the σ2=0 contribution to the sixth moment, and (iv) the direction requiring an auxiliary M coprime to r. Finite checks cannot prove these asymptotic steps.
