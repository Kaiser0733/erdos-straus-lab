from math import gcd,isqrt,prod
p=220150834225519419110082628147267369
r=91823
CERT={
33316027:(2,{2:1,3:1,41:1,135431:1}),
1412946443:(2,{2:1,23:1,79:1,388813:1}),
2825892887:(5,{2:1,1412946443:1}),
p:(11,{2:3,3:3,23:1,307:1,919:1,7993:1,208721:1,33316027:1,2825892887:1})
}
def prove(n):
    if n<1000000:
        assert n>1 and all(n%d for d in range(2,isqrt(n)+1))
        return
    a,f=CERT[n]
    F=prod(q**e for q,e in f.items())
    assert F==n-1 and pow(a,n-1,n)==1
    for q in f:
        prove(q)
        assert gcd(pow(a,(n-1)//q,n)-1,n)==1
prove(p)
prove(r)
q=19
assert p%840==529 and pow(q,(p-1)//2,p)==p-1
assert (p+q)//4==r**7 and p==4*r**7-q
R={pow(r,j,q) for j in range(-7,8)}
assert set(range(1,q))-R=={4,5,18}
assert -pow(p,-1,q)%q==4 and -1%q==18
a,c,D=5,1,1
b=(p+5)//q
assert q*b==p*c+a and q+1==4*D*a*c
x,y,z=D*a*b,p*D*a*c,p*D*b*c
assert len({x,y,z})==3 and 4*x*y*z==p*(x*y+x*z+y*z)
print("Both fixed-shift targets miss in a box of size q−4, but ordinary modulus q=19 solves.")
