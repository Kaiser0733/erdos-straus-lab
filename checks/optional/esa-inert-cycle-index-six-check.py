from math import gcd,isqrt,prod

P=495446061762091700421489841
F={
31:{2:2,223:1,138858201166505521418579:1},
223:{2:2,17:1,41:2,197:1,307:1,17916581997005063:1},
307:{19:1,31:1,79:1,101:1,113:1,233235248824502279:1}
}
CERT={
89430242979001:(13,{2:3,3:1,5:3,7:1,11:1,167:1,773:1,2999:1}),
44391251:(2,{2:1,5:4,17:1,2089:1}),
1154172527:(5,{2:1,13:1,44391251:1}),
23083450541:(2,{2:2,5:1,1154172527:1}),
495446061762091700421489841:(11,{2:4,3:1,5:1,89430242979001:1,23083450541:1}),
5258807:(5,{2:1,7:1,149:1,2521:1}),
5101484003907301:(6,{2:2,3:2,5:2,59:1,18269:1,5258807:1}),
138858201166505521418579:(2,{2:1,7:1,31:1,59:1,1063:1,5101484003907301:1}),
4212139:(3,{2:1,3:1,7:2,14327:1}),
303825647:(5,{2:1,4493:1,33811:1}),
17916581997005063:(5,{2:1,7:1,4212139:1,303825647:1}),
25434252451:(10,{2:1,3:3,5:2,1039:1,18133:1}),
152605514707:(3,{2:1,3:1,25434252451:1}),
233235248824502279:(11,{2:1,787:1,971:1,152605514707:1})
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
assert P%840==121 and all(pow(t,(P-1)//2,P)==1 for t in (2,3,5,7))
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

a,c,D,q=1,3,1,11
b=(P*c+a)//q
assert q*b==P*c+a and q+1==4*D*a*c
x,y,z=D*a*b,P*D*a*c,P*D*b*c
assert len({x,y,z})==3 and 4*x*y*z==P*(x*y+x*z+y*z)
print("P and every factor proved prime; fallback split:",x,y,z)
