# Optional appendix: the odd rounded-down boundary

16 December 2026. This unrefereed extension uses the definitions and proof of the quarter-index note. No novelty or full-conjecture claim.

**Result.** In the quarter-index theorem replace the hypothesis on each nonempty list by
\[
 \ell\ge\lfloor[G:H]/4\rfloor=\lfloor m/2\rfloor .
\]
The same equivalence holds if the following two additional obstructions are included. As before directions are understood up to sign.

4. \(Q=C_{2m}\), m odd and at least 9, with generator g. The list consists of \((m-5)/2\) terms of direction \(2g\) and two of direction \(3g\).
5. \(Q=C_6\times C_3\). Two terms each of directions a and b, both of order six, whose projections to the elementary abelian group \(Q/Q[2]\cong C_3^2\) are linearly independent. Here \(Q[2]\) denotes the subgroup killed by two.

The prime example at shift 43 in the main note realizes pattern 4. The previous three-pattern criterion alone fails on rounding down, exactly as shown there. This appendix does not claim pattern 5 is realized by primes.

## Proof

The only new case is \(m=2r+1,\ \ell=r\). Take the stabilizer quotient of a failure as in the main proof. Assume L is nonempty. The bound \(|U|\ge2\ell+1=m\) still forces L to generate Q: otherwise U would fill a subgroup of order m, contradicting its trivial stabilizer.

Suppose there is no short cyclic certificate. The greedy argument from the main proof remains valid: every order starting with one term and continuing by increments of at least two can be completed by such increments. A stall would imply the short cyclic certificate. The baseline size \(2r\) of the ordinary subset sums is now just one below the maximum m. Hence no such partial order can use an increment greater than three or use two increments greater than two.

### At most two directions

Any three distinct directions a,b,c must satisfy a signed relation \(\pm a\pm b\pm c=0\). Indeed, the partial set \(\{0,a,b,a+b\}\) would otherwise have empty intersection with its translate by c, giving increment four. Its intersection has size at most one as in the main note, since no terms have order two. Adjust signs so \(c=a+b\).

There cannot be a fourth direction: comparing with a,b, it would have to be \(a-b\) up to sign. Comparing that direction with a,c forces \(a-b=\pm(2a+b)\), hence \(a=-2b\) since \(3a\ne0\). Comparing with b,c forces \(a-b=\pm(a+2b)\), hence \(b=-2a\) since \(3b\ne0\). These imply \(3a=0\), impossible.

Suppose three directions occur and \(r\ge4\). Choose a repeated one as a, orienting the others to keep \(c=a+b\). The first three terms give seven ordinary sums, translating to the centered set
\[
 \{0,\pm a,\pm b,\pm c\}.
\]
Adding another a can increase size by at most two. But this set consists of three a-runs \((-a,0,a),(b,c),(-c,-b)\). With no adjacency between different runs the increment would be three (a has order at least six by repetition and trivial partial stabilizer). A cross-run adjacency says that one of b,c is \(\pm 2a\), or that one of \(2b,2c,b+c\) is \(\pm a\). The last possibility \(b+c=\pm a\) forces \(2b=0\) or \(2c=0\). In all other cases, using \(c=a+b\) and distinct directions, the directions are \(g,2g,3g\) for some g. They generate, so g generates Q. Their signed sums fill the interval from \(-W\) to W in this coordinate, W the total absolute weight: one 1, 2 and 3 already fill \([-6,6]\), and every further term extends this interval without a gap. Missing the involution forces \(W<m\), a short cyclic certificate.

If \(r=3\), \(Q=C_{14}\). Among three generating directions choose a generator as a (the only odd nongenerator has order two). Normalize \(a=1,c=b+1\). Up to replacing b by \(-b-1\), the possibilities are \(b=2,3,4,5\). For 2 there is total weight 6; for 4 multiplying all coordinates by 3 gives weights \(3,2,1\). For 3 or 5 a pair of the terms adds to 7. Thus three directions cannot give the desired failure. When \(r<3\) this case does not arise.

### Two directions

One direction alone would be a short cyclic certificate. Let the two directions be a,b of multiplicities \(k\ge l\ge1,\ k+l=r\), choosing signs freely. As before \(\operatorname{ord}(a)\ge2k+2\). If \(b=ta\) with \(|t|\le k+1\), adjoining the translates of \(I=\{0,a,\ldots,ka\}\) gives an interval, hence a short cyclic certificate. Thus I and \(I+b\) are disjoint.

If \(l=1\), then \(k=r-1\), \(\operatorname{ord}(a)\ge m-1\), so the order is m or \(2m\) since \(m\ge5\). The first case is impossible by the square condition as in the main proof. In the second, take \(b=ta,\ 1\le t\le m\). A miss requires \(m-t>k\), hence \(t\le r+1\). But \(k+t\le2r=m-1\), a short cyclic certificate.

If \(l\ge2,\ k\ge3\), take the partial order a,b, then the other \(k-1\) copies of a. Every addition after the first grew by two. The next b grows by at most three, so
\[
 |I\cap(I+2b)|\ge k-2>0,\qquad 2b=ta,\quad |t|\le3 .
\]
The first inequality follows from disjointness of \(I+b\) and \(I+2b\), and the second from the interval length bound. The case \(t=0\) contradicts order. For \(|t|=1\), b generates with weights 1 and 2 of total \(l+2k<m\). For \(|t|=2\), one of \(b\pm a\) is a nonzero involution and hence equals \(\tau\): a group of order twice an odd number has a unique involution. This would be a hit.

Thus take \(2b=3a\) after adjusting sign. With \(g=b-a\) one gets \(a=2g,\ b=3g\), generating Q. The square condition makes l even. If \(l\ge4\) we reach \(\tau=mg\) using \(l-1\) copies of b and \((m-3(l-1))/2=k-l/2+2\) copies of a, an integer between 0 and k. Hence \(l=2\), pattern 4.

The remaining \(k=l=2\) gives \(m=9\). The group of order 18 is cyclic or \(C_6\times C_3\). In the noncyclic case both orders must be six and generation gives the independence in pattern 5. In the cyclic case, if one direction is a generator, normalize it to 1. The other absolute coefficient cannot be at most 3 (short), nor 6 or 9 (order). For coefficients 4,5,7,8 a signed combination of at most two of each reaches 9. Thus neither direction is a generator. Their orders must be 6 and 9 since they generate together. Choose a generator making the order-nine direction 2 (one of the two lifts of its half is odd and coprime to 3). The order-six direction is then \(\pm3\), giving pattern 4.

### Sufficiency

In pattern 4 a signed sum reaching \(m\bmod 2m\) must be odd, so exactly one direction-3 term contributes. The largest possible absolute value is \(2(m-5)/2+3=m-2\). In pattern 5 reaching the involution would require both signed coefficients divisible by three, by projection to \(C_3^2\). They are between \(-2\) and 2, so both vanish. Thus both patterns really are obstructions.

The separate stress script extends the local finite checks to the rounded boundary. With 39 small groups it checks 5,296 short cyclic cases, 44 even-boundary cases and 41 odd-boundary cases. These checks do not replace the proof.
