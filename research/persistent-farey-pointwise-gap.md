# A pointwise separation of the first two marker sizes
16 December 2026. Candidate theorem, elementary apart from the separately stated infinitude results. No novelty claim. This measures two precise certificate searches at genuine primes. It does not concern absence of Erdős–Straus representations; indeed it constructs both kinds explicitly.

## Definitions

Let p be prime, p≡1 mod 4. All displayed parameters in the tests below are positive integers. Include both possible orders when minimizing, not just the smaller reconstructed denominator.

* An ordinary (O) marker is q=4m a D−1 with q | pD+a. Put b=(pD+a)/q. This gives the three denominators
  (mab, p m D a, p m D b).
  Call it primitive if gcd(a,b)=1.
* A mixed (M) marker is k=4mD with positive f,Q satisfying fQ=4mD²+1 and k | p+f. Since fQ≡1 mod k, put A=(p+f)/k and B=(pQ+1)/k=QA−D. This gives
  (mAB, m D A, p m D B).
  Call it primitive if gcd(D,B)=1. This is exactly the primitive condition on the two unmarked factors D,B in the standard mixed parametrization, and is equivalent to gcd(D,A)=1 because Q is a unit modulo D.

Both identities follow by clearing denominators. For O, pD+a=(4maD−1)b. For M, fB=pD+A and p(B+D)=A(4mDB−1). In M both f,Q are 3 mod 4. For general purposes these marker definitions do not impose primitivity unless explicitly stated; taking the gcd out of the two unmarked factors can change the cost k.

Two signs used below:
  O: (p/q)=−1 as a Jacobi symbol.
  M: (m/p)=−1 as a Legendre symbol.
For O, p≡−a/D mod q; q≡−1 mod 4aD, so every prime factor of aD is a square in the Jacobi sense modulo q by quadratic reciprocity (for 2 use q≡7 mod 8 when 2|aD). For M, (2mD)²≡−m mod f and gcd(m,f)=1 imply (−m/f)=1; f≡3 mod4 gives (m/f)=−1. For each odd prime s|m, f≡−p mod 4s yields (s/f)=(p/s)=(s/p) by reciprocity, and for 2|m use f≡−p mod 8. This proves the sign. In particular these tests are not just searches among primes q or m.

## Exact special case

Let r>7 be any prime ≡7 mod 8. Put U=(r+1)/8, N=3U, and H=max{h≥1:h²|U}. Define
  M₀ = lcm(840, 4·lcm(1,…,N), 36U, ∏_{s≤rN prime, s≠r} s).
Choose any prime p in the reduced CRT progression
  p ≡ −2 mod r,     p ≡ 1 mod M₀.                                    (P)
Here N<r, r∤M₀. Then
  least ordinary q, with or without primitivity        = r,
  least mixed k, allowing all integral markers         = 12rU/H,
  least mixed k, requiring primitivity                 = 12rU = 3r(r+1)/2.   (1)
In particular there is a quadratic cost separation in these marker sizes for the primitive searches. When U is squarefree the same quadratic separation holds even if nonprimitive data are allowed.

Proof. All primes s≤rN other than r have (s/p)=1 by reciprocity, including s=2; also (r/p)=(−2/r)=−1. Thus every ordinary marker below r is excluded by the O sign. The choice m=U, a=2, D=1 gives q=r and b=(p+2)/r odd, hence primitive.

For mixed data it suffices to classify k≤4rN, since the upper endpoint will be attained primitively. The M sign forces r|m, since m≤rN and p≡1 mod M₀. Write k=4rn, where n≤N, D|n and m=rn/D. Since p≡−2 mod r, f≡2 mod r and 2Q≡1 mod r. Write
  f=2+t r,    2Q=1+u r.
Positivity and r>7 give t,u≥0. Now f≡3 mod4 and r≡3 mod4 force t≡3 mod4. Also 2Q≡6 mod8 and r≡−1 mod8 give u≡3 mod8. Thus t,u≥3, not merely nonnegative. Substitution gives
  8nD= t u r + t + 2u.
Since D≤n and n≤3(r+1)/8, we obtain
  max(t,u) < 8n²/(3r) ≤ n(1+1/r)<n+1.
But p≡1 mod 4n gives f≡Q≡−1 mod 4n, so t r≡u r≡−3 mod 4n. As gcd(r,4n)=1, t≡u mod 4n; the strict bound and positivity force equality.

