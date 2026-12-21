"""Finite checks for the fixed-residue lemma. Python 3.9+, no dependencies.
These test supporting identities, not the asserted asymptotic savings.
"""
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt
from itertools import product

def prime(n):
    return n > 1 and all(n % d for d in range(2,isqrt(n)+1))

def divisors(n):
    for t in range(1,isqrt(n)+1):
        if n%t == 0:
            yield t
            if t*t != n:
                yield n//t

def type2(N):
    # The enumeration already checked against direct small-N searches in local-duality-check.py.
    for b in range(1,isqrt(N//2)+1):
        for D in range(1,N//(2*b*b)+1):
            for e in divisors(N+4*D*b*b):
                if (N+e)%(4*D*b):
                    continue
                d=(N+e)//(4*D*b)
                if b>d or (b+d)%e or gcd(b,d)!=1 or gcd(N,D*b*d)!=1:
                    continue
                s=(b+d)//e
                yield D,b,d,s,e

def tuples(r,m):
    N=r**(2*m+1)
    counts=Counter()
    for D,b,d,s,e in type2(N):
        q=4*D*s*b-1
        xi=(-b*pow(d,-1,r))%r
        assert 1 < xi < r
        assert pow(xi,(r-1)//2,r)==r-1
        assert q*d==N*s+b and q*e==N+4*D*b*b and (q+xi)%r==0
        assert q*(4*D*s*d-1)==4*D*s*s*N+1
        assert 2*D*b*d<=N and N<q*e<=3*N
        C=(1-xi)*pow(4*D,-1,r)%r
        H=-4*D*pow(xi,-1,r)%r
        assert 0<C<r and 0<H<r
        assert (s*b-C)%r==0 and (e-H*b*b)%r==0
        # Exact real approximation errors and both shifted reciprocal phases.
        assert d-Fraction(N,4*D*b-Fraction(1,s)) == Fraction(b,q)
        assert e-Fraction(N,q) == Fraction(4*D*b*b,q)
        for P,Q,A in ((s,4*D*b,1),(b,4*D*s,b)):
            assert (P*Q-1+xi)%r==0
            j,rem=divmod(Q,r)
            beta=Fraction(rem,r)-Fraction(1,P*r)
            phase=Fraction(N,r*A)/(j+beta)
            assert phase==Fraction(N*P,A*q)
        if m==1:
            lhs=Fraction(e,r)-Fraction(r*r,4*D*b*s)
            rhs=Fraction(r*r,q*(q+1))+Fraction(4*D*b*b,r*q)
            assert lhs==rhs
        counts[xi]+=1
    return counts

def moment(r):
    # Count pairs of triples abstractly, then evaluate the sixth moment via
    # additive orthogonality without floating-point arithmetic.
    inv={x:pow(x,-1,r) for x in range(1,r)}
    sums=Counter()
    for x,y,z in product(range(1,r),repeat=3):
        sums[( (x+y+z)%r, (x*x+y*y+z*z)%r, (inv[x]+inv[y]+inv[z])%r )]+=1
    total=sum(n*n for n in sums.values())
    degenerate=0
    for (s,t,h),cnt in sums.items():
        if (s*s-t)%r:
            assert h!=0 and cnt<=6
        else:
            assert h==0 and cnt<=2*r
            degenerate+=cnt*cnt
    assert degenerate<=4*r**3 and total<=6*(r-1)**3+4*r**3
    sixth_moment=r**3*total
    assert sixth_moment<=10*r**6
    if r<=11:
        # For each frequency class under x -> lambda*x check both orbit size
        # and exact equality of the full multisets of phase residues.
        seen=set()
        for a,b,c in product(range(r),repeat=3):
            if (a,b,c) in seen or (a,b,c)==(0,0,0):
                continue
            orbit={(a*l%r,b*inv[l]%r,c*l*l%r) for l in range(1,r)}
            assert 2*len(orbit)>=r-1 and not (seen & orbit)
            seen|=orbit
            def values(t):
                A,B,C=t
                return sorted((A*x+B*inv[x]+C*x*x)%r for x in range(1,r))
            ref=values((a,b,c))
            assert all(values(t)==ref for t in orbit)
        assert len(seen)==r**3-1
    return degenerate,total

if __name__=="__main__":
    for m,R in ((1,30),(2,8)):
        out=[]
        for r in range(3,R,2):
            if prime(r):
                counts=tuples(r,m)
                out.append((r,sum(counts.values()),max(counts.values(),default=0)))
        print("m, (r, tuples, max over xi)",m,out)
    print("r, exceptional pairs, all pairs")
    for r in range(3,44,2):
        if prime(r):
            print(r,*moment(r))
    print("OK")
