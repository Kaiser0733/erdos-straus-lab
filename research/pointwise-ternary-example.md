# A fully reproducible 1,481-digit prime at the ternary gate

Put
\[
 W=40^{306},\qquad s=406506692,\quad D=1-W+sW^2,\quad
 p=1+20W^2\big(s(W+1)-1\big)=20(W+1)D-19 .
\]
This is a 1,481-digit prime. It is \(1\bmod840\) and \(1\) modulo every prime below 19, but \(2\bmod19\), a nonsquare. Use \(c=19,\ B=40,\ u=306=2\cdot153,\ a=2,\ q=17\). The smaller \(q=17\) is admissible since \(q\equiv-1\bmod18,\ (q,6)=1,\ 9q=153\). The printed theorem's \(q=2c-3\) is a uniform choice, not a necessity.

Write \(Z=40^2\), \(H_0=X+1,\ H_1=X^2-X+1,\ H_2=X^6-X^3+1\), and \(F_i=H_i(Z^{17})/H_i(Z)\). Their product divides \(K=(p+19)/4=5(W+1)D\). Their residues modulo 19 are \(5,6,7\), respectively. The signed ratio \(F_1/F_2\equiv6/7=9\equiv-1/p\bmod19\) works. No single block or inverse of a single block has residue \(-1\) or \(-1/p\), and none of the whole \(Z^d+1,\ d\mid153\), is \(-1\bmod19\). This does **not** rule out simpler unrelated splits.

Let \(d=KF_1/F_2\). The exact triple is
\[
 \left(K,\ \frac{pK+p^2d}{19},\ \frac{pK+K^2/d}{19}\right).
\]
The companion standard-library Python script constructs these integers in full, tests cross multiplication and pairwise distinctness, and proves primality by the following short order certificate. Set \(F=20W^2=2^{1838}5^{613}\mid p-1\); \(F^2>p\). For \((r,b)=(2,19),(5,2)\), it verifies \(b^{p-1}\equiv1\bmod p\) and \(\gcd(b^{(p-1)/r}-1,p)=1\). Hence for any prime \(\ell\mid p\), the order of the corresponding \(b\bmod\ell\) contains the entire \(r\)-part of \(p-1\). Thus \(F\mid\ell-1\), impossible for \(\ell\le\sqrt p\). This is an elementary Pocklington-type certificate, not a probable-prime claim.

Exact run output (normal Python, not optimized mode):

    Prime: 1481 digits, first inert odd prime 19; all arithmetic and order checks pass.
    Block residues: [5, 6, 7] signed coefficients: [0, 1, -1]
    Additional exact triple checks: 12 residue-only checks: 912

The 12 additional exact checks are not primality claims. The 912 checks verify labels and centered exponents modulo the chosen prime only. This numerical illustration is not asserted to satisfy all the extra progression constraints used for the asymptotic formula obstruction.
