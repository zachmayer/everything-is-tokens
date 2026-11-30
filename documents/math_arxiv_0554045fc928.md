---
url: https://arxiv.org/abs/2611.17289v1
published: 2026-11-12T18:52:50+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# Well-Balanced WE-PINNs for the Shallow Water Equations over Smooth and Discontinuous Bathymetries

Physics-informed neural networks (PINNs) solve partial differential equations without a mesh, but they do not in general preserve the steady states that well-balanced schemes reproduce exactly. We present a well-balanced extension of the weak and entropy PINN (WE-PINN) framework to the shallow water equations over smooth and discontinuous bathymetry. The residual is a weak space–time control-volume identity enforced on randomly placed control volumes that may overlap, so no mesh is needed. In free-surface variables, the geometric source is integrated by parts onto the bed, so that the network is never differentiated, and a cell-local bed-slope correction makes the quadrature reproduce the exact bed increment. Bed discontinuities, located from the bathymetry alone, separate sub-domains carrying independent networks, coupled through conservation of discharge and total head. We prove that the fully discrete residual vanishes identically on the lake at rest for any control-volume family, quadrature order and nominal bed slope, so that the equilibrium is an exact global minimiser of the training objective; that the continuous residual characterises weak solutions; that the slope correction is consistent; and that no approximation with a continuous free surface can satisfy the head condition at a step with non-zero discharge, so that the decomposition is necessary. Numerically, the residual vanishes to round-off on four lake-at-rest configurations over smooth, discontinuous, compound and tabulated beds, and the trained network reaches the equilibrium to round-off under an extended training budget. On seven Riemann problems at a bottom step, covering sub-, super- and critical transitions, the network attains relative $L^{1}$ free-surface errors between $6.9\times 10^{-4}$ and $3.5\times 10^{-3}$, and reaches critical states without prescribing them.

## 1 Introduction

The shallow water equations with variable bottom topography are the canonical hyperbolic *balance* law of computational hydraulics. Unlike the homogeneous conservation laws for which most shock-capturing methods were designed, they admit non-trivial steady states in which the flux gradient and the geometric source cancel exactly while neither vanishes separately. The most important of these is the lake at rest, a horizontal free surface over motionless water. A discretisation that fails to reproduce this cancellation generates spurious waves whose amplitude scales with the truncation error of the bed treatment and which, over realistic bathymetries, can exceed the physical signal. Methods that reproduce it exactly are called well balanced, or said to satisfy the exact conservation property ($C$-property) [5], and the requirement has shaped the numerical literature on this system since its early analyses [30, 43].

In the finite-volume and discontinuous Galerkin setting, two mechanisms achieve this property. The first modifies the reconstruction so that the discrete flux and source balance by construction, as in the hydrostatic reconstruction [4] and in central-upwind schemes [40, 41]. The second changes variables so that the equilibrium becomes trivial: the surface-gradient method [68] and the pre-balanced formulation [58] reconstruct the free-surface elevation rather than the depth, after which the lake at rest is a constant state. High-order extensions of both routes exist [65, 50], together with path-conservative formulations [53, 16, 27], and well-balanced schemes have since been extended to *moving* equilibria, characterised by constancy of the discharge and of the total head [51, 14]. Surveys are given in [66, 10]. Two features common to these methods do not transfer to a neural formulation: the equilibrium is preserved by an explicit update rule acting on cell averages, and the mechanism that preserves it is tied to the mesh through the reconstruction operator. The second feature has been addressed in [7], which gives a necessary and sufficient criterion for exact preservation of the lake at rest in mesh-based and meshless schemes alike, by pairing a mimetic design of the discrete derivative operators with a compatible averaging of the depth in the source. That criterion is formulated for the strong form, requires a discrete bed derivative and is developed for smooth topography.

The problem is more delicate when the bed itself is discontinuous. The source $-gh\,\partial_{x}b$ is then a measure supported on the bed jump, multiplied by a solution that is generally discontinuous at the same location, and the resulting nonconservative product is not determined by the equations; its definition requires additional structure, such as a family of paths [21]. Conservation of discharge and of total head at the step was adopted in [1], where the wet-bed solutions of the Riemann problem are classified into five configurations and closed-form solutions are derived for a complete family of test problems. A momentum-based closure, which yields different intermediate states, leads to the exact solutions of [6]; the conditions under which the momentum balance can be closed at a discontinuous bed are examined in [62], and the problem is studied within the theory of nonconservative systems in [42]. These analyses identify regimes in which the solution is not unique, and the system is resonant where a characteristic speed approaches the vanishing speed of the stationary wave [34, 28, 3]. Any method for this problem must therefore select a closure explicitly, and it inherits whatever multiplicity that closure carries. Wetting and drying constitutes a further body of work [12, 8, 27, 13, 67]; the present construction assumes a strictly wet bed and does not address it.

Physics-informed neural networks (PINNs) [57] replace the marching update by the minimisation of a residual functional over the parameters of a network defined on the whole space–time domain. For hyperbolic problems the standard formulation is structurally inadequate: the strong-form residual presupposes pointwise derivatives that do not exist across a shock and diverges as a smooth approximation sharpens towards a discontinuous entropy solution, whereas suitable weak residual norms remain bounded [24]. Moreover, the resulting optimisation problem does not favour the entropy solution [64], and standard formulations smear discontinuities and misplace shocks on canonical benchmarks [26, 39]. Three families of remedies have emerged. Stabilised strong-form residuals (training points clustered near discontinuities [48], localised artificial viscosity [19], gradient annihilation [25], lift-and-embed formulations [59], explicit enforcement of jump conditions [46], interface flux continuity in a domain decomposition [35]) retain pointwise differential information, and with it a sensitivity to hyperparameters and, in some cases, to prior knowledge of where the discontinuities lie. Finite-volume-informed objectives [54, 15, 55, 69] embed a discrete update rule, an approximate Riemann solver or a mesh-dependent stabilisation into the loss, and thereby reintroduce the discretisation choices that the neural representation was meant to avoid; in a well-balanced Roe finite-volume loss for the shallow water equations [47], the balance is inherited from the embedded scheme, at the price of an unstructured mesh and of a loss landscape on which purely physics-based training fails unless sparse measurements are supplied. Weak and dual formulations [24, 17, 63, 64] avoid differentiating the approximation but introduce auxiliary test-function networks, potentials or saddle-point problems.

Neural solvers for the shallow water system with topography are recent, and the discrete equilibrium structure has received uneven attention. Label-free networks have been shown to be competitive with a finite-volume model on the accuracy–cost trade-off [56], in a comparison that does not address that structure. The two-dimensional equations with topographic and rainfall sources have been solved in strong form over smooth beds [60], with well-balancedness treated as an empirical training difficulty. To address well-balancedness directly, [11] builds it into the network ansatz through a small-weight initialisation, which keeps the solution near the equilibrium rather than exactly at it; the network uses the depth and velocity rather than the free surface, and all topographies are smooth. For discontinuous beds, [23] adds the bed elevation as a network output and obtains its slope by automatic differentiation, which makes the free surface continuous; by Theorem 2 below, such a free surface cannot satisfy the head condition at a bed step with non-zero discharge.

Across this body of work, the equilibrium is approached by training, imposed approximately through the ansatz, or inherited from an embedded mesh-based scheme, but in no case is it satisfied exactly by the residual itself; and wherever the bed-slope source is treated explicitly, the bed is differentiated, an operation without meaning where it jumps. The gap is structural rather than one of measured accuracy.

The WE-PINN framework [52], on which we build, belongs to the weak family and uses no auxiliary networks. It enforces the space–time divergence identity over sampled control volumes, evaluates the resulting boundary integrals by Gauss–Legendre quadrature, imposes the initial condition exactly through a temporal ansatz, supplements the conservation residual by integral Kružkov entropy inequalities and a total-variation control, and trains with Adam followed by L-BFGS. It is, however, built on an identity for a homogeneous law and on a globally continuous approximation, and both hypotheses fail here. We therefore separate what is inherited, what is adapted and what is new. Inherited are the control-volume residual, the face quadrature, the exact initial condition and the training schedule, together with the use of overlapping control volumes. Here these are placed at random and form no partition of the space–time domain, so that the method is mesh-free: no mesh is generated, and no property of the method depends on one. Adapted from shallow water theory are the free-surface change of variables, which plays the role it plays in surface-gradient and pre-balanced schemes [68, 58], and the energy closure at a bed step [1], of whose two conditions one is forced by mass conservation and the other is a modelling choice.

New are three constructions and their analysis. The first is the evaluation of the geometric source over a space–time control volume by means of the elementary Leibniz identity $b\,\partial_{x}\eta=\partial_{x}(b\,\eta)-\eta\,\partial_{x}b$, an integration by parts that transfers the derivative from the solution to the bed; the residual therefore never differentiates the network and remains defined for $\eta\in L^{\infty}$. The second is a cell-local shift of the bed slope, defined so that the quadrature reproduces the exact bed increment across the cell, which makes the lake-at-rest cancellation exact for any control-volume family, any quadrature order and any nominal bed slope. The principle behind it, that the source must be discretised consistently with the flux so that the two balance exactly at equilibrium, is the classical principle of well-balanced schemes [5, 43]; what is new is its realisation inside a quadrature rule on arbitrary space–time cells. In contrast with the criterion of [7], which constrains discrete derivative operators in the strong form and presupposes a smooth bed and a bed derivative, the shift acts inside a quadrature rule in the weak form, requires no bed derivative, holds for an arbitrary and even inconsistent nominal slope, tolerates a discontinuous $b$, and admits into the residual no information about the bathymetry beyond the values of $b$ at the two lateral faces of the cell. Well-balancedness is thereby decoupled from the mesh and from the accuracy, and indeed the existence, of a bed derivative. The third construction is a decomposition of the domain into sub-domains of smooth bed, located from the bathymetry alone, which are parameterised independently and coupled through the stationary step transition, so that the free surface can jump exactly where the exact solution requires. Unlike the domain decompositions of cPINN [35] and XPINN [36], whose interfaces are chosen freely and coupled by continuity of the flux or of the solution, the interfaces here are dictated by the bed discontinuities and coupled by the hydraulic step closure, across which the free surface jumps.

On the theoretical side, we prove that the common zeros of the continuous residuals are the weak solutions of the balance law; that the fully discrete residual vanishes identically on the lake at rest, so that the equilibrium is an exactly representable global minimiser of the training objective; that the bed-slope correction is of the order of the quadrature error it cancels; that no approximation with a continuous free surface can satisfy the head condition at a bed step at non-zero discharge, with an explicit lower bound on the defect; and that the formulation reduces exactly to the original one when the bed is constant. Classical results used along the way (the free-surface form of the equations, the conjugate-depth structure at a step, integration by parts for functions of bounded variation, Gauss–Legendre error bounds, floating-point error analysis and the momentum balance across a step) are stated with their sources, and their proofs, where given, are included only to keep the paper self-contained. The limitations of the analysis, notably the absence of a convergence estimate for the trained network and of a mechanism selecting among non-unique step transitions, are discussed in Section 4.6.

The numerical experiments test the analysis directly. On four lake-at-rest configurations, over smooth, discontinuous, compound and tabulated beds, the exact equilibrium is fed through the residual operator, which annihilates it bitwise or to a round-off floor identified by its dependence on the working precision; the trained network approaches the equilibrium to a level set by the optimisation budget alone. Seven Riemann problems at a bottom step with closed-form solutions, covering sub-, super- and critical transitions and both signs of the free-surface jump, show that the trained network recovers the stationary transition and the surrounding wave pattern, and a dam break over a smooth bump confirms that without a bed jump the decomposition and interface terms vanish and only the source treatment remains.

The paper is organised as follows. Section 2 sets out the system, its equilibria, the closure at a bed discontinuity and the standing assumptions. Section 3 develops the formulation, Section 4 its analysis, and Section 5 the implementation details required for reproduction. Section 6 reports the numerical experiments and Section 7 concludes. The appendices give the tabulated bathymetry of one test case, the exact Riemann solver at a bottom step and the well-balanced finite-volume reference.

## 2 Governing equations and mathematical model

### 2.1 The shallow water equations in free-surface variables

Let $\Omega_{x}=(x_{\mathrm{L}},x_{\mathrm{R}})$ with $L:=|\Omega_{x}|$, let $T>0$ and set $\Omega=\Omega_{x}\times(0,T)$. Over a fixed bed $b:\overline{\Omega_{x}}\to\mathbb{R}$ the one-dimensional shallow water equations read

$$\partial_{t}h+\partial_{x}q=0,\qquad\partial_{t}q+\partial_{x}\!\Big(\frac{q^{2}}{h}+\tfrac{1}{2}gh^{2}\Big)=-\,g\,h\,\partial_{x}b,$$

with depth $h>0$, discharge $q=hu$, velocity $u$ and gravitational acceleration $g$; $c=\sqrt{gh}$ is the celerity and $F=u/c$ the Froude number. Throughout, the free-surface elevation $\eta:=h+b$ replaces the depth as the first unknown.

The following reformulation is classical [68, 58]; we record it with its short proof because the construction relies on its exact form.

###### Lemma 1 (Free-surface form [68, 58]).

Let $b\in C^{1}(\Omega_{x})$ and let $(h,q)$ be a classical solution of (1) with $h>0$. Then $(\eta,q)$, $\eta=h+b$, is a classical solution of

$$\partial_{t}\eta+\partial_{x}q=0,\qquad\partial_{t}q+\partial_{x}\Phi=g\,b\,\partial_{x}\eta,\qquad\Phi:=\frac{q^{2}}{h}+\tfrac{1}{2}g\,\eta^{2},\quad h=\eta-b,$$

and conversely.

###### Proof.

Since $b$ is independent of time, $\partial_{t}\eta=\partial_{t}h$ and the mass equations coincide. Substituting $h=\eta-b$ in the hydrostatic term gives

$$\partial_{x}\big(\tfrac{1}{2}gh^{2}\big)=\partial_{x}\big(\tfrac{1}{2}g\eta^{2}\big)-g\,b\,\partial_{x}\eta-g\,\eta\,\partial_{x}b+g\,b\,\partial_{x}b,\qquad-g\,h\,\partial_{x}b=-g\,\eta\,\partial_{x}b+g\,b\,\partial_{x}b.$$

The terms $-g\eta\,\partial_{x}b$ and $gb\,\partial_{x}b$ appear on both sides of the momentum equation and cancel, leaving the second equation of (2). Each step is an algebraic identity between $C^{1}$ functions and can be read in either direction. ∎

This change of variables underlies the surface-gradient and pre-balanced finite-volume formulations. The momentum flux $\Phi$ and the right-hand side $g\,b\,\partial_{x}\eta$ of (2) are the two quantities on which the construction of Section 3 operates.

### 2.2 Steady states and the lake at rest

As is well known [18, 66], setting $\partial_{t}\equiv 0$ in (2) characterises smooth steady states by constancy of the discharge $q$ and of the total head

$$H:=\eta+\frac{u^{2}}{2g}.$$

Among them, the lake at rest

$$q\equiv 0,\qquad\eta\equiv\eta^{\star}>\max_{\overline{\Omega_{x}}}b$$

is the state whose exact preservation defines the $C$-property. The two formulations realise (4) differently. In the conservative variables, $\partial_{x}(\tfrac{1}{2}gh^{2})=-gh\,\partial_{x}b\neq 0$ wherever $\partial_{x}b\neq 0$, so the flux gradient and the source are individually non-zero and cancel only in sum; a discretisation must reproduce that cancellation. In the free-surface variables,

$$\Phi\equiv\tfrac{1}{2}g(\eta^{\star})^{2},\qquad\partial_{x}\Phi\equiv 0,\qquad g\,b\,\partial_{x}\eta\equiv 0,$$

so both sides of the momentum equation vanish separately and pointwise, for every bed, with no cancellation between large quantities; this observation is the basis of the surface-gradient and pre-balanced schemes [68, 58]. Preserving (4) is therefore a matter of not destroying a structure the continuous equations already possess. The reformulation has one cost: the right-hand side of (2) is not a flux divergence, so the space–time divergence theorem does not convert it into a boundary integral. That conversion is precisely the hypothesis on which the inherited WE-PINN residual rests, and Section 3.4 restores the missing structure.

### 2.3 The stationary step transition

Let $b$ be discontinuous at $x_{0}\in\Omega_{x}$. For a function $v$ with one-sided limits at $x_{0}$ we write $v_{\pm}:=v(x_{0}^{\pm})$ and $[\![\,v\,]\!]:=v_{+}-v_{-}$, and assume $[\![\,b\,]\!]\neq 0$. The exact solution then carries a stationary wave pinned at $x_{0}$. The two conditions satisfied by this wave have different logical status.

The mass equation of (2) is in divergence form and contains no product with $b$; it therefore holds across $x_{0}$ in $\mathcal{D}^{\prime}(\Omega)$, and its Rankine–Hugoniot condition [44] for a discontinuity of speed $s$ is $-s[\![\,\eta\,]\!]+[\![\,q\,]\!]=0$. The wave is pinned to the bed, so $s=0$ and

$$[\![\,q\,]\!]=0.$$

Condition (6) is a consequence of the equations. The momentum equation supplies no counterpart: its right-hand side is the nonconservative product $g\,b\,\partial_{x}\eta$, in which a function discontinuous at $x_{0}$ multiplies a measure charging $x_{0}$, and such a product is not determined by (2) [21]. A closure must be prescribed. Following [1] we impose conservation of the total head,

$$[\![\,H\,]\!]=[\![\,\;\eta+\frac{u^{2}}{2g}\;\,]\!]=0,$$

which, since $\eta$ carries the bed elevation, is the classical energy-conserving (Bernoulli) condition of open-channel hydraulics [18, 32], $h_{-}+b_{-}+u_{-}^{2}/(2g)=h_{+}+b_{+}+u_{+}^{2}/(2g)$. We call (6)–(7) the *stationary step transition*. It does not conserve momentum; the defect, recalled in Proposition 7, equals the horizontal force exerted by the step on the flow, which the one-dimensional equations do not determine [6, 62]. The momentum-based closure of [6] is equally admissible and produces different intermediate states; in the formulation below the closure enters through a single residual, so replacing (7) modifies one term of the objective and nothing else. In resonant regimes the closure carries its own non-uniqueness [34, 28], which the method inherits.

Eliminating $u_{+}=q/h_{+}$ between (6) and (7) reduces the transition to a scalar equation for the conjugate depth. The following lemma is the classical specific-energy analysis of open-channel hydraulics [18, 32], used in the same form in [1]; we include a short proof for completeness.

###### Lemma 2 (Conjugate depths at a step [18, 1]).

Let $q\neq 0$, let $H_{-}$ be the head of the left trace and set $A:=H_{-}-b_{+}$. A depth $h_{+}>0$ satisfies (6)–(7) if and only if

$$f(h_{+})=0,\qquad f(h):=h^{3}-A\,h^{2}+\frac{q^{2}}{2g}.$$

Assume $A>0$. Then $f$ has two positive roots, counted with multiplicity, if and only if

$$\frac{q^{2}}{2gA^{3}}\ \leq\ \frac{4}{27},$$

and none otherwise. When (9) is strict, the roots satisfy $0<h^{\mathrm{sup}}<\tfrac{2}{3}A<h^{\mathrm{sub}}<A$, and the Froude number of the corresponding state is

$$F^{2}=\frac{q^{2}}{g\,h^{3}}=\frac{2(A-h)}{h},$$

so that $h^{\mathrm{sup}}$ is supercritical and $h^{\mathrm{sub}}$ subcritical. Equality in (9) holds exactly when the roots coalesce at the critical depth $\tfrac{2}{3}A=(q^{2}/g)^{1/3}$.

###### Proof.

With $u_{+}=q/h_{+}$, (7) reads $h_{+}-A+q^{2}/(2gh_{+}^{2})=0$, and multiplication by $h_{+}^{2}>0$ gives (8). Since $f^{\prime}(h)=h(3h-2A)$, $f$ has a local maximum $f(0)=q^{2}/(2g)>0$ and a local minimum $f(\tfrac{2}{3}A)=q^{2}/(2g)-\tfrac{4}{27}A^{3}$; the product of the three roots is $-q^{2}/(2g)<0$, so exactly one root is negative, and $f$ has two positive roots if and only if $f(\tfrac{2}{3}A)\leq 0$, which is (9). If the inequality is strict, $f(0)>0$, $f(\tfrac{2}{3}A)<0$ and $f(A)=q^{2}/(2g)>0$ locate the roots. At a root, $q^{2}/(2g)=h^{2}(A-h)$, whence (10), which exceeds one if and only if $h<\tfrac{2}{3}A$. At equality, $\tfrac{2}{3}A$ is a double root and $q^{2}=2g\cdot\tfrac{4}{9}A^{2}\cdot\tfrac{1}{3}A=gh^{3}$, i.e. $F=1$. ∎

Combining Lemma 2 with the wave curves of the homogeneous system yields the five wet-bed configurations of the Riemann problem at a step classified in [1]. For the construction that follows, the essential consequence of (6)–(7) is that only $q$ and $H$ are continuous across $x_{0}$, whereas $[\![\,\eta\,]\!]=[\![\,h\,]\!]+[\![\,b\,]\!]\neq 0$ in general. Theorem 2 converts this observation into a quantitative obstruction for approximation spaces with a continuous free surface.

### 2.4 Standing assumptions and notation

The bed is allowed finitely many jump discontinuities $x_{\mathrm{L}}=e_{0}<e_{1}<\dots<e_{M}<e_{M+1}=x_{\mathrm{R}}$ and is smooth between them. We set

$$\Omega_{k}:=(e_{k},e_{k+1}),\qquad{\Omega_{k}^{T}}:=\Omega_{k}\times(0,T),\qquad k=0,\dots,M.$$

The jump abscissae are not supplied to the method; Section 3.2 recovers them from $b$.

###### Assumption 1 (Bathymetry).

$b|_{\Omega_{k}}$ extends to a function of $C^{1}(\overline{\Omega_{k}})$ for every $k$, and $b$ is evaluated exactly at every node used below.

###### Assumption 2 (Admissible states).

$(\eta,q)\in L^{\infty}({\Omega_{k}^{T}})^{2}$ and $h:=\eta-b\geq h_{\min}>0$ almost everywhere on ${\Omega_{k}^{T}}$, for every $k$.

The positive constant $h_{\min}$ is the depth floor of Section 3.6. Under Assumptions 1–2, $\Phi\in L^{\infty}({\Omega_{k}^{T}})$. The implementation evaluates the momentum flux through the regularised depth $h_{\delta}:=\max\{\eta-b,h_{\min}\}$, which equals $h$ under Assumption 2, so the analysis concerns the residual that is actually assembled. Dry states ($h\to 0$) are excluded.

The admissible control volumes on $\Omega_{k}$ are the axis-aligned rectangles

$$\mathcal{K}_{k}:=\big\{K=[x_{1},x_{2}]\times[t_{1},t_{2}]\ :\ [x_{1},x_{2}]\subset\overline{\Omega_{k}},\ [t_{1},t_{2}]\subset[0,T],\ x_{1}<x_{2},\ t_{1}<t_{2}\big\},$$

parameterised by $(x_{1},x_{2},t_{1},t_{2})\in\mathbb{R}^{4}$; a property holds *for almost every* $K\in\mathcal{K}_{k}$ when it holds for almost every parameter with respect to four-dimensional Lebesgue measure. For $K\in\mathcal{K}_{k}$ we write $\Delta x=x_{2}-x_{1}$, $\Delta t=t_{2}-t_{1}$ and $|K|=\Delta x\,\Delta t$. These are the extents of the single control volume $K$, not the spacing of a mesh: the control volumes of Section 3.3 are placed at random, overlap, and form no structured grid, so that $\Delta x$ and $\Delta t$ are attributes of each cell and no neighbouring cell, node spacing or grid index is implied. The Gauss–Legendre nodes and weights on $[-1,1]$ are $\{\xi_{p},w_{p}\}_{p=1}^{Q}$, normalised by

