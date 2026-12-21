# A candidate unconditional near-square-log lower bound for simultaneous witness depths

**Status:** analytic proof draft for independent review, not independently verified. No priority claim. No GRH is assumed in the argument. This is a lower bound on search parameters, not evidence that an input has no solution. The optional menu consequence uses another unreviewed lemma; the two marker conclusions do not.

## Definitions and result

For a prime p, consider these two witness moduli (all parameters positive integers):

* Ordinary: R=4a t D−1 with R | p t+a.
* Mixed: R=4mD with f g=R D+1 and p=−f mod R.

They yield respectively the usual type II and type I formulas. The first uses b=(p t+a)/R, with denominators D a b, p D t a, p D t b. The second uses A=(p+f)/R and B=gA−D=(pg+1)/R, with denominators mAB, mDA, p m D B. This follows by substitution. The quantities bounded are R, not the first denominator shift, total computation time, or the number of solutions.

Let T=log X, L=log T. For fixed η>0 and

    T^(1/2) ≤ Y ≤ T/L^(3+η),      B=Y²,

the claim is that for all sufficiently large X, at least

    X exp(−O_η(Y))

primes p in (X/2,X] satisfy p=1 mod 840 and have **neither** kind of witness with R≤B. In particular, Y=T^(1−δ/2), 0<δ≤1 fixed, gives B=(log X)^(2−δ). One may instead take Y=T/L^(3+η), giving a larger cutoff.

**Optional stronger conclusion.** Using the separate candidate high-level local classification, these same primes p have no reduced progression z=p mod R of modulus R≤B on which a fixed finite list of triples of rational functions over Q covers every sufficiently large prime z by positive integer decompositions of 4/z. Without that classification, the ordinary and mixed bounds below stand alone.

## External inputs and comparison

