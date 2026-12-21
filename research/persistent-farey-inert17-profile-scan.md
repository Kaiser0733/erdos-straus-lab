# Exact finite search for the pure at-17 profiles w=5,7

16 December 2026. No full ESA or all-level local obstruction. This tests the *auxiliary* normalized integer certificates in the local-duality classification for N=17^K, not the original set of inert-at-17 inputs. A negative result on the tested levels cannot exclude a witness at a higher odd level. Likewise, a local-duality certificate would give a compatible progression where the other local coordinates are 1; it would not cover all integers with residue 5 or 7 at 17.

For both exact r-adic targets w=5 and w=7, **neither certificate type exists at any odd level K≤13**. The standard-library replay uses a complete direct census of K=1,3 on small positive-control target sets as an implementation cross-check, and then a faster exact scan.

## Type I compression

Put Q=17^K, and order u≤v, testing both target orientations. The conditions are

    4Duv=Qe+1, u+v=es, gcd(u,v)=gcd(Q,Dsuv)=1.

Write A=4Du, f=As−Q. The two identities give

    f v = Q u+s,     f e = A u+1.

Thus f>0. Also e≥1 ⇒ s≤u+v≤2v, so As≤2Q+2 and Du≤(Q+1)/2. Modulo Q the first of the displayed relations yields v≡1/(4Du). Therefore the two orientation restrictions w≡−u/v or w≡−v/u are respectively equivalent to

    4D u² ≡ −w or −1/w mod Q.

Every eligible pair Du≤M₁=(Q+1)/2 has either u≤sqrt(M₁) or D≤sqrt(M₁). For the smaller u solve the one linear congruence for D in the allowed interval. For the smaller D compute the two modular roots of u² modulo Q by elementary nonsingular Hensel lifting at 17 and check their upper bound. The implementation groups roots by Legendre sign and reuses them by a fixed square multiplier; this is only an efficiency step.

No large factoring is needed. With H=A u+1, all valid f,e satisfy fe=H, f≡−Q mod A and e≡−1/Q mod A. Since sqrt(H)<A, whichever of f or e is at most sqrt(H) is the unique least positive residue in its class. Try these two candidates, then recover s=(Q+f)/A and v=(Qu+s)/f, and check every original identity and unit condition.

## Type II compression

Put R=17^((K+1)/2), order b≤c, and test both orientations. Here

    4Dbc=Q+e, b+c=es, gcd(b,c)=gcd(Q,Dbc)=1.

Set L=Dbc. Because e≤b+c≤bc+1≤L+1, one has L≤(Q+1)/3. Thus b≤sqrt((Q+1)/3). For each such b, the target orientation directly fixes c in one class modulo R (−b/w or −w b), and c≤(Q+1)/(3b). For every candidate b,c, the only possible D is floor(Q/(4bc))+1: the condition e≤b+c<4bc puts D in an interval shorter than one, immediately after Q/(4bc). Recheck e|b+c and all gcd conditions.

## Exact original-target logs

| Odd K | Type I pairs surviving hyperbola/congruence | Type II pairs tested | Certificates for 5 or 7 |
|---:|---:|---:|---:|
| 1 | 2 | 2 | 0 |
| 3 | 13 | 69 | 0 |
| 5 | 27 | 2,168 | 0 |
| 7 | 32 | 54,282 | 0 |
| 9 | 28 | 1,220,025 | 0 |
| 11 | 65 | 25,787,444 | 0 |
| 13 | 72 | 524,206,034 | 0 |

Run the exact accompanying script with asserts enabled. It defaults through K=11 (quick replay); pass `13` as an explicit level for the larger run. The full-scale work is a finite certificate scan, not a mathematical extrapolation; the positive-endpoint note likewise rules out only one fixed rational family hitting these targets at unbounded levels, not a single isolated certificate.
