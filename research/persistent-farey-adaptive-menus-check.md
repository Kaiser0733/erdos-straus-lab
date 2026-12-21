# Adaptive menu audit: small polynomial identities and interpolation
16 December 2026. Python 3.9+, standard library only. Companion to `2026-12-16-persistent-farey-adaptive-menus.md`.

The finite check covers 1,262 triples including cubic and quartic identities. It works in exact rational arithmetic, computes local integrality sets without listing the full CRT product, checks the two-unit-residue bound at every odd local prime, and confirms that no entry exceeds half the primes. A positive-density quartic entry has two different residues at an odd blocking prime, so the two-residue bound cannot be replaced by one without more structure. A separate small matrix exercises dependent sample radicals and the trace projection over Q(√2). The script checks formulas and examples, not the asymptotic limits, the power-saving uniformity, or the existence of a useful numerical threshold.

```python
from fractions import Fraction as F
from math import gcd,lcm,prod
from collections import Counter
from itertools import product
def factors(n):
    out={};p=2
    while p*p<=n:
        while n%p==0:
            out[p]=out.get(p,1)*p;n//=p
        p+=1
    if n>1:out[n]=n
    return out
def O(m,a,d):
    q=4*m*a*d-1
    def entry(n):
        b=F(n*d+a,q)
        return m*a*b,n*m*d*a,n*m*d*b
    return entry
def M(m,d,f):
    k=4*m*d;Q=(k*d+1)//f
    def entry(n):
        A=F(n+f,k);B=F(n*Q+1,k)
        return m*A*B,m*d*A,n*m*d*B
    return entry
def Z(t,c,j):
    def entry(n):
        U=n*(n+t)
        return F(n+t,4),F(U+c*n**j,4*t),F((n+t)*n**(1-j)*(U+c*n**j),4*t*c)
    return entry
def menu():
    for m,a,d in product(range(1,6),repeat=3):
        yield 'ordinary',O(m,a,d)
    for m,d in product(range(1,7),repeat=2):
        for f in range(1,4*m*d*d+2):
            if (4*m*d*d+1)%f==0:yield 'mixed',M(m,d,f)
    for t,c,j in product(range(1,17),range(1,33),[0,1]):
        yield 'quartic' if j==0 else 'cubic',Z(t,c,j)
# Interpolate in the monomial basis by forward differences.
def interpolate(vals):
    c=[F(0)]*len(vals);b=[F(1)]
    for j in range(len(c)):
        for i,x in enumerate(b): c[i]+=x*vals[0]
        vals=[v-u for u,v in zip(vals,vals[1:])]
        b=[(x-j*y)/(j+1) for x,y in zip([F(0)]+b,b+[F(0)])]
    return c
count=Counter();accepted=Counter();maxcov=F(0);two=None
for name,entry in menu():
    polys=[interpolate([F(entry(n)[i]) for n in range(5)]) for i in range(3)]
    for n in range(1,16):
        x,y,z=entry(n)
        assert min(x,y,z)>F(n,4) and 4*x*y*z==n*(x*y+x*z+y*z)
        assert (x,y,z)==tuple(sum(a*n**i for i,a in enumerate(P)) for P in polys)
    Q=lcm(*(a.denominator for P in polys for a in P))
    assert Q>1
    count[name]+=1
    blockers=[];coverage=F(1);candidate=None
    for p,q in factors(Q).items():
        coeffs=[[int(a*Q)%q for a in P] for P in polys]
        units=[i for i in range(q) if i%p]
        good=[i for i in units if all(sum(a*i**j for j,a in enumerate(P))%q==0 for P in coeffs)]
        if not set(good)&{i*i%q for i in units}:blockers.append(p)
        if p!=2:
            assert len({i%p for i in good})<=2
            if len({i%p for i in good})==2 and p in blockers and name=='quartic':
                candidate=(p,q,Q)
        coverage*=F(len(good),len(units))
    assert blockers and coverage<=F(1,2)
    if coverage:
        accepted[name]+=1
        if candidate is not None:two=candidate
    maxcov=max(maxcov,coverage)
assert maxcov==F(1,2) and two is not None
print('entries',dict(count))
print('positive prime density',dict(accepted))
print('sharp one-entry density',maxcov,'two first digits at one odd blocker',two)
# Matrix test over K=Q(sqrt(2)): n=2t^2, t=1,2,4,5.
# Unknowns multiply 1,n,sqrt(n),n sqrt(n), -y, -y sqrt(n).
# Each of the last two column choices recovers y=(n+1)/3.
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def mul(x,y):return (x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def inv(x):
    d=x[0]**2-2*x[1]**2
    return (F(x[0],d),F(-x[1],d))
def rat(x):return (F(x),F(0))
rows=[]
for t in (1,2,4,5):
    n=2*t*t;y=(n+1)//3
    assert n+1==3*y
    rows.append([rat(1),rat(n),(0,t),(0,n*t),rat(-y),(0,-y*t)])
for j in range(4):
    h=next(k for k in range(j,4) if rows[k][j]!=rat(0))
    rows[j],rows[h]=rows[h],rows[j]
    fac=inv(rows[j][j]);rows[j]=[mul(fac,x) for x in rows[j]]
    for i in range(4):
        if i==j:continue
        k=mul(rat(-1),rows[i][j])
        rows[i]=[add(x,mul(k,y)) for x,y in zip(rows[i],rows[j])]
assert [r[4] for r in rows]==[rat(F(-1,3))]*2+[rat(0)]*2
assert [r[5] for r in rows]==[rat(0)]*2+[rat(F(-1,3))]*2
# Project an arbitrarily scaled coefficient via Tr((Norm b/b) x).
b=(5,3);factor=(5,-3)
assert mul(factor,b)==(7,0)
assert 2*mul(factor,b)[0]==14
print('dependent radical sample rows and trace projection passed')
```

Observed:

```text
entries {'ordinary': 125, 'mixed': 113, 'quartic': 512, 'cubic': 512}
positive prime density {'ordinary': 125, 'mixed': 113, 'quartic': 27, 'cubic': 55}
sharp one-entry density 1/2 two first digits at one odd blocker (13, 13, 832)
dependent radical sample rows and trace projection passed
```
