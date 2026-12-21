"""Exact finite audits for the analytic limited-independence candidate.

Python 3.9+, standard library. The asymptotic inputs (PNT, average
divisor estimate, DNF theorem) and the candidate conclusion are NOT
verified by this script.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, prod


def prime(n):
    return n > 1 and all(n % j for j in range(2,isqrt(n)+1))


def divisors(n):
    for d in range(1,isqrt(n)+1):
        if n % d == 0:
            yield d
            if d*d != n:
                yield n//d


def markers(R):
    if R%4 == 3:
        for a in divisors((R+1)//4):
            for t in divisors((R+1)//(4*a)):
                yield "ordinary",(-a*pow(t,-1,R))%R
    if R%4 == 0:
        for D in divisors(R//4):
            for f in divisors(R*D+1):
                yield "mixed",(-f)%R


def factor_mod(R):
    out={}
    for q in range(2,isqrt(R)+1):
        while R%q==0:
            out[q]=out.get(q,1)*q
            R//=q
    if R>1:
        out[R]=R
    return out


def square_test(B):
    counts=Counter()
    for R in range(3,B+1):
        sq={x*x%R for x in range(R) if gcd(x,R)==1}
        for kind,rho in markers(R):
            assert gcd(rho,R)==1
            assert rho not in sq
            counts[kind]+=1
    return dict(counts)


def coords(B):
    out={}
    for q in range(2,B+1):
        if prime(q):
            Q=q
            while Q*q<=B:
                Q*=q
            out[q]=Q
    return out


def score(rows,W):
    return sum((mass*W**len(row) for row,mass in rows),F(0))


def fix(rows,q,x):
    out=[]
    for row,mass in rows:
        if q not in row:
            out.append((row,mass))
            continue
        M,rho=row[q]
        if x%M!=rho:
            continue
        rest=dict(row)
        del rest[q]
        assert rest  # a genuine all-square choice cannot complete a forbidden word
        out.append((rest,mass*(M-M//q)))
    return out


def greedy_test(B):
    alph=coords(B)
    w=B.bit_length()
    W=2+F(1,w)
    rows=[]
    for R in range(3,B+1):
        fac=factor_mod(R)
        for _,rho in markers(R):
            row={q:(M,rho%M) for q,M in fac.items()}
            rows.append((row,F(1,prod(M-M//q for q,M in fac.items()))))
    count=len(rows)
    chosen=[]
    def choose(q,special=False):
        nonlocal rows
        Q=alph.pop(q)
        square={x*x%Q for x in range(1,Q) if x%q}
        if special:
            allowed={x for x in range(1,Q) if (x-1)%(8 if q==2 else q)==0}
            assert allowed<=square
        else:
            allowed=square
        scores={x:score(fix(rows,q,x),W) for x in allowed}
        before=score(rows,W)
        avg=sum(scores.values(),F(0))/len(allowed)
        if special:
            assert avg<=max(q-1,4)*before
        else:
            touched=score([(row,p) for row,p in rows if q in row],W)
            assert avg<=before-(1-2/W)*touched
        x=min(allowed,key=lambda u:(scores[u],u))
        rows=fix(rows,q,x)
        assert score(rows,W)==scores[x]<=avg
        chosen.append(q)

    for q in (2,3,5,7):
        choose(q,True)
    for q in (11,13):   # illustrative forced coordinates; no assertion of a zero
        if q in alph:
            choose(q)
    while rows:
        load={q:sum((p for row,p in rows if q in row),F(0)) for q in alph}
        q=max(load,key=load.get)
        if load[q]<=F(1,8*w):
            break
        choose(q)
    for E,p in rows:
        touches=sum((p2 for A,p2 in rows if E.keys() & A.keys()),F(0))
        assert p<=touches<=F(1,8)
    if B==240:
        assert len(rows)==3 and {q for row,p in rows for q in row}=={211}
        Q=alph[211]
        avoid=F(sum(1 for x in range(1,Q) if x%211 and
                not any(x%row[211][0]==row[211][1] for row,p in rows)),Q-Q//211)
        assert avoid==F(69,70) and avoid>=prod(1-2*p for row,p in rows)
    return {"initial events":count,"fixed coordinates":len(chosen),"remaining events":len(rows)}


def powerset(n,k):
    for size in range(k+1):
        yield from combinations(range(n),size)


def project(g,S):
    sums=Counter()
    num=Counter()
    for x,v in g.items():
        y=tuple(x[j] for j in S)
        sums[y]+=v
        num[y]+=1
    return {x:sums[y]/num[y] for x in g for y in [tuple(x[j] for j in S)]}


def correction_test():
    # Equivalent rational ANOVA projection onto all Fourier supports <=2.
    sizes=(2,4,6,10)
    pts=list(product(*(range(n) for n in sizes)))
    K=2
    eps=F(1,10000)
    g={x:(1-eps)*(1+(-1)**sum(x))+eps*len(pts)*(x==(0,)*4) for x in pts}
    assert min(g.values())==0 and sum(g.values())==len(pts)
    comp={}
    for S in powerset(len(sizes),K):
        cond=project(g,S)
        comp[S]={x:cond[x]-sum((p[x] for J,p in comp.items() if set(J)<set(S)),F(0)) for x in pts}
    P={x:sum((part[x] for S,part in comp.items() if S),F(0)) for x in pts}
    Delta=max(map(abs,P.values()))
    raw_min=min(g[x]-P[x] for x in pts)
    assert raw_min<0  # why simply subtracting low-order Fourier terms is invalid
    gp={x:(g[x]-P[x]+Delta)/(1+Delta) for x in pts}
    assert min(gp.values())>=0 and sum(gp.values())==len(pts)
    assert sum(abs(gp[x]-g[x]) for x in pts)<=3*Delta*len(pts)
    for S in powerset(len(sizes),K):
        assert set(project(gp,S).values())=={F(1)}
    return {"sample size":len(pts),"raw minimum":str(raw_min),"Delta":str(Delta),
            "corrected minimum":str(min(gp.values()))}


def dyadic(L,R,t):
    # Disjoint dyadic blocks in the half-open interval [L,R).
    out=[]
    while L<R:
        size=(L & -L) if L else 1<<t
        while L+size>R:
            size//=2
        assert size>0 and L%size==0
        out.append((L,size))
        L+=size
    return out


def bits_test(B,t):
    counts=Counter()
    grid=1<<t
    for q,Q in coords(B).items():
        powers=[]
        M=q
        while M<=Q:
            powers.append(M)
            M*=q
        units=sorted((x for x in range(1,Q) if x%q),key=lambda x:tuple((x//(v//q))%q for v in powers))
        N=len(units)
        ranks=[N*j//grid for j in range(grid)]
        assert grid>N
        # Exact length of cells where downward bit truncation crosses a rank boundary.
        error=sum((F((j+1),grid)-F(ranks[j]+1,N) for j in range(grid)
                   if N*(j+1)>(ranks[j]+1)*grid),F(0))
        assert 0<=error<=F(N,grid)
        counts["coordinates"]+=1
        for M in powers:
            for rem in range(1,M):
                if rem%q==0:
                    continue
                good=[i for i,x in enumerate(units) if x%M==rem]
                assert good==list(range(good[0],good[-1]+1))
                hits=[j for j,x in enumerate(ranks) if units[x]%M==rem]
                blocks=dyadic(hits[0],hits[-1]+1,t)
                assert len(blocks)<=2*t+1
                assert hits==[j for left,size in blocks for j in range(left,left+size)]
                counts["rank intervals"]+=1
    return dict(counts)


if __name__=="__main__":
    print("squares",square_test(1600))
    print("greedy",greedy_test(120),greedy_test(240))
    print("correction",correction_test())
    print("bits",bits_test(100,10))
    print("OK: finite supporting checks only")
