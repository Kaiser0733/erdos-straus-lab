# Refined w=1 frontier: three projected classes

16 December 2026. This **supersedes** the earlier 90-class search checkpoint. It does not solve the three remaining classes or the full three-exponent problem. No novelty claim.

**Candidate theorem.** For \(N=1+5\cdot2^u3^v\), all \(u,v\ge0\), a split into three distinct positive unit denominators exists except possibly in the following **three** exponent classes modulo 55,440:
\[
 (0,1),\qquad (4,0),\qquad (40320,40321).
\]
Thus a simpler, weaker exclusion is just \((0,1),(4,0)\bmod5040\). Even within the three displayed classes many inputs are solved. No surviving input is claimed to violate Erdős–Straus. Only these three projected classes were withheld from the final replay. The union has fraction \(3/55440^2=1/1\,024\,531\,200\) of exponent pairs in a full period. This is a bound for this family, not a density of prime numbers or a statement about all integers.

## Proof and dependencies

Use the shifts, identities, and repeated-denominator replacement in the four-slices note. For \(u=0,1,2\) or \(v=0\) use exactly its elementary edge formulas: in particular for \(u=0,v=0\) the even formula gives \((3,4,12)\); for \(u=1,v=0\) use the \(N=11\) edge; for \(u=2,v=0\), \(N=21,\ s=3,\ K=6,t=2\) gives \((6,336,48)\). All other inputs to the main sieve have \(u\ge3,\ v\ge1,\ N\ge121\).

For each period P the checker uses
\[
 M=120\,\mathrm{lcm}\{q^e\le15000:\ q\ge7\text{ prime},\
                         2^P\equiv3^P\equiv1\pmod{q^e}\}.
\]
An exponent pair \((a,b)\bmod P\) has common N residue
\(1+(5\cdot2^{a+P}3^{b+P}\bmod M)\) by the argument in the four-slices note. No period assumption on 5 is needed here: w is fixed at 1.

The checker covers by scaling, direct rule D, K1, K2 and J2. To avoid trying an enormous divisor list, its residues routine computes all divisor residues of \(F^j\) modulo s by multiplying in the powers of each prime factor of F in turn. For \(F=\gcd(H,M/4)\) where H is K or J, write \(t=d(H/F)^i,\ d\mid F^2,\ i=0,1,2\). If \(h=H\bmod s\) is known, it is a unit in these branches; the program tests whether \(d\bmod s\) can equal \(-h(F/h)^i\) for K2 or J2, or \(-4^{-1}(F/h)^i\) for K1. When h is unknown, the only tests are \(d\equiv-F\) with \(i=1\) or \(4d\equiv-1\) with \(i=0\). In particular the possibly nonunit K2 case factors \(H/F\) out of both numerators before reducing modulo s; see the four-slices proof. The extra k tests look for a divisor \(\sigma\) of \(\gcd(4kN+1,M)\) with \(\sigma\equiv-1\bmod4k\), which gives rule D at \(s=\sigma,\ w'=k\).

## Four supplementary exits

These are **proved identities**, not assumptions in the search. The last two use the moving-root results of the Proth-15 and torsion-79 notes.

**Minus-two corner.** When \(u\equiv3\bmod5,\ 5\mid v\), write \(Y=2^{(u-3)/5}3^{v/5}\). Then \(N=1+40Y^5\), \(s=39,\ K=10(Y^5+1)\). As \(v\ge5\), Y is divisible by 3. When \(60\mid P\), its residue modulo 13 is fixed, since 12 divides \(P/5\). At \(Y\equiv7\bmod13\) one has \(Y\equiv33\bmod39\), and \(t=2(Y+1)\mid K\) gives \(4t\equiv-1\bmod39\), rule K1 (parallel pointwise construction). At \(Y\equiv6\bmod13\) one has \(Y\equiv6\bmod39\); now \(K\equiv4\) and \(t=5(Y+1)\mid K\) is 35 modulo 39, giving K2. The second residue closes a large additional family.

**Split cubic.** When \(u\ge4,\ u\equiv1\bmod3,\ 3\mid v\), put \(Z=2^{(u-4)/3}3^{v/3}\). Then
\[
 N=1+80Z^3,\qquad K_{79}=20(Z+1)(Z^2-Z+1).
\]
For \(1170\mid P\) the residue of Z modulo \(11\cdot79\) is fixed since \(P/3\) is divisible by 10 and 78. If \(Z\equiv-1\bmod11,\ Z\equiv65\bmod79\), take
\[
 t=3025(Z^2-Z+1).
\]
Here \(3025=55^2\mid(20(Z+1))^2\), and \(3025+20(Z+1)\equiv0\bmod79\). Thus \(t\mid K_{79}^2,\ t\equiv-K_{79}\pmod{79}\) and \(t\equiv34\ne0\); apply K2. This is the additional exit that removed the previous fourth projected class, \((45847,20154)\bmod55440\), in combination with further lifts.

**Zero corner.** For \(15\mid u,\ 15\mid v-1\), write \(g=\gcd(u,v-1)\), \(B=2^{u/g}3^{(v-1)/g}\). Then \(N=1+15B^g\). The Proth-15 identity applies if \(B\not\equiv\pm1\bmod7\). Since 3 has order 6 modulo 7 and \(2\equiv3^2\), this is equivalent to \(u/g\not\equiv(v-1)/g\bmod3\). The procedure divides the two coordinates and their common period by 3 as long as all are divisible. It uses a success only when the remaining period is still divisible by 3 and the reduced coordinates differ modulo 3. In that case the remaining unknown divisor of the true gcd is a unit modulo 3, so the test holds on the entire class.

**Four corner.** When \(30\mid u-4,\ 30\mid v\), take \(g=\gcd(u-4,v)\) and \(B=2^{(u-4)/g}3^{v/g}\). Here \(N=1+80B^g\). The 38-row theorem of the torsion-79 note applies if \(B\not\equiv\pm1\bmod79\). The checker verifies that 3 has order 78 and \(2\equiv3^4\bmod79\). Thus it suffices to prove \(39\nmid4(u-4)/g+v/g\). Divide \(u-4,v,P\) by their common power of r for \(r=3,13\) separately; nonvanishing of the reduced linear form modulo r suffices whenever the reduced period is still divisible by r.

## Replay

Run the independent checker for this frontier and the torsion-79 checker for the 38-row premise. The Proth-15 premise is elementary. The first seven stages lift all surviving residue pairs; at 55,440 and thereafter drop the classes explicitly excluded in the theorem. The survivor counts are:

```
12 24
60 68
180 91
360 150
720 160
5040 58
55440 44
720720 50
2162160 10
6486480 33
12972960 34
64864800 0
```

Children in successive periods are exhaustive because each period divides the next. The final zero is a certificate for all pairs outside the three projected exceptions. It is not a proof that all lifts of any excluded class fail the searches, and the active fraction of still-hard exponents can be much smaller.