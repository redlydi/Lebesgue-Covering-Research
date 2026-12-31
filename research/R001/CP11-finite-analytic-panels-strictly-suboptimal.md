# R001 CP11 — Strict suboptimality of every finite analytic test panel

This strengthens CP08 at the actual optimum rather than merely constructing large nonuniversal containers. The argument applies to finite families of analytic-support constant-width bodies (or sets admitting such completions). It does not exclude nonsmooth finite families, e.g. genuine Reuleaux polygons. The all-shapes value Λ is not determined.

## Theorem

Let F be any finite family of compact convex bodies of constant width one, each having real-analytic support as a function of angle. Let L(F) be the least area of a convex common cover of F, with independent arbitrary Euclidean motions. Then L(F)<Λ.

If a finite collection of diameter≤1 sets admits width-one completions with real-analytic supports, its least common covering area is also strictly below Λ, by monotonicity.

## Proof

Assume L(F)=Λ. Take any universal minimizer U and fitting poses of all F. Their convex hull C⊆U already covers F, so its area is ≥L(F)=Λ and C=U (proper convex inclusion in a full-dimensional body would strictly reduce area). Discard congruent duplicates from F. Two distinct remaining posed supports cannot be equal identically, since that would imply congruence. Their pairwise differences are real-analytic, hence have isolated and therefore finitely many zeros on the circle. Consequently some posed body K uniquely exposes the hull support on a nonempty open arc I. If only one test is in F, its convex hull has width one and cannot be universal (e.g. unit Reuleaux triangle and disk cannot both fit a width-one cover), so assume at least two.

### 1. Every fitting pose of K in U gives the identical image

Replace the chosen pose of K with any other copy K'⊆U. The hull of this copy and all the unchanged bodies still covers F, and by the assumed exact equality its hull equals U. On the strict exposure I the unchanged supports are all less than h_U=h_K, so h_{K'}=h_K on I. Analyticity on the full circle then gives equality everywhere. This means all feasible poses are symmetries of the particular image K.

### 2. First-order stationarity at all active normals

