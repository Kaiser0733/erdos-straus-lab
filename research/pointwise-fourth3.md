# Three elementary fourth-power families, with a small table

16 December 2026. No claim of priority. These are hand proofs; no search program or large certificate is required. The variable \(X\) may have unrestricted prime factors, subject only to the explicit excluded multiples below.

## Statement

For positive integers \(X\), each of the following numbers \(n\) has a three-unit-fraction split of \(4/n\):

1. \(n=1+X^4\), if **\(210\nmid X\)**;
2. \(n=1+2X^4\), if **\(210\nmid X\)**;
3. \(n=1+9X^4\), if **\(70\nmid X\)**.

The denominators are pairwise distinct whenever \(n>2\); \(n=2\) at \(X=1\) in family 1 uses \((1,2,2)\), and distinctness there is impossible. The notation \(210\nmid X\) means **not a multiple of 210**, not coprime to 210. In particular, the result includes \(X\) with three of 2, 3, 5 and 7 as prime factors.

Consequently every \(n=1+2^u3^v5^w\) with nonnegative exponents in any of the three classes
\[
             (u,v,w)\equiv (0,0,0),\ (1,0,0),\ (0,2,0)\pmod4
\]
works. In these cases \(X\) is a product of powers of 2, 3 and 5 and cannot be divisible by 7. This is not the full three-exponent assertion.

## Short toolkit

Scaling a triple by \(k\) multiplies the input by \(k\). For even \(n>2\), use \((2a,3a,6a)\) when \(n=4a\). If \(n=2m,\ m>1\) odd, put \(a=(m+1)/2\); split the second term in \(4/n=1/a+1/(ma)\) by \(1/d=1/(d+1)+1/(d(d+1))\). The same split with \(a=(n+1)/4\) and \(d=na\) works for \(n\equiv3\bmod4\).

For \(3\mid n\) scale the triple \((1,4,12)\) for 3; for \(5\mid n\) scale \((2,5,10)\) for 5. For \(n\equiv2\bmod3,\ n>2\), take \((n,a,na)\) with \(a=(n+1)/3\).

Two other gates suffice, both for \(n\equiv1\bmod4,\ s\equiv3\bmod4,\ 3\le s<n,\ K=(n+s)/4\).

- **Pair.** If \(a,b\mid K,\ \gcd(ab,s)=1,\ s\mid a+b\), cancel \(\gcd(a,b)\) to obtain coprime \(A,B\), and set \(h=K/(AB),\ t=(A+B)/s\). Then \((K,nhtA,nhtB)\) works by addition. Both last entries are at least \(n>K\), and \(A=B\) would force \(s\mid2\).
- **Mixed.** If \(d\mid K^2\) and \(s\mid4d+1\), take
\[
                  \left(K,\frac{nK+n^2d}{s},\frac{nK+K^2/d}{s}\right).
\]
The entries are integral since \(4K\equiv n,\ d^{-1}\equiv-4\bmod s\); adding reciprocals proves the identity. The last two are greater than \(K\), and equality would imply \(nd=K<n\).

## Families 2 and 3

Write \(n=1+W X^4\), with \(W=2\) or 9. For odd \(X\), \(n\equiv3\bmod4\) or \(n\) is even, respectively. Assume \(X\) is even.

- If \(W=2\) and \(3\nmid X\), then \(3\mid n\). If \(W=2\) and \(5\nmid X\), then \(n\equiv3\bmod5,\ n\equiv1\bmod8\); use the pair \(2,5\) at \(s=7\).
- If \(W=9\) and \(5\nmid X\), then \(5\mid n\).

