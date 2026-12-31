# R001 CP03 — Symmetry breaking and structure of every minimizer

**Status: PARTIAL on Λ; unconditional structural theorems below.** The threefold case was certified in integer arithmetic by the structural research lane; the coordinator independently reimplemented its arithmetic in JavaScript BigInt, reproducing both node/tree counts. No claim of historical priority is made for these structural bounds.

Let A₀=2−2/√3 be Pál's classical upper bound. Throughout, the covers are compact convex sets, and all test placements are free Euclidean isometries.

## 1. Complete rotational symmetry obstruction

**Theorem.** A universal cover invariant under any nonidentity rotation has area strictly larger than 17/20=0.85. Therefore every area minimizer has trivial rotational symmetry and at most one reflection axis.

Normalize the rotation center at 0. If the rotation has order m, averaging centers of the required contained disk over its cyclic orbit shows that the centered disk D of radius 1/2 is inside K (all translates of the same disk commute with the average in the convex K). K also contains three vertices of a diameter-one equilateral triangle; at least one vertex has radius ≥1/√3, since the mean of squared radii equals 1/3 plus squared distance of its centroid from 0.

* Even m: K=−K. If a,b,c are the contained equilateral vertices, order ±a,±b,±c by polar angle and triangulate with 0. Their disjoint triangular sectors have summed area |det(a,b)|+|det(b,c)|+|det(c,a)| ≥ |det(a,b)+det(b,c)+det(c,a)|=√3/2. Degenerate radial ties follow by continuity.
* m≥6: the orbit of the large-radius vertex contains an m-gon of circumradius ≥1/√3, of area ≥(m/6)sin(2π/m)≥√3/2.
* m=5: shorten the large-radius vertex along its radius to 1/√3. Its five orbit points each add a disjoint tangent cap outside D, because their tangent angles span ±π/6 and their successive axes differ by 2π/5. Each cap area is 1/(4√3)−π/24. Thus A≥π/24+5/(4√3)>0.85.
* Infinite order: continuity gives invariance under all rotations; K is a disk of radius ≥1/√3.

It remains to exclude order 3. This case is neither assumed nor reduced to the Pál hexagon.

### 1.1. Order-three reduction with arbitrary translated pentagon

In addition to D, a C₃-invariant convex cover contains a centered copy T of the unit equilateral triangle. Indeed T is itself invariant under rotation by 120°, so the three translates of its centroid can be averaged without changing T's orientation. Set T vertices to (1/√3,0),(−1/(2√3),±1/2).

The cover must contain a regular pentagon of diameter one, with arbitrary center t=(x,y) and orientation θ. Its circumradius R=√((5−√5)/10) is >0.525. Use vertices

    (R,0), (R(√5−1)/4,±1/2), (−R(√5+1)/4,±(√5−1)/4).

Reflected regular pentagons are rotations of the same shape. All three C₃ rotations of the placed pentagon lie in K. The pentagon's own 72° symmetry, the ambient rotation by 120°, and reflecting the whole configuration in the x-axis allow 0≤θ≤π/15 (24° period, then reflection). Reflections in this reduction do not assert that K itself has reflection symmetry. Use u=tan(θ/2)∈[0,1/8].

If |t|≥1/8, some radial pentagon vertex direction lies within π/5 of t. The norm of that placed vertex is at least R+|t|cos(π/5)>5/8. K contains its C₃ orbit radially shortened to 5/8. In each sector of 120° between these points, select disk boundary points at 45° and 75° from the first ray. The areas of the nine triangles from 0 to consecutive selected points sum to 15√2/32+3/16>0.85. This handles every large translation.

It therefore suffices to cover the parameter box [-1/8,1/8]²×[0,1/8].

### 1.2. Exact finite verification, with a mathematical enclosure for all poses

