---
url: https://arxiv.org/abs/2611.31073v1
published: 2026-11-23T17:26:36+00:00
source: arxiv
domain: math
license: CC-BY-SA-4.0
---

# A locally conservative LDG method for the evolutionary Navier-Stokes-Darcy coupled problem

Abstract: This paper proposes and investigates a local discontinuous Galerkin (LDG) method for the evolutionary Navier-Stokes-Darcy coupled problem representing the interaction between incompressible flows and porous media flows through the Beavers-Joseph-Saffman interface conditions. A fully discrete numerical scheme has been proposed and analyzed employing backward Euler temporal discretization and a locally conservative LDG scheme for the space discretization. The well-posedness of the numerical scheme has been obtained under a small data condition. Optimal a priori error estimates have been proven in the energy norm, as well as the ${\bf L}^{2}$-norm for $t>0$. Numerical experiments ensure the efficiency of the theoretical results.

Keywords: Evolutionary Navier-Stokes-Darcy coupled problem, Local discontinuous Galerkin, Locally Conservative, Backward Euler, Optimal error estimates.

## 1 Introduction

The combination of incompressible flows and porous media flows is becoming increasingly popular nowadays [6, 19] due to the abundance of applications in various fields of interest. Such complicated phenomena have numerous practical applications in areas like geosciences (modeling river and groundwater interactions, simulating the effect of flooding in dry areas), health sciences (filtration of blood via vessel walls, modeling blood flow and organs), industry (petroleum extraction, air or oil filters), bioengineering (blood oxygenators, hemodialysis devices, etc.), and so on. The coupling is an integral part of many such technical applications related to filtration. It is well known that the Navier-Stokes-Darcy (NSD) model demonstrates these coupled flows effectively. The Navier-Stokes equations (NSEs) in the fluid region are typically coupled across an interface with the Darcy equations for the filtration velocity in the porous media to provide a model that is most accessible to large-scale computations. As a consequence, however, the coupled system of equations of various orders in different regions causes mathematical complications; for example, only the classical continuity conditions no longer work in the interface. Beavers and Joseph, in [4], provided an additional interface condition describing the tangential interaction, based on their experimental study. Later on, Saffman in [30] observed that the Darcy tangential velocity is negligible in comparison to free flow slip velocity, leading to the simplified Beavers-Joseph-Saffman (BJS) interface condition. The first rigorous mathematical studies on coupling conditions at the interface can be ascribed to Jäger and Mikelić (see [24] and the references therein).

These coupled models, namely, the Stokes-Darcy and the steady NSD, have been studied extensively, more importantly, for various numerical approximations, including continuous and discontinuous Galerkin methods, see, for example, [6] and the references cited therein. In contrast, literature for the time-dependent coupled NSD problem is limited. The well-posedness of the problem has been studied in [8], whereas the global existence, uniqueness, and the large-time behaviour of the strong solution have been obtained under an additional smallness assumption on the initial data in [16]. And recently, various finite elements have been studied in search of suitable numerical schemes to handle the coupling through different interface conditions; see [28, 33] and the references therein.

We would like to emphasize that although discontinuous Galerkin (DG) methods have gained considerable prominence over the past few decades due to their novel features, like the capability to handle complicated geometry, flexibility for adaptivity, locally varying polynomial order, higher-order accuracy, and local mass conservation, etc., the DG literature for this coupled problem is limited. For time-dependent NSEs and steady Darcy equations, primal DG methods are considered in [10, 11] along with the Crank-Nicolson and backward Euler schemes for time discretization, respectively. Recently, in [9], a strongly conservative and pressure-robust hybridizable discontinuous Galerkin method for the transient NSEs coupled with the steady Darcy problem has been discussed.

The LDG methods are one of the several DG methods with a wide range of applications, having properties of local conservativity and high degree of locality. Unlike the standard DG methods, which necessitate artificial stabilization to handle second-order terms, the LDG methods inherently transform these equations into first-order systems by the introduction of auxiliary variables. This leads to stability, flexibility in designing numerical fluxes, and accurate treatment of boundary and interface conditions.

The LDG methods have been introduced by Cockburn and Shu in [15] as an extension to general convection-diffusion problems of the numerical scheme for compressible Navier-Stokes equations. These methods have then been extended to elliptic [7], Stokes [12], Oseen [13], and steady NSEs [14], and have been studied rigorously. For the time-dependent incompressible NSEs, in [32], the authors have developed a numerical scheme combining the characteristic method and the LDG method.

The LDG method for the coupled Stokes-Darcy-transport problem has been presented in [31], where stability of the scheme and a priori error estimates have been analyzed. Dawson, in [17], has studied a coupled ground water and surface water flow, where the model is approximated by the LDG method for steady ground water flow and a DG method for time dependent surface water flow, and a priori error estimates have been derived for this approach.

To the best of our knowledge, the analysis of the LDG method for the fully evolutionary NSD problem, where both problems are time dependent, remains unexplored, and our aim has been to fill this gap. At the very outset, the existence and uniqueness of the numerical scheme, along with the local conservation property, have been established. We note that the presence of the interface conditions disturbs the energy balance since the nonlinear convection of the NSEs is not completely eliminated (see (4.46)). This requires small data conditions for a priori error estimates; see [11].

Our analysis is based on discretizing the Oseen-Darcy equations, where the convective velocity is taken to be a projection of the approximate velocity following the approach of [14]. This approach leads our scheme to be locally conservative, as demonstrated in Remark 4.2. Further, we have derived optimal error estimates for the velocity, pressure, and piezometric head. This analysis relies on the treatment of the interface along with the strong nonlinearity of the NSEs. Note that the use of standard projections yields optimal error bounds in the energy norm but fails in the case of $L^{\infty}({\bf L}^{2})$-norm estimates, the reason being the appearance of the interface terms. The boundary integrals are estimated by means of trace inequalities, and the resulting negative power of $h$ is absorbed, in the DG setup, via the energy norms of broken spaces by including a jump term with negative power of $h$. However, in the case of NSD, in the definition of the energy norm (see (4.8)), the interface $\Gamma$ is not incorporated. As a result, the energy norm no longer compensates for $h^{-1/2}$ associated with the terms $\int_{\Gamma}$. This is a major bottleneck in our analysis, which also puts a restriction on analysing the nonlinear term effectively. For example, integration by parts of the nonlinear term is often performed to derive optimal error estimates, but now this would yield additional interface terms, which will only add to our difficulty. Our current work is devoted to overcoming these hurdles.

Regarding $L^{\infty}({\bf L}^{2})$ analysis, we have begun by introducing an ${\bf L}^{2}$-projection ${\bf P}_{h}$ onto a suitable LDG setup utilizing the approximation operator $\mbox{\boldmath\(\Pi\)}_{h}$ and have derived the appropriate approximation properties. Next, we have constructed the modified Oseen operators in the LDG setup and established their optimal approximation properties by means of standard duality arguments. Then, temporal discretization has been done applying the backward Euler scheme, and fully discrete optimal $L^{\infty}(\textbf{L}^{2})$ error estimates for velocity and $L^{\infty}({L}^{2})$ error estimates for piezometric head have been obtained. Also, we have provided an optimal $L^{2}(L^{2})$ and $L^{\infty}(L^{2})$-pressure error estimate. Here also, we have overcome the technical challenges (see Remark 6.3). Our analysis has been performed for the two-dimensional case, but a similar analysis will go through for the three dimensional case as well, see Remark 6.5. In fact, we would like to remark that all the estimates of our analysis are also valid for the steady NSD model, which are new results to the best of our knowledge. We end our discussion by providing numerical experiments to validate the theoretical results and the scheme’s efficiency.

Below, we present a summary of the main findings from this article.

1.  A fully discrete numerical scheme using the LDG method for a fully evolutionary NSD system has been proposed, and its existence, uniqueness, and local conservation property have been demonstrated.

2.  Modified Oseen operators have been established in an appropriate LDG setup, and their approximation properties have been explored, which plays a crucial role in tackling the interface terms while deriving the optimal error estimates in $L^{\infty}({\bf L}^{2})$-norm for velocity and in $L^{\infty}(L^{2})$-norm for piezometric head.

3.  Optimal error estimates in the energy norm, for instance, $L^{2}({\bf X}_{h})$ and $L^{\infty}({\bf X}_{h})$-norm for fully discrete LDG approximate solutions to velocity, stress tensor, piezometric head, and Darcy velocity have been derived, where ${\bf X}_{h}$-norm represents the appropriate broken energy norm.

4.  Also, optimal error bounds in $L^{\infty}({\bf L}^{2})$-norm for velocity and in $L^{\infty}(L^{2})$-norm for piezometric head, along with a pressure error bound in $L^{\infty}(L^{2})$-norm, have been obtained.

5.  Numerical simulations have been done to validate our theoretical findings and the scheme’s performance.

The framework of this paper is as follows: Section 2 describes the unsteady NSD model. Section 3 introduces the necessary functional spaces, notations, and key assumptions required for problem analysis, along with the mixed formulation. Section 4 presents the numerical scheme, its well-posedness, and discusses relevant trace inequalities. Section 5 contains standard approximation operators along with the establishment of modified Oseen operators. Section 6 mainly revolves around rigorous error estimates. Subsequently, Section 7 represents the numerical results. Finally, Section 8 summarizes the key points of the paper.

## 2 The Fully Evolutionary Navier-Stokes-Darcy Model

Consider a coupled evolutionary NSD model in a bounded connected domain $\Omega=\Omega_{f}\cup\Omega_{p}\subset\mathbb{R}^{d}$ $(d=2,3)$, where $\Omega_{f}$ and $\Omega_{p}$ represent the fluid flow region and the porous media, respectively, satisfying $\Omega_{f}\cap\Omega_{p}=\emptyset$. We further assume that each subdomain is convex. Let $\partial\Omega$, $\partial\Omega_{f}$, and $\partial\Omega_{p}$ denote the boundaries of the domain $\Omega$ and subdomains $\Omega_{f}$ and $\Omega_{p}$, respectively. The interface between the two regions is given by $\Gamma=\bar{\Omega}_{f}\cap\bar{\Omega}_{p}$. Finally, the exterior boundaries of the fluid region and porous media are given by $\Gamma_{f}=\partial\Omega_{f}\cap\partial\Omega$ and $\Gamma_{p}=\partial\Omega_{p}\cap\partial\Omega$, respectively. See Figure 1 for a schematic diagram of two-dimensional geometry.

Figure 1: Coupled domain of fluid flow and porous   media flow.

The Navier-Stokes equations, governing the fluid flow in $\Omega_{f}$, are expressed as

$$\displaystyle{\bf u}_{t}-\nabla\cdot(2\mu\textbf{D}({\bf u})-p{\bf I})+{\bf u}\cdot\nabla{\bf u} \displaystyle={\bf f}_{f}~~\mbox{in}~\Omega_{f}\times(0,T),$$

$$\displaystyle\nabla\cdot{\bf u} \displaystyle=0~~\mbox{in}~\Omega_{f}\times(0,T),$$

$$\displaystyle{\bf u}(0) \displaystyle={\bf u}_{0}~~\mbox{in}~\Omega_{f},$$

where ${\bf u}_{t}$ denotes differentiation of ${\bf u}$ in time. Here ${\bf u}=(u_{i})_{i=1}^{d}$ indicates the velocity vector, $p$ the pressure of the fluid in $\Omega_{f}$, the coefficient $\mu>0$ the kinetic viscosity, $\textbf{D}({\bf u})=(1/2)(\nabla{\bf u}+(\nabla{\bf u})^{T})$ the deformation tensor with ${\bf I}$ being the identity tensor, and $T$ is the final time with $0<T<\infty$. The forcing term ${\bf f}_{f}$ is a given function in the domain $\Omega_{f}$. Other notations have the usual meaning as expressed below:

$${\bf u}\cdot\nabla{\bf u}=\sum_{i=1}^{d}{u}_{i}\frac{\partial{\bf u}}{\partial x_{i}}\hskip 9.24994pt\text{and}\hskip 9.24994pt\nabla\cdot{\bf u}=\sum_{i=1}^{d}\frac{\partial u_{i}}{\partial x_{i}}.$$

The porous media flow in $\Omega_{p}$ is governed by non-stationary Darcy equations, which are given by

$$\omega \displaystyle=-{\bf K}\nabla\phi~~\mbox{in}~~\Omega_{p}\times(0,T),$$

$$\displaystyle S_{0}\phi_{t}+\nabla\cdot\mbox{\boldmath\(\omega\)} \displaystyle=f_{p}~~\text{in}~~\Omega_{p}\times(0,T),$$

$$\displaystyle\phi(0) \displaystyle=\phi_{0}~~\mbox{in}~~\Omega_{p},$$

where $\phi$ represents the piezometric head, $\omega$ the velocity of the porous media flow in $\Omega_{p}$, $S_{0}>0$ the specific mass storativity coefficient, and $f_{p}$ the forcing term in $\Omega_{p}$. ${\bf K}\in\mathbb{R}^{d\times d}$ is the permeability tensor, which is presumed to be symmetric positive definite, with eigenvalues uniformly bounded above and away from zero. We impose homogeneous Dirichlet boundary conditions on $\Gamma_{f}$ and $\Gamma_{p}$:

$$\displaystyle{\bf u}={\bf 0}\hskip 9.24994pt\mbox{on }\ \Gamma_{f}\times(0,T),\hskip 9.24994pt\phi=0\hskip 9.24994pt\mbox{on }\ {\Gamma_{p}}\times(0,T).$$

The two systems of equations, (2.1)-(2.3) and (2.4)-(2.6), describing the flow in each subdomain, are coupled by the following conditions across the interface $\Gamma$:

$$\displaystyle{\bf u}\cdot{\bf n}_{\Gamma}=\mbox{\boldmath\(\omega\)}\cdot{\bf n}_{\Gamma}\hskip 9.24994pt \displaystyle\mbox{on }\Gamma\times(0,T),$$

$$\displaystyle((-2\mu\textbf{D}({\bf u})+p{\bf I}){\bf n}_{\Gamma})\cdot{\bf n}_{\Gamma}=g\phi\hskip 9.24994pt \displaystyle\mbox{on }\Gamma\times(0,T),$$

$$\displaystyle{\bf u}\cdot{\mbox{\boldmath\(\tau\)}}^{j}_{\Gamma}=-2\mu G^{j}(\textbf{D}({\bf u}){\bf n}_{\Gamma})\cdot\mbox{\boldmath\(\tau\)}^{j}_{\Gamma},\hskip 9.24994pt1\leq j\leq d-1\hskip 9.24994pt \displaystyle\mbox{on }~\Gamma\times(0,T),$$

where $G^{j}=\frac{\mu\alpha}{({\bf K}\mbox{\boldmath\(\tau\)}^{j}_{\Gamma},\mbox{\boldmath\(\tau\)}^{j}_{\Gamma})^{1/2}}$, $\alpha>0$ is determined from experimental data, ${\bf n}_{\Gamma}$ is the unit outward normal vector to $\Gamma$ pointing from $\Omega_{f}$ to $\Omega_{p}$, $\{\mbox{\boldmath\(\tau\)}^{j}_{\Gamma}\}_{j=1}^{d-1}$ are linearly independent unit tangential vectors on $\Gamma$, and $g$ is the gravitational acceleration. The condition (2.8) presents the conservation of mass across the interface ${\Gamma}$. The second condition (2.9) guarantees the balance of forces across the interface, and the third one (2.10) is known as the BJS condition, which depicts that the tangential component of the velocity is proportional to the shear stress. For more details, we refer to [28].

## 3 Preliminaries

For our subsequent use, we denote the $\mathbb{R}^{d}$-valued function spaces by boldface letters such as ${\bf H}^{1}(\mathfrak{D})=(H^{1}(\mathfrak{D}))^{d}$ and ${\bf L}^{2}{(\mathfrak{D})}=(L^{2}(\mathfrak{D}))^{d}$, as well as $\mathbb{R}^{d^{2}}$-valued function spaces such as ${\underline{{\bf H}}}^{1}(\mathfrak{D})=(H^{1}(\mathfrak{D}))^{d^{2}}$ and ${\underline{{\bf L}}}^{2}(\mathfrak{D})=(L^{2}(\mathfrak{D}))^{d^{2}}$, etc. We use the space of square integrable Lebesgue measurable functions $L^{2}(\mathfrak{D})$ with inner product ${(\cdot,\cdot)}$ and classical Sobolev spaces $W^{m,r}(\mathfrak{D})$ [1], which are defined for any nonnegative integer $m$ and ${r}\geq 1$ as follows:

$$W^{m,r}(\mathfrak{D})=\{v\in L^{r}(\mathfrak{D}):\,\partial^{\mathrm{s}}v\in L^{r}(\mathfrak{D})\,\,\forall\,|\mathrm{s}|\leq m\},$$

where $\mathrm{s}$ represents a multi-index and $\partial^{\mathrm{s}}v$ indicates the partial derivatives of $v$ of order $|\mathrm{s}|$. The associated norm on $W^{m,r}(\mathfrak{D})$ is denoted by $\|\cdot\|_{m,r,\mathfrak{D}}$ and the seminorm by $|\cdot|_{m,r,\mathfrak{D}}$. For $r=2$, $W^{m,2}(\mathfrak{D})$ is a Hilbert space $H^{m}(\mathfrak{D})$, and its corresponding norm and semi-norm are denoted by $\|\cdot\|_{m,\mathfrak{D}}$ and $|\cdot|_{m,\mathfrak{D}}$, respectively. By $L^{p}(0,T;\mathcal{Y})$ we denote the space of measurable functions $v$ on $(0,T)$ with values in a Banach space $\mathcal{Y}$ satisfying

$$\int_{0}^{T}\|v(t)\|_{\mathcal{Y}}^{p}dt<\infty~\mbox{for}~1<{p}<\infty~~\mbox{and}~~\esssup_{0\leq t\leq T}\|v(t)\|_{\mathcal{Y}}<\infty\,\mbox{for}\,{p}=\infty.$$

To apply the LDG method, we consider the vectors ${\bf v},\,{\bf w}\in{\bf L}^{2}(\mathfrak{D})$, and the tensors $\,\underline{\mbox{\boldmath\(\sigma\)}},\,\underline{\mbox{\boldmath\(\tau\)}}\in\underline{{\bf L}}^{2}(\mathfrak{D})$, such that ${\bf v}=(v_{i})_{i=1}^{d},\,{\bf w}=(w_{i})_{i=1}^{d},\,\text{and}\>\underline{\mbox{\boldmath\(\sigma\)}}=[\sigma_{ij}]_{1\leq i,\,j\leq d},\,\underline{\mbox{\boldmath\(\tau\)}}=[\tau_{ij}]_{1\leq i,\,j\leq d}$. We use the standard notations $(\nabla{\bf u})_{ij}=\partial_{j}u_{i}\,\,~~\mbox{and}~~(\nabla\cdot\underline{\mbox{\boldmath\(\sigma\)}})_{i}=\sum_{j=1}^{d}\partial_{j}\sigma_{ij}.$ We also denote by ${\bf u}\otimes{\bf v}$ the matrix whose $ij^{\text{th}}$ component is $u_{i}v_{j}$ and write

$$\underline{\mbox{\boldmath\(\sigma\)}}:\underline{\mbox{\boldmath\(\tau\)}}:=\sum_{i,j=1}^{d}{\sigma}_{ij}\tau_{ij}\,\,\,\mbox{and}~~{\bf v}\cdot\underline{\mbox{\boldmath\(\sigma\)}}\cdot{\bf w}:=\sum_{i,j=1}^{d}v_{i}\sigma_{ij}w_{j}=\underline{\mbox{\boldmath\(\sigma\)}}:{\bf v}\otimes{\bf w}.$$

To formulate (2.1)-(2.3) in a mixed setup, we set $\underline{\mbox{\boldmath\(\sigma\)}}=\textbf{D}({\bf u})$. In a similar way, we will also proceed with the second and third interface conditions, given by (2.9)-(2.10). Next, we introduce the functional spaces required for the weak solution $(\underline{\mbox{\boldmath\(\sigma\)}},{\bf u},p,\mbox{\boldmath\(\omega\)},\phi)$, which are

$$\displaystyle{\bf X}=\{{\bf v}\in{{\bf H}^{1}(\Omega_{f})}:{\bf v}=0~\text{on}~{\Gamma}_{f}\}{\color[rgb]{0,0,1},}\hskip 8.19447pt\underline{{\bf Y}}=\underline{{\bf L}}^{2}(\Omega_{f}),\hskip 8.19447pt\textbf{W}={\bf L}^{2}(\Omega_{p}),\hskip 8.19447pt{\bf V}=\{{\bf v}\in{\bf X}:\nabla\cdot{\bf v}=0~\text{in}~{\Omega}_{f}\},$$

$$\displaystyle M_{p}=\{\psi\in H^{1}(\Omega_{p}):\psi=0~\text{on}~\Gamma_{p}\},\,\,M_{f}=L_{0}^{2}(\Omega_{f})=\Big\{q\in L^{2}(\Omega_{f}):\int_{\Omega_{f}}q\,d\Omega_{f}=0\Big\}.$$

Now we are ready to state the mixed variational formulation: Find $(\underline{\mbox{\boldmath\(\sigma\)}},{\bf u},p,\mbox{\boldmath\(\omega\)},\phi)\in\underline{{\bf Y}}\times{\bf X}\times M_{f}\times\textbf{W}\times M_{p}$, such that for all $(\underline{\mbox{\boldmath\(\tau\)}},{\bf v},q,{\bf w},\psi)\in\underline{{\bf Y}}\times{\bf X}\times M_{f}\times\textbf{W}\times M_{p}$ and for $t>0$,

$$\displaystyle(\underline{\mbox{\boldmath\(\sigma\)}},\underline{\mbox{\boldmath\(\tau\)}})_{\Omega_{f}} \displaystyle=(\textbf{D}({\bf u}),\underline{\mbox{\boldmath\(\tau\)}}),$$

$$\displaystyle({\bf u}_{t},{\bf v})_{\Omega_{f}}+2\mu(\underline{\mbox{\boldmath\(\sigma\)}},\textbf{D}({\bf v}))_{\Omega_{f}}+({\bf u}\cdot\nabla{\bf u},{\bf v})_{\Omega_{f}}-(p,\nabla\cdot{\bf v})_{\Omega_{f}} \displaystyle+\sum_{j=1}^{d-1}\frac{1}{G^{j}}({\bf u}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma}^{j},{\bf v}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma}^{j})_{\Gamma}+g(\phi,{\bf v}\cdot{\bf n}_{\Gamma})_{\Gamma}=({\textbf{f}}_{f},{\bf v})_{\Omega_{f}},$$

$$\displaystyle(\nabla\cdot{\bf u},q)_{\Omega_{f}} \displaystyle=0,$$

$$\displaystyle{\bf K}^{-1}(\mbox{\boldmath\(\omega\)},{{\bf w}})_{\Omega_{p}} \displaystyle=-(\nabla\phi,{{\bf w}})_{\Omega_{p}},$$

$$\displaystyle S_{0}g(\phi_{t},\psi)_{\Omega_{p}}-g(\mbox{\boldmath\(\omega\)},\nabla\psi)_{\Omega_{p}}-g({\bf u}\cdot{\bf n}_{\Gamma},\psi)_{\Gamma} \displaystyle=g(f_{p},\psi)_{\Omega_{p}},$$

$$\displaystyle({\bf u}(0),{\bf v})_{\Omega_{f}}=({\bf u}_{0},{\bf v})_{\Omega_{f}},\,\,(\phi(0),\psi)_{\Omega_{p}} \displaystyle=(\phi_{0},\psi)_{\Omega_{p}}.$$

Under the assumptions ${\bf u}_{0}\in{\bf L}^{2}(\Omega_{f}),~\phi_{0}\in L^{2}(\Omega_{p}),~\textbf{f}_{f}\in L^{2}(0,T;{\bf L}^{2}(\Omega_{f}))$, $f_{p}\in L^{2}(0,T;L^{2}(\Omega_{p}))$, ${\bf K}\in L^{\infty}(\Omega_{p})^{d^{2}}$, one can show the existence and uniqueness of the weak solution for the coupled NSD system (see [20, Theorem 2]).

Next, we recall some standard inequalities such as Korn, Poincarè, and Sobolev’s inequalities [21, pp. 2057]: there exist constants $d_{1}$, $d_{2}$, $d_{3}>0$ that depend only on $\Omega_{f}$, such that $\forall{{\bf z}}\in{\bf X}$,

$$\displaystyle|{\bf z}|_{H^{1}(\Omega_{f})}\leq d_{1}\|\textbf{D}({\bf z})\|_{L^{2}(\Omega_{f})},\>\|{\bf z}\|_{L^{p}(\Omega_{f})}\leq d_{2}|{\bf z}|_{H^{1}(\Omega_{f})},(p=2,3,4),\>\|{\bf z}\|_{L^{r}(\Gamma)}\leq d_{3}|{\bf z}|_{H^{1}(\Omega_{f})},\,(r=2,4).$$

## 4 Numerical Scheme

In order to discretize the coupled problem, we assume a regular family of triangulations $\mathcal{E}_{h}$ of $\bar{\Omega}$, consisting of triangles or tetrahedra $E$, depending on the dimension. Here, $h$ represents the maximum element diameter, and $h_{E}$ indicates the diameter of each element $E$. We restrict $\mathcal{E}_{h}$ to the subdomains $\Omega_{f}$ and $\Omega_{p}$ to obtain two regular families of triangulations $\mathcal{E}_{ih}$ for $i=f,p$, provided that the interface $\Gamma$ consists of a finite union of triangle (tetrahedra) edges. By regular, we mean that there exists a constant $\beta>0$, independent of $h$, such that

$$\frac{h_{E}}{\varrho_{E}}\leq\beta,\hskip 9.24994pt\forall E\in\mathcal{E}_{h},$$

where $\varrho_{E}$ denotes the diameter of the circle inscribed in $E$. We denote by $\Gamma_{ih}$, the set of all edges of $\mathcal{E}_{ih}$ interior to $\Omega_{i}$ for $i=f,\,p$. With each interior edge $e$, we associate a unit normal vector ${\bf n}_{e}$. For a boundary edge $e\in\Gamma_{f}\cup\Gamma_{p}$, the unit vector ${\bf n}_{e}$ coincides with the outward normal vector. For $e\in\Gamma$, we set ${\bf n}_{e}={\bf n}_{\Gamma}$ such that ${\bf n}_{e}$ is the outward normal from $\Omega_{f}$ to $\Omega_{p}$.

Now, we introduce notations related to traces. Let $E^{+}$ and $E^{-}$ be two adjacent elements of $\mathcal{E}_{ih}$. Let ${\bf x}$ be an arbitrary point of the interior edge $e=\partial E^{+}\cap\partial E^{-}\in\Gamma_{ih}$, and ${\bf n}^{+}$ and ${\bf n}^{-}$ be the corresponding outward normal vectors at that point. Let $(\underline{\mbox{\boldmath\(\sigma\)}},{\bf u},p,\mbox{\boldmath\(\omega\)},\phi)$ be a smooth function inside each element $E^{\pm}$. Also, let $(\underline{\mbox{\boldmath\(\sigma\)}}^{\pm},{\bf u}^{\pm},p^{\pm},\mbox{\boldmath\(\omega\)}^{\pm},\phi^{\pm})$ denote the traces of $(\underline{\mbox{\boldmath\(\sigma\)}},{\bf u},p,\mbox{\boldmath\(\omega\)},\phi)$ on $e$ from the interior of $E^{\pm}$. Then the averages $\{\cdot\}$ and jumps $[\cdot]$ are defined at ${\bf x}\in e$ as

$$\displaystyle\{\underline{\mbox{\boldmath\(\sigma\)}}\} \displaystyle:=\frac{1}{2}(\underline{\mbox{\boldmath\(\sigma\)}}^{+}+\underline{\mbox{\boldmath\(\sigma\)}}^{-}),\,\,\{\mbox{\boldmath\(\omega\)}\}:=\frac{1}{2}(\mbox{\boldmath\(\omega\)}^{+}+\mbox{\boldmath\(\omega\)}^{-}),\,\,\{p\}:=\frac{1}{2}(p^{+}+p^{-}),\,\,\{{\bf u}\}:=\frac{1}{2}({\bf u}^{+}+{\bf u}^{-}),\,\,\{\phi\}:=\frac{1}{2}(\phi^{+}+\phi^{-}),$$

$$\displaystyle{\boldsymbol{[}\underline{\mbox{\boldmath\(\sigma\)}}\boldsymbol{]}} \displaystyle:=\underline{\mbox{\boldmath\(\sigma\)}}^{+}\cdot{\bf n}^{+}+\underline{\mbox{\boldmath\(\sigma\)}}^{-}\cdot{\bf n}^{-},\,\,[\mbox{\boldmath\(\omega\)}]:=\mbox{\boldmath\(\omega\)}^{+}\cdot{\bf n}^{+}+\mbox{\boldmath\(\omega\)}^{-}\cdot{\bf n}^{-},\,\,\boldsymbol{[}p\boldsymbol{]}:=p^{+}{\bf n}^{+}+p^{-}{\bf n}^{-},[{\bf u}]:={\bf u}^{+}\cdot{\bf n}^{+}+{\bf u}^{-}\cdot{\bf n}^{-},\,\,\boldsymbol{[}\phi\boldsymbol{]}:=\phi^{+}{\bf n}^{+}+\phi^{-}{\bf n}^{-}.$$

For an edge $e\in\Gamma_{f}\cup\Gamma_{p}$, the averages of $\underline{\mbox{\boldmath\(\sigma\)}},\,{\bf u},\,p,\,\mbox{\boldmath\(\omega\)},\,\phi$ on $e$ coincide with the value of $\underline{\mbox{\boldmath\(\sigma\)}},\,{\bf u},\,p,\,\mbox{\boldmath\(\omega\)},\,\phi$ on $e$, and jumps are $\boldsymbol{[}p\boldsymbol{]}=p\cdot{\bf n},\,\,[{\bf u}]={\bf u}\cdot{\bf n},\,\,[\underline{\mbox{\boldmath\(\sigma\)}}]=\underline{\mbox{\boldmath\(\sigma\)}}\cdot{\bf n}$, with ${\bf n}$ denoting the outward unit normal vector on the boundary $\Gamma_{f}$ or $\Gamma_{p}$. The jumps of $\boldsymbol{[}p\boldsymbol{]}$, $[\underline{\mbox{\boldmath\(\sigma\)}}]$ are vectors, and $[{\bf u}]$ is a scalar. We now define jump of the velocity ${\bf u}$, which is a matrix, given by

$$\underline{\boldsymbol{[}{\bf u}\boldsymbol{]}}:={\bf u}^{+}\otimes{\bf n}^{+}+{\bf u}^{-}\otimes{\bf n}^{-}.$$

Also, for $e\in\Gamma_{f}$, the jump is $\underline{\boldsymbol{[}{\bf u}\boldsymbol{]}}:={\bf u}\otimes{\bf n}.$

We next introduce the following discontinuous spaces to approximate the stress tensor, NS velocity, pressure, velocity in porous media, and the piezometric head:

