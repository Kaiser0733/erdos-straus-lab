> Working research. Individual sections may be unrefereed, conditional, or superseded; see ../../PROGRESS.md for the verified results and gaps. No priority claim.

# Dec 16, 00:34 IST. Inverse selector at a genuine rational direction: exactly seven universal slopes (candidate)
Continuation of 2026-12-15-persistent-square.md, especially the two constructive changes of destination. This is a candidate pointwise theorem with an elementary Pell exceptional-set proof and a small finite arithmetic check. No novelty or all-ES claim. Compare the standard Elsholtz–Tao parametrizations https://arxiv.org/pdf/1107.1010, §§1–2. The conclusions concern a specified single rational-direction input; they do not forbid using a different direction or a product of supplied prime factors.

**Setup and result.** Let v,w be coprime positive integers. An odd prime q coprime to vw is compatible if (−vw/q)=−1 (Legendre symbol). This includes precisely the inert prime factors q⊥vw of p w+v when p is a hard prime ≡1 mod24 and (q/p)=−1: more precisely, for q | p w+v we have (q/p)=(−vw/q). The order v,w may be reversed. A letter at q is the residue −a/b mod q from a normalized solution
  I:  4mab−1=qg,  g s=a+b;     (m s a,m s b,q m a b);
  II: 4mab−g=q,   g s=a+b;     (m a b,q m s a,q m s b),
with positive parameters, gcd(a,b)=1 and the unscaled denominators prime to q. These are all solutions at an odd prime (standard grouping by the gcd of the two same-type denominators). Both orders of a,b count. A compatible q supplies the desired letter if a w≡b v mod q, i.e. −a/b=−v/w. The prior transposition needs this match plus its further cofactor condition to deliver p.

1. Every compatible q supplies the desired letter if and only if, up to reversal,
                 (v,w)=(1,h),  h∈{1,2,3,4,7,8,15}.
   Type II alone has exactly the same universal directions except 8. In any other direction there is a fixed reduced progression of compatible primes q in which all but O_{v,w,ε}(X^(1/2+ε)) primes q≤X lack that letter in BOTH channels. The exception bound actually applies to the auxiliary integer indices in the normalized equations as used below.
2. For every p≡1 mod24 prime, if any of p+h or h p+1 for those seven h contains a nonresidue prime factor modulo p, then there is an actual positive ES solution at p. Individual cases overlap known low-shift tests. No transfer assumption or density exception here.
3. Conversely for every other rational direction and every fixed L there are primes p≡1 mod840 for which p w+v contains at least L distinct genuine nonresidue prime factors q, each known to have ES solutions, but not one of those L primes can independently give the matched letter in either channel. This is an obstruction to a direction-by-direction inverse selection argument, not an assertion about the other factors or p's other witnesses.

## All eventual linear classes and the thin remainder
Take M=4vw. Encode residue classes as congruences on q, not on arbitrary parameters. The congruences below have moduli dividing M. A fixed congruence is sufficient for all sufficiently large primes q in it; necessity is exact for all sufficiently large q in II, and outside a thin set in I. In this section “thin” means O_{v,w,ε}(X^(1/2+ε)) indices up to X. Start with the literal classes
  I:  q≡−1/g mod M;           II: q≡−g mod M,
one per odd divisor g of v+w. Include the following extra classes, in BOTH orders of v,w:
* I-A, if v=1 and w=4m b², then q≡−t mod (w/b) for every t|w+1.
* I-B, for every odd unitary divisor t of w (b=w/t coprime to t),
       q≡−t mod 4bv,     q≡−v/b mod t.
* II-A, if v=1 and w≡3 mod4, then q≡−b/s mod w whenever b s | (w+1)/4.
* II-B, if w=4m b², then q≡−v−w mod (v w/b).
For w=4m b² let B be the largest positive integer with B²|w/4. Since b|B, the entire I-A or II-B list is obtained just at b=B for that list. In II-A the values b/s are exactly 4d mod w for d|((w+1)/4)², by distributing divisor exponents.

Conventions: If a,b before normalization have a common factor e but are prime to q, then gcd(e,g)=1 by the defining equation. Hence e|s and replacing a,b,m,s by a/e,b/e,m e²,s/e preserves the equations and the letter. Whenever a congruence construction below first yields a nonprimitive pair this procedure suffices. Swapping a,b inverts the letter, so the two orientations of the extra classes are both valid.

