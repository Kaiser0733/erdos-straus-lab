# New formulas at every bit length: a uniform menu limit
16 December 2026. Candidate theorem for review. This is a method obstruction and extremal density result, not a proof or disproof of Erdős–Straus. No priority claim. Sections 2–3 use the elementary cell lemmas in `2026-12-16-persistent-farey-floor-roots.md` (here called the cell note); the optional arbitrary-real-coefficient extension in that note is **not** needed here. No cubic/quintic estimate, mixed-support count or unproved equidistribution claim is used in this proof.

## 1. The result, exactly

Fix a primitive residue class a mod q₀. Fix positive integers L and D. Also fix once and for all:

* integer functions s₀(n)=n,s₁(n),…,s_k(n) satisfying (1) in §1 of the cell note: polynomial height, strictly separated scales 1=α₀>α₁>⋯>α_k>0, total variation ≤X^(α_i+o(1)) and maximum multiplicity ≤X^(1−α_i+o(1)) on [X,2X). For example take finitely many distinct floor powers ⌊n^α⌋, 0<α<1;
* optionally finitely many exact positive radicals η_i(n)=(a_i n+b_i)^(1/d_i) of pairwise nonproportional integer affine forms with a_i≥1, d_i≥2. Only large n matter.

For each X independently, one may choose an entirely new list of ≤L triples of rational expressions in these variables. Each expression is a quotient of polynomials of total degree ≤D in the listed variables, with **arbitrary real coefficients**, possibly depending on X or the whole block, subject to the same degree and list-length limits. A zero denominator disallows that evaluation. At each prime p in [X,2X) with p≡a mod q₀, any entry may be used. It succeeds if its three values are positive integers x,y,z satisfying 4/p=1/x+1/y+1/z. Let C_X be the greatest fraction of the target primes that can be covered. When the target set is nonempty this maximum exists because the attainable fractions form a finite set.

Let C be the supremum of the **relative densities within the same prime progression** covered by a fixed list of ≤L ordinary polynomial triples in n alone, over Q, of degree ≤D. This density is a finite residue count; see §4. Then

  lim_{X→∞} C_X = C,   and C is attained by a single fixed list.        (1)

The conclusion holds either with or without requiring pairwise distinct denominators, using the same convention on both sides. Moreover C is finitely computable in principle, with the very large explicit cutoff in §6. Thus, even for lists chosen after inspecting the entire block, if no fixed ordinary list of that size and degree covers all sufficiently large target primes, a positive fraction must escape in every sufficiently large block. For a=1 this always happens. In particular X can run through the powers of 2, so the formulas can change with every bit length. Section 7 gives the much stronger square-progression gap (3) and the sharp one-entry optimum 1/2 for all primes when D≥2.

This is a statement about arbitrary coefficients, not arbitrary new inputs per prime. Primality-dependent branches may select any entry, but arbitrary divisor extraction, unboundedly many unrelated formulas, or changing the helper functions point by point outside their hypotheses are not permitted. No claim that C_X≤C for each finite X is made.

## 2. Uniform algebraic reductions

A sparse set within a block means O(X^(1−δ)) inputs, with δ>0 and constants uniform in the menu and in X. Fixed degrees, the fixed helper functions, the fixed radicals, and a fixed polynomial coefficient-height exponent are allowed to affect δ and the constants. A finite number of arguments can reduce δ.

The zeros lemma in the cell note is uniform for all nonzero polynomials of a bounded degree, even with arbitrary varying coefficients. This follows from its proof: only the univariate root count and the cell sizes entered. The small-denominator lemma there is likewise uniform for **bounded-degree rational functions over Q admitting an integer polynomial numerator and denominator of height ≤X^H**, for any fixed H. Two details ensure this:

* Reduction to coprime integer polynomials costs only a fixed power in height. In a bounded number of variables use the substitution z_i=T^(B^i) with B larger than every coordinate degree. This separates monomials, also for any factor of the given polynomials. Each substituted integer factor has bounded degree in T, leading coefficient dividing the original leading coefficient, and all its roots bounded by 1 plus the original height by the usual root bound. Thus all factor coefficients are polynomially bounded. Gauss's lemma allows the common polynomial divisor to be taken primitive and integral.
* When a denominator depends on the current fastest variable, the Bézout identity in the cell note can be obtained by the Sylvester determinant and its cofactors. Its degree and coefficient height remain bounded and polynomially bounded respectively, since the matrix size is bounded. A constant nonzero numerator in that variable causes no difficulty: it alone supplies a nonzero right-hand side. When the denominator is independent of that variable, the rational coefficients used in the Vandermonde step still have bounded degree and polynomial height. The divisor bound, strict gaps between scales and induction thus save a fixed positive power uniformly. In particular a **nonpolynomial** function of this bounded complexity is integral on only a sparse set.