$$\displaystyle\underline{{\bf Y}}_{h}=\{\underline{\mbox{\boldmath\(\sigma\)}}_{h}\in\underline{{\bf L}}^{2}(\Omega_{f}):\,\underline{\mbox{\boldmath\(\sigma\)}}_{h}|_{E}\in(\mathbb{P}_{k_{1}-1}(E))^{d^{2}},\hskip 9.24994pt\forall E\in\mathcal{E}_{fh}\},$$

$$\displaystyle{\bf X}_{h}=\{{\bf v}_{h}\in{\bf L}^{2}(\Omega_{f}):\,{\bf v}_{h}|_{E}\in(\mathbb{P}_{k_{1}}(E))^{d}{,}\hskip 9.24994pt\forall E\in\mathcal{E}_{fh}\},$$

$$\displaystyle M_{fh}=\{q_{h}\in L^{2}(\Omega_{f}):\,q_{h}|_{E}{\,\in\mathbb{P}_{k_{1}-1}}(E){,}\hskip 9.24994pt\forall E\in\mathcal{E}_{fh}\},$$

$$\displaystyle M_{ph}=\{\psi_{h}\in L^{2}(\Omega_{p}):\,\psi_{h}|_{E}{\,\in\mathbb{P}_{k_{2}}}(E){,}\hskip 9.24994pt\forall E\in\mathcal{E}_{ph}\},$$

$$\displaystyle\textbf{W}_{h}=\{{\bf w}_{h}\in{\bf L}^{2}(\Omega_{p}):\,{\bf w}_{h}|_{E}\in(\mathbb{P}_{k_{2}-1}(E))^{d}{,}\hskip 9.24994pt\forall E\in\mathcal{E}_{ph}\},$$

where $\mathbb{P}_{k}(E)$ represents the polynomial spaces of degree $k$ on $E$ with two positive integers $k_{1}\geq 1$ and $k_{2}\geq 1$.

To develop an LDG scheme for the coupled NSD problem, our idea is to begin with discretization of the Oseen equations in place of the NSEs, where the nonlinear term $({\bf u}\cdot\nabla){\bf u}$ will be replaced by the linear convective term $(\boldsymbol{\mathcal{X}}\cdot\nabla){\bf u}$. The convective velocity $\boldsymbol{\mathcal{X}}$ would be a suitable projection of the approximate velocity ${\bf u}_{h}$ to the space $\textbf{J}(\mathcal{E}_{fh})$ to get back the NSE setup, where

$${J}(\mathcal{E}_{fh})=\{{\bf v}\in{\bf L}^{2}(\Omega_{f}):\nabla\cdot{\bf v}=0~~\mbox{and}~~{\bf v}|_{E}\in(H^{1}(E))^{d}\>\forall E\in\mathcal{E}_{fh}\}.$$

For time discretization, we use the backward Euler method. Let $\{t_{i}\}_{i=0}^{N}$ be a uniform partition of the time interval $[0,\,T]$ with the time step $\Delta t>0$ and $t_{N}=T$ as the final time. Therefore, $t_{i}=i\Delta t$, $0\leq i\leq N$. Further, for a given sequence $\{\nu^{i}\}_{i\geq 0}$, we define ${\partial_{t}}\nu^{i}$ as follows:

$$\partial_{t}\nu^{i}=\frac{1}{\Delta t}(\nu^{i}-\nu^{i-1}),\,\,i\geq 1.$$

We now define the elementwise formulation for the approximate solution $(\underline{\mbox{\boldmath\(\Sigma\)}}_{h}^{i},{\bf U}_{h}^{i},P_{h}^{i},{\bf Q}_{h}^{i},\Phi_{h}^{i})\in\underline{{\bf Y}}_{h}\times{\bf X}_{h}\times M_{fh}\times{\bf W}_{h}\times M_{ph}$ such that for all $E\in\mathcal{E}_{fh}$ and $E\in\mathcal{E}_{ph}$,

$$\displaystyle\int_{E}\underline{\mbox{\boldmath\(\Sigma\)}}^{i}_{h}:\underline{\mbox{\boldmath\(\tau\)}}_{h}d{\bf x}=\int_{E}{\bf U}_{h}^{i}\cdot\nabla\cdot{\underline{\mbox{\boldmath\(\tau\)}}_{h}}d{\bf x}+\int_{\partial E}\hat{{\bf U}}^{i}_{h,\sigma} \displaystyle\cdot\underline{\mbox{\boldmath\(\tau\)}}_{h}\cdot{\bf n}_{E}\,ds,$$

$$\displaystyle\int_{E}\partial_{t}{\bf U}_{h}^{i}\cdot{\bf v}_{h}\,d{\bf x}+2\mu\int_{E}\underline{\mbox{\boldmath\(\Sigma\)}}^{i}_{h}:\textbf{D}({\bf v}_{h})\,d{\bf x}-2\mu\int_{\partial E}\hat{\underline{\mbox{\boldmath\(\Sigma\)}}}^{i}_{h}:({\bf v}_{h}\otimes{\bf n}_{E})ds-\int_{E}P^{i}_{h} \displaystyle\nabla\cdot{\bf v}_{h}d{\bf x}$$

$$\displaystyle+\int_{\partial E}\hat{P}^{i}_{h}{\bf v}_{h}\cdot{\bf n}_{E}ds-\int_{E}{\bf U}^{i}_{h}\nabla\cdot({\bf v}_{h}\otimes\boldsymbol{\mathcal{X}}^{i})\,d{\bf x}+\int_{\partial E}\boldsymbol{\mathcal{X}}^{i}\cdot{\bf n}_{E}\hat{{\bf U}}^{i}_{h,\boldsymbol{\mathcal{X}}}\cdot{\bf v}_{h}\,ds \displaystyle=\int_{E}{\bf f}_{f}^{i}{\bf v}_{h}d{\bf x},$$

$$\displaystyle-\int_{E}{\bf U}^{i}_{h}\cdot\nabla q_{h}\,d{\bf x}+\int_{\partial E}\hat{{\bf U}}^{i}_{h,p}\cdot{\bf n}_{E}q_{h}\,ds \displaystyle=0,$$

$$\displaystyle{\bf K}^{-1}\int_{E}{\bf Q}^{i}_{h}\cdot{{\bf w}}_{h}\,d{\bf x}=\int_{E}\Phi^{i}_{h}\nabla\cdot{{\bf w}}_{h}\,d{\bf x}-\int_{\partial E} \displaystyle\hat{\Phi}^{i}_{h}{{\bf w}}_{h}\cdot{\bf n}_{E}\,ds,$$

$$\displaystyle gS_{0}\int_{E}\partial_{t}\Phi^{i}_{h}\cdot\psi_{h}\,d{\bf x}-g\int_{E}{\bf Q}^{i}_{h}\cdot\nabla\psi_{h}\,d{\bf x}+g\int_{\partial E}\psi_{h}\hat{{\bf Q}}^{i}_{h}\cdot{\bf n}_{E}\,ds \displaystyle=g\int_{E}f_{p}^{i}\cdot\psi_{h}\,dx,$$

for all $(\underline{\mbox{\boldmath\(\tau\)}}_{h},{\bf v}_{h},q_{h},{{\bf w}}_{h},\psi_{h})\in\underline{{\bf Y}}_{h}\times{\bf X}_{h}\times M_{fh}\times{{\bf W}}_{h}\times M_{ph}$.

Here ${\bf n}_{E}$ denotes the unit outward normal on the boundary $\partial E$ of the element $E$. Also, it is worth mentioning that $\hat{\underline{\mbox{\boldmath\(\Sigma\)}}}^{i}_{h}$, $\hat{{\bf U}}^{i}_{h,\sigma}$, $\hat{{\bf U}}^{i}_{h,\boldsymbol{\mathcal{X}}}$, $\hat{{\bf U}}^{i}_{h,p}$, $\hat{P}^{i}_{h}$, $\hat{{\bf Q}}^{i}_{h}$, and $\hat{\Phi}^{i}_{h}$ are the numerical fluxes that will be defined in the forthcoming discussion.

###### Remark 4.1.

Observe that if one chooses the test function ${\bf v}_{h}=1$ in (4.2) on $E$ belonging to $\mathcal{E}_{fh}$, excluding the elements having the edge lying on $\Gamma$ and zero otherwise, for each element we obtain

$$\displaystyle\int_{E}\partial_{t}{\bf U}_{h}^{i}\,d{\bf x}+\int_{\partial E}(-2\mu\underline{\hat{\mbox{\boldmath\(\Sigma\)}}}_{h}^{i}\cdot{\bf n}_{E}+(\boldsymbol{\mathcal{X}}^{i}\cdot{\bf n}_{E})\hat{{\bf U}}_{h,{\bf w}}^{i}+\hat{P}_{h}^{i}{\bf n}_{E})\,ds=\int_{E}\textbf{f}^{i}_{f}\,d{\bf x}.$$

In addition, if we take the test function $\psi_{h}=1$ in (4.5) on $E$ belonging to $\mathcal{E}_{ph}$, excluding the elements having the edge lying on $\Gamma$ and zero otherwise, for each element we also have

$$\displaystyle gS_{0}\int_{E}\partial_{t}\Phi_{h}^{i}\,d{\bf x}+g\int_{\partial E}\hat{{\bf Q}}_{h}^{i}\cdot{\bf n}_{E}\,ds \displaystyle=g\int_{E}f^{i}_{p}\,dx.$$

The structure of the LDG method will be completed after defining the numerical fluxes. It is worth mentioning that the fluxes have to be properly designed to ensure the stability of the method. We begin by defining the numerical fluxes $\hat{\underline{\mbox{\boldmath\(\Sigma\)}}}_{h}^{i}$, $\hat{{\bf U}}^{i}_{h,\sigma}$, $\hat{{\bf Q}}^{i}_{h}$, and $\hat{\Phi}_{h}^{i}$ associated with the Laplacian (see [7]). On a face $e$ inside the domain $\Omega_{f}$, we take

$$\displaystyle\hat{\underline{\mbox{\boldmath\(\Sigma\)}}}_{h}^{i} \displaystyle=\{\underline{\mbox{\boldmath\(\Sigma\)}}^{i}_{h}\}-C_{11}\underline{\boldsymbol{[}{\bf U}_{h}^{i}\boldsymbol{]}}-\boldsymbol{[}\underline{\mbox{\boldmath\(\Sigma\)}}_{h}^{i}\boldsymbol{]}\otimes\textbf{C}_{12},\hskip 8.19447pt\hat{{\bf U}}^{i}_{h,\sigma}=\{{\bf U}^{i}_{h}\}+\underline{\boldsymbol{[}{\bf U}^{i}_{h}\boldsymbol{]}}\cdot\textbf{C}_{12},$$

$$\displaystyle\hat{{\bf Q}}^{i}_{h} \displaystyle=\{{\bf Q}^{i}_{h}\}+C_{11}\boldsymbol{[}\Phi^{i}_{h}\boldsymbol{]}-\textbf{C}_{12}[{\bf Q}^{i}_{h}],\hskip 8.19447pt\hat{\Phi}_{h}^{i}=\{\Phi^{i}_{h}\}+\textbf{C}_{12}\cdot\boldsymbol{[}\Phi^{i}_{h}\boldsymbol{]},$$

and if e lies on $\partial\Omega_{f}$,

$$\hat{\underline{\mbox{\boldmath\(\Sigma\)}}}_{h}^{i}={\underline{\mbox{\boldmath\(\Sigma\)}}}_{h}^{i+}-C_{11}{{\bf U}}_{h}^{i+}\otimes{\bf n}^{+},\hskip 8.19447pt\hat{{\bf U}}^{i}_{h,\sigma}=\textbf{0},\hskip 8.19447pt\hat{{\bf Q}}^{i}_{h}={\bf Q}_{h}^{i+}+C_{11}\Phi_{h}^{i+}{\bf n}^{+},\hskip 8.19447pt\hat{\Phi}^{i}_{h}=0.$$

When $e$ lies on interface $\Gamma$,

$$\hat{\underline{\mbox{\boldmath\(\Sigma\)}}}_{h}^{i}={\underline{\mbox{\boldmath\(\Sigma\)}}_{h}}^{i+},\hskip 8.19447pt\hat{{\bf U}}^{i}_{h,\sigma}={\bf U}_{h}^{i+},\hskip 8.19447pt\hat{{\bf U}}^{i}_{h,\boldsymbol{\mathcal{X}}}={\bf U}_{h}^{i+},\hskip 8.19447pt\hat{{\bf Q}}_{h}^{i}={\bf Q}_{h}^{i-},\hskip 8.19447pt\hat{\Phi}_{h}^{i}=\Phi_{h}^{i-}.$$

The parameters $C_{11}>0$ and $\textbf{C}_{12}\in\mathbb{R}^{d}$ are defined for each edge $e$ and have to be chosen properly (see [7]).

The numerical fluxes associated with the incompressibility constraint are given by $\hat{{\bf U}}^{i}_{h,p}$ and $\hat{P}^{i}_{h}$ (for instance, [13]). If the face $e$ is inside $\Omega_{f}$, we take

$${{\bf U}}^{i}_{h,p}=\{{\bf U}^{i}_{h}\}+D_{11}\boldsymbol{[}P^{i}_{h}\boldsymbol{]}+\textbf{D}_{12}[{\bf U}^{i}_{h}],\,\,\,\,\hat{P^{i}_{h}}=\{P^{i}_{h}\}-\textbf{D}_{12}\cdot\boldsymbol{[}P^{i}_{h}\boldsymbol{]},$$

and if e lies on $\partial\Omega_{f}$,

$$\hat{{\bf U}}^{i}_{h,p}=\textbf{0},\,\,\hat{P}^{i}_{h}=P_{h}^{i+}.$$

When $e$ lies on the interface $\Gamma$,

$$\hat{{\bf U}}^{i}_{h,p}={\bf U}_{h}^{i+},\,\,\hat{P}^{i}_{h}=P_{h}^{i+}.$$

Here, $D_{11}$ and $\textbf{D}_{12}\in\mathbb{R}^{d}$ are the parameters depending on ${\bf x}\in e$ (see [13]). In our analysis, we consider $D_{11}=0$ (see [13, pp. 580]). For the convective numerical flux, we take the standard upwind flux [13] defined as

$$\hat{{\bf U}}^{i}_{h,\boldsymbol{\mathcal{X}}}({\bf x})={\displaystyle\lim_{\epsilon\to 0}}{\bf U}^{i}_{h}({\bf x}-\epsilon\boldsymbol{\mathcal{X}}({\bf x})).$$

This completes the definition of the LDG method for the Oseen-Darcy problem. For the sake of completeness of the definition of the LDG method for the NSD equations (2.1)-(2.10), it only remains to introduce what we refer to as the post-processing operator $\boldsymbol{\mathcal{P}}$ and to plug $\boldsymbol{\mathcal{X}}^{i}=\boldsymbol{\mathcal{P}}{\bf U}^{i}_{h}$ into the approximation (4.1)-(4.5). For a piecewise smooth velocity field ${\bf u}$, the operator $\boldsymbol{\mathcal{P}}$ (see [14]) is defined as

$$\boldsymbol{\mathcal{P}}{\bf u}|_{E}=\boldsymbol{\mathcal{P}}_{E}({\bf u}|_{E},\hat{{\bf u}}_{p}),\,\,\forall E\in\mathcal{E}_{fh},$$

where $\hat{{\bf u}}_{p}$ is the flux related to the incompressibility constraint. For further details, one can refer to [14, Section 3.3].

In preparation for the forthcoming analysis, we define the following bilinear forms: $a_{NS}:\underline{{\bf Y}}_{h}\times\underline{{\bf Y}}_{h}\rightarrow\mathbb{R}$, $b_{NS}:\textbf{X}_{h}\times\underline{{\bf Y}}_{h}\rightarrow\mathbb{R}$, $c_{NS}:\textbf{X}_{h}\times\textbf{X}_{h}\rightarrow\mathbb{R}$, $d_{NS}:\textbf{X}_{h}\times\textbf{X}_{h}\rightarrow\mathbb{R}$, $a_{D}:\textbf{W}_{h}\times\textbf{W}_{h}\rightarrow\mathbb{R}$, $b_{D}:{M_{ph}}\times\textbf{W}_{h}\rightarrow\mathbb{R}$ and $c_{D}:{M_{ph}}\times{M_{ph}}\rightarrow\mathbb{R}$, such that

$$\displaystyle a_{NS}(\underline{\mbox{\boldmath\(\sigma\)}}_{h},\underline{\mbox{\boldmath\(\tau\)}}_{h}) \displaystyle=\int_{\Omega_{f}}\underline{\mbox{\boldmath\(\sigma\)}}_{h}:\underline{\mbox{\boldmath\(\tau\)}}_{h}d{\bf x},$$

$$\displaystyle b_{NS}({\bf u}_{h},\underline{\mbox{\boldmath\(\tau\)}}_{h}) \displaystyle=2\mu\sum_{E\in\mathcal{E}_{fh}}\int_{E}{\bf u}_{h}\cdot\nabla\cdot\underline{\mbox{\boldmath\(\tau\)}}_{h}d{\bf x}-2\mu\sum_{e\in\Gamma_{fh}}\int_{e}(\{{\bf u}_{h}\}+\underline{\boldsymbol{[}{\bf u}_{h}\boldsymbol{]}}\cdot\textbf{C}_{12})\cdot\boldsymbol{[}\underline{\mbox{\boldmath\(\tau\)}}_{h}\boldsymbol{]}\,ds-2\mu\int_{\Gamma}{\bf u}_{h}\cdot\underline{\mbox{\boldmath\(\tau\)}}_{h}\cdot{\bf n}\,ds,$$

$$\displaystyle c_{NS}({\bf u}_{h},{\bf v}_{h}) \displaystyle=2\mu\sum_{e\in\Gamma_{fh}}\int_{e}\frac{C_{11}}{|e|}\underline{\boldsymbol{[}{\bf u}_{h}\boldsymbol{]}}:\underline{\boldsymbol{[}{\bf v}_{h}\boldsymbol{]}}\,ds+2\mu\sum_{e\in\Gamma_{f}}\int_{e}\frac{C_{11}}{|e|}({\bf u}_{h}\otimes{\bf n}):({\bf v}_{h}\otimes{\bf n})\,ds,$$

$$\displaystyle d_{NS}(p_{h},{\bf v}_{h}) \displaystyle=-\sum_{E\in\mathcal{E}_{fh}}\int_{E}p_{h}\nabla\cdot{\bf v}_{h}\,d{\bf x}+\sum_{e\in\Gamma_{fh}}\int_{e}(\{p_{h}\}-\textbf{D}_{12}\cdot\boldsymbol{[}p_{h}\boldsymbol{]})[{\bf v}_{h}]\,d{\bf x}+\int_{\Gamma_{f}}p_{h}{\bf v}_{h}\cdot{\bf n}\,ds,$$

$$\displaystyle a_{D}(\mbox{\boldmath\(\omega\)}_{h},{\bf w}_{h}) \displaystyle={\bf K}^{-1}\int_{\Omega_{p}}\mbox{\boldmath\(\omega\)}_{h}\cdot{\bf w}_{h}d{\bf x},$$

$$\displaystyle b_{D}(\phi_{h},{\bf w}_{h}) \displaystyle=g\sum_{E\in\mathcal{E}_{ph}}\int_{E}\phi_{h}\nabla\cdot{\bf w}_{h}\,d{\bf x}-g\sum_{e\in\Gamma_{fh}}\int_{e}(\{\phi_{h}\}+\textbf{C}_{12}\cdot\boldsymbol{[}\phi_{h}\boldsymbol{]})[{\bf w}_{h}]\,d{\bf x}-g\int_{\Gamma}\phi_{h}{\bf w}_{h}\cdot{\bf n}\,ds,$$

$$\displaystyle c_{D}(\phi_{h},\psi_{h}) \displaystyle=g\sum_{e\in\Gamma_{fh}}\int_{e}\frac{C_{11}}{|e|}\boldsymbol{[}\phi_{h}\boldsymbol{]}\cdot\boldsymbol{[}\psi_{h}\boldsymbol{]}\,ds+g\sum_{e\in\Gamma_{p}}\int_{e}\frac{C_{11}}{|e|}\phi_{h}\psi_{h}\,ds.$$

Also, using integration by parts, the forms $b_{NS}$ and $b_{D}$ can be written as

$$\displaystyle b_{NS}({\bf u}_{h},\underline{\mbox{\boldmath\(\tau\)}}_{h}) \displaystyle=-2\mu\sum_{E\in\mathcal{E}_{fh}}\int_{E}\textbf{D}({\bf u}_{h}):\underline{\mbox{\boldmath\(\tau\)}}_{h}{d{\bf x}}+2\mu\int_{\Gamma_{h}}(\{{\underline{\mbox{\boldmath\(\tau\)}}_{h}}\}-\boldsymbol{[}\underline{\mbox{\boldmath\(\tau\)}}_{h}\boldsymbol{]}{\otimes}\textbf{C}_{12}):\underline{\boldsymbol{[}{{\bf u}_{h}}\boldsymbol{]}}\,ds+2\mu\int_{\Gamma_{f}}\underline{\mbox{\boldmath\(\tau\)}}_{h}:({\bf u}_{h}\otimes{\bf n})\,ds,$$

$$\displaystyle b_{D}(\phi_{h},{\bf w}_{h}) \displaystyle=-g\sum_{E\in\mathcal{E}_{ph}}\int_{E}{\bf w}_{h}\cdot\nabla\phi_{h}\,{d{\bf x}}+g\int_{\Gamma_{h}}(\{{\bf w}_{h}\}-\textbf{C}_{12}\cdot[{\bf w}_{h}])\cdot\boldsymbol{[}\phi_{h}\boldsymbol{]}\,ds+g\int_{\Gamma_{p}}\phi_{h}{\bf w}_{h}\cdot{\bf n}\,ds.$$

Next, we define the seminorm ([12, pp. 328]) and energy norm in discrete spaces $\underline{{\bf Y}}_{h}$, ${\bf X}_{h}$, ${\bf W}_{h}$, and ${M_{ph}}$ as follows:

$$\displaystyle|(\underline{\mbox{\boldmath\(\sigma\)}}_{h},{\bf v}_{h})|^{2}_{\mathcal{A}}=a_{NS}(\underline{\mbox{\boldmath\(\sigma\)}}_{h}\>\underline{\mbox{\boldmath\(\sigma\)}}_{h})+c_{NS}({\bf v}_{h},{\bf v}_{h}){,}\,\,\,\,\forall\underline{\mbox{\boldmath\(\sigma\)}}_{h}\in\underline{{\bf Y}}_{h},\,\forall{\bf v}_{h}\in{\bf X}_{h},$$

$$\displaystyle|(\mbox{\boldmath\(\omega\)}_{h},\psi_{h})|^{2}_{\mathcal{B}}=a_{D}(\mbox{\boldmath\(\omega\)}_{h},\mbox{\boldmath\(\omega\)}_{h})+c_{D}(\psi_{h},\psi_{h}){,}\,\,\,\,\forall\mbox{\boldmath\(\omega\)}_{h}\in{{\bf W}_{h}},\forall\psi_{h}\in M_{ph},$$

$$\displaystyle\|{\bf v}_{h}\|^{2}_{{\bf X}_{h}}=\bigg(2\sum_{E\in\mathcal{E}_{fh}}\|\textbf{D}({\bf v}_{h})\|^{2}_{L^{2}(E)}+c_{NS}({\bf v}_{h},{\bf v}_{h})\bigg)^{1/2},\,\forall{\bf v}_{h}\in{\bf X}_{h},$$

$$\displaystyle\|\psi_{h}\|^{2}_{M_{ph}}=\bigg(\sum_{E\in\mathcal{E}_{ph}}\|{\bf K}^{1/2}\nabla\psi_{h}\|^{2}_{L^{2}(E)}+c_{D}({\bf v}_{h},{\bf v}_{h})\bigg)^{1/2}{,}\,\forall\psi_{h}\in{M_{ph}}.$$

For $M_{fh}$, we take the $L^{2}$-induced norm. In order to define the DG discretization of the trilinear term, we write the form $O_{NS}(\cdot,\cdot,\cdot)$ (see [14]) as

$$\displaystyle O_{NS}(\boldsymbol{\mathcal{X}},{\bf u}_{h},{\bf v}_{h})=-\sum_{E\in\mathcal{E}_{fh}}\int_{E}{\bf u}_{h}\cdot\nabla\cdot({\bf v}_{h}\otimes\boldsymbol{\mathcal{X}}){d{\bf x}}+\sum_{E\in\mathcal{E}_{fh}}\int_{\partial E\setminus\Gamma_{f}^{-}}\boldsymbol{\mathcal{X}}\cdot{\bf n}_{E}\,\hat{{\bf u}}_{h,\boldsymbol{\mathcal{X}}}\cdot{\bf v}_{h}\,ds.$$

where

$$\Gamma_{f}^{-}=\{{\bf x}\in\Gamma_{f}:\boldsymbol{\mathcal{X}}({\bf x})\cdot{\bf n}({\bf x})<\textbf{0}\},$$

represents the inflow part of $\Gamma_{f}$. Now, we present the fully discrete LDG formulation: For $1\leq i\leq N$, given functions $\underline{\mbox{\boldmath\(\Sigma\)}}_{h}^{0}$, ${\bf U}_{h}^{0}$, ${\bf Q}_{h}^{0}$, and $\Phi_{h}^{0}$, find $({\underline{\mbox{\boldmath\(\Sigma\)}}_{h}^{i}},{\bf U}_{h}^{i},P_{h}^{i},{\bf Q}_{h}^{i},\Phi_{h}^{i})\in\underline{{\bf Y}}_{h}\times{\bf X}_{h}\times M_{fh}\times{{\bf W}}_{h}\times M_{ph}$, such that, for all $(\underline{\mbox{\boldmath\(\tau\)}}_{h},{\bf v}_{h},q_{h},{\bf w}_{h},\psi_{h})\in\underline{{\bf Y}}_{h}\times{\bf X}_{h}\times M_{fh}\times{{\bf W}}_{h}\times M_{ph}$,

$$\displaystyle a_{NS}({\underline{\mbox{\boldmath\(\Sigma\)}}_{h}^{i}},{\underline{\mbox{\boldmath\(\tau\)}}_{h}})+b_{NS}({\bf U}_{h}^{i},{\underline{\mbox{\boldmath\(\tau\)}}_{h}}) \displaystyle=0,$$

$$\displaystyle(\partial_{t}{\bf U}_{h}^{i},{\bf v}_{h})-b_{NS}({\bf v}_{h},{\underline{\mbox{\boldmath\(\Sigma\)}}_{h}^{i}})+c_{NS}({\bf U}_{h}^{i},{\bf v}_{h})+d_{NS}( \displaystyle{\bf v}_{h},P_{h}^{i})$$

$$\displaystyle+O_{NS}(\mathfrak{P}_{h}{\bf U}^{i-1}_{h},{\bf U}_{h}^{i},{\bf v}_{h})+\sum_{j=1}^{d-1}\frac{1}{G^{j}}({\bf U}_{h}^{i}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma},{\bf v}_{h}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma})_{{\Gamma}}+g(\Phi_{h}^{i},{\bf v}_{h}\cdot{{\bf n}_{\Gamma}})_{{\Gamma}} \displaystyle=(\textbf{f}_{f}^{i},{\bf v}_{h})_{{\Omega}_{f}},$$

$$\displaystyle d_{NS}({\bf U}_{h}^{i},q_{h}) \displaystyle=0,$$

$$\displaystyle a_{D}({\bf Q}_{h}^{i},{\bf w}_{h})-b_{D}(\Phi_{h}^{i},{\bf w}_{h}) \displaystyle=0,$$

$$\displaystyle gS_{0}(\partial_{t}\Phi_{h}^{i},\psi_{h})+b_{D}(\psi_{h},{\bf Q}_{h}^{i})+c_{D}(\Phi_{h}^{i},\psi_{h})-g({\bf U}_{h}^{i}\cdot{\bf n}_{\Gamma},\psi_{h})_{{\Gamma}} \displaystyle=g(f_{p}^{i},\psi_{h})_{{\Omega}_{p}}.$$

Note that ${\bf U}_{h}^{0}$ and $\Phi_{h}^{0}$ are suitable approximations of ${\bf u}_{0}$ and $\phi_{0}$, respectively.

###### Remark 4.2.

Applying Remark 4.1, we observe that the scheme (4.11)-(4.15) is locally conservative.

The next lemma gives the consistency of the scheme (4.11)-(4.15).

###### Lemma 4.1.

Let $(\underline{\mbox{\boldmath\(\sigma\)}},{\bf u},p,\mbox{\boldmath\(\omega\)},\phi)$ be a solution to (2.1)-(2.10). Then $(\underline{\mbox{\boldmath\(\sigma\)}},{\bf u},p,\mbox{\boldmath\(\omega\)},\phi)$ satisfies (4.11)-(4.15).

Utilizing the idea that the numerical fluxes are consistent (see [12, pp. 325]), i.e.

$$\hat{\underline{\mbox{\boldmath\(\Sigma\)}}}^{i}_{h}=\mbox{\boldmath\(\sigma\)},\,\,\hat{{\bf U}}^{i}_{h,\sigma}={\bf u},\,\,\hat{{\bf U}}^{i}_{h,\boldsymbol{\mathcal{X}}}={\bf u},\,\,\hat{{\bf U}}^{i}_{h,p}={\bf u},\,\,\hat{P}^{i}_{h}=p,\,\,\hat{{\bf Q}}^{i}_{h}=\mbox{\boldmath\(\omega\)},\,\,\hat{\Phi}^{i}_{h}=\phi,$$

and following similar footsteps as in [2, Section 3.3], we can prove the above lemma.

We also define the discrete divergence-free space, which is analogous to ${\bf V}$, as follows:

$${\bf Z}_{h}=\{{\bf v}_{h}\in{\bf X}_{h}:\forall{q_{h}}\in M_{fh},\,d_{NS}({q_{h}},{\bf v}_{h})=0\}.$$

Considering the problem (4.11)-(4.15) in $\textbf{Z}_{h}$, we obtain the equivalent LDG formulation for the system as follows: For all $(\underline{\mbox{\boldmath\(\tau\)}}_{h},{\bf v}_{h},{\bf w}_{h},\psi_{h})\in\underline{{\bf Y}}_{h}\times{\bf Z}_{h}\times{{\bf W}}_{h}\times M_{ph}$, find $({\underline{\mbox{\boldmath\(\Sigma\)}}_{h}^{i}},{\bf U}_{h}^{i},{\bf Q}_{h}^{i},\Phi_{h}^{i})_{i\geq 1}\in\underline{{\bf Y}}_{h}\times{\bf Z}_{h}\times{{\bf W}}_{h}\times M_{ph}$, such that

$$\displaystyle a_{NS}({\underline{\mbox{\boldmath\(\Sigma\)}}_{h}^{i}},{\underline{\mbox{\boldmath\(\tau\)}}_{h}})+b_{NS}({\bf U}_{h}^{i},{\underline{\mbox{\boldmath\(\tau\)}}_{h}}) \displaystyle=0,$$

