# Fixing the ordinary minimum while prescribing the mixed minimum
16 December 2026. Candidate proof for independent review. This is a companion to the reverse-gap note and uses a new estimate on Type II letters at a prime cube and fifth power. It is not a universal solution to the Erdős–Straus conjecture and makes no priority claim.

## Result and scope

For every sufficiently large prime r≡21 mod 32, and **every** prime s>3r with s≡2 mod 3, there exist infinitely many primes p≡1 mod 840 such that
  q_min(p)=3r,     k_min(p)=4s.                                     (1)
The lower bounds exclude nonprimitive data too, while both minima are attained primitively. As in the reverse-gap note one can optionally require that no prime 3 mod 4 divide p+1, by the separate half-dimensional lower sieve. In particular there is no finite bound on the first mixed marker depending only on the first ordinary marker. Together with the reverse-gap result, neither minimum would bound the other. These statements concern the two specified searches, not a lack of solutions.

Here ordinary data are q=4maD−1 with b=(pD+a)/q integral and positive. They give denominators (mab,pmDa,pmDb); primitiveness is gcd(a,b)=1. Mixed data are k=4mD, fQ=4mD²+1, A=(p+f)/k integral, B=(pQ+1)/k=QA−D. They give denominators (mAB,mDA,pmDB); primitiveness is gcd(D,B)=1. All parameters are positive integers, with no order restrictions. The ordinary sign is (p/q)=−1 as a Jacobi symbol, the mixed sign is (m/p)=−1 as a Legendre symbol, by the elementary reciprocity calculation in the pointwise-gap note.

The key higher-power issue is this: a mixed marker below the desired value produces a Type II letter at r^b with odd b, but that letter may be prescribed only modulo r^e for e as small as (b+1)/2, **not** modulo the full r^b. The usual global pointwise upper bound alone does not save enough at b=3,5. Sections 1–3 handle these two exponents. Section 4 applies the estimate and includes the full lift count.

## 1. The letter bound and the two reciprocal coordinates

For n≥1 call −u/v mod n a Type II letter if
  n=4muv−g,      g c=u+v,      gcd(n,muvc)=1,                        (2)
with positive u,v,m,g,c. These give an actual Type II decomposition with denominators (muv,n m c u,n m c v). The number of distinct letters is at most the number of ordered solutions of Type II (or at most a constant times that count if using a different order convention), since the ratio of the last two denominators divided by n determines u/v.

**Uniform estimate.** For d=1 or 2, put R=r^(2d+1), r a large prime. For **any** nonzero residue a mod r, the number of data (2) at n=R with u/v≡a mod r is
  ≪ r^(d−1/2000).                                                     (3)
The estimate in fact counts all parameter choices, not merely letters. All constants are independent of r and the residue.

Swap u,v if needed so u≤v, considering a and its inverse separately. Define
  T=4m c u−1,    W=4m c v−1.
Then
  T v=R c+u,    T≡a mod r,    T W=4m c² R+1,
  T g=R+4m u²,      R<T g≤3R.                                       (4)
Indeed g≤u+v≤2uv gives R≥2muv. Thus T,W are units modulo R. For fixed g the equation R+g=4muv gives O_ε(r^ε) choices by the divisor bound, as g≤R. For fixed T the same holds from T+1=4m c u and T v=R c+u, since T≤3R. Set η=1/1000. The cases g≤r^(d−η) or T≤r^(d+1−η) cost O_ε(r^(d−η+ε)), using the one prescribed residue for T. For the remaining data
  r^(d+1−η)<T<3r^(d+1+η),       T=a+rt,      1≤a<r.
All t are in the integer interval I cut out by ½ r^(d−η)≤t≤4r^(d+η). Importantly,
  (g−R/T) (W/R−1/(TR)) = (1+1/T)²,                                (5)
and both factors are positive. This follows by multiplying the last two identities for TW and Tg, or directly from (Tg−R)(TW−1)=R(T+1)².

