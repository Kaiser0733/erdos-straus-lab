> Working research. Individual sections may be unrefereed, conditional, or superseded; see ../../PROGRESS.md for the verified results and gaps. No priority claim.

# Dec 16, 00:57 IST. A near-logarithmic exact character certificate for missed divisors (candidate)
This gives new pointwise sufficient criteria at arbitrary inputs. It does not prove that every input passes a criterion. The signed variant improves the log² bound in persistent-inverse; the unsigned variant treats true ordinary divisors and does not require targets in a signed ratio set. No novelty claim. Compare the different Plancherel-container approach in Dahan, https://arxiv.org/pdf/2611.08717 §6.

Let G be a finite abelian group of size h≥2, let g₁,…,g_n be any list with arbitrary repetitions, and denote by A their ordinary subset products, including 1. Define L(χ)=∑ᵢ ‖arg χ(g_i)/(2π)‖ for a character, with distance to the nearest integer. Put D(x)=max(1,log₂ x) and C(x)=8[1+log(4D(x)²)] with natural log unless a base is indicated.
* Signed omission: if t has order two and t∉A/A, there is a χ(t)=−1 with L(χ)≤C(M) log M, M=|A|. The same is true in the quotient by the stabilizer H of A with M=|A|/|H|, yielding χ trivial on H.
* Ordinary omission: if A≠G then there is a nontrivial χ with L(χ)≤C(h)[log h + 2 log₂ h]. This χ need NOT be nontrivial on a prescribed missing element. This is O(log h · log log(4h)) uniformly in n.

**1. Spectral lemma with adaptive dissociated cutoff.** Let B be any nonempty subset of G and β_i=1−|B∩g_i B|/|B|. Sample χ with probability |∑_{b∈B}χ(b)|²/(h|B|). Suppose a desired event E on χ has probability ≥1/2. With r the size of the greedy dissociated sublist below (replace 0 by 1),
   there exists χ in E with L(χ)≤8[1+log(4r²)] ∑β_i.
Indeed U_i=‖argχ(g_i)/(2π)‖ has P(U_i≥u)≤2β_i/u for 0<u≤1/2. Orthogonality and the symmetric-difference triangle inequality give E[1−Re(χ(g_i)^j)]≤jβ_i, j≥1. For J=ceil(1/u), if U_i≥u the absolute average of the powers χ(g_i)^j, 1≤j≤J, is ≤1/(2Ju)≤1/2 by the geometric series. Therefore P(U_i≥u)≤(J+1)β_i≤2β_i/u.

Order labels by increasing β_i and greedily keep an entry exactly when doing so preserves distinctness of all subset products of the kept list. Every omitted entry is a signed product of earlier kept entries (a ratio of two of their subsets). Thus r≤log₂ h for a nonempty kept list. Simultaneously U_j≤8rβ_j on the kept list except on probability ≤1/4 by the tail bound, including the zero-boundary case. On this good event every U_i≤8r²β_i by the circle triangle inequality and the ordering of β. This is the point of the adaptive cutoff: the ratio of the upper integration limit to the native tail scale is polynomial in log h, not the cardinality h. On the good event intersected with E, integrating the original unconditional tail bound gives
   E[U_i · 1_{good∩E}] ≤ ∫₀^{8r²β_i} min(1,2β_i/u) du
                    =2β_i[1+log(4r²)]
for β_i>0 and zero otherwise. Sum over i and divide by probability ≥1/4.

**2. Boundary cost for included directions.** If B consists of the subset products for a sublist I, write B_{−i} for the set with item i removed. Then
    ∑_{i∈I}β_i ≤ ∑_{i∈I}(1−|B_{−i}|/|B|) ≤ log |B|.
The first bound follows from g_i B_{−i}⊂B∩g_i B. For the second use one lexicographically earliest binary word on I per product. The projection deleting i has size ≤|B_{−i}|: two distinct projected strings with the same product would permit the lex-larger one to be replaced while leaving its deleted bit unchanged. The projection entropy inequality gives |B|^{|I|−1}≤∏_{i∈I}|B_{−i}|. Explicitly, use the chain rule on all the projections of a uniform chosen word; omitting a conditioning coordinate can only increase conditional entropy. Take logs and use 1−x≤−log x. Empty lists are harmless.

**3. Application to signed omission.** Use B=A. Half the spectral mass lies at χ(t)=−1 by B∩t B=∅ and orthogonality. Moreover 2^r≤|A|, giving the stated constants. If quotienting by the stabilizer, t still has order two and is still missed in A/A because A is a union of H-cosets.

**4. Application to ordinary omission.** Randomly permute the entire list and take a prefix of independently uniform length k between 0 and n. Write B_k for its subset products and M_k=|B_k|. At least half these choices satisfy M_k≤h/2, since the complement sublist has the same distribution and the two subset-product sets have product A≠G (two sets of size >h/2 multiply to G). In addition, the total boundary cost for unused directions, averaged over all choices, is at most log₂ h. Indeed, conditional on the ordered prefix at k<n, the sum over unused i of β_i(B_k) equals
   (n−k) E[M_{k+1}/M_k−1 | prefix],