Use the disk's inscribed regular 12-gon, the triangle T and the three rotated pentagons, a total of 30 sample points before coincidences. For each dyadic box the exact-integer program [verify_c3.py](verify_c3.py) constructs sample vertices at its midpoint, using integer scale S=2²⁸, floor square roots of 3S² and 5S², and the exact rational rotation with cos θ=(1−u²)/(1+u²), sin θ=2u/(1+u²).

For a box with midpoint integer parameters X,Y,U and halfwidths dx,dy,du in the scaled coordinates, each sample point is within d/S of its true counterpart in K at any box parameter, where

    d = floor sqrt(dx²+dy²)+1 + ceil(9du/8)+24.

Justification of the rounding allowance: scaled floor roots have error <1. The computed R3,R5 differ from their exact scaled values by <2 (division of floor √3 and square root of the rounded expression for R5²); the base coordinates differ by <4 per component. Exact midpoint rotation preserves the base-vector error, hence it is <6 Euclidean scaled units, and flooring each component adds <2. The rational-approximation matrix for ±120° differs in operator norm by <1/S, acting on a midpoint point of norm <1; its subsequent flooring contributes <2 more scaled units. The fixed triangle and 12-gon use only the base roundoff. Thus 24 is a conservative allowance. The translation displacement is bounded by the first term; the exact rotation parameter displacement has norm ≤2R |Δu|<9|Δu|/8 by differentiating θ=2 arctan u. Exact ambient rotations preserve these displacement bounds.

Hence sample hull ⊂K+(d/S)B⊂(1+2d/S)K, since D⊂K. If H₂ is the twice-area shoelace integer of the convex hull of rounded samples, the strict test

    1000 H₂ > 2·850·(S+2d)²

implies area(K)>0.85 throughout the box. Uncertified boxes are bisected into exact overlapping closed child boxes, and the program fails explicitly at its minimum resolution. The root is precisely [-1/8,1/8]²×[0,1/8]. Hull construction uses the exact monotone-chain orientation test and exact determinants. No numerical heuristics are accepted as certificates.

Reproduce with:
    
    python -c "from verify_c3 import go; go(850)"
    
Research lane output: PASS 164697 82349. Coordinator's independently coded BigInt hull/branch-and-bound replay, using exact floor division and integer square root, returned nodes=164697, leaves=82349, threshold=0.85, PASS. The default 846 threshold additionally returned 29197 nodes and 14599 leaves in both executions.

Thus every C₃ universal cover has area>0.85. All rotational cases are exhausted.

Quantitative consequence: if A(K)≤A₀ and all copies in a nontrivial finite rotational orbit lie within Hausdorff distance 0.001 of K, the convex hull of that orbit is universal, invariant, and lies inside K+0.001B. Area≤A₀+4A₀·0.001+π·10⁻⁶<0.85, contradiction (the perimeter bound follows from a contained radius-1/2 disk). So no such near-symmetry orbit is possible. Two distinct reflection axes would generate a nontrivial rotation.

## 2. Extreme-point structure of a global minimizer

Let K be any area-minimal universal cover (existence by Blaschke compactness). Let U be the union of all width-one bodies contained in K. The collection is nonempty compact in Hausdorff metric, so U is compact. conv U is universal by diameter completion, contained in K, and necessarily equals K: proper inclusion of full-dimensional compact convex sets strictly decreases area. By Carathéodory, every extreme point p of K belongs to an actual width-one body B_p⊆K.

For each outer unit normal u at p, choose the point q on the opposite supporting line of B_p. Since (p−q)·u=1 and |p−q|≤1, q=p−u. Consequently

    for ALL outer normals u at an extreme p, p−u ∈ B_p ⊆K.

The SAME width-one body supplies these points for all normals. If u,v are any two such normals, |u−v|≤1, so their smaller angle is ≤π/3. Every corner of an area minimizer has interior angle at least 120 degrees. Also for every u,

    F_K(u)−u ⊂ K

