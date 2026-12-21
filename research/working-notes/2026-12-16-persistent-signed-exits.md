> Working research. Individual sections may be unrefereed, conditional, or superseded; see ../../PROGRESS.md for the verified results and gaps. No priority claim.

# Signed degeneracies and elementary rescue (candidate, Dec16 02:54 IST)
Companion to the positive-only mixed-target statement. Here take one FIXED finite list of distinct nonzero signed reduced slopes vᵢ/wᵢ, wᵢ>0, H=max(|vᵢ|,wᵢ), and genuine normalized markers from splits of p, so gcd(a,t)=1 in II and gcd(a,b)=1 in I. Consequently gcd(a,b)=1 in II and gcd(b,u)=1 in I as well. Consider W|∏(pwᵢ−vᵢ), now permitting negative slopes.

An elementary negative rescue is one of the following tests, with auxiliary variables positive. All give actual splits by direct use of the marker formulas.
* II-L: r,w≤2H; a=r,b=w, some W=4mrw−1 divides pw+r.
* II-A: 4ma²≤2H, some b>0 with W=4mab−1 dividing p+4ma². Indeed 4mab≡1 implies pb+a≡0.
* II-B: 4mb²≤2H, some a>0 with W=4mab−1 dividing 4mb²p+1. Multiply by a as above.
* I-F: f≤2H, W=4da|(p+f), f|4da²+1.
* I-G: g≤2H, W=4da|(pg+1), g|4da²+1. Then f=(4da²+1)/g satisfies W|p+f.

On the progression of the positive theorem with Y sufficiently large depending on the list, the relative upper density of primes having such a signed mixed marker but NO elementary rescue is O_list(Y^{−.01}). This statement alone does not show rare simultaneous elementary failures exist. In fact II-L at r=w=1 already covers relative density one. It identifies precisely why the positive proof cannot yield a negative-slope obstruction, and reduces the surviving singular terms to elementary splits in one direction, sometimes after swapping denominators.

Proof: in the compressed-marker argument for T<W≤2T, the three II products can vanish only if w a=r b, w=4m r b², or r=4m w a², with v=−r. Coprimality gives (a,b)=(r,w), r=1, or w=1 respectively, precisely II-L,II-B,II-A. In I either of the two products P(f),P*(g) vanishes only for I-F or I-G. The apportionment inequality for signed v still holds since w² f+v² g+2vw>0 by fg>1. The progression bound uses Q(v,w) with absolute heights.

For W>X^1.01 in II, when the resultant at fixed m,t,j vanishes one has (jw−r)²=4mwr t². Thus w=1, r|j². With s=j²/r, r+s=2j+4mt² and
      (p+r)(p+s)=4m j t² W.
If −s also occurs in the list, then 4mt²≤2H, so II-A holds in the reversed orientation (a,t)↔(t,a). Otherwise p+s divides the nonzero integer 4m j t²∏(s wᵢ+vᵢ), since W|∏(pwᵢ−vᵢ); thus p itself has only X^{o(1)} choices for fixed m,t,j and chosen vanishing root.

For W>X^1.01 in I the product P*(g) cannot vanish without I-G. If v b+u w=0 in the large d case then b=w,u=r by coprimality. We have G=(4db²+1)/g≪X^.99/u. Since 4d|P*(g) and gG≡1 mod4d, we have 4d|P(G). Either G≤H via vanishing, yielding I-F with (a,b) interchanged, or choosing G gives d up to X^{o(1)} choices and then p=4dub−G. In the remaining case d,u small, vanishing of the resultant gives 4du²w²−G r w+r²=0, hence w=1, r|4du², G=r+s with s=4du²/r. Now
      (p+r)(p+s)=u G W.
If −s is also present then G≤2H, again I-F after interchange. Otherwise p+s divides the nonzero integer uG∏(s wᵢ+vᵢ), giving X^{o(1)} choices. The counts from the positive proof persist. These arguments do not require product factors to be coprime.
