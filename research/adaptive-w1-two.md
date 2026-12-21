# w=1 refinement: eliminate the third class in one line

16 December 2026. Addendum to `2026-12-16-adaptive-w1-refined.md` and its checker. Unrefereed; no novelty claim.

**Strengthened conclusion.** For \(N=1+5\cdot2^u3^v,\ u,v\ge0\), the earlier three-class proof and this elementary identity give a split into three distinct positive unit fractions except possibly for
\[
 (u,v)\equiv(0,1)\quad\text{or}\quad(4,0)\pmod{55\,440}.
\]
The withheld exponent-grid fraction is now \(2/55440^2=1/1\,536\,796\,800\). This is an upper bound within one two-dimensional family, not a density result on primes. There is no claim that a withheld number lacks a split.

### Elimination

In fact \(u\equiv324,\ v\equiv325\bmod396\) suffices. Put \(T=2^u3^{v-1}\). Then \(T\equiv0\bmod4\), \(T\equiv1\bmod5\), and \(T\equiv6^{324}\equiv-4\bmod397\), because 397 is prime. Therefore
\[
 N+59=15(T+4)=119100h,\qquad h\in\mathbb Z_{>0}.
\]
For **every** such N, not just this exponent family,
\[
 \frac4N=\frac1{29775h}+\frac1{600Nh}+\frac1{3176Nh}.
\]
Indeed \(29775=75\cdot397\) and \(75+397=8\cdot59\), so the last two terms sum to \(59/(29775Nh)\). All denominators are distinct since \(N\ge119041\). The removed class reduces to \((324,325)\bmod396\), as \(396\mid55440\).

The point of the tiny identity is that the old period modulus kept only one factor of 5, whereas here \(25\mid N+59\). The checker conservatively withheld this whole class; the new proof needs no re-search.

### Independent check of this addition

```python
from math import isqrt
assert all(397 % d for d in range(2, isqrt(397)+1))
assert 55440 % 396 == 0
assert (40320 % 396, 40321 % 396) == (324, 325)
assert pow(6,324,397) == 397-4
assert pow(6,324,5) == 1
assert 15*4*5*397 == 119100 == 4*29775
assert 29775 == 75*397 and 75+397 == 8*59
assert 55440**2 == 2*1536796800
for u,v in [(324,325),(720,325),(324,721),(40320,40321)]:
    n=1+5*(2**u)*(3**v)
    h,r=divmod(n+59,119100)
    assert r == 0 and h > 0
    x,y,z=29775*h,600*n*h,3176*n*h
    assert 0 < x < y < z and 4*x*y*z==n*(x*y+x*z+y*z)
print('Third w=1 class removed.')
```