**Literal case.** If a w=b v then a=v, b=w. Substitute in the two equations. Conversely choose a=v,b=w,s=(v+w)/g and take m=(qg+1)/(4vw) or m=(q+g)/(4vw), respectively. The coprimality requirements follow for large primes q. For a nonliteral pair, swap a,b and v,w together if necessary and write
                      a w−b v=k q,  k≥1.

**Type II.** We have q≥2mab and k<w/(2mb). Put D=4mbk−w. Substitution gives a(k−sD)=b(sv−k), so there is an integer l with k−sD=b l, sv−k=a l. For q≥vw, a>kq/w≥k, forcing l≥0. If l=0 then D=v, w=v(4mbs−1), hence v=1 and w a=q s+b. This gives II-A. Conversely choose a=(q s+b)/w, m=(w+1)/(4bs); then s|a+b and the equation holds. If l>0 and D>0 then s<k and a<sv<kv, impossible. If l>0 and D<0, set d=−D≥1. Then s<b l/d, a<bv/d and
       q < b v(w−d)/(k d) = v(w−d)²/(4m k² d) ≤ v(w−1)²/4.
Thus this case is absent beyond a fixed threshold. For D=0, k=b l, v=g l, w=4m b² l, so l=1. Now q=4m b a−v and v|a+b, precisely II-B. Conversely a=(q+v)/(4mb), s=(a+b)/v supply it. In both converse cases the fixed constants are prime to sufficiently large primes q, and q∤a by its defining identity.

**Type I.** Set t=4mbs−q. Then t a=q b+s, t g=4m b²+1, so t>0. Compute the three integers
  h=(4m b²v−w)/q,       L=s h−bv=(v b t−w s)/q=w b−k t,
  J=4m s L−v t=(L t−w s)/b.
Here h is integral since 4mab≡1 and a w≡b v mod q; 4mb L=t h−w. If h=0 then v=1,w=4m b² and t|w+1, precisely I-A. Conversely use s=(q+t)/(4mb), g=(w+1)/t, a=s g−b. If L=0 then th=w and sh=bv. Since gcd(s,b)=1 we have h=b e, v=s e,w=t b e, whence e=1. Thus t is odd, gcd(t,b)=1, v=s, w=t b; the congruences in I-B follow from q=4mbv−t and t|4m b²+1. Conversely set m=(q+t)/(4bv), g=(4m b²+1)/t, s=v, a=s g−b. Then w a−v b=b² q. Finally if J=0 then L t=w s and 4ms L=v t. Since gcd(t,s)=gcd(q,s)=1, L=s e, w=e t, v t=4m s² e. Therefore e=1 by gcd(v,w)=1 and t=1 by gcd(t,4ms)=1. Thus w=1, v=4m s², q≡−1 mod (v/s), already in the reversed I-A. All I converse formulas give positive a and valid coprimality for sufficiently large primes q; in particular q∤a from 4mab≡1 and q∤s since either s is fixed or 4mbs=q+t with fixed t.

**Uniform exceptional count.** Suppose h,L,J are all nonzero and q>w. Then h≥1 and
   3m b s·v/(v+w) ≤ q=(4mab−1)s/(a+b) < 4m b s,    q≤4m b²v,
where b/a < w/v. All implied constants in the next bounds may depend on v,w. Hence s≪b, t≪q and
   1≤|L|≪ b t/q,    1/b≪ t/q,     s≪q/b≪t,
   1≤|J|≪ t²/q+s/b ≪ t²/q.
Consequently t≫√q. Since k t=w b−L≪b, we have m s k≪√q. Eliminate a using w a=b v+k q from the Type I equation to get
   4m s v b²+(4m s k−v−w) q b−k q²=w s.
Put C=4m s k−v−w, Δ=C²+16m s v k. Completing the square gives
   (8m s v b+C q)²−Δ q²=16m v w s².
