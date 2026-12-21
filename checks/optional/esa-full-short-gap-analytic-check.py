"""Finite algebraic checks for the analytic gap draft; not a PNT proof."""
from collections import Counter
from math import gcd, isqrt, lcm
from random import Random

# All 1024 labelled simple graphs on five vertices, all their edge subsets.
# Check rank-truncation signs and support-wise absolute forest bound.
V=range(5)
E=[(u,v) for u in V for v in V if u<v]
sizes=[]
for z in range(1<<len(E)):
    roots=list(V)
    def rep(u):
        while roots[u]!=u:
            u=roots[u]
        return u
    rank=0
    support=0
    for j,(u,v) in enumerate(E):
        if z>>j&1:
            support |= (1<<u)|(1<<v)
            a,b=rep(u),rep(v)
            if a!=b:
                roots[a]=b
                rank+=1
    sizes.append((rank,support,z.bit_count()))
for g in range(1<<len(E)):
    coeff=Counter()
    forests=Counter()
    z=g
    while True:
        k,s,d=sizes[z]
        coeff[k,s]+=(-1)**d
        if k==d:forests[k,s]+=1
        if z==0:break
        z=(z-1)&g
    for ks,b in coeff.items():
        assert 0<=(-1)**ks[0]*b<=forests[ks]
    pos=1 if g==0 else 0
    p=0
    for j in range(6):
        p+=sum(v for (k,s),v in coeff.items() if k==j)
        if j%2:assert p<=pos
        else:assert p>=pos
    assert p==pos

def div(n):
    for x in range(1,isqrt(n)+1):
        if n%x==0:
            yield x
            if x*x!=n:yield n//x

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def jacobi(x,y):
    ans=1;x%=y
    while x:
        while not x%2:
            x//=2
            if y%8 in (3,5):ans=-ans
        if x%4==y%4==3:ans=-ans
        x,y=y%x,x
    return ans if y==1 else 0

Y,B=32,20000
r,w=23,7
exps={}
for ell in range(2,B+1):
    if not prime(ell):continue
    d=1
    while ell**(d+1)<=B:d+=1
    exps[ell]=d
M=1
for ell,d in exps.items():
    if ell<=Y:M*=ell**d
R=r**exps[r]
F=M//R
p0=1+F*((w-1)*pow(F,-1,R)%R)
large=[ell for ell in exps if ell>Y]
sup=[((ell**d,),ell**d) for ell in large for d in range(1,exps[ell]+1)]
for i,ell in enumerate(large):
    if ell*ell>B:break
    for q in large[i+1:]:
        if ell*q>B:break
        sup.append(((ell,q),ell*q))
mask={}
for S,P in sup:
    classes=set()
    if len(S)==1:classes.add((S[0]-1,))
    for j in range(exps[r]+1):
        N=P*r**j
        for A in range(1,B//N+1):
            V=N*A+1
            for x in div(V):
                if (x+1)%A==0 and (V//x+1)%A==0:
                    classes.add(tuple(-x%m for m in S))
    mask[S]=classes

# For any odd CRT integer (primality is not needed for this endpoint check),
# each actual negative short denominator in the search range triggers a mask.
small_primes=[ell for ell in exps if ell<=Y]
def support(q):
    S=[]
    for ell in small_primes:
        while q%ell==0:q//=ell
    if q==1:return ()
    if prime(q):return (q,)
    sq=isqrt(q)
    if sq*sq==q and prime(sq):return (q,)
    ell=next(u for u in range(Y+1,sq+1) if q%u==0)
    assert prime(ell) and prime(q//ell)
    return (ell,q//ell)
S_cache=[()]*2+[support(q) for q in range(2,B+1)]
rng=Random(923)
cnt=0
for j in range(96):
    p=p0+M*rng.randrange(1,50000)
    assert p%R==w and p%F==1
    for q in range(2,B+1):
        a=(-p)%q
        if not a or gcd(a,q)!=1:continue
        b=pow(a,-1,q)
        if a*b not in (1,q+1):continue
        if jacobi(q,p)!=-1:continue
        S=S_cache[q]
        assert S and tuple(p%m for m in S) in mask[S]
        cnt+=1
print("All 1024 graph rank checks; covered",cnt,"actual short HJ masks")
