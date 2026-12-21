# Two-corner projective lift, second certificate: through exponents \(10^{107}\)

16 December 2026. **Finite congruence proof candidate**, not the unrestricted conjecture and not a claim of priority. The proof starts from the conclusion of **adaptive-w1-projective.md** and extends its numerical range. Its proof methods are unchanged; the additional ordinary lifts, integers and sign checks appear in **adaptive-w1-projective-plus-code.md** (plain Python 3.9+, assertions on).

## Exact conclusion

For \(u,v\ge0\) integers and \(N=1+5\cdot2^u3^v\), there are three distinct positive integers \(x,y,z\) with \(4/N=1/x+1/y+1/z\), except possibly in the two regions

1. both \(u,v-1\) **positive** multiples of \(P_{15}=1018976683725\cdot2^{318}\), or
2. both \(u-4,v\) **positive** multiples of \(P_{80}=436704293025\cdot2^{320}\).

The two periods are respectively between \(5.44\cdot10^{107}\) and \(5.45\cdot10^{107}\), and between \(9.32\cdot10^{107}\) and \(9.33\cdot10^{107}\). Consequences:

* Every pair \(0\le u,v\le P_{15}\) is covered, including the boundary: the first region needs \(v\ge P_{15}+1\); the second needs \(v\ge P_{80}>P_{15}\). In particular, **both exponents may run up to \(10^{107}\)**.
* Every possible exception has \(N\ge1+15\cdot6^{P_{15}}>10^{3P_{15}/4}>10^{10^{107}}\), by \(6^4>10^3\). Thus the latter double-power cutoff applies to **this family only**.
* In the nonnegative exponent grid, the two regions together have upper density at most \(P_{15}^{-2}+P_{80}^{-2}<5\cdot10^{-216}\). This neither predicts the density among primes nor says the residual classes fail. There are infinitely many exponent pairs still to handle.

## Certificate

Write \(N=1+W2^a3^b\) with \(W=15,\ (a,b)=(u,v-1)\) or \(W=80,\ (a,b)=(u-4,v)\). By the first projective note it suffices to treat **positive** a,b with the corresponding known period:

|W|M|known period|ordinary multipliers (independent)|new odd part \(M'\)|doubling levels j inclusive|
|---|---:|---:|---|---:|---|
|15|6329047725|\(M2^{148}\)|7, 23|1018976683725|148 to 317|
|80|5019589575|\(M2^{150}\)|3, 29|436704293025|150 to 319|

For **each** indicated multiplier m, apply the ordinary step with input period \(P=M2^{24}\). The checker treats all \(m^2-1\) residue pairs except the zero pair using the moving-root gate and the standard scale, D, K1, K2, J2 witnesses. No T special case, no secondary subdivision and no enlarged prime basis: the same supported prime powers up to 200000 suffice. Some shift integers s are larger than this; K/J shifts are not required to be primes or themselves in the basis. In particular the shift 102057039 costs just one exact gcd and modular divisor check when it is needed. The proofs of the rules, including the case of a nonunit at K2, are as in **adaptive-w1-dyadic.md**, **adaptive-w1-projective.md**, and the underlying **adaptive-smooth235.md**.

Each successful ordinary step thus gives the independent divisibility \(mP\mid a,b\) on the possible residual set. Take the lcm of these two conclusions and the known period. The multipliers in each row are coprime odd integers, so this replaces M by \(M'\), retaining the starting power of two exactly as required. It does **not** assume that the second lift works with the period first enlarged by the other multiplier.

Next, at \(P=M'2^j\), apply the projective sign test of the first projective note, with the same \((r,c)=(3,1),(39,-4)\) respectively and the same normalization to 96 orientations modulo 64. In particular, for the product Q of successful pairwise coprime factors, the proof is still \(X^r\equiv-1,\ X^{64}\equiv1\Rightarrow X\equiv-1\bmod Q\), where \(X=2^a3^b\). The stored factor lists are new; their entries are d in \(q=1+d2^j\). The checker tests the actual powers, signs, gcds and admissible product residues; no primality assumption or separate search code is needed. It completes 170 successive doublings in each row. This gives exactly the stated periods.

The checker prints:

```
passed ordinary 15 7
passed ordinary 15 23
passed ordinary 80 3
passed ordinary 80 29
15 170 16320 544130246585570351785698930900510396576606250026760540302992950353319368886058998617164469987009339221606400
80 170 16320 932794708432406317346912452972303536988467857188732354805130772034261775233243997629424805692016010094182400
```

## Continuing

For another ordinary multiplier m, look for primes q in the allowed unit basis with N nonsquare modulo q. For each such q try shifts \(s\equiv0,-N,-1/N\bmod q\), always \(s\equiv3\bmod4\). The shift search can be sped up by sieving along each progression to compute \(\gcd((N+s)/4,L/4)\) or \(\gcd((sN+1)/4,L/4)\) from prime powers. This was a search heuristic, **not** an assumption that every useful shift must be found this way. For doubling, the first currently uncovered smaller-period level is \(j=318\) at 15. The 80 row was stopped voluntarily above the 15 bound. There is no induction here establishing signs for all future levels.