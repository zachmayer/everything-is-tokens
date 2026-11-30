---
url: https://arxiv.org/abs/2611.12802v1
published: 2026-11-09T18:08:31+00:00
source: arxiv
domain: science
license: CC-BY-4.0
---

# M-theory anomaly localization and holographic $c$-extremization

We compute the cubic and $C_{3}\wedge X_{8}$ characteristic-class contributions to the trial anomaly polynomial of supersymmetric $\mathrm{AdS}_{3}\times M_{8}$ backgrounds with $M_{8}=P(\mathcal{O}\oplus\mathcal{L})\to B_{6}$. Including the Abelian currents descending from $C_{3}$, we identify the projective invariant $J$ as the denominator arising from their elimination by $c$-extremization and recover the central charge $c^{(0)}=-\mathsf{I}_{3}+3\mathsf{I}_{+}\mathsf{I}_{-}/J$. The $X_{8}$ push-forward determines the pure R-symmetry, mixed R–Betti and gravitational anomalies. Evaluating it at the classical extremum gives the associated central-charge corrections, linear in the overall unshifted flux. The mixed term contributes equally to both central charges and is required in general. We evaluate these formulae for three magnetically flux-quantized backgrounds, including non-polynomial solutions. Direct projective fibre integration reproduces the mixed coefficient obtained by localization. On the wrapped-M5 $S^{4}$ bundle, the same couplings reproduce the independently known field-theory anomaly through orders $N^{3}$ and $N$. Their interpretation as full CFT central charges requires a unitary SCFT with a normalizable vacuum, suitable supersymmetric boundary conditions, a complete mixing sector of global currents and control of omitted anomaly sectors. A conditional Euclidean relative-equivariant interpretation is discussed separately.

## 1 Introduction

Supersymmetric $\mathrm{AdS}_{3}$ backgrounds of M-theory relate two-dimensional anomalies to eleven-dimensional topological couplings. Alongside the cubic Chern–Simons term, the three-form potential $C_{3}$ enters the coupling

$$C_{3}\wedge X_{8},\qquad X_{8}=\frac{1}{192}\left(p_{1}^{2}-4p_{2}\right)$$

where $p_{1}$ and $p_{2}$ are the first and second Pontryagin classes of the tangent bundle. Scaling the unshifted magnetic flux by $N$ at fixed topology, the two terms contribute at orders $N^{3}$ and $N$, respectively, so anomaly inflow probes corrections without requiring a higher-derivative solution.

Our starting point is the equivariant inflow framework of Bah, Bonetti, Minasian and Nardoni [1] and the established $c$-extremization principle [2, 3]. Holographic Betti-vector mixing was previously studied in [4], while geometric $c$-extremization and off-shell localization for wrapped M5-branes provide related precedents [5, 6, 7]. The cubic-plus-$X_{8}$ equivariant anomaly form also enters the more recent relative localization of the M-theory Chern–Simons action [8]. We use these established ingredients for the compact projective geometries

$$M_{8}=P(\mathcal{O}\oplus\mathcal{L})\longrightarrow B_{6},$$

where $P$ denotes projectivization, $\mathcal{O}$ is the trivial bundle and $\mathcal{L}$ is a complex line bundle over the six-dimensional base $B_{6}$. The $\mathbb{CP}^{1}$ fibres have a circle action with two fixed sections. These topologies occur in [9]. Equivariant localization gave topological formulae for their leading central charges and gravitational anomalies [10], while [11] established regular non-polynomial families, including a certified finite-ratio flux neighbourhood.

For this geometry, the projective intersection ring fixes the trial anomaly of the $C_{3}$-derived Betti currents. Their elimination produces a Schur complement with denominator $J$ and recovers the leading central charge

$$c^{(0)}=-\mathsf{I}_{3}+3\frac{\mathsf{I}_{+}\mathsf{I}_{-}}{J}.$$

Here $\mathsf{I}_{3}$, $\mathsf{I}_{\pm}$ and $J$ are intersection invariants defined in section 4. The formula was obtained in [10], whereas the trial-current derivation explains geometrically why $J$ appears.

The principal new subleading result is the projective $C_{3}\wedge X_{8}$ trial anomaly, including its mixed R–Betti coefficient. At the classical extremum this coefficient contributes a common order-$N$ shift to the two retained central charges, while the gravitational anomaly determines their difference. Leading-order stationarity makes the subleading displacement of the trial R-current unnecessary at this order.

Direct fibre integration checks the projective mixed coefficient obtained from the fixed-section formula. The wrapped-M5 and Maldacena–Strominger–Witten (MSW) comparisons calibrate known anomaly terms, while three magnetically flux-quantized projective backgrounds, including non-polynomial solutions, give explicit applications of the new correction.

These results concern the retained characteristic-class contributions. Their interpretation as full CFT central charges also requires a complete boundary-current sector and control of omitted anomalies, as discussed below.

The paper is organized as follows. Sections 2 and 3 set out the anomaly conventions and projective flux data. Section 4 derives the leading Schur-complement formula, section 5 computes the $X_{8}$ correction, and section 6 performs subleading extremization. Sections 7 and 8 give the wrapped-M5 and MSW comparisons, followed by the curve-product examples in section 9 and the discussion of scope. Appendices A–E contain, respectively, the projective reduction, current-sector checks, wrapped-M5 details, endpoint benchmark and conditional Euclidean formulation.

## 2 Anomaly polynomial and conventions

We consider supersymmetric Lorentzian $\mathrm{AdS}_{3}\times M_{8}$ backgrounds of eleven-dimensional supergravity, allowing both magnetic and electric components of the four-form field strength. Following the conventions of [10, section 2], we write the metric and flux as

$$\mathrm{d}s^{2}_{11,L}=e^{2\lambda}\left[\mathrm{d}s^{2}(\mathrm{AdS}_{3})+\mathrm{d}s^{2}(M_{8})\right],\qquad G_{L}=e^{3\lambda}F+\mathrm{vol}_{\mathrm{AdS}_{3}}\wedge e^{3\lambda}f_{\rm el}.$$

Here $\lambda$ is a function on $M_{8}$, $\mathrm{d}s^{2}(\mathrm{AdS}_{3})$ is the unit-radius anti-de Sitter metric, and $\mathrm{d}s^{2}(M_{8})$ is the unwarped internal metric. The form $\mathrm{vol}_{\mathrm{AdS}_{3}}$ is the volume form of the unit-radius external metric, while $F$ and $f_{\rm el}$ are, respectively, a four-form and a one-form on $M_{8}$. Thus, $e^{3\lambda}F$ is the magnetic part of the physical flux, and the term involving $f_{\rm el}$ describes its electric component.

The characteristic-class calculation below uses the magnetic cohomology class rather than the full Lorentzian field strength. Denoting the physical M-theory four-form by $G_{4}$, with $G_{4}=G_{L}$ on this background, and the eleven-dimensional Planck length by $\ell_{\mathrm{p}}$, we define $\mathfrak{G}=G_{4}/(2\pi\ell_{\mathrm{p}})^{3}$. The Bianchi identities give $\mathrm{d}(e^{3\lambda}F)=0$ and $\mathrm{d}(e^{3\lambda}f_{\rm el})=0$, so the first defines the real de Rham class $\mathfrak{g}=[e^{3\lambda}F/(2\pi\ell_{\mathrm{p}})^{3}]\in H^{4}(M_{8};\mathbb{R})$, while the second allows us to introduce a local electric potential. We write $\widehat{\mathfrak{G}}$ for an equivariant extension of $\mathfrak{g}$ that includes the background sources for trial currents. It is not the full physical four-form $G_{4}$, although the electric component enters the supersymmetry lift through the potential discussed in appendix A.1. The notation $f_{\rm el}$ also distinguishes this one-form from the section-flux classes $f_{\pm}$ introduced in section 3.

The retained characteristic polynomial is

$$\mathcal{I}_{12}^{\rm ret}=\frac{1}{6}\widehat{\mathfrak{G}}^{\,3}+\widehat{\mathfrak{G}}\,\widehat{X}_{8},\qquad I_{4}^{\rm ret}=\left[\int_{M_{8}}\mathcal{I}_{12}^{\rm ret}\right]_{4}.$$

Here $\widehat{X}_{8}$ is the equivariant extension of the characteristic polynomial $X_{8}$ in (1.1), while “ret” indicates that only the specified cubic and $C_{3}\wedge X_{8}$ contributions are retained. We adopt the boundary-anomaly sign convention, opposite to that of brane inflow, and keep the background gauge and tangent-bundle curvatures formal during integration over the closed $M_{8}$. The bracket $[\cdot]_{4}$ selects the component of external degree four, which is kept formal during the internal integration. The resulting four-form encodes the two-dimensional anomalies through descent. At this stage the calculation concerns characteristic classes, while the physical scope of the retained sector is addressed in section 6.

Descent is implemented with an auxiliary four-manifold $W_{4}$ whose boundary is the three-dimensional spacetime $M_{3}$, without requiring a supergravity solution on $W_{4}$. By contrast, a relative interpretation of the on-shell action would also require global circle data, extended bilinears and a relative boundary representative, ingredients considered only in appendix E.2.

We use the two-dimensional convention in which $x_{A}$ are the background first Chern classes for Abelian global currents labelled by $A$, and $k_{AB}$ are their signed anomaly coefficients. We write $T_{2}$ for the formal tangent bundle of the two-dimensional theory, whose Pontryagin class is represented by the corresponding external class on $W_{4}$. Then

$$I_{4}=\frac{1}{2}k_{AB}x_{A}x_{B}-\frac{k_{\rm grav}}{24}p_{1}(T_{2}),\qquad k_{\rm grav}=c_{R}-c_{L},$$

with signed current-algebra coefficients

$$k_{AB}=+(k_{R})_{AB}\ \text{for right-movers},\qquad k_{AB}=-(k_{L})_{AB}\ \text{for left-movers}.$$

In the projective orientation below the supersymmetric current is labelled left-moving, hence

$$c_{L}=-3k_{RR}.$$

Using this relation to interpret the trial anomaly presupposes the boundary-theory hypotheses collected in section 6.5, which are not established by the characteristic-class push-forward alone. For the wrapped-M5 comparison in section 7, we instead adopt the conventional right-moving orientation of [3]. The two conventions are related by reversing the boundary orientation, which changes the sign of $I_{4}$ and interchanges left and right.

## 3 Projective geometry and equivariant flux data

### 3.1 The projective bundle

Consider

$$E=\mathcal{O}\oplus\mathcal{L},\qquad M_{8}=P(E)\overset{\pi}{\longrightarrow}B_{6},\qquad\ell=c_{1}(\mathcal{L}).$$

We use the quotient convention for projectivization, so that $\mathcal{O}_{P(E)}(1)$ is the tautological quotient line bundle, and set

$$u_{B}=c_{1}\!\left(\mathcal{O}_{P(E)}(1)\right),$$

and the projective-bundle relation is

$$u_{B}(u_{B}-\ell)=0.$$

Let the fibre circle act with weight zero on the trivial summand and weight one on $\mathcal{L}$. Its fixed sections, with embeddings $s_{\pm}:B_{6}\hookrightarrow M_{8}$, are

$$B_{-}:\ E\twoheadrightarrow\mathcal{O},\qquad B_{+}:\ E\twoheadrightarrow\mathcal{L},$$

with normal bundles

$$N_{-}=\mathcal{L}^{-1},\qquad N_{+}=\mathcal{L}.$$

Let $\xi$ generate the fibre-circle action and let $w_{\xi}$ be its formal equivariant curvature variable. Introducing the associated degree-two parameter and the equivariant normal-line root,

$$u_{\xi}=\frac{w_{\xi}}{2\pi},\qquad a_{\xi}=u_{\xi}+\ell,$$

we obtain the equivariant Euler classes $e_{\xi}(N_{\pm})$,

$$e_{\xi}(N_{-})=-a_{\xi},\qquad e_{\xi}(N_{+})=a_{\xi}.$$

At either fixed section,

$$TM_{8}|_{B_{\pm}}=TB_{6}\oplus N_{\pm},$$

so the Whitney product formula gives the equivariant Pontryagin classes $p_{i}^{\xi}$,

$$p_{1}^{\xi}(TM_{8})|_{B_{\pm}}=p_{1}(TB_{6})+a_{\xi}^{2},$$

$$p_{2}^{\xi}(TM_{8})|_{B_{\pm}}=p_{2}(TB_{6})+p_{1}(TB_{6})a_{\xi}^{2}.$$

Consequently,

$$X_{8}^{\xi}|_{B_{\pm}}=\frac{1}{192}\left[p_{1}(TB_{6})^{2}-4p_{2}(TB_{6})-2p_{1}(TB_{6})a_{\xi}^{2}+a_{\xi}^{4}\right].$$

These fixed-section restrictions provide the equivariant curvature data used in the characteristic-class calculation below.

### 3.2 Flux cohomology

Throughout the projective calculation, we use the *unshifted* magnetic cohomology class

$$\mathfrak{g}\equiv\left[\frac{G_{4}}{(2\pi\ell_{\mathrm{p}})^{3}}\right]=f_{-}+u_{B}\,\mathfrak{n},$$

where

$$\mathfrak{n}\in H^{2}(B_{6}),\qquad f_{-}\in H^{4}(B_{6}).$$

The class $\mathfrak{n}$ is the fibre-integrated magnetic flux, while $f_{-}$ is its restriction to the negative fixed section. We use $H^{k}$ for real de Rham cohomology unless an integral coefficient ring is displayed explicitly. The physical M-theory quantization law includes a shift [12],

$$\mathfrak{q}=\mathfrak{g}-\frac{1}{4}p_{1}(TM_{8})\in H^{4}(M_{8},\mathbb{Z}),$$

in our chosen orientation for $G_{4}$. We shall use the unshifted class $\mathfrak{g}$ in the anomaly calculation, while $\mathfrak{q}$ keeps track of the integral flux lattice. Let $\pi_{*}$ denote the Gysin push-forward, namely integration of cohomology classes over the oriented $\mathbb{CP}^{1}$ fibre. For the projective bundle,

$$p_{1}(TM_{8})=\pi^{*}\!\left[p_{1}(TB_{6})+\ell^{2}\right],$$

so

$$\pi_{*}p_{1}(TM_{8})=0.$$

Consequently, the fibre-integrated flux is insensitive to the gravitational shift,

$$\pi_{*}\mathfrak{q}=\pi_{*}\mathfrak{g}=\mathfrak{n}.$$

At fixed trial sources, the same base-class shift leaves the $X_{8}$ term unchanged. A change of charge family may nevertheless require re-expanding the classical mixing parameters, as explained in section 6.2. The gravitational anomaly (5.15), which depends only on $\mathfrak{n}$ and topology, is unaffected by this shift.

Restriction to the pole sections yields

$$\mathfrak{g}|_{B_{-}}=f_{-},\qquad\mathfrak{g}|_{B_{+}}=f_{+},$$

with

$$f_{+}=f_{-}+\ell\wedge\mathfrak{n}.$$

In the internal equivariant cohomology of the fibre action, the projective class restricts as

$$u_{B}|_{B_{-}}=0,\qquad u_{B}|_{B_{+}}=u_{\xi}+\ell.$$

Thus, the same representative gives

$$\widehat{\mathfrak{g}}|_{B_{+}}=f_{+}+u_{\xi}\mathfrak{n}.$$

Together, these restrictions specify a convenient reference lift of the magnetic class, which need not coincide with the supersymmetry polyform (A.4) in a fixed current basis. In section 4.3, we explain how a difference between the two lifts affects the trial anomaly and under which hypotheses its extremized value is unchanged.

The same projective description gives a useful flux–curvature identity without invoking the higher-derivative localization argument. The Gysin map obeys

$$\pi_{*}(1)=0,\qquad\pi_{*}(u_{B})=1,\qquad\pi_{*}(u_{B}^{m})=\ell^{m-1}\quad(m\geq 1).$$

For the real rank-two vertical tangent bundle $T_{\pi}$, one has

$$p_{1}(T_{\pi})=\ell^{2}.$$

Combining this relation with the Gysin identities gives the exact cohomological identity

$$\int_{M_{8}}\mathfrak{g}\wedge p_{1}(TM_{8})=\int_{B_{6}}\mathfrak{n}\wedge\left[p_{1}(TB_{6})+\ell^{2}\right].$$

The same result follows by applying fixed-section localization to the internal circle, where the two contributions proportional to $f_{-}$ cancel. Thus, (3.24) is an intrinsic projective-bundle identity, independent of the higher-derivative localization conjecture.

## 4 Leading anomaly and the Schur-complement mechanism

### 4.1 The Betti Chern–Simons pairing

Expand the three-form potential along harmonic two-forms $\eta_{I}$ of $M_{8}$, with $I$ indexing the resulting Abelian gauge fields $A^{I}$ in three dimensions,

$$C_{3}=A^{I}\wedge\eta_{I}+\cdots,$$

and write a general class as

$$\eta=\beta+s\,u_{B},\qquad\beta\in H^{2}(B_{6}).$$

With $s$ a real coefficient, the two-derivative Chern–Simons term determines the symmetric pairing

$$\mathcal{K}(\eta,\eta^{\prime})=\int_{M_{8}}\mathfrak{g}\wedge\eta\wedge\eta^{\prime}.$$

The fibre-integrated flux determines the cup-product map

$$\mathsf{L}_{\mathfrak{n}}:H^{2}(B_{6})\longrightarrow H^{4}(B_{6}),\qquad\beta\longmapsto\beta\wedge\mathfrak{n}.$$

Using (3.3) and (3.22), the pairing in

$$H^{2}(M_{8})=H^{2}(B_{6})\oplus\mathbb{R}\,u_{B}$$

has block form

$$\mathcal{K}=\begin{pmatrix}\mathsf{L}_{\mathfrak{n}}&f_{+}\\[2.84526pt] f_{+}^{\,T}&\displaystyle\int_{B_{6}}\ell\wedge f_{+}\end{pmatrix}.$$