since adjoining g_i replaces B_k by B_k∪g_i B_k. Now x−1≤log₂ x on [1,2]; average and telescope. We can therefore choose a prefix B with size ≤h/2 and unused cost ≤2 log₂ h. The used cost is ≤log h by step 2, and the spectral mass of nontrivial characters is 1−|B|/h≥1/2, so step 1 proves the claim. For instance, the signed conclusion cannot in general be demanded here: in Z_m×Z₂ for odd m, take (m−1)/2 copies each of (1,0) and (1,1). The element (0,1) is missing, yet every character taking −1 there costs ≥(m−1)/4 by the triangle inequality.

**5. Near sharpness even on cyclic groups.** Let G be cyclic of even order h→∞, t its involution and n=floor(0.6 log₂ h). Independent uniform entries miss t even as a signed product with probability 1−o(1), since each nonempty signed word with digits 0,±1 is uniform and 3^n/h→0. Even if we append an extra label a·∏g_i with fixed a∉{t,t⁻¹}, this remains true: a nonconstant signed word now has a nonzero exponent of absolute value 1 or 2 and hits t with probability ≤2/h; constant words are 1,a,a⁻¹. Yet with probability 1−o(1) every nontrivial character has L(χ)≥n/1280 on the original n entries. For characters of order ≥16 the probability that one label has angle distance ≤1/64 is ≤1/16+2/64=3/32; for smaller orders it is ≤1/2 and there are at most 105 such nontrivial characters. A union bound for ≥ceil(.95n) such successes uses ≤exp(n H(.05)) choices of that many indices, H(x)=−x log x−(1−x)log(1−x). The large-order bound tends to zero after multiplication by h since log 2 + .6 H(.05) + .57 log(3/32)<0, and the small-order bound also tends to zero. This example concerns the finite group problem, not a claim of resulting prime values.

**6. Pointwise ESC consequences.**
(a) At any p prime ≡1 mod4 and shift 0<c<p, c≡3 mod4, put K=(p+c)/4. List the prime factors of K with multiplicity and also p, in G=(Z/c)^×. A miss of both channels at first denominator K is exactly −1∉A/A, as in persistent-inverse. Hence failure forces one ODD character of small total L on all those actual factors, not just squarefree support. If every odd character exceeds the signed bound a split follows.
(b) For every reduced positive direction v/w put G=(Z/(4v w))^× and list the prime factors of p w+v coprime to 4vw, with multiplicity. If every nontrivial character exceeds the unsigned bound, then every class has a genuine divisor, in particular Q≡−1 mod4vw. Setting m=(Q+1)/(4vw), b=(pw+v)/Q gives the explicit II split (m v b, p m w v, p m w b). This works also on composite positive inputs; no primality or distribution assumption was used here.
These are genuinely uniform obstructions to *simultaneous* failures. They do not yet contradict joint failure across all shifts. Next target: exploit correlations between characters furnished at many related shifts or prove a sharp O(log h) strengthening that reduces the factor count needed for escape.

## 01:15 IST. Coupling three different escape tests at a single inert prime (candidate)
Let p≡1 mod24 be prime. Let r>7 be a prime such that h=(r−1)/2 is also prime, and (p/r)=−1. Thus r≡3 mod4, r≡2 mod3, h odd. No conjecture about infinitely many such r is assumed. Put
  K=(p+r)/4,      U=p+4r,       V=p²+4r,        C=(Z/r)^×/{±1}≅C_h.
The following forced incompatibility uses ALL prime factors with multiplicity. Write L_T(ψ)=∑_{ℓ^e‖T} e ‖argψ(ℓ)/(2π)‖ for a character of C. Let
   B_h=9 C₀(h) [3+18/log 4] log h + 5,
where C₀(x)=8[1+log(4 max(1,log₂ x)²)] denotes the preceding C(x), distinguished from the group.
If ES fails at p, then for every nonempty subcollection T₁,…,T_j of K,U,V there is **one and the same nonprincipal even character** ψ modulo r with
   L_{T₁⋯T_j}(ψ) ≤ j B_h · h / floor((h−1)^(1/j)).
In particular the triple obstruction is O(h^(2/3) log h log log(4h)), and any pair has the stronger O(h^(1/2) log h log log(4h)) bound. The individual obstruction is L_T≤B_h. A violation for any grouping forces a solution. The constants are deliberately loose; use the small-modulus exact criterion below, not these constants, at r=11. The criterion isolates a joint obstruction; it is not claimed that unrelated arbitrary factorizations or every p must violate it.

**Three arithmetic targets.**
1. For K the ordinary subsets of its factors must miss −1 modulo r, since that would already give a Type II split. Also append p as a separate factor: the same target remains impossible, now by the Type I option. This last sufficient test is valid even if r>p: if p times a divisor D of K is −1 mod r, then w=K D divides K² and 4w≡−1. The basic identity for either direction is (r y−p K)(r z−p K)=(p K)².
2. For U the ordinary divisors must miss −1 modulo 4r. Otherwise take a divisor Q≡−1, s=(Q+1)/(4r) and b=(p s+1)/Q. These are positive integers by Q|p+4r. With m=r,a=1 this is a Type II split (r b,p r s,p r s b).
3. For V its ordinary divisors must miss −p modulo 4r. Otherwise use such a divisor f and x=(p+f)/4, so r|x. Now f|p²+4r and gcd(f,4r)=1 give f|4x²/r+1. The explicit Type I triple is
        x,  (p x+r)/f,  (p x+p² x²/r)/f.
