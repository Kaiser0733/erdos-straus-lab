"""Exact integer-polynomial sieve for the inert-17 slice.
Python 3.9+, assertions enabled; standard library only."""
from math import gcd
from functools import lru_cache
from collections import Counter
assert __debug__

@lru_cache(None)
def divisors(x):
    assert x >= 1
    n=x
    L=[1]
    p=2
    while p*p<=n:
        if n%p==0:
            a=1
            E=[1]
            while n%p==0:
                a*=p
                E.append(a)
                n//=p
            L=[d*e for d in L for e in E]
        p=3 if p==2 else p+2
    if n!=1:
        L=L+[d*n for d in L]
    return tuple(sorted(L))

@lru_cache(None)
def tables(M):
    assert M%4==0
    S=[s for s in divisors(M) if s%4==3]
    D={s:{-pow(4*d,-1,s)%s:d for d in divisors(((s+1)//4)**2)} for s in S}
    return S,D,divisors(M//4)

@lru_cache(None)
def R(F,s):
    return {t%s:t for t in divisors(F*F)}

def fast(n,M):
    S,D,_=tables(M)
    for s,T in D.items():
        if n%s in T:return 'D',s,T[n%s]
    for s in S:
        for type_,H in (('K',(n+s)//4),('J',(s*n+1)//4)):
            F=gcd(H,M//4)
            assert gcd(H,s)==1
            E=R(F,s)
            u=1
            w=F*pow(H,-1,s)%s
            for j in range(3):
                if type_=='K':
                    r=-pow(4,-1,s)*u%s
                    if r in E:return 'K1',s,F,E[r],j
                r=-H*u%s
                if r in E:return type_+'2',s,F,E[r],j
                u=u*w%s
    return None

def other(n,M):
    _,_,L=tables(M)
    v=pow(n,-1,M)
    for B in L:
        for type_,h in [('K',n),('J',v)]:
            s=-h%(4*B)
            if s>2*B or M%s==0:continue
            assert s%4==3 and gcd(B,s)==1
            for b in divisors(B):
                if (4*b*B+1)%s==0:
                    return ('K1' if type_=='K' else 'J2'),s,B,b*B,0
                if (b+B//b)%s==0:
                    return type_+'2',s,B,b*b,1
    return None

def solve(n,M):
    assert n%4==1 and M%4==0 and gcd(n,M)==1
    return fast(n,M) or other(n,M)

def eval_triple(N,row):
    if row[0]=='D':
        _,s,d=row
        m=(s+1)//4
        g=gcd(m,d)
        a,c=m//g,d//g
        assert g%c==0
        h=g//c
        assert (N*c+a)%s==0
        b=(N*c+a)//s
        x,y,z=a*b*h,N*a*c*h,N*b*c*h
    else:
        kind,s,B,d,j=row
        H=(N+s)//4 if kind[0]=='K' else (s*N+1)//4
        assert H%B==0
        t=d*(H//B)**j
        assert H*H%t==0
        v=H*H//t
        if kind=='K1':x,y,z=H,N*(H+N*t),N*H+v
        if kind=='K2':x,y,z=H,N*(H+t),N*(H+v)
        if kind=='J2':x,y,z=N*H,H+t,H+v
        assert y%s==0 and z%s==0
        y//=s; z//=s
    assert min(x,y,z)>0 and 4*x*y*z==N*(x*y+x*z+y*z)
    return x,y,z

def main():
    pre=[n for n in range(1,840,4) if gcd(n,840)==1]
    rem=[n for n in pre if not solve(n,840)]
    assert rem==[1,121,169,289,361,529]
    assert len(pre)==96
    for n in pre:
        if n not in rem:
            row=solve(n,840)
            for h in range(5):
                eval_triple(n+h*840,row)
    M=2*840*11*13*17
    missed=[]
    counts=Counter()
    for n in range(1,M,4):
        if n%840 not in rem or pow(n,8,17)!=16 or gcd(n,M)!=1:continue
        row=solve(n,M)
        if row:
            counts[row[0]]+=1
            for h in range(5):
                eval_triple(n+h*M,row)
        else:
            missed.append(n)
    print('M',M,'counts',counts, 'missed',len(missed))
    print(missed)
    assert missed==[
        48049,168169,231001,353809,416641,419329,539449,602281,639409,
        825049,1010689,1053361,1461769,1681681,1801801,1833049,1901761,
        1987441,2090089,2173081,2210209,2273041,2395849,2458681,2461369,
        2581489,2681449,2867089,3052729,3095401,3503809,3723721,3843841,
        3875089,3943801,4029481]
    assert 8*2*4*6*10*12*8==368640==10240*len(missed)
    assert counts=={'D':9856,'K1':801,'K2':250,'J2':577}
    assert sum(counts.values())+len(missed)==11520
    assert all(n%17 in (5,7) and n%7==1 and pow(n,5,11)==1 and pow(n,6,13)==1 for n in missed)

    strata={2:[],3:[],4:[],5:[]}
    halves=[]
    exact=[]
    for n in missed:
        for d in range(2,6):
            hits=[]
            for j in range(d):
                assert gcd(n+j*M,d*M)==1
                row=solve(n+j*M,d*M)
                if row:
                    hits.append(j)
                    for h in range(5):
                        eval_triple(n+(j+h*d)*M,row)
            if hits:
                strata[d].append(n)
                if len(hits)==d: exact.append((d,n))
                if d==2 and len(hits)==2:
                    halves.append(n)
                break
        else:
            raise AssertionError(n)
    print('strata by minimal d',strata)
    assert [len(strata[d]) for d in range(2,6)]==[12,22,0,2]
    assert strata[5]==[48049,3503809]
    print('both parities',halves)
    assert halves==[1461769,1833049,2090089,2461369,3095401,3723721]
    assert solve(1461769,2*M)==('K2',119,24,96,0)
    assert solve(1461769+M,2*M)==('K1',231,680,27200,0)
    assert exact==sorted([(3,231001)]+[(2,n) for n in halves], key=lambda pair:pair[1])
    assert [solve(231001+M*i,3*M) for i in range(3)]==[
        ('K2',63,34,68,0),('K1',63,34,17,2),('K2',1287,476,272,0)]
    # Small inputs and common-factor seeds, independently of the residue tests.
    for N in [3,5,7,11,13,17,19,23]:
        found=False
        for x in range(N//4+1,3*N//4+1):
            for y in range(x+1,2*N*x//(4*x-N)+1):
                f=(4*x-N)*y-N*x
                if f<=0:continue
                z,r=divmod(N*x*y,f)
                if not r and z>y:
                    assert 4*x*y*z==N*(x*y+x*z+y*z)
                    found=True
                    break
            if found:break
        assert found
    print('PASS')

if __name__=='__main__':main()