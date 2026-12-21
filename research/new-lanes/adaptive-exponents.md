# One shift for a density-one set of exponents, with an exact obstruction and a sharp miss count

Date: December 16, 2026. This is a self-contained candidate refinement of the earlier shift-23 result. There is no claim of novelty. The exceptions counted below are misses of an explicit, factorization-free-in-the-base menu, NOT failures of Erdős–Straus. The result is about positive integer inputs and counts exponents, not primes.

## Statement

Let B be any positive integer not congruent to 0, 1 or −1 modulo 23. For m≥1 put
\[
 N=24B^m+1,\qquad U=B^m+1,\qquad K=(N+23)/4=6U .
\]
There is a simple rule producing three distinct positive denominators, one of them K, for a density-one set of these exponents m. Its exact number of misses for m≤X has an asymptotic
\[
 C_B X\frac{\log\log X}{(\log X)^{4/5}}
   + O\!\left(\frac{X}{(\log X)^{4/5}}\right),
 \qquad C_B>0 .
\]
The estimate is uniform in B; even the union of misses over **all** such B has density zero. Every multiple of 9 works, as does every multiple of 15. In particular this works deep inside the usual hard class: choose B divisible by 35, such as 455, so N≡1 mod 840. It does not assert infinitely many prime values.

## Construction and the exact menu

If 23|U then 23|N,K, and
\[
 4/N-1/K=23/(NK)=1/T,\qquad T=NK/23>K.
\]
Use (K,T+1,T(T+1)). Otherwise decompose m=2^v n with n odd, put Y=B^{2^v}, and for each d|n use L=Y^d+1. Since n/d is odd, L|U. Test the 81 possible values
\[
 w=2^a3^b L^c (U/L)^f,\qquad a,b,c,f\in\{0,1,2\}.
\]
There is no coprimality hypothesis: every w divides K². Only reductions modulo 23 are needed until a hit is known.

* If w≡17=−1/4, take
  \[
  (K,\ N(K+Nw)/23,\ (NK+K^2/w)/23).
  \]
* If w≡−K, take
  \[
  (K,\ N(K+w)/23,\ N(K+K^2/w)/23).
  \]

All numerators are divisible by 23 since N≡4K≠0. Calling the final two entries P,Q, in both cases
\[
 (23P-NK)(23Q-NK)=(NK)^2,
\]
which is exactly the required identity. Both exceed K as N>23. In the first case P/Q=Nw/K>1; in the second P/Q=w/K≠1, since w≡−K and K is a unit.

Write S={1,2,3,4,6,8,9,12,13,16,18}, the nonzero squares modulo 23. For a fixed U,L both reduced to the range 2,…,22, the complete list of L for which the 81 tests fail is:

| residue of U | failing L |
|---|---|
| U in S | S minus 1 |
| 5 or 14 | U only |
| anything else | none |

Neither residue 1 occurs since 23 does not divide B. The finite table is proved by the exhaustive 21×21 check in the script below. It shows that the menu misses exactly when **all** Y^d+1, d|n, are squares modulo 23, or all these numbers are the very same residue 5 or 14.

This is exact also for the larger menu consisting of arbitrary products of 2,3 and the integer cyclotomic factors Φ_{2d}(Y), d|n, each used 0,1,2 times. Indeed the 81 products are among them, and
\(Y^d+1=\prod_{e|d}\Phi_{2e}(Y)\).
In the square case induction on divisors puts every factor in S, while both targets are nonsquares. In the constant case the same induction makes every factor except Y+1 congruent to 1, so the table with L=U already gives the full possibilities. This says nothing about the prime factors *inside* any of the cyclotomic values.

## How to read the obstruction from the exponent alone

Modulo 23 uniquely write \(Y=\sigma\,2^j\) with \(\sigma\in\{1,-1\}\) and \(1\le j\le10\), since 2 has order 11, and powering by 2 never loses the order-11 part. The sign distinguishes squares from nonsquares. Direct multiplication gives
\[
 E_+=\{1,3,8,10\}=\{\pm1,\pm3\},\qquad E_-=\{3,4,6,9,10\},
\]
where \(E_\sigma=\{i\in(\mathbb Z/11)^*:1+\sigma 2^i\in S\}\). Exponents i=0 give 2, a square, for + and 0 for − (the singular exit).

