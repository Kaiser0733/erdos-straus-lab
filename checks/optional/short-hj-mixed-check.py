"""Finite nonsquare check of the Bello-Hernandez/Benito/Fernandez family.
Run python3 short-hj-mixed-check.py (full) or append 10000000 (small).
Python 3.9+, standard library, keep assertions on. Distinct from ESA itself.
"""
from math import gcd, isqrt
import sys

def is_hit(n,x,y,z):
    return x%4==y%4==3 and min(x,y,z)>=1 and n==x*y*z-x-z

def find_hit(n):
    # x,y == 3 mod 4; z >= 1.
    # Since 1/(xy)+1/(yz)<=4/9, xyz < 2n.
    t=1
    while t**3 < 2*n:
        # Test an endpoint t (either x or z), and partner w.
        # n+t=(ty-1)w, y=3 mod 4, and t or w is 3 mod 4.
        W=n+t
        H=isqrt(W)
        for q in range(3*t-1,H+1,4*t):
            if W%q==0:
                w=W//q
                if t%4==3: return t,(q+1)//t,w
                if w%4==3: return w,(q+1)//t,t
        # The small factor may instead be w. w = -n mod t is only
        # necessary, so still check the exact congruence on its partner.
        for w in range(1+(-n-1)%t,H+1,t):
            if t%4!=3 and w%4!=3:continue
            if W%w==0 and (W//w+1)%(4*t)==3*t:
                y=(W//w+1)//t
                if t%4==3:return t,y,w
                return w,y,t
        # Test a central t. Both factors are -1 mod t; at least
        # one must be 0 mod 4 (the factor that determines x).
        if t%4==3:
            W=n*t+1
            for q in range(t-1,isqrt(W)+1,t):
                if W%q:continue
                u,v=(q+1)//t,(W//q+1)//t
                if u%4==3:return u,t,v
                if v%4==3:return v,t,u
        t+=1
    return None

def factors(v):
    for i in range(1,isqrt(v)+1):
        if v%i==0:
            yield i
            if i*i<v:yield v//i

def independent(n):
    # For a negative answer re-exhaust by the divisors, with
    # no arithmetic-progression shortcuts or orientations omitted.
    t=1
    while t**3 < 2*n:
        for q in factors(n+t):
            y,w=(q+1)//t,(n+t)//q
            if is_hit(n,t,y,w) or is_hit(n,w,y,t):return True
        if t%4==3:
            for q in factors(n*t+1):
                x,z=(q+1)//t,((n*t+1)//q+1)//t
                if is_hit(n,x,t,z):return True
        t+=1
    return False

def check(N,H=512000,P=15):
    # (x,y)=(4u-1,4v-1), R=(xy-1)/4.
    # n=1+8j is hit iff 2j+u = 0 mod R for some u,v.
    # Filter small R only; direct scan handles every survivor.
    # j=j0+P*i splits the memory, not the mathematical test.
    bases=set(range(P))
    rows=[]
    for u in range(1,(H+1)//3+1):
        # R=(4u-1)v-u starts at 3u-1 for v=1.
        for R in range(3*u-1,H+1,4*u-1):
            if 2*P%R==0:
                bases={j for j in bases if (2*j+u)%R}
            elif R%2 or u%2==0:
                rows.append((R,u))
    total=squares=0
    misses=[]
    print("Bases",sorted(bases),"; marker rows",len(rows),flush=True)
    for j0 in sorted(bases):
        n0=1+8*j0
        if n0>N:continue
        size=1+(N-n0)//(8*P)
        live=bytearray([1])*size
        for R,u in rows:
            g=gcd(R,2*P)
            s=-2*j0-u
            if s%g:continue
            m=R//g
            r=s//g * pow(2*P//g,-1,m)%m
            if r<size:live[r::m]=bytes(1+(size-1-r)//m)
        i=live.find(1)
        while i!=-1:
            n=n0+8*P*i
            if isqrt(n)**2==n:squares+=1
            else:
                total+=1
                witness=find_hit(n)
                if witness:
                    assert is_hit(n,*witness)
                else:
                    assert not independent(n)
                    misses.append(n)
            i=live.find(1,i+1)
        print("Through base",j0,":",total,"nonsquares;",len(misses),"misses so far",flush=True)
    assert squares==(isqrt(N)+1)//2
    print("Square survivors",squares,"; nonsquares",total)
    print("Nonsquare mixed misses:",sorted(misses))
    return sorted(misses)

def ordinary_types(n):
    # Called only on mixed misses, so no length-two n+1 case.
    kinds=set()
    t=2
    while t**3<=2*n:
        for q in factors(n+t):
            if (q+1)%t:continue
            y,z=(q+1)//t,(n+t)//q
            if min(t,y,z)<2:continue
            assert t*y*z-t-z==n
            if y%4==0:kinds.add("Y")
            if t%4==0 or z%4==0:kinds.add("X")
        for q in factors(n*t+1):
            if (q+1)%t:continue
            x,z=(q+1)//t,((n*t+1)//q+1)//t
            if min(x,t,z)<2:continue
            assert x*t*z-x-z==n
            if t%4==0:kinds.add("Y")
            if x%4==0 or z%4==0:kinds.add("X")
        t+=1
    return "".join(sorted(kinds)) or "-"

MIXED_MISSES=[105,465,585,801,2641,2929,2961,3705,4785,4945,9529,13041,13465,14841,18825,25305,35961,60385,111969,156961,248521,698569,1116801,1126945,1243089,1618521,5233041,7288425,8332305]

if __name__=="__main__":
    N=int(sys.argv[1]) if len(sys.argv)>1 else 12_600_000_000
    for n in range(9,5000,8):
        h=find_hit(n)
        assert bool(h)==independent(n)
        if h:assert is_hit(n,*h)
    results=check(N)
    if N<=12_600_000_000:
        assert results==[n for n in MIXED_MISSES if n<=N]
    for n in results:
        print("ordinary",n,ordinary_types(n))
