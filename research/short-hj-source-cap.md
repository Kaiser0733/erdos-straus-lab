# Three failures of least-nonresidue descent for the short HJ criterion

**16 December 2026. Elementary statements and exact finite calculations.** Neither the counterexamples below nor the forward-closure lemma disprove the short test on primes, much less Erdős–Straus. The known mixed family and the prior ceiling continued-fraction construction are credited in `short-hj.md`. No priority claim.

Let p be prime, p=1 mod 8. Write χ for its Legendre symbol and r for the least integer with χ(r)=−1. It is an odd prime, by multiplicativity and χ(2)=1. Call q *inert* if 1<q<p and χ(q)=−1. Use

    a_q = (−p) mod q,  b_q = (−p^(−1)) mod q,
    d_q = (a_q b_q − 1)/q,
    l_q = length of the negative (ceiling) continued fraction of p/q.

The first inverse here is modulo q, not modulo p. We have 1≤a_q,b_q<q and 0≤d_q<min(a_q,b_q). By two remainders of ceiling division, l_q≤3 iff d_q=0 or 1. More generally l_q=2+length(a_q/d_q) if d_q>0. For d_q=0, a_q=b_q=1 and q divides p+1.

Call t≥1 a *source hit* if an inert q is −1 mod t and divides p+t (direct) or pt+1 (mirror). A hit gives l_q≤3: if t≥q then t=q+1 and q|p+1; otherwise in the direct case a_q=t, and a_q b_q≡1 mod q and t|q+1 give a_q b_q=q+1. In the mirror case interchange a_q,b_q. Conversely if d=1, t=a_q is a direct hit and t=b_q is a mirror hit. Thus T(p), the first source hit (or infinity if none), is precisely the minimum of a_q,b_q over inert q with d_q≤1. Proving T(p)<infinity for every prime p=1 mod 8 would settle Erdős–Straus, by the construction in `short-hj.md`.

## I. The first source can exceed the least nonresidue

**The smallest prime p=1 mod 8 with T(p)>r(p) in the exact search is 634,592,641. In fact it is globally the smallest such prime**, since every smaller prime in the class is covered by the check. It has r=13 and T=15. The q=1499 hit is p/q=[423344,100,15]⁻, and hence

    4/634592641
      = 1/158754000 + 1/237972240375 + 1/6716274675287600.

Prime verification by trial division goes through 25,191. To see why checking for smaller primes is finite and exact:

1. If r=3, use t=1 and q=3. If r=5, p=2 or 3 mod 5, and t=3, q=5 works in the direct or mirror branch respectively. If r=7, p=3,5,6 mod 7, and q=7 works directly at t=4,2,1 respectively. These character-to-residue implications follow by reciprocity because p=1 mod 4. Thus any miss has r≥11 and p is square modulo 3,5,7. Along with p=1 mod 8 this gives the six bases 1,121,169,289,361,529 mod 840.
2. For t≤11 and 2≤q≤120,000 with q=−1 mod t, put w equal to the odd part of q. On either progression p=−t mod q or p=−t^(−1) mod q, the sign of q at prime p=1 mod 8 is (−t/w). Indeed χ(2)=1, reciprocity applies, and on the mirror progression p=−1/t mod w, with the same sign. The code marks the exact progression when this sign is negative; 381,403 distinct rows occur.
3. There is no hidden false exclusion from q≥p. For the bases under consideration p>11. If q≥p divides p+t, then q=p+t; q=−1 mod t gives t|p+1 and χ(t)=χ(q)=−1, so t is already a length-two denominator. If q≥p divides pt+1, the complementary divisor q'≤t is −1 mod t and has the same sign at p because qq'=1 mod p. That gives a genuine smaller denominator. Neither case can have q=p. These limits also explain why the sieve does not need an a priori upper bound on T.
4. The remaining rows give respectively 2,3,1,1,2,4 prime survivors across the six bases (trial division, not a probable-prime test). For each one, determine r and check **all divisors** of p+t and pt+1 through t=r. The factorization routine refuses to stop without sufficient trial primes. Exactly this one prime misses. Testing t≤14 fails there, and t=15 hits as above.

A wider exploratory scan to 118,387,401,721 found ten primes with T>r, including p=15,769,023,481 with r=11,T=12 and p=29,804,352,481 with r=11,T=13. The small standalone executable proves the minimal example without that longer scan.

## II. Direct complement, inverse, and sign do not form a descent

Consider only iterating

    F(q)=ceil(p/q) if it is inert,    q↦q^(−1) mod p,    q↦p−q.

In general the closure from r is confined to at most eight values. Precisely, if d_r≥2 and s=ceil(p/r), then it is the set of the distinct classes ±r,±r^(−1),±s,±s^(−1). Some may be short, but there is no reason they must be.

