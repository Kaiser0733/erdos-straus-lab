# Frontier of the three-exponent search: eight rational-square limits

16 December 2026. Research note, not a proof of the full family. It records explicit difficult regions and exact exits. Neither the list of limits nor the list of possible exits is claimed exhaustive.

## Why these eight regions matter

Let \(n=1+2^u3^v5^w\) with nonnegative exponents. A common approach covers exponent classes by first checking that \(n\) is not a unit square modulo some fixed modulus. Here are eight signed triples \(e=(a,b,c)\) for which every finite list of such tests fails on infinitely many actual large positive exponent triples:

| \(e\) | \(1+2^a3^b5^c\) |
|:--|:--|
| \((-4,2,0)\) | \(25/16\) |
| \((-2,0,1)\) | \(9/4\) |
| \((0,1,0)\) | \(4\) |
| \((0,1,1)\) | \(16\) |
| \((3,0,0)\) | \(9\) |
| \((3,1,0)\) | \(25\) |
| \((4,-2,0)\) | \(25/9\) |
| \((4,0,1)\) | \(81\) |

The negative entries are **residue labels**, not negative exponents in the input. Given any modulus \(M\), take \(u,v,w\) arbitrarily large and componentwise congruent to \(e\) modulo 1800 and also modulo every \(\phi(q^d)\) for \(q^d\parallel M,\ q\notin\{2,3,5\}\). At the prime powers of 2, 3 and 5 dividing \(M\), the actual \(n\) is eventually 1. At every other such prime power it agrees with the displayed rational square, which is a unit there. By the Chinese remainder theorem \(n\) is a unit square modulo \(M\). Taking a common multiple handles any finite collection of tests of the indicated kind. This is not a claim about all formulas or all algorithms.

## Seven entire neighborhoods have direct exits

Throughout this section take **each of \(u,v,w\ge12\)** and \((u,v,w)\equiv e\bmod1800\) componentwise, for one of the seven rows below. The large uniform threshold keeps all roots integral and every shift below \(n\). It is not intended to be sharp. None of these seven exits requires \(n\) prime.

For an odd \(s\equiv3\bmod4\), put \(K=(n+s)/4\). We use two elementary gates:

- If \(d\mid K^2\) and \(4d+1\equiv0\bmod s\), take \((K,(nK+n^2d)/s,(nK+K^2/d)/s)\). Both quotients are integers by \(4K\equiv n,\ d^{-1}\equiv-4\bmod s\). The last two entries \(y,z\) satisfy \((sy-nK)(sz-nK)=(nK)^2\) and exceed \(K\) because \(s<n\). Equality would force \(nd=K<n\).
- If \(D>1\) divides \(K\) with \(s\mid1+D\), set \(t=(1+D)/s\), \(H=K/D\). The triple \((K,nHt,nHtD)\) works by addition and \(K<n\). More generally labels \(a,b\mid K\), units mod \(s\), with \(s\mid a+b\) give \(A=a/\gcd(a,b), B=b/\gcd(a,b)\), \(h=K/(AB), t=(A+B)/s\). The triple \((K,nhtA,nhtB)\) is valid by addition, with \(A\ne B\) since otherwise \(s\mid2\).