$$\sum_{p=1}^{Q}w_{p}=2,$$

and their images on $K$ are $x_{p}=\tfrac{1}{2}(x_{1}+x_{2})+\tfrac{\Delta x}{2}\xi_{p}$ and $t_{p}=\tfrac{1}{2}(t_{1}+t_{2})+\tfrac{\Delta t}{2}\xi_{p}$.

## 3 Method

### 3.1 The inherited weak space–time residual

For a homogeneous system $\partial_{t}U+\partial_{x}F(U)=0$, the space–time flux $J(U):=(F(U),U)$ turns the law into $\nabla_{x,t}\cdot J(U)=0$, whose integral form over an axis-aligned rectangle $D=[x_{1},x_{2}]\times[t_{1},t_{2}]\subset\overline{\Omega}$ is the classical integral conservation law [44, 29]

$$\int_{x_{1}}^{x_{2}}\!\big[U(x,t_{2})-U(x,t_{1})\big]\mathrm{d}x+\int_{t_{1}}^{t_{2}}\!\big[F(U(x_{2},t))-F(U(x_{1},t))\big]\mathrm{d}t=0.$$

Three properties of (13) are used unchanged. It involves only the traces of $U$ and $F(U)$ on the four faces of $D$, so it is meaningful for $U\in L^{\infty}$ and requires no derivative of the approximation; it remains bounded when $U$ is discontinuous and encodes the Rankine–Hugoniot conditions implicitly; and it holds on every bounded Lipschitz region, so a family of test volumes need not form a partition of $\Omega$. WE-PINNs [52] penalise the volume-weighted mean square of the left-hand side of (13) over a sampled family of control volumes, evaluate the face integrals by Gauss–Legendre quadrature, and impose the initial condition exactly through a temporal ansatz $U_{\theta}=(1-\tau)U_{0}+\tau\mathcal{N}_{\theta}$ with $\tau(0)=0$.

Three hypotheses of that construction fail for (2). The law is not homogeneous, so (13) is not available; the ansatz is globally continuous in $x$, whereas Section 2.3 requires $[\![\,\eta\,]\!]\neq 0$ at a bed step; and the entropy machinery has no established counterpart for a stationary wave at a bed discontinuity. The first two failures are addressed in Sections 3.4–3.5 and Section 3.2, respectively. The entropy and total-variation terms of the original framework are not used in the formulation analysed here.

The input of the method is $\Omega_{x}$, $T$, the bed $b$ and the initial conditions $\eta_{0},u_{0}$, each supplied as a function that can be evaluated pointwise. No information about the solution is used: the number and position of the bed discontinuities, the domain decomposition, the normalisation scales and the boundary treatment are all derived from these inputs.

### 3.2 Locating the bed discontinuities and decomposing the domain

The discontinuities of $b$ are a property of the data, not of the flow, so locating them requires no knowledge of the solution; the operation is the analogue of a finite-volume code evaluating $b$ at cell interfaces. With $\mathrm{osc}(b):=\max_{\overline{\Omega_{x}}}b-\min_{\overline{\Omega_{x}}}b$, set

$$\mathrm{tol}:=\max\big\{10^{-4}\max\{\mathrm{osc}(b),1\},\,10^{-12}\big\}.$$

The detector scans $b$ on a uniform grid, flags every interval across which the increment of $b$ exceeds $\mathrm{tol}$, bisects it to a candidate abscissa $x_{0}$, and confirms the candidate by comparing the symmetric increments $j_{k}:=b(x_{0}+d_{k})-b(x_{0}-d_{k})$ at the probe distances $d_{1}=10^{-7}L$ and $d_{2}=10^{-2}d_{1}$, accepting when

$$|j_{2}|\geq\tfrac{1}{2}|j_{1}|\qquad\text{and}\qquad|j_{2}|\geq\mathrm{tol}.$$

At a genuine jump $j_{k}\to[\![\,b\,]\!]\neq 0$, so $j_{2}/j_{1}\to 1$ and both inequalities hold. If instead $b$ is Lipschitz with constant $L_{b}$ near $x_{0}$, then $|j_{2}|\leq 2L_{b}d_{2}=2L_{b}\times 10^{-9}L$ and the second inequality fails whenever $2L_{b}d_{2}<\mathrm{tol}$, that is, unless the slope exceeds $\mathrm{tol}/(2d_{2})$. The confirmation test is thus exact in the limit $d_{1}\to 0$; the bracketing stage that precedes it can still miss a genuine jump immediately preceded by a steep smooth feature, a situation in which the well-balanced property nevertheless survives (Remark 2).

The accepted abscissae define the sub-domains $\Omega_{k}$ of Section 2.4. Each $\Omega_{k}$ carries its own network, so the global approximation is smooth inside every sub-domain and admits a jump at every interior node $e_{m}$. A single total budget $N$ of control volumes — a number of space–time cells, not a product of counts in $x$ and in $t$ — is shared among the sub-domains in proportion to their widths,

$$N_{k}=\max\Big\{8,\ \Big[\,N\,\frac{|\Omega_{k}|}{L}\,\Big]\Big\},$$

where $[\,\cdot\,]$ denotes rounding to the nearest integer. Each sub-domain is flagged constant-bed or variable-bed by sampling $b$ at interior points; the flag decides whether the volume term of the source is assembled. All bed and initial-condition values attached to $\Omega_{k}$ are evaluated at abscissae pulled a distance $10^{-9}|\Omega_{k}|$ inside $\Omega_{k}$, which makes every trace one-sided at a bed jump; the shift is applied to the bed and the initial conditions, which genuinely jump, and never to the network input.

### 3.3 Space–time control volumes

On each sub-domain the control volumes are axis-aligned space–time rectangles of equal size centred on randomly placed points. With $L_{x}:=|\Omega_{k}|$ and $L_{t}:=T$, the centres are

$$x_{i}^{c}=e_{k}+L_{x}\,U_{i},\qquad t_{i}^{c}=L_{t}\,V_{i},\qquad i=0,\dots,N_{k}-1,$$

where $U_{0},\dots,U_{N_{k}-1},V_{0},\dots,V_{N_{k}-1}$ are independent random variables, uniformly distributed on $[0,1]$ and drawn once with a fixed seed. The half-widths are

$$h_{x}=\min\Big\{\frac{L_{x}}{n_{x}^{\mathrm{eq}}}\frac{\gamma}{2},\frac{L_{x}}{2}\Big\},\qquad h_{t}=\min\Big\{\frac{L_{t}}{n_{t}^{\mathrm{eq}}}\frac{\gamma}{2\alpha_{\mathrm{c}}},\frac{L_{t}}{2}\Big\},\qquad n_{x}^{\mathrm{eq}}=\sqrt{\tfrac{N_{k}L_{x}}{L_{t}}},\quad n_{t}^{\mathrm{eq}}=\sqrt{\tfrac{N_{k}L_{t}}{L_{x}}},$$

with overlap factor $\gamma>0$ and aspect ratio $\alpha_{\mathrm{c}}>0$, and the cell $K_{i}=[x_{1}^{i},x_{2}^{i}]\times[t_{1}^{i},t_{2}^{i}]$ is obtained by clipping $x_{i}^{c}\mp h_{x}$ to $\overline{\Omega_{k}}$ and $t_{i}^{c}\mp h_{t}$ to $[0,T]$. The counts $n_{x}^{\mathrm{eq}}$ and $n_{t}^{\mathrm{eq}}$ are those of an *equivalent* lattice with $N_{k}$ cells and serve only to fix the cell size; no such lattice is built. Every unclipped cell therefore has the same extents $\Delta x=2h_{x}$, equal to $\gamma\sqrt{L_{x}L_{t}/N_{k}}$ when the minimum in (18) is not active, and $\Delta t=2h_{t}$, clipped cells near $\partial\Omega_{k}$ or $t\in\{0,T\}$ being smaller. In what follows $\Delta x$ always denotes this cell width and never a grid spacing, and refining means increasing $N_{k}$, which shrinks the cells as $N_{k}^{-1/2}$ while their centres remain random. For $\gamma>1$ the cells overlap and, after clipping, may leave parts of ${\Omega_{k}^{T}}$ uncovered. Both are admissible, since (13) holds on every bounded Lipschitz region: the family is a Monte Carlo collection of test regions, not a mesh (Fig. 1). The random placement is compatible with the analysis of Section 4: the well-balanced property is proved cell by cell, and consistency is a statement about all rectangles. Coverage must nevertheless be monitored, because the weak identity is enforced only where a cell reaches. The family is constructed once from the geometry alone and is never adapted to the solution, which permits the pre-computation of Section 5. Clipping guarantees

$$K_{i}\in\mathcal{K}_{k},\qquad\text{hence}\qquad b\in C^{1}(K_{i})$$

under Assumption 1, which is the hypothesis under which the integration by parts of Section 3.4 is legitimate.

Figure 1: An unstructured, overlapping space–time control-volume family for a domain with a single bed jump: cell centres (left) and a sample of the control volumes (right), coloured by sub-domain. The dashed line marks the bed jump; no cell straddles it. The family is generated once from the geometry alone, by placing the cell centres independently and uniformly at random.

###### Remark 1 (Cell shape).

Nothing in the formulation requires rectangles: any bounded Lipschitz region may serve as a test region. Rectangles are used because the boundary splits into four axis-aligned faces carrying one-dimensional Gauss–Legendre rules, because clipping delivers (19) immediately, and because the bed-slope correction takes an elementary form, the two horizontal faces sharing the abscissae $x_{p}$ and the two lateral faces the instants $t_{p}$. For another shape, the boundary quadrature must reproduce $\oint_{\partial K}n\,\mathrm{d}s=0$ exactly for Theorem 1 to survive, and the shift (24) must be redefined accordingly.

### 3.4 A source term that never differentiates the network

Let $K=[x_{1},x_{2}]\times[t_{1},t_{2}]\in\mathcal{K}_{k}$ and let $(\eta,q)$ satisfy Assumption 2. Integrating (2) over $K$ and applying the divergence theorem to the conservative part yields the weak residuals

$$\displaystyle\mathcal{R}^{\mathrm{m}}(K) \displaystyle=\int_{x_{1}}^{x_{2}}\!\big[\eta(x,t_{2})-\eta(x,t_{1})\big]\mathrm{d}x+\int_{t_{1}}^{t_{2}}\!\big[q(x_{2},t)-q(x_{1},t)\big]\mathrm{d}t,$$

$$\displaystyle\mathcal{R}^{\mathrm{p}}(K) \displaystyle=\int_{x_{1}}^{x_{2}}\!\big[q(x,t_{2})-q(x,t_{1})\big]\mathrm{d}x+\int_{t_{1}}^{t_{2}}\!\big[\Phi(x_{2},t)-\Phi(x_{1},t)\big]\mathrm{d}t-\mathcal{S}(K),$$

in which $\mathcal{S}(K)$ represents $\int_{K}g\,b\,\partial_{x}\eta$. As it stands, this integral requires a derivative of the solution. We remove that requirement by integrating by parts in $x$ (the elementary Leibniz identity), which is legitimate because $b\in C^{1}(K)$ by (19), and which transfers the derivative from the solution onto the bed:

$$\mathcal{S}(K):=g\!\int_{t_{1}}^{t_{2}}\!\big[b(x_{2})\eta(x_{2},t)-b(x_{1})\eta(x_{1},t)\big]\mathrm{d}t-g\!\int_{t_{1}}^{t_{2}}\!\!\int_{x_{1}}^{x_{2}}\!\eta(x,t)\,b^{\prime}(x)\,\mathrm{d}x\,\mathrm{d}t.$$

The right-hand side of (22) is well defined for $\eta\in L^{\infty}(K)$, and Lemma 3 identifies it with the pairing of $b$ against the distributional derivative $D_{x}\eta$, which is meaningful because $b$ is continuous on the cell even where $\eta$ is not. We take (22) as the definition of the source contribution. Consequently the residual pair (20)–(21) never differentiates the approximation and remains a statement about point values of $\eta$ and $q$, whether or not the solution is discontinuous inside $K$; by Proposition 1, its common zeros over $\mathcal{K}_{k}$ are exactly the weak solutions of (2) on ${\Omega_{k}^{T}}$. When $b\equiv b_{0}$ is constant on $\Omega_{k}$, the volume term vanishes identically and is not assembled, while the face term reduces to $g\,b_{0}\int_{t_{1}}^{t_{2}}[\eta(x_{2},t)-\eta(x_{1},t)]\mathrm{d}t$.

### 3.5 The quadrature-consistent bed-slope correction

This is the element that makes the method well balanced. It applies to a quadrature rule on arbitrary space–time cells the classical requirement that the discrete source balance the discrete flux exactly at equilibrium [5, 43, 50]. The face integrals of (22) are evaluated with the $Q$-point rule already used for the fluxes, and the volume term with the tensor-product $Q\times Q$ rule:

$$\mathcal{S}_{Q}(K)=\frac{g\Delta t}{2}\sum_{p}w_{p}\big[b(x_{2})\eta(x_{2},t_{p})-b(x_{1})\eta(x_{1},t_{p})\big]-\frac{g\Delta x\Delta t}{4}\sum_{p,r}w_{p}w_{r}\,\eta(x_{p},t_{r})\,\tilde{b}^{\prime}(x_{p}).$$

At the lake at rest, $\eta\equiv\eta^{\star}$, the first term collapses to $g\eta^{\star}\Delta t\,(b(x_{2})-b(x_{1}))$, the *exact* bed increment across the cell, while the second collapses to $g\eta^{\star}\Delta t\,\frac{\Delta x}{2}\sum_{p}w_{p}\,\tilde{b}^{\prime}(x_{p})$, a *quadrature* of the same increment. If $\tilde{b}^{\prime}$ were the nominal bed slope, the two would differ by the quadrature error and the $C$-property would be lost. The remedy is to make the quadrature exact for this one integrand by construction. Let $b^{\prime}(x_{p})$ denote any available approximation of the bed derivative at the nodes, let $G_{Q}(K)=\frac{\Delta x}{2}\sum_{p}w_{p}\,b^{\prime}(x_{p})$ be the corresponding approximation of $\int_{x_{1}}^{x_{2}}b^{\prime}$, and use the shifted slope

$$\tilde{b}^{\prime}(x_{p}):=b^{\prime}(x_{p})+\frac{\big(b(x_{2})-b(x_{1})\big)-G_{Q}(K)}{\Delta x},$$

a shift by a constant on each cell, which by (12) satisfies

$$\frac{\Delta x}{2}\sum_{p}w_{p}\,\tilde{b}^{\prime}(x_{p})=b(x_{2})-b(x_{1}).$$

The two terms of (23) then cancel identically at the equilibrium. Identity (25) is the single algebraic fact behind Theorem 1, and three of its features deserve emphasis. First, the shift is defined *from* the computed value $G_{Q}(K)$, so the cancellation is exact whatever $b^{\prime}$ is, accurate or not, and indeed whether or not $b$ is differentiable on the cell. Second, since $\Delta x$ and the nodes are cell-dependent, (24) is defined for overlapping, non-uniform and unstructured families exactly as for a mesh. Third, the only information about the bathymetry entering the equilibrium cancellation is the pair of face values $b(x_{1})$, $b(x_{2})$. Consistency is unaffected: the shift is of the order of the quadrature error it cancels when $b$ is smooth, and equals $J/\Delta x+O(1)$ when $b$ carries a jump of height $J$ inside the cell (Propositions 3–4).

### 3.6 Coupling at a bed discontinuity, boundary conditions and positivity

At each detected jump $e_{m}$ the traces of the two adjacent networks are coupled through the stationary step transition. Writing $b_{\mp}=b(e_{m}^{\mp})$, $\eta_{\mp},q_{\mp}$ for the corresponding traces and $u_{\mp}=q_{\mp}/\max\{\eta_{\mp}-b_{\mp},h_{\min}\}$, the interface residuals are

$$r_{q}(t)=\tau(t)\big(q_{-}-q_{+}\big),\qquad r_{H}(t)=\tau(t)\Big[\Big(\eta_{-}+\frac{u_{-}^{2}}{2g}\Big)-\Big(\eta_{+}+\frac{u_{+}^{2}}{2g}\Big)\Big],$$

evaluated at $N_{\Gamma}Q$ Gauss points in time, $N_{\Gamma}$ being a prescribed number of time intervals on the interface, independent of the control-volume family and used for the outer boundary conditions as well. The factor $\tau$ is the temporal blending of (29), with $\tau(0)=0$ and $\tau>0$ for $t>0$. It deactivates the conditions at $t=0$, where they are incompatible with a Riemann initial condition with $q_{l}\neq q_{r}$; (6)–(7) are in any case statements about $t>0$. Both residuals vanish identically at the lake at rest, so the coupling does not interfere with the $C$-property.

At each outer boundary one scalar condition is imposed, matching the number of incoming characteristics for subcritical flow. The transmissive treatment is the standard characteristic condition [61]: it freezes the incoming Riemann invariant at the value carried by the initial condition,

$$\big(u+2\sqrt{gh}\big)(x_{\mathrm{L}},t)=W_{\mathrm{L}},\qquad\big(u-2\sqrt{gh}\big)(x_{\mathrm{R}},t)=W_{\mathrm{R}},$$

with $W_{\mathrm{L}}=u_{0}(x_{\mathrm{L}})+2\sqrt{gh_{0}(x_{\mathrm{L}})}$ and $W_{\mathrm{R}}=u_{0}(x_{\mathrm{R}})-2\sqrt{gh_{0}(x_{\mathrm{R}})}$. This is exact for a Riemann problem truncated to a finite window as long as no wave has reached the boundary, and remains exact after a rarefaction has reached it, since $u+2c$ is constant through a $1$-rarefaction; it degrades only if a shock crosses the boundary. The wall treatment imposes $q=0$ at both ends, and a Dirichlet treatment pinning both components to the initial condition is also available. Positivity is encouraged by the one-sided quadratic barrier

$$\mathcal{L}_{\mathrm{P}}=\Big\langle\big(\max\{0,\;h_{\mathrm{safe}}-h_{\theta}\}\big)^{2}\Big\rangle,$$

averaged over the cell faces and the interface nodes, and the hard floor $h_{\min}<h_{\mathrm{safe}}$ is applied inside $q^{2}/h$ and $q/h$ so that the objective remains finite. On wet beds satisfying Assumption 2 with $h\geq h_{\mathrm{safe}}$, both mechanisms are inactive.

### 3.7 Approximation and training objective

On $\Omega_{k}$ the solution is represented by

$$\eta_{\theta_{k}}=\big(1-\tau(t)\big)\eta_{0}+\tau(t)\,\mathcal{N}^{(1)}_{\theta_{k}},\qquad q_{\theta_{k}}=\big(1-\tau(t)\big)q_{0}+\tau(t)\,\mathcal{N}^{(2)}_{\theta_{k}},\qquad\tau(t)=\tanh(\alpha t),\ \ \alpha=\frac{c_{\tau}}{T},$$

where $\mathcal{N}_{\theta_{k}}=(\mathcal{N}^{(1)}_{\theta_{k}},\mathcal{N}^{(2)}_{\theta_{k}})$ is a feedforward network acting on the affinely rescaled coordinates of $\overline{{\Omega_{k}^{T}}}$ and $q_{0}=(\eta_{0}-b)u_{0}$. Since $\tau(0)=0$, the initial condition holds exactly and pointwise, including for discontinuous Riemann initial conditions, so no initial-condition term appears in the objective; since $\eta_{0},q_{0}$ are read one-sidedly, the ansatz is discontinuous at a bed jump exactly where the initial conditions are. The constant $c_{\tau}>0$ concentrates the blending over the initial fraction $2/c_{\tau}$ of the window, so that the network is free to develop the solution early; it is an input and is not tied to the control volumes, which carry no layer structure in time.

The two cell residuals have different physical dimensions and may differ by orders of magnitude, so they are normalised by scales built from the initial conditions alone. With $\eta_{\mathrm{sc}}=\max_{\overline{\Omega_{x}}}|\eta_{0}|$ and $u_{\mathrm{sc}}=\sqrt{g\max_{\overline{\Omega_{x}}}h_{0}}$,

$$S_{\mathrm{m}}=\frac{\eta_{\mathrm{sc}}u_{\mathrm{sc}}}{L},\quad S_{\mathrm{p}}=\frac{g\eta_{\mathrm{sc}}^{2}}{L},\quad S_{q}=\eta_{\mathrm{sc}}u_{\mathrm{sc}},\quad S_{H}=\eta_{\mathrm{sc}},\quad S_{W}=u_{\mathrm{sc}}.$$

Dividing a cell residual by $|K|S$ compares it with the size of its constituent terms, uniformly over cells of different sizes. Denoting by $\{K_{i}^{k}\}_{i=1}^{N_{k}}$ the cells of $\Omega_{k}$ and by $\mathcal{R}^{\mathrm{m}}_{Q},\mathcal{R}^{\mathrm{p}}_{Q}$ the quadrature residuals of Definition 1, the objective is

$$\mathcal{L}(\theta)=\mathcal{L}_{\mathrm{m}}+\mathcal{L}_{\mathrm{p}}+\lambda_{\mathrm{I}}\mathcal{L}_{\mathrm{I}}+\lambda_{\mathrm{B}}\mathcal{L}_{\mathrm{B}}+\lambda_{\mathrm{P}}\mathcal{L}_{\mathrm{P}},$$

with

$$\displaystyle\mathcal{L}_{\mathrm{m}} \displaystyle=\frac{1}{M+1}\sum_{k=0}^{M}\frac{1}{N_{k}}\sum_{i=1}^{N_{k}}\bigg(\frac{\mathcal{R}^{\mathrm{m}}_{Q}(K_{i}^{k})}{|K_{i}^{k}|\,S_{\mathrm{m}}}\bigg)^{2},\qquad\mathcal{L}_{\mathrm{p}}=\frac{1}{M+1}\sum_{k=0}^{M}\frac{1}{N_{k}}\sum_{i=1}^{N_{k}}\bigg(\frac{\mathcal{R}^{\mathrm{p}}_{Q}(K_{i}^{k})}{|K_{i}^{k}|\,S_{\mathrm{p}}}\bigg)^{2},$$

$$\displaystyle\mathcal{L}_{\mathrm{I}} \displaystyle=\big\langle(r_{q}/S_{q})^{2}\big\rangle+\big\langle(r_{H}/S_{H})^{2}\big\rangle,\qquad\mathcal{L}_{\mathrm{B}}=\sum_{\text{ends}}\big\langle r_{\mathrm{B}}^{2}\big\rangle,$$

where $\langle\cdot\rangle$ is the arithmetic mean over the corresponding node set and $r_{\mathrm{B}}$ is the boundary residual of Section 3.6, normalised by $S_{W}$ for the transmissive and by $S_{q}$ for the wall treatment. The well-balanced property, the interface closure and the boundary treatment are thus separate terms of one objective and can be modified independently. An entropy residual built on the classical energy–entropy pair [10] $E=\tfrac{1}{2}qu+\tfrac{1}{2}gh^{2}+ghb$, $G=(\tfrac{1}{2}qu+gh^{2}+ghb)u$ is implemented but disabled throughout.

## 4 Theoretical analysis

This section establishes the properties on which the method rests. Section 4.1 identifies the source functional with the geometric source and characterises the zeros of the continuous residuals. Section 4.2 proves that the fully discrete residual annihilates the lake at rest under hypotheses weaker than those used to construct it, and deduces that the equilibrium is an exact global minimiser of the objective. Section 4.3 quantifies the perturbation introduced by the bed-slope correction, Section 4.4 proves that the sub-domain decomposition is necessary, and Section 4.5 records the reduction to the homogeneous formulation and the conservation properties. Section 4.6 discusses the limitations of the analysis and directions for future work.

