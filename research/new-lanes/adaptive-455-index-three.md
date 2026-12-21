# The hard 455 sequence also has exact radical cutoff 3

December 16, 2026. This strengthens the three-case fourth-root construction by bringing the largest necessary radical index down to three at B=455. It does not improve that shorter construction's number of cases. No priority claim or assertion of infinitely many prime values.

**Claim.** All \(N=24\cdot455^m+1,\ m\ge1\), hence all \(N\equiv1\bmod840\) within this sequence, have a split from one finite menu of rational functions in \(((N-1)/24)^{1/3}\). No finite menu in both \(\sqrt{N}\) and \(\sqrt{N-1}\), even with arbitrary complex coefficients, covers this sequence. The negative result follows from the general positive-quadratic argument in the index-three note, taking \(t_j=455^{j!}\) and \(P=24t^2+1\). This is an all-output result, not a statement restricted to prime values.

For a shift s below put \(K=(N+s)/4\). For \(w\mid K^2\), use either recipe:
* I if \(4w\equiv-1\bmod s\): \((K,N(K+Nw)/s,(NK+K^2/w)/s)\).
* II if \(w\equiv-K\bmod s\) with \(\gcd(K,s)=1\): \((K,N(K+w)/s,N(K+K^2/w)/s)\).

Since \(N\equiv4K\bmod s\), all entries are integers and the final two P,Q obey \((sP-NK)(sQ-NK)=(NK)^2\). They exceed K as N>s, and \(P/Q=Nw/K>1\) in I, \(P/Q=w/K\ne1\) in II.

Use these four main cases:

1. For m odd, \(N\equiv-4\bmod19\) since \(455\equiv-1\bmod19\). Use s=19, II, w=1.
2. For \(m\equiv2\bmod4\), \(455\equiv-4\bmod17\) gives \(N\equiv-6\bmod17\) and \(455\equiv0\bmod7\) gives \(N\equiv-6\bmod7\). Use s=119, I, w=K/6 since \(N\equiv1\bmod24\).
3. For \(12\mid m\), \(T=455^{m/3}\equiv5\bmod20\). Put \(c=(3T+5)/20,\ e=4T^2-6T+9,\ b=ce-2\). Then \(40b=N+e,\ b+2=ce\), so \((10b,10cN,5bcN)\) works with three distinct positive entries.
4. For the remaining m, use the following finite table. The columns \(j,P\) mean \(m\equiv j\bmod P\). The verifier column J gives the guaranteed divisor of K. A dash means K modulo s is not needed.

| j | P | s | recipe | w | J | K mod s |
|---|---|---|---|---|---|---|
| 8 | 12 | 111 | II | 578 | 34 | 88 |
| 4 | 84 | 107 | I | 1899 | 633 | – |
| 16 | 84 | 27 | I | K²/1421 | 203 | 4 |
| 28 | 84 | 43 | II | 289 | 17 | 12 |
| 40 | 84 | 3 | I | K/29 | 29 | 1 |
| 52 | 84 | 87 | II | 2 | 2 | 85 |
| 64 | 84 | 43 | I | K | 1 | 32 |
| 76 | 84 | 551 | I | K/108 | 108 | 524 |

The first row handles m≡8 mod12. The other seven are all m≡4 mod12. The last two columns follow by direct modular powering: at \(m=j\), \(K_j=6\cdot455^j+(1+s)/4\) has those residues, and \(K_{j+P}-K_j=6\cdot455^j(455^P-1)\) is divisible by J and by s whenever its residue is needed. The geometric sum then propagates the column to the whole progression. The displayed J ensures \(w\mid K^2\) in each row (e.g. \(1421=7^2\cdot29\mid203^2\)). Where division is used the divisor is coprime to s. For s=107, \(4\cdot1899+1=71\cdot107\), regardless of K modulo s. In the other rows the last column verifies the corresponding target directly.

The base need not even be 455 specifically. Take any B congruent to 455 modulo \(20\cdot35\cdot17\cdot19\cdot\prod_{\rm rows} J s\), and the same code and proof apply since all congruence checks involve only these moduli. Thus a positive-density set of bases works **for all exponents**. For that last assertion, using \(K_j=6B^j+(1+s)/4\) is essential: no extra factor 4 is lost in inspecting K. Every B in these classes is divisible by 5, as required by the square-root obstruction.

```python
from math import gcd
rows=[
 (8,12,111,2,0,578,34,88),
 (4,84,107,1,0,1899,633,None),
 (16,84,27,1,2,1421,203,4),
 (28,84,43,2,0,289,17,12),
 (40,84,3,1,1,29,29,1),
 (52,84,87,2,0,2,2,85),
 (64,84,43,1,1,1,1,32),
 (76,84,551,1,1,108,108,524)]
def verify(B):
    for j,P,s,kind,k,r,J,t in rows:
        K=6*B**j+(s+1)//4
        delta=6*B**j*(B**P-1)
        assert K%J==0 and delta%J==0
        if t is not None:assert K%s==t and delta%s==0
        if k==0:assert J*J%r==0
        else:assert J**k%r==0 and gcd(r,s)==1
        w=r if k==0 else K**k//r
        if kind==1:assert (4*w+1)%s==0
        else:assert (K+w)%s==0 and gcd(K,s)==1
def split(B,m):
    N=24*B**m+1
    if m%2:s=19;kind=2;w=1
    elif m%4:
        s=119;kind=1;w=(N+s)//24
    elif m%12==0:
        T=B**(m//3)
        assert T%20==5
        c=(3*T+5)//20
        e=4*T*T-6*T+9
        b=c*e-2
        return 10*b,10*c*N,5*b*c*N
    else:
        j,P,s,kind,k,r,J,t=next(row for row in rows if m%row[1]==row[0])
        w=r if k==0 else ((N+s)//4)**k//r
    K=(N+s)//4
    assert K*K%w==0
    if kind==1:
        assert (4*w+1)%s==0
        return K,N*(K+N*w)//s,(N*K+K*K//w)//s
    assert (K+w)%s==0 and gcd(K,s)==1
    return K,N*(K+w)//s,N*(K+K*K//w)//s
verify(455)
for m in range(1,1001):
    N=24*455**m+1
    x,y,z=split(455,m)
    assert N%840==1 and 0<x<min(y,z) and y!=z
    assert 4*x*y*z==N*(x*y+x*z+y*z)
print("All eight modular progressions and 1000 exact identities passed.")
```
