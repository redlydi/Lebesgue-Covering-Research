# R001 CP05 — No global minimizer can be purely disk-tangential

**Unconditional structural result.** It does not assert that a minimizer cannot be *contained* in a tangential hexagon or octagon; here we exclude the much stronger ansatz that the minimizer itself is the intersection of halfplanes tangent to one mandatory diameter-one disk. This applies to finite and infinite intersections.

## Theorem

If C attains the Lebesgue universal covering minimum, then for every diameter-one disk D contained in C, C is not an intersection of closed halfplanes tangent to D and containing D.

We give two arguments after a common reduction. One uses exact classification inside the regular hexagon; the other uses only the geometric contact property and CP03's independently replayed C₃ certificate. This is not a classification of arbitrary nonoptimal tangent covers. The regular-hexagon all-tangent restriction is already stated in the late-2026 [Schoen manuscript, §9](https://raw.githubusercontent.com/andrewaschoen/optimization-constants-certificates/917ca595a831d340be58dbabdc8822931bb92750/13b/MANUSCRIPT.md). Gibbs [§4](https://arxiv.org/pdf/1401.8217) treated the equal-slant construction earlier. No literature priority is claimed for the restriction there. Our global minimizer implication uses the extreme-point property, not the unproved hexagon hypothesis.

## Common reduction (no fixed host assumption)

Normalize D=(1/2)B. For a closed normal set S⊂S¹, write C=∩_{α∈S}{x:uα·x≤1/2}. Taking closure preserves the intersection. Boundedness implies each complementary open angular gap has length δ<π. The intersection p of the two tangent lines bounding such a gap is (1/2)sec(δ/2) times the radial midpoint direction. It satisfies all other constraints (the cosine projection onto any outside normal is at most cos(δ/2)), so it is an actual vertex whose normal cone contains the gap.

CP03 proves geometrically that all extreme-point normal cones of an area-minimal universal cover have length ≤π/3. Therefore every gap of S has length ≤L=π/3. In particular every vertex, and every point of C, has radius ≤1/√3: for an arbitrary ray use the nearest normal in S within L/2. The unit equilateral triangle contained in C has average squared vertex radii =1/3+|centroid|². Hence its centroid is 0 and its three vertices each have radius exactly 1/√3. Those directions are the midpoints of three gaps of length exactly L; equality in the nearest-normal bound forces both endpoints at angular distance L/2. The three resulting gap pairs give six equally spaced normals. Thus C⊆H, a regular hexagon of width one, with three alternating hexagon corners intact.

Independent check of the regular-H reduction: fit the true width-one test h(θ)=1/2+ε cos(3θ), 0<ε<1/16. After any motion, subtract 1/2 from its support. The resulting nonzero trigonometric polynomial r contains only first and third harmonics, is antipodally odd, and is ≤0 on S. Its zero set has at most six distinct points, hence its positive set has at most three components (antipodal exchange with negative); total positive angular length is π. Each positive component lies in a gap of length ≤π/3. All three are therefore whole gaps of length π/3, and their antipodal negative components have the same lengths. Their six endpoints lie in S and are equally spaced, again yielding H.

## Proof A: exact all-tangent restriction in a regular H

Let H have original normals jL, j=0,…,5. Any additional tangent normal is δ+jL with 0<δ<L; call δ its slant. We claim an intersection of such tangent constraints with H is universal precisely when it has zero or one extra normal, or two extra normals of identical slant whose indices differ by 2 modulo 6 (equivalently angle ±120°).

Sufficiency: every width-one body can be placed in H (Pál). Opposite extra-direction supports sum to one, so for each slant at least one of each antipodal pair meets its tangent constraint. Among these three choices two indices have equal parity, hence cyclic distance 2, and a 60° rotation of H aligns that pair with any specified pair of index difference 2; a single cut follows likewise. All bodies can be completed to width one.

Necessity for adjacent or opposite cuts of the same slant: use h=1/2+ε sin3θ. Fit in H forces the linear relation of the three exact strip midpoint projections, annihilating translations, so the orientation is an integer multiple of L (with either chirality) and the translation is zero. The six residuals at one slant alternate signs strictly. Thus any pair of different parities fails.

For distinct slants or three same-parity cuts use the following flexible exact test. For s∈(0,L), choose a smooth vector function v(s)∈R² supported away from the endpoints and put

    p(s+jL)=v(s)·u_{jL},   j=0,…,5.

Extend periodically. Then p(θ+π)=−p(θ), p(jL)=0 and p(θ)−p(θ+L)+p(θ+2L)=0 identically. Choose h=1/2+A p(θ)+B sin3θ with A>0 small, B>0 much smaller. By decreasing both, keep 0<h+h''<1, so it is a genuine smooth width-one body. Regardless of p, the hexagon compatibility relation forces orientations lL only, with zero translation.