Indeed the two numerator remainders are zero modulo f and their correction factors r and p²x²/r multiply to (px)².

**The forced signs.** For units modulo r the quotient C and the Legendre sign give independent coordinates, since −1 is a nonsquare and h odd. At modulus 4r also include the sign modulo 4. For K the extra p supplies the negative Legendre sign. For U, 3 divides U since r≡2 mod3, and 3 is a square modulo r by (3/r)=(−r/3)=1. It supplies the negative mod-4 sign. Some prime occurrence of U supplies the negative Legendre sign since U≡p mod r. Thus two designated occurrences give every possible pair of signs. For V every prime factor ℓ has (ℓ/r)=(−r/ℓ)=+1, since p²≡−4r mod ℓ; there is no missing factor 2 as V is odd. Also 3|V and −p has positive Legendre sign, so one designated 3 supplies the required mod-4 sign.

**Projection without losing the prime-factor costs.** For each list, reserve the indicated signs and use a subset attaining the target signs. Group all remaining occurrences into buckets with identical signs, at most four buckets. Within each bucket form disjoint triples, leaving at most two items in each. From each triple x,y,z allow the choice set {1,xy,yz,zx} projected to C. Every choice preserves signs. If the product of these choice sets covers C, it reaches the required remaining coordinate, and the split follows. So under failure this product is incomplete.

The ordinary inverse lemma above extends to arbitrary choice sets S_i containing 1 and of size at most 4. With prefix B the sum over used sets of the boundary costs for all their nonidentity labels is ≤3 log|B| by exactly the lex projection argument, using words with at most four letters per coordinate. The unused cost per set is ≤3(|B S_i|/|B|−1). As x−1≤3 log x/log4 on [1,4], random prefix and telescoping again give a prefix with |B|≤h/2 and unused cost ≤18 log h/log4. The same spectral lemma yields a nontrivial χ of C with total angle on all distinct labels per choice set ≤C₀(h)[3+18/log4] log h. Since x²=(xy)(xz)/(yz), each triple costs at most nine times its distinct-label sum for the squared character ψ_T=χ². This character is nontrivial because h is odd. The ≤10 reserved or leftover entries cost ≤5. Hence L_T(ψ_T)≤B_h as claimed, with the extra p ignored in K.

**Coupling.** Write ψ_{T_i}=ρ^{a_i} for a fixed generating character ρ. Every a_i is invertible mod h by primality. For j=1 use that character directly. For j≥2 place the h points (t a_i^{-1} mod h)_{i≤j}, 0≤t<h, in the half-open j-dimensional box [0,h)^j. Cut each axis into floor((h−1)^(1/j)) equal intervals. Two points lie in one cell. Their nonzero parameter difference d gives ψ=ρ^d=ψ_{T_i}^{m_i} for integers |m_i|<h/floor((h−1)^(1/j)) in every coordinate. The circle triangle inequality gives the joint bound. No independence of the three lists or of primes in different lists is presumed.


### A shared forbidden contour and a small exact joint bound at r=11 (01:17 IST)
For the two lists U,V above there is a useful extra link that does not require h prime. Let M be any divisor of gcd(4r+1,p−1), so M divides U and V. Work modulo 4r and write D(M) for the ordinary divisor residues. Assume both targets miss. The list U/M cannot have a divisor in −D(M)⁻¹, or it would give a divisor of U congruent to −1 after adjoining a suitable part of M. More explicitly, if d≡−1/b, b|M, then b d is the hit. It also cannot have a divisor in −p D(M)⁻¹: if d≡−p/b then its complement (U/M)/d is ≡−b/M, and multiplying the complement by M/b gives −1. This second forbidden set is **exactly** the direct forbidden target for V/M. Moreover when r≡3 mod4, every divisor of V/M has positive Legendre sign modulo r, whereas all elements of −D(M)⁻¹ have negative Legendre sign (each prime divisor ℓ of 4r+1 satisfies (ℓ/r)=(−r/ℓ)=1). So the same forbidden union applies to divisors of BOTH reduced lists. This does not license multiplying a divisor from one list by one from the other.

In particular suppose p≡1 mod840 is prime and p≡2 or 6 mod11. Take r=11 and M=15. Define the single character cost λ(t)=min{|j|: t≡±3^j mod11} for prime factors t, extended **additively** with multiplicity. Thus this is five times the angle distance for the even character sending 3 to exp(2πi/5). A counterexample must satisfy all three constraints
       λ((p+11)/12)=2,        λ((p+44)/15)≤7,        λ((p²+44)/15)≤5.
In particular the cost of the product of these three integers is ≤14; any violation gives a constructive escape. Also, ignoring prime factors ≡±1 mod11, the three lists must have respectively 1, at most 6, at most 5 remaining prime occurrences. These integer bounds, not the coarse asymptotic constants above, apply at r=11.

For the first list N=(p+11)/12, use the signed criterion for K=3N, with p appended. Write each residue as ±3^j mod11 for j mod5. The appended p has negative sign and j=±2. Any positive-sign nonidentity factor of N could be used with either orientation, together with at most one copy of the forced 3 in K, to reach exponent −j and hence −1 when p is included. Any negative-sign factor of N must itself have exponent ±2, since 0,±1 would hit using the forced 3. There is an odd number of negative-sign occurrences since N≡p. Three such occurrences give a hit by orienting all with exponent 2 and adding exponent −1 from the forced 3. Therefore exactly one prime occurs in the residue p, and all others are 1 mod11.

