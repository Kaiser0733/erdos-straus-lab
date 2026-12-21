from math import gcd
def cubic(T):
    assert T>0 and T%20==5
    N=24*T**3+1
    c=(3*T+5)//20; e=4*T*T-6*T+9; b=c*e-2
    assert 40*b==N+e and b>2
    return (10*b,10*c*N,5*b*c*N)
def split(m):
    N=24*5**m+1
    if m%3==0:return cubic(5**(m//3))
    if m%6!=1:
        K=(N+7)//4; s=7
        w={2:2,4:0,5:1}[m%6]
    elif m%30 in {1,7,19}:
        K=(N+11)//4; s=11
        if m%30==19:
            w=K//3
            assert K%3==0 and (4*w+1)%11==0
            return (K,N*(K+N*w)//s,(N*K+K*K//w)//s)
        w={1:0,7:1}[m%30]
    elif m%30==13:
        q={13:41,43:13}[m%60]
        V=(7*N+1)//4; c=(q+1)//7
        assert V%q==0
        return (N*V,c*V//q,c*V)
    else:
        assert m%30==25 and (N+23)%1563==0
        b=(N+23)//1563
        return (391*b,391*N,17*b*N)
    if w==0:
        assert N%s==0
        H=N*K//s
        return (K,H+1,H*(H+1))
    assert K*K%w==0 and (K+w)%s==0
    return (K,N*(K+w)//s,N*(K+K*K//w)//s)
for m in range(1,2001):
    N=24*5**m+1
    x,y,z=split(m)
    assert min(x,y,z)>0 and len({x,y,z})==3
    assert 4*x*y*z==N*(x*y+x*z+y*z)
for i in range(1000):
    T=5+20*i; N=24*T**3+1
    x,y,z=cubic(T)
    assert 0<x<y<z and 4*x*y*z==N*(x*y+x*z+y*z)
N=24*5**324+1
assert len(str(N))==228 and N%840==361 and 5**648>N
assert pow(2,N-1,N)==1 and gcd(pow(2,(N-1)//5,N)-1,N)==1
print("All 3000 identities and the order certificate passed.")
