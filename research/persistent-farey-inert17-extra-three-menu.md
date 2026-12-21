# A second exact three-formula menu in the inert-17 sieve

16 December 2026. **Positive extension of one residual progression only.** For \(M=4\,084\,080,\ r=2\,681\,449\), every \(N=MT+r,\ T\ge0\), has a distinct positive split and the minimum number of fixed rational-function triples covering the whole progression is exactly **three**. This removes a further one of the 29 progressions left unresolved in the initial inert-17 menu statement. The other 28 are not settled here. No general Erdős–Straus claim.

For \(T\equiv j\bmod3\) use the standard K1 or K2 divisor gate with \(K=(N+s)/4\), \(t=d(K/B)^e\):

| \(j\) | gate | \(s\) | \(B\) | \(d\) | \(e\) |
|---:|:---|---:|---:|---:|---:|
|0|K2|63|34|68|0|
|1|K1|63|34|17|2|
|2|K2|1287|476|272|0|

These are the same three shift rows as at \(r=231001\), but the inputs are genuinely different progressions. The companion checker separately verifies that for each lift \(N=r+jM+3M J\) the divisor \(B\) divides both coefficients of K, \(s\) divides the slope of \(K/B\), and \(d\mid B^2\). Thus the K1 congruence \(4t=-1\bmod s\) or K2 congruence \(t=-K\bmod s\) holds on every point of its lift. Also \(\gcd(K,s)=1\) throughout; \(N>s\) and the familiar K1/K2 identities give distinct positive denominators. This supplies a fixed triple of rational functions of T per row.

The verified inert-17 support theorem gives maximum single-formula density \(1/2\) in this progression. Moreover only one parity admits any integral-polynomial formula: both the primary and the independent unswapped checker verify that fact. If two formulas covered the progression (or all sufficiently large inputs), each would have to attain density \(1/2\), so the support lemma makes each concentrated on a parity admitting a polynomial formula. They would both be on the same parity, leaving the other untouched up to finite exceptions. Thus two cannot suffice and three do. A separate computation for prime density is not needed: the same support argument applies there and each parity of the reduced progression has prime density \(1/2\).