For U/15 and V/15 the common forbidden union J modulo 44 is
  p≡2 mod11: {5,15,25,29,31,35,41,43};
  p≡6 mod11: {9,23,27,29,35,37,41,43}.
The positive Legendre classes mod44 are generated by 3, with successive powers 1,3,9,27,37,23,25,31,5,15. In V/15, case p≡2, allowed exponents are 0,…,5. If 5 occurs, no exponent 1,…,4 may occur; otherwise the ordinary exponents 1,…,4 have sum at most 5 since the first crossing would hit 6,…,9. In case p≡6 the allowed exponents are −4,…,1. At most one 1 can occur, and the absolute values of negative entries sum to ≤4. These bounds imply both assertions for V/15 by λ(3^j)≤|j|, with λ(3^5)=0.

For U/15 here is a complete short finite verification. Delete occurrences congruent ±1 mod11, sort the rest, and enumerate possible prefixes using their whole subset products S modulo 44. Start at P=empty, S={1}. Extend a prefix by each unit b mod44 with b mod11 not in {1,10}, in nondecreasing numerical order of the representatives 1,…,43. Replace S by S∪bS, rejecting it if the new set intersects J. Any longer surviving list has all its prefixes surviving, since the rule uses only its actual divisor residues. Counts at lengths 1,…,7 are respectively
    (9,27,30,16,6,1,0) and (10,33,40,21,7,1,0).
The maximum λ sums are both 7. In the first case the four weight-seven lists are (3,9,9,17), (3,13,13,17), (3,3,3,9,17), (3,3,3,3,3,17); in the second they are (3,5,5,13), (3,13,17,17), (3,5,13,15,15), (3,13,15,15,15,15). These are finite prefilter statements, not assertions that every residue list is attained by an actual p.

**Concrete rescue after all fourteen older inert-prime screens miss.** Take p=70,016,037,841. Trial division through floor(√p) shows this is prime; p≡1 mod840, 2 mod11 and 16 mod25. Testing primes by the same division method on p+h and hp+1 for h=1,2,3,4,7,8,15 gives only factors with positive sign at p. Exact factorizations in order (direct; mirror):
  1: 2·35008018921 (same);
  2: 3·83·1193·235699; 3·683·1291·52937;
  3: 2²·17504009461; 2²·52512028381;
  4: 5·13·1077169813; 5·17·3294872369;
  7: 2³·85313·102587; 2³·19727·3105593;
  8: 3⁵·288131843; 3²·62236478081;
  15: 2⁵·19·115157957; 2⁶·16410008869.
Here (p+11)/12=5834669821 prime, and (p+44)/15=3·1555911953 with second factor prime; direct K and U tests both miss. But 5|V/15 is in the common forbidden union, and 75=5·15 supplies the V target. The split at f=75 above is exactly
   (17504009479, 16340818534011822598, 1820606934282983802345275107178420924702).
Checked by integer cross-product. This example is not asserted to fail *every* old method; in fact among ordinary shifts the separate c=19 test already works.


## 01:20 IST. Removing the safe-prime hypothesis: full arbitrary-inert-prime trichotomy (candidate)
The aggregate argument actually works in the following form for **every** prime p≡1 mod24 and **every** odd prime r>3 with (p/r)=−1. In particular r can be the least nonresidue prime; there is no need for a supply of inert safe primes. Write h=(r−1)/2, c=r if r≡3 mod4 and c=3r if r≡1 mod4. Set K=(p+c)/4, U=p+4r, V=p²+4r; all factors in these lists are units mod r. Define B_h as above. Let J be any nonempty selection of j≤3 of these lists, and put b=floor(h^(1−1/j)). If ES fails, at least one of the following happens:
1. A selected list has a basic sign obstruction: K with r≡1 mod4 has all prime factors 1 mod3, or U or V has all prime factors 1 mod4.
2. A selected list has a low-order subgroup obstruction: for some d|h with 2≤d≤b, at most d B_h prime occurrences in that list lie outside the d-th powers mod r. In particular the same numerical bound d B_h applies outside the ℓ-th powers at any prime ℓ|d, a potentially weaker condition.
3. There is one common nonprincipal **even** character ψ modulo r with L_{∏_{T∈J}T}(ψ)≤ j b B_h.
Any input escaping these explicit alternatives at just one such r and J is solved. In (2) the actual implication is from an order-d character with cost ≤B_h to this count, not a converse. For j=1 one has b=1 and no low-order alternative; when h is prime alternative 2 never occurs.

**Proof of sign choices.** For K append p. The target is −1 mod c. If c=r, p supplies the negative Legendre sign as before. If c=3r, p is 1 mod3 and negative in the Legendre sign at r. Provided alternative 1 fails, choose a factor of K equal to −1 mod3; then append p if needed to correct its Legendre sign to positive, achieving both target signs.
For U, its total is positive mod4 and negative in the Legendre sign at r. A prime occurrence negative mod4 exists unless alternative 1 holds. Together these sign vectors span both signs, so at most two individual prime occurrences suffice to hit the target signs of −1 mod4r, by taking a basis among the factors.
For V, (−r/ℓ)=1 at every prime factor. When r≡3 mod4 the Legendre sign at r is positive for every such prime; when r≡1 mod4 it is exactly the sign mod4. The target −p has these same dependencies, so a single negative-mod-4 occurrence suffices.
The elementary Type I/II formulas from the preceding section still apply to the three targets, with the change from r to c in K only.

