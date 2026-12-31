# R001 CP09 — Contact reconstruction and a global finite algebraic sandwich

Unconditional reductions, not an exact solution of Λ. The reconstruction of constant-width bodies by Reuleaux polygons using prescribed contact points is closely related to Blaschke's classical density theorem and the construction of Ryan Hynd, [The Blaschke–Lebesgue theorem revisited, Prop. 3.1](https://arxiv.org/abs/2303.04359). Zeng [arXiv:2609.01284](https://arxiv.org/abs/2609.01284) already provides an O(M^−2) finite-arc hierarchy. We isolate the exact error, the convex constraints, and alternative finite tests rather than claiming novelty of density or order alone.

## 1. Exact contact lens and all simultaneous physical contacts

Write u(θ)=(cos θ,sin θ) and J for quarter-turn. For width-one h, the support contact p=h u+h'Ju is Lipschitz and p'=ρ Ju a.e., 0≤ρ=h+h''≤1. Also p(θ+π)=p(θ)−u(θ). Let a<b be consecutive normals, b−a<π, A=u(a), B=u(b). The entire possible displacement d=p(b)−p(a) has precisely the lens description

    |d+A|≤1, |d−B|≤1.

Proof of necessity: the contacts p(a)−A and p(b)−B belong to the same width-one body as p(a),p(b), so their distances bound the two expressions. For sufficiency, any nonzero d in the lens is r J u(m), r>0 and a<m<b (dotting against its two unit normals gives the angular inequalities). The lens equations are equivalent to r≤2 sin(min(m−a,b−m)). A single interval [m−arcsin(r/2),m+arcsin(r/2)] contained in [a,b] with ρ=1 on it and 0 outside realizes d by integration of Ju. If d=0 use the empty interval. All dot-product and sine inequalities are on an angular interval shorter than π.

Thus on a finite antipodally paired normal mesh with consecutive gaps <π, impose p(θ+π)=p(θ)−u(θ) and the displayed contact lenses on one half of the mesh. Choose the interpolating ρ independently per half-circle cell and define its antipodal complement. The half-circle endpoint identity gives the necessary integral and the other half closes. This produces a single actual convex width-one support: integrate p'=ρ Ju, set h=p·u, since h'=p·Ju, h+h''=ρ≥0, and the imposed half-turn identity forces constant width. All contacts coincide with the specified ones, without separate physical copies or independent conditional witnesses.

A particularly useful application is a polygon K of arbitrary fixed facet normals. Pair the full facet-normal list with antipodes and fill gaps ≥π if necessary. Existence of a width-one body contained in K with specified mesh contacts is EXACTLY second-order-cone feasibility (the adjacent lenses and p_i·u_i≤h_K(u_i) for its facets). One can include an extra target normal and maximize p_u·u to evaluate the support of the convex hull of all width-one bodies contained in K. The optimizer here is on the original physical polygon, with no free change of facets or orientation.

## 2. Sharp error between two interpolants

If h₁,h₂ are width-one interpolants with the same contacts at both endpoints of a gap of angle w<π, their support error f satisfies f=f'=0 at both endpoints and |f''+f|≤1. At a positive absolute maximum choose the nearer endpoint, distance d≤w/2. Duhamel gives |f|≤ max ∫₀ᵈ z(v)sin v dv subject |z|≤1, ∫₀ᵈ z(v)cos v dv=0 (the derivative at the maximum vanishes). By subtracting tan(c)cos v from the objective, the optimum uses z=−1 on [0,c] and z=1 on [c,d], with sin c=sin d/2. The optimum is 2cos c−1−cos d, increasing in d for 0≤d≤π/2. Therefore

    ||h₁−h₂||∞ ≤ E(w):=2√(1−sin²(w/2)/4)−1−cos(w/2)
                         ~w²/16.

This is sharp: use that optimal z on the half-gap and its reflection on the other half, yielding a symmetric solution f that returns to zero value and derivative at both ends. Extend f by zero outside the gap and by the antipodal negative on the opposite gap. In the gap take ρ₁=(1+z)/2, ρ₂=(1−z)/2; outside use 1/2 except the antipodal complements. Because f is smooth up to first derivative and vanishes at the endpoints, the signed perturbation z has zero first moments (integration by parts against sin and cos). Each curvature has a genuine periodic support solution, adjustable by a translation to get the common contacts.

