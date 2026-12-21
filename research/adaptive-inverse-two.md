# A two-layer inverse test for prescribed denominators

16 December 2026. Standalone candidate theorem with an elementary proof and a separate computational stress test. No claim of priority. No general Erdős–Straus proof.

## Known starting point and scope

The fixed-denominator criterion is classical in this work. See B. Dahan, [Sieve dimension and search depth](https://arxiv.org/pdf/2608.24035), §2.3, and [Composite witness sieves](https://arxiv.org/pdf/2611.08717), Theorem 2.10(c), pp. 15–16, for a Kneser bound in the prime, nonresidue-shift setting. The point of the argument below is the explicit inverse description at and one step below the largest possible projected length. It works with the factors of \(NK\), so neither N nor the shift has to be prime. Compare also the related [signed-box defect argument](https://github.com/chasebryan/centl/blob/main/research/erdos-straus/FAB-KNESER-DIVISOR-DEFECT.md). These references are context, not assumptions in the proof.

## Statement

Let \(N>s\ge3,\ N\equiv1,\ s\equiv3\bmod4,\ \gcd(N,s)=1\), and put
\[
 K=(N+s)/4,\qquad T=NK,\qquad G=(\mathbb Z/s\mathbb Z)^\times.
\]
For every subgroup H of G not containing \(-1\), put \(2m=[G:H]\) (even since \(-1\) has order two in the quotient). Let L be the list of prime factors of T, with multiplicity, projected into \(G/H\) and **discarding identities**. Write \(\ell=|L|\). The letters \(m,L,\ell\) depend on H. Write quotients additively, with identity 0.

**Assume** that \(\ell\ge m-2\) for every such H. Then \(4/N\) has **no** split into three positive unit fractions containing the denominator K **if and only if** some such H has one of these four patterns:

1. \(m=1\) or 2, and L is empty.
2. \(G/H\) cyclic, \(m\ge3\) odd, \(\ell=m-1\); every term is \(g\) or \(-g\) for a single generator g.
3. \(G/H\) cyclic, \(m\ge4\) even, \(\ell=m-2\); every term is \(g\) or \(-g\) for a single generator g.
4. \(G/H\) cyclic, \(m\ge5\) odd, \(\ell=m-2\); one term is \(2g\) or \(-2g\), and every other term is \(g\) or \(-g\), for a single generator g.

In the absence of such a pattern the resulting split has distinct denominators. The same patterns are sufficient obstructions **even without the assumption**. If the assumption does not hold, a failure can also hide in a shorter projected list; no classification of all shorter lists is claimed.

## 1. Exact signed-product test

Let S be the product of \(\{1,q,q^{-1}\}\) over all prime factors q of T, repeated with multiplicity, in G. The split exists exactly when \(-1\in S\).

Indeed, writing \(y,z\) for the other denominators gives
\[
 (sy-T)(sz-T)=T^2.
\]
Both factors are positive, by \(1/y+1/z=s/T\). Thus we need a positive divisor d of \(T^2\) with \(d\equiv-T\bmod s\); the other factor automatically has the same residue. The residues of \(d/T\) are precisely S. Conversely any such d gives \(y=(T+d)/s,\ z=(T+T^2/d)/s\). They exceed K since \(N>s\), and \(y=z\) would require \(d=T\), impossible since s is odd and T is a unit modulo s. This proves the criterion.

A useful extra fact is that T represents a square modulo s:
\[
 T=NK\equiv N^2/4\pmod s.
\]
Consequently the sum of the terms of L in additive notation lies in \(2(G/H)\).

## 2. Why the top two lengths are rigid

Suppose \(-1\notin S\). Use \(H=\{h\in G:hS=S\}\), the stabilizer of S. It misses \(-1\) because \(1\in S\). In \(Q=G/H\) write \(\tau\ne0\) for the image of \(-1\), and put
\[
 U=\sum_{a\in L}\{0,a,-a\}.
\]
This means all independent signed sums, including omission of any term. The set U misses \(\tau\), since S is a union of H-cosets. Its stabilizer is trivial by the choice of H. Every partial sumset, in any order, also has trivial stabilizer: a translation preserving it would persist after adding back the other summands. In particular no term has order two or three, since then its three-point set would be a nontrivial subgroup.

**Growth.** Adding a term \(\{0,a,-a\}\) increases size by at least two. In each coset of \(\langle a\rangle\), this operation adds the immediate neighbors around a cycle. A nonempty, not-full coset with at least two unoccupied points gains at least two, by taking both ends of a gap or two different singleton gaps. If there is no such coset, every nonempty coset becomes full, giving the new partial sumset the forbidden period a.

It follows that \(1+2\ell\le |U|\le2m-1\), so \(\ell\le m-1\). By hypothesis only lengths \(m-1,m-2\) are possible. Any j-term partial sumset has size at most \(2j+1\) in the first case, or \(2j+3\) in the second, by reserving growth of two for all remaining terms.

For \(m=1,2\), an empty L is pattern 1. A single term for \(m=2\) cannot occur: the square property puts it in \(2Q\), of order at most two. For \(m=3\) a single term would similarly have order at most three. These cases exhaust the small exceptions.

If all terms are in a single direction \(\{g,-g\}\), the cyclic subgroup they generate has size at least \(|U|\), which exceeds m for all remaining cases (\(m\ge3\) at length \(m-1\), \(m\ge4\) at length \(m-2\)). Thus g generates Q. Since the sum of all terms is a square, their count is even. This gives patterns 2 and 3.

Suppose instead two terms a,b have different directions. The nine formal sums include the five distinct elements \(0,\pm a,\pm b\), and the two further pairs \(\pm(a+b),\pm(a-b)\). If either further pair meets the original five, one direction doubles the other: \(b=\pm2a\) or \(a=\pm2b\). In that case, after renaming and choosing signs, the full pair set is \(-3a,-2a,\ldots,3a\). It cannot fill the whole subgroup generated by a, since its stabilizer is trivial. Thus it has seven distinct elements and a has order at least eight.

Otherwise the two additional pairs are disjoint from each other (an intersection would mean \(2a=0\) or \(2b=0\)). They can bring the set size down to seven or less only if both \(a+b\) and \(a-b\) have order two. This implies \(2a=2b\ne0,\ 4a=4b=0\). Then \(\langle a,b\rangle\cong C_4\times C_2\), generated by a and the independent involution \(b-a\).

In either case there are seven sums, impossible at length \(m-1\). Hence \(\ell=m-2\), \(m\ge4\). A third term outside the subgroup of this pair would give at least fourteen sums, contradicting the three-term bound nine. Since \(|U|\ge2m-3>m\), the pair subgroup must be all of Q. The \(C_4\times C_2\) possibility therefore has \(m=4\), just the two terms; but \(a+b\notin 2Q=\{0,2a\}\), contradicting the square property.

The remaining possibility is cyclic, with a generator g and one doubled direction. Comparing any additional term with g shows it must be in \(\{\pm g,\pm2g\}\): a generator cannot be a double in an even cyclic group, and the two-involution case is excluded. Two doubled terms and g would already give all coefficients from \(-5\) through 5, or at least ten distinct sums since three terms imply \(m\ge5\). This violates the bound nine. Thus there is exactly one doubled term. The square property forces \(\ell-1\) even, hence m odd. This is pattern 4.

## 3. Converse

An empty projection misses \(\tau\). In a cyclic quotient of order \(2m\), the unique involution is \(mg\). In patterns 2–4 the total absolute coefficient available is at most \(m-1\). No signed sum can equal \(mg\) modulo \(2m\). Thus each listed pattern really does block the prescribed denominator.

## 4. Small application: exact shift 11 for both branches

Let \(N>11\) be prime, \(N\equiv1\bmod12\), and \(M=(N+11)/12\), so \(K=3M\). Delete all 1 residues from the prime factors of M modulo 11, keeping multiplicity. **Exactly** the following cases fail to give a split containing K:

* all prime factors of M are squares modulo 11; or
* the remaining multiset is \((2)\), \((6)\), or \((2,6)\).

Indeed in this prime case one may factor \(d\mid(NK)^2\) as \(N^i t\) with \(t\mid K^2\), taking \(i=1\) or 2 after replacing d by its complementary factor. Thus one needs \(t\equiv-K\) or \(4t\equiv-1\bmod11\). All-square lists fail since 3 is a square and \(-1\) is not. For the rest, begin with \(\{1,3,9\}\) as the divisors of \(3^2\). Appending residue r multiplies the set by \(\{1,r,r^2\}\). Success persists on extension, by keeping t in the second test and multiplying it by the new prime in the first. Start with a nonsquare, then add further factors in sorted order with nonsquares first. The companion recursion returns exactly the three displayed failures and no longer ones.

The primes \(2521,31081,406561\), respectively, realize these exceptions. All are 1 modulo 840 and fail also at prescribed shifts 3 and 7. This is not evidence against a split by other shifts.

A closely related earlier [shift-11 filter](https://github.com/nightwarelabz/centl/blob/main/research/erdos-straus/STRONG-ES-Q11-EXACT-FILTER.md), §7, considers the Type-II test alone. At the present modulus the union of both tests also eliminates the repeated lists \((2,2),(6,6)\), since \(8\equiv-1/4\bmod11\) occurs among the divisors of \(K^2\) in both cases. The small application is independently reproducible and is not needed for the general theorem.

## Replay

The companion script tests abstract projected failures with trivial stabilizer in a range of cyclic and noncyclic groups, taking all distinguished involutions. Opposite choices of sign need not be tested separately, because the signed sumset is unchanged and the projected sum changes by an element of \(2Q\). This computation is a stress test, not a replacement for the proof. Its separate shift-11 enumeration is exhaustive by prefix closure.
