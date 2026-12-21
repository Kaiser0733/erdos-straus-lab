"""Complete square-core test for all six hard classes, p<5e9.

Standard library only. Estimated time 20--30 s on the development environment.
The congruence screen records only proven constructive hits. Every other prime
gets the exact finite side test. Reported misses have complete divisor checks
and ordinary witnesses with their minimal ordinary squarefree cores.
"""
from math import isqrt,gcd
import time
if not __debug__:raise RuntimeError("Run without -O")
W=840; R=1
BOUND=5_000_000_000
EXPECTED={
    1:(1223412,959,[3361,31081,291481,1093681,1312921,2084041,2476321,3622081]),
    121:(1223529,873,[7681,51361,197521,217681,231961,290761,6193441]),
    169:(1222641,457,[225289,711649]),
    289:(1223365,449,[18133369]),
    361:(1222891,931,[58321,167521,285121,370801,1456921]),
    529:(1223212,468,[88729,704449,3888889]),
}
def prime_sieve(n):
    sieve=bytearray(b"\x01")*(n+1)
    if n>=0:sieve[0]=0
    if n>=1:sieve[1]=0
    for q in range(2,isqrt(n)+1):
        if sieve[q]:
            i=q*q;sieve[i::q]=b"\x00"*((n-i)//q+1)
    return [q for q,ok in enumerate(sieve) if ok]

def progression_primes(bound):
    # Lower end is nonnegative i, upper end enforces W*i+R < bound.
    npts=(bound-1-R)//W+1
    if npts<=1:return []
    sieve=bytearray(b"\x01")*npts
    if R<=1:sieve[0]=0
    for q in prime_sieve(isqrt(bound-1)):
        if W%q==0:continue
        i=(-R*pow(W,-1,q))%q
        start=(q*q-R+W-1)//W
        if i<start:i+=(start-i+q-1)//q*q
        if i<npts:sieve[i::q]=b"\x00"*((npts-1-i)//q+1)
    return [i for i,ok in enumerate(sieve) if ok]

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

def pair_divisors(n):
    for t in range(1,isqrt(n)+1):
        if n%t==0:
            yield t
            if t!=n//t: yield n//t

def core_at(p,m):
    # An ordinary split can be oriented with a<b; that forces 4ma²<p.
    for a in range(1,isqrt((p-1)//(4*m))+1):
        v=p+4*m*a*a; w=4*m*a
        for q in pair_divisors(v):
            if (q+1)%w: continue
            D=(q+1)//w; Q=v//q
            assert (p+Q)%w==0
            b=(p+Q)//w
            if b<a: continue
            x,y,z=m*a*b,p*m*D*a,p*m*D*b
            assert len({x,y,z})==3 and min(x,y,z)>0
            assert 4*x*y*z==p*(x*y+x*z+y*z)
            return (m,a,b,D,q,(x,y,z))
    return None



def scan():
    global R
    counter_primes=0
    counter_miss=0
    counter_cores={2:0,3:0,5:0}
    for R,(total,count,expected) in EXPECTED.items():
        stamp=time.monotonic()
        I=progression_primes(BOUND)
        assert len(I)==total
        npts=(BOUND-1-R)//W+1
        screen=bytearray(npts)
        def add_linear(C,B,q):
            # Mark exactly the i for which C*(W*i+R)+B is divisible by q.
            A=C*W; H=C*R+B
            g=gcd(A,q)
            if H%g:return
            q//=g; A//=g; H//=g
            if q==1:
                screen[:]=b"\x01"*npts
                return
            i=-H*pow(A,-1,q)%q
            if i<npts: screen[i::q]=b"\x01"*((npts-1-i)//q+1)
        for t in range(1,49):
            for q in range(4*t-1,40_001,4*t):
                add_linear(4*t*t,1,q) # Fixed D=t; ordinary level.
                add_linear(1,4*t*t,q) # Fixed a=t; ordinary side.
        todo=[i for i in I if not screen[i]]
        assert len(todo)==count
        miss=[R+W*i for i in todo if not least_ordinary_core(R+W*i,1)]
        assert miss==expected
        for p in miss:
            assert p%840==R and tuple(pair_divisors(p))==(1,p)
            assert core_at(p,1) is None # Independent factor-from-pair cross-check.
            for m in (2,3,5):
                found=core_at(p,m)
                if found:
                    counter_cores[m]+=1
                    break
            else:raise AssertionError(p)
        print(R,total,count,miss,round(time.monotonic()-stamp,3),flush=True)
        counter_primes+=total
        counter_miss+=len(miss)
    assert (counter_primes,counter_miss,counter_cores)==(7339050,26,{2:23,3:1,5:2})
    print("exact primes, square-core misses, minimal fallback cores",
          counter_primes,counter_miss,counter_cores,flush=True)

if __name__=="__main__":
    scan()
