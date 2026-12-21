"""Verify the explicit greedy-denominator sample (standard Python only)."""
from fractions import Fraction
from itertools import product
from math import isqrt, gcd, lcm, prod

def isprime(n):
    return n==2 or (n>2 and n%2 and all(n%d for d in range(3,isqrt(n)+1,2)))

def digits(a,b):
    row=[]
    while b:
        t=(a+b-1)//b
        assert t>=2
        row.append(t)
        a,b=b,t*b-a
    return tuple(row)

H=8
M=lcm(*range(1,H+1))
W=prod(r for r in range(H+1,4*H+1) if isprime(r))
p=1+M*((-4)*pow(M,-1,W)%W)
J=M*W
while not isprime(p):
    p+=J
assert p==1745831314081 and p%M==1 and p%(4*W)==4*W-3
K=(p+3)//4
f=(11,13,17,19,23,29,31,457)
assert prod(f)==K and all(isprime(r) for r in f)
D=[prod(r**e for r,e in zip(f,es)) for es in product(range(3),repeat=len(f))]
ans=[set(),set()]
for d in D:
    if d%3!=2:continue
    e=K*K//d
    assert e%3==2 and d!=e and d*e==K*K
    row1=K,(d+p*K)//3,p*((p*e+K)//3)
    row2=K,p*((d+K)//3),p*((e+K)//3)
    for i,row in enumerate((row1,row2)):
        assert row[0]==min(row) and len(set(row))==3
        assert sum(x%p==0 for x in row)==i+1
        assert sum(Fraction(1,x) for x in row)==Fraction(4,p)
        ans[i].add(tuple(sorted(row)))
assert tuple(map(len,ans))==(3240,1620)
for ex in product((0,1),repeat=2):
    v=29*prod(r**e for r,e in zip((13,19),ex))
    u=K//v
    assert u*v==K and u%3==v%3==2
    assert digits(p,4*v)==(u,(4*v+1)//3,3)
    assert digits(p,v)==(4*u,(v+1)//3,3)
    assert all(pow(q,(p-1)//2,p)==p-1 for q in (v,4*v,u))
    b=(p+u)//3
    assert tuple(sorted((K,K*b,p*v*b))) in ans[0]
    b=(v+1)//3
    assert tuple(sorted((K,p*u*b,p*K*b))) in ans[1]
print(p,K,tuple(map(len,ans)))