For direct orientations the p-values on cuts (δ_i,j_i) are v(δ_i)·u_{(j_i−l)L}. For reflected orientations they are v(L−δ_i)·u_{(l−j_i−1)L}. For δ₁≠δ₂ choose vectors at the finitely many tagged s's so that

    v(δ₂)=−R_{(j₂−j₁)L}v(δ₁),
    v(L−δ₂)=−R_{(j₁−j₂)L}v(L−δ₁).

These equations are consistent also when the tags are exchanged by reflection (they are then inverses) or one is self-reflected (choose its value first). Select nonzero generic v so all indicated projections are nonzero, and extend smoothly on the intervals. At every direct or reflected allowed orientation, the two p-values are opposites with magnitude uniformly positive over the finite menu. Small B/A preserves a positive offending cut. For three same-parity normals of a common slant one likewise chooses a nonzero generic v at that slant and its reflection; among the three 120°-separated projections at least one is positive since their sum is zero. Hence the triple fails. Every collection with ≥3 extra normals contains a forbidden finite subcollection, including infinite S.

The area reduction for a single tangent cut of slant δ is

    Δ=(1/4)[tan(π/6)−tan(δ/2)−tan((π/3−δ)/2)].

Two allowed cuts affect disjoint corners. By convexity of tangent, Δ is maximized at δ=π/6. Thus every universal all-tangent subset of H has area ≥sqrt(3)/2−2Δ(π/6)=2−2/√3=A₀. Since the classical Sprague construction already gives a strictly better upper bound (see [Baez–Bagdasaryan–Gibbs, arXiv:1502.01251](https://arxiv.org/abs/1502.01251)), no global minimizer is such an intersection.

## Proof B: purely geometric gap bound and symmetric envelope

The common reduction produces three intact alternating corners and three residual sectors between the H normals. By CP03, opposite full support faces of C at width one differ by the exact unit normal translation. For each original H facet, one endpoint is an intact corner, the other a residual corner. Cutting a residual corner changes endpoints on both adjacent H facets. The equal translated opposite faces propagate these changes to the other two residual corners. Thus either no residual sector is cut (C=H, impossible), or all three are cut.

Consider any normal gap (a,b) in a cut residual sector [0,L], δ=b−a. Its vertex p=(1/2)sec(δ/2)u_{a+δ/2}. By CP03, p−u_a and p−u_b are in C. The former equals (1/2)sec(δ/2)u_{π+a−δ/2}. The original tangent constraint at π gives cos(a−δ/2)≤cos(δ/2), so for a>0, δ≤a. The other opposite H tangent gives δ≤L−b when b<L. If both endpoints are internal, δ≤L/3. If one is on the boundary of the sector, δ≤L/2, since this is a cut sector. Consequently every gap inside a residual sector is at most L/2.

At the midpoint normal of every residual sector, therefore h_C≤c=(1/2)sec(π/12): if the midpoint is in S its support is 1/2, otherwise use the vertex radius of its own gap. Hence C is contained in the explicit C₃-symmetric shape E obtained by clipping three alternating H corners using the midpoint normals and common offset c. Its area is

    A(E)=√3/2−3√3(1/√3−c)² = 0.8474982920… < 0.85.

Universality of C would imply universality of E. This contradicts CP03's certified strict lower bound 0.85 for any threefold symmetric universal cover.

There is also a numerical comparison using the pure-tangent area formula A=π/4 + (1/4)Σ_gaps[tan(δ/2)−δ/2]. This follows by adding the disjoint tangent-triangle minus circular-sector areas outside the disk; countably many gaps are allowed by monotone addition. Each of the three intact gaps has length L. In each residual sector, convexity gives maximal summed excess for two gaps of length L/2 (each gap ≤L/2 and their total length ≤L). Thus A(C)≤[3tan(π/6)+6tan(π/12)]/4=0.8349364905…, below even the formal lower bound 0.8355 recorded in the [13b survey](https://teorth.github.io/optimizationproblems/constants/13b.html). This also rules out the tangential minimizing geometry, independent of the C₃ case. The C₃ argument above uses our own checked certificate.

## Exact limitation

The theorem forces truly non-disk-tangent boundary geometry at a global optimum. It does NOT prove that a minimizer cannot sit inside some regular or irregular hexagon, which is an important remaining open global restriction. It does not provide the value of Λ or show that every universal all-tangent cover (not necessarily minimizing) lies in a regular H.