For q≤X there are O_{v,w}(√X log²(2X)) triples m,s,k. For each triple there are O_{v,w,ε}(X^ε) solutions. Here is a uniform justification. All quantities are polynomially bounded in X. If Δ is square, use the factorization of the positive right side. Otherwise the principal ideal of the algebraic integer with coordinates (8m s v b+C q,q) in the maximal order of the real quadratic field of √Δ divides the ideal of the positive norm. There are at most τ(16m v w s²)² possible such ideals, since a rational prime has at most two primes above it with ramification handled by 2e+1≤(e+1)². For one ideal, absolute values in the real embedding lie between fixed powers of X and their reciprocals (use the norm and the other embedding). Any two generators of that norm differ by a norm-one unit, and consecutive distinct absolute values have ratio at least (3+√5)/2 because the positive ratio and its inverse sum to an integer >2. Thus there are only O(log(2X)) generators up to sign per ideal. This proves the thin bound. It does not assume that primes in any Pell sequence are infinite.


## Completing the finite classification
Take v≤w by symmetry. The compatible residues are exactly φ(4vw)/2 of the units, since t↦(−vw/t) is an odd character there. Every listed congruence consists of compatible units: the explicit source at a sufficiently large prime in the class gives (−vw/q)=−1 by the character test, or one can check directly. The exceptional thin set cannot fill even one missing reduced class, by the prime number theorem in fixed progressions.

For an elementary finite cutoff, write τ for divisor count. The estimates
  φ(n)≥n^(3/4)/2;  φ(n)≥(4/5)n^(3/4) for odd n;  φ(n)≥(2/5)n^(7/8)
follow by multiplying prime-power ratios: the only primes whose first-power ratio is below one for exponent 3/4 are 2,3, and for 7/8 they are 2,3,5. Also τ(n)≤2√n, τ(n²)≤7√n, and τ(n)≤4 n^(1/4) for odd n. For the second, the only primes where (2e+1)/ℓ^(e/2)>1 for some e≥1 are 2,3,5,7; the product of their maxima at e=2,1,1,1 is below 7. For the last, use (e+1)/ℓ^(e/4) at 3,5,7,11,13 with maximizing exponents 3,2,1,1,1; the product is below 4.

* Outside v=1 and (4|w or w≡3 mod4), the total linear classes are at most 2τ(v+w)+τ(v)+τ(w)+2√w ≤12√w. Indeed at most one orientation contributes II-B, with 4B≤2√w lifts; there are no I-A or II-A. Full coverage would require w v³<17⁴.
* For v=1,w≡3 mod4, all literal classes are included in II-A (every odd divisor of w+1 divides (w+1)/4), and only I-B can add others. At most 2τ(((w+1)/4)²)+τ(w)+1 <11√w classes occur, while φ(w)≥(4/5)w^(3/4) are needed. Thus w<14⁴.
* For v=1,4|w, I-A includes every literal class, II-B and the reversed I-B condition with t=1. Indeed w≡0 mod w/B, so the ordinary divisors of w+1 are closed under inversion modulo w/B. There are at most 4Bτ(w+1)+τ(w) classes. For w≥10,000 this is <8.3 w^(3/4); coverage requires 2φ(w)≥(4/5)w^(7/8) classes, forcing w<200,000,000. The product of the first nine primes exceeds this, so φ(w)/w≥∏_{ℓ≤19}(1−1/ℓ)>1/6. Therefore w<25⁴.

