# A nearly complete exponent cover for \(1+15\cdot6^t\)

16 December 2026. **Constructive positive result, not the full family.** For every integer \(t\ge0\) except possibly 63 residue classes modulo 720,720, the number \(n=1+15\cdot6^t\) has a representation of \(4/n\) by three distinct positive unit fractions. Every one of the 63 unchecked residues is \(0\bmod48\). In the harder subfamily \(1680\mid t\), the only unchecked residues are
\[
0,\ 115920,\ 225120,\ 240240,\ 262080,\ 356160,\ 393120,\
443520,\ 502320,\ 633360,\ 683760,\ 705600
\pmod{720720}.
\]
The residue 0 at exponent 0 itself is separately solved. No claim is made for the other unchecked exponents or about how many family members are prime. No priority claim.

## Exact divisor rules

For \(n\equiv1\bmod4\), choose odd \(s\equiv3\bmod4\) with \(n>s\), put \(K=(n+s)/4,\ T=(ns+1)/4\), and take positive a,b with \(\gcd(ab,s)=1\). Four sufficient gates are:

| Gate | Divisibility | Congruence |
|:--|:--|:--|
| I | \(a,b\mid T\) | \(a+b\equiv0\bmod s\) |
| II | \(a,b\mid K\) | \(a+b\equiv0\bmod s\) |
| M | \(a,b\mid K\) | \(na+b\equiv0\bmod s\) |
| F | \(a,b\mid K\) | \(4ab+1\equiv0\bmod s\) |

These are the same elementary gates as in the checked Pierpont-family note. For completeness let \(g=\gcd(a,b), A=a/g,B=b/g\). In I and II, \(u=(A+B)/s\) is a positive integer and \(A,B\) are coprime. For I use \((m u A,m u B,nm A B)\) with \(m=T/(AB)\), and for II use \((m A B,nm u A,nm u B)\) with \(m=K/(AB)\). Their reciprocal sums are \(4/n\) by substitution. \(A=B\) is impossible because then \(A=B=1\) and \(s\nmid2\). In I any equality with the third entry would force \(A=(ns-1)B\) or its interchange, impossible because \(A,B\le T<ns-1\). In II the first is \(K<n\) and the others are at least n.

For M put \(d=K a/b\), and for F put \(d=ab\). Then \(d\mid K^2\) is an integer and \(4d\equiv-1\bmod s\). Use
\[
             \left(K,\ \frac{nK+n^2d}{s},\
                         \frac{nK+K^2/d}{s}\right).
\]
Both quotients are integral using \(4K\equiv n\bmod s\); their shifted product \((sy-nK)(sz-nK)=(nK)^2\) proves the identity. Both exceed K, and equality would give \(nd=K<n\), impossible.

## What the verifier proves

The companion standard-library Python verifier contains **58 congruence rows** providing one of the four gates, plus **three prime-divisor rows** with explicit distinct splits for the primes 23, 79, and 331 (scale by \(n/q\)). It does not rerun the search. For each gate row \((r,p;m,c)\) it first checks that \(n\equiv c\bmod m\) implies the gate. Factor \(m=2^i3^j q\), with \(\gcd(q,6)=1\). At \(t\ge\max(i,j)\), \(1+15\cdot6^t\equiv1\bmod2^i3^j\). The tester checks \(c\equiv1\) there and
\[
 15(6^p-1)\equiv0\bmod q,\qquad 1+15\cdot6^r\equiv c\bmod q.
\]
The **factor 15** in the first check is necessary because some rows use the reduced period after canceling a common factor of 15 and q. These imply the gate for every \(t\equiv r\bmod p\) in the tail. The largest small-exponent cutoff is 5 and \(n>s\) throughout the tail. Direct exact splits for \(t=0,1,2,3,4\) are checked separately. The union of exponent classes is computed over the least common multiple of the row periods, 720,720; the printed residues are exactly the complement for this certificate, not proof that those values are hard in general.

This covers more than 99.99% of exponent residue classes with explicit constructions and restricts the unhandled \(1680\mid t\) case to the 12 classes above, with no empirical test at unbounded \(t\).
