# How many fixed formulas an inert-17 progression can need

16 December 2026. Exact elementary refinement of the rational-formula density argument in the companion inert-17 note. This measures **finite menus of prechosen rational-function triples**, not algorithms, pointwise solvability, or the full Erdős–Straus conjecture. The main elementary splitting criterion and census of 36 exceptional classes in that note are inputs, independently checked separately.

## Result

Use M=4,084,080 and P(T)=MT+r as in the companion note. A menu covers a progression if each sufficiently large eligible input admits positive integer denominators from at least one fixed rational-function triple in the menu. Eligibility may mean all inputs, or only prime values of P. The lower bounds below hold even for the latter, easier coverage task.

* **At least 16 formulas**: 3503809.
* **At least 14 formulas**: 48049.
* **At least 8**: 416641, 419329, 1053361, 1681681, 1901761, 1987441, 2273041, 3843841, 3875089.
* **At least 7**: 353809, 602281, 639409, 1010689, 1801801, 2173081, 2210209, 2458681, 2581489, 2867089, 3943801, 4029481.
* **At least 6**: 168169, 539449, 825049, 2395849, 3052729.

These are lower bounds, not constructions for the 28 listed classes. In the eight other initial exceptional classes the companion proofs already achieve the exact minima: two for 1461769, 1833049, 2090089, 2461369, 3095401, 3723721; three for 231001 and 2681449.

These bounds concern covering an entire progression, not difficulty of one input. For example, 48,049 is prime (trial division through 219) and has the straightforward checked split with denominators 12,025; 17,778,130; 31,231,850. On the other progression T=34 gives the prime 142,362,529 (trial division through its square root), with a checked split 49,864,950; 124,329,942; 663,747,186,507,874,425. Both are direct outputs of the companion lift sieve; neither contradicts the menu bounds.

## Structural support lemma, without a density threshold

Let P=mT+n be primitive, 4|m, all primes at most 17 dividing m, and n coprime to m. A rational-function triple with infinitely many successful T is in one of these two categories:

1. **Internal lift:** all sufficiently large successes are exactly one residue class T=j mod d, where every prime divisor of d divides m. On that lift the rational functions substitute to integer-coefficient polynomials.
2. **External marker:** all successes, apart from finitely many, lie in at most two residue classes modulo one prime q not dividing m. On prime inputs only eligible residues P≠0 mod q matter. If two eligible residues occur then they are a pair P≡±a mod q with a≠0.

Proof. The same initial reductions as the companion inert-17 proof apply. Infinitely many exact splits force a rational identity. If arbitrary real coefficients had been allowed, rational coefficients follow by interpolating reduced numerator and denominator degrees from sufficiently many exact successful values: the rational linear system determines the reduced coefficient pair up to scalar, by cross multiplication. Rational polynomial division shows the functions are polynomials over Q: at large integers their nonzero proper parts would have absolute value smaller than the fixed denominator gap of the polynomial parts, and cannot correct to integers. Denominators in a successful split exceed P/4. Comparing degrees gives one linear denominator, x=ℓ x₀ with x₀ primitive integral and ℓ positive rational. Write

    S=4x−P, U=Sy−Px, V=Sz−Px,
    U V=(Px)^2,
    U=κ P^i x₀^j, V=κ' P^(2−i) x₀^(2−j),
    κκ'=ℓ², 0≤i,j≤2.

The last statement is factorization over Q[T], with a combined exponent distributed if x₀=P. If the triple is not integral, choose an offending prime in the following order.

* If a coefficient of x has denominator q, integrality of x on successes requires one root of x₀ mod q. If x is integral but κ or κ' has denominator q, integrality of U and V on successes requires a root of P x₀ mod q. For q|m, P is a constant unit and at most one class is allowed. For q∤m, at most two classes are allowed, including P=0 if both are used.
* Otherwise choose q from a coefficient denominator in y or z (take y). Since Sy=Px+U is integral, coefficientwise q divisibility of S follows by reducing suitably normalized y mod q in the polynomial domain. Here q is odd and ℓ, κ, κ' are q-units, with 4ℓ x₀≡P mod q. We can factor
     
      Sy = P^min(1,i) x₀^min(1,j) R,
      R  = ℓ P^(1−i)₊ x₀^(1−j)₊ + κ P^(i−1)₊ x₀^(j−1)₊,
      deg R ≤ 2.
     
  Gauss's lemma on primitive parts implies that the normalized reduction of y, which must vanish on successes, can vanish only where the displayed prefactors or the relevant quotient of the primitive part of R vanishes.
