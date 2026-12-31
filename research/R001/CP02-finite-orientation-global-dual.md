# R001 CP02 — Exact finite-orientation game and balanced vector-flow dual

Status: PARTIAL, no solution or improved numerical bound. Independently obtained in related forms by the support, dual and constructive research lanes, then checked and unified here. This does not rely on a purported classification of optimal covers. The exact continuous-rotation problem remains.

## 1. Signed fitting discrepancy

For compact convex candidate K, compact convex test C and orthogonal g, put

d_g(C,K) = min over t∈R² of max over u∈S¹ [h_C(g⁻¹u)+t·u−h_K(u)].

The minimization is attained (coercivity in t). The sign has the precise meaning d_g≤0 iff a physical translate of gC fits in K. Define E₃ as the balanced probability measures on S¹ with at most three atoms: Σ_j λ_j=1, λ_j≥0, Σ_j λ_j u_j=0. The exact formula is

d_g = max_{λ∈E₃} ∫ [h_C(g⁻¹u)−h_K(u)] dλ(u).

Proof: every balanced measure gives a lower bound, cancelling t. At a minimizing t, zero lies in the convex hull of the normals attaining the maximum (subgradient formula for a maximum of affine functions); otherwise a separating direction strictly decreases the maximum. Planar Carathéodory selects at most three active normals, giving equality. If K is a polygon defined by facet normals u_i and offsets b_i, the same proof with only those normals gives a facet discrepancy with identical sign criterion.

For a finite set T={g_j:1≤j≤J} of rigid orientations (optionally both chiralities), define

D_T(K)=max_{diam C≤1} min_j d_{g_j}(C,K).

The diam≤1 maximization can be taken over the compact convex support-function class of nonempty convex C contained in (1/√3)B with diam≤1: Jung's theorem and translation invariance justify this. Compactness gives attainment. Let D(K) use all orthogonal maps, not a finite list. K is universal iff D(K)≤0. If T covers each component of O(2) within angle η,

D_T(K)−(2/√3)sin(η/2) ≤ D(K) ≤ D_T(K).

Indeed, for each normalized C its support functions at nearby orientations differ uniformly by at most (2/√3)sin(η/2), and the min-max discrepancy is 1-Lipschitz in this norm. Also |D(K)−D(K')|≤d_H(K,K') for aligned K,K'. The same estimates hold for facet-only discrepancy on a fixed polygon, with the angular error unchanged.

## 2. Eliminate the test body exactly, without guessing Reuleaux shapes

For any balanced finite atomic positive measure ν=Σ_{k=1}^m w_k δ_{u_k} (not necessarily probability), define B(ν)=max_{diam C≤1}∫h_C dν. Then

B(ν)=max {Σ_k w_k u_k·x_k : |x_k−x_l|≤1 for all k,l}
    =min { Σ_{k<l}|f_{kl}| : f_{kl}=−f_{lk}, Σ_l f_{kl}=w_ku_k }.

First equality: choose one actual support point per atom of C; conversely use the convex hull of any feasible points. Balance makes translation immaterial, and the feasible set can be normalized by x_1=0. For the second equality, write b_k=w_k u_k. Any displayed vector flow gives Σ b_k·x_k=Σ_{k<l} f_{kl}·(x_k−x_l)≤Σ|f|. Equality follows from the dual of the linear objective over the constraints ||x_k−x_l||₂≤1: strict feasibility at all x_k=0, after fixing x_1, gives strong conic duality. Equivalently extend the linear functional on the space of edge differences to the full product with max-edge Euclidean norm by Hahn–Banach; the dual norm is the sum of Euclidean norms and the representation equation is precisely the divergence constraint. This also handles repeated atoms and zero weights.

For each j take λ_j∈E₃ and let ν_p=Σ_j p_j(g_j⁻¹)_*λ_j, p in the probability simplex. Then

D_T(K)=max_{(λ_j)} min_p [B(ν_p)−Σ_j p_j∫h_K dλ_j].

Proof. For fixed C independently choose a maximizing λ_j for each orientation, so the max over the whole tuple commutes with max over C. min_j equals min over p. For fixed tuple, C's normalized support functions lie in a convex compact set and the expression is bilinear in h_C,p. The elementary compact convex minimax theorem exchanges max_C and min_p. The remaining max_C is precisely B(ν_p).

Consequently, for a polygon with k facets, enumerate the finite extreme balanced pairs and triples of normals. Each assignment of one such certificate per orientation yields ONE SOCP: choose p and vector flows jointly, minimize sum ||f||₂−Σ p_jΣ_s λ_{js} b_s with divergences p_j λ_{js}g_j⁻¹u_s. The outer maximum yields exact D_T; no sampled unknown shapes, no separate incompatible body at each pose. Infeasibility of universality is certified whenever D_T exceeds the explicit angular error. D_T≤0 certifies universality.

For a three-atom balanced charge with vectors b_1,b_2,b_3 summing to zero, B equals the minimum over z∈R² of |z|+|b_1−z|+|b_2+z|. This is the Fermat length of the triangle with vertices 0,b_1,−b_2, including degenerate cases. Thus a facet-pair charge is universally harmless when its weighted offset is at least 1/2, and triple charges have exact, triangle-dependent harmless thresholds (rather than the coarser 1/√3).

## 3. A compatibility theorem, and the exact missing step

When K contains a radius-1/2 disk and the origin is its center, every balanced charge has weighted offset b_λ≥1/2. For every constant-width-one test C, the function θ↦∫h_C(R_{−θ}u)dλ satisfies f(θ)+f(θ+π)=1. Its closed allowed-angle set {θ:f(θ)≤b_λ} covers the circle together with its antipodal image. ANY TWO such closed sets intersect: each has length at least π, and two disjoint closed sets of that size would cover the circle (any complement would be a nonempty open set of positive length), contradicting connectedness. Thus a polygon is universal if all but at most two of its extreme balanced charges are universally harmless by the exact B threshold. This assertion makes no independent-placement assumption. It need not extend to three charges.

For a polygon with four facets, at most two strictly positive balanced triples exist: if cyclic normal gaps are g_i with sum 2π and each g_i<π, removing one vertex gives a positive triple only if the corresponding two adjacent gaps sum to <π; the four possible sums pair into complementary 2π pairs. The remaining extreme charges are antipodal pairs. Hence every compact convex quadrilateral containing the diameter-one disk is universal. This recovers a simple special case; it is not competitive in area with Pál's cover.

Global optimization must still remove the continuous family of candidate K and establish the exact optimum even at zero orientational slack. The convex optimization dual for fixed witness certificates does not justify switching the order of the maximization over different physical certificates and the minimization over K. The angular error tends to zero but does not permit exact finite termination. See CP03 for sharp finite-test obstructions.
