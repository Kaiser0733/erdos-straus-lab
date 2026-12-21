# Independent small-period cover for \(N=1+2^u3^v\)

December 16, 2026. **Candidate proof, not refereed. No priority claim.** This is a separate reconstruction from the pointwise lane, not a claim that one finite search proves the conjecture generally. The standard-library verifier and a solver are in the accompanying smooth23-code note.

**Theorem.** For every pair of positive integers \(u,v\), the number \(N=1+2^u3^v\) has an identity \(4/N=1/X+1/Y+1/Z\) with three **distinct positive integers**. The two boundary axes also work if \(u,v\ge0,\ u+v>0\). The argument requires no primality assumption. It **does not** imply infinitely many primes of this form.

**Main idea.** A few infinite patterns are easier to handle before reducing exponents modulo periods. Pull out the factor \(T+1\) when the product is a cube, use a cubic identity for one residue pair modulo 12, and use two Sophie Germain factorizations for a handful of surviving fourth powers. The other decisions are finite congruences. We first reduce at period 1,680; only 30 residue pairs have to be lifted to 5,040, and only two to 65,520.

## 1. Positive split rules

**Scaling.** A solution at a divisor r of N gives one at N by multiplying all its denominators by \(N/r\).

**Direct rule.** For \(s\equiv3\bmod4,\ k=(s+1)/4\), find \(w\mid k^2\) with \(4Nw+1\equiv0\bmod s\). Let
\[
 g=\gcd(k,w),\qquad a=k/g,\quad c=w/g,\quad d=g/c,\quad b=(Nc+a)/s.
\]
Here \(c\mid g\) since \(w\mid k^2\), so \(d\) is integral, \(k=acd\) and \(w=c^2d\). Also \(4cd(Nc+a)=4Nw+s+1\) and \(4cd\) is a unit modulo s, so b is integral. The triple
\[
 (abd,\ Nacd,\ Nbcd)
\]
works since \(4abcd=Nc+a+b\).

**K and J rules.** Take \(N\equiv1\bmod4\) and \(s\equiv3\bmod4\), with \(\gcd(s,N)=1\) in the modular sieve. Use one of the rows
\[
\begin{array}{c|c|c|c|c|c}
\text{row}&A & \text{test on }w\mid A^2 & X & C & D\\\hline
 I &(N+s)/4&4w\equiv-1\bmod s&A&NA&N^2w\\
 K &(N+s)/4&w\equiv-A\bmod s&A&NA&Nw\\
 J &(Ns+1)/4&w\equiv-A\bmod s&NA&A&w .
\end{array}
\]
The triple is
\[
 \left(X,\frac{C+D}{s},\frac{C+C^2/D}{s}\right).
\]
Indeed \(4/N-1/X=s/C\), and \(D\mid C^2\). Both numerators are divisible by s by direct reduction: in I use \(N\equiv4A\) and w a unit, and in K and J use \(w\equiv-A\) with A a unit. The I row itself needs no coprimality hypothesis on N. The reciprocal identity follows by multiplying \((sY-C)(sZ-C)=C^2\).

**Making repeated terms distinct.** For \(N\ge25\), even a positive split \((x,a,a)\) suffices. If a is odd, replace the repeated entries by \((a+1)/2,\ a(a+1)/2\). If \(a=2h\), replace them by \(h+1,\ h(h+1)\). These sum reciprocally to \(2/a\) and are distinct since \(a>N/2\). The remaining x cannot equal either replacement: in the odd case this would force \(N=2a(a+1)/(2a+1)\) or \(2a(a+1)/(a+2)\), impossible since \(2a+1\) is coprime to \(a(a+1)\) and \(a+2\) would have to divide 4, respectively. In the even case \(N=4h(h+1)/(2h+1)\) or \(4h(h+1)/(h+2)\), the former impossible by coprimality and the latter forcing \(h+2\mid8\), hence \(N\le21\).

## 2. Boundary strips and elementary congruences

These checks are **before** the finite cover.

