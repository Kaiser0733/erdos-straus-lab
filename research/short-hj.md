# An exact short-continued-fraction test, and a composite counterexample to making it universal

**16 December 2026. Elementary proof draft plus a finite computer check; internally cross-checked, not externally verified. No priority claim.** This is a sufficient test for the original Erdős–Straus problem, not a proof of it. It reorganizes parts of the direct/mirror graph and witness-modulus approaches. It is substantially more restrictive than allowing all ordinary or mixed witnesses.

## Statement

For n>1, n=1 mod 8, let a *short hit* mean that there is a unit q with 1≤q<n, Jacobi symbol (q/n)=−1, and n/q has a negative continued fraction of length at most three. Our convention is

    [z,y,x]⁻ = z − 1/(y − 1/x),      x,y,z ≥ 2,

with shorter lists interpreted similarly. Repeated ceiling division gives the digits uniquely. A hit always gives three **distinct** positive denominators for 4/n.

The following two restricted witness tests, taken together, are exactly equivalent to a short hit. All letters are positive integers.

* Ordinary: for some h and d|h, put R=4h−1. Then R divides n+d or nd+1.
* Mixed: for some h, put R=4h. There is f|R+1 with f=3 mod 4 and R|n+f.

This is the ordinary row R=4atD−1 with a=1 or t=1, or the mixed row R=4mD, fg=RD+1 with D=1. It is not a reduction of every known witness to the restricted rows.

**Finite result.** For 1<n≤12,600,000,000, n=1 mod 8, the short test hits every nonsquare except **105**. Squares cannot hit by the definition of the Jacobi symbol. For n=5 mod 8 the denominator q=2 already works at length two, and a direct formula is given below. Thus in this finite range *among all* n=1 mod 4 the nonsquare exception is still just 105. This does not imply a result for all larger n, nor that increasing the length would automatically provide a decomposition.

**The counterexample is exact without the large computation.** For 105, the only units q with length ≤3 are 1, 2 and 53, and all have Jacobi symbol +1. For length two use q|106. For length three write 105=xyz−x−z with all digits ≥2. Then xyz≤210, so one digit is at most 5. Testing the end digit t=2,3,4,5 uses (ty−1)z=105+t; testing a central t uses (tx−1)(tz−1)=105t+1. None gives a triple of digits ≥2 (the companion script also just checks all q<105). The minimum negative-sign length is four, for example 105/22=[5,5,2,3]⁻ and (22/105)=−1.

But 105 itself is easy: the **unrestricted** ordinary witness a=3, t=4, D=1 gives R=47 dividing 4·105+3, hence

    4/105 = 1/27 + 1/1260 + 1/3780.

It is a counterexample only to this shortcut **on composites**; it is neither an Erdős–Straus counterexample nor a counterexample to the short test restricted to primes.

## Word structure and exact Jacobi sign

Length one gives q=1. Length two gives q|n+1, 2≤q<n. Because n=1 mod 8, writing q=2^e w with w odd gives

    (q/n) = (n/w) = (−1/w).

Hence a hit of length two is equivalent to an odd divisor w=3 mod 4 of n+1: this w itself is a valid denominator since w≤(n+1)/2<n. Here and below use symbol 1 at denominator 1.

At length three the exact equations are

    n=xyz−x−z,     q=xy−1,      q'=yz−1,     qq'=ny+1.

Both q,q' are positive units less than n. Reversing the word interchanges them and preserves the Jacobi sign. We claim the sign is negative precisely in these cases:

    (i) at least one of x,y,z is divisible by 4, or
    (ii) y=3 mod 4 and at least one of x,z is 3 mod 4.

Write q=2^e w with w odd. By reciprocity, (q/n)=(−x/w), since n=1 mod 8 and n=zq−x.