* For σ=+, a miss occurs if and only if either:
  1. Y is 4 or 13 modulo 23 and every prime factor of n is 1 mod 11, or
  2. j belongs to E_+, and all prime factors of n are 0,±1 mod 11, except possibly **one occurrence** of a prime p with jp mod 11 in E_+. This exception, if outside 0,±1, must be in ±3 when j=±1 and ±4 when j=±3.
* For σ=−, a miss occurs if and only if \(\{jd\bmod11:d|n\}\subseteq E_-\); in particular 11∤n and at most **four prime occurrences** of n are outside 1 mod 11.

To see this, a constant 5 or 14 requires Y=4 or 13, both of order 11, and d≡1 for every d|n. For the square case with σ=+, discard all prime factors 11 as their divisors contribute exponent 0, already harmless. Pass to the quotient of the multiplicative group modulo 11 by ±1. The permitted set has just two points in a group of prime order 5. Start at the image of j, and on each prime occurrence p replace the reachable set A by \(A\cup pA\). Every p outside ±1 increases its size by at least one while A is a nonempty subset of those two points. This proves the bound and the converse follows directly. For σ=−, no nonempty subset of E_- can be stable under multiplication by a nonidentity residue: E_- contains no opposite pair and is not a coset of the order-5 subgroup (it contains both squares and nonsquares). Hence at most four increases are possible. Both descriptions count multiplicity and use no distribution assumption.

For 9|m: the square case is excluded by two occurrences of 3. In the negative case no j has j,3j,9j all in E_- (check its five entries). For 15|m use j,3j,5j,15j in the same way.

## Density and the leading constant

For density one alone it suffices to observe that a miss has at most four prime occurrences outside the residues 0,±1 mod 11 amongst the odd prime divisors of m. The sum of reciprocals of odd primes outside these residues diverges. For any fixed finite subset F of such primes, divisibility of uniform integers is independent in the density limit by the Chinese remainder theorem, with mean \(\mu=\sum_{p\in F}1/p\) and variance at most μ for the number present. The upper density of misses is at most \(\mu/(\mu-4)^2\) when μ>4. Let μ tend to infinity. This argument is independent of B and v.

