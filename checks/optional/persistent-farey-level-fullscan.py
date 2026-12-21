"""Independent pure-Python scans of p<200,000,000, p=1 (mod 840).

Run: python3 script.py [limit] [level_limit]
No files are accessed. Default limit is exclusive; does NOT test ESA
nonexistence. Survivors are failures of the explicitly bounded searches.
"""
import sys
from math import isqrt,prod

W=840
def prime_sieve(n):
    sieve=bytearray(b"\x01")*(n+1)
    if n>=0:sieve[0]=0
    if n>=1:sieve[1]=0
    for q in range(2,isqrt(n)+1):
        if sieve[q]:
            i=q*q;sieve[i::q]=b"\x00"*((n-i)//q+1)
    return [q for q,ok in enumerate(sieve) if ok]

def progression_primes(bound):
    # Lower end is nonnegative i, upper end enforces W*i+1 < bound.
    npts=(bound-2)//W+1
    if npts<=1:return []
    sieve=bytearray(b"\x01")*npts
    sieve[0]=0
    for q in prime_sieve(isqrt(bound-1)):
        if W%q==0:continue
        i=(-pow(W,-1,q))%q
        start=(q*q-1+W-1)//W
        if i<start:i+=(start-i+q-1)//q*q
        if i<npts:sieve[i::q]=b"\x00"*((npts-1-i)//q+1)
    return [i for i,ok in enumerate(sieve) if ok]

def factor(n,primes):
    out=[]
    for q in primes:
        if q*q>n: break
        e=0
        while n%q==0:
            n//=q; e+=1
        if e: out.append((q,e))
    if n>1:out.append((n,1))
    return out

def factors_in_progression(indexes,K,primes):
    A=4*K*W;B=4*K+1
    if len(indexes)<600:
        return [(i,factor(A*i+B,primes)) for i in indexes]
    upto=indexes[-1]+1
    rem={i:(A*i+B,[]) for i in indexes}
    for q in primes:
        if q*q>=A*upto+B:break
        if A%q==0:
            if B%q:continue
            where=indexes
        else:
            start=-B*pow(A,-1,q)%q
            where=range(start,upto,q)
        for i in where:
            rec=rem.get(i)
            if rec is None:continue
            v,fac=rec
            if v%q:continue
            e=0
            while v%q==0:
                v//=q;e+=1
            fac.append((q,e));rem[i]=(v,fac)
    for v,fac in rem.values():
        if v>1:fac.append((v,1))
    return [(i,rem[i][1]) for i in indexes]

def residues(fac,g):
    vals={1%g}
    for q,e in fac:
        vals={x*pow(q,i,g)%g for x in vals for i in range(e+1)}
    return vals

def least_ordinary_core(p,m):
    for a in range(1,isqrt((p-1)//(4*m))+1):
        g=4*m*a
        v=p+4*m*a*a
        r=isqrt(v)
        for d in range((-1)%g,r+1,g):
            if v%d==0:return True
        for d in range((-p)%g,r+1,g):
            if d and v%d==0 and (v//d+1)%g==0:return True
    return False

def verify_square_core(indexes):
    found={}
    for i in indexes:
        p=1+W*i
        for m in (1,2,3,5,6,7,10,11,13):
            if least_ordinary_core(p,m):
                if m>1: found[p]=m
                break
        else:found[p]=None
    return found

def verify_levels(indexes,bound,limit):
    primes=prime_sieve(isqrt(4*limit*(bound-1)+1))
    unresolved=list(indexes)
    for K in range(1,limit+1):
        H=prod(q**(e//2) for q,e in factor(K,primes))
        G=4*K//H
        M={(-r)%G for r in residues(factor(4*K+1,primes),G)}
        possibleO=[i for i in unresolved if (W*i+1)%G not in M]
        old=unresolved
        unresolved=[i for i,F in factors_in_progression(possibleO,K,primes)
                    if (G-1) not in residues(F,G)]
        if len(old)!=len(unresolved):
            print("level",K,"remaining",len(unresolved),
                  [1+W*i for i in unresolved] if len(unresolved)<=20 else "...",
                  flush=True)
        if not unresolved:
            return K,[1+W*i for i in old]
    return None,[1+W*i for i in unresolved]

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Run without -O")
    bound=int(sys.argv[1]) if len(sys.argv)>1 else 200_000_000
    limit=int(sys.argv[2]) if len(sys.argv)>2 else 144
    I=progression_primes(bound)
    print("eligible primes",len(I),flush=True)
    L=verify_levels(I,bound,limit)
    print("level result",L,flush=True)
    cores=verify_square_core(I)
    print("m=1 exceptions and minimal observed cores",cores,flush=True)
    if bound==200_000_000 and limit>=144:
        assert len(I)==57840
        assert L==(144,[1726201])
        assert cores=={3361:5,31081:3,291481:2,1093681:2,1312921:2,
                       2084041:2,2476321:2,3622081:2}
