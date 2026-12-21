def solve(B,m):
    assert B%35==0 and B%17 in (4,13) and B%19==18
    N=24*B**m+1
    if m%2:
        K=(N+19)//4
        return K,N*(K+1)//19,N*K*(K+1)//19
    if m%4:
        s=119; K=(N+s)//4; w=K//6
    else:
        s=95
        T=B**(m//4)
        A=T*T-2*T+2; C=T*T+2*T+2
        K=6*A*C; w=18*(C if T%19==1 else A)
    assert 4*K==N+s and K*K%w==0 and (4*w+1)%s==0
    return K,N*(K+N*w)//s,(N*K+K*K//w)//s
for m in range(1,1001):
    N=24*455**m+1
    x,y,z=solve(455,m)
    assert 0<x<min(y,z) and y!=z and N%840==1
    assert N*(x*y+y*z+x*z)==4*x*y*z
print("All 1000 exact identities pass.")