### 4.1 The source pairing and consistency of the weak residual

For $L^{\infty}$ data the traces in (20)–(22) exist, as limits of averages, for almost every $K\in\mathcal{K}_{k}$; for the neural approximation (29), which is continuous on $\overline{{\Omega_{k}^{T}}}$ whenever $(\eta_{0},q_{0})$ are continuous on $\overline{\Omega_{k}}$, they are then classical and every statement below holds for every $K\in\mathcal{K}_{k}$.

The next lemma is a direct consequence of the integration-by-parts formula for functions of bounded variation [2, Ch. 3]; it identifies the functional (22) with the geometric source rather than with a substitute for it.

###### Lemma 3 (Source pairing).

Let Assumption 1 hold, and let $\eta(\cdot,t)\in BV(\Omega_{k})$ for almost every $t$, with $\sup_{t}\mathrm{TV}(\eta(\cdot,t))<\infty$. Let $K\in\mathcal{K}_{k}$ be such that, for almost every $t\in[t_{1},t_{2}]$, $x_{1}$ and $x_{2}$ are points of approximate continuity of $\eta(\cdot,t)$. Then

$$\mathcal{S}(K)=g\int_{t_{1}}^{t_{2}}\!\int_{[x_{1},x_{2}]}b(x)\,\mathrm{d}\big(D_{x}\eta(\cdot,t)\big)(x)\,\mathrm{d}t,$$

where $D_{x}\eta(\cdot,t)$ is the distributional derivative of $\eta(\cdot,t)$, a finite Radon measure. In particular $\mathcal{S}(K)=\int_{K}g\,b\,\partial_{x}\eta$ whenever the latter is classically defined.

###### Proof.

For fixed admissible $t$, the integration-by-parts formula for a $BV$ function against $b\in C^{1}([x_{1},x_{2}])$ [2] gives $\int_{[x_{1},x_{2}]}b\,\mathrm{d}(D_{x}\eta(\cdot,t))=b(x_{2})\eta(x_{2},t)-b(x_{1})\eta(x_{1},t)-\int_{x_{1}}^{x_{2}}\eta\,b^{\prime}\,\mathrm{d}x$, the boundary terms being unambiguous at points of approximate continuity. The uniform total-variation bound makes the left-hand side bounded and measurable in $t$, and $\eta\,b^{\prime}\in L^{\infty}(K)$ justifies Fubini’s theorem for the last term; multiplying by $g$ and integrating over $[t_{1},t_{2}]$ gives (34). ∎

For homogeneous conservation laws, the equivalence between the integral form (13) on rectangles and the distributional form is classical [20, 29]. The next result extends it to (2) with the source in the form (22), and licenses the use of (20)–(21) as a training residual. The proof follows the standard mollification argument; only the treatment of the source terms $C$ and $D$ below is specific to the present setting.

###### Proposition 1 (Consistency).

Let Assumptions 1–2 hold. The following are equivalent:

- (i) $\mathcal{R}^{\mathrm{m}}(K)=\mathcal{R}^{\mathrm{p}}(K)=0$ for almost every $K\in\mathcal{K}_{k}$;

- (ii) for every $\varphi\in C_{c}^{1}({\Omega_{k}^{T}})$,

  $$\displaystyle\int_{{\Omega_{k}^{T}}}\big(\eta\,\partial_{t}\varphi+q\,\partial_{x}\varphi\big)\,\mathrm{d}x\,\mathrm{d}t=0,$$

  $$\displaystyle\int_{{\Omega_{k}^{T}}}\Big(q\,\partial_{t}\varphi+\Phi\,\partial_{x}\varphi-g\,\eta\,\big(b\,\partial_{x}\varphi+b^{\prime}\,\varphi\big)\Big)\,\mathrm{d}x\,\mathrm{d}t=0.$$

Identities (35)–(36) state that $(\eta,q)$ solves (2) in $\mathcal{D}^{\prime}({\Omega_{k}^{T}})$, the source being understood through the Leibniz identity $g\,b\,\partial_{x}\eta=\partial_{x}(g\,b\,\eta)-g\,\eta\,b^{\prime}$, valid in $\mathcal{D}^{\prime}({\Omega_{k}^{T}})$ because $b\in C^{1}$. If moreover $(\eta,q)\in C(\overline{{\Omega_{k}^{T}}})^{2}$, “almost every” in (i) may be replaced by “every”.

###### Proof.

Set $A:=q$, $B:=\Phi$, $C:=g\,b\,\eta$ and $D:=g\,\eta\,b^{\prime}$, all in $L^{\infty}({\Omega_{k}^{T}})$. By (21)–(22),

$$\mathcal{R}^{\mathrm{p}}(K)=\int_{x_{1}}^{x_{2}}\!\big[A(x,t_{2})-A(x,t_{1})\big]\mathrm{d}x+\int_{t_{1}}^{t_{2}}\!\big[(B-C)(x_{2},t)-(B-C)(x_{1},t)\big]\mathrm{d}t+\int_{K}D.$$

Let $\rho_{\varepsilon}$ be a standard mollifier supported in the ball of radius $\varepsilon$, write $f_{\varepsilon}:=f*\rho_{\varepsilon}$, let $\omega\Subset{\Omega_{k}^{T}}$ with $\mathrm{dist}(\omega,\partial{\Omega_{k}^{T}})>\varepsilon$, and denote by $\mathcal{R}^{\mathrm{m}}_{\varepsilon}(K)$, $\mathcal{R}^{\mathrm{p}}_{\varepsilon}(K)$ the residuals formed with the mollified functions for $K\subset\omega$.

*(i)$\Rightarrow$(ii).* Every term of (20) and (37) is an integral over a face of $K$ or over $K$, so by Fubini’s theorem $\mathcal{R}^{\mathrm{m}}_{\varepsilon}(K)=\int\rho_{\varepsilon}(z)\mathcal{R}^{\mathrm{m}}(K-z)\,\mathrm{d}z$, and likewise for $\mathcal{R}^{\mathrm{p}}$. Translations preserve Lebesgue measure on the parameter space, so by (i) and Fubini’s theorem on the product set $\{(K,z):\mathcal{R}^{\mathrm{m}}(K-z)\neq 0\}$, for almost every $K$ one has $\mathcal{R}^{\mathrm{m}}(K-z)=0$ for almost every $z$; hence $\mathcal{R}^{\mathrm{m}}_{\varepsilon}(K)=\mathcal{R}^{\mathrm{p}}_{\varepsilon}(K)=0$ for almost every, and by continuity in the parameters for every, $K\subset\omega$. The mollified functions are smooth, so the fundamental theorem of calculus turns these identities into $\int_{K}(\partial_{t}\eta_{\varepsilon}+\partial_{x}q_{\varepsilon})=0$ and $\int_{K}(\partial_{t}A_{\varepsilon}+\partial_{x}(B_{\varepsilon}-C_{\varepsilon})+D_{\varepsilon})=0$ for every rectangle $K\subset\omega$; continuous integrands with vanishing integrals over all rectangles vanish identically, so

$$\partial_{t}\eta_{\varepsilon}+\partial_{x}q_{\varepsilon}=0,\qquad\partial_{t}A_{\varepsilon}+\partial_{x}(B_{\varepsilon}-C_{\varepsilon})+D_{\varepsilon}=0\qquad\text{on }\omega.$$

Multiplying by $\varphi\in C_{c}^{1}({\Omega_{k}^{T}})$ with $\mathrm{supp}\,\varphi\subset\omega$, integrating by parts and letting $\varepsilon\to 0$, using $f_{\varepsilon}\to f$ in $L^{1}_{\mathrm{loc}}$, gives (35)–(36).

*(ii)$\Rightarrow$(i).* Convolution commutes with constant-coefficient derivatives, so (ii) implies (38) on $\omega$, and integration over rectangles gives $\mathcal{R}^{\mathrm{m}}_{\varepsilon}(K)=\mathcal{R}^{\mathrm{p}}_{\varepsilon}(K)=0$ for every $K\subset\omega$. For $f\in L^{\infty}({\Omega_{k}^{T}})$, Fubini’s theorem and $f_{\varepsilon}\to f$ in $L^{1}(\omega)$ give, along a subsequence $\varepsilon_{j}\to 0$, convergence of the horizontal face integrals for almost every $(t_{1},t_{2})$ and of the vertical ones for almost every $(x_{1},x_{2})$, while $\int_{K}D_{\varepsilon_{j}}\to\int_{K}D$ for every $K$. Applying this to $f\in\{\eta,q,A,B-C\}$ yields $\mathcal{R}^{\mathrm{m}}(K)=\mathcal{R}^{\mathrm{p}}(K)=0$ for almost every $K\subset\omega$, and exhausting ${\Omega_{k}^{T}}$ by such $\omega$ gives (i). If $(\eta,q)$, hence $\Phi$, are continuous on $\overline{{\Omega_{k}^{T}}}$, both residuals are continuous in the parameters, and vanishing almost everywhere implies vanishing everywhere. ∎

Proposition 1 concerns the continuous residual on the whole family $\mathcal{K}_{k}$, whereas (31) involves finitely many control volumes and a quadrature rule; it is a consistency statement, and a zero of $\mathcal{L}$ is not by itself a weak solution. Two errors separate the two levels. The first is a sampling error, arising from the finiteness of the family and from incomplete coverage of ${\Omega_{k}^{T}}$. The second is a quadrature error, governed by the regularity of the integrand on each face. On a lateral face the integrand $t\mapsto\Phi(x_{j},t)$ is discontinuous whenever a wave of speed $s$ crosses the cell, that is whenever

$$\frac{s\,\Delta t}{\Delta x}\ \gtrsim\ 1,$$

and, as is well known [22], the Gauss–Legendre rule then converges at a rate governed by the discontinuity rather than by $Q$. The minimiser of the discrete objective is the network whose quadrature-visible residual vanishes, which need not resolve the discontinuity; this mechanism predicts a smearing of fast shocks that correlates with $s_{\max}h_{t}/h_{x}$ and is absent when the lateral integrands are Lipschitz, as for rarefactions.

### 4.2 Exact preservation of the lake at rest

###### Definition 1 (Discrete residuals).

Let $K\in\mathcal{K}_{k}$, $Q\geq 1$, and let $\beta=(\beta_{1},\dots,\beta_{Q})\in\mathbb{R}^{Q}$ be a nominal bed slope at the nodes $x_{p}$. Set

$$G_{Q}(K;\beta):=\frac{\Delta x}{2}\sum_{p=1}^{Q}w_{p}\beta_{p},\qquad\tilde{\beta}_{p}:=\beta_{p}+\frac{\big(b(x_{2})-b(x_{1})\big)-G_{Q}(K;\beta)}{\Delta x},$$

and define

$$\displaystyle\mathcal{R}^{\mathrm{m}}_{Q}(K) \displaystyle:=\frac{\Delta x}{2}\sum_{p}w_{p}\big[\eta(x_{p},t_{2})-\eta(x_{p},t_{1})\big]+\frac{\Delta t}{2}\sum_{p}w_{p}\big[q(x_{2},t_{p})-q(x_{1},t_{p})\big],$$

$$\displaystyle\mathcal{S}_{Q}(K) \displaystyle:=\frac{g\Delta t}{2}\sum_{p}w_{p}\big[b(x_{2})\eta(x_{2},t_{p})-b(x_{1})\eta(x_{1},t_{p})\big]-\frac{g\Delta x\Delta t}{4}\sum_{p,r}w_{p}w_{r}\,\eta(x_{p},t_{r})\,\tilde{\beta}_{p},$$

$$\displaystyle\mathcal{R}^{\mathrm{p}}_{Q}(K) \displaystyle:=\frac{\Delta x}{2}\sum_{p}w_{p}\big[q(x_{p},t_{2})-q(x_{p},t_{1})\big]+\frac{\Delta t}{2}\sum_{p}w_{p}\big[\Phi(x_{2},t_{p})-\Phi(x_{1},t_{p})\big]-\mathcal{S}_{Q}(K).$$

If the sub-domain carrying $K$ is flagged constant-bed, the double sum in (42) is omitted.

Definition 1 is (23)–(24) with the nominal slope left unspecified: $\beta$ is not required to approximate $b^{\prime}$.

###### Lemma 4 (Exactness of the corrected quadrature).

For every $K\in\mathcal{K}_{k}$, every $Q\geq 1$ and every $\beta\in\mathbb{R}^{Q}$,

$$\frac{\Delta x}{2}\sum_{p=1}^{Q}w_{p}\,\tilde{\beta}_{p}=b(x_{2})-b(x_{1}).$$

###### Proof.

By (40) and (12), $\frac{\Delta x}{2}\sum_{p}w_{p}\tilde{\beta}_{p}=G_{Q}(K;\beta)+\big[(b(x_{2})-b(x_{1}))-G_{Q}(K;\beta)\big]\frac{1}{2}\sum_{p}w_{p}=b(x_{2})-b(x_{1})$. ∎

###### Theorem 1 (Exact discrete $C$-property).

Let $K$ be a space–time rectangle, $Q\geq 1$, and $\beta\in\mathbb{R}^{Q}$ arbitrary. Let $\eta^{\star}\in\mathbb{R}$ and assume that on $\overline{K}$

$$\eta\equiv\eta^{\star},\qquad q\equiv 0,\qquad\eta^{\star}-\max_{\overline{K}}b\ \geq\ h_{\min}.$$

Then, in exact arithmetic, $\mathcal{R}^{\mathrm{m}}_{Q}(K)=0$ and $\mathcal{R}^{\mathrm{p}}_{Q}(K)=0$. The conclusion holds whether or not $b$ is continuous on $K$, whether or not $\beta$ approximates $b^{\prime}$, and for every control-volume family; the only quantities of the bathymetry that enter are $b(x_{1})$ and $b(x_{2})$.

###### Proof.

*Mass residual.* Since $\eta$ is constant and $q\equiv 0$ on $\overline{K}$, both sums of (41) vanish term by term, so $\mathcal{R}^{\mathrm{m}}_{Q}(K)=0$.

*Momentum residual, conservative part.* The first sum of (43) vanishes because $q\equiv 0$. The hypothesis $\eta^{\star}-\max_{\overline{K}}b\geq h_{\min}$ gives $h_{\delta}=h\geq h_{\min}>0$, so $\Phi=q^{2}/h+\tfrac{1}{2}g\eta^{2}=\tfrac{1}{2}g(\eta^{\star})^{2}$ at every node, a value independent of $x$ and $t$, and the second sum vanishes term by term.

*Source.* Substituting $\eta\equiv\eta^{\star}$ in (42) and using (12) twice,

$$\mathcal{S}_{Q}(K)=g\,\eta^{\star}\,\Delta t\,\big(b(x_{2})-b(x_{1})\big)-g\,\eta^{\star}\,\Delta t\,\frac{\Delta x}{2}\sum_{p}w_{p}\tilde{\beta}_{p},$$

and the two terms coincide by Lemma 4. If the sub-domain is flagged constant-bed, the double sum is omitted and $b(x_{1})=b(x_{2})$, so the remaining face term vanishes. Hence $\mathcal{S}_{Q}(K)=0$ and $\mathcal{R}^{\mathrm{p}}_{Q}(K)=0$. ∎

###### Remark 2 (Scope of the hypotheses).

*(i)* No property of the control-volume family enters the proof, which is cell-local and uses only (12). The unstructured, overlapping, non-partitioning family of Section 3.3 therefore carries a property that, in the finite-volume setting, is carried by the mesh through the reconstruction operator. *(ii)* No property of $\beta$ enters: the accuracy of the nominal bed slope is irrelevant to well-balancedness and matters only for consistency (Section 4.3); the two requirements are decoupled because (40) defines the shift from the computed value $G_{Q}(K;\beta)$. *(iii)* Assumption 1 is not invoked. If $b$ jumps strictly inside $K$, as happens when the detector misses a jump, then $b(x_{2})-b(x_{1})$ still records the total bed increment across the cell, $\beta$ carries no information about it, and the shift absorbs the difference; the conclusion is unchanged. *(iv)* The hypothesis $\eta^{\star}-\max_{\overline{K}}b\geq h_{\min}$ is not needed for the cancellation itself. With the regularised depth $h_{\delta}=\max\{\eta-b,h_{\min}\}$ used in the implementation, $q\equiv 0$ gives $q^{2}/h_{\delta}=0$ at every node whatever the value of $h_{\delta}$, so the flux is $\tfrac{1}{2}g(\eta^{\star})^{2}$ at every node and the proof goes through unchanged. The hypothesis is retained because it makes the state physically admissible and gives $h_{\delta}=h$, so that the discrete residual represents the balance law (2).

Theorem 1 concerns a single control volume. Assembling it over the family gives a statement about the objective.

###### Lemma 5 (Exact representability of the equilibrium).

Let $\eta_{0}\equiv\eta^{\star}$ and $u_{0}\equiv 0$. There exists $\theta^{\star}$ such that $\eta_{\theta^{\star}}\equiv\eta^{\star}$ and $q_{\theta^{\star}}\equiv 0$ on $\overline{\Omega}$.

###### Proof.

The argument is elementary. The last layer of each sub-domain network is affine, $\mathcal{N}_{\theta_{k}}=W_{L}\,\sigma(\cdots)+c_{L}$. Choosing $W_{L}=0$ and $c_{L}=(\eta^{\star},0)^{\!\top}$ in every sub-domain gives $\mathcal{N}_{\theta^{\star}}\equiv(\eta^{\star},0)$ irrespective of the hidden parameters, and (29) returns $(1-\tau)\eta^{\star}+\tau\eta^{\star}=\eta^{\star}$ and $0$ for every $(x,t)$. ∎

###### Corollary 1 (The equilibrium is an exact global minimiser).

Let $\eta_{0}\equiv\eta^{\star}$ and $u_{0}\equiv 0$ with $\eta^{\star}-\max_{\overline{\Omega_{x}}}b\geq h_{\mathrm{safe}}\geq h_{\min}$, and let $\theta^{\star}$ be as in Lemma 5. Then, for both the transmissive and the wall boundary treatment,

$$\mathcal{L}(\theta^{\star})=0=\min_{\theta}\mathcal{L}(\theta).$$

###### Proof.

$\mathcal{L}_{\mathrm{m}}$ and $\mathcal{L}_{\mathrm{p}}$ vanish by Theorem 1 applied to each $K_{i}^{k}$. At every interface $q_{-}=q_{+}=0$ and $\eta_{-}=\eta_{+}=\eta^{\star}$, hence $u_{\mp}=0$ and $r_{q}=r_{H}=0$ by (26), whatever $\tau$. The barrier is inactive since $h=\eta^{\star}-b\geq h_{\mathrm{safe}}$. For the wall treatment the boundary residual is $q/S_{q}=0$; for the transmissive treatment $W_{\mathrm{L}}=2\sqrt{g(\eta^{\star}-b(x_{\mathrm{L}}))}=(u+2\sqrt{gh})|_{x_{\mathrm{L}}}$ for all $t$, and symmetrically at $x_{\mathrm{R}}$. Hence $\mathcal{L}(\theta^{\star})=0$, and $\mathcal{L}\geq 0$ as a finite sum of squares and one-sided squares. ∎

Corollary 1 is the variational counterpart of the $C$-property of a finite-volume scheme, and the analogy must be read precisely. In a finite-volume scheme the equilibrium is a fixed point of the update map and is preserved for all time by the algorithm itself. Here it is a global minimiser of the objective lying in the range of the parameterisation, but the training algorithm is not guaranteed to reach it. The deviation of a trained network from the lake at rest is therefore an *optimisation* error, not a discretisation error: it is controlled by no discretisation parameter, and further optimisation reduces it without the construction ever eliminating it. Uniqueness is not claimed: the zero set of $\mathcal{L}$ contains at least the family obtained by varying the hidden parameters in Lemma 5.

In finite precision the statement degrades in a way that is itself a diagnostic. The following proposition is an application of the standard rounding-error analysis of sums and inner products [33] to the residual of Definition 1.

###### Proposition 2 (Floating-point behaviour).

Adopt the standard model of floating-point arithmetic [33] with unit round-off $\mathbf{u}$ and $\gamma_{n}:=n\mathbf{u}/(1-n\mathbf{u})$. Evaluate $\mathcal{R}^{\mathrm{m}}_{Q}(K)$ and $\mathcal{R}^{\mathrm{p}}_{Q}(K)$ at the state of Theorem 1, using the same stored values of $b(x_{1})$ and $b(x_{2})$ in the face term of (42) and in the shift (40), and let $n_{Q}=O(Q^{2})$ be the number of operations required by (42). Then

$$\mathrm{fl}\big(\mathcal{R}^{\mathrm{m}}_{Q}(K)\big)=0,\qquad\big|\mathrm{fl}\big(\mathcal{R}^{\mathrm{p}}_{Q}(K)\big)\big|\ \leq\ \gamma_{c\,n_{Q}}\,g\,|\eta^{\star}|\,\Delta t\,\Big(|b(x_{1})|+|b(x_{2})|+\Delta x\max_{p}|\beta_{p}|\Big)+O(\mathbf{u}^{2}),$$

where $c$ is a small absolute constant, and $\mathrm{fl}(\mathcal{R}^{\mathrm{p}}_{Q}(K))=0$ exactly on a constant-bed sub-domain.

###### Proof.

Every term of (41) and of the two sums in (43) is a difference of identical stored values: $q^{2}/h_{\delta}$ evaluates to $0$ exactly whatever $h_{\delta}$, so $\Phi$ evaluates to the single stored value $\mathrm{fl}(\tfrac{1}{2}g(\eta^{\star})^{2})$ at every node. Hence $\mathrm{fl}(\mathcal{R}^{\mathrm{m}}_{Q}(K))=0$ and $\mathrm{fl}(\mathcal{R}^{\mathrm{p}}_{Q}(K))=-\mathrm{fl}(\mathcal{S}_{Q}(K))$. Write $\mathcal{S}_{Q}(K)=T_{1}-T_{2}$ for the face and volume terms; in exact arithmetic $T_{1}=T_{2}=g\eta^{\star}\Delta t\,(b(x_{2})-b(x_{1}))$. Because $T_{1}$ and $T_{2}$ are differences of nearly equal products, no relative bound on $\mathrm{fl}(T_{j})$ is available; the rounding error is instead controlled by the absolute values of the summands. Each $T_{j}$ is a sum of at most $n_{Q}$ rounded products $x^{(j)}_{i}$, so that $|\mathrm{fl}(T_{j})-T_{j}|\leq\gamma_{n_{Q}}\sum_{i}|x^{(j)}_{i}|$ [33, Ch. 3]. By (12), $\sum_{i}|x^{(1)}_{i}|\leq g|\eta^{\star}|\Delta t\,(|b(x_{1})|+|b(x_{2})|)$ for the face term and $\sum_{i}|x^{(2)}_{i}|\leq g|\eta^{\star}|\Delta t\,\Delta x\max_{p}|\tilde{\beta}_{p}|$ for the volume term. Forming the shift (40) perturbs each $\tilde{\beta}_{p}$ by at most $\gamma_{cQ}\big(2\max_{p}|\beta_{p}|+(|b(x_{1})|+|b(x_{2})|)/\Delta x\big)$, and the stored weights satisfy $\sum_{p}\mathrm{fl}(w_{p})=2(1+\theta)$ with $|\theta|\leq Q\mathbf{u}$, which perturbs the identity of Lemma 4 by at most $|\theta|\,(|b(x_{1})|+|b(x_{2})|+\Delta x\max_{p}|\beta_{p}|)$. Since $T_{1}=T_{2}$ in exact arithmetic, the final subtraction adds only a factor $1+\varepsilon$, $|\varepsilon|\leq\mathbf{u}$, and summing these contributions with $\Delta x\max_{p}|\tilde{\beta}_{p}|\leq 2\Delta x\max_{p}|\beta_{p}|+|b(x_{1})|+|b(x_{2})|$ gives (45). On a constant-bed sub-domain the double sum is not assembled and $b(x_{1})$, $b(x_{2})$ are the same stored number, so the face term is a difference of identical partial sums and $\mathrm{fl}(\mathcal{S}_{Q}(K))=0$. ∎

