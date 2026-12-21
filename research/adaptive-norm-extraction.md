# Trying to extract the missing divisor from several representations

December 16, 2026. **A failed route with an exact boundary, not a counterexample to Erdős–Straus.** This is a different question from the algebraic-menu obstruction: unrestricted divisors of norm coordinates are allowed here.

For a prime \(p\equiv1\bmod840\), take all positive representations \(p=x^2+D y^2\) for \(D=1,2,3,5,7\). Look at **every** divisor \(q\equiv3\bmod4\) of any of
\(x,y,x+y,|x-y|\).
These are exactly the positive, nonzero absolute linear forms in the coordinates with coefficients of magnitude at most one, up to signs. We tried using q in three roles, one of which has two branches. At the example below all \(q<p\); assume this throughout the tests.

## Which divisors would suffice?

1. Put \(k=(q+1)/4\). If some \(w\mid k^2\) satisfies \(4pw\equiv-1\bmod q\), write \(w=c^2d\) with \(cd\mid k\): take the integer half of each prime exponent in w for c, and the odd remainders for d. Put \(a=k/(cd)\). Then \(q=4acd-1\) and \(b=(pc+a)/q\) is an integer, since \(4cd(pc+a)\equiv4pw+1\bmod q\). This gives
\[
 (abd,\ pacd,\ pbcd).
\]
The identity is \(4abcd=pc+a+b\). Distinctness follows from \(a<p\), \(b<pc\), and \(a\ne b\), the last since \(a(q-1)=pc\) would imply \(p\mid(q-1)\) or \(p\mid a\). Conversely any such representation with fixed \(q=4acd-1\) gives just this w test.

   The first gap is already visible for prime q. Every prime divisor r of k is a square modulo q: for odd r quadratic reciprocity and \(q\equiv-1\bmod4r\) give \((r/q)=1\), while \(2\mid k\) implies \(q\equiv7\bmod8\). Thus a hit requires p to be a **nonsquare** modulo q, but that is not sufficient. There are only \(\tau(k^2)\) possible divisors, not an entire square class. In the example below \(67\mid4764-677\) from \(D=2\), and \(p\equiv13\bmod67,\ 13^{33}\equiv-1\bmod67\). But \(k=17\), and \(w=1,17,289\) would require \(p\bmod67\) among \(50,63,66\), not 13.

2. Put \(K=(p+q)/4\). To force K itself as a denominator, test **both** \(4w\equiv-1\) and \(w\equiv-K\bmod q\) over every \(w\mid K^2\). These exhaust all completions: the remainder \(q/(pK)\) splits into two positive units exactly when some \(d\mid(pK)^2\) is \(-pK\bmod q\), by
\[
 (qY-pK)(qZ-pK)=(pK)^2.
\]
Each factor is positive and the complementary divisor has the same residue since \(\gcd(pK,q)=1\). Since \(p\nmid K\), one may exchange the two factors so that \(d=pw\) or \(p^2w\) with \(w\mid K^2\). Reducing gives the two stated tests using \(p\equiv4K\bmod q\).

3. Put \(J=(pq+1)/4\). For a prescribed denominator \(pJ\), the remainder is \(q/J\). The same factorization gives the exact test \(w\mid J^2,\ w\equiv-J\bmod q\). No condition requiring q itself to be prime is used in any completion test.

## The failure and a rescue

At the trial-division certified prime \(p=45\,849\,721\equiv1\bmod840\), the six representations, written as \((D,x,y)\), are
\[
 (1,6739,660),\ (1,660,6739),\ (2,677,4764),
 (3,5653,2152),\ (5,5771,1584),\ (7,4803,1804).
\]
The union of proposed q's has 28 elements:
\[
\begin{split}
 &3,7,11,15,23,35,55,67,79,99,151,199,223,451,\\
 &1115,1167,1191,1471,2999,4087,4187,4803,5771,6079,\\
 &6607,6739,7355,7399 .
\end{split}
\]
All four branches miss on every q, even if one permits equal denominators in the two prescribed-denominator channels. There are 10,132 divisor-residue comparisons in the direct audit below.

One coefficient of magnitude two already rescues this input:
\[
 47\mid2\cdot4803-1804=7802,\qquad 47\mid p+1.
\]
Put \(b=(p+1)/47=975\,526\). The first test at \(q=47\) works with \(a=c=1,\ d=12,\ w=12\), giving
\[
 (12b,12p,12bp)=(11\,706\,312,\ 550\,196\,652,\ 536\,731\,139\,138\,952).
\]
This does not establish that height two is sufficient for other inputs. There is no claim of minimality for the prime.

**What increasing the height always gives.** For any integers x,y and height H, every prime \(q<(H+1)^2\) divides some nonzero-coefficient linear combination \(ax+by\) with \(|a|,|b|\le H\). Simply compare the \((H+1)^2\) residues \(ix+jy\) for \(0\le i,j\le H\). If \(\gcd(x,y)=1\) and \(\max(|x|,|y|)>H\), the value of the difference cannot itself be zero, since a nontrivial zero relation would have coefficient vector a multiple of \((y,-x)\). Thus a larger search automatically incorporates small prime q tests, quite apart from any special norm identity. What is missing is a theorem forcing a **usable** q with a matching divisor. Enlarging this search alone is not that theorem.

## Reproducible standard-library audit

```python
from math import isqrt
p=45849721
assert p%840==1 and all(p%j for j in range(2,isqrt(p)+1))
def divpower(n,k):
    out=[1]; a=2
    while a*a<=n:
        e=0
        while n%a==0:
            n//=a; e+=1
        if e: out=[d*a**i for d in out for i in range(k*e+1)]
        a+=1
    if n>1: out=[d*n**i for d in out for i in range(k+1)]
    return out
R=set(); Q=set()
for D in (1,2,3,5,7):
    for y in range(1,isqrt(p//D)+1):
        x=isqrt(p-D*y*y)
        if x*x+D*y*y!=p:continue
        R.add((D,x,y))
        for n in (x,y,x+y,abs(x-y)):
            assert n>0
            Q.update(q for q in divpower(n,1) if q%4==3)
assert (4764-677)%67==0 and p%67==13 and pow(13,33,67)==66
assert {(-pow(4*w,-1,67))%67 for w in divpower(17,2)}=={50,63,66}
total=0
for q in Q:
    assert q<p
    k=(q+1)//4; K=(p+q)//4; J=(p*q+1)//4
    for V,a,b in ((k,4*p,1),(K,4,1),(K,1,K),(J,1,J)):
        for w in divpower(V,2):
            total+=1
            assert (a*w+b)%q!=0
assert len(R)==6 and len(Q)==28 and total==10132
assert (7,4803,1804) in R and 2*4803-1804==47*166
b=(p+1)//47
assert 47*b==p+1
x,y,z=12*b,12*p,12*b*p
assert x<y<z and 4*x*y*z==p*(x*y+x*z+y*z)
print(sorted(Q))
print(len(R),len(Q),total,(x,y,z))
```
