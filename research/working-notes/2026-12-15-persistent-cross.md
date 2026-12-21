> Working research. Individual sections may be unrefereed, conditional, or superseded; see ../../PROGRESS.md for the verified results and gaps. No priority claim.

# Dec15 18:21 IST: exact Type II → Type I conversion at two hard shifts

Continuation of 2026-12-15-persistent-hard.md; this note prioritizes pointwise cross-family forcing, not distributions.

**Pointwise result.** Let p≡1 mod840 be prime, c=11 or 23, t=(c+1)/4, K=(p+c)/4=tN. Thus N=1+(p−1)/(4t) is integral. Let H be the subgroup of nonzero squares mod c. The following is an *if and only if* description for the fixed first denominator K, not all solutions.

* At c=11 let E={2,6} mod11; at c=23 let E={5,14} mod23. In either case the two entries are inverses.
* The entire Type II channel at K fails exactly in these cases: (i) every prime factor of N belongs to H, or (ii) all but one or two prime factors of N are 1 mod c, with the exceptional one or two in E, counted with multiplicity.
* In the failure cases a Type I split **nevertheless exists exactly when** the two exceptional factors have the **same** residue in E. With two opposite residues, just one exception, or no inert factor, neither channel works at K. Equivalently, in a potential global counterexample, if p is a nontrivial square mod c (p≠1 mod c), all N factors must be squares mod c. If p is nonsquare mod c then N must have just one exceptional prime in E with every other factor ≡1 mod c; if p≡1 mod c then the all-square case or the inverse-pair exception remains.

**Proof and construction.** For c≡3 mod4, p>c prime with p≡1 mod4, K=(p+c)/4, a Type II split at K is equivalent to some d|K² satisfying d≡−K mod c. A Type I split there is equivalent to some w|K² with 4w≡−1 mod c. Indeed (cy−pK)(cz−pK)=(pK)², and distributing its two factors of p as 1+1 or 2+0 gives the two claims. In the second case the explicit other denominators are
    y=(pK+p²w)/c,    z=(pK+K²/w)/c.
These are integral by K≡p/4; both exceed K, and equality y=z would force pw=K, impossible. The two-branch criterion is standard; compare Dahan https://arxiv.org/html/2611.08717 Thm 2.9 for shifts 3 and 7, and the fixed-shift counting formulation of Jiang https://arxiv.org/abs/2609.09204. No claim that these are new.

Write U=Div(N) for the set of residues of positive divisors, and T=Div(t)/Div(t) for their quotient set at t. Since 4t≡1 and K=tN, the two success criteria reduce respectively to
    −1 ∈ T·U/U,       −1 ∈ T·U·U .
Here Div(tN)=Div(t)Div(N) even when t and N share a prime, and Div(t²)/t=T. Computing T at t=3 and 6 gives exactly T=H\{g,g^(−1)}, where {g,g^(−1)}=−E: {9,5} at 11 and {18,9} at 23. The order of g is respectively 5,11.

Suppose Type II fails. Every nonsquare prime factor of N is then in E by the single-factor ratio test. If one such is −g (swap g with its inverse as needed) and another prime factor has square residue h, the tests with exponents ±1 on h force both gh and g/h into {g,g^(−1)}. Thus h=1; otherwise h=g^(−2) and g³ would lie in {g,g^(−1)}, impossible. Nor can three nonsquare factors occur: invert each as necessary in a signed product to obtain −g³, which would succeed on Type II. Conversely when there are at most two nonsquare factors in E and every other residue is 1, every nonsquare signed product has absolute projected exponent 1, so Type II does fail; the all-square case is immediate.

For Type I, the U·U exponents can run from 0 to twice each multiplicity. With just one anomalous factor, or two of opposite residues, every nonsquare product still has projected exponent ±1 and there is no split. With two same-residue primes r,s (possibly the same prime twice), r²s≡−g³ or −g^(−3), so −1/(r²s) belongs to T. Pick e|t² with e/t≡−1/(r²s) mod c. Then w=e r²s divides K² and 4w≡−1. Thus the extra exponent gives the Type I split despite complete Type II failure at this shift.

**Exact hard example.** p=146161=840·174+1 is prime by trial division through 382. At c=3,7 both channels fail: K₃=36541 prime ≡1 mod3 and K₇=36542=2·11²·151 with all factors squares mod7. At c=11, K=36543, N=12181=13·937, both anomalous primes ≡2 mod11. Type II fails; take e=1 and w=13²·937=158353. Result:
    4/146161 = 1/36543 + 1/485560896 + 1/307536953187776.
Cross-multiplication gives zero residual. Also tested both classifications against exhaustive divisors of K² for p=840i+1, 1≤i≤3999, c=11,23, skipping the q|K nonunit cases. For prime inputs in this range the I-only exceptions occurred 14 times at c=11 and once at c=23. These checks illustrate the proof, not an all-prime inference.

**General observation for later.** For any such split K=tN, the failure of both channels is equivalent to −1∉T·V·V, V=U∪U^(−1), by inversion symmetry. In particular, if H has odd prime order, T⊆H and N has a nonsquare factor, write A=V∩H and D=−(V\H). Then AD⊆H\T. Cauchy–Davenport gives |A|+|D|≤|H\T|+1. The projection to H of V is injective in failure and generated as a subset-product set of the prime factors of N, with an extra generator N^(−1), since U^(−1)=N^(−1)U. Thus Ω_{not ±1}(N)+1_{N not ±1}≤|H\T|. In particular if N≠±1 and the nontrivial factor count reaches the latter bound, Type I is forced whenever Type II fails. The missing step toward arbitrary primes is to force a useful shift outside these exact residual patterns, not to infer success from a subgroup calculation alone.

## Composite shifts and a dyadic transfer lemma

For arbitrary c≡3 mod4 write H=ker(Jacobi(·/c)), so −1∉H. If g divides both t=(c+1)/4 and n=(p−1)/4, then K=gN and the two criteria are −1∈T(g) U/U and −t/g∈T(g) U U, with U=Div(N), T(g)=Div(g)/Div(g). All divisors of t lie in H by quadratic reciprocity. In particular if T(g)∪(t/g)T(g)=H, one anomalous (Jacobi −1) factor suffices for one of the two channels: ordinary factors r∈U occur in both tests and one needs r∈−T(g) or r∈−(t/g)T(g). This union-test covers divisible and non-divisible t.