To prove it, put a=a_r. From d_r≥2 and a_r b_r=1+d_r r, we get a_r,b_r≥3. Also a≤r−2: a=r−1 would give p=1 mod r, impossible by reciprocity since χ(r)=−1. As rs=p+a and χ(a)=1, s is inert, so s≥r and F(s)=r. For either q=r or q=s, the canonical residue a_q is the same a. Write b=b_q,d=d_q, k=q^(−1) mod p=(p b+1)/q. Then 1≤d≤a−1, since a>1 and b<q. Therefore b>q/a and F(k)≤a<r. Also q−b≥(q−1)/a, so

    (r−1)(q−b)−q ≥ ((r−1−a)q−(r−1))/a > 0.

The left side is an integer, hence at least 1. Since p−k=((q−b)p−1)/q, this implies F(p−k)≤r−1. Finally F(p−q)≤r−1: for q=s use s≤p/r+1; for q=r use p=rs−a≥r²−r+2. In each case p−q≥p/(r−1), since r≥5. All these new first quotients are below r and cannot be inert. The only F transitions within the signed inverse orbit are therefore r↔s, proving the claim.

For example p=1201, r=11, s=110 gives the eight q values 11, 110, 535, 546, 655, 666, 1091, 1190, none short. The check finds a short q=17 outside this orbit.

## III. Factoring both sources still requires nonmonotone moves

Expand a move from q by allowing **every inert divisor** of p+a_q or pb_q+1, and p−q. These include q^(−1) because q·q^(−1)=pb_q+1. The moves do not by themselves require an improvement. Two tempting extra conditions fail:

* **Nonincreasing defect.** At p=2521, r=11, the full closure with d_new≤d_old is {11,22,33,66,110,191,382,573,1146}. Every one has d≥2. But q=29 is a short hit elsewhere.
* **Even allowing arbitrary length increases up to the initial ceiling.** At p=70249, r=17 starts at l=5. The closure under all moves restricted to l≤5 has 28 elements, none of length 2 or 3. It is possible with l=6: q values 17→4133→683→4137→119→1385→255→23→47 have lengths 5,5,5,5,5,6,5,5,3 respectively. That first example is not just a one-step delay. At p=121081, r=17 starts at length 5 but must reach at least 7. At **p=23223841**, r=17 also starts at length 5, yet the entire closure capped at length 11 has only 14 elements and no short hit. The exhibited route 17→1366109→2732218→8196654→5464436→6830545→19→76 has lengths 5,5,6,7,12,8,4,3. Thus the **exact minimum peak is 12**, seven above the initial length. The examples exclude bounded-backtracking guesses with allowances up to 6, not any specific larger allowance or the unrestricted closure.

All displayed sets, signs, paths and the absence of a shorter capped route can be replayed with `short-hj-source-cap-check.py`. The exhaustive check uses integer ceiling division, skipping an entire string of 2s at once. It runs on Python 3.9+ with no external packages.

## IV. Positive structural fact about the unrestricted closure

Let S(q) be the forward closure of an inert q under the moves of III, without a bound on d or l. It is **stable under multiplication by each integer h<r modulo p** (and their inverses), not just under inverse and sign. More generally the proof only needs sign and passage to any inert divisor of a current q; the latter is allowed because q divides p+a_q.

Here is an elementary argument. Let G be the set of unit multipliers g which carry **every** inert q into its own closure S(q) after multiplication modulo p. This is a group: closure is transitive, identity is allowed, and a finite unit has inverse a positive power. It contains −1 by the sign move. Induct on h<r, so h is a square and 1,…,h−1 are in G. Fix any inert q and write α=q/p for its representative divided by p, and u=q p^(−1) mod h. The h circle points

    j(u−α)/h mod 1,    0≤j≤h−1

have a circular gap at most 1/h. Thus for some 1≤j<h and integer k,

    |j(u−α)−kh|≤1.

For h<p this is strict: equality would make jα integral, impossible at prime p with 0<j<p and 0<q<p. Let v=jq−p floor(jα), the representative in 1,…,p−1 of jq. Then

    v p^(−1) = j u−floor(jα) = 0 or 1 mod h.

Thus either v or p−v is divisible by h. Both are reachable from q, and integer division by h leaves an inert number, since χ(h)=1. Multiplying by the available ±j^(−1) then reaches q/h modulo p. This proves h^(−1)∈G, hence h∈G. For h=1 no induction step is needed.

**Remaining gap:** even reaching every inert residue would not by itself prove that a short one exists. The raw defect and length reductions above both fail, and the small-multiplier lemma does not control whether the orbit contains any q with a_q b_q=q+1. To continue this direction, look for an invariant of the branching divisor moves that forces a hit or a contradiction at an extremal orbit, while allowing the documented length increase. A proof cannot assume the first source is ≤r or use a monotone HJ descent.
