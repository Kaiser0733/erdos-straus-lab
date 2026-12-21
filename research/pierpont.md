# Three distinct unit fractions for every Pierpont number above 2

16 December 2026. Computer-assisted proof candidate, with an exact finite certificate and an independent checker. No claim of priority. This is a family theorem, **not** a proof of the full Erdős–Straus conjecture.

## Statement

For all nonnegative integers \(\alpha,\beta\), put \(n=1+2^\alpha 3^\beta\). There are positive integers \(x,y,z\) with
\[
                         \frac4n=\frac1x+\frac1y+\frac1z .
\]
They may always be chosen pairwise distinct if \(n>2\). At \((\alpha,\beta)=(0,0)\), \(n=2\), the triple \((1,2,2)\) works, and distinctness is impossible because \(1+1/2+1/3<2\).

The prime members are usually called Pierpont primes. This assertion includes **all** members, with no primality hypothesis on \(n\) and no bound on the exponents.

The finite part of the argument is a covering of **exponent classes**, not a search through a large initial interval of denominators. A small table gives one of several exact certificates for each final class. The verifier checks that the required congruences are invariant under both unbounded exponent lifts.

## 1. Edges, small cases and descent

Every split at \(m\) scales to \(n=km\) by multiplying all denominators by \(k\), preserving distinctness. Also \(1/d=1/(d+1)+1/(d(d+1))\) for \(d>0\); we split only \(d>1\) below.

- If \(\alpha=0\) and \(n>2\), then \(n\) is even. For \(4\mid n\), put \(v=n/4\); use \((2v,3v,6v)\). Otherwise \(n=2m\) with \(m\) odd and at least 3. Put \(v=(m+1)/2\); then \(4/n=1/v+1/(mv)\). Split the last term as above.
- If \(\alpha=1\), then \(n\equiv3\bmod4\). With \(v=(n+1)/4\) we have \(4/n=1/v+1/(nv)\); split the last term.
- If \(\beta=0,\ \alpha\ge2\), then \(n\equiv0\) or \(2\bmod3\). In the first case scale the triple \((1,4,12)\) for 3. In the second, \(v=(n+1)/3\) gives the distinct triple \((n,v,nv)\), since \(n\ge5\).

It remains to handle \(\alpha\ge2,\ \beta\ge1\), so \(n\equiv1\bmod4\). Use strong induction on \(\alpha+\beta\). If an odd integer \(d>1\) divides both exponents, then
\[
  m=1+2^{\alpha/d}3^{\beta/d}\quad\text{divides}\quad
  n=1+(2^{\alpha/d}3^{\beta/d})^d .
\]
Now \(m>2\) and its exponent sum is smaller. This is the **descent** rule, and it needs no assertion about prime factors.

The verifier also checks by direct cross multiplication the supplied distinct triples for all 81 exponent pairs with \(2<n\le30000\). From now on the modular tests are needed only when \(n>30000\). The fixed small-edge cases used below are checked separately even when \(n\) exceeds 30000.

## 2. Four exact arithmetic gates