It remains to treat \(7\nmid X\), with \(5\mid X\) in the \(W=9\) case. Put \(s=4W-1\), respectively 7 or 35. For even \(X\),
\[
   A=X^2/2-X+1,\qquad B=X^2/2+X+1,\qquad K=W A B.
\]
Changing \(X\) to \(-X\) exchanges \(A,B\) and leaves \(n\) unchanged. Choose the sign to make \(X\equiv1,2\) or \(3\bmod7\). Use the following pair:
\[
\begin{array}{c|cc|c}
 X\bmod7 & A\bmod7 & B\bmod7 & (a,b)\\\hline
 1 & 4 & 6 & (B,W A)\\
 2 & 1 & 5 & (B,W)\\
 3 & 6 & 5 & (B,W)
\end{array}
\]
Both \(W\) are 2 modulo 7. Each sum is zero modulo 7, and the labels are units there. When \(W=9\), also \(A,B\equiv1\bmod5,\ W\equiv-1\bmod5\), so each sum is zero modulo 5 and both labels are units there too. This proves both cases.

## Family 1

Odd \(X\) gives an even input. For even \(X\), write \(X=2Y\). If \(3\nmid X\), then \(n\equiv2\bmod3\). If \(5\nmid X\), then \(n\equiv2\bmod5\); the pair \(1,5\) at \(s=3\) works. Hence assume \(30\mid X,\ 7\nmid X\), so \(n\equiv1\bmod120\). Choose the sign of \(Y\) to put \(Y\bmod7\) in \(1,2,3\).

- \(Y\equiv1\bmod7\) gives \(n\equiv3\bmod7\). At \(s=11\), \(21\mid K\). Use \(1,21\).
- \(Y\equiv2\bmod7\) gives \(n\equiv5\bmod7\). At \(s=23\), both \(2,21\mid K\). Use \(2,21\).
- \(Y\equiv3\bmod7\): use \(s=63\). Put
\[
                A=Y^2-2Y+2,\quad B=Y^2+2Y+2,\quad K=4AB.
\]
Since \(3\mid Y\), there are just three cases. The middle columns are modulo 63. The last column gives a divisor of \(K^2\) which is \(47\bmod63\), so \(4d+1\equiv0\).
\[
\begin{array}{c|ccc|c}
Y\bmod9 &Y\bmod63&A\bmod63&B\bmod63&d\\\hline
0&45&47&38&A\\
3&3&5&17&A^2 B\\
6&24&26&59&4B
\end{array}
\]
Indeed \(5^2\cdot17\equiv47\) and \(4\cdot59\equiv47\bmod63\). The mixed gate finishes the proof. All uses of a shift have \(s<n\); in particular the last three cases have \(X\ge30\) before the harmless sign change.

## A separate quarter of the entire exponent lattice

There is a simple congruence observation which does **not** require fourth powers:
\[
       n=1+2^u3^v5^w,\qquad u+w\equiv2\bmod4
       \quad\Longrightarrow\quad \text{a distinct split}.
\]
Both \(u,w\) may be even or both odd, and \(v\) is free. This describes exactly 16 of the 64 mod-4 exponent classes, none of the three classes above. No claim is made that this elementary congruence rule is new.

In fact every \(n>2\) which is \(0,5\) or \(11\bmod13\) works. By the easy cases already given it suffices to take \(n\equiv1\bmod24\): for the additional case \(n\equiv5\bmod8\), put \(k=(n+3)/8\) and take \((2k,nk,2nk)\).

- If \(13\mid n\), scale \((4,26,52)\) at 13.
- If \(n\equiv5\bmod13\), then \(39\mid n+8\), since also \(n\equiv1\bmod3\). Put \(K=(n+39)/4,\ t=(K+2)/78\). Indeed \(K\) is even, and \(4(K+2)=n+47\) is divisible by 39. The pair \(K,2\) at shift 39 gives \((K,nKt,2nt)\). Here \(n>39\), since the only integer \(1\bmod24\) in \((2,39]\) is 25 and it is \(12\bmod13\).
- If \(n\equiv11\bmod13\), put \(h=(7n+1)/52\). The integer triple \((2h,26h,13nh)\) works by direct addition, with distinct entries for \(n>2\).

Finally \(3\equiv2^4\), \(5\equiv2^9\bmod13\). If \(u+w\equiv2\bmod4\), then \(u+4v+9w\equiv2\bmod4\). Thus the exponent is \(2,6\) or \(10\bmod12\), and \(n\) is \(5,0\) or \(11\bmod13\), respectively.
