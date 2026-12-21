from itertools import product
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

    def odd_case(L):
        if m<9 or 2*len(L)+1!=m:
            return False
        if any(sorted(d[a] for a in L)==[2]*(len(L)-2)+[3,3] for d in norms):
            return True
        if m==9 and not norms and len(set(L))==2 and all(orders[a]==6 for a in L):
            a,b=set(L)
            return L.count(a)==2 and L.count(b)==2 and orders[U[a][b]]!=2 and orders[U[a][neg[b]]]!=2
        return False
    counts=[0,0,0]
    for tau in invol:
        def visit(L,S,total,lo):
            if tau in S or any(a!=zero and all(U[a][u] in S for u in S) for a in S):
                return
            if L and 2*len(L)>=m-1 and total in squares:
                short=any(sum(d[a] for a in L)<m for d in norms)
                assert short or boundary(L,tau) or odd_case(L),(dims,tau,L,S)
                counts[0 if short else 1 if boundary(L,tau) else 2]+=1
            if len(L)==m-1:
                return
            for j in range(lo,len(directions)):
                a=directions[j]
                W=S|{U[a][u] for u in S}|{U[neg[a]][u] for u in S}
                visit(L+(a,),W,U[a][total],j)
        visit((),{zero},zero,0)
    return counts

cases=([(n,) for n in range(2,41,2)]+[(2,n) for n in range(2,17,2)]
       +[(3,6),(3,8),(3,12),(5,10),(4,4),(4,6),(4,8),(2,2,2),(2,2,4),(2,2,6),(2,2,2,2)])
checks=[stress(dims) for dims in cases]
print(len(cases),'groups; cyclic/even boundary/odd boundary cases:',tuple(map(sum,zip(*checks))))
