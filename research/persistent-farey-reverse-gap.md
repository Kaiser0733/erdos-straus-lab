# An unbounded reverse separation: fixing the mixed minimum while prescribing the ordinary minimum
16 December 2026. Candidate, for independent review. This extends the pointwise-gap note in the **other** direction. It is not a proof of existence for all inputs or a novelty claim.

## Statement

Define q_min and k_min by the ordinary and mixed positive-integral markers in the pointwise-gap note. For all sufficiently large primes r≡5 mod 28 apart from a set of O_ε(X^(1/2+ε)) such r≤X, the following holds:

**For every prime s>r with s≡7 mod 8, there are infinitely many primes p≡1 mod 840 with**
  k_min(p)=4r,      q_min(p)=s.                                       (1)
Both minima are attained by primitive parameters, and the lower bounds exclude even nonprimitive data. One may also impose that no prime 3 mod4 divides p+1 by the separate lower sieve in section 3 of the threshold note. The constants in that refinement can depend on r,s. In particular, even after fixing a single suitable r, there is no finite upper bound on the first ordinary marker as a function of the size of the first mixed marker alone. This is an obstruction to bounded search conversions, not an obstruction to the conjectured Egyptian-fraction decomposition: both channels are present here.

We repeat the definitions to specify the scope. Positive a,D,m give an ordinary marker q=4maD−1 if q|pD+a; write b=(pD+a)/q. The denominators are (mab,pmDa,pmDb), and primitiveness means gcd(a,b)=1. A mixed marker is k=4mD with fQ=4mD²+1, k|p+f and f,Q>0. Put A=(p+f)/k, B=(pQ+1)/k=QA−D. The denominators are (mAB,mDA,pmDB), and primitiveness means gcd(D,B)=1. There are no restrictions on order or level. The elementary signs, proved in the pointwise-gap note, are (p/q)=−1 in O and (m/p)=−1 in M. The first is a Jacobi symbol. Throughout p≡1 mod4.

## 1. A single-letter exclusion at the base prime

Call −a/b mod n a Type I letter if
  4mab−1=n g,     a+b=g c,     gcd(n,mabc)=1,                       (2)
with all parameters positive. Fractions here are taken in the unit group modulo n. These data give a genuine Type I solution with denominators
  (n m a b, m c a, m c b).
The letter is the negative ratio of the second denominator to the third modulo n. In particular the number of distinct letters is at most the number f_I(n) of ordered Type I solutions, even if several parameter choices give one solution.

For all but O_ε(X^(1/2+ε)) primes r≤X with r≡5 mod28, the residue −7 is **not** such a letter at r. Here is a direct verification specialized from the rational-selector calculation; it does not need any conjecture on primes in a Pell sequence.

Suppose (2) holds at n=r>7, with a≡7b. Divide a,b and c by gcd(a,b), multiplying m by the square of this gcd. This is legitimate since g is coprime to ab by (2). We may assume (a,b)=1; then (b,c)=1. If a=7b, one gets a=7,b=1,g=1 since g is odd, hence r≡−1 mod28, impossible. Otherwise swap a,b if needed and set (v,w)=(7,1) or (1,7) so that
  w a−v b=j r,      j≥1,      v+w=8.
In particular b/a<w/v. Define
  t=4mbc−r,     t a=r b+c,    t g=4mb²+1,
  h=(4m b²v−w)/r,   L=c h−b v=w b−j t,   J=4m c L−v t.
These are integers: h is integral since 4mab≡1 mod r and wa≡vb. The middle identities follow by expanding (2). We also have
  r L=v b t−w c,     b J=L t−w c.
Here h is positive since its numerator is nonzero by parity and greater than −r.

If L=0, then c h=b v and t h=w (the latter follows from 4mb L=t h−w). Thus h=b e, v=c e, w=t b e; coprimality of v,w forces e=1. Hence c=v, tb=w and r=4mbv−t. If t=1 then b v=7 and r≡−1 mod28. The only other possibility is t=7,b=1,v=1, in which case t | 4m+1, so r=4m−7≡−1 mod7 rather than 5. Both are impossible. If J=0, then L t=w c. Since gcd(t,c)=gcd(r,c)=1, L=c e and w=e t, with v t=4m c² e. Again e=1, forcing v w=4m c² despite vw=7. Thus L,J are both nonzero.

Now r=(4mab−1)c/(a+b) is between a positive absolute multiple of mbc and 4mbc, using b/a<w/v. Thus t≪r. Since c h=bv+L≤8b and h≥1 we get c≪b. Therefore
  1≤|L|≪b t/r,      c≪r/b≪t,     1≤|J|≪t²/r+c/b≪t²/r.