Dividing (45) by $|K|$ shows that the residual density at the equilibrium is bounded by $\gamma_{c\,n_{Q}}\,g\,|\eta^{\star}|\,\big(|b(x_{1})|+|b(x_{2})|+\Delta x\max_{p}|\beta_{p}|\big)/\Delta x$: it grows linearly in $|\eta^{\star}|$, scales with the unit round-off and grows like $\Delta x^{-1}$ under refinement, while on a piecewise-constant bed the residual itself vanishes exactly, by the last statement of the proposition. The dependence on $|\eta^{\star}|$ alone does not discriminate, since an unbalanced truncation error $g\eta^{\star}\Delta t\,[(b(x_{2})-b(x_{1}))-G_{Q}]$ is also linear in $\eta^{\star}$; but such an error does not depend on the arithmetic. A measured residual that falls by $\mathbf{u}_{64}/\mathbf{u}_{32}\approx 1.86\times 10^{-9}$ when the precision is raised is therefore a round-off floor, not an imbalance.

### 4.3 Consistency of the bed-slope correction

Theorem 1 says nothing about the size of the perturbation introduced by (40) away from equilibrium. The next two results show that it is of the order of the quadrature error already committed. Both rest on the classical Gauss–Legendre error formula [22, Sec. 2.7]: for $f\in C^{2Q}([x_{1},x_{2}])$,

$$\int_{x_{1}}^{x_{2}}f-\frac{\Delta x}{2}\sum_{p=1}^{Q}w_{p}f(x_{p})=C_{Q}\,\Delta x^{2Q+1}f^{(2Q)}(\zeta),\qquad C_{Q}=\frac{(Q!)^{4}}{(2Q+1)\big[(2Q)!\big]^{3}},$$

for some $\zeta\in(x_{1},x_{2})$.

###### Proposition 3 (Order of the shift).

Let $K\in\mathcal{K}_{k}$ and let $\delta_{K}:=\big[(b(x_{2})-b(x_{1}))-G_{Q}(K;\beta)\big]/\Delta x$ be the constant shift of (40).

- (i) If $b\in C^{2Q+1}([x_{1},x_{2}])$ and $\beta_{p}=b^{\prime}(x_{p})$, then

  $$|\delta_{K}|\ \leq\ C_{Q}\,\Delta x^{2Q}\,\sup_{[x_{1},x_{2}]}\big|b^{(2Q+1)}\big|,$$

- (ii) If $b$ is Lipschitz on $[x_{1},x_{2}]$ with constant $L_{b}$ and $|\beta_{p}|\leq L_{b}$ for every $p$, then $|\delta_{K}|\leq 2L_{b}$.

- (iii) If $b=b_{\mathrm{Lip}}+J\,\mathbf{1}_{[x_{\ast},x_{2}]}$ on $[x_{1},x_{2}]$ for some $x_{\ast}\in(x_{1},x_{2})$ and $J\neq 0$, with $b_{\mathrm{Lip}}$ Lipschitz of constant $L_{b}$ and $|\beta_{p}|\leq L_{b}$, then

  $$\frac{|J|-2L_{b}\Delta x}{\Delta x}\ \leq\ |\delta_{K}|\ \leq\ \frac{|J|+2L_{b}\Delta x}{\Delta x},$$

  so that $\delta_{K}=J/\Delta x+O(1)$.

###### Proof.

(i) Since $b(x_{2})-b(x_{1})=\int_{x_{1}}^{x_{2}}b^{\prime}$, $\Delta x\,\delta_{K}$ is the error of the $Q$-point Gauss–Legendre rule applied to $b^{\prime}\in C^{2Q}$, and (46) with $f=b^{\prime}$, divided by $\Delta x$, gives (47). (ii) $|b(x_{2})-b(x_{1})|\leq L_{b}\Delta x$ and, by (12), $|G_{Q}(K;\beta)|\leq L_{b}\Delta x$. (iii) Here $b(x_{2})-b(x_{1})=b_{\mathrm{Lip}}(x_{2})-b_{\mathrm{Lip}}(x_{1})+J$, and the bounds of (ii) on the remaining terms give $|J|-2L_{b}\Delta x\leq|\Delta x\,\delta_{K}|\leq|J|+2L_{b}\Delta x$. ∎

###### Proposition 4 (Consistency of the modified source).

Let $b\in C^{2Q+1}(\overline{K})$ with $\beta_{p}=b^{\prime}(x_{p})$, and let $\eta\in C^{2Q+1}(\overline{K})$. Then

$$\mathcal{S}_{Q}(K)=\int_{K}g\,b\,\partial_{x}\eta+\mathcal{E}_{\mathrm{quad}}(K)-g\,\delta_{K}\!\int_{K}\eta,$$

where the error of the uncorrected quadrature satisfies

$$\big|\mathcal{E}_{\mathrm{quad}}(K)\big|\ \leq\ c_{Q}\,g\,|K|\,\big(\Delta x^{2Q}\,M_{x}+\Delta t^{2Q}\,M_{t}\big),$$

with $M_{x},M_{t}$ the suprema over $\overline{K}$ of the $2Q$-th partial derivatives in $x$ and $t$ of the integrands and $c_{Q}$ depending on $Q$ only, and the correction term obeys

$$\Big|g\,\delta_{K}\!\int_{K}\eta\Big|\ \leq\ g\,C_{Q}\,\Delta x^{2Q}\,\sup_{[x_{1},x_{2}]}\big|b^{(2Q+1)}\big|\,\|\eta\|_{L^{\infty}(K)}\,|K|.$$

The correction is therefore of the same order in $\Delta x$ as the quadrature error, and the modified source is consistent with $\int_{K}g\,b\,\partial_{x}\eta$ at that order.

###### Proof.

Inserting $\tilde{\beta}_{p}=\beta_{p}+\delta_{K}$ in (42) splits $\mathcal{S}_{Q}(K)=\mathcal{S}_{Q}^{0}(K)-R_{\delta}$, where $\mathcal{S}_{Q}^{0}(K)$ is the uncorrected Gauss–Legendre approximation of (22) and $R_{\delta}=\frac{g\Delta x\Delta t}{4}\delta_{K}\sum_{p,r}w_{p}w_{r}\eta(x_{p},t_{r})$. By Lemma 3 the exact value of (22) is $\int_{K}g\,b\,\partial_{x}\eta$, and the classical Gauss–Legendre error bound (46) [22] applied to each face integral and, in tensor-product form, to the volume integral gives $\mathcal{S}_{Q}^{0}(K)=\int_{K}g\,b\,\partial_{x}\eta+\mathcal{E}_{\mathrm{quad}}(K)$ with (50). The same bound applied to $\eta$ gives $R_{\delta}=g\,\delta_{K}\int_{K}\eta$ up to a higher-order term absorbed into $\mathcal{E}_{\mathrm{quad}}$, and (51) follows from (47). ∎

Two qualifications apply. In the implementation, $\beta_{p}$ is a second-order central difference of step $\varepsilon_{b}=10^{-6}|\Omega_{k}|$, which adds $O(\varepsilon_{b}^{2}\sup|b^{\prime\prime\prime}|)$ to $\delta_{K}$, negligible beside (47) for smooth beds. For a bed obtained by piecewise-linear interpolation of tabulated data, $b\in C^{2Q+1}$ fails and only part (ii) of Proposition 3 applies on cells containing a kink, so the source loses its formal order there. Neither case affects Theorem 1, which does not use $\beta$.

### 4.4 Necessity of the sub-domain decomposition

The construction assigns an independent network to each sub-domain of smooth bed, which multiplies the parameter count and requires the interface residuals (26). The following result, an elementary consequence of the head condition, shows that this is forced. The underlying fact, that the free surface must jump across a step carrying a non-zero discharge, is implicit in the exact solutions of [1]; the contribution here is the explicit lower bound (52) and its interpretation as an obstruction for continuous parameterisations.

###### Theorem 2 (Incompatibility of a continuous free surface).

Let $x_{0}$ be a bed discontinuity with $[\![\,b\,]\!]\neq 0$, and let $(\eta,q)$ possess one-sided traces at $x_{0}$ with $h_{\pm}=\eta_{\pm}-b_{\pm}>0$ and $u_{\pm}=q_{\pm}/h_{\pm}$. Assume $[\![\,q\,]\!]=0$, write $q$ for the common value, and assume that $\eta$ is continuous at $x_{0}$. Then

$$\big|[\![\,H\,]\!]\big|=\frac{q^{2}}{2g}\,\frac{(h_{-}+h_{+})\,\big|[\![\,b\,]\!]\big|}{h_{-}^{2}h_{+}^{2}}\ \geq\ \frac{q^{2}\,\big|[\![\,b\,]\!]\big|}{2g\,h_{\max}^{3}},\qquad h_{\max}:=\max\{h_{-},h_{+}\},$$

and consequently $[\![\,H\,]\!]=0$ forces $q=0$.

###### Proof.

Continuity of $\eta$ gives $h_{+}-h_{-}=-[\![\,b\,]\!]\neq 0$. Since $[\![\,\eta\,]\!]=0$ and $u_{\pm}=q/h_{\pm}$,

$$[\![\,H\,]\!]=\frac{q^{2}}{2g}\Big(\frac{1}{h_{+}^{2}}-\frac{1}{h_{-}^{2}}\Big)=\frac{q^{2}}{2g}\,\frac{(h_{-}+h_{+})(h_{-}-h_{+})}{h_{-}^{2}h_{+}^{2}},$$

and $h_{-}-h_{+}=[\![\,b\,]\!]$ gives the equality. The inequality follows from $h_{-}+h_{+}\geq h_{\max}$ and $h_{-}^{2}h_{+}^{2}\leq h_{\max}^{4}$. If $[\![\,H\,]\!]=0$, all other factors being non-zero, $q=0$. ∎

Theorem 2 applies to any parameterisation producing a free surface continuous at $x_{0}$, in particular a single globally smooth network. If $[\![\,q\,]\!]=0$ is enforced, the head condition cannot be satisfied, and the objective retains a residual of size at least $q^{2}|[\![\,b\,]\!]|/(2gh_{\max}^{3})$ at that abscissa. A penalty formulation then trades the head condition against the continuity imposed by the parameterisation, and its minimiser solves a modified problem in which $[\![\,\eta\,]\!]=0$ has replaced $[\![\,H\,]\!]=0$: it may converge cleanly, but to the solution of a *different* Riemann problem. The bound grows quadratically in the discharge and cubically in the inverse depth, so the obstruction is most severe for fast, shallow flow over a large step, and it vanishes at $q=0$, which is why the lake at rest imposes no such requirement. For instance, for the exact states of configuration 6.3.3 of [1], with $q=-3.468$ m² s⁻¹, $[\![\,b\,]\!]=1$ m and $h_{\max}=2.634$ m, (52) gives $|[\![\,H\,]\!]|\geq 3.3\times 10^{-2}$ m against the exact value $[\![\,H\,]\!]=0$.

### 4.5 Reduction, conservation and the momentum defect

###### Proposition 5 (Strict extension).

Let $b\equiv b_{0}$ be constant on $\Omega_{x}$. Then $M=0$, the interface terms are absent, and for every $K\in\mathcal{K}_{0}$

$$\mathcal{R}^{\mathrm{m}}(K)=\int_{x_{1}}^{x_{2}}\!\big[h(x,t_{2})-h(x,t_{1})\big]\mathrm{d}x+\int_{t_{1}}^{t_{2}}\!\big[q(x_{2},t)-q(x_{1},t)\big]\mathrm{d}t,$$

$$\mathcal{R}^{\mathrm{p}}(K)=\int_{x_{1}}^{x_{2}}\!\big[q(x,t_{2})-q(x,t_{1})\big]\mathrm{d}x+\int_{t_{1}}^{t_{2}}\!\big[\mathcal{F}(x_{2},t)-\mathcal{F}(x_{1},t)\big]\mathrm{d}t,\qquad\mathcal{F}:=\frac{q^{2}}{h}+\tfrac{1}{2}gh^{2},$$

which is the weak residual (13) of the homogeneous shallow water system in the variables $(h,q)$. The same identities hold for the discrete residuals (41)–(43).

###### Proof.

Since $b$ is constant, $\eta(x,t_{2})-\eta(x,t_{1})=h(x,t_{2})-h(x,t_{1})$. The volume terms of (22) and (42) vanish (in the discrete case $\beta=0$ and $b(x_{1})=b(x_{2})$ give $\tilde{\beta}=0$), and the lateral integrand of $\mathcal{R}^{\mathrm{p}}$ becomes $\Phi-g\,b_{0}\,\eta=q^{2}/h+\tfrac{1}{2}g(\eta-b_{0})^{2}-\tfrac{1}{2}gb_{0}^{2}=\mathcal{F}-\tfrac{1}{2}gb_{0}^{2}$; the constant cancels between the two lateral faces. The discrete statement follows node by node. ∎

If $b$ is smooth but not constant, the decomposition still collapses to a single network and the method reduces to the inherited residual augmented only by the source treatment of Sections 3.4–3.5.

The global mass balance below is the usual telescoping property of the integral conservation law [44], written for the decomposed domain so as to expose the interface defect.

###### Proposition 6 (Global mass balance).

Let $K_{k}^{\mathrm{full}}:=\overline{\Omega_{k}}\times[0,T]$ and assume $\mathcal{R}^{\mathrm{m}}(K_{k}^{\mathrm{full}})=0$ for every $k$. Then

$$\underbrace{\int_{\Omega_{x}}\!\big[\eta(\cdot,T)-\eta(\cdot,0)\big]\mathrm{d}x}_{\text{storage}}+\underbrace{\int_{0}^{T}\!\big[q(x_{\mathrm{R}},t)-q(x_{\mathrm{L}},t)\big]\mathrm{d}t}_{\text{net outflux}}+\underbrace{\sum_{m=1}^{M}\int_{0}^{T}\![\![\,q\,]\!](e_{m},t)\,\mathrm{d}t}_{\text{interface defect}}=0,$$

with $[\![\,q\,]\!](e_{m},t):=q(e_{m}^{-},t)-q(e_{m}^{+},t)$. In particular, global mass is exactly conserved if (6) holds exactly at every interface.

###### Proof.

Summing $\mathcal{R}^{\mathrm{m}}(K_{k}^{\mathrm{full}})=0$ over $k$, the horizontal faces give the storage term, the sub-domains being disjoint with union $\Omega_{x}$ up to a finite set, and the vertical faces give $\sum_{k}\int_{0}^{T}[q(e_{k+1}^{-},t)-q(e_{k}^{+},t)]\mathrm{d}t$; grouping the two traces at each interior node $e_{m}$ yields the net outflux plus the interface defect. ∎

The maximal cells $K_{k}^{\mathrm{full}}$ do not belong to the sampled family and the trained residuals do not vanish exactly, so (53) is not enforced by the objective; it serves instead as an *a posteriori* diagnostic, its three terms being computed independently after training.

Momentum, by contrast, is not conserved across a bed step, and the defect is fixed by the closure rather than by the equations. This is classical in open-channel hydraulics, where the jump of the momentum function across an obstacle equals the force it exerts [18, 32], and it is discussed for the Riemann problem at a step in [6, 62]. We state it in the form used below.

###### Proposition 7 (Momentum defect at a step [18, 32]).

Let $(\eta,q)$ satisfy (6)–(7) at $x_{0}$ with $q\neq 0$ and $[\![\,b\,]\!]\neq 0$, and assume $0<h_{\min}\leq h_{\pm}\leq h_{\max}<\infty$. Then $h_{+}\neq h_{-}$ and

$$\mathcal{D}:=[\![\,\,q\,u+\tfrac{1}{2}gh^{2}\,\,]\!]=\big(h_{+}-h_{-}\big)\Big[\tfrac{g}{2}\big(h_{+}+h_{-}\big)-\tfrac{q^{2}}{h_{+}h_{-}}\Big],$$

which vanishes if and only if $q^{2}=\tfrac{g}{2}h_{+}h_{-}(h_{+}+h_{-})$, the classical conjugate-depth relation of the hydraulic jump [18], a codimension-one set. Moreover, if the nonconservative product $g\,h\,\partial_{x}b$ is given a meaning by a regularisation for which the corresponding spatial integrals converge and are dominated, then at every Lebesgue point in time of both sides

$$\mathcal{D}=-\lim_{\varepsilon\to 0}\int_{x_{0}-\varepsilon}^{x_{0}+\varepsilon}g\,h\,\partial_{x}b,$$

that is, the net horizontal force per unit width exerted by the step on the flow.

###### Proof.

If $h_{+}=h_{-}$, (6)–(7) would give $b_{+}=b_{-}$; hence $h_{+}\neq h_{-}$. With $u_{\pm}=q/h_{\pm}$, $\mathcal{D}=q^{2}(1/h_{+}-1/h_{-})+\tfrac{1}{2}g(h_{+}^{2}-h_{-}^{2})$, and factoring out $h_{+}-h_{-}$ gives (54). For (55), integrate the momentum equation of (1) over $(x_{0}-\varepsilon,x_{0}+\varepsilon)\times(t,t+\sigma)$ and let $\varepsilon\to 0$: the storage term is bounded by $4\varepsilon\|q\|_{L^{\infty}}$, and the flux term converges to $\int_{t}^{t+\sigma}\mathcal{D}\,\mathrm{d}s$ by dominated convergence, the flux being bounded by $\|q\|_{L^{\infty}}^{2}/h_{\min}+\tfrac{1}{2}gh_{\max}^{2}$. Dividing by $\sigma$ and letting $\sigma\to 0$ at a Lebesgue point gives (55). ∎

Proposition 7 localises the modelling content of the formulation: the closure enters the objective only through $r_{H}$ in (26), and replacing (7) by a momentum-based condition as in [6] substitutes one term of the objective. Any closure satisfied by $q\equiv 0$, $\eta\equiv\eta^{\star}$ leaves Theorem 1 and Corollary 1 unchanged.

### 4.6 Limitations and future work

The analysis has several limitations, which we state explicitly because each defines a direction for further work. *No estimate links the trained objective to the error.* Converting a small value of $\mathcal{L}$ into a bound on $\|(\eta_{\theta},q_{\theta})-(\eta,q)\|_{L^{1}}$ would require a quantitative sampling-consistency estimate and a stability estimate for the limit problem; the conditional $L^{1}$ estimate available for the inherited framework rests on the Bouchut–Perthame theory [9] for scalar conservation laws, which does not extend to a $2\times 2$ system with a geometric source and internal stationary interfaces. *Uniqueness of the zero set of $\mathcal{L}$ is not established*: a negative answer would upgrade Corollary 1 from a representability statement to a characterisation. *The closure itself carries non-uniqueness*, and no mechanism in the objective selects among admissible branches where the Riemann problem at the step is non-unique [34, 28, 42, 3]. Finally, dry states are excluded by Assumption 2: the barrier (28) discourages but does not prevent $h\to 0$, and where the floor $h_{\min}$ becomes active the residual no longer represents (2).

These limitations point to the following directions. The first is a stability framework for the shallow water system with discontinuous topography, which, combined with a sampling-consistency estimate for the random control-volume family, would turn a small value of $\mathcal{L}$ into an error bound for the trained network. Finally, the treatment of wet–dry fronts and the extension to two space dimensions, where the control volumes become space–time prisms and the bed discontinuities curves, are needed for applications.

## 5 Implementation

Each sub-domain carries an independent fully connected network with two inputs $(x,t)$, affinely rescaled to $[-1,1]^{2}$ on $\overline{{\Omega_{k}^{T}}}$, four hidden layers of $n_{\mathrm{h}}$ units and two outputs. The activation is $\tanh(a\,z)$ with a trainable slope $a$ shared by all layers; its initial value $a_{0}$ and the width $n_{\mathrm{h}}$ are the only architectural quantities that vary between test cases. The output layer is initialised with its weight matrix scaled by $0.1$ and its bias set to $(\overline{\eta_{0}}|_{\Omega_{k}},0)$, the mean of $\eta_{0}$ over the sub-domain, so that the initial network represents a nearly flat free surface at the correct level and a nearly vanishing discharge, from which the equilibrium of Corollary 1 is reachable without a large excursion.

Since the control-volume family is fixed before training, every quantity that depends only on the geometry and the initial conditions is evaluated once in double precision and stored as a constant tensor: the Gauss nodes on the four faces of each cell and, on variable-bed sub-domains, in its interior; the bed values at those nodes, read one-sidedly as in Section 3.2; the nominal slopes $\beta_{p}$, obtained by central differences of step $10^{-6}|\Omega_{k}|$, and the corrected slopes (24); and the values of $\eta_{0},q_{0}$ at the same nodes. The training loop therefore never evaluates $b$, $\eta_{0}$ or $u_{0}$, and each evaluation of the objective reduces to a forward and a backward pass over a fixed point set. Its dominant cost is

$$N_{\mathrm{eval}}=\sum_{k=0}^{M}\Big[4\,N_{k}Q+\mathbf{1}_{\{b\ \mathrm{variable\ on}\ \Omega_{k}\}}\,N_{k}Q^{2}\Big]$$

network evaluations, to which the interface and boundary nodes add $2MN_{\Gamma}Q+2(4N_{\Gamma}+1)$ further evaluations. A variable-bed sub-domain contributes $Q^{2}$ interior nodes per cell against $4Q$ face nodes, so activating the volume source multiplies its cost by $1+Q/4$, a factor of four at $Q=12$. The constant-bed flag of Section 3.2 is obtained by sampling $b$ at $513$ interior points of each $\Omega_{k}$.

Training follows the two-stage schedule of [52]. The first stage performs $N_{\mathrm{Adam}}$ iterations of full-batch Adam [37] with learning rate $2\times 10^{-3}$, cosine-annealed to $2\times 10^{-5}$. The second performs at most $N_{\mathrm{rounds}}$ restarts of L-BFGS [45, 49] with strong Wolfe line search, history size $60$, gradient tolerance $10^{-9}$ and step tolerance $10^{-12}$, each restart limited to $N_{\mathrm{LBFGS}}$ iterations; the sequence stops as soon as a round fails to reduce the objective by a relative $10^{-3}$. Restarting discards stale curvature pairs accumulated across the sharp changes of the landscape that occur when the interface residuals become active. Network evaluation and training are carried out in single precision, whose only consequence for the well-balanced property is the round-off floor of Proposition 2. The procedure is summarised in Algorithm 1.

After training, the solution at $(x,t)$ is evaluated by the network owning $x$, sub-domains being taken left-closed and right-open, and the bed value combined with the network output to form $h_{\theta}=\eta_{\theta}-b$ is read from the same side, at an abscissa pulled $10^{-9}|\Omega_{k}|$ inside $\Omega_{k}$. Combining $\eta_{\theta}$ from the network owning a jump abscissa with $b$ evaluated at the raw abscissa would mix the two sides of the step and produce a spurious depth of the size of the bed jump at that point, at every time including $t=0$. The same convention must be applied when a reference solution is sampled for error norms.

The parameters that are fixed independently of the test case are collected in Table 1. The case-dependent inputs are the total number of control volumes $N$, the number of interface and boundary time intervals $N_{\Gamma}$, the quadrature order $Q$, the width $n_{\mathrm{h}}$, the initial slope $a_{0}$, the boundary treatment and the optimiser budgets $N_{\mathrm{Adam}}$, $N_{\mathrm{rounds}}$, $N_{\mathrm{LBFGS}}$; the blending constant is tied to the interface resolution by $c_{\tau}=2N_{\Gamma}$. All computations use PyTorch 2.4.1 with CUDA 12.1 on a single NVIDIA A100-SXM4-80GB accelerator.

Table 1: Parameters common to every test case.

