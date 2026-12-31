# R001 CP01 — Rational finite-test hierarchy with explicit error

**Status: PARTIAL.** The original problem is not solved. This gives a fully finite algebraic optimization hierarchy with an explicit error and an elementary proof of the angular quadratic approximation. Related work: Zeng, [arXiv:2609.01284](https://arxiv.org/abs/2609.01284), already obtains an O(M^-2) finite-arc hierarchy; no claim is made here that quadratic convergence itself is new. The present construction uses finite rational test families and real-algebraic pose optimization.

## Problem and current frontier

Let Λ be the infimum of area(C) over compact convex plane sets C containing an isometric copy (including reflections) of every planar set of diameter at most 1. Diameter-one sets give the same condition by completion. In the plane every bounded set of diameter at most 1 is contained in a compact convex body of constant width 1 (classical planar diameter completion). It suffices to cover all such bodies.

The current candidate bounds (not independently replayed here) listed in [the 13b survey](https://teorth.github.io/optimizationproblems/constants/13b.html) on 2026-12-31 are 0.8385 < Λ < 0.844080985437062. The known translative-only optimum is not the original problem.

## Theorem 1 (quadratic polygon approximation, elementary)

For each constant-width-one body K and integer N≥3 choose any support point p_i at u_i=(cos(2πi/N),sin(2πi/N)), 0≤i<N. Let P=conv{p_i}. Then
    P ⊆ K ⊆ P + ε_N B,  ε_N=1−cos(π/N) ≤ π²/(2N²),
where B is the closed unit disk.

Proof. Since K has diameter 1 and width 1 in direction u_i, a point q on its opposite support line satisfies (p_i−q)·u_i=1, |p_i−q|≤1, hence q=p_i−u_i. Thus K⊆q+B. For any unit vector v, choose i with angular distance ≤π/N. Then h_K(v)≤q·v+1=p_i·v+1−u_i·v≤h_P(v)+ε_N. Comparison of support functions proves the inclusions. This argument uses no differentiability and retains all orientations.

## Theorem 2 (finite rational tests with certified error)

Fix rational d∈(0,1] and integer N≥3. Form the grid G=dZ²∩[-2,2]². Take each nonempty subset of at most N grid points whose pairwise distances are ≤1+2d. Scale its convex hull by 1/(1+2d). Call the finite resulting test family T(N,d); adjoin the square with vertices (±1/2,0),(0,±1/2), and also the unit-diameter disk D.

Let L(N,d) denote the minimum area of the convex hull of independently placed congruent copies of all these tests. Then
    L(N,d) ≤ Λ ≤ L(N,d) + 4 A_0 e + πe²,
    A_0=2−2/√3, e=ε_N+3d.
The optional square is not needed for the estimate.

Proof. Translate K to contain 0, so that K⊆B. Round the p_i of Theorem 1 to nearest grid points r_i. The errors have norm ≤d (in fact ≤d/√2), the points belong to G, and their pairwise distances are ≤1+2d. The scaled vertices differ from p_i by
    |r_i/(1+2d)−p_i| ≤ (d+2d|p_i|)/(1+2d) ≤3d.
Support functions of convex hulls differ by ≤3d. Hence K is contained in S+eB for some S∈T(N,d). Every test has diameter ≤1, so L≤Λ≤A_0 by Pál's classical cover. A minimizer C exists: normalize the disk center at 0. In any hull of area ≤A_0, every point x has |x|≤2A_0, since the triangle with apex x and a perpendicular diameter of D has area |x|/2. All translation parameters are bounded; rotations/reflections form a compact set; area of the hull is continuous. It follows that the infimum is attained. C covers each S, so C+eB covers every K and therefore every set of diameter ≤1. Since D⊆C, Minkowski's area formula gives 2area(C)=∫h_C dS_C ≥ (1/2)perimeter(C). Thus perimeter(C)≤4A_0. Steiner's formula yields the asserted upper bound.

One can remove the circle from the optimization by replacing it with a rational inscribed polygon of inradius ≥r (choose rational vertices on the circle), replacing 4A_0 by 2A_0/r. For example, the rational square above has inradius 1/(2√2), so the coefficient becomes 4√2 A_0.

Consequently, using only rational polygonal tests, the remaining optimization is finite-dimensional semialgebraic: each placement is specified by translation coordinates and c,s with c²+s²=1 and one of two reflection signs. Convex hull area of a finite collection of transformed vertices can be encoded by a finite disjunction over oriented boundary vertex lists (all other vertices lie to their left) and the shoelace formula. Its attained optimum is a real algebraic number and, in principle, can be enclosed by exact real quantifier elimination. This is an existence/algorithmic result, not a practical complexity guarantee. Taking d=1/N² gives an explicit O(N^-2) enclosing width. Finite families are enormous; these results neither imply finite termination nor specify an optimal C.

## Remaining barrier

A finite algebraic test level cannot be identified with the exact continuous Λ without a genuinely global rigidity or finite-certification theorem. The known numerical gap is not a measure of how much of the mathematical proof has been achieved. Next: use support/curvature and contact constraints to rule out candidate minimizers, and investigate whether some stronger finite test structure gives an exact global lower bound matching a universal construction.
