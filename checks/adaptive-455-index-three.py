from math import gcd
rows=[
 (8,12,111,2,0,578,34,88),
 (4,84,107,1,0,1899,633,None),
 (16,84,27,1,2,1421,203,4),
 (28,84,43,2,0,289,17,12),
 (40,84,3,1,1,29,29,1),
 (52,84,87,2,0,2,2,85),
 (64,84,43,1,1,1,1,32),
 (76,84,551,1,1,108,108,524)]
def verify(B):
    for j,P,s,kind,k,r,J,t in rows:
        K=6*B**j+(s+1)//4
        delta=6*B**j*(B**P-1)
        assert K%J==0 and delta%J==0
        if t is not None:assert K%s==t and delta%s==0
        if k==0:assert J*J%r==0
        else:assert J**k%r==0 and gcd(r,s)==1
        w=r if k==0 else K**k//r
        if kind==1:assert (4*w+1)%s==0
        else:assert (K+w)%s==0 and gcd(K,s)==1
def split(B,m):
    N=24*B**m+1
    if m%2:s=19;kind=2;w=1
    elif m%4:
        s=119;kind=1;w=(N+s)//24
    elif m%12==0:
        T=B**(m//3)
        assert T%20==5
        c=(3*T+5)//20
        e=4*T*T-6*T+9
        b=c*e-2
        return 10*b,10*c*N,5*b*c*N
    else:
        j,P,s,kind,k,r,J,t=next(row for row in rows if m%row[1]==row[0])
        w=r if k==0 else ((N+s)//4)**k//r
    K=(N+s)//4
    assert K*K%w==0
    if kind==1:
        assert (4*w+1)%s==0
        return K,N*(K+N*w)//s,(N*K+K*K//w)//s
    assert (K+w)%s==0 and gcd(K,s)==1
    return K,N*(K+w)//s,N*(K+K*K//w)//s
verify(455)
for m in range(1,1001):
    N=24*455**m+1
    x,y,z=split(455,m)
    assert N%840==1 and 0<x<min(y,z) and y!=z
    assert 4*x*y*z==N*(x*y+x*z+y*z)
print("All eight modular progressions and 1000 exact identities passed.")