Let T={θ:h_K(θ)=h_U(θ)} be the compact set of contact normals. If K is not a disk, fix its Steiner point as origin and take the twist vectors

    N(θ)=(cos θ,sin θ,−h_K'(θ)) ∈ R³.

We claim these positively span R³, i.e. their convex hull contains 0 in its interior. Otherwise a nonzero v=(t_x,t_y,α) has N(θ)·v≤0 for all θ∈T. Move only K by translation s(t_x,t_y) and rotation sα for s>0, leaving the other posed probes fixed; write U_s for their actual hull. The one-sided support derivative at s=0 is N·v on strict K exposure, max(0,N·v)=0 at ties, and zero where K does not expose. It is nonpositive everywhere. The real-analytic function N·v cannot vanish identically on I: by analyticity it would vanish everywhere, forcing either t=α=0 or h_K' to be a first harmonic, i.e. K a disk. Thus it is strictly negative on some open subarc of I. On I the surface area measure of U is exactly (h_K+h_K'')dθ, with analytic curvature radius ρ∈[0,1] and not identically zero on an interval (the antipodal radius sum is 1). Hence that subarc has positive surface measure. Directional support difference quotients are uniformly bounded, so dominated convergence gives

    2 V(U,U_s) = ∫ h_{U_s} dS_U < 2 area(U)

for all sufficiently small s>0. The mixed-area inequality V(U,U_s)^2≥area(U)area(U_s) then implies area(U_s)<area(U)=L(F), contradiction. This concludes positive spanning, without needing differentiability of area under a moving hull. By compactness, finitely many contact normals already have positive-spanning twist vectors (or select finite representations of the vertices of a sufficiently small origin-centered polytope inside their convex hull).

### 3. Perturb K away from the finite anchors, and pin the pose exactly

Let S be the Euclidean symmetry group of the chosen K, orthogonal about its Steiner point. For a nondisk width-one body S is finite (an infinite closed subgroup of plane rotations implies a disk), and it has no central inversion (centrally symmetric width-one bodies are disks). Choose ξ∈I so that 0<ρ(ξ)<1, avoiding the finite anchor angles, their S-orbits and antipodal images, and such that the S-orbit of ξ is disjoint from its antipodal orbit. This is possible: analyticity makes zeros of ρ and 1−ρ isolated unless constant; constant endpoint curvature contradicts width one. The exceptional antipodal orbit coincidences are finite, since no rotation in S is a half-turn, and each reflection maps only two antipodal normal directions to each other.

Choose a nonzero smooth antipodally odd, S-invariant function w on the angle circle, supported in sufficiently small neighborhoods of these two disjoint orbits, with w(ξ)>0 and zero near every anchor. Use a smooth positive bump at each point of the orbit of ξ, mirrored/averaged over S, and its negative antipodal bump. The curvature radius is uniformly within (0,1) on the support of the bumps, by continuity, symmetry of curvature under S and antipodal complementation. Thus for small ε>0 the support h_K+εw defines an actual width-one body K_ε, invariant under S. At ξ its support exceeds h_U.

Universality would fit K_ε for every ε→0. Compactness of translations and orthogonal transformations (all copies lie in the same compact U, and K_ε converges to nonempty K) gives a subsequential limiting pose fitting K. By Step 1 that pose is a symmetry s₀∈S. Since K_ε has the same symmetries, precompose the posed copy with s₀^{-1}; the resulting motion tends to identity and is orientation-preserving for sufficiently small ε. Write it as (t,α) with α→0 and |t|→0.

For each of the finitely many anchor normals θ_j the perturbation term is identically zero in a neighborhood, so for the small pose the fitting inequality there becomes exactly

    t·u(θ_j)+h_K(θ_j−α)−h_K(θ_j) ≤0.

Taylor bounds yield N(θ_j)·(t,α)≤O(α²), uniformly over the finite list. Positive spanning gives some fixed c>0 with max_j N(θ_j)·v≥c||v|| for all v. Thus c||(t,α)||≤C||(t,α)||². For sufficiently small nonzero motion this is impossible, so the motion is exactly identity. But K_ε exceeds h_U at ξ. Contradiction.

### 4. Disk case

If the uniquely exposing body K in Step 1 is a disk, normalize its center at 0. First-order translation stationarity as in Step 2 in dimension two gives that its contact normals positively span R²: if a nonzero v had v·u≤0 at all these normals, the cosine cannot vanish on an open strict exposure arc, and the same mixed-area comparison strictly decreases the area. Thus finitely many contact anchors u_j positively span R² AND an open arc I has h_U=1/2.

Here is an elementary high-harmonic obstruction to this geometry in ANY universal U. Choose arbitrarily large odd k with exp(i(k−1)θ_j) arbitrarily close to 1 simultaneously, using elementary compact-torus recurrence (or simultaneous Dirichlet approximation, applying it to even k−1). The harmonic support h_k=1/2+ε cos kθ, ε=1/[4(k²−1)], is a genuine width-one body. If a posed copy fits U, divide its deviations by ε to obtain

    cos(kθ+φ)+v·u(θ)≤0 on all disk contact normals,

for some v∈R² (both chiralities are phases). Put w_φ=(cosφ,−sinφ), so w_φ·u=cos(θ+φ). At the anchors, the harmonic differs from w_φ·u_j by an arbitrarily small error uniformly in phase. Positive spanning forces |v+w_φ| arbitrarily small. For every φ one can choose an angular subarc of I of fixed positive length at a fixed positive angular distance from the direction w_φ; when k is sufficiently large, it contains a peak of cos(kθ+φ) at +1. There cos(kθ+φ)+v·u≥1−w_φ·u−|v+w_φ|>0, contradiction. This rules out the disk exposure case without assuming it has an antipodal tight arc.

All cases contradict L(F)=Λ. QED.

## Why this matters and what remains

No finite panel of smooth real-analytic test supports can exactly certify the all-shapes optimum through its own least cover. In particular CP07's smooth triple and its analytic finite enlargements can never reach the universal area, despite refuting the finite-family hexagon conjecture. This does not imply a uniform quantitative gap independent of the family: finite analytic approximations can still converge to Λ.

A proof for finite arbitrary width-one inputs is absent. Nonsmooth or nonanalytic supports can share an exposed patch without globally agreeing; radius of curvature can be saturated at 0 or 1 on an entire arc; both facts obstruct the perturbation. An exact finite lower certificate involving such bodies (e.g. Reuleaux polygons), matched with an independently universal cover, is not excluded by this theorem.