$$\displaystyle(\partial_{t}{\bf U}_{h}^{i},{\bf v}_{h})-b_{NS}({\bf v}_{h},{\underline{\mbox{\boldmath\(\Sigma\)}}_{h}^{i}})+c_{NS}({\bf U}_{h}^{i},{\bf v}_{h})+O_{NS}(\boldsymbol{\mathcal{P}}{\bf U}_{h}^{i-1},{\bf U}_{h}^{i}, \displaystyle{\bf v}_{h})+\sum_{j=1}^{d-1}\frac{1}{G^{j}}({\bf U}_{h}^{i}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma}^{j},{\bf v}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma}^{j})_{{\Gamma}}$$

$$\displaystyle+g(\Phi_{h}^{i},{\bf v}_{h}\cdot{{\bf n}_{\Gamma}})_{{\Gamma}} \displaystyle=(\textbf{f}_{f}^{i},{\bf v}_{h})_{{\Omega}_{f}},$$

$$\displaystyle a_{D}({\bf Q}_{h}^{i},{\bf w}_{h})-b_{D}(\Phi_{h}^{i},{\bf w}_{h}) \displaystyle=0,$$

$$\displaystyle gS_{0}(\partial_{t}\Phi_{h},\psi_{h})+b_{D}(\psi_{h},{\bf Q}_{h}^{i})+c_{D}(\Phi_{h}^{i},\psi_{h})-g({\bf U}_{h}^{i}\cdot{\bf n}_{\Gamma},\psi_{h})_{{\Gamma}} \displaystyle=g(f_{p}^{i},\psi_{h})_{{\Omega}_{p}},$$

$\forall(\underline{\mbox{\boldmath\(\tau\)}}_{h},{\bf v}_{h},q_{h},{\bf w}_{h},\psi_{h})\in\underline{{\bf Y}}_{h}\times{\bf Z}_{h}\times M_{fh}\times{{\bf W}}_{h}\times M_{ph}$.

We now recall some approximation properties for the discrete spaces ${\bf X}_{h}$, $M_{fh}$, and $M_{ph}$. We also note that henceforth the constant $C>0$ that appears in the subsequent analysis is independent of $h$ and $E$.

###### Lemma 4.2.

[11, Lemma 6.1] There exists an approximation operator ${\Pi}_{h}\in\mathcal{L}({\bf X},{\bf X}_{h})$ satisfying

$$\displaystyle d_{NS}({\Pi}_{h}({\bf v})-{\bf v},\,q_{h})=0\hskip 9.24994pt\forall{\bf v}\in{\bf X},\,\,\forall q\in M_{fh},$$

and for all $E$ in ${\mathcal{E}}_{fh}$, for all ${\bf v}$ in ${\bf X}\cap W^{s,r}(E)^{d},\hskip 9.24994pt1\leq r\leq\infty,\,\,1\leq s\leq k_{1}+1$,

$$\displaystyle\|{\bf v}-\Pi_{h}({\bf v})\|_{L^{r}(E)}+h_{E}\|\nabla({\bf v}-\Pi_{h}({\bf v}))\|_{L^{r}(E)} \displaystyle\leq Ch_{E}^{s}|{\bf v}|_{W^{s,r}(\Delta_{E})},$$

where $\Delta_{E}\subset\Omega_{f}$ is a macro-element used in the construction of $\Pi_{h}({\bf v})$ in $E$. Also, for all $s,1\leq s\leq k_{1}+1$, $\Pi_{h}$ satisfies the following bound:

$$\displaystyle\|{\bf v}-\Pi_{h}({\bf v})\|_{L^{2}(\Omega_{f})}+h\|{\bf v}-\Pi_{h}({\bf v})\|_{{\bf X}_{h}} \displaystyle\leq Ch^{s}|{\bf v}|_{s,\Omega_{f}}.$$

Moreover, there exists a local projection operator $r_{h}:L_{0}^{2}(\Omega_{f})\rightarrow M_{fh}$ (see [23, (3.10)-(3.11)]), defined for any $E\in\mathcal{E}_{fh}$ and $z_{h}\in\mathbb{P}_{r-1}(E)$,

$$\displaystyle\int_{E}z_{h}{(y-r_{h}y)}\,dx=0,\hskip 9.24994pt\forall y\in L_{0}^{2}{(\Omega_{f})}.$$

Additionally, $r_{h}$ satisfies

$$\displaystyle\|y-r_{h}(y)\|_{L^{2}(E)}\leq Ch^{s}_{E}|y|_{s,E},\hskip 9.24994pt\forall s\in[0,r],\,\,\forall y\in H^{s}(\Omega_{f})\cap L_{0}^{2}(\Omega_{f}).$$

To interpolate the piezometric head for the Darcy region, we use the Lagrange interpolant ${P_{h}^{\phi}}$ in $\mathbb{P}_{k_{2}+1}$ (see [11, pp. 38]) satisfying the following approximation errors for all $r$, $1\leq r\leq\infty$

$$\displaystyle E\in\mathcal{E}_{ph},\,\forall\,s\in[2,k_{2}+1],\,l=0,\,1,\,\forall\,\psi\in W^{s,r}(E),\,|\psi-P_{h}^{\phi}\psi|_{W^{l,r}(E)}\leq Ch^{s-l}|\psi|_{W^{s,r}(E)}.$$

Now, we recall the $L^{\mathfrak{p}}$-estimate for functions in the broken-$H^{1}$ space ${\bf X}_{1}$ $=\{{\bf v}\in{\bf L}^{2}(\Omega_{f}):\,{\bf v}|_{E}\in{\bf H}^{1}(E),\forall E\in\mathcal{E}_{fh}\}$ [23, Lemma 6.2]: for each $\mathfrak{p}\in[2,\infty)$,

$$\displaystyle\|\mbox{\boldmath\(\nu\)}\|_{L^{\mathfrak{p}}(\Omega_{i})}\leq C_{\mathfrak{p}}\|\mbox{\boldmath\(\nu\)}\|_{{\bf X}_{h}},$$

presuming that $C_{\mathfrak{p}}$ is a positive constant. In the case of $3D$, the result is valid for $2\leq\mathfrak{p}\leq 6$. Next comes the standard trace inequalities.

###### Lemma 4.3.

[29, pp. $23$, $(2.1)$-$(2.2)$], [25, pp. $118$, $(7.7)$] For each $E\in\mathcal{E}_{fh}$, the following inequalities hold:

$$\displaystyle\|\nabla^{i}{\bf v}\|_{0,e}\leq C(h_{E}^{-1/2}\|\nabla^{i}{\bf v}\|_{0,E}+h_{E}^{1/2}\|\nabla^{i+1}{\bf v}\|_{0,E})\hskip 9.24994pt\forall e\in\partial E,\,\,\forall{\bf v}\in{\bf H}^{i+1}(E),\,i=0,1,$$

$$\displaystyle\|{\bf v}\|_{L^{4}(e)}\leq C(h_{E}^{-1/4}\|{\bf v}\|_{0,E}+h_{E}^{(3-d)/4}\|\nabla{\bf v}\|_{0,E})\hskip 9.24994pt\forall e\in\partial E,\,\,{\bf v}\in{\bf H}^{1}(E).$$

Similar to the trace inequalities defined in (4.24)-(4.25), we have the following trace and inverse inequalities for discrete spaces as well.

###### Lemma 4.4.

[29, pp. 23, $(2.3)$-$(2.5)$],[18, Section 1.4.3] For each $E\in\mathcal{E}_{fh}$ and $1\leq p\leq\infty$, the following inequalities hold:

$$\displaystyle{\|\nabla^{i}{\bf v}_{h}\|_{0,e}}{\leq Ch_{E}^{-1/2}\|\nabla^{i}{\bf v}_{h}\|_{0,E}}\hskip 9.24994pt{\forall e\in\partial E,}\,\,{\forall{\bf v}_{h}\in{\bf X}_{h},\,i=0,1,}$$

$$\displaystyle\|{\underline{\mbox{\boldmath\(\sigma\)}}_{h}}\|_{0,e}\leq Ch_{E}^{-1/2}\|{\underline{\mbox{\boldmath\(\sigma\)}}_{h}}\|_{0,E}\hskip 9.24994pt\forall e\in\partial E,\,\,\forall\underline{\mbox{\boldmath\(\sigma\)}}_{h}\in\underline{{\bf Y}}_{h},$$

$$\displaystyle\|{\bf v}_{h}\|_{L^{p}(e)}\leq C{h_{E}}^{-1/p}\|{\bf v}_{h}\|_{L^{p}(E)}\,\,\forall e\in\partial E,\,\,\forall p\geq 1,$$

$$\displaystyle\|\nabla{\bf v}_{h}\|_{0,E}\leq Ch_{E}^{-1}\|{\bf v}_{h}\|_{0,E}\hskip 9.24994pt\forall{\bf v}_{h}\in{\bf X}_{h},$$

$$\displaystyle\|{\bf v}_{h}\|_{L^{p}(E)}\leq Ch_{E}^{d(1/p-1/2)}\|{\bf v}_{h}\|_{0,E}\hskip 9.24994pt\forall{\bf v}_{h}\in{\bf X}_{h}.$$

The above-mentioned inequalities also hold similarly for the discrete spaces ${\bf W}_{h}$ and $M_{ph}$. The following estimates yield the usual Sobolev embeddings and trace inequalities to the discrete spaces (see [11, (34)-(38)]):

$$\displaystyle\text{For}\,\,2\leq r\leq 6,\,\,\|{\bf v}_{h}\|_{L^{r}(\Omega_{f})}\leq C\|{\bf v}_{h}\|_{{\bf X}_{h}},\hskip 9.24994pt\|\psi_{h}\|_{L^{r}(\Omega_{p})}\leq C\|\psi_{h}\|_{M_{ph}},~\forall{\bf v}_{h}\in{\bf X}_{h},\,\psi_{h}\in M_{ph}.$$

$$\displaystyle\text{For}\,\,2\leq r\leq 4,\,\,\|{\bf v}_{h}\|_{L^{r}(\Gamma)}\leq C\|{\bf v}_{h}\|_{{\bf X}_{h}},\,\,\,\hskip 9.24994pt\|\psi_{h}\|_{L^{r}({\Gamma})}\leq C\|\psi_{h}\|_{M_{ph}},~\forall{\bf v}_{h}\in{\bf X}_{h},\,\psi_{h}\in M_{ph}.$$

For $r=2$, the constants of (4.31) will be represented by $C_{2}$ and $C_{1}$, respectively. Also, utilizing (4.32), the following term can be bounded:

$$\displaystyle\frac{1}{2}({\bf v}_{h}\cdot{\bf n}_{\gamma},{\bf w}_{h}\cdot{\bf w}_{h})_{\Gamma}\leq C_{0}\|{\bf v}_{h}\|_{{\bf X}_{h}}\|{\bf w}_{h}\|^{2}_{{\bf X}_{h}}\hskip 9.24994pt\forall{\bf w}_{h},{\bf v}_{h}\in{{\bf X}}_{h}.$$

There is another crucial inequality, which is very helpful to handle the interface terms.

###### Lemma 4.5.

[11, Theorem 5.2]) $\forall\psi_{h}\in M_{ph},{\bf u}_{h}\in{\bf Z}_{h}$, the following estimate holds:

$$\displaystyle|(\psi_{h},\,{\bf u}_{h}\cdot{\bf n}_{\gamma})_{\Gamma}|\leq C\|\psi_{h}\|_{M_{ph}}\|{\bf u}_{h}\|_{L^{2}(\Omega_{f})}.$$

The next lemma demonstrates the boundedness property of the bilinear forms $a_{NS}(\cdot,\cdot)+c_{NS}(\cdot,\cdot)$ and $a_{D}(\cdot,\cdot)+c_{D}(\cdot,\cdot)$.

###### Lemma 4.6.

$\forall\underline{\mbox{\boldmath\(\sigma\)}}_{h},\,\underline{\mbox{\boldmath\(\tau\)}}_{h}\in\underline{{\bf Y}}_{h}$, ${\bf v}_{h},\,{\bf z}_{h}\in{\bf X}_{h}$, $\mbox{\boldmath\(\omega\)}_{h},\,{\bf w}_{h}\in{\bf W}_{h}$, and $\psi_{h},\,\theta_{h}\in M_{ph}$, the following inequalities hold:

$$\displaystyle|a_{NS}(\underline{\mbox{\boldmath\(\sigma\)}}_{h},\underline{\mbox{\boldmath\(\tau\)}}_{h})+c_{NS}({\bf v}_{h},{\bf z}_{h})|\leq C|(\underline{\mbox{\boldmath\(\sigma\)}}_{h},{\bf v}_{h})|_{\mathcal{A}}|(\underline{\mbox{\boldmath\(\tau\)}}_{h},{\bf z}_{h})|_{\mathcal{A}},\,\,|a_{D}(\mbox{\boldmath\(\omega\)}_{h},{\bf w}_{h})+c_{D}(\psi_{h},\theta_{h})|\leq C|(\mbox{\boldmath\(\omega\)}_{h},\psi_{h})|_{\mathcal{B}}|({\bf w}_{h},\theta_{h})|_{\mathcal{B}}.$$

Applying Cauchy-Schwarz’s and Young’s inequalities, the estimates can be proved easily.

Also, we have the following inf-sup condition for the space $({\bf X}_{h},M_{fh})$, which will be required for obtaining the pressure estimates.

###### Lemma 4.7.

[14, Proposition 4.4] There exists a constant $\beta^{*}>0$, independent of $h$, such that

$$\displaystyle\inf_{q_{h}\in M_{fh}}\sup_{{\bf v}_{h}\in{{\bf X}}_{h}}\frac{b_{NS}({\bf v}_{h},q_{h})}{\|{\bf v}_{h}\|_{{{\bf X}}_{h}}\|q_{h}\|_{M_{fh}}}\geq\beta^{*}.$$

A careful inspection reveals that the above inf-sup condition is also satisfied for the smaller space $\overline{{\bf X}}_{h}$ (see [14, pp. 1078] ) defined as

$$\overline{{\bf X}}_{h}=\{{\bf v}\in{\bf X}_{h}:\nabla\cdot{\bf v}\in{\bf L}^{2}(\Omega_{f})\}.$$

Furthermore, we have the $L^{4}$-norm estimate for the elements of ${\bf X}_{h}$.

###### Lemma 4.8.

[22, Lemma 3.8] When $\Omega\subset\mathbb{R}^{2}$ is convex, the following estimate holds true:

$$\displaystyle\|{\bf v}_{h}\|_{L^{4}(\Omega)}\leq C\|{\bf v}_{h}\|^{1/2}_{L^{2}(\Omega)}\|{\bf v}_{h}\|^{1/2}_{{\bf X}_{h}}\hskip 9.24994pt\forall{\bf v}_{h}\in{\bf X}_{h}.$$

Next, we observe that the linear operator $\boldsymbol{\mathcal{P}}$ is bounded from ${\bf X}_{h}$ to $\overline{{\bf X}}_{h}$ with respect to the norm $\|\cdot\|_{{\bf X}_{h}}$.

###### Lemma 4.9.

[14, Proposition 4.6] Let ${\bf v}_{h}\in{\bf X}_{h}$. Then, we have

$$\displaystyle\|\boldsymbol{\mathcal{P}}{\bf v}_{h}\|_{{\bf X}_{h}}\leq C_{a}\|{\bf v}_{h}\|_{{\bf X}_{h}},$$

with a constant $C_{a}>0$ that is independent of $h$.

Since $\boldsymbol{\mathcal{P}}$ produces functions in $\overline{{\bf X}}_{h}$, we have $\boldsymbol{\mathcal{P}}\bar{{\bf v}}=\bar{{\bf v}}$ and satisfy the following bound (see [14, pp. 1091]):

$$\displaystyle\inf_{\bar{{\bf v}}\in\overline{{\bf X}}_{h}}\|{\bf u}-\bar{{\bf v}}\|_{{\bf X}_{h}}\leq Ch^{k_{1}}\|{\bf u}\|_{k_{1}+1,\Omega_{f}}.$$

We now provide a relation between the $|\cdot|_{\mathcal{A}}$- seminorm, $\|\cdot\|_{{\bf X}_{h}}$-norm and, $|\cdot|_{\mathcal{B}}$- seminorm and $\|\cdot\|_{M_{ph}}$-norm.

###### Lemma 4.10.

There are positive constants $K_{\mathcal{A}}$ and $K_{\mathcal{B}}$, independent of $h$, such that for all $\underline{\mbox{\boldmath\(\sigma\)}}_{h}\in\underline{{\bf Y}}_{h}$, ${\bf v}_{h}\in{\bf X}_{h}$, ${\bf w}_{h}\in{\bf W}_{h}$ and $\psi_{h}\in M_{ph}$, we have

$$\displaystyle\|{\bf u}_{h}\|^{2}_{{\bf X}_{h}}\leq K_{\mathcal{A}}|({\underline{\mbox{\boldmath\(\sigma\)}}_{h}},{\bf u}_{h})|^{2}_{\mathcal{A}},\hskip 9.24994pt|({\underline{\mbox{\boldmath\(\sigma\)}}_{h}},{\bf u}_{h})|^{2}_{\mathcal{A}}\leq K_{\mathcal{A}}\|{\bf u}_{h}\|^{2}_{{\bf X}_{h}},$$

$$\displaystyle\|\psi_{h}\|^{2}_{M_{ph}}\leq K_{\mathcal{B}}|({\bf w}_{h},\psi_{h})|^{2}_{\mathcal{B}},\hskip 9.24994pt|({\bf w}_{h},\psi_{h})|^{2}_{\mathcal{B}}\leq K_{\mathcal{B}}\|\psi_{h}\|^{2}_{M_{ph}}.$$

###### Proof.

From (4.16), we have

$$\displaystyle\sum_{E\in\mathcal{E}_{fh}}\int_{E}\textbf{D}({\bf u}_{h}):\underline{\mbox{\boldmath\(\tau\)}}_{h}{d{\bf x}}=\int_{\Omega_{f}}{\underline{\mbox{\boldmath\(\sigma\)}}_{h}}:{\underline{\mbox{\boldmath\(\tau\)}}_{h}}\,{d{\bf x}}+\int_{\Gamma_{h}}(\{{\underline{\mbox{\boldmath\(\tau\)}}_{h}}\}-[\underline{\mbox{\boldmath\(\tau\)}}_{h}]\otimes\textbf{C}_{12}):\underline{[{{\bf u}_{h}}]}\,ds+\int_{\Gamma_{f}}\underline{\mbox{\boldmath\(\tau\)}}_{h}:({\bf u}_{h}\otimes{\bf n})\,ds.$$

Using the Cauchy-Schwarz inequality and Lemma 4.4, we obtain

$$\displaystyle\sum_{E\in\mathcal{E}_{fh}}\int_{E}\textbf{D}({\bf u}_{h}):\underline{\mbox{\boldmath\(\tau\)}}_{h}{d{\bf x}}\leq\|{\underline{\mbox{\boldmath\(\sigma\)}}_{h}}\|_{L^{2}(\Omega_{f})}\|{\underline{\mbox{\boldmath\(\tau\)}}_{h}}\|_{L^{2}(\Omega_{f})}+C\,c_{NS}({\bf u}_{h},{\bf u}_{h})^{1/2}\|{\underline{\mbox{\boldmath\(\tau\)}}_{h}}\|_{L^{2}(\Omega_{f})}.$$

Now, applying the definition of the $\|\cdot\|_{{\bf X}_{h}}$–norm and $|\cdot|_{\mathcal{A}}$–seminorm, we can achieve the first estimate of Lemma 4.10. Again, putting ${\underline{\mbox{\boldmath\(\tau\)}}_{h}}={\underline{\mbox{\boldmath\(\sigma\)}}_{h}}$ in (4.16), using the Cauchy-Schwarz inequality, Lemma 4.4, and applying similar steps as above, we obtain the second estimate. Similar steps will also be followed for (4.40). ∎

Below, we provide some estimates of the form $O_{NS}(\cdot,\cdot,\cdot)$.

###### Lemma 4.11.

The following inequalities for the trilinear term hold true:

$$\displaystyle|O_{NS}({\bf w},{\bf u},{\bf v}_{h})|\leq C\|{\bf w}\|_{{\bf X}_{h}}\|{\bf u}\|_{{\bf X}_{h}}\|{\bf v}_{h}\|_{{\bf X}_{h}},\,{\bf w},{\bf u}\in{\bf X}_{1},{\bf v}_{h}\in{\bf X}_{h},$$

$$\displaystyle|O_{NS}({\bf z}_{h},{\bf u}_{h},{\bf v}_{h})|\leq C\|{\bf z}_{h}\|_{{\bf X}_{h}}\|{\bf u}_{h}\|_{{\bf X}_{h}}\|{\bf v}_{h}\|_{{\bf X}_{h}},\,{\bf z}_{h},{\bf u}_{h},{\bf v}_{h}\in{\bf X}_{h},$$

$$\displaystyle|O_{NS}({\bf w}_{h},{\bf u},{\bf v}_{h})|\leq C\|{\bf w}_{h}\|_{L^{2}(\Omega_{f})}\|{\bf u}\|_{2,\Omega_{f}}\|{\bf v}_{h}\|_{{\bf X}_{h}},\,{\bf u}\in W^{1,4}(\Omega_{f}),{\bf w}_{h},{\bf v}_{h}\in{\bf X}_{h}.$$

###### Proof.

The trilinear term in (4.10) can be written as

$$\displaystyle O_{NS}({\bf w}, \displaystyle{\bf u},{\bf v}_{h})=-\sum_{E\in\mathcal{E}_{fh}}\int_{E}(\nabla\cdot{\bf w}){\bf u}\cdot{\bf v}_{h}{d{\bf x}}-\sum_{E\in\mathcal{E}_{fh}}\int_{E}{\bf u}\cdot({\bf w}\cdot\nabla){\bf v}_{h}{d{\bf x}}$$

$$\displaystyle+\bigg(\sum_{e\subset\Gamma_{f}^{+}}\int_{e}(\hat{{\bf u}}^{\bf w}\otimes{\bf w}):({\bf v}_{h}\otimes{\bf n})\,ds+\sum_{e\subset\Gamma_{fh}}\int_{e}(\hat{{\bf u}}^{\bf w}\otimes{\bf w}):\underline{[{\bf v}_{h}]}ds\bigg)=T_{1}+T_{2}+T_{3},$$

where

$$\Gamma_{f}^{+}=\{{\bf x}\in\Gamma_{f}:{\bf w}({\bf x})\cdot{\bf n}({\bf x})\geq{0}\},$$

represents the outflow part of $\Gamma_{f}$.

Using the Cauchy-Schwarz inequality and (4.23), the first two terms can be bounded as follows:

$$\displaystyle|T_{1}|+|T_{2}| \displaystyle\leq\sum_{E\in\mathcal{E}_{fh}}\|\nabla{\bf w}\|_{L^{2}(E)}\|{\bf u}\|_{L^{4}(E)}\|{\bf v}_{h}\|_{L^{4}(E)}+\sum_{E\in\mathcal{E}_{fh}}\|{\bf u}\|_{L^{4}(E)}\|{\bf w}\|_{L^{4}(E)}\|\nabla{\bf v}_{h}\|_{L^{2}(E)}\leq C\|{\bf w}\|_{{\bf X}_{h}}\|{\bf u}\|_{{\bf X}_{h}}\|{\bf v}_{h}\|_{{\bf X}_{h}}.$$

Inserting the definition of the upwind flux and applying Lemma 4.3, we obtain

$$\displaystyle|T_{3}| \displaystyle\leq\sum_{e\subset\Gamma_{f}^{+}\cup\Gamma_{fh}}\int_{e}\|{\bf w}\|_{L^{4}(e)}\|{\bf u}\|_{L^{4}(e)}\|[{\bf v}_{h}]\|_{L^{2}(e)}\,ds$$

$$\displaystyle\leq C|e|^{1/2}\sum_{E\in\mathcal{E}_{fh}}h_{E}^{-1/2}(\|{\bf w}\|_{L^{2}(E)}+h_{E}^{1/2}\|{\bf w}\|_{1,E})(\|{\bf u}\|_{L^{2}(E)}+h_{E}^{1/2}\|{\bf u}\|_{1,E})\|{\bf v}_{h}\|_{{\bf X}_{h}}\leq C\|{\bf w}\|_{{\bf X}_{h}}\|{\bf u}\|_{{\bf X}_{h}}\|{\bf v}_{h}\|_{{\bf X}_{h}}.$$

Combining the above bounds, we arrive at the estimate (4.42). Following similar steps, we can obtain (4.43). For the third estimate, we can bound the first two terms in (4.45) using a similar technique as in [22, Proposition 4.1, $(4.1)$]. For the third term, using Lemma 4.4 we obtain

$$\displaystyle T_{3}\leq C\|{\bf u}\|_{L^{\infty}(\Omega_{f})}\sum_{E\in\mathcal{E}_{fh}}\|{\bf w}_{h}\|_{L^{2}(E)}\|{\bf v}_{h}\|_{{\bf X}_{h}}\leq C\|{\bf u}\|_{2,\Omega_{f}}\|{\bf w}_{h}\|_{L^{2}(\Omega_{f})}\|{\bf v}_{h}\|_{{\bf X}_{h}}.$$

Incorporating all the resulting bounds in (4.45), we achieve (4.44). ∎

Following the techniques utilized for [13, pp. 577, (2.9)], we have obtained the following lemma, but it does not directly follow the standard ellipticity property due to the involvement of interface terms. A similar result can be found in [21, Lemma 4.1].

###### Lemma 4.12.

The term $O_{NS}(\cdot,\,\cdot\,,\cdot)$ satisfies the following property:

$$\displaystyle O_{NS}(\boldsymbol{\mathcal{X}},{\bf u}_{h},{\bf u}_{h})\geq\frac{1}{2}(\boldsymbol{\mathcal{X}}\cdot{\bf n},{\bf u}_{h}\cdot{\bf u}_{h})_{\Gamma}\hskip 9.24994pt\forall{{\bf u}_{h}\in}{{\bf X}}_{h},\,\boldsymbol{\mathcal{X}}\in\textbf{J}(\mathcal{E}_{fh}).$$

We now state the existence and uniqueness of the proposed scheme. Since this is a linear system in finite dimensions, it suffices to show the uniqueness of the solution. But it is worth mentioning here that although, at each time step, (4.16)-(4.19) is a square linear system of finite dimension, proving the nonsingularity of its matrix without restricting the time step is not straightforward (see [11, Section 5.2]).

###### Lemma 4.13.

If ${\bf U}_{h}^{i-1}$ satisfies

$$\displaystyle\|{\bf U}_{h}^{i-1}\|_{{\bf X}_{h}}\leq\frac{\mu}{C_{a}C_{0}K_{\mathcal{A}}},$$

then the solution $(\underline{\mbox{\boldmath\(\Sigma\)}}^{i}_{h},{\bf U}^{i}_{h},{\bf Q}^{i}_{h},\Phi^{i}_{h})$ is unique.

###### Proof.

Assume that at the $i$-th time step (4.16)-(4.19) have two solutions $(\underline{\mbox{\boldmath\(\Sigma\)}}^{i}_{1h},{\bf U}^{i}_{1h},{{\bf Q}}^{i}_{1h},\Phi^{i}_{1h})$ and $(\underline{\mbox{\boldmath\(\Sigma\)}}^{i}_{2h},{\bf U}^{i}_{2h}$, ${\bf Q}^{i}_{2h},\Phi^{i}_{2h})$, then their difference $(\underline{\mbox{\boldmath\(\Sigma\)}}^{i}_{Dh},{\bf U}^{i}_{Dh},{\bf Q}^{i}_{Dh},\Phi^{i}_{Dh})$ solves

$$\displaystyle a_{NS}(\underline{\mbox{\boldmath\(\Sigma\)}}^{i}_{Dh},\underline{\mbox{\boldmath\(\tau\)}_{h}})+b_{NS}({\bf U}^{i}_{Dh},\underline{\mbox{\boldmath\(\tau\)}}_{h}) \displaystyle=0,$$

$$\displaystyle(\partial_{t}{\bf U}^{i}_{Dh},{\bf v}_{h})-b_{NS}({\bf v}_{h},\underline{\mbox{\boldmath\(\Sigma\)}}^{i}_{Dh})+c_{NS}({\bf U}^{i}_{Dh},{\bf v}_{h})+O_{NS}(\boldsymbol{\mathcal{P}}{\bf U}^{i-1}_{h}, \displaystyle{\bf U}^{i}_{Dh},{\bf v}_{h})$$

$$\displaystyle+\sum_{j=1}^{d-1}\frac{1}{G^{j}}({\bf U}^{i}_{Dh}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma},{\bf v}_{h}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma})_{{\Gamma}}+g(\Phi^{i}_{Dh},{\bf v}_{h}\cdot{{\bf n}_{\Gamma}})_{{\Gamma}} \displaystyle=0,$$

$$\displaystyle a_{D}({\bf Q}^{i}_{Dh},{\bf w}_{h})-b_{D}(\Phi^{i}_{Dh},{{\bf w}}_{h}) \displaystyle=0,$$

$$\displaystyle gS_{0}(\partial_{t}\Phi^{i}_{Dh},\psi_{h})+b_{D}(\psi_{h},{\bf Q}^{i}_{Dh})+c_{D}(\Phi^{i}_{Dh},\psi_{h})-g({\bf U}^{i}_{Dh}\cdot{\bf n}_{\Gamma},\psi_{h})_{{\Gamma}} \displaystyle=0,$$

$\forall(\underline{\mbox{\boldmath\(\tau\)}}_{h},{\bf v}_{h},q_{h},{\bf w}_{h},\psi_{h})\in\underline{{\bf Y}}_{h}\times{\bf Z}_{h}\times M_{fh}\times{{\bf W}}_{h}\times M_{ph}$.

Now, putting $\underline{\mbox{\boldmath\(\tau\)}}_{h}=2\mu\underline{\mbox{\boldmath\(\Sigma\)}}^{i}_{Dh}$, ${\bf v}_{h}={\bf U}^{i}_{Dh}$, ${\bf w}_{h}=g{\bf Q}^{i}_{Dh}$, and $\psi_{h}=\Phi^{i}_{Dh}$, adding all equations and using (4.33) and (4.46), we obtain

$$\frac{1}{\Delta t}\|{\bf U}^{i}_{Dh}\|^{2}_{L^{2}(\Omega_{f})}+\frac{gS_{0}}{\Delta t}\|\Phi^{i}_{Dh}\|^{2}_{L^{2}(\Omega_{p})}+\mu|(\underline{\mbox{\boldmath\(\Sigma\)}}^{i}_{Dh},{\bf U}^{i}_{Dh})|^{2}_{\mathcal{A}}+g|(\tilde{{\bf Q}}^{i}_{Dh},\phi_{h})|^{2}_{\mathcal{B}}+\sum_{j=1}^{d-1}\frac{1}{G^{j}}\|{\bf U}^{i}_{Dh}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma}\|^{2}_{L^{2}({\Gamma})}\leq C_{0}\|\boldsymbol{\mathcal{P}}{\bf U}^{i-1}_{h}\|_{{\bf X}_{h}}\|{\bf U}^{i}_{Dh}\|^{2}_{{\bf X}_{h}}.$$

