# R001 CP08 — No finite complete test panel; exact local contact exponent

These are unconditional universal-cover theorems from the alternative research lane, checked by the coordinator. They distinguish exact universality from convergent finite-test lower bounds. They do not determine Λ.

## 1. Every fixed finite panel can fail, even together with all bounded-size inputs

**Theorem.** For any finite list of planar sets of diameter at most one, and any fixed integer n≥3, there exists a compact convex C containing congruent copies of all listed sets and every diameter≤1 configuration of at most n points, as well as a diameter-one disk, but C is NOT universal.

Proof. Let I be a closed arc of unit normals, centered at u₀ and of positive angular length at most π/n. Construct

    C_I=B(0,1) ∩ ⋂_{u∈I∪(−I)}{x:x·u≤1/2}.

It contains the disk radius 1/2. Every n-point input fits: write P for its convex hull. The combined normal fans of P and −P change their active vertices at at most 2n directions, so some uninterrupted angular cell has length at least π/n. Rotate the configuration to place I inside the closure of this cell. On all these normals fixed vertices p,q maximize and minimize the projection, respectively; translate their midpoint to 0. The projections of all points then lie between ±(p−q)·u/2, contained in [−1/2,1/2] by diameter. Every point lies in B(0,1) since the midpoint is the average of two points of a diameter≤1 configuration. The argument includes segments and singleton inputs.

Complete every one of the finite additional tests to a width-one compact convex K_i. Write its support as h. The curvature measure ρ=h+h'' satisfies 0≤ρ≤1 a.e. since it and its antipodal translate sum to Lebesgue measure. In particular h∈C^{1,1}. If K_i is not a disk, ρ<1/2 on a set of positive measure: otherwise the antipodal identity forces ρ=1/2 a.e. and h is disk support modulo a first harmonic. Choose a twice differentiability point in this set. Rotate its normal to u₀, center the diametral chord at 0. Then h(0)=h(π)=1/2, h'(0)=0, h''(0)<0. The second-order expansion gives h≤1/2 in a neighborhood of angle 0. A disk has the same equality on the whole circle. Shrink the common arc I if necessary, so all finitely many posed K_i obey h≤1/2 there. Put C=conv(C_I ∪ the posed K_i). This C passes all tests, and h_C=1/2 throughout I and at the opposite central normal −u₀.

To disprove universality, choose odd k≥3 sufficiently large that ±d=±2π/k lie in I (angle 0 is u₀). The smooth support H_k=1/2+ε cos kθ, ε=1/[4(k²−1)], has curvature radius between 1/4 and 3/4, width one. Any posed copy has support 1/2+f(θ), f=ε cos(kθ+φ)+A cosθ+B sinθ, including reflection. If it fits C then f≤0 on I and f(0)=0 by equality at the opposite central normal and width one. Thus f'(0)=0, f''(0)≤0, so A=−ε cosφ, B=kε sinφ and cosφ≥0. But f(d)+f(−d)=2ε cosφ(1−cos d) requires cosφ≤0, hence cosφ=0. Then f(±d)=±kε sinφ sin d are strictly opposite, impossible. QED.

The theorem concerns arbitrary candidate covers; it does not prove that the *minimum area* for each finite list is strictly smaller than Λ. That stronger statement is unproved here. A finite list could in principle certify the exact optimum when combined with a truly universal matching upper construction. In particular the convex hull of two oppositely oriented centered Reuleaux triangles can be a universal hexagon, so finite hulls themselves are not excluded.

Quantitative bounded-size obstruction: use C_I alone with |I|=π/n. Any Reuleaux triangle fitting C_I+ηB must have |h−1/2|≤η on I, because both I and its antipode are tight for C_I. Its support is piecewise h(θ)=c+p·uθ with c=0 or 1 on normal intervals of length π/3. Some subinterval of I of length at least π/(2n) is within one such piece; set a=π/(4n) and center θ there. For f=h−1/2 the exact identity

    |f(θ−a)+f(θ+a)−2 cos(a)f(θ)|=1−cos(a)