Write 3+t r=8n h, as follows from Q≡−1 mod 4n and 2Q=1+t r. Then the product equation gives D=t h. As D|n, we have t|n and hence t|3. Thus t=3. It follows that
  n=3U/h,    D=3h,    m=rU/h²,    h²|U,
  f=3r+2,    Q=(3r+1)/2.                                              (2)
Conversely every h with h²|U gives these data: the product identity is immediate, p+f≡0 mod r, and p+f≡0 mod 4n by (P) and f+1=24U. This proves the unrestricted minimum.

Finally 4nD=36U. Consequently (P) implies
  r A=(p+f)/(4n)≡(f+1)/(4n)=2h mod D.
Since D=3h and gcd(r,D)=1, gcd(D,B)=gcd(D,A)=h. Exactly h=1 is primitive. This proves (1) over all levels D and both orientations.

## Infinitude is separate

The exact result above is a deterministic statement for each p satisfying (P). Dirichlet's theorem supplies infinitely many p for each fixed r, and infinitely many r≡7 mod8. In fact each class (P) has gcd(p+1,r M₀)=2, so the half-dimensional lower bound in the separate threshold note also gives ≫_r X/(log X)^(3/2) such p≤X with no prime 3 mod4 dividing p+1. This last refinement is unnecessary for (1).

Even the squarefree-U case occurs for infinitely many r. Restrict to r≡7 mod16, so U is odd. For a fixed finite set of odd primes s≤Y, the fraction in this progression with none of s²|U tends, by the fixed-modulus prime number theorem in progressions and CRT, to ∏_{3≤s≤Y prime}(1−1/(s(s−1))). The limiting product is positive. For Y<s≤X^(1/4), Brun–Titchmarsh applied modulo 16s² to r≡7 mod16, r≡−1 mod s² bounds the tail by O(X/(Y log X)). For X^(1/4)<s≤√X, the integer count ∑(X/s²+1) is O(X^(3/4)). Taking Y large and fixed proves the assertion. The standard Brun–Titchmarsh inequality is stated e.g. on page 1 of https://www.math.columbia.edu/~goldfeld/Brun-Titchmarsh.pdf .

No density assertion uniform in r for the p-classes is intended.

## A family of directions, not just the ratio 2

More generally let a,d be coprime positive integers with a<3d and d<3a. Let μ≥1 with r=4μad−1 a prime >7. Write C=a+d, N=μC<r, H=max{h:h²|μ}. Prescribe p≡−a/d mod r and p≡1 mod
  lcm(840, 4·lcm(1,…,N), 4μ C², ∏_{s≤rN prime, s≠r}s).
The conditions are consistent and reduced. The least ordinary q is r, the least unrestricted mixed k is 4rμ C/H, and the least primitive mixed k is 4rμ C. The preceding theorem is (a,d)=(2,1). If a=d=1 the same formulas apply but p≡−1 mod r, so this particular direction is excluded from the sifted set P.

Here are details. Ordinary data (μ,a,d) give a solution because p d+a is divisible by r, and gcd(a,b)=1 since (a,d)=1, p>a and (a,r)=1. The signs exclude q<r and force r|m for mixed k≤4rN. Write k=4rn, D|n≤N, and
  d f=a+t r,   a Q=d+u r.
Since a,d<r, t,u≥0. We have t≡C mod 4d, u≡C mod 4a. The balance conditions make C<min(4a,4d), hence t,u≥C. Now
  4ad nD=t u r + a u+d t,
so max(t,u)<4ad n²/(r C)≤n(1+1/r)<n+1. Again t≡u mod 4n from f≡Q≡−1 mod 4n, giving t=u. Therefore t=C+4ad z for some integer z≥0. The identities become
  f+1=4a(μt−z),  Q+1=4d(μt−z),  nD=t(μt−z).
Thus h=(μt−z)/n is a positive integer and D=t h divides n. Hence t|z and z=0 since 0≤z<t. We obtain exactly n=μ C/h, D=C h, m=rμ/h² and h²|μ, every such choice verified by the same congruences. Since 4nD=4μ C², we have rA≡a h mod D, so gcd(D,B)=h as gcd(a,C)=1. This proves the generalization without a heuristic size assumption. Dropping the balance conditions would invalidate the lower bound on t,u and is not part of this claim.

## Reproducible witnesses

