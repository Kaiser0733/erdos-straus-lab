# Floor roots do not rescue a finite rational menu, except on a power-sparse set
16 December 2026. Candidate method-limit theorem for independent review. This concerns what fixed formula lists can do, not the truth or falsity of Erdős–Straus. No priority claim.

## Main result

Let n be a positive integer. Fix a finite list of triples of rational expressions, with rational coefficients. Expressions here mean quotients of fixed polynomials in the listed inputs, with a zero denominator disallowed even at a removable singularity. Nested rational expressions may equivalently retain each intermediate nonvanishing condition: a polynomial in the inputs is either identically zero under the radical relations, or zero only sparsely, by §§2–3. An entry succeeds if it is defined, all three values x,y,z are positive integers, and
  4/n=1/x+1/y+1/z.
One may select any entry that works; this is about the union of all successes, not whether a policy chooses to use an available answer. The input variables can include all the following simultaneously:

* n and finitely many floor powers ⌊n^α⌋, with fixed real 0<α<1, one variable per distinct exponent;
* more generally, the scale-separated integer helpers of §1, which can include quotient and remainder by a floor power of exponent other than 1/2 as explained there; for exponent 1/2 a finite expansion still suffices for the obstruction;
* finitely many exact positive radicals (a_i n+b_i)^(1/d_i), with integers a_i≥1, d_i≥2 and arbitrary integer b_i. The affine forms must be pairwise nonproportional. Multiple roots of one identical form reduce to the root of least common multiple degree. For example √n, ∛n, √(n−1), and the fifth root of 2n+3 are allowed together.

**Conclusion.** For some δ>0 depending on the particular fixed list and the helpers, the success set differs from a finite union of ordinary polynomially solved residue classes by O(X^(1−δ)) integers up to X. More precisely each entry either succeeds at only O(X^(1−δ)) inputs, or it agrees outside such a set with a fixed triple of polynomials in n alone with rational coefficients. In the latter case the reciprocal identity holds identically and positivity holds eventually; integrality is periodic. The same conclusion holds with distinctness required. Sections 1–4 prove this; §5 records an optional extension to arbitrary fixed real coefficients.

In particular, for any such enlarged menu there is a fixed reduced progression of primes on which all but O(X^(1−δ)) primes up to X escape that menu. Indeed choose the progression 1 modulo a common multiple of all coefficient denominators of the surviving ordinary polynomials (and 840). The standard square-class obstruction recalled in §6 shows none of the surviving formulas works there. The prime number theorem in fixed arithmetic progressions makes the exception negligible. The same transfer works even in many specified **nonsquare** progressions, by the independent local obstructions in the accompanying notes. It is not necessary to assume the cubic/quintic uniform estimate to obtain any of these density conclusions.

The power-sparse exception is real: an expression may have poles at squares, or be valid only at squares or shifts of squares. The theorem is not a pointwise exclusion on a preselected thin sequence. It says nothing against unbounded parameter searches, arbitrary integer divisors or arbitrary programs.

## 1. Integer helpers and cells

All estimates are first on X≤n<2X for X large; summing the dyadic estimates gives the result up to X. Say **sparse** here if the number of exceptional integers is O(X^(1−δ)) for some δ>0. The exponent can decrease finitely many times. Constants may depend on the fixed data.

Let s₀(n)=n and s₁(n),…,s_k(n) be integer functions with fixed exponents
  1=α₀>α₁>⋯>α_k>0;    put α_{k+1}=0.
Assume all |s_i|≤X^C for some fixed C. Assume also
  ∑_{X≤n<2X−1} |s_i(n+1)−s_i(n)| ≤ X^(α_i+o(1)),
  max_t #{n∈[X,2X): s_i(n)=t} ≤ X^(1−α_i+o(1)).                    (1)
The first condition is total variation, not a monotonicity requirement. At level j, cut into maximal consecutive cells on which all s_{j+1},…,s_k are constant. Their number is O(X^(α_{j+1}+o(1))) since each change costs at least one. Within each cell the span of s_j is at most its variation there, so the sum of these spans is at most X^(α_j+o(1)).

Floor powers satisfy (1) by monotonicity and the size of their derivative on [X,2X]. Rounded roots or fixed shifts producing bounded integer offsets from allowed helpers can be handled by expanding a finite number of branches when proving an obstruction. For a general arbitrary choice of bounded offset, this gives a **superset** of the original success set; the exact periodicity conclusion is asserted for the stated fixed expressions, not for an arbitrary policy that suppresses branches.

