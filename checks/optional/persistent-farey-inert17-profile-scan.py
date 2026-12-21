from math import gcd,isqrt
from time import monotonic
import argparse

P=17
TARGET=(5,7)
BASES={a:tuple(x for x in range(P) if x*x%P==a) for a in range(1,P)}

def roots(a,k):
    for root in BASES.get(a%P,()):
        modulus=P
        v=pow(2*root,-1,P)
        for _ in range(1,k):
            root += modulus*(((a-root*root)//modulus)*v%P)
            modulus*=P
        yield root

def type_i(k):
    N=P**k
    M=(N+1)//2
    B=isqrt(M)
    I=[]
    tries=0
    W=[(w,o,w if o==0 else pow(w,-1,N)) for w in TARGET for o in (0,1)]
    def check(w,meaning,D,u):
        nonlocal tries
        tries+=1
        A=4*D*u
        H=A*u+1
        bound=isqrt(H)
        def candidate_f(f):
            if H%f or (N+f)%A:return
            e=H//f
            s=(N+f)//A
            v,rem=divmod(N*u+s,f)
            if rem or v<u or not e or not s or e*s!=u+v:return
            if gcd(u,v)>1 or gcd(N,D*s*u*v)>1:return
            assert 4*D*u*v==N*e+1
            if meaning==0:
                assert (u+w*v)%N==0
            else:
                assert (v+w*u)%N==0
            I.append((w,meaning,D,u,v,e,s))
        f=-N%A
        if 0<f<=bound:candidate_f(f)
        e=-pow(N,-1,A)%A
        if 0<e<=bound and H%e==0 and (H//e!=f or f>bound):candidate_f(H//e)
    for u in range(1,B+1):
        if u%P:
            d0=-pow(4*u*u,-1,N)
            max_D=M//u
            for w,o,coefficient in W:
                D=d0*coefficient%N
                if 0<D<=max_D:check(w,o,D,u)
    # Group the requested coefficients by Legendre sign; one square root
    # for each group supplies all the others after fixed unit multiplications.
    groups={}
    for w,o,coefficient in W:
        g=pow(coefficient%P,(P-1)//2,P)
        if g not in groups:groups[g]=(coefficient,[])
        base,ls=groups[g]
        x=next(roots(coefficient*pow(base,-1,N)%N,k))
        ls.append((w,o,x))
    for D in range(1,B+1):
        if D%P:
            a0=-pow(4*D,-1,N)
            max_u=M//D
            for base,ls in groups.values():
                r0=next(roots(base*a0%N,k),None)
                if r0 is None:continue
                for w,o,x in ls:
                    u=r0*x%N
                    if B<u<=max_u:check(w,o,D,u)
                    if B<N-u<=max_u:check(w,o,D,N-u)
    return I,tries

def type_ii(k):
    N=P**k
    R=P**((k+1)//2)
    M=(N+1)//3
    II=[]
    tries=0
    for w in TARGET:
        wi=pow(w,-1,R)
        for meaning,coefficient in ((0,wi),(1,w)):
            # orientation 0 gives -b/c, 1 gives -c/b.
            for b in range(1,isqrt(M)+1):
                if b%P==0:continue
                c0=-coefficient*b%R
                if c0<b:c0 += R*((b-c0+R-1)//R)
                for c in range(c0,M//b+1,R):
                    tries+=1
                    e=4*b*c-N%(4*b*c)
                    if e>b+c or (b+c)%e or gcd(b,c)>1:continue
                    D=(N+e)//(4*b*c);s=(b+c)//e
                    if D%P==0:continue
                    assert 4*D*b*c==N+e and gcd(N,D*b*c)==1
                    if meaning==0:
                        assert (b+w*c)%R==0
                    else:
                        assert (c+w*b)%R==0
                    II.append((w,meaning,D,b,c,e,s))
    return II,tries

def direct(k):
    """Small independent scan: divisor sampling, not square roots/hyperbola."""
    from functools import lru_cache
    @lru_cache(None)
    def divisors(x):
        return tuple(z for d in range(1,isqrt(x)+1) if x%d==0
                     for z in ([d] if d*d==x else [d,x//d]))
    N=P**k
    I=[]; II=[]
    for A in range(N//4+1,(N+1)//2+1):
        f=4*A-N
        for u in divisors(A):
            for s in divisors(A//u):
                D=A//(u*s)
                v,rem=divmod(N*u+s,f)
                if rem or v<u or gcd(u,v)>1 or gcd(N,D*s*u*v)>1:
                    continue
                e,rem=divmod(u+v,s)
                if not rem and e>0 and 4*D*u*v==N*e+1:
                    I.append((D,u,v,e,s))
    for e in range((-N)%4,(N+4)//3+1,4):
        L=(N+e)//4
        if not e or L%P==0: continue
        for b in divisors(L):
            for c in divisors(L//b):
                if c<b or gcd(b,c)>1 or (b+c)%e: continue
                II.append((L//(b*c),b,c,e,(b+c)//e))
    return I,II

def self_test():
    global TARGET
    saved=TARGET
    for k in (1,3):
        direct_I,direct_II=direct(k)
        N=P**k
        R=P**((k+1)//2)
        def orient(rows,Q):
            out=[]
            for D,b,c,e,s in rows:
                for o,(a,z) in enumerate(((b,c),(c,b))):
                    out.append((-a*pow(z,-1,Q)%Q,o,D,b,c,e,s))
            return out
        expect_I,expect_II=orient(direct_I,N),orient(direct_II,R)
        # Include both the negative controls 5,7 and arbitrary positive controls.
        TARGET=tuple(sorted(set(saved)|
           {x[0] for x in sorted(expect_I)[:10]+sorted(expect_II)[:10]}))
        want_I=sorted(row for row in expect_I if row[0] in TARGET)
        want_II=sorted(row for row in expect_II if row[0] in TARGET)
        # A target may be bigger than R. Congruences use its reduction, but
        # fast output records the unreduced target, so expand expected labels.
        want_II=sorted((w,)+rec[1:] for w in TARGET for rec in expect_II if w%R==rec[0])
        assert sorted(type_i(k)[0])==want_I,(k,'I')
        assert sorted(type_ii(k)[0])==want_II,(k,'II')
        assert want_I and want_II,(k,'missing positive controls')
        print('independent small full-vs-fast check',k,len(want_I),len(want_II),flush=True)
    TARGET=saved

if __name__=='__main__':
  pa=argparse.ArgumentParser()
  pa.add_argument('levels',nargs='*',type=int,default=[1,3,5,7,9,11])
  pa.add_argument('--no-selftest',action='store_true')
  args=pa.parse_args()
  if not args.no_selftest:self_test()
  for k in args.levels:
    assert k>0 and k%2
    a=monotonic()
    I,cI=type_i(k)
    print(k,'I',cI,I,round(monotonic()-a,3),flush=True)
    a=monotonic()
    II,cII=type_ii(k)
    print(k,'II',cII,II,round(monotonic()-a,3),flush=True)