**Projection even when h is even.** In the triple grouping, after the signs are held fixed every pair product lands in the subgroup of **squares** mod r. This group has order h. A nontrivial character χ on it with the small triple costs gives the nontrivial even character ψ_T(x)=χ(x²) on the full group, since squaring maps onto that subgroup. In particular there is NO need to square a character on an even-order quotient and hope that it stays nontrivial. The angular estimate for x²=(xy)(xz)/(yz) is unchanged. Thus every individually selected T has a ψ_T with L_T≤B_h, provided its basic sign obstruction is absent.

**Composite-order coupling.** The even characters form a cyclic group of order h. If ψ_T has order d≤b, every label outside its kernel costs at least 1/d, giving (2). Otherwise write ψ_{T_i}=ρ^{a_i} for a generator ρ, with no invertibility assumption. For 0≤n_i≤b consider the j−1 differences
       (n_i a_i−n₁ a₁ mod h)_{2≤i≤j}.
There are (b+1)^j>h^(j−1) tuples, so two distinct ones agree. Their differences m_i give a common ψ=ψ_{T_i}^{m_i}, which is nontrivial since |m_i|≤b and at least one m_i is nonzero while all character orders exceed b. Summing the circle triangle inequality gives (3).

In particular when r≡11 mod12 all the sign obstructions vanish automatically since 3|U,V. For r≡5 mod12, 3 again handles U,V and if r≡5 mod8, the factor 2 handles K. All constants concern finite group costs, with no implication that typical factor counts beat the thresholds when r is large.
## Exact simultaneous inertness 11,17 — inverse-paired certificate

**Claim.** Every prime p with (p/11)=(p/17)=−1 has a positive three-term solution. In fact the same argument treats positive *integers* N>1 which are units mod 840·11·17 and nonresidues at both 11 and 17. This is an elementary constrained covering, no novelty or universal claim.

For positive m,a,b,s,g with gs=a+b, labels
I: 4mab=pg+1 → (msa,msb,pmab);
II: 4mab=p+g → (mab,pmsa,pmsb)
give the identity by multiplication. Use the following tests:
- I(D,a,f,g): a|D, fg=4Da+1, 4D|p+f; m=D/a, s=(p+f)/(4D), b=sg−a=(pg+1)/(4D)>0.
- Q(q,a,s): 4as|q+1, q|ps+a; m=(q+1)/(4as), b=(ps+a)/q. Then s|a+b by reducing the defining equation mod s; use II with g=(a+b)/s.
- K(a,b,g): g|a+b, 4ab|p+g; m=(p+g)/(4ab), s=(a+b)/g; use II.
- M(a,b,g): g|a+b, 4ab|pg+1; m=(pg+1)/(4ab), s=(a+b)/g; use I.

**Inversion of congruences, not of prime inputs or solutions.** For each residue test on a unit u≡p⁻¹ modulo a multiple of its modulus, the corresponding test on p is obtained by interchanging f,g in I (fg≡1 mod 4D), interchanging a,s in Q, and interchanging K with M. Thus tables can halve by inversion.

Elementary preliminary sieve for primes (or units):
p≡3 mod4: subtract 1/((p+1)/4) and split the remaining 1/v as 1/(v+1)+1/(v(v+1)).
p≡2 mod3: Q(3,1,1), including p=2. p≡5 mod8: I(2,1,3,3).
Thereafter p≡1 mod24. For p≡2,3 mod5 use Q(15,1,2), Q(15,2,1) respectively; for p≡3,5,6 mod7 use Q(7,1,2), Q(7,2,1), Q(7,1,1), respectively. The exceptional small primes are covered already. Remains p mod840 in {1,121,169,289,361,529}.

Inert residue sets are {2,6,7,8,10} at 11 and {3,5,6,7,10,11,12,14} at 17. 7,8,10 mod11 use Q(11,1,3), Q(11,3,1), Q(11,1,1). For 14,11,10,12 mod17 use K(17,1,3), M(17,1,3), K(34,1,7), M(34,1,7), using p≡1 mod8.
Remain p mod11 in {2,6}. If 2 put u=p; if 6 put u=p⁻¹ mod 157080=840·11·17 and take the inverse certificates per above. Now u mod11=2, u mod17∈{3,5,6,7} and u mod5∈{1,4}, u mod7∈{1,2,4}. All following moduli divide 157080.
u≡4 mod5: Q(55,7,2).
u≡4 mod7: K(1,154,31).
u≡5 mod17: I(187,17,471,27).
The six remaining rows, u mod5=1, indexed by (u mod7, u mod17):
(1,3) Q(119,2,5); (1,6) Q(119,5,2); (1,7) I(2618,77,2407,335);
(2,3) I(1190,70,439,759); (2,6) M(14,17,31); (2,7) Q(119,3,2).
Each row follows by reduction at the listed primes and 8. E.g. 2407·335=4·2618·77+1, and −2407 is 1,1,2,7 mod 8,7,11,17. Also 439·759=4·1190·70+1. This exhausts the CRT table.

