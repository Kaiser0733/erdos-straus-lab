"""Exact shift-59 criterion for a quartic family. Python 3.8+, no packages."""
from collections import Counter
from math import gcd, isqrt, prod

assert __debug__
s=59
G=set(range(1,s))
QR={a*a%s for a in G}
assert len(QR)==29 and s-1 not in QR and {3,5}<=QR

def extend(E,q):
    # All divisors of (Fq)^2 from those of F^2, modulo s.
    return {a*b%s for a in E for b in (1,q,q*q)}

def succeeds(k,E):
    return (-k)%s in E or 44 in E  # 4*44 == -1 mod 59

E0={1}
for q in (3,5,5):
    E0=extend(E0,q)
assert len(E0)==15

rows={}
square_cases=[]
for x in QR:
    a=(30*x*x-x+1)%s
    b=(30*x*x+x+1)*12%s
    assert a and b
    if a in QR and b in QR:
        square_cases.append(x)
    rows.setdefault(a*b%s,[]).append((x,a))
assert sorted(square_cases)==[7,9,19,21,41,51,57]

# Put all nonsquares first, so every nonempty prefix contains one.
# 1 does nothing, 58 is automatic success (t=58-residue factor times K).
pool=sorted(G-QR-{58})+sorted(QR-{1})
counts=Counter()
exceptional=set()
visited=0

def visit(L,lo,E,d):
    global visited
    visited+=1
    if succeeds(75*d,E):
        return
    counts[len(L)]+=1
    # Every residue factor of A is a submultiset of L, up to ignored 1s.
    H={1}
    for q in L:
        H |= {h*q%s for h in H}
    for x,a in rows.get(d,[]):
        if a in H:
            exceptional.add((x,tuple(sorted(L))))
    # No depth cutoff. Success persists, so only failures branch.
    for i in range(lo,len(pool)):
        q=pool[i]
        visit(L+(q,),i,extend(E,q),d*q%s)

for i,q in enumerate(pool):
    if q not in QR:
        visit((q,),i,extend(E0,q),q)

assert dict(counts)=={1:11,2:57,3:61,4:30,5:14,6:7,7:3,8:1}
assert exceptional=={(1,(30,30)),(1,(2,15,30)),(1,(2,30,30,30)),
                     (57,(2,5,6)),(57,(10,12,30))}
print('Visited:',visited,'failed prefixes:',sum(counts.values()))
print('Exceptions:',sorted(exceptional))

# Full-order primality certificates. Leaves use trial division.
known=set()
def certify(n,w,F):
    assert n>1 and prod(q**e for q,e in F.items())==n-1
    assert all(e>=1 for e in F.values())
    for q in F:
        if q not in known:
            assert 2<=q<400000 and all(q%j for j in range(2,isqrt(q)+1))
        assert gcd(pow(w,(n-1)//q,n)-1,n)==1
    assert pow(w,n-1,n)==1
    known.add(n)

z=757736
y=z*z
n=1+15*y**4
a=y*y//2-y+1
b=(y*y//2+y+1)//5
q=287081922847
certify(q,5,{2:1,3:1,47:1,2687:1,378869:1})
certify(a,5,{2:6,7:4,1933:2,q:1})
certify(b,3,{2:2,5:1,29:1,569:1,347957:1,q:1})
certify(n,19,{2:24,3:1,5:1,7:16,1933:8})
assert n%840==1 and y%59==1 and y%5==1
assert a%59==b%59==30 and 300*a*b==n+59
assert not succeeds(75*a*b,extend(extend(E0,a),b))
k=(n+19)//4
assert n+19==4*k and (k+1)%19==0
u,v,w=k,n*(k+1)//19,n*(k+k*k)//19
assert 0<u<v<w and 4*u*v*w==n*(u*v+v*w+w*u)
print('Prime:',n,'A:',a,'B:',b,'shift 19 rescue verified.')

# Sharp threshold in the unrestricted 300D-59 family.
r=19292821
certify(r,6,{2:2,3:1,5:1,321547:1})
assert all(all(q%j for j in range(2,isqrt(q)+1)) for q in (26021,89))
d=26021*89**7
p=300*d-59
certify(p,43,{2:7,3:1,5:1,7:1,17:1,31:1,59:1,113:1,379:1,r:1})
assert p%840==1 and 26021%59==2 and 89%59==30
E=extend(E0,2)
for _ in range(7):
    E=extend(E,30)
assert not succeeds(75*d,E)
k=(p+23)//4
assert k*k%36==0 and (k+36)%23==0
u,v,w=k,p*(k+36)//23,p*(k+k*k//36)//23
assert 0<u<v<w and 4*u*v*w==p*(u*v+v*w+w*u)
print('Sharpness prime:',p,'shift 23 rescue verified.')