* If q|m, P and x₀ reduce to constant units. If S is linear and not proportional to P, its primitive part cancels a factor from R and the residual degree is at most one. If S is constant or proportional to P, only the two quadratic shapes of R need attention. In the constant case x₀=(P+S)/(4ℓ); in the proportional case x₀=P. The linear and quadratic coefficients of the resulting P x₀ in R have q-valuations exactly v_q(m) and 2v_q(m), respectively, since q is odd, n is a q-unit and S is q-divisible. After removal of content the top degree vanishes modulo q. Thus at most one class is allowed.
* If q∤m, P and x₀ have the same unique root P=0 mod q. If S is linear and not proportional to P, canceling its primitive part in R again leaves at most one other root. If S is proportional to P, divisibility of both y and z leaves a power P^k in U with 1≤k≤3. Then y is a constant times ℓP+κP^(k−1), again at most one other root besides P=0. The same conclusion holds if S is constant and R is at most linear.
* The remaining constant-S quadratic case has (i,j)=(0,0) or (2,2). In the latter case exchange y,z just for this argument. The sibling with no prefactors satisfies S y=ℓ P x₀+κ with ℓ,κ units. Integrality and q|S force P²/(4)+κ≡0 mod q. There are at most two roots and neither is P=0. This controls both siblings; counting the prefactor root P=0 as well would be an unnecessary overestimate.

If q|m, restrict to the single allowed T class and substitute T=qT'+j. The new progression stays primitive because P mod q is a unit. Repeat until either an outside marker is reached or all coefficients are integral. The process terminates: the eventual success set of rational polynomials, all eventually positive, is nonempty and periodic (integrality can be checked modulo a fixed coefficient denominator). Its ordinary density is some δ>0. Each substitution multiplies it by q, so the product d of internal primes extracted stays at most 1/δ. If coefficients eventually become integral, the polynomial identity and positivity make the lifted class the exact eventual success set. If we reach q∤m, the earlier d is coprime to q, and the two classes pull back to at most two classes of the original T. This proves the lemma.

An additional consequence used below: if a single formula covers **all sufficiently large prime values** of any such primitive progression, then it must be integral on it. Any external marker omits a reduced class (q≥19 and at most two marked classes), and any nontrivial internal lift likewise omits a reduced class. Each omitted reduced class contains infinitely many primes by Dirichlet's theorem. This corollary does not need an asymptotic prime-density theorem.

## Combining menus with CRT

All internal lifts have moduli using only primes dividing M. If their union is not all residues, take an uncovered T class modulo a common multiple of their moduli. P stays coprime to that common multiple. With at most eight external-marker formulas, at each marked prime q≥19 the at most sixteen marked classes can be avoided together with P=0. CRT refines the previously uncovered class to an arithmetic progression still primitive for P. It has infinitely many prime values, none solved by the menu apart from finite exceptions. This reduces the menu question for up to eight formulas to purely internal lifts.

Up to fifteen formulas, a saturated external group (one with no remaining prime-eligible residue) can appear only at q=19,23,29,31. At most one can be saturated: the two smallest group minima are nine and eleven. Fix a saturated q, let t be the group size and h≤6 the number of all other formulas. All the outsiders together fail to cover any complete q-residue progression: their internal lifts miss an internal residue by the small internal lower bound, and their external markers are at primes other than q and can be avoided simultaneously by CRT. Thus each eligible residue needs at least one formula from the q group.

If the lower bound for residue a alone, as a progression modulo qM, is m_a, then at least max(1,m_a−h) of the q-group formulas must include it. A single formula in this group can serve only one opposite pair {a,−a} of eligible residues. Hence the group must have at least

    sum_{1≤a≤(q−1)/2} max(1,m_a−h,m_(q−a)−h)