* \(u=0,\ v\ge1\): \(N=2h\ge4\), take \((h,h+1,h(h+1))\).
* \(v=0,\ u\ge1\): if u is odd, scale \((1,4,12)\) from 3. If u is even, take \(a=(N+1)/3\) and \((a,N,aN)\).
* \(u=1,\ v\ge1\): let \(a=(N+1)/4,\ b=Na\). Take \((a,b+1,b(b+1))\).
* \(u=2,\ v\ge1\): \(N\equiv5\bmod8\). Use the direct rule with \(s=(N+1)/2,\ w=(s+1)/4\); here \(a=c=1,\ b=2\), so the entries are distinct even at the smallest value.

Now \(u\ge3,\ v\ge1\), hence \(N\ge25,\ N\equiv1\bmod24\).

* If \(5\mid N\), scale \((2,4,20)\) from 5. For \(N\equiv2,3\bmod5\) take \(s=15,\ w=8,2\) respectively in the direct rule, using also \(N\equiv1\bmod3\). The only remaining possibility is \(N\equiv4\bmod5\), equivalently \(u-v\equiv3\bmod4\) because \(3\equiv2^{-1}\bmod5\).
* If \(7\mid N\), scale \((2,15,210)\) from 7. For \(N\equiv3,5,6\bmod7\) use \(s=7,\ w=4,1,2\) respectively. Since \(2\equiv3^2\bmod7\) and 3 generates the nonzero residues, the remaining cases have \(2u+v\equiv0,1\bmod6\).
* If \(3\mid u,v\), let \(T=2^{u/3}3^{v/3}\). Then \(T+1\mid N\), \(T+1\equiv1\bmod3\), and \((u-v)/3\equiv1\bmod4\) gives \(T+1\equiv3\bmod5\). Apply the direct rule \(s=15,w=2\) at \(T+1\), then scale. Its denominators are distinct since \(a=2,\ c=1,\ d=2\), and \(b=(T+3)/15\) is odd and smaller than \(T+1\).

**Cubic exception.** If \((u,v)\equiv(0,1)\bmod12\), put
\[
 H=2^{u/12}3^{(v-1)/12},\quad T=H^4,\quad N=3T^3+1.
\]
H is even and coprime to 35; thus \(T\equiv0\bmod8,\ T\equiv1\bmod5,\ T\bmod7\in\{1,2,4\}\). With \(A=T+3,\ B=T^2-3T+9\), take
\[
(f,e)=\begin{cases}
(21A,B/7)&T\equiv1,2\bmod7,\\
(7B,3A/7)&T\equiv4\bmod7.
\end{cases}
\]
Both are integral since \(B\equiv(T-1)(T-2)\bmod7\). In either row \(f\equiv-1\bmod40\) by the congruences at 8 and 5, and \(fe=3AB=N+80\). Put
\[
 c=(f+1)/40,\qquad b=ce-2.
\]
Then \(40b=N+e\) and \(b+2=ce\), giving the direct identity
\[
 (10b,\ 10cN,\ 5bcN).
\]
Indeed \(40bc=cN+b+2\); and \(2<b<N\) since \(N\ge12289,\ 1\le e\le N+80\). Thus the entries are strictly increasing.

## 3. What each period certifies

For a period P divisible by 12 let \(M=24\prod_{r\ge5}r^{e_r}\), where r is prime and \(e_r\) is largest with \(r^{e_r}\le15000\) and \(2^P\equiv3^P\equiv1\bmod r^{e_r}\). The empty choice has exponent zero. For each residue pair \((i,j)\in[0,P-1]^2\) under consideration compute
\[
 n\equiv1+2^{i+P}3^{j+P}\pmod M .
\]
This is the actual residue of every \(N=1+2^u3^v\) in the pair with \(u\ge3,v\ge1\): the extra P in both exponents is harmless at the odd prime powers other than 3 and ensures the known residue 1 at 24, even for a residue i or j equal to zero. In particular **no high-valuation assumptions on u or v are being made**.

