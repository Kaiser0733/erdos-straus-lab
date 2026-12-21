# Finite verification: hard-progression menu optima
16 December 2026. Python 3.9+, no external dependencies. Companion to `2026-12-16-persistent-farey-hard-menu-optima.md`. This finite calculation is used only in the upper bounds beyond L=3 and for numerical illustrations. Its exhaustiveness requires the polynomial shape, local density and interpolation arguments of the companion note.

The first two rows print the prime, the sorted evaluation counts at exponents 1,2,3, and all fully covered nonsquare first digits. The optimization rows print the best upper bound followed by the numbers of full 11 and 13 digits. The final seven rows print digit, example prime in the class 1 mod 840, and the three denominators. The assertion at each example verifies the identity by integer cross-multiplication. Nonsquare digits are selected by Euler’s criterion; all interpolating expressions use exact rational arithmetic.

```python
from math import isqrt
from fractions import Fraction as F
from itertools import permutations
def factor(n):
    p=2;f={}
    while p*p<=n:
        while n%p==0:f[p]=f.get(p,0)+1;n//=p
        p+=1
    if n>1:f[n]=1
    return f
def triples(r,e):
    N=r**e
    for x in range(N//4+1,3*N//4+1):
        d=4*x-N;u=N*x;ds=[1]
        for p,a in factor(u).items():
            ds=[v*p**i for v in ds for i in range(2*a+1) if v*p**i<=u]
        for f in ds:
            if (f+u)%d or (u*u//f+u)%d:continue
            y,z=(f+u)//d,(u*u//f+u)//d
            if x>y or (x%r==y%r==z%r==0):continue
            assert 4*x*y*z==N*(x*y+x*z+y*z)
            yield (F(x,N),F(y,N),F(z,N))
def shapes(x,y,z):
    c=4*x-1
    if c.denominator==1 and c%4==3:
        for i in range(3):
            for j in range(3-i):
                k=(4*c*y-(1+c))/(1+c)**j
                if k<=0:continue
                def f(t,c=c,k=k,i=i,j=j):
                    U=t*(t+c)
                    P=k*t**i*(t+c)**j
                    return (t+c)/4,(U+P)/(4*c),(U+U*U/P)/(4*c)
                yield ('one',c,i,j,k),f
    c=1/(4*z-1);H=(1+c)/x;J=(1+c)/y
    if H+J==4:
        def f(t,c=c,H=H,J=J):return (t+c)/H,(t+c)/J,t*(t+c)/(4*c)
        yield ('two',c,H,J),f
    H=1/x;J=4-H;c=J*y-1
    if J>0 and c>0:
        def f(t,c=c,H=H,J=J):return t/H,(t+c)/J,t*(t+c)/(J*c)
        yield ('zero',c,H,J),f
def valid(Fn,t):
    x,y,z=Fn(t)
    assert 4*x*y*z==t*(x*y+x*z+y*z) and min(x,y,z)>0
    return all(u.denominator==1 for u in (x,y,z))
def full(r):
    ans={};counts=[]
    residues=[u for u in range(1,r) if pow(u,(r-1)//2,r)==r-1]
    pts={u:1+840*((u-1)*pow(840,-1,r)%r) for u in residues}
    for e in range(1,4):
        n=0
        for tri in triples(r,e):
            n+=1
            for t0 in set(permutations(tri)):
                for key,Fn in shapes(*t0):
                    assert Fn(1)==t0
                    for u,b in pts.items():
                        if all(valid(Fn,b+840*r*j) for j in range(5)):
                            ans.setdefault(u,(e,key))
        counts.append(n)
    return ans,counts
for r in (11,13):
    ans,cnt=full(r)
    print(r,cnt,sorted(ans))
    assert cnt==([9,15,180] if r==11 else [4,20,188])
    assert set(ans)==({7,8,10} if r==11 else {5,6,8,11})

for L in range(1,8):
    vals=[]
    for a in range(min(3,L)+1):
      for b in range(min(4,L-a)+1):
        q=(1-F(a,10))*(1-F(b,12))
        ub=1-q+(L-a-b)*max(F(1,20),q/16)
        vals.append((ub,a,b))
    best=max(vals);print('optimum',L,best)
    assert best[0]==1-(1-F(min(3,L),10))*(1-F(max(0,L-3),12))

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
for m,a,D in [(3,1,1),(1,1,3),(1,3,1)]:
    assert 4*m*a*D-1==11
    v=(-a*pow(D,-1,11))%11
    p=next(n for n in range(841,10**7,840) if n%11==v and prime(n))
    b=(p*D+a)//11
    x,y,z=m*a*b,p*m*D*a,p*m*D*b
    assert len({x,y,z})==3 and 4*x*y*z==p*(x*y+x*z+y*z)
    print(v,p,(x,y,z))
for v in (5,6,8,11):
    p=next(n for n in range(841,10**7,840) if n%13==v and prime(n))
    if v in (5,8):
        a,D=(1,5) if v==5 else (5,1)
        assert (p*D+a)%39==0
        b=(p*D+a)//39
        x,y,z=2*a*b,2*p*D*a,2*p*D*b
    else:
        f=7 if v==6 else 15
        assert (p+f)%104==0
        A=(p+f)//104;B=(p*(105//f)+1)//104
        x,y,z=26*A*B,26*A,26*p*B
    assert len({x,y,z})==3 and 4*x*y*z==p*(x*y+x*z+y*z)
    print(v,p,(x,y,z))
```

Observed:

```text
11 [9, 15, 180] [7, 8, 10]
13 [4, 20, 188] [5, 6, 8, 11]
optimum 1 (Fraction(1, 10), 1, 0)
optimum 2 (Fraction(1, 5), 2, 0)
optimum 3 (Fraction(3, 10), 3, 0)
optimum 4 (Fraction(43, 120), 3, 1)
optimum 5 (Fraction(5, 12), 3, 2)
optimum 6 (Fraction(19, 40), 3, 3)
optimum 7 (Fraction(8, 15), 3, 4)
10 4201 (1146, 12603, 4814346)
7 5881 (1604, 17643, 28299372)
8 26881 (7332, 80643, 65697164)
5 5881 (1508, 58810, 44342740)
6 21001 (15908308, 5252, 1653912754)
8 7561 (1940, 75610, 2933668)
11 9241 (1439308, 2314, 149445452)
```
