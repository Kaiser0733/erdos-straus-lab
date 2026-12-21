# A real upper bound and the narrow cusp for the last all-quadratic T row

16 December 2026. This is a purely real lemma for the surface in **adaptive-T-four-frontier.md**, not a stand-alone exclusion. Use the same definitions \(P,\alpha,\beta,\eta,x_i,r_i,s_i,H_i,d,u,c\) as that note. The following bounds require no p-adic assumptions.

## Statement and variables

Suppose \(d>0,\ u\ne0,\ c>0,\ H_1>0>H_2\). Write
\[
 |u|=2a/L,\qquad d=2b/L,\qquad c=4C/L^2
\]
with \(a,b,C,L>0\). Assume the two quadratics \(B_i(T)=T^2-r_iT+s_i\) are positive everywhere, and use
\[
 \alpha=\frac{B_1}{-15dc H_2},\qquad
 \beta=\frac{B_2}{15dc H_1}.
\]
The estimates are
\[
 \boxed{\min(\alpha(1),\beta(1))<\frac45\frac{L^4}{a^2b^2}}          \tag{1}
\]
and, if \(|1-C/a^2|<0.09\),
\[
 \boxed{\min(\alpha(1),\beta(1))<\frac1{25}
    \left(1-\frac C{a^2}\right)^2\frac{L^4}{a^2b^2}.}               \tag{2}
\]
It is important not to reflect T without tracking the evaluation at 1; the following proof handles **both signs of u**.

Put
\[
 z=a/\sqrt C,\qquad y=b/\sqrt C,\qquad p=1/\sqrt c,\qquad
 h=z(z^2+y^2-6)/4,\quad \xi_i=(z\pm y)/2.
\]
For \(u>0\), these are \(h=\eta/\sqrt c,\ \xi_i=x_i/\sqrt c\); for \(u<0\) first interchange the factors and reflect the linear coordinate, thereby negating \(r_i,\eta,x_i,H_i\) and exchanging the two signs. After this change \(z>0\), the normalized quantities
\[
 R_i=\xi_i+h,\quad S_i=1+h\xi_i,\quad
 F_i=\xi_i^2+h^2-2,\quad \mathcal H_i=R_i F_i
\]
satisfy \(\mathcal H_1>0>\mathcal H_2\). The evaluation factor in \(B_i(1)/c\) is now \(B_i^*=p^2-\epsilon pR_i+S_i\), where \(\epsilon=1\) for the original positive u and \(-1\) otherwise. In either case, for each i and the other index j,
\[
 \min(\alpha(1),\beta(1))
 \le\frac{B_j^*}{15 c^2 y\,|\mathcal H_i|}
 =\frac{L^4 B_j^*}{240 C^2 y\,|\mathcal H_i|}.                     \tag{3}
\]

## Basic inequalities

The individual root equation, the discriminant condition and the common surface give, respectively,
\[
 R_i^2=(\xi_i^2-1)^2+p^4/15,\qquad |\xi_i-h|<2,\qquad
 (z^2-1)\big((z^2+y^2-4)^2-4y^2\big)>0 .
\]
In particular \(z\ne1,\ y<4\), and
\[
 |\xi_i^2-1|< |R_i|<2|\xi_i|+2.
\]
Thus \(|\xi_i|<3,\ |R_i|<8,\ p^2<\sqrt{15}|R_i|,\ p<6\). Also
\[
 |S_i|=|1-\xi_i^2+\xi_i R_i|\le(1+|\xi_i|)|R_i|,\qquad
 |F_i|=|R_i(h-\xi_i)+2(\xi_i^2-1)|<4|R_i|.
\]
We will use \(F_1-F_2=zy>0\). If \(z>1\), then \(R_1,R_2\) have the same sign because
\(R_i=z(z^2+y^2-4)/4\pm y/2\) and \(|z^2+y^2-4| >2y\). Both must be positive: two negative signs would require \(F_1<0<F_2\), impossible. Thus \(z^2+(y-1)^2>5\) and \(F_1>0>F_2\). Also \(h<2+\xi_2\) gives \(z(z^2-8)<8\), so \(z<4\). For \(0<z<1\) the signs are \(R_1>0>R_2\), hence both \(F_i>0\). In that case \(\min|R_i|\le y/2<2,\ p<3,\ |\xi_i|<2.5\).

## Uniform bound (1)

