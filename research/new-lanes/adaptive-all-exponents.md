# Two complete infinite sequences, including all exponents in the hard 455 family

December 16, 2026. Candidate elementary theorem, independently checkable. This is a family result only, not a proof for arbitrary primes. No originality claim. It strengthens the previous 15-divisibility result at both displayed bases.

**For every integer m≥1 and B=5 or 455, the number N=24B^m+1 has three distinct positive integers x,y,z with 4/N=1/x+1/y+1/z.** Every N at B=455 is 1 modulo 840. No assertion about infinitely many primes. The leading case m=0, if desired, is N=25 with the scaled triple (10,20,100).

The construction uses a bounded number of residue tests and never factors N or B^m+1. Use only the 2-adic valuation of m to vary the cyclotomic split; the odd part of m need not be factored.

## Shared recipe

For a chosen shift s≡3 mod4 put K=(N+s)/4, assuming N>s. For a positive divisor w of K² either line below produces a split. Congruences in each line are modulo s.
 
* I: \(4w\equiv-1\) yields \((K,\,N(K+Nw)/s,\,(NK+K^2/w)/s)\).
* II: \(w\equiv-K\) and \(\gcd(K,s)=1\) yield \((K,\,N(K+w)/s,\,N(K+K^2/w)/s)\).
* S: When s|N, use \(T=NK/s\) and \((K,T+1,T(T+1))\).

In I, w is a unit. Using N≡4K, both numerators vanish modulo s; the same is true for II since w is then a unit. For the final two denominators P,Q one has \((sP-NK)(sQ-NK)=(NK)^2\), i.e. \(1/P+1/Q=s/(NK)=4/N-1/K\). Both exceed K, and \(P/Q=Nw/K>1\) in I and \(w/K\ne1\) in II (s odd and >1). S follows from \(1/T=1/(T+1)+1/(T(T+1))\), with \(T>K\).

## Multiples of five: one two-choice test

If 5|m write \(m=2^v n\) with n odd and \(Y=B^{2^v}\). Put \(U=Y^n+1\), so at s=23 one has K=6U. If 23|U, use S since N=24U−23. Otherwise choose **only** d=1 or d=5. Then \(L=Y^d+1\) divides U because n/d is odd. Form
\[
 w=2^a3^b L^c (U/L)^f,\quad a,b,c,f\in\{0,1,2\}.
\]
Each w divides K². Modulo 23, at least one of these 162 choices has w=17=−1/4 or w=−6U, so I or II applies.

Here is a complete small certificate, independent of analytic counting. The only residues y∈{2,…,21} that fail the test for even one hypothetical U∈{2,…,22} are 7,11,15. The loop tests a superset of possible pairs (Y,U), since it does not require U−1 to be a power of Y. Both bases avoid the exceptions: for B=455 one has B≡18, a nonidentity square; at B=5 either v=0 and Y≡5, or v≥1 and Y is a nonidentity square. All nonidentity squares have order 11 and avoid 7,11,15. No residue 1 occurs for either L or U because B is a unit. Neither d=1 nor d=5 can give L=0 here, as that would force 23|U.

```python
from itertools import product
def succeeds(u,l):
    T=u*pow(l,-1,23)%23
    for a,b,c,f in product(range(3),repeat=4):
        w=2**a*3**b*l**c*T**f
        if w%23 in {17,-6*u%23}:return True
    return False
assert [y for y in range(2,22) if any(not any(succeeds(u,(pow(y,d,23)+1)%23)
    for d in (1,5)) for u in range(2,23))]==[7,11,15]

```

## Other exponents: reduction modulo 11

For \(m\equiv1,2,3,4\bmod5\) the N residues are respectively:

| B | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| 5 | 0 | 7 | 9 | 8 |
| 455 | 9 | 0 | 8 | 7 |

Indeed B≡5 or 4, both of order 5. At shift 11:
* N≡0 gives S.
* N≡7=−4 gives II with w=1.
* N≡8=−3 gives I with w=K/3: 3|K as N≡1 mod3, and \(4w=(N+11)/3\equiv-1\bmod11\).

## The remaining 455 class

Only m≡1 mod5 remains.
* If m≡1 mod10, B≡−1 mod19 gives N≡−23≡−4 mod19. Use shift 19, II with w=1.
* If m≡6 mod10, use \(s=779=19\cdot41\). Modulo 19 one has \(N\equiv25\equiv-13\). Modulo 41 one has B≡4, \(4^5\equiv-1\), so \(N\equiv24(-4)+1=-95\equiv-13\). Thus 779|N+13. Further \(13\mid B\) and \(779\equiv-1\bmod13\), hence 13|K. Use I with \(w=K/13\): \(4w=(N+779)/13\equiv-1\bmod779\).

## The remaining 5 class

Only \(m\equiv3\bmod5\) remains, i.e. \(m\equiv3,8,13,18,23,28\bmod30\). Since \(5^6\equiv1\bmod7\), the corresponding N residues modulo 7 are \(5,6,2,4,3,0\).
* At N≡0 use shift 7 and S. For N≡5,6,3 use shift 7 and II with w=4,2,1 respectively. They are −K mod7 and divide K² because K is even by N≡1 mod8.
* If m≡18 mod30 use s=71 and I with w=976. Indeed \(5^{30}\equiv1,\ 5^{18}\equiv-3\bmod61\), so 61 divides \(N+71=24(5^m+3)\), which is also divisible by 16. Therefore \(K\) is a multiple of \(4\cdot61\), making \(976=16\cdot61\) a divisor of K². Finally \(4\cdot976+1=55\cdot71\).
* If m≡13 mod30 put \(V=(7N+1)/4\). For m≡13 mod60, \(5^{60}\equiv1,\ 5^{13}\equiv-2\bmod41\), giving \(N\equiv-6\bmod41\) and \(q=41\mid V\). For m≡43 mod60, \(5^{60}\equiv1,\ 5^{43}\equiv8\bmod13\), giving \(N\equiv-2\bmod13\) and \(q=13\mid V\). In either case set \(c=(q+1)/7\) and take
  \[
   (NV,\ cV/q,\ cV).
  \]
  These are distinct since \(1<q\) and \(c<N\). The last two terms sum to \(7/V=4/N-1/(NV)\).

The 455 proof also works for every positive B with
\(B\equiv4\bmod11,\ B\equiv-1\bmod19,\ B\equiv4\bmod41,\ 13\mid B,\)
and residue modulo 23 outside \(\{0,1,-1,7,11,15\}\). The base-5 proof likewise works for every odd positive B congruent to 5 at 7,11,13,41,61, subject to that same condition modulo 23. These are nonempty positive-density base families. For the first class, a base smaller than 33 could only affect the condition \(N>779\) at very small m, but shift 779 is used only for m≥6. All allowed bases under the second condition have B≥5.

## Verification and limits

The earlier 42- and 440-digit prime certificates are inside the first family at exponents 15 and 165. For each prime q|455 and listed witness g the script verifies \(g^{N-1}=1\bmod N\) and \(\gcd(g^{(N-1)/q}-1,N)=1\). Thus the order of g at every prime dividing N contains the full q-part of N−1. Consequently every such prime is \(1\bmod455^m\), hence larger than \(\sqrt N\), proving primality.

The following standalone check covers the exact formulas for m=1,…,500 at both bases, plus the order certificates. It is supplementary; the proof for arbitrary m rests on the congruences above and the small finite certificate, not on testing 500 exponents. This does not assert that all exponents use the same shift or that every prime is of one of these forms.

```python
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

```
