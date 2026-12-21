# Exact pointwise exclusion at inverse residue zero

16 December 2026. Elementary refinement of the ordinary/mixed threshold notes. No priority claim or universal ESA conclusion. All statements here hold for odd integers n>1 with n≡1 mod4; no primality assumption.

Define R_h(n) as the least absolute residue of n−n⁻¹ modulo the ordinary marker q or mixed marker k (n is a unit in either case). Then:

**There exists a zero-residue witness in at least one of the two channels if and only if n+1 has a prime factor 3 mod4.**

In particular throughout the stricter stratum used in the threshold notes (n+1 has no such prime), zero residue is impossible for **all** ordinary and mixed markers, not merely for ordinary diagonal data. The statement says nothing about positive residues or about existence of an arbitrary split.

## Ordinary necessity and converse

For positive m,a,D, an ordinary marker q=4maD−1 satisfies q | nD+a. Thus (n/q)=(−1/q)(aD/q)=−1 as Jacobi symbols. Each odd prime r|aD contributes (r/q)=1 by quadratic reciprocity since q≡−1 mod r and q≡3 mod4; if 2|aD then q≡7 mod8 supplies the same conclusion for 2. Now R_q(n)=0 implies n²≡1 mod q. At each odd prime r|q, n is therefore +1 or −1 mod r. A negative overall Jacobi symbol forces at least one r≡3 mod4 with n≡−1 mod r. Conversely if such a prime r divides n+1, take a=D=1 and m=(r+1)/4. Then q=r, n≡−1 mod q, and the corresponding ordinary split exists. Both ordinary orientations are allowed.

## Mixed necessity

Write mixed data as k=4mD, fQ=4mD²+1, n≡−f mod k, A=(n+f)/k. If R_k(n)=0 then f≡Q mod k, since Q≡f⁻¹ mod k. This forces f=Q by a short exact descent. Otherwise swap f,Q to assume Q=f+k t with t≥1. Put E=D−ft. The identity f²−1=4mD E gives E>0 (f≡3 mod4 and f≥3). Then set u=f−4mE t. We get
  fu=4mE²+1,     f−u=4mE t.
Here u>0 and u≡3 mod4. The new pair (u,f) has the same property at the strictly smaller positive size E<D, an impossibility by infinite descent.

So f=Q. Put u=(f−1)/2 and v=(f+1)/4, so u=2v−1 and mD²=2uv. As gcd(u,2v)=1 we can split D=a b with a²|u and b²|2v, by partitioning the prime powers of D. Then also b|v: for an odd prime this follows immediately; at 2 an exponent e≥1 forces ν₂(v)≥2e−1≥e. From n=kA−f we obtain the exact factorization
  (n+1)/2 = (u/a) · (4(v/b) A−a).
Both factors are positive and odd, and a|u/a. If the first factor contains no prime 3 mod4, then a≡1 mod4 and the second factor is 3 mod4, necessarily containing such a prime. Thus one of them always supplies the required factor of n+1.

The ordinary converse suffices for the stated two-channel equivalence. It is **not** asserted that every such n has a zero-residue mixed witness.

## Finite negative controls

Mixed example with f=Q=7, D=2, m=3 and n=17 gives k=24, A=1, (n+1)/2=9, so the factorization locates 3. Ordinary example at n=337 with n+1=2·13² cannot be a zero-residue witness either way, even though its ordinary marker m=D=1,a=5,q=19 has a different nonzero residue. Direct small-parameter enumeration checks the implication below; it is not necessary for the proof.

Observed: ordinary, mixed zero cases checked 188 103.


## Positive divisor test for mixed zero modes

Write S=(n+1)/2. The displayed factorization gives a finite exact test for M with zero residue: choose U|S and a|U, put u=aU,v=(u+1)/2, and choose b with b²|2v. Then check 4(v/b) | S/U+a. This is necessary by the proof; conversely set A=(S/U+a)/(4v/b), D=ab, m=2uv/D², f=Q=2u+1. All are positive integers and n=4mDA−f by the same factorization. Thus this fixes the ordinary/mixed difference at zero without asking for any unbounded D enumeration.

A closed case: suppose S=r s with primes r,s≡3 mod4, allowing r=s. Then n≡1 mod8 and k is a multiple of 8, so the diagonal f≡7 mod8 and u≡3 mod4. The divisor U=1 is impossible. If S/U=1, then a+1=4(v/b)A ≥2√(aU+1)>a+1 since a≤U, impossible. Consequently U is one of r,s, and u=aU≡3 mod4 forces a=1. So a mixed zero witness exists **exactly when** either
  2(r+1)/squarepart_root(r+1) divides s+1,
or the same statement with r and s exchanged. The root denotes the largest integer b with b² dividing its argument; its divisibility test is the weakest over all allowed b.

For n=21841≡1 mod840, S=67·163. Both squarepart roots of r+1=68 and s+1=164 equal 2, and neither 68 divides 164 nor 164 divides 68. Thus M has no zero witness although O does: q=67 gives the exact triple (5542,371297,121042822). This is an explicit counterexample to the *mixed-only* converse, not to the combined criterion or Erdős–Straus. At r=s a mixed zero witness always exists, since r+1 is divisible by 4 and the squarepart root is even. That gives the elementary diagonal example n=2r²−1 with f=2r+1, D=2, m=r(r+1)/4 and A=1.

In the ordinary channel the *least* q among zero-residue witnesses is exactly the least prime r≡3 mod4 dividing n+1: necessity found such an r among the prime divisors of every q, and the displayed construction uses q=r. This does not equal the least ordinary q when nonzero residuals are allowed.