Let F(t)=R/T=r^(2d)/(t+a/r), and let P(t) modulo 1 be the least nonnegative inverse of T mod R, divided by R. For any inverse b of a modulo R the polynomial
  P(t) ≡ (1/R) ∑_{j=0}^{2d} (−r)^j b^(j+1) t^j mod 1               (6)
is exact by finite geometric expansion, since r^(2d+1)=R. Its leading coefficient is b^(2d+1)/r; the denominator in lowest terms is the prime r. We use the pair of fractional parts ({F(t)},{P(t)}). In (5) the fractional part of W/R is {P(t)}, not i.i.d. random data. The following estimate is the required uniform input and is proved here.

## 2. Quantitative joint distribution, elementary proof

Write e(x)=exp(2πix). For integers k,l with 1≤max(|k|,|l|)≤r^(1/100), and for I as above,
  |∑_{t∈I} e(kF(t)+lP(t))| ≪ r^(d−1/20).                           (7)
The modulus and the range of t here matter. We give details so the use of residue lifts is explicit.

Two elementary estimates suffice.
* If a smooth real phase has second derivative of one sign and magnitude between λ and Cλ on an interval, with λ small and C fixed, its length-N integer sum is O_C(N√λ+λ^(−1/2)) (enlarging N by a fixed constant is harmless). Indeed the successive phase differences are monotone with consecutive gaps between λ and Cλ. Those within √λ of an integer cost O_C((1+Nλ)/√λ) terms. The others fall into O_C(1+Nλ) blocks between integers. On each block telescope the successive exponentials with weight 1/(e(phase difference)−1). This has supremum and total variation O(1/√λ) on the intervening range, proving the bound.
* For an integer interval of length N with complex entries z_t of modulus ≤1, zero off the interval, and 1≤H≤N, Cauchy applied to the average of H translates yields
    |∑z_t|² ≪ N²/H + (N/H)∑_{h=1}^{H} |∑_t z_{t+h} overline{z_t}|.
  The same inequality uses N as an upper bound for the length, by zero extension.