1. [Elsholtz–Tao, Theorem 1.1](https://arxiv.org/pdf/1107.1010), [journal DOI](https://doi.org/10.1017/S1446788712000468): for q prime the sum of their type I and II counts up to U is O(U (log U)^2 log log U). Their individual type exponent bounds, Proposition 1.7, also suffice to see that each projected density below is o(1); the nonsquare sign check alone bounds it by 1/2.
2. [Thorner–Zaman, *Refinements to the prime number theorem for arithmetic progressions*, Theorem 1.1 and (1.2), arXiv v2](https://arxiv.org/pdf/2108.10878). We need the error **relative to the main term including its possible exceptional-zero factor**, not an additive PNT error of the size of the uncorrected main term.
3. For context, [Murakami, Dec 8 2026, §1](https://hexagonmath.org/pdf/2612.00768v1) treats the ordinary modulus under Dirichlet GRH up to (log p)^2 times a further log-log factor; [the Dec 9 companion](https://hexagonmath.org/pdf/2612.00878v1) obtains much larger conditional thresholds. The present cutoff is smaller. The ideas of fixing small-prime CRT data, retaining the cofactor when projecting, and odd Bonferroni truncation are closely related to those preprints. [Dahan, §9](https://arxiv.org/abs/2611.08717) is also relevant. These comparisons are not an assertion about the best known unconditional bound.

## 1. Projecting both kinds of witness

Use the base modulus

    M=∏_{ℓ≤Y prime} ℓ^floor(log B/log ℓ).

It contains 840 for large X, and log M≤π(Y) log B << Y. Each integer R≤B either divides M or has shape R=q s with a single prime Y<q≤B, s≤Y and s|M. Indeed a product of two primes >Y, even equal, would exceed B. Require p=1 mod M throughout.

For each such q let F(q) consist of all negative ratios mod q from the following normalized data, both orientations allowed:

    I.   −u/v,    4D u v=q e+1,   u+v=e t,   gcd(q,D t u v)=1;
    II.  −u/v,    4D u v=q+e,     u+v=e t,   gcd(q,D t u v)=1.

Allowing gcd(u,v)>1 makes no difference: for h=gcd(u,v), the identities give gcd(h,e)=1, so h|t; replace u,v,t by u/h,v/h,t/h and D by D h². In either case the residue is read off, up to inversion, from the two denominators D t u,D t v in I or qD t u,qD t v in II. These belong to the genuine triples (D t u,D t v,qD u v) or (D u v,qD t u,qD t v), respectively. Thus |F(q)| is at most an absolute multiple of the sum of the two counts in input 1. Also 1 is never in F(q): q|u+v would contradict t a unit unless q|e, and the latter is impossible in II and excluded by the elementary nonsquare argument in I below.

For I put f=4D t u−q>0, so f e=4D u²+1. Quadratic reciprocity gives (D/f)=(D/q) since f=−q mod 4D, including the factor 2 if present. Thus 1=(−D/f)=−(−D/q) and −u/v=−4D u² mod q is a nonsquare. In II put R'=4D t u−1. Then R'(4D t v−1)=4D t² q+1, so (q/R')=−1 since (D/R')=1 and R'=3 mod 4. Thus (−R'/q)=−1, and −R'=−u/v mod q. Symbols here are Jacobi symbols when necessary, with denominator 1 allowed.

No ordinary or mixed witness with R≤B can have p=1 mod R: in the ordinary case it would force R|a+t with R>a+t; in the mixed case both f,g would be −1 mod R, contradicting (R−1)²>R D+1 for R≥4, D≤R/4. In particular R|M is excluded. If R=q s we have p≠1 mod q for either witness.

* An ordinary witness gives s|a+t, 4D a t=q s+1 and p=−a/t mod q; q∤a+t since p≠1 mod q. This is I.
* A mixed witness gives f=su−1, g=sv−1 since s|M. Here 4|s, D=q^j t for j∈{0,1} and t|s/4. The identity gives s u v−u−v=q^(1+j) t. Hence e=(u+v)/t is integral and 4D' u v=q^(1+j)+e with D'=s/(4t). Neither u nor v is divisible by q, since p≠1 mod q and f g=1 mod q. If j=1 this would be a type II split at an odd square: (4D'tu−1)(4D'tv−1)=4D't² q²+1 is impossible by the preceding Jacobi calculation, since q² has positive symbol. Consequently j=0 and p=−f=−u/v mod q gives II.

It therefore suffices to avoid p mod q in F(q) for every Y<q≤B. Let

    ρ_q=|F(q)|/(q−1)≤1/2,       μ=Σ_{Y<q≤B}ρ_q.

By dyadic subdivision and input 1, μ << (log B)^3 log log B << L³ log L.

For the optional conclusion only, invoke the separate high-level classification. If R=q s and a finite menu covered the whole progression, p mod q would belong to H*(q), using auxiliary modulus s. For all sufficiently large q this set is F(q). The case R|M would be a progression through 1, impossible by the evaluation-at-1 argument: primes tending to 1 at every prime power would force one polynomial triple with three positive integer evaluations whose reciprocals sum to 4.

## 2. Making the PNT factor common

Choose an odd integer J between 100(μ+L+1) and 100(μ+L+1)+2. Put U=M B^(2J). Then

    log U << Y + L^4 log L << Y.

Initially consider all moduli M d where d is a product of at most J distinct primes in (Y,B], including d=1. Call an exceptional real zero at one of those moduli **very close** if

    β ≥ 1−1/(13 log(3U)).

As recorded just before Theorem 1.1 of input 2, at each modulus Q the product of the Dirichlet L-functions has at most one real zero within 1/(13 log(3Q)) of 1; if present it is simple, attached to one nontrivial real character. At any initial modulus the very-close condition is stronger.

If such a very close zero occurs at some initial M d_0, choose that modulus as M'=M d_0. Otherwise take M'=M. In either case enforce p=1 mod M'. Delete from the sieve the primes q|M'/M. This does not reintroduce any forbidden class: 1 is not in F(q). All other sieve sets F(q) stay unchanged because they were already sufficient for every p=1 mod M, and CRT leaves those coordinates independent of M'. The cost log(M'/M) is at most J log B.

Now every truncated sieve modulus Q=M' d with d a product of at most J remaining primes is ≤U. For every reduced a mod Q with a=1 mod M', the following uniform estimate holds with the **same** Λ for all these Q,a:

    Σ_{X/2<p≤X, p=a mod Q} log p
        = [Λ X/(2 φ(Q))] [1+O(exp(−c T/Y))],                 (1)
    exp(−O(Y)) ≤ Λ ≤ 1.

Here c>0 is an absolute constant (or may depend on the fixed choice of the PNT error parameter). We verify both cases.

* If we enlarged or retained M' to capture a very close zero β of a real character mod M', that character induces one mod Q with the same zero: the additional Euler factors are nonzero there. The threshold guarantees that this zero is within input 2's region for Q. By uniqueness it is the exceptional zero for **every** such Q. The induced character equals 1 on a. Thus the factor in input 2 is exactly the common

      Λ=(2/X) ∫_{X/2}^X (1−t^(β−1)) dt.

  By (1.2) of input 2 with exponent 1/2, 1−β≫(M')^(−1/2), so Λ≫min(1,(1−β)log(X/2))≥exp(−O(Y)). No claim that Λ is nearly 1 is needed.
* If there was no such zero, all moduli used now are still initial ones. Any exceptional β in input 2 then satisfies 1−β≥1/(13 log(3U)). Its contribution to the factor is uniformly O(exp(−c T/Y)), regardless of the character's value. Take Λ=1.

In both cases input 2 is applicable with x=X, h=X/2, and for example its fixed ε=1/100: the factor times h/φ(Q) is at least X exp(−O(Y))=X^(1−o(1)), exceeding X^(32/37+1/100). Its error is relative to this factor. The denominator in the exponential error is O(log Q + T^(2/5)L^(1/5)+1)=O(Y), using Y≥√T. This proves (1), also when the actual common main term is very small.

## 3. Truncated sieve

Let the remaining primes q be the ones not dividing M'. Write μ' for their sum of densities, so μ'≤μ. Set W=Λ X/(2φ(M')). For every subset I of at most J of those primes, CRT and (1), summed over the allowed forbidden digits in each coordinate, give

    Σ_{X/2<p≤X, p=1 mod M', p mod q∈F(q) for q∈I} log p
        = W ∏_{q∈I}ρ_q [1+O(exp(−c T/Y))].

There is no factor for the number of digit choices in the relative error: the error in each reduced progression is relative to the same main term per class. The empty intersection also obeys this formula.

Odd Bonferroni truncation is a **lower** bound for avoiding every event. Let σ_j be the jth elementary symmetric function of the remaining densities. The surviving logarithmic weight is at least

    W [Σ_{0≤j≤J} (−1)^j σ_j − O(exp(−c T/Y+μ))].

Indeed Σ σ_j≤exp(μ). The full alternating sum is ∏(1−ρ_q)≥exp(−2μ). The absolute discarded tail is at most Σ_{j>J} μ^j/j! ≤ 2(e μ/(J+1))^(J+1), with e here the base of natural logarithms. By the choice of J this is o(exp(−2μ)). The total PNT error is also o(exp(−2μ)), since T/Y≥L^(3+η) dominates L³ log L. Thus the surviving weight is at least W exp(−2μ)/2, and division by log X proves the claimed cardinality.

**Review checklist.** Verify relative, not additive, error in the published prime number theorem; confirm that a captured character induces at all enlarged moduli and that every digit class is 1 on its conductor; check log U, the Bonferroni tail and the accumulation of the uniform error; and keep separate the optional reliance on the high-level lemma. We do not use GRH, a zero-free assumption beyond the cited theorem, or any claim of independence for the actual primes outside the explicitly counted truncated intersections.