The original menu does not come with such a height bound. We recover it from successful inputs in the next section.

## 3. Interpolation from positive integer solutions

For n∈[X,2X), sort a successful triple x≤y≤z just for this estimate. Then
  x≤3n/4,   y≤2n x/(4x−n)≤2n x,   z≤n x y.
The last inequality follows because 4xy−n(x+y) is a positive integer. Thus every output is O(X⁴); in fact z≤2n⁴.

Take one entry and let E be the set of target primes where it succeeds. If E is empty, discard it. For one coordinate let y(n) be its positive integer output on E. First reduce all exact radical powers using η_i^d_i=a_i n+b_i. Write the expression formally as
  (∑ A_ν(s) η^ν)/(∑ B_ν(s) η^ν),       0≤ν_i<d_i,
where s=(s₀,…,s_k) and all coefficient polynomials in s have degree ≤D; replacing a d_i-th power by an affine form does not raise this bound. If no radicals are used there is just the monomial 1.

For each n∈E make the homogeneous linear equation in the unknown coefficients
  ∑_ν (A_ν(s(n))−y(n) B_ν(s(n))) η(n)^ν=0.                          (2)
Use all monomials in s of degree ≤D and all the indicated radical monomials. The number of columns J is fixed. Pick at most J linearly independent rows spanning all rows over R. Let K be the field over Q generated by the finitely many radical values at these sample inputs; K=Q in the absence of radicals. Its degree is bounded independently of X. The row entries are algebraic integers, with all conjugates of size X^O(1), by the output bound and polynomial heights.

There is a solution vector of (2) over K, consisting of algebraic integers with conjugates of size X^O(1), with some formal denominator coefficient nonzero. Indeed a basis of the kernel is obtained by choosing a full rank square pivot minor, setting one free coordinate equal to that determinant in turn, the other free coordinates zero, and solving by cofactors. This also spans the kernel over R. Since the original real coefficients give a solution with nonzero denominator on E, some such basis vector has at least one nonzero denominator coefficient. All rows in E, not just the sampled ones, annihilate it. We do not require the new denominator to be nonzero at every sample.

**Why the radicals remain independent at almost all other inputs.** Skip this paragraph and the next if no radicals occur. With the fixed excluded primes dividing degrees or pairwise determinants from §3 of the cell note, also exclude all primes dividing any affine-form value used to generate K. The product of the distinct excluded primes is X^O(1), so it has only X^o(1) divisors. For all but O(X^(1/2+o(1))) inputs, each affine form at the new input has a prime ℓ outside this enlarged set dividing to exponent exactly 1. Indeed the same nontypical values h a² b³ from the cell note now have at most X^o(1) choices of h. Each chosen ℓ divides none of the other new affine forms.

For completeness, possible dependencies among the **sample** radicals do not invalidate the valuation proof. At the step adjoining the next new root T^d=L(n), take ℓ as above. In the field generated by the sample radicals and previously adjoined new roots, form the ring R over Z_(ℓ) generated by those algebraic integers; Z_(ℓ) is the ring of rationals with denominators prime to ℓ. It is a finite torsion-free Z_(ℓ)-module, hence free since this ring is a principal ideal domain. Its basis is a Q-basis of the field. Reduction R/ℓR is a quotient of the tensor of the earlier binomial algebras modulo ℓ. Each earlier binomial has distinct roots since its degree and constant term are units at ℓ. After extending scalars to an algebraic closure the tensor is a finite product of fields, and so is every nonzero quotient. Thus the reduction is reduced, even if the sample radicals were dependent. The minimum ℓ-valuation ν of the coefficients in the chosen basis satisfies ν(x^h)=hν(x): scale to minimum zero, then the reduction of a nonzero vector stays nonzero under powers. If T^d−L(n) had a proper monic factor of degree e over the earlier field, 0<e<d, its constant term z would satisfy z^d=(−1)^(ed)L(n)^e. Hence dν(z)=e, impossible. This proves the required linear independence of all the new radical monomials over K.

Return to the chosen small kernel vector. For a fixed ν with B_ν nonzero, (2) now implies A_ν(s(n))=y(n) B_ν(s(n)) outside the indicated sparse set. Pick a nonzero coefficient b of B_ν. Apply coefficientwise the Q-linear map
  x ↦ Tr_{K/Q}((Norm_{K/Q}(b)/b) x).
