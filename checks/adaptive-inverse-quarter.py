"""Quarter-threshold inverse theorem: exact prime examples plus local stress tests.
Python 3.8+, standard library; run without -O. No conjectural or numerical oracle.
"""
from itertools import product
from math import gcd, isqrt, prod

assert __debug__
known=set()
def prime(q):
    return q in known or (2<=q<=60000 and all(q%r for r in range(2,isqrt(q)+1)))

def certify(n,a,F):
    assert prod(q**e for q,e in F.items())==n-1
    assert pow(a,n-1,n)==1
    for q,e in F.items():
        assert e>=1 and prime(q) and gcd(pow(a,(n-1)//q,n)-1,n)==1
    known.add(n)

def groups(G,s):
    # Start at the trivial subgroup; adjoin each possible new generator.
    start=frozenset({1})
    known={start}
    todo=[start]
    while todo:
        H=todo.pop()
        for a in G-H:
            W=set()
            b=1
            while b not in W:
                W.update(b*h%s for h in H)
                b=b*a%s
            R=frozenset(W)
            if R not in known:
                todo.append(R)
                known.add(R)
    return [H for H in known if s-1 not in H]

def inspect(n,s,fac,at_floor):
    assert n%840==1 and prime(n) and n>s and gcd(n,s)==1
    k=prod(fac)
    assert 4*k==n+s and all(prime(q) for q in fac)
    G={x for x in range(1,s) if gcd(x,s)==1}
    S={1}
    L=[n%s]+[q%s for q in fac]
    for a in L:
        S={t*b%s for t in S for b in (1,a,pow(a,-1,s))}
    assert S==G-{s-1}
    summary=[]
    for H in groups(G,s):
        idx=len(G)//len(H)
        m=idx//2
        assert len(G)==len(H)*2*m
        outside=[a for a in L if a not in H]
        ell=len(outside)
        assert 2*ell>=m-int(at_floor)
        if len(H)==1:
            assert 2*ell==m-int(at_floor)
        # No cyclic short certificate for any of these quotients.
        for g in G:
            W={}
            for i in range(2*m):
                for h in H:
                    W[pow(g,i,s)*h%s]=min(i,2*m-i)
            if len(W)==len(G):
                assert sum(W[a] for a in outside)>=m
        # The only possible exceptional noncyclic case is the s=51 full group.
        if 2*ell==m and m%4==0 and m>=8:
            assert s==51 and H=={1}
        summary.append((2*m,ell))
    print('prime',n,'shift',s,'(quotient order, outside length)',sorted(summary))

q=123621653
certify(q,3,{2:2,7:1,11:1,53:1,7573:1})
n=260436208808161
certify(n,17,{2:5,3:2,5:1,7:1,11:1,19:1,q:1})
inspect(n,51,[23,40823]+[37]*5,False)
assert pow(6,8,17)==16
for a,j,k in [(n,1,0),(37,-1,0),(23,1,1),(40823,1,1),(-1,8,1)]:
    assert a%17==pow(6,j,17) and a%3==pow(-1,k,3)

r=11811493
certify(r,5,{2:2,3:2,7:1,11:1,4261:1})
p=45875188707425281
certify(p,19,{2:10,3:2,5:1,7:1,12041:1,r:1})
inspect(p,43,[13]*4+[53]*4+[50891],True)
assert all(pow(20,42//d,43)!=1 for d in (2,3,7))
for a,j in [(p,3),(13,2),(53,-2),(50891,-3),(-1,21)]:
    assert a%43==pow(20,j,43)

def rescue(n,s,t,kind):
    k=(n+s)//4
    assert 4*k==n+s and k*k%t==0
    if kind==1:
        assert (4*t+1)%s==0
        y,z=n*(k+n*t)//s,(n*k+k*k//t)//s
    else:
        assert (k+t)%s==0
        y,z=n*(k+t)//s,n*(k+k*k//t)//s
    assert min(k,y,z)>0 and len({k,y,z})==3
    assert 4*k*y*z==n*(k*y+k*z+y*z)
rescue(n,23,201,1)
rescue(p,19,5,2)
print('Both alternative shifts give exact distinct positive unit fractions.')

# Finite stress test of the local theorem; not part of its proof.
def stress(dims):
    G=list(product(*(range(d) for d in dims)))
    zero=G[0]
    m=len(G)//2
    assert len(G)==2*m
    U={x:{y:tuple((a+b)%d for a,b,d in zip(x,y,dims)) for y in G} for x in G}
    neg={x:tuple((-a)%d for a,d in zip(x,dims)) for x in G}
    def order(a):
        t=zero
        for j in range(1,len(G)+1):
            t=U[a][t]
            if t==zero:
                return j
    orders={x:order(x) for x in G}
    invol=[a for a in G[1:] if orders[a]==2]
    squares={U[a][a] for a in G}
    directions=[a for a in G[1:] if a<=neg[a] and orders[a]>=4]
    norms=[]
    for a in directions:
        if orders[a]==2*m:
            norm={zero:0}
            b=zero
            for k in range(1,m+1):
                b=U[b][a]
                norm[b]=norm[neg[b]]=k
            norms.append(norm)
    def boundary(L,tau):
        if m%4 or m<8 or 2*len(L)!=m:
            return False
        for a in set(L):
            if orders[a]!=m:
                continue
            A={zero}
            b=zero
            for j in range(m):
                b=U[a][b]
                A.add(b)
                if j==m//2-1:
                    c=U[tau][b]
            if c in A or orders[c]!=2:
                continue
            b=U[a][c]
            k=sum(x in (a,neg[a]) for x in L)
            h=sum(x in (b,neg[b]) for x in L)
            if k*h and k%2==h%2==0 and k+h==len(L):
                return True
        return False
    counts=[0,0]
    for tau in invol:
        def visit(L,S,total,lo):
            if tau in S or any(a!=zero and all(U[a][u] in S for u in S) for a in S):
                return
            if 2*len(L)>=m and total in squares:
                short=any(sum(d[a] for a in L)<m for d in norms)
                assert short or boundary(L,tau),(dims,tau,L,S)
                counts[int(not short)]+=1
            if len(L)==m-1:
                return
            for j in range(lo,len(directions)):
                a=directions[j]
                W=S|{U[a][u] for u in S}|{U[neg[a]][u] for u in S}
                visit(L+(a,),W,U[a][total],j)
        visit((),{zero},zero,0)
    return counts

cases=([(n,) for n in range(2,33,2)]+[(2,n) for n in range(2,17,2)]
       +[(3,6),(3,8),(4,4),(4,6),(4,8),(2,2,2),(2,2,4),(2,2,6),(2,2,2,2)])
checks=[stress(dims) for dims in cases]
print(len(cases),'groups; cyclic/boundary cases:',tuple(map(sum,zip(*checks))))