Here and below, a cohomology class in the off-diagonal block denotes the corresponding Poincaré pairing with a base two-form.

Assume first that $\det\mathsf{L}_{\mathfrak{n}}\neq 0$ on the base sector under consideration, so that the inverse cup-product map exists. Define

$$a_{+}=\mathsf{L}_{\mathfrak{n}}^{-1}(f_{+}),$$

$$\mathsf{I}_{3}=\int_{B_{6}}\mathfrak{n}^{3},\qquad\mathsf{I}_{\pm}=\int_{B_{6}}\mathfrak{n}\wedge f_{\pm},\qquad J=\int_{B_{6}}a_{+}\wedge f_{-}.$$

From

$$f_{+}=f_{-}+\mathsf{L}_{\mathfrak{n}}\ell,$$

we obtain

$$\displaystyle\int_{B_{6}}\ell\wedge f_{+}-\int_{B_{6}}\mathsf{L}_{\mathfrak{n}}^{-1}(f_{+})\wedge f_{+} \displaystyle=-J.$$

Therefore

$$\det\mathcal{K}=-J\,\det\mathsf{L}_{\mathfrak{n}}.$$

The further condition $J\neq 0$ is logically separate from $\det\mathsf{L}_{\mathfrak{n}}\neq 0$. Together they are equivalent to $\det\mathcal{K}\neq 0$ in this splitting and are assumed whenever we invert the full Betti pairing. Thus, $-J$ is the Schur complement of the base block, and $J$ acquires a geometric role as the denominator controlling the elimination of the $C_{3}$-derived currents in the localization formula.

### 4.2 The compact cubic anomaly push-forward

To turn this pairing into the two-derivative trial anomaly, we use compact equivariant push-forward, with its normalization fixed by the eleven-dimensional Chern–Simons coupling rather than by a choice of supersymmetric filling.

The normalization

$$\mathfrak{G}=\frac{G_{4}}{(2\pi\ell_{\mathrm{p}})^{3}},\qquad 16\pi G_{11}=(2\pi)^{8}\ell_{\mathrm{p}}^{9},$$

gives the Euclidean cubic Chern–Simons term on an auxiliary twelve-dimensional characteristic-class extension $W_{12}$,

$$I_{E,\mathrm{cubic}}=2\pi i\int_{W_{12}}\frac{1}{6}\mathfrak{G}^{3}.$$

The background-source extension of the flux follows the inflow construction of [1, section 3]. Let $r=c_{1}(\mathcal{R})$ denote the trial R-symmetry class and let $x^{I}$ denote background classes for the vectors descending from $C_{3}$. Introduce

$$\widehat{\ell}=\ell+2r,$$

and write

$$\eta_{I}=\beta_{I}+s_{I}u_{B},\qquad A=f_{-}+x^{I}\beta_{I},\qquad B=\mathfrak{n}+x^{I}s_{I}.$$

We use the same symbol $u_{B}$ for the equivariant extension of the projective class, with the normal-line twist encoded by $\widehat{\ell}$. We choose the reference equivariant flux class

$$\widehat{\mathfrak{G}}=A+u_{B}B,\qquad u_{B}(u_{B}-\widehat{\ell})=0.$$

Here $\widehat{\ell}$ is understood as the Chern–Weil image of the equivariant first Chern class of the projective normal line. Before applying the Chern–Weil homomorphism, it contains the nonzero fibre weight of the canonical R-action, so the fixed-point Euler classes are invertible in the equivariant ring.

The reference lift and the supersymmetry lift give the same extremized anomaly provided their degree-two difference is represented in the retained Betti trial space and the source-free flux constraint holds. The argument is made explicit in section 4.3. In particular, setting $x=0$ here chooses a reference current, not necessarily the superconformal current selected by the Killing spinor.

At the two projective fixed sections, the restrictions are

$$\widehat{\mathfrak{G}}_{-}=A,\qquad\widehat{\mathfrak{G}}_{+}=A+\widehat{\ell}B,$$

and, with the projective orientation used throughout,

$$e_{\xi}(N_{-})=-\widehat{\ell},\qquad e_{\xi}(N_{+})=\widehat{\ell}.$$

The compact fixed-section sum is therefore

$$\displaystyle\mathcal{P} \displaystyle\equiv\sum_{\pm}\frac{1}{6}\frac{\widehat{\mathfrak{G}}_{\pm}^{3}}{e_{\xi}(N_{\pm})}$$

$$\displaystyle=\frac{(A+\widehat{\ell}B)^{3}-A^{3}}{6\widehat{\ell}}$$

$$\displaystyle=\frac{1}{2}A^{2}B+\frac{1}{2}\widehat{\ell}AB^{2}+\frac{1}{6}\widehat{\ell}^{2}B^{3}.$$

Notice that all inverse Euler classes have cancelled. Equation (4.19) is simultaneously the fixed-section localization formula and the projective Gysin push-forward

$$\mathcal{P}=\pi_{*}\left(\frac{1}{6}\widehat{\mathfrak{G}}^{3}\right).$$

This compact Gysin identity provides the cubic input to the Schur-complement calculation.

Define $\mathcal{P}_{4}=[\int_{B_{6}}\mathcal{P}]_{4}$, where the subscript selects external degree four. The Chern–Simons descent convention is

$$I_{E,\mathrm{CS}}=2\pi i\int_{W_{4}}I_{4},\qquad I_{4}^{(0)}=\mathcal{P}_{4}.$$

The relative sign of the cubic and $X_{8}$ terms is fixed in (2.2). The sign in the central-charge relation comes from the left-moving convention $c_{L}=-3k_{RR}$, as stated in (2.5).

Expanding (4.19) to external degree four gives

$$\mathcal{P}_{4}=\frac{2}{3}\mathsf{I}_{3}\,r^{2}+h_{I}\,rx^{I}+\frac{1}{2}\mathcal{K}_{IJ}x^{I}x^{J},$$

where $h_{I}$ denotes the R–Betti mixing coefficient along $\eta_{I}$, as specified by the linear functional

$$h(\beta+s\,u_{B})=\int_{B_{6}}\beta\wedge\mathfrak{n}^{2}+2s\mathsf{I}_{+}.$$

Thus, both the quadratic Betti pairing and the R–Betti mixing functional are components of the same compact cubic characteristic-class push-forward.

To form a trial R-current, we set

$$x^{I}=t^{I}r.$$

Since $I_{4}^{(0)}=\mathcal{P}_{4}$, the coefficient of $r^{2}$ in the boundary anomaly polynomial is

$$\frac{1}{2}k_{RR}^{\rm trial}=\frac{2}{3}\mathsf{I}_{3}+h^{T}t+\frac{1}{2}t^{T}\mathcal{K}t.$$

Using the left-moving relation (2.5), the leading trial central charge follows directly as

$$c_{\rm trial}^{(0)}(t)=-3\left[\frac{4}{3}\mathsf{I}_{3}+2h^{T}t+t^{T}\mathcal{K}t\right].$$

On the nonsingular branch with $\det\mathsf{L}_{\mathfrak{n}}\neq 0$ and $J\neq 0$, extremization gives

$$t_{*}=-\mathcal{K}^{-1}h.$$

Block inversion of (4.6) yields

$$(t_{*})_{B}=\frac{\mathsf{I}_{+}}{J},$$

and

$$h^{T}\mathcal{K}^{-1}h=\mathsf{I}_{3}-\frac{\mathsf{I}_{+}^{2}}{J}.$$

For the smooth compact source-free backgrounds, the integrated magnetic flux constraint, derived from the electric equation of motion in appendix A.2, is

$$\mathsf{I}_{+}+\mathsf{I}_{-}=0.$$

Substituting these identities into (4.26) gives

$$c^{(0)}=-\mathsf{I}_{3}+3\frac{\mathsf{I}_{+}\mathsf{I}_{-}}{J}.$$

Equation (4.31) reproduces the localized central charge in equation (4.46) of [10]. Our $\mathfrak{n}$ and $f_{\pm}$ correspond to its $n$ and $m_{\pm}$, while the twisting line bundle $\mathcal{L}$ is denoted $L$ there. Here the compact cubic anomaly supplies a trial-current derivation of the same expression. The intersection ring determines the anomaly matrix, and elimination of the Betti mixing parameters identifies $J$ as its Schur-complement denominator. The conditional relative interpretation in appendix E.2.3 requires a global filling, which is not used in this algebraic derivation. The compact trial anomaly thus already identifies the geometric origin of $J$ without this additional assumption.

### 4.3 Reference-current independence

The compact anomaly polynomial requires an equivariant lift of the magnetic flux. Two such lifts may differ by a term proportional to $r$ with an internal degree-two coefficient, as well as by a purely external four-form. When that coefficient belongs to the retained Betti trial space, its effect is a change of reference R-current that can be absorbed by a linear redefinition of trial sources. The purely external term drops out for the smooth compact source-free backgrounds used here because

$$\int_{M_{8}}\mathfrak{g}^{2}=\mathsf{I}_{-}+\mathsf{I}_{+}=0,\qquad X_{8}(TM_{8})=0\quad\hbox{in real cohomology}.$$

The detailed cohomological argument is given in appendix A.

The significance of this freedom is transparent in the gauge part of the trial anomaly,

$$I_{4,\mathrm{gauge}}=\frac{1}{2}k\,r^{2}+r\,b^{T}x+\frac{1}{2}x^{T}\mathcal{K}x.$$

For nondegenerate $\mathcal{K}$, changing the reference current alters $(k,b)$ but leaves the extremized coefficient

$$k-b^{T}\mathcal{K}^{-1}b$$

invariant. Consequently, it is the extremized anomaly, not its decomposition into “direct” and “mixed” terms, that has an invariant meaning. If further current directions are required, the truncated trial space alone does not establish reference-current independence. Within the stated Betti sector, however, the source-free condition and the assumption that the difference between lifts lies in the retained directions make the reference lift sufficient for both the cubic result and the order-$N$ correction. The Schur complement thereby identifies the extremized anomaly as the reference-independent quantity.

## 5 The $C_{3}\wedge X_{8}$ characteristic-class correction

### 5.1 Compact push-forward and the two fixed sections

The general cubic-plus-$X_{8}$ equivariant anomaly coupling is established in the inflow and relative-localization frameworks [1, 8]. Here we evaluate its $X_{8}$ term on the projective two-section geometry with the full retained Betti-source dependence. The unit-supercharge normalization gives

$$\widehat{\ell}=\ell+2r,\qquad p_{1}(T_{\pi})=\widehat{\ell}^{\,2}$$

(a spin characteristic-class extension realizing this gauging is described in appendix A). Use the flux lift $\widehat{\mathfrak{G}}=A+u_{B}B$ of (4.15)–(4.16). The correction is the external degree-four component of

$$I_{4}^{X_{8}}=\left[\int_{M_{8}}\widehat{\mathfrak{G}}\,\widehat{X}_{8}\right]_{4},$$

and the two factors are equivariantly closed, so ordinary compact localization applies. At the fixed sections, the normal roots are $\pm\widehat{\ell}$, while the base and external tangent bundles agree. Since Pontryagin polynomials depend only on even powers of the roots, their restrictions coincide and we obtain

$$s_{+}^{*}\widehat{X}_{8}=s_{-}^{*}\widehat{X}_{8}=\widehat{X}_{8,B}.$$

Using (4.17) and (4.18), the fixed-section sum gives

$$\pi_{*}\bigl(\widehat{\mathfrak{G}}\widehat{X}_{8}\bigr)=-\frac{A\widehat{X}_{8,B}}{\widehat{\ell}}+\frac{(A+\widehat{\ell}B)\widehat{X}_{8,B}}{\widehat{\ell}}=B\widehat{X}_{8,B}.$$

This identity makes the cancellation of the section flux and the base Betti components in $A$ manifest before extremization. What remains is the equivariant fibre integral $B=\mathfrak{n}+\sum_{I}s_{I}x^{I}$, so that section-flux dependence enters the final answer only through the classical mixing parameters.

The same argument applies to an oriented $S^{2}$ fibration with exactly two fixed sections, dual equivariant normal lines with roots $\pm\alpha$, and an equivariant class $\widehat{\Psi}$ with equal section restrictions $\widehat{\Psi}_{B}$. For any equivariant class $\widehat{\Gamma}$,

$$\pi_{*}(\widehat{\Gamma}\widehat{\Psi})=\frac{s_{+}^{*}\widehat{\Gamma}-s_{-}^{*}\widehat{\Gamma}}{\alpha}\widehat{\Psi}_{B}=(\pi_{*}\widehat{\Gamma})\widehat{\Psi}_{B}.$$

This is the two-section form of the Berline–Vergne–Atiyah–Bott (BVAB) localization formula [13, 14]. The internal $X_{8}$ restriction is already given by (3.11), with $a_{\xi}=\alpha$. For additional fixed components, unequal restrictions or orbifold weights, the localization sum must be adapted accordingly. For the projective geometries considered here, (5.5) reduces the full fixed-section calculation to a single fibre-integrated class.

### 5.2 External-degree expansion and direct fibre evaluation

Set

$$b=p_{1}(TB_{6}),\qquad p=p_{1}(TW_{4}),\qquad a=\ell+2r.$$

For

$$TW_{12}^{\rm top}\simeq TB_{6}\oplus TW_{4}\oplus T_{\pi}$$

at the level of stable characteristic classes, the Whitney formulae give

$$p_{1}=b+p+a^{2},$$

$$p_{2}=p_{2}(B_{6})+p_{2}(W_{4})+bp+(b+p)a^{2}.$$

Expanding (1.1), the pieces needed for a two-dimensional anomaly polynomial are

$$[X_{8}]_{B_{6}^{4}\,W_{4}^{4}}=-\frac{1}{96}(b+\ell^{2})p+\frac{1}{24}(3\ell^{2}-b)r^{2},$$

and

$$[X_{8}]_{B_{6}^{6}\,W_{4}^{2}}=\frac{1}{24}\ell(\ell^{2}-b)r.$$

These are the internal and external degree components that enter the compact push-forward.

Including Betti backgrounds $x^{I}$ associated with

$$\eta_{I}=\beta_{I}+s_{I}u_{B},$$

the $C_{3}X_{8}$ sector therefore produces the four-form anomaly polynomial

$$\displaystyle I_{4}^{X_{8}}={} \displaystyle\frac{1}{24}\left[\int_{B_{6}}\mathfrak{n}(3\ell^{2}-b)\right]r^{2}-\frac{1}{96}\left[\int_{B_{6}}\mathfrak{n}(b+\ell^{2})\right]p$$

$$\displaystyle+\frac{1}{24}\left[\int_{B_{6}}\ell(\ell^{2}-b)\right]r\sum_{I}s_{I}x^{I}.$$

The coefficients use the normalization of (2.2).

Using (2.3), (2.4) and (2.5), the direct correction to the supersymmetric, left-moving central charge in the projective orientation is

$$\delta c_{L,\rm dir}=-\frac{1}{4}\int_{B_{6}}\mathfrak{n}(3\ell^{2}-b),$$

while the gravitational anomaly is

$$\delta(c_{L}-c_{R})=-\frac{1}{4}\int_{B_{6}}\mathfrak{n}(b+\ell^{2}).$$

Equation (5.15) agrees with equation (4.49) of [10] in the same left-moving supersymmetry convention. The direct R-symmetry correction (5.14) is not part of that comparison. The mixed correction drops out of the left–right difference, which is also insensitive to the projective flux-quantization shift because $\mathfrak{n}=\pi_{*}\mathfrak{q}$. The corresponding mixed R–Betti anomalies are

$$\delta k_{RI}^{X_{8}}=\frac{s_{I}}{24}\int_{B_{6}}\ell(\ell^{2}-b),\qquad\delta k_{IJ}^{X_{8}}=0,$$

and the absence of a Betti–Betti term follows directly from the linearity of $C_{3}\wedge X_{8}$ in $C_{3}$. The three terms in (5.13) therefore have distinct roles. The $r^{2}$ term gives a direct R-anomaly, the $rx^{I}$ term corrects the central charge after classical mixing is inserted, and the $p_{1}(TW_{4})$ term fixes the left–right difference independently of mixing.

These coefficients are exact for the specified $C_{3}\wedge X_{8}$ characteristic-class term. Their relation to the complete CFT anomaly is examined in section 6.4.

The fixed-section result can also be checked by direct fibre integration within the same characteristic-class theory. Explicit Chern–Weil representatives for the projective generator and the vertical tangent class reproduce (5.16) without using the fixed-section sum. Both methods evaluate the same coupling with the same flux lift and source normalization. On the closed test space with $B_{6}=(\mathbb{CP}^{1})^{3}$ and unit fibre Betti source, the resulting characteristic number is

$$\delta k_{RB}^{X_{8}}=2.$$

For a smooth projective threefold base with $\ell=c_{1}(TB_{6})$, the same coefficient has the index form

$$\delta k_{R\eta}^{X_{8}}=2s\,\chi(B_{6},\mathcal{O}_{B_{6}}).$$

Here $\chi(B_{6},\mathcal{O}_{B_{6}})$ is the holomorphic Euler characteristic of the base. This gives a topological interpretation of the mixed coefficient, further developed through the explicit representatives, a closed twelve-dimensional test and a Riemann–Roch reduction in appendix A.4. The fixed-section sum, direct fibre integral and closed characteristic-number test therefore give mutually consistent evaluations of the same mixed $X_{8}$ coefficient. These are checks internal to the chosen characteristic coupling, not separate absolute normalization measurements.

## 6 Extremization through order $N$

We now combine the cubic and $X_{8}$ coefficients and extremize the resulting quadratic anomaly polynomial.

### 6.1 Block form of the trial anomaly