Independent exact integer replay on all 6·5·8=240 hard unit cells of the simultaneous-nonresidue hypothesis used the least positive representative, constructed all tuple parameters, and checked positivity, integrality and 4xyz=p(xy+yz+zx) in big integers, 240/240. This proof is a small exact cross-prime incompatibility, not control of primes square at 11 and/or 17.

## Adaptive closure of residual 11/17 rows; small nonresidue theorem (candidate), 01:38 IST
Goal here is a genuine factor-based rule, not another fixed CRT table. Compare earlier fixed-shift work https://hexagonmath.org/pdf/2612.00589v2 and standard congruence parametrizations https://arxiv.org/pdf/1107.1010. No novelty claim.

Take p prime in any of the six hard residues modulo 840. For **each** r∈{11,13,17,19,23} with (p/r)=−1, either the short direct tests below already solve it, or choose one row of the following table. Write K=(p+c)/4, N=K/F. The letter h, if present, is an involution modulo c. A counterexample must have all but at most L prime factors of N, counted with multiplicity, equal to 1 or h modulo c (just 1 if h absent). Even more, set λ_g(t)=min{|j|:t≡±g^j mod r}, extended **additively over prime occurrences**. The counterexample must have λ_g(N)≤W. Any violation gives an explicit split at first denominator K.
~~~
r  p mod r    further    c    F    h    L  g    W
11   2,6                 11   3    -    1  2    1
13   2,7      p%5=1      39  10    -    1  2    1
17   5,7      p%5=1     119  30   50    5  11   7
17   5,7      p%5=4      51   5   35    6  5    6
19   2,10     p%5=1      19   5    -    5  2    5
19   3,13     p%5=1      19   5    -    3  3    3
23   5,14                23   6    -    1  5    1
~~~
In the 17 rows p%7=1 after the direct tests. In every L=1 case the exact failure pattern is **one** factor ≡p mod c and every other factor ≡1 mod c, and this suffices to fail precisely at K. In the 119 row the only possible weight-seven list off the subgroup is (2,22,60) or (2,60,92) modulo 119, according as p%17=5 or 7. If a factor 50 is present, the list off {1,50} consists of just one factor (22 or 29 in the former case, 92 or 78 in the latter). In the 51 row if 35 occurs an analogous bound of four suffices. **Thus the rule applies to every uncovered class of the prior 11/17 problem and also to all primes with least nonresidue at most 23; the exceptional patterns are a necessary condition, not a proof they can never occur.**

Direct reductions, using the I/Q/K/M notation above and inversions. For an inverse pair, invert every local residue, including p mod5,7. The preliminary sieve gives p≡1 mod24, p mod5=1 or 4, p mod7=1,2,4.
- At 11 retain only 2,6 by the previous direct Q tests.
- At 13 handle 5,8 by Q(39,1,5) and inverse, 6,11 by K(1,13,7) and inverse. For 2,7 when p%5=4 use K(1,65,11) and inverse.
- At 17 handle 14,11,10,12 by K(17,1,3), K(34,1,7) and inverses as before. For 3,6 when p%5=4 use I(85,1,31,11) and inverse. For p%5=1 and p%17=3, use Q(119,2,5), I(1190,70,439,759), I(238,7,31,215) in order p%7=1,2,4; invert to handle 6. For p%17=5 and p%7=2,4 use Q(119,1,10), Q(119,2,3) respectively irrespective of p%5; invert to handle 7. Thus for 5,7 only p mod840=1 or 169 remains.
- At 19, handle 8,12 by I(19,1,11,7) and inverse, 14,15 by Q(19,5,1) and inverse, 18 by Q(19,1,1). For p%5=4, handle 2,10 by Q(95,3,8) and inverse, 3,13 by Q(95,1,6) and inverse.
- At 23, handle 7,10 by Q(23,2,3) and inverse; 11,21 by Q(23,1,2) and inverse; 15,20 by I(23,1,31,3) and inverse; 17,19 by Q(23,6,1) and inverse; 22 by Q(23,1,1).
These are elementary congruence substitutions; each displayed F divides K by the remaining congruences.

**Exact test and short proof algorithm.** The signed support of a list of units is the set of products using each occurrence to exponent −1,0,1 mod c. At first denominator K, a split exists iff the list of prime factors of K, plus p as an extra occurrence, has −1 in its signed support. Indeed, (cy−pK)(cz−pK)=(pK)², so a positive solution is exactly a divisor d of (pK)² with d≡−pK mod c, i.e. d/(pK) is one of those signed products. Both factors are positive since each summand is less than c/(pK); gcd(pK,c)=1. Conversely such d gives y=(pK+d)/c and z=(pK+(pK)²/d)/c. Signed products can remember their choices to recover d.

Put P=p mod c. Only small data enter: P is respectively 2/6, 28/7, 22/92, 22/7, 2/10, 3/13, 5/14 in table order. Put n=P/(4F) mod c, H=the signed support of the prime factors of F plus P. A divisor x|N must satisfy
             −x, −x/n, −x²/n are all outside H.