It follows that t≫√r. Also j t=w b−L≪b, so m c j≪√r.
Eliminate a using wa=vb+jr. With C=4mcj−v−w the equation becomes
  4m c v b² + C r b − j r² = w c,
  (8m c v b+C r)² − (C²+16m c v j) r² = 16m v w c².              (3)
There are O(√X log²(2X)) triples m,c,j to consider. Each gives O_ε(X^ε) possible r by the elementary norm count from the rigidity note: if the coefficient of r² is square, factor the difference of squares. Otherwise pass to the maximal order in its real quadratic field. The ideal of an algebraic integer of the displayed norm divides the rational norm ideal, giving at most τ(16m v w c²)² possibilities. In a fixed ideal the absolute values of generators with that norm are separated by at least (3+√5)/2 up to sign, by the integral trace of a nontrivial positive norm-one unit. Both embeddings have polynomial upper and reciprocal lower bounds in X by the preceding estimates and (3), so at most O(log(2X)) generators occur per ideal. This proves the single-letter exclusion. Since the primes 5 mod 28 have order X/log X in number, arbitrarily large eligible r exist.

## 2. All higher odd powers, without presuming primality of the modulus

Fix an eligible r, large enough for the following absolute tail bound. The primary input is Elsholtz and Tao, “Counting the number of solutions to the Erdős–Straus equation on unit fractions”, https://arxiv.org/pdf/1107.1010 , Proposition 1.7, and the Type I parametrization in §2, notably (2.1), (2.2) and Proposition 2.2. Their bound for **any** n gives f_I(n)≪n^(3/5+ε) with an absolute implied constant for fixed ε>0. In particular use ε=1/60. This step would not follow from an estimate restricted to prime n.

For an integer E≥1 take the lifts of −7 mod r to residues modulo r^E, uniformly. For each odd 3≤e≤E exclude the lifts whose reduction mod r^e is a Type I letter. Each individual letter reducing to −7 has conditional probability r^(1−e); other letters cost zero. By the union bound the forbidden proportion is at most
   ∑_{e≥3 odd} f_I(r^e) r^(1−e)
       ≪ ∑_{e≥3 odd} r^(1−23e/60)
       = r^(−3/20)/(1−r^(−23/30)).
For all sufficiently large r this is <1. This bound is uniform in E; no independence assumption on different exponents is used. The exponent-one exclusion is exactly section 1. Thus for every E there is at least one allowed residue v mod r^E reducing to −7 and avoiding the letters at **every** odd exponent through E.

## 3. Turn this into actual primes with the prescribed two minima

Let s>r be prime ≡7 mod8. Choose E to be the largest integer with r^E<s. Let M be lcm(1,…,s−1) with its entire r-part removed. Impose
  p≡1 mod M,    p≡v mod r^E,    p≡−2 mod s.                       (4)
These are compatible reduced congruences, so Dirichlet gives infinitely many primes p; take p>s. In particular p≡1 mod840 for our large r. At r, (p/r)=(−7/r)=(r/7)=−1 as r≡5 mod7. At all other primes <s the local character is +1, including 2 by p≡1 mod8.

For M data take m=r,D=1,f=7,Q=(4r+1)/7. The product is integral as r≡5 mod7, and 4r|p+7 by (4). This marker is primitive. Any smaller mixed marker has m<r, impossible by the mixed sign, so k_min=4r.

For O data take m=(s+1)/8,a=2,D=1,q=s. The quotient b=(p+2)/s is odd, so this is primitive. Suppose a smaller ordinary q=4maD−1 existed. By the ordinary sign and the prescribed residues at primes <s, q=r^e g with e odd and (r,g)=1. Here r^e<s, and g|M, so g|a+D. Set c=(a+D)/g. Then
  4maD−1=r^e g,      a+D=g c,      p≡−a/D mod r^e.
All of m,a,D are units at r. Also a≡7D mod r, so r∤a+D and hence r∤c. These are precisely the Type I data (2) at the possibly composite modulus r^e, with b there equal to D here. This contradicts the lift choice. Hence q_min=s. This proves (1). The congruence (4) also has gcd(p+1,M r^E s)=2 since r>7 and s is odd, which justifies the optional sifted-prime refinement.

The proof specifies an existence construction using finite exclusions and CRT, not an effective smallest eligible r for all s. The threshold on r in the upper bound for f_I is not being evaluated.

## 4. Finite checks and a failure of the naïve lift