At c=15, **for every prime p>15 with p≡1 mod8**, g=2 and H={1,2,4,8}, T(2)={1,2,8}, (t/g)T(2)={2,4,1}. Thus both channels at K fail iff every prime factor has Jacobi +1. If Type II alone fails but an inert factor occurs, every inert factor is 11 mod15 and all remaining factors of N=K/2 are 1 mod15 by the ordinary ratio test: one anomaly times a nontrivial square would leave 11. Such an r≡11 gives w=r, 4w≡−1, a Type I rescue. These exceptional patterns have N≡1 or 11 mod15, hence p≡8 or 13, impossible for p square mod5. For the mirror L=(15p+1)/4, which is even and satisfies L/2≡2 mod15, the same T(2) ratio test leaves **no** exceptional patterns; either all prime factors of L have Jacobi +1 or there is a mirror Type I witness a b|L, 15|a+b. The latter criterion follows by writing L=mab, δ=(a+b)/15 and using the denominators (p L, mδa, mδb).

General dyadic fact: let c≡7 mod8, ord_c(2)=h, s=v₂(K)≥1, K=2^s N. Although 2^s need not divide t, the same derivation modulo c allows t/2^s≡2^(−s−2). The two tests cover every ordinary divisor of N in −{2^j: −2s−2≤j≤s}, since the first covers [−s,s] and the second [−2s−2,−2]. Thus h≤3s+3 implies joint failure forces the entire ordinary divisor set of K to avoid the class of −1 in (Z/c)^*/⟨2⟩. In particular c=31,63 for all p≡1 mod8 reduce to a six-element quotient. This is a necessary condition only, not a coverage claim.

At c=39 for p≡1 mod120 prime, t=10 and H=⟨11⟩ cyclic of order 12. In projected exponents (write x=±11^j with the sign its Jacobi symbol), H\T has exponents B={±1,6}. Discard all prime factors ≡1 of N=K/10. Write A for an inert factor of exponent ±1 (residue 7 or 28), B₀ for inert exponent 6 (residue 14), R for a positive factor of exponent ±5 (residue 2 or 20). Besides the all-positive case, Type II fails **exactly** on these patterns:
* any number of B₀'s and at most one A;
* exactly two A's and no other retained factor;
* at least one B₀ and exactly one R, with no other retained factor.

Proof: if an inert factor is present, each inert exponent is in B. In the presence of A a positive exponent j must satisfy 1±j∈B, so j=0. In the presence of B₀ it must satisfy 6±j∈B, so j∈{0,±5}; two nonzero such produce 6+5+5 outside B by signing. Three A's produce 3 outside B, and two A's with B₀ produce 8 outside B. Conversely every signed product having an odd number of inert factors in the displayed patterns projects into B (a single A combines with an even number of B₀'s; with no A, only an odd number of B₀'s matters). For a Type I rescue, the exponents can be 0,1,2 per prime, so A² B₀, R² B₀ or A₁²A₂ with two matching A's leaves B. Conversely the all-positive case, a pure B₀ string, a single A or two opposite A's still fail. Since N≡p≡1 mod3, the pure B₀ string has even length; thus in any global counterexample, an inert factor at this shift forces **p≡1, 7 or 28 mod39**.

Checks: exhaustive divisor tests of K² against these classifications on p=8i+1 (c=15) and p=120i+1 (c=39), 1≤i≤15,000, omitting p not coprime to c, regardless of primality, agreed exactly (322 and 191 Type I-only cases respectively). The direct channels at 3,7,15 and the mirrors 3,7,15 now require that every prime of n+1,n+2,n+4,3n+1,7n+2,15n+4 is a residue modulo p in any hard counterexample, by reciprocity. Neither these shifts nor the six-element quotient case establishes coverage of arbitrary p.

## Marked-orbit transfer at arbitrary shifts (pointwise, 18:55 IST)

Here is an exact switching mechanism not limited to a fixed menu of small shifts. Let c≡3 mod4, 3≤c<p, K=(p+c)/4, G=(Z/c)^×, P the image of p in G/{±1}, S=Div(K) mod c. Assume Type II fails at K. Then S has no opposite pair and therefore maps injectively to G/{±1}. The additional Type I branch works iff two elements of S have ratio −p: indeed S·S=K(S/S) and 4K≡p, so −1/4∈S·S iff −1/p∈S/S, equivalently −p∈S/S by inversion. Any s,t|K with s≡−p t gives w=t (K/s) dividing K² and 4w≡−1.

**Orbit rule.** On each orbit of P acting on G/{±1}, mark the visited vertices (images of S). Lift one occupied vertex to its actual residue s∈S. If there is no Type I split either, each successive occupied neighbor in an unbroken run must lift to ps, then p²s, etc., because the other possible lift gives precisely a −p pair. If p^h=−1 with h=ord(P), every orbit therefore needs a vacant vertex. If p^h=1, an orbit with at most one vacancy has all its lifts in one coset of ⟨p⟩. In particular a visited orbit with ≤1 vacancy and both cosets represented forces a Type I rescue. These statements use no primality of c.

**High-occupancy classification.** Suppose P generates G/{±1}, of order h=φ(c)/2, and |S|≥h−1. Conditional on Type II failing, the two branches both fail **iff** one of:
1. ord_c(p)=h and all prime factors of K are in ⟨p⟩.
2. ord_c(p)=2h and, writing each prime r of K as p^(a_r) modulo c with |a_r|≤h, one has Σ v_r(K)|a_r| ≤ h−2.

Proof: case 1 is the orbit rule and conversely −1∉⟨p⟩, so neither −1 nor −p lies in S/S. Case 2 requires exactly one vacancy. In G the lifts S are then h−1 consecutive powers of p, i.e. an integer interval of exponents with width h−2. For every pair d,dr of divisors of K, the exponent difference in that interval has absolute value <h, so must equal the same least signed logarithm a_r, with no possible wrap. The lifted divisor exponents are therefore exactly the subset sums of the signed logarithms (plus a common offset); their width is Σ v_r(K)|a_r|. Conversely width ≤h−2 puts S/S strictly out of reach of exponents h and h±1, i.e. −1 and −p and its inverse. In case 2 the involution d↦K/d of S has no fixed point because K≡p/4 is not a square in G. Thus |S| is even; when h is odd one may actually assume |S|≥h−2 instead.

**A priori check without enumerating divisors.** If h is an odd prime, project the primes of K to C_h=G/{±1}; omit identity elements, group by inversion, and sort their multiplicities m₁≥m₂≥…. Then |S|≥min(h, 1+Σ i m_i) when Type II fails. Indeed orient each inversion class consistently (inverting a subset generator merely translates the full subset-product set). The j-th multiplicity layer has d_j distinct nonzero projected elements with no opposite pair in additive notation; Balandraud’s asymmetric subsums bound https://arxiv.org/abs/0907.3492 gives ≥min(h,1+d_j(d_j+1)/2) subset sums, and adding the layers by Cauchy–Davenport yields the displayed weight. Thus the exact alternatives already apply for Σ i m_i≥h−2 (or ≥h−3 in odd-h case 2), if P generates. This application is separate from the elementary orbit proof.

