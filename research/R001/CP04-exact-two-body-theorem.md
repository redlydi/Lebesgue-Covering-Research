# R001 CP04 — Exact two-body extremal theorem via support-energy duality

**Status: the two-body problem is solved by the argument below; the original infinite-family problem is not solved.** This is an independent analytic derivation of the extremal assertion already stated by Philip Gibbs, [A New Slant on Lebesgue's Universal Covering Problem, §2](https://arxiv.org/pdf/1401.8217), in the discussion of numerical annealing. We make no priority claim. It also shows why no pair of diameter-one test bodies can prove the current lower bound for the original problem.

## Theorem

For any two planar sets X,Y of diameter at most one, a convex hull of suitable independently placed copies has area at most

    M₂ = π/8 + √3/4 = 0.82571178...

Moreover the placements can use only translations and a choice between retaining or reversing the orientation of the second input by a half-turn (not a reflection). This bound is attained as the minimum common-cover area of the diameter-one disk D and width-one Reuleaux triangle T. Thus the supremum, over all pairs of test sets, of their least common convex-cover area is exactly M₂.

## Proof

By planar diameter completion, it suffices to treat compact convex bodies of constant width one. Write their support functions as h=1/2+g and k=1/2+j. Here g,j belong to H¹(S¹), are antipodally odd, and their curvature distributions satisfy 0≤1/2+g+g''≤1 and the analogous condition for j. These distributions are L∞ functions because the curvature measure of a width-one body plus its antipodal image is Lebesgue measure. Translations add a first harmonic a cos θ+b sin θ.

Define E(g,j)=∫₀^{2π}(g'j'−gj) dθ. Wirtinger's inequality makes this a positive semidefinite bilinear form on antipodally odd H¹ functions, and first harmonics are in its kernel. The support-function area formula is A(K)=π/4−E(g,g)/2. By the classical Blaschke–Lebesgue theorem the maximum energy over all width-one bodies is attained by T:

    S = 2(π/4−A(T)) = √3−π/2.

### Exact two-body hull identity

The support of conv(K∪L) is 1/2+(g+j)/2+|g−j|/2. Odd and even terms are orthogonal both in L² and derivative L². Since (|d|)'²=d'² almost everywhere and |d|²=d², expansion of the support-function area formula gives

    A(conv(K∪L)) = [A(K)+A(L)]/2 + (1/4)∫|g−j|.

This identity concerns actual placements. The L¹ norm includes translation dependence, which must be minimized rather than discarded.

### Exact energy dual for the translation invoice

For any antipodally odd d∈H¹ define N(d)=inf_{a,b}∫|d−a cos θ−b sin θ|. Let W be the width-one support deviations modulo first harmonics, as above. Then

    N(d)=2 sup_{w∈W} E(d,w).

Proof. The usual quotient-norm duality in L¹ gives a supremum of ∫df over real f with ||f||∞≤1 and f orthogonal to cos θ and sin θ. By antisymmetrization we can restrict to antipodally odd f without changing the supremum. Every such f can be written f=−2(w''+w) via the periodic weak ODE, taking w antipodally odd and without first harmonic (Fourier inversion away from frequencies ±1). Then w''+w=−f/2 is bounded; 1/2+w is a support function since its curvature measure is (1−f)/2≥0, and width is one by antipodality. Conversely every w∈W gives such an f. Weak integration by parts establishes ∫df=2E(d,w). The dual identity follows. All translations are genuinely allowed; the L¹ infimum is attained because its objective is coercive in a,b.

### Bound and equality

A half-turn sends j to −j because h_L(θ+π)=1−h_L(θ). Choose the sign so that E(g,j)≥0. Let e=E(g,g)+E(j,j). Then E(g−j,g−j)≤e. By Cauchy–Schwarz for the positive semiform and the bound E(w,w)≤S,

    N(g−j) ≤ 2√(Se).

Optimize the relative translation. The exact hull identity yields

    A(conv(K∪L)) ≤ π/4−e/4+√(Se)/2
                  = π/4+S/4−(√e−√S)²/4
                  ≤ π/4+S/4 = π/8+√3/4.

For disk D its deviation is zero modulo translations, while T has E(j,j)=S. With w=j, the quotient dual gives N(j)≥2S; the reverse bound is equality by Cauchy–Schwarz. Thus the displayed area is exact for all optimally translated disk and Reuleaux triangle placements. Rotations or reflections preserve the energy and norm for this pair, so allowing full original isometries cannot lower it.

## Three-body obstruction to a naive extension

For three support deviations g₁,g₂,g₃ in actual placements, let m be their pointwise median and use E on arbitrary H¹ functions. A direct sorting of values and derivatives a.e., together with antipodal exchange of maximum and minimum, gives the identity

    A(conv(K₁∪K₂∪K₃))
      = π/4 + (1/8)Σ_{i<j}∫|g_i−g_j|
             − (1/4)Σ_i E(g_i,g_i) + (1/4)E(m,m).

Indeed ∫max(g_i)=1/4 Σ_{i<j}∫|g_i−g_j|, while the maximum and minimum have equal E and their energies plus the median's equal the total. The median is antipodally odd, so E(m,m)≥0; it need not be a valid width-one support deviation. Independent pairwise translations are incompatible in general. Therefore the exact two-body dual does not produce an unrestricted upper bound for triples without more argument.

**Next mathematical step:** obtain sharp simultaneous estimates of the median energy and jointly translated pair distances, or an exact characterization of extreme test families. The original Lebesgue minimum remains strictly above M₂ by published multi-body bounds; solving the pair case is not solving it.