The multiplier is an algebraic integer (use the monic characteristic polynomial of b) whose conjugates have polynomial size, since each is the product of the other conjugates of b with multiplicities. The map sends algebraic integers to integers and sends b to [K:Q] Norm(b)≠0. Thus for integer polynomials A,B in s of degree ≤D, coefficients of height X^O(1), B≠0, we have
  A(s(n))=y(n) B(s(n))
on E outside a sparse set. Without radicals this is just ordinary integer-matrix interpolation.

By the uniform zeros lemma B(s(n))=0 only sparsely. By §2, either E is sparse or A/B reduces to a polynomial F∈Q[s] of degree ≤D, equal to y(n) on E off a sparse set. Apply the argument to all three coordinates. We need only a **superset** of the original entry's successes, not agreement on inputs where that entry failed.

## 4. Collapse to ordinary polynomials, positivity and periodicity

Discard sparse entries. For the remaining entries the three extracted polynomials F_i satisfy the reciprocal identity as a formal identity: otherwise the nonzero polynomial obtained by clearing denominators vanishes only sparsely. If a coordinate is identically zero, or if two are identical when distinctness is required, discard the entry as sparse. If some F_i depends on a variable other than s₀, send that variable to infinity formally over the rational-function field in the others. The nonconstant reciprocal terms disappear; subtracting the surviving identity forces those omitted terms to sum to zero, impossible at a single common positive evaluation. Thus we have ordinary polynomials F_i(t) in t=s₀ with rational coefficients and degree ≤D, and at least one positive evaluation in common.

**Positivity and the pole issue.** Use continuity only at this point, after all rational expressions have been replaced by polynomials. Consider the connected component I of {t>0: F_i(t)>0 for all i} containing a successful evaluation. The reciprocal identity holds everywhere on I and gives F_i(t)>t/4 there. If a finite positive t₀ were an endpoint of I, polynomial continuity would give F_i(t₀)≥t₀/4>0 for all i. A full open neighborhood would still be positive, contradicting that endpoint. Thus I=(0,∞). The polynomials themselves have no poles and none of their zeros can be approached from I at a finite positive endpoint. The argument does not continue an original rational function across a pole.

Let Q be the least common multiple of all reduced coefficient denominators of the three polynomials. Their integrality is determined by the residue mod Q. Distinctness, if required, removes at most O(D) inputs once identical pairs have been discarded. Thus the relative density within a fixed prime progression is the fraction of its unit lifts modulo lcm(q₀,Q) satisfying all the integrality conditions, by the fixed-modulus prime number theorem. For several entries use the joint least common multiple. If t≡1 mod Q, integrality is impossible: it would give three positive integer values F_i(1) whose reciprocals sum to 4. In particular no ordinary finite menu covers all primes p≡1 mod q₀; take the further class 1 modulo the combined modulus.

## 5. Large coefficient denominators contribute little