members. The checker verifies the following sub-progression lower bounds for both hard r:

| q | Target residue a of P | Lower bound m_a |
|---:|---:|---:|
| 19 | 4 | 9 |
| 19 | 5 | 9 |
| 23 | 2 | 8 |
| 29 | 1 | 9 |
| 31 | 5 | 2 |

The last row is one missed integral-polynomial lift, so no single formula covers all its prime values by the support lemma. For the first four rows apply the same internal-lift bound at cutoff 16 on the refined slope qM (details below). Eight or fewer formulas cannot saturate an outside marker prime even there, so the argument is not circular. As a smaller cross-check, the original density thresholds at q=19 already give m₄≥4 and m₅≥6, and q=23 gives m₂≥4.

The group requirement is at least 25−2h for q19 (with h≤6), 18−h for q23, 22−h for q29, and 16 for q31 (with h=0). All exceed t≤15−h in their respective ranges. Thus saturation is impossible through fifteen formulas. With no saturated group, CRT avoids all outside markers simultaneously.

## Exact finite union bound

For each initial r, enumerate all internal lifts T≡j mod d for 1≤d≤16 where the companion finite sieve supplies an integral-polynomial split for (Md)T'+r+Mj. These are all possible high-density internal supports, by the lemma and the polynomial classification. The remaining internal supports each have density at most 1/17, regardless of their actual period. Put L=lcm(1,...,16)=720720. Each enumerated lift is one exact bitmask of L residues. Discard any mask included in another available mask; enlarging an allowed support can only weaken the negative conclusion. For a choice of j distinct high masks in a k-formula menu, let v be the number of covered residues among the L. Even granting all remaining slots perfect disjoint coverage of density 1/17 each, the union density is at most

    v/L + (k−j)/17.

The checker examines every subset that could make this bound reach 1. Its pruning is safe: for any current union, extra marginal gains can only decrease as more masks are included. A mask currently worth at most L/17 new residues need not be chosen in this relaxation, because the free low-density allowance is at least as large. Sort the remaining current gains and sum the largest for an upper bound; if still below 1, prune the whole subtree. Thus a negative outcome excludes internal coverage. A nonnegative outcome does **not** assert a menu exists.

At cutoff 16 the computation gives the displayed 6–8 bounds, confirms the other small values, and already rules out nine internal formulas on the hardest two classes. For those two we go to cutoff 24, omitting non-internal d=19 and d=23 and allowing every untested internal support density at most 1/25; the exact common mask length is 12,252,240. The sieve finds 78 and 55 high lifts, respectively, and the relaxed union bound then rules out even twelve internal formulas. Together with the saturated external-group argument, this gives an intermediate lower bound of thirteen on both prime progressions.

On both hard progressions we can also rule out thirteen internal formulas. Keep the cutoff-24 high masks; enumerate the 424 and 296 further allowable lifts, respectively, with 25≤d≤60, and reserve every still-untested lift a density allowance of 1/61. On the uncovered set C of residues modulo L after choosing high masks, the exact additional density from a known low lift j mod d is

    |{t∈C:t≡j mod g}|·g/(Ld),  g=gcd(d,L).

Indeed each compatible pair of residues has exactly one class modulo lcm(d,L). Sum the largest gains for all remaining formula slots (including unlimited optimistic tail slots of size 1/61), ignoring any overlaps. This is an upper bound; if it falls short for each high-mask selection no internal menu can cover. During refined probing, high masks are explored even if their marginal gain is less than the original 1/25 allowance: the refined allowance may be smaller. Only zero-gain masks can be discarded automatically, or masks below the final synthetic tail bound if that bound is used in every refined test. The checker excludes thirteen internal formulas on both r, and fifteen internal formulas on r=3,503,809, by the same exact marginal-gain computation. Together with the nonsaturation inequalities this yields the stated bounds of fourteen and sixteen.

Run the attached checker alongside the Pointwise inert-17 polynomial sieve, with assertions enabled. Its numerical results for cutoff 16 are relaxation lower bounds, not proof of matching menus. All bit masks and comparisons are exact integers.