| Symbol | Meaning | Value |
|---|---|---|
| $\gamma$ | control-volume overlap factor, (18) | $2.5$ |
| $\alpha_{\mathrm{c}}$ | cell aspect ratio, (18) | $1.0$ |
| – | hidden layers per sub-domain network | $4$ |
| $\lambda_{\mathrm{I}},\lambda_{\mathrm{B}},\lambda_{\mathrm{P}}$ | interface, boundary, positivity weights, (31) | $10,\,1,\,1$ |
| $h_{\mathrm{safe}}$ | positivity barrier threshold, (28) | $5\times 10^{-2}$ m |
| $h_{\min}$ | depth floor in $q^{2}/h$ and $q/h$ | $10^{-3}$ m |
| $c_{\tau}$ | blending constant, (29) | $2N_{\Gamma}$ |
| – | detector tolerance and probes, (14)–(15) | $d_{1}=10^{-7}L$, $d_{2}=10^{-9}L$ |
| – | one-sided offset of bed and initial values at sub-domain ends | $10^{-9}\vert \Omega_{k}\vert $ |
| – | Adam learning rate (cosine annealed) | $2\times 10^{-3}\to 2\times 10^{-5}$ |
| – | L-BFGS history / line search / restart tolerance | $60$ / strong Wolfe / $10^{-3}$ |
| $g$ | gravitational acceleration | $9.81$ m s⁻² |
| – | working precision, random seed | float32, $0$ |

Algorithm 1 Well-balanced WE-PINN for the shallow water equations

1: Input: $\Omega_{x}$, $T$, bed $b$, initial conditions $\eta_{0}$, $u_{0}$; $N$, $N_{\Gamma}$, $Q$, $\gamma$, $\alpha_{\mathrm{c}}$, $c_{\tau}$, loss weights

2: Locate the bed discontinuities from $b$ alone (Sec. 3.2) and build the sub-domains $\Omega_{0},\dots,\Omega_{M}$

3: Compute the scales (30) from $\eta_{0}$, $u_{0}$

4: for $k=0$ to $M$ do

5:   Allot $N_{k}$ cells by (16); build the cell family on $\Omega_{k}$ from (17)–(18)

6:   Pre-evaluate $b$, $\eta_{0}$, $q_{0}$ at all face nodes, one-sidedly inside $\Omega_{k}$

7:   if $b$ is non-constant on $\Omega_{k}$ then

8:    Pre-evaluate the interior nodes and assemble the corrected slope $\tilde{b}^{\prime}$ from (24)

9:   end if

10:   Initialise $\mathcal{N}_{\theta_{k}}$ with output bias $(\overline{\eta_{0}}|_{\Omega_{k}},0)$

11: end for

12: Build the interface nodes at every $e_{m}$ and the boundary nodes at $x_{\mathrm{L}}$, $x_{\mathrm{R}}$

13: for $\mathrm{it}=1$ to $N_{\mathrm{Adam}}$ do

14:   Evaluate $\mathcal{R}^{\mathrm{m}}_{Q},\mathcal{R}^{\mathrm{p}}_{Q}$ on every cell, $r_{q},r_{H}$ at every interface node, $r_{\mathrm{B}}$ at every boundary node

15:   Assemble $\mathcal{L}$ from (31) and update $\theta$ with Adam

16: end for

17: for $r=1$ to $N_{\mathrm{rounds}}$ do

18:   Run L-BFGS for at most $N_{\mathrm{LBFGS}}$ iterations on $\mathcal{L}$; stop if the round gains less than a relative $10^{-3}$

19: end for

20: Output: trained networks and the evaluator $(x,t)\mapsto(\eta_{\theta},q_{\theta},h_{\theta},u_{\theta})$

## 6 Numerical experiments

### 6.1 Residual-operator and trained-network diagnostics

Two logically distinct statements are tested throughout, and they are reported separately. The first concerns the *residual operator*: the exact state is substituted into the same code that assembles the training objective, with no training involved, which tests Theorem 1 and Proposition 2 directly. The second concerns the *trained network*, whose deviation from the exact solution is, by Corollary 1, an optimisation error and not a property of the construction. Five diagnostics are used.

- D1 *Residual operator.* The exact state is fed through the residual code; reported are $\max_{i}|\mathcal{R}^{\mathrm{m}}_{Q}(K_{i})|/|K_{i}|$, $\max_{i}|\mathcal{R}^{\mathrm{p}}_{Q}(K_{i})|/|K_{i}|$, the largest interface and boundary residuals, the objective $\mathcal{L}(\theta^{\star})$, and the size of each of the two source contributions of (42) whose difference forms the momentum residual.

- D2 *Errors* of the trained network in $\eta$, $h$, $u$ and $q$, in $L^{1}$, $L^{2}$ and $L^{\infty}$, on a uniform grid of $8000$ points at $t\in\{T/2,T\}$; the error at $t=0$ vanishes identically by (29).

- D3 *Space–time extrema* of the deviation from the exact solution on a $601\times 101$ grid, normalised by the physical scales $\eta^{\star}$, $\sqrt{gh_{\max}}$ and $h_{\max}\sqrt{gh_{\max}}$, and the minimum depth.

- D4 *Residuals of the trained network*: the weak cell residuals on the training control volumes.

- D5 *Interfaces and conservation*: the traces and the jumps $[\![\,q\,]\!]$, $[\![\,H\,]\!]$, $[\![\,\eta\,]\!]$ at every detected bed jump, and the three terms of the global mass balance (53), computed independently after training.

Unless stated otherwise, the parameters are those of Table 1.

### 6.2 Preservation of the lake at rest

#### 6.2.1 Configurations

Four bathymetries are used (Fig. 2, Table 2). In every case the initial state is the lake at rest, $\eta_{0}\equiv\eta^{\star}$, $u_{0}\equiv 0$, so the exact solution on $[0,T]$ is the initial state itself and every reported number is an absolute error. Nothing about the solution is supplied: the bed discontinuities, the decomposition, the constant-bed flags, the scales (30) and the boundary data are all derived from $(b,\eta_{0},u_{0})$. The four cases isolate different parts of the mechanism. WB1, a $C^{\infty}$ Gaussian bump, involves one network, no interface and an active volume source, and therefore tests the bed-slope correction alone. WB2, a single step, produces two constant-bed sub-domains on which the volume source is not assembled, and tests the interface coupling and the constant-bed case of Proposition 2. WB3 combines smooth features with six bed jumps of both signs, the largest ($0.95$ m) exceeding the local depth ($0.55$ m), and contains a jump that the detector misses. WB4 is the piecewise-linear interpolant of $28$ tabulated points (A), continuous with $23$ kinks, over a domain and a time interval two to three orders of magnitude larger than the others. In every case $\min h_{0}/h_{\mathrm{safe}}\geq 6$, so the domain is fully wet and the barrier (28) is inactive.

Figure 2: The four lake-at-rest bathymetries: bed $b(x)$ (grey) and exact free surface $\eta\equiv\eta^{\star}$ (black), which is also the initial condition. From left to right: WB1, Gaussian bump; WB2, bottom step of height $1$ m; WB3, compound bed with six discontinuities and two smooth features; WB4, piecewise-linear interpolant of $28$ tabulated points. Horizontal and vertical extents differ by up to three orders of magnitude between panels.

Each configuration is run twice with identical geometry generation, seed and physics. Run A uses a small network, two hidden layers of $3$ neurons per sub-domain: the solution is simple, and by Lemma 5 the equilibrium requires no approximation capacity, so a small network suffices and needs few resources. Its budget is deliberately austere ($N=900$ requested cells, $10^{3}$ Adam iterations, no L-BFGS, $\lambda_{\mathrm{B}}=100$). Run B uses the same network as the Riemann problems of Section 6.3, four hidden layers of $80$ neurons per sub-domain; it doubles the resolution in each direction and adds up to four L-BFGS restarts ($N=3600$, $4\times 10^{3}$ Adam iterations, $\leq 4\times 2\times 10^{3}$ L-BFGS iterations, $\lambda_{\mathrm{B}}=1$). The residual operator is structurally the same in both runs, whereas the network and the optimisation budget differ, which separates the two statements of Section 6.1. Apart from the network of Run A, two settings depart from Table 1, each forced by the object under test: the working precision is float64, since the quantities to be measured are round-off floors; and both components of the state are pinned at each end at their initial values,

$$r_{\mathrm{B}}^{\eta}=\frac{\eta(x_{\mathrm{e}},t)-\eta_{0}(x_{\mathrm{e}})}{S_{H}},\qquad r_{\mathrm{B}}^{q}=\frac{q(x_{\mathrm{e}},t)-q_{0}(x_{\mathrm{e}})}{S_{q}},\qquad x_{\mathrm{e}}\in\{x_{\mathrm{L}},x_{\mathrm{R}}\},$$

imposed as a soft penalty. This is the most constraining boundary term available, and the proof of Corollary 1 applies to it verbatim, since both residuals vanish at the equilibrium.

Table 2: Lake-at-rest configurations and run settings. “Jumps” gives the number of discontinuities detected from $b$ alone and, in parentheses, the true number; “sub-domains” gives the total and, in parentheses, the number with a variable bed, on which the volume source and the correction (24) are assembled. Networks are per sub-domain (hidden layers $\times$ width); parameter counts are totals. For WB1, WB2 and WB4 the cells are shared by (16); for WB3, whose six sub-domains differ widely in width, the counts were set per sub-domain as listed in Table 4.

|  | WB1 | WB2 | WB3 | WB4 |
|---|---|---|---|---|
| $\Omega_{x}$ [m], $T$ [s] | $(0,25)$, $2$ | $(-10,10)$, $1$ | $(-1.5,1.5)$, $0.15$ | $(0,1500)$, $100$ |
| $\eta^{\star}$ [m]; $b$ range [m] | $0.5$; $[0,0.2]$ | $2$; $\{0,1\}$ | $1.5$; $[0,1.03]$ | $12$; $[0,9.10]$ |
| $\min h_{0}/h_{\mathrm{safe}}$ | $6.0$ | $20.0$ | $9.4$ | $58.0$ |
| Bed regularity | $C^{\infty}$ | piecewise const. | jumps $+$ smooth | Lipschitz, $23$ kinks |
| Jumps; sub-domains; interfaces | $0\,(0)$; $1\,(1)$; $0$ | $1\,(1)$; $2\,(0)$; $1$ | $5\,(6)$; $6\,(3)$; $5$ | $0\,(0)$; $1\,(1)$; $0$ |
| Cells, Run A / B | $900$ / $3600$ | $900$ / $3600$ | $1590$ / $4560$ | $900$ / $3600$ |
| Network, Run A / B | $2\times 3$ / $4\times 80$ | $2\times 3$ / $4\times 80$ | $2\times 3$ / $4\times 80$ | $2\times 3$ / $4\times 80$ |
| Parameters, Run A / B | $30$ / $19\,843$ | $59$ / $39\,685$ | $175$ / $119\,053$ | $30$ / $19\,843$ |
| Training time [s], Run A / B | $27$ / $41$ | $26$ / $61$ | $78$ / $181$ | $14$ / $36$ |

The pass criteria follow from the analysis. For the residual operator: (C1) the mass, interface and boundary residuals are zero bitwise; (C2) the momentum residual sits at the round-off floor and grows with $\eta^{\star}$; (C3) it is zero bitwise on a piecewise-constant bed; (C4) it falls by $\mathbf{u}_{64}/\mathbf{u}_{32}=2^{-53}/2^{-24}\approx 1.86\times 10^{-9}$ when passing from float32 to float64. Criteria C1–C4 are the content of Theorem 1 and Proposition 2. For the trained network: (C5) the deviations are orders of magnitude below the physical scales; (C6) they do not grow over $[0,T]$. Criteria C5–C6 measure the optimiser and are, by Corollary 1, not claims about the construction.

#### 6.2.2 The residual operator at the exact equilibrium

Diagnostic D1 is evaluated at four surface levels per configuration: the level of the configuration itself and $\max b+0.5$, $\max b+1.5$ and $\max b+3.0$ m, each with its own boundary datum. Every configuration is built in both precisions with identical geometry. Table 3 summarises the results over the four levels, and Fig. 3 shows the momentum floor level by level.

Table 3: Diagnostic D1: the exact lake at rest fed through the residual code, with no training. Each entry is the interval $[\min,\max]$ over the four surface levels. In all $32$ evaluations the mass residual $\max_{i}|\mathcal{R}^{\mathrm{m}}_{Q}|/|K_{i}|$, the interface residuals $\max(|r_{q}|,|r_{H}|)$ and the boundary residual are exactly zero, in both precisions; they are not tabulated. “Source” is the size $\max_{i}|\mathcal{S}_{Q}^{\mathrm{face}}|/|K_{i}|$ of each of the two source contributions whose difference is the momentum residual. “Ratio” is f64/f32, to be compared with $\mathbf{u}_{64}/\mathbf{u}_{32}\approx 1.86\times 10^{-9}$.

| Run | Case | $\max_{i}\frac{\vert \mathcal{R}^{\mathrm{p}}_{Q}\vert }{\vert K_{i}\vert }$ (f64) | $\max_{i}\frac{\vert \mathcal{R}^{\mathrm{p}}_{Q}\vert }{\vert K_{i}\vert }$ (f32) | Ratio [$\times 10^{-9}$] | $\mathcal{L}(\theta^{\star})$ (f64) | Source |
|---|---|---|---|---|---|---|
| A | WB1 | $[3.6\times 10^{-16},\,2.1\times 10^{-15}]$ | $[2.2\times 10^{-7},\,1.6\times 10^{-6}]$ | $[1.35,\,2.21]$ | $[2.4\times 10^{-31},\,1.3\times 10^{-29}]$ | $[0.58,\,3.7]$ |
| WB2 | $0$ | $0$ | exact | $0$ | $0$ |  |
| WB3 | $[5.4\times 10^{-14},\,2.2\times 10^{-13}]$ | $[4.3\times 10^{-5},\,1.5\times 10^{-4}]$ | $[1.16,\,2.12]$ | $[1.6\times 10^{-30},\,1.0\times 10^{-29}]$ | $[78,\,210]$ |  |
| WB4 | $[5.2\times 10^{-15},\,1.2\times 10^{-14}]$ | $[3.2\times 10^{-6},\,6.7\times 10^{-6}]$ | $[1.66,\,2.33]$ | $[1.2\times 10^{-30},\,2.6\times 10^{-30}]$ | $[9.8,\,12]$ |  |
| B | WB1 | $[7.0\times 10^{-16},\,7.0\times 10^{-15}]$ | $[4.3\times 10^{-7},\,3.1\times 10^{-6}]$ | $[1.63,\,2.29]$ | $[7.5\times 10^{-31},\,4.8\times 10^{-29}]$ | $[0.59,\,3.8]$ |
| WB2 | $0$ | $0$ | exact | $0$ | $0$ |  |
| WB3 | $[1.3\times 10^{-13},\,4.6\times 10^{-13}]$ | $[8.7\times 10^{-5},\,2.8\times 10^{-4}]$ | $[1.31,\,1.67]$ | $[5.1\times 10^{-30},\,3.9\times 10^{-29}]$ | $[154,\,413]$ |  |
| WB4 | $[1.1\times 10^{-14},\,1.8\times 10^{-14}]$ | $[8.2\times 10^{-6},\,1.3\times 10^{-5}]$ | $[1.32,\,1.69]$ | $[3.9\times 10^{-30},\,8.5\times 10^{-30}]$ | $[14,\,18]$ |  |

(a) Run A.

(b) Run B.

Figure 3: The residual-operator floor $\max_{i}|\mathcal{R}^{\mathrm{p}}_{Q}(K_{i})|/|K_{i}|$ at the exact lake at rest, as a function of the surface level $\eta^{\star}$, in float32 (circles) and float64 (squares), on logarithmic axes; the dotted line is the reference slope $\propto\eta^{\star}$. No training is involved. The two precisions are separated by about nine decades in every variable-bed configuration, as Proposition 2 requires of a round-off floor; the WB2 panel is empty because the residual is zero bitwise in both precisions on a piecewise-constant bed.

Criteria C1 and C3 are met exactly. The mass, interface and boundary residuals are exactly zero, bitwise, on every control volume, at every level, for all four bathymetries, both geometries and both precisions. This is what Proposition 2 predicts for $\mathcal{R}^{\mathrm{m}}_{Q}$, every term of which is a difference of identical stored values, and what Corollary 1 predicts for $r_{q}$, $r_{H}$ and the boundary residuals. For WB2, the momentum residual and the objective are also zero bitwise, at every level and in single as well as double precision: on a constant-bed sub-domain the volume source is not assembled and the face term is a difference of identical partial sums, as stated in the last part of Proposition 2.

Criterion C2 concerns the configurations in which the bed varies. There the momentum residual is non-zero but confined to values between $10^{-16}$ and $10^{-13}$, while each of the two source contributions whose difference produces it is of size between $0.6$ and $4\times 10^{2}$. The cancellation made exact by (25) is therefore observed over about fifteen orders of magnitude. The floor increases with $\eta^{\star}$ in every variable-bed configuration (Fig. 3), consistently with the bound (45); the precision test C4 below is what separates round-off from an imbalance. Over the probe range the floor grows by factors of $5.7$ and $10.1$ for WB1 (level ratio $6.4$) and $3.3$ for WB3 (level ratio $2.7$); exact proportionality is not expected, (45) being an upper bound attained on different cells at different levels. For WB4 the probe levels span a ratio of only $1.26$, and the level test is uninformative there. Halving the cell width $\Delta x=2h_{x}$ from Run A to Run B, by quadrupling the number of randomly placed cells (Section 3.3; no grid is refined), increases the floor by factors of $1.9$ (WB1), $2.0$ (WB3) and $1.5$ (WB4), against the factor $2$ implied by the per-volume form of (45). Finally, $\mathcal{L}(\theta^{\star})$ lies between $10^{-31}$ and $5\times 10^{-29}$, the square of the floor, and is zero for WB2: Corollary 1 is confirmed numerically.

The decisive test, criterion C4, is the change of precision: a round-off floor must fall by $\mathbf{u}_{64}/\mathbf{u}_{32}\approx 1.86\times 10^{-9}$, whereas a discretisation imbalance would not move. The measured ratios lie between $1.16\times 10^{-9}$ and $2.33\times 10^{-9}$ over all $24$ variable-bed evaluations, that is between $0.62$ and $1.25$ times the prediction, while the float32 floors themselves span three decades. Together with C1–C3 this identifies everything that remains in Table 3 as floating-point arithmetic.

The compound bed WB3 provides a further test, of a situation that the analysis covers but the construction was not designed for. The detector accepts five of the six jumps of WB3, recovering their heights to six decimal places, and rejects every smooth feature. It misses the jump of $+0.30$ m at $x=0.70$, which lies immediately to the right of the steepest part of the oscillation on the ramp: the bracketing stage converges to a smooth point to its left, which the confirmation test correctly rejects. The missed jump is retained in the test, because it realises the situation of Remark 2(iii): some cells of the third sub-domain contain a bed discontinuity, the nominal slope is meaningless there, and the shift must absorb the whole increment. Table 4 shows that it does. On the two sub-domains without an undetected jump, $\max|\delta_{K}|\leq 2.4\times 10^{-8}$, of the order of the quadrature error, as Proposition 3(i) describes. On the sub-domain containing $x=0.70$, $|\delta_{K}|>1$ on $17$ of $390$ (Run A) and $33$ of $1620$ (Run B) cells, with maxima $5.27$ and $10.7$. These reproduce Proposition 3(iii), $\delta_{K}=J/\Delta x+O(1)$: with $J=0.30$ m and $\Delta x=0.056967$ and $0.027951$ m, $J/\Delta x=5.266$ and $10.733$, against the measured $5.266$ and $10.73$. The momentum residual on that sub-domain is nevertheless at the same floor as on the others, so the $C$-property holds on cells that violate the hypothesis $b\in C^{1}(K)$ under which the residual was constructed. On the constant-bed sub-domains the residual is $0$ on sub-domain $4$, about $8\times 10^{-28}$ on sub-domain $3$ and $2\times 10^{-38}$ on sub-domain $5$: the two non-zero values are not round-off, but the face term $g\eta^{\star}\Delta t\,(b(x_{2})-b(x_{1}))$ produced by the exponentially small tail of the Gaussian bump ($1.1\times 10^{-30}$ m at $x=1.05$ and $2.4\times 10^{-41}$ m at $x=1.40$). The missed jump has no consequence for this test, because the flow is at rest and, by Theorem 2, a continuous free surface is compatible with the step transition when $q=0$; for a moving flow over the same bed it would be an error.

Table 4: WB3 at $\eta^{\star}=1.5$ m, by sub-domain: momentum residual of the exact equilibrium and statistics of the bed-slope shift $\delta_{K}$. Sub-domains $0$–$2$ carry a variable bed; sub-domain $2$ contains the undetected jump at $x=0.70$. ^(⋄)Not applicable: sub-domains $3$–$5$ are flagged constant-bed (Section 3.2), so the volume source and the correction (24) are not assembled there (Section 3.4) and no shift $\delta_{K}$ is computed; the momentum residual is still reported. Together these three sub-domains carry $720$ (Run A) and $1440$ (Run B) cells.

|  |  | Run A | Run B |  |  |  |  |
|---|---|---|---|---|---|---|---|
| Sub-domain | Extent [m] | $\max\frac{\vert \mathcal{R}^{\mathrm{p}}_{Q}\vert }{\vert K\vert }$ | $\max\vert \delta_{K}\vert $ | $\#\{\vert \delta_{K}\vert >1\}$ | $\max\frac{\vert \mathcal{R}^{\mathrm{p}}_{Q}\vert }{\vert K\vert }$ | $\max\vert \delta_{K}\vert $ | $\#\{\vert \delta_{K}\vert >1\}$ |
| $0$ | $[-1.50,-0.65]$ | $2.6\times 10^{-14}$ | $1.1\times 10^{-8}$ | $0/240$ | $5.8\times 10^{-14}$ | $2.4\times 10^{-8}$ | $0/1020$ |
| $1$ | $[-0.65,-0.30]$ | $5.9\times 10^{-14}$ | $7.9\times 10^{-9}$ | $0/240$ | $8.5\times 10^{-14}$ | $1.1\times 10^{-8}$ | $0/480$ |
| $2$ | $[-0.30,+1.05]$ | $6.8\times 10^{-14}$ | $5.27$ | $17/390$ | $1.4\times 10^{-13}$ | $10.7$ | $33/1620$ |
| $3$ | $[+1.05,+1.20]$ | $7.4\times 10^{-28}$ | n/a^(⋄) | n/a^(⋄) | $8.2\times 10^{-28}$ | n/a^(⋄) | n/a^(⋄) |
| $4$ | $[+1.20,+1.40]$ | $0$ | n/a^(⋄) | n/a^(⋄) | $0$ | n/a^(⋄) | n/a^(⋄) |
| $5$ | $[+1.40,+1.50]$ | $1.9\times 10^{-38}$ | n/a^(⋄) | n/a^(⋄) | $2.0\times 10^{-38}$ | n/a^(⋄) | n/a^(⋄) |

#### 6.2.3 Trained-network diagnostics across the suite

Because the exact solution is the initial state, every quantity reported for the trained network is an absolute error. Table 5 gives the space–time extrema of the deviation and the residuals reached (D3, D4).

Table 5: Diagnostics D3 and D4. Columns 3–5: space–time extrema of the deviation from the exact equilibrium on a $601\times 101$ grid, normalised by $\eta^{\star}$, $\sqrt{gh_{\max}}$ and $h_{\max}\sqrt{gh_{\max}}$. Column 6: minimum depth attained minus its exact value. Columns 7–8: largest weak cell residuals of the trained network, to be compared with the residual-operator floor of Table 3. Column 9: objective reached.