These are elementary divisor constructions related to the usual Type I and Type II parametrizations; compare [Elsholtz–Tao, arXiv:1107.1010](https://arxiv.org/pdf/1107.1010). We give the identities so no classification theorem is needed.

For \(s\equiv3\bmod4,\ 3\le s\le30000<n\), set
\[
                      K=(n+s)/4,\qquad T=(ns+1)/4.
\]
The labels \(a,b\) in a rule are positive integers satisfying \((s,ab)=1\). They are not required to be coprime to each other. There are four gates:

| Tag | Divisors | Required condition |
|:--|:--|:--|
| I | \(a,b\mid T\) | \(a+b\equiv0\bmod s\) |
| II | \(a,b\mid K\) | \(a+b\equiv0\bmod s\) |
| M | \(a,b\mid K\) | \(na+b\equiv0\bmod s\) |
| F | \(a,b\mid K\) | \(4ab+1\equiv0\bmod s\) |

**I and II.** Put \(g=(a,b)\), \(A=a/g,\ B=b/g\). Since \(g\) is a unit modulo \(s\), \(u=(A+B)/s\) is a positive integer. Here \(A,B\) are coprime, so \(AB\) divides the same integer \(T\) or \(K\). Moreover \(A\ne B\): otherwise both are 1 and \(s\mid2\).

For I let \(m=T/(AB)\) and take
\[
                           (muA,\ muB,\ nmAB).
\]
The reciprocal sum is \((ns+1)/(nmAB)=4/n\). The first two entries differ. Equality of the third with the first would imply \(u=nB\), hence \(A=(ns-1)B\); this is impossible since \(A\le T=(ns+1)/4<ns-1\). Exchanging \(A,B\) excludes the other equality.

For II let \(m=K/(AB)\) and take
\[
                           (mAB,\ nmuA,\ nmuB).
\]
The reciprocal sum is \((n+s)/(nmAB)=4/n\). The last two differ because \(A\ne B\), and both are at least \(n\), whereas the first is \(K<n\).

**M and F.** For M let \(d=Ka/b\); for F put \(d=ab\). In both cases \(d\) is a positive integer divisor of \(K^2\). In M this follows from \(b\mid K,\ a\mid K\); also \(4d\equiv na/b\equiv-1\bmod s\). In F the same congruence is the gate itself. Put
\[
       x=K,\qquad y=\frac{nK+n^2d}{s},\qquad z=\frac{nK+K^2/d}{s}.
\]
Both quotients are integral since \(4K\equiv n,\ 4d\equiv-1\bmod s\), including when \(n\) is not a unit modulo \(s\). Indeed \(d\) is a unit, and \(K^2/d\equiv-4K^2\bmod s\). Then \((sy-nK)(sz-nK)=(nK)^2\) yields \(syz=nK(y+z)\), which is the desired split since \(4K=n+s\). Both \(y,z>K\) because \(n>s\). If \(y=z\) then \(nd=K<n\), impossible.

Thus all four gates give **distinct** denominators for every member of the corresponding class, not just for a checked representative.

## 3. The special fourth-root gate

If \(\alpha\equiv0\bmod4,\ \beta\equiv1\bmod4\), put \(X=2^{\alpha/4}3^{(\beta-1)/4}\). Here \(\alpha\ge4\) so \(X\) is even. Then
\[
  n=1+3X^4,\qquad (n+11)/4=3AB,\qquad
  A=X^2/2-X+1,\quad B=X^2/2+X+1 .
\]
For \(X\equiv1,3,4,5\bmod11\), respectively, take the following divisor pairs for gate II at \(s=11\):
\[
                 (3,B),\qquad(3,A),\qquad(1,AB),\qquad(B,3A).
\]
The residues of \((A,B)\) in these four cases are respectively \((6,8),(8,3),(5,2),(3,2)\); the selected sums vanish modulo 11. For their negatives swap \(A,B\). This handles \(X\not\equiv0,\pm2\bmod11\). The excluded classes are not claimed by this rule. The code checks both possible signs at each invocation.

## 4. What the finite table proves

Each row \((a,b;P)\) has two independent exponent coordinates. In a coordinate \(x<8\) the exponent equals \(x\) exactly. Otherwise the exponent ranges over \(x+Pj\) with every \(j\ge0\); the two coordinates have separate indices and either or both can be fixed. Thus the row includes the \(j=0\) endpoint. The initial period is 180; the representatives are
\[
        2\le a<8+180,\qquad 1\le b<8+180 .
\]
This is a disjoint exhaustive partition of the remaining exponents, including every edge from the lower bounds through 7. Both-fixed rows are tested by explicit triples. Axes below these bounds were handled in §1.

For an unresolved row, moving from \(P\) to \(Q\) with \(P\mid Q\) replaces a varying coordinate \(x\) by all
\[
                  x,\ x+P,\ \ldots,\ x+(Q/P-1)P
\]
as representatives at period \(Q\), leaving a fixed coordinate unchanged. The division algorithm on the nonnegative lift index proves these children are disjoint and exhaustive. Take their Cartesian product. **Only** rows assigned the tag 'next' are refined. All other rows have already been proved for every possible lift.

For a gate I, II or F use the modulus \(m=\operatorname{lcm}(4a',4b')\) of its two divisor labels \(a',b'\); for M include \(s\) in this lcm. For scaling use \(m\) equal to the stated divisor. Let \(w=2^a3^b\bmod m\). The checker requires
\[
     w(2^P-1)\equiv0\bmod m\quad\text{if }a\ge8,\qquad
     w(3^P-1)\equiv0\bmod m\quad\text{if }b\ge8.
\]
These equalities imply \(n\equiv1+w\bmod m\) under **all** allowed lifts by repeated multiplication. In particular this checks the nonunit powers of 2 and 3 as well; there is no cancellation of a nonunit. The gate equations in §2 are then checked directly on this invariant residue. For scaling, the rule's divisor has its own exact triple in the table and divides every \(n\) of the row. For descent, the odd divisor is checked to divide \(P,a,b\). For the fourth-root rule the verifier checks both signs of \(X\) and verifies the multipliers \(2^{P/4},3^{P/4}\) for varying coordinates belong to \(\{1,-1\}\bmod11\).

A sample is the row \((5,146;2520)\). Here \(\alpha=5\) is fixed and \(\beta=146+2520j\). One has \(n\equiv49\bmod120,\ n\equiv41\bmod71\). Thus \(30\mid(n+71)/4\) and \(n+30\equiv0\bmod71\): gate M works with \(s=71,\ a'=1,\ b'=30\). The case \(j=0\) alone already has a 72-digit input, but the same two congruences prove the whole row.

## 5. Reproduction and conclusion

Run from the directory containing the checker and data, using Python 3.9 or later with the standard library:

~~~sh
python3 verify_pierpont.py pierpont.json
~~~

Observed checks:

| Exponent period | Rows examined | Deferred |
|--:|--:|--:|
| 180 | 34,782 | 6 |
| 2,520 | 630 | 23 |
| 5,040 | 82 | 22 |
| 15,120 | 198 | 61 |
| 166,320 | 7,381 | 10 |
| 2,162,160 | 1,690 | 0 |

There are 44,763 checks including 122 deferrals, with 425 rule entries and 96 directly cross-multiplied triples. The largest shift actually used is 28,031. The certificate's SHA-256, including its final newline, is

~~~text
f6f7a25b01a2734dda5c1e12dd00c0eef7d14daf1fecd110a1e54e412c73bacc
~~~

The JSON includes plain integer rule entries and explicit triples. Per-stage row assignments are compressed arrays of little-endian unsigned 16-bit rule indices (zlib, then base64); the checker independently rebuilds the row order and verifies the array lengths, the distinctness of row representatives, all arithmetic implications and that the last list of deferrals is empty. Some triples contain integers above \(2^{53}\); do not round-trip the file through a parser using floating-point integers. A separate optional search program regenerates the certificate:

~~~sh
python3 generate_pierpont.py > regenerated.json
python3 verify_pierpont.py regenerated.json
~~~

The verifier ran in about 0.1 seconds in the development environment. The search takes longer and is not needed for the proof. Zlib versions may encode the same assignments differently; the arithmetic checks, not file identity, are decisive.

Since the final deferred set is empty, every exponent pair either has a direct certificate, scales a checked triple, or descends to a strictly smaller exponent sum. Strong induction now proves the stated result, with \(n=2\) the sole exception to pairwise distinctness.