A small independent progression witness is p₀=1,501,921≡1 mod 840, with p₀+1=2·750961 and 750961 prime ≡1 mod4. Its minima are q=23 and k=828, both primitive. The exact ordinary denominators are (391806,9011526,294230829663) and the mixed ones are (7946413842,375498,19737958915089). Every prime p≡p₀ mod lcm(1,…,828) has the same unrestricted minima: each test at an individual marker up to 828 is determined by its own residue, and the first ordinary and mixed witnesses recur. In fact those witnesses remain primitive since their relevant moduli 2·23 and 3·828 are both divisors of this lcm (3·828=2484=2²·3³·23). This small example is verified exhaustively below, not claimed to meet all the sufficient conditions in (P).

For the full CRT prescription (P), the examples r=23, p=1+221 M₀ and r=31, p=1+892 M₀ are actual primes. The former has 86 digits, the latter 152. The code below proves primality, not just probable primality: M₀²>p and for each prime s|M₀ it exhibits a g with g^(p−1)≡1 mod p but gcd(g^((p−1)/s)−1,p)=1. Thus for every prime divisor l of p, the order of that g modulo l contains the full s-part of p−1; hence M₀|l−1. This rules out any prime divisor ≤√p. All factorizations used for M₀ are checked by trial division.

The code checks every q≤r and every k≤12rU, including both orientations. A mixed output tuple is (k,gcd(D,B),m,D,f,Q). Expected output:

    Small [(828, 1, 69, 3, 71, 35)]
    CRT 23 86 [(828, 1, 69, 3, 71, 35)]
    CRT 31 152 [(744, 2, 31, 6, 95, 47), (1488, 1, 124, 3, 95, 47)]

```python
# Standard Python 3.9+, no packages. All arithmetic integral; assertions enabled.
from math import gcd, isqrt, lcm, prod

def prime(n):
    return n >= 2 and all(n%d for d in range(2,isqrt(n)+1))

def divisors(n):
    for d in range(1,isqrt(n)+1):
        if n%d==0:
            yield d
            if d*d<n: yield n//d

def valid(p,x,y,z):
    assert min(x,y,z)>0 and len({x,y,z})==3
    assert 4*x*y*z==p*(x*y+x*z+y*z)

def check(p,r,limit):
    ordinary=[]
    for q in range(3,r+1,4):
        for a in divisors((q+1)//4):
            for D in divisors((q+1)//(4*a)):
                b,t=divmod(p*D+a,q)
                if t: continue
                m=(q+1)//(4*a*D)
                valid(p,m*a*b,p*m*D*a,p*m*D*b)
                ordinary.append((q,gcd(a,b),m,a,D))
    mixed=[]
    for l in range(1,limit//4+1):
        for D in divisors(l):
            m=l//D
            for f in divisors(4*l*D+1):
                A,t=divmod(p+f,4*l)
                if t: continue
                Q=(4*l*D+1)//f
                B=Q*A-D
                assert 4*l*B==p*Q+1
                valid(p,m*A*B,m*D*A,p*m*D*B)
                mixed.append((4*l,gcd(D,B),m,D,f,Q))
    assert min(ordinary)[:2]==(r,1)
    return sorted(mixed)

p=1501921
assert prime(p) and p%840==1 and p%23==21
assert prime(750961) and p+1==2*750961
valid(p,391806,9011526,294230829663)
valid(p,7946413842,375498,19737958915089)
print("Small",check(p,23,828))

for r,v in ((23,221),(31,892)):
    U=(r+1)//8
    N=3*U
    primes=[s for s in range(2,r*N+1) if prime(s) and s!=r]
    M=lcm(840,4*lcm(*range(1,N+1)),36*U,prod(primes))
    p=1+v*M
    assert prime(r) and p%r==r-2 and p%840==1
    # Pocklington, in the elementary order form described in the note.
    assert M*M>p and (p-1)%M==0
    rem=M
    for s in primes:
        while rem%s==0: rem//=s
        assert any(pow(g,p-1,p)==1 and gcd(pow(g,(p-1)//s,p)-1,p)==1
                   for g in (2,3,r))
    assert rem==1
    hits=check(p,r,12*r*U)
    expected=sorted((12*r*U//h,h,r*U//(h*h),3*h,3*r+2,(3*r+1)//2)
                    for h in range(1,isqrt(U)+1) if U%(h*h)==0)
    assert hits==expected
    print("CRT",r,len(str(p)),hits)
```
