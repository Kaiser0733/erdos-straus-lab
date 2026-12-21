"""Exact covering certificate for N=1+2^u*3^v. Python 3.9+, run without -O."""
from math import gcd, isqrt
from functools import lru_cache

primes = [p for p in range(2, 15001)
          if all(p % i for i in range(2, isqrt(p)+1))]

@lru_cache(None)
def factors(n):
    assert n > 0
    F = []
    for p in primes:
        if p*p > n: break
        if n % p: continue
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        F.append((p,e))
    if n > 1:
        assert n <= 50000   # remaining factor is then prime by trial division
        F.append((n,1))
    return F

def divs(n, power=1, limit=None):
    D = [1]
    for p,e in factors(n):
        D = [d*p**i for d in D for i in range(power*e+1)
             if limit is None or d*p**i <= limit]
    return sorted(D)

def valid(N,x,y,z):
    assert min(x,y,z)>0 and len({x,y,z})==3
    assert 4*x*y*z==N*(x*y+y*z+z*x)
    return x,y,z

@lru_cache(None)
def prime_split(p):
    for a in range(p//4+1,p):
        C = p*a
        s = 4*a-p
        for d in divs(C,2):
            if (C+d)%s == (C+C*C//d)%s == 0:
                b,c = (C+d)//s,(C+C*C//d)//s
                if len({a,b,c})==3: return valid(p,a,b,c)
    raise AssertionError(p)

@lru_cache(None)
def modulus(P):
    M = 24
    for p in primes[2:]:
        h = p
        while h<=15000 and pow(2,P,h)==pow(3,P,h)==1:
            M *= p
            h *= p
    for p,e in factors(M):
        if p>=5:
            assert pow(2,P,p**e)==pow(3,P,p**e)==1
            prime_split(p)
    return M

def hit(n,s,M):
    # n denotes a residue, not the actual input N.
    assert M%(4*s)==0 and gcd(n,M)==1
    for tag,A in (("K",(n+s)//4),("J",(n*s+1)//4)):
        F = gcd(A,M//4)
        if F==1: continue  # optional: omit this test
        assert gcd(F,s)==1
        z = (A//F)%s
        for d in divs(F,2):
            for j in range(3):
                w = d*pow(z,j,s)%s
                if tag=="K" and (4*w+1)%s==0: return ("I",s,F,d,j)
                if (w+A)%s==0: return (tag,s,F,d,j)
    return None

def sieve(L,P,bound):
    M = modulus(P)
    E = {u:pow(2,u+P,M) for u,v in L}
    G = {v:pow(3,v+P,M) for u,v in L}
    C = [(1+E[u]*G[v]%M,u,v) for u,v in L]
    C = [row for row in C if gcd(row[0],M)==1]
    cnt = [len(L),len(C)]
    S = [s for s in divs(M,1,bound) if s%4==3]
    for s in S:
        residues = {(-pow(4*w,-1,s))%s for w in divs((s+1)//4,2)}
        C = [row for row in C if row[0]%s not in residues]
    cnt.append(len(C))
    for s in S:
        C = [row for row in C if hit(row[0],s,M) is None]
        if not C: break
    cnt.append(len(C))
    print(P,cnt)
    return [(u,v) for n,u,v in C]

def lift(C,P,h):
    return [(u+i*P,v+j*P) for u,v in C for i in range(h) for j in range(h)]

def quartic(C,P):
    L = []
    for u,v in C:
        if (u%4,v%4)==(0,1):
            s,allowed = 11,(1,10)
        elif (u%4,v%4)==(1,2):
            s,allowed = 71,(50,)
        else:
            L.append((u,v))
            continue
        assert P%4==0 and pow(2,P//4,s)==pow(3,P//4,s)==1
        t = (pow(2,u//4,s)*pow(3,v//4,s))%s
        if t not in allowed:
            L.append((u,v))
            continue
        H = (t*t*pow(2,-1,s)-t+1)%s
        I = (H+2*t)%s
        w = 3*H if s==71 else (I if t==1 else H)
        assert (4*w+1)%s==0
    return L

def certificate():
    P = 1680
    C = [(u,v) for u in range(P) for v in range((u-3)%4,P,4)
         if (2*u+v)%6 in (0,1) and not (u%3==v%3==0)
         and (u%12,v%12)!=(0,1)]
    A = sieve(C,P,10000)
    B = sieve(lift(A,P,3),5040,50000)
    C = quartic(B,5040)
    print("after quartic",C)
    assert C==[(725,4682),(3245,4682)]
    assert not sieve(lift(C,5040,13),65520,5000)

def finish(N,x,y,z):
    # Turn a repeated pair 1/a+1/a into two different fractions.
    if x==y or x==z or y==z:
        assert N>=25
        a = x if x==y or x==z else y
        x = x+y+z-2*a
        if a%2:
            y,z=(a+1)//2,a*((a+1)//2)
        else:
            h=a//2
            y,z=h+1,h*(h+1)
    return valid(N,x,y,z)

def direct(N,s,w):
    k=(s+1)//4
    g=gcd(k,w)
    a,c=k//g,w//g
    assert g%c==0
    d=g//c
    assert (N*c+a)%s==0 and s==4*a*c*d-1
    b=(N*c+a)//s
    return finish(N,a*b*d,N*a*c*d,N*b*c*d)

def complete_pair(N,tag,s,F,d,j):
    A=(N*s+1)//4 if tag=="J" else (N+s)//4
    assert A%F==0
    w=d*(A//F)**j
    assert A*A%w==0
    C=A if tag=="J" else N*A
    D=w if tag=="J" else (N*N*w if tag=="I" else N*w)
    assert C*C%D==0 and (C+D)%s==(C+C*C//D)%s==0
    return finish(N,N*A if tag=="J" else A,(C+D)//s,(C+C*C//D)//s)

def scaled(N,t,abc):
    assert N%t==0
    return valid(N,*(a*(N//t) for a in abc))

def solve(u,v):
    assert u>=0 and v>=0 and u+v>0
    N=1+(2**u)*(3**v)
    if u==0:
        h=N//2
        return valid(N,h,h+1,h*(h+1))
    if v==0:
        if u%2: return scaled(N,3,(1,4,12))
        a=(N+1)//3
        return valid(N,a,N,a*N)
    if u==1:
        a=(N+1)//4
        b=N*a
        return valid(N,a,b+1,b*(b+1))
    if u==2:
        s=(N+1)//2
        return direct(N,s,(s+1)//4)
    if N%5==0: return scaled(N,5,(2,4,20))
    if N%5 in (2,3): return direct(N,15,{2:8,3:2}[N%5])
    if N%7==0: return scaled(N,7,(2,15,210))
    if N%7 in (3,5,6): return direct(N,7,{3:4,5:1,6:2}[N%7])
    if u%3==v%3==0:
        t=2**(u//3)*3**(v//3)+1
        return scaled(N,t,direct(t,15,2))
    if (u%12,v%12)==(0,1):
        t=2**(u//3)*3**((v-1)//3)
        A=t+3
        C=t*t-3*t+9
        f,e=(7*C,3*A//7) if t%7==4 else (21*A,C//7)
        assert f*e==N+80 and (f+1)%40==0
        c=(f+1)//40
        b=c*e-2
        return valid(N,10*b,10*c*N,5*b*c*N)
    for P,bound in ((1680,10000),(5040,50000),(65520,5000)):
        M=modulus(P)
        n=N%M
        G=gcd(n,M)
        if G>1:
            p=factors(G)[0][0]
            return scaled(N,p,prime_split(p))
        S=[s for s in divs(M,1,bound) if s%4==3]
        for s in S:
            for w in divs((s+1)//4,2):
                if (4*n*w+1)%s==0: return direct(N,s,w)
        for s in S:
            row=hit(n,s,M)
            if row is not None: return complete_pair(N,*row)
        if P==5040:
            t=2**(u//4)*3**(v//4)
            if (u%4,v%4)==(0,1) and t%11 in (1,10):
                w=t*t//2+(t if t%11==1 else -t)+1
                return complete_pair(N,"I",11,1,w,0)
            if (u%4,v%4)==(1,2) and t%71==50:
                w=3*(t*t//2-t+1)
                return complete_pair(N,"I",71,1,w,0)
    raise AssertionError((u,v))

if __name__=="__main__":
    certificate()