To formulate extremization in a way that accommodates additional currents, let $\mathcal{S}$ be the space of geometric Abelian trial sources, containing the reference R-symmetry and any geometric flavour symmetries that are present. We denote by $\mathcal{B}$ the vector space of Betti-current directions associated with Abelian gauge fields descending from $C_{3}$ on the relevant subspace of $H^{2}(M_{8};\mathbb{R})$, and write the degree-two background sources as

$$u\in\mathcal{S}\otimes H^{2}(W_{4}),\qquad x\in\mathcal{B}\otimes H^{2}(W_{4}).$$

The collective geometric source $u$ is distinct from the projective class $u_{B}$ and the equivariant parameter $u_{\xi}$.

The gauge part of the trial anomaly polynomial has the block form

$$\displaystyle I_{4,\rm gauge}^{\rm trial}={} \displaystyle\frac{1}{2}\langle u,\mathbb{A}\,u\rangle+\langle u,\mathbb{B}\,x\rangle+\frac{1}{2}\mathcal{K}(x,x),$$

or equivalently

$$I_{4,\rm gauge}^{\rm trial}=\frac{1}{2}\begin{pmatrix}u&x\end{pmatrix}\begin{pmatrix}\mathbb{A}&\mathbb{B}\\ \mathbb{B}^{T}&\mathcal{K}\end{pmatrix}\begin{pmatrix}u\\ x\end{pmatrix}.$$

Here $\mathcal{K}$ is the $C_{3}$-derived Chern–Simons pairing of section 4. The maps $\mathbb{A}$ and $\mathbb{B}$ collect, respectively, the pure geometric and mixed geometric–Betti anomalies.

When the pairing $\mathcal{K}$ is nondegenerate on the trial Betti sector, the stationarity equations can be solved explicitly for $x$, giving

$$x_{*}=-\mathcal{K}^{-1}\mathbb{B}^{T}u.$$

Substitution into (6.2) yields the effective geometric anomaly matrix

$$\mathbb{A}_{\rm eff}=\mathbb{A}-\mathbb{B}\mathcal{K}^{-1}\mathbb{B}^{T}.$$

This Schur complement is independent of the basis chosen for the Betti currents.

### 6.2 Large-flux expansion and choice of charge family

We organize the derivative expansion by scaling the *unshifted* magnetic flux,

$$\mathfrak{g}(N)=N\mathfrak{g}_{0},$$

with topology, normalized flux and current basis fixed. The source-free projective backgrounds obey $\int_{M_{8}}\mathfrak{g}^{2}=0$, and this constraint is preserved by (6.6). Put $\Delta=p_{1}(TM_{8})/4$. The associated shifted charges form the affine family

$$\mathfrak{q}(N)=N\mathfrak{g}_{0}-\Delta.$$

Flux quantization restricts $N$ to those values for which this class is integral. In the curve-product geometries considered below, $\Delta$ is itself integral, so an integral $\mathfrak{g}_{0}$ generates integral shifted charges for every positive integer $N$. This statement concerns the charge lattice and does not replace the existence and regularity analysis required for the seed background.

A ray of shifted integral charges would instead have

$$\mathfrak{q}(N)=N\mathfrak{q}_{0},\qquad\mathfrak{g}(N)=N\mathfrak{q}_{0}+\Delta.$$

Such a ray need not preserve the source-free flux constraint. Since $\Delta$ is pulled back from the six-dimensional base, $\Delta^{2}=0$, and

$$\int_{M_{8}}\mathfrak{g}(N)^{2}=N^{2}\int_{M_{8}}\mathfrak{q}_{0}^{2}+2N\int_{M_{8}}\mathfrak{q}_{0}\Delta.$$

For a complete shifted-charge ray to satisfy the source-free condition, both coefficients in (6.9) must vanish separately. Such a ray has additional restrictions, including on its retained gravitational anomaly. Appendix B.1 gives the explicit examples and explains why derivatives of the leading formula taken transverse to the constraint locus do not define physical charge-family corrections. We use the unshifted-flux family (6.6) with shifted quantization imposed through (6.7) throughout the large-flux calculation.

For the two characteristic terms retained in this paper, the scaling is particularly simple. The cubic term gives an exactly linear Betti block, while $C_{3}\wedge X_{8}$ is linear in the Betti backgrounds and produces no Betti–Betti correction. Accordingly,

$$\mathcal{K}=N\mathcal{K}_{1},\qquad\mathbb{A}=N^{3}\mathbb{A}_{3}+N\mathbb{A}_{1},\qquad\mathbb{B}=N^{2}\mathbb{B}_{2}+\mathbb{B}_{0}.$$

The Schur complement therefore has the expansion

$$\displaystyle\mathbb{A}_{\rm eff}={} \displaystyle N^{3}\left(\mathbb{A}_{3}-\mathbb{B}_{2}\mathcal{K}_{1}^{-1}\mathbb{B}_{2}^{T}\right)$$

$$\displaystyle+N\left(\mathbb{A}_{1}-\mathbb{B}_{0}\mathcal{K}_{1}^{-1}\mathbb{B}_{2}^{T}-\mathbb{B}_{2}\mathcal{K}_{1}^{-1}\mathbb{B}_{0}^{T}\right)+O(N^{-1}).$$

The Schur-complement expansion shows that higher-derivative effects displace the normalized mixing parameters only at relative order $N^{-2}$. Since the leading trial anomaly is stationary, this displacement first changes its extremized value at order $N^{-1}$. Thus, the entire order-$N$ correction is obtained by evaluating the $X_{8}$ anomaly at the *classical* extremum. For the retained central charges along the unshifted-flux ray, this gives

$$\displaystyle c_{L}^{\rm ret} \displaystyle=N^{3}c_{L}^{(0)}+Nc_{L}^{(1)}+O(N^{-1}),$$

$$\displaystyle c_{R}^{\rm ret} \displaystyle=N^{3}c_{L}^{(0)}+Nc_{R}^{(1)}+O(N^{-1}),$$

where $c_{L}^{(0)}=c^{(0)}(\mathfrak{g}_{0})$. This uses the fixed charge family described above and a nondegenerate leading Hessian. Appendix B extends the argument to a general block expansion, including a possible $N^{-1}\mathcal{K}_{-1}$ term. In the retained projective sector, the stationarity of the leading anomaly is what makes the classical extremum sufficient for the entire order-$N$ result.

### 6.3 Specialization to the projective R–Betti sector

We now take $\mathcal{S}$ to be one-dimensional and generated by the reference R-symmetry background $r$. Write

$$\mathfrak{n}=N\,\mathfrak{n}_{0},\qquad f_{\pm}=N\,f_{\pm,0}.$$

Then

$$\mathsf{I}_{3}=N^{3}\mathsf{I}_{3,0},\qquad\mathsf{I}_{\pm}=N^{2}\mathsf{I}_{\pm,0},\qquad J=NJ_{0}.$$

For $\eta\in\mathcal{B}$, define its fibre coefficient invariantly by

$$s(\eta)=\pi_{*}\eta\in H^{0}(B_{6}).$$

In the projective splitting $\eta=\beta+s\,u_{B}$ this is simply the coefficient $s$. The leading Betti pairing and R–Betti mixing functional are

$$\mathcal{K}=N\mathcal{K}_{1},\qquad h=N^{2}h_{2},$$

with

$$h_{2}(\beta+s\,u_{B})=\int_{B_{6}}\beta\,\mathfrak{n}_{0}^{2}+2s\mathsf{I}_{+,0}.$$

Introduce the characteristic numbers

$$\displaystyle A_{0} \displaystyle=\int_{B_{6}}\mathfrak{n}_{0}\left(3\ell^{2}-p_{1}(TB_{6})\right),$$

$$\displaystyle T \displaystyle=\int_{B_{6}}\ell\left(\ell^{2}-p_{1}(TB_{6})\right),$$

$$\displaystyle G_{0} \displaystyle=\int_{B_{6}}\mathfrak{n}_{0}\left(\ell^{2}+p_{1}(TB_{6})\right).$$

The pure R-symmetry entries of the signed anomaly matrix are

$$\mathsf{a}_{3}=\frac{4}{3}\mathsf{I}_{3,0},\qquad\mathsf{a}_{1}=\frac{1}{12}A_{0},$$

while the $X_{8}$ mixed R–Betti functional is

$$m_{0}(\eta)=\frac{s(\eta)}{24}\,T.$$

It is convenient to rescale the Betti mixing parameter according to

$$x=N\,\tau\,r,\qquad\tau\in\mathcal{B}.$$

The signed trial R-anomaly then becomes

$$\displaystyle k_{RR}^{\rm trial}(\tau)={} \displaystyle N^{3}\left[\mathsf{a}_{3}+2h_{2}(\tau)+\mathcal{K}_{1}(\tau,\tau)\right]$$

$$\displaystyle+N\left[\mathsf{a}_{1}+2m_{0}(\tau)\right]+O(N^{-1}).$$

The classical extremum is

$$\tau_{0}=-\mathcal{K}_{1}^{-1}h_{2}.$$

In particular, its projective fibre component is

$$s(\tau_{0})=\frac{\mathsf{I}_{+,0}}{J_{0}}.$$

The effective signed R-anomaly through order $N$ is therefore

$$\displaystyle k_{RR}^{\rm eff}={} \displaystyle N^{3}\left[\mathsf{a}_{3}-h_{2}\mathcal{K}_{1}^{-1}h_{2}\right]$$

$$\displaystyle+N\left[\mathsf{a}_{1}-2m_{0}\left(\mathcal{K}_{1}^{-1}h_{2}\right)\right]+O(N^{-1}).$$

Equations (4.29) and (4.30), applied to the normalized flux, give

$$c_{L}^{(0)}=-\mathsf{I}_{3,0}+3\frac{\mathsf{I}_{+,0}\mathsf{I}_{-,0}}{J_{0}}.$$

The order-$N$ term in (6.25) evaluates the $X_{8}$ anomaly along that classical direction.

At order $N$, equations (6.20) and (6.24) give

$$c_{L}^{(1)}=-\frac{1}{4}\left[A_{0}+\frac{\mathsf{I}_{+,0}}{J_{0}}T\right].$$

The second term represents R–Betti mixing in the reference-current basis (4.16), although it is only the sum with the direct contribution, evaluated at the extremum, that is invariant under the reference-current changes discussed in section 4.3.

The gravitational anomaly follows from

$$k_{\rm grav}^{(1)}=\frac{1}{4}G_{0},\qquad k_{\rm grav}=c_{R}-c_{L},$$

and therefore

$$c_{R}^{(1)}=-\frac{1}{2}\int_{B_{6}}\mathfrak{n}_{0}\left(\ell^{2}-p_{1}(TB_{6})\right)-\frac{1}{4}\frac{\mathsf{I}_{+,0}}{J_{0}}T.$$

Restoring the overall flux parameter on the unshifted ray, the retained sector gives

$$\displaystyle c_{L}^{\rm ret} \displaystyle=N^{3}c_{L}^{(0)}+Nc_{L}^{(1)}+O(N^{-1}),$$

$$\displaystyle c_{R}^{\rm ret} \displaystyle=N^{3}c_{L}^{(0)}+Nc_{R}^{(1)}+O(N^{-1}).$$

The remainder $O(N^{-1})$ in these formulae refers to extremization of the retained local polynomial, not to the combined effect of all possible CFT anomaly sectors. For the same $N^{3}$ and $N$ coefficients to describe the full central charges with an $O(N^{0})$ remainder, omitted sectors would have to modify both the extremized R-anomaly and the gravitational anomaly by at most $O(N^{0})$. This cannot be inferred merely from an order-one coefficient in the fixed Betti basis, since the mixing coefficients themselves grow with $N$, as discussed in section 6.4. The wrapped-M5 tensor subtraction considered below has an $O(N^{0})$ effect because its geometric mixing parameter remains bounded. Independently of this qualification, the cubic term has no gravitational anomaly, and the retained sector therefore predicts the mixing-independent difference

$$c_{R}^{\rm ret}-c_{L}^{\rm ret}=\frac{N}{4}G_{0}.$$

The results in (6.3), (6.11) and (6.30) can thus be viewed as a single signed anomaly matrix containing both the $N^{3}$ and $N$ data. Eliminating the $C_{3}$-derived currents by its Schur complement is precisely the algebraic operation that implements holographic $c$-extremization in this sector.

The inverse-matrix formulae assume both that the trial current sector is complete and that its leading Betti block is invertible, which, when $\mathsf{L}_{\mathfrak{n}}$ is invertible, requires $J\neq 0$. All three curve-product examples satisfy this condition, while the MSW specialization in section 8 illustrates how a decoupled null direction can instead be handled directly in the uneliminated polynomial.

### 6.4 Power counting for omitted anomaly sectors

The anomaly polynomial retained here captures the contributions of the two specified eleven-dimensional couplings, but identifying it with the anomaly of the interacting CFT also requires control over quantum and decoupled sectors in the same current basis, as in the general inflow framework [1]. The issue is particularly consequential for the projective examples because their Betti mixing coefficients grow as $O(N)$.

Write the retained gauge polynomial as $kr^{2}/2+rb^{T}x+x^{T}\mathcal{K}x/2$, and let $t=-\mathcal{K}^{-1}b$ be its extremum. In the projective sector, $b=h+m$, where $h=O(N^{2})$ and $m=O(1)$, so $t=N\tau_{0}+O(N^{-1})$. Suppose an omitted sector in this same trial space changes the blocks by $\delta k$, $\delta b$ and $\delta\mathcal{K}$. Differentiating the Schur complement gives

$$\delta k_{RR}^{\rm eff}=\delta k+2t^{T}\delta b+t^{T}\delta\mathcal{K}t\qquad\text{to first order in the omitted blocks}.$$

These contractions show how a seemingly small omitted anomaly can be amplified by mixing. An $O(1)$ mixed coefficient may contribute at $O(N)$, an $O(1)$ Betti–Betti coefficient at $O(N^{2})$, and even an $O(N^{-1})$ Betti–Betti term may affect the order-$N$ answer, as confirmed by the general expansion in appendix B.2. The estimates identify potential effects rather than establishing that any particular omitted sector occurs in these backgrounds.

The displacement of the extremum can be included exactly, namely, setting $d=\delta b+\delta\mathcal{K}t$ and assuming $\mathcal{K}+\delta\mathcal{K}$ is invertible, then completing the square gives

$$\displaystyle k_{RR,\rm full}^{\rm eff}-k_{RR,\rm ret}^{\rm eff}={} \displaystyle\delta k+2t^{T}\delta b+t^{T}\delta\mathcal{K}t$$

$$\displaystyle-d^{T}(\mathcal{K}+\delta\mathcal{K})^{-1}d.$$

In particular, the final term shows that an $O(1)$ correction to the Betti block can generate an additional $O(N)$ contribution even beyond first order in the omitted blocks. A first-order test alone would therefore not control the claimed accuracy.

A sufficient, though not necessary, set of bounds for an $O(N^{0})$ central-charge remainder is

$$\delta k=O(1),\qquad\delta b=O(N^{-1}),\qquad\delta\mathcal{K}=O(N^{-2}),\qquad\delta k_{\rm grav}=O(1),$$

in the fixed basis along the nondegenerate unshifted ray, under which the last term of (6.33) is $O(N^{-3})$. Larger omitted blocks could also be harmless if their contractions with the extremal direction vanished or cancelled, although establishing this would require further information. Since the necessary control is not available for all possible sectors, our corrections remain retained-sector predictions rather than full CFT results through order $N$. The exact identity (6.33), together with the gravitational anomaly, provides a precise diagnostic within a specified trial sector and identifies the estimates that must be revisited if additional currents enlarge that sector.

### 6.5 Trial-current sector and boundary assumptions

For a superconformal interpretation we assume that the boundary theory is a unitary two-dimensional $\mathcal{N}=(2,0)$ SCFT with a normalizable conformally invariant vacuum, so that the standard $c$-extremization argument applies [3, section 2 and appendix C]. We also require a reference R-current assigning unit charge to the preserved supercharge, flavour currents under which that supercharge is neutral, and a trial space containing every Abelian infrared global current capable of R-mixing, without an additional accidental mixing symmetry. Finally, the retained bulk gauge fields must admit supersymmetric boundary conditions for which the appropriate chiral boundary components act as nondynamical sources for those global currents.

The boundary-condition hypothesis specifies which boundary theory is being considered, rather than following automatically from invertibility of the bulk Chern–Simons pairing. That pairing does not, by itself, construct a supersymmetric boundary completion or establish vacuum normalizability and completeness of the infrared current sector. In the Maxwell–Chern–Simons description, the conserved current is associated with the flat sector, whereas the propagating mode corresponds to a different operator [3, section 4]. Appendix B.3 discusses the corresponding boundary prescription and signed levels.

Under these assumptions, extremizing the *complete* boundary anomaly selects the superconformal R-current. Invertibility of the bulk Betti pairing only makes the retained algebraic extremization well defined, and does not establish the physical completeness of that current sector. The order-$N$ formulae derived here give the exact contribution of the specified characteristic-class terms. Identifying them with the full CFT coefficients also requires control of the omitted sectors described in section 6.4.

For the three product-of-curves examples below, the harmonic-form and geometric-isometry candidates can be checked explicitly. Harmonic two-forms built from $H^{1}(C_{i})\otimes H^{1}(C_{j})$ are orthogonal to the R/factor/fibre sector and have nondegenerate Chern–Simons blocks for the quoted fluxes. Their stationary mixing coefficients therefore vanish uniquely. Continuous torus translations are flux-obstructed whenever the corresponding magnetic period is nonzero. The factor/fibre block is nondegenerate as well because $N_{1}N_{2}N_{3}\neq 0$ and $J\neq 0$ in all three examples.

These checks support the chosen bulk trial space for the explicit backgrounds, although the boundary-theory assumptions remain necessary. The Künneth decomposition, block determinants and torus-flux obstruction are worked out in appendix B.3, where they establish nondegeneracy and decoupling for the additional bulk current sectors examined here.

