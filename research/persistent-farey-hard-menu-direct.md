# Direct divisor check of the full classes and a simpler seven-formula list
16 December 2026. Optional cross-check for `2026-12-16-persistent-farey-hard-menu-optima.md`. Same candidate result, not a separate discovery. This uses the elementary polynomial shapes in §2 of that note but **not** its enumeration on 11^e and 13^e. It gives a second way to check which digits can be covered by one formula in full.

## A simpler attaining list

All seven digits can be attained using only the ordinary identity
  q=4mab−1,     B=(b p+a)/q,     (x,y,z)=(m a B, p m b a, p m b B).
Use the following rows:

| q | m | a | b | condition within p≡1 mod 840 |
|---:|---:|---:|---:|---|
| 11 | 3 | 1 | 1 | p≡10 mod 11 |
| 11 | 1 | 1 | 3 | p≡7 mod 11 |
| 11 | 1 | 3 | 1 | p≡8 mod 11 |
| 39 | 2 | 1 | 5 | p≡5 mod 13 |
| 39 | 2 | 5 | 1 | p≡8 mod 13 |
| 39 | 5 | 1 | 2 | p≡6 mod 13 |
| 39 | 5 | 2 | 1 | p≡11 mod 13 |

For q=39 the factor 3 is automatic since p≡1 mod 3 and a+b is divisible by 3. Thus every prefix realizes the optimum in the companion note. The two mixed formulas there are alternatives for the last two rows.

## Direct necessary tests

Take M=840r for r=11 or 13 and n₀≡1 mod 840, n₀≡v mod r. For a polynomial triple covering this class in full, the integrality conditions apply at all positive n in n₀ mod M, by §4 of the companion note. Put m=M/4. The variables in the divisor tests are positive integers. It suffices for the upper bound to prove the tests **necessary**; the table supplies all required lower examples.

Two linear polynomials with one zero shift give x=n/H, y=(n+s)/J, z=n(n+s)/(Js), H+J=4. Infinite prime integrality makes 1/H an integer A, and then J=(4A−1)/A. Write s=a/b in lowest terms. In y=A(bn+a)/((4A−1)b) and z=A n(bn+a)/((4A−1)a), integrality at arbitrarily large primes forces b | A and a | A. Put A=dab. Then q=4dab−1 divides bn+a at all inputs; since q is coprime to b this forces q | M. This is test O.

Two positive equal shifts give x=(n+t)/H, y=(n+t)/J, z=n(n+t)/(4t) with H+J=4. Writing t=u/f in lowest terms, integrality of z at large primes forces u=1. Write x=c(f n+1), y=d(f n+1) with positive rationals c,d. Since 1/c+1/d=4f, and since x,y are integral throughout the progression, for G=gcd(f n₀+1,f M) we have cG,dG positive integers. Integrality of z on odd n implies 4 | G because M is divisible by 4. Write G=4g. Since (f,G)=1, we have G | M. Writing cG=h a,dG=h b with (a,b)=1 gives
  f h a b=g(a+b),
so ab | g and f | a+b. Thus 4ab | f n₀+1 and 4ab | M, test Linv.

For one linear polynomial write x=(n+t)/4 with t a positive integer ≡3 mod 4. Set G=gcd((n₀+t)/4,m). Use (1) in the companion note. If j=2 then i=0 and interchanging y,z puts us in j=0. Thus only j=0,1 are needed. Write d=2−i−j. At every odd prime dividing t, k is a unit, and
  n^d≡−k mod t.
Here congruences of a rational unit mean multiplication by its denominator inverse. For d=1,2 this forces t | M: if an odd prime dividing t did not divide M we could take n divisible by it; if a higher power is needed than occurs in M then the derivative of n^d is a unit and not every lift can qualify.

* For j=1, write k=a/b in lowest terms. We have ab | G. Indeed each of the two extra terms divided by 4 must be integral, and primes dividing a or b are absent from t. At each such prime take inputs with minimal valuation of (n+t)/4; when this valuation is positive, or when the prime is 2, the input n is a unit there. If the prime is odd and the minimum zero, one can also take n and n+t both units: either the progression already fixes a unit first digit, or at most two classes are forbidden. Thus integrality forces the claimed valuations. For d=0 we obtain t | a+b (L0). For d=1 we obtain t | b n₀+a (L1). In both cases 4ab | n₀+t and ab | m.
* For j=0, k is a positive integer divisible by 4 because k n^i must be divisible by 4 on all large prime inputs. Write k=4D. The other extra term is n^(2−i)(n+t)²/(4D), and after dividing by 4 it must be integral. The same minimal-valuation argument gives D | G². If d=0, t | 4D+1 (Z0). If d=1 or 2, t | n₀^d+4D (Z1 or Z2). In all cases D | m².

