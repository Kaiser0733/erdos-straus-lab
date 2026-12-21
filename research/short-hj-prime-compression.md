# A short composite witness whose inert prime factor can be arbitrarily long

**16 December 2026. Exact method-limit theorem and finite examples; no priority claim.** A negative HJ word can always be acknowledged at its actual denominator. It cannot safely be replaced by one of that denominator's inert prime factors. This does not disprove the existence of *some other* short negative prime denominator at every prime \(p\equiv1\bmod8\).

## An arbitrarily long prime-factor compression

Fix \(\ell=5\) or \(13\), and any \(s=\ell^e\), \(e\ge1\). Set \(a=3s+1\equiv0\bmod4\). Choose a prime

    r ≡ a+3  (mod 2a),

so \(r>a\) and \(r\equiv3\bmod a\). Put \(b=(sr+1)/a\) and \(q=sr=ab-1\). The integer \(b\) is at least 2 and less than \(r\): if \(r=ma+3\) for \(m\ge1\), then \(b=sm+1\). Choose \(C_0\in\{2,\ldots,9\}\) with \(C_0q-a\equiv1\bmod8\). A prime \(p\equiv C_0q-a\bmod16q\) exists because the class is reduced (it is odd and coprime to \(q\)); also the least positive representative is \(>q\), so writing \(p=Cq-a\) gives \(C\ge2\).

Now \(p/q=[C,b,a]^-\), with a negative Jacobi sign by the \(4\mid a\) case of the short-word sign rule. Since \(p\equiv-a\equiv-1\bmod \ell\), reciprocity gives \((\ell/p)=(-1/\ell)=+1\). As \(q=\ell^e r\), its only inert prime factor is \(r\).

But \(p\equiv-a\bmod r\), \(1<a<r\), and \(r\equiv3\bmod a\). The first two ceiling steps at \(p/r\) leave \(a\), then \(a-3\). Since \(a=3s+1\), the remaining fraction \(a/(a-3)\) has the ceiling digits \(2,\ldots,2,4\), with \(s-1\) copies of 2 (at each 2 step the remainder decreases by 3). Thus \(p/r\) has length exactly \(s+2\).

For a quantitative version choose the least prime in each displayed progression. By Linnik with any fixed admissible exponent \(L\), \(r\ll a^L\), \(p\ll q^L\ll s^{L(L+1)}\), so the prime-factor length is \(\gg p^{1/(L(L+1))}\) along this constructed sequence. No uniform claim about *other* prime denominators is intended.

## A fixed composite short hit, but every prime short hit starts at log scale

Take \(\ell=13,s=13,a=40,r=43,b=14,q=559\) in the construction. For any sufficiently large \(T\ge559\) impose three CRT requirements:

1. \(p\equiv1\bmod8,\quad p\equiv-40\bmod559\).
2. \(p\equiv1\bmod u\) for every odd prime \(u\le T\) other than 13 and 43.
3. \(p\equiv-1\bmod v\) for a prime \(T<v\le2T\) with \(v\equiv3\bmod4\), which exists for sufficiently large \(T\) by the fixed-modulus prime number theorem.

The class \(h\bmod M\) is reduced, with \(M=8v\prod_{3\le u\le T,\ u\ {\rm prime}}u\). Take \(1\le h<M\), refine to \(p\equiv h+M\bmod2M\), and take its least prime. This is still a reduced class since \(M\) is even, and \(p>M\). By Linnik and the prime number theorem \(\log p\asymp T\). Consequently \(p\equiv1\bmod840\), \(q=559<p\) is a genuine negative length-three denominator, and \(43\) is the only inert prime \(\le T\) and has length 15. At the other end \(v\) is inert (reciprocity gives \((v/p)=(-1/v)=-1\)), and \(v\mid p+1\), so \(p/v\) has length two. It follows that the least **prime** denominator of any short negative word is in \((T,2T]\), hence of order \(\log p\), whereas there is always a composite \(q=559\) hit. This is an exact separation of two search strategies. It is not a proof of any global prime-only or composite-only rule.

## Two finite checks

At \(p=5849\), \(q=1975=5^2\cdot79\) gives \([3,26,76]^-\), and the only inert prime factor \(79\) gives length 27. Other examples in the companion checker give lengths 7,127,627.

At \(p=2521\), the complete negative length-at-most-three list is \(29,87,1275,1304\), with respective words

    [87,15,2], [29,44,2], [2,44,29], [2,15,87].

Thus the ordinary short residues \(q\equiv3\bmod4\) are 87 and 1275, both composite. A direct check of all \(p\equiv1\bmod8\) primes at most 2521 shows this is the first failure of the **prime ordinary** short-denominator restriction. It is not a failure of the unrestricted prime-denominator short test (29 is a prime mixed hit). Also 47 is prime and gives a full Type II exact CF hit, but its negative continued fraction has length 6; it is not one of the alleged short residues. The full Type II witness at \(q=47\) is recoverable from `esa-exact-cf.md` via \(m=12\).

The companion checker uses trial primality and exact integer operations on all its examples. It is not a proof of absence of prime-only counterexamples beyond the stated finite restriction.