## 7 Wrapped-M5 calibration

The wrapped-M5 $S^{4}$ bundle provides a calibration against the known field-theory anomalies [3, 15]. Its normal-bundle and global-angular-form treatment follows the foundational fivebrane inflow framework [16, 1]. The comparison checks the relative gauge and gravitational coefficients of the cubic and $C_{3}\wedge X_{8}$ terms, together with subleading extremization, on a topology whose flavour current is geometric rather than Betti. It does not constitute a second evaluation of the projective R–Betti coefficient, which was checked in section 5.2.

### 7.1 Six-dimensional anomaly and twist

Let $T$ be the tangent bundle of the six-dimensional M5 worldvolume and $\mathcal{N}$ its rank-five real normal bundle. The anomaly polynomial of a single free tensor multiplet is

$$I_{8}[1]=\frac{1}{48}\left[p_{2}(\mathcal{N})-p_{2}(T)+\frac{1}{4}\left(p_{1}(T)-p_{1}(\mathcal{N})\right)^{2}\right],$$

For the interacting $A_{N-1}$ theory associated with a stack of $N$ M5-branes, the anomaly is $(N-1)I_{8}[1]+(N^{3}-N)p_{2}(\mathcal{N})/24$. The Whitney formula for $X_{8}$ rewrites this as

$$I_{8}[A_{N-1}]=\frac{N^{3}}{24}p_{2}(\mathcal{N})+NX_{8}(T\oplus\mathcal{N})-I_{8}[1].$$

The final term removes the free centre-of-mass tensor, leaving the interacting theory whose M5-branes wrap a compact Kähler surface $M_{4}$. The symbol $\chi$ will denote its topological Euler characteristic. We use the notation

$$c=c_{1}(TM_{4}),\quad P_{1}=\int_{M_{4}}p_{1}(TM_{4}),\quad\chi=\int_{M_{4}}c_{2}(TM_{4}),\quad C=\int_{M_{4}}c^{2}=P_{1}+2\chi.$$

Let $r$ and $f$ be the first Chern classes of independent R-symmetry and flavour background line bundles. The parameter $z$ measures the relative twist of the two complex normal directions, whose Chern roots are

$$\displaystyle n_{A} \displaystyle=-\frac{1+z}{2}\,c+r+f,$$

$$\displaystyle n_{B} \displaystyle=-\frac{1-z}{2}\,c+r-f.$$

The sum $n_{A}+n_{B}=-c+2r$ shows that the internal normal-bundle contribution cancels $c=c_{1}(TM_{4})$ in the supersymmetric twist, while integrality of the two normal line bundles restricts $z$. The resulting normal Pontryagin classes are $p_{1}(\mathcal{N})=n_{A}^{2}+n_{B}^{2}$ and $p_{2}(\mathcal{N})=n_{A}^{2}n_{B}^{2}$, and a trial R-current is introduced by setting $f=\epsilon r$.

### 7.2 Bulk reduction and the trial anomaly

Let $Z_{8}=M_{4}\times W_{4}$, and let $\rho:S(\mathcal{N})\to Z_{8}$ be the projection of the associated four-sphere bundle, where $\mathcal{N}=\mathbb{R}\oplus(\mathcal{L}_{A})_{\mathbb{R}}\oplus(\mathcal{L}_{B})_{\mathbb{R}}$ and $(\mathcal{L}_{A,B})_{\mathbb{R}}$ denote the underlying oriented real two-plane bundles of complex lines with $c_{1}(\mathcal{L}_{A})=n_{A}$ and $c_{1}(\mathcal{L}_{B})=n_{B}$. We use the normalized global angular class $e_{4}$ with $\int_{S^{4}}e_{4}=2$ and take $\widehat{\mathfrak{G}}_{S^{4}}=Ne_{4}/2$. The angular-form identities give

$$\rho_{*}\!\left(\frac{1}{6}\widehat{\mathfrak{G}}_{S^{4}}^{\,3}\right)=\frac{N^{3}}{24}p_{2}(\mathcal{N}),\qquad\rho_{*}\!\left(\widehat{\mathfrak{G}}_{S^{4}}\widehat{X}_{8}\right)=NX_{8}(TZ_{8}\oplus\mathcal{N}).$$

The space $Z_{8}$ supports the internal and external sources (the derivation and coefficient table can be found in appendix C). Reducing the field-theory polynomial gives $I_{4}=N^{3}I_{4}^{(3)}+NI_{4}^{(1)}-\int_{M_{4}}I_{8}[1]$, with

$$I_{4}^{(3)}=\frac{C}{48}\left[(3-z^{2})r^{2}-4z\,rf+(3z^{2}-1)f^{2}\right],$$

$$\displaystyle I_{4}^{(1)}={} \displaystyle\frac{1}{48}\left[(Cz^{2}-P_{1})r^{2}+4Cz\,rf+2\chi f^{2}\right]$$

$$\displaystyle-\frac{1}{192}\left[Cz^{2}+3P_{1}+2\chi\right]p_{1}(TW_{4}).$$

Appendix C derives the same four coefficients directly from the sphere bundle. The resulting equality with the field-theory polynomial, before extremization and up to the free tensor subtraction, is

$$I_{4,\mathrm{bulk}}=N^{3}I_{4}^{(3)}+NI_{4}^{(1)},\qquad I_{4}-I_{4,\mathrm{bulk}}=-\int_{M_{4}}I_{8}[1].$$

In particular,

$$(k_{FF})^{(1)}=\frac{\chi}{12},\qquad k_{\rm grav}^{(1)}=\frac{Cz^{2}+3P_{1}+2\chi}{8}.$$

A flavour–flavour term is allowed here because $f$ couples to a geometric symmetry within $SO(5)_{R}$, not to a $C_{3}$-derived Betti current. Indeed, $H^{2}(S^{4})=0$, so the sphere bundle has no counterpart of the projective fibre class.

### 7.3 Extremization and the finite-$N$ comparison

In the right-moving convention of [3], $c_{R}^{\rm trial}=3k_{RR}^{\rm trial}$. Setting $f=\epsilon r$ gives

$$c_{R}^{\rm trial}=N^{3}\mathcal{C}_{0}(\epsilon)+N\mathcal{C}_{1}(\epsilon)+O(N^{0}),$$

$$\mathcal{C}_{0}(\epsilon)=\frac{C}{8}\left[3-z^{2}-4z\epsilon+(3z^{2}-1)\epsilon^{2}\right],$$

$$\mathcal{C}_{1}(\epsilon)=\frac{1}{8}\left[Cz^{2}-P_{1}+4Cz\epsilon+2\chi\epsilon^{2}\right].$$

These are the $N^{3}$ and $N$ coefficients of equation (6.6) of [3], with $d_{G}h_{G}=N^{3}-N$ and $r_{G}=N-1$. For $C(3z^{2}-1)\neq 0$, the leading extremum is

$$\epsilon_{0}=\frac{2z}{3z^{2}-1}.$$

Stationarity then gives

$$c_{R}=N^{3}\mathcal{C}_{0}(\epsilon_{0})+N\mathcal{C}_{1}(\epsilon_{0})+O(N^{0}),$$

The $2\chi\epsilon_{0}^{2}$ term in $\mathcal{C}_{1}$ includes the geometric flavour–flavour anomaly. For $N>1$ and a nonzero denominator, the exact interacting-theory extremum, including the tensor subtraction, is

$$\epsilon_{*}=\frac{2z\,N(N+1)C}{C(3z^{2}-1)(N^{2}+N+1)+2\chi}.$$

This is equation (6.7) of [3]. Its expansion is

$$\displaystyle\epsilon_{*}={} \displaystyle\frac{2z}{3z^{2}-1}$$

$$\displaystyle-\frac{1}{N^{2}}\frac{2z}{3z^{2}-1}\left[1+\frac{2\chi}{C(3z^{2}-1)}\right]+O(N^{-3}).$$

The exact expression therefore confirms both the $N^{-2}$ displacement of the mixing parameter and the rule that the order-$N$ term can be evaluated at the leading extremum. The particularly simple specialization $z=0$ with $C\neq 0$ gives

$$\delta c_{R}=-\frac{N}{8}P_{1},\qquad c_{R}-c_{L}=\frac{N}{8}\left(3P_{1}+2\chi\right)+O(N^{0}).$$

This also agrees with the subleading structure of the higher-derivative wrapped-M5 reductions in [15].

## 8 The Calabi–Yau product and the MSW string

The MSW string provides an interesting complementary test in which the projective Betti pairing becomes degenerate. Let $B_{6}=Y_{3}$ be a compact Calabi–Yau threefold with holonomy $SU(3)$, and let $P$ be an integral ample divisor class. In the magnetic-string construction of [17], the geometric and flux data are

$$M_{8}=S^{2}\times Y_{3},\qquad\ell=0,\qquad\mathfrak{n}=-P,\qquad f_{+}=f_{-}=0.$$

The charge and chirality conventions are those of [10, section 4.4]. In particular, $(c_{L},c_{R})_{\rm here}=(c_{R},c_{L})_{\rm MSW}$. One may take a sufficiently large multiple of $P$ to obtain a smooth very ample representative in the standard wrapped-brane regime.

Since $\mathsf{I}_{\pm}=J=0$ in this limit, the expressions involving $\mathsf{I}_{+}/J$ are undefined and cannot be used by continuity alone. The appropriate starting point is instead the uneliminated trial polynomial (4.22), whose pairing and mixing functional on $H^{2}(M_{8})=H^{2}(Y_{3})\oplus\mathbb{R}u_{B}$ take the form

$$\mathcal{K}=\begin{pmatrix}\mathsf{L}_{\mathfrak{n}}&0\\ 0&0\end{pmatrix},\qquad h=(\mathfrak{n}^{2},0).$$

Hard Lefschetz makes $\mathsf{L}_{\mathfrak{n}}$ invertible on the base sector since $-\mathfrak{n}=P$ is a Kähler class. Writing the trial mixing class as $\beta+su_{B}$, stationarity gives

$$\beta_{*}=-\mathfrak{n},\qquad k_{RR}^{(0)}=\frac{1}{3}\int_{Y_{3}}\mathfrak{n}^{3},\qquad c^{(0)}=-\int_{Y_{3}}\mathfrak{n}^{3}.$$

Although the retained anomaly does not depend on $s$, the null fibre direction leaves the corresponding trial-current component undetermined, and its boundary treatment cannot be inferred from this stationarity calculation. In the MSW theory the supersymmetric R-current is the unit-supercharge Cartan of the enhanced $SU(2)$ R-symmetry. Choosing $s=0$ at the base extremum then gives $\widehat{\mathfrak{G}}=\mathfrak{n}(u_{B}-r)$, in agreement with the symmetric angular-flux lift on $S^{2}$.

Since $b=p_{1}(Y_{3})=-2c_{2}(Y_{3})$ and $\ell=0$, the mixed $X_{8}$ functional vanishes. Directly from (5.13),

$$I_{4}^{X_{8}}=-\frac{1}{24}\left(\int_{Y_{3}}\mathfrak{n}b\right)r^{2}-\frac{1}{96}\left(\int_{Y_{3}}\mathfrak{n}b\right)p.$$

Thus, $\delta c_{L}=\tfrac{1}{4}\int\mathfrak{n}b$ and $\delta c_{R}=\tfrac{1}{2}\int\mathfrak{n}b$. With $P^{3}=\int_{Y_{3}}P^{3}$ and $c_{2}\cdot P=\int_{Y_{3}}c_{2}(Y_{3})P$, the result is

$$c_{L}^{\rm ret}=P^{3}+\frac{1}{2}c_{2}\cdot P,\qquad c_{R}^{\rm ret}=P^{3}+c_{2}\cdot P.$$

With the stated exchange of chiralities and $P^{3}=6D$, these expressions reproduce equations (3.14)–(3.15) of [17]. Along $P=NP_{0}$, they exhibit the expected $N^{3}$ and $N$ scaling, thereby checking the cubic, direct R-symmetry and gravitational coefficients against the known MSW result. The mixed R–Betti term vanishes in this specialization, so it is not tested by the MSW comparison. Instead, the example demonstrates that the original anomaly polynomial continues to yield the correct central charges when a decoupled null block makes the inverse-block ratio $\mathsf{I}_{+}/J$ undefined.

## 9 Curve products and projective examples

### 9.1 Curve-product anomaly formulae

We now specialize to a product of compact Riemann surfaces $C_{i}$ of genera $g_{i}$,

$$B_{6}=C_{1}\times C_{2}\times C_{3}.$$

Let

$$\kappa_{i}=1-g_{i},$$

and choose generators $\omega_{i}\in H^{2}(C_{i})$ normalized by

$$\int_{C_{i}}\omega_{i}=1.$$

The projective twisting and fibre-integrated flux are

$$\ell=2\sum_{i=1}^{3}\kappa_{i}\omega_{i},\qquad\mathfrak{n}=\sum_{i=1}^{3}N_{i}\omega_{i}.$$

Since each $C_{i}$ is two-dimensional,

$$p_{1}(TB_{6})=0.$$

Define

$$S=N_{1}\kappa_{2}\kappa_{3}+N_{2}\kappa_{3}\kappa_{1}+N_{3}\kappa_{1}\kappa_{2},$$

and

$$K_{\rm top}=\kappa_{1}\kappa_{2}\kappa_{3}.$$

Then

$$\int_{B_{6}}\mathfrak{n}\ell^{2}=8S,\qquad\int_{B_{6}}\ell^{3}=48K_{\rm top}.$$

For the curve products and examples that follow, we use $\delta c_{L,R}$ for the $C_{3}\wedge X_{8}$ contribution evaluated at the classical extremum. This quantity is homogeneous of degree one in the unshifted flux and excludes both re-expansions of the leading term $c^{(0)}$ along a different charge family and contributions from other anomaly sectors. In these conventions, the general projective formulae simplify to

$$\delta c_{L}=-6S-12K_{\rm top}\frac{\mathsf{I}_{+}}{J},$$

and

$$\delta c_{R}=-4S-12K_{\rm top}\frac{\mathsf{I}_{+}}{J}.$$

The corresponding gravitational anomaly is

$$\delta(c_{L}-c_{R})=-2S.$$

In the reference-current basis (4.16), a torus factor gives $K_{\rm top}=0$, so the mixed R–Betti contribution from $X_{8}$ vanishes. This vanishing is preserved under reference-current shifts by retained Betti currents because $X_{8}$ produces no Betti–Betti anomaly (5.16). For nonzero $K_{\rm top}$, the second terms in (9.9)–(9.10) are generically present. Although the direct/mixed separation depends on the reference current, their extremized sum is invariant.

The formulae can now be evaluated on three magnetically flux-quantized backgrounds studied in [11]. Their retained higher-derivative anomaly contributions depend on the topology, magnetic fluxes and classical R–Betti extremum, so no higher-derivative solution of the metric equations is needed for this characteristic-class calculation.

To keep the meaning of these applications clear, table 1 distinguishes the different comparisons made in the paper. In particular, the direct fibre integral and the matrix calculation check the evaluation and extremization of the specified anomaly polynomial, rather than constituting an independent determination of the full higher-derivative central charges.

| Comparison | What it establishes |
|---|---|
| Fixed-section sum and fibre integral | Agreement of two evaluations of the same projective characteristic-class push-forward with fixed coupling, flux lift and source normalization. |
| Closed twelve-dimensional test | The mixed characteristic number on the specified closed spin space, with unit R and fibre Betti sources. |
| Factor/fibre matrix solve | The classical mixing coefficients and their substitution into the projective $X_{8}$ polynomial for the quoted flux vector. |
| Wrapped-M5 field-theory anomaly | Agreement with independently known anomaly data through orders $N^{3}$ and $N$ on the $S^{4}$-bundle topology. |
| Calabi–Yau/MSW specialization | Agreement of the cubic and linear central charges with the MSW result, after a chirality exchange. The mixed R–Betti term vanishes here. |
| Endpoint and flux central charges | Numerical consistency of two expressions for the same leading endpoint observable. Their equality on the endpoint variety is established in [11, section 6.3]. |

Table 1: Scope of the anomaly and central-charge comparisons.

### 9.2 Flux cycles and background data

We take the magnetically quantised flux vectors from table 1 of [11]. As explained in section 4.3 of that paper, these periods satisfy the shifted magnetic quantization law, but they do not by themselves fix compact electric Page-charge periods or flat $C$-field data when such data are present. Determining those Page periods, where present, would also require the global patching of $C_{3}$ and possible flat $C$-field data, and is separate from the magnetic quantization statement. Beyond the numerical representatives in section 5 and their reconstruction data in appendix A.1, that work establishes regular families in the admissible curvature-sign sectors, proves that non-polynomial profiles are generic within those families, and certifies a finite-ratio flux neighbourhood in the fully positive sector (section 4.2 and appendix C). The fully positive $(+,+,+)$ representative lies in this certified box, whereas the $(+,+,0)$ and $(+,0,0)$ finite-ratio representatives are supported by numerical boundary-value solutions rather than that certification. The existence and regularity analysis supplies the geometric input to the present calculation, which determines the order-$N$ contribution of the specified anomaly couplings. Appendix D gives an endpoint benchmark for the first example, while the full factor/fibre matrix calculation below treats the fully curved background.

To specify the flux vectors without reference to a coordinate ansatz, orient the curves so that $\int_{C_{i}}\omega_{i}=1$, use the product orientation $\int_{B_{6}}\omega_{1}\omega_{2}\omega_{3}=1$, and orient the fibre by $\int_{\mathbb{CP}^{1}}u_{B}=1$. For cyclic $(i,j,k)$, let

$$F_{i}=\pi^{-1}(C_{i}),\qquad D_{i}^{-}=s_{-}(C_{j}\times C_{k}),\qquad N_{i}=\int_{F_{i}}\mathfrak{g},\qquad M_{i}=\int_{D_{i}^{-}}\mathfrak{g},$$

