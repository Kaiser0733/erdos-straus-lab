from math import isqrt,gcd
def factor(n):
    z=[]
    for d in range(2,isqrt(n)+1):
        if d*d>n:break
        if n%d==0:
            z.append(d)
            while n%d==0:n//=d
    if n>1:z.append(n)
    return z
def bad(n):return any(r%4==3 for r in factor(n+1))
def divs(n):
    for q in range(1,isqrt(n)+1):
        if n%q==0:
            yield q
            if q*q!=n:yield n//q
O=M=0
for m in range(1,16):
    for D in range(1,18):
        k=4*m*D
        for a in range(1,16):
            q=k*a-1
            for n in range(5,500,4):
                if (n*D+a)%q==0 and (n*n-1)%q==0:
                    assert bad(n),(n,m,a,D)
                    O+=1
        for f in divs(4*m*D*D+1):
            Q=(4*m*D*D+1)//f
            for n in range(5,500,4):
                if (n+f)%k==0 and (n*n-1)%k==0:
                    assert f==Q and bad(n),(n,f,Q,m,D)
                    M+=1
for n in range(5,5000,4):
    candidates=[r for r in factor(n+1) if r%4==3]
    if not candidates:continue
    for r in candidates:
        m=(r+1)//4;b=(n+1)//r
        x,y,z=m*b,n*m,n*m*b
        assert (n*n-1)%r==0 and 4*x*y*z==n*(x*y+x*z+y*z)
print("ordinary, mixed zero cases checked",O,M)