Indeed append x,n/x to H: their signed products are exactly 1, x, n/x, n, x²/n and inverses. Include the preliminary check −1,−n∉H, always true on the remaining rows. Denote this allowed set by A. Every prime factor of N belongs to A.

Sort the residues of the occurrences after deleting all 1s and all h's. Record parity e of h occurrences (0 when h absent). In a relaxed prefix test insert h if e=1, no h if e=0. For an exact test when h occurs positively evenly, insert two h's instead: this only adds restrictions, never invalidates the upper bound obtained without them. A prefix with signed support S, total product x so far of the N-labels including h if inserted, can survive only if adjoining the remaining product n/x to S still misses −1. This is necessary because selecting the entire remaining list with one sign really is allowed. The finite verification uses this recursion; all operations are in the unit group mod c except for ordinary comparisons.
~~~python
def add(S,y): return S | {s*y for s in S} | {s/y for s in S}
def walk(S,x,A0,prefix):
    if -1 in add(S,n/x): return
    count[len(prefix)] += 1
    if x==n: emit(prefix)
    for y in A0:
        walk(add(S,y), x*y, [v for v in A0 if v>=y], prefix+[y])
A0=sorted(A minus {1,h})
walk(add(H,h) if e else H, h if e else 1, A0, [])
~~~
The recursion reaches the empty next level in every listed case. Counts by length starting at zero, followed by #emitted:
- r=11,13,23, either P, (1,1):1.
- r=19, P=2 or 10, (1,5,9,8,4,1):9. At 2 emitted (2), (2,2,2,5), (2,2,2,10,10), (2,2,10), (2,4,5), (2,4,10,10), (4,10), (5,8), (8,10,10); invert for 10. For P=3 or 13, (1,3,3,1):3. At 3 emitted (3), (3,3,13), (9,13); invert for 13.
- c=119, either P, e=0 (1,10,13,7,3,1):11, e=1 (1,2):1. At P=22,e=0 the emitted lists are (2,2,65), (2,11), (2,11,11,65), (2,22,60), (4,65), (10,26), (11,11,11), (11,11,11,11,65), (11,22,65), (22), (44,60). At e=1 only (29); invert for P=92.
- c=51, P=22, e=0 (1,12,40,58,45,24,6):45, e=1 (1,8,14,10,5):11. At P=7, e=0 (1,14,49,81,70,36,7):63, e=1 (1,8,19,18,8):13.
Taking the additive costs of each emitted list proves the table. For c=51,P=22, weights 4/6 have counts 22/34 jointly over e; P=7 weights 2/4/6 have counts 5/20/51. For c=119 joint weights 3/5/7 have counts 4/7/1 in both cases. If h occurs positively evenly, inserting two h labels has same support as inserting one but total product 1. In c=119 the surviving list is then (22) or (92) respectively; in c=51 the depth is ≤4, as can also be seen by permitting S to contain h at the start regardless of the product's parity.

**Separate complementary contour at 55.** If p≡1 mod840 and p≡2 or 6 mod11, take K=(p+55)/4, F=14. The respective allowed sets A are {1,28,37,46}, {1,2,3,6}. By multiplying pairs, the only possible failure lists excluding 1's are (46) or (28,37) in the former case, and (6) or (2,3) in the latter. All four lists really do fail this particular shift. For example p=4798081 is prime (trial division), ≡1 mod840, 2 mod11, 1 mod17, and misses at c=11. But N=(p+55)/56=47·1823 violates the contour, giving the split (1199534,104962819956,34532767765524). The 17-shift rule also bites: p=545161, ≡1 mod840, 1 mod11, 5 mod17 has N=(p+119)/120=2^6·71 of cost 13>7; the exact split is (136320,628025472,111474521280). These are sample escapes using actual factors, not claims other shifts fail at those primes.

## Exact shared-factor exclusion at 13,17 (01:44 IST)
**Theorem.** Every prime p simultaneously nonsquare at 13 and 17 has an ES split. Consequently if 17 is nonsquare at a hypothetical counterexample p, then 11 and 13 must BOTH be quadratic residues at p. The new 13/17 claim uses genuinely shared factors of the surviving shifts as well as a few congruences. No novelty claim.

By the direct tests above a possible exception would have p≡1 mod840, p mod13∈{2,7}, p mod17∈{5,7}. By the 11/17 proof p mod11∈{1,3,4,5,9}.
- Suppose p≡2 mod13. Then K₁₁=(p+11)/4=3·13·T. If p≡1 mod11, Q(143,9,2) applies. Otherwise T≡p/2 mod11. In p mod11 cases 3,4,5,9 respectively, the actual signed products 3T, pT/3, T/3, T are ≡−1 mod11. Here T/3 means choosing the entire T block positively and the designated separate 3 negatively, not a claim that T is a multiple of 3. Thus in every case a split follows.
- Suppose p≡7 mod13 and p≡5 mod17. For p≡1 mod9 take I(1989,117,539,1727), since 1989=9·13·17, 539·1727=4·1989·117+1 and −539≡1,1,7,5 mod 4,9,13,17. For p≡4 mod9 take I(117,9,383,11). For p≡7 mod9, 3 divides N=(p+119)/120, impossible in the 119-contour (3∉A). Directly K₁₁₉ contains 2·3·3·5; N≡22 mod119 and 5(N/3)/3≡110/9≡−1 mod119, using one 3 removed from N and a second in 30.
- Suppose p≡7 mod13 and p≡7 mod17. In p mod11 cases 1,3,5 take respectively Q(143,2,9), K(11,65,19), Q(143,6,1). For p≡4 mod11, 11 divides K₅₁ and K₅₁/11≡7/44≡−1 mod51. For p≡9 mod11, 11 divides K₂₅₅, and K₂₅₅/11≡211/44≡−1 mod255.
This is a complete covering of the specified double nonsquare class, not a claim about other primes.

