# Floor-menu checks and examples
16 December 2026. Python 3.9+, standard library only. Companion to `2026-12-16-persistent-farey-floor-roots.md`.

The pole example subtracts precisely squares divisible by 6 from a valid ordinary rule. The shifted radical example succeeds exactly at n=h²−1 for odd h≥3. Thus infinitely many sparse exceptions are possible in either direction. The script also exercises affine prime isolation, two rational-function denominators, variation of quotient helpers on either side of 1/2, and reduction of a quadratic algebra at odd primes. Finite examples do not prove the uniform estimates. The optional arbitrary-real-coefficient extension is not needed in these checks.

```python
from math import isqrt,gcd
from collections import Counter
from fractions import Fraction
def factor(n):
    d=2; F={}
    while d*d<=n:
        while n%d==0:
            F[d]=F.get(d,0)+1;n//=d
        d+=1
    if n>1:F[n]=1
    return F
def valid(n,x,y,z):
    return (min(x,y,z)>0 and len({x,y,z})==3 and
            all(v.denominator==1 for v in (x,y,z)) and
            4*x*y*z==n*(x*y+x*z+y*z))
N=100000
lost=[];thin=[];singular=0
for n in range(2,N+1):
    s=isqrt(n);t=n-s*s
    # Ordinary congruence n=0 mod 6, with a deliberately uncancelled pole.
    x=Fraction(n,2);z=2*n
    ok=t!=0 and valid(n,x,Fraction(2*n*t,3*t),z)
    if ok!=(n%6==0):lost.append(n)
    # Distinct sparse radical entry:
    # x=3n/2, y=n/2, z=3n/4+sqrt(n+1)-s-1.
    r=isqrt(n+1)
    if r*r==n+1 and valid(n,Fraction(3*n,2),Fraction(n,2),
                           Fraction(3*n,4)+r-s-1):thin.append(n)
    # Isolate one prime per exact radical, ignoring 2,3,5.
    # Forms n-1, n+3, 2n+1 with degrees 2,3,5.
    forms=(n-1,n+3,2*n+1);exception=False
    for i,L in enumerate(forms):
        F=factor(L)
        primes=[p for p,e in F.items() if p>5 and e==1]
        if primes:
            assert all(v%primes[0]!=0 for j,v in enumerate(forms) if i!=j)
        else:
            exception=True;h=a=b=1
            for p,e in F.items():
                if e==1:
                    assert p<=5;h*=p
                else:
                    if e%2:b*=p;e-=3
                    a*=p**(e//2)
            assert L==h*a*a*b**3 and 30%h==0
    singular+=exception
assert lost==[36*i*i for i in range(1,isqrt(N//36)+1)]
assert thin==[i*i-1 for i in range(3,isqrt(N+1)+1,2)]
print('pole losses, sparse radical successes, missing prime isolation',
      len(lost),len(thin),singular)
# Two examples for the small-denominator lemma on complete floor-sqrt cells.
for s in range(1,501):
    ts=range(2*s+1)
    good=[t for t in ts if Fraction(t*(t-1),s).denominator==1]
    assert len(good)==2*(2**len(factor(s)))+1
    good2=[t for t in ts if t and Fraction(s*s+1,t).denominator==1]
    assert good2==[d for d in range(1,2*s+1) if (s*s+1)%d==0]
print('floor-root cells',500)
# Evaluate varying quotient helpers with exponents 1/3 and 2/3 exactly.
def iroot3(n):
    x=1
    while (x*2)**3<=n:x*=2
    a,b=x,2*x
    while b>a+1:
        h=(a+b)//2
        if h**3<=n:a=h
        else:b=h
    return a
for X in [1000,8000,64000]:
    for j in [1,2]:
        vals=[n//iroot3(n**j) for n in range(X,2*X)]
        variation=sum(abs(a-b) for a,b in zip(vals,vals[1:]))
        mult=max(Counter(vals).values())
        scale=iroot3(X)**(3-j)
        assert variation<=20*scale and mult<=20*(X//scale)
        print('X, numerator of exponent, variation, multiplicity',
              X,j,variation,mult)
# A quotient may split into fields yet still be reduced.
# Check all elements of F_q[T]/(T^2-D) really have no nonzero nilpotent.
for q in [3,5,7,11]:
    for D in range(1,q):
        for a in range(q):
            for b in range(q):
                if not (a or b):continue
                x,y=a,b
                for j in range(1,12):
                    x,y=(x*a+D*y*b)%q,(x*b+y*a)%q
                    assert (x,y)!=(0,0)
print('split and nonsplit quadratic power checks passed')
```

Observed:

```text
pole losses, sparse radical successes, missing prime isolation 52 157 3279
floor-root cells 500
X, numerator of exponent, variation, multiplicity 1000 1 116 23
X, numerator of exponent, variation, multiplicity 1000 2 10 395
X, numerator of exponent, variation, multiplicity 8000 1 479 49
X, numerator of exponent, variation, multiplicity 8000 2 25 1800
X, numerator of exponent, variation, multiplicity 64000 1 1889 99
X, numerator of exponent, variation, multiplicity 64000 2 50 7349
split and nonsplit quadratic power checks passed
```