For d=1 and k≠0, split I into O(log r) dyadic pieces and let H=⌊r^(2/3)⌋, N=⌈5r^(1+η)⌉. In each h-difference the polynomial P contributes only a linear phase. The second derivative of the difference of kF has magnitude comparable within a fixed factor on one dyadic overlap to h|k|r²/t⁴, since F'''=−6r²/(t+a/r)⁴. In particular the magnitude ranges between constant multiples of h r^(−2−4η) and h r^(−2+4η+1/100). Apply the two displayed estimates. The squared sum on a piece is
  ≪ N²/H + N² r^(−1+2η+1/200) H^(1/2) + N r^(1+2η) H^(−1/2)
  ≪ r^1.68.
Summing the square roots over pieces proves (7) with room. If d=1 and k=0, lP is quadratic with leading coefficient of denominator r since 0<|l|<r. Opening the square and using geometric sums in the nonzero shifts gives
  |∑e(lP)|² ≪ N + (1+N/r)(N+r log r).
Here the linear frequencies at shift h run through each residue once per r shifts. This suffices.

For d=2 and l=0, k≠0, the second derivative of kF has magnitude comparable to |k|r⁴/t³ on dyadic pieces. Its size is between constant multiples of r^(−2−3η) and r^(−2+3η+1/100). The second derivative estimate immediately gives (7).

For d=2 and l≠0, cut I into intervals of length H=⌊r^(1/2)⌋ and at most one shorter remainder. On each, replace kF by its cubic Taylor polynomial: the uniform phase error is
  ≪ r^(1/100) r⁴ r^(−5(2−η)) H⁴ ≪ r^(−3).
The remaining phase is a quartic with leading coefficient of reduced denominator r, irrespective of its three lower nonconstant coefficients. For clarity, three differences (expand the square and apply Cauchy to the previous shifts at each subsequent squaring) bound the eighth power of its length-H sum by
  ≪ H⁴ ∑_{|h₁|,|h₂|,|h₃|<H}
          min(H, ||24L h₁ h₂ h₃/r||^(−1)),
where L is an integer coprime to r, || || is distance to the nearest integer, and a zero frequency contributes H. Indeed the third difference is linear with the indicated coefficient, on an interval. Tuples with a zero shift contribute O(H³) to the inner sum. For nonzero products of magnitude ≤H³ each integer has O_ε(r^ε) representations by the divisor bound, and summing by residue modulo r gives O_ε(r^ε(1+H³/r)(H+r log r)). Thus a full block costs O_ε(H^(7/8) r^ε) after taking the eighth root and absorbing logarithms. There are O(r^(2+η)/H) blocks, giving exponent 2+η−1/16+ε<2−1/20 for small ε. The total Taylor error and last short block are harmless. This proves (7) uniformly.

## 3. From the distribution estimate to the letter bound

Take M=⌊r^(1/100)⌋. On each square of the regular M by M grid of the two-dimensional unit torus the number of t∈I with ({F},{P}) in it is
  ≪ |I|/M² + r^(d−1/20).                                           (8)
To see this, center a Fejér kernel M^(−1)|∑_{j=0}^{M−1}e(jx)|² on each coordinate of the square. Its Fourier coefficients have modulus ≤1, and the kernel is ≫M for distance ≤1/(2M) from the center by the elementary sine formula. Multiply both kernels and use (7) for the nonconstant terms after dividing by M².

Write B=M^(1/3), and denote the positive factors of (5) by x and y. If x or y is at most 1/B, either ||F||≤1/B or ||P||≤1/B+1/(TR), so these cases occupy O(M²/B+M) grid squares. Otherwise both x,y are at most 4B by (5). There are integers j,h of size O(B) with
  x=j−{F},        y=h+{P}−1/(TR),        j≥1.
Hence
  {P}=1/(j−{F})−h+O(B/T).
The error is ≪1/M. For fixed j,h this monotone graph restricted to the unit square and its O(1/M) vertical thickening occupy O(M) squares, even at a steep endpoint: the total number of row changes plus column changes is O(M). Thus all candidates occupy O(M²/B+M+B² M)=O(M^(5/3)) squares. Multiplying (8) gives
  ≪ r^(d+η) M^(−1/3) + M^(5/3) r^(d−1/20)
admissible t. Since 1/300−η>1/1000 and 1/20−1/60>1/1000, the earlier small-g and small-T ranges dominate, up to the harmless O_ε(r^ε) multiplicity bounds. Taking ε sufficiently small proves (3). No unproved cancellation or equidistribution assumption remains in this argument.

## 4. Base prime, all lifts and the prescribed minima

Take a sufficiently large prime r≡21 mod32. First, **−8 is not a Type II letter modulo r**. If (2) gives u≡8v mod r exactly with u=8v, then g|9 since g|9v and gcd(g,v)=1, so r≡−1,−3 or −9 mod32, none equal to 21. If u−8v≥r, then r≥2muv gives a contradiction. Otherwise write 8v−u=j r>0. Since r≥2muv we get m u j<4. Substitution yields
  2g=m u²+(m u j−2)r.
For m u j=1 this is negative. For m u j=2, the possibilities (m,u,j)=(1,1,2),(1,2,1),(2,1,1) give respectively nonintegral g, even g, or v=(r+1)/8 nonintegral. But g is odd as r is odd. For m u j=3, g>r/2 while g≤u+v=(9u+jr)/8≤(27+3r)/8<r/2 for r>27. This proves the base exclusion.

Choose any prime s>3r with s≡2 mod3 and let E be the greatest integer with r^E<s. Consider uniformly the lifts p₀ of −8 mod r to residues mod r^E. For each odd b between 1 and 2E−1 exclude the lifts whose projection mod r^((b+1)/2) is the reduction of any Type II letter at R=r^b. Only letters reducing to −8 mod r matter. The case b=1 is absent. For b=3,5, setting d=(b−1)/2, each individual bad letter costs at most r^(−d), while (3) counts O(r^(d−1/2000)) such letters, giving a total O(r^(−1/2000)). For odd b≥7 use Elsholtz–Tao, https://arxiv.org/pdf/1107.1010 , Proposition 1.7 and the Type II parameterization in §2: for every n the total f_II(n) is O(n^(2/5+1/100)), with an absolute constant for this fixed exponent. The remaining union has measure at most
  ≪ ∑_{b≥7 odd} r^(41b/100−(b−1)/2)
     = r^(−13/100)/(1−r^(−18/100)).
This tends to zero and is uniform in E. Hence for every E there is an allowed p₀, once r is sufficiently large. The argument only uses a finite uniform choice for each requested s. It does not require independence across b.

Let M₀ be 4·lcm(1,…,s−1) with all factors of r removed. Impose the reduced CRT conditions
  p≡1 mod M₀,      p≡p₀ mod r^E,      p≡−3 mod s.                  (9)
They give infinitely many primes p by Dirichlet; take p>s. In particular p≡1 mod840. At r the character is (p/r)=(−8/r)=−1 since r≡5 mod8. Every other prime below s is a square mod p by reciprocity and (9), including 2.

The choice m=(3r+1)/32, a=8, D=1 gives ordinary q=3r, since 3r|p+8. Its b=(p+8)/(3r) is odd, so it is primitive. A smaller q must contain r to an odd power by the ordinary sign. But neither r nor 2r is 3 mod4. Hence no smaller ordinary marker exists. The mixed choice m=s,D=1,f=3,Q=(4s+1)/3 is valid and primitive since 4s|p+3.

Suppose now that a mixed marker k=4mD<4s were possible. By the mixed sign, ν_r(m) is odd and positive, where ν_r denotes the exponent of r. Put
  e=ν_r(mD),    j=ν_r(D),    h=mD/r^e,    c=D/r^j,   b=e+j.
Then 1≤e≤E, c|h, b is odd, e≥(b+1)/2 and b≤2E−1. Since h<s and r∤h, we have 4h|M₀. The congruences f≡−p and Q≡−p⁻¹ mod k imply f≡Q≡−1 mod 4h. Write
  f=4h u−1,       Q=4h v−1,       u,v≥1.
From fQ=4mD²+1 it follows that
  4h u v−u−v = r^b c.
As c|h this gives (2) with n=r^b, m there equal to h/c, and g=(u+v)/c. These are genuinely eligible Type II data: h,c are units at r and f≡8 mod r, Q≡8⁻¹ mod r imply u,v are units too for r>3. Finally f v=u+r^b c, so
  p≡−f≡−u/v mod r^e,
in particular modulo r^((b+1)/2). This contradicts the choice of p₀. It proves (1). This is why simply checking letters at the first power, or assuming the full r^b congruence when r|D, would not suffice.

The optional sifted-prime condition follows because the class (9) has gcd(p+1,M₀ r^E s)=2. The CRT and Dirichlet result (1) itself uses no half-dimensional lower sieve. The size at which r is guaranteed to work for all s is not evaluated.

## Dependency audit

Equation (3) is the extra estimate over the published global count. The two lowest nontrivial exponents cannot be treated by substituting that global count alone: the resulting powers would be r^(1/5+o(1)) and r^o(1), not o(1). The delicate checks in (3) are that the Hensel leading coefficient is a unit times 1/r even after multiplication by a nonzero small Fourier index; that the kF term at d=1 has nonvanishing third derivative even when the other frequency cancels some lower derivatives; and that the two integer translates in (5) have only O(B²) choices after removing thin strips. All exponents and intervals are specified above. At the application stage, b can be larger than e, and reduction of a letter before counting it is essential. This proof is offered for independent scrutiny, not as a verified publication.