**Concrete first-use example.** p=47041=840·56+1 is prime by trial division through 216. The shifts c=3,7,11,15 all fail in both branches by enumeration of divisors of K². At c=19, K=11765=5·13·181, S={1,4,5,8,10,12,13,16}; no element has its negative in S. Here p≡16 mod19 has order 9=h, and the inert factors 13 and 181 are not in ⟨16⟩. There is only one vacancy, so Type I is forced. Take w=152945=K·13, 4w+1=611781=19·32199, yielding
   4/47041 = 1/11765 + 1/29128330 + 1/17812935029890.
A case-2 example is p=375481=840·447+1, c=19, K=93875=5³·751. Here S={1,3,5,6,10,11,12,15}, p≡3 has order 18, logs +4 and −7, and 3·4+7>7. The Type I witness w=2346875 gives (93875,1855172770,17414553171309250). Exact identities checked.

**Further sufficient test even at low occupancy.** Suppose p^h≡−1 mod c, ord_c(p)=2h. Take any collection of disjoint prime occurrences of K, or signed products of disjoint groups of occurrences, lying in ⟨p⟩. Let b_i be their nonzero absolute least logs sorted increasingly, B_j their partial sums. If b_j≤2B_{j−1}+3 up to B_j≥h−1, then one branch succeeds. Indeed signed subset sums start at 0 and at each step replicate by 0, ±b_j. Adding the p marker (±1 or 0) fills the entire integer interval [−B_j−1,B_j+1] inductively, hence the exponent h of −1 is attained by a signed quotient of divisors of pK. This can be tried for every c dividing p^h+1 without a primitive-root requirement, keeping only the factors in the indicated subgroup. The remaining gap is **forcing a useful orbit or generator system for every p**; no claim that a fixed set of shifts suffices.

Sanity audit for the orbit classification: all p=5,9,…,8997 and c=3,7,…,≤min(p−1,124) with gcd=1, P generating and Type II absent were checked via independent divisor enumeration. In the applicable high-occupancy cases the two alternatives gave respectively 775 fails/390 Type I rescues and 187 fails/74 Type I rescues, no mismatch. Composite p in this check are only algebraic residue tests.

## A closed primitive sextic defect cycle exists, even with mirror failures (19:08 IST)

The related external graph in https://github.com/chasebryan/centl/blob/main/research/erdos-straus/EXTERNAL-NR-FACTOR-CYCLE.md and its refinements FAB-INDEX6-COMBINED-DEFECT.md / ES-PRIMITIVE-SEXTIC-CHAIN.md suggested trying to exclude compatible primitive sextic defects around a closed cycle. **That proposed route, taken in isolation, is impossible.** I found an explicit shortest all-3-mod-4 cycle with full stabilizers of index six. No novelty claim, no claim that this settles the external project’s other conditions.

p=1582606330899521613121≡121 mod840 is prime. The shifts
    31 → 223 → 307 → 31
are each 7 mod12, each a nonresidue modulo p. In each K=(p+q)/4 the next prime r is the **unique** nonresidue factor relative to p, and it appears once. Modulo q all other factors of K are sixth powers and r has order six modulo the sixth-power subgroup H. The signed divisor ratio set R=Div(K)/Div(K) has stabilizer exactly H and |R|=(q−1)/2, yet misses all of −1, −p and −1/p. Thus both branches fail at all three vertices, the directed transitions have no alternate nonresidue successor, and the mirror L=(pq+1)/4 also fails its Div(L)/Div(L) target −1 at each vertex. The same p fails both direct branches at c=3 but is solved already at c=7 using d=37579|((p+7)/4)². Therefore this is a barrier to a universal argument based only on cycle incompatibility, **not a counterexample to ES**.

Construction: scan triples (a,q,b) cyclically such that b mod q has sextic order six and −a/(4b) is a sixth power mod q. Prescribe U=(8,328,32623) and require p+q=4b U_i w_i. Choose U_i as products of primes whose residues are sixth powers, sufficient that the ratio set of U_i times the three signed powers of −a/(4b U_i) covers H. Then as soon as w_i is prime it is a sixth-power residue forced by the other congruences. CRT gives p=4582918858198081+9537882382603680 j; j=165928 makes p and the three w_i prime. No simultaneous-primes conjecture is used.

Standalone exact Python 3.8+ certificate (run with assertions; no external package). Lucas primality tests with complete n−1 factorizations, trial division at leaves; explicit modular sets also compute the *full* stabilizer rather than inferring it from local classes. Verified output (q,r,|H|,|R|,|Div(L)/Div(L)|)=(31,223,5,15,15),(223,307,37,111,55),(307,31,51,153,69). 56 distinct primality nodes checked.

```python
from math import prod,gcd,isqrt
from functools import lru_cache
p=1582606330899521613121
C={
1018680679591:(7,[2,3,5,7,19,23,593,18719]),
p:(11,[2]*6+[3]*3+[5,179813,1018680679591]),
83626618781003:(5,[2,11,6163,616779157]),
221777793007219957:(5,[2,2,3,13,17,83626618781003]),
3929168812315091:(2,[2,5,577,2715421,250777]),
232872408917:(2,[2,2,7,223,37295389]),
13972344535021:(2,[2,2,3,5,232872408917]),
391225646980589:(2,[2,2,7,13972344535021]),
89398099504303:(3,[2,3,103,359,5471,73651]),
12183423923099449:(7,[2,2,2,3,3,101,73679,22739021]),
71491344497:(3,[2,2,2,2,11,13,31246217]),
3145619157869:(2,[2,2,11,71491344497]),
1002617078950549203767:(5,[2,23,6929009,3145619157869]),
332713353431:(7,[2,5,191,6521,26713]),
1066895940206223013:(2,[2,2,3,353,757,332713353431])}
@lru_cache(None)
def prime(n):
    if n<10**10:
        assert n>=2 and all(n%d for d in range(2,isqrt(n)+1))
        return
    b,F=C[n]; assert prod(F)==n-1 and pow(b,n-1,n)==1
    for r in set(F):
        prime(r)
        assert gcd(pow(b,(n-1)//r,n)-1,n)==1
def box(q,F):
    S={1}
    for x in F:
        prime(x)
        S={s*pow(x,j,q)%q for s in S for j in (-1,0,1)}
    return S
prime(p); assert p%840==121
V=(31,223,307)
K=[[2,2,2,223,221777793007219957],[2,2,2,41,307,3929168812315091],
   [17,19,31,101,391225646980589]]
L=[[2,2,2,7,17977,12183423923099449],[2,2,2,11,1002617078950549203767],
   [17,37,181,1066895940206223013]]
for i,q in enumerate(V):
    prime(q)
    r=V[(i+1)%3]
    assert q%12==7 and pow(q,(p-1)//2,p)==p-1
    assert 4*prod(K[i])==p+q and 4*prod(L[i])==q*p+1
    S=box(q,K[i]); U=box(q,L[i]); H={pow(x,6,q) for x in range(1,q)}
    T={x for x in range(1,q) if {x*y%q for y in S}==S}
    assert T==H and len(T)*6==q-1 and len(S)*2==q-1
    assert S.isdisjoint({q-1,-p%q,-pow(p,-1,q)%q}) and q-1 not in U
    assert [x for x in K[i] if x%q not in H]==[r]
    assert [x for x in K[i] if pow(x,(p-1)//2,p)==p-1]==[r]
    assert {pow(r,k,q) for k in range(1,6)}.isdisjoint(H)
    print(q,r,len(T),len(S),len(U))
E=[19,109,2137,89398099504303]
assert 4*prod(E)==p+3 and box(3,E)=={1}
x=(p+7)//4; d=37579
assert x*x%d==0 and (x+d)%7==0
y=p*((x+d)//7);z=p*((x+x*x//d)//7)
assert 4*x*y*z==p*(x*y+x*z+y*z)
print(x,y,z,prime.cache_info())
```