* In (i) reverse the word as needed so that x or y is divisible by 4. Then q=3 mod 4 and (x/q)=1: each odd prime dividing x has positive symbol against q because q is −1 modulo that prime and 3 modulo 4, and if 2 has odd exponent in x then q=7 mod 8. Thus (−x/q)=−1.
* In (ii) orient x=y=3 mod 4. Then e≥2, and (−x/w)=(w/x)=−(2/x)^e. If e≥3 then n+x=qz forces x=7 mod 8, and otherwise e=2. In either case the sign is negative.
* Suppose neither condition holds. Up to reversal the possibilities for (x,y,z) mod 4 are exactly (1,2,2), (3,1,2), (1,3,1), by substituting in n=xyz−x−z. In the first, q=1 mod 4 and (−x/q)=(q/x)=(−1/x)=1. In the second q=2w and n+x=qz=4 mod 8, so x=3 mod 8 and (−x/w)=(w/x)=−(2/x)=1. In the third q=2w and w=(n+x)/(2z)=(1+x)/2 mod 4. Hence (−x/w)=(−1/w)(2/x)=1. This proves the sign rule without assuming n prime.

## Turning a hit into denominators

* Length two: write w=4D−1 as above and b=(n+1)/w. Use (D b, n D, n D b); here 1<b<n.
* Length three, 4|y: put D=y/4, using (D x z, n D x, n D z).
* Length three, 4|x (reverse if needed): put D=x/4, b=yz−1 and use (D b, n D y, n D y b).
* Length three, x=y=3 mod 4: put h=(xy−1)/4, b=yz−1 and use (h z, h z b, n h b).

In each case direct substitution gives 4/n. For the second row x,z<n and x≠z, the latter because x=z makes n=x(yx−2), which can be odd only when x,y are both odd, excluded there. In the third and fourth rows 1<b<n and z<n. Thus the entries in each applicable row are pairwise distinct. For n=5 mod 8, outside the sign-rule hypothesis, n=8z−3 with z≥1, so the last formula with x=y=3 still works, even for z=1.

## Equivalence with the restricted witness rows

At length two take R=w,d=1. In case 4|y take h=xy/4, d=x, so R=xy−1 divides n+x. In case 4|x take h=xy/4, d=y, so R=xy−1 divides ny+1. In case (ii) set R=xy−1 and f=x for the mixed row. Reversal handles the symmetric choices.

Conversely:

* For R|n+d use x=d, y=4h/d, z=(n+x)/R.
* For R|nd+1 use x=4h/d, y=d, z=(n+x)/R. This is integral because xy=R+1.
* For R=4h and f|R+1 with R|n+f use x=f, y=(R+1)/f, z=(n+f)/R. Both x and y are 3 mod 4.

These give n=xyz−x−z and meet the appropriate sign rule if all digits are ≥2. In the first row x=1 or z=1 makes n+1 divisible by y−1=3 mod 4. In the second y=1 gives n+1=(x−1)(z−1) with x−1=3 mod 4, while z=1 is impossible for n=1 mod 4. In the third, z=1 makes n+1 divisible by x=3 mod 4. These are length-two hits.

## Reproducing the finite statement

Run the companion `short-hj-check.py` with Python 3.9+ and assertions enabled; no external packages are required. The default limits are inclusive. It first checks all n=1 mod 8 from 9 through 2399 against direct ceiling division at every unit, then performs the full calculation:

1. Enumerate and deduplicate the two restricted witness rows with h≤6000. There are 101,798 distinct (modulus,residue) pairs for R≤24,000. Rows whose moduli divide 840 reduce the 105 possible classes n=1 mod 8 modulo 840 to 24.
2. In each remaining class n=a+840j, every other row crosses out the exact arithmetic progression of j given by one linear congruence. The survivors are 56,270 numbers, comprising 56,125 squares (including 1) and 145 nonsquares. A square count is checked against the exact number of odd squares.
3. For each remaining nonsquare try length two by factoring n+1. For length three use xyz≤2n as in the 105 check. If a short endpoint x=t is tested, examine the smaller factor in n+t=(ty−1)z. It must be either ty−1 in class −1 mod t or z in class −n mod t. In the latter case **also verify** that the partner is −1 mod t, since gcd(n,t) need not be 1. For a short central digit y=t both factors of nt+1 are −1 mod t, so testing the smaller suffices. This is exhaustive. Every final positive hit is checked by direct Jacobi evaluation and ceiling division.