For the sharper count use Chang–Martin, [The smallest invariant factor of the multiplicative group](https://arxiv.org/pdf/1908.00035), Theorems 3.4 and 3.6, and the fixed-modulus prime number theorem with partial summation, e.g. [Elsholtz–Tao](https://arxiv.org/pdf/1107.1010), (A.13)–(A.14). All moduli are fixed.

Let A(x) count integers whose primes are 11 or congruent to ±1 mod 11; these integers are automatically odd. Then
\[
 A(x)= C x(\log x)^{-4/5} (1+O((\log x)^{-1/4})),\quad
 C=\frac{11}{10\,\Gamma(1/5)}
 \lim_{s\downarrow1}\zeta(s)^{-1/5}
   \prod_{p\equiv\pm1\bmod11}(1-p^{-s})^{-1}>0 .
\]
Positivity follows also from Mertens in these fixed classes by taking logarithms of the products. For each v with σ=+ and j in E_+, the count of failing n≤x is exactly \(A(x)+\sum_{p\in T, p\le x}A(x/p)\), where T is the set of primes in ±3 or in ±4 as specified above, respectively. There is no overcount since the exceptional prime occurrence is unique. For p≤√x replacing \((\log(x/p))^{-4/5}\) by \((\log x)^{-4/5}\) inside the main term incurs \(O(x/(\log x)^{4/5})\) in total, by \(\sum_{p\le\sqrt x}(\log p)/p=O(\log x)\). For larger p reverse the summation, using
\(\sum_{a\le\sqrt x,\ a\text{ counted by }A}1/a\ll(\log x)^{1/5}\)
by partial summation, and \(\pi(x/a)\ll x/(a\log x)\) on that range. Thus the displayed count is
\[
 \frac C5 x(\log x)^{-4/5}\log\log x
    + O(x(\log x)^{-4/5})
\]
by the reciprocal prime sum in T. In all other cases a miss permits at most four prime occurrences outside 1 mod 11 (and no factor 11). The bound \(O(x(\log\log x)^4/(\log x)^{9/10})\) follows by the same split and induction: start from Theorem 3.4 for class 1, and for each added exceptional prime bound the additional count by \(\sum_{p\le x} A_{i-1}(x/p)\) with \(A_{i-1}\) allowing i−1 exceptions. For large p use partial summation as above. This bound is \(O(x/(\log x)^{4/5})\).

Finally take \(x=X/2^v\), summing over \(v\le \frac12\log_2 X\). Replacing log x by log X and log log x by log log X in the main terms costs at most the stated error since \(\sum v2^{-v}<\infty\). The tail is \(O(\sqrt X)\). Hence
\[
 C_B=\frac C5\sum_{v\ge0:\,\sigma_v=+,\ j_v\in E_+}2^{-v}.
\]
This constant is positive because \(j_{v+1}=2j_v\bmod11\), 2 has order 10 modulo 11, and the sign is positive for v≥1. All dependence is through the 20 allowable base residues, so the estimate is uniform.

## Reproducible verification

The first loop checks all 441 entries of the finite obstruction table. The remaining loops compare the characterization to the menu and verify the ordered minimum, distinctness and exact reciprocal identity for 40,000 test inputs. The proof for all exponents does not rely on sampling.

```python
from itertools import product
from functools import lru_cache

Q=23
S={i*i%Q for i in range(1,Q)}
E={sg:{j for j in range(1,11) if (1+sg*pow(2,j,Q))%Q in S} for sg in [1,-1]}
assert E=={1:{1,3,8,10}, -1:{3,4,6,9,10}}
@lru_cache(None)
def choice(u,l):
    t=u*pow(l,-1,Q)%Q
    for e in product(range(3),repeat=4):
        a,b,c,d=e
        w=(2**a*3**b*l**c*t**d)%Q
        if w==17 or w==(-6*u)%Q:return e
for u in range(2,Q):
    misses={l for l in range(2,Q) if choice(u,l)==None}
    assert misses==(S-{1} if u in S else {u} if u in {5,14} else set())
def components(m):
    n=m
    while n%2==0:n//=2
    return m//n,n
def primes(n):
    p=3
    while p*p<=n:
        while n%p==0:yield p;n//=p
        p+=2
    if n>1:yield n
def predicted(B,m):
    v,n=components(m)
    y=pow(B,v,Q)
    sg=1 if y in S else -1
    j=next(i for i in range(1,11) if sg*pow(2,i,Q)%Q==y)
    rs=[p%11 for p in primes(n)]
    if sg>0:
        z=[r for r in rs if r not in {0,1,10}]
        return ((y in {4,13} and all(r==1 for r in rs)) or
            (j in E[1] and (not z or len(z)==1 and j*z[0]%11 in E[1])))
    A={j}
    for r in rs:A|={r*a%11 for a in A}
    ok=A<=E[-1]
    if ok:assert sum(r!=1 for r in rs)<=4
    return ok
def try_shift(B,m):
    v,n=components(m)
    y=pow(B,v,Q)
    u=(pow(y,n,Q)+1)%Q
    if not u:return ('singular',)
    for d in range(1,n+1,2):
        if n%d:continue
        e=choice(u,(pow(y,d,Q)+1)%Q)
        if e is not None:return (v*d,e)
def witness(B,m,c):
    N=24*B**m+1
    K=(N+23)//4
    if len(c)==1:
        x=N*K//23
        return K,x+1,x*(x+1)
    s,(a,b,e,f)=c
    L=B**s+1
    U=B**m+1
    w=2**a*3**b*L**e*(U//L)**f
    assert K*K%w==0
    if w%23==17:
        return K,N*(K+N*w)//23,(N*K+K*K//w)//23
    return K,N*(K+w)//23,N*(K+K*K//w)//23
miss=win=sing=0
for B in range(2,22):
    for m in range(1,2001):
        c=try_shift(B,m)
        assert (c is None)==predicted(B,m)
        if c is None:miss+=1;continue
        if len(c)==1:sing+=1
        N=24*B**m+1
        x,y,z=witness(B,m,c)
        assert 0<x<min(y,z) and y!=z
        assert N*(x*y+x*z+y*z)==4*x*y*z
        win+=1
print('wins, incl singular, misses:', win,sing,miss)
```

Output: 36,373 successes, including 910 singular exits, and 3,627 misses. No mismatches or inexact identities.
