# R001 CP07 — Three smooth bodies whose least common cover has no width-one direction

**Claim and scope.** The proof below refutes the finite-family hexagon conjecture explicitly stated by Philip Gibbs in [A New Slant on Lebesgue's Universal Covering Problem, §2–3 and §10 (2014)](https://arxiv.org/abs/1401.8217): a minimum-area common convex cover of any set of width-one shapes can be contained in a hexagon with three pairs of parallel opposite sides at distance one. For a particular set of just three smooth width-one shapes, we prove the stronger negative assertion that *every* minimum-area common convex cover has width strictly greater than one in *every* direction. This is a proof about a finite test family, not a solution/refutation of Lebesgue's original all-shapes problem. The latter's minimizing cover might still lie in a parallel hexagon. Priority beyond the cited conjecture has not been exhaustively checked. Independent verification is requested as part of this round.

## 1. Three genuine bodies

Choose a sufficiently small nonzero δ>0, fixed independently of a later parameter ε>0. Let D be the disk of radius 1/2, and take support functions

    h₁(θ)=1/2+ε cos(3θ),
    h₂(θ)=1/2+ε[2cos(9θ)+δ sin(15θ)].

For all sufficiently small ε these functions have strictly positive h+h'', e.g. ε(160+224δ)<1/2 suffices for h₂ and ε<1/16 for h₁. They are smooth support functions of compact strictly convex bodies of width exactly one, because all harmonics are odd. Each shape has 120° rotational symmetry; the second need not have mirror symmetry.

Let C_ε be a least-area convex common cover of D,K₁,K₂, allowing arbitrary translations, rotations AND reflections independently for each input. A minimum exists by compactness, after translating the disk center to 0; any minimizer must equal the convex hull of a set of three fitting copies since that hull contains D and a proper convex subset would have strictly smaller area. Global rotations make the first copy's orthogonal part the identity (its reflection is itself). With t=3θ, the deformation of the second copy is g(t+φ)=2cos(3(t+φ))+δ sin(5(t+φ)) for some phase φ, or with δ replaced by −δ after a reflection and relabeling φ.

## 2. First-order optimization and exact removal of translations in the limit

Centered copies give area(C_ε)≤π/4+O(ε) (their hull lies in the disk of radius 1/2+O(ε)). A translated Kᵢ contains a disk of radius r=1/2−Mε about its translation tᵢ for a uniform fixed M, by support comparison. Thus C_ε contains the hull of two radius-r disks centered at 0,tᵢ (D contains the first), of area πr²+2r|tᵢ|. Consequently |tᵢ|=O(ε) uniformly over all minimizing placements. Write tᵢ=ε aᵢ with bounded aᵢ.

The support of the hull is 1/2+ε F(θ), where

    F(θ)=max{0, cos(3θ)+a₁·uθ, g(3θ+φ)+a₂·uθ}.

The support area formula gives exactly A=π/4+(ε/2)∫F+(ε²/2)∫(F²−F'²). The last term is O(ε²) uniformly on bounded aᵢ and all phases/chiralities: max of the displayed smooth functions is uniformly Lipschitz, with a.e. derivative bounded by the maximum of their derivative bounds. Therefore any convergent subsequence of scaled minimizing translations and phases as ε→0 minimizes the first-order objective ∫F (comparison with every fixed choice of scaled translations and phases).

**Lemma (unique first-order translations).** For every fixed phase and chirality, the first-order minimum over a₁,a₂ is uniquely attained at a₁=a₂=0.

Proof. Let a₀=0 for the disk, and rotate both translation vectors through 0,120,240 degrees. The integral of the max is invariant under these common rotations because every unshifted profile has period 2π/3 in θ. Convexity of max and the averaged zero translations show that zero translations minimize. Suppose equality holds. The pointwise Jensen deficit is nonnegative continuous, so equality in its integral implies pointwise equality. At any θ where a given centered profile is the unique maximizer, that same label must maximize in *all three* rotated translation states (each gap from the maximizer is nonnegative and their average is zero).

For sufficiently small |δ|, g has precisely six simple zeros on the t-circle, three positive components each of length strictly less than π; this holds by continuity and the implicit function theorem from 2cos3t, with no additional roots because a small C¹ perturbation is uniformly nonzero away from the six root neighborhoods and strictly monotone within each. Both g and cos t have positive and negative sets of angular length π, by antipodality. Thus neither positive set can contain the other modulo null sets: one is a single semicircle and the other has three separated components. The same applies to their negative sets. There are open intervals in which each of the three centered profiles (disk, first, second) is the strict maximizer: use the sign regions where just one is positive, or both are negative. The centered maximizers switch only at finitely many angles, since the functions are distinct trigonometric polynomials. The adjacency graph of the labels, following the strict-max intervals around the circle, is connected. At a switch of two labels i,j at θ₀, approaching from both intervals and using continuity forces a tie between them in every rotated translation state. Hence (R^k(aᵢ−aⱼ))·uθ₀=0 for k=0,1,2. Two of these linear equations alone force equality of aᵢ,aⱼ. Connectivity to disk label a₀=0 gives a₁=a₂=0. QED.

It follows that the limiting phase of any sequence of exact minimizers minimizes the scalar function

    J_δ(φ)=∫₀^{2π} max{0,cos t,g(t+φ)} dt.

Changing θ to t=3θ uses three periods and gives exactly this integral, without a factor error. A reflection replaces δ by −δ; since J_{−δ}(φ)=J_δ(−φ), it is sufficient to study δ>0. The integral is differentiable in φ by dominated convergence: ties of the three distinct analytic functions have measure zero.

## 3. No minimizing phase can have a common zero

A common zero of the unshifted disk deviation 0, cos t, and g(t+φ) occurs iff g(π/2+φ)=0 (the other zero of cos is antipodal). We prove that *every* such phase has J'_δ(φ)≠0 for all sufficiently small nonzero δ.

At δ=0 the six locking phases are φ_j(0)=jπ/3 for j=0,…,5. The implicit function theorem gives six smooth branches φ_j(δ), exhausting all locks for small δ as above. Put s=(-1)^j. Then the locked profile at δ=0 is G₀(t)=2s cos3t. Differentiating the lock g(π/2+φ_j(δ))=0 gives

    φ'_j(0)=−cos(5φ_j(0))/(6s).
    
Thus for Gδ(t)=g(t+φ_j(δ)) along that branch the first variation is

    q(t)=sin(5t+5φ_j(0))+cos(5φ_j(0)) sin3t,
    q_odd(t)=cos(5φ_j(0))(sin5t+sin3t).

Split the integral of the active derivative into the negative and positive halves of cos t. On the negative half, t∈[π/2,3π/2], the active g-positive intervals have endpoints at zeros of Gδ, including the two ends of the half by the lock. Hence the integral of Gδ' over those intervals is exactly zero for each locked phase.

On the positive half, t∈[−π/2,π/2], define H_s(t)=2s cos3t−cos t. Besides the locked boundary zeros, the two nondegenerate crossing roots are ±x_s, where

    cos² x_s=(3+s/2)/4, 0<x_s<π/2.

Indeed cos3t=4cos³t−3cos t. At s=+1 the active G₀ region is the central interval (−x_s,x_s); at s=−1 it is the two outer intervals (−π/2,−x_s) and (x_s,π/2). This arrangement persists for small |δ| along the lock: each crossing has a nonzero derivative and all other interior signs are uniformly separated from zero away from their neighborhoods. At the two fixed endpoints the difference has nonzero one-sided derivative at δ=0 (here the coefficients in the linear cos term are ±6−1), so no extra crossings appear there either. Let t_−(δ), t_+(δ) be the continued roots.

At a locked phase, differentiation with respect to the PHASE, holding δ fixed, gives

    J'_δ(φ_j(δ)) = s[cos t_+(δ)−cos t_−(δ)].

This follows by integrating Gδ' over the active intervals on the positive half: at crossing endpoints G=cos t, at boundary endpoints G=0. Therefore this derivative is zero at δ=0, but its derivative along δ at zero is

    s·2 sin x_s · q_odd(x_s) / H_s'(x_s).

Indeed t_+'(0)=−q(x_s)/H_s'(x_s), t_−'(0)=q(−x_s)/H_s'(x_s). Now cos(5jπ/3)∈{±1,±1/2}; and sin5x+sin3x=2 sin4x cos x. Since cos² x_s is either 7/8 or 5/8, not one of the values at x=0,π/4,π/2, sin4x_s≠0. The displayed derivative is nonzero for ALL six locks. Hence for sufficiently small |δ|>0 all six values J'_δ(φ_j(δ)) are nonzero. No locked phase is a minimum of the differentiable periodic objective.

## 4. Return to the exact nonlinear area and all placements

Fix a δ in the nonempty punctured interval ensured above. The compact set of minimizers of Jδ is disjoint from all locking phases. Thus, over all minimizing phases and all t modulo 2π, the continuous range

    max{0,cos t,g(t+φ)}−min{0,cos t,g(t+φ)}

is bounded below by some c>0. The same is true for the reflected chirality. (The range can vanish only at the simultaneous zero of both profiles, which has just been excluded.)

For any least common cover at small ε, its support width in direction θ is exactly

    1+ε[max_i F_i(θ)−min_i F_i(θ)],

where F_i are the three individual bracketed profiles in Section 2; antipodality sends every profile to its negative. Suppose the conclusion fails for arbitrarily small ε: choose a sequence of minimizers, each with a direction where this range vanishes. Pass to subsequences using bounded scaled translations, compact phase, the two chiralities, and compact circle of failing directions. First-order convergence shows its limit minimizes the first-order problem. The lemma gives zero translations and its limiting phase minimizes Jδ. The ranges converge uniformly by continuity of the finite max/min, contradicting the strictly positive c. In fact for all sufficiently small ε, every minimizer has range at least c/2 uniformly in θ.

Therefore its width is strictly greater than one in EVERY direction. Even a single strip of width one cannot contain such a minimizer, let alone the three strips conjectured by Gibbs.

## Reproducibility and boundaries

The argument is analytic and uses only standard support-function geometry, the implicit function theorem and elementary calculus; all parameter smallness assertions are existential with the order δ fixed first, ε sufficiently small second. A floating-point quadrature at δ=.03 was used as a sanity check: the six derivatives at locked phases were nonzero, but that is not part of the proof. No specific decimal δ,ε is certified in this version. We have not proved that a minimizer for *every* width-one body has widths >1; the all-shapes global optimization remains unresolved. A finite counterexample invalidates only the universal quantifier over arbitrary test families in Gibbs's stated conjecture, and does not justify discarding the potentially weaker all-shapes hexagonal hypothesis.
