# Exact shift-59 obstruction for a quartic family, and a sharp threshold

16 December 2026. Computational lemma with a 5,212-node finite proof. Not a proof of Erdős–Straus. No priority claim.

## Statements

Write \(N=300D-59\), where \(D>0\) is an integer and \(59\nmid D\). We ask specifically for a split with **one denominator prescribed**:
\[
 K=(N+59)/4=75D.
\]
Form the multiset L of prime factors of D reduced modulo 59, counted with multiplicity, discarding residues 1. A nonsquare means a nonzero quadratic nonresidue modulo 59.

* **Sharp threshold.** If L contains a nonsquare and has length at least **nine**, the split exists. The nine cannot be replaced by eight, even for \(N\) prime and \(N\equiv1\pmod{840}\).
* **Quartic criterion.** Suppose \(N=1+15Y^4\), where Y is positive even, \(Y\equiv1,2\pmod5\), and \(x=Y\bmod59\) is a nonzero square. Then \(D=(Y^4+4)/20\). If L contains a nonsquare, the split exists except possibly in the following five cases (tuples list L in increasing order):
\[
\begin{array}{c|l}
 x & L\\\hline
 1 &(30,30),\ (2,15,30),\ (2,30,30,30)\\
 57 &(2,5,6),\ (10,12,30).
\end{array}
\]
For prime N this is exact: no split containing K exists in these five cases or if L has no nonsquare. For composite N the same statements characterize failure of the two rules used below, not necessarily failure of every split containing K.

In particular the quartic hypothesis holds with \(Y=Z^2\) for even \(Z\) satisfying \(Z^2\equiv1\bmod5\) and \(59\nmid Z\). It therefore applies throughout the **interior** of the still-open w=1 class \(N=1+5\cdot2^u3^v,\ (u,v)\equiv(0,1)\bmod55440,\ u>0\): take \(Z=2^{u/8}3^{(v-1)/8}\). It does not solve that class: there is no guarantee that D has a nonsquare prime factor or that its residues avoid the five cases.

## Proof

Let E be the residues of the positive divisors of \(K^2\) modulo 59. The test is
\[
 44\in E\quad\hbox{or}\quad -K\in E.
\]
If t is a divisor giving the first residue, \(4t\equiv-1\bmod59\), and we take
\[
 \left(K,\frac{N(K+Nt)}{59},\frac{NK+K^2/t}{59}\right).
\]
For the second residue \(t\equiv-K\bmod59\), take
\[
 \left(K,\frac{N(K+t)}{59},\frac{N(K+K^2/t)}{59}\right).
\]
These are integral since \(N\equiv4K\bmod59\) and all reduced units are invertible. Their last two entries \(y,z\) satisfy \((59y-NK)(59z-NK)=(NK)^2\), giving \(1/y+1/z=59/(NK)\). Both exceed K since \(N>59\). In the first rule \(y/z=Nt/K>1\); in the second \(y/z=t/K\ne1\), because \(t=K\) contradicts \(t\equiv-K\bmod59\).

Conversely if N is prime, it is coprime to K and 59. In any split containing K both \(59y-NK\) and \(59z-NK\) must be positive, and they multiply to \((NK)^2\). One of them has N-adic valuation 1 or 2. Factoring it as \(Nt\) or \(N^2t\) and reducing modulo 59 gives precisely the second or first rule. This proves necessity in the prime case.

### Finite proof of the threshold

Start with E from \(K=75=3\cdot5^2\). Appending a prime factor of residue q to K replaces E by \(E\cup qE\cup q^2E\), even when that prime already divides K. Once the first rule succeeds it remains available. Once the second succeeds, multiplying t by each appended factor preserves the second rule. Thus **every prefix of a failure must fail**.

If every prime factor is a square, the test fails: 3 and 5 are squares whereas \(-1\) is not. Residue 1 never changes the test; residue 58 gives the second rule immediately by taking t equal to K times that prime. For all remaining cases start with one nonsquare and append residues in sorted order, nonsquares before squares, repetitions allowed. Each multiset with at least one nonsquare occurs once unless already pruned by a successful prefix. There is no length cutoff. The companion recursion exhausts the tree in 5,212 visited nodes. The numbers of failed prefixes at lengths 1 through 8 are
\[
 11,\ 57,\ 61,\ 30,\ 14,\ 7,\ 3,\ 1
\]
and **none at length 9**. By prefix closure there can be none longer. This proves the first assertion.

### Quartic filter

For the stated Y,
\[
 D=AB,\qquad A=Y^2/2-Y+1,\qquad B=(Y^2/2+Y+1)/5.
\]
Both are positive integers: \(Y^2+2Y+2\) is zero modulo 5 at \(Y\equiv1,2\), and Y is even. Neither vanishes modulo 59 since \((Y\pm1)^2=-1\) would follow. If \(x=Y\bmod59\), then
\[
 A\equiv30x^2-x+1,\qquad B\equiv12(30x^2+x+1)\pmod{59}.
\]
In particular, for an actual quartic D the product of L equals \(AB\bmod59\), and a submultiset of L has product \(A\bmod59\). This remains true when all factors of A are 1 modulo 59, by using the empty product. Test these two necessary constraints at every one of the 184 failed prefixes and every nonzero square x. Exactly the five displayed pairs remain. Each has already failed the two tests, so each is a genuine obstruction to these rules if realized. It is not necessary to assume all five are realized by primes.

If L has no nonsquare, both A and B must themselves be squares modulo 59; the 29 x checks restrict this case to \(x=7,9,19,21,41,51,57\). In total the test already succeeds for **21 of the 29 x residues** without needing a factorization of D.

## Two certified primes

1. \(D=26021\cdot89^7\) gives
   \(N=345283069594968032641\equiv1\bmod840\), prime. L is one 2 and seven 30s. This is the length-eight obstruction and proves sharpness. The ordinary second rule with **shift 23** instead of 59 and \(t=36\) gives a split.
2. \(Z=757736,\ Y=Z^2\) gives
   \(N=1630176497087200592374726137521216812522238115841\equiv1\bmod840\), prime. Here \(A=164832060851635885016513,\ B=32966412170556842541581\) are primes, both 30 modulo 59. Thus a nontrivial quartic exception **is realized** by a prime. The second rule at **shift 19**, \(t=1\), gives a split.

For every large prime claim the checker verifies a full factorization of \(n-1\) with recursively certified primes and a witness of order \(n-1\) modulo every prime divisor of n. Indeed \(a^{n-1}=1\bmod n\) and \(\gcd(a^{(n-1)/q}-1,n)=1\) for all \(q\mid n-1\) prime imply that order. Every prime divisor must therefore be at least n. Both rescue triples are checked by exact cross multiplication.