where all other base coordinates are fixed and $s_{-}$ is the section with $u_{B}|_{B_{-}}=0$. Thus, writing column vectors $n=(N_{1},N_{2},N_{3})^{T}$, $m=(M_{1},M_{2},M_{3})^{T}$ and $\kappa=(\kappa_{1},\kappa_{2},\kappa_{3})^{T}$,

$$\mathfrak{n}=\sum_{i}N_{i}\omega_{i},\qquad f_{-}=M_{1}\omega_{2}\omega_{3}+M_{2}\omega_{3}\omega_{1}+M_{3}\omega_{1}\omega_{2},\qquad\ell=2\sum_{i}\kappa_{i}\omega_{i}.$$

In these dual bases, multiplication by $\mathfrak{n}$ and the positive-section flux are represented by

$$\mathsf{L}_{\mathfrak{n}}=\begin{pmatrix}0&N_{3}&N_{2}\\ N_{3}&0&N_{1}\\ N_{2}&N_{1}&0\end{pmatrix},\qquad m_{+}=m+2\mathsf{L}_{\mathfrak{n}}\kappa.$$

All three examples have $\det\mathsf{L}_{\mathfrak{n}}=2N_{1}N_{2}N_{3}\neq 0$, and can be reproduced by

$$\displaystyle\mathsf{L}_{\mathfrak{n}}^{-1} \displaystyle=\frac{1}{2N_{1}N_{2}N_{3}}\begin{pmatrix}-N_{1}^{2}&N_{1}N_{2}&N_{1}N_{3}\\ N_{1}N_{2}&-N_{2}^{2}&N_{2}N_{3}\\ N_{1}N_{3}&N_{2}N_{3}&-N_{3}^{2}\end{pmatrix},$$

$$\displaystyle\mathsf{I}_{3} \displaystyle=6N_{1}N_{2}N_{3},\qquad\mathsf{I}_{-}=n^{T}m,\qquad\mathsf{I}_{+}=n^{T}m_{+},\qquad J=m_{+}^{T}\mathsf{L}_{\mathfrak{n}}^{-1}m.$$

The shifted integral periods are $N_{i}$ and $M_{i}^{\rm q}=M_{i}-2\kappa_{j}\kappa_{k}$, whereas the formulae above are written in terms of the unshifted $M_{i}$. For later reference, the intermediate invariants are

$$\begin{array}[]{c|r|r|c}(\kappa_{1},\kappa_{2},\kappa_{3})&\mathsf{I}_{-}&\mathsf{I}_{+}&J\\ \hline\cr(1,1,0)&-126&126&17209/165\\ (1,1,1)&-39918888&39918888&225176/3\\ (1,0,0)&-7429968&7429968&2572033/567\end{array}$$

Combined with $c^{(0)}=-\mathsf{I}_{3}+3\mathsf{I}_{+}\mathsf{I}_{-}/J$, these invariants allow both the leading central charges and the corrections in the following examples to be evaluated exactly as rational numbers.

### 9.3 Non-polynomial example with one torus factor $(+,+,0)$

The sign triples label the constant-curvature signs of the three curve factors, with $+$ corresponding to a sphere and $0$ to a torus. The first background lies in the $(+,+,0)$ chamber, where one curve factor is a torus. This immediately sets the topological coefficient controlling the mixed term to

$$K_{\rm top}=0.$$

In the canonical ordering adapted to $B_{6}=S^{2}\times S^{2}\times T^{2}$, a convenient representative has unshifted periods

$$(N_{1},N_{2},N_{3};M_{1},M_{2},M_{3})=(-10,-11,-3;10,10,-28),$$

and shifted integral periods

$$(-10,-11,-3;10,10,-30).$$

Although the torus factor removes the mixed $X_{8}$ coefficient, it does not trivialize the classical geometry. Indeed, $S=N_{3}=-3$, and the leading central charge obtained by localization is

$$c^{(0)}=\frac{26215200}{17209}\simeq 1523.34243709687.$$

Substitution into the curve-product anomaly formulae (9.9)–(9.10) then determines the linear-flux corrections as

$$\delta c_{L}=18,\qquad\delta c_{R}=12,\qquad\delta(c_{L}-c_{R})=6.$$

In the reference-current basis (4.16), the $X_{8}$ mixed R–Betti coefficient vanishes despite the non-trivial two-derivative extremization that selects the leading R-current. The resulting correction is entirely direct in this decomposition, giving an explicit example of how the topology of the base distinguishes the subleading anomaly from its classical mixing structure.

### 9.4 Fully curved example $(+,+,+)$

The second example has three positively curved factors, $B_{6}=S^{2}\times S^{2}\times S^{2}$, so the topological invariant is

$$K_{\rm top}=1,$$

and the mixed R–Betti contribution is present. In the canonical cycle basis, the unshifted flux vector is

$$(N_{1},N_{2},N_{3};M_{1},M_{2},M_{3})=(-1098,-3294,-3721;10248,10248,-1368),$$

while the shifted integral vector is

$$(-1098,-3294,-3721;10246,10246,-1370).$$

We evaluate the characteristic polynomial on the unshifted class, consistently with the conventions established in section 3. The corresponding projective invariants are

$$\mathsf{I}_{+}=39918888,\qquad J=\frac{225176}{3},\qquad S=-8113.$$

Substitution into the leading Schur-complement formula yields

$$c^{(0)}=\frac{480133225257552}{28147}.$$

To check the mixed contribution directly, we use the representatives (A.28), where $Y$ is a closed two-form representing the projective class $u_{B}$. In the order $(\omega_{1},\omega_{2},\omega_{3},Y)$, the fibre integral of $\widehat{\mathfrak{G}}^{\,3}/6$ gives

$$\mathcal{K}=\begin{pmatrix}0&-3721&-3294&-3782\\ -3721&0&-1098&610\\ -3294&-1098&0&-10152\\ -3782&610&-10152&-26648\end{pmatrix},\qquad h=\begin{pmatrix}24513948\\ 8171316\\ 7233624\\ 79837776\end{pmatrix}.$$

Solving $\mathcal{K}t_{0}+h=0$ gives

$$(t_{0})_{B}=\frac{14969583}{28147}=\frac{\mathsf{I}_{+}}{J}.$$

The full matrix solution therefore reproduces the projective ratio $\mathsf{I}_{+}/J$, while applying the same direct fibre integration to $\widehat{\mathfrak{G}}X_{8}$ yields

$$I_{4}^{X_{8}}=-8113r^{2}+2rx_{B}+\frac{8113}{12}p,\qquad p=p_{1}(TW_{4}),$$

whose mixed coefficient agrees with the closed test (5.17). Substitution of $x_{B}=(t_{0})_{B}r$ changes the signed $k_{RR}$ by $4(t_{0})_{B}$, and hence changes each central charge by $-12(t_{0})_{B}$.

The direct geometric terms are

$$\delta c_{L}^{\rm dir}=48678,\qquad\delta c_{R}^{\rm dir}=32452,$$

whereas the common R–Betti contribution is

$$\delta c_{L}^{\rm mix}=\delta c_{R}^{\rm mix}=-12\frac{\mathsf{I}_{+}}{J}=-\frac{179634996}{28147}.$$

Combining the direct and mixed contributions, we obtain

$$\delta c_{L}=\frac{1190504670}{28147},\qquad\delta c_{R}=\frac{733791448}{28147}.$$

Their difference is

$$\delta(c_{L}-c_{R})=16226=-2S,$$

as required by the mixing independence of the gravitational anomaly. Numerically, the mixed term reduces each direct central-charge correction by approximately $6.38\times 10^{3}$, making its contribution significant even though it does not affect the left–right difference.

The nonzero entry in (9.30) is the $X_{8}$ contribution to the mixed anomaly. For the full retained polynomial, set $m=(0,0,0,2)^{T}$. The corrected extremum obeys

$$t_{\rm ret}=t_{0}-\mathcal{K}^{-1}m,\qquad h+m+\mathcal{K}t_{\rm ret}=0.$$

The vanishing of the total R–Betti anomaly at the corrected extremum is the stationarity condition. Along an unshifted-flux ray, the displacement changes the extremized anomaly only at order $N^{-1}$, as explained in section 6. Thus, this fully curved example exhibits both a nonzero order-$N$ mixed contribution and the expected hierarchy of corrections to the extremal current.

### 9.5 Vanishing $X_{8}$ contribution $(+,0,0)$

The final background is a product with two torus factors, for which

$$B_{6}=S^{2}\times T^{2}\times T^{2},\qquad\ell=2\omega_{1},$$

so $\ell^{2}=0$ and the $p_{1}/4$ shift vanishes. The unshifted and shifted integral period vectors therefore agree,

$$(N_{1},N_{2},N_{3};M_{1},M_{2},M_{3})=(-13104,-4536,-819;728,-1664,6640).$$

The leading central charge is

$$c^{(0)}=\frac{657354424810696704}{2572033}\simeq 2.55577756899\times 10^{11}.$$

At the same time,

$$S=0,\qquad K_{\rm top}=0.$$

Thus, the $C_{3}\wedge X_{8}$ characteristic-class contribution vanishes,

$$\delta c_{L}=\delta c_{R}=0.$$

The example therefore shows that a non-trivial holographic fixed point can have no linear-$N$ correction from $C_{3}\wedge X_{8}$, with the vanishing controlled here by topology rather than by the detailed metric functions.

Across all three examples, the differences of the quoted corrections agree with $\delta(c_{L}-c_{R})=-2S$, as required by the gravitational term in the anomaly polynomial. The common shifts must still be obtained from the full retained trial polynomial, since they cancel in this difference. The agreement therefore supplies a uniform, mixing-independent check of the relative central-charge corrections in all three curvature-sign sectors.

## 10 Discussion

The central contribution of this work is the projective trial-current anomaly, including the previously unavailable mixed R–Betti coefficient from $C_{3}\wedge X_{8}$. At leading order, the Betti intersection pairing also explains how the invariant $J$ arises as the Schur-complement denominator in the central-charge formula previously obtained by localization [10],

$$c^{(0)}=-\mathsf{I}_{3}+3\frac{\mathsf{I}_{+}\mathsf{I}_{-}}{J}.$$

The projective $X_{8}$ calculation then combines this new mixed coefficient with the direct R-symmetry term to yield (6.27)–(6.29), while the gravitational anomaly (5.15) remains independent of mixing and of the projective quantization shift.

Equality of the Pontryagin-class restrictions removes the section flux from the $X_{8}$ trial polynomial, although it still enters the classical mixing parameters. When $\ell=c_{1}(TB_{6})$, the mixed coefficient in the chosen fibre Betti basis is $2\chi(B_{6},\mathcal{O}_{B_{6}})$. The resulting index explains why the mixed coefficient vanishes for curve products containing a torus but is nonzero for $(S^{2})^{3}$. In the latter case its contribution must be added to the direct term at the extremum before drawing a reference-current-independent conclusion, a distinction illustrated explicitly by the solution data of [11].

The different comparisons serve complementary purposes. The projective fixed-section, fibre-integral and closed-space evaluations check the same characteristic-class coupling and do not independently fix its absolute normalization. By contrast, the wrapped-M5 construction tests the shared coefficients against independently known field-theory anomalies on a different topology, while the MSW specialization reproduces known cubic and linear central charges even though a decoupled null direction prevents direct use of the inverse-block formula. Their respective scopes are summarized in table 1.

The order-$N$ expressions are defined along an unshifted-flux ray and must be re-expanded with care along any alternative charge family so that the source-free constraint remains satisfied. Their identification with full CFT corrections also depends on the boundary-current assumptions in section 6.5 and the omitted-sector estimates discussed in section 6.4. In particular, the vanishing found for the $(+,0,0)$ background is a property of the specified $X_{8}$ contribution and need not extend to the complete CFT correction.

A further direction would be to construct the Euclidean filling and boundary representative considered conditionally in appendix E.2, thereby providing a global relative interpretation of the anomaly data without altering the compact calculation. The method also invites applications to internal spaces with additional fixed components or larger trial symmetry sectors, where the characteristic-class push-forward and extremization can again be analysed as separate steps.

## Appendix A Technical details of the projective anomaly reduction

We collect here the cohomological and characteristic-class steps underlying the compact formulae, used to support the structure of the trial anomaly and its extremization. The details also make clear which statements depend on the choice of equivariant representatives and which are intrinsic to the projective topology.

### A.1 Internal bilinears and the supersymmetry lift

We use unit-radius $\mathrm{AdS}_{3}$ and the unwarped internal metric in (2.1). Let $\epsilon$ be the normalized internal spinor. With real symmetric eight-dimensional gamma matrices, set $\gamma_{9}=\gamma_{1}\cdots\gamma_{8}$, $\bar{\epsilon}=\epsilon^{\dagger}$, $\epsilon^{c}=\epsilon^{*}$ and $\bar{\epsilon}\epsilon=1$, $\epsilon^{T}\epsilon=0$. We use the subclass $\epsilon^{T}\gamma_{9}\epsilon=0$ and $\epsilon^{T}\gamma_{(1)}\epsilon=0$ discussed in [18, section 4.3], and write $\gamma_{(p)}=\frac{1}{p!}\gamma_{m_{1}\cdots m_{p}}e^{m_{1}}\wedge\cdots\wedge e^{m_{p}}$, with unit-weight antisymmetrization. Our internal conventions are [19, section 4]

$$\zeta=\bar{\epsilon}\gamma_{9}\epsilon,\qquad\kappa=\bar{\epsilon}\gamma_{(1)}\epsilon,\qquad L=-i\bar{\epsilon}\gamma_{9}\gamma_{(1)}\epsilon,\qquad\omega=-i\bar{\epsilon}\gamma_{9}\gamma_{(2)}\epsilon,\qquad\xi^{\flat}=\frac{1}{2}L.$$

Here $\xi^{\flat}$ denotes the metric-dual one-form of the vector $\xi$. The spinorial Lie derivative is $\mathcal{L}_{\xi}\epsilon=i\epsilon/2$, so the generator assigning unit charge to the preserved supercharge is $2\xi$. This accounts for the shift $\ell\mapsto\ell+2r$ used in the anomaly calculation. Here $L$ is the spinorial one-form, distinct from the twisting line bundle $\mathcal{L}$, while $\kappa$ is unrelated to the curvature parameters $\kappa_{i}$. We introduce the electric potential and corrected moment function by

$$\mathrm{d}a_{0}=e^{3\lambda}f_{\rm el},\qquad\mu=\frac{1}{2}\left(e^{3\lambda}\zeta-a_{0}\right).$$

Our $\mu$ is the function denoted $y$ in [10, section 2.4], distinct from the projective cohomology generator $u_{B}$. The scalar bilinear identity is $\mathrm{d}(e^{3\lambda}\zeta-a_{0})=2e^{3\lambda}\kappa$. These potentials are globally defined for the projective geometries considered here. Indeed, the simply connected sphere fibre gives an isomorphism $\pi^{*}\colon H^{1}(B_{6};\mathbb{R})\to H^{1}(M_{8};\mathbb{R})$, while the closed one-form $e^{3\lambda}\kappa$ restricts to zero on either fixed section. Its cohomology class therefore vanishes. The scalar bilinear identity then gives $[e^{3\lambda}f_{\rm el}]=-2[e^{3\lambda}\kappa]=0$, establishing global choices of both $a_{0}$ and $\mu$, also when $H^{1}(B_{6};\mathbb{R})$ is nonzero [10, section 4.1]. The bilinear identities then yield

$$\iota_{\xi}\omega=\frac{1}{2}\kappa,\qquad\mathrm{d}\mu=e^{3\lambda}\kappa=2\iota_{\xi}(e^{3\lambda}\omega).$$

With the unit-parameter Cartan differential $\mathrm{d}_{\xi}=\mathrm{d}-\iota_{\xi}$, where $\iota_{\xi}$ denotes contraction with the vector $\xi$, the magnetic polyform is

$$\Phi^{F}=e^{3\lambda}F-\frac{1}{2}e^{3\lambda}\omega-\frac{\mu}{4},\qquad\mathrm{d}_{\xi}\Phi^{F}=0.$$

Its closure follows from the magnetic Bianchi identity together with $\mathrm{d}(e^{3\lambda}\omega)=-2\iota_{\xi}(e^{3\lambda}F)$. Explicitly,

$$\displaystyle[\mathrm{d}_{\xi}\Phi^{F}]_{5} \displaystyle=\mathrm{d}(e^{3\lambda}F)=0,$$

$$\displaystyle[\mathrm{d}_{\xi}\Phi^{F}]_{3} \displaystyle=-\tfrac{1}{2}\mathrm{d}(e^{3\lambda}\omega)-\iota_{\xi}(e^{3\lambda}F)=0,$$

$$\displaystyle[\mathrm{d}_{\xi}\Phi^{F}]_{1} \displaystyle=-\tfrac{1}{4}\mathrm{d}\mu+\tfrac{1}{2}\iota_{\xi}(e^{3\lambda}\omega)=0.$$

All the forms are $\xi$-invariant, and the displayed formulae use a Cartan parameter set to one. Restoring a formal degree-two parameter $u$ replaces the equivariant differential by $\mathrm{d}-u\iota_{\xi}$ and multiplies the components of degrees $(4,2,0)$ by $(1,u,u^{2})$. The additive freedom in $a_{0}$ induces a constant shift of $\mu$ and hence an external degree-four shift of the homogenized flux lift. This freedom is accounted for by the flux-lift analysis of section 4.3. Thus, the globally closed polyform supplies a supersymmetry reference lift for backgrounds with electric as well as magnetic flux. In the purely magnetic subclass, choosing $a_{0}=0$ recovers $\mu=\tfrac{1}{2}e^{3\lambda}\zeta$.

### A.2 Equivariant flux lifts and reference-current independence