## An actual stubborn 17-intersection, and a shared higher-power escape (Dec16 01:55 IST)
This isolates what a cross-prime pressure rule **can and cannot** do, rather than claiming more solved residues imply a solution to all primes. Take the prime
                 p=55,255,368,168,001.
It is 1 mod 840,11,13,19; 5 mod both 17 and 23; and 8 mod49. Thus 17 and 23 are both nonresidues, the least positive nonresidue is 17, and the preceding 11/17 and 13/17 exclusions do not apply. This one input meets all the following negative tests simultaneously.

1. No inert prime divides any of p+h,hp+1 for h=1,2,3,4,7,8,15. Indeed for odd ℓ|either form, (ℓ/p)=(−h/ℓ). Here are the prime factorizations in that order (p+1 only once):
~~~
2·27627684084001
3·337·87553·624241  ;  3·36836912112001
2²·13813842042001  ;  2²·10429·21499·184831
5·37·2221·3061·43933 ; 5·2213·19974828077
2³·743·9295990607 ; 2³·48348447147001
3²·29881·205464521 ; 3⁵·315593·5764091
2⁴·3453460510501 ; 2⁴·3467·14941421303
~~~
Also U=p+12=13·17·250024290353 has all primes 1 mod4, and V=10p+1=11·17·2954832522353 has all primes 1 or 3 mod8. Thus the direct x=12 and mirror x=10 bichromatic-forest tests miss too: no divisor of U is −1 mod12 and a divisor of V congruent −1 mod10 has positive sign at p since (−10/D)=(−2/D)(D/5). Products and primality checked by integer arithmetic, trial division through each square root (through 7433395 for p), and signs checked by modular powering.

2. The direct shifts c=51,119,187,255 *all miss in both channels*. Their K=(p+c)/4 factorizations and sizes of the signed support including p are:
~~~
51   13·706621·1503781       16
119  2·3·5·460461401401      86
187  13813842042047           9
255  2⁴·139·6211259911       40
~~~
No listed support contains −1. Also c=11 misses. This is a true simultaneous prime witness to compatibility of the small-shift residuals centered on 17, not an ES counterexample.

3. A larger exact finite obstruction. Put M=lcm(1,2,…,28)=80,313,433,200. Every p′≡80,039,559,601 mod M (including this p) escapes **all seven individual congruence families of Elsholtz–Tao Prop.1.9** (https://arxiv.org/pdf/1107.1010 p.8) whose *displayed joint modulus* divides M. For A3 require the product of its two printed coprime moduli, even when a specific branch may simplify. This does NOT preclude covering that progression by auxiliary refinements or larger periods.

Exact finite replay using only division and congruences. Put t=p′ mod M, Z=M/4 and D positive divisor sets. All integers involved in products can be evaluated as exact big integers.
- For each d|Z let W=4d, u=−t mod W, v=−1/t mod W least positive. For a|d put L=4da+1. A1 hits iff u|L or v|L. Indeed if f≡u and f|L its complementary divisor is ≡v. One of them is <W since L≤4d²+1<W². For a≤b=d/a, A4 and B1 hit respectively if v|a+b or u|a+b since a+b≤d+1<W.
- For each f|Z with f≡3 mod4 and each x|(f+1)/4, a|x, check B2 via f|t+4xa.
- At the same f put G=gcd((t+f)/4,Z/f). For each l|G coprime to f and each a|l put b=l/a; A2,A3,B3 respectively hit iff f divides at+b, t²+4a²b, t+4a²b. The preliminary G includes exactly the possibilities for the product of the other two parameters as each of the three tests demands 4l|t+f and 4lf|M.
Counts in ET order A1,A2,A3,A4,B1,B2,B3 were (262440,2958,2958,131224,131224,11228,2958). No hits.

4. A single further factor of 7 changes the result: for *every* p′ in that progression also satisfying p′≡8 mod49, apply A2 with (a,c,f)=(153,1,539), or more transparently use K=(p′+539)/4. We have 153|K by p′≡1 mod9, p′≡5 mod17 and p′≡1 mod4, while 153p′≡−1 mod539 by p′≡1 mod11 and p′≡8 mod49. Thus a real signed product hits using p′ and the factors 3²·17 of K. The divisor d=153(p′)²K of (p′K)² gives the decomposition above. The progression is reduced, so by Dirichlet this escape handles infinitely many primes, of which the simultaneous previous negative tests were checked only at the example p. For the seed the exact triple, in increasing order, is
(13813842042135, 1416120459838182370848370, 11971983378925439031018885854363722280610).
This is not asserted to be the smallest or only solution; e.g. separate shifts 19,23 work here. The point is the verified survival of every bounded joint-modulus test followed by a specific forced shared-factor exit.
