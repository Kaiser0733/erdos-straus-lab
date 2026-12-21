from math import gcd,isqrt

p=2521
def isprime(q):
    return q>1 and all(q%d for d in range(2,isqrt(q)+1))

assert isprime(p) and p%840==1 and not any(isprime(q) for q in range(1,p,840))
V={q for q in range(3,p) if isprime(q) and pow(q,(p-1)//2,p)==p-1}
assert min(V)==11 and len(V)==187

def factor(n):
    f={}
    for d in range(2,isqrt(n)+1):
        while n%d==0:
            f[d]=f.get(d,0)+1
            n//=d
        if d*d>n:break
    if n>1:f[n]=f.get(n,0)+1
    assert all(isprime(q) for q in f)
    return f

E={}; R={}; shifts={}; good={}; ix={}
for q in V:
    k=q if q%4==3 else 3*q
    assert (p+k)%4==0
    C=(p+k)//4
    assert gcd(C,k)==1
    f=factor(C)
    R[q]={1}
    for r,e in f.items():
        R[q]={a*pow(r,j,k)%k for a in R[q] for j in range(-e,e+1)}
    E[q]=set(f)&V
    assert E[q] and q not in E[q]
    shifts[q]=(k,C,f)
    good[q]=((-pow(p,-1,k))%k in R[q], (-1)%k in R[q])
    stab={h for h in R[q] if {h*a%k for a in R[q]}==R[q]}
    ix[q]=sum(gcd(t,k)==1 for t in range(1,k))//len(stab)
    
def successors(q):
    found=set(); todo=list(E[q])
    while todo:
        r=todo.pop()
        if r in found:continue
        found.add(r);todo.extend(E[r])
    return found

cyc=[11,211,683,89,17,643,113]
assert all(E[q]=={cyc[(i+1)%len(cyc)]} for i,q in enumerate(cyc))
assert all(good[q]==(False,False) for q in cyc)
G=sorted(q for q in V if any(good[q]))
assert len(G)==4 and all(q not in successors(q) for q in G)
for q in cyc:
    print(q,shifts[q],len(R[q]),ix[q],good[q])
print("Successes (all off-cycle):",[(q,shifts[q],good[q]) for q in G])
assert set(cyc)=={q for q in V if q in successors(q)}
print("Cycle vertices:",sorted(cyc))

# Independent ordinary Type II rescue, not a vertex success in the graph.
a,c,D,q=4,3,1,47
b=(p*c+a)//q
assert q*b==p*c+a and q+1==4*D*a*c
x,y,z=D*a*b,p*D*a*c,p*D*b*c
assert len({x,y,z})==3 and 4*x*y*z==p*(x*y+x*z+y*z)
print("Certified rescue:",x,y,z)