These conditions lead to the finite divisor search below, whose first two rows give only 7,8,10 at 11 and 5,6,8,11 at 13. For an extra numerical check the same necessary tests are executed at 17 and 19; those lines are not needed for the seven-entry optimum. No search over unbounded shift parameters remains.

## Python 3.9+ verification

```python
from math import gcd
from functools import lru_cache
@lru_cache(None)
def div(n):
    ds=[1];p=2
    while p*p<=n:
        e=0
        while n%p==0:n//=p;e+=1
        if e:ds=[d*p**i for d in ds for i in range(e+1)]
        p+=1
    if n>1:ds=ds+[d*n for d in ds]
    return tuple(ds)
def pairs(n):
    for a in div(n):
        for b in div(n//a):
            if gcd(a,b)==1:yield a,b
def direct(r,v):
    M=840*r;m=M//4
    n=1+840*((v-1)*pow(840,-1,r)%r)
    seen=set()
    for q in div(M):
        if q%4!=3:continue
        for a,b in pairs((q+1)//4):
            if (n*b+a)%q==0:seen.add('O')
    for a,b in pairs(m):
        for t in div(a+b):
            if (n*t+1)%(4*a*b)==0:seen.add('Linv')
            if (n+t)%(4*a*b)==0:seen.add('L0')
        for t in div(M):
            if (n+t)%(4*a*b)==0 and (b*n+a)%t==0:seen.add('L1')
    for D in div(m*m):
        for d in (0,1,2):
            for t in div(M if d else 4*D+1):
                if (n+t)%4 or ((n+t)//4)**2%D:continue
                if (n**d+4*D)%t==0:seen.add('Z'+str(d))
    return sorted(seen)
for r in [11,13,17,19]:
    answers={v:direct(r,v) for v in range(1,r)}
    print(r,{v:kinds for v,kinds in answers.items() if kinds})
    assert [v for v in answers if answers[v]]=={
       11:[7,8,10],13:[5,6,8,11],17:[3,6,10,11,12,14],19:[8,12,14,15,18]}[r]
def prime(n):
    from math import isqrt
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))
for q,m,a,b in [(11,3,1,1),(11,1,1,3),(11,1,3,1),
                 (39,2,1,5),(39,2,5,1),(39,5,1,2),(39,5,2,1)]:
    assert q==4*m*a*b-1
    r=11 if q==11 else 13
    digit=(-a*pow(b,-1,r))%r
    p=next(n for n in range(841,10**7,840) if n%r==digit and prime(n))
    assert (b*p+a)%q==0
    B=(b*p+a)//q
    x,y,z=m*a*B,p*m*b*a,p*m*b*B
    assert len({x,y,z})==3 and 4*x*y*z==p*(x*y+x*z+y*z)
    print(r,digit,p,(x,y,z))
```

Observed:

```text
11 {7: ['L1', 'Linv', 'O', 'Z0', 'Z1', 'Z2'], 8: ['L0', 'L1', 'O', 'Z0', 'Z1', 'Z2'], 10: ['L0', 'L1', 'Linv', 'O', 'Z0', 'Z1']}
13 {5: ['L1', 'O', 'Z1'], 6: ['L0', 'L1', 'Linv', 'O', 'Z0', 'Z1', 'Z2'], 8: ['L1', 'O', 'Z1'], 11: ['L0', 'L1', 'Linv', 'O', 'Z0', 'Z1', 'Z2']}
17 {3: ['L1', 'O', 'Z1'], 6: ['L1', 'O', 'Z1'], 10: ['L0', 'L1', 'Linv', 'Z0', 'Z1', 'Z2'], 11: ['L0', 'L1', 'Linv', 'O', 'Z0', 'Z1'], 12: ['L0', 'Linv', 'Z0'], 14: ['L0', 'L1', 'Linv', 'O', 'Z0', 'Z1', 'Z2']}
19 {8: ['L0', 'L1', 'Linv', 'O', 'Z0', 'Z1'], 12: ['L0', 'L1', 'Linv', 'O', 'Z0', 'Z1', 'Z2'], 14: ['L0', 'L1', 'Linv', 'O', 'Z0', 'Z1'], 15: ['L0', 'L1', 'Linv', 'O', 'Z0', 'Z1'], 18: ['L0', 'L1', 'Linv', 'O', 'Z0', 'Z1']}
11 10 4201 (1146, 12603, 4814346)
11 7 5881 (1604, 17643, 28299372)
11 8 26881 (7332, 80643, 65697164)
13 5 5881 (1508, 58810, 44342740)
13 8 7561 (1940, 75610, 2933668)
13 6 21001 (5385, 210010, 226180770)
13 11 9241 (2370, 92410, 10950585)
```