## Escape from closed primitive components: a pointwise rerouting theorem (19:24 IST)

A positive move after the closed-cycle obstruction: at an external nonresidue vertex q≡3 mod4, enlarge the allowed shift from q to tq, where t≡1 mod4 and (t/p)=+1. Then K_t=(p+tq)/4 has (K_t/p)=−1, so some prime factor r is an external nonresidue. Keep tq<p/3, so r<p. This is an **explicit expansion of the graph**, not a claim about the old one-edge rule.

*Elementary triangle escape.* For any all-3-mod-4 directed triangle q→r→s→q of external nonresidue primes, take t=9 provided 9q<p/3. No member of the triangle divides K_9. The vertex q cannot divide it, r cannot divide both p+q and p+9q, and if s divided p+9q we would have (q/s)=+1 since p is a nonresidue mod s. But q|p+s gives (s/q)=+1 too, impossible by reciprocity. Thus a nonresidue factor of K_9 is forced outside the triangle. For the certified example q=31 the change **also solves ES** in both channels at c=279. The new K=395651582724880403350 factors as 2·5²·11·13·55335885695787469. Check d=35750|K² and 279|K+d for Type II, w=196625|K² and 279|4w+1 for Type I. That the actual splits work at this new shift is example-specific. The guaranteed part for all triangles is escape, not a split.

More generally, consider a component C of m all-3-mod-4 external nonresidue prime vertices, each >m; suppose (m+1)² max C < p/3. Give the complete graph the tournament orientation q→r when (r/q)=−1. A square multiplier t=b² only has an in-component r|K_t if the orientation is q→r, by quadratic reciprocity. Select a q of outdegree ≤(m−1)/2. The odd b=1,3,…,2⌈m/2⌉−1 give ⌈m/2⌉ distinct square residues modulo every r∈C (the b are odd ≤m<r, so no two sum to r). Each possible successor r accounts for at most one b. Thus at least one such b forces escape outside C.

*Pointwise expansion for arbitrary sizes, using a standard sieve.* Fix 0<ε<1/24. For **every** sufficiently large hard prime p and every external nonresidue q with full primitive index-six defect, there exist ≫ε p^(3/8−ε)/log p distinct successor primes r≥p^(3/8−ε) reached via such tq. None has any bounded-index signed-box stabilizer at its ordinary subsequent shift. In this construction each selected K_t has exactly one large nonresidue prime occurrence; its signed divisor box already contains both targets modulo q itself, erasing the original defect. There is no average over p in this assertion.

Proof: the original box at q has at least its stabilizer's size (q−1)/6 and at most τ(((p+q)/4)²)=p^o(1), hence q=p^o(1) uniformly by the elementary divisor bound. Put a=least positive residue of −p modulo q, M=(a(q−1))²=p^o(1). Take K_t=MN with p/(4M)<N<p/(3M), 4MN≡p+q mod q². This gives t=(4MN−p)/q≡1 mod q and t≡1 mod4; q−1 and a divide K_t, realizing respectively −1 and −p modulo q. The congruence fixes one invertible residue N mod q².

Sieve the N in this progression with (N/p)=−1. Let X=p/(24M q²), D=p^(3/4−ε), z=p^(3/8−ε). For squarefree d≤D coprime to q, the count with d|N is X/d+O(1+(X/d)p^−η) for some η=η(ε)>0: the unweighted count is 2X/d+O(1), and the character sum is over an arithmetic progression of length 2X/d+O(1)≥p^(1/4+ε/2), reducing to a shifted character sum by extracting the invertible step. Burgess gives the asserted power saving (choose a fixed integer k>1/(2ε) in the standard N^(1−1/k) p^((k+1)/(4k²)+o(1)) bound, taking some slack). The summed error O(D+X p^−η log p) is o(X/log p). Drop q from the sieving primes; it never divides N. The dimension-one lower linear sieve gives ≫ε X/log p surviving N with all prime factors ≥z, since s=log D/log z>2 is fixed, f(s)>0 and the main Euler product is comparable to 1/log p (uniform Mertens). References for analytic inputs: Burgess Thm 1 in https://people.kth.se/~kurlberg/expsum/burgess.pdf ; Rosser–Iwaniec inequality in Lemma 2 of https://users.utu.fi/ksmato/wp-content/uploads/sites/1432/2025/04/Goldbach_k2pl2p1.pdf and positivity for s>2, https://arxiv.org/pdf/1705.09133 p.4.

Since z³>p>N, a survivor has at most two prime factors with multiplicity, exactly one a nonresidue r. All factors of M are small, but **M may contain nonresidue primes with even multiplicity**; the uniqueness assertion concerns N and the large nonresidue in K_t, not necessarily all nonresidue occurrences in K_t. Each fixed r supplies at most 2X/r+1 such N, so there are ≫ε z/log p distinct r. For each, at the usual shift c'=r or 3r (as needed for c'≡3 mod4), the stabilizer index of the signed divisor box is ≥φ(c')/τ(((p+c')/4)²)≥p^(3/8−ε−o(1)). Thus this escapes every fixed-index component at once. If literal uniqueness of the nonresidue occurrence in all of K_t is wanted, take M=1 instead, sacrificing the two supplied target markers. The quoted effective statement should be read with these distinct options.