Then applying (4.37) and (4.47), we find $\underline{\mbox{\boldmath\(\Sigma\)}}^{i}_{Dh}=\textbf{0},~~{\bf U}^{i}_{Dh}=\textbf{0},~~{\bf Q}^{i}_{Dh}=\textbf{0},~~\Phi^{i}_{Dh}=0$. ∎

The existence and uniqueness of the solution of (4.16)-(4.19) at each time step can be shown as in Section $5.2$ in [11]. Below, in Lemma 4.14, we present the stability of the scheme.

###### Lemma 4.14.

Let $0<\alpha<min\{\frac{\mu}{2C_{2}K_{A}},\frac{g}{2C_{1}K_{B}}\}$. If for all $0\leq i\leq N-1$,

$$\|{\bf U}^{i}_{h}\|_{{\bf X}_{h}}\leq\frac{\mu}{2C_{a}C_{0}K_{A}},$$

then the discrete solution $(\{\underline{\mbox{\boldmath\(\Sigma\)}}^{i}_{h}\},\{{\bf U}^{i}_{h}\},\{{\bf Q}^{i}_{h}\},\{\Phi^{i}_{h}\})_{1\geq n\leq N}$ of (4.16)-(4.19) satisfies

$$\displaystyle\|{\bf U}^{n}_{h}\|^{2}_{L^{2}(\Omega_{f})}+gS_{0}\|\Phi^{n}_{h}\|^{2}_{L^{2}(\Omega_{p})}+e^{-2\alpha t_{n}}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|(\underline{\mbox{\boldmath\(\Sigma\)}}^{i}_{h},{\bf U}^{i}_{h})|^{2}_{\mathcal{A}}+e^{-2\alpha t_{n}}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|({{\bf Q}}_{h}^{i},\Phi_{h}^{i})|^{2}_{\mathcal{B}}\leq C.$$

Here the constant $C=e^{2\alpha\Delta t}\big(\|{\bf U}_{h}^{0}\|^{2}+\|\Phi_{h}^{0}\|^{2}\big)+\frac{C_{2}^{2}K_{A}}{2\mu}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\|{\bf f}_{f}^{i}\|^{2}_{L^{2}(\Omega_{f})}+\frac{C_{1}^{2}K_{B}}{2g}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\|f_{p}^{i}\|^{2}_{L^{2}(\Omega_{p})}$.

## 5 Approximation Operators

In order to derive optimal error estimates, the error analysis mainly revolves around weakly divergence-free spaces. Consequently, it becomes essential to define an approximation operator in ${\bf V}\cap{\bf H}^{k_{1}+1}(\Omega_{f})$.

###### Lemma 5.1.

There is an approximation $i_{h}:{\bf V}\cap{\bf H}^{k_{1}+1}(\Omega_{f})\rightarrow{\bf Z}_{h}$, such that

$$\displaystyle\|{\bf z}-i_{h}{\bf z}\|_{L^{2}(\Omega_{f})}+h\|{\bf z}-i_{h}{\bf z}\|_{{\bf X}_{h}}\leq Ch^{k_{1}+1}|{\bf z}|_{k_{1}+1,\Omega_{f}},\forall{\bf z}\in{\bf V}\cap{\bf H}^{k_{1}+1}(\Omega_{f}).$$

Here, $i_{h}$ is the restriction of $\mbox{\boldmath\(\Pi\)}_{h}$ on ${\bf V}\cap{\bf H}^{k_{1}+1}(\Omega_{f})$.

Next, we define the following ${\bf L}^{2}$ projections, which will be used in the subsequent analysis: $\textbf{P}_{h}^{\mbox{\boldmath\(\sigma\)}}:\underline{{\bf L}}^{2}(\Omega_{f})\rightarrow\underline{{\bf Y}}_{h}$, ${\bf P}_{h}^{\bf u}:{{\bf L}}^{2}(\Omega_{f})\rightarrow{\bf Z}_{h}$, and $\textbf{P}_{h}^{\mbox{\boldmath\(\omega\)}}:\underline{{\bf L}}^{2}(\Omega_{p})\rightarrow{\bf W}_{h}$,

$$\displaystyle\,(\underline{\mbox{\boldmath\(\sigma\)}}-\textbf{P}_{h}^{\mbox{\boldmath\(\sigma\)}}\underline{\mbox{\boldmath\(\sigma\)}},\underline{\mbox{\boldmath\(\tau\)}}_{h})=0,\hskip 8.19447pt\underline{\mbox{\boldmath\(\sigma\)}}\in\underline{{\bf L}}^{2}(\Omega_{f}),\,\,\underline{\mbox{\boldmath\(\tau\)}}_{h}\in\underline{{\bf Y}}_{h},$$

$$\displaystyle\,({\bf u}-\textbf{P}_{h}^{{\bf u}}{\bf u},{\bf v}_{h})\,\,=0,\hskip 8.19447pt{\bf u}\in{\bf L}^{2}(\Omega_{f}),\,\,{\bf v}_{h}\in{\bf Z}_{h},$$

$$\displaystyle(\mbox{\boldmath\(\omega\)}-\textbf{P}_{h}^{\mbox{\boldmath\(\omega\)}}\mbox{\boldmath\(\omega\)},{\bf w}_{h})=0,\hskip 8.19447pt{\bf w}\in{{\bf L}}^{2}(\Omega_{p}),\,\,{\bf w}_{h}\in{\bf W}_{h}.$$

###### Lemma 5.2.

The projections $\textbf{P}_{h}^{\mbox{\boldmath\(\sigma\)}}$, $\textbf{P}_{h}^{{\bf u}}$, $\textbf{P}_{h}^{\mbox{\boldmath\(\omega\)}}$ satisfy

$$\displaystyle\|{\bf u}-\textbf{P}_{h}^{{\bf u}}{\bf u}\|_{L^{2}(\Omega_{f})}+h\|{\bf u}-\textbf{P}_{h}^{{\bf u}}{\bf u}\|_{{\bf X}_{h}}\leq Ch^{k_{1}+1}|{\bf u}|_{k_{1}+1,\Omega_{f}},\,\,\forall{\bf u}\in{\bf V}\cap{\bf H}^{k_{1}+1},$$

$$\displaystyle\|\underline{\mbox{\boldmath\(\sigma\)}}-\textbf{P}_{h}^{\mbox{\boldmath\(\sigma\)}}\underline{\mbox{\boldmath\(\sigma\)}}\|_{L^{2}(\Omega_{f})}\leq Ch^{k_{1}}|\underline{\mbox{\boldmath\(\sigma\)}}|_{k_{1},\Omega_{f}}\,\,\forall\underline{\mbox{\boldmath\(\sigma\)}}\in\underline{{\bf Y}},$$

$$\displaystyle\|\underline{\mbox{\boldmath\(\sigma\)}}-\textbf{P}_{h}^{\mbox{\boldmath\(\sigma\)}}\underline{\mbox{\boldmath\(\sigma\)}}\|_{L^{2}(e)}\leq Ch_{E}^{k_{1}/2}\|\underline{\mbox{\boldmath\(\sigma\)}}\|_{L^{2}(E)},\,\,\forall\underline{\mbox{\boldmath\(\sigma\)}}\in\underline{{\bf Y}},$$

$$\displaystyle\|{\bf w}-\textbf{P}_{h}^{\mbox{\boldmath\(\omega\)}}{{\bf w}}\|_{L^{2}(\Omega_{p})}\leq Ch^{k_{2}}|{{\bf w}}|_{k_{2},\,\Omega_{p}},\,\,\forall{\bf w}\in{\bf W},$$

$$\displaystyle\|{\bf w}-\textbf{P}_{h}^{\mbox{\boldmath\(\omega\)}}{\bf w}\|_{L^{2}(e)}\leq Ch^{k_{2}/2}|{\bf w}|_{k_{2},\Omega_{p}},\,\,\forall{\bf w}\in{\bf W},$$

$$\displaystyle|(\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}},{\bf u}-\mbox{\boldmath\(\textbf{P}_{h}^{{\bf u}}\)}{\bf u})|_{\mathcal{A}}\leq Ch^{k_{1}}(|\underline{\mbox{\boldmath\(\sigma\)}}|_{k_{1},\Omega_{f}}+|{\bf u}|_{k_{1}+1,\Omega_{f}})\,\,\forall\underline{\mbox{\boldmath\(\sigma\)}}\in\underline{{\bf Y}},\,\forall{\bf u}\in{\bf V}\cap{\bf H}^{k_{1}+1},$$

$$\displaystyle|({\bf w}-\textbf{P}_{h}^{\mbox{\boldmath\(\omega\)}}{\bf w},\phi-\mbox{ \(P_{h}^{\phi}\)}\phi)|^{2}_{\mathcal{B}}\leq Ch^{k_{2}}(|{\bf w}|_{k_{2},\Omega_{p}}+|\phi|_{k_{2}+1,\Omega_{p}})\,\,\forall{\bf w}\in{\bf W},\,\forall\phi\in M_{p}.$$

The proof of (5.5) follows from the orthogonal property of $\textbf{P}_{h}^{{\bf u}}$ and (5.1). For the proof, one can refer to [12, Lemma 3.1] and [7, Lemma 3.1]. Also, an application of the trace inequality (4.26), the Lagrange interpolant, and (5.5) yields the stability of the projection $\textbf{P}_{h}^{{\bf u}}$ as follows:

$$\displaystyle\|\textbf{P}_{h}^{{\bf u}}{\bf v}\|_{{\bf X}_{h}}\leq C|{\bf v}|_{1},\hskip 9.24994pt\forall{\bf v}\in{\bf V}.$$

We observe that higher-order polynomial approximation requires sufficient regularity for the solution $(\underline{\mbox{\boldmath\(\sigma\)}},{\bf u},p,$ $\mbox{\boldmath\(\omega\)},\phi)$, and therefore we assume the following:

$(\textbf{A}\textbf{1}).$ The exact solution satisfies:
${\bf u}\in L^{\infty}(0\,,T;{\bf H}^{k_{1}+1}(\Omega_{f}))\cap L^{2}(0\,,T;{\bf H}^{k_{1}+1}(\Omega_{f}))$, $p\in L^{\infty}(0\,,T;{\bf H}^{k_{1}}(\Omega_{f}))\cap L^{2}(0\,,T;{\bf H}^{k_{1}}(\Omega_{f}))$, $\underline{\mbox{\boldmath\(\sigma\)}}\in L^{\infty}(0,T;\underline{{\bf H}}^{k_{1}}(\Omega_{f}))\cap L^{2}(0,T;\underline{{\bf H}}^{k_{1}}(\Omega_{f}))$, $\mbox{\boldmath\(\omega\)}\in L^{\infty}(0,T;{\bf H}^{k_{2}}(\Omega_{f}))\cap L^{2}(0,T;{\bf H}^{k_{2}}(\Omega_{f})),$ $\phi\in L^{\infty}(0\,,T;H^{k_{2}+1}(\Omega_{p}))\cap L^{2}(0\,,T;H^{k_{2}+1}(\Omega_{p}))$,   $p_{t}\in L^{2}(0,T;H^{k_{1}}(\Omega_{f}))$ , ${\bf u}_{t}\in L^{2}(0\,,T;{\bf H}^{k_{1}+1}(\Omega_{f}))\cap L^{\infty}(0\,,T;{\bf H}^{k_{1}}(\Omega_{f}))$,   ${\bf u}_{tt}\in L^{2}(0\,,T;{\bf L}^{2}(\Omega_{f}))$, $\phi_{t}\in L^{2}(0\,,T;H^{k_{2}+1}(\Omega_{p}))\cap L^{\infty}(0\,,T;H^{k_{2}}(\Omega_{p}))$,   $\phi_{tt}\in L^{2}(0\,,T;L^{2}(\Omega_{p}))$.

We now present below the modified Oseen operators, which are crucial for our $L^{2}$-error analysis. This and the rest of our analysis will be carried out for the two dimensional case; for the three dimensional case, please see Remark 6.5.

### 5.1 Modified Oseen Operators

As mentioned in the ’Introduction’, the NSD problem faces difficulty due to the presence of the interface terms, and the standard operators have not been adequate to tackle the interface terms in the case of $L^{\infty}(\textbf{L}^{2})$ estimates. Therefore, we have defined the modified Oseen operators $\textbf{O}_{fh}^{\mbox{\boldmath\(\sigma\)}}$ for stress tensor, $\textbf{O}_{fh}^{{\bf u}}$ for velocity, $\textbf{O}_{ph}^{\mbox{\boldmath\(\omega\)}}$ for velocity in porous media, and $O_{ph}^{\phi}$ for piezometric head, respectively, satisfying

$$\displaystyle a_{NS}(\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{O}_{fh}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}}, \displaystyle\underline{\mbox{\boldmath\(\tau\)}}_{h})+b_{NS}({\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u},\underline{\mbox{\boldmath\(\tau\)}}_{h})=0,\,\,\forall\underline{\mbox{\boldmath\(\tau\)}}_{h}\in\underline{{\bf Y}}_{h},$$

$$\displaystyle-b_{NS}({\bf v}_{h},\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{O}_{fh}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}})+c_{NS}({\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)} \displaystyle{\bf u},{\bf v}_{h})+O_{NS}({\bf u},{\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u},{\bf v}_{h})+O_{NS}({\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u},{\bf u},{\bf v}_{h})$$

$$\displaystyle+\frac{1}{G}(({\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u})\cdot\mbox{\boldmath\(\tau\)}_{\Gamma},{\bf v}_{h}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma} \displaystyle)_{{\Gamma}}+g((\phi-\mbox{ \(O_{ph}^{\phi}\)}\phi),{\bf v}_{h}\cdot{{\bf n}_{\Gamma}})_{{\Gamma}}=-d_{NS}({\bf v}_{h},p),\,\,\forall{\bf v}_{h}\in{\bf Z}_{h},$$

$$\displaystyle a_{D}(\mbox{\boldmath\(\omega\)}-\mbox{\boldmath\(\textbf{O}_{ph}^{\mbox{\boldmath\)\omega\(}}\)}\mbox{\boldmath\(\omega\)}, \displaystyle{\bf w}_{h})-b_{D}(\phi-\mbox{ \(O_{ph}^{\phi}\)}\phi,{\bf w}_{h})=0,\,\,\forall{\bf w}_{h}\in{\bf W}_{h},$$

$$\displaystyle b_{D}(\psi_{h},\mbox{\boldmath\(\omega\)}-\mbox{\boldmath\(\textbf{O}_{ph}^{\mbox{\boldmath\)\omega\(}}\)}\mbox{\boldmath\(\omega\)})+c_{D}(\phi-\mbox{ \(O_{ph}^{\phi}\)}\phi, \displaystyle\psi_{h})-g(({\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u})\cdot{\bf n}_{\Gamma},\psi_{h})_{{\Gamma}}=0,\,\,\forall\psi_{h}\in M_{ph},$$

given $(\underline{\mbox{\boldmath\(\sigma\)}},{\bf u},p,\mbox{\boldmath\(\omega\)},\phi)$ is the weak solution of the NSD system.

Being a linearized steady NSD problem, the existence and uniqueness of (5.13)-(5.16) can be proved in similar ways as in Lemma 4.13. The approximation properties of the operators $\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{O}_{fh}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}}$, ${\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u}$, $\mbox{\boldmath\(\omega\)}-\mbox{\boldmath\(\textbf{O}_{ph}^{\mbox{\boldmath\)\omega\(}}\)}\mbox{\boldmath\(\omega\)}$, and $\phi-\mbox{ \(O_{ph}^{\phi}\)}\phi$ follow next.

###### Lemma 5.3.

If ${\bf u}$ satisfies

$$\displaystyle\|\textbf{D}({\bf u})\|_{L^{2}(\Omega_{f})}\leq\frac{\mu}{4d_{1}d_{2}},$$

the terms $\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{O}_{fh}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}}$, ${\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u}$, $\mbox{\boldmath\(\omega\)}-\mbox{\boldmath\(\textbf{O}_{ph}^{\mbox{\boldmath\)\omega\(}}\)}\mbox{\boldmath\(\omega\)}$ and $\phi-\mbox{ \(O_{ph}^{\phi}\)}\phi$ satisfy

$$\displaystyle\|{\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u}\|^{2}_{L^{2}(\Omega_{f})}+\|\phi-\mbox{ \(O_{ph}^{\phi}\)}\phi\|^{2}_{L^{2}(\Omega_{p})}+h^{2}\Big(|(\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{O}_{fh}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}},{\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u})|^{2}_{\mathcal{A}}+|(\mbox{\boldmath\(\omega\)}-\mbox{\boldmath\(\textbf{O}_{ph}^{\mbox{\boldmath\)\omega\(}}\)}\mbox{\boldmath\(\omega\)},\phi-\mbox{ \(O_{ph}^{\phi}\)}\phi)|^{2}_{\mathcal{B}}\Big)$$

$$\displaystyle\hskip 9.24994pt\hskip 9.24994pt\hskip 9.24994pt\hskip 9.24994pt\hskip 9.24994pt\hskip 9.24994pt\hskip 9.24994pt\hskip 9.24994pt\leq C(h^{2k_{1}+2}(|{\bf u}|^{2}_{k_{1}+1,\Omega_{f}}+|p|^{2}_{k_{1},\Omega_{f}})+h^{2k_{2}+2}|\phi|^{2}_{k_{2}+1,\Omega_{p}}),$$

$$\displaystyle\|({\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u})_{t}\|^{2}_{L^{2}(\Omega_{f})}+\|(\phi-\mbox{ \(O_{ph}^{\phi}\)}\phi)_{t}\|^{2}_{L^{2}(\Omega_{p})}+h^{2}|((\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{O}_{fh}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}})_{t},({\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u})_{t})|^{2}_{\mathcal{A}}$$

$$\displaystyle\,\,+h^{2}|((\mbox{\boldmath\(\omega\)}-\mbox{\boldmath\(\textbf{O}_{ph}^{\mbox{\boldmath\)\omega\(}}\)}\mbox{\boldmath\(\omega\)})_{t},(\phi-\mbox{ \(O_{ph}^{\phi}\)}\phi)_{t})|^{2}_{\mathcal{B}}\leq C(h^{2k_{1}+2}(|{\bf u}_{t}|^{2}_{k_{1}+1,\Omega_{f}}+|p_{t}|^{2}_{k_{1},\Omega_{f}})+h^{2k_{2}+2}|\phi_{t}|^{2}_{k_{2}+1,\Omega_{p}}),$$

where $C=C(\mu,g,d_{1},d_{2},K_{\mathcal{A}},K_{\mathcal{B}})$ is a positive constant independent of $h$.

###### Proof.

Since

$$\displaystyle\|\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{O}_{fh}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}}\|_{L^{2}(\Omega_{f})}\leq\|\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}}\|_{L^{2}(\Omega_{f})}+\|\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{O}_{fh}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}}\|_{L^{2}(\Omega_{f})},$$

$$\displaystyle\|{\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u}\|_{{\bf X}_{h}}\leq\|{\bf u}-\mbox{\boldmath\(\textbf{P}_{h}^{{\bf u}}\)}{\bf u}\|_{{\bf X}_{h}}+\|\mbox{\boldmath\(\textbf{P}_{h}^{{\bf u}}\)}{\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u}\|_{{\bf X}_{h}},$$

$$\displaystyle\|\mbox{\boldmath\(\omega\)}-\mbox{\boldmath\(\textbf{O}_{ph}^{\mbox{\boldmath\)\omega\(}}\)}\mbox{\boldmath\(\omega\)}\|_{L^{2}(\Omega_{p})}\leq\|\mbox{\boldmath\(\omega\)}-\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\omega\(}}\)}\mbox{\boldmath\(\omega\)}\|_{L^{2}(\Omega_{p})}+\|\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\omega\(}}\)}\mbox{\boldmath\(\omega\)}-\mbox{\boldmath\(\textbf{O}_{ph}^{\mbox{\boldmath\)\omega\(}}\)}\mbox{\boldmath\(\omega\)}\|_{L^{2}(\Omega_{p})},$$

$$\displaystyle\|\phi-\mbox{ \(O_{ph}^{\phi}\)}\phi\|_{M_{ph}}\leq\|\phi-\mbox{ \(P_{h}^{\phi}\)}\phi\|_{M_{ph}}+\|\mbox{ \(P_{h}^{\phi}\)}\phi-\mbox{ \(O_{ph}^{\phi}\)}\phi\|_{M_{ph}},$$

it is sufficient to estimate $\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{O}_{fh}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}}$, $\mbox{\boldmath\(\textbf{P}_{h}^{{\bf u}}\)}{\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u}$, $\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\omega\(}}\)}\mbox{\boldmath\(\omega\)}-\mbox{\boldmath\(\textbf{O}_{ph}^{\mbox{\boldmath\)\omega\(}}\)}\mbox{\boldmath\(\omega\)}$ and $\mbox{ \(P_{h}^{\phi}\)}\phi-\mbox{ \(O_{ph}^{\phi}\)}\phi$. We choose $\underline{\mbox{\boldmath\(\tau\)}}_{h}=\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{O}_{fh}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}}=:\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\sigma\(}}\)}$, ${\bf v}_{h}=\mbox{\boldmath\(\textbf{P}_{h}^{{\bf u}}\)}{\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u}=:\mbox{\boldmath\({\delta}^{{\bf u}}\)}$, ${\bf w}_{h}=\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\omega\(}}\)}\mbox{\boldmath\(\omega\)}-\mbox{\boldmath\(\textbf{O}_{ph}^{\mbox{\boldmath\)\omega\(}}\)}\mbox{\boldmath\(\omega\)}=:\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\omega\(}}\)}$, $\psi_{h}=\mbox{ \(P_{h}^{\phi}\)}\phi-\mbox{ \(O_{ph}^{\phi}\)}\phi=:\mbox{ \({\delta}^{\phi}\)}$ in (5.13)-(5.16) and notice that, since $d_{NS}(\mbox{\boldmath\({\delta}^{{\bf u}}\)},r_{h}p)=0$,

$$\displaystyle a_{NS}(\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\sigma\(}}\)},\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\sigma\(}}\)})+c_{NS}(\mbox{\boldmath\({\delta}^{{\bf u}}\)},\mbox{\boldmath\({\delta}^{{\bf u}}\)})+a_{D}(\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\omega\(}}\)},\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\omega\(}}\)})+c_{D}(\mbox{ \({\delta}^{\phi}\)},\mbox{ \({\delta}^{\phi}\)})+\frac{1}{G}(\mbox{\boldmath\({\delta}^{{\bf u}}\)}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma},\mbox{\boldmath\({\delta}^{{\bf u}}\)}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma})_{\Gamma}\leq-d_{NS}(\mbox{\boldmath\({\delta}^{{\bf u}}\)},p-r_{h}p)$$

$$\displaystyle\hskip 9.24994pt-a_{NS}(\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}},\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\sigma\(}}\)})-b_{NS}({\bf u}-\mbox{\boldmath\(\textbf{P}_{h}^{{\bf u}}\)}{\bf u},\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\sigma\(}}\)})+b_{NS}(\mbox{\boldmath\({\delta}^{{\bf u}}\)},\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}})-c_{NS}({\bf u}-\mbox{\boldmath\(\textbf{P}_{h}^{{\bf u}}\)}{\bf u},\mbox{\boldmath\({\delta}^{{\bf u}}\)})-a_{D}(\mbox{\boldmath\(\omega\)}-\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\omega\(}}\)}\mbox{\boldmath\(\omega\)},\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\omega\(}}\)})$$

$$\displaystyle\hskip 9.24994pt\,\,+b_{D}(\phi-\mbox{ \(P_{h}^{\phi}\)}\phi,\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\omega\(}}\)})-b_{D}(\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\omega\(}}\)},\mbox{\boldmath\(\omega\)}-\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\omega\(}}\)}\mbox{\boldmath\(\omega\)})-c_{D}(\phi-\mbox{ \(P_{h}^{\phi}\)}\phi,\mbox{ \({\delta}^{\phi}\)})-\frac{1}{G}(({\bf u}-\mbox{\boldmath\(\textbf{P}_{h}^{{\bf u}}\)}{\bf u})\cdot\mbox{\boldmath\(\tau\)}_{\Gamma},\mbox{\boldmath\({\delta}^{{\bf u}}\)}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma})_{\Gamma}$$

$$\displaystyle\hskip 9.24994pt\,\,-g(\phi-\mbox{ \(P_{h}^{\phi}\)}\phi,\mbox{\boldmath\({\delta}^{{\bf u}}\)}\cdot{\bf n}_{\Gamma})_{\Gamma}+g(({\bf u}-\mbox{\boldmath\(\textbf{P}_{h}^{{\bf u}}\)}{\bf u})\cdot{\bf n}_{\Gamma},\mbox{ \({\delta}^{\phi}\)})_{\Gamma}-O_{NS}(\mbox{\boldmath\({\delta}^{{\bf u}}\)},{\bf u},\mbox{\boldmath\({\delta}^{{\bf u}}\)})-O_{NS}({\bf u},\mbox{\boldmath\({\delta}^{{\bf u}}\)},\mbox{\boldmath\({\delta}^{{\bf u}}\)})-O_{NS}({\bf u},{\bf u}-\mbox{\boldmath\(\textbf{P}_{h}^{{\bf u}}\)}{\bf u},\mbox{\boldmath\({\delta}^{{\bf u}}\)})$$

$$\displaystyle\hskip 9.24994pt\,\,-O_{NS}({\bf u}-\mbox{\boldmath\(\textbf{P}_{h}^{{\bf u}}\)}{\bf u},{\bf u},\mbox{\boldmath\({\delta}^{{\bf u}}\)})\,\,=\sum_{i=1}^{16}S_{i}.$$

Now, using the definition of the norms and seminorms, the left hand side of (5.20) can be bounded below by

$$\displaystyle\mu|(\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\sigma\(}}\)},\mbox{\boldmath\({\delta}^{{\bf u}}\)})|^{2}_{\mathcal{A}}+g|(\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\omega\(}}\)},\mbox{ \({\delta}^{\phi}\)})|^{2}_{\mathcal{B}}+\frac{1}{G}\|\mbox{\boldmath\({\delta}^{{\bf u}}\)}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma}\|^{2}_{L^{2}(\Gamma)}.$$

To bound the right hand side of (5.20), we apply the standard Cauchy-Schwarz and Young’s inequalities, Lemma 4.6, the projection properties (4.20), (4.21), (4.22), (5.5), (5.10), (5.11), and the trace inequalities Lemma 4.3 and 4.4, and obtain

$$\displaystyle|S_{1}|=\bigg|\sum_{e\in\Gamma_{fh}}\int_{e}(\{p-r_{h}p\}-\textbf{D}_{12}\cdot[p-r_{h}p])[\mbox{\boldmath\({\delta}^{{\bf u}}\)}]\,{d{\bf x}}+\int_{\Gamma_{f}}(p-r_{h}p)\mbox{\boldmath\({\delta}^{{\bf u}}\)}\cdot{\bf n}\,ds\bigg|\leq\frac{\mu}{12}|(\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\sigma\(}}\)},\mbox{\boldmath\({\delta}^{{\bf u}}\)})|^{2}_{\mathcal{A}}+Ch^{2k_{1}}|p|^{2}_{k_{1},\Omega_{f}},$$

$$\displaystyle|(S_{2}+S_{5})+(S_{6}+S_{9})+S_{3}+S_{7}|\leq\frac{\mu}{12}|(\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\sigma\(}}\)},\mbox{\boldmath\({\delta}^{{\bf u}}\)})|^{2}_{\mathcal{A}}+\frac{g}{8}|(\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\omega\(}}\)},\mbox{ \({\delta}^{\phi}\)})|^{2}_{\mathcal{B}}+C(h^{2k_{1}}(|\underline{\mbox{\boldmath\(\sigma\)}}|^{2}_{k_{1},\Omega_{f}}+|{\bf u}|^{2}_{k_{1}+1,\Omega_{f}})$$

$$\displaystyle\hskip 9.24994pt\hskip 9.24994pt\hskip 9.24994pt\hskip 9.24994pt\hskip 9.24994pt\hskip 9.24994pt\hskip 9.24994pt\hskip 9.24994pt\hskip 9.24994pt\hskip 9.24994pt\hskip 9.24994pt\hskip 9.24994pt\hskip 9.24994pt\hskip 9.24994pt\hskip 9.24994pt+h^{2k_{2}}(|\mbox{\boldmath\(\omega\)}|^{2}_{k_{2},\Omega_{p}}+|\phi|^{2}_{k_{2}+1,\Omega_{p}}))+Ch^{2k_{1}}|{\bf u}|^{2}_{k_{1}+1,\Omega_{f}}+Ch^{2k_{2}}|\phi|^{2}_{k_{2}+1,\Omega_{p}}.$$

A use of the Cauchy-Schwarz inequality, Lemma 4.10, (5.6), (5.8), and Young’s inequality yields

$$\displaystyle|S_{4}|=\bigg|-\sum_{E\in\mathcal{E}_{fh}}\int_{E}\textbf{D}(\mbox{\boldmath\({\delta}^{{\bf u}}\)}):(\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}})d{\bf x}+\sum_{e\in\Gamma_{fh}}\int_{e}(\{\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}}\}-[\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}}]\otimes\textbf{C}_{12}):\underline{[{\mbox{\boldmath\({\delta}^{{\bf u}}\)}}]}\,ds$$

$$\displaystyle\hskip 9.24994pt+\int_{\Gamma_{f}}(\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}}):(\mbox{\boldmath\({\delta}^{{\bf u}}\)}\otimes{\bf n})\,ds\bigg|\leq\|\mbox{\boldmath\({\delta}^{{\bf u}}\)}\|_{{\bf X}_{h}}\|\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}}\|_{L^{2}(\Omega_{f})}+Ch^{k_{1}}|\mbox{\boldmath\(\sigma\)}|_{k_{1},\Omega_{f}}c_{NS}(\mbox{\boldmath\({\delta}^{{\bf u}}\)},\mbox{\boldmath\({\delta}^{{\bf u}}\)})^{1/2}$$

$$\displaystyle\hskip 9.24994pt\hskip 9.24994pt\leq Ch^{k_{1}}|\underline{\mbox{\boldmath\(\sigma\)}}|_{k_{1},\Omega_{f}}|(\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\sigma\(}}\)},\mbox{\boldmath\({\delta}^{{\bf u}}\)})|_{\mathcal{A}}+Ch^{k_{1}}|\underline{\mbox{\boldmath\(\sigma\)}}|_{k_{1},\Omega_{f}}c_{NS}(\mbox{\boldmath\({\delta}^{{\bf u}}\)},\mbox{\boldmath\({\delta}^{{\bf u}}\)})^{1/2}\leq\frac{\mu}{12}|(\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\sigma\(}}\)},\mbox{\boldmath\({\delta}^{{\bf u}}\)})|^{2}_{\mathcal{A}}+Ch^{2k_{1}}|\underline{\mbox{\boldmath\(\sigma\)}}|^{2}_{k_{1},\Omega_{f}},$$

$$\displaystyle\,\,|S_{8}|\leq\frac{g}{8}|(\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\omega\(}}\)},\mbox{ \({\delta}^{\phi}\)})|^{2}_{\mathcal{B}}+Ch^{2k_{2}}|\mbox{\boldmath\(\omega\)}|^{2}_{k_{2},\Omega_{p}}.$$

