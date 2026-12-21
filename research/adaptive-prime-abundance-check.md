# Hand-checkable prime illustration and two scope clarifications

16 Dec 2026. Companion to **adaptive-prime-abundance**. No asymptotic inference from the example. The middle section is a corollary of the asymptotic proofs, not needed by either of them.

## 1. Example

The prime \(p=300936004181110364220001\) is 1 modulo every positive integer through 11, in particular \(p\equiv1\bmod840\). Its least quadratic nonresidue is 23. The seven primes \(41,89,113,137,233,257,281\) are \(17\bmod24\) and divide \(p+3\). They already generate **547 different unordered triples** with smallest denominator \(K=(p+3)/4=75234001045277591055001\). This is a lower bound, not an exhaustive count for that p. Other congruences rule out \(Y^3=p-1,\ Y^2=p-1,\ Y^2=p+1\) modulo 13,17,19 respectively, illustrating the separate no-root conditions. Three exclusions at one input are not an algebraic-menu theorem.

Primality uses a complete factorization of \(p-1\) and the witness 41. The code checks the factors by trial division. For any prime divisor of p the order of 41 modulo that divisor divides \(p-1\) but not \((p-1)/r\) for any prime factor r of \(p-1\). Hence the order is \(p-1\), forcing the prime divisor to be at least p. No probable-prime test is used.

## 2. Scope clarifications

* In **adaptive-algebraic-abundance**, any finite list of arbitrary positive coefficients W can use the ternary version simultaneously, with prescribed smallest denominator \((N+4W-1)/4\). Apply that result to \(4W\) in place of W and replace the common multiplier X by \(4X\) when writing the answer in terms of the original list. The binary version there preserves the different shift \(W-1\) when \(W\equiv7\bmod8\).
* In **adaptive-prime-abundance**, any fixed finite list \(s_j\equiv3\bmod4\) of positive shifts may be imposed together with assigned positive exponents \(\lambda_j\), provided \(\sum_j\lambda_j<5/12\). Choose \(\alpha,\gamma\) with \(\alpha-\gamma>\sum_j\lambda_j\) as in that proof. Divide \(\alpha-\gamma\) into parts \(c_j>\lambda_j\). Use consecutive disjoint half-open intervals of primes above \(2T\), the one for j of length \((c_j/\gamma)\varphi(8s_j)T\), and in it select primes \(q\equiv1\bmod8,\ q\equiv-1\bmod s_j\). Impose \(p\equiv-s_j\bmod q\) there. Fixed-modulus prime counting gives log-product \((c_j+o(1))\log x\) in that block, even after the bounded deletions. The product size, no-root deletions and small-prime congruences remain as before. Each block independently gives the claimed exponent at its own prescribed denominator. No product of counts across shifts is asserted.

## 3. Exact verifier

Standard Python 3. Keep assertions enabled.

```python
from math import prod, gcd, isqrt
from itertools import product

p = 300936004181110364220001
factors = [2]*5 + [3]*2 + [5]*4 + [7,11,19,79,1499,9650028473]
q = [41,89,113,137,233,257,281]
def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))
assert prod(factors) == p-1 and all(map(prime, factors + q))
assert pow(41, p-1, p) == 1
for r in set(factors):
    assert gcd(pow(41, (p-1)//r, p)-1, p) == 1

assert all(p % m == 1 for m in range(2,12))
assert p % 840 == 1
for r, e, b in [(13,3,-1),(17,2,-1),(19,2,1)]:
    assert all((pow(y,e,r) - (p+b)) % r for y in range(r))
assert all(a % 24 == 17 and (p+3) % a == 0 for a in q)
assert all(pow(a, (p-1)//2, p) == p-1 for a in q)
least = next(i for i in range(2,42) if pow(i,(p-1)//2,p)==p-1)

K = (p+3)//4
out = set()
for e in product((-1,0,1), repeat=len(q)):
    if sum(abs(t) for t in e) % 2 != 1:
        continue
    U, V = [prod(a for a,t in zip(q,e) if t==v) for v in (1,-1)]
    if U <= V:
        continue
    H, r = divmod(K, U*V)
    t, b = divmod(U+V, 3)
    assert r == b == 0
    x, y, z = K, p*H*V*t, p*H*U*t
    assert 0 < x < y < z
    assert 4*x*y*z == p*(x*y+x*z+y*z)
    assert (x,y,z) not in out
    out.add((x,y,z))
assert len(out) == (3**len(q) - (-1)**len(q))//4 == 547
print(p, "prime; least nonresidue", least, "splits", len(out))
print("K:", K, "sample:", min(out))
```
