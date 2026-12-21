#!/usr/bin/env python3
"""Exact tests of the 8-column weighted lattice. Python >=3.9 and SymPy 1.14.
A genuine large-case family supplies witnesses, not the relation coefficients.
We test the relation on all integer proximity hits in each selected block.
"""
from math import gcd, factorial, lcm
from sympy import Matrix, Rational as F, diag, eye, binomial, integer_nthroot
from time import monotonic


def fixture(t):
    assert t >= 30 and t % 3 == 0
    c = t*t-1
    a = 2*t**12-t**11-t**10+t
    G, r = divmod(a*a-1,c)
    m = 3*t**10
    D, r1 = divmod(G-1,m)
    assert r == r1 == 0
    b = G-a
    f = a*a-c
    n = m*D*a-f
    h = m*D*b-n
    X1, X2, X3 = D*a, D*b, n*D*a*b
    assert X1 <= X2 <= X3
    assert m*X1*X2*X3 == n*(X1*X2+X2*X3+X3*X1)
    assert gcd(n,m*X1*X2) == 1 and gcd(a,b) == 1
    assert n**5 <= m**17 and f*h == n*n + m*D
    return m,n,D,a,b,f,h


def powers_basis(x0):
    return [Matrix([binomial(i,j)*x0**(i-j) if j <= i else 0 for j in range(8)]) for i in range(5)]


def matrix(theta,phi,I0,Q):
    basis = [eye(8)[:,i] for i in range(8)]
    one,T,T2,T3,T4,E,w,tw = basis
    xcols = powers_basis(I0-theta)
    z = E + w/I0 - tw/I0**2 - phi*one
    for j in range(5):
        z += (-1)**j * Q/I0**(j+1) * basis[j]
    xz = Q*one+w-phi*(T+I0*one)-theta*z
    xxz = (I0-2*theta)*(Q*one+w)+Q*T+tw+theta**2*(z+phi*one)-phi*xcols[2]
    M = Matrix.hstack(*xcols,z,xz,xxz)
    assert M.det() == 1
    return M


def rows(I,K,theta,phi,I0,Q):
    x,z = I-theta,K-phi
    B = Matrix([[1,x,x**2,x**3,x**4,z,x*z,x*x*z]])
    t,w = I-I0,I*K-Q
    E = K-sum(Q*(-t)**j/I0**(j+1) for j in range(5))-w*(1/I0-t/I0**2)
    C = Matrix([[1,t,t*t,t**3,t**4,E,w,t*w]])
    return B,C