Further, we apply Lemma 4.3, (4.32), and (5.5) along with the standard inequalities to bound the interface terms as

$$\displaystyle|S_{10}|=\big|\frac{1}{G}(({\bf u}-\mbox{\boldmath\(\textbf{P}_{h}^{{\bf u}}\)}{\bf u})\cdot\mbox{\boldmath\(\tau\)}_{\Gamma},\mbox{\boldmath\({\delta}^{{\bf u}}\)}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma})_{{\Gamma}}\big|\leq\frac{1}{2G}\|\mbox{\boldmath\({\delta}^{{\bf u}}\)}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma}\|^{2}_{L^{2}(\Gamma)}+Ch^{2k_{1}+1}|{\bf u}|^{2}_{k_{1},\Omega_{f}},$$

$$\displaystyle|S_{11}+S_{12}|\leq\frac{\mu}{12}|(\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\sigma\(}}\)},\mbox{\boldmath\({\delta}^{{\bf u}}\)})|^{2}_{\mathcal{A}}+\frac{g}{8}|(\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\omega\(}}\)},\mbox{ \({\delta}^{\phi}\)})|^{2}_{\mathcal{B}}+Ch^{2k_{1}+1}|{\bf u}|^{2}_{k_{1}+1,\Omega_{f}}+Ch^{2k_{2}+1}|\phi|^{2}_{k_{2}+1,\Omega_{p}}.$$

Next, we bound the trilinear terms using (3.1), (4.28), (4.31), and (5.17) and obtain

$$\displaystyle|S_{13}| \displaystyle=\Big|-\sum_{E\in\mathcal{E}_{fh}}\int_{E}(\nabla\cdot\mbox{\boldmath\({\delta}^{{\bf u}}\)}){\bf u}\cdot\mbox{\boldmath\({\delta}^{{\bf u}}\)}{d{\bf x}}-\sum_{E\in\mathcal{E}_{fh}}\int_{E}{\bf u}\cdot(\mbox{\boldmath\({\delta}^{{\bf u}}\)}\cdot\nabla)\mbox{\boldmath\({\delta}^{{\bf u}}\)}{d{\bf x}}+\sum_{e\subset\Gamma_{f}^{+}\cup\Gamma_{fh}}\int_{e}\bigg(\mbox{\boldmath\({\delta}^{{\bf u}}\)}\cdot{\bf n}\{{\bf u}\}$$

$$\displaystyle-\frac{1}{2}|\mbox{\boldmath\({\delta}^{{\bf u}}\)}\cdot{\bf n}|({\bf u}^{ext}-{\bf u})\bigg):\underline{[\mbox{\boldmath\({\delta}^{{\bf u}}\)}]}\,ds\Big|\leq d_{1}d_{2}\|\textbf{D}({\bf u})\|_{L^{2}(\Omega_{f})}\|\mbox{\boldmath\({\delta}^{{\bf u}}\)}\|^{2}_{{\bf X}_{h}}\leq\frac{\mu}{4}|(\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\sigma\(}}\)},\mbox{\boldmath\({\delta}^{{\bf u}}\)})|^{2}_{\mathcal{A}},$$

$$\displaystyle|S_{14}| \displaystyle\leq\frac{\mu}{4}|(\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\sigma\(}}\)},\mbox{\boldmath\({\delta}^{{\bf u}}\)})|^{2}_{\mathcal{A}}.$$

Also, the rest of the trilinear terms can be bounded using (4.42) along with Young’s inequality as

$$\displaystyle|S_{15}|+|S_{16}|\leq\frac{\mu}{12}|(\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\sigma\(}}\)},\mbox{\boldmath\({\delta}^{{\bf u}}\)})|^{2}_{\mathcal{A}}+Ch^{2k_{1}}|{\bf u}|^{2}_{k_{1}+1,\Omega_{f}}.$$

Incorporating all the values in (5.20), we obtain

$$\displaystyle\mu|(\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\sigma\(}}\)},\mbox{\boldmath\({\delta}^{{\bf u}}\)})|^{2}_{\mathcal{A}}+g|(\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\omega\(}}\)},\mbox{ \({\delta}^{\phi}\)})|^{2}_{\mathcal{B}}+\frac{1}{G}\|\mbox{\boldmath\({\delta}^{{\bf u}}\)}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma}\|^{2}_{L^{2}(\Gamma)}\leq C(h^{2k_{1}}(|{\bf u}|^{2}_{k_{1}+1,\Omega_{f}}+|p|^{2}_{k_{1},\Omega_{f}})+h^{2k_{2}}|\phi|^{2}_{k_{2}+1,\Omega_{p}}).$$

Since $\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{O}_{fh}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}}_{L^{2}(\Omega_{f})}=\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}}+\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\sigma\(}}\)}$, ${\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u}={\bf u}-\mbox{\boldmath\(\textbf{P}_{h}^{{\bf u}}\)}{\bf u}+\mbox{\boldmath\({\delta}^{{\bf u}}\)}$, $\mbox{\boldmath\(\omega\)}-\mbox{\boldmath\(\textbf{O}_{ph}^{\mbox{\boldmath\)\omega\(}}\)}\mbox{\boldmath\(\omega\)}=\mbox{\boldmath\(\omega\)}-\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\omega\(}}\)}\mbox{\boldmath\(\omega\)}+\mbox{\boldmath\({\delta}^{\mbox{\boldmath\)\omega\(}}\)}$, and $\phi-\mbox{ \(O_{ph}^{\phi}\)}\phi=\phi-\mbox{ \(P_{h}^{\phi}\)}\phi+\mbox{ \({\delta}^{\phi}\)}$, using approximation properties (4.22), (5.5), (5.6), and (5.8), we complete the following energy norm estimate:

$$\displaystyle|(\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{O}_{fh}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}},{\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u})|^{2}_{\mathcal{A}}+|(\mbox{\boldmath\(\omega\)}-\mbox{\boldmath\(\textbf{O}_{ph}^{\mbox{\boldmath\)\omega\(}}\)}\mbox{\boldmath\(\omega\)},\phi-\mbox{ \(O_{ph}^{\phi}\)}\phi)|^{2}_{\mathcal{B}}\leq C \displaystyle(h^{2k_{1}}(|{\bf u}|^{2}_{k_{1}+1,\Omega_{f}}+|p|^{2}_{k_{1},\Omega_{f}})+h^{2k_{2}}|\phi|^{2}_{k_{2}+1,\Omega_{p}}).$$

For the $L^{2}$-norm estimate, we apply the Aubin-Nitsche duality argument. Given $\textbf{g}_{1}\in{\bf L}^{2}(\Omega_{f})$, $g_{2}\in L^{2}(\Omega_{p})$, the solution $({\bf z},s,\varrho)$ satisfies the following dual problem:

$$\displaystyle\nabla\cdot(2\mu\textbf{D}({\bf z})-s{\bf I})-\nabla\cdot({\bf z}\otimes{\bf u})+(\nabla{\bf u})^{T}{\bf z} \displaystyle=\textbf{g}_{1},~~\mbox{in}~\Omega_{f},$$

$$\displaystyle\nabla\cdot{\bf z} \displaystyle=0,~~\mbox{in}~\Omega_{f},$$

$$\displaystyle-\nabla\cdot({\bf K}\nabla\varrho) \displaystyle=g_{2}~~\mbox{in}~~\Omega_{p}.$$

The boundary and interface conditions are the same as in the original problem. Observe that the two trilinear terms in the dual problem are bounded for a sufficiently large $\mu$, and the regularity assumption in (A1). Now following the argument in [5, pp. 3332], we may assume that the solution of the dual problem satisfies the following regularity result:

$$\displaystyle\bigg(\|{\bf z}\|^{2}_{2,\Omega_{f}}+\|\varrho\|^{2}_{2,\Omega_{p}}\bigg)^{\frac{1}{2}}+\|s\|_{1,\Omega_{f}}\leq\|\textbf{g}_{1}\|_{L^{2}(\Omega_{f})}+\|g_{2}\|_{L^{2}(\Omega_{p})}.$$

Now, we set $\underline{\mbox{\boldmath\(\lambda\)}}=-\textbf{D}({\bf z})$ and $\mbox{\boldmath\(\beta\)}=-{\bf K}\nabla\varrho$ in the above equations. Then, multiplying the resulting equations by the test functions $(\underline{\mbox{\boldmath\(\tau\)}},{\bf v},q,{\bf w},\psi)\in\underline{{\bf Y}}\times{\bf X}\times M_{f}\times\textbf{W}\times M_{p}$ and integrating over the domains $\Omega_{f}$ and $\Omega_{p}$, we obtain the following mixed variational formulation: find $(\underline{\mbox{\boldmath\(\lambda\)}},{\bf z},s,{\mbox{\boldmath\(\beta\)}},\varrho)\in\underline{{\bf Y}}\times{\bf V}\times M_{f}\times\textbf{W}\times M_{p}$ such that $\forall(\underline{\mbox{\boldmath\(\tau\)}},{\bf v},q,{\bf w},\psi)\in\underline{{\bf Y}}\times{\bf X}\times M_{f}\times\textbf{W}\times M_{p}$,

$$\displaystyle(\underline{\mbox{\boldmath\(\lambda\)}},\underline{\mbox{\boldmath\(\tau\)}})+(\textbf{D}({\bf z}),\underline{\mbox{\boldmath\(\tau\)}}) \displaystyle=0,$$

$$\displaystyle-2\mu(\underline{\mbox{\boldmath\(\lambda\)}},\textbf{D}({\bf v}))-({\bf u}\cdot\nabla{\bf v},{\bf z})-({\bf v}\cdot\nabla{\bf u},{\bf z})-(s,\nabla\cdot{\bf v}) \displaystyle+\frac{1}{G}({\bf z}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma},{\bf v}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma})_{\Gamma}+g(\phi,{\bf v}\cdot{\bf n}_{\Gamma})_{\Gamma}=({\textbf{g}}_{1},{\bf v})_{\Omega_{f}},$$

$$\displaystyle{\bf K}^{-1}(\mbox{\boldmath\(\beta\)},{{\bf w}}) \displaystyle=-(\nabla\varrho,{{\bf w}}){,}$$

$$\displaystyle-g(\mbox{\boldmath\(\beta\)},\nabla\psi)-g({\bf z}\cdot{\bf n}_{\Gamma},\psi)_{\Gamma} \displaystyle=g(g_{2},\psi)_{\Omega_{p}}.$$

Due to consistency, one can rewrite the above problem as follows:

$$\displaystyle a_{NS}(\underline{\mbox{\boldmath\(\lambda\)}},\underline{\mbox{\boldmath\(\tau\)}})-b_{NS}({\bf z},\underline{\mbox{\boldmath\(\tau\)}}) \displaystyle=0,$$

$$\displaystyle b_{NS}({\bf v},\underline{\mbox{\boldmath\(\lambda\)}})+c_{NS}({\bf v},{\bf z})+O_{NS}({\bf u},{\bf v},{\bf z})+O_{NS}({\bf v},{\bf u},{\bf z})+\frac{1}{G}({\bf v}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma},{\bf z}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma})_{{\Gamma}} \displaystyle+d_{NS}({\bf v},s)+g({\bf v}\cdot{{\bf n}_{\Gamma}},\varrho)_{{\Gamma}}=(\textbf{g}_{1},{\bf v})_{{\Omega}},$$

$$\displaystyle a_{D}({\mbox{\boldmath\(\beta\)}},{\bf w})-b_{D}(\varrho,{\bf w}) \displaystyle=0,$$

$$\displaystyle b_{D}(\psi,{\mbox{\boldmath\(\beta\)}})+c_{D}(\psi,\varrho)-g(\psi,{\bf z}\cdot{\bf n}_{\Gamma})_{{\Gamma}} \displaystyle=g(g_{2},\psi_{h})_{{\Omega}}.$$

Allowing $\textbf{g}_{1}={\bf u}-{\bf O}_{fh}{\bf u}$, $g_{2}=O_{ph}\phi-\phi$, we put $\underline{\mbox{\boldmath\(\tau\)}}=\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{O}_{fh}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}},\,\,{\bf v}={\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u},\,\,{{\bf w}}={\mbox{\boldmath\(\omega\)}}-\mbox{\boldmath\(\textbf{O}_{ph}^{\mbox{\boldmath\)\omega\(}}\)}{\mbox{\boldmath\(\omega\)}},\,\,\psi=\mbox{ \(O_{ph}^{\phi}\)}\phi-\phi$ in the above equations. We then subtract the resulting equations from (5.13)-(5.16) after setting ${\underline{\mbox{\boldmath\(\tau\)}}_{h}}=\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\lambda\)}}$, ${\bf v}_{h}=\mbox{\boldmath\(\textbf{P}_{h}^{{\bf u}}\)}{\bf z}$, ${{\bf w}}_{h}=\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\omega\(}}\)}\mbox{\boldmath\(\beta\)}$, and $\psi_{h}=-\mbox{ \(P_{h}^{\phi}\)}\varrho$ to obtain

$$\displaystyle\|{\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u}\|^{2}_{L^{2}(\Omega_{f})}+\|\mbox{ \(O_{ph}^{\phi}\)}\phi-\phi\|^{2}_{L^{p}(\Omega_{p})}=a_{NS}(\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{O}_{fh}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}},\underline{\mbox{\boldmath\(\lambda\)}}-\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\lambda\)}})-b_{NS}(\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{O}_{fh}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}},{\bf z}-\mbox{\boldmath\(\textbf{P}_{h}^{{\bf u}}\)}{\bf z})$$

$$\displaystyle\,\,\,+b_{NS}(\underline{\mbox{\boldmath\(\lambda\)}}-\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\lambda\)}},{\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u})+c_{NS}({\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u},{\bf z}-\mbox{\boldmath\(\textbf{P}_{h}^{{\bf u}}\)}{\bf z})+d_{NS}({\bf z}-\mbox{\boldmath\(\textbf{P}_{h}^{{\bf u}}\)}{\bf z},p-r_{h}p)-d_{NS}({\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u},s)$$

$$\displaystyle\,\,\,\,\,+O_{NS}({\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u},{\bf u},{\bf z}-\mbox{\boldmath\(\textbf{P}_{h}^{{\bf u}}\)}{\bf z})+O_{NS}({\bf u},{\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u},{\bf z}-\mbox{\boldmath\(\textbf{P}_{h}^{{\bf u}}\)}{\bf z})+({\frac{1}{G}}(({\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u})\cdot\mbox{\boldmath\(\tau\)}_{\Gamma}),({\bf z}-\mbox{\boldmath\(\textbf{P}_{h}^{{\bf u}}\)}{\bf z})\cdot\mbox{\boldmath\(\tau\)}_{\Gamma})_{{\Gamma}}$$

$$\displaystyle\,\,\,\,\,+g(({\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u})\cdot{{\bf n}_{\Gamma}},\varrho-\mbox{ \(P_{h}^{\phi}\)}\varrho)_{{\Gamma}}+g(\phi-\mbox{ \(O_{ph}^{\phi}\)}\phi,({\bf z}-\mbox{\boldmath\(\textbf{P}_{h}^{{\bf u}}\)}{\bf z})\cdot{\bf n}_{\Gamma})_{{\Gamma}}+a_{D}(\mbox{\boldmath\(\omega\)}-\mbox{\boldmath\(\textbf{O}_{ph}^{\mbox{\boldmath\)\omega\(}}\)}\mbox{\boldmath\(\omega\)},\mbox{\boldmath\(\textbf{P}_{h}^{\mbox{\boldmath\)\omega\(}}\)}{\mbox{\boldmath\(\beta\)}}-{\mbox{\boldmath\(\beta\)}})$$

$$\displaystyle\,\,\,\,\,+b_{D}(\mbox{\boldmath\(\omega\)}-\mbox{\boldmath\(\textbf{O}_{ph}^{\mbox{\boldmath\)\omega\(}}\)}\mbox{\boldmath\(\omega\)},\varrho-\mbox{ \(P_{h}^{\phi}\)}\varrho)-gb_{D}(\phi-\mbox{ \(O_{ph}^{\phi}\)}\phi,\mbox{ \(P_{h}^{\phi}\)}{\mbox{\boldmath\(\beta\)}}-{\mbox{\boldmath\(\beta\)}})-gc_{D}(\phi-\mbox{ \(O_{ph}^{\phi}\)}\phi,\mbox{ \(P_{h}^{\phi}\)}\varrho-\varrho).$$

Here, we have used the fact $[{\bf z}]=0$ in the fifth term of the right side of (5.22). Similar to the terms on the right-hand side of (5.20), we can bound all the terms except the sixth one. Using the definition of ${\bf Z}_{h}$ and using standard inequalities with the projection properties (4.20) and (5.5), one finds

$$\displaystyle|d_{NS}({\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u},s)|=|d_{NS}({\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u},s-r_{h}s)|=|d_{NS}({\bf u}-\mbox{\boldmath\(\textbf{P}_{h}^{{\bf u}}\)}{\bf u},s-r_{h}s)+(\mbox{\boldmath\(\textbf{P}_{h}^{{\bf u}}\)}{\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u},s-r_{h}s)|$$

$$\displaystyle\leq\frac{1}{16}\|{\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u}\|^{2}_{L^{2}(\Omega_{f})}+\frac{1}{10}\|\mbox{ \(O_{ph}^{\phi}\)}\phi-\phi\|^{2}_{L^{p}(\Omega_{p})}+Ch^{2k_{1}+2}(|{\bf u}|^{2}_{k_{1}+1,\Omega_{f}}+|p|^{2}_{k_{1},\Omega_{f}})).$$

Incorporating the resulting inequalities in (5.22), we complete the estimate (5.18). Repeating the above set of arguments, we arrive at the estimate (5.19) involving $({\bf u}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u})_{t}$, $((\underline{\mbox{\boldmath\(\sigma\)}}-\mbox{\boldmath\(\textbf{O}_{fh}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}})_{t}$, $(\phi-\mbox{ \(O_{ph}^{\phi}\)}\phi)_{t}$, and $(({\mbox{\boldmath\(\omega\)}}-\mbox{\boldmath\(\textbf{O}_{ph}^{\mbox{\boldmath\)\omega\(}}\)}{\mbox{\boldmath\(\omega\)}})_{t}$. This completes the proof. ∎

## 6 Error Analysis

This section deals with the error bounds of the fully discrete scheme. The stress tensor, NS velocity, Darcy velocity, and piezometric head errors are denoted by ${\underline{{\bf e}}^{i}_{\mbox{\boldmath\(\sigma\)}}}=\underline{\mbox{\boldmath\(\sigma\)}}-{\underline{\mbox{\boldmath\(\Sigma\)}}_{h}^{i}}$, ${\bf e}_{{\bf u}}^{i}={\bf u}-{\bf U}_{h}^{i}$, ${\bf e}_{\mbox{\boldmath\(\omega\)}}^{i}=\mbox{\boldmath\(\omega\)}^{i}-{{\bf Q}}_{h}^{i}$, and $e_{\phi}^{i}=\phi^{i}-{\Phi}_{h}^{i}$ for $i=1,2,\cdots,N$, respectively. Due to consistency of the scheme (4.11)-(4.15), we observe that the weak solution $(\underline{\mbox{\boldmath\(\sigma\)}},{\bf u},p,\mbox{\boldmath\(\omega\)},\phi)$ satisfies (4.12) and (4.15) with $\partial_{t}{\bf U}_{h}^{i}$ and $\partial_{t}\Phi_{h}^{i}$ replaced by ${\bf u}_{t}^{i}$ and $\phi_{t}^{i}$ at $t=t_{i}$. Therefore, subtracting (4.16)-(4.19) from the resulting equations, we obtain the error equation such that

$$\displaystyle\hskip 9.24994pt\hskip 9.24994pta_{NS}({\underline{{\bf e}}^{i}_{\mbox{\boldmath\(\sigma\)}}},{\underline{\mbox{\boldmath\(\tau\)}}_{h}})+b_{NS}({\bf e}_{{\bf u}}^{i},{\underline{\mbox{\boldmath\(\tau\)}}_{h}})=0,$$

$$\displaystyle(\partial_{t}{\bf e}_{{\bf u}}^{i},{\bf v}_{h})- \displaystyle b_{NS}({\bf v}_{h},{\underline{{\bf e}}^{i}_{\mbox{\boldmath\(\sigma\)}}})+c_{NS}({\bf e}_{{\bf u}}^{i},{\bf v}_{h})+O_{NS}({\bf u}^{i},{\bf u}^{i},{\bf v}_{h})-O_{NS}(\boldsymbol{\mathcal{P}}{\bf U}_{h}^{i-1},{\bf U}_{h}^{i},{\bf v}_{h})$$

$$\displaystyle+\frac{1}{G}({\bf e}_{{\bf u}}^{i}\cdot \displaystyle\mbox{\boldmath\(\tau\)}_{\Gamma},{\bf v}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma})_{{\Gamma}}+g(e_{\phi}^{i},{\bf v}_{h}\cdot{{\bf n}_{\Gamma}})_{{\Gamma}}+d_{NS}({\bf v}_{h},p^{i})=(\partial_{t}{\bf u}^{i}-{\bf u}_{t}^{i},{\bf v}_{h})_{{\Omega}_{f}},$$

$$\displaystyle\hskip 9.24994pt\hskip 9.24994pta_{D}({\bf e}_{\mbox{\boldmath\(\omega\)}}^{i},{{\bf w}}_{h})-b_{D}(e_{\phi}^{i},{{\bf w}}_{h})=0,$$

$$\displaystyle gS_{0}(\partial_{t}e_{\phi}^{i},\psi_{h}) \displaystyle+b_{D}(\psi_{h},{\bf e}_{\mbox{\boldmath\(\omega\)}}^{i})+c_{D}(e_{\phi}^{i},\psi_{h})-g({\bf e}_{{\bf u}}^{i}\cdot{\bf n}_{\Gamma},\psi_{h})_{{\Gamma}}=gS_{0}(\partial_{t}\phi^{i}-\phi_{t}^{i},\psi_{h})_{{\Omega}_{p}},$$

for all $(\underline{\mbox{\boldmath\(\tau\)}}_{h},{\bf v}_{h},q_{h},{\bf w}_{h})\in(\underline{{\bf Y}}_{h},{\bf Z}_{h},M_{fh},{\bf W}_{h})$.

We observe that the error due to the first-order approximation of the derivative for any function $\nu(t)$ is

$$\displaystyle(\partial_{t}\nu^{i},v)-(\nu_{t}^{i},v)=-\frac{1}{\Delta t}\int_{t_{i}-1}^{t_{i}}(s-t_{i-1})(\nu_{ss}(s),v)ds,$$

where $\nu_{t}^{i}=\nu_{t}(x_{i})$. First, we split the errors as

$$\displaystyle{\underline{{\bf e}}^{i}_{\mbox{\boldmath\(\sigma\)}}} \displaystyle=\underline{\mbox{\boldmath\(\sigma\)}}-\textbf{P}_{h}^{\mbox{\boldmath\(\sigma\)}}\underline{\mbox{\boldmath\(\sigma\)}}^{i}+\textbf{P}_{h}^{\mbox{\boldmath\(\sigma\)}}\underline{\mbox{\boldmath\(\sigma\)}}^{i}-{\underline{\mbox{\boldmath\(\Sigma\)}}_{h}^{i}}={\mbox{\boldmath\(\underline{\mbox{\boldmath\)\zeta\(}}^{\mbox{\boldmath\)\sigma\(}i}\)}}+{\mbox{\boldmath\(\underline{\chi}^{\mbox{\boldmath\)\sigma\(}i}\)}},\hskip 9.24994pt{\bf e}_{{\bf u}}^{i}={\bf u}^{i}-\textbf{P}_{h}^{{\bf u}}{\bf u}^{i}-\textbf{P}_{h}^{{\bf u}}{\bf u}^{i}-{\bf U}_{h}^{i}={\mbox{\boldmath\(\mbox{\boldmath\)\zeta\(}^{{\bf u}i}\)}}+{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}},$$

$$\displaystyle{\bf e}_{\mbox{\boldmath\(\omega\)}}^{i} \displaystyle=\mbox{\boldmath\(\omega\)}^{i}-\textbf{P}_{h}^{\mbox{\boldmath\(\omega\)}}\mbox{\boldmath\(\omega\)}^{i}+\textbf{P}_{h}^{\mbox{\boldmath\(\omega\)}}\mbox{\boldmath\(\omega\)}^{i}-{{\bf Q}}_{h}^{i}=\mbox{\boldmath\(\mbox{\boldmath\)\zeta\(}^{\mbox{\boldmath\)\omega\(}i}\)}+\mbox{\boldmath\({\mbox{\boldmath\)\chi\(}}^{\mbox{\boldmath\)\omega\(}i}\)},\hskip 9.24994pte_{\phi}^{i}=\phi^{i}-P_{h}^{\phi}\phi^{i}+P_{h}^{\phi}\phi^{i}-\Phi_{h}^{i}={\mbox{ \(\zeta^{\phi i}\)}}+\mbox{\({\chi}^{\phi i}\)}.$$

By means of the split in the errors, we rewrite the error equations (6.1)-(6.4) as

$$\left.\begin{aligned} &\hskip 9.24994pt\hskip 9.24994pta_{NS}({\mbox{\boldmath\(\underline{\chi}^{\mbox{\boldmath\)\sigma\(}i}\)}},{\underline{\mbox{\boldmath\(\tau\)}}_{h}})+b_{NS}({\mbox{\boldmath\({\chi}^{{\bf u}i}\)}},{\underline{\mbox{\boldmath\(\tau\)}}_{h}})=-a_{NS}({\underline{\boldsymbol{\zeta}}_{fh}^{\mbox{\boldmath\(\sigma\)}i}},{\underline{\mbox{\boldmath\(\tau\)}}_{h}})-b_{NS}({\mbox{\boldmath\(\mbox{\boldmath\)\zeta\(}^{{\bf u}i}\)}},\underline{\mbox{\boldmath\(\tau\)}}_{h}),\\ (\partial_{t}{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}},{\bf v}_{h})-&b_{NS}({\bf v}_{h},{{\mbox{\boldmath\(\underline{\chi}^{\mbox{\boldmath\)\sigma\(}i}\)}}})+c_{NS}({\mbox{\boldmath\({\chi}^{{\bf u}i}\)}},{\bf v}_{h})+O_{NS}({\bf u}^{i},{\bf u}^{i},{\bf v}_{h})-O_{NS}(\boldsymbol{\mathcal{P}}{\bf U}_{h}^{i-1},{\bf U}_{h}^{i},{\bf v}_{h})\\ +\frac{1}{G}({\mbox{\boldmath\({\chi}^{{\bf u}i}\)}}\cdot&\mbox{\boldmath\(\tau\)}_{\Gamma},{\bf v}_{h}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma})_{{\Gamma}}+g(\mbox{\({\chi}^{\phi}\)},{\bf v}_{h}\cdot{{\bf n}_{\Gamma}})_{{\Gamma}}=(\partial_{t}{\bf u}^{i}-{\bf u}_{t}^{i},{\bf v}_{h})-(\partial_{t}{\mbox{\boldmath\(\mbox{\boldmath\)\zeta\(}^{{\bf u}i}\)}},{\bf v}_{h})+b_{NS}({\bf v}_{h},{{\mbox{\boldmath\(\underline{\mbox{\boldmath\)\zeta\(}}^{\mbox{\boldmath\)\sigma\(}i}\)}}})\\ &\hskip 9.24994pt\hskip 9.24994pt-c_{NS}({\mbox{\boldmath\(\mbox{\boldmath\)\zeta\(}^{{\bf u}i}\)}},{\bf v}_{h})-\frac{1}{G}({\mbox{\boldmath\(\mbox{\boldmath\)\zeta\(}^{{\bf u}i}\)}}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma},{\bf v}_{h}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma})_{{\Gamma}}-g({\mbox{ \(\zeta^{\phi i}\)}},{\bf v}_{h}\cdot{{\bf n}_{\Gamma}})_{{\Gamma}}-d_{NS}({\bf v}_{h},p^{i}),\\ &\hskip 9.24994pt\hskip 9.24994pta_{D}(\mbox{\boldmath\({\mbox{\boldmath\)\chi\(}}^{\mbox{\boldmath\)\omega\(}i}\)},{{\bf w}}_{h})-b_{D}(\mbox{\({\chi}^{\phi i}\)},{{\bf w}}_{h})=-a_{D}(\mbox{\boldmath\(\mbox{\boldmath\)\zeta\(}^{\mbox{\boldmath\)\omega\(}i}\)},{{\bf w}}_{h})+b_{D}({\mbox{ \(\zeta^{\phi i}\)}},{{\bf w}}_{h}),\\ gS_{0}(\partial_{t}\mbox{\({\chi}^{\phi i}\)},\psi_{h})&+b_{D}(\psi_{h},\mbox{\boldmath\({\mbox{\boldmath\)\chi\(}}^{\mbox{\boldmath\)\omega\(}i}\)})+c_{D}(\mbox{\({\chi}^{\phi i}\)},\psi_{h})-g({\mbox{\boldmath\({\chi}^{{\bf u}i}\)}}\cdot{\bf n}_{\Gamma},\psi_{h})_{{\Gamma}}=gS_{0}(\partial_{t}\phi^{i}-\phi_{t}^{i},\psi_{h})\\ &\hskip 9.24994pt\hskip 9.24994pt-gS_{0}(\partial_{t}{\mbox{ \(\zeta^{\phi i}\)}},\psi_{h})-b_{D}(\psi_{h},\mbox{\boldmath\(\mbox{\boldmath\)\zeta\(}^{\mbox{\boldmath\)\omega\(}i}\)})-c_{D}({\mbox{ \(\zeta^{\phi i}\)}},\psi_{h})+g({\mbox{\boldmath\(\mbox{\boldmath\)\zeta\(}^{{\bf u}i}\)}}\cdot{\bf n}_{\Gamma},\psi_{h})_{{\Gamma}},\end{aligned}\right\}$$

for all $(\underline{\mbox{\boldmath\(\tau\)}}_{h},{\bf v}_{h},q_{h},{\bf w}_{h})\in(\underline{{\bf Y}}_{h},{\bf Z}_{h},M_{fh},{\bf W}_{h})$.

Now, we are going to state one of the main results of our work. The next theorem gives the optimal error estimates for velocity, stress tensor, piezometric head, and Darcy velocity in the energy norm. Additionally, we take note of the fact that henceforth the positive constant $K_{T}$, which depends exponentially on time but is independent of $h$ and $E$, will be used instead of the constant $C$ in the subsequent analysis.

###### Theorem 6.1.

Let the assumption $(\textbf{A}\textbf{1})$ and the hypothesis of Lemma 4.14 be satisfied. Furthermore, assume that the initial values of the discrete velocity and piezometric head are ${\bf U}_{h}^{0}={\bf P}_{h}{\bf u}_{0}$ and $\Phi_{h}^{0}=L_{h}\phi_{0}$, respectively. Then, for $K_{T}>0$, the errors satisfy

