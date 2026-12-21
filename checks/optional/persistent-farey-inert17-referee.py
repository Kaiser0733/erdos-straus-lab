
"""Independent cap audit for inert-17: no K1/J2 swap or minimal-shift argument.
The main proof uses a stdlib verifier; this second program uses SymPy factorization
only to reproduce the 36 listed residual classes and their rational density caps.
"""
from math import gcd
from functools import lru_cache
from sympy import divisors as d_sym, factorint
from collections import Counter

M=4_084_080
RES=[48049,168169,231001,353809,416641,419329,539449,602281,639409,
     825049,1010689,1053361,1461769,1681681,1801801,1833049,1901761,
     1987441,2090089,2173081,2210209,2273041,2395849,2458681,2461369,
     2581489,2681449,2867089,3052729,3095401,3503809,3723721,3843841,
     3875089,3943801,4029481]

@lru_cache(None)
def ds(n):return [int(a) for a in d_sym(n)]

@lru_cache(None)
def complete_unbounded_shift_tables(m):
    """Enumerate actual shift divisors; s can exceed 2A here."""
    B=m//4
    fs=[(int(p),2*int(e)) for p,e in factorint(B).items()]
    dd=[(1,1)]
    for p,em in fs:
        dd=[(x*p**e,y*p**((e+1)//2)) for x,y in dd for e in range(em+1)]
    allowed={}
    def add(A,s):
        assert gcd(4*A,s)==1
        T=allowed.setdefault(4*A,set())
        T.add(-s%(4*A))
        T.add(-pow(s,-1,4*A)%(4*A))
    for d,A in dd:
        for s in ds(4*d+1):
            if s%4==3 and m%s!=0:add(A,s)
    for A in ds(B):
        for b in ds(A):
            c=A//b
            if b>c or gcd(b,c)!=1:continue
            for s in ds(b+c):
                if s%4==3 and m%s!=0:add(A,s)
    return allowed

def solve(n,m):
    assert n%4==1 and gcd(n,m)==1
    for s in ds(m):
        if s%4!=3:continue
        k=(s+1)//4
        if any((4*n*d+1)%s==0 for d in ds(k*k)):return True
        for typ,H in ((0,(n+s)//4),(1,(s*n+1)//4)):
            B=gcd(H,m//4)
            for d in ds(B*B):
                t=d%s
                for e in range(3):
                    if (t+H)%s==0 or (typ==0 and (4*t+1)%s==0):return True
                    t=t*(H//B)%s
    return any(n%mod in Z for mod,Z in complete_unbounded_shift_tables(m).items())

assert not any(solve(n,M) for n in RES)
allhits={}
for n in RES:
    for d in range(2,6):
        hits=tuple(j for j in range(d) if solve(n+j*M,d*M))
        if hits:
            allhits[n]=(d,hits)
            break
    else:assert False,n
assert Counter(d for d,hs in allhits.values())=={2:12,3:22,5:2}
assert [r for r,(d,hs) in allhits.items() if len(hs)==d]==[231001,1461769,1833049,2090089,2461369,3095401,3723721]
assert allhits[231001]==(3,(0,1,2))
assert [r for r,(d,hs) in allhits.items() if d==5]==[48049,3503809]
print("Independent unswapped actual shift enumeration: residual caps and exact menu sizes agree.")
