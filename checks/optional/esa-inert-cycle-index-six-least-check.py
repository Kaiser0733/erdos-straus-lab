from math import gcd,isqrt,prod

P=79489536166549236911004604941601
F={
31:{2:4,223:1,5569614361445434200602901131:1},
223:{2:7,17:1,41:2,197:1,307:1,89829455120620958269:1},
307:{19:1,31:1,79:1,101:1,113:1,37420343358490544545259:1}
}
CERT={
2552799367:(3,{2:1,3:2,13:1,107:1,101957:1}),
79489536166549236911004604941601:(31,{2:5,3:1,5:2,13:1,23:1,29:1,53:1,151:1,322613:1,579533:1,2552799367:1}),
10344071:(29,{2:1,5:1,11:1,271:1,347:1}),
16351685617:(5,{2:4,3:1,7:1,593:1,82067:1}),
53843543431260614903:(5,{2:1,13:1,5813:1,21787:1,16351685617:1}),
5569614361445434200602901131:(2,{2:1,5:1,10344071:1,53843543431260614903:1}),
4333009:(13,{2:4,3:1,90271:1}),
2383154951:(7,{2:1,5:2,11:1,4333009:1}),
89829455120620958269:(2,{2:2,3:2,17:1,211:1,291899:1,2383154951:1}),
65420263:(3,{2:1,3:2,59:1,229:1,269:1}),
924706309:(6,{2:2,3:1,101:1,762959:1}),
37420343358490544545259:(2,{2:1,11:1,31:1,907:1,65420263:1,924706309:1})
}
done=set()
def prime(n):
    if n in done:return
    if n<1000000:
        assert n>1 and all(n%d for d in range(2,isqrt(n)+1))
    else:
        a,f=CERT[n]
        assert prod(q**e for q,e in f.items())==n-1
        assert pow(a,n-1,n)==1
        for q in f:
            prime(q)
            assert gcd(pow(a,(n-1)//q,n)-1,n)==1
    done.add(n)

prime(P)
assert P%840==121 and all(pow(t,(P-1)//2,P)==1 for t in (2,3,5,7,11,13,17,19,23,29))
for q,r in ((31,223),(223,307),(307,31)):
    prime(q)
    assert q%12==7 and pow(q,(P-1)//2,P)==P-1
    C=(P+q)//4
    assert prod(ell**e for ell,e in F[q].items())==C
    H={x for x in range(1,q) if pow(x,(q-1)//6,q)==1}
    R=S={1}
    inert=set()
    for ell,e in F[q].items():
        prime(ell)
        R={x*pow(ell,j,q)%q for x in R for j in range(-e,e+1)}
        if pow(ell,(P-1)//2,P)==P-1:inert.add(ell)
        if ell!=r:
            assert ell%q in H
            S={x*pow(ell,j,q)%q for x in S for j in range(-e,e+1)}
    assert inert=={r} and F[q][r]==1
    assert S==H
    assert {x for x in R if {x*y%q for y in R}==R}==H
    assert len(R)*2==q-1 and len(H)*6==q-1
    assert -pow(P,-1,q)%q not in R and q-1 not in R
    print("q",q,"successor",r,"H size",len(H),"box size",len(R))

a,c,D,q=15,1,1,59
b=(P*c+a)//q
assert q*b==P*c+a and q+1==4*D*a*c
x,y,z=D*a*b,P*D*a*c,P*D*b*c
assert len({x,y,z})==3 and 4*x*y*z==P*(x*y+x*z+y*z)
print("P and every factor proved prime; fallback split:",x,y,z)