$$\displaystyle\|{\bf e}_{{\bf u}}^{n}\|^{2}_{L^{2}(\Omega_{f})}+gS_{0}\|e_{\phi}^{n}\|^{2}_{L^{2}(\Omega_{p})}+\mu e^{-2\alpha t_{n}}\Delta t\sum_{i=1}^{n} \displaystyle e^{2\alpha t_{n}}|({\underline{{\bf e}}^{i}_{\mbox{\boldmath\(\sigma\)}}},{\bf e}_{{\bf u}}^{i})|^{2}_{\mathcal{A}}+gC_{4}e^{-2\alpha t_{n}}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{n}}|({\bf e}_{{\bf Q}}^{i},e_{\phi}^{i})|^{2}_{\mathcal{B}}$$

$$\displaystyle+e^{-2\alpha t_{n}}\frac{\Delta t}{G}\sum_{i=1}^{n}e^{2\alpha t_{n}}\|{\bf e}_{{\bf u}}^{i}\cdot\mbox{\boldmath\(\tau\)}\|^{2}_{L^{2}(\Gamma)} \displaystyle\leq K_{T}(h^{2k_{1}}+h^{2k_{2}}+\Delta t^{2}).$$

###### Proof.

We now choose ${\underline{\mbox{\boldmath\(\tau\)}_{h}}}=2\mu{\underline{\boldsymbol{\chi}}^{\mbox{\boldmath\(\sigma\)}i}}$, ${\bf v}_{h}={\boldsymbol{\chi}^{{\bf u}i}}$, ${{\bf w}}_{h}=g{\boldsymbol{\chi}^{\mbox{\boldmath\(\omega\)}i}}$, and $\psi_{h}={\chi^{\phi i}}$, respectively, in (6.6) and add the resulting equations. Next, we observe that

$$\displaystyle(\partial_{t}{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}},{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})\geq\frac{1}{2}\partial_{t}\|{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}}\|^{2}_{L^{2}(\Omega_{f})},\hskip 9.24994pt(\partial_{t}\mbox{\({\chi}^{\phi i}\)},\mbox{\({\chi}^{\phi i}\)})\geq\frac{1}{2}\partial_{t}\|\mbox{\({\chi}^{\phi i}\)}\|^{2}_{L^{2}(\Omega_{p})}.$$

Next, an application of (6.5) with standard inequalities leads to

$$\displaystyle|(\partial_{t}{\bf u}^{i}-{\bf u}_{t}^{i},{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})| \displaystyle\leq\frac{\mu}{18}|({\mbox{\boldmath\(\underline{\chi}^{\mbox{\boldmath\)\sigma\(}i}\)}},{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})|^{2}_{\mathcal{A}}+C\Delta t\int_{t_{i-1}}^{t_{i}}\|{\bf u}_{tt}\|^{2}_{L^{2}(\Omega_{f})}ds,$$

$$\displaystyle|(\partial_{t}\phi^{i}-\phi_{t}^{i},\mbox{\({\chi}^{\phi i}\)})| \displaystyle\leq\frac{g}{10}|(\mbox{\boldmath\({\mbox{\boldmath\)\chi\(}}^{\mbox{\boldmath\)\omega\(}i}\)},\mbox{\({\chi}^{\phi i}\)})|^{2}_{\mathcal{B}}+C\Delta t\int_{t_{i-1}}^{t_{i}}\|\phi_{tt}\|^{2}_{L^{2}(\Omega_{p})}ds.$$

Since $\partial_{t}{\mbox{\boldmath\(\mbox{\boldmath\)\zeta\(}^{{\bf u}i}\)}}=\frac{1}{\Delta t}\int_{t_{i-1}}^{t_{i}}\frac{\partial}{\partial t}({\mbox{\boldmath\(\mbox{\boldmath\)\zeta\(}^{{\bf u}i}\)}}(s))ds$, applying (5.5) and the standard inequalities, we obtain

$$\displaystyle|A_{3}| \displaystyle=\Big|\frac{1}{\Delta t}\int_{t_{i-1}}^{t_{i}}(\frac{\partial}{\partial t}({\mbox{\boldmath\(\mbox{\boldmath\)\zeta\(}^{{\bf u}i}\)}}(s)),{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})ds\Big|\leq\frac{\mu}{18}|({\mbox{\boldmath\(\underline{\chi}^{\mbox{\boldmath\)\sigma\(}i}\)}},{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})|^{2}_{\mathcal{A}}+C\frac{h^{2k_{1}}}{\Delta t}|{\bf u}_{t}|^{2}_{L^{2}(t_{i-1},t_{i};H^{k_{1}}(\Omega_{f}))},$$

$$\displaystyle|A_{4}| \displaystyle=\Big|\frac{1}{\Delta t}\int_{t_{i-1}}^{t_{i}}(\frac{\partial}{\partial t}({\mbox{ \(\zeta^{\phi i}\)}}(s)),\mbox{\({\chi}^{\phi i}\)})ds\Big|\leq\frac{g}{10}|(\mbox{\boldmath\({\mbox{\boldmath\)\chi\(}}^{\mbox{\boldmath\)\omega\(}i}\)},\mbox{\({\chi}^{\phi i}\)})|^{2}_{\mathcal{B}}+C\frac{h^{2k_{2}}}{\Delta t}|\phi_{t}|^{2}_{L^{2}(t_{i-1},t_{i};H^{k_{2}}(\Omega_{p}))}.$$

The bilinear terms and the interface terms can be estimated similarly, as shown in Lemma 5.3.

Incorporating all the above bounds, multiplying by $\Delta te^{2\alpha t_{i}}$, and finally summing the resulting inequality from $i=1\,\,\text{to}\,\,n~(\leq N)$, we arrive at

$$\displaystyle e^{2\alpha t_{n}}\|{\boldsymbol{\chi}}_{fh}^{{\bf u}n}\|^{2}_{L^{2}(\Omega_{f})}+gS_{0}e^{2\alpha t_{n}}\|\chi_{ph}^{\phi n}\|^{2}_{L^{2}(\Omega_{p})}+\mu\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|({{\mbox{\boldmath\(\underline{\chi}^{\mbox{\boldmath\)\sigma\(}i}\)}}},{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})|^{2}_{\mathcal{A}}+g\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|({\mbox{\boldmath\({\mbox{\boldmath\)\chi\(}}^{\mbox{\boldmath\)\omega\(}i}\)}},\mbox{\({\chi}^{\phi i}\)})|^{2}_{\mathcal{B}}+\frac{\Delta t}{{G}}\sum_{i=1}^{n}e^{2\alpha t_{i}}\|{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}}\cdot\mbox{\boldmath\(\tau\)}_{\gamma}\|^{2}_{L^{2}(\Gamma)}$$

$$\displaystyle\,\,\leq C{\Delta t}\big(\sum_{i=1}^{n}e^{2\alpha t_{i}}\|{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}}\|^{2}_{L^{2}(\Omega_{f})}+gS_{0}\sum_{i=1}^{n}e^{2\alpha t_{i}}\|\mbox{\({\chi}^{\phi i}\)}\|^{2}_{L^{2}(\Omega_{p})}\big)+\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\bigg(\sum_{m=1}^{5}T_{m}\bigg)+C(h^{2k_{1}}+h^{2k_{2}})e^{2\alpha t_{n}}+C{\Delta t}^{2}e^{2\alpha t_{n+1}}\,.$$

Note that the $T_{1},\cdot\cdot\cdot,T_{5}$ appearing above are the trilinear terms, once we rewrite them as follows:

$$\displaystyle O_{NS}(\boldsymbol{\mathcal{P}}{\bf U}_{h}^{i-1},{\bf U}_{h}^{i},{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})-O_{NS}({\bf u}^{i},{\bf u}^{i},{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})=-O_{NS}(\boldsymbol{\mathcal{P}}{\bf U}_{h}^{i-1},{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}},{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})-O_{NS}(\boldsymbol{\mathcal{P}}{\bf U}_{h}^{i-1},{\mbox{\boldmath\(\mbox{\boldmath\)\zeta\(}^{{\bf u}i}\)}},{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})$$

$$\displaystyle+O_{NS}(\boldsymbol{\mathcal{P}}{\bf U}_{h}^{i-1}-\bar{{\bf U}}_{h}^{i-1},{\bf u}^{i},{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})+O_{NS}(\bar{{\bf U}}_{h}^{i-1}-{\bf u}^{i-1},{\bf u}^{i},{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})+O_{NS}({\bf u}^{i-1}-{\bf u}^{i},{\bf u}^{i},{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}}){=\sum_{m=1}^{5}T_{m}.}$$

In obtaining (6.7), we have made use of the following facts: (i) Since $\mbox{\boldmath\(\chi\)}_{fh}^{{\bf u}0}={\bf U}_{h}^{0}-\textbf{P}_{h}^{{\bf u}}{\bf u}_{0}=0$, we have

$$\displaystyle\sum_{i=1}^{n}\Delta te^{2\alpha t_{i}}\partial_{t}\|{\boldsymbol{\chi}_{fh}^{{\bf u}i}}\|^{2}_{L^{2}(\Omega_{f})} \displaystyle=e^{2\alpha t_{n}}\|{\boldsymbol{\chi}_{fh}^{{\bf u}n}}\|^{2}_{L^{2}(\Omega_{f})}-\sum_{i=1}^{n-1}(e^{2\alpha\Delta t}-1)e^{2\alpha t_{i}}\|{\boldsymbol{\chi}_{fh}^{{\bf u}i}}\|^{2}_{L^{2}(\Omega_{f})},$$

(ii) Since $\chi_{ph}^{\phi 0}=\Phi_{h}^{0}-P_{h}^{\phi}\phi_{0}=0$, a similar break for $\partial_{t}\|\mbox{\({\chi}^{\phi i}\)}\|^{2}_{L^{2}(\Omega_{f})}$ as well. (iii) Also, we have applied the fact that $e^{2\alpha\Delta t}-1\leq C(\alpha)\Delta t$.

We now begin to bound the trilinear terms $T_{m}$’s. Using (4.12), (4.33), (4.39) and (4.48), the first trilinear term can be bounded as follows:

$$\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|T_{1}|\leq C_{0}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\|\boldsymbol{\mathcal{P}}{\bf U}_{h}^{i-1}\|_{{\bf X}_{h}}\|{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}}\|_{{\bf X}_{h}}^{2}\leq\frac{\mu}{2}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|({\mbox{\boldmath\(\underline{\chi}^{\mbox{\boldmath\)\sigma\(}i}\)}},{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})|^{2}_{\mathcal{A}}.$$

For the next two terms, applying (4.37), (4.38), (4.28), (4.42), (5.5), and Young’s inequality, we obtain

$$\displaystyle\Delta t\sum_{i=1}^{n} \displaystyle e^{2\alpha t_{i}}|T_{2}|\leq\frac{\mu}{18}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|({{\mbox{\boldmath\(\underline{\chi}^{\mbox{\boldmath\)\sigma\(}i}\)}}},{{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}}})|^{2}_{\mathcal{A}}+C\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\|{\bf u}^{i}\|^{2}_{2,\Omega_{f}}\|\boldsymbol{\chi}_{fh}^{{\bf u}{(i-1)}}\|^{2}_{L^{2}(\Omega_{f})}+C\bigg(\|\boldsymbol{\mbox{\boldmath\(\zeta\)}}_{fh}^{{\bf u}(i-1)}\|_{{\bf X}_{h}}^{2}$$

$$\displaystyle\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt+\|{\bf u}^{i-1}-\bar{{\bf U}}_{h}^{i-1}\|_{{\bf X}_{h}}+\|{\bf u}^{i-1}\|^{2}_{2,\Omega_{f}}\bigg)\|{\mbox{\boldmath\(\mbox{\boldmath\)\zeta\(}^{{\bf u}i}\)}}\|_{{\bf X}_{h}}^{2},$$

$$\displaystyle\Delta t\sum_{i=1}^{n} \displaystyle e^{2\alpha t_{i}}|T_{4}|\leq\frac{\mu}{18}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|({\mbox{\boldmath\(\underline{\chi}^{\mbox{\boldmath\)\sigma\(}i}\)}},{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})|^{2}_{\mathcal{A}}+C\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\|\bar{{\bf U}}_{h}^{i-1}-{\bf u}^{i-1}\|^{2}_{{\bf X}_{h}}.$$

Applying (4.23) and (4.44) along with standard inequalities, we find

$$\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|T_{3}|\leq\frac{\mu}{18}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|({{\mbox{\boldmath\(\underline{\chi}^{\mbox{\boldmath\)\sigma\(}i}\)}}},{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})|^{2}_{\mathcal{A}}+C\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\|{\bf u}^{i}\|^{2}_{2,\Omega_{f}}\Big(\|{\boldsymbol{\chi}}_{fh}^{{\bf u}(i-1)}\|^{2}_{L^{2}(\Omega_{f})}+\|\boldsymbol{\mbox{\boldmath\(\zeta\)}}_{fh}^{{\bf u}(i-1)}\|^{2}_{{\bf X}_{h}}+\|\bar{{\bf U}}_{h}^{i-1}-{\bf u}^{i-1}\|^{2}_{{\bf X}_{h}}\Big).$$

To bound $T_{5}$, we use ${\bf u}^{i}-{\bf u}^{i-1}=\int_{t_{i-1}}^{t_{i}}{\bf u}_{t}(t)\,dt$ and standard inequalities to arrive at

$$\displaystyle\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|T_{5}|\leq\frac{\mu}{18}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|({{\mbox{\boldmath\(\underline{\chi}^{\mbox{\boldmath\)\sigma\(}i}\)}}},{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})|^{2}_{\mathcal{A}}+C\Delta t^{2}\sum_{i=1}^{n}e^{2\alpha t_{i}}\|{\bf u}^{i}\|^{2}_{2,\Omega_{f}}\int_{t_{i-1}}^{t_{i}}\|{\bf u}_{t}\|_{L^{2}(\Omega_{f})}^{2}.$$

Now, applying assumption $(\textbf{A}\textbf{1})$ for the terms appearing in $T_{2}$, $T_{5}$, etc. can be estimated as

$$\displaystyle C{\Delta t}^{2}\sum_{i=1}^{n}e^{2\alpha t_{i}}\|{\bf u}^{i}\|^{2}_{2,\Omega_{f}}\int_{t_{i-1}}^{t_{i}}\|{\bf u}_{t}\|^{2}_{L^{2}(\Omega_{f})}dt\leq C{\Delta t}^{2}\sum_{i=1}^{n}\int_{t_{i-1}}^{t_{i}}e^{2\alpha(t_{i}-s)}e^{2\alpha s}\|{\bf u}_{t}\|^{2}_{L^{2}(\Omega_{f})}dt\leq C{\Delta t}^{2}e^{2\alpha t_{n+1}},$$

$$\displaystyle C\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\|{\mbox{\boldmath\(\mbox{\boldmath\)\zeta\(}^{{\bf u}{(i-1)}}\)}}\|^{2}_{{\bf X}_{1}}\|{\mbox{\boldmath\(\mbox{\boldmath\)\zeta\(}^{{\bf u}i}\)}}\|^{2}_{{\bf X}_{1}}\leq Ch^{4k_{1}+4k_{2}}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\leq Ch^{4k_{1}+4k_{2}}\Delta te^{2\alpha\Delta t}\dfrac{(e^{2\alpha n\Delta t}-1)}{(e^{2\alpha\Delta t}-1)}\leq Ch^{4k_{1}+4k_{2}}e^{2\alpha t_{n+1}}.$$

Finally, collecting the nonlinear bounds, applying the discrete Grönwall’s inequality, multiplying the resulting equation by $e^{-2\alpha t_{n}}$, using the triangle inequality and approximation properties (4.22), (5.5), (5.10), and (5.11) along with assumption $(\textbf{A1})$, the desired estimate is achieved. This concludes the proof. ∎

### 6.1 Error Estimates for the Velocity and Piezometric Head in $L^{\infty}(\textbf{L}^{2})$-norm

Our next goal is to derive optimal estimates in the $L^{\infty}({\bf L}^{2})$ and $L^{\infty}(L^{2})$-norms, respectively. A standard approach to derive these estimates for NSEs is to perform integration by parts to handle the nonlinear term. But after performing the mechanism, the interface terms will appear, which will create difficulty in recovering the desired optimal results. Therefore, instead of using standard operators, we will use modified Oseen operators henceforth. For our subsequent analysis, we split the errors as

$$\displaystyle{\underline{{\bf e}}^{i}_{\mbox{\boldmath\(\sigma\)}}} \displaystyle=\underline{\mbox{\boldmath\(\sigma\)}}^{i}-\mbox{\boldmath\(\textbf{O}_{fh}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}}^{i}+\mbox{\boldmath\(\textbf{O}_{fh}^{\mbox{\boldmath\)\sigma\(}}\)}\underline{\mbox{\boldmath\(\sigma\)}}^{i}-{\underline{\mbox{\boldmath\(\Sigma\)}}_{h}^{i}}={\mbox{\boldmath\(\underline{\Theta}^{\mbox{\boldmath\)\sigma\(}i}\)}}+{\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}i}\)}},\hskip 9.24994pt{\bf e}_{{\bf u}}^{i}={\bf u}^{i}-\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u}^{i}+\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u}^{i}-{\bf U}_{h}^{i}={\mbox{\boldmath\({\Theta}^{{\bf u}i}\)}}+{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}},$$

$$\displaystyle{\bf e}_{\mbox{\boldmath\(\omega\)}}^{i} \displaystyle=\mbox{\boldmath\(\omega\)}^{i}-\mbox{\boldmath\(\textbf{O}_{ph}^{\mbox{\boldmath\)\omega\(}}\)}\mbox{\boldmath\(\omega\)}^{i}+\mbox{\boldmath\(\textbf{O}_{ph}^{\mbox{\boldmath\)\omega\(}}\)}\mbox{\boldmath\(\omega\)}^{i}-\mbox{\boldmath\(\omega\)}_{h}^{i}={\mbox{\boldmath\({\Theta}^{\mbox{\boldmath\)\omega\(}i}\)}}+{\mbox{\boldmath\({\Upsilon}^{\mbox{\boldmath\)\omega\(}i}\)}},\hskip 9.24994pte_{\phi}^{i}=\phi-\mbox{ \(O_{ph}^{\phi}\)}\phi^{i}+\mbox{ \(O_{ph}^{\phi}\)}\phi^{i}-\Phi_{h}^{i}={\mbox{ \({\Theta}^{\phi i}\)}}+{\mbox{ \({\Upsilon}^{\phi i}\)}}.$$

By means of the split in the errors, we rewrite the error equations (6.1)-(6.4) as

$$\left.\begin{aligned} &\hskip 8.19447pt\hskip 8.19447pta_{NS}({\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}i}\)}},\underline{\mbox{\boldmath\(\tau\)}}_{h})+b_{NS}({\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}},{\underline{\mbox{\boldmath\(\tau\)}}_{h}})=-a_{NS}({\mbox{\boldmath\(\underline{\Theta}^{\mbox{\boldmath\)\sigma\(}i}\)}},{\underline{\mbox{\boldmath\(\tau\)}}_{h}})-b_{NS}({\mbox{\boldmath\({\Theta}^{{\bf u}i}\)}},\underline{\mbox{\boldmath\(\tau\)}}_{h}),\\ (\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}},{\bf v}_{h})&-b_{NS}({\bf v}_{h},{\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}i}\)}})+c_{NS}({\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}},{\bf v}_{h})+O_{NS}({\bf u}^{i},{\bf u}^{i},{\bf v}_{h})-O_{NS}(\boldsymbol{\mathcal{P}}{\bf U}_{h}^{i-1},{\bf U}_{h}^{i},{\bf v}_{h})\\ +\frac{1}{G}({\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma},&{\bf v}_{h}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma})_{{\Gamma}}+g({\mbox{ \({\Upsilon}^{\phi i}\)}},{\bf v}_{h}\cdot{{\bf n}_{\Gamma}})_{{\Gamma}}=(\partial_{t}{\bf u}^{i}-{\bf u}_{t}^{i},{\bf v}_{h})-(\partial_{t}{\mbox{\boldmath\(\mbox{\boldmath\)\zeta\(}^{{\bf u}i}\)}},{\bf v}_{h})+b_{NS}({\bf v}_{h},{\mbox{\boldmath\(\underline{\Theta}^{\mbox{\boldmath\)\sigma\(}i}\)}})\\ &\hskip 8.19447pt-c_{NS}({\mbox{\boldmath\({\Theta}^{{\bf u}i}\)}},{\bf v}_{h})-\frac{1}{G}({\mbox{\boldmath\({\Theta}^{{\bf u}i}\)}}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma},{\bf v}_{h}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma})_{{\Gamma}}-g({\mbox{ \({\Theta}^{\phi i}\)}},{\bf v}_{h}\cdot{{\bf n}_{\Gamma}})_{{\Gamma}}-d_{NS}({\bf v}_{h},p^{i}),\\ &\hskip 8.19447pt\hskip 8.19447pta_{D}({\mbox{\boldmath\({\Upsilon}^{\mbox{\boldmath\)\omega\(}i}\)}},{{\bf w}}_{h})-b_{D}({\mbox{ \({\Upsilon}^{\phi i}\)}},{{\bf w}}_{h})=-a_{D}({\mbox{\boldmath\({\Theta}^{\mbox{\boldmath\)\omega\(}i}\)}},{{\bf w}}_{h})+b_{D}({\mbox{ \({\Theta}^{\phi i}\)}},{{\bf w}}_{h}),\\ gS_{0}(\partial_{t}{\mbox{ \({\Upsilon}^{\phi i}\)}},\psi_{h})&+b_{D}(\psi_{h},{\mbox{\boldmath\({\Upsilon}^{\mbox{\boldmath\)\omega\(}i}\)}})+c_{D}({\mbox{ \({\Upsilon}^{\phi i}\)}},\psi_{h})-g({\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\cdot{\bf n}_{\Gamma},\psi_{h})_{{\Gamma}}=gS_{0}(\partial_{t}\phi^{i}-\phi_{t}^{i},\psi_{h})\\ &\hskip 8.19447pt\hskip 8.19447pt-gS_{0}(\partial_{t}{\mbox{ \({\Theta}^{\phi i}\)}},\psi_{h})-b_{D}(\psi_{h},{\mbox{\boldmath\({\Theta}^{\mbox{\boldmath\)\omega\(}i}\)}})-c_{D}({\mbox{ \({\Theta}^{\phi i}\)}},\psi_{h})+g({\mbox{\boldmath\({\Theta}^{{\bf u}i}\)}}\cdot{\bf n}_{\Gamma},\psi_{h})_{{\Gamma}},\end{aligned}\right\}$$

for all $(\underline{\mbox{\boldmath\(\tau\)}}_{h},{\bf v}_{h},q_{h},{\bf w}_{h})\in(\underline{{\bf Y}}_{h},{\bf X}_{h},M_{fh},{\bf W}_{h})$. Now we present here the optimal estimates for $\underline{\Upsilon}^{\mbox{\boldmath\(\sigma\)}i}$ and ${\Theta}^{\phi i}$ in the $L^{\infty}({\bf L}^{2})$ and $L^{\infty}(L^{2})$-norms, respectively.

###### Lemma 6.1.

Let the assumption $(\textbf{A}\textbf{1})$ and the hypothesis of Lemma 4.14 be satisfied. Furthermore, assume that the initial values of the discrete velocity and piezometric head are $\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u}^{0}={\bf P}^{u}_{h}{\bf u}_{0}$ and $\mbox{ \(O_{ph}^{\phi}\)}\phi^{0}=P^{\phi}_{h}\phi_{0}$, respectively. Then, for $K_{T}>0$, the errors ${\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}=\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u}^{i}-{\bf U}_{h}^{i}$ and ${\mbox{ \({\Upsilon}^{\phi i}\)}}=\mbox{ \(O_{ph}^{\phi}\)}\phi^{i}-\Phi_{h}^{i}$ satisfy

$$\displaystyle\|{\mbox{\boldmath\({\Upsilon}^{{\bf u}n}\)}}\|^{2}_{L^{2}(\Omega_{f})}+gS_{0}\|{\mbox{ \({\Upsilon}^{\phi n}\)}}\|^{2}_{L^{2}(\Omega_{p})}+\mu e^{-2\alpha t_{n}} \displaystyle\Delta t\sum_{i=1}^{n}e^{2\alpha t_{n}}({\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}i}\)}},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})|^{2}_{\mathcal{A}}+ge^{-2\alpha t_{n}}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{n}}|({\mbox{\boldmath\({\Upsilon}^{\mbox{\boldmath\)\omega\(}i}\)}},{\mbox{ \({\Upsilon}^{\phi i}\)}})|^{2}_{\mathcal{B}}$$

$$\displaystyle+e^{-2\alpha t_{n}}\frac{\Delta t}{{G}}\sum_{i=1}^{n}e^{2\alpha t_{n}}\|{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\cdot\mbox{\boldmath\(\tau\)}\|^{2}_{L^{2}(\Gamma)} \displaystyle\leq K_{T}(h^{2k_{1}+2}+h^{2k_{2}+2}+\Delta t^{2}).$$

###### Proof.

We now use the definition of modified Oseen operators (5.13)-(5.16) in (6.9), add the resulting equations, and plug ${\underline{\mbox{\boldmath\(\tau\)}}_{h}}=2\mu{{\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}i}\)}}}$, ${\bf v}_{h}={\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}$, ${{\bf w}}_{h}=g{\mbox{\boldmath\({\Upsilon}^{\mbox{\boldmath\)\omega\(}i}\)}}$, and $\psi_{h}={\mbox{ \({\Upsilon}^{\phi i}\)}}$. The bilinear terms can be bounded similarly as in Theorem 6.1. But here we need $O(h^{k+1})$ for optimal results. Therefore, the next two terms can be bounded by applying (5.5) and standard inequalities as follows:

$$\displaystyle|(\partial_{t}{\mbox{\boldmath\({\Theta}^{{\bf u}i}\)}},{\bf v}_{h})| \displaystyle=\Big|\frac{1}{\Delta t}\int_{t_{i-1}}^{t_{i}}(\frac{\partial}{\partial t}({\mbox{\boldmath\({\Theta}^{{\bf u}i}\)}}(s)),{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})ds\Big|\leq\frac{\mu}{20}|({\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}i}\)}},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})|^{2}_{\mathcal{A}}+C\frac{h^{2k_{1}+2}}{\Delta t}|{\bf u}_{t}|^{2}_{k_{1}+1,\Omega_{f}}.$$

$$\displaystyle|(\partial_{t}{\mbox{ \({\Theta}^{\phi i}\)}},\psi_{h})| \displaystyle=\Big|\frac{1}{\Delta t}\int_{t_{i-1}}^{t_{i}}(\frac{\partial}{\partial t}({\mbox{ \({\Theta}^{\phi i}\)}}(s)),\mbox{\({\chi}^{\phi i}\)})ds\Big|\leq\frac{g}{4}|({\mbox{\boldmath\({\Upsilon}^{\mbox{\boldmath\)\omega\(}i}\)}},{\mbox{ \({\Upsilon}^{\phi i}\)}})|^{2}_{\mathcal{B}}+C\frac{h^{2k_{2}+2}}{\Delta t}|\phi_{t}|^{2}_{k_{1}+1,\Omega_{p}}.$$

Incorporating all the above bounds, multiplying by $\Delta te^{2\alpha t_{i}}$, and finally summing the resulting inequality from $i=1\,\,\text{to}\,\,n~(\leq N)$, we arrive at

$$\displaystyle e^{2\alpha t_{n}}\|{\mbox{\boldmath\({\Upsilon}^{{\bf u}n}\)}}\|^{2}_{L^{2}(\Omega_{f})}+e^{2\alpha t_{n}}gS_{0}\|{\mbox{ \({\Upsilon}^{\phi n}\)}}\|^{2}_{L^{2}(\Omega_{p})}+\mu\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|({\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}i}\)}},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})|^{2}_{\mathcal{A}}+\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|({\mbox{\boldmath\({\Upsilon}^{\mbox{\boldmath\)\omega\(}i}\)}},{\mbox{ \({\Upsilon}^{\phi i}\)}})|^{2}_{\mathcal{B}}$$

$$\displaystyle\hskip 8.19447pt+\frac{\Delta t}{{G}}\sum_{i=1}^{n}e^{2\alpha t_{i}}\|{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma}\|^{2}_{L^{2}(\Gamma)}\leq C{\Delta t}\Big(\sum_{i=1}^{n}e^{2\alpha t_{i}}\|{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\|^{2}_{L^{2}(\Omega_{f})}+gS_{0}\sum_{i=1}^{n}e^{2\alpha t_{i}}\|{\mbox{ \({\Upsilon}^{\phi i}\)}}\|^{2}_{L^{2}(\Omega_{p})}\Big)$$

$$\displaystyle\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt+\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\bigg(\sum_{i=1}^{10}B_{i}\bigg)+C(h^{2k_{1}+2}+h^{2k_{2}+2})e^{2\alpha t_{n}}+C{\Delta t}^{2}e^{2\alpha t_{n+1}}\,.$$

Here, the terms $B_{1},\cdot\cdot\cdot,B_{10}$ appearing above are the trilinear terms, which can be rewritten as follows:

$$\displaystyle O_{NS}(\boldsymbol{\mathcal{P}}{\bf U}_{h}^{i-1},{\bf U}_{h}^{i},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})-O_{NS}({\bf u}^{i},{\bf u}^{i},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})+O_{NS}({\bf u}^{i},{\mbox{\boldmath\({\Theta}^{{\bf u}i}\)}},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})+O_{NS}({\mbox{\boldmath\({\Theta}^{{\bf u}i}\)}},{\bf u}^{i},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})=O_{NS}({\bf u}^{i}-{\bf u}^{i-1},\mbox{\boldmath\({\Theta}^{{\bf u}}\)}^{i},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})$$

$$\displaystyle\hskip 8.19447pt+O_{NS}({\bf u}^{i-1}-\bar{{\bf U}}_{h}^{i-1},{\mbox{\boldmath\({\Theta}^{{\bf u}i}\)}},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})+O_{NS}({{\bf u}}^{i-1}-{{\bf u}}^{i},{\bf u}^{i},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})+O_{NS}(\boldsymbol{\mathcal{P}}{\bf U}_{h}^{i-1}-\bar{{\bf U}}_{h}^{i-1},{\bf u}^{i},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})$$

$$\displaystyle\hskip 8.19447pt+O_{NS}(\bar{{\bf U}}_{h}^{i}-{\bf u}^{i},{\bf u}^{i},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})+O_{NS}({\mbox{\boldmath\({\Theta}^{{\bf u}i}\)}},{\bf u}^{i},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})-O_{NS}(\boldsymbol{\mathcal{P}}{\bf U}_{h}^{i-1},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})-O_{NS}(\boldsymbol{\mathcal{P}}{\bf U}_{h}^{i-1}-\bar{{\bf U}}_{h}^{i-1},{\mbox{\boldmath\({\Theta}^{{\bf u}i}\)}},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})$$

$$\displaystyle\hskip 8.19447pt+O_{NS}(\bar{{\bf U}}_{h}^{i-1}-{\bf u}^{i-1},{\bf u}^{i},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})-O_{NS}(\bar{{\bf U}}_{h}^{i}-{\bf u}^{i},{\bf u}^{i},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})=\sum_{i=1}^{10}B_{i}.$$

