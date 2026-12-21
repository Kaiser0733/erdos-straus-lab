def standard(N,a,c,d):
    Q=4*a*c*d-1
    assert (c*N+a)%Q==0
    b=(c*N+a)//Q
    return a*b*d,N*a*c*d,N*b*c*d
def solve(H,m):
    N=3*H**m+1
    if N==7:return 2,15,210
    if m%4:
        if N%5==0:return tuple(k*(N//5) for k in (2,4,20))
        return standard(N,*{2:(1,2,2),3:(2,1,2)}[N%5])
    if m%3:
        if H%7 in (2,3,4,5):
            if N%7==0:return tuple(k*(N//7) for k in (2,15,210))
            return standard(N,1,1,2)
        return standard(N,*{3:(1,6,4),15:(1,5,1)}[N%19])
    T=H**(m//3)
    A=T+3
    C=T*T-3*T+9
    f,e=(7*C,3*A//7) if T%7==4 else (21*A,C//7)
    assert f*e==N+80 and (f+1)%40==0
    c=(f+1)//40; b=c*e-2
    return 10*b,10*c*N,5*b*c*N
count=0
for H in range(2,1331,2):
    if H%5 not in (2,3) or H%7==0:continue
    if H%7 not in (2,3,4,5) and H%19 not in (7,8,11,12):continue
    for m in range(1,61):
        N=3*H**m+1;x,y,z=solve(H,m)
        assert min(x,y,z)>0 and len({x,y,z})==3
        assert 4*x*y*z==N*(x*y+x*z+y*z)
        count+=1
print(count,"exact triples")
