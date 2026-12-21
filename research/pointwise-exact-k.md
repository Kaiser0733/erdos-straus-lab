# Explicit sets needing exactly k formulas

16 December 2026. Addendum to **pointwise-single-marker.md**, whose section numbers are used below. No priority claim.

The marker obstruction can be attained for arbitrarily large menus; there is no assertion that the relaxed prime product in §4 is attainable in general.

Fix \(k\ge1\), and choose a prime \(q>3\cdot5^{k-1}\) congruent to \(-1\bmod 3\cdot5^{k-1}\), possible by Dirichlet's theorem. Let \(s_j=3\cdot5^j,\ 0\le j<k\). Consider the single set of integers
\[
 \mathcal A=\{N>1:N\equiv1\bmod8,\quad
              N\bmod q\in\{-s_0,\ldots,-s_{k-1}\}\}.
\]
The k formulas in §4 with \(q_0\) replaced by q and s by the \(s_j\) solve every member; the subscript on q is irrelevant to that identity. All residues are distinct nonsquares by reciprocity. We claim **exactly k fixed rational triples are needed** even to cover all sufficiently large primes in this set, hence also to cover all members. This permits an arbitrary way of picking which formula to use on which input.

Indeed apply the theorem to each triple on \(P=8T+1\). Ignore any finitely many sporadic successes. For each marker prime other than q, impose \(N\equiv1\) there, ruling out its entire marked set. If a prescribed class \(-s_j\bmod q\) lacks a formula marked by q with that exact nonsquare, it then has infinitely many missed primes by CRT and Dirichlet in a reduced progression. Thus at least k triples are necessary. This does not assert that a single linear progression, rather than this union of k classes, needs arbitrarily many formulas.

For a sharp **relative prime density** statement, take any multiple m of 8 divisible by every prime below q but not by q, and take \(P=mT+1\). On these prime inputs, any k triples cover at most \(k/(q-1)\) by §1 and the union bound, and the same k formulas attain it. In particular the count of formulas is a genuine cost of using a fixed rational menu, not a lower bound on arbitrary algorithms.