To obtain (6.10), we have used similar steps as (6.8) of Theorem 6.1 with the fact that ${\mbox{\boldmath\({\Upsilon}^{{\bf u}0}\)}}=\mbox{\boldmath\(\textbf{O}_{fh}^{{\bf u}}\)}{\bf u}^{0}-{\bf P}_{h}^{{\bf u}}{\bf u}^{0}=\textbf{0}$ and ${\mbox{ \({\Upsilon}^{\phi 0}\)}}=\mbox{ \(O_{ph}^{\phi}\)}\phi^{0}-P_{h}^{\phi}\phi^{0}=0$.

Next, we will bound the trilinear terms. An application of (4.37), (4.38),(4.31), (4.39), (4.42), (4.43), (4.33), and standard inequalities leads to

$$\displaystyle\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|B_{1}|\leq\frac{\mu}{20}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|({\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}i}\)}},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})|^{2}_{\mathcal{A}}+C\Delta t^{2}\sum_{i=1}^{n}e^{2\alpha t_{i}}\|{\mbox{\boldmath\({\Theta}^{{\bf u}i}\)}}\|^{2}_{{\bf X}_{h}}\bigg(\int_{t_{i-1}}^{t_{i}}\|{\bf u}_{t}\|^{2}_{1,\Omega_{f}}\,ds\bigg),$$

$$\displaystyle\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|B_{2}|\leq\frac{\mu}{20}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|({\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}i}\)}},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})|^{2}_{\mathcal{A}}+C\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\|{\bf u}^{i-1}-\bar{{\bf U}}_{h}^{i-1}\|^{2}_{{\bf X}_{h}}\|{\mbox{\boldmath\({\Theta}^{{\bf u}i}\)}}\|^{2}_{{\bf X}_{h}},$$

$$\displaystyle\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|B_{3}|\leq\frac{\mu}{20}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|({\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}i}\)}},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})|^{2}_{\mathcal{A}}+C\Delta t^{2}\sum_{i=1}^{n}e^{2\alpha t_{i}}\|{\bf u}^{i}\|_{2,\Omega_{f}}\int_{t_{i-1}}^{t_{i}}\|{\bf u}_{t}\|_{L^{2}(\Omega_{f})}^{2}\,dt,$$

$$\displaystyle\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|B_{7}|\leq\frac{\mu}{20}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|({\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}i}\)}},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})|^{2}_{\mathcal{A}},$$

$$\displaystyle\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|B_{8}|\leq\frac{\mu}{20}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|({\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}i}\)}},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})|^{2}_{\mathcal{A}}+C\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\|{\bf u}^{i}\|^{2}_{2,\Omega_{f}}\|{\mbox{\boldmath\({\Upsilon}^{{\bf u}(i-1))}\)}}\|^{2}_{L^{2}(\Omega_{f})}$$

$$\displaystyle\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt+C\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\bigg(\|{\mbox{\boldmath\({\Theta}^{{\bf u}(i-1)}\)}}\|^{2}_{{\bf X}_{h}}+\|{\bf u}^{i-1}-\bar{{\bf U}}_{h}^{i-1}\|^{2}_{{\bf X}_{h}}\bigg)\|{\mbox{\boldmath\({\Theta}^{{\bf u}i}\)}}\|^{2}_{{\bf X}_{h}},$$

$$\displaystyle\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|B_{9}-B_{10}|\leq\frac{\mu}{20}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|({\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}i}\)}},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})|^{2}_{\mathcal{A}}+C\Delta t^{2}\sum_{i=1}^{n}e^{2\alpha t_{i}}\|{\bf u}^{i}\|_{2,\Omega_{f}}\int_{t_{i-1}}^{t_{i}}\|(\bar{{\bf U}}_{h}^{i}-{\bf u}^{i})_{t}\|_{{\bf X}_{h}}^{2}\,dt.$$

Applying (4.37), (4.42), and the triangle inequality, the next term can be bounded as

$$\displaystyle\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|B_{4}| \displaystyle\leq\frac{\mu}{20}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|({\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}i}\)}},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})|^{2}_{\mathcal{A}}+C\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\|{\bf u}^{i}\|_{2,\Omega_{f}}^{2}\bigg(\Delta t\big(\|({\bf U}_{h}^{i}-{\bf u}^{i})_{t}\|^{2}_{{\bf X}_{h}}$$

$$\displaystyle\hskip 8.19447pt+\|({\bf u}^{i}-\bar{{\bf U}}_{h}^{i})_{t}\|^{2}_{{\bf X}_{h}}\big)+\|{\mbox{\boldmath\({\Upsilon}^{{\bf u}(i-1))}\)}}\|^{2}_{L^{2}(\Omega_{f})}+\|{\mbox{\boldmath\({\Theta}^{{\bf u}(i-1)}\)}}\|^{2}_{L^{2}(\Omega_{f})}\bigg).$$

Moreover, a use of (4.44) and Young’s inequality yields

$$\displaystyle\Delta t\sum_{i=1}^{n} \displaystyle e^{2\alpha t_{i}}|B_{5}+B_{6}|\leq\frac{\mu}{20}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|({\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}i}\)}},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})|^{2}_{\mathcal{A}}+C\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\|{\bf u}^{i}\|_{2,\Omega_{f}}^{2}\bigg(\|\bar{{\bf U}}_{h}^{i}-{\bf u}^{i}\|^{2}_{L^{2}(\Omega_{f})}+\|{\mbox{\boldmath\({\Theta}^{{\bf u}i}\)}}\|^{2}_{L^{2}(\Omega_{f})}\bigg).$$

Also, we notice that $\|(\bar{{\bf U}}_{h}^{i}-{\bf u}^{i})_{t}\|_{{\bf X}_{h}}\leq C$ from (4.38). Finally, collecting the nonlinear bounds, applying the discrete Grönwall’s inequality, multiplying by $e^{-2\alpha t_{n}}$, applying the triangle inequality, approximation properties (5.18), (5.19), and assumption $(\textbf{A}\textbf{1})$, we obtain the desired result. ∎

The next theorem states optimal $L^{\infty}({\bf L}^{2})$ and $L^{\infty}(L^{2})$-norm results for velocity and piezometric head errors, respectively.

###### Theorem 6.2.

Let the hypothesis of Lemma 6.1 be satisfied. Then there exists a constant $K_{T}>0$ such that

$$\displaystyle\|{\bf u}^{i}-{\bf U}_{h}^{i}\|^{2}_{L^{2}(\Omega_{f})}+gS_{0}\|\phi^{i}-\Phi_{h}^{i}\|^{2}_{L^{2}(\Omega_{p})}\leq K_{T}(h^{2k_{1}+2}+h^{2k_{2}+2}+\Delta t^{2}).$$

###### Proof.

A combination of Lemmas 5.3 and 6.1 completes the proof. ∎

###### Remark 6.1.

As demonstrated in Lemma 6.1, all interface terms are wiped away by the definition of the modified Oseen operators. Consequently, they are not visible in the error equation. Therefore, the difficulties that arise regarding them, as discussed in the ’Introduction’, have been taken care of. Apart from that, we have noticed in the above lemma that integration by parts has been avoided by means of the modified Oseen operators. Thus, instead of suboptimal estimates in $h$, we have taken contributions in terms of $\Delta t$ from the trilinear terms in (6.11) and managed to obtain optimal results.

### 6.2 Error Estimates for Pressure

In order to obtain an optimal fully discrete pressure error bound in $L^{2}(L^{2})$-norm, we first need to derive the error bounds for $\partial_{t}{\bf e}_{f}^{i}$ and $\partial_{t}e_{p}^{i}$ in ${\bf L}^{2}({\bf L}^{2})$ and $L^{2}(L^{2})$-norms. These results are established in the following lemma. The main difficulty here is that, unlike earlier, the interface terms of the form $(\cdot,\cdot)_{\Gamma}$ do not get cancelled out. To overcome this technical challenge, we have applied (4.34) and summation by parts and achieved the desired result.

###### Lemma 6.2.

Suppose the assumptions of Theorem 6.2 are satisfied. Then the following estimate holds true:

$$\displaystyle e^{-2\alpha t_{n}}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\|\partial_{t}{\bf e}_{{\bf u}}^{i}\|^{2}_{L^{2}(\Omega_{f})}+gS_{0}e^{-2\alpha t_{n}}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\|\partial_{t}e_{\phi}^{i}\|^{2}_{L^{2}(\Omega_{p})}+\mu|(\underline{{\bf e}^{n}_{\mbox{\boldmath\(\sigma\)}}},{\bf e}_{{\bf u}}^{n})|^{2}_{\mathcal{A}}+g|({\bf e}_{{{\bf Q}}}^{n},e_{\phi}^{n})|^{2}_{\mathcal{B}}$$

$$\displaystyle+e^{-2\alpha t_{n}}\frac{\Delta t}{G}\sum_{i=1}^{n}e^{2\alpha t_{n}}\|\partial_{t}{\bf e}_{{\bf u}}^{i}\cdot\mbox{\boldmath\(\tau\)}\|^{2}_{L^{2}(\Gamma)}+\frac{1}{G}\|{\bf e}_{{\bf u}}^{n}\cdot\mbox{\boldmath\(\tau\)}\|^{2}_{L^{2}(\Gamma)}\leq K_{T}(h^{2k_{1}}+h^{2k_{2}}+\Delta t^{2}).$$

###### Proof.

Consider the error equation (6.9), subtract the first and third equations of (6.9) at time $t=t_{i-1}$ from the one at time $t=t_{i}$. Insert the definition of modified Oseen operators (5.13)-(5.16), add all the resulting equations, and choose ${\underline{\mbox{\boldmath\(\tau\)}}_{h}}=2\mu{{\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}i}\)}}}$, ${\bf v}_{h}=\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}$, ${{\bf w}}_{h}=g{\mbox{\boldmath\({\Upsilon}^{\mbox{\boldmath\)\omega\(}i}\)}}$, $\psi_{h}=\partial_{t}{\mbox{ \({\Upsilon}^{\phi i}\)}}$. The bilinear terms on the right hand side of the resulting equation can be bounded following similar steps as in Lemma 6.1.

Inserting all the bounds, multiplying by $\Delta te^{2\alpha t_{i}}$ and summing from $i=1$ to $i=n(\leq N)$, we arrive at

$$\displaystyle\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\Bigg(\|\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\|_{L^{2}(\Omega_{f})}+gS_{0}\|\partial_{t}{\mbox{ \({\Upsilon}^{\phi i}\)}}\|_{L^{2}(\Omega_{p})}+2\mu a_{NS}(\partial_{t}{{\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}i}\)}}},{{\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}i}\)}}})+2\mu c_{NS}({\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}},\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})+ga_{D}(\partial_{t}{\mbox{\boldmath\({\Upsilon}^{\mbox{\boldmath\)\omega\(}i}\)}},{\mbox{\boldmath\({\Upsilon}^{\mbox{\boldmath\)\omega\(}i}\)}})$$

$$\displaystyle\,\,+gc_{D}({\mbox{ \({\Upsilon}^{\phi i}\)}},\partial_{t}{\mbox{ \({\Upsilon}^{\phi i}\)}})+{\frac{1}{G}}({\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma},\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma})_{{\Gamma}}+g({\mbox{ \({\Upsilon}^{\phi i}\)}},\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\cdot{\bf n}_{\Gamma})_{\Gamma}-g({\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\cdot{\bf n}_{\Gamma},\partial_{t}{\mbox{ \({\Upsilon}^{\phi i}\)}})_{\Gamma}\Bigg)\leq C{\Delta t}^{2}e^{2\alpha t_{n+1}}$$

$$\displaystyle\,\,\,\,+C(h^{2k_{1}+2}+h^{2k_{2}+2})e^{2\alpha t_{n}}+\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\bigg(\frac{12}{28}\|\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\|_{L^{2}(\Omega_{f})}+\frac{2gS_{0}}{4}\|\partial_{t}{\mbox{ \({\Upsilon}^{\phi i}\)}}\|_{L^{2}(\Omega_{p})}+C\sum_{i=1}^{9}M_{i}\bigg)\,.$$

Note that $M_{1},\cdot\cdot\cdot,M_{9}$ are the trilinear terms. We now rewrite the trilinear terms as follows:

$$\displaystyle O_{NS}(\boldsymbol{\mathcal{P}}{\bf U}_{h}^{i-1},{\bf U}_{h}^{i},\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})-O_{NS}({\bf u}^{i},{\bf u}^{i},\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})+O_{NS}({\bf u}^{i},{\mbox{\boldmath\({\Theta}^{{\bf u}i}\)}},\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})+O_{NS}({\mbox{\boldmath\({\Theta}^{{\bf u}i}\)}},{\bf u}^{i},\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})$$

$$\displaystyle=O_{NS}(\boldsymbol{\mathcal{P}}{\bf U}_{h}^{i-1}-\boldsymbol{\mathcal{P}}\bar{{\bf U}}_{h}^{i-1},{\mbox{\boldmath\({\Theta}^{{\bf u}i}\)}},\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})+O_{NS}(\bar{{\bf U}}_{h}^{i-1}-{{\bf u}}^{i-1},{\bf e}_{u}^{i},\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})-O_{NS}({\bf u}^{i-1}-{\bf u}^{i},{\bf u}^{i},\partial{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})$$

$$\displaystyle\hskip 8.19447pt+O_{NS}(\boldsymbol{\mathcal{P}}{\bf U}_{h}^{i-1}-\boldsymbol{\mathcal{P}}\bar{{\bf U}}_{h}^{i-1},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}},\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})-O_{NS}(\boldsymbol{\mathcal{P}}{\bf U}_{h}^{i-1}-\boldsymbol{\mathcal{P}}\bar{{\bf U}}_{h}^{i-1},{\bf u}^{i},\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})+O_{NS}({\mbox{\boldmath\({\Theta}^{{\bf u}i}\)}},{\bf u}^{i},\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})$$

$$\displaystyle\hskip 8.19447pt-O_{NS}(\bar{{\bf U}}_{h}^{i-1}-{{\bf u}}^{i-1},{\bf u}^{i},\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})+O_{NS}({{\bf u}}^{i-1}-{{\bf u}}^{i},{\bf e}_{u}^{i},\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})+O_{NS}({{\bf u}}^{i},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}},\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}).$$

Similar to Theorem 6.1, all the trilinear terms on the right hand side of (6.13) can be bounded except the fourth term. Applying standard inequalities with (4.37) and (4.29), the term can be bounded as

$$\displaystyle\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}|O_{NS}(\boldsymbol{\mathcal{P}}{\bf U}_{h}^{i-1}-\boldsymbol{\mathcal{P}}\bar{{\bf U}}_{h}^{i-1},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}},\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})|\leq\frac{\mu}{28}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\|\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\|^{2}_{L^{2}(\Omega_{f})}$$

$$\displaystyle\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt+\frac{1}{minh_{E}}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\bigg(\|{\mbox{\boldmath\({\Upsilon}^{{\bf u}(i-1))}\)}}\|^{2}_{{\bf X}_{h}}+\|{\bf u}^{i-1}-\bar{{\bf U}}^{i-1}_{h}\|_{{\bf X}_{h}}^{2}+\|{\mbox{\boldmath\({\Theta}^{{\bf u}(i-1)}\)}}\|^{2}_{{\bf X}_{h}}\bigg)\|{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\|^{2}_{{\bf X}_{h}}.$$

For the terms on left hand side of (6.12), we shift the discrete time derivative to the other arguments in the bilinear forms by using summation by parts. Since $a_{NS}(.,.)$ and $c_{NS}(.,.)$ are symmetric, we obtain

$$\displaystyle\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\Big|a_{NS}(\partial_{t}{{\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}i}\)}}},{{\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}i}\)}}})+c_{NS}({\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}i}\)}},\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})\Big|=\frac{1}{2}e^{2\alpha t_{n}}|({{{\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}n}\)}}}},{\mbox{\boldmath\({\Upsilon}^{{\bf u}n}\)}})|^{2}_{\mathcal{A}}-\frac{1}{2}|({{{\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}0}\)}}}},{\mbox{\boldmath\({\Upsilon}^{{\bf u}0}\)}})|^{2}_{\mathcal{A}}$$

$$\displaystyle\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt-\frac{1}{2}\sum_{i=0}^{n-1}e^{2\alpha t_{i}}(e^{2\alpha\Delta t}-1)|({{{\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}i}\)}}}},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}})|^{2}_{\mathcal{A}}+\frac{{\Delta t}^{2}}{2}\sum_{i=1}^{n}e^{2\alpha t_{i}}|(\partial_{t}{{{\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}i}\)}}}},\partial_{t}\mbox{\boldmath\({\Upsilon}^{{\bf u}}\)}^{i})|^{2}_{\mathcal{A}}.$$

Similar calculations will go for $a_{D}(\cdot,\cdot)$. Regarding the interface terms, we use the same strategy. For instance, the seventh term on the left hand side of (6.12) can be estimated as

$$\displaystyle\Delta t\sum_{i=1}^{n}\frac{1}{G}e^{2\alpha t_{i}}\Big|({\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma},\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma})_{{\Gamma}}\Big|=\frac{1}{2G}(e^{2\alpha t_{n}}({\mbox{\boldmath\({\Upsilon}^{{\bf u}n}\)}}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma},{\mbox{\boldmath\({\Upsilon}^{{\bf u}n}\)}}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma})_{{\Gamma}}-({\mbox{\boldmath\({\Upsilon}^{{\bf u}0}\)}}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma},{\mbox{\boldmath\({\Upsilon}^{{\bf u}0}\)}}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma})_{{\Gamma}})$$

$$\displaystyle\hskip 8.19447pt-\frac{1}{2G}\sum_{i=0}^{n-1}e^{2\alpha t_{i}}(e^{2\alpha\Delta t}-1)({\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma},{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma})_{{\Gamma}}+\frac{{\Delta t}^{2}}{2G}\sum_{i=1}^{n}e^{2\alpha t_{i}}(\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma},\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma})_{{\Gamma}}.$$

To bound the eighth term on the left hand side of (6.12), we employ (4.34), (6.10), and Young’s inequality as follows:

$$\displaystyle\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\big|g({\mbox{ \({\Upsilon}^{\phi i}\)}},\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\cdot{\bf n}_{\Gamma})_{\Gamma}\big| \displaystyle\leq\frac{\Delta t}{28}\sum_{i=1}^{n}e^{2\alpha t_{i}}\|\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\|^{2}_{L^{2}(\Omega_{f})}+C(h^{2k_{1}+2}+h^{2k_{2}+2}+{\Delta t}^{2}).$$

However, to bound the ninth term, summation by parts has been utilized, since (4.34) is no longer applicable.

$$\displaystyle\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\big|g({\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\cdot{\bf n}_{\Gamma},\partial_{t}{\mbox{ \({\Upsilon}^{\phi i}\)}})_{{\Gamma}}\big|\leq ge^{2\alpha t_{n}}\big|({\mbox{\boldmath\({\Upsilon}^{{\bf u}n}\)}}\cdot{\bf n}_{\gamma},{\mbox{ \({\Upsilon}^{\phi n}\)}})_{{\Gamma}}\big|+ge^{2\alpha t_{0}}\big|({\mbox{\boldmath\({\Upsilon}^{{\bf u}0}\)}}\cdot{\bf n}_{\gamma},{\mbox{ \({\Upsilon}^{\phi 0}\)}})_{{\Gamma}}\big|$$

$$\displaystyle\hskip 8.19447pt\hskip 8.19447pt+g\sum_{i=1}^{n}e^{2\alpha t_{i-1}}(e^{2\alpha\Delta t}-1)\big|({\mbox{\boldmath\({\Upsilon}^{{\bf u}(i-1))}\)}}\cdot{\bf n}_{\gamma},{\mbox{ \({\Upsilon}^{\phi(i-1)}\)}})_{{\Gamma}}\big|+g\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\big|(\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\cdot{\bf n}_{\gamma},{\mbox{ \({\Upsilon}^{\phi(i-1)}\)}})_{{\Gamma}}\big|$$

$$\displaystyle\hskip 16.38895pt\hskip 8.19447pt\leq\frac{\Delta t}{28}\sum_{i=1}^{n}e^{2\alpha t_{i}}\|\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}n}\)}}\|^{2}_{L^{2}(\Omega_{f})}+\frac{gC_{4}}{2}e^{2\alpha t_{n}}\|\mbox{ \({\Upsilon}^{\phi}\)}\|^{2}_{M_{ph}}+Ce^{2\alpha t_{n}}\frac{1}{2}\|{\mbox{\boldmath\({\Upsilon}^{{\bf u}n}\)}}\|^{2}_{L^{2}(\Omega_{f})}$$

$$\displaystyle\hskip 16.38895pt\hskip 8.19447pt\hskip 8.19447pt\,\,\,\,+C\Delta t\sum_{i=1}^{n}(e^{2\alpha t_{i-1}}+e^{2\alpha t_{i}})\|{\mbox{ \({\Upsilon}^{\phi(i-1)}\)}}\|^{2}_{M_{ph}}+C\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\|{\mbox{\boldmath\({\Upsilon}^{{\bf u}(i-1))}\)}}\|^{2}_{{\bf X}_{h}}.$$

Now, we insert all the above bounds in (6.12), apply the discrete Grönwall inequality, (6.10), Theorem 6.1, and assumption $(\textbf{A1})$ to arrive at

$$\displaystyle\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\|\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\|^{2}_{L^{2}(\Omega_{f})}+gS_{0}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\|\partial_{t}{\mbox{ \({\Upsilon}^{\phi i}\)}}\|^{2}_{L^{2}(\Omega_{p})}+\mu e^{2\alpha t_{n}}|({{{\mbox{\boldmath\(\underline{\Upsilon}^{\mbox{\boldmath\)\sigma\(}n}\)}}}},{\mbox{\boldmath\({\Upsilon}^{{\bf u}n}\)}})|^{2}_{\mathcal{A}}+ge^{2\alpha t_{n}}|({\mbox{\boldmath\({\Upsilon}^{\mbox{\boldmath\)\omega\(}n}\)}},{\mbox{ \({\Upsilon}^{\phi n}\)}})|^{2}_{\mathcal{B}}$$

$$\displaystyle\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt+{\frac{\Delta t}{{G}}}\sum_{i=1}^{n}e^{2\alpha t_{i}}\|\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\cdot\mbox{\boldmath\(\tau\)}\|^{2}_{L^{2}(\Gamma)}+e^{2\alpha t_{n}}{\frac{1}{{G}}}\|{\mbox{\boldmath\({\Upsilon}^{{\bf u}n}\)}}\cdot\mbox{\boldmath\(\tau\)}\|^{2}_{L^{2}(\Gamma)}\leq Ce^{D}(h^{2k_{1}}+h^{2k_{2}}+\Delta t^{2}),$$

where $D=\frac{h^{2k_{1}}+(\Delta t)^{2}}{minh_{E}}$. In this case, we need that the mesh satisfies, for some constant $L>0$, independent of $h$ and $\Delta t$, $D\leq L$. Finally, a use of triangular inequality and Lemma 5.3, assumption (A1), and multiplication by $e^{-2\alpha t_{n}}$ gives our desired result. ∎

###### Remark 6.2.

We would like to mention that the restriction $D\leq L$ is milder than the quasi-uniformity assumption in space (see [11, pp. 43, (109)]).

###### Remark 6.3.

In Lemma 6.1, we have observed that the interface terms on the right hand side of the error equation are absorbed by modified Oseen operators, and one of the interface terms on the left hand side of that equation gives a norm, and the other two get cancelled out. However, in this lemma, the scenario is quite different, as the interface terms on the left hand side of the error equation do not cancel out. To bound the first one that is $({\mbox{ \({\Upsilon}^{\phi i}\)}},\partial_{t}{\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\cdot{\bf n}_{\Gamma})_{\Gamma}$, we employ (4.34). But for the other one, i.e., $({\mbox{\boldmath\({\Upsilon}^{{\bf u}i}\)}}\cdot{\bf n}_{\Gamma},\partial_{t}{\mbox{ \({\Upsilon}^{\phi i}\)}})_{{\Gamma}}$, we can not follow a similar technique, as we need to bound $\|\partial_{t}\xi^{i}\|$ in the $L^{2}$-norm, not in the energy norm. Therefore, to overcome the difficulty, we have used summation by parts and achieved the desired result.

The next theorem establishes the fully discrete error estimate for pressure, which can be derived utilizing the discrete inf-sup condition in Lemmas 4.7, 6.2, and Theorem 6.1.

###### Theorem 6.3.

Under the assumptions of Lemma 6.2, the following hold true:

$$\displaystyle e^{-2\alpha t_{n}}\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\|p^{i}-P_{h}^{i}\|_{L^{2}(\Omega_{f})}\leq K_{T}(h^{2k_{1}}+h^{2k_{2}}+\Delta t^{2}).$$

Next, we prove a lemma that plays a crucial role in obtaining pressure error estimates. Since we are now only in need of recovering $O(h^{k})$ instead of $O(h^{k+1})$, we utilize standard projections here. Also, we want to avoid the additional technicalities that arise due to the appearance of two extra nonlinear terms from the definition of the modified Oseen operators.

The next lemma provides $L^{\infty}({\bf L}^{2})$ and $L^{\infty}(L^{2})$-norm estimates for $\partial_{t}{\bf e}_{f}^{i}$ and $\partial_{t}e_{p}^{i}$, respectively.

###### Lemma 6.3.

The errors $\partial_{t}{\bf e}_{\sigma}^{i}$, $\partial_{t}{\bf e}_{u}^{i}$, $\partial_{t}{\bf e}_{q}^{i}$, and $\partial_{t}e_{\phi}^{i}$ satisfy the following bound:

$$\displaystyle\|\partial_{t}{\bf e}_{\bf u}^{n}\|^{2}_{L^{2}(\Omega_{f})}+gS_{0}e^{2\alpha t_{n}}\|\partial_{t}e_{\phi}^{n}\|^{2}_{L^{2}(\Omega_{p})}+\mu\Delta te^{-2\alpha t_{n}}\sum_{i=1}^{n}e^{2\alpha t_{i}}({\partial_{t}\underline{{\bf e}_{\sigma}^{i}}},\partial_{t}{\bf e}_{\bf u}^{i})|^{2}_{\mathcal{A}}+\Delta t\sum_{i=1}^{n}e^{2\alpha t_{i}}\frac{1}{{G}}\|\partial_{t}{\boldsymbol{\chi}_{fh}^{{\bf u}i}}\cdot\mbox{\boldmath\(\tau\)}\|^{2}_{L^{2}(\Gamma)}$$

$$\displaystyle\hskip 9.24994pt\hskip 9.24994pt+g\Delta te^{-2\alpha t_{n}}\sum_{i=1}^{n}e^{2\alpha t_{i}}|(\partial_{t}{\bf e}_{q}^{i},\partial_{t}e_{\phi}^{i})|^{2}_{\mathcal{B}}\leq K_{T}(h^{2k_{1}}+h^{2k_{2}}+\Delta t).$$

###### Proof.

Subtract (6.6) at time $t=t_{i-1}$ from the one at time $t=t_{i}$, substitute $\underline{\mbox{\boldmath\(\tau\)}}=2\mu{\mbox{\boldmath\(\underline{\chi}^{\mbox{\boldmath\)\sigma\(}i}\)}}$, ${\bf v}_{h}=\partial_{t}{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}}$, ${{\bf w}}_{h}=g\partial_{t}\mbox{\boldmath\({\mbox{\boldmath\)\chi\(}}^{\mbox{\boldmath\)\omega\(}i}\)}$, and $\psi_{h}=\partial_{t}\mbox{\({\chi}^{\phi i}\)}$ in the resulting equations, and add all those equations.

Now, let us rewrite the trilinear terms as follows:

$$\displaystyle-O_{NS}({\bf u}^{i},{\bf u}^{i},\partial_{t}{\boldsymbol{\chi}_{fh}^{{\bf u}i}})+O_{NS}({\bf u}^{i-1},{\bf u}^{i-1},\partial_{t}{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})+O_{NS}(\mathfrak{P}{\bf U}_{h}^{i-1},{\bf U}_{h}^{i},\partial_{t}{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})-O_{NS}(\mathfrak{P}{\bf U}_{h}^{i-2},{\bf U}_{h}^{i-1},\partial_{t}{{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}}})$$

$$\displaystyle\,\,\,=\Delta tO_{NS}(\partial_{t}(\mathfrak{P}{\bf U}_{h}^{i-1}-\mathfrak{P}\bar{{\bf U}}_{h}^{i-1}),{\bf U}_{h}^{i},\partial_{t}{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})-\Delta tO_{NS}(\partial_{t}(\mathfrak{P}{\bf U}_{h}^{i-2}-\mathfrak{P}\bar{{\bf U}}_{h}^{i-2}),\partial_{t}{\bf U}_{h}^{i},\partial_{t}{{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}}})$$

$$\displaystyle\hskip 8.19447pt-\Delta tO_{NS}(\partial_{t}(\bar{{\bf U}}_{h}^{i-1}-{\bf u}^{i-1}),{\bf e}_{\bf u}^{i},\partial_{t}{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})-\Delta tO_{NS}((\bar{{\bf U}}_{h}^{i-2}-{\bf u}^{i-2}),\partial_{t}{\bf e}_{\bf u}^{i},\partial_{t}{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})$$

$$\displaystyle\hskip 8.19447pt+\Delta tO_{NS}(\partial_{t}{\bf u}^{i-1},{\bf U}_{h}^{i-1}-{\bf u}^{i-1},\partial_{t}{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})+\Delta tO_{NS}({\bf u}^{i-1},\partial_{t}{\bf e}_{u}^{i},\partial_{t}{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})+\Delta tO_{NS}((\bar{{\bf U}}_{h}^{i-1}-{\bf u}^{i-1}),\partial_{t}{\bf e}_{u}^{i},\partial_{t}{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})$$

$$\displaystyle\hskip 8.19447pt-\Delta tO_{NS}(\partial_{t}({\bf u}^{i-1}-{\bf u}^{i}),{\bf u}^{i-1},\partial_{t}{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})-\Delta tO_{NS}(\partial_{t}(\bar{{\bf U}}_{h}^{i-1}-{\bf u}^{i-1}),{\bf u}^{i-1},\partial_{t}{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}}).$$

To bound the first trilinear term, we perform integration by parts. Then, using the standard inequalities, (4.32), (4.36), (4.37), (5.5), and Lemma 4.4, we bound the terms as

$$\displaystyle\big|\Delta tO_{NS}(\partial_{t}(\boldsymbol{\mathcal{P}}{\bf U}_{h}^{i-1}-\boldsymbol{\mathcal{P}}\bar{{\bf U}}_{h}^{i-1}),{\bf U}_{h}^{i},\partial_{t}{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})\big|\leq\frac{\mu\Delta t}{32}|({{\mbox{\boldmath\(\underline{\chi}^{\mbox{\boldmath\)\sigma\(}i}\)}}},{\boldsymbol{\chi}_{fh}^{{\bf u}i}})|^{2}_{\mathcal{A}}+\frac{\mu\Delta t}{2}te^{-2\alpha\Delta t}\|\partial_{t}{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}}\|_{{\bf X}_{h}}$$

