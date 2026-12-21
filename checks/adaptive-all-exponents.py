from itertools import product
from functools import lru_cache

Q=23
S={i*i%Q for i in range(1,Q)}
E={sg:{j for j in range(1,11) if (1+sg*pow(2,j,Q))%Q in S} for sg in [1,-1]}
assert E=={1:{1,3,8,10}, -1:{3,4,6,9,10}}
@lru_cache(None)
def choice(u,l):
    t=u*pow(l,-1,Q)%Q
    for e in product(range(3),repeat=4):
        a,b,c,d=e
        w=(2**a*3**b*l**c*t**d)%Q
        if w==17 or w==(-6*u)%Q:return e
for u in range(2,Q):
    misses={l for l in range(2,Q) if choice(u,l)==None}
    assert misses==(S-{1} if u in S else {u} if u in {5,14} else set())
def components(m):
    n=m
    while n%2==0:n//=2
    return m//n,n
def try_shift(B,m):
    v,n=components(m)
    y=pow(B,v,Q)
    u=(pow(y,n,Q)+1)%Q
    if not u:return ('singular',)
    for d in (1,5):
        if n%d:continue
        e=choice(u,(pow(y,d,Q)+1)%Q)
        if e is not None:return (v*d,e)
def witness(B,m,c):
    N=24*B**m+1
    K=(N+23)//4
    if len(c)==1:
        x=N*K//23
        return K,x+1,x*(x+1)
    s,(a,b,e,f)=c
    L=B**s+1
    U=B**m+1
    w=2**a*3**b*L**e*(U//L)**f
    assert K*K%w==0
    if w%23==17:
        return K,N*(K+N*w)//23,(N*K+K*K//w)//23
    return K,N*(K+w)//23,N*(K+K*K//w)//23

def split(B,m):
    assert B in {5,455}
    N=24*B**m+1
    if m%5==0:
        row=try_shift(B,m)
        assert row
        return witness(B,m,row)
    def choose(s,mode,t):
        K=(N+s)//4
        assert 4*K==N+s and N>s
        if mode==0:
            assert N%s==0
            T=N*K//s
            return K,T+1,T*(T+1)
        if mode==1:
            w=K//t if t in {3,13} else t
            assert K*K%w==0 and (4*w+1)%s==0
            return K,N*(K+N*w)//s,(N*K+K*K//w)//s
        w=t
        assert K*K%w==0 and (w+K)%s==0
        return K,N*(K+w)//s,N*(K+K*K//w)//s
    if N%11 in {0,7,8}:
        return choose(11,*{0:(0,0),7:(2,1),8:(1,3)}[N%11])
    assert N%11==9
    if B==455:
        if m%2:return choose(19,2,1)
        return choose(779,1,13)
    if N%7 in {0,3,5,6}:
        return choose(7,*{0:(0,0),3:(2,1),5:(2,4),6:(2,2)}[N%7])
    if m%30==18:return choose(71,1,976)
    q={13:41,43:13}[m%60]
    V=(7*N+1)//4
    assert V%q==0
    c=(q+1)//7
    return N*V,c*V//q,c*V
for B in [5,455]:
    for m in range(1,501):
        N=24*B**m+1
        x,y,z=split(B,m)
        assert min(x,y,z)>0 and len({x,y,z})==3 and N*(x*y+x*z+y*z)==4*x*y*z
    print(B,"verified all m=1..500")
from math import gcd
for m,gs in [(15,[2,2,2]),(165,[5,2,2])]:
    n=24*455**m+1
    assert n%840==1 and 455**(2*m)>n
    for p,g in zip([5,7,13],gs):
        assert pow(g,n-1,n)==1 and gcd(pow(g,(n-1)//p,n)-1,n)==1
    print(m,"confirmed primality with",len(str(n)),"digits")