We always have \(B_j^*<14|R_j|\). For \(z<1\) the improved estimates above give \(B_j^*<10.5|R_j|\). In (3) the coefficient relative to \(L^4/(a^2b^2)\) is at most \(z^2 y B_j^*/(240|\mathcal H_i|)\).

1. If \(0<z<1\), choose i with \(|F_i|\ge zy/2\). Then \(|R_i| >zy/8\), so \(|R_j|\le|R_i|+y<(1+8/z)|R_i|\). The coefficient is at most \(21(z+8)/240<0.8\).
2. If \(1<z<5/4\), then \(y>1+\sqrt{5-z^2}>2.8\), and \(h>z\sqrt{5-z^2}/2\ge1\). Hence \(-F_2<1<zy/2\), so \(F_1>zy/2\). Take \(i=1\). Since \(0<R_2<R_1\), the coefficient is at most \(28z/240<0.8\).
3. If \(5/4\le z<4\), use \(R_2/R_1>(z-1)/(z+1)\), immediate from \(z^2+y^2-4>2y\). Then
   \[
    \max_i|\mathcal H_i|\ \ge\ zy\frac{R_1 R_2}{R_1+R_2},
   \]
   since \(F_1+|F_2|=zy\). At this maximizing i the coefficient is at most
   \[
      \frac{14z}{240}\frac{R_1+R_2}{R_2}<
      \frac{28z^2}{240(z-1)}<0.8 .
   \]
   The last rational function has its maximum on \([5/4,4]\) at one of the endpoints (its sole interior critical point is a minimum).

## Narrow cusp (2)

Assume \(|1-1/z^2|<0.09\), so \(0.95<z<1.05\). Set \(E=\sqrt{5-z^2}\).

* If \(z>1\), then \(y>E+1,\ h>0,\ R_2>0,\ F_2<0\). Concavity, using the tangent at \(-1\) to \(\sqrt{2-x^2}\), gives
  \[
   R_2<\sqrt{2-\xi_2^2}+\xi_2
        \le2(1+\xi_2)<z+1-E
        =(z-1)\left(1+\frac{z+1}{E+2}\right)<1.6(z-1).
  \]
  In particular \(\xi_2>-1\), so \(y<z+2\).
* If \(z<1\), then \(E-1<y<E+1,\ R_2<0,\ F_2>0\). If \(h\le0\), then \(|h|\le zE/2\le1\) and \(|\xi_2|\le(\sqrt{6-z^2}-z)/2<0.7\), contradicting \(F_2>0\). Thus \(h>0\), and \(h<-\xi_2\) forces \(-\xi_2>1\) since \(\xi_2^2+h^2>2\). Put \(r=-\xi_2-1\). Then
  \[
   0<r<\frac{E-1-z}{2}<0.8(1-z)<0.04.
  \]
  Therefore
  \[
   |R_2|<1+r-\sqrt{2-(1+r)^2}<2.2r<1.8(1-z).
  \]
  The middle inequality follows by squaring \(1-1.2r<\sqrt{2-(1+r)^2}\) on this interval. In particular \(y>z+2\).

In both cases \(2.9<y<3.2,\ |R_2|<2|z-1|<0.1,\ R_1>2.8\) and \(F_1\ge zy-4|R_2| >2.35\). Thus \(\mathcal H_1>6\). To improve the numerator in (3), use the identity \(J_2+1/15=\eta H_2\) in the frontier note, after normalization:
\[
 R_2^4-3R_2^2 S_2+S_2^2+p^4/15=h\mathcal H_2<0 .
\]
Consequently \(S_2/R_2^2<(3+\sqrt 5)/2\) and \(p^4<(75/4)R_2^4\), by minimizing \(1-3x+x^2\) over real x. This gives
\[
               B_2^*\le p^2+p|R_2|+S_2<10 R_2^2.
\]
Using \(i=1\) in (3), and \(|z-1|=|1-1/z^2|z^2/(z+1)\), the coefficient relative to \((1-C/a^2)^2 L^4/(a^2 b^2)\) is less than
\[
        \frac{1.05^2\cdot3.2\cdot10\cdot4\cdot1.05^4}
             {240\cdot6\cdot1.95^2}<0.04 .
\]
This proves (2). The cusp is singular: no claim is made that a real interval around \(z=1\) is empty. The point is the additional **quadratic smallness** in (2), needed in combination with arithmetic lower bounds.