1. **\((0,1,0)\).** Take \(Y=2^{u/4}3^{(v-1)/4}5^{w/4}\), even and \(1\bmod11\), and \(s=11\). Then \(n=1+3Y^4\), \(K=3(Y^2/2-Y+1)(Y^2/2+Y+1)\). Take \(d=Y^2/2+Y+1\equiv8\bmod11\).
2. **\((3,0,0)\).** Take \(Y=2^{(u-3)/3}3^{v/3}5^{w/3}\), \(0\bmod9,\ 1\bmod7\), and \(s=63\). Then \(n=1+8Y^3\), \(K=(Y+2)D,\ D=2(Y^2-2Y+4)\equiv-1\bmod63\).
3. **\((-2,0,1)\).** Take \(Y=2^{(u-3)/5}3^{v/5}5^{(w-1)/5}\), \(0\bmod3,\ 1/2\bmod13\), i.e. \(33\bmod39\), and \(s=39\). Then \(n=1+40Y^5\), \(K=10(Y+1)(Y^4-Y^3+Y^2-Y+1)\). Take \(d=2(Y+1)\): \(4d+1\equiv273\equiv0\bmod39\).
4. **\((3,1,0)\).** Take \(Y=2^{(u-3)/4}3^{(v-1)/4}5^{w/4}\), \(0\bmod5,\ 1\bmod19\), i.e. \(20\bmod95\), and \(s=95\). Then \(n=1+24Y^4\), \(K=6(Y^2-2Y+2)(Y^2+2Y+2)\). Take \(d=18(Y^2+2Y+2)\mid K^2\): \(4d+1\equiv31825\equiv0\bmod95\).
5. **\((4,-2,0)\)** and
6. **\((-4,2,0)\).** In both cases put \(Y=2^{u/4}3^{(v-2)/4}5^{w/4}\). It is even and \(0\bmod5\); modulo 7 it is \(2/3=3\) in row 5 and \(1/2=4\) in row 6. Thus \(Y\) or \(-Y\) is \(10\bmod35\); choose that sign. For \(s=35\), \(n=1+9Y^4\), \(K=9(Y^2/2-Y+1)(Y^2/2+Y+1)\). Use labels \(a=9,\ b=Y^2/2+Y+1\): \(b\equiv61\equiv-9\bmod35\). In fact the hand proof **fourth3.md** handles the larger class \((0,2,0)\bmod4\) without any lower bound.
7. **\((4,0,1)\).** Take \(Y=2^{(u-4)/3}3^{v/3}5^{(w-4)/3}\), \(0\bmod9,\ 1/5\bmod1111\), hence \(6444\bmod9999\), and \(s=9999\). Then \(n=1+10000Y^3\), \(K=2500(Y+1)(Y^2-Y+1)\). Here \(n\equiv7858\bmod9999\) and \(7858\cdot6445+125\equiv0\bmod9999\). Take \(d=K(Y+1)/125\). It is an integer dividing \(K^2\) since both 125 and \(Y+1\) divide \(K\); and \(4d+1\equiv0\bmod9999\) since 125 is invertible modulo 9999.

**Uniform lift check.** Each root divides the exponent differences by a fixed \(r=3,4\) or 5. On an exponent step of 1800, the root multiplies by the corresponding base to the power \(1800/r\). In rows 1 through 7 respectively, the needed non-smooth prime moduli and their group orders are \(11:10,\ 7:6,\ 13:12,\ 19:18,\ 7:6,\ 7:6,\ (11:10,101:100)\). Each indicated order divides its \(1800/r\), using \(1111=11\cdot101\). This proves every stated non-smooth residue, including the rational ones from signed exponents. At the primes 2, 3 and 5 the root divisibilities follow directly from the lower bound 12 and the stated congruences. The choice of 1800 therefore works in all three coordinates independently, including zero further lifts of any axis.

## The remaining corner and the status of the general grid

At \((0,1,1)\) the natural form is \(n=1+15X\), \(X=2^u3^{v-1}5^{w-1}\). When \(g=\gcd(u,v-1,w-1)\) is a multiple of 15 and \(B=X^{1/g}\) is even with \(B\not\equiv0,\pm1\bmod7\), the adaptive construction in the companion **proth15** note supplies an exit. That hypothesis leaves out some directions, for example \(X=120^{1800j},\ j\ge1\), whose maximal root is \(120\equiv1\bmod7\). This is only a limitation of that rule, not evidence these numbers fail the conjecture. Taking \(j\) with additional period divisibility makes these examples pass any fixed finite list of the local square tests above.

For contrast **shift14.md** has a different positive family in which ordinary exact-root factors fail at every root depth but a shifted square root works. It covers \((2,1,1)\bmod4\), not the full \((0,1,1)\bmod1800\) neighborhood.

A prototype three-axis sieve used bitsets of residues under available prime powers and lookahead by one new prime at a time. On a period extension \(P\to hP\), one newly usable prime \(q\) sees at most \(h\) possible multipliers among the \(h^3\) children: \((2^{Pi}3^{Pj}5^{Pk})^h\equiv1\bmod q\). Intersecting these conditions for several primes helps, but the remaining child counts can still grow. No complete proof for all \(1+2^u3^v5^w\) was obtained. The eight rows are **not** asserted to be all possible hard directions; no exploratory counts enter the proved statements.
 
Optional arithmetic audit: run `python3 verify_corners.py` without optimization. It checks the seven least exponent triples above the threshold by exact integer cross multiplication and verifies the modular period condition separately for each coordinate of each root.
