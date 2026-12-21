"""Exact check of seven starts and root-period conditions. Run without -O."""
assert __debug__
from math import gcd
rows=[(0,1,0),(3,0,0),(-2,0,1),(3,1,0),(4,-2,0),(-4,2,0),(4,0,1)]
root_e=[(0,1,0),(3,0,0),(3,0,1),(3,1,0),(0,2,0),(0,2,0),(4,0,4)]
mods=[11,63,39,95,35,35,9999]
vals=[1,36,33,20,10,25,6444]
degrees=[4,3,5,4,4,4,3]
for e,a,s,z,d in zip(rows,root_e,mods,vals,degrees):
    assert 1800%d==0
    T=[(t-12)%1800+12 for t in e]
    C=[(j-i)//d for i,j in zip(a,T)]
    assert all(x>=0 and (j-i)%d==0 for i,j,x in zip(a,T,C))
    Y=2**C[0]*3**C[1]*5**C[2]
    assert Y%s==z
    for q in (2,3,5):assert z*(pow(q,1800//d,s)-1)%s==0
    n=1+2**T[0]*3**T[1]*5**T[2]
    K=(n+s)//4
    if s==11:D=Y*Y//2+Y+1
    if s==39:D=2*(Y+1)
    if s==95:D=18*(Y*Y+2*Y+2)
    if s==9999:D=K*(Y+1)//125
    if s in (35,63):
        if s==35:
           if z==25:Y=-Y
           x,y=9,Y*Y//2+Y+1
        else:
           x,y=1,2*(Y*Y-2*Y+4)
        assert K%x==K%y==(x+y)%s==0 and gcd(x*y,s)==1
        h=gcd(x,y);x//=h;y//=h
        tri=(K,n*K//(x*y)*((x+y)//s)*x,n*K//(x*y)*((x+y)//s)*y)
    else:
        assert K*K%D==(4*D+1)%s==0
        tri=(K,(n*K+n*n*D)//s,(n*K+K*K//D)//s)
    x,y,z0=tri
    assert 4*x*y*z0==n*(x*y+x*z0+y*z0)
    assert len(set(tri))==3
    print(e,s,T,'OK')
