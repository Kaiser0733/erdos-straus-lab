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
def primes(n):
    p=3
    while p*p<=n:
        while n%p==0:yield p;n//=p
        p+=2
    if n>1:yield n
def predicted(B,m):
    v,n=components(m)
    y=pow(B,v,Q)
    sg=1 if y in S else -1
    j=next(i for i in range(1,11) if sg*pow(2,i,Q)%Q==y)
    rs=[p%11 for p in primes(n)]
    if sg>0:
        z=[r for r in rs if r not in {0,1,10}]
        return ((y in {4,13} and all(r==1 for r in rs)) or
            (j in E[1] and (not z or len(z)==1 and j*z[0]%11 in E[1])))
    A={j}
    for r in rs:A|={r*a%11 for a in A}
    ok=A<=E[-1]
    if ok:assert sum(r!=1 for r in rs)<=4
    return ok
def try_shift(B,m):
    v,n=components(m)
    y=pow(B,v,Q)
    u=(pow(y,n,Q)+1)%Q
    if not u:return ('singular',)
    for d in range(1,n+1,2):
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
miss=win=sing=0
for B in range(2,22):
    for m in range(1,2001):
        c=try_shift(B,m)
        assert (c is None)==predicted(B,m)
        if c is None:miss+=1;continue
        if len(c)==1:sing+=1
        N=24*B**m+1
        x,y,z=witness(B,m,c)
        assert 0<x<min(y,z) and y!=z
        assert N*(x*y+x*z+y*z)==4*x*y*z
        win+=1
print('wins, incl singular, misses:', win,sing,miss)