| Run | Case | $\frac{\max\vert \eta_{\theta}-\eta^{\star}\vert }{\eta^{\star}}$ | $\frac{\max\vert u_{\theta}\vert }{\sqrt{gh_{\max}}}$ | $\frac{\max\vert q_{\theta}\vert }{h_{\max}\sqrt{gh_{\max}}}$ | $\min h_{\theta}-\min h$ [m] | $\max_{i}\frac{\vert \mathcal{R}^{\mathrm{m}}_{Q}\vert }{\vert K_{i}\vert }$ | $\max_{i}\frac{\vert \mathcal{R}^{\mathrm{p}}_{Q}\vert }{\vert K_{i}\vert }$ | $\mathcal{L}(\theta)$ |
|---|---|---|---|---|---|---|---|---|
| A | WB1 | $8.4\times 10^{-5}$ | $9.7\times 10^{-5}$ | $5.9\times 10^{-5}$ | $-3.9\times 10^{-5}$ | $1.1\times 10^{-4}$ | $1.3\times 10^{-4}$ | $9.8\times 10^{-7}$ |
| WB2 | $4.5\times 10^{-5}$ | $1.4\times 10^{-4}$ | $7.0\times 10^{-5}$ | $-2.6\times 10^{-5}$ | $2.1\times 10^{-4}$ | $2.0\times 10^{-3}$ | $8.7\times 10^{-8}$ |  |
| WB3 | $1.3\times 10^{-4}$ | $1.4\times 10^{-4}$ | $1.1\times 10^{-4}$ | $-5\times 10^{-6}$ | $7.4\times 10^{-3}$ | $4.0\times 10^{-2}$ | $1.7\times 10^{-6}$ |  |
| WB4 | $4.7\times 10^{-6}$ | $1.0\times 10^{-5}$ | $2.9\times 10^{-6}$ | $-5.4\times 10^{-5}$ | $1.8\times 10^{-6}$ | $1.7\times 10^{-5}$ | $8.8\times 10^{-10}$ |  |
| B | WB1 | $1.1\times 10^{-16}$ | $1.9\times 10^{-18}$ | $1.3\times 10^{-18}$ | $0$ | $7.8\times 10^{-17}$ | $6.9\times 10^{-16}$ | $7.5\times 10^{-31}$ |
| WB2 | $1.1\times 10^{-16}$ | $1.7\times 10^{-17}$ | $8.7\times 10^{-18}$ | $0$ | $1.2\times 10^{-15}$ | $1.2\times 10^{-14}$ | $3.8\times 10^{-32}$ |  |
| WB3 | $3.0\times 10^{-16}$ | $2.6\times 10^{-16}$ | $2.6\times 10^{-16}$ | $0$ | $2.3\times 10^{-14}$ | $2.9\times 10^{-13}$ | $1.2\times 10^{-29}$ |  |
| WB4 | $1.5\times 10^{-16}$ | $7.6\times 10^{-17}$ | $2.8\times 10^{-17}$ | $0$ | $2.2\times 10^{-16}$ | $1.7\times 10^{-14}$ | $6.3\times 10^{-30}$ |  |

Criterion C5 is met by a wide margin: the normalised deviations never exceed $1.4\times 10^{-4}$ in Run A and $3.0\times 10^{-16}$ in Run B. In Run B the free surface of WB1 (Fig. 4) is flat to $5.55\times 10^{-17}$ m, which is $2^{-54}$, the spacing of double-precision numbers just below $0.5$, and the minimum depth is reproduced exactly in every case; in Run A it falls below its exact value by at most $5.4\times 10^{-5}$ m, so the barrier (28) is never active. Between the two runs the trained deviation changes by ten to fourteen decades, whereas the residual-operator floor of Table 3 changes by less than a factor of two. Comparing the trained weak residual with that floor isolates the optimisation gap: for WB3 it is a factor $2.1$ in Run B ($2.9\times 10^{-13}$ against $1.4\times 10^{-13}$) and a factor $5.9\times 10^{11}$ in Run A ($4.0\times 10^{-2}$ against $6.8\times 10^{-14}$). The construction contributes the floor; everything above it is the optimiser, as Corollary 1 states.

(a) Run A.

(b) Run B.

Figure 4: Lake at rest over a smooth Gaussian bump (WB1, $\eta^{\star}=0.5$ m, $T=2$ s). Left: free surface $\eta=h+b$ and bed $b$; centre: free surface magnified about the exact level $\eta^{\star}$; right: discharge $q$, whose exact value is zero. Black: exact equilibrium; red: WE-PINN prediction at $t=0$, $T/2$ and $T$ (three dash patterns). The factors in the corners of the centre and right panels give the magnification and offset of the vertical axis. (a) Run A, austere budget; (b) Run B, extended budget.

(a) Run A.

(b) Run B.

Figure 5: Lake at rest over a single bottom step of height $1$ m (WB2, $\eta^{\star}=2$ m, $T=1$ s). The dotted vertical line marks the bed jump at $x=0$, detected from $b$ alone; the depth is discontinuous there while the free surface is not. Left: free surface $\eta=h+b$ and bed $b$; centre: free surface magnified about the exact level $\eta^{\star}$; right: discharge $q$, whose exact value is zero. Black: exact equilibrium; red: WE-PINN prediction at $t=0$, $T/2$ and $T$ (three dash patterns). The factors in the corners of the centre and right panels give the magnification and offset of the vertical axis. (a) Run A, austere budget; (b) Run B, extended budget.

Criterion C6, the absence of growth in time, is examined through Table 6, which reports the relative errors at the final time $t=T$; at $t=0$ they vanish identically by (29). Since $b$ is exact and steady, the absolute errors in $h$ and $\eta$ coincide, and $h$ is omitted. In Run A the errors at $T$ exceed those at $T/2$ by factors of $1.3$ to $2.9$, a growth roughly linear in $t$; this reflects the blending $\tau(t)$ of (29), which hands progressively more of the state to the network, and not an accumulating imbalance, which on a domain closed at both ends would compound. In Run B the errors at $T/2$ and $T$ are of the same order and decrease for $u$ and $q$ in WB2 and WB4; the errors in $\eta$ of WB2 and WB4 are exactly zero at all $8000$ evaluation points (Figs. 5 and 7). In Run A the residual deviation is a smooth structure organised by the bed, with extrema at the interfaces and, for WB3, at the undetected jump, rather than a wave emitted from a discontinuity (Figs. 5 and 6).

Table 6: Diagnostic D2: relative $L^{1}$, $L^{2}$ and $L^{\infty}$ errors at the final time $t=T$, on $8000$ points. $\eta$ is normalised by the exact field; the exact $u$ and $q$ vanish, so they are normalised by $\sqrt{gh_{\mathrm{ex}}}$ and $h_{\mathrm{ex}}\sqrt{gh_{\mathrm{ex}}}$, $h_{\mathrm{ex}}=\eta^{\star}-b$.

|  |  | $\eta$ | $u$ | $q$ |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|---|
| Run | Case | $L^{1}$ | $L^{2}$ | $L^{\infty}$ | $L^{1}$ | $L^{2}$ | $L^{\infty}$ | $L^{1}$ | $L^{2}$ | $L^{\infty}$ |
| A | WB1 | $5.4{\times}10^{-5}$ | $6.0{\times}10^{-5}$ | $8.4{\times}10^{-5}$ | $4.4{\times}10^{-5}$ | $5.0{\times}10^{-5}$ | $9.7{\times}10^{-5}$ | $4.2{\times}10^{-5}$ | $4.5{\times}10^{-5}$ | $5.9{\times}10^{-5}$ |
| WB2 | $1.9{\times}10^{-5}$ | $2.2{\times}10^{-5}$ | $4.5{\times}10^{-5}$ | $5.1{\times}10^{-5}$ | $6.7{\times}10^{-5}$ | $1.4{\times}10^{-4}$ | $4.0{\times}10^{-5}$ | $4.5{\times}10^{-5}$ | $7.0{\times}10^{-5}$ |  |
| WB3 | $2.4{\times}10^{-5}$ | $3.5{\times}10^{-5}$ | $1.3{\times}10^{-4}$ | $4.1{\times}10^{-5}$ | $5.8{\times}10^{-5}$ | $1.4{\times}10^{-4}$ | $4.1{\times}10^{-5}$ | $5.7{\times}10^{-5}$ | $1.1{\times}10^{-4}$ |  |
| WB4 | $3.0{\times}10^{-6}$ | $3.3{\times}10^{-6}$ | $4.7{\times}10^{-6}$ | $3.3{\times}10^{-6}$ | $4.3{\times}10^{-6}$ | $1.0{\times}10^{-5}$ | $2.5{\times}10^{-6}$ | $2.6{\times}10^{-6}$ | $2.9{\times}10^{-6}$ |  |
| B | WB1 | $2.2{\times}10^{-19}$ | $5.0{\times}10^{-18}$ | $1.1{\times}10^{-16}$ | $6.9{\times}10^{-19}$ | $7.1{\times}10^{-19}$ | $9.8{\times}10^{-19}$ | $6.8{\times}10^{-19}$ | $6.9{\times}10^{-19}$ | $9.1{\times}10^{-19}$ |
| WB2 | $0$ | $0$ | $0$ | $3.5{\times}10^{-18}$ | $5.2{\times}10^{-18}$ | $1.3{\times}10^{-17}$ | $2.4{\times}10^{-18}$ | $3.0{\times}10^{-18}$ | $6.3{\times}10^{-18}$ |  |
| WB3 | $5.5{\times}10^{-17}$ | $9.9{\times}10^{-17}$ | $3.0{\times}10^{-16}$ | $4.2{\times}10^{-17}$ | $7.3{\times}10^{-17}$ | $2.6{\times}10^{-16}$ | $4.1{\times}10^{-17}$ | $7.8{\times}10^{-17}$ | $2.6{\times}10^{-16}$ |  |
| WB4 | $0$ | $0$ | $0$ | $1.2{\times}10^{-17}$ | $1.5{\times}10^{-17}$ | $2.9{\times}10^{-17}$ | $1.0{\times}10^{-17}$ | $1.1{\times}10^{-17}$ | $1.6{\times}10^{-17}$ |  |

(a) Run A.

(b) Run B.

Figure 6: Lake at rest over the compound bathymetry (WB3, $\eta^{\star}=1.5$ m, $T=0.15$ s). The dotted vertical lines mark the five bed jumps detected from $b$ alone; the sixth jump, at $x=0.70$ m, is not detected and appears in the left panel as the step on the rising ramp. Left: free surface $\eta=h+b$ and bed $b$; centre: free surface magnified about the exact level $\eta^{\star}$; right: discharge $q$, whose exact value is zero. Black: exact equilibrium; red: WE-PINN prediction at $t=0$, $T/2$ and $T$ (three dash patterns). The factors in the corners of the centre and right panels give the magnification and offset of the vertical axis. (a) Run A, austere budget; (b) Run B, extended budget.

(a) Run A.

(b) Run B.

Figure 7: Lake at rest over the tabulated bed with $23$ kinks (WB4, $\eta^{\star}=12$ m, $T=100$ s); the prediction is shown at $t=0$, $50$ and $100$ s. The bed is continuous, so no jump is detected and no interface is marked. Left: free surface $\eta=h+b$ and bed $b$; centre: free surface magnified about the exact level $\eta^{\star}$; right: discharge $q$, whose exact value is zero. Black: exact equilibrium; red: WE-PINN prediction at $t=0$, $T/2$ and $T$ (three dash patterns). The factors in the corners of the centre and right panels give the magnification and offset of the vertical axis. (a) Run A, austere budget; (b) Run B, extended budget.

The interface coupling is examined in Table 7, which reports, at the six detected interfaces, the largest jumps over $t\in\{T/2,T\}$. All three jumps $[\![\,q\,]\!]$, $[\![\,H\,]\!]$ and $[\![\,\eta\,]\!]$ vanish at the lake at rest. In Run B they are bounded by $1.4\times 10^{-15}$, $2.2\times 10^{-16}$ and $2.2\times 10^{-16}$, with $[\![\,H\,]\!]=[\![\,\eta\,]\!]=0$ exactly at ten of the twelve sampled states, and the traces reproduce the exact depths to all printed digits, including the contrast $0.55$/$1.50$ m at $x=1.05$, where the bed jump exceeds the shallow-side depth. In Run A the jumps reach $3.9\times 10^{-4}$ and $2.7\times 10^{-4}$, and the traces deviate from the exact depths in the fifth decimal place. $[\![\,H\,]\!]$ and $[\![\,\eta\,]\!]$ coincide to the digits shown in all but one state, because the velocity head $u^{2}/2g$ is below $2\times 10^{-8}$ m in Run A and $10^{-31}$ m in Run B; only $[\![\,H\,]\!]$ is tabulated.

Table 7: Diagnostic D5a: largest interface jumps of the trained network over $t\in\{T/2,T\}$, with the exact depths on either side. Both jumps vanish at the lake at rest; $[\![\,\eta\,]\!]$ coincides with $[\![\,H\,]\!]$ to the digits shown.

|  |  |  |  | Run A | Run B |  |  |
|---|---|---|---|---|---|---|---|
| Case | $x_{0}$ [m] | $[\![\,b\,]\!]$ [m] | exact $h^{-}/h^{+}$ [m] | $\max\vert [\![\,q\,]\!]\vert $ | $\max\vert [\![\,H\,]\!]\vert $ | $\max\vert [\![\,q\,]\!]\vert $ | $\max\vert [\![\,H\,]\!]\vert $ |
| WB2 | $0.00$ | $+1.00$ | $2.00/1.00$ | $1.4\times 10^{-4}$ | $1.6\times 10^{-5}$ | $2.7\times 10^{-17}$ | $0$ |
| WB3 | $-0.65$ | $+0.35$ | $1.466/1.116$ | $3.9\times 10^{-4}$ | $1.2\times 10^{-4}$ | $2.3\times 10^{-18}$ | $0$ |
| $-0.30$ | $-0.35$ | $1.150/1.500$ | $9.4\times 10^{-5}$ | $2.2\times 10^{-5}$ | $4.0\times 10^{-17}$ | $0$ |  |
| $+1.05$ | $-0.95$ | $0.550/1.500$ | $9.2\times 10^{-5}$ | $2.1\times 10^{-4}$ | $1.4\times 10^{-15}$ | $2.2\times 10^{-16}$ |  |
| $+1.20$ | $+0.25$ | $1.500/1.250$ | $2.5\times 10^{-4}$ | $2.7\times 10^{-4}$ | $2.7\times 10^{-16}$ | $0$ |  |
| $+1.40$ | $-0.25$ | $1.250/1.500$ | $3.9\times 10^{-5}$ | $3.8\times 10^{-5}$ | $1.6\times 10^{-16}$ | $2.2\times 10^{-16}$ |  |

Finally, Table 8 evaluates the three terms of (53) independently on a fine grid, a posteriori. Their sum, which must vanish, closes to between $1.7\times 10^{-6}$ and $4.4\times 10^{-5}$ of the initial water volume in Run A and to between $10^{-19}$ and $4\times 10^{-17}$ in Run B. Where an interface exists, the interface defect is of the same order as the other two terms, consistent with Proposition 6, in which the mass error is carried by $[\![\,q\,]\!]$. The boundary discharges, constrained directly by (57), stay below $3.8\times 10^{-4}$ and $3.6\times 10^{-15}$ m² s⁻¹; since the exact discharge is zero, they also confirm that no spurious wave reaches the ends of the domain.

Table 8: Diagnostic D5b: the three terms of the global mass balance (53) [m²], their sum normalised by the initial volume $V_{0}$, and the largest boundary discharge over $[0,T]$ [m² s⁻¹]. All vanish at the exact equilibrium. ^(∗)Not applicable: WB1 and WB4 have no bed discontinuity and hence no interface (Table 2).

| Run | Case | storage | outflux | interface | $V_{0}$ [m²] | sum$/V_{0}$ | $\max_{t}\vert q(x_{\mathrm{L},R})\vert $ |
|---|---|---|---|---|---|---|---|
| A | WB1 | $-5.5\times 10^{-4}$ | $2.4\times 10^{-5}$ | n/a^(∗) | $12.00$ | $4.4\times 10^{-5}$ | $3.5\times 10^{-5}$ |
| WB2 | $1.9\times 10^{-4}$ | $1.3\times 10^{-5}$ | $5.4\times 10^{-5}$ | $30.00$ | $8.7\times 10^{-6}$ | $1.2\times 10^{-4}$ |  |
| WB3 | $-3.6\times 10^{-5}$ | $9.8\times 10^{-6}$ | $7.1\times 10^{-5}$ | $3.52$ | $1.3\times 10^{-5}$ | $2.6\times 10^{-4}$ |  |
| WB4 | $-4.2\times 10^{-2}$ | $1.9\times 10^{-2}$ | n/a^(∗) | $14191$ | $1.7\times 10^{-6}$ | $3.8\times 10^{-4}$ |  |
| B | WB1 | $-2.8\times 10^{-18}$ | $1.2\times 10^{-18}$ | n/a^(∗) | $12.00$ | $1.3\times 10^{-19}$ | $1.5\times 10^{-18}$ |
| WB2 | $0$ | $7.4\times 10^{-17}$ | $1.5\times 10^{-17}$ | $30.00$ | $3.0\times 10^{-18}$ | $7.7\times 10^{-17}$ |  |
| WB3 | $2.5\times 10^{-16}$ | $4.1\times 10^{-17}$ | $-1.6\times 10^{-16}$ | $3.52$ | $3.6\times 10^{-17}$ | $2.7\times 10^{-16}$ |  |
| WB4 | $0$ | $3.7\times 10^{-13}$ | n/a^(∗) | $14191$ | $2.6\times 10^{-17}$ | $3.6\times 10^{-15}$ |  |

#### 6.2.4 Summary and limitations

The suite separates the two statements of Section 6.1. The residual operator annihilates the lake at rest in the sense of Theorem 1: every residual is zero bitwise or at a round-off floor with the signatures predicted by Proposition 2, including on cells that violate the hypotheses under which the residual was constructed. The trained network approaches the equilibrium to a level set by the optimisation budget alone, which is the behaviour described by Corollary 1. Three limitations apply. (i) None of the four time windows covers a full gravity-wave transit of its domain (WB4, the longest, covers between $0.36$ and $0.72$ of one), so the statements about the trained solution are bounded in time; those about the residual operator involve no time integration. (ii) Exact preservation is a property of the objective and its minimiser, obtained only to the extent that the optimiser reaches it, not of a marching update rule. (iii) In float32, the working precision of Table 1, the round-off floor is nine decades higher than in the float64 runs reported here (Table 3).

### 6.3 Riemann problems at a bottom step

#### 6.3.1 Benchmark and set-up

The seven problems of this subsection, RP1–RP7, are taken from the wet-bed Riemann problems at a bottom step of Alcrudo and Benkhaldoun [1], whose closed-form solutions serve as reference. All share the bed $b=0$ for $x<0$ and $b=1$ m for $x\geq 0$, with the initial conditions $(h_{l},u_{l})$ for $x<0$ and $(h_{r},u_{r})$ for $x\geq 0$, so that the initial discontinuity and the bed discontinuity coincide. The exact solution consists of simple waves travelling away from the step together with the stationary step transition of Section 2.3 pinned to it, across which $h$, $u$ and $\eta$ jump while $q$ and $H$ are conserved. The amplitude of that jump is fixed by the cubic (8), which has two admissible roots (Lemma 2). A correct solution therefore requires that the head condition be enforced instead of the continuity of $\eta$ that a single smooth network would impose (Theorem 2), and that the physically relevant root be selected. Neither requirement is stated in the objective, which imposes only $[\![\,q\,]\!]=0$ and $[\![\,H\,]\!]=0$ at $x=0$; both must emerge from the minimisation.

The seven problems are listed in Table 9 and shown in Fig. 8. They cover the three characters of the transition (subcritical in RP6, critical in RP1 and RP2, supercritical in RP3, RP4, RP5 and RP7), wave patterns with and without shocks, a step twice the upstream depth (RP2), Froude numbers up to $3.2$ (RP4), velocities up to $20$ m s⁻¹ (RP7) and both signs of the free-surface jump. The ratio $s_{\max}h_{t}/h_{x}$ measures how many cell widths the fastest wave crosses per cell height; it ranges from $5.4$ to $26.4$ and, by the quadrature argument following Proposition 1, controls the resolution of moving shocks.

Figure 8: Initial conditions of the seven Riemann problems at a bottom step, RP1–RP7, and of the smooth-bed control of Section 6.4. Each panel shows the bed, the initial free surface and the initial velocity. RP1–RP7 share $b=0$ for $x<0$ and $b=1$ m for $x\geq 0$ and differ only in $(h_{l},u_{l},h_{r},u_{r})$ and in the final time (Table 9); the dam break over a bump (last panel) has the smooth bed $b=\frac{3}{2}e^{-x^{2}/2}$, no bed jump, and water initially at rest.

Table 9: The seven Riemann problems, with the step $b=0\to 1$ m at $x=0$ and domain $[-L,L]$, taken from [1]. Wave pattern: $R^{k}$ and $S^{k}$ denote a $k$-rarefaction and a $k$-shock, and $|\,\mathrm{SST}\,|$ the stationary step transition, with its character (subcritical, critical, supercritical). $U_{2}$ and $U_{3}$ are the exact traces $(h,u)$ at $x=0^{-}$ and $x=0^{+}$, $F_{2}$, $F_{3}$ the corresponding Froude numbers and $[\![\,\eta\,]\!]$ the exact free-surface jump. All values are properties of the benchmark, not results of the method.

| Case | Name | $(h_{l},u_{l})$ | $(h_{r},u_{r})$ | $T$ [s] | $L$ [m] | Wave pattern | $s_{\max}h_{t}/h_{x}$ |
|---|---|---|---|---|---|---|---|
| RP1 | critical transition | $(4,-10)$ | $(2,0)$ | $0.5$ | $11$ | $R^{1}S^{2}\,\vert \,\mathrm{SST_{crit}}\,\vert \,R^{2}$ | $16.3$ |
| RP2 | high step, shallow inflow | $(0.5,-3)$ | $(3,0)$ | $1.0$ | $10$ | $S^{1}S^{2}\,\vert \,\mathrm{SST_{crit}}\,\vert \,R^{2}$ | $5.4$ |
| RP3 | undisturbed far side | $(1,-11)$ | $(3,-8)$ | $0.5$ | $10.5$ | $S^{1}R^{2}\,\vert \,\mathrm{SST_{sup}}\,\vert $ | $14.1$ |
| RP4 | strongly supercritical | $(1,10)$ | $(3,8)$ | $0.5$ | $10$ | $\vert \,\mathrm{SST_{sup}}\,\vert \,S^{1}R^{2}$ | $13.4$ |
| RP5 | fast rarefactions | $(3,-21)$ | $(3,-7)$ | $0.35$ | $12.5$ | $R^{1}R^{2}\,\vert \,\mathrm{SST_{sup}}\,\vert $ | $26.4$ |
| RP6 | subcritical, deep flow | $(8,-2)$ | $(5,8)$ | $0.5$ | $10.5$ | $R^{1}\,\vert \,\mathrm{SST_{sub}}\,\vert \,R^{2}$ | $15.0$ |
| RP7 | high-velocity inflow | $(2,12)$ | $(3,20)$ | $0.35$ | $12.5$ | $\vert \,\mathrm{SST_{sup}}\,\vert \,R^{1}R^{2}$ | $25.4$ |