The anomaly reduction depends on an equivariant extension of the magnetic flux and not merely on its ordinary cohomology class. We therefore explain the choice (4.16) and relate it to the supersymmetry lift of appendix A.1. General equivariant flux extensions and their ambiguities are discussed in [1]. The projective ring makes the argument explicit here. We work in real cohomology and with local anomaly polynomials, leaving torsion and global anomalies outside the scope of the calculation.

For the fibre action, with the physical normalization $u_{\xi}=2r$, the Borel equivariant cohomology ring is

$$H^{*}_{U(1)_{R}}(M_{8};\mathbb{R})=H^{*}(B_{6};\mathbb{R})[r,u_{B}]/\bigl(u_{B}(u_{B}-\ell-2r)\bigr).$$

The base is fixed by this action. The projective bundle formula makes this a free module with basis $1,u_{B}$ over $H^{*}(B_{6};\mathbb{R})[r]$. Thus, an equivariant degree-four class restricting to $\mathfrak{g}=f_{-}+u_{B}\mathfrak{n}$ at $r=0$ has the form

$$\widehat{\mathfrak{g}}^{\prime}=f_{-}+u_{B}\mathfrak{n}+r\,\widehat{\lambda}+\nu r^{2},\qquad\widehat{\lambda}=\lambda_{B}+s_{\lambda}u_{B},\quad\lambda_{B}\in H^{2}(B_{6};\mathbb{R}),\quad s_{\lambda},\nu\in\mathbb{R}.$$

This is a statement in equivariant cohomology, so changing a representative by an equivariantly exact form does not affect its push-forward over the closed manifold. In particular, the globally defined internal supersymmetry polyform, after homogenization and normalization by $(2\pi\ell_{\mathrm{p}})^{3}$, lifts the same magnetic class $\mathfrak{g}$ and can differ from the chosen reference by precisely the terms displayed above. Equality of their fixed-section representatives term by term is not required. In particular, including the electric potential in $\mu$ changes the supersymmetry representative without changing $\mathfrak{g}$ or the projective ring. The corrected lift is therefore covered by the same reference-current and external-four-form ambiguities, provided the relevant Betti directions belong to the retained trial sector.

Keep a fixed basis of Betti currents, with equivariant extensions $\widehat{\eta}_{I}=\beta_{I}+s_{I}u_{B}$. If $\lambda=v^{I}\eta_{I}$ belongs to the retained trial sector, then

$$\widehat{\mathfrak{G}}^{\prime}(r,x)=\widehat{\mathfrak{G}}(r,x+vr)+\gamma_{4}.$$

Here $\gamma_{4}$ is purely external and of degree four. It includes $\nu r^{2}$ and the terms $rx^{I}$ induced by changing the equivariant lifts of the fixed $\eta_{I}$. A purely external gravitational term can also be included. The shift $x\mapsto x+vr$ is a change of reference R-current by Betti currents. Since those currents leave the supercharge neutral, its unit R-charge is preserved. The argument requires the relevant Betti directions to be retained and does not replace the physical trial-space analysis of section 6.5. Non-integral basis changes are allowed for continuous trial extremization but do not identify the integral charge lattice.

To evaluate the remaining ambiguity, use the same sign convention as in (4.21) and define the retained local anomaly polynomial by

$$I_{4}[\widehat{\mathfrak{G}}]=\left[\int_{M_{8}}\left(\frac{1}{6}\widehat{\mathfrak{G}}^{\,3}+\widehat{\mathfrak{G}}\,\widehat{X}_{8}\right)\right]_{4}.$$

External-degree counting gives

$$I_{4}[\widehat{\mathfrak{G}}+\gamma_{4}]-I_{4}[\widehat{\mathfrak{G}}]=\gamma_{4}\int_{M_{8}}\left(\frac{1}{2}\mathfrak{g}^{2}+X_{8}(TM_{8})\right).$$

Only the purely internal pieces can multiply $\gamma_{4}$ in this four-form anomaly. On the ungauged projective bundle, the stable tangent splitting gives

$$p_{1}(TM_{8})=\pi^{*}\bigl(p_{1}(B_{6})+\ell^{2}\bigr),\qquad p_{2}(TM_{8})=\pi^{*}\bigl(p_{2}(B_{6})+p_{1}(B_{6})\ell^{2}\bigr).$$

Consequently, $X_{8}(TM_{8})$ is pulled back from a degree-eight class on the six-dimensional base and vanishes in real cohomology. Its equivariant extension nevertheless has external-degree components that produce the anomalies below. Independently,

$$\int_{M_{8}}\mathfrak{g}^{2}=\int_{B_{6}}\bigl(2f_{-}\mathfrak{n}+\ell\mathfrak{n}^{2}\bigr)=\mathsf{I}_{-}+\mathsf{I}_{+}=0.$$

For smooth compact source-free two-derivative backgrounds, the last equality follows directly from the internal degree-eight component of the full $C_{3}$ equation of motion,

$$\mathrm{d}\left(e^{6\lambda}*_{8}f_{\rm el}\right)+\frac{1}{2}e^{6\lambda}F\wedge F=0,$$

where $*_{8}$ is defined using the unwarped internal metric and the orientation of [10, section 2]. Integration over the closed $M_{8}$ gives $\int_{M_{8}}\mathfrak{g}^{2}=0$ and hence (4.30), without requiring pointwise vanishing of $F\wedge F$. The retained $X_{8}$ term has zero integrated internal class on this projective topology, as established above. Thus, the integrated constraint also makes (A.12) vanish in the retained anomaly calculation. This constrains the admissible background flux rather than the trial parameters. The same conclusion need not hold for arbitrary projective fluxes violating this condition or in the presence of additional sources.

It remains to check reference-current independence explicitly. Write the gauge part of the retained anomaly as

$$I_{4,\mathrm{gauge}}=\frac{1}{2}k\,r^{2}+r\,b^{T}x+\frac{1}{2}x^{T}\mathcal{K}x.$$

Under (A.10), after discarding the vanishing $\gamma_{4}$ contribution, its entries transform as

$$k^{\prime}=k+2b^{T}v+v^{T}\mathcal{K}v,\qquad b^{\prime}=b+\mathcal{K}v,\qquad\mathcal{K}^{\prime}=\mathcal{K}.$$

For nondegenerate $\mathcal{K}$ this gives

$$k^{\prime}-b^{\prime T}\mathcal{K}^{-1}b^{\prime}=k-b^{T}\mathcal{K}^{-1}b,\qquad t_{*}^{\prime}=t_{*}-v.$$

The gravitational coefficient is likewise unaffected, and the identity holds for the combined cubic and $X_{8}$ polynomial. Consequently, it also protects the order-$N$ result obtained at the classical extremum, even though the separate direct and mixed contributions vary with the reference current. Only their extremized sum is invariant.

Outside the retained Betti sector and the source-free setting, equality of different lifts would require additional current-sector information, as discussed in section 6.5. The independent global filling condition is stated in appendix E.2.4. Within the hypotheses used in the main text, however, the exact Schur-complement identity proves that the reference lift suffices for the extremized anomaly without an explicit determination of $v^{I}$ or $\nu$.

### A.3 The gauged projective characteristic-class extension

Let

$$r=c_{1}(\mathcal{R})$$

denote the extension of the two-dimensional R-symmetry background. In the normalization in which the supercharge has unit R-charge, the projective fibre rotation is gauged through

$$\ell\longrightarrow\ell+2r.$$

A natural characteristic-class filling is therefore

$$W_{12}^{\rm top}=P\!\left(\mathcal{O}\oplus\mathcal{L}\boxtimes\mathcal{R}^{2}\right)\longrightarrow B_{6}\times W_{4},\qquad\partial W_{4}=M_{3}.$$

The superscript “top” distinguishes this characteristic-class extension from a supersymmetric relative filling.

The vertical tangent line obeys

$$c_{1}(T_{\pi})=2u_{B}-(\ell+2r),$$

and the gauged projective relation implies

$$p_{1}(T_{\pi})=(\ell+2r)^{2}.$$

The spin condition can also be checked directly using the second Stiefel–Whitney class $w_{2}$. Modulo two,

$$w_{2}(T_{\pi})=\ell.$$

In the projective backgrounds of [9], the relation $\ell\equiv c_{1}(B_{6})\pmod{2}$ identifies $\ell$ with $w_{2}(B_{6})$ modulo two. If $W_{4}$ is chosen spin, this implies

$$w_{2}(W_{12}^{\rm top})=0.$$

Thus, the natural gauged extension has the required spin topology.

Because (A.23) is independent of $u_{B}$, so is $X_{8}$. The unshifted magnetic class then obeys the exact push-forward identity

$$\pi_{*}\bigl(\widehat{\mathfrak{g}}\,X_{8}\bigr)=\widehat{\mathfrak{n}}\,X_{8}.$$

In particular, all dependence on the section flux $f_{-}$ cancels before any specialization of the base.

### A.4 Direct fibre integration and the closed projective test

A direct Chern–Weil calculation provides another way to obtain the mixed coefficient, without invoking a fixed-section sum. Put $a=\ell+2r$, and on the complement of the pole sections choose a normalized angular form $\vartheta$ together with a fibre moment coordinate $\rho\in[0,1]$ satisfying

$$\mathrm{d}\vartheta=a,\qquad\int_{S^{1}}\vartheta=1,\qquad\rho|_{B_{-}}=0,\qquad\rho|_{B_{+}}=1.$$

The closed two-forms

$$Y=\rho a+\mathrm{d}\rho\wedge\vartheta,\qquad v=2Y-a=(2\rho-1)a+2\mathrm{d}\rho\wedge\vartheta$$

extend smoothly across the poles and represent $u_{B}$ and $c_{1}(T_{\pi})$, respectively, with the fibre orientation fixed by $\int_{\mathbb{CP}^{1}}Y=1$. Closed characteristic numbers can be evaluated using a connection adapted to the stable tangent splitting, since a change of connection alters the characteristic forms only by exact terms.

Since $(\mathrm{d}\rho\wedge\vartheta)^{2}=0$, ordinary fibre integration gives

$$\displaystyle\pi_{*}(v^{2j}) \displaystyle=4j\,a^{2j-1}\int_{0}^{1}(2\rho-1)^{2j-1}\mathrm{d}\rho=0, \displaystyle j\geq 1,$$

$$\displaystyle\pi_{*}(Yv^{2j}) \displaystyle=a^{2j}\int_{0}^{1}\frac{\mathrm{d}}{\mathrm{d}\rho}\left[\rho(2\rho-1)^{2j}\right]\mathrm{d}\rho=a^{2j}, \displaystyle j\geq 0.$$

These fibre-integral identities hold for the explicit representatives even though the projective relation $Y(Y-a)=0$ need not hold pointwise as an equality of differential forms.

For the mixed R–Betti term, external Pontryagin classes cannot contribute by degree. With $b=p_{1}(TB_{6})$, the relevant part of $X_{8}$ is

$$\frac{1}{192}\left[b^{2}-4p_{2}(TB_{6})-2bv^{2}+v^{4}\right].$$

For $\widehat{\eta}=\beta+sY$, equations (A.29)–(A.30) remove the $\beta$ term and replace $Yv^{2j}$ by $a^{2j}$. Selecting the term linear in $r$ therefore gives

$$\delta k_{R\eta}^{X_{8}}=\left.\frac{s}{192}\int_{B_{6}}\frac{\partial}{\partial r}\left(a^{4}-2ba^{2}\right)\right|_{r=0}=\frac{s}{24}\int_{B_{6}}\ell(\ell^{2}-b).$$

This reproduces (5.16) without a fixed-section sum.

A closed characteristic-number test isolates the nonzero coefficient on the topology of the fully curved example. Take

$$\begin{gathered}B_{6}=(\mathbb{CP}^{1})^{3},\qquad\ell=2(\omega_{1}+\omega_{2}+\omega_{3}),\qquad\int_{B_{6}}\omega_{1}\omega_{2}\omega_{3}=1,\\ W_{4}=\mathbb{CP}^{1}_{R}\times\mathbb{CP}^{1}_{B},\qquad r^{2}=x_{B}^{2}=0,\qquad\int_{W_{4}}rx_{B}=1,\end{gathered}$$

where $x_{B}$ is the unit background class for the Betti current associated with $u_{B}$. The total space

$$Z_{12}=P\!\left(\mathcal{O}\oplus\mathcal{L}\boxtimes\mathcal{R}^{2}\right)\longrightarrow B_{6}\times W_{4}$$

is a smooth closed spin manifold. Its restriction over a point of $W_{4}$ is the original $M_{8}$. The base Pontryagin classes vanish, so the splitting connection gives $X_{8}=v^{4}/192$. The response of the $C_{3}X_{8}$ characteristic number to the source insertion $x_{B}Y$ is

$$\delta k_{RB}^{X_{8}}=\int_{Z_{12}}x_{B}YX_{8}=\frac{1}{192}\int_{B_{6}\times W_{4}}x_{B}(\ell+2r)^{4}=\frac{2^{4}\,4!}{192}=2.$$

Here the pure gauge squares and the external gravitational class vanish, so the test measures precisely the mixed coefficient in the stated orientation. It uses a closed characteristic-number evaluation and requires no supersymmetric filling.

For a smooth projective threefold base satisfying $\ell=c_{1}(TB_{6})$, the same coefficient admits an index interpretation. Write $c_{i}=c_{i}(T^{1,0}B_{6})$. Using $p_{1}(TB_{6})=c_{1}^{2}-2c_{2}$ and Hirzebruch–Riemann–Roch [20], we obtain

$$\delta k_{R\eta}^{X_{8}}=\frac{s}{12}\int_{B_{6}}c_{1}c_{2}=2s\,\chi(B_{6},\mathcal{O}_{B_{6}}),\qquad\chi(B_{6},\mathcal{O}_{B_{6}})=\sum_{q=0}^{3}(-1)^{q}h^{0,q}(B_{6}).$$

For a product of curves this is $2s\prod_{i}(1-g_{i})$, giving $2s$ for a product of three spheres and zero whenever a torus factor is present. This is the holomorphic Euler characteristic, not the topological Euler number. Interpreting this coefficient as a boundary anomaly still requires the current-sector assumptions used in extremization. As a characteristic-class calculation, the direct integral independently checks the projective $C_{3}X_{8}$ coefficient and identifies its mixed contribution with a holomorphic index.

## Appendix B Subleading extremization and current-sector checks

In the main text, we retain the charge-family conventions and the sector-specific large-$N$ formula (6.11). Here we record the longer charge-ray argument, the general block expansion and the additional current-sector checks for the curve-product examples.

### B.1 Shifted-charge rays and transverse extensions

The distinction between an unshifted-flux ray and a ray of shifted integral charges can be made explicit using (6.8) and (6.9).

For a full shifted-charge ray to obey the source-free constraint, both coefficients must vanish separately, whereas agreement at a single value of $N$ is insufficient. As an illustration, scaling the shifted vector $(-10,-11,-3;10,10,-30)$ in section 9 produces unshifted periods $(-10N,-11N,-3N;10N,10N,-30N+2)$ and $\int_{M_{8}}\mathfrak{g}(N)^{2}=12N(N-1)$. The corresponding shifted ray through the fully curved example gives $32452N(N-1)$, so neither family remains source-free for positive integers $N>1$. The mixed coefficient in (6.9) also satisfies

$$\int_{M_{8}}\mathfrak{q}_{0}\Delta=\frac{1}{4}\int_{B_{6}}(\pi_{*}\mathfrak{q}_{0})\bigl[p_{1}(B_{6})+\ell^{2}\bigr].$$

Thus, an admissible shifted ray of this form necessarily has vanishing retained gravitational anomaly. This restriction does not apply to the affine charge family (6.7).

For a smooth homogeneous degree-three function $F$ defined near $\mathfrak{q}_{0}$, let $D_{\Delta}$ denote differentiation in the flux direction $\Delta$. One may then formally write

$$F(N\mathfrak{q}_{0}+\Delta)=N^{3}F(\mathfrak{q}_{0})+N^{2}D_{\Delta}F(\mathfrak{q}_{0})+\frac{N}{2}D_{\Delta}^{2}F(\mathfrak{q}_{0})+O(N^{0}).$$

Its physical interpretation requires an admissible charge family and a specified function away from the constraint locus. In particular, before imposing $\mathsf{I}_{+}+\mathsf{I}_{-}=0$, the reference-lift cubic Schur complement is

$$F_{\rm Schur}=-\mathsf{I}_{3}-3\frac{\mathsf{I}_{+}^{2}}{J},\qquad F_{\rm phys}=-\mathsf{I}_{3}+3\frac{\mathsf{I}_{+}\mathsf{I}_{-}}{J}.$$

Although the two expressions agree on the admissible locus, they differ away from it by $F_{\rm Schur}-F_{\rm phys}=-3\mathsf{I}_{+}(\mathsf{I}_{+}+\mathsf{I}_{-})/J$, so their derivatives transverse to that locus can be different. The reference-lift independence argument of appendix A.2 also relies on the source-free constraint, and consequently an arbitrary off-locus continuation of $F_{\rm phys}$ cannot be interpreted as a physical central charge. To avoid this ambiguity, we perform re-expansions only along admissible families with nonsingular anomaly blocks, using (6.6) and imposing shifted quantization through (6.7).

### B.2 General subleading Schur-complement expansion

Returning to the unshifted ray (6.6), we first allow a general subleading correction to each block within the following local large-flux hierarchy,

$$\displaystyle\mathbb{A} \displaystyle=N^{3}\mathbb{A}_{3}+N\mathbb{A}_{1}+O(N^{-1}),$$

$$\displaystyle\mathbb{B} \displaystyle=N^{2}\mathbb{B}_{2}+\mathbb{B}_{0}+O(N^{-2}),$$

$$\displaystyle\mathcal{K} \displaystyle=N\mathcal{K}_{1}+N^{-1}\mathcal{K}_{-1}+O(N^{-3}).$$

