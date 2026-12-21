from math import gcd, isqrt, lcm

p=7489057850139308557111896331146763203330335217490933149312612674677910543051049764749689723069660192001
T=232
r,w,v=223,27,239
M=lcm(*range(1,T+1))
A=M//r
assert A**2>p and (p-1)%A==0 and p%r==w and p%v==v-1

# All prime divisors of A are at most T, because A divides the lcm.
for ell in range(2,T+1):
    if A%ell or any(ell%d==0 for d in range(2,isqrt(ell)+1)):continue
    z={2:223,5:3,17:3}.get(ell,2)
    assert pow(z,p-1,p)==1
    assert gcd(pow(z,(p-1)//ell,p)-1,p)==1

def hj(n,q):
    ret=[]
    while q:
        a=(n+q-1)//q
        ret.append(a)
        n,q=q,a*q-n
    return ret

def candidates(q):
    m=(q+1)//4
    return [(a,c) for a in range(1,m+1) if m%a==0
              for c in range(1,m//a+1) if m%(a*c)==0 and gcd(a,c)==1
              and (p*c+a)%q==0]

for q in range(3,T+1,4):
    assert pow(q,(p-1)//2,p) in (1,p-1)
    if q==r:assert candidates(q)==[(7,8)]
    else:
        assert pow(q,(p-1)//2,p)==1
        assert not candidates(q)

def verify(q,a,c):
    b=(p*c+a)//q
    D=(q+1)//(4*a*c)
    assert q*b==p*c+a and q+1 == 4*D*a*c
    X,Y,Z=D*a*b,p*D*a*c,p*D*b*c
    assert len({X,Y,Z})==3
    assert 4*X*Y*Z==p*(X*Y+X*Z+Y*Z)
    return len(hj(p,q))
assert verify(r,7,8)==10
assert verify(v,1,1)==2
print("Certified prime and exact cuts: only ordinary modulus <=232 is 223, length 10; modulus 239 works at length 2")
