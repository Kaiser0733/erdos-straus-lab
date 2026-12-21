"""An exact finite short-negative-continued-fraction check (Python 3.9+, stdlib).

Full run: python3 short-hj-check.py
Small run: python3 short-hj-check.py 1000000 400
Arithmetic progressions are crossed out by bytearray slicing, not random samples.
No primality test: scope is all n = 1 mod 8 up to the inclusive limit.
"""
from math import gcd, isqrt
import sys


def divs(n):
    for d in range(1,isqrt(n)+1):
        if n%d==0:
            yield d
            if d*d<n: yield n//d


def rows(B):
    for h in range(1,B//4+1):
        q=4*h-1
        for d in divs(h):
            yield q,(-d)%q
            yield q,(-pow(d,-1,q))%q
        q+=1
        for d in divs(q+1):
            if d%4==3: yield q,(-d)%q


def jacobi(x,n):
    assert n>0 and n%2
    sign=1
    x%=n
    while x:
        while x%2==0:
            x//=2
            if n%8 in (3,5): sign=-sign
        if n%4==x%4==3: sign=-sign
        n,x=x,n%x
    return sign if n==1 else 0


def digits(n,q):
    assert 0<q<n and gcd(n,q)==1
    out=[]
    while q:
        v=(n+q-1)//q
        assert v>=2
        out.append(v)
        n,q=q,v*q-n
    return tuple(out)


def witness(n):
    # Handle length 2 explicitly.
    for d in divs(n+1):
        if 0<d<n and jacobi(d,n)==-1:
            assert len(digits(n,d))==2
            return d
    # For length 3 write n = xyz-x-z, x,y,z >= 2. Thus xyz <= 2n,
    # so at least one of x,y,z is at most the integer cube root of 2n.
    t=2
    while t**3<=2*n:
        # Short endpoint x=t, up to reversing the word.
        # n+t=(ty-1)z. Check the smaller factor, in its required progression.
        W=n+t
        H=isqrt(W)
        for q in range(2*t-1,H+1,t):
            if W%q==0 and jacobi(q,n)==-1:
                y=(q+1)//t
                z=W//q
                assert y>=2 and z>=2 and digits(n,q)==(z,y,t)
                return q
        z0=2+(-n-2)%t
        for z in range(z0,H+1,t):
            if W%z==0:
                q=W//z
                if q>=2*t-1 and (q+1)%t==0 and jacobi(q,n)==-1:
                    y=(q+1)//t
                    assert t*y==q+1 and digits(n,q)==(z,y,t)
                    return q
        # Short central entry y=t. Both factors are -1 mod t; either has same sign.
        W=n*t+1
        for q in range(2*t-1,isqrt(W)+1,t):
            if W%q==0 and jacobi(q,n)==-1:
                x=(q+1)//t
                z=(W//q+1)//t
                assert x>=2 and z>=2 and digits(n,q)==(z,t,x)
                return q
        t+=1
    return None


def audit_small():
    # Exhaustive independent HJ enumeration on short inputs and all row implications.
    for n in range(9,2400,8):
        found=any(jacobi(q,n)==-1 and len(digits(n,q))<=3 for q in range(1,n))
        assert found==(witness(n) is not None)
        for q,r in rows(160):
            if n%q==r:
                assert found
    n=105
    below=[q for q in range(1,n) if gcd(q,n)==1 and len(digits(n,q))<=3]
    assert below==[1,2,53] and all(jacobi(q,n)==1 for q in below)
    assert digits(n,22)==(5,5,2,3) and jacobi(22,n)==-1

def run(N,B):
    assert N>=105 and B>=1
    bases=list(range(1,840,8))
    markers=sorted(set(rows(B)))
    for q,r in markers:
        if 840%q==0:
            bases=[a for a in bases if a%q!=r]
    count=0
    nonsquares=[]
    for a in bases:
        if a>N: continue
        length=(N-a)//840+1
        v=bytearray([1])*length
        for q,r in markers:
            g=gcd(q,840)
            if (r-a)%g: continue
            m=q//g
            u=(r-a)//g*pow(840//g,-1,m)%m
            if u<length:
                v[u::m]=bytes(1+(length-1-u)//m)
        j=v.find(1)
        while j!=-1:
            n=a+840*j
            count+=1
            if isqrt(n)**2!=n:
                nonsquares.append(n)
            j=v.find(1,j+1)
    assert count-len(nonsquares)==(isqrt(N)+1)//2
    print("Distinct progression rows:",len(markers),"wheel bases:",len(bases))
    print("Wheel survivors:",count,"nonsquares:",len(nonsquares),flush=True)
    misses=[]
    for n in sorted(nonsquares):
        q=witness(n)
        if q is None:
            misses.append(n)
        else:
            assert jacobi(q,n)==-1 and len(digits(n,q))<=3
    print("Nonsquare short-HJ misses:",misses)
    return misses


from collections import defaultdict
from math import gcd,isqrt
def referee_rows(H):
    Q=defaultdict(set)
    for d in range(1,H+1):
        for e in range(1,H//d+1):
            r=4*d*e-1
            Q[r].add((-d)%r)
            Q[r].add((-4*e)%r)
    for f in range(3,(4*H+1)//3+1,4):
        for g in range(3,(4*H+1)//f+1,4):
            r=f*g-1
            Q[r].add((-f)%r)
    return Q
def referee_wheel(N,H,base=1680,lower=1):
    Q=referee_rows(H)
    direct={k:Q[k] for k in Q if base%k==0}
    classes=[r for r in range(1,base,8)
             if not any(r%k in S for k,S in direct.items())]
    delayed=[]
    for R,S in Q.items():
        if R in direct:continue
        D=gcd(R,base); step=R//D; inv=pow(base//D,-1,step)
        delayed.append((R,S,D,step,inv))
    assert len(classes)==48 and sum(map(len,Q.values()))==101798
    count_square=0; hits=[]
    for a in classes:
        if a<lower:a+=((lower-a+base-1)//base)*base
        L=(N-a)//base+1
        if L<=0:continue
        seen=bytearray(L)
        for R,S,D,step,inv in delayed:
            for t in S:
                q,j=divmod(t-a,D)
                if j:continue
                i=q*inv%step
                if i<L: seen[i::step]=b"\x01"*((L-1-i)//step+1)
        i=seen.find(0)
        while i!=-1:
            n=a+base*i
            if isqrt(n)**2==n:count_square+=1
            else:hits.append(n)
            i=seen.find(0,i+1)
    return count_square,sorted(hits)


import time
start=time.monotonic()
SPAN=12_600_000_000
rc=0; squares=0; all_misses=[]
for seg in range(1,10):
    lo,hi=seg*SPAN+1,(seg+1)*SPAN
    S,C=referee_wheel(hi,6000,1680,lo)
    assert S==(isqrt(hi)+1)//2-(isqrt(lo-1)+1)//2
    rc+=len(C); squares+=S
    print("seg",seg,"residuals",S,len(C),"seconds",round(time.monotonic()-start,2),flush=True)
    out=[];miss=[]
    for n in C:
        q=witness(n)
        if q is None:miss.append(n)
        else:
            assert jacobi(q,n)==-1 and len(digits(n,q))<=3
            out.append((n,q,digits(n,q)))
    print("seg",seg,"complete",miss,round(time.monotonic()-start,2),flush=True)
    print("CERT",repr(out),flush=True)
    all_misses.extend(miss)
print("ALL DONE",squares,rc,all_misses,round(time.monotonic()-start,2),flush=True)