We retain the coefficient $\mathcal{K}_{-1}$ to examine the most general algebraic expansion at this order, without implying that the particular $C_{3}\wedge X_{8}$ coupling generates such a term. The current basis is fixed independently of $N$, and the leading block $\mathcal{K}_{1}$ is assumed nondegenerate. These assumptions define the local matrix problem and do not cover arbitrary quantum or decoupled sectors.

The inverse Betti block is

$$\mathcal{K}^{-1}=N^{-1}\mathcal{K}_{1}^{-1}-N^{-3}\mathcal{K}_{1}^{-1}\mathcal{K}_{-1}\mathcal{K}_{1}^{-1}+O(N^{-5}).$$

Although the second term is suppressed in the inverse, multiplication by two factors of $\mathbb{B}\sim N^{2}$ promotes it to order $N$. Consequently, expanding (6.5) gives

$$\displaystyle\mathbb{A}_{\rm eff}={} \displaystyle N^{3}\left(\mathbb{A}_{3}-\mathbb{B}_{2}\mathcal{K}_{1}^{-1}\mathbb{B}_{2}^{T}\right)$$

$$\displaystyle+N\Bigl[\mathbb{A}_{1}-\mathbb{B}_{0}\mathcal{K}_{1}^{-1}\mathbb{B}_{2}^{T}-\mathbb{B}_{2}\mathcal{K}_{1}^{-1}\mathbb{B}_{0}^{T}$$

$$\displaystyle+\mathbb{B}_{2}\mathcal{K}_{1}^{-1}\mathcal{K}_{-1}\mathcal{K}_{1}^{-1}\mathbb{B}_{2}^{T}\Bigr]+O(N^{-1}).$$

It follows that a possible $O(N^{-1})$ term in $\mathcal{K}$ cannot simply be ignored when determining the effective anomaly at order $N$. By contrast, the term quadratic in $\mathbb{B}_{0}$, namely $-N^{-1}\mathbb{B}_{0}\mathcal{K}_{1}^{-1}\mathbb{B}_{0}^{T}$, first contributes at order $N^{-1}$ and is only one among several terms at that subleading order in the general hierarchy.

The order-$N$ term may still be evaluated at the classical extremum even when $\mathcal{K}_{-1}$ is retained. To see this without assuming that an individual leading mixing coefficient is nonzero, set $x=N\tau$ at fixed geometric source $u$. Then

$$\displaystyle\tau_{*} \displaystyle=\tau_{0}+N^{-2}\tau_{1}+O(N^{-4}), \displaystyle\tau_{0} \displaystyle=-\mathcal{K}_{1}^{-1}\mathbb{B}_{2}^{T}u,$$

$$\displaystyle\tau_{1} \displaystyle=-\mathcal{K}_{1}^{-1}\left(\mathbb{B}_{0}^{T}u+\mathcal{K}_{-1}\tau_{0}\right).$$

Alongside the pure geometric and mixed terms, the subleading trial polynomial contains $\frac{1}{2}\tau^{T}\mathcal{K}_{-1}\tau$, whose value at $\tau_{0}$ accounts for the final order-$N$ contribution in (B.6). Since the leading polynomial is stationary there, the linear effect of the displacement of $\tau_{*}$ cancels, and that displacement alters the extremized anomaly only at order $N^{-1}$. In the retained projective sector $\mathcal{K}_{-1}=0$, reducing the same reasoning to (6.11).

### B.3 Detailed current-sector checks for products of curves

Here we detail the boundary prescription and bulk current checks used in section 6.5. For the retained Chern–Simons gauge fields, diagonalizing the nonzero level matrix allows a boundary term that fixes one chiral component as a nondynamical source, with the choice of chirality set by the signed level and orientation. The conjugate component determines the current expectation value. In a Maxwell–Chern–Simons description it is the flat sector that supplies this conserved current. The propagating mode is a separate operator [3, section 4]. The trial sources used here refer to these global currents, not to boundary gauge fields integrated over in a different boundary theory. We assume a supersymmetric realization of this boundary prescription as specified in section 6.5. The bulk pairing alone does not settle the treatment of zero-level modes.

Within this current sector, candidate enlargements arise from harmonic two-forms and geometric isometries. We can test their coupling to the R-current for the product backgrounds used below. For

$$B_{6}=C_{1}\times C_{2}\times C_{3},$$

Künneth gives

$$H^{2}(B_{6};\mathbb{R})=\bigoplus_{i=1}^{3}\mathbb{R}[\omega_{i}]\oplus\bigoplus_{i<j}H^{1}(C_{i};\mathbb{R})\otimes H^{1}(C_{j};\mathbb{R}).$$

The background classes $\ell$, $\mathfrak{n}$ and $f_{\pm}$ lie in the even subring generated by the $\omega_{i}$. Hence any cross-term class $\beta_{\perp}$ in the second summand satisfies

$$\int_{B_{6}}\beta_{\perp}\wedge\mathfrak{n}^{2}=0,\qquad s(\beta_{\perp})=0,$$

and, by the same Künneth-degree argument,

$$\mathcal{K}(\beta_{\perp},\beta_{\rm fac})=0,\qquad\mathcal{K}(\beta_{\perp},u_{B})=0.$$

The $X_{8}$ coupling is also zero on these classes because $s(\beta_{\perp})=0$, so they form a block that decouples from the R/factor/fibre sector through the retained order. This algebraic decoupling does not necessarily imply uniqueness of the extremum. Let $\mathcal{K}_{\perp}$ be the restriction of the pairing to these cross-term classes and $t_{\perp}$ their mixing coefficients. Stationarity requires

$$\mathcal{K}_{\perp}t_{\perp}=0.$$

If $\mathcal{K}_{\perp}$ is invertible, stationarity fixes $t_{\perp}=0$ uniquely. A kernel instead leaves flat stationary directions along which the decoupled quadratic anomaly remains constant. Although the value of the R-anomaly would still be unaffected at this order, the R-current would not be uniquely selected, and zero-level bulk modes could not automatically be regarded as boundary global currents without additional infrared and boundary information.

Here the omitted blocks can be checked explicitly. Put $V_{ij}=H^{1}(C_{i};\mathbb{R})\otimes H^{1}(C_{j};\mathbb{R})$, $i<j$, and let $k$ be the remaining index. Write $\Omega_{i}(a,a^{\prime})=\int_{C_{i}}a\wedge a^{\prime}$ for the nondegenerate intersection pairing on $H^{1}(C_{i})$. The product orientation gives

$$\mathcal{K}(a\wedge b,a^{\prime}\wedge b^{\prime})=-N_{k}\,\Omega_{i}(a,a^{\prime})\Omega_{j}(b,b^{\prime}),\qquad a,a^{\prime}\in H^{1}(C_{i}),\quad b,b^{\prime}\in H^{1}(C_{j}).$$

By degree, the spaces $V_{ij}$ are mutually orthogonal, and each nonempty block of dimension $4g_{i}g_{j}$ is nondegenerate precisely when the complementary flux period $N_{k}$ is nonzero. In integral symplectic bases the corresponding matrices take the form

$$\mathcal{K}_{\perp}|_{V_{ij}}=-N_{k}\,\Omega_{i}\otimes\Omega_{j},\qquad\det(\mathcal{K}_{\perp}|_{V_{ij}})=N_{k}^{4g_{i}g_{j}}.$$

There are no such blocks in the $(+,+,0)$ and $(+,+,+)$ examples, since at most one factor has nonzero $H^{1}$. For $(+,0,0)$ the only extra block is $V_{23}$, of dimension four, and $N_{1}=-13104$ makes it nondegenerate. Thus, the vanishing extra mixing coefficients are unique in these examples.

The retained factor/fibre block is also nondegenerate. In the cycle basis specified in section 9, $\det\mathsf{L}_{\mathfrak{n}}=2N_{1}N_{2}N_{3}$ and $\det\mathcal{K}_{\rm fac,fib}=-J\det\mathsf{L}_{\mathfrak{n}}$. All three flux vectors have $N_{1}N_{2}N_{3}\neq 0$, and their respective values $J=17209/165$, $225176/3$ and $2572033/567$ are nonzero. Combined with (B.14), this verifies nondegeneracy of the entire harmonic two-form pairing for the three examples.

For geometric symmetries, generic compact hyperbolic factors have no continuous isometries, while mixing with a Cartan of a preserved round $S^{2}$ would break its non-Abelian $SU(2)$ flavour symmetry. A torus translation is subtler because background flux can obstruct its massless lift. If $k$ generates a translation on $C_{j}=T^{2}$, then $\lambda_{k}=\iota_{k}\omega_{j}$ is non-trivial in $H^{1}(T^{2})$ and

$$[\iota_{k}\mathfrak{g}]\supset N_{j}\,u_{B}[\lambda_{k}]\in u_{B}H^{1}(B_{6})\subset H^{3}(M_{8}).$$

For $N_{j}\neq 0$, this class cannot be cancelled by the independent $H^{3}(B_{6})$ component, so $\iota_{k}G_{4}$ is not globally exact and the standard combined metric–form massless vector is flux-obstructed [21]. Every torus factor in the explicit examples of section 9 carries nonzero $N_{j}$.

These checks do not classify every boundary condition or exclude an accidental infrared Abelian current, so the absence of additional R-mixing directions remains an assumption and any enlargement would require a new extremization. Under the stated boundary prescription, however, the explicit calculations establish nondegenerate decoupled blocks for the additional harmonic currents and a flux obstruction for the torus translations, supporting the trial sector used in the three examples.

## Appendix C Wrapped-M5 bulk calibration details

This appendix gives the direct sphere-bundle calculation underlying the normalization check quoted in section 7. In particular, it shows explicitly that the $N^{3}$ and $N$ coefficients follow from the cubic and $C_{3}\wedge X_{8}$ characteristic terms independently of the six-dimensional field-theory polynomial.

### C.1 Angular-form reduction on the four-sphere bundle

Let $Z_{8}=M_{4}\times W_{4}$, where $W_{4}$ supports the external characteristic classes, and consider the oriented rank-five real bundle

$$\mathcal{N}=\mathbb{R}\oplus(\mathcal{L}_{A})_{\mathbb{R}}\oplus(\mathcal{L}_{B})_{\mathbb{R}},\qquad c_{1}(\mathcal{L}_{A})=n_{A},\quad c_{1}(\mathcal{L}_{B})=n_{B},\qquad\rho:S(\mathcal{N})\longrightarrow Z_{8}.$$

The roots include the independent sources of (7.4). The compact internal space is the restriction of this $S^{4}$ bundle to $M_{4}$. As in the projective calculation, $S(\mathcal{N})$ is a twelve-dimensional characteristic-class extension, not a claim about a supersymmetric Euclidean filling.

Let $e_{4}=e(T_{\rho})$ be the Euler class of the oriented vertical tangent bundle. We use the cohomology class of the normalized global angular form, with $\int_{S^{4}}e_{4}=2$. The stable identity

$$T_{\rho}\oplus\mathbb{R}\simeq\rho^{*}\mathcal{N}$$

and $e(T_{\rho})^{2}=p_{2}(T_{\rho})$ imply

$$e_{4}^{2}=\rho^{*}p_{2}(\mathcal{N}),\qquad\rho_{*}e_{4}=2,\qquad\rho_{*}e_{4}^{2}=0,\qquad\rho_{*}e_{4}^{3}=2p_{2}(\mathcal{N}).$$

Here and below these are identities of characteristic classes, not necessarily equalities of particular differential-form representatives. They also follow directly by localization. For the torus rotating the two complex planes, the north and south sections have oriented vertical Euler classes $E_{+}=n_{A}n_{B}$ and $E_{-}=-n_{A}n_{B}$, with $e_{4}|_{\pm}=E_{\pm}$. Thus,

$$\rho_{*}e_{4}^{m}=\frac{E_{+}^{m}}{E_{+}}+\frac{E_{-}^{m}}{E_{-}}\quad(m=1,2,3),$$

which gives (C.3) before specializing the roots.

For the standard wrapped stack, choose the angular flux class

$$\widehat{\mathfrak{G}}_{S^{4}}=\frac{N}{2}e_{4},\qquad\int_{S^{4}}\mathfrak{g}=N>0.$$

This specifies the wrapped-M5 flux sector. No additional independent pulled-back magnetic four-class is turned on. The stable tangent splitting on the total space gives

$$TS(\mathcal{N})\oplus\mathbb{R}\simeq\rho^{*}(TZ_{8}\oplus\mathcal{N}),\qquad\widehat{X}_{8}=\rho^{*}X_{8}(TZ_{8}\oplus\mathcal{N}).$$

The two bulk contributions therefore reduce to

$$\rho_{*}\left(\frac{1}{6}\widehat{\mathfrak{G}}_{S^{4}}^{\,3}\right)=\frac{N^{3}}{24}p_{2}(\mathcal{N}),\qquad\rho_{*}\left(\widehat{\mathfrak{G}}_{S^{4}}\widehat{X}_{8}\right)=NX_{8}(TZ_{8}\oplus\mathcal{N}).$$

Both coefficients follow from the flux normalization and sphere integration.

We quote the boundary anomaly, with the same characteristic combination $\frac{1}{6}\mathfrak{G}^{3}+\mathfrak{G}X_{8}$ as in (A.11). In the conventional wrapped-M5 orientation, $N$ is positive and the supersymmetric current is right-moving. The boundary polynomial has the opposite sign to the brane inflow polynomial of [1]. Reversing the two-dimensional orientation reverses the signed anomaly polynomial and interchanges the left/right labels. The relative sign between the cubic and $X_{8}$ terms is unchanged. The roots $r\pm f$ assign unit R-charge and zero flavour charge to the preserved supercharge with normal-plane spin weights $(1/2,1/2)$, fixing the source normalization independently of the anomaly comparison.

For an explicit coefficient check, put $b=p_{1}(TM_{4})$ and $p=p_{1}(TW_{4})$. The bulk four-form is

$$\displaystyle I_{4,\mathrm{bulk}}={} \displaystyle\left[\int_{M_{4}}\frac{N^{3}}{24}n_{A}^{2}n_{B}^{2}\right]_{4}$$

$$\displaystyle+\frac{N}{192}\left[\int_{M_{4}}\left\{(b+p-n_{A}^{2}-n_{B}^{2})^{2}-4bp-4n_{A}^{2}n_{B}^{2}\right\}\right]_{4}.$$

Only internal degree four and external degree four are retained. Pure internal or external degree-eight tangent terms do not contribute. Substitution of (7.4) gives the coefficients listed below, with $C=P_{1}+2\chi$.

| Monomial | Coefficient of $N^{3}$ | Coefficient of $N$ |
|---|---|---|
| $r^{2}$ | $C(3-z^{2})/48$ | $(Cz^{2}-P_{1})/48$ |
| $rf$ | $-Cz/12$ | $Cz/12$ |
| $f^{2}$ | $C(3z^{2}-1)/48$ | $\chi/24$ |
| $p$ | $0$ | $-(Cz^{2}+3P_{1}+2\chi)/192$ |

The entries are coefficients of monomials in $I_{4}$, rather than entries of $k_{AB}$. A diagonal gauge coefficient is $k_{AA}/2$, whereas the mixed coefficient is $k_{RF}$. The independently known six-dimensional anomaly is compared with these coefficients in section 7. The order-one centre-of-mass subtraction lies outside the two bulk terms in (C.7), which nonetheless reproduce separately all the displayed $N^{3}$ and $N$ gauge and gravitational coefficients.

## Appendix D Endpoint benchmark for the $(+,+,0)$ background

We record the radial benchmark also described in appendix B of [10] and evaluate its leading central charge using endpoint data. This provides a numerical comparison with the flux formula, with the scope stated in table 1. The radial coordinate in this appendix is $\varrho$, and primes denote its derivatives. The functions $Q_{i}$, $P$, $R$ and $D$ below are combinations of the radial profile $H$, curvature-sign parameters $k_{i}$ and integration constants $c_{i},d_{i}$. In the conventions of [11], for cyclic $(i,j,k)$, define

$$\displaystyle Q_{i} \displaystyle=k_{j}k_{k}\varrho^{2}-4c_{i}\varrho-4d_{i},\qquad P=Q_{1}Q_{2}Q_{3},$$

$$\displaystyle R \displaystyle=4\sum_{i}k_{i}d_{i}+4\varrho\sum_{i}k_{i}c_{i}-3k_{1}k_{2}k_{3}\varrho^{2},\qquad D=2H^{\prime\prime}+R.$$

The radial equation and regularity conditions are

$$-(H^{\prime})^{2}+HD+\frac{1}{4}P=0,\qquad H(\varrho_{\pm})=0,\qquad H>0,\quad Q_{i}>0,\quad D<0\quad(\varrho_{-}<\varrho<\varrho_{+}).$$

The pole slopes are $H^{\prime}_{-}=\sqrt{P_{-}}/2$ and $H^{\prime}_{+}=-\sqrt{P_{+}}/2$. Differentiating the radial equation also imposes $H^{\prime}_{\pm}R_{\pm}+P^{\prime}_{\pm}/4=0$ at each smooth pole. The printed benchmark is

$$\displaystyle(k_{1},k_{2},k_{3}) \displaystyle=(1,1,0), \displaystyle(c_{1},c_{2},c_{3}) \displaystyle=(1.02,1.02,0),$$

$$\displaystyle(d_{1},d_{2},d_{3}) \displaystyle=(-1,-0.98489221891510,0.13201704744117),$$

$$\displaystyle(\varrho_{-},\varrho_{+}) \displaystyle=(0.76580730923010,0.85624260578730),$$

$$\displaystyle(H^{\prime\prime}_{-},H^{\prime\prime}_{+}) \displaystyle\simeq(-2.13402573755,-2.50355915586).$$

The numerical construction and its regularity diagnostics are described in section 5.3 and appendix B.1 of [10]. Here we use only the published endpoint values, so the calculation checks the endpoint formulae without repeating the boundary-value integration.