**Open gap:** the markers solve the ratio conditions modulo q, not modulo the extra multiplier t. Escaping to a high-index pivot or breaking the former three-cycle does not by itself force a full witness at any shift. Need a simultaneous t-absorption mechanism or an outside-shift bootstrap.

## Exact transposition of a failed shift’s own factors (19:37 IST)

This is a different constructive escape: keep the factors already known at a failed shift, change the shift, and force a true split (not just an edge). This recasts the usual polynomial templates A1/B1; the extra point is an exact finite procedure and an edge-size restriction at a defective pivot. No novelty claim.

Fix a prime p≡1 mod4 and 3≤q<p, q≡3 mod4, with both branches failed at K=(p+q)/4. A **shared marker** at another shift c≡3 mod4, X=(p+c)/4, means:
* Type II: A B divides both K and X and c|A+B;
* Type I: w divides both K² and X² and c|4w+1. Write w=m a², m squarefree, D=m a, so D|K and D|X.

Every such Type II marker has χ_p(A B)=−1. Indeed, c coprime to X forces A and B coprime to c, so (AB/c)=(−A²/c)=−1. Reciprocity gives χ_p(A B)=(AB/c) since p≡−c mod4AB, including the factor at 2. Similarly χ_p(m)=(m/c)=−1 from 4m a²≡−1 mod c. For Type I, c cannot be divisible by p: the marker gives (m/p)=−1 by reciprocity using m|K, c≡q mod4m, while p|c would force +1. Thus no nonunit issue, including when c>p.

**Downward moves c<q:** test D|K with 4D<q. The least positive remainder c=q mod 4D is the only candidate for Type II with AB=D since c≤A+B≤D+1. For Type I test every c=q−4jD>0, j≥1, and a|D with D/a squarefree, c|4Da+1. All such tests are exact. Upward Type II moves c>q are impossible for a shared marker: c≡q mod4D and c≤D+1.

**Upward Type I moves c>q:** these exist exactly when there are positive m,j,k with m squarefree and
    g=q−4mjk>0,   g|4m k²+1,   f=(4m k²+1)/g,
    a=k+j f,     D=ma | K.
Take c=q+4jD and w=m a², then c f=4w+1 and X=K+jD, giving an actual Type I split. Conversely any such move gives j=(c−q)/(4D), f=(4w+1)/c and q f=1+4m a(a−j f). Thus k=a−j f≥1, and (q−4mjk)f=4m k²+1. This proves equivalence. In particular only 4mjk≤q−3 need be tested. Also D=m(q k+j)/g≤(q−3)(q+1)/12. This bound and the downward test isolate all shared-marker moves in a list depending on q and divisibility of K by bounded-size integers.

**Consequence for a primitive sextic edge q→r** (q prime, q≡7 mod12). The inert marker forces r|AB or r|m. Every move thus requires q≥4r+3. In an upward Type I move K/D consists only of sixth powers modulo q. Since q f=4Dk+1 one has K/D≡−pk mod q, so k must be a square but **not a cube** modulo q: −p has order three modulo sixth powers, and −pk is a sixth power. Here k≠1,3, since (3/q)=−1. Neither can k=2: if q≡3 mod8 then 2 is not a square, and if q≡7 mod8 then 2|K is a sixth power. Thus k≥4 and q≥16r+3 for upward moves. In particular a minimal vertex of any such closed component cannot escape by recycling its own old markers. Only downward-pointing edges with a sufficiently large numerical drop can use this mechanism.

**Constructive nonempty case.** p=129389287112624984761≡1 mod840, q=5443. The prime factorization is
    K=13·31·53·73·79·97·131·139·157·947.
Modulo q the unique exceptional factor is r=31 with order six in the quotient, the remaining prime factors have signed products covering all 907 sixth powers, and the ratio box has 2721 elements and full stabilizer those sixth powers. −1,−p,−1/p all miss. Also the mirror L_q has no ratio −1. No downward shared-marker shift works. But m=31, k=6, j=7 give g=235, f=19, a=139, D=4309|K. Thus c=126095, w=598951 and X=K+7D. In fact **every prime in this single class p≡−5443 mod17236** admits this Type I split, by the same divisibility. The triple for the displayed prime is
    (32347321778156277714, 33192423584186461762301576242412610, 79522541192688184338093912852251696825015).
Primality certificate: Lucas bases 22 for p with p−1=2³·3²·5·7·43·1194068725660991, and 11 for the latter with predecessor 2·5·19·107·491·119621833. Verify base^(n−1)≡1 and gcd(base^((n−1)/ℓ)−1,n)=1 for each prime ℓ|n−1; all leaves by trial division. Modular ratio sets by the standalone code above. Independent enumeration of all divisors w|K², then c|4w+1 with w|((p+c)/4)², across 2513 pairs of p<2000, q<min(151,p) primes of the required parities agreed with the upward classifier on all 228 upward tuples.

There is no shared-marker escape anywhere in the certified 31→223→307→31 triangle: the first two edges increase; 307→31 violates the upward bound, and D<307/4 containing 31 at K_307 must be D=31, with c=183 or 59, neither giving a valid shared marker. This makes the use of fresh factors at c=279 substantive, not optional within this class of transfers.

## Forced exits on *increasing* primitive edges; exact 840-support classification (Dec15 19:56 IST)

The shared-marker theorem above says no increasing edge recycles its own markers. There is still a real, elementary exit via the **next** prime as a congruence modulus. I found a closed full-defect triangle where it forces a true split even though all six direct channels, all three mirror checks and c=3,7 are blocked. The point is the exact edge criterion below, not the size of the example. No claim of novelty.

