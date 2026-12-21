"""Verify the [12.6B+1,126B] short-negative-CF certificates.
Python 3.9+, standard library. Usage: script.py witnesses.json [--arithmetic-only].
The full default run constructs its own 2520 wheel, no original solver needed.
"""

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
def referee_wheel(N,H,base=2520,lower=1):
    Q=referee_rows(H)
    direct={k:Q[k] for k in Q if base%k==0}
    classes=[r for r in range(1,base,8)
             if not any(r%k in S for k,S in direct.items())]
    delayed=[]
    for R,S in Q.items():
        if R in direct:continue
        D=gcd(R,base); step=R//D; inv=pow(base//D,-1,step)
        delayed.append((R,S,D,step,inv))
    assert sum(map(len,Q.values()))==101798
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

def jacobi_fact(q,n):
    c=n; r=1; t=2
    while t*t<=c:
        e=0
        while c%t==0:c//=t;e+=1
        if e:
            if q%t==0:return 0
            if e%2:r*=1 if pow(q%t,(t-1)//2,t)==1 else -1
        t=3 if t==2 else t+2
    if c>1:
        if q%c==0:return 0
        r*=1 if pow(q%c,(c-1)//2,c)==1 else -1
    return r

def value(ds):
    u=ds[-1];v=1
    for d in reversed(ds[:-1]):u,v=d*u-v,u
    return u,v

def eq(n,t):
    x,y,z=t
    return min(t)>0 and len(set(t))==3 and 4*x*y*z==n*(x*y+x*z+y*z)

def make(n,ds):
    if len(ds)==2:
        r=ds[1]
        while r%2==0:r//=2
        assert r%4==3 and (n+1)%r==0
        h=(r+1)//4;b=(n+1)//r
        return (h*b,n*h,n*h*b)
    z,y,x=ds
    assert n==x*y*z-x-z
    if y%4==0:
        h=y//4
        return (h*x*z,n*h*x,n*h*z)
    if z%4==0 or y%4==3 and z%4==3:
        z,x=x,z
    if x%4==0:
        h=x//4;b=y*z-1
        return (h*b,n*h*y,n*h*y*b)
    assert x%4==y%4==3,(n,ds)
    h=(x*y-1)//4;b=y*z-1
    return (h*z,h*z*b,n*h*b)

def expansion(n,q):
    out=[]
    while q:
        k=1+(n-1)//q
        assert k>=2
        out.append(k);n,q=q,k*q-n
    return out

from pathlib import Path
import sys,json,time
if not __debug__:raise RuntimeError("Run without -O.")

def check_arithmetic(data):
    assert (data["lower"],data["upper"],data["h_cap"])==(12600000001,126000000000,6000)
    rows=data["witnesses"]
    seen={}
    for n,q,ds in rows:
        assert type(n) is int and type(q) is int and all(type(d) is int for d in ds)
        assert data["lower"]<=n<=data["upper"] and n%8==1 and n not in seen
        assert 0<q<n and (len(ds) in (2,3)) and min(ds)>=2
        assert jacobi_fact(q,n)==-1 and value(ds)==(n,q)
        assert eq(n,make(n,ds))
        seen[n]=(q,ds)
    assert len(seen)==1094
    print("positive short triples checked",len(seen),flush=True)
    return seen

def check_everything(data,seen):
    span=12_600_000_000
    found=[]
    for seg in range(1,10):
        lo,hi=seg*span+1,(seg+1)*span
        S,C=referee_wheel(hi,data["h_cap"],2520,lo)
        assert S==(isqrt(hi)+1)//2-(isqrt(lo-1)+1)//2
        assert C==sorted(n for n in seen if lo<=n<=hi)
        found.append((S,len(C)))
        print("full verification segment",seg,S,len(C),flush=True)
    assert sum(a for a,_ in found)==121357 and sum(b for _,b in found)==1094
    print("all tenfold-tail nonsquares have a verified short hit",flush=True)

if __name__=="__main__":
    data=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    seen=check_arithmetic(data)
    if len(sys.argv)<3 or sys.argv[2]!="--arithmetic-only":
        check_everything(data,seen)
