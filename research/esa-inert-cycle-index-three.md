# The Type-I-only cubic defect can persist around an external nonresidue cycle

**16 December 2026. A certified finite counterexample to a specific proposed forcing step, not to Erdős–Straus.** The exact cycle target in [the external nonresidue factor-cycle note, §9](https://raw.githubusercontent.com/chasebryan/centl/main/research/erdos-straus/EXTERNAL-NR-FACTOR-CYCLE.md) asks whether cubic-defect edge labels can persist around a directed cycle. For the stated graph with one selected outgoing inert prime factor per vertex, they can. The same example has Type II solutions at all three cycle vertices, in agreement with [the joint-defect observation](esa-inert-cycle-obstruction.md). No priority claim.

Take the prime
\[
P=64067288541214141428291108434888247542848974629103769\equiv169\bmod840.
\]
Every vertex below is a prime \(q\equiv19\bmod24\), inert at \(P\). Its assigned shift is therefore \(q\) and \(C_q=(P+q)/4\). The complete factorizations are
\[
\begin{aligned}
C_{67}&=2683\cdot59^2\cdot149\cdot11509736693459285737096682940710164105604617,\\
C_{2683}&=2539\cdot31^2\cdot61\cdot97\cdot199\cdot293\cdot409\cdot46520533889196727214924975023459057,\\
C_{2539}&=67\cdot43^3\cdot113\cdot127\cdot163\cdot229\cdot239\cdot257\cdot91381841991659057151930808190023.
\end{aligned}
\]
Every factor is a cube modulo its source \(q\); only the displayed first factor is inert at \(P\). In fact every remaining prime factor is a sixth power at \(q\), and their signed products in the box fill the whole sixth-power subgroup. The first factor lies in the non-square half of the cubes, so adding its signed exponents fills the cube subgroup, of sizes \(22,894,846\) respectively. Thus the actual stabilizer is that subgroup, of exact index three. At all three vertices 2 is not a cube, so the Type I target \(-P^{-1}\) is outside this subgroup (indeed \(P\equiv4C_q\bmod q\)). The Type II target \(-1\) is inside.

Consequently the graph has a **forced** \(67\to2683\to2539\to67\) cycle with every step carrying the Type-I-only cubic defect. No alternative inert factor can be chosen on it. This does not contradict possible Type I hits elsewhere or a proof that some adaptive move outside the stated graph is available. Here Type II already succeeds along the same cycle. For example at 67, put \(u=59^2,\ v=2683,\ c=92\) and \(D=C_{67}/(uv)\); then \(u+v=67c\), so
\[
\frac4P=\frac1{Duv}+\frac1{P D u c}+\frac1{P D v c}
\]
with positive distinct denominators. It is not an Erdős–Straus counterexample.

## Construction and exact proof

Look for a triple of distinct primes \(q\equiv19\bmod24\) with 2 noncubic. Require its proposed successor \(r\) be both a cube and a quadratic nonresidue modulo \(q\), and its predecessor \(s\) satisfy \(s/4\) cubic modulo \(q\). The CRT condition \(P\equiv-s\bmod q\) then creates the incoming edge and makes \(C_q\) cubic. Quadratic reciprocity ensures \(C_q/r\) is a square unit modulo \(q\), so it is a sixth power there. The triple \(67,2683,2539\) meets those small modular tests. Force enough selected sixth-power prime divisors in the cofactors for their signed exponent sets to fill the sixth-power subgroups; these are the displayed factors except the successors, the three large leftovers and the extra \(229\). CRT with \(P=169\bmod840\) puts \(P\) in the reduced class
\[
P\equiv214501125595715180530421996801129896533583799569
\pmod{308036993245130878251367060186510788821080563720}.
\]
Its representative at index \(207985\) gives the prime above. A finite search found its leftover factors; no prime-tuple conjecture is used for the certificate.

The pure-Python companion applies recursive Lucas/Pocklington tests to \(P\) and all large factors (trial division is used at the leaves), checks the exact factorizations, uniquely forced edges and signed box targets, and reconstructs one Type II split at each of the three vertices by exact integer arithmetic. It uses no probable-prime assumption, floating point, or outside package.
