# Finite poses from a continuum of test bodies

**Scope.** Write \(D=B(0,1/2)\), \(L=\pi/3\), \(u_t=(\cos t,\sin t)\) and \(v_t=(-\sin t,\cos t)\). A universal cover here is a compact convex planar set containing an isometric copy of every diameter-one set, with reflections allowed. Set \(H=\{x:|x\cdot u_{jL}|\le1/2,\ 0\le j<3\}\).

**Result.** If the universal cover \(K\) is contained in a congruent copy of \(H\), then
\[
 |K|>4201/5000=0.8402.
\]
Without any exact-containment hypothesis: if all three widths of \(K\) in some regularly spaced triple are at most \(1+10^{-12}\), then \(|K|>0.84\). Neither bound is asserted for arbitrary universal covers. In particular there is no proof here that a minimizer has three exact widths, equiangular or otherwise. Gibbs, [arXiv:1401.8217, Sec. 3](https://arxiv.org/abs/1401.8217), previously investigated prescribed hexagons and reported substantially higher numerical bounds for the regular subclass; no novelty or numerical-record claim is made for \(0.8402\). The point of this construction is an explicit analytic finite-pose mechanism aided by a small, reproducible verifier.

### 1. Unrestricted obstruction to four narrow strips

Normalize a physical copy of \(D\) in \(K\), and let \(d(t)=w_K(u_t)-1\). If the support function of a second placed width-one body is \(1/2+q(t)\), then \(q(t+\pi)=-q(t)\) and \(d(t)\ge |q(t)|\) because \(K\) contains both copies. Take the support \(1/2+\cos(3t)/16\): it gives a body since \(h+h''=(1-\cos 3t)/2\ge0\), and it has width one. The error of its placed copy is \(q(t)=b\cdot u_t+\cos(3t-\phi)/16\) for suitable \(b,\phi\). For any four distinct lines at angles \(\theta_i\bmod\pi\), the functions
\[
 \prod_{j\ne i}\sin(t-\theta_j)\big/\prod_{j\ne i}\sin(\theta_i-\theta_j)
\]
interpolate the four-dimensional span of \(\sin t,\cos t,\sin3t,\cos3t\): each has the required cardinal values and belongs to the span. Taking the amplitude of the third harmonic in this interpolation gives
\[
 \max_\psi\sum_i \frac{d(\theta_i)|\cos(\theta_i-\psi)|}
                  {\prod_{j\ne i}|\sin(\theta_i-\theta_j)|}\ \ge\ 1/4 .
\]
Indeed each product's third harmonic has amplitude \(1/4\) and its phase, up to a common constant, is \(\theta_i\) (or its negative, harmless for the norm). For four regularly spaced lines at angles \(k\pi/4\), the products are \(1/2\) and \(\max_\psi\sum_k|\cos(\psi-k\pi/4)|=1/\sin(\pi/8)\) by summing a length-four geometric progression on any fixed-sign interval. In particular at least one width is at least \(1+\sin(\pi/8)/8\). There cannot be four distinct directions of exact width one. Nothing here gives three.

### 2. Phase locking for a hexagonal rotor

With \(K\subseteq H\), the center of its physical copy of \(D\) is forced to be zero by the first two pairs of strips. For any width-one support \(h=1/2+f\), \(f(t+\pi)=-f(t)\). Define \(T_f(t)=f(t)-f(t+L)+f(t+2L)\), equivalently \(f(t)+f(t+2L)+f(t+4L)\). Translations add first harmonics and leave \(T\) invariant. The placed body fits the strips iff its support equals \(1/2\) at the three line normals; the first two determine translation uniquely and the third requires \(T_f=0\). Say that \(W\) is balanced if \(T_f\equiv0\). Its canonically translated rotations will be called its rotor poses.

**For every fixed rotor pose \(S\) of a balanced \(W\), \(K\) contains an image of \(S\) by the dihedral symmetries of \(H\).** Let \(P\) have support \(1/2+\sin(3t)/16\); \(P\) is a real width-one body by the curvature test. Place \((1-\eta)S+\eta P\) in \(K\) for \(\eta\downarrow0\). In each such placement \(T\) reduces to three times the sinusoid of the placed \(P\), multiplied by \(\eta\). Hence the orthogonal part belongs to \(D_6\), including reflected copies. Both summands were canonically centered, so the resulting translation is zero (or use uniqueness and then take a subsequential limit). A subsequence with a constant orthogonal part gives the claim. It is not asserted that the same symmetry works at different chosen poses.

### 3. All possible triples of contacts of balanced rotors

In a canonical pose let \(t_j=f'(jL)\), \(j=0,1,2\). The support is \(C^{1,1}\): its curvature-radius measure is nonnegative, and the sum of its antipodal translates is ordinary Lebesgue measure since the width is one. The tangencies on the two opposite facets are \(\pm u_{jL}/2 + t_j v_{jL}\). We have \(t_0-t_1+t_2=0\). The set of attainable triples has this exact two-scalar test. Put
\[
 \mathcal D=\{(A,B):A^2+AB+B^2+\sqrt3\,|A-B|\le1\}.
\]
Then \(t\) is attainable iff \(t_0-t_1+t_2=0\) and there exist \(x,y\) with
\[
 (x,y),\ (x+4t_1,y-4t_2),\ (x+4t_0,y-4t_1)\in\mathcal D .
\]

Proof: set \(s_j=f''(\cdot+jL)+f(\cdot+jL)\) on \([0,L]\). Pointwise \(s\) lies in \(P_0=[-1/2,1/2]^3\cap\{s_0-s_1+s_2=0\}\). Put \(a(u)=\sin(L-u)/\sin L,\ b(u)=\sin u/\sin L,\ Ut=(t_1,t_2,-t_0)\). The Dirichlet solution with zero ends gives \(t=-\int a s,\ Ut=\int b s\). Conversely any such bounded measurable controls produce compatible derivatives when gluing the intervals, and the antipodal extension is \(C^{1,1}\); uniqueness for the homogeneous Dirichlet problem on \([0,L]\) gives \(T_f=0\). The curvature criterion \(0\le1/2+s\le1\) gives a genuine width-one body, not merely a formal profile.

The planar hexagon \(P_0\) is \(\frac14\sum_i[-1,1] d_i\) for \(d_1=(1,1,0),d_2=(0,1,1),d_3=(1,0,-1)\), by its six vertices. A measurable control admits a measurable such decomposition (choose affine barycentric coordinates on a fixed triangulation of the hexagon, using chosen cube preimages at its vertices). A single control \(|\xi|\le1\) gives moments \((A,B)=(\int a\xi,\int b\xi)\). This range is compact convex by weak-* compactness. Every exposed direction is attained by \(\operatorname{sign}(pa+qb)\), having at most one switch since \(a/b\) is strictly decreasing. With a switch at \(z\) from \(+1\) to \(-1\), this gives
\[
 A=(2\cos(L-z)-(1+\cos L))/\sin L,\quad
 B=((1+\cos L)-2\cos z)/\sin L .
\]
The two arcs (and the negatives) are exactly the boundary of \(\mathcal D\): eliminate \(z\), note that \(A-B\ge0\) on this arc, and that \(A\) runs monotonically from \(-1/\sqrt3\) to \(1/\sqrt3\). Constant controls give the two endpoints. Setting \(4t=-\sum A_i d_i,\ 4Ut=\sum B_i d_i,\ A_1=x,\ B_1=y\) and using central symmetry of \(\mathcal D\) yields the stated criterion.

For a concrete consequence define \(I_j=\{z:\pm u_{jL}/2+zv_{jL}\in K\}\) (both signs must hold). The set \(\bigcup_{g\in D_6}g(I_0\times I_1\times I_2)\) in tangent-coordinate space must contain every feasible triple. The action is by signed permutations; it does not allow assigning separate symmetries to the three components.

### 4. A rotor saturating a contact penalty

The largest \(\tau\) such that \((\tau,\tau,0)\) is feasible is
\(\tau=\tfrac12\tan(L/4)=1-\sqrt3/2\). To see this, symmetrize a feasible profile under \(f(t)\mapsto-f(L-t)\), which preserves this triple. Let \(x=s_1(u),y=s_1(L-u)\) on \(0\le u\le L/2\). We then have \(s_2(u)=s_1(L-u)\), \(s_0=s_1-s_2\), so \(|x-y|\le1/2\). The endpoint constraints for cell one give \(0=\int(bx+ay)\) and \(\tau=-\int(ax+by)\) on the half-interval. Thus \(\tau=\int(a-b)(y-x)\le\frac12\int(a-b)=\frac12\tan(L/4)\). Equality is realized by \(x=-\kappa,\ y=1/2-\kappa,\ \kappa=(\int a)/(2\int(a+b))=\sqrt3/2-1/2\). In the three cells the two successive half-cell controls are
\[
 (-1/2,1/2),\quad(-\kappa,1/2-\kappa),\quad(1/2-\kappa,-\kappa);
\]
the remaining three cells are their negatives. There is no assumption that this is a Reuleaux polygon; it is a genuine width-one rotor with piecewise constant curvature radius.

The centrally placed regular Reuleaux triangle in \(H\) has opposite contact offsets \((S_0,S_1,S_2)\cdot1/(2\sqrt3)\) componentwise, where \(S_j=(-1)^j\), after a dihedral move. For the exhibited extremal rotor, the signed offsets \(\{S_jt_j\}=\{+\tau,-\tau,0\}\) are only permuted or negated together under \(D_6\). Hence on some pair of opposite facets \(K\) extends a tangential distance at least \(\tau\) from the contacts of \(D\) in the direction opposite to the triangle contacts. Among the contact triples alone, this scalar bound cannot be raised: for a balanced triple write \(a=\max_j S_jt_j,\ c=-\min_j S_jt_j\). Average it with its negative with these two coordinates interchanged, a permitted symmetry in the signed coordinates. One gets the feasible signed triple \(((a+c)/2,0,-(a+c)/2)\) up to order. The preceding extremality entails \(\min(a,c)\le\tau\).

### 5. Exact discrete configurations and verifier

The centered regular Reuleaux \(n\)-gon \(Q_n\) for odd \(n\ge3\) is the intersection of unit disks at the vertices \(r_nu_{2j\pi/n}\), \(r_n=1/[2\cos(\pi/(2n))]\). With \(v\in[0,\pi/n]\) the smallest angle to a vertex, its support is \(r_n\cos v\) if \(v\le\pi/(2n)\), otherwise \(1-r_n\cos(\pi/n-v)\). This follows from the vertex normal cone and the adjacent unit arc: the normal at an endpoint is the angle of the chord from an opposite vertex, making angle \(\pi/(2n)\) to the radial vertex direction. Entire arc \(j\) consists of \(r_nu_{2j\pi/n}+u_{2j\pi/n+\pi+v}\), \(|v|\le\pi/(2n)\).

If \(3\nmid n\), \(T_{h-1/2}\) on \(0\le t\le a_n=\pi/(6n)\) equals \(1/2-\cos t/[2\cos a_n]\). Indeed the three phases reduce to \(t,t\pm2\pi/(3n)\), one vertex and two arcs, and \((2\cos 2a_n-1)\cos a_n=\cos3a_n\). Even symmetry, antiperiodicity at \(\pi/n\), and period \(2\pi/(3n)\) yield all zeros \((2j+1)a_n\). Modulo \(2\pi/n\) all are equivalent under a rotation by \(k\pi/3\), since \(\gcd(n,6)=1\). If \(3\mid n\), \(T=3(h-1/2)\), its zeros are \((2j+1)\pi/(2n)\), giving two rotation poses since \(n/3\) is odd. Reflection creates no new poses for these mirror-symmetric test polygons. In each orientation the first two support constraints uniquely prescribe the translation.

The standard-library verifier uses the disk, \(Q_3,Q_5,Q_7,Q_9,Q_{11},Q_{13}\), and nine poses of the **one** rotor in Sec. 4 forced by Sec. 2, at \(0,30,15,7.5,22.5,3.75,11.25,18.75,26.25\) degrees. Each rotor pose gets a separate dihedral choice. At 0 and 30 degrees six rotations suffice because the constructed rotor has a reflection axis at \(2\pi/3\) before rotation, which remains an axis of \(H\) in these two cases; canonical translation preserves that symmetry by uniqueness. For \(Q_3\) fix one of its possible placements by rotating everything. For \(Q_5\) two choices then suffice because rotations by \(2\pi/3\) still fix the triangle. All these reductions are made before coordinate rounding.

An included curve is sampled in finitely many of its **own** boundary points, not a purported sampling of all possible motions. The code uses 180 disk samples, 12 subintervals per arc of each regular Reuleaux polygon, and 12 samples per half-cell of the rotor. For its radius function \(s=f+f''\) constant on an interval and angular step \(d\), use \(f_{\rm new}=s+(f-s)\cos d+f'\sin d,\ f'_{\rm new}=-(f-s)\sin d+f'\cos d\); the actual boundary point is \((1/2+f)u+f'v\). Coordinates are enclosed by rational intervals, using Machin's identity, an alternating arctan series and the Taylor remainder for cosine. Each sample \(p\) is scaled inward by \(1-10^{-6}\) and rounded to the \(10^{-8}\) grid with verified coordinate error at most \(10^{-7}\). Since \(\sqrt2\,10^{-7}<10^{-6}/2\) and \(D\subset K\), each rounded point still belongs to \(K\), even if it is not in the corresponding rounded test body. Every subsequent hull test and shoelace sum uses exact integers. A node is pruned only if its current hull already exceeds \(4201/5000\); taking further hulls cannot decrease area.

Reproduce with `python3 lebesgue-r001-hex-cap-check.py` (do **not** disable assertions). The check covers 1,114,512,556,032 combinatorial combinations by pruning; the numbers of visited nodes in the successive levels are
\[
 (1,2,12,48,84,84,384,624,4056,816,1512,672,432,864,1728).
\]
SHA-256 of the verifier: `74924672a03777dda14ba101c32e61b241fc7b25a64841b7519fe61b0dc82b8a`.

### 6. Near-hexagon corollary (arbitrary universal covers)

Recenter \(K\) at a physical disk \(D\). If all three widths are \(\le1+\delta\), all the corresponding six supports belong to \([1/2,1/2+\delta]\). Thus for a width-one test placed in \(K\), its three support residuals from \(1/2\) have magnitude at most \(\delta\). For each \(Q_n\) this gives \(|T|\le 3\delta\). From Sec. 5, if \(r\) is the distance to the nearest canonical phase, \(|T|\ge a_nr/\pi^2\), using \(\cos(a_n-r)-\cos a_n=2\sin(r/2)\sin(a_n-r/2)\) and \(\sin z\ge2z/\pi\) on \([0,\pi/2]\); here \(a_n=\pi/(2n)\) when \(3\mid n\). It follows \(r\le234\pi\delta\) for all tested \(n\). With the rotor use the mixed test of Sec. 2, obtaining \(r\le\frac13\arcsin(16\delta/\eta)\). Select \(\eta=4\sqrt\delta\).

Normalize a centered test inside the unit-radius disk about the origin. The canonically translated rotor pose before mixing satisfies this since it lies in \(H\), contains 0 (its opposite support \(\le1/\sqrt3\) and width is 1), and has diameter one. The centered \(P\) also contains 0 and lies in the unit-radius disk. Its support differs from that of the rotor by at most 1; the mixing costs at most \(\eta\) in Hausdorff distance. Correcting a rotation by \(r\) costs at most \(r\). The two projections of the translation still needed to get the canonical centered pose on the first two normals are at most \(\delta+\eta+r\), hence its Euclidean length is at most \(2(\delta+\eta+r)\). Thus every canonical test in the certificate, with its own allowed choice, lies in \(K+e B(0,1)\) with \(e=2\delta+3(\eta+r)\) (\(\eta=0\) for regular \(Q_n\)). At \(\delta=10^{-12}\), \(e<19\cdot10^{-6}\) since \(\arcsin z\le\pi z/2\). The case of exact widths is immediate.

If \(|K|\le0.84\), then \(P(K)\le4|K|\) by inclusion of \(D\) and the perimeter-area formula. Steiner's formula bounds \(|K+eB(0,1)|\le 0.84+3.36e+\pi e^2<0.8402\), contradicting the same polygon certificate: here the parallel set contains the canonical copies, not necessarily vice versa. This proves the near-hexagon corollary without treating the parallel set as contained in \(H\).

**Remaining gap.** The computations impose no bound in the regime where no regular triple of supporting widths is close to one. In particular \(|K|>0.8402\) above is not a bound for the unrestricted Lebesgue constant. Nor does excluding one very narrow window characterize an optimal shape.


## Coordinator replay

Executed the exact Python checker separately; it returned `OK True`, target `4201/5000`, all 1,114,512,556,032 combinations covered, identical node counts and no failed leaves. The conditional scope is unchanged.
