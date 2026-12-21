# Full Type II exact CF witnesses can have long negative continued fractions

**16 December 2026. Explicit counterexamples to truncating the exact full-Type II search.** This concerns *enumerating all witnesses*, not whether every prime has some short witness. The method is elementary up to Dirichlet/Linnik prime existence, using the project conventions in `esa-exact-cf.md`. No priority claim.

## Prime modulus, arbitrarily long word

Take \(a=2^k\ge2\). Choose a prime
\[
 q\equiv4a^2+4a-1\pmod{8a^2}.
\]
This is a reduced class. Its least positive representative is \(>4a^2\) and \(q=4ac-1\) for \(c=ma+1\) with integer \(m\ge1\). In particular \(q\equiv7\bmod8\). Write \(R=4a^2\), and choose a prime
\[
 p\equiv7q-R\pmod{8q}.
\]
This is odd, coprime to \(q\), and congruent to 1 mod8. It has \(p=e q-R\), \(e\equiv7\bmod8\), \(e\ge7\). Put \(b=e c-a\). Then \(a,b,c\) are pairwise coprime (since \(b\equiv e\bmod a\) and \(a\) is a power of 2), \(b>a\), and
\[
 4 a b c=p c+a+b.
\]
The Type II triple is \((ab,pac,pbc)\), with three distinct positive denominators and \(ab=(p+e)/4<p\). In the notation of the exact full CF theorem, the smaller \(p\)-scaled denominator is \(m_0=ac\), its ordinary modulus \(q=4m_0-1\) is actually prime, and the strict upper convergent is \(b/c>p/q\), because its error is \(a/(q c)<1/(2c^2)\).

But the canonical negative continued fraction of \(p/q\) is
\[
 [e,m+1,\underbrace{2,\ldots,2}_{a-1},5,a]^-,
\]
length \(a+3\). Indeed the first step leaves \(R\), the second leaves \(R-(4a-1)\), and \(R=a(4a-1)+a\) gives \(a-1\) copies of 2 before the pair \((5a-1,a)\), which gives 5 then \(a\). Thus no fixed maximum HJ length enumerates every exact Type II modulus, even among prime moduli. Taking the least prime progression solutions above, Linnik bounds \(q\ll a^{2L}, p\ll q^L\), so these lengths can be \(\gg p^{1/(2L^2)}\) along an infinite sequence. Using an arbitrary (possibly composite) \(q=4a(a+1)-1\) instead shortens the Linnik chain and gives exponent \(1/(2L)\).

## Smallest prime full witness can stay fixed while any prime short one grows

Set \(a=2,c=3,q=23,R=16\). For all primes \(p=e\cdot23-16\) with \(e\equiv7\bmod8\) and \(e\ge7\), the full Type II witness above has prime \(q=23\) and word \([e,2,2,5,2]^-\) of length 5. For any sufficiently large \(T\), impose \(p\equiv7\bmod23\), \(p\equiv1\bmod8\), and \(p\equiv1\bmod\ell\) for all odd primes \(\ell\le T\) other than 23. Also impose \(p\equiv-1\bmod v\) for a prime \(T<v\le2T,\ v\equiv3\bmod4\). All classes are reduced and compatible. As in `short-hj-prime-compression.md`, take a refinement to twice the CRT modulus whose least representative is greater than the original modulus, and apply Linnik: \(p\equiv1\bmod840\) and \(\log p\asymp T\).

By reciprocity, 23 is the only inert prime \(\le T\) (\((p/23)=(-16/23)=-1\)), so it is the smallest possible prime exact Type II modulus. It is not short. But \(v\mid p+1\) gives a prime ordinary short hit at \(v\); hence the least prime short ordinary modulus belongs to \((T,2T]\) and grows like \(\log p\). This compares algorithms on the *same inputs* without ever asserting the absence of short composite hits.

Examples checked with exact arithmetic: \(p=881, q=23\), length 5, split \((230,5286,303945)\); and \(p=2,206,330,849,\ q=71,307,263,\ a=1024,m=17,e=31\), length 1,027.