**Setup.** p is prime in a unit square class mod840, q<r consecutive full primitive sextic vertices as above (both 7 mod12), q>70. Write G=gcd((p+q)/4,70); then p≡−q mod 4Gr. The support Gr uses only the observed edge r|(p+q)/4 and the factors forced by the 840 residue (3 never divides this K). Suffix “supported” means a **single one** of the seven standard congruences in [Elsholtz–Tao, Prop. 1.9](https://arxiv.org/pdf/1107.1010) with its displayed modulus dividing 4Gr, taking the product for its two coprime component moduli. It does not mean arbitrary refinements or finite covers.

**Theorem.** Such a supported escape exists iff at least one of the two following tests succeeds; each success constructs a split.

1. **B2.** For d|G with d=1 or 5, put F=rd. Find a,u,m≥1 with F=4mau−1 and F|q a−u. Then N=(a p+u)/F is integral, and the denominators are
       (p m a u, m u N, p m a N).
   This is the ordinary normalized Type II criterion. Equivalently generate precisely the possible rising F by positive m,j,a and H≡3 mod4, with
       u=j+aH,   q=4mju+H,   F=4mau−1.
   This generator uses q alone, then one tests the edge/divisibility.
2. **A4.** For A B|G and h≡1 mod4, 1≤hA<B, let ℓ=qB−h A r. Require ℓ>0 and 4Bℓ|q+h. Set e=(A r+B)/ℓ, M=(p e+1)/(4ABr). The denominators are
       (p M A B r, M ℓ A r, M ℓ B).
   In particular the dyadic choice A=1, B=2 needs only q≡7 mod8, ℓ=2q−r>0 and 8ℓ|q+1. This can work even where the direct test B2 fails: q=16111, r=32203, ℓ=19, e=1695. For **every** p≡1 mod840 with r|p+q it gives a split. Here G=2, and exhaustive divisors of (r+1)/4 find no B2. This illustrates the congruence, not the existence of a prime forming a particular full cycle.

**Proof.** Write E modulo 6 for exponents in the quotient of units mod q by sixth powers, with E(r)=1. Then E(−1)=3, E of every divisor of G is zero, and E(2) is 0,3 or 5: if q≡7 mod8 then 2|K_q, else 2 is nonsquare and E(2)=1 would make −p a sixth power. In particular no integer 1,2,3 has exponent 2 or 4, since (3/q)=−1.

Every supported modulus must contain r: otherwise p is a unit square modulo that modulus, excluded by the elementary square obstruction for these seven forms (proof in the first notebook, “Check square exclusion”). Evaluate their congruences at −q.
* A1 is a shared-marker test at f≡q mod4ad, f|4a²d+1, ad|Gr. The marker a²d is inert, forcing r|d. Thus downward or upward would force q≥4r+3 by the preceding lemma; equality f=q contradicts direct failure. B1 has e≡q mod4ab, e|a+b with r|ab; e≤ab+1 forces e=q, again direct failure.
* For A2, A3 or B3 use f for the odd variable, t for the remaining product, so ft|Gr and f≡q mod4t. If r|t then f≤70<q<4t, impossible. Thus f=r d with d=1 or 5 (odd divisor of 70 congruent to 1 mod4). A3 has q²≡−4c²D mod f, t=cD. Thus (D/f)=−1, contradicting (D/f)=(D/p)=+1 from p≡−f mod4D and D|G. B3 requires q−f=4t(a+j f) for some integer j and a|t; since a<q<f, any negative right side has magnitude ≥4(f−a)>f−q.
* In A2 we need f|q a−c and ac=t|G/d. If f=r, then ac divides both K_q and K_r, as r≡q mod4ac. All prime divisors of ac are residues modulo p, hence sixth powers modulo r by primitivity of r. This contradicts q≡c/a mod r, since q≡−p modulo r is a noncube. If f=5r, then a,c≤14, so w=(q a−c)/f is a positive integer <14/5, but E(w)=E(−c)−E(f)=2, impossible.
* B2 remains exactly the first test by writing the odd modulus as F=4mau−1. Put j=(qa−u)/F. Since u<F, j≥0; j=0 would give F≡−1 mod q, contradicting E(F)=1. Because F>q, a>j, and (q−4mju)a=u−j. The right side is >−a, and cannot be zero, so H=q−4mju>0 as claimed.
* A4 has a=rA, b=B, e|a+b, q e≡1 mod4ab. Put k=(qe−1)/(4ab), ℓ=(a+b)/e, h=4k Bℓ−q. Then h A r=qB−ℓ. If h≤0 then ℓ≥qB, contradicting h≤0. Hence h>0, hA<B. Conversely k=(q+h)/(4Bℓ) integral and hA<B imply ℓ<q, so q(A r+B)=ℓ(4k A B r+1) makes e an integer and q e−1=4k A B r; M is integral as required.

**Barrier.** Every supported success forces 48 r < q². In B2, r=F/d < q²/(4 m j² d H). If d=5 the denominator is ≥60. If d=1 and m j² H<12, then j=1; reducing q a−u=r and r+1=4mau modulo 3 forces a≡2, u≡m≡1. Then H≡0 mod3, H≡3 mod4, so H=3, m=1. But r=(2a+1)(6a−1), not prime. In A4, E(k)=2−2E(2) is 2 or 4, so k≥4. When h=1, E(ℓ)=4 gives ℓ≥4; otherwise h≥5. Thus r<q(q+h)/(4kℓ h), bounded by q(q+1)/64 or q(q+5)/80 respectively. This excludes only the named support, not other exits.

Independent direct enumeration of the seven congruences versus these two tests found identical family sets on 751 locally admissible instances (70<q<2000, q<r<4000; all G from hard residues, requiring q,r prime 7 mod12, 2 sixth where 7 mod8, r nonsquare/noncube and 4r noncube mod q, q noncube mod r, all factors of G sixth mod q). Three supported escapes in that list: two B2 and one A4.

**Certified actual closed triangle escape.** p=197304309156892483346988586921≡361 mod840; full primitive cycle 523→727→223→523. Every corresponding direct and mirror check as defined above fails. Both direct branches at c=3,7 fail too. Yet q=523, r=727 gives m=1, j=5, a=7, H=3, u=26 in B2. This escape is forced by **the edge alone for every such p**: 7·523−26=5·727, 4·7·26−1=727. With N=(7p+26)/727 the split is (182p,26N,7pN). This prime also has an unrelated c=11 solution, d=117; the point is an internal-edge exit for an actual closed component, not resisting all other shifts. The previous 31→223→307 triangle has no such B2 or A4 on its increasing edges; hence the remaining, genuinely open step is forcing a move universally. Standalone certificate checked (76 distinct primality nodes):
```python
from math import prod,gcd,isqrt
from functools import lru_cache
p=197304309156892483346988586921
V=(523,727,223)
K=[[727,11,11,41,53,258045964456806436271],[223,2,2,2,2,2,23,23,13066704377395564235323],[523,2,17,227,12219969332256278768449]]
L=[[7,19,11437,16959557078144139879482801],[2,2,3187073,68299053439,41185496199409],[2,113,933613,52132207190512082935667]]
L3=[7,7046582469889017262392449533]
L7=[2,2,966214661870077,12762711857879]
C={198493207163: (2, {2: 1, 1889: 1, 52539229: 1}), 15812762855433233: (3, {2: 4, 13: 1, 383: 1, 198493207163: 1}), 71062556272316949103: (3, {2: 1, 3: 1, 7: 1, 107: 1, 15812762855433233: 1}), 197304309156892483346988586921: (39, {2: 3, 3: 1, 5: 1, 43: 1, 538079: 1, 71062556272316949103: 1}), 258045964456806436271: (7, {2: 1, 5: 1, 17: 1, 31: 1, 1367: 1, 2267: 1, 9767: 1, 1617727: 1}), 97122917131187: (2, {2: 1, 41: 1, 241: 1, 4914629953: 1}), 776983337049497: (3, {2: 3, 97122917131187: 1}), 13066704377395564235323: (2, {2: 1, 3: 1, 2802871: 1, 776983337049497: 1}), 12219969332256278768449: (17, {2: 6, 3: 1, 7: 1, 13: 1, 191: 1, 271: 1, 9029: 1, 38677: 1, 38693: 1}), 16959557078144139879482801: (6, {2: 4, 5: 2, 30529: 1, 247190429: 1, 5618369327: 1}), 68299053439: (6, {2: 1, 3: 1, 7: 1, 11: 1, 147833449: 1}), 41185496199409: (19, {2: 4, 3: 1, 11: 2, 17: 2, 2503: 1, 9803: 1}), 1833920441775371: (2, {2: 1, 5: 1, 13: 1, 17: 1, 41: 1, 113: 1, 179112509: 1}), 52132207190512082935667: (2, {2: 1, 709: 1, 20047: 1, 1833920441775371: 1}), 12824944309: (14, {2: 2, 3: 2, 11: 1, 32386223: 1}), 805507826919183500502109: (2, {2: 2, 3: 1, 170207: 1, 30750743: 1, 12824944309: 1}), 7046582469889017262392449533: (5, {2: 2, 3: 7, 805507826919183500502109: 1}), 80517888489173: (2, {2: 2, 17: 1, 37: 1, 20023: 1, 1598279: 1}), 966214661870077: (5, {2: 2, 3: 1, 80517888489173: 1}), 12762711857879: (7, {2: 1, 73: 1, 691: 1, 126506273: 1})}
@lru_cache(None)
def prime(n):
    if n<10**10:
        assert n>=2 and all(n%d for d in range(2,isqrt(n)+1))
        return
    b,F=C[n]; assert prod(r**z for r,z in F.items())==n-1 and pow(b,n-1,n)==1
    for r in set(F):
        prime(r)
        assert gcd(pow(b,(n-1)//r,n)-1,n)==1
def box(q,F):
    S={1}
    for x in F:
        prime(x)
        S={s*pow(x,j,q)%q for s in S for j in (-1,0,1)}
    return S
prime(p); assert p%840==361
for i,q in enumerate(V):
    prime(q)
    r=V[(i+1)%3]
    assert q%12==7 and pow(q,(p-1)//2,p)==p-1
    assert 4*prod(K[i])==p+q and 4*prod(L[i])==q*p+1
    S=box(q,K[i]); U=box(q,L[i]); H={pow(x,6,q) for x in range(1,q)}
    T={x for x in range(1,q) if {x*y%q for y in S}==S}
    assert T==H and len(T)*6==q-1 and len(S)*2==q-1
    assert S.isdisjoint({q-1,-p%q,-pow(p,-1,q)%q}) and q-1 not in U
    assert [x for x in K[i] if x%q not in H]==[r]
    assert [x for x in K[i] if pow(x,(p-1)//2,p)==p-1]==[r]
    assert {pow(r,k,q) for k in range(1,6)}.isdisjoint(H)
    print(q,len(T),len(S),len(U))
for c,F in [(3,L3),(7,L7)]:
    S=box(c,F)
    assert 4*prod(F)==p+c and S.isdisjoint({c-1,-p%c,-pow(p,-1,c)%c})
assert (7*p+26)%727==0
n=(7*p+26)//727
x,y,z=182*p,26*n,7*n*p
assert 4*x*y*z==p*(x*y+x*z+y*z)
print((x,y,z),prime.cache_info())
```


## Pointwise paired-direction reduction, half the least-nonresidue exponent (Dec15 20:22 IST; candidate, needs referee)

Return to an arbitrary large prime p≡1 mod24, not a special cycle. The following is a *relaxation*, not an ES theorem. There are no probabilistic hypotheses on p. Write β=1/(4√e)=0.151632… . For any fixed small ε>0 and all sufficiently large such p there is a positive reciprocal mass (sum 1/r bounded below in terms of ε) of primes p^δ<r≤p^(β+ε) with (r/p)=−1, for some δ>0, with the following property. Put D=r if r≡3 mod4, D=3r otherwise. There are ≫p^η distinct positive coprime pairs a,b, for some η=η(ε)>0, with
    a,b ≤ p^(β/2+ε),     D | a p+b,      D≡−1 mod4,      (D/p)=−1.
Moreover all prime factors of a,b and N=(ap+b)/(4D) exceed p^η. This reaches the paired directions (a,b) at maximum coordinate exponent 1/(8√e)+ε≈.07582+ε, rather than just applying the least-nonresidue bound to one coordinate.

**What it gives and what it does not.** Put v=(ap+b)/D=4N. Two complementary rational triples are
    (p(D+1)/4, (D+1)v/(4a), p(D+1)v/(4b)),
    ((p+D)/4, (p+D)v/(4a), p(p+D)v/(4b)).
Each gives 4/p exactly. The Type II triple is integral iff ab|(D+1)/4 and the Type I triple iff ab|(p+D)/4, by gcd(a,b)=1 and p>b. These are the B2/A2 conditions. The lemma supplies many placements with the forced nonresidue sign and the correct 4-adic placements; each is locally integral at *all* primes up to p^η. Only a bounded number (at most (β+2ε)/η) of larger prime factors remain to be absorbed in either divisibility test. **This last step is open and is the hard one.** In particular the many near-placements do not give a lower bound for ES solution counts. For any fixed D only τ((D+1)/4)²+τ((p+D)/4)²=p^o(1) candidate pairs could be exact hits, so the constructed set can overwhelmingly consist of misses.

**Proof of the prime supply.** Set X=p^(1/4+ε/4), Y=p^(β+ε), with e.g. 0<ε<.01. Then Δ=1/2−log(log X/log Y)>0. Fix tiny constants ρ≪Δ then δ≪ρ,ε,Δ. Let z=p^δ, V=∏_{ℓ≤z}(1−1/ℓ), ℓ prime. The dimension-one fundamental lemma and Burgess give
    #{n≤X: (n/p)=−1, P⁻(n)>z} ≥ (1/2−Δ/10) X V.
Indeed for squarefree d≤p^(ε/8) supported on the sieving primes the corresponding multiples count before sifting is X/(2d)+O(1+(X/d)p^−c) for a fixed c>0 by Burgess since X/d≥p^(1/4+ε/8). The summed errors are o(XV). Use δ small enough for the sieve relative errors to be below Δ/20. Likewise for all W≥X^ρ the sifted count S(W,z)≤(1+Δ/20) WV by an upper sieve of level X^(ρ/2). References: Burgess Thm.1 https://people.kth.se/~kurlberg/expsum/burgess.pdf ; dimension-κ fundamental lemma with bounded weights in Lemma 6.1 https://arxiv.org/pdf/1602.03140 p.31. The classical many-small-nonresidue result of Pollack https://arxiv.org/pdf/1508.05035 motivates the argument; no novelty claim.

The rough n with a prime factor Y<ℓ≤X^(1−ρ) are at most ∑ S(X/ℓ,z)≤(1+Δ/20)X V(1/2−Δ+o(1)) by Mertens. Those with a prime factor >X^(1−ρ) are bounded by summing π(X/m) over z-rough m≤X^ρ, at most
    O(X/log X) ∏_{z<ℓ≤X^ρ} (1−1/ℓ)^−1 = O(ρ) X V,
by the elementary prime upper bound and Mertens. Take ρ sufficiently small. There remain ≫Δ X V rough nonsquares in the Legendre sense with all primes ≤Y. Each has a nonresidue prime r∈(z,Y]; its multiples contribute ≤S(X/r,z)≤(1+Δ/20) XV/r. This gives the required positive reciprocal mass.

**Most of those primes have a round lattice.** For dyadic R<r≤2R remove primes for which Λ_r={(a,b): a p+b≡0 mod r} has a nonzero vector of length <√R/log p. There are O(R/log²p) such vectors; each up+b on this range of coefficients is nonzero and has O_δ(1) prime divisors >z. Summing the discarded reciprocal masses over O(log p) blocks gives o(1). On the remaining primes there is a basis of Euclidean lengths ≪√r log p. Indeed a shortest vector has length λ≪√r by pigeonhole, is primitive in the lattice, and can be extended to a basis whose second element has perpendicular length r/λ and parallel component ≤λ/2. In this paragraph the dummy first coordinate u of a short vector is unrelated to the final pair.

**Pairs, including roughness.** Choose τ<min(δ/4,ε/4), T=⌊p^τ⌋ and H=C T√r log p, fixed sufficiently large C. Take the coset of 72Λ_r imposing a≡1, b≡3 mod8, and a≡1 mod9, b≡1 mod9 if D=r, b≡3−p mod9 if D=3r. It is nonempty by CRT. Then a,b,N are coprime to 6, since ap+b≡4 mod8 and its 3-adic valuation is 0 or 1 as specified. Translate one coset point within O(√r log p) of (H/2,H/2) by 72 times the two basis vectors with coefficients in [1,T]. All T² points have positive coordinates ≤H<min(r,p^(β/2+ε)) for large p.

For primes 5≤ℓ≤z'=p^η, η>0 small compared with τ, the coefficient-to-point map is invertible mod ℓ; the excluded set ℓ|abN is the union of three distinct lines a=0, b=0, ap+b=0 of size 3ℓ−2. By CRT for squarefree d the remainder in this box is O(3^ω(d)(T+d)), upon counting residues separately. The sum for d≤√T is O(T^(3/2+o(1))). The dimension-three lower fundamental lemma therefore retains ≫T²/(log p)³ points with no such factors. Finally a common prime ℓ>z' of a,b differs from r since H<r. In the original Λ_r basis both point coordinates are O(T log² p) (inverse matrix size O(log p/√r)); hence ℓ≤O(T log²p), and it imposes one residue pair on the coefficient square. The total loss is O(T²/z'+T log²p), negligible. Decreasing η if necessary gives the claimed count. No ES implication is asserted beyond the exact remaining divisor test.

## The **original** 31→223→307→31 component can itself force a fresh, mixed escape (20:26 IST)

This strengthens the earlier result: no single failed K in this component can share a marker with a successful shift, and the bare three primes plus 840 do not meet the edge tests, but using **two different old K's plus the fixed 840 class** produces a genuine split throughout the original construction, not just at its prime seed.

General rule. Let c=q−4jr=s−4kz be positive with r|K_q and z|K_s, and take positive d,e such that gcd(r,z)=1, gcd(de,rz)=1, de|K_c. Then r z|K_c. If r d+z e=L c, put m=K_c/(r z d e). The denominators
    (K_c, p m L r d, p m L z e)
solve exactly. Where j,k>0 a convenient simultaneous search identity is c=(d k q+e j s)/(4Ljk+d k+e j). One may use negative k or j as long as the direct equalities and divisibilities hold.

In the original triangle take q=307, r=31, j=2, s=223, z=41, k=1. Then c=307−8·31=223−4·41=59. Use d=1,e=5,L=4. Since p≡121 mod840, 5|K₅₉; 31+5·41=236=4·59. All values p=4582918858198081+9537882382603680 n from the construction satisfy p≡−59 mod25420. With m=(p+59)/25420 this gives the fully explicit formula
    (6355m,124pm,820pm).
At the certified prime, m=62258313568037829; exact residual zero.

I checked all seven displayed supports on the original *prescribed* modulus W=9537882382603680=lcm(840,32·223,32·41·307,4·17·19·31·101). Up to swapping the first two parameters the only hit is this B1 with (31,205,59); deleting 41 leaves no hit. Each single prescribed support combined separately with 840 also gives none. The factors beyond the three bare edges are part of the original forced CRT construction; **41 need not occur in all possible realizations of that triangle**. Thus this does not prove that every closed component forces a split.

Independent reproducible enumeration using positive divisors:
* For B2 loop over odd F≡3 mod4 dividing W, a|((F+1)/4); check whether the least positive u≡−pa mod F has au|((F+1)/4).
* For each t|W/4 set g=4t, v=−p mod g, w=−1/p mod g as least positives. For a|t put b=t/a. B1/A4 test v|a+b or w|a+b, respectively; these are the only possible markers since a+b≤t+1. A1 tests v or w dividing 4ta+1: one of a complementary divisor pair must be <g, and the two residues are v,w. Finally loop f|W/g with f≡v mod g and test ap+b≡0 mod f (A2), p²+4ta≡0 mod f (A3), or p+f+4at≡0 mod gf (B3).

Next checkpoint: 2026-12-15-persistent-inverse.md (unified least-residue transform and continuants).