The 145 cases leave [105] only. A separate initial screening using NumPy rather than bytearray gave the same 56,270 and 145 counts; that is a consistency check of the screening, not an independent proof of the whole computation. The 12.6-billion endpoint is chosen for comparison with the broader Farey checks, **not** as a record Erdős–Straus verification. The two scopes differ: unrestricted witnesses can and do succeed at 105.


## Literature scope and why the three rows are kept

The mixed row here is exactly the family of Bello-Hernández, Benito and Fernández, [On Egyptian fractions, arXiv:1010.2035v2, Remark 2.3 and §4.1](https://arxiv.org/pdf/1010.2035v2#page=6): set x=4β+3, y=4γ+3, z=α+1, giving n=xyz−x−z. Their paper reports checking that family alone on primes 1 mod 4 below 10^14. See also Elsholtz–Tao [arXiv:1107.1010v6, Remark 2.5](https://arxiv.org/pdf/1107.1010v6#page=13), with their Type I parameter a=1. **There is no new prime-range record here.** The details worth isolating are the exact negative-continued-fraction equivalence, its sign rule without a primality hypothesis, and the nonsquare test over the full interval including composites. No claim of priority for them either.

For the all-integer statement, no one of the three conditions can just be deleted. Tabulating (h,d) or (h,f) gives these exhaustive examples:

| n | Ordinary n+d | Ordinary nd+1 | Mixed n+f |
|---|---|---|---|
|465|none|(2,2), (17,17)|none|
|2961|(6,6), (26,26), (29,29), (129,129)|none|none|
|4545|none|none|(82,47), (194,111)|

This table requires only h≤(n+1)/2. For the first column, 4h−1≤n+d≤n+h. For the second, d=1 gives 4h−1≤n+1; for d≥2 the converse construction gives 4h−1≤n+4h/d≤n+2h. For the third, f≤(4h+1)/3 since (4h+1)/f is 3 mod 4, so 4h≤n+(4h+1)/3 as required.

A separate computational and algebraic cross-check is in the companion `persistent-farey-short-hj-referee` note and script. It used a different wheel and verified the 144 remaining positive certificates; this is an internal check, not external peer review.

**Ceiling-CF overlap.** The use of a short ceiling continued fraction itself is also not new. For primes Ventas [arXiv:2605.04551v3, §2, especially Theorem 2.4](https://arxiv.org/pdf/2605.04551v3#page=4) constructs the word [i,c₁,d]⁻ with denominator 4t and gives its three-term identity. This is the mixed case here: z=i, y=c₁, x=d, xy−1=4t. For n=1 mod 4 the converse from this mixed case back to the divisibilities is immediate. The present short test also treats negative Jacobi signs with q **not** divisible by 4 and includes the all-composite calculation. No probabilistic model from that paper is used.

In particular, for a **continued-fraction conclusion** one cannot just erase the prime hypothesis from those two divisibilities: for n=105, i=d=3, d divides n+i and 4i divides n+d, yet ((n+i)/d+1)/i=37/3 is not an integer and no mixed hit exists. The prime-based derivation uses gcd(i,d)=1. On general n require the actual integral middle digit (the script does); imposing coprimality instead as a blanket requirement could drop genuine hits. For example 4545=111·7·6−111−6 has gcd(111,6)=3.

This difference concerns **the integral word, not the Egyptian-fraction identity**. As the direct construction in §2.1 of Ventas also indicates, setting k=(n+d)/(4i), A=(n+i)/d still gives 4/n=1/(ki)+1/(kiA)+1/(kAn), by n+i=dA. The example n=105, i=d=3 has k=9, A=36 and triple (27,972,34020). It lies outside the short test. There is no counterexample here to the prime statement or to that identity.

In fact the two raw divisibilities have a simple **exact** meaning for n=1 mod 4 with 1≤i<n. They hold for some i,d if and only if n has a divisor N>1 that is either 3 mod 4 or a member of the earlier mixed family.

* In the forward direction set g=gcd(i,d), which divides n. Write N=n/g, a=i/g, b=d/g; then gcd(a,b)=1, a<N, b|N+a and 4a|N+b. For k=(N+b)/(4a), the identity N+a=a(4k+1)−b gives b|4k+1. Thus c=(4k+1)/b is integral, N=abc−a−b. When N=1 mod 4 both b,c are 3 mod 4, a mixed hit with x=b,y=c,z=a.
* Conversely, if N=3 mod 4 take a=b=1. For a mixed N=xyz−x−z take a=z,b=x; here a<N since z(xy−2)>x. In each case b|N+a and 4a|N+b. With g=n/N set i=ga,d=gb. The two raw divisibilities follow, and A=(n+i)/d>1 in these constructions, so the denominators ki,kiA,kAn are strictly increasing.

This explains both the gain and the limit: on composite inputs the raw version can be mere scaling from a smaller denominator (even n=9 works by taking N=3). On primes 1 mod 4 it adds nothing beyond the mixed family.

## Separating the earlier mixed family from the union

A second finite check isolates the earlier mixed family rather than counting the union. For 1<n≤12,600,000,000, n=1 mod 4, **exactly 29 nonsquares miss the mixed row alone**. All 29 are composite. The two ordinary rows rescue 28. For non-mixed n, let Y denote an ordinary hit with the *middle* digit divisible by 4 (R|n+d), and X one with an *end* digit divisible by 4 (R|nd+1). The complete list is:

* Neither: 105.
* X only: 465, 801, 2641, 2929, 3705, 13041.
* Y only: 2961, 25305, 111969.
* Both: 585, 4785, 4945, 9529, 13465, 14841, 18825, 35961, 60385, 156961, 248521, 698569, 1116801, 1126945, 1243089, 1618521, 5233041, 7288425, 8332305.

Length-two hits do not complicate this partition: if n+1=wb with w=3 mod 4 then b=2 mod 4 and (x,y,z)=(w,b+1,1) already belongs to the mixed family. For n=5 mod 8 take x=y=3, z=(n+3)/8. Thus only n=1 mod 8 needs computation, and ordinary hits of its non-mixed cases use digits ≥2.

**Reproduction (separate scope).** Run `short-hj-mixed-check.py` with the defaults. Put x=4u−1, y=4v−1, H=(xy−1)/4=(4u−1)v−u. For n=1+8j the mixed equality is equivalent to H dividing 2j+u, since z=(2j+u)/H is then positive. The script filters the exact progressions H≤512,000, using j modulo 15 to split the allocated memory. It retains 56,125 squares and 6,273 nonsquares. For each remaining nonsquare use xyz<2n (x,y≥3, z≥1). If an endpoint t is small, factor n+t=(ty−1)w; if y=t is small, use nt+1=(tx−1)(tz−1). The progression loops inspect both orientations of the smaller divisor with integer cube and square comparisons. Returned positive triples are substituted directly. Every negative result is rechecked by complete divisor scans with no progression filters; the same all-divisor approach labels X and Y for that short list.

A preliminary partition modulo 21 that also removed n=2 mod 3 directly via 3|n+1 left 6,224 nonsquares before fallback, with exactly the same final list. These checks are internal, not an independent external verification. The separate Farey-lane tenfold extension to 126 billion concerns the **union** of the three rows, not a mixed-only census at that higher limit.
