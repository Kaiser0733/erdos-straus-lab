"""Stress tests of the two-step inverse lemma, plus the shift-11 filter.
Python 3.8+; no packages needed. The proof is in the companion note.
"""
from itertools import product
from math import prod, isqrt

assert __debug__

def test_group(dims):
    G=list(product(*(range(d) for d in dims)))
    z=G[0]
    m=len(G)//2
    assert len(G)==2*m
    def add(a,b):
        return tuple((x+y)%d for x,y,d in zip(a,b,dims))
    def neg(a):
        return tuple((-x)%d for x,d in zip(a,dims))
    def order(a):
        t=z
        for j in range(1,len(G)+1):
            t=add(t,a)
            if t==z:
                return j
    inv=[a for a in G[1:] if add(a,a)==z]
    squares={add(a,a) for a in G}
    dirs=[a for a in G[1:] if a<=neg(a)]
    gen=[a for a in dirs if order(a)==len(G)]
    def template(L):
        if not L:
            return m<=2
        for a in gen:
            out=[b for b in L if b not in (a,neg(a))]
            if not out and len(L)==m-1 and m%2:
                return True
            if not out and len(L)==m-2 and m%2==0:
                return True
            c=add(a,a)
            if len(L)==m-2 and m>=5 and m%2 and len(out)==1 and out[0] in (c,neg(c)):
                return True
        return False
    U={a:{b:add(a,b) for b in G} for a in G}
    def extend(S,a):
        return S|{U[a][t] for t in S}|{U[neg(a)][t] for t in S}
    seen=0
    for tau in inv:
        def visit(L,S,total,lo):
            nonlocal seen
            # No missed final list with trivial stabilizer can have
            # a prefix containing tau or a nontrivial stabilizer.
            if tau in S:
                return
            if any(a!=z and all(U[a][u] in S for u in S) for a in S):
                return
            if len(L)>=m-2 and total in squares:
                assert template(L),(dims,tau,L,S)
                seen+=1
            if len(L)==m-1:
                return
            for j in range(lo,len(dirs)):
                a=dirs[j]
                visit(L+(a,),extend(S,a),add(total,a),j)
        visit((),{z},z,0)
    return seen

checked=0
for dims in ([(n,) for n in range(2,33,2)]
           + [(2,n) for n in range(2,17,2)]
           + [(3,6),(3,8),(4,4),(4,6),(4,8),(2,2,2),(2,2,4),(2,2,6),(2,2,2,2)]):
    checked+=test_group(dims)
print('Maximal and next-to-maximal failures checked:',checked)

s=11
qr={a*a%s for a in range(1,s)}
ls=sorted(set(range(1,s))-qr)+sorted(qr-{1})
fails=set()
def small(L,S,k,lo):
    if (-k)%s in S or 8 in S:
        return
    fails.add(tuple(sorted(L)))
    for i in range(lo,len(ls)):
        q=ls[i]
        small(L+(q,),{a*pow(q,e,s)%s for a in S for e in range(3)},k*q%s,i)
for i,q in enumerate(ls):
    if q not in qr:
        small((q,),{a*pow(q,e,s)%s for a in (1,3,9) for e in range(3)},3*q%s,i)
assert fails=={(2,),(6,),(2,6)}
print('Shift 11 nonsquare failures:',sorted(fails))

def prime(n):
    return n>1 and all(n%j for j in range(2,isqrt(n)+1))
for n,f in [(2521,[211]),(31081,[2591]),(406561,[17,1993])]:
    assert n%840==1 and prime(n) and all(map(prime,f))
    assert 12*prod(f)==n+11 and tuple(sorted(q%11 for q in f)) in fails
    for s in (3,7):
        k=(n+s)//4
        assert all(pow(q,(s-1)//2,s)==1 for q in range(2,k+1) if k%q==0 and prime(q))
print('All three shift-11 exceptions reached after failure at shifts 3 and 7.')