Let γ=2/(D(D+1)). If D+1 distinct inputs produce integer values for all three polynomials, Q divides the Vandermonde determinant of those inputs (solve separately for the three sets of coefficients). Therefore any interval of length less than Q^γ contains at most D such inputs. In particular at most 4D Q^(1−γ) residues mod Q are eligible: cover [0,Q) by intervals of length Q^γ/2. When Q≥√X the number of inputs in [X,2X) is O_D(1+X^(1−γ/2)). When Q<√X all primes in the block are units mod Q. The Brun–Titchmarsh inequality gives for each such class O(X/(φ(Q) log X)) primes there. One can use the form in [Bennett, Martin, O'Bryant and Rechnitzer, proof of Lemma 5.2](https://arxiv.org/pdf/1802.00085); their Theorem 1.3 also gives the fixed-modulus prime asymptotic used here. Trivial moduli 1,2 use the ordinary prime number theorem. Since
  Q/φ(Q) ≤ 2^ceil(2/γ) Q^(γ/2),
a sequence of entries with Q→∞ has relative prime coverage o(1) in the target progression. The displayed elementary bound follows by taking the product of p/(p−1) over primes dividing Q: up to 2^ceil(2/γ) bound by the telescoping product over all integers ≥2 through that cutoff; above it use p/(p−1)≤2≤p^(γ/2).

This proves (1). For a limsup sequence of blocks choose a maximizing list in each, replace successes up to the uniformly sparse errors by the ordinary lists of §4, and pass to a subsequence. In each of the ≤L positions either the entry is absent, Q→∞, or Q and the finite integrality pattern are fixed. Entries of the first two kinds contribute o(1) of the target primes. For each fixed pattern choose a representative ordinary triple from the subsequence. Their union has the same limiting density as the bounded-Q entries, by the fixed-modulus prime theorem. Thus limsup C_X is at most a density attained by a fixed list. Conversely every fixed list is available in every block, giving liminf C_X≥C. This proves equality and attainment.

## 6. An explicit finite cutoff for the optimum

This cutoff is for a proof of finiteness, not a recommendation for a practical search. For D=1 a positive ordinary identity of linear polynomials cannot cover a positive fraction of primes. Write F_i(t)=a_i t+b_i. From §4, a_i≥1/4 and b_i≥0. Each t/F_i(t) is nondecreasing, strictly if b_i>0. Their constant sum 4 forces all b_i=0. Integrality at infinitely many primes now forces all a_i to be positive integers, impossible since ∑1/a_i≤3. Thus C=0 in this case.

For D≥2 put
  K=4D · 2^ceil(2/γ),     M₀=q₀,
  B_{j+1}=1+ceil((8 K L q₀ M_j²)^(2/γ)),    M_{j+1}=M_j B_{j+1}
for j=0,…,L−1. An optimal list exists with every Q≤B_L. To prove this take a shortest optimal list and sort it by increasing Q. A single entry with denominator Q has limiting relative density ≤K q₀ Q^(−γ/2), by the residue count in §5: conditional density within a progression is at most φ(q₀) times the overall density among primes.

Suppose the first j entries have denominators within the successive bounds. Their common modulus m=lcm(q₀,Q₁,…,Q_j) is ≤M_j. If they already cover all target unit classes, stop. Otherwise take one missed unit lift modulo m. Some prime s≡3 mod 4 divides 4m−1, because that integer is 3 mod 4. Then s≤4m and (s,m)=1. A degree-two entry available on p≡−1 mod s is
  b=(p+1)/s,     d=(s+1)/4,       (d b, p d, p d b).
It is a positive reciprocal identity, and the entries are distinct for large p. By CRT its gain within the target is at least
  φ(q₀)/(φ(m)(s−1)) ≥ 1/(4 M_j²).
If there are entries remaining but all remaining Q>B_{j+1}, their total possible gain is <1/(8M_j²). Replacing them by this one entry improves the optimum, impossible. This proves the bound inductively.

For each Q≤B_L it suffices to enumerate all possible values Q F_i(h), h=1,…,D+1. These are positive integers giving a split of 4/(Q h), so each is at most 2(Q h)^4. Interpolate the polynomials, check degree, coefficient denominators, the exact reciprocal identity and positivity at h=1, then evaluate the residue patterns. §4 propagates positivity once the identity is verified. This is a finite procedure. In particular if C<1, at least one reduced lift modulo some m≤M_L is missed, so C≤1−1/M_L. On a=1 an eventual uncovered fraction ≥1/(2 M_L) follows directly from (1). No practical X threshold is claimed.

## 7. A stronger explicit gap on square progressions

The huge cutoff in §6 is not needed to obtain a quantitative gap. Suppose a is a square unit modulo q₀, in particular a=1. Let d₂=0 if 8 | q₀, and d₂=2 otherwise (one may replace 2 by 1 when 4 | q₀). For every real Y≥2, with π(Y) the number of primes ≤Y, we have
  1−C ≥ 2^(−d₂−π(Y)−4L/(Y−1)).                                    (3)
Together with Y of order √(L log(2L)) and the usual upper bound for π(Y), this gives a missed proportion at least exp(−O(√(L/log(2L)))). This is for the fixed-L limiting optimum; no uniform threshold in L for the convergence of C_X is claimed.

Take an attaining ordinary list and discard entries of zero relative density. Each remaining entry has infinitely many successful primes. Sort its three polynomials x,y,z in eventual order for large arguments. By the bounds in §3 on that infinite sequence, deg x≤1, deg y≤2, deg z≤4. The positivity proof gives x(t)>t/4, hence deg x=1.

For a given entry use Q as in §4. Q>1 since integrality at 1 is impossible. The unit classes where the polynomials are integral factor as a product over the prime powers ℓ^e exactly dividing Q: at ℓ^e all polynomials must take ℓ-integral values. At **some single prime** ℓ|Q this local pattern excludes all square units. Otherwise choose one accepted square unit at each ℓ^e and apply CRT; the resulting primitive square class would be solvable by polynomials, which is impossible. Indeed the known obstruction to a polynomially solvable primitive square class is recalled just before [Elsholtz–Tao, Proposition 1.9](https://arxiv.org/pdf/1107.1010). The contradiction is the **polynomial class** obstruction, not a claim that individual square inputs have no solutions.

Assign the entry to such a blocking prime. At an odd ℓ, its local success set uses at most **two unit residues mod ℓ**. Here is a proof, accounting for the possible degree-four denominator. Write ν for the minimum ℓ-valuation of a polynomial's coefficients. This is additive under multiplication by reducing primitive polynomials modulo ℓ. If ν(x)<0 or ν(y)<0, after scaling the offending polynomial to valuation zero, integrality requires a root of a nonzero polynomial of degree at most 2 modulo ℓ. Otherwise a₁=ν(x), b₁=ν(y) are nonnegative and ν(z)<0. From
  (4xy−t(x+y)) z=t x y
we get ν(4xy−t(x+y))>a₁+b₁. If a₁≠b₁, the single term of least valuation on the left inside the parentheses cannot cancel, a contradiction. Write a₁=b₁=h, x=ℓ^h x₀ and y=ℓ^h y₀. Reducing the parenthesis after division by ℓ^h gives
  4ℓ^h x₀ y₀≡t(x₀+y₀) mod ℓ.
At a unit input t where z(t) is ℓ-integral, the exact identity and the valuation of the parenthesis give x₀(t)y₀(t)≡0 mod ℓ. The displayed congruence forces both factors to vanish. In particular x₀(t)≡0 for a nonzero polynomial of degree at most one, giving at most one unit residue in this case.

At an odd blocking prime, a unit which is a square mod ℓ is a square at every power by lifting (the derivative of the squaring map is a unit). Thus ℓ cannot divide q₀, as the entry would otherwise have zero relative density. If m_ℓ entries are assigned to this ℓ, their union on its unit group occupies at most
  u_ℓ = min(1/2, 2m_ℓ/(ℓ−1)).
Here using a full set of at most two first-digit residues does not lose the nonsquare restriction: any residue containing an accepted lift must itself be nonsquare. For ℓ=2, simply require p≡1 mod 8; such units are squares at every power of 2, by the elementary lifting of odd square roots. This condition costs a factor at most 2^d₂ in relative density on the square progression.

By CRT and the prime theorem in fixed progressions, the density left uncovered is at least
  2^(−d₂) ∏_{odd assigned ℓ} (1−u_ℓ).
For 0≤u≤1/2 one has −log₂(1−u)≤2u by convexity and the endpoints. Each prime through Y costs at most one bit; the remainder cost at most ∑_{ℓ>Y}4m_ℓ/(ℓ−1)≤4L/(Y−1). This proves (3). A simpler bound for q₀ divisible by 8 is 1−C≥2^(−L).

**Sharp one-entry check, unrestricted primes.** For q₀=1 and D≥2, C=1/2 when L=1. The construction in §6 with s=3 attains this. For the upper bound, suppose one entry has density greater than 1/2. For each linear denominator αt+β, the reduced denominator h of α forces all its successful integer inputs to lie in a single class mod h (take differences). An infinite successful prime set therefore has density ≤1/φ(h), so h=1 or 2. If only one denominator were linear its slope would be 1/4 by taking t→∞ in the reciprocal identity multiplied by t, impossible. Three linear terms were excluded in §6. With exactly two linear terms, both slopes are positive multiples of 1/2, and their reciprocal slopes must sum to 4. Hence both slopes equal 1/2 and the two polynomials have the form (t+c)/2,(t+d)/2 for odd positive integers c,d (use integrality at an odd prime and positivity on t>0). The third polynomial must equal
  t(t+c)(t+d) / (2((c+d)t+2cd)).
For this to be a polynomial, the nonzero root −2cd/(c+d) of the denominator must be −c or −d, forcing c=d. Then the third entry is t(t+c)/(4c), which on odd primes requires t≡−c mod 4, giving density at most 1/2. This also applies when distinctness is required.

## Audit priorities

1. The success values used in interpolation are integer triples at the **same inputs**; a menu entry covers its own success set, which can be much smaller than the block.
2. The sampled kernel vector need not evaluate to a nonzero denominator everywhere. The uniform zeros lemma and the independently generated projection to Q are what permit discarding a sparse set.
3. Uniformity in arbitrary real coefficients is obtained by replacing their action on successful inputs, not by assuming small coefficients at the start. The sample-ring argument is needed only for exact radicals.
4. The connected-component argument cannot be applied to a meromorphic triple; it applies to the extracted polynomials only. Integrality needs only a fixed residue test after that step.
5. The theorem is asymptotic with fixed L,D and fixed helper scales. Growing lists, arbitrarily many new helper functions per input, or arbitrary divisor operations are not addressed by this result.