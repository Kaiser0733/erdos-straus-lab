# A quarter-index inverse theorem for a prescribed denominator

16 December 2026. Unrefereed candidate result. This is an exact theorem **under the stated length hypothesis**, not a universal proof of Erdős–Straus or a novelty claim. The finite-group proof is elementary. The examples have independent integer checks.

## What to look for

For a fixed shift s, a representation containing \(K=(N+s)/4\) can fail because the available signed products have too little range in a cyclic quotient. If enough prime factors survive in every relevant quotient, we prove this is the only reason **except for one explicit noncyclic pattern exactly on the boundary**. Two primes \(1\bmod840\) show why neither the extra pattern nor the threshold may simply be dropped.

The fixed-denominator divisor test is known. See B. Dahan, [Sieve dimension and search depth](https://arxiv.org/pdf/2608.24035), §2.3. Stabilizers applied to this problem are also known; compare [Dahan, Theorem 2.10(c)](https://arxiv.org/pdf/2611.08717). For the related idea of following increments of ordinary subset sums, compare [V. F. Lev, Zero-sum-free sequences](https://math.haifa.ac.il/seva/Papers/SavChenY.pdf), especially Claims 1–2. Here we do not assume a zero-sum-free sequence. We use aperiodicity of its **difference** set, and handle equality separately. No claim is made that the group-theoretic argument or its application is new.

## Statement

Take integers \(N>s\ge3\), \(N\equiv1,\ s\equiv3\bmod4\), \(\gcd(N,s)=1\). Put
\[
 K=(N+s)/4,\qquad T=NK,\qquad G=(\mathbb Z/s\mathbb Z)^\times .
\]
For each subgroup \(H\le G\) not containing \(-1\), let \(Q=G/H\) and \(2m=[G:H]\). The quotient order is even since the image \(\tau\) of \(-1\) is a nonidentity involution. Use **additive notation** in Q. Let L list the prime factors of T with multiplicity, projected into Q and **discarding zeros**. Write \(\ell=|L|\); both m and L depend on H.

**Hypothesis.** For each such H with nonempty L,
\[
 \ell\ \ge\ [G:H]/4=m/2.
\]
An empty L already certifies failure and is allowed separately.

Then there is **no** split of \(4/N\) into three positive unit fractions with K among their denominators if and only if some H has one of these patterns:

1. **Empty.** L is empty.
2. **Short cyclic.** Q is cyclic of order \(2m\), and for some generator g its terms can be written \(c_i g\), \(c_i\in\mathbb Z\), with \(\sum_i |c_i|<m\).
3. **Two directions on the boundary.** \(4\mid m\), \(Q\cong C_m\times C_2\), and in suitable coordinates \(\tau=(m/2,1)\). The only directions present are \(\pm(1,0)\) and \(\pm(1,1)\), with **positive even** multiplicities k and l summing to \(m/2\).

Whenever the split exists its denominators are distinct. Each pattern suffices for failure even without the hypothesis. A failure not covered by any pattern must have a quotient with \(0<\ell<[G:H]/4\).

## 1. Reduction

In G, form the product set S of \(\{1,q,q^{-1}\}\) over the prime factors q of T, repeated according to their multiplicities. Then \(-1\in S\) exactly when the desired split exists. Indeed
\[
 4/N=1/K+1/y+1/z\quad\Longleftrightarrow\quad
 (sy-T)(sz-T)=T^2
\]
for the positive y,z under discussion. Both factors are positive since \(1/y+1/z=s/T\). We need a positive divisor d of \(T^2\) with \(d\equiv-T\bmod s\); the complementary divisor then has the same residue because T is a unit modulo s. The residues of \(d/T\) are exactly S. The two denominators \(y=(T+d)/s,\ z=(T+T^2/d)/s\) exceed K since \(N>s\). Equality \(y=z\) would imply \(d=T\), impossible modulo s.

If the test fails, take \(H=\{h:hS=S\}\). This stabilizer omits \(-1\) since \(1\in S\). As S is a union of H-cosets, its projection
\[
 U=\sum_{a\in L}\{0,a,-a\}
\]
misses \(\tau\), and U has trivial stabilizer in Q. For every sublist, in any order, the corresponding signed sumset has trivial stabilizer as well: any period of a partial sumset would persist after adding the remaining terms. Thus no nonzero term has order two or three, since then its signed set would be a subgroup.

Write A for the ordinary subset sums of L, including the empty sum. Then \(U=A-A\), and \(A\cap(A+\tau)=\varnothing\), so \(|A|\le m\). This difference-set relation holds for every sublist too. Finally the sum of the terms of L lies in \(2Q\), since
\[
 T=NK\equiv N^2/4\pmod s
\]
is a square.

Each signed summand increases size by at least two. To see this, take a partial signed sumset and add \(\{0,a,-a\}\). In each coset of \(\langle a\rangle\), this adds both immediate neighbors of every occupied point in a cycle. A nonempty coset with at least two missing points gains at least two. Otherwise all occupied cosets become full, giving a forbidden period a. Consequently \(|U|\ge 2\ell+1>m\) under the nonempty length hypothesis. In particular, L generates Q.

## 2. Ordinary subset sums: a stall forces the cyclic pattern

Begin with one term. While possible, append a remaining term increasing the number of **ordinary** subset sums by at least two. No term can increase it by zero, since that would give a period of the partial difference set.

If the process stalls while terms remain, every remaining term increases the current ordinary sumset B by exactly one. Fix such a term a. Within each coset of \(\langle a\rangle\), the operation \(B\mapsto B\cup(B+a)\) adds one point per nonempty run in a partially occupied cycle. Hence exactly one coset is partly occupied, in a single interval; all other occupied cosets are full.

In fact no full coset is possible. If there were one, every difference involving a full coset would fill a difference coset, including \(\langle a\rangle\) itself. The only possibly partial differences, those within the one interval, already lie in that filled coset. Then \(B-B\) would have period a. Thus B is one interval in \(\langle a\rangle\), since it contains zero. Its length b is at most half the order of a; otherwise \(B-B\) fills the subgroup. Also \(b\ge2\).

Every other remaining term c satisfies \(|B\cap(B+c)|=b-1\). Two cyclic intervals of length at most half the cycle overlap in exactly \(b-1>0\) points only when their displacement is \(\pm1\) step. So \(c=\pm a\). All initial terms belong to B and all remaining ones are \(\pm a\); since L generates Q, a generates Q. The final A is an interval of length at most m.

Lift this interval to consecutive integer coefficients of a containing 0. Its diameter is at most \(m-1\), so differences between lifts are uniquely determined by their residue in the range \((-m,m)\). Adding one term to any subset not containing it therefore changes the lift by that term’s own lift. By induction every subset sum lifts to the sum of its integer coefficients. The sums over positive and over negative coefficients are both in this interval, proving \(\sum |c_i|\le m-1\). This is pattern 2.

If \(2\ell>m\), the process must stall: a completed order would have at least \(2\ell\) ordinary sums. For equality, in the absence of pattern 2, **any** such greedy order completes and every increment after the first is exactly two. One increment of three or more would force a later stall or contradict \(|A|\le m\).

## 3. Exact boundary \(2\ell=m\)

Suppose there is no short cyclic pattern. There are at most two directions up to sign. Otherwise take three terms a,b,c in different directions. After a and b the ordinary sumset is \(\{0,a,b,a+b\}\), with four elements. Its intersection with its translate by c has at most one element: c is neither \(\pm a\) nor \(\pm b\), so only the differences \(\pm(a+b),\pm(a-b)\) are possible. A repetition would force a, b or c to have order two. Thus the third increment is at least three, impossible.

There cannot be only one direction: it would generate Q and its total weight would be \(\ell<m\). Thus the two directions have multiplicities \(k\ge l\ge1\), \(k+l=m/2\). Choose signs so they are a and b. Sign changes translate ordinary subset sums, leave signed sets unchanged, and preserve the sum modulo \(2Q\). The partial signed sums from the k copies of a force \(\operatorname{ord}(a)\ge2k+2\), else they fill a subgroup.

If b is \(ta\) with \(|t|\le k+1\), take the sign giving positive t. The translates of the interval \(I=\{0,a,\ldots,ka\}\) by \(jb\), \(0\le j\le l\), then join into one interval. The generator a and the bound \(|A|\le m\) imply \(k+lt\le m-1\), the excluded short pattern. In particular I and \(I+b\) are disjoint.

If \(l=1\), then \(\operatorname{ord}(a)\ge2k+2=m\), so this order is m or \(2m\). In the former case, b lies outside \(\langle a\rangle\) because L generates Q, contradicting \(ka+b\in2Q\) upon projection to the quotient of order two. In the latter case write \(b=ta\), with \(k+2\le t\le m\). Then \(m-t\le k\), so \(b+(m-t)a=\tau\) is a signed sum, impossible.

Now \(l\ge2\). Start the greedy order with a, b, then all other copies of a. Disjointness of I and \(I+b\) gives increments exactly two throughout after the first. Adding a second b contributes
\[
 (k+1)-|I\cap(I+2b)|,
\]
because \(I+b\) is also disjoint from \(I+2b\). This contribution is at most two (it could be one). Since \(k\ge2\), the overlap is positive. As I has length at most half the cycle of a, we obtain \(2b=ta,\ |t|\le2\). The case \(t=0\) is impossible by order. If \(|t|=1\), b generates and the terms of weights 1 and 2 have total \(l+2k<m\), again excluded. Thus after adjusting the sign of b we have \(2b=2a\).

Set \(c=b-a\), a nonzero involution. If c is in \(\langle a\rangle\), the entire group is cyclic, and \(c=\tau\) is already a signed sum. Otherwise \(Q=\langle a\rangle\oplus\langle c\rangle\cong C_m\times C_2\), with \(a=(1,0), b=(1,1)\). The square condition on the total sum \((m/2,l)\) gives \(4\mid m\) and both k and l even. Of the three involutions, c and \((m/2,0)\) are attained, by a difference and by the full sum. Thus \(\tau=(m/2,1)\), pattern 3.

## 4. Converse

The empty list misses \(\tau\). In the cyclic case it would take absolute weight at least m to reach the unique involution. In the boundary case a first coordinate \(m/2\bmod m\) requires every available term, with all first-coordinate signs aligned. The second coordinate is then zero since l is even. Thus each displayed pattern blocks the split.

## 5. Sharp arithmetic examples

* **The boundary pattern is needed.** For the prime \(N=260436208808161\equiv1\bmod840\), \(s=51\), \(K=23\cdot37^5\cdot40823\), the full unit group is \(C_{16}\times C_2\) using logarithms to base 6 modulo 17 and base \(-1\) modulo 3. The image of \(-1\) is \((8,1)\). Here N and the five copies of 37 have direction \((1,0)\); 23 and 40823 have direction \((1,1)\). The multiplicities 6 and 2 give the exact boundary. No quotient has a short cyclic certificate. All length inequalities hold. A split at **shift 23** exists.
* **Rounding the threshold down fails.** For the prime \(N=45875188707425281\equiv1\bmod840\), \(s=43\), \(K=13^4\cdot53^4\cdot50891\), the group is \(C_{42}\), with generator 20. The terms have absolute coefficients 2 eight times and 3 twice. Thus \(\ell=10=\lfloor42/4\rfloor\). An odd signed sum uses exactly one of the two 3s, so has absolute value at most 19 and cannot equal 21 modulo 42. Every quotient meets the rounded-down length inequality; none has a listed obstruction. A split at **shift 19** exists.

The companion script enumerates every relevant subgroup by repeatedly adjoining generators, tries all cyclic quotient generators, and verifies the displayed factorizations and alternative triples. For the prime examples it verifies complete factorizations of \(N-1\) and a witness of order \(N-1\) modulo every prime divisor of N, forcing such a divisor to be at least N. A separate finite stress test checks projected failures with trivial stabilizer in 33 small groups. It is not needed for the theorem.
