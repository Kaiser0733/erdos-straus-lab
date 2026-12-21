# A fixed exact Type II modulus but growing shortest HJ denominators

**16 December 2026. Elementary construction plus Linnik for size; no priority claim.** This strengthens the prime-only search separation in `short-hj-prime-compression.md`: the short search can require a growing modulus even **without** a primality restriction on that modulus. A short hit still exists by construction, so there is no Erdős–Straus or short-test counterexample here.

## Statement

For every sufficiently large \(T\), there is a prime \(p\equiv1\bmod840\), \(\log p\asymp T\), with the following simultaneous properties:

* The **smallest full Type II ordinary modulus** is exactly 23. It has \(D=1,a=2,c=3,b=(3p+2)/23\) in `esa-exact-cf.md`, and its negative HJ word has length 5.
* Every Legendre-negative HJ denominator of length at most 3 exceeds \(T\). In a negative length-three word every pairwise digit product exceeds \(T\); in a negative length-two word both digits exceed \(T\).
* A prime negative length-two denominator exists in \((T,2T]\).

The fixed 23 can also be replaced by prime full Type II moduli with **any prescribed HJ length \(L\ge6\)**. The difference between the short and full search depths is thus not explained by the least inert prime: that prime is simultaneously the *smallest exact full Type II modulus*.

## The elementary residue obstruction

The key is to use the **same small positive residue 7 at every power of 23**, rather than choose lifts by a density argument.

More generally, let \(w\) be a positive integer and \(N=r^j>1\) a power of an odd prime. Suppose a candidate short template requires
\[
 p\equiv w\bmod N,\qquad p\equiv1\bmod A,\qquad \gcd(N,A)=1.
\]
The relevant obstruction is that there must be positive integers \(X,Y,u\) with
\[
 X=N i-w,\qquad X+1=A u,\qquad X Y=N A+1
 \quad (i\ge1).
\]
The divisibility \(N\mid wY+1\) gives \(t=(wY+1)/N\ge1\) and \(A=iY-t\). Substituting \(Y=(Nt-1)/w\) in \(X+1=A u\) gives the exact identity
\[
 (tu-w)(Ni-w)=iu+w.
\]
In particular \(tu-w\ge1\), and if \(N>w+1\) then
\[
 u=\frac{w(Ni-w+1)}{iNt-i-wt}\le \frac{wN}{t(N-w-1)}
\]
(with a strict inequality for \(w>1\)). For \(w>1\) and \(N\ge4w\), this gives \(u<2w\) and \(Ni-w>iu+w\), contradiction.

For \(w=7\) the same contradiction already works for \(N\ge25\): \(u\le10\) and \(Ni-7>10i+7\). Thus all powers \(23^j\) for \(j\ge2\) are excluded. At \(N=23\) the same bound excludes \(i\ge2\); if \(i=1\) then \(X=16\), \(A\mid17\), and \(X\) divides neither \(23\cdot1+1\) nor \(23\cdot17+1\). No effective prime estimate or local-census theorem enters this obstruction.

## Why this covers all small short words

Let \(r=23,w=7\) and \(M=\operatorname{lcm}(1,\ldots,T)\); write \(r^J\parallel M\). Choose \(p\equiv w\bmod r^J\) and \(p\equiv1\bmod M/r^J\). Thus \(r\) is the only inert prime \(\le T\), by quadratic reciprocity and \(8\mid M\). The same reasoning below applies for a general \(r,w\) with \((w/r)=-1\), \(r\ge4w\), and \(w\not\equiv-1\bmod r\).

A negative length-two word has \(p=xz-1\), and its two digits have the same Legendre sign. If either were \(\le T\), that digit would contain \(r\), contrary to \(p+1\equiv w+1\not\equiv0\bmod r\).

In a negative length-three word \(p=xyz-x-z\), let \(q=xy-1\). If \(q\le T\), it has an \(r\)-power \(N>1\), and write \(q=N A\). As \(p\equiv -x\bmod q\), take \(X=x,Y=y\) in the elementary obstruction. Reversing the word takes \(q\) to \(yz-1\) and preserves its sign. This also excludes either adjacent digit product \(\le T\).

For the endpoint product, suppose \(xz\le T\). The two endpoints are less than \(p\) and coprime (their gcd divides the prime \(p\)). Since \(zq\equiv x\bmod p\), the sign of \(xz\) is negative, so exactly one endpoint contains an \(r\)-power \(N>1\); write this endpoint \(N A\) and the other \(X\). Modulo \(N\) and \(A\) the word gives \(p\equiv-X\); modulo \(X\) it gives \(p\equiv-N A\). The first two congruences imply \(X=N i-w\) and \(A\mid X+1\); the third gives \(X\mid N A+1\) since \(p\equiv1\bmod X\). This is the same impossible pattern.

## Choose a prime and insert a genuine short hit

Choose an additional prime \(v\equiv3\bmod4\) in \((T,2T]\) by the ordinary prime number theorem in the fixed modulus 4, and require \(p\equiv-1\bmod v\). CRT puts all conditions in a reduced class \(h\bmod Mv\). Since \(Mv\) is even, the refinement \(p\equiv h+Mv\bmod2 Mv\), \(1\le h<Mv\), is also reduced and has least positive representative \(>Mv\). Its least prime exists by Linnik and has \(\log p\asymp T\) by \(\log M\sim T\). The factor \(v\mid p+1\) is inert, so \(p/v\) is a negative length-two word.

The fixed exact witness at 23 follows from \(23 b-3p=2\), \(23+1=4\cdot2\cdot3\). Here \(p\) is large, \(b>2\), and \(p\nmid2b\). The triple is \((2b,6p,3bp)\). The length formula gives \(H(p/23)=5\). Every smaller positive candidate ordinary modulus is a residue, so the sign restriction in `esa-full-cf-character.md` proves minimality of 23.

For the claimed generalization let \(a=L-3\ge3,\ c=a+1\) and choose any prime \(r\equiv-1\bmod 4a(a+1)\) by Dirichlet. Write \(r=4D a(a+1)-1\), \(w=4Da-1=r-4D a^2\). Then \(r=(a+1)(w+1)-1\ge4w\), \(w\not\equiv-1\bmod r\), and \((w/r)=(-4D a^2/r)=-1\) because \(r\equiv-1\bmod4D\) gives \((D/r)=1\). The same CRT construction applies. Put \(e=(p+4D a^2)/r\) and \(b=e c-a\). This gives \(r b-p c=a\) and \(r+1=4Dac\), hence an exact Type II split. With \(p\) large it has \(b>a\) and \(p\nmid D a b\); one can also see \(e\equiv-1\bmod a\) from \(p\equiv1\bmod a\), so \(a,b,c\) are pairwise coprime. Its modulus is the smallest full Type II modulus again, and the formula gives \(H(p/r)=a+3=L\).

## Certified sample

With \(T=64,\ v=67\):
\[
 p=132927920099560799294973091201.
\]
The checker proves primality by a Pocklington certificate with the known part \(\operatorname{lcm}(1,\ldots,64)/23\) of \(p-1\), whose square exceeds \(p\). It verifies the exact fractions at \(q=23\), all candidate short moduli up to 64, all short words with a pair product up to 64 by their integer factorizations, and the negative length-two word at 67. Since 65 and 66 are residues, the least negative short denominator in this example is exactly 67, versus the smallest full Type II modulus 23.