The Python block below uses only the standard library; run with assertions enabled. In the letter enumeration the stored residue is a/b, omitting the common negative sign. All Type I letters at the two chosen inputs are enumerated: remove the common factor of a,b as in section 1, orient a≤b, and use n=(4mab−1)c/(a+b)≥3mac/2 together with t=4mac−n>0 and tb=na+c. Include both orders, and check gcd(c,n)=1.

At r=61 the base has 14 letters, none equal to −7. But at r³=226981 there are 280 letters, ten of which reduce to −7 mod 61. In particular the naïve lift −7 mod 61³ is **bad**. The data
  m=56747, a=1, b=32426, c=1, g=32427
satisfy (2), with 7·32426=226982. By contrast −(7+2·61) mod 61³ survives this finite check. This makes the higher odd-power exclusion a substantive part of the proof. No assertion is made that r=61 exceeds the unevaluated analytic threshold in section 2.

For r=61,s=503, the full CRT witness p=1+745202 M (M as in (4)) has 222 digits and is prime by the elementary order certificate: for every prime z|M a base has order divisible by the full z-part of p−1 modulo each prime divisor of p. As M²>p this excludes any prime divisor ≤√p. The much smaller independent witness p=774100834081 has the same minima by direct exhaustive calculation, without assuming all the auxiliary CRT conditions. Both primes are 1 mod840. Both code paths verify the full triples by exact cross-multiplication.

Expected output:

    R 61 letters 14 matched 0 constant-lift None
    R 226981 letters 280 matched 10 constant-lift [(56747, 1, 32426, 1, 32427)]
    digits 222 minima (244, 1) (503, 1)
    digits 12 minima (244, 1) (503, 1)

```python
from math import gcd,isqrt
def letters(n):
 out={}
 for m in range(1,n+1):
  for a in range(1,n//m+1):
   for c in range(n//(4*m*a)+1, (2*n)//(3*m*a)+1):
    t=4*m*a*c-n
    if t<=0:continue
    b,z=divmod(n*a+c,t)
    if z or b<a or gcd(a,b)>1 or (a+b)%c or gcd(c,n)>1:continue
    g=(a+b)//c
    assert 4*m*a*b-1==n*g
    out.setdefault((a*pow(b,-1,n))%n,[]).append((m,a,b,c,g))
    out.setdefault((b*pow(a,-1,n))%n,[]).append((m,b,a,c,g))
 return out
def prime(n):return n>1 and all(n%d for d in range(2,isqrt(n)+1))
from math import lcm
r,s=61,503
assert prime(r) and prime(s) and r%28==5 and s%8==7
for e in (1,3):
    n=r**e
    L=letters(n)
    bad=sorted(a for a in L if a%r==7)
    print("R",n,"letters",len(L),"matched",len(bad),"constant-lift",L.get(7))
    if e==1: assert not bad
    if e==3:
        assert len(bad)==10 and 7 in bad and 7+2*r not in bad

M=lcm(*range(1,s))
while M%r==0: M//=r
p=1+745202*M
assert p%r==r-7 and p%s==s-2 and p%840==1 and M*M>p
rem=M
for z in range(2,s):
    if not prime(z) or z==r:continue
    while rem%z==0: rem//=z
    g=r if z==2 else 2
    assert pow(g,p-1,p)==1 and gcd(pow(g,(p-1)//z,p)-1,p)==1
assert rem==1
def check(p):
    def divides(n):return (d for d in range(1,n+1) if n%d==0)
    def valid(x,y,z):
        assert min(x,y,z)>0 and len({x,y,z})==3
        assert 4*x*y*z==p*(x*y+x*z+y*z)
    O=[];M=[]
    for q in range(3,s+1,4):
        for a in divides((q+1)//4):
            for D in divides((q+1)//(4*a)):
                b,t=divmod(p*D+a,q)
                if t:continue
                m=(q+1)//(4*a*D)
                O.append((q,gcd(a,b)))
                valid(m*a*b,p*m*D*a,p*m*D*b)
    for l in range(1,r+1):
        for D in divides(l):
            m=l//D
            for f in divides(4*l*D+1):
                A,t=divmod(p+f,4*l)
                if t:continue
                Q=(4*l*D+1)//f; B=Q*A-D
                M.append((4*l,gcd(D,B)))
                valid(m*A*B,m*D*A,p*m*D*B)
    assert min(M)==(4*r,1) and min(O)==(s,1)
    print("digits",len(str(p)),"minima",min(M),min(O))

check(p)
p=774100834081
assert prime(p) and p%840==1 and p%r==r-7 and p%s==s-2
check(p)
```
