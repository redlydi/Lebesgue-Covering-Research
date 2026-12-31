# R001 CP15 — Stronger global structure and exact two-body rigidity

These are checked extensions of CP03 and CP04. No new unrestricted numerical record for the Lebesgue constant is asserted.

## 1. Every heptagon containing just the disk and triangle has area >0.8454

This improves the CP03 heptagon exclusion: here the heptagon need not be an area-minimizer, and there is no assumed bound on its corner angles.

Let K be a convex heptagon containing the diameter-one disk D and a translated unit equilateral triangle. Center D at 0, write facet offsets h_i=1/2+e_i, e_i≥0, and let 2α_i∈(0,π) be consecutive external normal gaps. Σα_i=π. Suppose A≤0.8454.

The incircle-tangent heptagon with the same normals is contained in K, of area (1/4)Σtan α_i. For any specified gap α=x, Jensen on the six others gives A≥[tan x+6tan((π−x)/6)]/4. This right side is strictly decreasing to x=π/7 then increasing (differentiate). At x=.31 and .57 its rational lower bounds using π>333/106 and the positive Taylor series of tan through degree 11 exceed .84565 and .84560, respectively. Thus every α_i lies in (.31,.57).

As in CP03 let w_j be the three radial directions of the placed equilateral. Their separations are 2π/3 and their supports sum to at least √3. Interpolate each w_j from the two consecutive facet normals bracketing it; its coefficients are in [0,1] and their sum ≤sec α of that gap. The three gaps are distinct as each has length <1.14. A given excess e_i may now be shared by two w_j, but the sum of its coefficients is still ≤1. Indeed, both directions must straddle u_i within its two-gap influence interval. If r,s are distances of the two w_j from the corresponding outer endpoints then r+s≤2.28−2π/3<.19. Each of the two gaps involved is >2π/3−1.14>.95 and <1.14; its sine is >1/2. Their interpolation coefficients therefore sum to at most 2(r+s)<1. No three w_j can be in this interval. Let s be the sum of the three selected half-gaps. We have

    Σe_i ≥ √3−(1/2)Σ_{three} sec α_i ≥ √3−3C/2−Ds/2,

where C=.886,D=.530. The affine upper bound sec x≤C+Dx on [.31,.57] follows by convexity of secant and direct endpoint checks using the lower cosine Taylor polynomial through −x⁶/720.

The exact perimeter identity in CP03 gives A≥P/4, with coefficient of Σe at least (1/2)tan(.31)>.155. By grouped Jensen and Σe≥0,

    A≥[3tan(s/3)+4tan((π−s)/4)]/4+k(√3−3C/2−Ds/2)

for any 0≤k≤.155. Choose a=.555,b=.428,k=(a²−b²)/(2D)<.155. Convex tangent lines to tan at atan a, atan b cancel the coefficient of s. Thus

    A≥[3(a−(1+a²)atan a)+4(b−(1+b²)atan b)+(1+b²)π]/4
       +k(√3−3C/2) > 0.8454,

contradiction. The last inequality follows by replacing π with 333/106, √3 with 173205/100000, and each arctangent with its nine-term alternating upper Taylor sum. Both the structural lane and coordinator checked this as exact Fraction arithmetic, yielding a rational lower bound approximately .8454176379039107. Endpoint gap lower bounds were .845653717190377 and .8456054448738127; secant endpoint upper enclosures 1.0500522441299824 and 1.18778853639499 below their affine bounds. All checks strict, no floating-point comparison is required.

Consequently ANY universal polygon with ≤7 sides has area>0.8454 or at least √3/2 for ≤6 sides (circumscribed polygon Jensen), not just an angle-constrained minimizing polygon. Since Pál already achieved 0.845299..., none can be minimizing.

## 2. Universal exact-width and three common contact directions

The physical width-one input h=.5+cos(3θ)/16 is admissible. In a covering body normalized at a required diameter-one disk, any fitted copy has signed excess

    g(θ)=Acosθ+Bsinθ+Ccos3θ+Dsin3θ, C²+D²=1/256.

At all directions |g(θ)|≤w_K(θ)−1. Four distinct unoriented exact-width-one directions would give at least eight distinct zeros on the whole circle for a nonzero trigonometric polynomial of degree three, impossible. More quantitatively, at four distinct lines θ_i modulo π the interpolation polynomials

    L_i(t)=∏_{j≠i} sin(t−θ_j)/∏_{j≠i}sin(θ_i−θ_j)

form a cardinal basis for the four-dimensional first+third harmonic space. Their highest harmonic amplitudes are 1/(4∏|sin differences|). Taking the modulus (or a suitable directional real part) in the interpolation identity yields Σ_i(w_K(θ_i)−1)/∏|sin differences|≥1/4. Thus at most THREE exact-width-one directions for every universal K, sharp for the regular hexagon. The stronger direction-sensitive inequality is recorded in CP06.