$$\displaystyle\hskip 8.19447pt\hskip 8.19447pt\hskip 16.38895pt+\frac{\mu\Delta t}{2}e^{2\alpha\Delta t}\|{\bf U}_{h}^{i}\|^{4}_{{\bf X}_{h}}\|\partial_{t}{\boldsymbol{\chi}_{fh}^{{\bf u}i}}\|^{2}_{{\bf X}_{h}}+C\Delta t\|{\bf U}_{h}^{i}\|^{2}_{{\bf X}_{h}}|(\partial_{t}{\mbox{\boldmath\(\underline{\chi}^{\mbox{\boldmath\)\sigma\(}i}\)}},\partial_{t}{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}})|^{2}_{\mathcal{A}}+Ch^{2k_{1}}\|{\bf U}_{h}^{i}\|^{2}_{{\bf X}_{h}}\int_{t_{i-2}}^{t_{i-1}}|{\bf u}_{t}|^{2}_{k_{1}+1,\Omega_{f}}.$$

The other trilinear terms can be bounded in a similar manner. For the bilinear terms, we have utilized Lemma 5.2 along with the standard inequalities. Now, incorporate the above bounds, multiply the resulting inequality by $e^{2\alpha ti}$, and sum over $2\leq i\leq n\leq N$. Also, we use the fact that $\|\partial_{t}{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}}\|_{L^{2}(\Omega_{f})}\leq\|\partial_{t}{\bf e}_{{\bf u}}^{i}\|_{L^{2}(\Omega_{f})}+\|\partial_{t}({\bf u}^{i}-{\bf P}_{h}^{{\bf u}}{\bf u}^{i})\|_{L^{2}(\Omega_{f})}$ and $\|{\mbox{\boldmath\({\chi}^{{\bf u}i}\)}}\|_{{\bf X}_{h}}\leq\|{\bf e}_{{\bf u}}^{i}\|_{{\bf X}_{h}}+\|{\bf u}^{i}-{\bf P}_{h}^{{\bf u}}{\bf u}^{i}\|_{{\bf X}_{h}}$. Similar inequalities hold for $\|\mbox{\({\chi}^{\phi i}\)}\|^{2}_{L^{2}(\Omega_{p})}$ and $\|\mbox{\({\chi}^{\phi i}\)}\|^{2}_{M_{ph}}$. Along with these bounds, using (5.12) and the discrete Grönwall inequality, we arrive at

$$\displaystyle e^{2\alpha t_{n}}\|\partial_{t}\mbox{\boldmath\(\chi\)}^{n}\|^{2}_{L^{2}(\Omega_{f})}+gS_{0}e^{2\alpha t_{n}}\|\partial_{t}\xi^{n}\|^{2}_{L^{2}(\Omega_{p})}+\mu\Delta t\bigg(\sum_{i=2}^{n}e^{2\alpha t_{i}}|({\partial_{t}\mbox{\boldmath\(\underline{\mbox{\boldmath\)\chi\(}}^{\mbox{\boldmath\)\sigma\(}}\)}^{i}},\partial_{t}{\boldsymbol{\chi}_{fh}^{{\bf u}i}})|^{2}_{\mathcal{A}}+g\sum_{i=2}^{n}e^{2\alpha t_{i}}|(\partial_{t}{\boldsymbol{\chi}_{ph}^{\mbox{\boldmath\(\omega\)}i}},\partial_{t}{\chi_{ph}^{\phi i}})|^{2}_{\mathcal{B}}\bigg)$$

$$\displaystyle\hskip 8.19447pt+\Delta t\sum_{i=2}^{n}e^{2\alpha t_{i}}\frac{1}{{G}}\|\partial_{t}{\boldsymbol{\chi}_{fh}^{{\bf u}i}}\cdot\mbox{\boldmath\(\tau\)}\|^{2}_{L^{2}(\Gamma)}\leq K_{T}(\|\partial_{t}{\mbox{\boldmath\({\chi}^{{\bf u}1}\)}}\|^{2}_{L^{2}(\Omega_{f})}+\|\partial_{t}\mbox{\({\chi}^{\phi 1}\)}\|^{2}_{L^{2}(\Omega_{p})}+(h^{2k_{1}}+h^{2k_{2}}+\Delta t)).$$

To bound $\partial_{t}{\mbox{\boldmath\({\chi}^{{\bf u}1}\)}}$ and $\partial_{t}\mbox{\({\chi}^{\phi 1}\)}$, use the definition of modified Oseen operators (5.13)-(5.16) in (6.9) with $i=1$, $\underline{\mbox{\boldmath\(\tau\)}}=2\mu{\mbox{\boldmath\(\underline{\chi}^{\mbox{\boldmath\)\sigma\(}1}\)}}$, ${\bf v}_{h}=\partial_{t}{\mbox{\boldmath\({\chi}^{{\bf u}1}\)}}$, ${{\bf w}}_{h}=g\partial_{t}\mbox{\boldmath\({\mbox{\boldmath\)\chi\(}}^{\mbox{\boldmath\)\omega\(}1}\)}$, $\psi_{h}=\partial_{t}\mbox{\({\chi}^{\phi 1}\)}$. Then the terms in the resulting equation can be bounded by applying similar techniques used in Lemma 6.2 to achieve the desired estimate. ∎

Our next aim is to establish the main theorem of the fully discrete $L^{\infty}(L^{2})$-norm estimate for the pressure error.

###### Theorem 6.4.

Under the assumptions of Theorem 6.2, there exists a positive constant $K_{T}$ such that the following estimate holds:

$$\displaystyle\|p^{i}-P_{h}^{i}\|_{L^{2}(\Omega_{f})}\leq K_{T}(h^{k_{1}}+h^{k_{2}}+{\Delta t}^{1/2}).$$

###### Proof.

Due to consistency of the numerical scheme, we observe that the weak solution $({\bf u},p,\phi)$ satisfies (4.16)-(4.19) with $\partial_{t}{\bf U}_{h}^{i}$ replaced by ${\bf u}_{t}^{i}$ at $t=t_{i}$. Therefore, subtracting (4.17) from the resulting equation and choosing test functions $({\bf v}_{h},0)$, we obtain the error equation as follows:

$$\displaystyle- \displaystyle d_{NS}({\bf v}_{h},r_{h}p^{i}-P_{h}^{i})=(\partial_{t}{\bf u}^{i}-{\bf u}_{t}^{i},{\bf v}_{h})-(\partial_{t}{\bf e}_{u}^{i},{\bf v}_{h})-2\mu b_{NS}({\bf v}_{h},\underline{{\bf e}_{\sigma}^{i}})+2\mu c_{NS}({\bf e}_{\bf u}^{i},{\bf v}_{h})+d_{NS}({\bf v}_{h},p^{i}-r_{h}p^{i})$$

$$\displaystyle-{\frac{1}{G}}({\bf e}_{\bf u}^{i}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma},{\bf v}_{h}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma})_{{\Gamma}}+g(e_{\phi}^{i},{\bf v}_{h}\cdot{\bf n})_{\Gamma}-O_{NS}({\bf u}^{i},{\bf u}^{i},{\bf v}_{h})+O_{NS}(\boldsymbol{\mathcal{P}}{\bf U}_{h}^{i-1},{\bf U}_{h}^{i},{\bf v}_{h}).$$

Here, the sixth term can be bounded using the standard inequalities with (4.32) and Lemma 6.2 as

$$\displaystyle\Big|\frac{1}{G}({\bf e}_{{\bf u}}^{i}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma},{\bf v}_{h}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma})_{{\Gamma}}\Big| \displaystyle\leq\frac{1}{{G}}\|{\bf e}_{{\bf u}}^{i}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma}\|_{L^{2}(\Gamma)}\|{\bf v}_{h}\cdot\mbox{\boldmath\(\tau\)}_{\Gamma}\|_{L^{2}(\Gamma)}\leq C\frac{1}{{G}}\|{\bf e}_{{\bf u}}^{i}\|_{L^{2}(\Gamma)}\|{\bf v}_{h}\|_{{\bf X}_{h}}\leq K_{T}(h^{k_{1}}+h^{k_{2}}+\Delta t)\|{\bf v}_{h}\|_{{\bf X}_{h}}.$$

The other interface terms can be treated similarly. Now, rewriting the trilinear terms and applying Lemma 4.11, we find that

$$\displaystyle O_{NS}(\boldsymbol{\mathcal{P}}{\bf U}_{h}^{i-1},{\bf U}_{h}^{i},{\bf v}_{h})-O_{NS}({\bf u}^{i},{\bf u}^{i},{\bf v}_{h})=O_{NS}({\bf u}^{i},{\bf e}_{u}^{i},{\bf v}_{h})+O_{NS}(\bar{{\bf U}}_{h}^{i-1}-{\bf u}^{i-1},{\bf U}_{h}^{i},{\bf v}_{h})$$

$$\displaystyle\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt\hskip 8.19447pt+O_{NS}({\bf u}^{i-1}-{\bf u}^{i},{\bf U}_{h}^{i},{\bf v}_{h})+O_{NS}(\boldsymbol{\mathcal{P}}{\bf U}_{h}^{i-1}-\bar{{\bf U}}_{h}^{i-1},{\bf U}_{h}^{i},{\bf v}_{h})$$

$$\displaystyle\hskip 8.19447pt\hskip 8.19447pt\leq C(\|{\bf u}^{i}\|_{1,\Omega_{f}}\|{\bf e}_{f}^{i}\|_{{\bf X}_{h}}+\Delta t\|{\bf u}_{t}\|_{L^{\infty}(0,T,H^{1}(\Omega_{f}))}\|{\bf U}_{h}^{i}\|_{{\bf X}_{h}}+\|{\bf e}_{f}^{i-1}\|_{{\bf X}_{h}}\|{\bf U}_{h}^{i}\|_{{\bf X}_{h}}+\|\bar{{\bf U}}_{h}^{i-1}-{\bf u}^{i-1}\|_{{\bf X}_{h}}\|{\bf U}_{h}^{i}\|_{{\bf X}_{h}})\|{\bf v}_{h}\|_{{\bf X}_{h}}.$$

The remaining terms on the right hand side of (6.14) can be bounded like Lemmas 6.2 and 6.3. Thus, employing the inf-sup condition from Lemma 4.7, combining all the above estimates in (6.14), and applying Lemma 6.2, we arrive at

$$\displaystyle\|r_{h}p^{i}-P_{h}^{i}\|_{L^{2}(\Omega_{f})}\leq\|\partial_{t}{\bf e}_{\bf u}^{i}\|_{L^{2}(\Omega_{f})}+K_{T}(h^{k_{1}}+h^{k_{2}}+{\Delta t}^{1/2}).$$

Since $\|p^{i}-P_{h}^{i}\|\leq\|p^{i}-r_{h}p^{i}\|_{L^{2}(\Omega_{f})}+\|r_{h}p^{i}-P_{h}^{i}\|_{L^{2}(\Omega_{f})}$, using the approximation property (4.21) and Lemma 6.3, we arrive at the desired result. ∎

###### Remark 6.4.

If we assume ${\bf u}_{tt}\in{L^{\infty}(0,T,{\bf L}^{2}(\Omega_{f}))}$, then we obtain an improved pressure error estimate:

$$\displaystyle\|p^{i}-P_{h}^{i}\|_{L^{2}(\Omega_{f})}\leq K_{T}(h^{k_{1}}+h^{k_{2}}+{\Delta t}).$$

###### Remark 6.5.

We can easily extend the optimal results discussed in this study to the three dimensional case under certain conditions. The analysis would be modified according to trace inequalities [25, 18], Sobolev embeddings [27], inverse inequalities [18], etc. Mainly, the estimates of trilinear terms will be changed. To estimate the $L^{6}$-norm, the existing $L^{\mathfrak{p}}$ bounds for the three dimensional case [27] can be used:

$$\displaystyle\|{\bf v}\|_{L^{\mathfrak{p}}(\Omega_{f})}\leq C_{\mathfrak{p}}\|{\bf v}\|_{{\bf X}_{1}},\,\,\,\forall{\bf v}\in{\bf X}_{1},\,\,\,\mathfrak{p}\in[2,6].$$

For the $L^{3}$-norm estimate, we need a modified bound for the elements in the discrete space ${\bf X}_{h}$ ([26, (25)]):

$$\displaystyle\|{\bf v}_{h}\|_{L^{3}(\Omega)}\leq C\|{\bf v}_{h}\|^{1/2}_{L^{2}(\Omega)}\|{\bf v}_{h}\|^{1/2}_{{\bf X}_{1}},\hskip 9.24994pt\forall{\bf v}_{h}\in{\bf X}_{h}.$$

In the three dimensional case, we have to rely on the $L^{3}$ and $L^{6}$-norm bounds. So, using the aforementioned estimate, we can modify the lemma for the $L^{3}$-norm. For the $L^{6}$-norm, there is only an estimate (6.15). Consequently, we can estimate the nonlinear terms accordingly and derive our desired estimates in the three dimensional case.

## 7 Numerical Results

This section provides the results of numerical simulations for the unsteady NSD model, offering empirical validation of the theoretical findings stated in Theorems 6.1, 6.2, and 6.4. Spatial discretization is achieved using the LDG method, while temporal discretization employs the backward Euler scheme. To approximate the stress tensor $\underline{\mbox{\boldmath\(\sigma\)}}$, NS velocity ${\bf u}$, pressure $p$, discontinuous $P_{0}-P_{1}-P_{0}$, and $P_{1}-P_{2}-P_{1}$ mixed finite element spaces are employed. For the approximation of the piezometric head $\phi$ and Darcy velocity $\omega$, discontinuous $P_{1}-P_{0}$ and $P_{2}-P_{1}$ mixed finite element spaces are utilized. We choose the constants $\textbf{C}_{12}=0$ and $\textbf{D}_{12}=0$ [12]. We set all parameters equal to $1$ for the first two examples ([3, 33]). These examples are computed on the time interval $[0,1]$ with the final time $T=1$. Also, we have provided a model test in the last example. We note that $|(\underline{\mbox{\boldmath\(\sigma\)}}-{\underline{\mbox{\boldmath\(\Sigma\)}}_{h}^{i}},{\bf u}-{\bf U}_{h}^{i})|_{\mathcal{A}}=|({\bf e}^{i}_{\mbox{\boldmath\(\sigma\)}},{\bf e}_{{\bf u}}^{i})|_{\mathcal{A}}$ and $|(\mbox{\boldmath\(\omega\)}-{{\bf Q}_{h}^{i}},\phi-\Phi_{h}^{i})|_{\mathcal{A}}=|({\bf e}^{i}_{\mbox{\boldmath\(\omega\)}},{\bf e}_{\phi}^{i})|_{\mathcal{B}}$.

Example 7.1 Suppose that the computational domain $\Omega$ is composed of $(0,1)\times(1,2)$ and $\Omega_{p}=(0,1)\times(0,1)$. The interface is $\Gamma=(0,1)\times\{1\}$. Choose the exact solution as

$$\displaystyle{\bf u} \displaystyle=[(x^{2}(y-1)^{2}+y)cos(t),(-\frac{2}{3}x(y-1)^{3}+(2-\pi sin(\pi x)))cos(t)],$$

$$\displaystyle p \displaystyle=(2-\pi sin(\pi x))sin(0.5\pi y)cos(t),\hskip 9.24994pt\phi=(2-\pi sin(\pi x))(1-y-cos(\pi y))cos(t).$$

The initial condition and the source term are derived from the exact solution.

Table 1: Numerical errors and convergence rates for Example $7.1$ with ${P}_{0}$–${P}_{1}$–${P}_{0}$ elements.

| $h$ | $\vert ({\bf e}^{i}_{\mbox{\boldmath\(\sigma\)}},{\bf e}_{{\bf u}}^{i})\vert _{\mathcal{A}}$ | Rate | $\Vert {\bf u}^{i}-{\bf U}^{i}_{h}\Vert _{L^{2}(\Omega)}$ | Rate | $\Vert p^{i}-P_{h}^{i}\Vert _{L^{2}(\Omega_{f})}$ | Rate |
|---|---|---|---|---|---|---|
| 1/2 | $2.0038e^{0}$ |  | $1.8170e^{-01}$ |  | $9.9704e^{-01}$ |  |
| 1/4 | $1.0050e^{0}$ | 0.995 | $6.3951e^{-02}$ | 1.506 | $4.4052e^{-01}$ | - |
| 1/8 | $4.9434e^{-01}$ | 1.02 | $1.2242e^{-02}$ | 1.969 | $3.3277e^{-01}$ | 0.575 |
| 1/16 | $2.8081e^{-01}$ | 0.815 | $3.1268e^{-03}$ | 2.008 | $2.2333^{-01}$ | 0.840 |
| 1/32 | $1.3940e^{-01}$ | 1.010 | $7.5242e^{-04}$ | 2.038 | $1.1403e^{-01}$ | 0.969 |
| 1/64 | $6.8166e^{-02}$ | 1.032 | $1.9094e^{-04}$ | 2.055 | $5.5664e^{-02}$ | 1.034 |

Table 2: Numerical errors and convergence rates for Example $7.1$ with ${P}_{1}$–${P}_{0}$ elements

| $h$ | $\Vert \phi-\Phi^{i}_{h}\Vert _{L^{2}(\Omega_{p})}$ | Rate | $\vert ({\bf e}^{i}_{\mbox{\boldmath\(\omega\)}},{\bf e}_{\phi}^{i})\vert _{\mathcal{B}}$ | Rate |
|---|---|---|---|---|
| 1/2 | $7.6361e^{-02}$ |  | $1.4791e^{0}$ |  |
| 1/4 | $2.4652e^{-02}$ | 1.631 | $7.3933e^{-01}$ | 1.000 |
| 1/8 | $4.2891e^{-03}$ | 1.928 | $3.2385e^{-01}$ | 1.019 |
| 1/16 | $1.1265e^{-03}$ | 1.966 | $1.5609e^{-01}$ | 0.987 |
| 1/32 | $2.8828e^{-04}$ | 2.038 | $7.8699e^{-02}$ | 1.025 |
| 1/64 | $7.0204e^{-05}$ | 2.052 | $3.8660e^{-02}$ | 1.054 |

Table 3: Numerical errors and convergence rates for Example $7.1$ with ${P}_{1}$–${P}_{2}$–${P}_{1}$ elements.

| $h$ | $\vert ({\bf e}^{i}_{\mbox{\boldmath\(\sigma\)}},{\bf e}_{{\bf u}}^{i})\vert _{\mathcal{A}}$ | Rate | $\Vert {\bf u}^{i}-{\bf U}^{i}_{h}\Vert _{L^{2}(\Omega)}$ | Rate | $\Vert p^{i}-P_{h}^{i}\Vert _{L^{2}(\Omega_{f})}$ | Rate |
|---|---|---|---|---|---|---|
| 1/2 | $1.2745e^{0}$ |  | $2.2755e^{-02}$ |  | $3.8440e^{-01}$ |  |
| 1/4 | $3.2301e^{-01}$ | 1.947 | $3.4608e^{-03}$ | 2.693 | $1.1670e^{-01}$ | 1.719 |
| 1/8 | $8.3756e^{-02}$ | 1.980 | $4.9149e^{-04}$ | 2.817 | $3.0947e^{-02}$ | 1.914 |
| 1/16 | $1.8793e^{-02}$ | 2.015 | $6.7634e^{-05}$ | 2.915 | $7.6678^{-03}$ | 2.012 |
| 1/32 | $4.6392e^{-03}$ | 2.018 | $1.1208e^{-05}$ | 2.986 | $1.8504e^{-03}$ | 2.050 |

Table 4: Numerical errors and convergence rates for Example $7.1$ with ${P}_{2}$–${P}_{1}$ elements

| $h$ | $\Vert \phi-\Phi^{i}_{h}\Vert _{L^{2}(\Omega_{p})}$ | Rate | $\vert ({\bf e}^{i}_{\mbox{\boldmath\(\omega\)}},{\bf e}_{\phi}^{i})\vert _{\mathcal{B}}$ | Rate |
|---|---|---|---|---|
| 1/2 | $3.5787e^{-02}$ |  | $2.1691e^{0}$ |  |
| 1/4 | $4.1440e^{-03}$ | 2.982 | $5.4401e^{-01}$ | 1.962 |
| 1/8 | $3.6195e^{-04}$ | 3.011 | $1.0989e^{-01}$ | 1.995 |
| 1/16 | $3.9636e^{-05}$ | 3.019 | $2.5661e^{-02}$ | 2.030 |
| 1/32 | $5.0149e^{-06}$ | 3.051 | $6.5821e^{-03}$ | 2.098 |

Tables 1–4 provide the computational errors and the order of convergence for discontinuous $P_{0}-P_{1}-P_{0}$ and $P_{1}-P_{2}-P_{1}$ elements for the fluid region, and discontinuous $P_{1}-P_{0}$ and $P_{2}-P_{1}$ elements for porous media, respectively. For both cases, parameters are taken as $C_{11}=10$ and $C_{11}=20$, respectively. The time step $\Delta t$ has been taken as $O(h)$ and $O(h^{2})$ for $P_{0}-P_{1}-P_{0}$, $P_{1}-P_{0}$, and $P_{1}-P_{2}-P_{1}$, $P_{2}-P_{1}$, respectively. We notice that the computational results of Tables $1$-$4$ support our theoretically derived convergence rates.

Example 7.2 The computational domain and the interface condition are chosen similar to Example 7.1.

$$\displaystyle{\bf u} \displaystyle=[(exp(x+y)+y)exp(t),-(exp(x+y)+x)exp(t)],$$

$$\displaystyle p \displaystyle=(cos(\pi x)cos(\pi y)+x)exp(t),\hskip 9.24994pt\phi=(exp(x+y)-cos(\pi x)+xy)exp(t).$$

Table 5: Numerical errors and convergence rates for Example 7.2 with ${P}_{0}$–${P}_{1}$–${P}_{0}$ elements.

| $h$ | $\vert ({\bf e}^{i}_{\mbox{\boldmath\(\sigma\)}},{\bf e}_{{\bf u}}^{i})\vert _{\mathcal{A}}$ | Rate | $\Vert {\bf u}^{i}-{\bf U}^{i}_{h}\Vert _{L^{2}(\Omega)}$ | Rate | $\Vert p^{i}-P_{h}^{i}\Vert _{L^{2}(\Omega_{f})}$ | Rate |
|---|---|---|---|---|---|---|
| 1/2 | $3.4711e^{0}$ |  | $1.1761e^{0}$ |  | $5.0668e^{0}$ |  |
| 1/4 | $2.0074e^{0}$ | 0.981 | $2.9853e^{-01}$ | 1.939 | $2.4873e^{0}$ | 0.947 |
| 1/8 | $1.6772e^{0}$ | 1.014 | $6.4333e^{-02}$ | 1.978 | $9.7868e^{-01}$ | 0.971 |
| 1/16 | $1.1743e^{0}$ | 1.016 | $1.5886e^{-02}$ | 2.017 | $7.6099e^{-01}$ | 1.039 |
| 1/32 | $5.7788e^{-01}$ | 1.018 | $4.1409e^{-03}$ | 2.021 | $3.8805e^{-01}$ | 1.045 |
| 1/64 | $2.9260e^{-01}$ | 1.023 | $1.0195e^{-03}$ | 2.022 | $2.0119e^{-01}$ | 1.051 |

Table 6: Numerical errors and convergence rates for Example 7.2 with ${P}_{1}$–${P}_{0}$ elements.

| $h$ | $\Vert \phi-\Phi^{i}_{h}\Vert _{L^{2}(\Omega_{p})}$ | Rate | $\vert ({\bf e}^{i}_{\mbox{\boldmath\(\omega\)}},{\bf e}_{\phi}^{i})\vert _{\mathcal{B}}$ | Rate |
|---|---|---|---|---|
| 1/2 | $3.2114e^{-01}$ |  | $4.0484e^{0}$ |  |
| 1/4 | $6.3883e^{-02}$ | 1.974 | $1.8240e^{0}$ | 0.992 |
| 1/8 | $1.3078e^{-02}$ | 1.982 | $7.5843e^{-01}$ | 1.007 |
| 1/16 | $2.8530e^{-03}$ | 2.019 | $3.5484e^{-01}$ | 1.095 |
| 1/32 | $7.2621e^{-04}$ | 2.028 | $1.7655e^{-01}$ | 1.015 |
| 1/64 | $1.8377e^{-04}$ | 2.032 | $8.8759e^{-02}$ | 1.026 |

Table 7: Numerical errors and convergence rates for Example 7.2 with ${P}_{1}$–${P}_{2}$–${P}_{1}$ elements.

| $h$ | $\vert ({\bf e}^{i}_{\mbox{\boldmath\(\sigma\)}},{\bf e}_{{\bf u}}^{i})\vert _{\mathcal{A}}$ | Rate | $\Vert {\bf u}^{i}-{\bf U}^{i}_{h}\Vert _{L^{2}(\Omega)}$ | Rate | $\Vert p^{i}-P_{h}^{i}\Vert _{L^{2}(\Omega_{f})}$ | Rate |
|---|---|---|---|---|---|---|
| 1/2 | $1.4977e^{0}$ |  | $5.4749e^{-02}$ |  | $1.5136e^{0}$ |  |
| 1/4 | $3.4016e^{-01}$ | 1.963 | $5.8584e^{-03}$ | 3.017 | $8.9997e^{-01}$ | 2.083 |
| 1/8 | $7.2347e^{-02}$ | 2.013 | $6.4989e^{-04}$ | 3.022 | $1.1302e^{-01}$ | 2.085 |
| 1/16 | $1.6928e^{-02}$ | 2.023 | $7.8000e^{-05}$ | 3.047 | $1.4376e^{-02}$ | 2.097 |
| 1/32 | $4.3415e^{-03}$ | 2.095 | $9.4340e^{-06}$ | 3.058 | $2.0123e^{-03}$ | 2.099 |

Table 8: Numerical errors and convergence rates for Example 7.2 with ${P}_{2}$–${P}_{1}$ elements.

| $h$ | $\Vert \phi-\Phi^{i}_{h}\Vert _{L^{2}(\Omega_{p})}$ | Rate | $\vert ({\bf e}^{i}_{\mbox{\boldmath\(\omega\)}},{\bf e}_{\phi}^{i})\vert _{\mathcal{B}}$ | Rate |
|---|---|---|---|---|
| 1/2 | $4.2570e^{-02}$ |  | $7.4881e^{-01}$ |  |
| 1/4 | $5.9015e^{-03}$ | 2.850 | $2.3889e^{-01}$ | 1.648 |
| 1/8 | $7.1122e^{-03}$ | 3.002 | $3.9794e^{-02}$ | 1.960 |
| 1/16 | $8.8777e^{-05}$ | 3.010 | $9.9782e^{-03}$ | 1.995 |
| 1/32 | $1.1018e^{-05}$ | 3.052 | $2.5640e^{-03}$ | 2.058 |

Tables 5–8 indicate the computational errors and the order of convergence for discontinuous $P_{0}-P_{1}-P_{0}$ and $P_{1}-P_{2}-P_{1}$ elements for the fluid region, and discontinuous $P_{1}-P_{0}$ and $P_{2}-P_{1}$ elements for porous media, respectively. The parameters are chosen as $C_{11}=10$ and $C_{11}=20$ for both cases. The time step has been chosen similar to Example 7.1. We observe that these results are consistent with the theoretically derived results.

(a) First velocity component along the line $x=0.5$.

(b) Second velocity component along the line $y=1.5$.

(c) Pressure along the line $y=1.5$.

(d) Piezometric head along the line $y=0.5$.

Figure 2: Velocity components, pressure, and piezometric head for lid-driven cavity flow with $\mu=1$.

Example 7.3 (Benchmark Problem) In this example, the lid-driven cavity flow test is considered on the computational regions $\Omega_{f}=(0,1)\times(1,2),$ $\Omega_{p}=(0,1)\times(0,1)$, and $\Gamma=(0,1)\times\{1\}$ with ${\bf f}_{f}=(0,0)$ and $f_{p}=0$. The velocity on the upper boundary of the domain is ${\bf u}=(1,0)$, and no-slip boundary conditions are considered on the other part of the domain. Below, the mentioned boundary conditions are presented:

$$\displaystyle\begin{cases}{\bf u}=(1,0)&\text{on}\,\,(0,1)\times\{2\},\\ {\bf u}=(0,0)&\text{on}\,\,\{0\}\times(1,2)\cup\{1\}\times(1,2),\\ \phi=0&\text{on}\,\,\partial\Omega_{p}\setminus\Gamma.\end{cases}$$

In order to perform the simulation, discontinuous $P_{1}-P_{2}-P_{1}$ elements for the fluid region and discontinuous $P_{2}-P_{1}$ elements for porous media have been chosen, respectively, with final time $T=20$, $\Delta t=0.01$, and $h=\frac{1}{32}$. Here, we have considered different $\mu=\{1,1/100,1/1000\}$, ${\bf K}=\{1,1/1000\}$, $C_{11}=20$, and other parameters are $1$. In Figure 2, we have shown a comparison along the lines $(0.5,y)$, $(x,1.5)$, and $(x,0.5)$ between unsteady and steady NSD problems. We observe that for large time, the unsteady NSD approximate solution converges to the steady NSD approximate solution. Figure 3 yields the streamlines for the time-dependent problem for various values of $\mu$ and ${\bf K}$. As values of $\mu$ decrease, we notice that the primary vortex moves toward the cavity’s center. Also, a second and third vortex may also develop near the interface. For the smaller value of the permeability, the streamlines of the numerical velocity show the stability of the method. From the figures, it can be observed that the numerical scheme can effectively simulate the fluid flow.

(a) $\mu=1$, ${\bf K}=1$

(b) $\mu=1/100$, ${\bf K}=1$

(c) $\mu=1/1000$, ${\bf K}=1$

(d) $\mu=1$, $K=1/1000$

Figure 3: Stream lines for evolutionary NSD with $\mu=1,1/100,1/1000$ and $K=1,1/1000$ at final time $T=20$.

## 8 Conclusion

In this article, the LDG method for coupled unsteady NSD equations has been utilized, contributing novel insights. A locally conservative fully discrete numerical scheme for the coupled model has been proposed and analyzed along with its existence and uniqueness. Then, optimal error estimates in the energy norm have been derived with the help of standard projections. However, they are not adequate to achieve an optimal error estimate in the $L^{\infty}(\textbf{L}^{2})$-norm. Therefore, modified Oseen operators have been introduced in the LDG setup, and their approximation properties have been established to conquer the difficulties. With the help of modified Oseen operators, optimal error estimates for velocity and piezometric head in the $L^{\infty}({\bf L}^{2})$ and $L^{\infty}(L^{2})$-norms have been derived, respectively. Also, an $L^{\infty}(L^{2})$-norm error bound for pressure is obtained. For temporal discretization, the backward Euler method has been considered, and fully discrete error estimates have been established. Finally, numerical experiments have been performed to confirm our theoretical findings and prove the efficiency of the scheme.

## Acknowledgements

The first author would like to express her heartfelt gratitude to the Department of Science and Technology (DST), Government of India, for the financial support (DST/INSPIRE Fellowship/IF210197). The second and third authors would like to express their gratitude to Anusandhan National Research Foundation (ANRF), Government of India, under the Core Research Grant project no. CRG/2023/006366.

## Declarations

Conflict of interest The authors declare no competing interests.