gives η≥(1−cos a)/(2+2cos a)= (1/2)tan²(π/(8n)). Thus even testing ALL n-point inputs and the disk has a positive order n^−2 margin requirement. This complements the finite approximation bounds, without asserting a gap for the optimal value.

## 2. Sharp one-sided contact exponent

Normalize a physical diameter-one disk in a universal C. Suppose h_C(0)=h_C(π)=1/2. For every odd k≥5 let d=2π/k and ε_k=1/[4(k²−1)]. Universality implies

    max_{|θ|≤d}(h_C(θ)−1/2) ≥ (ε_k/4)(1−cos d).

Hence the surplus on any sufficiently small neighborhood of either antipodal tight pole is at least c d⁴ (for a universal numerical c>0; pass from the sequence d to arbitrary small radii by adjacent odd k). In particular no o(d⁴) contact is possible at such a pole.

Proof. Use the same H_k harmonic probe. A fitting pose has f(θ)=ε cos(kθ+φ)+A cosθ+B sinθ with A=−ε cosφ by width/tightness. Its even part equals ε cosφ(cos kθ−cosθ); its odd part equals B sinθ−ε sinφ sin kθ. If cosφ≥1/2 evaluate the even part at d; if cosφ≤−1/2 evaluate at π/k. Either yields more than the claimed bound for max(f(θ),f(−θ)). Otherwise |sinφ|>√3/2; choose θ=π/(2k) or 3π/(2k) so the two odd terms have reinforcing signs (their sin kθ signs differ, their sin θ signs agree). Its magnitude is at least ε√3/2, while the even part is ≥−ε/2. Thus max≥ε(√3−1)/2≥(ε/4)(1−cos d) for k≥5. C dominates this placed support. Apply the same proof at the antipode.

**The exponent four is achievable on one specified side by an actual universal cover.** For any width-one support h, set q=h+h''−1/2∈[−1/2,1/2] a.e.; q is antipodally odd, mean zero. Choose a periodic primitive G with G''=q (choose the integration constant of G' to have mean zero). Let θ₀ be a global maximum of G. Rotate the body, center its chord at this normal, and put f(s)=h_new(s)−1/2, H(s)=G(θ₀+s)−G(θ₀). We have f(0)=f'(0)=H(0)=H'(0)=0, H≤0, |H(s)|≤s²/4, and f''+f=H''. By the elementary ODE formula

    f(s)=H(s)−∫₀ˢ sin(s−r) H(r) dr ≤ |s|⁴/48   (|s|≤π).

For s≥0 use sin(s−r)≤s−r and nonnegativity in [0,π]; negative s follows by reflection. Thus

    C⁺ = B(0,1) ∩ {x: x·(−u₀)≤1/2}
          ∩ ⋂_{|s|≤π}{x:x·u(s)≤1/2+s⁴/48}

contains a congruent copy of every width-one body in the chosen single pose. It is compact, convex, universal, contains the diameter-one disk, has exact antipodal tight support, and its one-sided local excess is O(s⁴). No optimal area is asserted. This establishes exact possible order of local one-sided tight contact.

**Both antipodal sides together have quadratic obstruction.** For any arc I of normals of length ℓ≤π/3, a universal C satisfies

    sup_I(width_C−1) ≥ (1/2)tan²(ℓ/8).

Fit the Reuleaux triangle. Its deviation |h−1/2| is bounded by width_C−1 since h_C≥1/2 on opposite normals. Apply the three-point identity above on a support piece of length at least ℓ/2. Quadratic on both sides is order sharp in some universal covers: the two unit disks centered at ±u₀/2 intersect in a convex lens that covers every width-one body after aligning one diameter, and its supports have quadratic excess at these poles.

## Remaining gap

These statements preclude exact finite universality tests and describe a local geometry of possible true covers. They do not exclude an optimal lower-bound certificate involving finitely many tests and an independently proved upper construction. The all-shapes extremal area remains undetermined.