def exact_lll_first(A):
    """Row LLL, delta=3/4, rational Gram-Schmidt updates and exact rounding."""
    from fractions import Fraction as Rat
    rows = [[int(v) for v in r] for r in A.tolist()]
    n = len(rows)
    mu = [[Rat(0) for j in range(n)] for i in range(n)]
    d = []
    U = [[int(i==j) for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(i+1):
            g = Rat(sum(a*b for a,b in zip(rows[i],rows[j])))
            g -= sum(mu[i][l]*mu[j][l]*d[l] for l in range(j))
            if i == j:
                assert g > 0
                d.append(g)
            else:
                mu[i][j] = g/d[j]
    i = 1
    while i < n:
        for j in reversed(range(i)):
            v = mu[i][j]
            q = (2*v.numerator + v.denominator)//(2*v.denominator)
            if not q:
                continue
            U[i] = [a-q*b for a,b in zip(U[i],U[j])]
            for l in range(j):
                mu[i][l] -= q*mu[j][l]
            mu[i][j] -= q
        j = i-1
        v = mu[i][j]
        total = d[i]+v*v*d[j]
        if total >= Rat(3,4)*d[j]:
            i += 1
            continue
        u = v*d[j]/total
        d[i], d[j] = d[i]*d[j]/total, total
        U[i],U[j] = U[j],U[i]
        mu[i][:j],mu[j][:j] = mu[j][:j],mu[i][:j]
        mu[i][j] = u
        for l in range(i+1,n):
            mu[l][i], mu[l][j] = mu[l][j]-v*mu[l][i], mu[l][i]+u*(mu[l][j]-v*mu[l][i])
        i = max(1,j)
    assert all(abs(mu[i][j]) <= Rat(1,2) for i in range(n) for j in range(i))
    assert all(d[i] >= (Rat(3,4)-mu[i][i-1]**2)*d[i-1] for i in range(1,n))
    v = Matrix(U[0])
    assert sum(t*t for t in v.T*A)==F(d[0].numerator,d[0].denominator)
    return v


def audit_determinants():
    from random import Random
    rng = Random(48111)
    full_rank = 0
    for j in range(64):
        theta = F(rng.randrange(101),101)
        phi = F(rng.randrange(97),97)
        X = 100 + 10*j
        I0 = X + F(rng.randrange(17),17)
        H = 50
        Q = F(rng.randrange(10**6,10**10),167)
        M = matrix(theta,phi,I0,Q)
        bs,cs = [],[]
        for i in range(8):
            I = X+3+5*i+theta
            K = int(Q/I)+rng.randrange(2,200)+phi
            B,C = rows(I,K,theta,phi,I0,Q)
            assert B == C*M
            assert abs(C[5]) <= Q*H**5/X**6 + 2*F(201)*H**2/X**2
            bs.append(B);cs.append(C)
        d = Matrix.vstack(*bs).det()
        assert d.q == 1 and d == Matrix.vstack(*cs).det()
        full_rank += int(d != 0)
    assert full_rank == 64
    print("Exact translated determinants:",full_rank)


def recover_block(v,lo,hi,X,theta,phi,Q,eta,m,n):
    """Brute-force x range for the test. This is NOT the fast resultant enumeration."""
    hits,sols = set(),set()
    for xx in range(int((lo-theta).__ceil__()), int((hi-theta).__ceil__())):
        ii = xx+theta
        if ii >= 2*X:
            continue
        a0 = sum(v[j]*xx**j for j in range(5))
        b0 = sum(v[5+j]*xx**j for j in range(3))
        if b0:
            if a0 % b0: continue
            roots = [-a0//b0]
        elif a0:
            continue
        else:
            roots = range(int((Q/ii-phi).__floor__())+1, int((Q/ii-phi+eta).__floor__())+1)
        for zz in roots:
            kk = zz+phi
            if not (0 < kk-Q/ii <= eta):
                continue
            hits.add((ii,kk))
            ff,hh = int(m*ii),int(m*kk)
            # The fixture has s=1. Rebuild directly in that case.
            dd,rd = divmod(ff*hh-n*n,m)
            if rd or dd <= 0:
                continue
            aa,ra = divmod(ff+n,m*dd)
            bb,rb = divmod(hh+n,m*dd)
            if ra or rb or aa < 1 or bb < aa:
                continue
            if m*dd*aa*bb == n*(aa+bb)+1:
                sols.add((dd,aa,bb))
    return hits,sols

def proof_test(t):
    m,n,D,a,b,f,h = fixture(t)
    I, K, J = F(f,m), F(h,m), F(a+b,m)
    r0, exact = integer_nthroot(n**11,17)
    R = r0//m + int(not exact or r0 % m != 0)
    assert ((R-1)*m)**17 < n**11 <= (R*m)**17
    assert D > R and I > R and J > R
    theta = phi = F(-n % m,m)
    assert I % 1 == theta and K % 1 == phi
    Q = F(n*n,m*m)
    X = 1 << (int(I).bit_length()-1)
    H = F(X,100*R)
    eta = F(18*n*n,m**4 * X*X * R)
    I0 = X + H*((I-X)//H)
    assert I0 <= I < I0+H
    M = matrix(theta,phi,I0,Q)
    bounds = [1,H,H**2,H**3,H**4,Q*H**5/X**6+2*eta*H**2/X**2,2*X*eta,2*X*eta*H]
    B,C = rows(I,K,theta,phi,I0,Q)
    assert C*M == B and all(abs(c)<=d for c,d in zip(C,bounds))
    L = diag(*bounds)*M
    volume = L.det()
    assert 0 < volume < F(1,10**12)
    den = lcm(*(int(a.q) for a in L))
    A = (den*L.T).applyfunc(int)
    v = exact_lll_first(A)
    assert v != Matrix.zeros(8,1)
    Bv = L*v
    assert sum(k*k for k in Bv)**4 <= 2**14*volume
    assert sum(abs(k) for k in Bv) < 1 and (B*v)[0] == 0
    hits = set()
    for xx in range(int((I0-theta).__ceil__()), int((I0+H-theta).__ceil__())):
        ii = xx+theta
        if ii >= 2*X: continue
        z0 = int((Q/ii-phi).__floor__())+1
        while z0+phi <= Q/ii+eta:
            B,C = rows(ii,z0+phi,theta,phi,I0,Q)
            assert B == C*M and (B*v)[0] == 0
            hits.add((ii,z0+phi))
            z0 += 1
    found,sols = recover_block(v,I0,I0+H,X,theta,phi,Q,eta,m,n)
    assert found == hits and (I,K) in hits and (D,a,b) in sols
    return len(str(n)), int(H), len(hits),len(sols)


if __name__ == "__main__":
    print("Explicit determinant limit:",float(factorial(8)*18**10*(4*F(1,100)**16+8*F(1,100)**13)))
    audit_determinants()
    start = monotonic()
    for t in (30,60,120,300):
        print(t, proof_test(t), round(monotonic()-start,2),flush=True)