For example, let u=⌊n^a⌋ for fixed 0<a<1, and v=⌊n/u⌋. The integer remainder is n−uv. If a=1/2, v−u is one of 0,1,2 since u²≤n<(u+1)². This yields a finite expansion for a negative result. For a≠1/2 the helpers u,v have distinct exponents a and 1−a and both satisfy (1):
* Within constant-u cells v is nondecreasing. For a<1/2 each cell has variation O(1+X^(1−2a)); each downward jump is O(1+X^(1−2a)) and there are O(X^a) cells. This yields O(X^(1−a)).
* If a<1/2 and v is fixed, n^(1−a)=v+O(X^(1−2a)), so n lies in a range of length O(X^(1−a)) where u has O(1) possibilities. For each u, v fixes an interval of length u, giving multiplicity O(X^a).
* For a>1/2 we have n/u=n^(1−a)+O(X^(1−2a)). Fixing v therefore puts n in an interval of length O(X^a), which proves the multiplicity estimate. A downward jump of v must be at a change of u and crosses some integer h between the two successive real quotients n/u. This requires n^(1−a) to be within O(X^(1−2a)) of h, allowing also for the change of n^(1−a) in a single step. Each such window has length O(X^(1−a)), on which u changes only O(1) times. There are O(X^(1−a)) possible h and each downward jump is O(1). Total variation is the net change plus twice the total downward variation, hence O(X^(1−a)).

If a=1/2, use the finitely many possible offsets noted above for a negative result; exact near-periodicity is not asserted for an arbitrary expression in both u and v of this same scale.

## 2. Algebraic sparsity on scale-separated cells

Write z_i for an independent indeterminate evaluated at s_i(n).

**Zeros lemma.** A nonzero fixed polynomial in z_j,…,z_k vanishes only sparsely. Indeed, induct backwards on j. A nonzero constant has no zeros. Choose a nonzero coefficient of the polynomial as a polynomial in z_j. Outside the sparse set where this coefficient vanishes, there are at most a bounded number of possible values of s_j per cell. By (1) and the cell count their total multiplicity is at most O(X^(1−α_j+α_{j+1}+o(1))), which saves a power. The same proof works over any fixed field of characteristic zero.

**Small-denominator lemma.** If F∈Q(z_j,…,z_k) is not a polynomial, there is ρ>0 such that, outside a sparse set, the rational number F(s_j,…,s_k) is defined and has reduced positive denominator >X^ρ. The statement is stronger than just nonintegrality and is used for induction.

Write F=A/B with coprime polynomials over Q, after scaling to have integer coefficients. Zeros of B are sparse. Induct backwards from the empty tail, where no nonpolynomial rational function exists.