* If \(\gcd(n,M)>1\), a prime dividing that gcd divides N. The verifier constructs a split for every prime \(r\ge5\) occurring in M by trial over \(r/4<a<r\) and divisors \(d\mid(ra)^2\), using the two-term factorization of §1 with \(s=4a-r,\ C=ra\). These are finite checked witnesses, not an appeal to the conjecture; scale one of them.
* Otherwise use every divisor \(s\equiv3\bmod4\) of M up to the displayed bound in the direct test, replacing N by n. Every direct success lifts identically.
* For each remaining class and each such s use the K and J rules. Write \(A_n=(n+s)/4\) or \((ns+1)/4\) respectively, \(F=\gcd(A_n,M/4)\), and omit the test if \(F=1\). For every \(d\mid F^2,\ j=0,1,2\), test
\[
 w=d(A_n/F)^j\bmod s .
\]
This is a test **on a residue**. At an actual N use \(w=d(A/F)^j\) with A computed from N, not n. Indeed \(A\equiv A_n\bmod M/4\), so \(F\mid A\) and \(w\mid A^2\). Also \(s\mid M/4,\ \gcd(F,s)=1\) since \(A_n\) is a unit at s. Thus \(A/F\equiv A_n/F\bmod s\) and the same test succeeds. This use of divisors of the moving cofactor is important.

Begin with the surviving conditions of §2 modulo 1,680. To go from a period P to hP, replace each surviving pair \((i,j)\) by **all** \((i+aP,j+bP)\) for \(0\le a,b<h\). This does not assume independence or any distribution of exponents.

## 4. Fourth-power exits at period 5,040

Take \(N=A T^4+1\) where \(T=2^{\lfloor u/4\rfloor}3^{\lfloor v/4\rfloor}\). For the two cases below T is even: \(u\ge3\) and its residue modulo 4 imply \(u\ge4\) or \(5\), respectively. Put
\[
 R=T^2/2-T+1,\qquad S=T^2/2+T+1,\qquad s=4A-1 .
\]
These are positive integers and \((N+s)/4=A R S\) by Sophie Germain's identity. The I branch works as follows:

* If \((u,v)\equiv(0,1)\bmod4\), then \(A=3,\ s=11\). For \(T\equiv1\bmod11\) take \(w=S\); for \(T\equiv-1\bmod11\) take \(w=R\). In both cases \(w\equiv8\bmod11\).
* If \((u,v)\equiv(1,2)\bmod4\), then \(A=18,\ s=71\). For \(T\equiv50\bmod71\) take \(w=3R\). Here \(R\equiv65\bmod71\), so \(w\equiv53\bmod71\).

All these w divide \(A R S\) and satisfy \(4w+1\equiv0\bmod s\). The residues of T are constant on the corresponding exponent classes since \(5040/4=1260\) is a multiple of both 10 and 70. The program checks those period conditions explicitly. There is no fourth-power assumption on the other classes.

## 5. Exact cover counts and replay

The columns are: pairs entering a period, still present after removing small prime factors, still present after the direct rule, and still present after the K/J rules.

| Period | Bound on s | Enter | After factors | After direct | After K/J |
|---:|---:|---:|---:|---:|---:|
| 1,680 | 10,000 | 176,400 | 113,616 | 1,366 | 30 |
| 5,040 | 50,000 | 270 | 246 | 42 | 12 |
| 65,520 | 5,000 | 338 | 312 | 84 | 0 |

Between the last two lines, §4 removes ten of the twelve classes. The exact two remaining pairs modulo 5,040 are \((725,4682)\) and \((3245,4682)\); each has \(13^2\) lifts. The last line exhausts them. Thus the computation is a finite cover proof for arbitrary exponents, not a search up to a numerical limit for N.

Run the standard-library program in the accompanying smooth23-code note without the optimization flag. Its function solve(u,v) constructs an actual triple. As separate sanity checks all 3,720 nonzero pairs in \([0,60]^2\), the 12 period-5,040 representatives entering the quartic step, and the 338 final lifts were each evaluated as full integers and checked for strict positivity, distinctness and exact reciprocal equality by cross multiplication. The finite cover, rather than these sample substitutions, is the argument for infinitely many inputs.