| Case | $U_{2}=(h,u)(0^{-})$ | $U_{3}=(h,u)(0^{+})$ | $F_{2}$ / $F_{3}$ | $[\![\,\eta\,]\!]$ [m] |
|---|---|---|---|---|
| RP1 | $(0.4295,-6.1118)$ | $(0.8889,-2.9530)$ | $-2.98$ / $-1.00$ | $+1.4594$ |
| RP2 | $(0.7212,-6.6866)$ | $(1.3333,-3.6166)$ | $-2.51$ / $-1.00$ | $+1.6122$ |
| RP3 | $(2.4770,-9.6893)$ | $(3.0000,-8.0000)$ | $-1.97$ / $-1.47$ | $+1.5230$ |
| RP4 | $(1.0000,10.0000)$ | $(1.1341,8.8175)$ | $+3.19$ / $+2.64$ | $+1.1341$ |
| RP5 | $(2.3195,-9.0539)$ | $(3.0000,-7.0000)$ | $-1.90$ / $-1.29$ | $+1.6805$ |
| RP6 | $(4.2906,2.7423)$ | $(2.7205,4.3250)$ | $+0.42$ / $+0.84$ | $-0.5701$ |
| RP7 | $(2.0000,12.0000)$ | $(2.1839,10.9897)$ | $+2.71$ / $+2.37$ | $+1.1839$ |

Every run uses two sub-domains, obtained from the bathymetry alone by the detector of Section 3.2, which locates the jump at $x=0$ to machine precision and returns $[\![\,b\,]\!]=+1.000000$ in all seven cases; the network is never told that a step is present. The working precision is float32 and the parameters are those of Table 1, with the transmissive boundary condition (27); the case-dependent settings are listed in Table 10. The domain is sized from the fastest exact wave with a $35\%$ margin, so that no wave reaches a boundary before $T$ and the transmissive condition is exact; this is part of the test definition, and the boundary diagnostic of Section 6.3.3 verifies it a posteriori. The reference is the closed-form solution of [1], computed as described in B and never used in the loss. Errors are relative, the norm of $\phi_{\theta}-\phi_{\mathrm{ex}}$ divided by the same norm of $\phi_{\mathrm{ex}}$, on a uniform grid of $8000$ points, for $\phi\in\{h,u,\eta,q,F\}$. The $L^{1}$ norm measures the accuracy of the solution away from discontinuities, whereas the $L^{\infty}$ norm measures the thickness of the smeared shock. None of the norms tests the interface, which occupies a single abscissa; the interface is judged by the traces and jumps of Table 12.

Table 10: Case-dependent settings of the Riemann problems. $N$ is the requested number of control volumes, $N_{\Gamma}$ the number of interface and boundary time intervals ($c_{\tau}=2N_{\Gamma}$), $Q$ the Gauss–Legendre order, $a_{0}$ the initial activation slope; every sub-domain network has four hidden layers of $80$ units. L-BFGS is run as a single round ($N_{\mathrm{rounds}}=1$) of at most $N_{\mathrm{LBFGS}}$ iterations.

|  | RP1 | RP2 | RP3 | RP4 | RP5 | RP6 | RP7 |
|---|---|---|---|---|---|---|---|
| $N$; $N_{\Gamma}$ | $10^{4}$; $50$ | $10^{4}$; $100$ | $10^{4}$; $100$ | $10^{4}$; $100$ | $10^{4}$; $100$ | $10^{4}$; $100$ | $10^{4}$; $65$ |
| $Q$; $a_{0}$ | $12$; $0.90$ | $12$; $0.90$ | $12$; $0.90$ | $12$; $0.90$ | $12$; $0.90$ | $12$; $0.90$ | $12$; $0.90$ |
| $N_{\mathrm{Adam}}$ | $2000$ | $2000$ | $2000$ | $2000$ | $2000$ | $2000$ | $2000$ |
| $N_{\mathrm{LBFGS}}$ | $5000$ | $5000$ | $5000$ | $5000$ | $5000$ | $5000$ | $5000$ |

#### 6.3.2 Accuracy of the wave pattern

The trained solutions are compared with the exact ones in Figs. 9–15, and the errors at the final time are given in Table 11. In every case the number, type and position of the waves and the intermediate plateaux are recovered, and the stationary transition stays pinned at $x=0$ throughout. On the free surface the relative $L^{1}$ error at $t=T$ lies between $6.9\times 10^{-4}$ (RP6) and $3.5\times 10^{-3}$ (RP1), one to four parts in a thousand, with the depth slightly larger and the discharge larger again. Between $T/2$ and $T$ this error changes by factors between $0.96$ and $1.33$: it does not accumulate in time, and in RP3 it decreases while the solution develops.

Table 11: Relative errors of the trained network at the final time $t=T$ against the exact solution of [1], on $8000$ points. Each entry is the norm of the error divided by the same norm of the exact field; at $t=0$ all errors vanish identically by (29).

| Case | Norm | $h$ | $u$ | $\eta$ | $q$ | $F$ |
|---|---|---|---|---|---|---|
| RP1 | $L^{1}$ | $4.4\times 10^{-3}$ | $6.2\times 10^{-3}$ | $3.5\times 10^{-3}$ | $9.4\times 10^{-3}$ | $7.2\times 10^{-3}$ |
| $L^{2}$ | $1.4\times 10^{-2}$ | $2.1\times 10^{-2}$ | $1.1\times 10^{-2}$ | $1.3\times 10^{-2}$ | $6.8\times 10^{-2}$ |  |
| $L^{\infty}$ | $1.5\times 10^{-1}$ | $2.5\times 10^{-1}$ | $1.5\times 10^{-1}$ | $4.3\times 10^{-2}$ | $6.3\times 10^{-1}$ |  |
| RP2 | $L^{1}$ | $2.6\times 10^{-3}$ | $4.7\times 10^{-3}$ | $2.0\times 10^{-3}$ | $6.0\times 10^{-3}$ | $5.2\times 10^{-3}$ |
| $L^{2}$ | $9.6\times 10^{-3}$ | $1.9\times 10^{-2}$ | $7.1\times 10^{-3}$ | $2.6\times 10^{-2}$ | $2.2\times 10^{-2}$ |  |
| $L^{\infty}$ | $1.4\times 10^{-1}$ | $2.8\times 10^{-1}$ | $1.0\times 10^{-1}$ | $4.8\times 10^{-1}$ | $3.8\times 10^{-1}$ |  |
| RP3 | $L^{1}$ | $1.1\times 10^{-3}$ | $6.5\times 10^{-4}$ | $8.7\times 10^{-4}$ | $1.3\times 10^{-3}$ | $1.0\times 10^{-3}$ |
| $L^{2}$ | $5.2\times 10^{-3}$ | $3.6\times 10^{-3}$ | $4.2\times 10^{-3}$ | $8.7\times 10^{-3}$ | $3.9\times 10^{-3}$ |  |
| $L^{\infty}$ | $7.8\times 10^{-2}$ | $4.9\times 10^{-2}$ | $5.8\times 10^{-2}$ | $1.5\times 10^{-1}$ | $3.9\times 10^{-2}$ |  |
| RP4 | $L^{1}$ | $1.1\times 10^{-3}$ | $8.4\times 10^{-4}$ | $8.6\times 10^{-4}$ | $1.2\times 10^{-3}$ | $1.0\times 10^{-3}$ |
| $L^{2}$ | $1.0\times 10^{-2}$ | $5.8\times 10^{-3}$ | $7.3\times 10^{-3}$ | $5.6\times 10^{-3}$ | $1.0\times 10^{-2}$ |  |
| $L^{\infty}$ | $3.0\times 10^{-1}$ | $2.5\times 10^{-1}$ | $2.3\times 10^{-1}$ | $1.2\times 10^{-1}$ | $3.8\times 10^{-1}$ |  |
| RP5 | $L^{1}$ | $3.3\times 10^{-3}$ | $1.8\times 10^{-3}$ | $2.8\times 10^{-3}$ | $5.2\times 10^{-3}$ | $6.6\times 10^{-3}$ |
| $L^{2}$ | $6.5\times 10^{-3}$ | $3.3\times 10^{-3}$ | $5.3\times 10^{-3}$ | $1.1\times 10^{-2}$ | $1.3\times 10^{-2}$ |  |
| $L^{\infty}$ | $4.1\times 10^{-2}$ | $1.1\times 10^{-2}$ | $3.1\times 10^{-2}$ | $5.1\times 10^{-2}$ | $3.9\times 10^{-2}$ |  |
| RP6 | $L^{1}$ | $7.6\times 10^{-4}$ | $1.5\times 10^{-3}$ | $6.9\times 10^{-4}$ | $2.4\times 10^{-3}$ | $1.0\times 10^{-3}$ |
| $L^{2}$ | $1.5\times 10^{-3}$ | $2.7\times 10^{-3}$ | $1.4\times 10^{-3}$ | $4.7\times 10^{-3}$ | $1.7\times 10^{-3}$ |  |
| $L^{\infty}$ | $7.2\times 10^{-3}$ | $1.0\times 10^{-2}$ | $7.2\times 10^{-3}$ | $2.2\times 10^{-2}$ | $7.1\times 10^{-3}$ |  |
| RP7 | $L^{1}$ | $4.3\times 10^{-3}$ | $1.6\times 10^{-3}$ | $3.4\times 10^{-3}$ | $5.3\times 10^{-3}$ | $3.8\times 10^{-3}$ |
| $L^{2}$ | $9.9\times 10^{-3}$ | $3.7\times 10^{-3}$ | $7.9\times 10^{-3}$ | $1.3\times 10^{-2}$ | $9.6\times 10^{-3}$ |  |
| $L^{\infty}$ | $4.7\times 10^{-2}$ | $1.3\times 10^{-2}$ | $3.5\times 10^{-2}$ | $5.9\times 10^{-2}$ | $4.6\times 10^{-2}$ |  |

The two critical cases test a property that appears nowhere in the objective: the flow must reach $F_{3}=-1$ exactly at $x=0^{+}$, the value at which the cubic (8) has a double root. In RP1 (Fig. 9) the exact solution has four waves: a $1$-rarefaction and a $2$-shock on the low bed, the critical transition, and a transcritical $2$-rarefaction on the high bed. All four are recovered with the correct plateau values. The trained traces $(0.4295,-6.1102)$ and $(0.8845,-2.9655)$ match the exact $(0.4295,-6.1118)$ and $(0.8889,-2.9530)$ to within $0.5\%$ in depth, and give $F_{3}=-1.007$ at $x=0^{+}$ against the exact $-1$: the critical state is attained without ever being prescribed.

Figure 9: RP1, critical transition ($h=4/2$ m, $u=-10/0$ m s⁻¹): a $1$-rarefaction and a $2$-shock on the low bed, the critical transition and a $2$-rarefaction on the high bed. Free surface $\eta=h+b$ (top), depth (middle) and velocity (bottom) at $t=0$, $T/2$ and $T$. Black: exact solution [1]; red dashed: WE-PINN; grey: bed.

RP2 (Fig. 10) is the most severe geometric test, with a step twice the upstream depth: two shocks on the low bed force a transcritical $2$-rarefaction on the high bed. The four-wave structure is reproduced, and the trained trace gives $F_{3}=-0.980$ at $x=0^{+}$ against the exact $-1$. The free-surface jump, which exceeds the bed jump by $60\%$, is obtained as $+1.6299$ m against $+1.6122$ m, a $1.1\%$ error that is the largest of the subset. The interface residuals of RP2 are nevertheless among the smallest ($|[\![\,q\,]\!]|/|q|=2.8\times 10^{-5}$), so the discrepancy lies in the states that the closure connects, not in the closure itself, and the minimum depth, $0.45$ m, stays an order of magnitude above $h_{\mathrm{safe}}$.

Figure 10: RP2, step twice the upstream depth ($h=0.5/3$ m, $u=-3/0$ m s⁻¹): two shocks on the low bed, a critical transition and a $2$-rarefaction on the high bed. Free surface $\eta=h+b$ (top), depth (middle) and velocity (bottom) at $t=0$, $T/2$ and $T$. Black: exact solution [1]; red dashed: WE-PINN; grey: bed.

RP3 and RP4 (Figs. 11 and 12) probe the robustness of the coupling and of the parameterisation. In RP3 the transition is supercritical from right to left, so the exact solution leaves the right state untouched, $U_{3}=U_{r}$. This targets a failure mode specific to a global space–time minimisation, in which spurious influence could reach regions that no wave has reached. The trained trace at $x=0^{+}$ is $(3.0000,-8.0000)$, equal to $U_{r}$ to four decimal places, and is held over the whole right half-domain, although the interface residuals carry ten times the weight of the cell residuals. RP4 stresses the nonlinearity of the momentum flux: with $F_{2}=+3.19$ the convective part $q^{2}/h$ dominates the hydrostatic part by an order of magnitude at a depth of $1$ m, which is where a parameterisation by $\eta$ rather than $h$ is most exposed. The traces $(1.0004,9.9948)$ and $(1.1353,8.8098)$ match the exact ones, no oscillation develops near the step, and the relative $L^{1}$ error in $\eta$, $8.6\times 10^{-4}$, is among the smallest of the subset.

Figure 11: RP3, undisturbed far side ($h=1/3$ m, $u=-11/-8$ m s⁻¹): a $1$-shock and a $2$-rarefaction on the low bed and a supercritical transition, with the right state untouched. Free surface $\eta=h+b$ (top), depth (middle) and velocity (bottom) at $t=0$, $T/2$ and $T$. Black: exact solution [1]; red dashed: WE-PINN; grey: bed.

Figure 12: RP4, strongly supercritical flow ($h=1/3$ m, $u=10/8$ m s⁻¹, $F_{2}=+3.19$): supercritical transition followed by a $1$-shock and a $2$-rarefaction on the high bed. Free surface $\eta=h+b$ (top), depth (middle) and velocity (bottom) at $t=0$, $T/2$ and $T$. Black: exact solution [1]; red dashed: WE-PINN; grey: bed.

The $L^{\infty}$ column of Table 11 separates the subset into two groups that do not overlap. The three rarefaction-only cases RP5, RP6 and RP7 (Figs. 13, 14 and 15) reach $4.1\times 10^{-2}$, $7.2\times 10^{-3}$ and $4.7\times 10^{-2}$ in $h$, while the four cases containing a shock lie between $7.8\times 10^{-2}$ and $3.0\times 10^{-1}$. The separation does not follow the cell aspect: RP5 has the largest ratio $s_{\max}h_{t}/h_{x}=26.4$ and one of the smallest $L^{\infty}$ errors, while RP2 has the smallest ratio, $5.4$, and an error more than three times larger. The two groups differ in the regularity of the lateral integrand, which is the mechanism identified after Proposition 1: the Gauss–Legendre rule on the lateral faces converges at its nominal rate on the Lipschitz integrand of a rarefaction however fast the wave crosses the cell, and degrades on the discontinuous integrand of a shock. Consistently, the free-surface jump of RP5, the largest of the subset, is reproduced to four decimal places ($+1.6806$ against $+1.6805$ m), and that of RP7 to the four decimals of the exact value ($+1.1839$ m). The shock smearing seen in RP1–RP4 is thus a resolution effect of the lateral quadrature, not a defect of the step treatment.

Figure 13: RP5, fast rarefactions ($h=3/3$ m, $u=-21/-7$ m s⁻¹): two rarefactions on the low bed and a supercritical transition, the fastest case of the subset. Free surface $\eta=h+b$ (top), depth (middle) and velocity (bottom) at $t=0$, $T/2$ and $T$. Black: exact solution [1]; red dashed: WE-PINN; grey: bed.

Figure 14: RP6, subcritical transition in deep flow ($h=8/5$ m, $u=-2/8$ m s⁻¹): two rarefactions separated by a subcritical transition with a negative free-surface jump. Free surface $\eta=h+b$ (top), depth (middle) and velocity (bottom) at $t=0$, $T/2$ and $T$. Black: exact solution [1]; red dashed: WE-PINN; grey: bed.

Figure 15: RP7, high-velocity inflow ($h=2/3$ m, $u=12/20$ m s⁻¹): supercritical transition with both rarefactions on the high bed. Free surface $\eta=h+b$ (top), depth (middle) and velocity (bottom) at $t=0$, $T/2$ and $T$. Black: exact solution [1]; red dashed: WE-PINN; grey: bed.

Finally, RP6 (Fig. 14) tests the selection of the subcritical root, which nothing in the objective performs. The trained traces $(4.2907,2.7423)$ and $(2.7203,4.3257)$ give $[\![\,\eta\,]\!]=-0.5704$ m against the exact $-0.5701$ m, and both Froude numbers stay below unity across the step, whereas the supercritical root for the same discharge and head would have produced a shallower, faster state at $x=0^{+}$ and a larger negative jump, $[\![\,\eta\,]\!]\approx-1.13$ m. The selection is not forced by the far field, since the right state itself is supercritical ($F_{r}=+1.14$). RP6 is also the most accurate case, with a relative $L^{1}$ error of $6.9\times 10^{-4}$ in $\eta$.

#### 6.3.3 Interface fidelity, conservation and cost

Table 12 reports the traces of the trained network on both sides of the step. The closure is enforced uniformly: the discharge defect never exceeds $4.6\times 10^{-4}$ of the local discharge and the head defect $1.6\times 10^{-4}$ of the local head, with no systematic dependence on the character of the transition, the depth ratio or the presence of a shock. At the same time the free-surface jump, which must not vanish, is reproduced to within $0.3\%$ in six of the seven cases and to $1.1\%$ in RP2, over a range from $-0.5704$ to $+1.6806$ m that includes a negative jump. The two observations together distinguish the correct closure from a plausible substitute: a formulation that replaced the head condition by continuity of the free surface could also return small $[\![\,q\,]\!]$ and $[\![\,H\,]\!]$, but would necessarily give $[\![\,\eta\,]\!]=0$ and violate the head condition by the amount bounded in Theorem 2.

Table 12: Interface diagnostic at $t=T$: traces of the trained network at $x=0^{\mp}$, to be compared with $U_{2}$, $U_{3}$ of Table 9; the discharge and head defects, which must vanish, normalised by the local $|q|$ and $H$; and the free-surface jump, which must not vanish, against its exact value.

| Case | $h(0^{-})$ | $u(0^{-})$ | $h(0^{+})$ | $u(0^{+})$ | $\vert [\![\,q\,]\!]\vert /\vert q\vert $ | $\vert [\![\,H\,]\!]\vert /H$ | $[\![\,\eta\,]\!]_{\theta}$ [m] | $[\![\,\eta\,]\!]_{\mathrm{exact}}$ [m] |
|---|---|---|---|---|---|---|---|---|
| RP1 | $0.4295$ | $-6.1102$ | $0.8845$ | $-2.9655$ | $4.6\times 10^{-4}$ | $1.6\times 10^{-4}$ | $+1.4550$ | $+1.4594$ |
| RP2 | $0.7210$ | $-6.6867$ | $1.3508$ | $-3.5687$ | $2.8\times 10^{-5}$ | $2.7\times 10^{-5}$ | $+1.6299$ | $+1.6122$ |
| RP3 | $2.4781$ | $-9.6882$ | $3.0000$ | $-8.0000$ | $3.3\times 10^{-4}$ | $4.1\times 10^{-6}$ | $+1.5219$ | $+1.5230$ |
| RP4 | $1.0004$ | $9.9948$ | $1.1353$ | $8.8098$ | $3.2\times 10^{-4}$ | $1.5\times 10^{-4}$ | $+1.1349$ | $+1.1341$ |
| RP5 | $2.3194$ | $-9.0541$ | $3.0000$ | $-7.0001$ | $1.0\times 10^{-5}$ | $2.7\times 10^{-5}$ | $+1.6806$ | $+1.6805$ |
| RP6 | $4.2907$ | $2.7423$ | $2.7203$ | $4.3257$ | $8.0\times 10^{-5}$ | $3.7\times 10^{-6}$ | $-0.5704$ | $-0.5701$ |
| RP7 | $2.0000$ | $12.0000$ | $2.1838$ | $10.9896$ | $1.3\times 10^{-5}$ | $7.2\times 10^{-6}$ | $+1.1839$ | $+1.1839$ |

Table 13 collects the conservation, boundary and cost diagnostics. The residual of the mass balance (53), with its three terms computed independently, stays between $3.5\times 10^{-6}$ and $2.7\times 10^{-4}$ of the initial water volume. The free-surface excursion at the boundaries never exceeds $6.2\times 10^{-4}$ m, which confirms that no wave reached a boundary and that the transmissive condition was never stressed. The minimum depth, from $0.42$ m (RP1) to $2.72$ m (RP6), remains at least eight times $h_{\mathrm{safe}}=5\times 10^{-2}$ m, so the positivity barrier is inactive throughout.

Table 13: Conservation, boundary and cost diagnostics. Mass: residual of (53) normalised by the initial volume $V_{0}$. Boundary: $\max_{t}|\eta_{\theta}-\eta_{0}|$ at $x=-L$ and $x=+L$, which detects a wave reaching a boundary. $\mathcal{L}(\theta)$: objective reached; $N_{\mathrm{eval}}$: number of loss evaluations; $t_{\mathrm{train}}$: training time on one A100-SXM4-80GB.

| Case | $V_{0}$ [m²] | mass$/V_{0}$ | boundary $x=-L$ [m] | boundary $x=+L$ [m] | $\min h_{\theta}$ [m] | $\mathcal{L}(\theta)$ | $N_{\mathrm{eval}}$ | $t_{\mathrm{train}}$ [s] |
|---|---|---|---|---|---|---|---|---|
| RP1 | $66.0$ | $2.2\times 10^{-4}$ | $5.8\times 10^{-5}$ | $1.5\times 10^{-4}$ | $0.420$ | $1.3\times 10^{-3}$ | $6682$ | $224$ |
| RP2 | $35.0$ | $6.4\times 10^{-5}$ | $6.1\times 10^{-4}$ | $9.1\times 10^{-6}$ | $0.453$ | $1.5\times 10^{-4}$ | $11\,029$ | $370$ |
| RP3 | $42.0$ | $1.9\times 10^{-5}$ | $9.8\times 10^{-6}$ | $9.5\times 10^{-7}$ | $1.000$ | $7.8\times 10^{-4}$ | $5139$ | $183$ |
| RP4 | $40.0$ | $2.7\times 10^{-4}$ | $3.7\times 10^{-4}$ | $7.6\times 10^{-5}$ | $1.000$ | $5.2\times 10^{-4}$ | $3194$ | $110$ |
| RP5 | $75.0$ | $3.5\times 10^{-6}$ | $2.5\times 10^{-5}$ | $4.3\times 10^{-6}$ | $0.462$ | $1.4\times 10^{-3}$ | $3273$ | $114$ |
| RP6 | $136.5$ | $1.4\times 10^{-5}$ | $3.2\times 10^{-5}$ | $3.2\times 10^{-5}$ | $2.720$ | $1.1\times 10^{-4}$ | $7454$ | $267$ |
| RP7 | $62.5$ | $2.8\times 10^{-5}$ | $3.6\times 10^{-6}$ | $4.8\times 10^{-5}$ | $0.781$ | $7.0\times 10^{-4}$ | $14\,211$ | $443$ |

The cost is the main limitation. Training takes between $110$ and $443$ s per case on a single A100, against a fraction of a second for a well-balanced finite-volume scheme on the same problem, and, although the optimiser settings are the same in all seven cases (Table 10), the effort is not predictable from the data: the number of loss evaluations needed varies by a factor of $4.4$ and the final objective by an order of magnitude. This sensitivity to the optimiser, not the treatment of the step, is the least satisfactory aspect of the present implementation. What the subset establishes is that the construction of Section 3 solves the right problem: over a discontinuous bed, at non-zero discharge, in sub-, super- and critical regimes and with either sign of the free-surface jump, the trained network converges to the correct weak solution rather than to the continuous one that a single smooth network would be forced to produce.

### 6.4 A smooth-bed control: dam break over a bump