by interpolation between endpoints of a support face F_K(u). When width_K(u)=1, applying the relation in both directions gives equality with the opposite support face: F_K(−u)=F_K(u)−u. Every facet therefore has an inward unit translate in K, and opposite active facets have exactly equal lengths and aligned endpoints. At a 120° corner, the extreme point and its two extreme-normal antipodes form a unit equilateral triangle; B_p is precisely its Reuleaux triangle because the intersection of the three unit disks is width one and B_p is a contained width-one body. Inclusion of two same-width bodies forces equality by opposite support sums.

As a result a minimizing polygon has at least six sides. With exactly six, every external angle equals 60°, so its equally spaced normals, together with the contained disk, force area≥√3/2>A₀. Hence there are at least seven sides, before the next exclusion.

A minimizer cannot itself have constant width w: the required equilateral triangle has a vertex at distance at least 1/√3 from the center of the required radius-1/2 disk. Thus w≥1/2+1/√3. The contained disk gives A≥Perimeter/4=πw/4>A₀. The restriction to constant width applies to the inputs, not to the minimizing cover.

## 3. Exclude heptagonal minimizers (analytic)

Let b=π/6. Suppose a seven-sided possible minimizer K has disk centered at 0 and facet equations u_i·z≤h_i. By Section 2 all cyclic angular gaps between normals are 2α_i with 0<α_i≤b and Σα_i=π. Write e_i=h_i−1/2≥0. Let w_1,w_2,w_3 be the three radial directions of a placed unit equilateral triangle. Since they sum to zero, Σ_j h_K(w_j)≥√3. Each direction falls in a distinct gap i(j). Interpolating it by nonnegative λu_i+μu_{i+1} gives λ,μ≤1 and λ+μ≤sec α_i (elementary sine interpolation, gaps ≤π/3). A given e_i can contribute positively to at most one of the three directions because the open angular interval (u_{i−1},u_{i+1}) has length ≤2π/3 and their pairwise separations are exactly 2π/3. Boundary ties have zero adjoining coefficient. Therefore

    Σ e_i ≥ (1/2)Σ_j (sec b−sec α_{i(j)})
          ≥ ((sec b−1)/(2b))(3b−s), s=Σ_j α_{i(j)},

using the upper chord of the convex secant function on [0,b].

Polygon perimeter P=Σ_i h_i(tan α_{i−1}+tan α_i), by summing facet lengths. Every adjacent pair of α's sums to at least π−5b=b, so the corresponding tangent sum is ≥2tan(b/2). Since A≥P/4, grouping the three selected and four other angles and using convexity of tangent gives

    A ≥ [3tan(s/3)+4tan((π−s)/4)]/4 + k(π/2−s),
    k=tan(π/12)(sec b−1)/(4b)>0.0196.

Here s≤π/2. Replace k by d=49/2500=0.0196. Put a=53/100,c=9/20, so d=(a²−c²)/4. Support tangent lines to tan at arctan a and arctan c bound tan x below by a+(1+a²)(x−arctan a) and c+(1+c²)(x−arctan c) respectively. All coefficients of s cancel. We obtain the exact lower bound

    [3(a−(1+a²)atan a)+4(c−(1+c²)atan c)+(1+c²)π]/4 + dπ/2.

This exceeds 0.846 (approximately 0.84605384995). A rational verification replaces π on positive terms by 333/106 and each arctangent on negative terms by its alternating upper sum Σ_{j=0}^8 (−1)^j t^(2j+1)/(2j+1); k>49/2500 follows from π<22/7 and √3<1.7321. Hence no heptagonal area minimizer exists.

**Consequence:** every polygonal global minimizer has at least EIGHT sides and all its angles are at least 120°. Combined with the rotational result this removes all symmetric and many low-complexity candidates without assuming a fixed host hexagon.

Remaining gap: determine whether a global minimizer is polygonal at all, or belongs to some finite-dimensional family, and obtain an exact value. None of the exclusions identifies the full optimal geometry.