For an explicit endpoint computation, set

$$\displaystyle U_{i} \displaystyle=\frac{1}{2}\left[\frac{H^{\prime}}{Q_{i}}\right]_{-}^{+}-\frac{k_{i}}{4}(\varrho_{+}-\varrho_{-}),$$

$$\displaystyle G_{i}^{-} \displaystyle=\frac{H^{\prime}_{-}}{2}\left(\frac{k_{j}}{Q_{k}^{-}}+\frac{k_{k}}{Q_{j}^{-}}\right)-\frac{k_{j}k_{k}}{2}\varrho_{-}+c_{i}.$$

With $J_{i}$ the Kähler forms on $C_{i}$, let $\nu_{i}=(4\pi)^{-1}\int_{C_{i}}J_{i}$ denote their normalized area parameters. The overall length scale $\Lambda$, denoted $L$ in the companion paper, determines the flux normalization $A=\Lambda^{3}/(\pi\ell_{p}^{3})$. The magnetic periods are then

$$N_{i}=A\nu_{i}U_{i},\qquad M_{i}=2A\nu_{j}\nu_{k}G_{i}^{-}.$$

Choose $\nu_{1}=\nu_{2}=1$, $A=-10/U_{1}$ and $\nu_{3}=-3/(AU_{3})$. The resulting scale and torus area parameter are

$$A\simeq 53.4343928417371,\qquad\nu_{3}\simeq 0.0494059601908484.$$

The remaining periods then reproduce $N_{2}=-11$ and $(M_{1},M_{2},M_{3})=(10,10,-28)$ to within $3\times 10^{-13}$ in absolute value using the printed data. This checks the association of the radial benchmark with the cycle convention in the main text.

The two-derivative Brown–Henneaux integral in these conventions is

$$\displaystyle c_{\rm end}^{(0)} \displaystyle=\frac{3}{8}A^{3}\nu_{1}\nu_{2}\nu_{3}\,\mathcal{V},$$

$$\displaystyle\mathcal{V}=-\int_{\varrho_{-}}^{\varrho_{+}}D\,\mathrm{d}\varrho \displaystyle=-2(H^{\prime}_{+}-H^{\prime}_{-})-4\sum_{i}k_{i}d_{i}(\varrho_{+}-\varrho_{-})$$

$$\displaystyle\quad-2\sum_{i}k_{i}c_{i}(\varrho_{+}^{2}-\varrho_{-}^{2})+k_{1}k_{2}k_{3}(\varrho_{+}^{3}-\varrho_{-}^{3}).$$

Evaluating these endpoint expressions with the printed decimal inputs gives

$$\mathcal{V}\simeq 0.5389199886212874,\qquad c_{\rm end}^{(0)}\simeq 1523.34243709683,$$

and hence

$$\frac{|c_{\rm end}^{(0)}-26215200/17209|}{26215200/17209}\simeq 2.5\times 10^{-14}.$$

Section 6.3 of [11] proves that the endpoint and flux expressions agree algebraically on the endpoint variety. The comparison here checks their numerical evaluation using the published rounded data, rather than providing bounds on the interior profile or the supergravity residuals studied in the companion paper. In particular, the higher-derivative values $(\delta c_{L},\delta c_{R})=(18,12)$ come from the retained anomaly polynomial and are not tested by this leading-order endpoint benchmark.

The companion paper gives a stronger, endpoint-based exclusion of *every* polynomial filling of this benchmark. In the $(+,+,0)$ sector a polynomial solution has degree at most three, and direct substitution of the unique endpoint-matching cubic yields a nonzero $t^{2}(1-t)^{2}$ residual for every positive torus volume [11, equations (5.3)–(5.4)]. As an additional flux-space diagnostic, the necessary condition for its regular generic cubic branch has residual

$$\displaystyle\mathcal{R}_{\rm poly} \displaystyle=N_{1}^{2}M_{1}(M_{1}+N_{3})(M_{1}+2N_{3})-N_{2}^{2}M_{2}(M_{2}+N_{3})(M_{2}+2N_{3})$$

$$\displaystyle\quad+2N_{1}N_{2}(M_{2}+N_{3})(M_{1}+N_{3})(M_{1}-M_{2})=-5880.$$

The nonzero flux residual is a complementary obstruction on that generic cubic branch. The complete polynomial exclusion is the endpoint-substitution argument cited above, which is independent of this branch elimination and of the small numerical deviation from an endpoint-matching polynomial. The regularity and existence analysis remains that of [11].

## Appendix E Conditional Euclidean relative interpretation

Motivated by the established relative-equivariant M-theory Chern–Simons formalism [22, 8] and related higher-derivative constructions [23, 24, 25, 26, 27], we describe an optional relative interpretation of the compact anomaly calculation in the purely magnetic subclass $f_{\rm el}=0$, with the choice $a_{0}=0$. The electric backgrounds admitted in the main text require an extension of this continuation and disc construction, including the contraction of the electric flux with the external circle. Such an extension is not assumed here. The local continuation and disc identities provide the required formal ingredients, but do not construct the global filling needed for an action interpretation. Such an interpretation would additionally require a globally free external circle, a spin filling, smooth extended bilinears and the relative boundary representative specified in section E.2.4. These hypotheses play no role in the compact cubic or $X_{8}$ push-forward, and the internal supersymmetry lift is recorded independently in appendix A.1.

### E.1 External bilinears and continuation

For completeness we record the normalization that relates the physical Lorentzian solution to the Euclidean bilinears used in appendix E.2.1. Let $\eta_{L}$ be an eleven-dimensional Lorentzian Killing spinor and $\psi_{\pm}$ its external spinor components. With a $3+8$ Clifford splitting, write

$$e^{-\lambda/2}\eta_{L}=\psi_{-}\otimes\epsilon+\psi_{+}\otimes\epsilon^{c},\qquad V_{L\mu}=2\psi_{-}^{T}C_{3}\gamma_{\mu}\psi_{+}.$$

Here $\psi_{\pm}=(\psi_{1}\pm i\psi_{2})/\sqrt{2}$ are formed from real three-dimensional spinors. The external gamma matrices obey $\{\gamma_{\mu},\gamma_{\nu}\}=2\eta_{\mu\nu}$ with $\eta=\mathrm{diag}(-,+,+)$, and $C_{3}$ is the antisymmetric charge-conjugation matrix. One explicit real choice is

$$\gamma_{0}=\begin{pmatrix}0&1\\ -1&0\end{pmatrix},\qquad\gamma_{1}=\begin{pmatrix}0&1\\ 1&0\end{pmatrix},\qquad\gamma_{2}=\begin{pmatrix}-1&0\\ 0&1\end{pmatrix},\qquad C_{3}=\gamma_{0}.$$

With $\Gamma_{\mu}=\gamma_{\mu}\otimes\gamma_{9}$ and $\Gamma_{m}=-\mathbf{1}\otimes\gamma_{m}$, the Clifford orientation is $\Gamma_{0\cdots 10}=-1$, as in [18, appendix A]. We take $C_{11}=C_{3}\otimes\gamma_{9}$ and define the eleven-dimensional forms by $K_{L}^{\flat}=\eta_{L}^{T}C_{11}\Gamma_{(1)}\eta_{L}$ and $\Omega_{L}=\eta_{L}^{T}C_{11}\Gamma_{(2)}\eta_{L}$, using the physical warped coframe in $\Gamma_{(p)}$. The minus sign in $\Gamma_{m}$ fixes the internal one-form and mixed two-form signs below. Define the external two-form by

$$Q_{L}=2\psi_{-}^{T}C_{3}\gamma_{(2)}\psi_{+},\qquad\gamma_{(2)}=\tfrac{1}{2}\gamma_{\mu\nu}e^{\mu}\wedge e^{\nu}.$$

It is dual to $V_{L}$, with the sign fixed by this Clifford orientation. In particular, $\iota_{V_{L}^{\sharp}}Q_{L}=0$. $Q_{E}$ denotes its analytic continuation with the same external frame prescription used for $V_{L}$. No normalization of $Q_{E}$ enters the internal anomaly push-forward.

If $a=\psi_{1}^{T}C_{3}\psi_{2}$, the two-component Fierz identity gives $V_{L}^{2}=-4a^{2}$, while the eleven-dimensional bilinears reduce to

$$e^{-2\lambda}K_{L}^{\flat}=V_{L}-2aL,\qquad e^{-3\lambda}\Omega_{L}=\zeta Q_{L}-V_{L}\wedge\kappa+2a\omega.$$

Demanding that the internal projection of $K_{L}$ equal the canonical R-symmetry vector $\xi^{\flat}=L/2$ fixes $a=-1/4$. Hence

$$V_{L}^{2}=-\frac{1}{4},\qquad K_{L}=V_{L}^{\sharp}+\xi,\qquad\Omega_{L}=e^{3\lambda}\left(\zeta Q_{L}-V_{L}\wedge\kappa-\frac{1}{2}\omega\right).$$

Wick rotating only the external timelike bilinear,

$$V_{L}\longrightarrow V_{E}=i\,v,\qquad v^{2}=\frac{1}{4},$$

with all internal forms fixed gives

$$K_{E}=i\,v^{\sharp}+\xi,\qquad\Omega_{E}=e^{3\lambda}\left(\zeta Q_{E}-i\,v\wedge\kappa-\frac{1}{2}\omega\right),$$

which are used in appendix E.2.1. Since the Euclidean spinor is complex, the imaginary external component is compatible with Euclidean supersymmetry. No Lorentzian reality condition is imposed after the continuation.

### E.2 Euclidean relative-equivariant formulation

We specialize (2.1) to $f_{\rm el}=0$ and choose $a_{0}=0$, so that $G_{L}=e^{3\lambda}F$ and $\mu=\tfrac{1}{2}e^{3\lambda}\zeta$ in this appendix. We keep the internal metric, flux and warp factor fixed under continuation. The relative-equivariant interpretation of the Chern–Simons sector is instead organized in Euclidean eleven-dimensional supergravity, following [22]. The Euclidean spinor is complex and the supersymmetry bilinears obey

$$\mathrm{d}_{K_{E}}\Phi_{E}^{G}=0,\qquad\Phi_{E}^{G}=G_{E}+\Omega_{E},\qquad\mathrm{d}_{K_{E}}=\mathrm{d}-\iota_{K_{E}}.$$

The symbols $\Phi_{W,E}^{G}$ and $\Phi_{W,E}^{X_{8}}$ below denote equivariant extensions of the flux polyform and the characteristic form to the assumed Euclidean filling, respectively. The anomaly form through the protected eight-derivative Chern–Simons term is

$$\Phi_{E}^{(\mathrm{anom})}=\frac{i}{6}\left(\Phi_{W,E}^{G}\right)^{3}+i(2\pi\ell_{\mathrm{p}})^{6}\Phi_{W,E}^{G}\wedge\Phi_{W,E}^{X_{8}}.$$

The first term enters the relative localization of the two-derivative on-shell action. The second is used only through equivariant integration of the known characteristic class over the closed compact $M_{8}$, without assuming a complete higher-derivative localization theorem. This keeps the higher-derivative anomaly calculation anchored in the compact characteristic-class push-forward.

#### E.2.1 Analytic continuation and the internal polyform

The continued bilinears are given in (E.7), with $\iota_{v^{\sharp}}Q_{E}=0$. The internal magnetic polyform (A.4) and its closure follow from the identities in appendix A.1. They fix the internal data used in the local disc construction below.

#### E.2.2 Disc push-down and fixed sections

Let the real free external circle be generated by $\ell_{\rm ext}=qv^{\sharp}$, with $q$ fixed so that this generator has period $2\pi$. Write its angular coordinate as $\varphi\sim\varphi+2\pi$, and choose the real connection one-form $\alpha_{\rm ext}$ with $\iota_{\ell_{\rm ext}}\alpha_{\rm ext}=1$. Thus, $\int_{S^{1}}\alpha_{\rm ext}=2\pi$, and its curvature has integral periods $\frac{1}{2\pi}\int_{\mathcal{C}}\mathrm{d}\alpha_{\rm ext}\in\mathbb{Z}$ over any closed two-cycle $\mathcal{C}$ of the circle base. These conventions identify $\mathrm{d}\alpha_{\rm ext}/(2\pi)$ with the first Chern form of the circle bundle. Since the external component of $K_{E}$ is $iv^{\sharp}$,

$$w\equiv\iota_{K_{E}}\alpha_{\rm ext}=\frac{i}{q}.$$

For a $\mathrm{d}_{K_{E}}$-closed polyform $\Psi$ satisfying $\iota_{\ell_{\rm ext}}\Psi=-\mathrm{d}_{K_{E}}\sigma$, let $\rho\in[0,1]$ be a radial coordinate on the filling disc, with $\rho=0$ at its centre. The canonical push-down and disc lift are

$$\displaystyle\Psi_{B} \displaystyle=\Psi-\mathrm{d}_{K_{E}}(\alpha_{\rm ext}\wedge\sigma),$$

$$\displaystyle\Psi_{W} \displaystyle=\Psi_{B}+\mathrm{d}_{K_{E}}(\rho^{2}\alpha_{\rm ext}\wedge\sigma).$$

Using $v^{2}=1/4$, $\iota_{v^{\sharp}}Q_{E}=0$ and $\mathrm{d}\mu=e^{3\lambda}\kappa$, contraction of (E.7) gives $\iota_{qv^{\sharp}}\Omega_{E}=-iqe^{3\lambda}\kappa/4$. Hence

$$\iota_{\ell_{\rm ext}}\Phi_{E}^{G}=-\frac{iq}{4}\mathrm{d}\mu,\qquad\sigma_{E}=\frac{iq}{4}\mu,\qquad w\sigma_{E}=-\frac{\mu}{4}.$$

Hence the internal part of the Euclidean push-down is exactly

$$\left.\Phi_{B,E}^{G}\right|_{M_{8}}=e^{3\lambda}F-\frac{1}{2}e^{3\lambda}\omega-\frac{\mu}{4}=\Phi^{F}.$$

At the disc centre the external circle collapses, leaving as fixed components precisely the fixed sets of $\xi$ on $M_{8}$. For the projective geometries under consideration, these are the two pole sections, denoted $\mathcal{F}_{\pm}$. Write $N\mathcal{F}_{\pm}$ for their full normal bundles and $L(D)$ for the complex normal line to the collapsed external circle. Their equivariant Euler classes are

$$N\mathcal{F}_{\pm}=L(D)\oplus N_{\pm},\qquad e_{K_{E}}(N\mathcal{F}_{\pm})=e_{D}\,e_{\xi}(N_{\pm}),\qquad e_{D}=\frac{w-\mathrm{d}\alpha_{\rm ext}}{2\pi}=-\frac{\mathrm{d}_{K_{E}}\alpha_{\rm ext}}{2\pi}.$$

The local Euclidean relative construction therefore reproduces both the internal flux polyform and the projective Euler factor that enter the compact calculation in the main text.

#### E.2.3 Relative interpretation of the cubic push-forward

Assume the global disc construction exists and the relative localization hypotheses hold. In the two-derivative theory the relevant pair consists of the anomaly polyform $\Phi_{E}^{(\mathrm{anom},0)}$ and a gauge-invariant boundary representative $\Phi_{E}^{(\mathrm{GI})}$ satisfying

$$\mathrm{d}_{K_{E}}\Phi_{E}^{(\mathrm{GI})}=-\left.\Phi_{E}^{(\mathrm{anom},0)}\right|_{M_{11}^{E}}.$$

Relative localization applies to their combined functional [22],

$$I_{E}^{\mathrm{rel},(0)}=\frac{1}{16\pi G_{11}}\left[\int_{M_{11}^{E}}\Phi_{E}^{(\mathrm{GI})}+\int_{W_{12}}\Phi_{E}^{(\mathrm{anom},0)}\right],$$

where each integral selects the top-degree component. Let $\Sigma_{2}$ be the base of the external circle. With fixed components $\mathcal{F}_{\pm}\simeq\Sigma_{2}\times B_{6}^{\pm}$, the factorization of their Euler classes gives

$$\displaystyle I_{E}^{\mathrm{rel},(0)} \displaystyle=2\pi i\sum_{\pm}\int_{\Sigma_{2}\times B_{6}}\frac{\widehat{\mathfrak{G}}_{\pm}^{3}/6}{e_{D}\,e_{\xi}(N_{\pm})}$$

$$\displaystyle=2\pi i\int_{\Sigma_{2}}\frac{\mathcal{P}_{4}}{e_{D}},\qquad e_{D}=-\frac{\mathrm{d}_{K_{E}}\alpha_{\rm ext}}{2\pi}.$$

Here $\mathcal{P}_{4}$ is the compact push-forward defined in section 4.2, evaluated on the background sources of the assumed filling. The identical normalization of $e_{D}$ in (E.14) and (E.17) follows from the $2\pi$-periodic circle connection, with curvature divided by $2\pi$ rather than left unnormalised. The relative boundary term in (E.16) is essential. The bare Chern–Simons integral does not generally equal this fixed-point sum on a disc bundle with boundary. The compact anomaly polynomial in the main text is computed independently of this relative interpretation.

#### E.2.4 Global scope

The preceding identities are local and do not themselves supply the global filling. Realizing the disc construction requires a Euclidean $M_{11}^{E}$, a spin filling $W_{12}$, a globally free external circle, smooth extensions of the bilinears and the appropriate relative boundary representative. For the projective topology, the natural candidate is

$$P\!\left(\mathcal{O}\oplus\mathcal{L}\boxtimes\mathcal{R}^{2}\right)\longrightarrow B_{6}\times W_{4},$$

and its spin condition is verified in appendix A. We have not constructed a global supersymmetric representative of this model for every Lorentzian background, so the relative interpretation remains conditional on such a realization. The cubic and $X_{8}$ polynomials used throughout the main text, by contrast, follow directly from equivariant integration over the closed $M_{8}$.
