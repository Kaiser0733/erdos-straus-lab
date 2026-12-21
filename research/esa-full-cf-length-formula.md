# Exact length of the canonical negative CF of a Type II ordinary modulus

**16 December 2026. Exact structural statement, not an existence proof.** This complements the exact continued-fraction search in `esa-exact-cf.md` and the long examples in `esa-full-cf-long.md`. No priority claim.

Let \(D,a,b,c\) be the positive Type II parameters,
\[
 4Dabc=pc+a+b,\qquad q=4Dac-1,\qquad qb-pc=a.
\]
Assume \(\gcd(a,c)=1\) and \(p>q\), as in the exact search at primes \(p\equiv1\bmod4\) with the smaller \(p\)-scaled denominator. Put \(H(x)\) for the length of the canonical negative (ceiling) continued fraction of a rational \(x>1\), and \(S(x)\) for the sum of all digits of its ordinary (floor) continued fraction. The sum \(S\) is independent of which terminal convention is used.

**Formula.**
* If \(a=c=1\), \(H(p/q)=2\).
* If exactly one of \(a,c\) is 1, \(H(p/q)=3\).
* Otherwise put \(m=\min(a,c)\), \(r=\max(a,c)\bmod m\), so \(0<r<m\). Then
  \[
    H(p/q)=3+S(m/r).
  \]

Consequently length 4 never occurs for an exact Type II ordinary modulus. Length 5 occurs exactly when \(\min(a,c)=2\), and length 6 exactly when \(\min(a,c)=3\). These are restrictions on exact Type II moduli, not on arbitrary negative-character denominators.

## Proof by concatenation and subtraction

For \(a,c>1\) let \(c'\) be the inverse of \(a\) modulo \(c\) with \(1\le c'<c\), and let \(k=(a c'-1)/c\). Thus \(1\le k<a\). Since \(q\equiv-1\bmod c\), the determinant equation gives \(b\equiv-a\bmod c\). In particular \(b/c\) is reduced, and its previous convergent in the canonical negative CF has denominator \(c'\): its numerator \(b'\) is determined by \(b'c-bc'=1\). This follows from the determinant-one product of matrices \(\left(\begin{smallmatrix}d&-1\\1&0\end{smallmatrix}\right)\), since the previous denominator is in \([1,c-1]\).

Define \(u=4D a+k\). Then \(q=c u-c'a\) and \(p=b u-b'a\), the latter by the determinant equation. Since \(b/c>p/q>1\) and \(u/a>1\), both ceiling words have all digits at least 2. Their concatenation gives \(p/q\) by matrix multiplication and is therefore its unique canonical word. This argument gives the split at the exact prefix directly, without relying on a blanket conversion theorem for regular convergents.

For a canonical negative word for \(b/c\) with at least two digits, reversing its suffix after the first digit gives \(c/c'\). This is the symmetry of the negative continuant: \(c\) is the continuant of that suffix and \(c'\) is the continuant with its last digit removed. Thus \(H(b/c)=1+H(c/c')\). The first ceiling step for \(u/a=(4D a+k)/a\) gives \(H(u/a)=1+H(a/(a-k))\). Reversing a complete ceiling word exchanges a denominator with its inverse modulo the numerator, preserving length. This follows from the same determinant-one product and continuant symmetry. Hence
\[
 H(c/c')=H(c/(a\bmod c)),\qquad
 H(a/(a-k))=H(a/(c\bmod a)),
\]
where the second uses \(c(a-k)\equiv1\bmod a\). Combining and applying one ceiling step on the larger of \(a,c\) divided by the smaller yields
\[
 H(p/q)=3+H(m/r)+H(m/(m-r)).
\]

Finally, for \(m>r>0\) coprime, \(H(m/r)+H(m/(m-r))=S(m/r)\). To prove this, both sides are symmetric in \(r,m-r\). For \(S\), this is because the subtractive Euclidean algorithm on \((m,r)\) or \((m,m-r)\) reaches the same unordered pair after one operation, and its total operation count until a zero is precisely the sum of floor quotients. For the ceiling-length sum, symmetry is immediate. Assume then \(r<m/2\); subtracting 1 from \(m/r>2\) leaves its ceiling length unchanged, and the first ceiling step at \(m/(m-r)\) gives \(1+H((m-r)/(m-2r))\). Thus both sides obey the same recursion \(1+\) the corresponding quantity at \((m-r,r)\), with base \((2,1)\) giving 2. The only \(S=2\) is \(m/r=2\); \(S=3\) gives \(m/r=3\) or \(3/2\). This proves the asserted lengths.

If \(c=1\), the concatenation is \([b]\) followed by \((4D a-1)/a\); the tail is \([4D,a]^-\) for \(a>1\) and \([4D-1]\) for \(a=1\). If \(a=1<c\), \(b=e c-1\) with \(e=b/c+1/c\) integral, so the prefix is \([e,c]^-\) and the tail is \([4D]\). Positivity \(p/q>1\) makes these canonical.

## The missing length is exact, even if the ordinary modulus must be prime

Length 2 and 3 both occur already at \(p=17\), with prime moduli \(q=3,7\) respectively. For any \(a\ge2\), choose a prime \(q\equiv4a^2+4a-1\bmod8a^2\) and set \(c=(q+1)/(4a)=ma+1\), \(m\ge1\). Thus \(m_{\mathrm{small}}=\min(a,c)=a\) and the other modulo \(a\) is 1. Choose \(e\) in a fixed class modulo 8 for \(p=e q-4a^2\equiv1\bmod8\), and require \(e\equiv1\) modulo the odd part of \(a\). These are compatible, and the resulting progression for \(p\) is reduced: modulo \(q\) the residue is \(-4a^2\), modulo the odd part of \(a\) it is \(-1\), and modulo 8 it is 1. Take any sufficiently large prime in it and put \(b=e c-a\), \(D=1\). Then \(4abc=pc+a+b\), \(a,b,c\) are pairwise coprime, \(p>q\), and the Type II word has length \(a+3\) by the formula. Thus every length at least 5 occurs, although 4 does not.

The companion checker implements independent ceiling division and floor-quotient sums, replays broad coprime integer parameters, and audits the smallest exact obstruction in a concrete prime. It does not need primality for the length identity, since the determinant-one construction is the actual reason.
