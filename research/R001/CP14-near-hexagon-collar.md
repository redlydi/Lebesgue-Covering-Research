# Finite-locker collar bound

This is an optional strengthening of the near-regular-shape estimate in `CP06-phase-locked-hexagon-lower-bound.md`. It does not impose a new lower bound on the unrestricted Lebesgue constant.

**Theorem.** For any universal compact convex planar cover \(K\), let \(\delta\) bound the excess widths in one triple of regularly spaced projective directions. If \(0\le\delta\le10^{-6}\), then
\[
 |K|>\frac{16801/20000-\pi(450\delta)^2}{1+1800\delta}.
\]
Thus at \(\delta=3\cdot10^{-8}\) this exceeds \(0.84000\); at \(\delta=10^{-6}\) it exceeds \(0.83853\). For exactly zero excess the stronger \(0.8402\) certificate in the main note applies.

**Finite tests.** In the main note replace the limiting family by actual probes \(M_{S,\pm}=(24S+P_\pm)/25\), where \(S\) is the canonically translated rotor at a prescribed phase and \(h_{P_\pm}=1/2\pm\sin(3t)/16\). These width-one bodies already lie in their prescribed canonical poses in \(H\) and contain zero. The additional checker `lebesgue-r001-near-hex.py` uses \(Q_3,Q_5,Q_7,Q_9,Q_{11},Q_{13},D\) and the plus-locked probes in phases \(0^\circ,30^\circ,15^\circ,7.5^\circ,22.5^\circ,3.75^\circ\), including the minus-locked probes for the last four. For every probe it enumerates all twelve dihedral options, even when some coincide. A probe boundary sample in direction \(v\) is the weighted sum of the boundary samples of \(S\) and \(P_\pm\) in that direction; no support functions are estimated numerically. With the same directed rational intervals, grid inclusion and exact integer polygon areas as in the main note, every canonical configuration has area strictly greater than \(16801/20000\). Run with normal Python 3 (assertions enabled).

**Rotation error.** Center a physical \(D\) at zero, making the three support residuals of any placed width-one test have magnitude at most \(\delta\). For \(Q_n\) use the formula in the main note. Write \(a=\pi/(6n)\) if \(3\nmid n\), or \(a=\pi/(2n)\) otherwise, and let \(r\in[0,a]\) be the distance to the nearest canonical phase. Then
\[
 3\delta\ge |T|\ge\tfrac12[\cos(a-r)-\cos a]\ge ar/5.
\]
Indeed \(2\sin(r/2)\sin(a-r/2)\ge 0.81r(a-r/2)\) because \(\sin z\ge0.9z\) on \([0,\pi/6]\). The slope of the support function of \(Q_n\) about its original symmetry center is at most \(\tfrac12\tan(\pi/(2n))\le2a\). Hence returning the body to the canonical phase (temporarily leaving translation unchanged) changes the support by at most \(2ar\le30\delta\). This removes any growth in the error with \(n\); for \(3\nmid n\), \(3a\le\pi/10\) and \(\tan(3a)\le 3a/\cos(\pi/10)<4a\).

For a mixed rotor probe, its exact canonical roots are the dihedral orthogonal parts since \(T\) sees only its locking sinusoid. If \(r\le\pi/6\) is the nearest angular correction, \(\sin(3r)\le400\delta\le0.0004\). Thus \(3r<\pi/6\), \(\sin(3r)\ge0.9(3r)\), and \(r<149\delta\) when \(\delta>0\). The support error at unchanged translation is at most \(r\), since the probe is centered in the unit-radius disk. All projection and distance statements remain true for a reflected probe.

For either type, denote the orientation-induced support error by \(b\le149\delta\). The first two normals determine the canonical translation, which differs from the original fitted translation by a vector whose two projections (normals at \(60^\circ\)) are bounded by \(\delta+b\). Its length is at most \(2(\delta+b)\). Including the orientation error, the distance of the corrected canonical body from the actually placed body is at most \(2\delta+3b\le450\delta\). All canonical copies in the certificate therefore lie simultaneously in the **one** parallel set \(K+450\delta B(0,1)\); the choices remain independent for distinct tests. This set contains \(D\); inward grid rounding in the verifier is thus also valid for it. From \(|K+eB(0,1)|\le (1+4e)|K|+\pi e^2\) at \(e=450\delta\), use the strict certified threshold to conclude.

**Open implication.** Universality and small area alone have not been shown to force any such regularly spaced triple of narrow widths. A minimizer need not satisfy this hypothesis by anything proved here.


Coordinator rerun: `OK True`, target 16801/20000, all 53,496,602,689,536 combinations covered, no failed leaves. This is a conditional-width theorem, not an unrestricted new bound.
