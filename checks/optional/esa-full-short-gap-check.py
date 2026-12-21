"""Pocklington-certified separation of full Type II and short HJ search."""
from fractions import Fraction
from math import gcd, isqrt, lcm

def prime_small(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def char(x,p):
    return pow(x%p,(p-1)//2,p)

def hj(n,d):
    out=[]
    while d:
        t=(n+d-1)//d
        out.append(t); n,d=d,t*d-n
    assert n==1
    return out

p=132927920099560799294973091201
T=64;r=23;w=7;v=67
F=lcm(*range(1,T+1))//r
assert p%F==1 and F*F>p and p%r==w and p%v==v-1
left=F
fs=[x for x in range(2,T+1) if prime_small(x) and F%x==0]
for ell in fs:
    while left%ell==0:left//=ell
    a=23 if ell==2 else 2
    assert pow(a,p-1,p)==1 and gcd(pow(a,(p-1)//ell,p)-1,p)==1
assert left==1
# For any prime divisor d of p, these order conditions imply F | d-1.
# Thus d>F>sqrt(p), which proves p is prime.
assert [x for x in range(2,T+1) if prime_small(x) and char(x,p)==p-1]==[r]
b=(3*p+2)//23
trip=(2*b,6*p,3*b*p)
assert 23*b-3*p==2 and all(t>0 for t in trip) and len(set(trip))==3
assert sum(Fraction(1,u) for u in trip)==Fraction(4,p)
assert len(hj(p,r))==5 and char(r,p)==p-1
assert all(char(q,p)!=p-1 or len(hj(p,q))>3 for q in range(2,v))
assert char(v,p)==p-1 and len(hj(p,v))==2
words=[]
for x in range(2,T//2+1):
    for y in range(2,T//x+1):
        q=x*y-1
        if (p+x)%q==0:
            z=(p+x)//q
            if z>=2: words.append((x,y,z))
    for z in range(2,T//x+1):
        if (p+x+z)%(x*z)==0:
            y=(p+x+z)//(x*z)
            if y>=2:words.append((x,y,z))
assert all(x*y*z-x-z==p and char(x*y-1,p)!=p-1 for x,y,z in words)
print("Certified",p,"full Type II min",r,"short min",v,
      "bounded-pair HJ words",len(words),"all positive")
