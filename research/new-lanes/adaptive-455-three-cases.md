# Three-case fourth-root solution for every exponent in the 455 sequence

December 16, 2026. Candidate elementary result. No novelty claim. This is separate from the exact density-one exponent test at the single shift 23.

Let \(35\mid B,\ B\equiv\pm4\bmod17,\ B\equiv-1\bmod19\), with B a positive integer. For example \(455=5\cdot7\cdot13\). **For every m≥1, N=24B^m+1≡1 mod840 admits three distinct positive denominators.** This uses a finite choice of rational functions in \(T=((N-1)/24)^{1/4}\) and no prime factorization. An alternate proof via the odd part of m is in the all-exponents note.

For s in {19,119,95} put \(K=(N+s)/4\). If \(w\mid K^2\) and \(4w\equiv-1\bmod s\), use
\[
 (K,\ N(K+Nw)/s,\ (NK+K^2/w)/s).
\]
Indeed w is a unit mod s, \(N\equiv4K\), and for the last two denominators P,Q, \((sP-NK)(sQ-NK)=(NK)^2\). Thus the entries are integral and solve the equation. Both exceed K since \(N>s\), and \(P/Q=Nw/K>1\).

1. **m odd.** \(N\equiv-4\bmod19\), so with s=19 we have K≡−1. Use the alternate triple
   \[
   (K,\ N(K+1)/19,\ NK(K+1)/19).
   \]
   The final entries sum in reciprocals to \(19/(NK)\), with \(K<P<Q\).
2. **m≡2 mod4.** \(B^m\equiv-1\bmod17\), hence \(N\equiv-23\equiv-6\bmod17\); also \(N\equiv1\equiv-6\bmod7\). Use s=119=7·17. Since \(N\equiv1\bmod24\), 6|K. Put \(w=K/6\), so \(4w=(N+119)/6\equiv-1\bmod119\).
3. **4|m.** Write \(T=B^{m/4}\). Let
   \[
   A=T^2-2T+2,\qquad C=T^2+2T+2,\qquad K=(N+95)/4=6AC .
   \]
   This is the factorization \(T^4+4=AC\). Modulo 19 one has \(T=\pm1\); take \(D=C\) if T≡1 and \(D=A\) if T≡−1, so D≡5. Modulo 5 one has T≡0, so D≡2. With \(w=18D\) certainly \(w\mid K^2=36A^2C^2\). Then \(4w+1=72D+1\) is 0 modulo 5 and 19, hence modulo 95.

**Scope of the radical comparison.** In particular a finite menu in a *fourth root* suffices for B=455 with arbitrary first denominator. This is consistent with the earlier noncoverage proof when the first denominator is **prescribed** as \((N+23)/4\) on factorial exponents. That proof gave no arbitrary-denominator lower bound for B=455. The stronger earlier transfer obstruction concerned a different, varying base, not 455. No claim here that 4 is necessary; the separate sharp index-3 result is for B=5. Two prime examples and a separate proof for all exponents at B=455 appear in the all-exponents note. No assertion of infinitely many prime values or of coverage of arbitrary primes.

```python
def solve(B,m):
    assert B%35==0 and B%17 in (4,13) and B%19==18
    N=24*B**m+1
    if m%2:
        K=(N+19)//4
        return K,N*(K+1)//19,N*K*(K+1)//19
    if m%4:
        s=119; K=(N+s)//4; w=K//6
    else:
        s=95
        T=B**(m//4)
        A=T*T-2*T+2; C=T*T+2*T+2
        K=6*A*C; w=18*(C if T%19==1 else A)
    assert 4*K==N+s and K*K%w==0 and (4*w+1)%s==0
    return K,N*(K+N*w)//s,(N*K+K*K//w)//s
for m in range(1,1001):
    N=24*455**m+1
    x,y,z=solve(455,m)
    assert 0<x<min(y,z) and y!=z and N%840==1
    assert N*(x*y+y*z+x*z)==4*x*y*z
print("All 1000 exact identities pass.")
```
