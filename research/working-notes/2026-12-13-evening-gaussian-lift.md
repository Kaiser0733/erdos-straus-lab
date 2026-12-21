> Working proof notes, with scope and exceptions stated per section. No priority claim.

# 13 December evening, lane B: Gaussian lift and recurrence of every ordinary scale-three failure

This is a proof candidate, not a report or a novelty claim. The formulas for general scales are classical (for example [Dahan, Theorem 3.3](https://arxiv.org/html/2608.24035v2#S3.SS2); [Elsholtz–Tao](https://arxiv.org/abs/1107.1010) supply the strict Type II terminology). The construction below concerns one quartic family. No claim of infinitely many primes, of coverage of every input, or of failure of *all* Egyptian fraction formulas is made.

## 1. Results

Write y = 105u² − 17u + 7, N = 16y² + 105, F = 12N + 1 = 192y² + 1261, for arbitrary positive integer u. At scale f the equation N = 4fab − a − b gives denominators (fab, fNa, fNb). Call scale 3 an **ordinary failure** if no positive a,b exist even before imposing gcd(3ab,N) = 1. This is stronger than failure of the strict test.

**Propagation theorem.** Given any one ordinary scale-three failure u₀ and any prescribed positive modulus m, there are infinitely many distinct larger ordinary failures u ≡ u₀ mod m, in fact at least c log X of them below X for large enough X, with c > 0 depending on the seed and m. One may retain whichever of the two norm obstructions (Gaussian or Eisenstein) was present at the seed, chosen one at a time when both hold. If some scale f works at u₀ with a fixed a, it may be made to work using that same a along the lift, retaining strictness when present. Any finite set of such existing success witnesses may be retained simultaneously.

**Uniform complementary application.** In *each* of the eight hard y classes 16, 19, 26, 44, 61, 79, 86, 89 mod 105 there are infinitely many u ≡ 903 mod 2291, u ≢ 47 mod 59, where the first working scale is exactly 5. All have 29 | F, which rules out the primitive Eisenstein obstruction from the afternoon scale-five construction. The same small prescription works for all eight here:

    a = 4,     b = (N+4)/79,     (x₁,x₂,x₃) = (20b, 20N, 5Nb).

More precisely, on these congruence classes scale 5 always works, while scales 1, 2, 4 never do. Scale 3 fails ordinarily **if and only if** F is a primitive sum of two squares. This norm condition is achieved infinitely often in every one of the eight classes. The hard part is the infinite intersection with the Gaussian obstruction, not the scale-five congruence by itself.

## 2. Exact split and the conic mechanism

The factorization (4fa−1)(4fb−1)=4fN+1 makes scale 3 equivalent to existence of a positive divisor ≡ 11 mod 12 of F. The cofactor is automatically 11 mod 12. Its prime factors are units mod 12. No such divisor exists iff no prime is 11 and not both 5 and 7 occur: either **all prime factors are 1 mod 4**, or **all are 1 mod 3**. The forward direction uses 5·7 ≡ 11 mod 12. The converse holds by closure of each subgroup.

Equivalently, F is primitively represented by A²+B², or by A²+3B², respectively. Here primitive means gcd(A,B)=1. For completeness, for each prime p ≡ 1 mod 4 take a root of −1 modulo p, and for p ≡ 1 mod 3 a root of −3 (the latter follows from a nontrivial cube root r of unity via 2r+1). The first root exists by Euler's criterion; the second uses the cyclic group of nonzero residues. For h=1 or 3, if t² ≡ −h mod p, pigeonhole the values a+tb mod p for 0≤a,b≤⌊√p⌋. A difference gives 0<a²+hb²<(1+h)p divisible by p. For h=1 this equals p. For h=3, 2p is impossible mod 4; if it equals 3p then 3 | a and p=b²+3(a/3)². Multiply the resulting a+b√(−h), taking the *same* orientation at each occurrence of a given prime. The product is primitive: for any prime p involved choose the root t for which its own factor evaluates nonzero (not both evaluations can vanish). All factors of norm different from p also evaluate nonzero at t, so the product cannot have both coordinates divisible by p. Conversely, primitivity forces −h to be a square modulo each prime of F; 2,3 cannot divide F. This proves the exact dichotomy.

**Pell lemma.** Suppose Q(u)=Au²+Bu+C is integral with A positive and nonsquare, V₀²=Q(u₀), V₀>0, and X₀=2Au₀+B>0. For any T≥1 there are infinitely many (u,V) ≡ (u₀,V₀) mod T with V²=Q(u), u increasing. Indeed use X=2Au+B, Y=2V, so X²−A Y²=B²−4AC. Multiply X₀+2V₀√A by successive powers of a positive norm-one unit λ>1 with integer coordinates and λ≡1 modulo 2AT coefficientwise. A unit comes from Pell's theorem, and some power works by invertibility in a finite ring. Positivity makes both coordinates increase. Congruence allows division back by 2A and 2. Since u grows at most geometrically, the sequence gives ≫ log X elements up to X. No practical bound on the first return distance is claimed. For an elementary unit-existence proof see 2026-12-13-afternoon-scale-five.md.

## 3. The Gaussian obstruction: tangent followed by Pell

Directly writing F as a sum of two polynomial squares over the rationals cannot work: its leading coefficient 3·840² is not a sum of two rational squares. The way around this is **one rational point on the quartic** and a tangent that leaves a conic.

The point v=31/138, w=2337588/19044 satisfies w²=F(v). Indeed 105·31²−17·31·138+7·138²=161487 and 2337588²=192·161487²+1261·138⁴. It was found by a bounded rational search, but only that identity is needed. Put

    L(u) = w + k(u−v),       k = F′(v)/(2w).

Direct rational comparisons give 400<k<401 and 32<w−kv<33. Take any positive seed u₀ with F(u₀)=a₀²+b₀² primitive, choosing 0<a₀≤b₀. The coordinates are nonzero since F>1 and the pair is primitive. Set

    c = (a₀−L(u₀))/(u₀−v)²,
    P(u) = L(u)+c(u−v)²,
    q(u) = [F(u)−P(u)²]/(u−v)².

The numerator and derivative vanish at v. Thus q is polynomial of degree at most 2. It has the rational point (u₀,b₀/(u₀−v)). The following two inequalities ensure the Pell mechanism is genuinely available for **every** positive Gaussian seed.

* Leading coefficient: y≥95, so a₀≤√(F/2)<10y at the seed. Hence a₀−L(u₀)<1050u₀²−570u₀+70 and L(u₀)−a₀<434u₀. Both upper bounds are less than 1400(u₀−1/4)² for u₀≥1, by expansion. Since v<1/4, |c|<1400<840√3. Thus q has positive leading coefficient 3·840²−c². It is not a rational square: otherwise 3 would be a sum of two rational squares, impossible by clearing denominators and infinite descent mod 3.
* Correct branch: with t=u₀−v and values of F,L taken at u₀,

      t³ q′(u₀) = t F′ − 2F − 2a₀² + 2a₀(2L−kt) > t F′ − 3F > 0.

  The first inequality uses 2L−kt=2w+kt>0 and 2a₀²≤F. The second uses t F′−3F=192y(2t y′−3y)−3783, where 2t y′−3y=105u₀²+(17−420v)u₀+34v−21 is increasing for u₀≥1 and exceeds 14 already at 1.

Choose a positive integer H to clear coefficients of H P, H² q and the number H b₀/(u₀−v). The Pell lemma applies to Q=H²q, V₀=H b₀/(u₀−v). The resulting norm coordinates are

    A(u)=P(u),             B(u,V)=(138u−31)V/(138H).

They satisfy F=A²+B². To retain integer coordinates and primitivity, let R be the absolute nonzero resultant of the integer polynomials F and H P. Use T=138H·R·m in the lemma. Then the coordinates are integral and congruent to (a₀,b₀) modulo R. A common prime would divide F and H P at u, hence divide their resultant and so divide both seed coordinates, impossible. This handles denominator primes as well.

Why R≠0: F is irreducible over the rationals. Write x=210u−17 and s=x²+2651=420y. At a root of F one has s²=−1261·105²/12, so s has degree 2 over the rationals. The norm of s−2651 in this quadratic field is 32745379/4, nonsquare since the numerator is 3 mod 4. Hence x²=s−2651 gives a further quadratic extension, proving irreducibility. The polynomial H P is nonzero since P(v)=w, and has degree at most 2.

## 4. The Eisenstein obstruction and witness transfer

For the other branch write F=z²+3b² primitive with z>0, b<0. Let R₀=8y(u₀), M=R₀−b>0. Since F≡5 mod 8, z is odd and b≡2 mod 4, so M≡2 mod 4. Set

    V² = 48M y(u) + 1261 − 3M²,        V₀ = z.

This is exactly F=V²+3(8y−M)². The quadratic leading coefficient 5040M has 2-adic exponent 5, hence is positive nonsquare. Its derivative 48M(210u−17) is positive. Apply the lemma with T=m(1261+3M²). A common prime of V and 8y−M must divide 1261+3M² and is excluded by seed congruence. This recovers the earlier construction from **any** Eisenstein seed. It is not necessary to run both lifts simultaneously.

For any already known success N₀=4fab₀−a−b₀ let d=4fa−1. Enlarge m by a factor dfa. Then b=(N+a)/d is always integral and positive. If gcd(fab₀,N₀)=1, then gcd(fa,N)=1 still holds; a common prime of b and N would divide a. Thus strictness persists. This proves the propagation theorem, including simultaneous transfer of finitely many positive witnesses by multiplying these moduli. It does **not** transfer failure of every other possible scale unless separately proved.

## 5. Eight new infinite complementary subfamilies

In the following table the rows are (y mod 105, u₀, a₀, b₀), where a₀,b₀ are Gaussian norm coordinates, **not** the a,b of the scale-five solution.

```
16  310188  13394714910462  139345323404173
19  2385834  4184992206371162  7146513782895363
26  734023  77258698647923  780080784441858
44  1641259  316033706868077  3906407156378478
61  653838  382434596902438  490519615015677
79  4207179  15589006125892398  20498334600640237
86  1833703  1961237408886627  4481793190195018
89  60469  1502856045322  5103221643747
```

The rows all satisfy u₀≡903 mod 2291, i.e. 4 mod 29 and 34 mod 79. Thus 29 | F, excluding a primitive z²+3b² representation because 29≡2 mod 3. Also 79 | N+4, giving the displayed uniform scale-five strict solution: gcd(20,N)=1 on these hard classes and gcd(b,N) divides 4. The Gaussian lemma with m divisible by 105·59·2291 retains the conditions, including u≢47 mod 59.

For the other failures:

* 4N+1=(8y−105)²+(420u−34)². A prime 3 mod 4 dividing it would divide both bases and therefore 5723=59·97 by eliminating y from (210u−17)²+2651=420y. Only 59 is 3 mod 4; this would force u≡47 mod 59.
* 8N+1=29²+2(8y)². The discriminant of y is 17 mod 29, a nonsquare. Hence 29∤y. Each prime divisor has −2 as a square and is 1 or 3 mod 8. No divisor can be 7 mod 8.
* 16N+1=(16y)²+41². A prime 3 mod 4 cannot divide both bases, hence none divides this sum.
* A primitive Gaussian F forces every prime factor to be 1 mod 4, excluding any divisor 11 mod 12. Conversely 29 | F forces any failure into the Gaussian branch by the exact split.

Thus f=5 is minimal in this template throughout the Gaussian subsequences. These eight seeds are not asserted prime. Their Gaussian representations were found by filtering a few CRT-compatible u for likely factorizations and multiplying binary norm representations. No factorization heuristic enters the proof: just verify the two squares, gcd and congruences in each row.

**Separate prime anchor.** The morning seed u₀=178, y=3323801, N=176762449401721 prime also satisfies F=3943438²+45886803² primitive and 29 | F. Its scale-five witness uses a=4857, b=1819685702, d=97139. The tangent coefficient c=4788257975488404/39081100623037 and q's leading coefficient has numerator 3210129864722105411011296473031984 over 39081100623037². Both the factor 29 and this second witness persist along the corresponding lift if m contains 29·105·59·5·4857·97139. The prime anchor was checked by exact trial division in the morning note; independently verified here via a recursive full n−1 order certificate, witness 17. Neither this nor an infinite lifted sequence implies infinitely many primes.

## 6. Verification and falsification ledger

* Polynomial two-square splitting over Q fails at the leading coefficient. Replacing one of the two polynomials with a variable rational conic coordinate is the necessary change in this construction. The tangent point is nonintegral, so simply substituting integer u into rational formulas without matching residues would be invalid.
* A Pell point alone need not grow along the positive branch. The derivative calculation explicitly removes that otherwise real gap. A primitive seed alone would not guarantee later primitivity: the resultant congruence is needed.
* The 29 obstruction disproves the idea that the afternoon primitive z²+3b² lift already covers these examples. At u=178 the exact prime factors of F are 13, 29, 5626390962389 (classes 1, 5, 5 modulo 12). Checking both the complementary norm and divisor obstruction gives agreement. This seed's f=5 divisor 97139 is composite, so a prime-only divisor search could miss it.
* The construction proves recurrence from any one ordinary failure, not from a strict-only failure. A strict-only failure can have a divisor 11 mod 12 but every admissible divisor spoiled by a common factor with N. No inference about that case follows here.
* The eight uniform rows plus the separate prime anchor passed all 14 exact BigInt checks each, as well as rational tangent point and slope/intercept checks. The validator takes no candidate factorization as input. Reproduction below. No numerical second term of any enormous Pell sequence was required or certified.

```js
function verify(rows){
  const abs=x=>x<0n?-x:x,gcd=(x,y)=>y===0n?abs(x):gcd(y,x%y);
  const c=31n,h=138n,W=2337588n,H=h*h,K=105n*c*c-17n*c*h+7n*H;
  if (192n*K*K+1261n*H*H!==W*W) throw Error("tangent");
  const J=192n*K*(210n*c-17n*h),L=h*W,I=W*W-J*c,E=H*W;
  if (!(400n*L<J && J<401n*L && 32n*E<I && I<33n*E))throw Error('slope/intercept');
  let results=[];
  for(let [r,s,As,Bs] of rows){
    let u=BigInt(s),A=BigInt(As),B=BigInt(Bs),y=105n*u*u-17n*u+7n,N=16n*y*y+105n,F=12n*N+1n;
    const a=u===178n?4857n:4n,d=20n*a-1n,b=(N+a)/d,[x,v,z]=[5n*a*b,5n*N*a,5n*N*b];
    const t=h*u-c,lead=A*E-J*h*u-I,den=W*t*t,q=840n**2n*3n*den**2n-lead**2n;
    const D=384n*y*(210n*u-17n)*t-3n*h*F;
    const ok=[
      y%105n===BigInt(r), N%840n===1n, u%59n!==47n,
      u===178n||u%2291n===903n, F%29n===0n,A*A+B*B===F,A>0n&&A<B,gcd(A,B)===1n,
      q>0n,D>0n,N===20n*a*b-a-b,gcd(x,N)===1n,x<v&&v<z,
      4n*x*v*z===N*(x*v+v*z+z*x)];
    if(!ok.every(Boolean))throw Error(s+' '+JSON.stringify(ok));
    const g=gcd(lead,den);
    results.push([u.toString(),ok.length,[String(lead/g),String(den/g)],String(q/(g*g))]);
  }
  return results;
}
const rows = [[16,"310188","13394714910462","139345323404173"],[19,"2385834","4184992206371162","7146513782895363"],[26,"734023","77258698647923","780080784441858"],[44,"1641259","316033706868077","3906407156378478"],[61,"653838","382434596902438","490519615015677"],[79,"4207179","15589006125892398","20498334600640237"],[86,"1833703","1961237408886627","4481793190195018"],[89,"60469","1502856045322","5103221643747"],[26,"178","3943438","45886803"]];
console.log(verify(rows));
```

## 7. Further algebraic obstruction, no extra numerical search

For a future simultaneous scale obstruction, merely matching two shifted norm conics cannot work. With R=8y, 4fN+1=fR²+420f+1. The ansatz 4fN+1=z_f²+f(R−M)² gives z_f²=2fM R+420f+1−fM². If this affine expression in R and the analogous one at g>f with shift L are proportional, their roots coincide. That forces

    (M−L)(ML+420+1/g) = L(1/f−1/g).

For positive integer shifts the right-hand side is strictly between 0 and L, while the left-hand side, if positive, is larger than L. This excludes the direct proportional-conic approach for f=3 and f=5, not other simultaneous constructions or rational shifts.
