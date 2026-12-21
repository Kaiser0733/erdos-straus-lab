# Quantitative short-HJ depth from one Linnik progression

**16 December 2026. Proof using the classical Linnik theorem; no priority claim.** This supersedes the dependence on the analytic conditional sieve and exceptional-zero argument in the older `short-hj-two-digit-depth.md`. Compare [Borowiecki, arXiv:2611.08717, Theorem 9.7(a)](https://arxiv.org/pdf/2611.08717), which already gives a Linnik logarithmic lower bound for full Type II witness sizes on a related sequence. The short-HJ depth formulation here deliberately inserts a short hit. It does not prove that every prime has a short HJ hit.

## The statement

There is an absolute constant \(c>0\) and infinitely many primes \(p\equiv1\bmod840\) with explicit positive Erdős–Straus splits of both types and with the following properties. Put \(H\ge c\log p\).

* Every \(\chi_p\)-negative ceiling continued fraction of \(p/q\) of length two has both digits \(>H\).
* In a negative length-three word \([z,y,x]^-\), each of \(xy-1,\ yz-1,\ xz\) has a prime factor \(>H\) that is a quadratic nonresidue mod \(p\). There are at least two distinct such primes in the three integers together. In particular all pairwise digit products are \(>H\), at least two digits exceed \(\sqrt H\), and at least one endpoint exceeds \(H\).
* At least one negative word of length two and at least one of length three actually exist at each selected prime.

Here \(\chi_p\) means the Legendre character. The conjecture's original denominators are not the HJ digits.

## A single progression supplies both exclusion and existence

For any integer \(H\ge8\), set

    M = lcm(1,2,...,H),  A = B = M-1,
    R = AB-1 = M(M-2),  w = (M-2)/2.

Thus \(840\mid M\), \(4\mid R\), and \(w\equiv3\bmod4\). Take the least prime in the progression

    p ≡ 2R-A  (mod 2R).

It is a reduced progression: \(A\) is odd and coprime to \(R=A^2-1\). The least positive representative \(2R-A\) is greater than \(R\), so \(p>R\) and \(C=(p+A)/R\) is even and at least 2. Since \(p\equiv1\bmod M\), quadratic reciprocity gives \(\chi_p(\ell)=1\) for every prime \(\ell\le H\), including 2 by \(8\mid M\). Therefore every negative integer below \(p\) in the character sense has a *prime factor* \(>H\) with character \(-1\). In the following all quantities called negative are positive integers whose Legendre symbol is negative.

The progression also gives \(p\equiv-1\bmod w\). Hence \(\chi_p(w)=(p/w)=(-1/w)=-1\) (the notation on the right is Jacobi), and \(p/w=[(p+1)/w,w]^-\) is a valid length-two hit. Also \(R=2Mw\) has \(\chi_p(R)=-1\); because \(p=RC-A\) and \(R=AB-1\), the length-three word is exactly \(p/R=[C,B,A]^-\), with all digits at least 2.

Explicit splits, which can be checked by cross multiplication:

* For \(j=(p+1)/w\), \(d=(w+1)/4\), the Type II triple is \((d j,p d,p d j)\). Indeed \(4d j-p=j+1\). Here \(d,j<p\) and \(1<j<p\).
* For \(h=R/4\), \(b=BC-1\), the Type I triple is \((h C,h C b,p h b)\). Indeed \(4h C=p+A\) and \(A b=p+C\). The three denominators are distinct since \(1<b\) and \(C<p\). Neither \(h\) nor \(C\) is divisible by \(p\); also \(R b=p B+1\), so \(p\nmid b\).

To relate \(H\) to \(p\), the elementary Chebyshev bound \(\log M=O(H)\) follows from the estimate for the sum of log primes and its prime-power version. By [Linnik's theorem, e.g. Xylouris's Acta Arithmetica paper](https://www.impan.pl/shop/en/publication/transaction/download/product/83078), the least prime in the reduced progression is \(\ll (2R)^L\) for a fixed absolute \(L\), so \(\log p=O(H)\). As \(H\to\infty\), \(p>R\to\infty\). Neither a best value of \(L\) nor a large-modulus prime-count estimate is used.

## Why every short hit must be deep

For a length-two word \(p=uv-1\), the two digits multiply to \(1\bmod p\); if one is negative, so is the other, hence both are \(>H\).

For a length-three word \(p=xyz-x-z\), set \(q=xy-1\), \(q'=yz-1\). Then \(qq'=py+1\), so \(\chi_p(q')=\chi_p(q)\); also \(zq\equiv x\bmod p\), giving \(\chi_p(xz)=\chi_p(q)\). (All digits and \(q,q'\) are between 1 and \(p-1\).) If the sign is negative, each of \(q,q',xz\) has an inert prime factor \(>H\). Such a prime dividing \(xz\) divides \(x\) or \(z\), therefore it cannot divide at least one of \(xy-1\) and \(yz-1\). A second inert prime is required. Each pair product is then \(>H\), and the prime factor in \(xz\) ensures a large endpoint.

The elementary reason this lower bound is nonvacuous is the deliberately inserted positive hit in the same progression. It is not a random-prime estimate.
