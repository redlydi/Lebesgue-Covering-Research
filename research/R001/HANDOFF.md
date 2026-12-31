# Lebesgue universal covering research — Round 1 handoff

Date: 2026-12-31. Six independent research directions, integrated. **PARTIAL for the original problem; a specific conjecture of Gibbs (2014) is refuted.** All claims below retain continuous translations, rotations and reflections. No global optimum value or new unrestricted numerical record is claimed.

## Primary results

1. **Finite-family hexagon conjecture refuted.** CP07 gives an analytic existence proof. CP10 gives a fixed fully specified example: disk and supports 1/2+ε cos(3θ), 1/2+ε(2cos(9θ)+δ sin(15θ)), δ=1/10, ε=10^−24. Every minimizing common convex cover of this triple has width >1+10^−30 in EVERY direction (CP15). Thus no minimizer fits even a single width-one strip. The original Gibbs assertion concerns arbitrary families of width-one shapes, §2–3, §10 of [arXiv:1401.8217](https://arxiv.org/abs/1401.8217). Two research lanes independently checked the analytic proof; a separate exact fixed-parameter certificate was executed by its author and independently by the coordinator. CP10 further extends this counterexample to a connected open infinite-dimensional but proper class of inputs. This is not a refutation of all-shapes hexagon containment.

2. **Every finite panel of analytic-support width-one bodies has strictly suboptimal covering value.** CP11 uses the unique exposure arc, real-analytic identity of fitting poses, strictly positive-spanning twist anchors deduced by the exact mixed-area inequality, and a smooth bounded-curvature perturbation of an exposed body. The disk case uses a high-harmonic contact obstruction. Independently checked by the coordinator and two research lanes. CP15 gives existence of a uniform positive deficit for each fixed number and Fourier degree of tests; no uniformity over unbounded complexity. The proof does not cover nonsmooth panels.

3. **Unconditional geometric structure of all global minimizers.** CP03/CP15 prove no rotational symmetry (indeed every rotationally symmetric universal cover has area >.85), at least eight polygonal sides if a minimizer is polygonal, all corner angles at least 120°, exact unit inward copies of support faces, and alignment of opposite faces at width one. Any heptagon containing just the diameter-one disk and unit equilateral triangle has area >.8454, by rationally checked analytic inequalities. CP05 proves an optimizer cannot be merely an intersection of halfplanes tangent to a single contained diameter-one disk, even infinitely many halfplanes, by two distinct arguments. This must not be confused with ruling out containment in some circumscribed host polygon. CP15 proves at most three exact unit widths, and three simple shared disk/harmonic-probe tangent pairs at near-record area; the latter are not automatically container-wide widths.

4. **Exact two-body test optimization.** CP04: any pair of diameter-one bodies fits a convex cover of area at most π/8+√3/4, attained by disk and Reuleaux triangle, via support-energy quotient duality. This is an independent proof of a statement in Gibbs 2014, not a claim of priority. CP15 handles the equality classification for width-one test bodies themselves.

5. **Limits and algorithms.** CP01, CP02 and CP09 provide exact finite-placement/similarity formulations, a vector-flow SOCP eliminating the unknown witness for finite orientation sets with explicit error, finite rational/algebraic enclosures, and sharp contact-interpolation error. CP08 proves arbitrary finite panels – even together with all n-point inputs and the disk – do not characterize universal candidates in general, and gives optimal quartic one-sided contact order at a tight diameter. These do not imply that no finite nonsmooth panel attains the true optimum. CP12 certifies a record-scale area 0.8433377896… octagon covering ALL mirror-symmetric inputs yet failing a chiral width-one test, and excludes its specified monotone two-cut repair below 0.844489413…; hence symmetric-only tests cannot establish universality. CP13 proves arithmetic rigidity and at most one contact accumulation for positively spanning disk contacts.

6. **Conditional hexagon lower bounds.** CP06 verifies >0.8402 inside the regular unit-width hexagon; CP14 gives a near-hexagon collar:
    
    |K| > (0.84005−π(450δ)²)/(1+1800δ) for a triple of regularly spaced widths ≤1+δ, 0≤δ≤10^−6.

   These are not new global lower bounds. The rotor phase locking is exact; no discretization of the free rotations is smuggled into the implications.

## Verification receipts

* C3: verify_c3.py exact integer enumeration. At threshold .85, 164697 nodes, 82349 leaves, PASS. Independent BigInt reimplementation agreed exactly. Analytic cases eliminate every other rotation order.
* Gibbs concrete triple: lebesgue_gibbs_locked_check.py, exact Fraction/fixed-point decisions and proved quadrature margin, code 0, all six locked centers >5.09610, competitor <5.09593. Independent coordinator replay; see scope in CP10.
* Hexagon rotor: lebesgue-r001-hex-cap-check.py, exact interval/trigonometric rounding and integer hulls. Coordinator replay: OK True, target 4201/5000, complete count 1,114,512,556,032, zero failed leaves.
* Collar: lebesgue-r001-near-hex.py, exact replay OK True, target 16801/20000, complete count 53,496,602,689,536, zero failed leaves.
* Chiral octagon: verify_chiral_octagon.py, exact replay PASS 31 leaves depth 10, [26,5,0]. Heptagon rational inequalities independently evaluated. All checks use normal Python (do not disable assertions).
* Primary literature checked: Gibbs arXiv:1401.8217; Pál and earlier coverings in arXiv:1502.01251; Hynd arXiv:2303.04359; Zeng arXiv:2609.01284; Ismailescu DOI 10.1007/s00454-008-9072-z; current [13b tracker](https://teorth.github.io/optimizationproblems/constants/13b.html). Current listed candidate bounds 0.8385<Λ<0.844080985437062 (independent verification incomplete for these record-endpoint claims). The 2026 translative-only solution is different.

## First precise missing implications and suggested next round

* We have not proved that a true universal minimizer has any exact width-one direction, let alone a triple. CP07 demonstrates that applying that hypothesis to arbitrary finite approximations is false. Nor have we proved its negation for the all-shapes class. The exact support/curvature and mixed-area constraints must be used without presupposing a host hexagon.
* Can **any** finite family of nonsmooth bodies attain Λ as a lower-bound test problem? For finite analytic supports CP11 excludes this. The blocked step for general Reuleaux-type probes is the uniqueness of a pinned image and admissibility of a localized nonsaturated-curvature perturbation; exposed radius-0/1 arcs and identical arc patches in several poses are real obstructions. Develop a replacement using angular contact lenses (CP09) and the all-anchored-copy core (CP03).
* Stronger direct attack: optimize the unconstrained global cover via the support discrepancy and vector-flow dual (CP02), or the strip-polytope algebraic sandwich (CP09), and find a rigorous outer-approximation or exclusion theorem with a matching universal construction. The small-error hierarchies converge but selecting a finite level is not a proof of equality.
* The current literature reports near-record constructions in a prescribed octagon and claims a constrained optimum there. Do not equate that to unrestricted minimization. A local shave of an older verified polygon was not record-beating; do not launder small decimal re-evaluation into a new construction.

No proof of the complete Lebesgue universal-covering problem has been obtained.