The last test removes the bed discontinuity altogether: $b=\frac{3}{2}e^{-x^{2}/2}$ on $[-10,10]$ m with $\eta_{0}=4$ m for $x<0$ and $2$ m for $x\geq 0$, water initially at rest, transmissive boundaries and $T=1$ s. The detector finds no jump, the decomposition collapses to a single network ($4\times 40$, $5123$ parameters), and no interface condition is imposed: the interface term of the objective is identically zero at every iteration, not merely small. This is the empirical counterpart of Proposition 5: without a bed jump the additional machinery removes itself and only the source treatment of Sections 3.4–3.5 remains. Since the bed is smooth, non-constant and the flow unsteady, the test also checks what the lake-at-rest suite cannot: that the bed-slope correction, which makes the equilibrium exact, does not degrade the solution far from equilibrium, a question that Proposition 4 answers only asymptotically. The settings are $N=8000$, $N_{\Gamma}=80$, $Q=12$, $a_{0}=0.9$, $5000$ Adam iterations and one L-BFGS round of $10^{4}$ iterations. No closed-form solution exists, and the reference is the second-order well-balanced MUSCL–HLL scheme of C [31, 4] on $4000$ cells at $\mathrm{CFL}=0.4$, with minmod reconstruction of $(\eta,u,b)$, hydrostatic reconstruction and two-stage SSP Runge–Kutta time stepping.

The solution (Fig. 16) follows the reference through the rarefaction, over the bump, across the strong acceleration on the lee slope, where the velocity reaches $5.5$ m s⁻¹, and across the right-running shock, with the correct plateau values on both sides. The relative errors at $t=T$ (Table 14) are $1.4\times 10^{-3}$ in $\eta$ and $1.5\times 10^{-3}$ in $h$ in $L^{1}$, of the same order as in the cases with an interface. The $L^{\infty}$ error, $1.7\times 10^{-1}$ in $h$, sits on the shock and is the lateral-quadrature effect identified in Section 6.3.2 ($s_{\max}h_{t}/h_{x}=6.3$). The global mass balance closes to $3.9\times 10^{-5}$ of the initial volume, and the final objective, $6.9\times 10^{-5}$, shows that removing the interface does not make the problem easier to optimise: the difficulty lies in the shock, not in the coupling.

Figure 16: Dam break over a smooth Gaussian bump with no bed jump: free surface (top), depth (middle) and velocity (bottom) at $t=0$, $T/2$ and $T$. Black: well-balanced MUSCL–HLL reference; red dashed: WE-PINN with a single network and no interface condition; grey: bed.

Table 14: Dam break over a smooth bump: relative errors at $t=T$ against the MUSCL–HLL reference, on $8000$ points.

| Norm | $h$ | $u$ | $\eta$ | $q$ | $F$ |
|---|---|---|---|---|---|
| $L^{1}$ | $1.5\times 10^{-3}$ | $9.4\times 10^{-3}$ | $1.4\times 10^{-3}$ | $9.4\times 10^{-3}$ | $1.2\times 10^{-2}$ |
| $L^{2}$ | $9.3\times 10^{-3}$ | $4.5\times 10^{-2}$ | $8.9\times 10^{-3}$ | $4.4\times 10^{-2}$ | $6.9\times 10^{-2}$ |
| $L^{\infty}$ | $1.7\times 10^{-1}$ | $3.9\times 10^{-1}$ | $1.7\times 10^{-1}$ | $7.4\times 10^{-1}$ | $5.4\times 10^{-1}$ |

## 7 Conclusions

We have extended the weak-form space–time control-volume formulation of WE-PINNs from homogeneous conservation laws to the shallow water balance law over smooth and discontinuous bathymetry, and made the extension well balanced by construction. The construction combines three elements. The free-surface variables, which play the role they play in surface-gradient and pre-balanced finite-volume schemes, make the momentum flux constant and the geometric source vanish pointwise at the lake at rest. The source is evaluated over each control volume by an integration by parts that transfers the derivative from the network to the bed, so that the residual never differentiates the approximation. A cell-local shift of the bed slope, chosen so that the quadrature reproduces the exact bed increment, makes the equilibrium cancellation exact for any control-volume family, any quadrature order and any nominal bed slope; it decouples well-balancedness from the mesh and from the accuracy, and even the existence, of a bed derivative. Bed discontinuities are located from the bathymetry alone, and the resulting sub-domains, each carrying its own network, are coupled through conservation of discharge and total head, of which the first is forced by mass conservation and the second is a closure isolated in a single term of the objective.

The analysis establishes that the common zeros of the continuous residuals are the weak solutions of the balance law, that the fully discrete residual vanishes identically on the lake at rest, so that the equilibrium is an exactly representable global minimiser of the training objective, that the bed-slope correction is of the order of the quadrature error it cancels, and that an approximation with a continuous free surface cannot satisfy the head condition at a bed step at non-zero discharge, with an explicit lower bound on the defect. The decomposition at bed jumps is therefore necessary, not a convenience.

The experiments confirm these statements and separate what the construction guarantees from what the optimiser achieves. On four lake-at-rest configurations, over smooth, discontinuous, compound and tabulated beds, the residual operator annihilates the exact equilibrium bitwise or to a round-off floor identified by its dependence on the working precision, including on cells that contain an undetected bed jump; the trained network approaches the equilibrium to $O(10^{-4})$ of the physical scales under an austere budget and to round-off under an extended one, and the difference between the two is optimisation error. On seven Riemann problems at a bottom step with closed-form solutions, covering sub-, super- and critical transitions, the trained network recovers the stationary transition and the surrounding wave pattern, with relative $L^{1}$ errors in the free surface between $6.9\times 10^{-4}$ and $3.5\times 10^{-3}$, free-surface jumps between $-0.57$ and $+1.68$ m reproduced, critical states attained without being prescribed, and the subcritical root selected without any explicit mechanism. The remaining $L^{\infty}$ error is confined to shocks and is explained by the lateral quadrature of a discontinuous integrand. A dam break over a smooth bump confirms that, when the bed has no discontinuity, the decomposition and interface terms vanish and only the source treatment remains.

Several limitations remain. First, no estimate links the trained objective to the $L^{1}$ error. Second, the well-balanced guarantee concerns the objective and its minimiser, not the optimiser. Finally, dry states are not treated. These points set the directions of future work: a stability framework supporting a convergence estimate, and the extension of the method to wet–dry fronts.

## Acknowledgments

The authors gratefully acknowledge the support and computing resources provided by the Toubkal Supercomputer [38] (https://toubkal.um6p.ma) at UM6P, Morocco, where all computational experiments were carried out on NVIDIA A100 GPUs.

## Code Availability

The source code is publicly available at https://github.com/oubarka-ismail/Well-Balanced_WE-PINNs.

## Appendix A Tabulated bathymetry of configuration WB4

The bed of WB4 is the piecewise-linear interpolant of the following $28$ points on $[0,1500]$ m; the initial free surface is $\eta_{0}\equiv 12$ m and the water is at rest.

| $x_{j}$ [m] | 0 | 50 | 100 | 150 | 250 | 300 | 350 | 400 | 425 | 435 | 450 | 475 | 500 | 505 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $b_{j}$ [m] | 0.0 | 0.0 | 2.5 | 5.0 | 5.0 | 3.0 | 5.0 | 5.0 | 7.5 | 8.0 | 9.0 | 9.0 | 9.1 | 9.0 |
| $x_{j}$ [m] | 530 | 550 | 565 | 575 | 600 | 650 | 700 | 750 | 800 | 820 | 900 | 950 | 1000 | 1500 |
| $b_{j}$ [m] | 9.0 | 6.0 | 5.5 | 5.5 | 5.0 | 4.0 | 3.0 | 3.0 | 2.3 | 2.0 | 1.2 | 0.4 | 0.0 | 0.0 |

## Appendix B The exact Riemann solver at a bottom step

The reference solutions of Section 6.3 follow the closed-form construction of [1], reimplemented here. They are computed after training, used for comparison only, and never enter the loss. The construction applies when, and only when, the initial conditions are two constant states separated by a single bed step at the same abscissa; the solution is then self-similar in $\xi=x/t$, and the step is the stationary wave at $\xi=0$.

### B.1 Building blocks

Away from the step the bed is constant and the system is the homogeneous shallow water system, so the two states connected by a $k$-wave lie on its classical wave curves. Writing $c(h)=\sqrt{gh}$, a state $(h,u)$ is joined to $(h_{l},u_{l})$ by a $1$-wave and to $(h_{r},u_{r})$ by a $2$-wave when, respectively,

$$u=\Psi^{1}(h;h_{l},u_{l}):=\begin{cases}u_{l}+2c(h_{l})-2c(h),&h\leq h_{l}\quad\text{(rarefaction)},\\[3.0pt] u_{l}-\sqrt{\tfrac{1}{2}g(h-h_{l})^{2}\big(\tfrac{1}{h}+\tfrac{1}{h_{l}}\big)},&h>h_{l}\quad\text{(shock)},\end{cases}$$

$$u=\Psi^{2}(h;h_{r},u_{r}):=\begin{cases}u_{r}-2c(h_{r})+2c(h),&h\leq h_{r}\quad\text{(rarefaction)},\\[3.0pt] u_{r}+\sqrt{\tfrac{1}{2}g(h-h_{r})^{2}\big(\tfrac{1}{h}+\tfrac{1}{h_{r}}\big)},&h>h_{r}\quad\text{(shock)}.\end{cases}$$

The associated speeds are, for the $1$-family, the fan $[\,u_{l}-c(h_{l}),\,u-c(h)\,]$ in the rarefaction case and the single ray $u_{l}-\sqrt{\tfrac{1}{2}g(h+h_{l})h/h_{l}}$ in the shock case, and symmetrically for the $2$-family. Two states admitting a classical solution (the case $u_{l}+2c(h_{l})\geq u_{r}-2c(h_{r})$, outside which a vacuum forms) are connected through the intermediate state $U_{m}=(h_{m},u_{m})$ obtained from the scalar equation $\Psi^{1}(h_{m};h_{l},u_{l})=\Psi^{2}(h_{m};h_{r},u_{r})$; we write $U_{m}=\mathcal{R}(U_{l},U_{r})$ for this classical Riemann solution.

Across the step the connection is not a wave curve but the stationary step transition (6)–(7). Given a trace $(h,u)$ on one side and a bed increment $\Delta z$ towards the other, the conjugate state $\mathcal{T}_{\Delta z}(h,u)=(\tilde{h},\tilde{u})$ is defined by $\tilde{u}=q/\tilde{h}$ with $q=hu$ and $\tilde{h}$ a positive root of the cubic (8) with $A=H_{\star}:=h+u^{2}/2g-\Delta z$. By Lemma 2 such a root exists if and only if $\alpha:=q^{2}/(2gH_{\star}^{3})\leq 4/27$, and the two roots are given in closed form by

$$\tilde{h}=H_{\star}\Big[\tfrac{1}{3}+\tfrac{2}{3}\cos\big(\tfrac{\vartheta}{3}-\kappa\big)\Big],\qquad\vartheta=\arccos\!\big(1-\tfrac{27}{2}\alpha\big),\qquad\kappa=\begin{cases}0,&\text{subcritical branch},\\[2.0pt] \tfrac{2\pi}{3},&\text{supercritical branch},\end{cases}$$

which coalesce at the critical depth $\tilde{h}=\tfrac{2}{3}H_{\star}=(q^{2}/g)^{1/3}$ when $\alpha=4/27$. The implementation returns the branch matching the Froude regime of the incoming state, and refuses the transition when $H_{\star}\leq 0$ or $\alpha>4/27$: the head carried by the incoming state is then insufficient to cross the step, and no solution of the assumed type exists.

### B.2 The five admissible orderings

A solution is a sequence of the $1$-wave $W^{1}$, the $2$-wave $W^{2}$ and the transition $\mathrm{SST}$, arranged in order of increasing $\xi$ with the transition fixed at $\xi=0$. Genuine nonlinearity forbids a wave of the same family on both sides of the step, except in the resonant patterns (D) and (E) below, where the second wave of that family is a transcritical rarefaction attached to the step, and the transition can be crossed only in the direction of the flow, so only five orderings are admissible. Following [1] they are, with $U_{2}$ and $U_{3}$ the traces at $\xi=0^{-}$ and $\xi=0^{+}$ and $U_{m}$ the intermediate state of a classical pair,

$$\displaystyle\text{(A)} \displaystyle U_{l}\xrightarrow{\;W^{1}\;}U_{2}\xrightarrow{\;\mathrm{SST_{sub}}\;}U_{3}\xrightarrow{\;W^{2}\;}U_{r},$$

$$\displaystyle\text{(B)} \displaystyle U_{l}\xrightarrow{\;W^{1}\;}U_{m}\xrightarrow{\;W^{2}\;}U_{2}\xrightarrow{\;\mathrm{SST_{sup}}\;}U_{3}=U_{r},$$

$$\displaystyle\text{(C)} \displaystyle U_{l}=U_{2}\xrightarrow{\;\mathrm{SST_{sup}}\;}U_{3}\xrightarrow{\;W^{1}\;}U_{m}\xrightarrow{\;W^{2}\;}U_{r},$$

$$\displaystyle\text{(D)} \displaystyle U_{l}\xrightarrow{\;W^{1}\;}U_{m}\xrightarrow{\;W^{2}\;}U_{2}\xrightarrow{\;\mathrm{SST_{crit}}\;}U_{3}\xrightarrow{\;R^{2}\;}U_{r},$$

$$\displaystyle\text{(E)} \displaystyle U_{l}\xrightarrow{\;W^{1}\;}U_{2}\xrightarrow{\;\mathrm{SST_{crit}}\;}U_{3}\xrightarrow{\;R^{1}\;}U_{m}\xrightarrow{\;W^{2}\;}U_{r}.$$

The five differ in where the transition sits relative to the two waves and in its character, and each carries its own solvability conditions.

In (A) the transition is subcritical and separates the two waves, so both $U_{2}$ and $U_{3}$ must be subcritical and the $1$-wave must lie entirely in $\xi<0$ and the $2$-wave entirely in $\xi>0$. In (B) both waves lie on the low bed to the left of a supercritical transition, which leaves the right state untouched, $U_{3}=U_{r}$; this requires $U_{r}$ itself to be supercritical and directed towards the step. Configuration (C) is its mirror image, with $U_{l}$ supercritical and $U_{2}=U_{l}$, and both waves on the far side of the step. In (D) and (E) the flow is choked: the transition is critical, $|F_{3}|=1$, and the state $U_{3}$ is joined to the far state not by a wave of arbitrary sign but by a *transcritical* rarefaction attached to the step, whose tail sits at $\xi=0$ and which accelerates the flow away from the critical point. (D) and (E) are mirror images of each other under reversal of the flow direction: in both the transcritical fan lies on the right of the step, of the $2$-family in (D) and of the $1$-family in (E).

### B.3 Reduction to a scalar equation, and selection

Each ordering reduces to one scalar unknown, so all five are solved by the same machinery.

Patterns (B), (C) and (D) are explicit up to a classical Riemann solve. In (B) the right state is known, $U_{3}=U_{r}$, so $U_{2}=\mathcal{T}_{-\Delta z}(U_{r})$ on the supercritical branch and $U_{m}=\mathcal{R}(U_{l},U_{2})$; in (C), symmetrically, $U_{2}=U_{l}$, $U_{3}=\mathcal{T}_{+\Delta z}(U_{l})$ on the supercritical branch and $U_{m}=\mathcal{R}(U_{3},U_{r})$. In (D) criticality on the right of the step fixes $U_{3}$ outright: the transcritical fan carries the $2$-invariant of $U_{r}$, so $c_{3}=\tfrac{1}{3}\big(2c(h_{r})-u_{r}\big)$, $h_{3}=c_{3}^{2}/g$ and $u_{3}=-c_{3}$, after which $U_{2}=\mathcal{T}_{-\Delta z}(U_{3})$ and $U_{m}=\mathcal{R}(U_{l},U_{2})$.

Patterns (A) and (E) require a root. In (A) the unknown is the depth $h_{2}$ at $\xi=0^{-}$, and the residual to be annihilated states that the conjugate of the $1$-wave state matches the $2$-wave curve,

$$\Phi_{\mathrm{A}}(h_{2}):=\tilde{u}\big(h_{2}\big)-\Psi^{2}\big(\tilde{h}(h_{2});h_{r},u_{r}\big)=0,\qquad(\tilde{h},\tilde{u})=\mathcal{T}_{+\Delta z}\big(h_{2},\Psi^{1}(h_{2};h_{l},u_{l})\big),$$

on the subcritical branch. In (E) the unknown is again $h_{2}$, and criticality at $\xi=0^{+}$ with $h_{3}=(q^{2}/g)^{1/3}$ turns the head condition into

$$\Phi_{\mathrm{E}}(h_{2}):=h_{2}+\frac{u_{2}^{2}}{2g}-\frac{3}{2}\Big(\frac{(h_{2}u_{2})^{2}}{g}\Big)^{1/3}-\Delta z=0,\qquad u_{2}=\Psi^{1}(h_{2};h_{l},u_{l}).$$

Both residuals are undefined wherever the conjugate state fails to exist, so they are not simply bracketed between two guesses. Instead every sign change is located: $\Phi$ is sampled on a geometric grid of $1500$ points spanning $[10^{-4},\,20\max(h_{l},h_{r},1)]$, each bracketing pair of consecutive finite values of opposite sign is refined by Brent’s method to a tolerance of $10^{-14}$, and a pair straddling the boundary of the domain of definition is first bisected to locate that boundary. Every root so obtained is a candidate.

A candidate becomes the solution only if it passes the admissibility filters of its ordering: the Froude conditions at $\xi=0^{\pm}$ ($|F_{2}|,|F_{3}|<1$ in (A); $|F|>1$ on the appropriate side in (B), (C); $|F_{3}|=1$ in (D), (E)) and the ordering of the wave speeds, which must place the $1$-wave, the transition and the $2$-wave at increasing $\xi$ without overlap. All five patterns are attempted for every initial condition. If none succeeds no reference is produced and the network is reported alone; if more than one succeeds the solver reports the ambiguity explicitly, since [1] establishes no uniqueness result. No such ambiguity arose in any of the seven configurations of Section 6.3.

The accepted solution is stored as an ordered list of self-similar segments in $\xi$ (constant states, and rarefaction fans identified by their Riemann invariant) and is evaluated at any $(x,t)$ by locating $\xi=x/t$ in that list, so the reference is available pointwise and needs no interpolation. The dry-bed limiting solutions of [1, §7] are not used; the only vacuum handled is the degenerate right state of pattern (E), which does not occur in the wet-bed suite reported here.

## Appendix C The well-balanced finite-volume reference

For the dam break over a smooth bump of Section 6.4, which has no closed-form solution, the reference is a second-order well-balanced MUSCL–HLL scheme [31, 4], described here in full because the accuracy of the comparison depends on it. It is computed after training, on the host CPU, and never enters the loss.

### C.1 Discretisation and boundary treatment

The domain $[x_{\mathrm{L}},x_{\mathrm{R}}]$ is divided into $n_{x}=4000$ uniform cells of width $\Delta x$, with centres $x_{i}=x_{\mathrm{L}}+(i+\tfrac{1}{2})\Delta x$ and cell values $(h_{i},q_{i})$ and $b_{i}=b(x_{i})$. The bed is sampled once from the same function the network is given, so the two solvers see the same bathymetry. Two layers of ghost cells implement the boundary condition, identical to the one imposed on the network: constant extrapolation of $(h,q,b)$ for the transmissive condition, and mirroring of $h$ and $b$ with sign reversal of $q$ for a reflecting wall.

### C.2 Reconstruction, flux and source

The reconstruction is performed on $(\eta,u,b)$ rather than on $(h,q)$, which is what makes the scheme well balanced: at the lake at rest $\eta$ and $u$ are constant, every limited slope vanishes, and the reconstruction is exact. With $\delta\phi_{i}=\mathrm{minmod}(\phi_{i}-\phi_{i-1},\,\phi_{i+1}-\phi_{i})$ the interface $i+\tfrac{1}{2}$ receives

$$\phi_{L}=\phi_{i}+\tfrac{1}{2}\delta\phi_{i},\qquad\phi_{R}=\phi_{i+1}-\tfrac{1}{2}\delta\phi_{i+1},\qquad\phi\in\{\eta,u,b\}.$$

Two depths are then formed on each side: the *consistent* depth on the cell’s own bed and the *reconstructed* depth of [4] on the common bed,

$$h^{c}_{L,R}=\big(\eta_{L,R}-b_{L,R}\big)_{+},\qquad b^{\star}=\max(b_{L},b_{R}),\qquad h^{\star}_{L,R}=\big(\eta_{L,R}-b^{\star}\big)_{+}.$$

The numerical flux is the HLL flux evaluated on the reconstructed states $(h^{\star}_{L},h^{\star}_{L}u_{L})$ and $(h^{\star}_{R},h^{\star}_{R}u_{R})$,

$$\mathcal{F}^{\mathrm{HLL}}=\begin{cases}\mathcal{F}_{L},&s_{L}\geq 0,\\[2.0pt] \dfrac{s_{R}\mathcal{F}_{L}-s_{L}\mathcal{F}_{R}+s_{L}s_{R}(V_{R}-V_{L})}{s_{R}-s_{L}},&s_{L}<0<s_{R},\\[6.0pt] \mathcal{F}_{R},&s_{R}\leq 0,\end{cases}$$

with Einfeldt wave speeds built from the physical and Roe-averaged states,

$$s_{L}=\min\big(u_{L}-c(h^{\star}_{L}),\,\bar{u}-\bar{c}\big),\qquad s_{R}=\max\big(u_{R}+c(h^{\star}_{R}),\,\bar{u}+\bar{c}\big),$$

$$\bar{u}=\frac{\sqrt{h^{\star}_{L}}\,u_{L}+\sqrt{h^{\star}_{R}}\,u_{R}}{\sqrt{h^{\star}_{L}}+\sqrt{h^{\star}_{R}}},\qquad\bar{c}=\sqrt{\tfrac{1}{2}g\big(h^{\star}_{L}+h^{\star}_{R}\big)},$$

replaced by the dry-front speeds $(u_{R}-2c_{R},\,u_{R}+c_{R})$ or $(u_{L}-c_{L},\,u_{L}+2c_{L})$ when one side is dry. The mass flux is common to the two cells, but the momentum flux is not: each side receives the interface value corrected by the difference between the hydrostatic pressures on its own bed and on the common bed,

$$\mathcal{F}^{q}_{L}=\mathcal{F}^{q,\mathrm{HLL}}+\tfrac{1}{2}g\big(h^{c}_{L}\big)^{2}-\tfrac{1}{2}g\big(h^{\star}_{L}\big)^{2},\qquad\mathcal{F}^{q}_{R}=\mathcal{F}^{q,\mathrm{HLL}}+\tfrac{1}{2}g\big(h^{c}_{R}\big)^{2}-\tfrac{1}{2}g\big(h^{\star}_{R}\big)^{2}.$$

This asymmetry is the whole of the well-balancing at second order in space: it is exactly the pressure difference the bed exerts between the two faces, and at the lake at rest it cancels the flux difference identically. The remaining bed-slope contribution, which arises only from the variation of $b$ inside a cell and therefore only at second order, is added as the centred source

$$S_{i}=-\,g\,\frac{h^{c}_{R,i-1/2}+h^{c}_{L,i+1/2}}{2}\;\frac{b_{L,i+1/2}-b_{R,i-1/2}}{\Delta x},$$

evaluated between the two reconstructed faces of cell $i$, so that it too vanishes when $\eta$ and $u$ are constant.

### C.3 Time integration and cost

Time stepping is the two-stage SSP Runge–Kutta scheme of Heun, with the depth clipped at zero after each stage and the step size taken as $\Delta t=\min\big(\mathrm{CFL}\,\Delta x/\max|s|,\;t_{\mathrm{out}}-t\big)$ at $\mathrm{CFL}=0.4$, where $\max|s|$ is the largest Einfeldt speed of the current sweep, so that the solution is advanced exactly onto each reporting time. A run of the smooth-bump configuration takes about $3500$ steps and a few seconds on one CPU core.
