# w=1 search checkpoint, not a coverage theorem for all triples

16 December 2026. Here \(N=1+5\cdot2^u3^v\). The u=0,1,2 or v=0 edges use the elementary formulas of the four-slices note; for u=0,v=0, N=6 the same even formula also gives distinct denominators. Below take \(u\ge3,v\ge1\). The independent replay uses the four-slices congruence rules, a modest extra shift list, and three symbolic exits. At period 55,440 exactly 90 residue pairs remain after **these** tests. The residual fraction is \(90/55440^2\) of exponent classes. This is not a claim that any specific surviving N fails the conjecture, or that the residual classes are minimal.

### Symbolic exits

1. When \(u\equiv3\bmod5,\ 5\mid v\) write \(Y=2^{(u-3)/5}3^{v/5}\), \(N=1+40Y^5\). If \(Y\equiv7\bmod13\), then \(Y\equiv33\bmod39\) since \(v\ge5\). Use K1 at \(s=39,\ K=10(Y^5+1),\ t=2(Y+1)\): \(4t\equiv-1\pmod{39}\). The condition mod 13 repeats every 60 steps of u,v. This is the negative-two corner construction from the parallel pointwise work.
2. When \(15\mid u,\ 15\mid v-1\), write \(g=\gcd(u,v-1),\ B=2^{u/g}3^{(v-1)/g}\). The adaptive Proth-15 note supplies a split if \(B\not\equiv\pm1\pmod7\). Since 3 generates the units modulo 7 and \(2\equiv3^2\), this holds if \(u/g\not\equiv(v-1)/g\bmod3\). For a class modulo P divide both coordinates u and \(v-1\) and P simultaneously by 3 as long as all three are divisible. Only mark a success if the remaining period is still divisible by 3 and the reduced coordinates differ modulo 3. The remaining unknown divisor of the true gcd is then a unit modulo 3 and cannot change the test.
3. When \(30\mid u-4,\ 30\mid v\), put \(g=\gcd(u-4,v)\) and \(B=2^{(u-4)/g}3^{v/g}\), giving \(N=1+80B^g\). The torsion-79 note supplies a split if \(B\not\equiv\pm1\pmod{79}\). Here 3 has order 78 and \(2\equiv3^4\bmod79\) (verify by modular powering). Thus it suffices to show \(39\nmid 4(u-4)/g+v/g\). As in the previous test, divide \(u-4,v,P\) by the common power of r, separately for \(r=3,13\); a nonzero reduced expression modulo r with the remaining period still divisible by r suffices.

### Exact residue pairs

The following are pairs \((u\bmod55440,v\bmod55440)\), not the actual minimum exponents. A zero coordinate is a positive multiple of the period in the range considered.

```
(0, 1), (4, 0), (628, 10080), (847, 35274), (988, 40590),
(1408, 33030), (2130, 18613), (2308, 0), (2523, 32252), (3568, 13860),
(4768, 900), (4768, 7830), (6928, 13860), (7108, 43200), (8400, 33601),
(8407, 29394), (9247, 23514), (10560, 50161), (10708, 8820), (11068, 20430),
(11280, 30721), (11647, 45234), (11850, 33013), (12148, 7920), (13228, 20160),
(14848, 5940), (15847, 51954), (17188, 28080), (18127, 20154), (18268, 45360),
(18480, 18481), (18487, 9234), (18487, 17634), (19410, 2773), (20160, 25201),
(20788, 0), (20788, 13860), (21600, 7201), (22048, 13860), (22290, 53893),
(22468, 20160), (23728, 39060), (24247, 45234), (24484, 0), (26047, 20154),
(26527, 13434), (27088, 34020), (27508, 45360), (28567, 35274), (29968, 5940),
(30243, 32252), (30720, 19921), (32488, 7830), (33600, 18481), (34168, 55080),
(34828, 43200), (35008, 26100), (35283, 7052), (35284, 35280), (36127, 29394),
(37440, 46801), (37588, 10080), (38344, 27720), (38647, 20154), (39367, 45234),
(39570, 33013), (39868, 7920), (40320, 40321), (40948, 20160), (40948, 34020),
(41520, 10561), (42208, 39060), (43888, 13860), (44908, 28080), (45847, 20154),
(45988, 45360), (46207, 9234), (46207, 17634), (46348, 35550), (48028, 20430),
(48508, 0), (48720, 53761), (49684, 45360), (50128, 31140), (51448, 37800),
(51808, 33660), (51967, 45234), (52288, 8820), (53767, 20154), (54247, 13434)
```

The replay gives survivor counts 24, 70, 99, 170, 195, 77, 90 at periods 12, 60, 180, 360, 720, 5040, 55440. Stop at this fixed checkpoint for comparison; later refinements should be cited separately.

Two particularly important residual directions are \((0,1)\) and \((4,0)\). Simply imposing ever more fixed congruences cannot dispose of these two limiting directions by the usual unit-square obstruction. An actual adaptive test may still remove many of their lifts. The primitive-base caveat in exits 2 and 3 is essential.