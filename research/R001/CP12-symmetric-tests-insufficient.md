# An octagon that passes every mirror-symmetric test but is not universal

All motions in this note are Euclidean isometries, including reflections. The input sets have diameter at most one. Nothing here determines the unrestricted minimum area.

## The family and its symmetric universality

Write \(e(u)=(\cos u,\sin u)\). For \(0<b<a<\pi/2\), let \(P(a,b)\) be the intersection of the eight halfplanes \(z\cdot e(t)\le 1/2\) at
\[
 t=0,\ \pi,\ a,\ -a,\ \pi+a,\ \pi-a,\ b,\ \pi-b .
\]
It is invariant under reflection in the vertical axis. Each facet is tangent to the centered disk of radius \(1/2\). Joining the center to the tangent points gives the area formula
\[
 |P(a,b)|=\tfrac12\{\tan(b/2)+\tan((a-b)/2)+\tan(a/2)+\cot a\}.
\]

**Theorem 1.** Every \(P(a,b)\) covers every mirror-symmetric planar input of diameter at most one.

**Proof.** By the planar constant-width completion theorem, place the symmetric input in a width-one body \(L\). If its reflection is \(S\), then \((L+SL)/2\) is a symmetric width-one body containing the input (translate the origin to the symmetry axis first). Here width adds under Minkowski addition. Orient the symmetry axis vertically. By symmetry and constant width its support function \(h\) satisfies \(h(\pi-t)=h(t)\) and \(h(-t)=1-h(t)\). In particular the supports at \(0,\pi\) are \(1/2\). A vertical translation achieves \(h(a)=1/2\), and hence all six opposite supports are \(1/2\). The two extra supports at \(b,\pi-b\) are equal. If their common value exceeds \(1/2\), a half-turn replaces it by its complement to one. All eight inequalities now hold. ∎

Within this family, for fixed \(a\), convexity of tangent gives the minimum area at \(b=a/2\). There its value is \(\tan(a/4)+1/(2\sin a)\); differentiating gives the unique minimum at \(4c^3-2c^2-1=0,\ c=\cos(a/2)\in(1/\sqrt2,1)\), of area about \(0.84304601\). This is only a restricted symmetric-test cover, not an unrestricted upper bound.

## A fully specified chiral counterexample

Fix \(b=2\arctan(5/17)\) and \(a=2b\), giving
\[
 e(b)=(132,85)/157,\quad e(a)=(10199,22440)/24649,\qquad
 |P|=37849/44880=0.8433377896\ldots .
\]
Although this area is below the reported unrestricted upper bounds, the octagon is **not** a universal cover. Let
\[
 f(t)=\cos3t+\cos5t+\sin5t,\qquad h(t)=\tfrac12+f(t)/100.
\]
Then \(h+h''\ge 1/2-(8+24\sqrt2)/100>0\) and \(h(t)+h(t+\pi)=1\). These establish that \(h\) is the support of a smooth strictly convex width-one body \(K\): the curve \(h e+h'Je\) has velocity \((h+h'')Je\) and all its tangent lines support it (integrate the signed projection of the velocity on a fixed normal over a full turn). Its width is its support sum, and its diameter is its largest width.

**Theorem 2.** No isometry places \(K\) in \(P\). Moreover, keep the six base halfplanes fixed, and relax the two remaining supports by independent nonnegative amounts \(d_1,d_2\). To contain a congruent copy of \(K\) one must have \(\max(d_1,d_2)>1/250\).

**Proof.** At orientation \(\theta\) write \(f_j=f(\theta+jb)\). Width one and the three pairs of saturated opposite base supports force the horizontal translation to equal \(-f_0/100\) and the vertical translation to equal \(-(f_2-f_{-2})/(200\sin a)\). Their consistency condition and the remaining unscaled residuals are
\[
 g=f_2+f_{-2}-2\cos(a)f_0=0,\quad
 q_\pm=f_{\pm1}-\cos(b)f_0\mp{\sin b\over2\sin a}(f_2-f_{-2}).
\]
The two required residuals at the actual facet normals are \(q_+/100\) and \(-q_-/100\). On **every** zero of \(g\), the two numbers \(q_+,q_-\) have the same strict sign and each has absolute value greater than \(2/5\). This last finite polynomial assertion is proved by the interval certificate below. Thus at least one facet needs relaxation \(>(2/5)/100=1/250\). For reflected inputs compose with the vertical reflection of the base, which just exchanges \(d_1,d_2\), so the conclusion also holds for improper motions. ∎

For a single slant moved outward by \(d=1/250\), the area gain is
\(\Delta=(5/17)d-(132/85)d^2\): the original facet length is \(\tan(b/2)=5/17\), and the clipped cross-section at offset \(s\) has length \(5/17-2s\cot b\), still positive on \([0,d]\). The two cuts affect disjoint corners of the hexagon. Monotonicity then gives strict lower bounds \(37849/44880+\Delta=0.84448941319073\ldots\) for any such repaired polygon, or \(37849/44880+2\Delta=0.84564103672014\ldots\) for symmetric repairs. These constraints do not apply if the base changes or other cuts are introduced.

### Reproducing the certificate

Run the adjacent file **verify_chiral_octagon.py** with Python 3. No external packages, numerical trigonometry, downloaded certificates, or floating point are used. Since \(f(t+\pi)=-f(t)\), products and absolute-value tests need only \(p=\tan(\theta/2)\in[-1,1]\). Put \(H_j=157^{10}(1+p^2)^5 f(\theta+jb)\). Writing \(e^{i\theta}=(1+ip)^2/(1+p^2)\) expresses each \(H_j\) as an integer polynomial of degree at most ten. Set
\[
 G=24649(H_2+H_{-2})-20398H_0,\quad
 U=82896H_1-69696H_0-24649(H_2-H_{-2}),\quad
 V=82896H_{-1}-69696H_0+24649(H_2-H_{-2}).
\]
For \(D=82896\cdot157^{10}(1+p^2)^5>0\), \(U/D=q_+\), \(V/D=q_-\), and \(G=0\) iff \(g=0\). Starting at \([-1,1]\), accept a closed interval if rational interval Horner evaluation certifies \(G\ne0\), or both \(5U-2D,5V-2D>0\), or both \(5U+2D,5V+2D<0\); otherwise bisect including the midpoint in both children. The exact run terminates at depth 10 with 31 leaves: 26 certify the first case, 5 the second, and none the third. Positive denominators preserve signs and this subdivision omits no values. This proves the claimed strict margins, including at the endpoints.

### Background

The [December 2026 bounds tracker](https://teorth.github.io/optimizationproblems/constants/13b.html) distinguishes the reported unrestricted upper and lower bounds from their independent verification status. For constant-width completion and the regular-hexagon placement see [Gu, sections 1.1–1.2](https://github.com/FireflySentinel/optimization-constants-llm-experiment/blob/c9a9682a9bdf9cbc73a839953d35ef35eee84a81/lebesgue-universal-cover/PROOF.md). This family and checker use neither the numerical parameters nor the area calculations of that proof. No priority claim is made.

## Coordinator replay

Executed the exact verifier separately: PASS, 31 leaves, depth 10, counts [26,5,0]. The claim is restricted to this octagon and its specified repairs.
