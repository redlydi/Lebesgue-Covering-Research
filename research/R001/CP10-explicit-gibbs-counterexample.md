# R001 CP10 — Explicit Gibbs counterexample at fixed rational parameters

This independently certifies the strict conclusion of CP07 for the explicit values

    δ=1/10, ε=10^−24,
    h₀=1/2,
    h₁=1/2+ε cos 3θ,
    h₂=1/2+ε[2 cos 9θ+δ sin 15θ].

They are actual smooth convex width-one support functions (curvature positive since ε(160+224δ)<1/2). The statement concerns the finite-family conjecture of Gibbs (2014), not the all-input Lebesgue constant.

## 1. Quantitative translation control

Use the disk-centered normalization, first body's fixed orientation, and reflection reduction from CP07. With t=3θ and g(t)=2cos(3t)+0.1sin(5t), write unshifted profiles F₀=0,F₁=cos t,F₂=g(t+φ), scaled translations a₀=0,a₁,a₂ and A=max |aᵢ|. Put

    M(θ)=max_i [F_i(θ)+a_i·u(θ)],
    Φ=∫M, Ψ=∫(M²−M'²),
    area=π/4+(ε/2)Φ+(ε²/2)Ψ.

All integrals in θ over a full period. Let F(φ)=Φ(0,φ)=∫₀²π max(0,cos t,g(t+φ))dt.

Set r=1/2−2.1ε, R=1/2+2.1ε. A centered competitor lies in radius R disk. Each posed shape contains a radius r disk at its center, so the common hull contains a capsule of area at least πr²+2rε A. Thus at a minimum A≤4.2π/(1−4.2ε)<14. The centered profiles have angular Lipschitz constant L≤19.5 in θ. Therefore |M|≤16.1, |M'|≤33.5 a.e., so |Ψ|<9000 for all such translations and phases, including centered competitors.

Let u_l=u(θ+2π l/3). The nonnegative Jensen gap

    J(θ)=(1/3)Σ_{l=0}² max_i(F_i(θ)+a_i·u_l)−max_i F_i(θ)

has period 2π/3 and Lipschitz constant at most 2L+A. For every φ all three labels are active: each open half-circle in t contains a negative trough of 2cos3(t+φ), so on the positive half the cos label wins at such a point and on the negative half the zero label wins; a positive peak of g exceeds 1. The three closed centered active sets cover the circle and have a connected intersection graph. On a path of at most two edges from a label with |a_i|=A to 0, select an edge (i,j) with |a_i−a_j|≥A/2. At their shared active angle,

    J ≥ (1/6)Σ_l |(a_i−a_j)·u_l|
      ≥ (√3/6)|a_i−a_j| ≥ A/(4√3).

The middle inequality is the minimum over a direction of the sum of three absolute cosines at 120° separation. Integrate the triangular Lipschitz lower envelopes around the three periodic copies of the shared angle. Their radii are at most 1/(4√3)<π/3, hence disjoint. This gives

    Φ(a,φ)−F(φ) ≥ A²/[16(2L+A)].

At an exact area minimum compare with zero translations and its own phase. The error Ψ on each side has modulus <9000, so Φ−F≤18000 ε. Consequently A²≤16·53·18000 ε and A<4·10^−9.

## 2. A unit-width direction is impossible

Suppose a width-one strip contains a minimizing arrangement. The centered disk makes both supporting lines tangent; the other two width-one copies must have support exactly 1/2 on its normal θ. Thus |cos t|≤A and |g(t+φ)|≤A. With t within arcsin A≤2A of π/2 modulo π and |g'|≤6.5, it follows that

    |G(φ)| < 6·10^−8, G(φ)=2sin(3φ)+0.1cos(5φ).

This confines φ modulo 2π to within .018 of kπ/3 for k=0,…,5 (since |sin3φ|≤.05000003). On each such neighborhood |G'|≥6cos(.054)−.5>5.49 and the derivative sign is fixed. Six rational centers

    p_k = 10^−8 (-1661606,105617097,210216244,312497659,419776362,524375509)_k

are certified by the provided checker in the corresponding neighborhoods with |G(p_k)|<10^−7. Hence |φ−p_k|<3·10^−8. The phase objective F is 13π-Lipschitz. The same checker proves that all six F(p_k)>5.09610, while F(9/8)<5.09593. Consequently a locked phase has F(φ)>5.096098. Jensen gives Φ(a,φ)≥F(φ). But comparison of an exact global minimum with the centered competitor at φ=9/8 gives Φ≤F(9/8)+18000ε, contradiction (the gap is vastly larger than the error). Reflections are included by replacing δ→−δ and reversing phase/angle.

Every minimizer of these particular three actual width-one shapes therefore has no direction of exact width one, so cannot lie inside even one unit strip. This is a fixed-parameter counterexample in addition to the analytic small-parameter argument in CP07.

## 3. Exact certificate and numerical-error proof

Run:

    python3 -I -B lebesgue_gibbs_locked_check.py

The checker uses only Python's standard-library exact integers and Fraction for decisions. The integrand in F is a maximum of three trigonometric polynomials, with at most 22 distinct crossing points (2 for cos=0 and up to 10 for each of g=0,g=cos). The total variation of its derivative on the circle is ≤2π·20.5+22·13<416: derivative absolute bound 6.5 and second derivative absolute bound 20.5 on smooth pieces, jump at most 13. The composite trapezoidal error on mesh h is ≤h² TV/8, via integration of the second-derivative measure against the panel kernel (x−a)(b−x)/2; boundary atoms have zero kernel. The periodic equally spaced sum is exactly this trapezoidal quadrature.

The verifier uses the Machin identity for π, alternating arctan remainders and rational Taylor approximations through degree 50/51 after range reduction; the uniform error bounds are asserted exactly. With B=10²² each returned unit complex number (coordinates scaled by B) differs in Euclidean norm from the true unit by at most 3/B, including the <10^−37 π error for rotation-step angles. Fixed-point multiplication introduces <2/B in norm. The recurrence for a sample after j rotations is e_(j+1)≤(1+3/B)e_j+5/B, giving e_j≤6(j+1)/B for j≤8192. The resulting integral arithmetic error is less than 10^−12, including multiplication by the approximate π. The checked error envelope is 416/8·(44/(7·8192))² +10^−12 (using 2π<44/7). All inequalities have strictly positive margins.

Independent coordinator execution of the agent's certificate returned code 0:

    0 midpoint approximate 5.142393616135746
    1 midpoint approximate 5.096174826157463
    2 midpoint approximate 5.123839278728816
    3 midpoint approximate 5.11817546782421
    4 midpoint approximate 5.156515229880168
    5 midpoint approximate 5.141415103198529
    test midpoint approx 5.095876077491009
    PASS: all six locked centers >5.09610, competitor <5.09593

Printed decimals are for convenience only; no floating-point comparison is used for correctness. SHA256: 51c1d03b891db07c20ce784477e990fe7be3feb06685055a0308c7cb06ad42a3.

## 4. Independent analytic audit and infinite-family transfer

Two research agents independently checked the analytic CP07 argument: both phases' derivatives at each lock, the small-parameter crossings, all three label activations, the uniqueness of limiting translations and compactness argument, both reflected chiralities, and the actual support area objective. Their checks found no remaining logical gap. The above explicit certificate provides a second independent quantitative mechanism.

The counterexample also extends to a connected open infinite-dimensional FAMILY of width-one tests, though not the whole class. Fix its exact minimizing hull M with three fitted copies C₀,C₁,C₂. Write η=(min width(M)−1)/3>0 and C̄=(C₀+C₁+C₂)/3. For each normal the support gap h_M−h_C̄ is at least (max_i h_i−min_i h_i)/3=(width(M)−1)/3≥η, so C̄+ηB⊂M. For i=0,1,2 and 0<t≤1, set C_{i,t}=(1−t)C_i+tC̄; it has width one and C_{i,t}+tηB⊂M. The union of open Hausdorff balls of radius tη/2 around these bodies within the space of oriented width-one bodies is open and path connected (all center paths meet C̄), and consists of tests contained in M. Its closure contains the original three. Every compact convex common cover of this new family covers the closure as well, by compactness of the orthogonal group and bounded translation vectors when passing to subsequential limits of poses. Therefore its area optimum is the same as the original triple's, and every minimizing cover also has all widths strictly >1. Arbitrarily high smooth odd harmonic perturbations of the strictly convex midpoint give the infinite-dimensionality.

**Do not overinterpret:** This still does not encompass all diameter-one shapes. In particular these near-disk bodies need not capture the Reuleaux triangle or the other global test families. The weaker all-shapes hexagonal-containment conjecture and the exact Lebesgue area Λ remain open.