Finite replay, storing classes as −q. D(n) means divisors of n, inv modular inverse, and add(S,c,d) inserts all residues c mod d among 0,…,M−1. All inversions below exist. There is no primality testing in the finite comparison. The syntax below gives the exact loops; using integer divisors by trial division and CRT produced the counts after the code.
~~~python
def counts(v,w):
    M=4*v*w
    I=set(); II=set()
    def add(S,c,d): S.update(range(c%d,M,d))
    for g in D(v+w):
        if g%2:
            add(I,pow(g,-1,M),M)
            add(II,g,M)
    for x,y in [(v,w),(w,v)]:
        for t in D(y):
            b=y//t
            if t%2==0 or gcd(t,b)!=1: continue
            L=4*b*x
            c=t if t==1 else t+L*((x*pow(b*L,-1,t))%t)
            add(I,c,M)
        if y%4==0:
            B=max(b for b in D(y//4) if y%(4*b*b)==0)
            add(II,x+y,x*y//B)
            if x==1:
                for t in D(y+1): add(I,t,y//B)
        if x==1 and y%4==3:
            for d in D(((y+1)//4)**2):
                u=(4*d)%y
                add(II,u if u%2 else u+y,2*y)
    return len(I),len(II),len(I|II),phi(M)//2

for v in range(1,18):
    for w in range(v,17**4//v**3+1):
        if gcd(v,w)>1 or (v==1 and w%4==0): continue
        if v==1 and w%4==3 and w>=14**4: continue
        check(v,w)    # record when union size reaches phi(M)//2
for w in range(4,25**4,4):
    B=max(b for b in D(w//4) if w%(4*b*b)==0)
    if 4*B*len(D(w+1))+len(D(w))>=2*phi(w): check(1,w)
~~~
There were 60,431 checks in the first loop. The 97,656 multiples in the second required only w=4,8,12,16,20,24,32,36,48,64,144,324 after its prefilter. All hits had v=1. Counts (w,I,II,union=required) were
    (1,1,1,1), (2,2,2,2), (3,2,2,2), (4,4,4,4),
    (7,2,6,6), (8,8,5,8), (15,4,8,8).

**Small-q sufficiency without any cutoff.** For (1,1) and (1,2), the literal II choices g=1 and respectively g∈{1,3} give all compatible q. For (1,4) use II-B with m=b=v=1, a=(q+1)/4, s=a+1. For w∈{3,7,15} use II-A: t=(w+1)/4=1,2,4 respectively. The negative ratios −b/s with bs|t are all the odd-character negative classes mod w, viewed as unit residues. One can always take b,s coprime powers of two; b,s,m=t/(bs) are automatically coprime to q and a=(q s+b)/w>0. Finally for w=8, compatibility means q≡5 or 7 mod8. In I-A take m=2,b=1,t=3 or 1 respectively and s=(q+t)/8, g=9/t, a=s g−1. These work also at q=5 and 7. Type II alone misses a fixed progression for w=8, as above.

**Why the negative cases are real input obstructions.** For a nonuniversal slope, choose a missing reduced class modulo M. If desired, add a congruence q≡−1 mod ℓ for any prime ℓ≡3 mod4 coprime to M, so q itself has an explicit solution from ℓ|q+1. By the prime number theorem in this fixed progression, there remain arbitrarily many primes outside the thin exceptions. Take any L distinct such q>max(840,v,w). CRT and Dirichlet give infinitely many p≡1 mod840 with p≡−v/w at every chosen q. They are all true nonresidue factors of p w+v by reciprocity, yet not one supplies its required ratio. Higher powers or mixed indices were not excluded.

## Actual ES rescue at the seven slopes
Here is a direct verifier; it avoids assuming away the extra cofactor gate of transposition. Let p≡1 mod24 be prime and ℓ a prime nonresidue modulo p dividing p+h or h p+1. Then ℓ is odd and (−h/ℓ)=−1.
* For h=1 or 4, ℓ≡3 mod4. Put Q=ℓ. For h=2 or 8, ℓ≡5 or 7 mod8. If ℓ≡7 take Q=ℓ. If ℓ≡5 and h=2, take the complementary divisor Q=(p+2)/ℓ or (2p+1)/ℓ; the numerator is 3 mod8, so Q≡7 mod8. If ℓ≡5 and h=8 take Q=3ℓ, also 7 mod8, since 3 divides either given numerator and ℓ≠3. In every case Q divides the same numerator. For h=1,2,4,8 respectively take (m,a,s) as
        ((Q+1)/4,1,1), ((Q+1)/8,2,1), (1,1,(Q+1)/4), (2,1,(Q+1)/8).
  Then Q=4mas−1 and a/s≡h mod Q; swap a,s for the reciprocal direction. Set b=(ps+a)/Q. This is integral with s|(a+b), and the II identity gives a split.
* For h=3,7,15 put K=(p+h)/4 or (hp+1)/4 respectively according to direction. If two disjoint divisors A,B (A B | K) have A/B≡−1 mod h, write K=mAB and s=(A+B)/h. In the first direction these give II with g=h, and in the second I with g=h. At h=3 use A=ℓ,B=1. At h=7 use ℓ≡3,5 or 6 mod7 and 2|K: one of ℓ, 2ℓ, ℓ/2 as a ratio suffices. At h=15 the inert classes are 7,11,13,14 mod15 and again 2|K; the same ratios cover all except 11. For ℓ≡11 in the mirror K=(15p+1)/4, K/2≡2 mod15, so L=K/(2ℓ)≡7, and A=2L,B=1 work. In the direct case K=(p+15)/4 we have 15|4ℓ+1 with ℓ|K. The three denominators K, (p K+p²ℓ)/15, (p K+K²/ℓ)/15 are integral and solve the equation by multiplication.
Thus all fourteen tests have a purely pointwise payoff. The open step is forcing an inert divisor in them, or transferring from further directions despite their exceptional residue restrictions.


## Absolute cubic cutoff for all mixed or powered markers (00:41 IST)
The preceding q-letter result was about an individual incoming index. The following concerns the marked coordinates of actual solutions at p and applies to **all divisors, including products and powers**, without a Pell exception.

For prime p≡1 mod4 use the same I/II coordinates with q replaced by p. Mark an I solution by R=ma (or mb after reversing a,b). Set f=4mas−p, g=(a+b)/s, so f g=4ma²+1 and f,g>0, both 3 mod4. Mark a II solution by Q=4mas−1 (also available in the reversed order); p s+a=Q b. Fix a positive reduced rational direction v/w. A mark L (R or Q) is aligned if L | p w+v. Put H=max(v,w).
   
**I cutoff.** If R>(4vw−1)(v+w) is aligned, then either w=1 and f=v (direct shift), or v=1 and g=w (mirror shift). Proof: both
    A=(f w−v)/R,      B=(g v−w)/R
are integers since f≡−p and f g≡1 mod R. For R>H they are nonnegative. A zero gives one of the claimed alternatives by coprimality. Otherwise
    4a v w=A B R+A w+B v,     d=4v w−m A B=(A w+B v)/a≥1.
Therefore
    R=m(A w+B v)/d≤(4vw−1)(w/B+v/A)≤(4vw−1)(v+w).
In fact all nonboundary alignments R>H can be enumerated by choosing m,A,B>0 with m A B<4vw, testing d|A w+B v and recovering a,R,f,g from the equations. This part is independent of the target p.

The upper endpoint is attained at arbitrary cubic scale: take v=210j, w=v+1, m=4v w−1, a=v+w, f=4va−1, g=4wa−1, R=ma. Then A=B=d=1 and f g=4ma²+1. Choose any sufficiently large prime p≡−f mod4R, p≡1 mod840. These are compatible reduced conditions: gcd(f,R)=1 by the product identity, gcd(m,210)=1 and 4a|f+1. Dirichlet gives infinitely many such p. Now s=(p+f)/(4R), b=s g−a give the I identity. In fact gcd(a,b)=1 since g is prime to a; s and b are prime to p for p greater than the fixed parameters, using 4R b=p g+1. This is a genuinely hard congruence family with no claim about other solutions. The same cutoff argument works without normalizing common factors of a,b; these examples use normalized ones.

**II cutoff.** If an aligned Q>H does not give one of the following literal or boundary cases, then
    Q ≤ max( v(w−1)²/4−w, w(v−1)²/4−v ).
* Literal: Q≡−1 mod4vw, using a=v,s=w.
* Boundary: v=1, w=4m s², Q≡−1 mod(w/s), or the swapped alternative.
Proof: a w−v s is a multiple of Q. Equality to zero gives the literal case since gcd(a,s)=1. Otherwise swap a,s and v,w together for this calculation to obtain a w−v s=k Q>0. (It is a cofactor congruence calculation; the swapped equation need not describe the same target.) Thus
       a(w−4m s k)=v s−k.
If the parenthesis vanishes, k=v s forces v=1,w=4m s². If negative then a<k, impossible since Q>H. Otherwise put d=w−4m s k≥1. Then
    Q=(w−d)(v(w−d)/(4m k²)−1)/d−1 ≤ v(w−1)²/4−w,
using positivity. Conversely in the literal case take m=(Q+1)/(4v w), a=v,s=w; in the boundary case take a=(Q+1)/(4ms), or reverse a,s for the reciprocal direction. In each, Q|p w+v implies Q|p s+a, giving b=(p s+a)/Q and the II identity. Normalization is not needed for this sufficient construction.

The II endpoint also occurs at arbitrary cubic scale: let s=210j, w=4s+1, v=4s−1, a=v s−1, m=1, Q=4a s−1. Then a w−v s=Q, so gcd(w,Q)=1 and −v/w≡−a/s mod Q. Here Q≡−1 mod210, allowing arbitrarily large primes p≡1 mod840, p≡−a/s mod Q. The usual b=(p s+a)/Q gives normalized data since gcd(a,b)=1 when p>a. The bound with v(w−1)²/4−w is exact. In both cubic examples the rational direction at this height is unique: any other reduced (v′,w′) of height ≤H with the same modulus would have L dividing a nonzero determinant of absolute value ≤H², impossible for these L.



## Mixed-index escape with provably necessary pooling in an entire finite direction cone (00:42 IST)
Note for the seven-slope theorem above: for p≡1 mod24 neither 2 nor 3 can be a nonresidue, by the supplementary law and reciprocity. In the slope-eight rescue multiplying by 3 never repeats the input prime.

Here is a constructive mixed-index result on actual primes; its limitations are also explicit. Fix any odd k≥3 and any minimum requested finite direction bound H₀. There are fixed odd coprime v,w>1 with v+w a power of two, H=max(H₀,v,w), and constants 0<θ<δ/100<1/1000 such that the following holds for all sufficiently large X. Write C for all reduced positive v′/w′ of height ≤H, d=|C|+1. There are ≫ X/(log X)^(d+1) primes p∈[X,2X], p≡1 mod840, with the properties below. Constants may be ineffective and the family is thin.
1. Among ALL I/II marks L≤X^δ aligned with ANY direction in C, the only possible value is a II mark Q in the selected direction v/w. It actually occurs and gives a split: Q is a product q₁⋯q_k of k distinct genuine nonresidue primes, each 3 mod4 and between X^(θ/k) and X^(2θ/k). They divide p w+v exactly once. There is no solution with a proper subproduct as such a mark, not even after adjoining further small factors. In fact the literal II data are m=(Q+1)/(4vw), a=v,s=w,b=(p w+v)/Q.
2. At every proper nontrivial subproduct of Q, neither type supplies the rational letter −v/w, even before asking for the extra transposition cofactor. The same can be arranged for all N|Q² except N=1,Q, for the full letter modulo N. Moreover allowing the weaker modulus R|N|R², the actual inverse transfers of persistent-square at R≤X^(δ/4), N odd, from any ratio in C give only R=N=Q, via I at Q to II at p, never via a higher square index. Here for a ratio v′/w′ the input conditions are R|p w′+v′, source letter = −v′/w′ mod R; in the I transfer R=N and p≡1 mod g; in the II transfer p≡1 mod4ms. These are not asserted to exhaust every conceivable transfer.
3. The restrictions matter: no lower bound on the *unrestricted* smallest ES solution or unrestricted denominator shift is asserted. A mark not aligned to a bounded rational direction, or a large mark, is not excluded. The proof constructs a genuine rescue and shows its support cost where visible; it does not force that rescue for every p.

### Arithmetic construction
Let A₀ and B₀ be disjoint products of k+4 odd primes each. Choose D large and an odd v between 2 and 2^D−2 satisfying v≡0 mod A₀, v≡2^D mod B₀; set w=2^D−v. CRT makes this possible, gcd(v,w)=1, and α=ω(v), β=ω(w) are each ≥k+4. Set M=4vw. On the units G of M the F₂ vector space V=G/G² has dimension 1+α+β. Write e₀ for the projection of −1, χ for the linear form giving the sign (−vw/·), with negative encoded by 1, so χ(e₀)=1. Let W be in the simultaneous kernel of χ and the sign mod4 (take the full common kernel); dim W≥α+β−1.

Project the preceding I/II linear classes for this slope into V and call the resulting set E. Because v,w are odd >1 and the only odd divisor of v+w is 1, the only classes beyond −1 are I-B, hence |E|≤1+2^α+2^β; every element has χ=1. There is a subspace Z⊂W of dimension k−1 disjoint from (E+e₀) except at 0. Indeed the union bound for a random such subspace is at most
   (2^α+2^β)(2^(k−1)−1)/(2^(α+β−1)−1) < 1.
Take a basis z₁,…,z_{k−1} and define e_i=e₀+z_i for i<k and e_k=e₀+∑z_i. Then the e_i are independent, sum to e₀ since k is odd, have χ=1 and are negative mod4. Lift the first k−1 to residues t_i∈G and choose t_k to make ∏t_i=−1. In particular a product of primes from these respective classes has projection in E only when EVERY exponent is odd: an even total count has χ=0, and an odd total count meeting E must project to e₀ by the choice of Z. Independence proves the assertion.

Choose primes q_i in the respective classes and intervals in (1). With Q=∏q_i impose p≡−v/w mod Q. Then (q_i/p)=−1 by reciprocity, Q≡−1 mod M, and the explicit literal II data work. Indeed a+b is divisible by w, and gcd(v,b)=1 since any common prime would divide p. The unscaled denominator m a b is prime to p for large X: m,v<p, and b<p because Q>w+v.

Choose a constant B larger than 840, 10H³, H²+2 and 2d+2. Let A be an integer supported on all primes ≤B with every such prime power in A exceeding 4B+2H. Require
    p≡1+A mod A².
Then the part of p−1 supported on primes ≤B equals A, and the corresponding part of each p w′+v′ equals v′+w′. In addition, sieve out all primes ℓ∈(B,X^δ] other than the q_i from p−1 and every p w′+v′ in the cone. For ℓ=q_i only the selected linear form vanishes, by the determinant bound |v′w−vw′|≤H² (and q_i∤v+w). Require q_i²∤p w+v. The proof that this happens often follows below.

Under these conditions any mark L≤X^δ not in the selected direction divides v′+w′≤2H. No such small mark works: if L=R=ma, then p≡1 mod4R forces f=4mas−p≡−1 mod4m, impossible since f|4m a²+1 gives (−m/f)=1 whereas the odd character of conductor dividing 4m gives −1. If L=Q′=4mas−1, then p≡1 mod Q′ would force Q′|a+s, impossible since Q′>a+s. In the selected direction the small part is 2^D. A larger mark necessarily includes a q_i and exceeds the absolute cubic cutoff. Thus no I mark can work there and a II mark must be literal, since v,w>1. As a II mark is odd it must be a subproduct of Q; it must be −1 mod M and the projection forces the full Q. This proves (1).

For the actual transpositions in (2), the odd R divides a small fixed v′+w′ or is a subproduct of Q. In the former case the required source letter is p≡1 mod R, impossible: the character (−ab/N)=−1 for either source by the reciprocity calculation in persistent-square (valid for odd composite N as well when gcd(N,ab)=1), and rad N|R. N=1 is impossible directly in the two normalized equations. A nontrivial subproduct R is in the selected direction only. For I at N=R, the source has g≤O(N²) since 4mab−1=N(a+b)/s gives min(a,b)≪N and max(a,b)≪N² (use (4m s min(a,b)−N)max(a,b)=N min(a,b)+s and 4m min(a,b) s≪N). Hence g<X^δ, and g|p−1 forces g|A. If a w−b v is a positive multiple of N, then a≥N/w, whence m b is bounded by 4mab=N g+1. But N divides 4m b² v−w, a bounded nonzero integer since v,w>1 are coprime. The negative case is symmetric. Thus a=v,b=w,g=1 and N=4m v w−1, so the projection forces N=Q.
For II at N with R|N|R², 4ms≪N≤X^(δ/2) and 4ms|p−1 forces 4ms|A. Put F=4msa−1, F′=4msb−1. Then F F′=4ms²N+1 and R|F w−v, R|F′ v−w. Neither difference vanishes since v,w>1 and coprime; both are positive for large R. Consequently R²≤v w F F′≪N. Yet R²/N is a product of distinct q_i, at least one since N is not a square by the character argument. This contradiction finishes the weaker-modulus claim.

### Quantitatively many p and the exceptional auxiliary products
Choose δ>0 sufficiently small for the fixed dimension d, and θ<δ/100. For each ordered prime tuple use the fixed reduced class modulo A²Q above. In the prime sequence restricted to it, each sieving prime ℓ removes d distinct reduced classes, giving local density d/(ℓ−1). For squarefree D′ supported on sieving primes, CRT gives d^{ω(D′)} classes mod A²Q D′. Use the lower fundamental lemma at level Y=X^(1/4), s=log Y/log(X^δ)=1/(4δ) large (e.g. [Sofos, Lemma 6.1](https://arxiv.org/pdf/1602.03140), with the dimension condition by Mertens; omitting q_i only helps). One may take the product through X^δ inclusive by increasing the sieve endpoint by 1. The lower main term per tuple is ≫ X/(φ(A²Q)(log X)^(d+1)). The sum of 1/φ(Q) over the prime tuples is bounded above and below by positive constants by the prime number theorem in the fixed classes t_i (the prime intervals have fixed logarithmic ratio greater than one). Hence the sum of main terms is ≫ X/(log X)^(d+1).

To bound the errors let E(T) be the maximum absolute prime counting error in [X,2X] in a reduced progression mod T with the logarithmic-integral main term. All T=A²Q D′ are ≪A² X^(1/4+2θ)<X^(1/3). A given T occurs with weight at most C_k(d+1)^{ω(T)}: a prime of T/A² has a choice between a tuple entry and the sieve support, with at most k! labellings, and sieve coefficients are bounded by 1. [Bombieri–Vinogradov, e.g. statement (1.1) here](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0010437X2500747X) bounds ∑_{T≤X^(1/3)}E(T) by O_L(X/(log X)^L) for any fixed L. By Cauchy the same arbitrary saving holds with these fixed exponential-in-ω weights: the second moment ∑(d+1)^(2ω(T)) E(T) is at most X times a fixed power of log X by the trivial bound E(T)≪X/φ(T) and the corresponding Euler product. Removing all q_i²|p w+v costs at most O(∑_{Q,i}(X/(Q q_i)+1))=O(X^(1−θ/k)+X^(2θ)) by counting integers. Different tuples give disjoint surviving prime sets: the primes from (B,X^δ] dividing the selected form are precisely the q_i, and their projected classes distinguish the indices.

Finally ensure the assertion about plain source letters at every N|Q², N≠1,Q. An exponent vector c_i∈{0,1,2} other than all ones projects outside E. If all c_i are even then N is a square, impossible. Otherwise write J={i:c_i>0}, S=∑c_i≤2|J|−1. The Pell bound above gives an exceptional count O(X^((2θ/k)S(1/2+ε))) using the originally stated prime intervals, which alone need not save. Therefore **use narrower intervals inside them**: choose q_i between X^(θ/k) and X^((1+1/(4k))θ/k) throughout. The reciprocal mass stays bounded above and below by positive constants (replace the logarithmic ratio two by 1+1/(4k)). Now, by the same thin bound, the number of exceptional N is
      ≪ X^((1+1/(4k))(θ/k) S(1/2+ε)) ≪ X^((θ/k)(|J|−1/8))
for sufficiently small fixed ε depending on k. Factorization determines the selected primes for J, hence their total weight ∏_{i∈J}1/φ(q_i) summed over exceptions saves a power since each q_i>X^(θ/k). The other coordinates have bounded total reciprocal weight. Deleting these finitely many bad patterns before the sieve retains a positive main term and cannot increase the absolute error bound. This proves (2) in full.


Normalization clarification to the sharp I endpoint above: the basic progression p≡−f mod4R alone gives a valid solution but does NOT ensure gcd(s,a)=1. For the asserted normalized endpoint choose instead p≡4R−f mod 4R a and p≡1 mod840. The new condition is reduced (f g=4ma²+1 and rad(a)|R) and compatible since gcd(4R a,840)=4 for v=210j,w=v+1. Now s≡1 mod a, so gcd(a,b)=1. Nothing else changes.

For (2), a source letter at a composite N means a solution of the normalized displayed equations with gcd(a,b)=1 and gcd(N,m s a b)=1 in I, gcd(N,m a b)=1 in II. In particular gcd(t,s)=gcd(N,s)=1 in the Type I nonliteral analysis, and both a,b are units modulo N in either calculation. The ordinary prime sufficiency examples do not get extended to arbitrary composite N; only necessity of the linear classes outside the thin bound is used.