1. Suppose B depends on z_j. Over the field Q(z_{j+1},…,z_k) the two polynomials in z_j are coprime by clearing contents (Gauss's lemma). The Euclidean algorithm and clearing denominators give
     U A+V B=C(z_{j+1},…,z_k)≠0
   with integer polynomial U,V,C. Exclude the sparse cells where C or the leading coefficient of B in z_j vanishes. On each remaining cell, C is a fixed nonzero integer of magnitude ≤X^O(1). If h is the reduced denominator of A/B at an input, then B divides hA and hence hC at that input. For 1≤h≤X^ρ this gives at most X^(ρ+o(1)) possible signed values of B, by the elementary divisor bound for integers of polynomial size. Each has at most deg_{z_j} B preimages among the values of s_j on this cell. By (1), the count of inputs is
     ≪ X^(1−α_j+α_{j+1}+ρ+o(1)).
   Take 0<ρ<α_j−α_{j+1}.

2. Suppose B does not depend on z_j. Write F=∑_{i=0}^D F_i z_j^i. Some F_i in the slower variables is not a polynomial. By induction its evaluated denominator is >X^σ for some σ>0 except on sparse cells. If D=0 this proves the assertion. Otherwise choose small positive ρ,θ with
     (D+1)ρ + D(D+1)θ/2 < σ.
   In a remaining cell, there cannot be D+1 distinct values of s_j in any interval of length X^θ at which F has reduced denominator ≤X^ρ. If there were, solve the Vandermonde system for all F_i. Clearing the product of the D+1 sample denominators and the determinant shows that each coefficient denominator divides an integer of size at most
     X^((D+1)ρ) ∏_{l<h}|s_j(n_l)−s_j(n_h)| ≤ X^((D+1)ρ+D(D+1)θ/2),
   a contradiction. Covering the span of each cell by such intervals costs in total O(X^(α_{j+1}+o(1))+X^(α_j−θ+o(1))) intervals. Each contributes at most D distinct values, each with multiplicity ≤X^(1−α_j+o(1)). Again this saves a power.

In particular, a rational function of these integer helpers that is integral on more than a sparse set must be a polynomial. Replacing it by its reduced representative only changes the domain at sparse zeros of fixed denominators, unless the original denominator was identically zero, in which case it was never defined.

## 3. Exact radicals of affine forms

This section may be omitted if no exact radicals occur. Put L_i(n)=a_i n+b_i and η_i=L_i(n)^(1/d_i)>0 for large n. The following are linearly independent over Q except at O(√X) inputs:
  ∏ η_i^(e_i),       0≤e_i<d_i.                                      (2)

Here is a direct check. Exclude a fixed finite set of primes dividing one of the d_i or one of the nonzero determinants a_i b_j−a_j b_i with i≠j. For each i we need a prime q outside that set dividing L_i(n) to exponent **exactly one**. Such a prime divides none of the other forms. For a fixed i, if there is no such q, then
  L_i(n)=h a² b³
where h is a squarefree product of excluded primes: pull out the primes occurring exactly once, and express every remaining exponent ≥2 as 2u+3v with u,v≥0. For each of finitely many h there are O(√X) such values, since ∑_{b≥1} b^(−3/2) converges. The form L_i is injective on integers. Thus failure for any of the finitely many i discards only O(√X) inputs.

For an input with all the required primes, adjoin the radicals one at a time. Assume the previous monomials form a Q-basis of their field K. With q the prime for the new form, define ν(x) for nonzero x∈K as the minimum q-adic valuation of the rational coefficients in that basis. For every positive integer h,
  ν(x^h)=hν(x).
Indeed, scale by a power of q to make the minimum zero. The span of the basis over rationals with denominators prime to q is closed under multiplication, with defining relations η_i^d_i=L_i(n). Modulo q this algebra is reduced, meaning no nonzero element has a power equal to zero. To see it, extend scalars to an algebraic closure of the finite field: each polynomial T^d_i−L_i(n) for a previous form has distinct roots as q∤d_i L_i(n), so the simultaneous quotient is a finite product of fields by the Chinese remainder theorem. A nonzero vector before extension is still nonzero after extension. Thus the scaled element stays nonzero after any positive power modulo q. This proves the stated power rule; multiplicativity for arbitrary pairs is not needed.

If the next polynomial T^d−L(n) were reducible over K, a proper monic factor of degree e, 0<e<d, would have constant term x satisfying x^d=(−1)^(ed) L(n)^e, by multiplying its roots. The power rule gives dν(x)=e because q divides L(n) exactly once. This is impossible. Induction proves (2). The argument deliberately does not assume that composite inputs are squarefree or that arbitrary radicals are always independent.

## 4. Eliminating variables and using positivity

For one proposed denominator, expand the numerator and denominator of its expression in the monomials (2), using η_i^d_i=L_i(z₀). The coefficients are ordinary polynomials in the integer helpers, including n. If every denominator coefficient vanishes as a polynomial the expression is undefined. Otherwise choose a nonzero denominator coefficient B_* and corresponding numerator coefficient A_* at the same monomial. Off the sparse exceptions in §§2–3, if the value is rational, independence forces it to equal A_*/B_*. Therefore either integral evaluations are sparse by the small-denominator lemma, or A_*/B_* is an ordinary polynomial F.

In the latter case, if any other coefficient difference A_j−F B_j is a nonzero polynomial, even rational evaluations giving F are sparse by the zeros lemma. Otherwise the original expression agrees with F whenever it is defined, and the chosen coefficient plus independence ensures it is defined outside a sparse set. Apply this separately to all three denominators of an entry.

For an entry not already sparse we now have three polynomials F₁,F₂,F₃. No F_i is identically zero. If clearing denominators in
  1/F₁+1/F₂+1/F₃=4/z₀
gives a nonzero polynomial, successes are sparse by the zeros lemma. Otherwise it is a rational-function identity in independent indeterminates.

This is where positivity is essential. For any helper variable other than z₀, let that variable tend formally to infinity over the field of the others. The terms 1/F_i for which F_i is nonconstant in that variable tend to zero. The remaining terms must therefore already sum to 4/z₀. Subtracting leaves the omitted reciprocals summing identically to zero. If any such terms were present this would contradict just one successful evaluation with all three F_i positive. Thus every F_i depends only on n.

A nonzero univariate polynomial has an eventual sign. If all signs are positive, clear a common coefficient denominator: integrality is now a finite union of congruence classes, since integer polynomials preserve residues. A pair of such polynomials is either identical or coincides at only finitely many inputs, so the same argument works with distinctness required. Finite unions preserve a power saving. This proves the main assertion.

## 5. Optional allowance for arbitrary fixed real coefficients

For the theorem without exact radicals, one can simply expand the finitely many coefficients in a basis of their Q-linear span. With exact radicals, the following extra argument suffices if real constants are desired.

Let K₀ be the field over Q generated by the finitely many real coefficients. Choose a transcendence basis y of this finitely generated extension. By the primitive element theorem K₀ is a finite simple separable extension of Q(y), including the trivial case. Write the minimal polynomial of a primitive element in monic form. At all but finitely many rational primes q its coefficients are integral for the Gauss q-valuation on Q(y) and its discriminant is a unit. Here a polynomial's valuation is the minimum valuation of its coefficients, extended to fractions by subtraction. This is a valuation because reducing two nonzero primitive polynomials mod q gives a nonzero product. The residue field is F_q(y). The finiteness assertion follows by clearing the finitely many rational function denominators and inspecting a nonzero discriminant. Add these exceptional primes to the fixed excluded set in §3.

Now prove (2) over K₀ by the same induction, using a basis over Q(y) consisting of powers of the primitive element times the previous radical monomials. Its reduction is still reduced: in addition to the separable previous binomials there is one separable minimal polynomial. Thus the same power rule and irreducibility argument work, giving independence of the radical monomials over K₀ at all remaining inputs. Expand the finitely many coefficient polynomials of §4 in a fixed Q-basis of the span of their constants. For a rational evaluation, compare each radical monomial over K₀ first, then each Q-basis coefficient. One nonzero rational-polynomial denominator coefficient again gives A_*/B_* as in §4. All further steps are unchanged. This extension is not required for rational-coefficient menus.

## 6. Consequences, dependencies and limitations

For a surviving ordinary polynomial triple, the class 1 modulo a common coefficient denominator cannot be covered. One quick justification is the published obstruction to solving a primitive square class by polynomials, recalled in [Elsholtz–Tao, §1 before Proposition 1.9](https://arxiv.org/pdf/1107.1010). Alternatively any such formula would, by the seven-family reduction in the single-prime dictionary note at the all-ones profile, force one of the impossible inequalities there. Thus the full enlarged menu covers at most O(X^(1−δ)) primes in that class. In any fixed primitive progression modulo q the prime count is asymptotic to X/(φ(q) log X); see e.g. [Bennett, Martin, O'Bryant and Rechnitzer, Theorem 1.3](https://arxiv.org/pdf/1802.00085). Therefore almost every prime in this further progression escapes the enlarged menu.

Exactly the same transfer applies if a prior method-limit argument supplies any reduced progression missing the surviving ordinary menu. For instance the multiple-support note gives progressions with many first quadratic nonresidues fixed. Its fixed-menu conclusions continue to hold with the helpers here, except that "the entire further progression apart from finitely many primes" becomes "all but a power-sparse set of primes in the further progression." The parameter δ can depend on the specific menu, so this says nothing uniform about growing lists.

Independent checks to make: the strict order of helper scales; that the small-denominator induction measures a common denominator of the **coefficients**, not only the value at a single input; that the reduction in §3 is a product of fields after scalar extension even if the original binomials split modulo q; and that success is defined by existence among a fixed list, not arbitrary filtering of the output by the user. Arbitrary newly computed floors of rational functions, exponent extraction, arbitrary squarefree parts, and unbounded searches are not covered unless separately proved to fit (1).