Conversely, when a cover K has area <31π/128+1/12≈.8441878, every fitted pair of its disk and this harmonic input has exactly three DISTINCT SIMPLE shared tangent-line directions modulo π, though they might not be tangent to the entire K. Proof: g is a real homogeneous binary cubic restricted to the circle. If it does not have three simple real projective zeros, factor out one real linear root (choose a simple root in double+simple case); the residual real quadratic is semidefinite or definite. Write g=sin(t−α)[p+q cos(2t−β)], |p|≥|q|, with |q|=1/8 because of its third-harmonic amplitude. Since ∫|sin(t−α)|=4 and the absolute second Fourier integral of |sin| is ≤4/3, ∫|g|≥(1/8)(4−4/3)=1/3. CP04's exact two-body hull area formula gives area(disk∨input)=π/4−π/128+(1/4)∫|g|≥31π/128+1/12, contradiction. The converse temptation of replacing shared input tangencies by container-wide tight strips remains unproved.

## 3. Equality classification in the exact two-body theorem

For width-one bodies, equality in the CP04 extremal problem occurs only for a disk and a Reuleaux triangle, up to independent motions and interchange. (For arbitrary non-width-one input subsets, uniqueness is not asserted.)

Using CP04's notation, E(g,g)+E(j,j)=e and S=√3−π/2. In any relative rotation r choose the sign so the cross energy |E(g,rj)|=c_r≥0 contributes positively. The same proof gives a gap from M₂ of at least

    [(√S−√(e−2c_r))²+2c_r]/4.

Thus if the MINIMUM over all placements equals M₂, for every rotation c_r=0 and e=S, both sign choices yield exact equality in the energy/dual bound. Equality in the Hilbert quotient Cauchy–Schwarz forces the deviations g±rj, modulo first harmonics, to equal an extremal width-one support deviation of energy S (the maximizing dual support exists by compactness, or by the bounded curvature description). The equality case of Blaschke–Lebesgue makes that body a Reuleaux triangle. Put A=−2(g''+g), B=−2(j''+j). Therefore for every r,

    A(θ)±B(θ−r) ∈ {−1,1} a.e. θ,

because the Reuleaux curvature is 0 or 1. Squaring both signs yields A(θ)B(θ−r)=0 and A(θ)²+B(θ−r)²=1 a.e. Apply Fubini in (θ,r) and change variables to (θ,θ−r). If A and B were both nonzero on sets of positive measure, the product would violate the first relation on a positive product-measure set. One is zero a.e., so one input is a disk modulo translation; the other, having energy S, is a Reuleaux triangle.

## 4. A quantitative fixed-complexity consequence of CP11

For fixed k,d, there exists η(k,d)>0 such that every family of at most k width-one trigonometric-polynomial supports of degree ≤d has least common cover area ≤Λ−η(k,d). Remove translation harmonics by Steiner-point normalization. The admissible coefficient class is compact: bounded support coefficients follow from bounded diameter and centering, and nonnegative curvature/width constraints are closed. The finite-family minimum is continuous in Hausdorff distances, via thickening a minimizing hull by the perturbation radius in either direction and Steiner's formula. Perimeters have a uniform bound because all actual width-one shapes contain a disk of uniformly positive radius (e.g. planar Jung circumradius ≤1/√3 and width imply concentric inradius ≥1−1/√3), and an upper bound on area gives P≤2A/r. Thus the supremum of the minima over this compact class is attained. By CP11 each such panel's value is strictly below Λ, giving a positive but not explicitly calculated deficit. No uniformity over unbounded k,d follows.

The coordinator and two research lanes separately verified CP11's infinitesimal-motion, unique-pose, curvature perturbation and disk harmonic arguments. For a mixed finite panel that hypothetically attains Λ, its analytic members cannot contribute a uniquely exposed open arc above the envelope of the remaining nonsmooth bodies; in fact those remaining bodies in that arrangement must already generate the same hull. This statement concerns the arrangement, not the numerical optimum after dropping probes.

## 5. Strong explicit GP07/CP10 margin

For the fixed rational triple in CP10, every minimizing common cover has width strictly >1+10^−30 in every direction. If width≤1+εη with η=10^−6, the disk and width-one inputs give |F_i+a_i·u|≤η on that direction. With A<4·10^−9 this gives |G(φ)|≤14(η+A)<1.41·10^−5. The same six certified phase centers obey |φ−p_k|<(1.41·10^−5+10^−7)/5.49<2.6·10^−6. Therefore F(φ)>5.09610−41·2.6·10^−6>5.095993>F(9/8)+18000ε, contradiction. No extra numerical quadrature is needed.

Remaining global difficulty: none of these rigorous restrictions identifies a matching optimal shape for the entire class of all diameter-one inputs.