Moreover, in each cell the single-subinterval curvature choice is the pointwise minimum support among those interpolants. To see it, subtract this candidate from any feasible support. The difference has f=f'=0 at the endpoints, satisfying f''+f≥0 on the two outside intervals and f''+f≤0 on the selected interior interval. The outside signs imply f≥0 by Duhamel from each endpoint; on the interior the inverse positivity of the Dirichlet operator −d²/dθ²−1 on length <π yields f≥0 from the nonnegative boundary values. The maximum is the complementary-subinterval choice. Stitch minimum on the first half-circle cells and maximal on their antipodes to obtain a genuine width-one body R₁ with the contacts; reverse choices for R₂. The midpoint (R₁+R₂)/2 has genuine width one and bounds the approximation error to every such body by half E(w). This half radius is minimax sharp for reconstruction from the given contacts by the pair above. Independent poses for R₁ and R₂ do not imply their midpoint fits a common cover; the midpoint family must itself be tested.

On a uniform m-gap half-mesh, w=π/m. Let A_m be the least area covering all these reconstructed midpoint bodies. The disk is one such midpoint (its contacts have symmetric reverse curvature choices). Each test is genuine, A_m≤Λ, and thickening a minimizing test-cover by r_m=E(π/m)/2 produces a universal cover. The disk gives perimeter≤4A_m, hence

    0≤Λ−A_m≤4A_m r_m+π r_m².

This is a finite-dimensional continuous family, not a finitely many test-body equality.

## 3. Clean finite real-algebraic sandwich without width completion

Let m≥4 be even, c=cos(π/m), and n_j equally spaced normals at 2πj/m for j=0,…,m/2−1. For arbitrary real offsets b_j define the strip polygon

    P(b)={x: |x·n_j−b_j|≤1/2 for all j}.

Any diameter≤1 input lies in one of these P(b) by taking each midpoint of projected extent. Conversely every segment of P(b) has projection length ≤1 in the nearest sampled unoriented normal, so its diameter is ≤sec(π/m). Thus cP(b) is always an admissible test whenever nonempty.

Let S_{m,N} be the infimum area among convex at-most-N-gons accepting every cP(b) by independently chosen continuous Euclidean motions. It is a finite-dimensional real-algebraic quantified optimization (the normals and c are algebraic; strip vertices are affine functions of offsets on each finite active-set chamber). By the circumscription theorem of Ismailescu [DOI:10.1007/s00454-008-9072-z](https://doi.org/10.1007/s00454-008-9072-z), every planar convex K has a circumscribed ≤N-gon of area ≤sec(π/N)area(K). Apply this to a universal minimizer for the first inequality; dilate a test-passing polygon by 1/c for the second:

    cos(π/N) S_{m,N} ≤ Λ ≤ sec²(π/m) S_{m,N}.

Both sides differ by an explicit relative factor tending to one at quadratic order with m,N. The real-algebraic infimum is in principle computable by quantifier elimination. No practical evaluation or equality of one finite level is asserted.

For any fixed polygon P with at least two distinct vertices v_k, and candidate Q={x:a_i·x≤d_i}, there is an exact pose decision that avoids even angular sampling. For each of the two chiralities form the bounded four-dimensional polytope

    H_±={(s,t,T_x,T_y): a_i·(T + M(s,t)κ_±v_k)≤d_i for all i,k},
    M(s,t)=[[s,−t],[t,s]],

where κ_+ is identity and κ_- a fixed reflection. Then P fits Q iff the maximum of s²+t² over one polytope is ≥1. The maximum of a convex function on a compact polytope occurs at a vertex. If norm >1, interpolate with a collapsed copy placed at some T₀∈Q to yield norm 1, all constraints preserved. This uses all allowed continuous rotations, both chiralities and translations. A strict four-contact enumeration with exact arithmetic is possible when Q has nonempty interior. It is a route toward evaluating S_{m,N}, not a solved optimization.

## 4. Finite point witnesses do not stop at any fixed cardinality

An additional continuous-pose quantitative fact: for arbitrary K with interior and C of diameter one, let r_K(C) be the largest scale of a placed copy. The direct similarity feasible set in the complex scaling coordinate z is convex compact (eliminate translation from t+zC⊂K). Its support in any chosen direction is obtained by a linear optimization in four variables; Slater and conic Carathéodory retain ≤4 physical support constraints at the optimum. Taking N evenly spaced directions and both chiralities gives a subset F⊂C of ≤8N points with r_K(C)≤r_K(F)≤sec(π/N)r_K(C), by the outer tangent approximation in the similarity plane. Hence the optimal covering area Λ_{8N} for all ≤8N-point inputs satisfies Λ_{8N}≤Λ≤sec²(π/N)Λ_{8N}. CP08 supplies sharp-order counterexamples even if the whole disk is also included. No bound independent of violation margin suffices to decide universality for arbitrary covers by point tests alone.

## Remaining gap

Both the contact reconstruction and the finite strip optimization are globally convergent, but neither establishes that a finite level yields the exact value. CP07 also rules out blindly restricting a finite-family minimizing cover to a parallel hexagon; the corresponding weaker all-shapes conjecture remains open.
