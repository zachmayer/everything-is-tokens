---
url: https://arxiv.org/abs/2611.15132v1
published: 2026-11-11T07:17:03+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# A Monotone Meshfree-Particle Method for Mean Field Games on Scattered Point Clouds

We develop a monotone meshfree–particle method for mean field games (MFGs). We discretize the backward Hamilton–Jacobi–Bellman (HJB) equation on a fixed scattered cloud, transport the forward Fokker–Planck law with reflected and killed particles, and close the fictitious-play loop by interpolation and mass-preserving kernel density estimation. Monotonicity is imposed row by row on two-dimensional clouds. Each row combines a positive generalized finite difference Laplacian with a nonnegative decomposition of the drift along rays to surrounding visible neighbors, with mirror images at reflecting walls, and every fixed-policy matrix is an M-matrix for arbitrary cell-Péclet number. We prove a discrete comparison principle and, on polygons with re-entrant corners included, that one HJB solve at a prescribed density converges to the viscosity solution off the boundary vertices, for convex Hamiltonians of at most quadratic growth under a structure condition. On a two-room floor plan with re-entrant door jambs, the computed HJB solutions converge to exact ones. A source-free exact MFG tests the fully coupled computation. At matched degrees of freedom on a grid domain, the meshfree HJB solve has a larger $L^{2}$ error and a smaller $L^{\infty}$ error than a five-point finite-difference solve, and is about twice as expensive including the stencil construction. On a non-convex evacuation game, the interior nodes of nine clouds receive monotone rows, apart from a few next to the boundary vertices that copy a neighbor.

Keywords: mean field games, generalized finite difference methods, discrete comparison principle, monotone schemes, crowd dynamics.

## 1 Introduction

The self-organized motion of large interacting populations, such as pedestrian crowds evacuating a floor plan or agents steering around obstacles toward a target, can be modeled, in the continuum limit, by a coupled system of a backward Hamilton–Jacobi–Bellman (HJB) equation and a forward Fokker–Planck (FP) transport equation. Mean field game (MFG) theory, introduced independently by Lasry and Lions [32] and Huang, Malhamé, and Caines [Caines2006Large], furnishes this structure as the mean-field limit of $N$-player differential games. For the pedestrian setting, it continues a modeling line running from social-force and continuum crowd models [27, 28] to their MFG formulations [3].

Among MFG numerical methods, established HJB stability and, when adjoint-consistent, Eulerian mass conservation come with a structured or body-fitted mesh. For coupled second-order MFGs with nondifferentiable Hamiltonians, convergence rates follow from a single stabilized bilinear form serving both equations [38]. There, the forward operator is the discrete adjoint of the backward one, so both inherit one stability constant. The framework is posed on polytopal domains with homogeneous Dirichlet data and acute meshes. Particle approximation has been carried out for one-dimensional first-order planning problems [18], while trajectory-based semi-Lagrangian schemes reach degenerate second-order ones [14]. Learning and flow-matching routes bypass the classical HJB solver altogether [33, 48].

A monotone, stable and consistent scheme converges to the viscosity solution whenever the limit problem admits a comparison principle [4]. On a grid or a mesh, monotonicity is a property of the whole discretization. The upwind five-point stencil [2] needs a structured grid, and edge-averaged elements give M-matrices for every continuous diffusion and drift exactly when the triangulation satisfies a discrete angle condition, which, in the plane, is equivalent to the Delaunay condition up to rare exceptions near the boundary [46, Lems. 2.1 and 3.2]. One violating edge therefore voids the guarantee for the entire matrix. On a grid, wide stencils give monotone HJB diffusion terms, with nonnegative coefficients from a linear program at each node [10]. Body-fitted finite-element and discontinuous-Galerkin methods conform to complex domains [41, 37]. On the boundary side, monotone second-order schemes reach oblique conditions on smooth bounded domains [12] and nonlinear mixed conditions on unstructured meshes [30], the latter assuming comparison for the limit problem outright.

For monotone meshless discretization, Seibold [39] constructed positive Laplacian stencils, Ye and Tian [47] treated linear non-divergence-form elliptic operators, Froese [24] obtained monotone point-cloud approximations of functions of the Hessian eigenvalues converging to viscosity solutions, and Finlay and Oberman [22] improved their accuracy. These works treat stationary second-order equations, with no drift term and no coupled forward equation. Filtered schemes combine a base monotone scheme with a higher-order non-monotone one [23, 9].

On the evacuation domain treated here, with a circular obstacle and re-entrant door jambs, a monotone grid or mesh scheme is possible but not routine, and the jambs violate the boundary smoothness that the oblique schemes above require. Particles transport the density without a mesh, but the backward equation still needs a stencil, and a scattered cloud has no mesh connectivity to build one from. A cloud that moved with the particles would also need a new stencil at every iteration.

We discretize the backward HJB equation on a fixed scattered cloud, transport the forward FP law with reflected and killed particles, and couple the two by interpolation and mass-preserving kernel density estimation (KDE). The method is a particle-in-cell architecture [7] in which the fixed cloud takes the place of the mesh. We impose monotonicity row by row. A quadratic program (QP) returns Laplacian weights with nonnegative off-center entries, and the drift is written as a nonnegative combination of rays from the node to visible neighbors that surround it with no angular gap above a fixed cap. We call this a guarded simplicial fan. Where the physical row cannot be completed near a reflecting wall, mirror images of the neighbors across the wall are added, and next to an exit, the node takes the exit’s Dirichlet value. If none of these is possible, the node is refused, which stops the run unless the node lies next to a boundary vertex, where it copies the value of a neighbor. Table 1 places the method among the alternatives.

Table 1: Comparison of MFG numerical methods. Mass conservation: *adjoint* (adjoint-consistent HJB–FP pair), *transport* (characteristic-based), and *particle-exact* (empirical transport, with Skorokhod reflection in the proposed method). Discrete maximum principle (DMP): *upwind*, *posL+fan* (positive Laplacian plus simplicial-fan upwind), and *-dep.* (dependent on the chosen FEM or interpolation variant). GFDM: generalized finite difference method. ^(†)KDE preserves its input mass: unit mass under reflection and surviving sub-probability mass with exits.

| Method (Ref.) | Geometry | Mass Conserv. | DMP | HJB-stab. |
|---|---|---|---|---|
| FDM [2, 1] | Cartesian | adjoint | $\checkmark$ (upwind) | $\checkmark$ |
| FEM [37] | Simplicial | scheme-dep. | $\checkmark$ (stabilized) | $\checkmark$ |
| Semi-Lag. [14] | Grid | transport | interp.-dep. | $\checkmark$ |
| Particle [18] | Meshfree | particle-exact | — | — |
| Learning and flow matching [33, 48] | Meshfree | not guar. | — | — |
| GFDM-particle | Meshfree | particle-exact^(†) | $\checkmark$ (posL+fan) | $\checkmark$ |

#### Contributions of the current study.

1.  A monotone HJB scheme on scattered clouds. With nonnegative off-center weights and zero row sums in each row, the Bellman residual is monotone, the matrix of each fixed policy is an M-matrix at any cell-Péclet number, and a discrete comparison principle holds. Upwind grids and edge-averaged or stabilized elements reach that guarantee on a mesh [46, 37]. Here it holds on a scattered cloud, with no separation of the cloud points.

2.  Convergence on polygons. On polygons, re-entrant corners included, one HJB solve at a prescribed density converges to the viscosity solution off the boundary vertices, for convex Hamiltonians of at most quadratic growth under a structure condition. A mirror row enforces normal reflection at the wall.

3.  A coupled meshfree–particle architecture. We build the stencil once—cloud, visibility, positive-QP rows, fan geometry and sparsity pattern—and reuse it throughout the outer iteration. Only the policy matrix is reassembled and refactorized at each Howard step, and the forward stage keeps exact Lagrangian mass accounting.

4.  Verification against exact solutions. Exact solutions on a floor plan test the rows of the theorem. A closed-form benchmark on a square measures rates and, against a five-point finite-difference solve, the cost of the construction, and a source-free exact MFG measures the accuracy of the fully coupled computation. On a non-convex two-exit game, we check each computed row on nine clouds.

## 2 Eulerian and Lagrangian formulations

Let $\Omega\subset\mathbb{R}^{d}$ be a bounded Lipschitz domain, let $\mathcal{A}\subseteq\mathbb{R}^{d_{\alpha}}$ be closed, and compact unless $\mathcal{L}/(1+\lvert b\rvert)\to\infty$ as $\lvert\alpha\rvert\to\infty$, and take an uncontrolled constant isotropic diffusion $\sigma>0$. When the reflecting wall $\Gamma_{\mathrm{refl}}$ is nonempty, we assume that normal reflection on it defines a well-posed Skorokhod problem. The nonsmooth-domain theory for oblique reflection is developed in [20, 21]. No convergence theorem below uses the reflected dynamics. In the interior, a representative agent with feedback control $\alpha_{t}=\pi(t,X_{t})$ follows, for a standard $d$-dimensional Brownian motion $\{W_{t}\}$,

$$\mathop{}\!\mathrm{d}X_{t}=b(X_{t},m_{t},\alpha_{t})\mathop{}\!\mathrm{d}t+\sigma\mathop{}\!\mathrm{d}W_{t},\qquad X_{0}\sim m_{0}.$$

Let $\tau_{\mathrm{abs}}:=\inf\{t\geq 0:X_{t}\in\Gamma_{\mathrm{abs}}\}$ be the hitting time of the absorbing exit $\Gamma_{\mathrm{abs}}$, with $\tau_{\mathrm{abs}}=\infty$ when $\Gamma_{\mathrm{abs}}=\emptyset$. With reflection on $\Gamma_{\mathrm{refl}}$ and killing on $\Gamma_{\mathrm{abs}}$, the agent minimizes the stopped cost built from a running cost $\mathcal{L}$, a terminal cost $G$, and an exit datum $g_{\mathrm{exit}}$, as follows

$$J_{m}(\pi)=\mathbb{E}\left[\int_{0}^{T\wedge\tau_{\mathrm{abs}}}\mathcal{L}(X_{t},m_{t},\alpha_{t})\mathop{}\!\mathrm{d}t+\mathbbm{1}_{\{\tau_{\mathrm{abs}}>T\}}G(X_{T},m_{T})+\mathbbm{1}_{\{\tau_{\mathrm{abs}}\leq T\}}g_{\mathrm{exit}}(\tau_{\mathrm{abs}},X_{\tau_{\mathrm{abs}}})\right].$$

Define

$$H(x,p,m):=\sup_{\alpha\in\mathcal{A}}\{-p\cdot b(x,m,\alpha)-\mathcal{L}(x,m,\alpha)\},$$

and fix a measurable optimal-control selector and its associated optimal drift,

$$\displaystyle\alpha^{*}(x,p,m) \displaystyle\in\argmax_{\alpha\in\mathcal{A}}\{-p\cdot b(x,m,\alpha)-\mathcal{L}(x,m,\alpha)\},$$

$$\displaystyle b^{*}(x,p,m) \displaystyle:=b\big(x,m,\alpha^{*}(x,p,m)\big).$$

When the maximizer is unique and $H$ is differentiable in $p$, $b^{*}=-\nabla_{p}H$. The density is a probability flow under pure reflection and a sub-probability flow when particles are killed at an absorbing exit. A mean field equilibrium is a pair $(u,m)$ solving

$$\displaystyle-\partial_{t}u-\frac{\sigma^{2}}{2}\Delta u+H(x,\nabla u,m)=0, \displaystyle(t,x)\in[0,T)\times\Omega,$$

$$\displaystyle\partial_{t}m-\frac{\sigma^{2}}{2}\Delta m+\operatorname{div}\big(m\,b^{*}(x,\nabla u,m)\big)=0, \displaystyle(t,x)\in(0,T]\times\Omega,$$

$$\displaystyle u(T,x)=G(x,m(T)),\hskip 9.24994ptm(0,x)=m_{0}(x).$$

On $\partial\Omega=\Gamma_{\mathrm{refl}}\cup\Gamma_{\mathrm{abs}}$, with $\Gamma_{\mathrm{abs}}$ relatively open in $\partial\Omega$ and outward normal $\nu$, we have

$$\displaystyle\partial_{\nu}u=0\ \text{on}\ \Gamma_{\mathrm{refl}}, \displaystyle\quad u=g_{\mathrm{exit}}\ \text{on}\ \Gamma_{\mathrm{abs}},$$

$$\displaystyle\Big(\tfrac{\sigma^{2}}{2}\nabla m-m\,b^{*}(x,\nabla u,m)\Big)\cdot\nu=0\ \text{on}\ \Gamma_{\mathrm{refl}}, \displaystyle\quad m=0\ \text{on}\ \Gamma_{\mathrm{abs}}.$$

#### Solution concept.

Viscosity solutions and boundary conditions in the viscosity sense are understood as in [15, Secs. 7.A and 8], relative to $[0,T)$, so that the inequalities include $t=0$. The exit condition holds on $[0,T)$ and the terminal condition at $t=T$, so the terminal cost and $g_{\mathrm{exit}}$ need not agree on $\Gamma_{\mathrm{abs}}$. Existence and comparison for the mixed terminal–boundary-value problem are posed off the boundary points where the outward normal is undefined or the boundary condition changes type, and off the exit at $t=T$. We assume them in general, prove comparison for a class of Hamiltonians in Section B.11, and obtain existence on polygons in Theorem 4.4. When they hold, $u$ denotes the unique bounded viscosity solution, and its continuity on that set is the only solution regularity the convergence theorem uses.

#### Particle representation.

Substituting the selected optimal drift into (2.1) gives the closed-loop McKean–Vlasov stochastic differential equation (SDE)

$$\displaystyle\mathop{}\!\mathrm{d}X_{t} \displaystyle=b^{*}(X_{t},\nabla u(t,X_{t}),m_{t})\mathop{}\!\mathrm{d}t+\sigma\mathop{}\!\mathrm{d}W_{t}-\nu(X_{t})\mathop{}\!\mathrm{d}\ell_{t},\qquad t<\tau_{\mathrm{abs}},$$

$$\displaystyle m_{t}(B) \displaystyle=\mathbb{P}(X_{t}\in B,\ t<\tau_{\mathrm{abs}}),$$

where $B\subseteq\overline{\Omega}$ is any Borel set, $\ell_{t}$ is the reflecting-boundary local time and the process is killed at $\tau_{\mathrm{abs}}$. Under standard Lipschitz and Skorokhod well-posedness assumptions, its law is a weak solution of (2.4b) [34]. The empirical measure of $N$ particles, with a survival indicator when exits kill them, is expected to converge weakly to $m_{t}$, as propagation of chaos gives in the classical setting [42].

## 3 Coupled GFDM-particle MFG solver

We turn to the discrete realization of the system (2.4)–(2.6). We employ a generalized finite difference method (GFDM) to approximate the spatial derivatives of the value function on a static point cloud. The collocation points $\{x_{i}\}_{i=1}^{N_{\mathrm{col}}}$ remain fixed throughout the computation, distinct from the moving particles $\{X_{l}(t)\}_{l=1}^{N_{p}}$ that carry probability mass for the FP equation. The two representations communicate by interpolation and KDE.

Since the FP density $m$ is the law of the McKean–Vlasov SDE (2.6), the FP equation is simulated by evolving particles. The coupling proceeds iteratively (Figure 1): (1) solve the HJB backward on the fixed cloud for a given density iterate and select the associated nodal optimal drift, (2) evolve particles forward with its interpolation, and (3) reconstruct the next density by KDE.

Figure 1: Operator structure of the GFDM-particle solver. The fixed-cloud HJB stage selects the nodal optimal control and its associated drift, interpolation passes that drift to the particles, reflected/killed SDE evolution advances the law, and KDE reconstructs the next density iterate.

### 3.1 Cloud and stencil quantities

We use the standard meshfree notion of fill distance [45], localized here to the candidate neighborhoods. Write $\mathcal{X}_{h}:=\{x_{i}\}_{i=1}^{N_{\mathrm{col}}}$ for a collocation cloud in the refinement family and set $\mathcal{X}_{h}^{\mathrm{int}}:=\mathcal{X}_{h}\cap\Omega$.

###### Definition 3.1 (Stencil geometry).

Let $x_{i}\in\mathcal{X}_{h}$, and let its candidate neighborhood satisfy $x_{i}\in\mathcal{V}_{i}\subset\mathcal{X}_{h}\cap B(x_{i},\delta_{i})\cap\overline{\Omega}$, with $(x_{i},x_{j})\subset\Omega$ for each $x_{j}\in\mathcal{V}_{i}\setminus\{x_{i}\}$. The local fill distance, taken over the points of the ball that $x_{i}$ sees, is

$$h_{i}:=\sup_{\begin{subarray}{c}x\in B(x_{i},\delta_{i})\cap\Omega\\ (x_{i},x)\subset\Omega\end{subarray}}\min_{x_{j}\in\mathcal{V}_{i}}\lvert x-x_{j}\rvert.$$

###### Definition 3.2 (Visibility).

An edge $[x_{i},x_{j}]$ with $x_{i},x_{j}\in\overline{\Omega}$ is *visible* if the open segment $(x_{i},x_{j})$ lies in $\Omega$, and a candidate neighborhood $\mathcal{V}_{i}$ is *visibility-safe* if all edges from $x_{i}$ to members of $\mathcal{V}_{i}$ are visible. Write $\mathcal{V}_{i}^{\mathrm{vis}}(\delta):=\{x_{j}\in\mathcal{X}_{h}\cap B(x_{i},\delta)\cap\overline{\Omega}:[x_{i},x_{j}]\text{ visible}\}$ for the largest such neighborhood of radius $\delta$.

Visibility filtering discards the remaining edges at stencil assembly, so no stencil couples nodes across solid material. For a refinement family, define $h:=\max_{x_{i}\in\mathcal{X}_{h}^{\mathrm{int}}}h_{i}$. Since only points visible from $x_{i}$ enter $h_{i}$, a region hidden behind an obstacle inflates neither $h_{i}$ nor $h$.

###### Definition 3.3 (Collocation family with local support).

A refinement family has *local support* if there exist $c_{\delta},C_{\delta}>0$, independent of $h$, such that

$$c_{\delta}h\leq\delta_{i}\leq C_{\delta}h,\qquad x_{i}\in\mathcal{X}_{h}^{\mathrm{int}},$$

and $\sup_{x\in\Omega}\operatorname{dist}(x,\mathcal{X}_{h})\to 0$ as $h\to 0$.

We ask for no separation of the nodes, since the two-dimensional Sobol sequence is not quasi-uniform [26]. The estimates below rest on the nonnegativity and the exact moments of the weights, on the aperture cap and on the locality of the stencils.

### 3.2 Row construction

#### The positive-Laplacian program.

The diffusion operator is the sparse nodal map

$$(\Delta_{h}u)_{i}:=\sum_{j\in\mathcal{V}_{i}}L_{ij}u_{j}.$$

Write $\mathsf{P}_{k}$ for the space of real polynomials of degree at most $k$. Seibold’s decoupled monotone Laplacian construction [39], extended to non-divergence-form operators by Ye and Tian [47], imposes nonnegativity on the weights of a row that is exact on $\mathsf{P}_{2}$,

$$\displaystyle\min_{L_{i,\cdot}} \displaystyle\lVert L_{i,\cdot}\rVert_{2}^{2}$$

$$\displaystyle\text{s.t.} \displaystyle\sum_{j}L_{ij}q(x_{j})=\Delta q(x_{i})\ \text{ for all }q\in\mathsf{P}_{2},\quad L_{ij}\geq 0\ (j\neq i),$$

optimizing directly over the physical stencil row $L_{i,\cdot}:=(L_{ij})_{j}$ (center and neighbors). Taking $q\equiv 1$ gives $\sum_{j}L_{ij}=0$. The quadratic objective of the QP (3.2) selects a minimal-norm feasible row.

#### The simplicial-fan advection operator.

The interior and reflected fan geometry is illustrated in Figure 2. Throughout, $d=2$. For a local density value $m_{i}$ and a fixed control $\alpha\in\mathcal{A}$, we discretize the advective term $b(x_{i},m_{i},\alpha)\cdot\nabla u(x_{i})$ by a *simplicial fan*. In the obstacle-free interior, ordered stencil rays $z_{ij}:=x_{j}-x_{i}$ generate a complete face-to-face complex of two-ray cones covering $\mathbb{R}^{2}$. Visibility filtering may leave the physical candidate fan, built from visible cloud points alone, open near an obstacle. Where a reflecting face is within reach, reflected rays complete it (Definition 3.6). The retained physical or reflected fan is geometry-only and fixed before any policy solve. On a complete fan, the drift of a control lies in a retained sector. Let $\lambda_{ij}^{\alpha}$ denote its nonnegative conic coordinates on the two bracketing rays, extended by zero to all other rays, which depend on $m_{i}$ only through $b$, and define

$$\displaystyle b(x_{i},m_{i},\alpha)=\sum_{j}\lambda_{ij}^{\alpha}z_{ij}, \displaystyle\quad\lambda_{ij}^{\alpha}\geq 0,$$

$$\displaystyle\sum_{j}\lambda_{ij}^{\alpha}\lvert z_{ij}\rvert\leq C_{\theta}\lvert b(x_{i},m_{i},\alpha)\rvert, \displaystyle\quad(A_{\mathrm{fan}}^{\alpha}u)_{i}:=\sum_{j}\lambda_{ij}^{\alpha}(u_{j}-u_{i}).$$

The existence of these coordinates and the stated bound follow from Lemma 3.5. Because the representation is exact on affine data, $A_{\mathrm{fan}}^{\alpha}$ is first-order consistent with $b(x_{i},m_{i},\alpha)\cdot\nabla$. Because its weights are nonnegative, $-A_{\mathrm{fan}}^{\alpha}$ contributes non-positive off-diagonals to the implicit matrix. A single operator is therefore both monotone and first-order consistent. In two dimensions, for a fixed drift direction, the row (3.3) is the monotone first-derivative scheme that Finlay and Oberman [22, Def. 1 and Lem. 1] write in barycentric coordinates on a point cloud, which is degenerate elliptic in the sense of Oberman [36]. They use it as a building block for second derivatives, in equations without a drift term. Here it discretizes the drift of the Bellman operator and enters one residual with the positive Laplacian.

Figure 2: Guarded-fan geometry. Adjacent retained rays define cones $C_{j}$, and coral marks the cone containing $b$. (a) A complete interior fan tiles $\mathbb{R}^{2}$. (b) Visibility leaves the physical fan open. Each ghost is a physical source reflected in the face, at equal distance $s_{ij}$ on either side (plum, dotted). The green rays to those ghosts complete the fan, and their weights fold back onto the physical sources.

Let $\mathscr{S}_{i}$ denote the adjacent ray pairs retained by the guarded fan at $x_{i}$.

###### Definition 3.4 (Complete fans).

Fix an aperture cap $\theta_{+}\in(0,\pi)$. The fan at $x_{i}$ is *complete* if the cones $\operatorname{cone}(z_{i,j},z_{i,j+1})$, $(j,j+1)\in\mathscr{S}_{i}$, cover $\mathbb{R}^{2}$ and $0<\angle(z_{i,j},z_{i,j+1})\leq\theta_{+}$ for each retained adjacent pair.

###### Lemma 3.5 (Simplicial-fan representation).

Let $d=2$ and suppose the fan at $x_{i}$ is complete. Then every $v\in\mathbb{R}^{2}$ admits coefficients satisfying

$$v=\sum_{j}\lambda_{ij}z_{ij},\qquad\lambda_{ij}\geq 0,\qquad\sum_{j}\lambda_{ij}\lvert z_{ij}\rvert\leq C_{\theta}\lvert v\rvert,$$

where $C_{\theta}:=1/\cos(\theta_{+}/2)$.

###### Sketch.

Every nonzero $v$ lies in one adjacent two-ray cone of a complete fan, and on a cone of aperture $\theta\leq\theta_{+}$ the law of cosines bounds the length-weighted coefficients by $\lvert v\rvert/\cos(\theta/2)$. See Section B.1 for the details. ∎

The constructed operator installs only complete physical or reflected fans on dynamic rows, so every control is represented on each assembled row.

#### Positive-row construction with reflecting closure.

A node whose visible pool lies in an open half-plane admits no nonnegative Laplacian row over physical points [39, Thm. 8]. Near a reflecting face, ghost images restore the missing side. For a mirror row, let $\mathscr{J}_{i}^{\mathrm{ghost}}$ denote the physical sources that receive reflected ghosts, write $x_{j}^{\mathrm{ghost}}$ for the ghost of $x_{j}$, and let $s_{ij}\geq 0$ be the inward distance of $x_{j}$, $j\in\mathscr{J}_{i}^{\mathrm{ghost}}$, from its selected planar face. Denote the augmented-row weight at $x_{j}^{\mathrm{ghost}}$ by $\widetilde{L}^{\mathrm{ghost}}_{ij}$, extended by zero for $j\notin\mathscr{J}_{i}^{\mathrm{ghost}}$. In addition to the positive $\mathsf{P}_{2}$ moments, the QP (3.2) imposes the linear discrete-obliqueness constraint

$$\widehat{\gamma}_{i,h}:=2\delta_{i}\sum_{j\in\mathscr{J}_{i}^{\mathrm{ghost}}}\widetilde{L}^{\mathrm{ghost}}_{ij}s_{ij}\geq\gamma_{0}>0,$$

where $\delta_{i}$ is the mirror-pool radius and $\gamma_{0}$ is independent of $h$. The mirror row is the folded row $L_{ij}:=\widetilde{L}_{ij}+\widetilde{L}^{\mathrm{ghost}}_{ij}$, with $\widetilde{L}_{ij}$ the augmented-row weight at $x_{j}$, and the reflected guarded fan folds each ghost ray onto its physical source in the same way.

###### Definition 3.6 (Row classification).

Fix a reach factor $\kappa>0$. At each interior node $x_{i}\in\mathcal{X}_{h}^{\mathrm{int}}$, the construction first builds the physical pool $\mathcal{V}_{i}^{\mathrm{vis}}(\delta_{i})$ of Definition 3.2 and its guarded fan, and then returns the first of the following that applies:

- (P) a *partial differential equation (PDE) row*, if the physical fan is complete and (3.2) is feasible on the initial or visibility-safe enlarged physical stencil within the pool.

- (D) an *absorbing-Dirichlet identity row*, if the boundary face nearest to $x_{i}$ is an absorbing exit at distance at most $\kappa\delta_{i}$.

- (R) a *mirror row*, if a reflecting face lies within distance $\kappa\delta_{i}$ of $x_{i}$, the folded fan over the physical rays and the rays reflected across such faces is complete, and the augmented weights satisfy (3.4).

- (X) a *refusal*: the construction is undefined at that node.

We sample no node on $\Gamma_{\mathrm{refl}}$. Nodes sampled on $\Gamma_{\mathrm{abs}}$ are not classified and take absorbing-Dirichlet identity rows with the exit datum.

Algorithm 1 Row construction.

Input: $\mathcal{X}_{h}$, pool radii $\delta_{i}$, initial stencils $\mathcal{V}_{i}^{0}\subseteq\mathcal{V}_{i}^{\mathrm{vis}}(\delta_{i})$, search radii $r_{1}<r_{2}<\cdots$, $\kappa>0$, $\theta_{+}\in(0,\pi)$, $\gamma_{0}>0$, the set $\Gamma_{\mathrm{c}}$ of boundary vertices and junctions, $C_{\mathrm{v}}>0$.

Output: The type of every $x_{i}\in\mathcal{X}_{h}^{\mathrm{int}}$ in Definition 3.6, and its row.

1 foreach *$x_{i}\in\mathcal{X}_{h}^{\mathrm{int}}$* do

      2 $\mathcal{V}\leftarrow\mathcal{V}_{i}^{\mathrm{vis}}(\delta_{i})$,  $Z\leftarrow$ a complete fan over $\mathcal{V}\cap B(x_{i},r_{k})$ with $k$ least, or $\emptyset$

      3 if *$Z\neq\emptyset$ and (3.2) is feasible on $\mathcal{V}_{i}^{0}$ or on $\mathcal{V}$* then type (P)

      4 else if *$\operatorname{dist}(x_{i},\Gamma_{\mathrm{abs}})=\operatorname{dist}(x_{i},\partial\Omega)\leq\kappa\delta_{i}$* then type (D)

      5 else if *$\operatorname{dist}(x_{i},\Gamma_{\mathrm{refl}})\leq\kappa\delta_{i}$* then

           6 $\mathcal{V}^{\mathrm{g}}\leftarrow\mathcal{V}\cup\{x_{j}^{\mathrm{ghost}}:x_{j}\in\mathcal{V}\}$,  $Z\leftarrow$ a complete fan over $\mathcal{V}^{\mathrm{g}}$, or $\emptyset$

           7 if *$Z\neq\emptyset$ and (3.2) with (3.4) is feasible on $\mathcal{V}^{\mathrm{g}}$* then type (R)

           8 else type (X)

      9 else type (X)

10 end foreach

11 foreach *$x_{i}$ of type (X)* do

      12 if *$\operatorname{dist}(x_{i},\Gamma_{\mathrm{c}})\leq C_{\mathrm{v}}h$* then copy row (3.8)

      13 else stop

14 end foreach

The type of every row is fixed before the first policy solve, by Algorithm 1. A node with no admissible row stops the run rather than falling back to a non-monotone row, unless it lies within a fixed multiple of the fill distance of a boundary vertex, where it copies the value of a nearby dynamic row.

### 3.3 Discrete HJB system and M-matrix structure

#### HJB time discretization and discrete Hamiltonian.

Let $\Delta t:=T/N_{t}$ and $t_{n}:=n\Delta t$, and let $\pi_{h}$ denote nodal sampling on the collocation cloud $\mathcal{X}_{h}$: for a scalar spatial function $v$,

$$\pi_{h}v:=\big(v(x_{j})\big)_{j=1}^{N_{\mathrm{col}}}.$$

For a time-dependent field, we apply $\pi_{h}$ at each $t_{n}$. For a smooth test function and a prescribed density field, the continuous HJB residual is

$$F[\varphi;m]:=-\partial_{t}\varphi-\frac{\sigma^{2}}{2}\Delta\varphi+H(x,\nabla\varphi,m).$$

The density enters through its local value, so we also write $F[\varphi;\mu](t,x)$ with a number $\mu$ in place of $m(t,x)$. For a nodal vector $W\in\mathbb{R}^{N_{\mathrm{col}}}$, with one value per collocation point, define the spatial discrete Hamiltonian at $x_{i}$ by

$$H_{i,h}[W;m_{i}]:=\sup_{\alpha\in\mathcal{A}}\left\{-(A_{\mathrm{fan}}^{\alpha}W)_{i}-\mathcal{L}(x_{i},m_{i},\alpha)\right\}.$$

When this supremum is attained, select the discrete optimal control as

$$\alpha_{i,h}^{*}[W;m_{i}]\in\argmax_{\alpha\in\mathcal{A}}\left\{-(A_{\mathrm{fan}}^{\alpha}W)_{i}-\mathcal{L}(x_{i},m_{i},\alpha)\right\}.$$

The associated discrete optimal drift is

$$b_{i,h}^{*}[W;m_{i}]:=b\big(x_{i},m_{i},\alpha_{i,h}^{*}[W;m_{i}]\big).$$

We suppress the arguments $h$, $W$, $m_{i}$ in $b_{i}^{*}$ whenever they are fixed and unambiguous. Thus, $\alpha$ denotes a generic control, $\alpha_{i,h}^{*}$ the selected discrete optimal control, and $b_{i,h}^{*}$ its associated optimal drift. The last two coincide only in the identity-drift case $b(x,m,\alpha)=\alpha$. If $x_{i}$ has a complete physical fan, then for all $\varphi\in\mathsf{P}_{1}$ and all density values $m_{i}$ for which the continuous Hamiltonian is finite, we have

$$H_{i,h}[\pi_{h}\varphi;m_{i}]=H(x_{i},\nabla\varphi,m_{i}).$$

A *discrete density history* is a family $M=(M^{n})_{n=0}^{N_{t}}\in(\mathbb{R}^{N_{\mathrm{col}}})^{N_{t}+1}$, where $M_{i}^{n}$ denotes the density value at the node $x_{i}$ and the time $t_{n}$. It is the input of one HJB solve, either the density iterate $M^{(k)}$ at outer iteration $k$ or the nodal sample of a prescribed density field. For a nodal history $W=(W^{n})_{n=0}^{N_{t}}\in(\mathbb{R}^{N_{\mathrm{col}}})^{N_{t}+1}$ and a discrete density history $M$, define the implicit Euler residual by

$$F_{h,\Delta t}^{n,i}(W;M):=-\frac{W_{i}^{n}-W_{i}^{n-1}}{\Delta t}-\frac{\sigma^{2}}{2}(\Delta_{h}W^{n-1})_{i}+H_{i,h}[W^{n-1};M_{i}^{n}].$$

A residual labeled by a space–time point has the time level of the value it determines. Thus the residual $F_{h,\Delta t}(W;M)(t_{n-1},x_{i})$ is $F_{h,\Delta t}^{n,i}(W;M)$. Let $\mathscr{I}_{h}^{\mathrm{dyn}}$ be the space–time indices of the interior and mirror rows and $\mathscr{I}_{h}^{\mathrm{data}}$ the terminal and absorbing-Dirichlet indices. A node next to a boundary vertex that admits no row has neither a residual nor an imposed datum, and we collect these indices in a third class $\mathscr{I}_{h}^{\mathrm{cl}}$, each equipped with the *copy row*

$$U_{i}^{n}-U_{\iota(i)}^{n}=0,\qquad(n,i)\in\mathscr{I}_{h}^{\mathrm{cl}},$$

where $\iota(i)$ indexes a dynamic row within a fixed multiple of the fill distance, $\lvert x_{\iota(i)}-x_{i}\rvert\leq C_{\mathrm{cl}}h$. A copy row annihilates constants and has the off-diagonal sign of the other two classes. Dynamic rows may use copied nodes as stencil sources, that is, $L_{ji}>0$ or $\lambda_{ji}^{\alpha}>0$ is allowed for a dynamic row $j$ and a copied node $i$. When no node is copied, $\mathscr{I}_{h}^{\mathrm{cl}}=\emptyset$ and all statements below reduce to the two-class case. Given $M^{(k)}$, let $g_{h}^{(k)}$ denote the imposed data, with

$$g_{h,i}^{(k),n}:=\begin{cases}G(x_{i},M^{(k),N_{t}}),&n=N_{t},\\ g_{\mathrm{exit}}(t_{n},x_{i}),&n<N_{t},\ x_{i}\text{ carrying an absorbing-Dirichlet row}.\end{cases}$$

Such a row is installed at a node near an absorbing exit, and the node need not lie on $\Gamma_{\mathrm{abs}}$. The exit datum is extended to that boundary layer. The discrete HJB system is

$$\displaystyle F_{h,\Delta t}^{n,i}(U^{(k+1)};M^{(k)}) \displaystyle=0, \displaystyle(n,i)\in\mathscr{I}_{h}^{\mathrm{dyn}},$$

$$\displaystyle U_{i}^{(k+1),n} \displaystyle=g_{h,i}^{(k),n}, \displaystyle(n,i)\in\mathscr{I}_{h}^{\mathrm{data}},$$

$$\displaystyle U_{i}^{(k+1),n}-U_{\iota(i)}^{(k+1),n} \displaystyle=0, \displaystyle(n,i)\in\mathscr{I}_{h}^{\mathrm{cl}}.$$

We hold the prescribed density iterate fixed through the backward sweep. Here $M_{i}^{(k),n}$ is the local density value sampled at the right endpoint of $[t_{n-1},t_{n}]$, a first-order time quadrature consistent with implicit Euler. The residual (3.7) is used by both the algorithm and the convergence proof.

With $b$ and $\mathcal{L}$ continuous in $\alpha$, the standing assumption of a compact control set, or of a running cost superlinear in the drift, makes the discrete Bellman supremum attained. The comparison principle itself needs only $\varepsilon$-maximizers.

For a policy $\alpha=(\alpha_{i})_{i}$, the fully implicit matrix acts by

$$(A^{\alpha}W)_{i}:=\begin{cases}\dfrac{W_{i}}{\Delta t}-\dfrac{\sigma^{2}}{2}(\Delta_{h}W)_{i}-(A_{\mathrm{fan}}^{\alpha}W)_{i},&x_{i}\text{ of type (P) or (R)},\\ W_{i},&x_{i}\text{ absorbing-Dirichlet},\\ W_{i}-W_{\iota(i)},&x_{i}\text{ copied},\end{cases}$$

and a fixed-policy step of (3.9) is a linear system with this matrix.

“M-matrix” means nonsingular M-matrix, with the characterizations of [6, Chap. 6].

###### Theorem 3.7 (Algebraic monotonicity of the constructed operator).

Suppose every dynamic row is of type (P) or (R) in the sense of Definition 3.6, with every ghost image, across one or several faces, being folded onto its physical source. Then:

- (i) every non-Dirichlet row constructed in this way satisfies $L_{ij}\geq 0$ $(j\neq i)$ and $\sum_{j}L_{ij}=0$, and hence the spatial generator $\Delta_{h}+A_{\mathrm{fan}}^{\alpha}$ is Metzler with zero row sum on each such row, and

- (ii) for any fixed policy $\alpha$, the matrix $A^{\alpha}$ of (3.10) is a nonsingular M-matrix for all $\Delta t>0$.

###### Sketch.

Feasibility of (3.2) gives nonnegative off-center coefficients and zero row sum. The augmented mirror program has the same properties, which ghost folding preserves. The fan adds another Metzler, zero-row-sum contribution. For a fixed policy, the dynamic rows of $A^{\alpha}$ are strictly diagonally dominant $Z$-matrix rows, while the data rows are identities. Eliminating the copied unknowns leaves a strictly diagonally dominant $Z$-matrix, so the whole matrix is a nonsingular M-matrix. The folding and block details are in Section B.2. ∎

#### HJB nonlinear inner solve: Howard’s policy iteration.

We solve each backward step of (3.9) by exact-policy Howard iteration [8]. All the benchmarks below use the quadratic drift-control instance $b(x,m,\alpha)=\alpha$, $\mathcal{L}=\frac{c}{2}\lvert\alpha\rvert^{2}+V(t,x)+f(m)$ with constant $c>0$, which is coercive, so that $\mathcal{A}=\mathbb{R}^{2}$. Then $H_{i,h}$ is piecewise quadratic over the retained sectors, and policy improvement therefore reduces to finitely many Euclidean projections and each policy-evaluation solve uses an M-matrix. This closed-form policy update is specific to the instance, while other Bellman data require an exact or convergent policy optimizer. We collect the update equations and the descent statement in Section A.3.

### 3.4 Coupling with the particles

#### Reflected-SDE particle scheme.

The particle step discretizes the reflected-and-killed dynamics (2.6). With the interpolated discrete optimal drift, Euler–Maruyama [31] gives

$$\displaystyle X_{l}(t_{n+1}) \displaystyle=R_{\Gamma}\big(X_{l}(t_{n}),\,Y_{n}^{l}\big),$$

$$\displaystyle Y_{n}^{l} \displaystyle:=X_{l}(t_{n})+b^{*}_{h}(X_{l}(t_{n}))\Delta t+\sigma\sqrt{\Delta t}Z_{n}^{l},\qquad Z_{n}^{l}\sim\mathcal{N}(0,\mathrm{Id}),$$

where $R_{\Gamma}(x,y)$ resolves the first contact of the segment $[x,y]$ with $\Gamma_{\mathrm{refl}}$ in closed form and reflects the remaining displacement about the contacted normal, iterating within the step. A normal projection onto $\overline{\Omega}$ is retained as a safeguard and is inactive once the contact is resolved. A trajectory is killed when its proposed segment first meets $\Gamma_{\mathrm{abs}}$. On the straight exits this is a test at the end of each step, so an excursion across $\Gamma_{\mathrm{abs}}$ within a step goes undetected. On smooth domains, killing tested only at the steps has a weak error of order $\Delta t^{1/2}$ [25, Thm. 2.4].

#### Cloud–particle transfer.

At each time slice, let $\mu_{t}^{N_{p}}:=N_{p}^{-1}\sum_{\tau_{l}>t}\delta_{X_{l}(t)}$ denote the surviving empirical sub-probability measure. Write $\mathcal{R}_{h_{\mathrm{KDE}}}$ for a reconstruction that maps it to a nodal density with the same total mass. On geometries admitting an exact image sum, it is the domain-kernel operator

$$\mathcal{K}_{h_{\mathrm{KDE}}}[\mu](x):=\int_{\overline{\Omega}}K^{\Omega}_{h_{\mathrm{KDE}}}(x,y)\mathop{}\!\mathrm{d}\mu(y),\qquad\int_{\overline{\Omega}}K^{\Omega}_{h_{\mathrm{KDE}}}(x,y)\mathop{}\!\mathrm{d}x=1\quad\text{for all }y\in\overline{\Omega}.$$

Consequently, $\int_{\overline{\Omega}}\mathcal{K}_{h_{\mathrm{KDE}}}[\mu]=\mu(\overline{\Omega})$. On obstacle geometry, we instead use the ghost-image reconstruction $\mathcal{K}^{\mathrm{gh}}_{h_{\mathrm{KDE}}}$ of Section A.4, which truncates the image sum and rescales the result to the input mass.

The reverse transfer applies the partition-of-unity interpolant $\mathcal{I}^{\mathrm{vec}}[\mathbf{v}](x):=\sum_{i}\psi_{i}(x)v_{i}$, with $\sum_{i}\psi_{i}(x)=1$, to the nodal optimal drift.

Algorithm 2combines these stages into the coupled solver. It builds the rows once, and at each outer iteration it solves the HJB system backward at the current density, moves the particles forward under the resulting drift, reconstructs their density by kernel density estimation, and averages it into the next density iterate.

Algorithm 2 GFDM-particle MFG solver.

Input: Initial density $m_{0}$, terminal cost $G$, time horizon $T$, parameters $(N_{t},N_{p},N_{\mathrm{col}},\sigma)$, number of outer iterations $K$, damping schedule $(\eta_{k})_{k\geq 0}\subset(0,1]$.

Output: Final iterate $(U^{(K)},M^{(K)})$.

1 Build the rows by Algorithm 1

2 Sample particles from $m_{0}$ and initialize the density history

3 for *$k\leftarrow 0$ to $K-1$* do

      4 Solve (3.9) backward by exact-policy Howard iteration

      5 Evolve particles by (3.11)

      6 Reconstruct $\widetilde{M}^{(k+1)}$ by $\mathcal{R}_{h_{\mathrm{KDE}}}$ and update $M^{(k+1)}\leftarrow(1-\eta_{k})M^{(k)}+\eta_{k}\widetilde{M}^{(k+1)}$

      7 Record the outer fixed-point residual $\lVert\widetilde{M}^{(k+1)}-M^{(k)}\rVert_{1}$

8 end for

With $\eta_{k}=1/(k+1)$, Algorithm 2 is a stochastic particle realization of MFG fictitious play [13], and $M^{(k)}$ is the running average of the past responses.

## 4 Comparison and convergence at a prescribed density

In this section, we prove a discrete comparison principle and stability, which hold at each density iterate, and then show the convergence of one HJB solve at a prescribed density, in the interior and up to planar reflecting segments and exit windows.

For the comparison theory, we fix a discrete density history $M=(M^{n})_{n=0}^{N_{t}}$ as in (3.7). Denote the corresponding imposed data by $g_{h}=(g_{h,i}^{n})$, indexed by $(n,i)\in\mathscr{I}_{h}^{\mathrm{data}}$.

###### Definition 4.1 (Discrete subsolution and supersolution).

A grid function $\underline{U}$ is a discrete subsolution if

$$\displaystyle F_{h,\Delta t}^{n,i}(\underline{U};M) \displaystyle\leq 0,\quad(n,i)\in\mathscr{I}_{h}^{\mathrm{dyn}},$$

$$\displaystyle\underline{U}_{i}^{n} \displaystyle\leq g_{h,i}^{n},\quad(n,i)\in\mathscr{I}_{h}^{\mathrm{data}},$$

$$\displaystyle\underline{U}_{i}^{n}-\underline{U}_{\iota(i)}^{n} \displaystyle\leq 0,\quad(n,i)\in\mathscr{I}_{h}^{\mathrm{cl}}.$$

A grid function $\overline{U}$ is a discrete supersolution if all three inequalities above, with $\underline{U}$ replaced by $\overline{U}$, are reversed.

###### Theorem 4.2 (Péclet-free discrete comparison principle).

Let $H$ have the Bellman form (2.3), with finite suprema in (3.5). Suppose every dynamic row has a complete fan and a Laplacian row with $L_{ij}\geq 0$ for $j\neq i$ and $\sum_{j}L_{ij}=0$, absorbing-Dirichlet nodes are imposed by identity rows, and any copied nodes are assigned the copy rows (3.8). If $\underline{U}$ is a discrete subsolution and $\overline{U}$ is a discrete supersolution in the sense of Definition 4.1, then

$$\underline{U}_{i}^{n}\leq\overline{U}_{i}^{n},\qquad x_{i}\in\mathcal{X}_{h},\quad n=0,\ldots,N_{t}.$$

###### Sketch.

Define $E^{n}:=\underline{U}^{n}-\overline{U}^{n}$ and freeze a maximizing supersolution policy at each dynamic row, or an $\varepsilon$-maximizer followed by $\varepsilon\downarrow 0$. Subtracting the two residual inequalities, we obtain

$$(A^{\bar{\alpha}}E^{n-1})_{i}\leq\frac{E_{i}^{n}}{\Delta t}\leq 0$$

on dynamic rows, with the same sign on data and copy rows. Since $(A^{\bar{\alpha}})^{-1}\geq 0$ by Theorem 3.7(ii), $E^{n}\leq 0$ implies $E^{n-1}\leq 0$. The terminal inequality and backward induction finish the proof. See Section B.3 for the details. ∎

#### Barles–Souganidis ingredients.

The Barles–Souganidis route [4] requires monotonicity, stability, and consistency of the same residual. Exact quadratic Laplacian moments and affine fan exactness give the smooth-test consistency of Proposition B.1, proved in Section B.4.

Rows exist when the pool sees enough of the cloud. For a pool radius above a fixed multiple of the fill distance, a node whose pool ball meets no boundary receives a row of type (P) by Corollary A.3, and a node whose ball meets the boundary in a chord receives a row of type (P) or (R) at a reflecting face and (P) or (D) at an exit window by Lemma A.4.

For a discrete solution $U=(U_{i}^{n})$, write $u_{h,\Delta t}(t_{n},x_{i}):=U_{i}^{n}$, with half-relaxed limits as $(h,\Delta t)\to 0$ taken over these space–time grid points, and abbreviate $u_{h}:=u_{h,\Delta t}$ when the time step is understood. Along a refinement family, $U$ and the density history $M$ depend on $h$, which we suppress, and we write

$$C_{H}:=\sup_{h}\sup_{n,i}\left\lvert H_{i,h}[0;M_{i}^{n}]\right\rvert.$$

#### Standing hypotheses.

Suppose $\partial\Omega$ is a finite union of $C^{1}$ arcs, and let $\Gamma_{\mathrm{c}}\subset\partial\Omega$ be the finite set of points at which $\partial\Omega$ is not $C^{1}$, together with the points of $\Gamma_{\mathrm{refl}}\cap\overline{\Gamma_{\mathrm{abs}}}$. The results of this section draw on the following.

- (H1) *Data.* $g_{T}:=G(\cdot,m(T))\in C(\overline{\Omega})$. The identity-row terminal data are consistent, in the sense that $\sup_{x_{i}\in\mathcal{X}_{h}}\lvert g_{h,i}^{N_{t}}-g_{T}(x_{i})\rvert\to 0$. The imposed absorbing-Dirichlet data are uniformly bounded, $g_{\mathrm{exit}}$ is bounded and continuous on $[0,T)\times\Gamma_{\mathrm{abs}}$, and $g_{h,i}^{n}\to g_{\mathrm{exit}}(t_{0},x_{0})$ along absorbing-Dirichlet rows with $(t_{n},x_{i})\to(t_{0},x_{0})\in[0,T)\times\Gamma_{\mathrm{abs}}$.

- (H2) *Hamiltonian.* $b,\mathcal{L}$ in (2.3) are continuous, and on bounded test gradients the active controls of the continuous and the discrete Hamiltonians lie in an $h$-independent compact set.

- (H3) *Rows.* At each $h$, every interior node is assigned a row of type (P), (D) or (R) in the sense of Definition 3.6, except that, for fixed $C_{\mathrm{v}},C_{\mathrm{cl}}>0$, a node within $C_{\mathrm{v}}h$ of $\Gamma_{\mathrm{c}}$ may instead take, in place of a refusal, the copy row (3.8) from a dynamic node within $C_{\mathrm{cl}}h$, carrying the drift of that node. These indices join $\mathscr{I}_{h}^{\mathrm{cl}}$.

- (H4) *Comparison.* For a prescribed density $m$, $H_{m}(t,x,p):=H(x,p,m(t,x))$ is convex in $p$, and there are constants $C_{\mathrm{q}}>0$ and $L\geq 0$ and a modulus $\omega_{H}$ such that

  $$\displaystyle H_{m}(t,x,p) \displaystyle\leq C_{\mathrm{q}}(1+\lvert p\rvert^{2}),$$

  $$\displaystyle H_{m}(t,x,q)-H_{m}(s,y,q) \displaystyle\leq\omega_{H}(\lvert t-s\rvert+\lvert x-y\rvert)+L(\lvert t-s\rvert+\lvert x-y\rvert)\lvert q\rvert.$$

At a prescribed continuous density, (H2) makes $C_{H}$ finite and bounds the drifts along $M$.

###### Proposition 4.3 (Fixed-density structure and stability).

Let $d=2$. Assume (H3) and $C_{H}<\infty$, and let $C_{0}$ bound the imposed terminal and absorbing-Dirichlet data uniformly in $h$. Then, at each fixed density iterate, the fully implicit residual $F_{h,\Delta t}$ is monotone in the Barles–Souganidis sense, and its solutions satisfy the constant-barrier bound $\lvert U_{i}^{n}\rvert\leq C_{0}+C_{H}T$, uniform in $h$ and $\Delta t$, so they are uniformly $L^{\infty}$-stable.

###### Sketch.

Under (H3), each fixed-policy residual is monotone, and the Bellman supremum preserves this property. Because the spatial rows annihilate constants, $C_{0}+C_{H}(T-t_{n})$ and $-C_{0}-C_{H}(T-t_{n})$ are discrete super- and subsolutions. Theorem 4.2 gives the stated bound. See Section B.10 for further details. ∎

Consistency, the remaining Barles–Souganidis ingredient, requires the density entering the Hamiltonian to converge, which holds when the density is prescribed.

###### Theorem 4.4 (Convergence on polygons at a prescribed density).

Let $\partial\Omega$ be a finite union of straight segments, and let each point of $\Gamma_{\mathrm{refl}}\cap\overline{\Gamma_{\mathrm{abs}}}$ lie in the relative interior of one of them. Let $m\in C([0,T]\times\overline{\Omega})$ be prescribed, set $M_{i}^{n}:=m(t_{n},x_{i})$, and assume (H1), (H2) and (H4). Let the family have local support, under the constants and the construction rules of Lemma A.4, with $\delta_{i}\geq(1+1/\sin(\pi/48))h_{i}$ at every node whose pool ball meets $\Gamma_{\mathrm{refl}}$. Then there are $C_{\mathrm{v}},C_{\mathrm{cl}}>0$ such that, with the copy rows that (H3) allows near $\Gamma_{\mathrm{c}}$, for all sufficiently small $h$ every interior node at distance at least $C_{\mathrm{v}}h$ from $\Gamma_{\mathrm{c}}$ receives a row of type (P), (D) or (R), and discrete solutions satisfy

$$u_{h,\Delta t}\to u\quad\text{locally uniformly on }[0,T)\times(\overline{\Omega}\setminus\Gamma_{\mathrm{c}})\quad\text{as }(h,\Delta t)\to 0,$$

where $u$ is the unique bounded viscosity solution of the terminal–boundary-value problem on $Q_{\mathrm{c}}:=([0,T]\times(\overline{\Omega}\setminus\Gamma_{\mathrm{c}}))\setminus(\{T\}\times\overline{\Gamma_{\mathrm{abs}}})$. In particular, this solution exists.

###### Sketch.

Away from $\Gamma_{\mathrm{c}}$, a ball of the pool radius meets the boundary in at most one chord, so Lemma A.4 gives a row at every node there. Copy sources near $\Gamma_{\mathrm{c}}$ exist, which gives (H3). Let $\overline{u}$ and $\underline{u}$ be the upper and lower half-relaxed limits. In $\Omega$, Proposition B.1 and Proposition 4.3 make them viscosity subsolutions and supersolutions. At an upper contact of $\overline{u}-\varphi$ on a reflecting segment, a subsequence of type (P) rows gives $F[\varphi;m]\leq 0$, and on a subsequence of type (R) rows Proposition B.2 gives

$$F_{h,\Delta t}(\pi_{h}\varphi;M)=F[\varphi;m](t_{n},x_{i})+\frac{\sigma^{2}}{2}\frac{\widehat{\gamma}_{i,h}}{\delta_{i}}\partial_{\nu}\varphi(t_{n},x_{0})+O(1).$$

If $\partial_{\nu}\varphi(t_{0},x_{0})>0$, then $\sigma>0$ and (3.4) force this residual to $+\infty$, contradicting the subsolution inequality. So $\min\{F[\varphi;m],\partial_{\nu}\varphi\}\leq 0$, which is the relaxed Neumann condition, and the reversed argument gives $\max\{F[\varphi;m],\partial_{\nu}\varphi\}\geq 0$ at a lower contact of $\underline{u}-\varphi$. Exit windows are similar, with data rows in place of mirror rows. Lemma B.6 gives the terminal inequalities, Proposition B.7 gives comparison off the vertices, and so $\overline{u}=\underline{u}$ on $Q_{\mathrm{c}}$. See Section B.7 and Section B.12 for the details. ∎

Section B.6proves a residual-to-value transfer estimate and, with it, a first-order rate on smooth data at a prescribed density.

## 5 Numerical results

Table 2lists the benchmarks and the part of the method each one tests. In the experiments, $N_{\mathrm{int}}$ is the number of interior nodes and $h$ denotes the nominal spacing $\sqrt{\lvert\Omega\rvert/N_{\mathrm{int}}}$, not the fill distance of Definition 3.1. On reflecting domains the pool radius is about five nominal spacings, below the radius that Theorem 4.4 asks at a reflecting face, so the signs, fan completeness and obliqueness are checked on each computed row. Appendix C gives the software, cloud generation, KDE bandwidths, row radii and seeding common to all runs, the stencil sizes and time steps of each benchmark, a cost comparison with a five-point scheme, and the census of row types and fans.

Table 2: Benchmarks and the stage each one tests.

| Benchmark | Boundary | Stage tested |
|---|---|---|
| Floor plan | reflecting polygon | one HJB solve |
| Linear–quadratic (LQ) | Dirichlet frame | one HJB solve |
| Source-free | reflecting square | coupled, particles |
| Evacuation | polygon, disc, exits | coupled, particles |

### 5.1 Exact solutions on a floor plan

We test Theorem 4.4 on two rooms joined by a door, $\Omega=(0,5)\times(0,3)\setminus([2,3]\times[0,1]\cup[2,3]\times[2,3])$, with all walls reflecting and four re-entrant jambs. Take $H=\frac{1}{2}\lvert p\rvert^{2}-V(t,x)$ and $\sigma=\frac{1}{2}$. The solutions

$$u_{1}=-\sigma^{2}\log\big(\tfrac{3}{2}+e^{-\sigma^{2}\pi^{2}(T-t)}\cos\pi x\cos\pi y\big),\qquad u_{2}=f_{5}(x)f_{3}(y),$$

with $f_{L}(s):=\frac{1}{\pi}\big(\frac{\sin\pi s}{L\pi}-(1+\frac{s}{L})\cos\pi s\big)$, so that $f_{L}^{\prime}(s)=(1+s/L)\sin\pi s$, have $\partial_{\nu}u=0$ on every wall and a nonzero tangential derivative along it. The first solves the equation with $V\equiv 0$ and $T=1$, and the second with $V$ its stationary residual and $T=5$. Their oscillations are $0.40$ and $0.77$. The first is even across every wall, which makes the fold of a mirror row exact, and the second is not.

Each scrambled Sobol cloud runs with $\Delta t=h$ and a pool of radius about $5.3h$ (Figure 3a).

The error on $u_{1}$ falls at a local order that peaks near $1.8$ and is $1.3$ at $N_{\mathrm{int}}=83200$. The error on $u_{2}$ stops falling between $N_{\mathrm{int}}=5200$ and $20800$, and then falls to $0.058$ and $0.045$ at $N_{\mathrm{int}}=46800$ and $83200$. Propagated through the scheme with the policy frozen at the exact solution, the residual of the exact solution reproduces this error to within $10\%$ from $N_{\mathrm{int}}=5200$, and it separates two parts of opposite sign. The fan part is first order, about $3.8h$. The Laplacian part, mostly on mirror rows, falls at about order $2.5$. They cancel near $N_{\mathrm{int}}=5200$, which makes the flat range, and beyond it the error follows the fan part. On $u_{1}$ the fan part is small, about $0.05h$, and the local order falls as the Laplacian part gives way to the first-order time step, about $0.19h$. Cutting $\Delta t$ fourfold on the cloud of $N_{\mathrm{int}}=20800$ halves the error. Between one and eight nodes per cloud take copy rows, all within $0.3$ pool radii of a vertex and none at a jamb.

### 5.2 Rates and cost on a square

The decoupled LQ benchmark solves

$$-\partial_{t}u+\tfrac{1}{2}\lvert\nabla u\rvert^{2}-\tfrac{\sigma^{2}}{2}\Delta u=0,\qquad u(T,x)=G_{s}\lvert x-x_{\mathrm{exit}}\rvert^{2},$$

on $\Omega=(0,20)^{2}$ with $T=4$, $\sigma=0.3$, $G_{s}=\frac{1}{2}$ and $x_{\mathrm{exit}}=(20,20)$. Its viscosity solution is the classical Riccati solution

$$u(t,x)=P(t)\lvert x-x_{\mathrm{exit}}\rvert^{2}+\sigma^{2}\log\big(1+2G_{s}(T-t)\big),\qquad P(t)=\big(1/G_{s}+2(T-t)\big)^{-1},$$

which also gives the Dirichlet data on the frame. Because the Laplacian moments are exact on quadratics, this datum isolates the fan and time errors of the HJB stage.

The fan-upwind scheme converges at near first order on scattered Sobol and jittered clouds (Figure 3b). At matched degrees of freedom (DOF), the ratio of the meshfree error to that of a five-point finite-difference method (FDM) is $1.11$ to $1.20$ in $L^{2}$ and $0.57$ to $0.63$ in $L^{\infty}$, and the stencil construction makes the meshfree solve about twice as expensive in total (Section C.2).

### 5.3 Full coupling on a reflecting square

A manufactured solution would need a source that an empirical measure cannot transport. We therefore construct a smooth source-free exact MFG on the purely reflecting square $\Omega=(0,1)^{2}$, which tests the fully coupled computation, particle stage included. Let $T=1$, $D:=\sigma^{2}/2=1/8$, $\zeta=1/2$, $C=1$, and set

$$\displaystyle\omega \displaystyle=4\pi, \displaystyle A \displaystyle=\frac{D\ln 5}{4},$$

$$\displaystyle\phi(x) \displaystyle=A\big(\cos(\omega x_{1})+\cos(\omega x_{2})\big),$$

$$\displaystyle m^{*}(x) \displaystyle=Z^{-1}e^{-\phi(x)/D}, \displaystyle u^{*}(t,x) \displaystyle=\phi(x)+C(T-t)^{2},$$

where $Z=\int_{\Omega}e^{-\phi/D}\mathop{}\!\mathrm{d}x$. Thus $m^{*}$ has unit mass and contrast $\max m^{*}/\min m^{*}=5$. For the quadratic-control running cost and Hamiltonian

$$\displaystyle\mathcal{L} \displaystyle=\tfrac{1}{2}\lvert\alpha\rvert^{2}+V(t,x)+\zeta m,$$

$$\displaystyle H \displaystyle=\tfrac{1}{2}\lvert p\rvert^{2}-V(t,x)-\zeta m,$$

$$\displaystyle V(t,x) \displaystyle=2C(T-t)-D\Delta\phi(x)+\tfrac{1}{2}\lvert\nabla\phi(x)\rvert^{2}-\zeta m^{*}(x),$$

take $m_{0}=m^{*}$ and $G=\phi$. Then $b^{*}=-\nabla\phi$, the HJB residual vanishes by the definition of $V$, and

$$D\nabla m^{*}-m^{*}b^{*}=0,\qquad\partial_{\nu}\phi=0\quad\hbox{on }\partial\Omega,$$

so $(u^{*},m^{*})$ solves the source-free reflected MFG exactly.

The exact law is stationary, and the coupling stays active away from the fixed point because the effective running potential contains $\zeta(m-m^{*})$.

At fixed $\Delta t=T/125$, $N_{p}=10^{6}$, and $h_{\mathrm{KDE}}=0.016$, refining the cloud from $N_{\mathrm{int}}=400$ to $2500$ reduces the three-seed mean mid-time density $L^{1}$ error from $0.0650$ to $0.0356$ (Figure 3c). Particles driven by the exact drift do not read the cloud and give $0.0318$.

Figure 3: Errors against the exact solutions. (a) Floor plan, seed $42$: largest error over the time levels and over the nodes farther than one pool radius from every vertex, with the fan and Laplacian parts of the error on $u_{2}$. Up to $N_{\mathrm{int}}=20800$, seeds $1$ and $2$ differ from it by at most $21\%$. (b) Decoupled LQ HJB with $\Delta t=h/40$, on five Sobol and jittered refinements, with fitted slopes. The orders combine the $O(h)$ time-step and fan defects. (c) Source-free MFG, mean over seeds $42$, $1$ and $2$, at fixed $\Delta t$, $N_{p}$ and $h_{\mathrm{KDE}}$. The line is particles driven by the exact drift.

### 5.4 A non-convex game

The evacuation game is posed on the domain $\Omega$ obtained from $[0,24]\times[0,12]$ by removing a circular obstacle of radius $r=1.4$ centered at $x_{\text{circle}}=(8,6)$ and a vertical door wall at $x=14$ of thickness $w=1.5$, punctured by a door gap of width $d_{\mathrm{door}}=1.5$ at $y\in[5.25,6.75]$. Two absorbing exits span the window $x\in[18,22]$ on the top and bottom outer walls, and the remaining walls reflect. The initial density is a Gaussian centered at $(1.5,6)$ with width $0.5$, so all mass starts in the left room and must route around the obstacle, pass the door, and commit to one exit. We take $\sigma=0.5$ and $T=40$. In this soft-wall game, wall and obstacle proximity enter the running cost through bounded exponential potentials $V_{\mathrm{wall}}$ and $V_{\mathrm{obs}}$, and congestion enters through $\zeta m$ with $\zeta=0.5$, so that

$$H(x,p,m)=\tfrac{1}{2}\lvert p\rvert^{2}-V_{\mathrm{wall}}(x)-V_{\mathrm{obs}}(x)-\zeta m,$$

with the potentials

$$\displaystyle V_{\mathrm{wall}}(x) \displaystyle=C_{\mathrm{wall}}\big(e^{-d_{\mathrm{obs}}^{+}(x)/\varepsilon_{w}}+e^{-d_{\text{outer}}(x)/\varepsilon_{w}}\big), \displaystyle C_{\mathrm{wall}} \displaystyle=10,\ \varepsilon_{w}=0.2,$$

$$\displaystyle V_{\mathrm{obs}}(x) \displaystyle=\kappa_{\mathrm{obs}}e^{-d_{\text{circle}}^{+}(x)/\lambda_{\mathrm{obs}}}, \displaystyle\kappa_{\mathrm{obs}} \displaystyle=30,\ \lambda_{\mathrm{obs}}=3.0,$$

where $d_{\mathrm{obs}}^{+}=\max(d_{\mathrm{obs}},0)$ is the signed distance to the union of inner obstacles clamped nonnegative outside, $d_{\text{outer}}$ is the distance to the nearest outer-wall non-exit segment (the exit windows on the top and bottom walls are exempt from $V_{\mathrm{wall}}$), and $d_{\text{circle}}^{+}=\max(\lvert x-x_{\text{circle}}\rvert-r,0)$ is the outward distance to the obstacle circle’s boundary. The terminal cost is the geodesic soft-min squared-distance to the nearest exit:

$$g_{T}(x)=G_{\text{scale}}\cdot\operatorname{softmin}_{\tau}\big(d_{\text{geo}}(x,\mathrm{exit}_{\mathrm{top}})^{2},d_{\text{geo}}(x,\mathrm{exit}_{\mathrm{bot}})^{2}\big),\quad G_{\text{scale}}=0.05,\ \tau=4,$$

computed on a $k$-nearest-neighbor (k-NN) graph with wall-crossing edges culled (so $d_{\text{geo}}$ respects obstacle topology). Here $\operatorname{softmin}_{\tau}(s_{1},s_{2}):=-\tau\log(e^{-s_{1}/\tau}+e^{-s_{2}/\tau})$ smooths the medial-axis kink between the two exit basins at $y=6$, and the exit datum is $g_{\mathrm{exit}}\equiv 0$.

Figure 4: Evacuation (seed 42, $N_{\mathrm{int}}=2400$). Particles split around the obstacle and reach both exits. The eighth panel shows the nodes, with the added ones in coral. First-passage curves cover all nine runs.

We apply our construction to this game (Figure 4). Each cloud carries $280$ further nodes around the door, and the exit nodes are spaced $0.1$ apart. Across nine clouds and $16{,}920$ interior rows, $1684$ are mirror rows and $41$ next to the boundary vertices are copy rows, and every implicit operator satisfies the M-matrix sign conditions to solver tolerance (Section C.5). The median of the first-passage time is $8$ to $9$ and its $95$th percentile is $11$ on all nine clouds, where the snapshots are one time unit apart. The top-exit fraction lies between $0.41$ and $0.58$ on the nine clouds, against $0.21$ to $0.93$ without the added nodes.

## 6 Conclusion

We developed a meshfree–particle method for mean field games. It solves the HJB equation on a fixed scattered cloud, carries the Fokker–Planck law by reflected and killed particles, and closes the fictitious-play loop by interpolation and mass-preserving kernel density estimation. Monotonicity is imposed and checked row by row, so the discrete comparison principle holds on a scattered cloud at any cell-Péclet number, while on a mesh a single violating edge voids the angle-condition guarantee for the whole matrix. On polygons, re-entrant corners included, one HJB solve at a prescribed density converges to the viscosity solution off the boundary vertices. Exact solutions on a floor plan and on a square test the rows of the theorem and measure their rates, the source-free game measures the error of the fully coupled computation, and on the evacuation game every implicit operator on nine clouds satisfies the M-matrix sign conditions to solver tolerance.

What remains open is the coupled limit. Theorem 4.4 holds at a prescribed density. The convergence of the damped random recursion of Algorithm 2, and of its density iterates, to a mean field equilibrium is not analyzed. A particle forward stage preserves mass exactly but is not the discrete adjoint of the backward operator, so the route to coupled rates through one stability constant [38] does not apply. The coupled runs use a fixed number of outer iterations, because a tolerance on the fixed-point residual is not meaningful below the sampling noise of one best response. The source-free instance, the only exact coupled benchmark, is stationary, so the particle stage is tested under full coupling only against a stationary law. A mean-field-coupled LQ instance, whose law is Gaussian with an explicit mean, is the natural next test.

Hypothesis (H3) is uniform in $h$ and cannot follow from finitely many clouds. Theorem 4.4 obtains it on polygons for one ray per cell, with $\delta_{i}\geq(1+1/\sin(\pi/8))h$ at all nodes and $\delta_{i}\geq(1+1/\sin(\pi/48))h_{i}$ where the pool ball meets a reflecting face. The computed pools fall below the second bound and take their fans from a search over the pool, not from the cells. On the evacuation domain, Proposition B.7 gives comparison at a prescribed density off the boundary vertices, and Lemma B.5(ii) covers planar reflecting segments and exit windows away from junctions. The circle lies outside it, since the mirror rows there reflect across a tangent line. The terminal data are graph distances from a cloud-dependent source set, and (H1) is not established for them. Rates for nonsmooth solutions on scattered clouds would require Krylov-type estimates.

## Appendix A Discrete constructions

### A.1 Constructibility

###### Definition A.1 (Visible availability and coverage).

A set $S\subset\overline{\Omega}$ is *visibly available from $x_{i}$* if each edge $[x_{i},y]$ with $y\in S$ is visible. Given a family of angular sectors about $x_{i}$, the node has *visible coverage* of that family if each sector contains a closed ball of radius $h_{i}$ that is visibly available from $x_{i}$.

###### Lemma A.2 (Fan from annular cells).

Let $d=2$, let $N_{\mathrm{sec}}\geq 4$ be an integer, let $\theta_{0}:=2\pi/N_{\mathrm{sec}}$, let $0<\omega<\theta_{0}$, and let $0<c_{r}<C_{r}$ satisfy

$$\frac{C_{r}-c_{r}}{2}\geq 1,\qquad\frac{C_{r}+c_{r}}{2}\sin\frac{\omega}{2}\geq 1.$$

The smallest such $C_{r}$ is $1+1/\sin(\omega/2)$, with $c_{r}=C_{r}-2$. For $j=0,\ldots,N_{\mathrm{sec}}-1$, define the annular cell

$$\displaystyle S_{i,j} \displaystyle:=\bigl\{x:c_{r}h_{i}\leq\lvert x-x_{i}\rvert\leq C_{r}h_{i},$$

$$\displaystyle\arg(x-x_{i}) \displaystyle\in[(j+\tfrac{1}{2})\theta_{0}-\omega/2,(j+\tfrac{1}{2})\theta_{0}+\omega/2]\bigr\}.$$

If $x_{i}$ has visible coverage of $\{S_{i,j}\}_{j}$ (Definition A.1), $\delta_{i}\geq C_{r}h_{i}$ and the search radius is at least $C_{r}h_{i}$, one ray selected from each $S_{i,j}$ forms a complete fan for any cap $\theta_{+}\geq\theta_{0}+\omega$, with

$$\theta_{0}-\omega\leq\angle(z_{i,j},z_{i,j+1})\leq\theta_{0}+\omega<\pi.$$

###### Proof.

The point at radius $r_{0}=(C_{r}+c_{r})h_{i}/2$ on the angular bisector of $S_{i,j}$ has distance $(C_{r}-c_{r})h_{i}/2$ from the radial faces and distance $r_{0}\sin(\omega/2)$ from the angular faces. Condition (A.1) therefore places a closed ball of radius $h_{i}$ inside each cell, so the coverage hypothesis is not vacuous. Visible coverage makes each edge from $x_{i}$ to a point in such a ball visible in the sense of Definition 3.2, and the search-radius hypothesis puts the annulus inside the admissible search region. The interior-ball condition $B(x_{i},C_{r}h_{i})\subset\Omega$ gives visible coverage and is the unoccluded special case.

Apply the fill-distance definition at the center of each inscribed ball, which lies in $\Omega$ because $\Omega$ is the interior of $\overline{\Omega}$. A cloud point lies within distance $h_{i}$ and hence remains inside that annular cell. Selecting one such point per cell gives rays with $c_{r}\leq\lvert z_{i,j}\rvert/h_{i}\leq C_{r}$ and adjacent angles in $[\theta_{0}-\omega,\theta_{0}+\omega]\Subset(0,\pi)$, and their cyclic order makes the adjacent cones tile $\mathbb{R}^{2}$. ∎

###### Corollary A.3 (Constructibility from visible coverage).

Let $d=2$, let the refinement family have local support, and let $0<c_{r}<C_{r}$ satisfy (A.1) at $\omega=\pi/4$ and at the $\omega$ of Lemma A.2.

- (i) Let $\delta_{i}\geq C_{r}h_{i}$, and let every sector $\{c_{r}h_{i}\leq\lvert x-x_{i}\rvert\leq C_{r}h_{i},\ \arg(x-x_{i})\in[\varphi,\varphi+\pi/4]\}$, $\varphi\in[0,2\pi)$, contain a closed ball of radius $h_{i}$ visibly available from $x_{i}$. Then (3.2) is feasible at $x_{i}$.

- (ii) If moreover $c_{\delta}\geq C_{r}$ and $\theta_{+}\geq\theta_{0}+\omega$, then, for every $K\Subset\Omega$ and all sufficiently small $h$, every node of $K$ receives a row of type (P) whose fan takes one ray per annular cell of Lemma A.2.

###### Proof.

The two inequalities place a radius-$h_{i}$ ball inside each $\pi/4$ annular sector. The first controls the radial faces, and the second controls the angular faces at the mid-radius. Visible coverage makes the points of each such ball visible from $x_{i}$, so the fill distance at its center places a cloud point in it and every resulting edge is visible (Definition 3.2). Since the sectors are taken at all orientations, no $\pi/4$ cone about $x_{i}$ is empty, which is the hypothesis of Seibold’s cone criterion (the cone of [39, Thm. 9] has a direction depending on the moment data, and the sufficiency is quantified over that direction). It then provides a nonnegative stencil satisfying the constant, linear, and quadratic Laplacian moments.

For the uniform statement, $h_{i}\leq h$ by the definition of $h$, so Definition 3.3 and $c_{\delta}\geq C_{r}$ give $\delta_{i}\geq c_{\delta}h\geq C_{r}h_{i}$. With $h_{K}:=\operatorname{dist}(K,\partial\Omega)/C_{r}$, every $x_{i}\in\mathcal{X}_{h}\cap K$ has $B(x_{i},C_{r}h_{i})\subset\Omega$ once $h<h_{K}$. The coverage and the fan cells are then available at all nodes of $K$, so each receives a row of type (P), with the fan of Lemma A.2. ∎

If $B(x_{i},C_{r}h_{i})\subset\Omega$, nothing is occluded and the coverage hypothesis of (i) holds. The lower bound on the pool radius in Definition 3.3 serves the hypothesis $\delta_{i}\geq C_{r}h_{i}$. Without it, a family meeting only $\delta_{i}\leq C_{\delta}h$ may have $\delta_{i}<C_{r}h_{i}$ at all nodes and no complete fan anywhere. The corollary and Lemma A.2 together give the PDE branch at any node with visible coverage, $\delta_{i}\geq C_{r}h_{i}$ and search radius at least $C_{r}h_{i}$, occluded or not, since (P) takes precedence in Definition 3.6.

### A.2 Mirror constructibility on a planar face

###### Lemma A.4 (Mirror constructibility on a planar face).

Let $d=2$, let the family have local support, let $C_{r}:=1+1/\sin(\pi/8)$ and $c_{r}:=C_{r}-2$, and let the $\omega$ of Lemma A.2 be at least $\pi/4$. Let $c_{\delta}\geq C_{r}$, $\kappa\geq C_{r}/c_{\delta}$ and $\theta_{+}\geq\theta_{0}+\omega$, and let a physical fan take one ray per annular cell of Lemma A.2. Let $x_{i}$ be an interior node such that $B(x_{i},\delta_{i})\cap\partial\Omega$ is empty or is a chord of the ball lying in $\Gamma_{\mathrm{refl}}$ or in $\Gamma_{\mathrm{abs}}$.

- (a) If the intersection is empty, then $x_{i}$ receives a row of type (P).

- (b) If the chord lies in $\Gamma_{\mathrm{abs}}$, then $x_{i}$ receives a row of type (P) or (D).

- (c) Let the chord lie in $\Gamma_{\mathrm{refl}}$, and let $\delta_{i}\geq C^{\prime}h_{i}$, where $C^{\prime}:=1+1/\sin(\pi/48)$. Let the mirror program take its ghosts from $\mathcal{V}_{i}\setminus\{x_{i}\}$ across the nearest face, with $\gamma_{0}\in(0,1]$ in (3.4), and let a reflected fan take one ray per annular cell. Then $x_{i}$ receives a row of type (P) or (R).

###### Proof.

If the intersection is empty, then $B(x_{i},C_{r}h_{i})\subset\Omega$, and the step *Nodes away from the face* below gives (a). Otherwise use tangential–normal coordinates $x=(y,r)$, with the chord on $\{r=0\}$, physical side $\{r>0\}$ and reflection $R(y,r):=(y,-r)$, and write $s_{ii}>0$ for the inward distance of the center. The chord holds the only boundary points of the ball, so its face is the nearest to $x_{i}$, and (D) does not occur when the chord lies in $\Gamma_{\mathrm{refl}}$.

*Coverage by the augmented pool.* The chord divides the ball into two connected sets that do not meet $\partial\Omega$. The one containing $x_{i}$ lies in $\Omega$, and the other lies outside $\overline{\Omega}$ because $\Omega$ lies locally on one side of its boundary. Thus $D_{i}:=B(x_{i},\delta_{i})\cap\Omega=B(x_{i},\delta_{i})\cap\{r>0\}$ is convex, so all its points are visible from $x_{i}$, and Definition 3.1 places a pool node within $h_{i}$ of each point of $\overline{D_{i}}$. For $p=(y,r)$ with $r\leq 0$ we have

$$\lvert R(p)-x_{i}\rvert^{2}=\lvert y-y_{i}\rvert^{2}+(\lvert r\rvert-s_{ii})^{2}\leq\lvert y-y_{i}\rvert^{2}+(\lvert r\rvert+s_{ii})^{2}=\lvert p-x_{i}\rvert^{2}.$$

Hence $R$ maps $B(x_{i},\delta_{i})\cap\{r\leq 0\}$ into $\overline{D_{i}}$. Let $B$ be a closed ball of radius $h_{i}$ with center $c\in B(x_{i},\delta_{i})$. If $c$ lies in $\{r\geq 0\}$, a pool node lies in $B$. Otherwise a pool node lies within $h_{i}$ of $R(c)$, and its ghost lies in $B$. So every such ball contains a pool node or the ghost of a pool node.

*Nodes away from the face.* If $s_{ii}\geq C_{r}h_{i}$, then $B(x_{i},C_{r}h_{i})\subset\Omega$. Since $\delta_{i}\geq c_{\delta}h\geq C_{r}h_{i}$, Corollary A.3(i) and Lemma A.2 give a row of type (P).

*Nodes near the face: a row on selected points.* Let $s_{ii}<C_{r}h_{i}$, so that $s_{ii}<(C_{r}/c_{\delta})\delta_{i}\leq\kappa\delta_{i}$ and the face is within reach. Write $n$ for the $r$-component of a displacement from $x_{i}$, and let $S$ be the set of displacements to pool nodes with $n\geq 0$, other than $x_{i}$, and to ghosts of pool nodes $x_{j}$ with $s_{ij}>s_{ii}$, all of length at most $C^{\prime}h_{i}$. We show that $S$ meets every closed $\pi/4$ sector about the origin.

Reversing the tangential axis if necessary, let the sector run from elevation $-\beta_{2}$ to elevation $\beta_{1}$ above the tangential direction, with $\beta_{1}+\beta_{2}=\pi/4$ and $\beta_{1},\beta_{2}\leq 5\pi/8$, and put $\rho:=1/\sin(\pi/48)$. A closed ball of radius $h_{i}$ with center at distance $\rho h_{i}$ from $x_{i}$ has its center in $B(x_{i},\delta_{i})$ and lies in $\{\lvert z\rvert\leq C^{\prime}h_{i}\}$. If $\beta_{1}\geq\pi/24$, center it on the bisector of the subsector from elevation $\beta_{1}-\pi/24$ to $\beta_{1}$. It lies in that subsector, hence in $\{n\geq 0\}$, and the coverage step gives a pool node in it, which is not $x_{i}$ because the ball misses the origin. If $\beta_{1}<\pi/24$, then $\beta_{2}>5\pi/24$. Center the ball at elevation $-\psi$ with $\psi:=\beta_{2}-\pi/48$, so that it is tangent to the lower face and lies in the sector. Since $9\pi/48<\psi\leq 29\pi/48$, its points satisfy

$$n\leq-\rho h_{i}\sin\psi+h_{i}\leq-\Big(\frac{\sin(3\pi/16)}{\sin(\pi/48)}-1\Big)h_{i}<-2C_{r}h_{i}<-2s_{ii}.$$

The center has $r<-s_{ii}<0$, so the coverage step gives the ghost of a pool node $x_{j}$ in the ball, and that ghost has $r<-s_{ii}$, that is, $s_{ij}>s_{ii}$.

We claim that there are $w_{k}\geq 0$ with $\sum_{k}w_{k}z_{k}=0$ and $\sum_{k}w_{k}z_{k}z_{k}^{T}=2\mathrm{Id}$, the sums running over $z_{k}\in S$. Otherwise, Farkas’ lemma gives $a\in\mathbb{R}^{2}$ and a symmetric matrix $A$ with $\operatorname{tr}A<0$ and $f(z):=a\cdot z+z^{T}Az\geq 0$ on $S$. Rotate so that $A=\operatorname{diag}(\lambda_{1},\lambda_{2})$ with $\lambda_{2}\leq\lambda_{1}$, whence $\lambda_{2}<0$, and choose signs $\epsilon_{\ell}$ with $\epsilon_{\ell}a_{\ell}\leq 0$. On the closed $\pi/4$ sector $\{\epsilon_{1}z_{1}\geq 0,\ \epsilon_{2}z_{2}\geq 0,\ \lvert z_{1}\rvert\leq\lvert z_{2}\rvert\}$ minus the origin we have $z_{2}\neq 0$ and $f(z)\leq\lambda_{1}z_{1}^{2}+\lambda_{2}z_{2}^{2}\leq\max(\lambda_{2},\lambda_{1}+\lambda_{2})z_{2}^{2}<0$. Since $S$ meets this sector, this is a contradiction. The weights $\widetilde{L}_{ik}:=w_{k}$, with the center weight fixed by the constant moment, form a nonnegative row supported on $S$ that is exact on $\mathsf{P}_{2}$.

*Ghost moment.* Write $n_{k}$ for the $r$-component of $x_{k}-x_{i}$ for this row. Exactness on $\mathsf{P}_{2}$ gives

$$\sum_{k\neq i}\widetilde{L}_{ik}n_{k}=0,\qquad\sum_{k\neq i}\widetilde{L}_{ik}n_{k}^{2}=2.$$

These identities and $\lvert n_{k}\rvert\leq C^{\prime}h_{i}$ give

$$\sum_{n_{k}<0}\widetilde{L}_{ik}\lvert n_{k}\rvert=\frac{1}{2}\sum_{k\neq i}\widetilde{L}_{ik}\lvert n_{k}\rvert\geq\frac{1}{2C^{\prime}h_{i}}\sum_{k\neq i}\widetilde{L}_{ik}n_{k}^{2}=\frac{1}{C^{\prime}h_{i}}.$$

A point of $S$ with $n_{k}<0$ is the ghost of some $x_{j}$ with $s_{ij}>s_{ii}$, so $\lvert n_{k}\rvert=s_{ij}+s_{ii}<2s_{ij}$. Therefore

$$\sum_{j\in\mathscr{J}_{i}^{\mathrm{ghost}}}\widetilde{L}^{\mathrm{ghost}}_{ij}s_{ij}\geq\frac{1}{2}\sum_{n_{k}<0}\widetilde{L}_{ik}\lvert n_{k}\rvert\geq\frac{1}{2C^{\prime}h_{i}}.$$

Since $\delta_{i}\geq C^{\prime}h_{i}$, this row has $\widehat{\gamma}_{i,h}\geq 1\geq\gamma_{0}$ in (3.4). The mirror program is therefore feasible, and its minimizer satisfies (3.4) by its constraint.

*Folded fan.* An annular cell contains a closed ball of radius $h_{i}$ by (A.1), which lies in $B(x_{i},\delta_{i})$. By the coverage step it contains a pool node or a ghost, this time possibly the ghost of the center, whose ray folds onto the diagonal and contributes nothing to the row. One point per cell gives a complete fan by Lemma A.2, and folding keeps its coefficients nonnegative.

*Conclusion.* The node now has a row of type (P) or (R), and (P) takes precedence.

*Exit windows.* If the chord lies in $\Gamma_{\mathrm{abs}}$, a node at inward distance at least $C_{r}h_{i}$ receives a row of type (P) as above, and a nearer node has the exit within reach, so it receives a row of type (P) or (D). ∎

### A.3 Howard policy iteration

For each nodal vector $W$, the discrete Hamiltonian of the quadratic instance retains the running cost in Bellman form:

$$\displaystyle H_{i,h}[W;m_{i}] \displaystyle=\sup_{\alpha\in\mathbb{R}^{2}}\left\{-(A^{\alpha}_{\mathrm{fan}}W)_{i}-\mathcal{L}(x_{i},m_{i},\alpha)\right\}$$

$$\displaystyle=-\min_{\alpha\in\mathbb{R}^{2}}\left\{(A^{\alpha}_{\mathrm{fan}}W)_{i}+\mathcal{L}(x_{i},m_{i},\alpha)\right\}.$$

At each backward step, Howard iteration alternates exact policy improvement in (A.3) with a policy-evaluation linear solve. These steps are

$$\alpha^{(s+1)}_{i}\in\argmin_{\alpha\in\mathbb{R}^{2}}\left\{(A^{\alpha}_{\mathrm{fan}}U^{(s),n-1})_{i}+\mathcal{L}\left(x_{i},M_{i}^{(k),n},\alpha\right)\right\},\qquad i=1,\ldots,N_{\mathrm{col}},$$

and

$$\big(A^{\alpha^{(s+1)}}U^{(s+1),n-1}\big)_{i}=\frac{U_{i}^{(k+1),n}}{\Delta t}+\mathcal{L}\left(x_{i},M_{i}^{(k),n},\alpha_{i}^{(s+1)}\right)$$

on the dynamic rows, with $A^{\alpha}$ the matrix (3.10).

Exact-policy Howard iteration is well defined and monotone, and converges to the discrete fixed point, when the control set is compact and the policy-evaluation matrices are inverse-positive, continuous in the policy and row-separable [8, Thm. 2.1]. That theorem is stated in minimization form and applies here through $U\mapsto-U$. The iterates are discrete supersolutions, so they decrease and stay above the constant barrier of Proposition 4.3. At fixed $h$ their discrete gradients are therefore bounded. When $\mathcal{A}$ is not compact, Lemma 3.5 gives $\lvert(A^{\alpha}_{\mathrm{fan}}W)_{i}\rvert\leq C_{\theta}\lvert b(x_{i},m_{i},\alpha)\rvert\max_{j}\lvert W_{j}-W_{i}\rvert/\min_{j}\lvert z_{ij}\rvert$, which grows at most linearly in $\lvert b\rvert$, while $\mathcal{L}/(1+\lvert b\rvert)\to\infty$ as $\lvert\alpha\rvert\to\infty$. Along the iterates the maximizing controls therefore lie in one compact set, and the theorem applies with $\mathcal{A}$ replaced by it. Theorem 3.7(ii) gives inverse positivity on rows of types (P) and (R). Row $i$ of $A^{\alpha}$ depends on $\alpha_{i}$ alone because it contains the fan coefficients $\lambda_{ij}^{\alpha_{i}}$ and the policy-independent Laplacian row. On a complete fan these coefficients depend continuously on the drift, which is continuous in the control by (H2), so $A^{\alpha}$ is continuous in the policy. Hence the discrete system (3.9) has a solution at each $h$ and $\Delta t$, unique by Theorem 4.2.

For a retained sector $(j,j+1)$, write $C_{i,j}:=\operatorname{cone}(z_{i,j},z_{i,j+1})$, and collect the two rays in $Z_{i,j}:=[\,z_{i,j}\ \ z_{i,j+1}\,]$ and the two nodal differences in $\Delta U_{i,j}:=(U_{j}-U_{i},\,U_{j+1}-U_{i})^{\top}$. The *sector gradient*

$$g_{i,j}:=Z_{i,j}^{-\top}\Delta U_{i,j}$$

is the unique vector with $(A^{\alpha}_{\mathrm{fan}}U)_{i}=\alpha\cdot g_{i,j}$ for all $\alpha\in C_{i,j}$, where $\alpha=Z_{i,j}\lambda$ and $\lambda\geq 0$.

For the quadratic instance, the sector objective is linear in $\alpha$ through $(A^{\alpha}_{\mathrm{fan}}U)_{i}=\alpha\cdot g_{i,j}$, so we have

$$\alpha_{i,j}^{*}=\operatorname{proj}_{C_{i,j}}\left(-\frac{g_{i,j}}{c}\right),$$

and finite comparison over the retained sectors amounts to the exact fan policy in (A.4).

### A.4 KDE operator

The domain kernel of (3.12) is built by the method of images. With $K$ the standard Gaussian, $h_{\mathrm{KDE}}$ a single absolute length, and $\mathscr{G}$ the group generated by the reflections in the planes of $\Gamma_{\mathrm{refl}}$,

$$K^{\Omega}_{h_{\mathrm{KDE}}}(x,y)=\sum_{g\in\mathscr{G}}K_{h_{\mathrm{KDE}}}\big(x-g(y)\big),\qquad K_{h_{\mathrm{KDE}}}(x):=h_{\mathrm{KDE}}^{-d}K(x/h_{\mathrm{KDE}}).$$

The normalization in (3.12) holds exactly whenever the images of $\Omega$ under $\mathscr{G}$ tile $\mathbb{R}^{d}$. On the rectangle $\Omega=\prod_{k=1}^{d}(0,L_{k})$ the sum is a product of one-dimensional Neumann heat kernels at time $h_{\mathrm{KDE}}^{2}/2$, each with the cosine series of [11]. The *spectral realization* evaluates that series by a discrete cosine transform of the binned empirical measure and truncates no image, so it computes (3.12) itself. The *ghost-image reconstruction* serves geometries with no closed form. It keeps only the reflections in faces within a fixed multiple of $h_{\mathrm{KDE}}$, takes no images across interior obstacles, and truncates the Gaussian at radius $4h_{\mathrm{KDE}}$. Its kernel $\widetilde{K}$ therefore loses a source-dependent fraction of each deposit, largest near a wall, and the reconstruction is rescaled to the input mass,

$$\mathcal{K}^{\mathrm{gh}}_{h_{\mathrm{KDE}}}[\mu]:=\frac{\mu(\overline{\Omega})}{\int_{\overline{\Omega}}\widetilde{\mathcal{K}}[\mu]}\,\widetilde{\mathcal{K}}[\mu],\qquad\widetilde{\mathcal{K}}[\mu](x):=\int_{\overline{\Omega}}\widetilde{K}(x,y)\mathop{}\!\mathrm{d}\mu(y),$$

with $\mathcal{K}^{\mathrm{gh}}_{h_{\mathrm{KDE}}}[0]:=0$. The quotient makes $\mathcal{K}^{\mathrm{gh}}_{h_{\mathrm{KDE}}}$ positively homogeneous but not additive, hence nonlinear, and it spreads the restored mass over the whole domain. Both realizations preserve the input mass, so neither restores mass killed at an exit. Consistency of kernel density estimation is classical [40], and the boundary bias of reflected kernels is analyzed in [11].

## Appendix B Proofs for the HJB analysis

### B.1 Proof of Lemma 3.5 (simplicial-fan representation)

Fix $v\in\mathbb{R}^{2}\setminus\{0\}$. Because the rays form a complete cyclic fan with all adjacent angles in $(0,\pi)$, $v$ belongs to one adjacent two-ray cone. For that pair the system $[\,z_{i,j}\ z_{i,j+1}\,]\lambda=v$ has $\lambda\geq 0$. Write $a_{k}:=\lambda_{k}\lvert z_{k}\rvert$ for the two rays, at angle $\theta\leq\theta_{+}$. Since $a_{1}a_{2}\leq(a_{1}+a_{2})^{2}/4$,

$$\lvert v\rvert^{2}=(a_{1}+a_{2})^{2}-2a_{1}a_{2}(1-\cos\theta)\geq(a_{1}+a_{2})^{2}\cos^{2}(\theta/2),$$

so $a_{1}+a_{2}\leq\lvert v\rvert/\cos(\theta/2)\leq C_{\theta}\lvert v\rvert$, with equality when $a_{1}=a_{2}$ and $\theta=\theta_{+}$.

### B.2 Proof of Theorem 3.7 (algebraic monotonicity)

*Base and enlarged positive rows.* Feasibility of (3.2) gives $L_{ij}\geq 0$ $(j\neq i)$ from its constraint, and $q\equiv 1$ in its exactness condition gives $\sum_{j}L_{ij}=0$. The enlarged construction solves the same program on a larger visibility-safe stencil (Definition 3.2), with identical sign structure and zero row sum.

*Mirror-ghost rows.* The augmented program returns $\widetilde{L}_{ik}\geq 0$ $(k\neq i)$ and $\sum_{k}\widetilde{L}_{ik}=0$. Folding adds each ghost weight to the weight of its physical source. For an off-center source this sums nonnegative weights, and a ghost of the center folds onto the diagonal. Each augmented weight is collected exactly once, whatever the number of faces, so the folded row keeps the sign structure and the zero row sum. The same collection of terms folds each guarded ghost ray onto its physical source in the fan.

*Assembly and (ii).* Every assembled non-Dirichlet Laplacian row is thus Metzler with zero row sum. The simplicial fan adds off-diagonals $\lambda_{ij}\geq 0$ acting through the differences $u_{j}-u_{i}$, hence zero advective row sums, proving (i) for $\Delta_{h}+A_{\mathrm{fan}}^{\alpha}$. On these dynamic rows $A^{\alpha}$ of (3.10) has off-diagonals $-\frac{\sigma^{2}}{2}L_{ij}-\lambda_{ij}\leq 0$ and row sums $1/\Delta t$, so each such row is strictly diagonally dominant. Absorbing-Dirichlet rows are identity rows. Copy rows (3.8) are only weakly diagonally dominant, so we eliminate the copied unknowns. Ordering the non-copy rows first,

$$A^{\alpha}=\begin{pmatrix}A_{11}&A_{12}\\ -C&\mathrm{Id}\end{pmatrix},\qquad(A^{\alpha})^{-1}=\begin{pmatrix}\widehat{A}^{-1}&-\widehat{A}^{-1}A_{12}\\ C\widehat{A}^{-1}&\mathrm{Id}-C\widehat{A}^{-1}A_{12}\end{pmatrix}.$$

Here $A_{11}$ and $A_{12}\leq 0$ hold the entries of the dynamic and data rows on non-copied and copied nodes, and $C\geq 0$ has one unit entry per copy row. Thus $\widehat{A}=A_{11}+A_{12}C$ has nonpositive off-diagonals. Each row of $C$ sums to one, so each row of $\widehat{A}$ has the row sum of the corresponding row of $A^{\alpha}$, namely $1/\Delta t$ on dynamic rows and $1$ on data rows. Hence $\widehat{A}$ is strictly diagonally dominant, and so a nonsingular M-matrix with $\widehat{A}^{-1}\geq 0$ [6, Chap. 6, Thm. 2.3]. Block multiplication verifies the displayed inverse, which is nonnegative because $A_{12}\leq 0$ and $C\geq 0$. As $A^{\alpha}$ is a $Z$-matrix with a nonnegative inverse, it is a nonsingular M-matrix [6, Chap. 6] for all $\Delta t>0$ and all fixed admissible policies.

### B.3 Proof of Theorem 4.2 (Péclet-free discrete comparison principle)

For a fixed rowwise policy $\alpha$, let $A^{\alpha}$ be the matrix (3.10). The hypotheses are precisely the algebraic inputs of the block argument in Theorem 3.7(ii), so $(A^{\alpha})^{-1}\geq 0$.

Set $E^{n}:=\underline{U}^{n}-\overline{U}^{n}$. The terminal data and copy inequalities give $E^{N_{t}}\leq 0$. Suppose $E^{n}\leq 0$, fix $\varepsilon\geq 0$, and at each dynamic row choose an $\varepsilon$-maximizer $\bar{\alpha}_{i}$ of the supremum for $\overline{U}^{n-1}$, with $\varepsilon=0$ when it is attained. Evaluating the subsolution Hamiltonian at the same policy and subtracting the supersolution inequality, we obtain

$$(A^{\bar{\alpha}}E^{n-1})_{i}\leq\frac{E_{i}^{n}}{\Delta t}+\varepsilon\leq\varepsilon.$$

On data rows $E_{i}^{n-1}\leq 0$, while on copied nodes $E_{i}^{n-1}-E_{\iota(i)}^{n-1}\leq 0$. The constant vector $\Delta t\,\mathbf{1}$ has $A^{\bar{\alpha}}(\Delta t\,\mathbf{1})$ equal to $1$ on dynamic rows, $\Delta t$ on data rows and $0$ on copy rows, so $A^{\bar{\alpha}}(E^{n-1}-\varepsilon\Delta t\,\mathbf{1})\leq 0$, and inverse positivity gives $E^{n-1}\leq\varepsilon\Delta t$ whatever the policy. Letting $\varepsilon\downarrow 0$ gives $E^{n-1}\leq 0$, and backward induction proves the claim.

### B.4 Consistency of the discrete Hamiltonian and Bellman residual

###### Proposition B.1 (Consistency of the discrete Hamiltonian and Bellman residual).

Let $x_{i}$ carry a row of type (P), and let $R_{i}$ be the largest distance from $x_{i}$ to a point of its stencil. Then for $\varphi\in C^{3}$,

$$\lvert\Delta_{h}\varphi(x_{i})-\Delta\varphi(x_{i})\rvert\leq C\lVert\varphi\rVert_{C^{3}}R_{i}.$$

If $b(x_{i},m_{i},\alpha)$ is represented by a retained fan sector, then for $\varphi\in C^{2}$,

$$\left\lvert(A_{\mathrm{fan}}^{\alpha}\pi_{h}\varphi)_{i}-b(x_{i},m_{i},\alpha)\cdot\nabla\varphi(x_{i})\right\rvert\leq CC_{\theta}\lVert\varphi\rVert_{C^{2}}\lvert b(x_{i},m_{i},\alpha)\rvert R_{i}.$$

Let $m_{i}$ be fixed, and suppose the discrete and continuum suprema below are attained in a common compact $K\subset\mathcal{A}$. Then

$$\left\lvert H_{i,h}[\pi_{h}\varphi;m_{i}]-H(x_{i},\nabla\varphi(x_{i}),m_{i})\right\rvert\leq CC_{\theta}\lVert\varphi\rVert_{C^{2}}R_{i}\sup_{\alpha\in K}\lvert b(x_{i},m_{i},\alpha)\rvert.$$

Consequently, along a family with local support, if the preceding compact-control and drift bounds hold uniformly along the density histories $M$ of the family, then for test functions twice differentiable in time and three times in space,

$$\lvert F_{h,\Delta t}^{n,i}(\pi_{h}\varphi;M)-F[\varphi;M_{i}^{n}](t_{n-1},x_{i})\rvert\leq C_{\varphi}(h+\Delta t)$$

holds uniformly over rows of type (P).

###### Proof.

Taylor expansion through degree two cancels under the exact Laplacian moments. Since the weights are nonnegative, the trace $\sum_{j\neq i}L_{ij}\lvert x_{j}-x_{i}\rvert^{2}=4$ of the quadratic moments gives

$$\sum_{j\neq i}L_{ij}\lvert x_{j}-x_{i}\rvert^{3}\leq 4R_{i}$$

for the cubic remainder. For the fan block, affine exactness cancels the constant and linear terms, while Lemma 3.5 gives

$$\sum_{j}\lambda_{ij}^{\alpha}\lvert z_{ij}\rvert^{2}\leq R_{i}\sum_{j}\lambda_{ij}^{\alpha}\lvert z_{ij}\rvert\leq C_{\theta}\lvert b(x_{i},m_{i},\alpha)\rvert R_{i}.$$

The Hamiltonian estimate follows from

$$\left\lvert\sup_{\alpha\in K}f_{\alpha}-\sup_{\alpha\in K}g_{\alpha}\right\rvert\leq\sup_{\alpha\in K}\lvert f_{\alpha}-g_{\alpha}\rvert.$$

Implicit Euler contributes $O(\Delta t)$, the uniform compactness and drift bounds make the estimates uniform along $M$ under the Bellman supremum, and $R_{i}\leq\delta_{i}\leq C_{\delta}h$. ∎

### B.5 Consistency of mirror rows

Near a planar reflecting segment, choose tangential–normal coordinates with segment $\{r=0\}$, physical side $\{r\geq 0\}$, and $\nu=-e_{r}$, so that $x_{j}=(y_{j},s_{ij})$ and $x_{j}^{\mathrm{ghost}}=(y_{j},-s_{ij})$ in the notation of (3.4). For the homogeneous fold $u(x_{j}^{\mathrm{ghost}})=u(x_{j})$, recall the folded weights $L_{ij}=\widetilde{L}_{ij}+\widetilde{L}^{\mathrm{ghost}}_{ij}$ of Section 3.2, for each index $j$, the center included, and define the reflected physical-row operator by $(\Delta_{h}^{R}v)_{i}:=\sum_{j}L_{ij}v(x_{j})$. The folded row acting on physical data equals the augmented row acting on the even extension.

We use one planar face and a one-sided physical pool. Without the obliqueness lower bound, positivity and $\mathsf{P}_{2}$ moments do not control the ghost-normal moment for a center lying $O(\delta_{i})$ inside the boundary layer. On a finite cloud, minimizing over the feasible polytope without that bound can return $\widehat{\gamma}_{i,h}=0$. Because the added condition is linear in the weights, the mirror program remains a QP.

###### Proposition B.2 (Arbitrary-test expansion of a planar mirror row).

Let $x_{i}$ carry a mirror row based on the plane of $\Gamma_{0}$, at distance at most $\kappa\delta_{i}$ from it, and let $x_{0}$ be its normal projection onto $\Gamma_{0}$. For all spatial $C^{3}$ test functions,

$$(\Delta_{h}^{R}\varphi)_{i}=\Delta\varphi(x_{i})-\frac{\widehat{\gamma}_{i,h}}{\delta_{i}}\partial_{\nu}\varphi(x_{0})+O(1)$$

holds uniformly along the refinement family. If the active controls lie in an $h$-independent compact set, then for $\varphi$ smooth in time and space the complete mirror-row Bellman residual satisfies

$$F_{h,\Delta t}(\pi_{h}\varphi;M)(t_{n},x_{i})=F[\varphi;m](t_{n},x_{i})+\frac{\sigma^{2}}{2}\frac{\widehat{\gamma}_{i,h}}{\delta_{i}}\partial_{\nu}\varphi(t_{n},x_{0})+O(1).$$

###### Proof.

Choose a $C^{3}$ extension $\overline{\varphi}$ across the plane that equals $\varphi$ on the physical side. Every point of the augmented row lies within $(1+2\kappa)\delta_{i}$ of $x_{i}$. Augmented $\mathsf{P}_{2}$ exactness, nonnegativity and the trace $\sum_{k\neq i}\widetilde{L}_{ik}\lvert x_{k}-x_{i}\rvert^{2}=4$ give

$$\sum_{k}\widetilde{L}_{ik}\overline{\varphi}(x_{k})=\Delta\varphi(x_{i})+O(\delta_{i}).$$

Folding evaluates $\varphi$ at $x_{j}$ where the augmented row evaluates $\overline{\varphi}$ at $x_{j}^{\mathrm{ghost}}$, so $(\Delta_{h}^{R}\varphi)_{i}$ differs from this sum by $\sum_{j\in\mathscr{J}_{i}^{\mathrm{ghost}}}\widetilde{L}^{\mathrm{ghost}}_{ij}\bigl(\varphi(x_{j})-\overline{\varphi}(x_{j}^{\mathrm{ghost}})\bigr)$. With $\nu=-e_{r}$, each difference is

$$\displaystyle\varphi(y_{j},s_{ij})-\overline{\varphi}(y_{j},-s_{ij}) \displaystyle=2s_{ij}\,\partial_{r}\varphi(0,0)+O(s_{ij}\lvert y_{j}\rvert+s_{ij}^{3})$$

$$\displaystyle=-2s_{ij}\partial_{\nu}\varphi(x_{0})+O(s_{ij}\lvert y_{j}\rvert+s_{ij}^{3}).$$

The ghost of $x_{j}$ has displacement $(y_{j},-s_{ij}-s_{ii})$ from $x_{i}$, so $s_{ij}\lvert y_{j}\rvert+s_{ij}^{3}$ is at most a constant times the squared length of this displacement, and the trace bounds the remainder by $O(1)$. Summing the leading term gives exactly $-(\widehat{\gamma}_{i,h}/\delta_{i})\partial_{\nu}\varphi(x_{0})$, which completes the proof of (B.1).

For a fixed bounded drift, compare the folded fan with the same positive ray representation applied to $\overline{\varphi}$. Each ghost fold contributes at most $Cs_{ij}\lambda_{ij}^{\alpha}\lVert\varphi\rVert_{C^{1}}$, and $s_{ij}\leq\lvert z_{ij}\rvert$ with Lemma 3.5 makes the total $O(\lvert b\rvert)$. These estimates are uniform over the compact active-control set and pass through the Bellman supremum. The implicit time difference contributes $O(\Delta t)$. Finally, the residual contains $-(\sigma^{2}/2)\Delta_{h}^{R}$, so the sign in (B.2) follows from (B.1). ∎

### B.6 Residual-to-value transfer and the smooth data rate

For the pointwise-trace estimate below, write $\mathsf{Lip}_{k}(\overline{\Omega})$ for the spatial Lipschitz class with constant $k$ independent of time.

For a continuous solution $u$, let $\pi_{h}u$ be its pointwise nodal sample and let $\pi_{h}^{\mathrm{cl}}u$ agree with it on dynamic and absorbing-Dirichlet nodes while using the copy rule (3.8) at copied nodes. Define

$$\epsilon_{\mathrm{res}}:=\max_{(n,i)\in\mathscr{I}_{h}^{\mathrm{dyn}}}\left\lvert F_{h,\Delta t}^{n,i}(\pi_{h}^{\mathrm{cl}}u;M)\right\rvert,\qquad\epsilon_{\mathrm{data}}:=\max_{(n,i)\in\mathscr{I}_{h}^{\mathrm{data}}}\left\lvert(\pi_{h}^{\mathrm{cl}}u)_{i}^{n}-g_{h,i}^{n}\right\rvert.$$

###### Corollary B.3 (Residual-to-value comparison estimate).

Under the hypotheses of Theorem 4.2, let $U$ solve the discrete fan–Bellman problem and let $u\in C([0,T]\times\overline{\Omega})$ be the viscosity solution of the limiting HJB problem for the prescribed density flow. Then

$$\left\lVert U-\pi_{h}^{\mathrm{cl}}u\right\rVert_{\ell^{\infty}}\leq\epsilon_{\mathrm{data}}+T\epsilon_{\mathrm{res}}.$$

If, in addition, every copied node lies within $C_{\mathrm{cl}}h$ of its source node and $u(t,\cdot)\in\mathsf{Lip}_{k}(\overline{\Omega})$ for all $t\in[0,T]$, then

$$\left\lVert U-\pi_{h}u\right\rVert_{\ell^{\infty}}\leq\epsilon_{\mathrm{data}}+T\epsilon_{\mathrm{res}}+C_{\mathrm{cl}}kh.$$

###### Proof.

Add and subtract $\epsilon_{\mathrm{data}}+\epsilon_{\mathrm{res}}(T-t_{n})$ from $\pi_{h}^{\mathrm{cl}}u$. The spatial generators annihilate constants, while the backward time difference shifts the residual by $\pm\epsilon_{\mathrm{res}}$. The resulting grid functions are respectively a discrete supersolution and subsolution, satisfy (3.8) with equality because the added constants are spatially uniform, and bracket the terminal and absorbing-Dirichlet data. Theorem 4.2 gives

$$\lVert U-\pi_{h}^{\mathrm{cl}}u\rVert_{\ell^{\infty}}\leq\epsilon_{\mathrm{data}}+T\epsilon_{\mathrm{res}}.$$

The definition of $\mathsf{Lip}_{k}(\overline{\Omega})$ gives $\lVert\pi_{h}^{\mathrm{cl}}u-\pi_{h}u\rVert_{\ell^{\infty}}\leq C_{\mathrm{cl}}kh$, and the second estimate follows by the triangle inequality. ∎

###### Remark B.4 (First-order convergence on smooth data).

Assume (H2), let the density be prescribed and sampled nodally, with the Hamiltonian Lipschitz in time along it, let $u$ be twice continuously differentiable in time and three times in space on $[0,T]\times\overline{\Omega}$, let every dynamic row be of type (P) with a complete physical fan on a family with local support, let $\epsilon_{\mathrm{data}}\leq C_{0}(h+\Delta t)$, and let copied nodes lie within $C_{\mathrm{cl}}h$ of their sources and be read by no dynamic row. Then Proposition B.1 bounds the residual of $\pi_{h}u$ by $C(h+\Delta t)$, this is also the residual of $\pi_{h}^{\mathrm{cl}}u$, and Corollary B.3 gives $\lVert U-\pi_{h}u\rVert_{\ell^{\infty}}\leq C(h+\Delta t)$. The LQ benchmark takes exact boundary data and all its dynamic rows are of type (P), so on every cloud where the rows exist this holds with a constant that depends on the cloud only through the aperture cap and the ratio of the largest stencil radius to $h$.

### B.7 Half-relaxed limits

We write (C) for comparison off the vertices: bounded upper semicontinuous subsolutions and bounded lower semicontinuous supersolutions of the terminal–boundary-value problem, with the terminal condition taken pointwise on $\overline{\Omega}\setminus(\Gamma_{\mathrm{c}}\cup\overline{\Gamma_{\mathrm{abs}}})$ and the lateral conditions in the relaxed viscosity sense on $\partial\Omega\setminus\Gamma_{\mathrm{c}}$ for $t<T$, are ordered on $Q_{\mathrm{c}}$.

###### Lemma B.5 (Half-relaxed limits at a prescribed density).

Let $d=2$, let the family have local support, and let $m\in C([0,T]\times\overline{\Omega})$ be prescribed. Set $M_{i}^{n}:=m(t_{n},x_{i})$, and assume (H1)–(H3). Let $\overline{u}$ and $\underline{u}$ be the upper and lower half-relaxed limits of the discrete solutions, which exist by Section A.3.

- (i) On every $K\Subset\Omega$, $F_{h,\Delta t}(\pi_{h}\varphi;M)\to F[\varphi;m]$ for all smooth test functions, and $\overline{u}$ and $\underline{u}$ are respectively viscosity subsolutions and supersolutions in $[0,T)\times\Omega$.

- (ii) Let $\Gamma_{0}\Subset\Gamma_{\mathrm{refl}}$ be a relatively open planar segment at positive distance from $\Gamma_{\mathrm{abs}}$ and from all corners and boundary junctions, with outward unit normal $\nu$. Then, on $[0,T)\times\Gamma_{0}$, we have $\min\{F[\varphi;m],\partial_{\nu}\varphi\}\leq 0$ at a local maximum of $\overline{u}-\varphi$ and $\max\{F[\varphi;m],\partial_{\nu}\varphi\}\geq 0$ at a local minimum of $\underline{u}-\varphi$. Let $\Gamma_{1}\Subset\Gamma_{\mathrm{abs}}$ be relatively open and at positive distance from $\Gamma_{\mathrm{c}}$. Then, on $[0,T)\times\Gamma_{1}$, we have $\min\{F[\varphi;m],\overline{u}-g_{\mathrm{exit}}\}\leq 0$ at such a maximum and $\max\{F[\varphi;m],\underline{u}-g_{\mathrm{exit}}\}\geq 0$ at such a minimum.

- (iii) Assume (C). If $\overline{u}$ and $\underline{u}$ also satisfy the relaxed boundary inequalities at all points of $\partial\Omega\setminus\Gamma_{\mathrm{c}}$ not covered by (ii), and the terminal inequalities $\overline{u}(T,\cdot)\leq g_{T}\leq\underline{u}(T,\cdot)$ on $\overline{\Omega}\setminus(\Gamma_{\mathrm{c}}\cup\overline{\Gamma_{\mathrm{abs}}})$, then $\overline{u}=\underline{u}$ on $Q_{\mathrm{c}}$, where it coincides with the unique viscosity solution $u$ of the terminal–boundary-value problem, and $u_{h,\Delta t}\to u$ locally uniformly on $[0,T)\times(\overline{\Omega}\setminus\Gamma_{\mathrm{c}})$.

### B.8 Proof of Lemma B.5(ii) (planar reflecting segments and exit windows)

Let $\overline{u}=\limsup{}^{*}u_{h,\Delta t}$, and suppose that $\overline{u}-\varphi$ has a strict local maximum at $(t_{0},x_{0})\in[0,T)\times\Gamma_{0}$. Since $t_{0}<T$ the index $n_{h}+1$ exists, and (3.7) reads the spatial level $n_{h}$ there, so the contact and the residual sit on the same spatial level. Data rows near $(t_{0},x_{0})$ are excluded by $t_{0}<T$ and by the reach of absorbing-Dirichlet rows in Definition 3.6. Every copied value is attained at a dynamic row within $C_{\mathrm{cl}}h$, so the half-relaxed limit taken over all nodes coincides with the one taken over $\mathscr{I}_{h}^{\mathrm{dyn}}$. Choose therefore a maximizing sequence $(t_{n_{h}},x_{i_{h}})\to(t_{0},x_{0})$ for $u_{h,\Delta t}-\pi_{h}\varphi$ *over dynamic rows*. Copied nodes lie next to $\Gamma_{\mathrm{c}}$ and are out of reach, so, with the exclusion of data rows above, the entire stencil of the row at $x_{i_{h}}$ consists of dynamic rows for small $h$ and $\Delta t$. On it $u_{h,\Delta t}\leq\pi_{h}\varphi+c$ holds, with equality at the center, so no almost-maximality defect is incurred. Monotonicity, spatial constant invariance, and the discrete subsolution equation yield

$$F_{h,\Delta t}(\pi_{h}\varphi;M)(t_{n_{h}},x_{i_{h}})\leq o(1).$$

Extract a subsequence of one row type. For type (P), Proposition B.1 applies. Its estimates use the exact nonnegative row, the fan and the support radius, and none of these asks the stencil ball to lie in $\Omega$. With the prescribed density continuous up to $\Gamma_{0}$, we obtain $F[\varphi;m](t_{0},x_{0})\leq 0$. For type (R), the rest of $\partial\Omega$ lies at positive distance from $x_{0}$ and $\kappa\delta_{i_{h}}\to 0$, so these rows reflect across the plane of $\Gamma_{0}$. Suppose instead that $\partial_{\nu}\varphi(t_{0},x_{0})>0$. Smoothness gives $\partial_{\nu}\varphi(t_{n_{h}},x_{0,h})\geq\eta>0$ at the normal projections $x_{0,h}$ for all sufficiently small $h$. By Proposition B.2, non-degenerate diffusion and (3.4),

$$F_{h,\Delta t}(\pi_{h}\varphi;M)(t_{n_{h}},x_{i_{h}})\geq\frac{\sigma^{2}}{2}\frac{\gamma_{0}\eta}{\delta_{i_{h}}}-C\longrightarrow+\infty,$$

contradicting (B.3). Hence a mirror subsequence forces $\partial_{\nu}\varphi(t_{0},x_{0})\leq 0$. The two possible subsequences give

$$\min\{F[\varphi;m],\partial_{\nu}\varphi\}(t_{0},x_{0})\leq 0.$$

A general local maximum, interior or on $\Gamma_{0}$, reduces to the strict case by the standard perturbation $\varphi+\varepsilon(\lvert x-x_{0}\rvert^{2}+(t-t_{0})^{2})$, which is even about the plane containing $\Gamma_{0}$ and so, unlike an odd tilt, adds nothing singular to (B.2).

For the lower half-relaxed limit, take a strict local minimum of $\underline{u}-\varphi$. The discrete supersolution equation reverses (B.3). A type (P) subsequence gives $F[\varphi;m](t_{0},x_{0})\geq 0$ by the same application of Proposition B.1, the stencil consisting of dynamic rows as above. On a type (R) subsequence, suppose $\partial_{\nu}\varphi(t_{0},x_{0})<0$. Smoothness gives $\partial_{\nu}\varphi(t_{n_{h}},x_{0,h})\leq-\eta<0$ at the normal projections for small $h$, which would make the singular term in (B.2) tend to $-\infty$, contradicting the supersolution inequality. Thus $\partial_{\nu}\varphi(t_{0},x_{0})\geq 0$ on that branch, and

$$\max\{F[\varphi;m],\partial_{\nu}\varphi\}(t_{0},x_{0})\geq 0.$$

*Exit windows.* Let $\overline{u}-\varphi$ have a strict local maximum at $(t_{0},x_{0})\in[0,T)\times\Gamma_{1}$, and take maxima $(t_{n_{h}},x_{i_{h}})\to(t_{0},x_{0})$ of $u_{h,\Delta t}-\pi_{h}\varphi$ over all nodes near $(t_{0},x_{0})$, with $u_{h,\Delta t}(t_{n_{h}},x_{i_{h}})\to\overline{u}(t_{0},x_{0})$. If they lie on data rows along a subsequence, (H1) gives $\overline{u}(t_{0},x_{0})=g_{\mathrm{exit}}(t_{0},x_{0})$. Otherwise they lie on dynamic rows. For small $h$ the only face within reach of these nodes is the exit, so Definition 3.6 and (H3) make these rows type (P). Their stencils lie among the nodes over which the maximum was taken, so monotonicity, spatial constant invariance and the discrete subsolution equation give $F_{h,\Delta t}(\pi_{h}\varphi;M)(t_{n_{h}},x_{i_{h}})\leq o(1)$, and Proposition B.1 gives $F[\varphi;m](t_{0},x_{0})\leq 0$. This is the upper inequality on $\Gamma_{1}$. The perturbation above reduces a general local maximum to a strict one, and the same argument with the inequalities reversed gives the lower one.

### B.9 Attainment of the terminal data

Parabolic comparison theorems with Neumann-type conditions assume the terminal inequality on $\overline{\Omega}$ [5, Thm. II.1]. Some monotone treatments instead encode terminal data in the generalized boundary equation [12, 30]. We prove the terminal inequality in $\Omega$ and on planar reflecting segments, which supplies the terminal hypothesis of Lemma B.5(iii) there.

###### Lemma B.6 (Attainment of the terminal data).

Let $m$, $M$, $\overline{u}$ and $\underline{u}$ be as in Lemma B.5, and assume (H1)–(H3). Then

$$\overline{u}(T,x)\leq g_{T}(x)\leq\underline{u}(T,x)$$

for $x\in\Omega$. If $\Gamma_{0}$ is as in Lemma B.5(ii), then (B.4) also holds for $x\in\Gamma_{0}$.

###### Proof.

A time slope leaves a test function no contact below the terminal level, where the data are imposed. Let $C_{U}$ be the constant-barrier bound of Proposition 4.3. Fix $x_{0}\in\Omega\cup\Gamma_{0}$, and choose $r\in(0,\min\{1,T\})$ so that $\overline{B}_{2r}(x_{0})\Subset\Omega$ if $x_{0}\in\Omega$, and $\overline{B}_{2r}(x_{0})\cap\partial\Omega\subset\Gamma_{0}$ if $x_{0}\in\Gamma_{0}$. Set $D:=\overline{B}_{r}(x_{0})\cap\overline{\Omega}$, and for $\varepsilon>0$ let

$$\varphi(t,x):=\frac{\lvert x-x_{0}\rvert^{2}}{\varepsilon}+\theta\,(x-x_{0})\cdot\nu+C(T-t),$$

with $\theta=0$ if $x_{0}\in\Omega$, $\theta=1$ if $x_{0}\in\Gamma_{0}$, and $C=C(\varepsilon)$ chosen below. Let $(\hat{t},\hat{x})$ maximize $\overline{u}-\varphi$ on $[T-r,T]\times D$. Comparing with the value at $(T,x_{0})$ gives

$$\overline{u}(T,x_{0})\leq\overline{u}(\hat{t},\hat{x})-\frac{\lvert\hat{x}-x_{0}\rvert^{2}}{\varepsilon}-\theta\,(\hat{x}-x_{0})\cdot\nu-C(T-\hat{t}).$$

Hence $\lvert\hat{x}-x_{0}\rvert^{2}/\varepsilon+C(T-\hat{t})\leq 2C_{U}+1$, so for small $\varepsilon$ and large $C$ the maximum avoids the lateral and bottom faces of the cylinder. Add $\lvert x-\hat{x}\rvert^{4}+(t-\hat{t})^{2}$ to $\varphi$ to make the maximum strict. This changes neither its time derivative nor its spatial derivatives up to order two at $(\hat{t},\hat{x})$, nor, when $\hat{x}\in\Gamma_{0}$, its normal derivative on the plane of $\Gamma_{0}$. A copied value is attained at a dynamic or terminal row within $C_{\mathrm{cl}}h$, so along a subsequence realizing $\overline{u}(\hat{t},\hat{x})$ the maxima $(t_{n_{h}},x_{i_{h}})$ of $u_{h,\Delta t}-\pi_{h}\varphi$ over the dynamic and terminal rows in $[T-r,T]\times D$ converge to $(\hat{t},\hat{x})$, and $u_{h,\Delta t}(t_{n_{h}},x_{i_{h}})\to\overline{u}(\hat{t},\hat{x})$.

Suppose $t_{n_{h}}<T$ along a further subsequence. Absorbing-Dirichlet rows are out of reach of $\hat{x}$. Copied nodes lie next to $\Gamma_{\mathrm{c}}$, so they are out of reach too. So the residual at $(t_{n_{h}},x_{i_{h}})$ reads dynamic rows at level $t_{n_{h}}$ and, at level $t_{n_{h}+1}$, only its center, a dynamic or terminal row. All of them lie in the set over which the maximum was taken, so, as in Section B.8, monotonicity, spatial constant invariance and the discrete subsolution equation give $F_{h,\Delta t}(\pi_{h}\varphi;M)(t_{n_{h}},x_{i_{h}})\leq o(1)$. On type (P) rows, Proposition B.1 gives $F[\varphi;m](\hat{t},\hat{x})\leq 0$, that is,

$$C-\frac{\sigma^{2}d}{\varepsilon}+H\big(\hat{x},\nabla\varphi(\hat{t},\hat{x}),m(\hat{t},\hat{x})\big)\leq 0,$$

which fails once $C$ exceeds $\sigma^{2}d/\varepsilon$ plus the bound of $\lvert H\rvert$ over $D$, the range of $m$ and gradients up to $2r/\varepsilon+2$, finite by (H2). Type (R) rows occur only when $\hat{x}\in\Gamma_{0}$, since no face is within reach near $\hat{x}\in\Omega$. There $\partial_{\nu}\varphi=1$ on the plane of $\Gamma_{0}$, so (B.2) and (3.4) send the residual to $+\infty$, a contradiction. Hence $t_{n_{h}}=T$ along the subsequence, so $\hat{t}=T$, and (H1) gives $\overline{u}(T,\hat{x})=\lim g_{h,i_{h}}^{N_{t}}=g_{T}(\hat{x})$. Then (B.5) gives $\overline{u}(T,x_{0})\leq g_{T}(\hat{x})+\theta\lvert\hat{x}-x_{0}\rvert$, and letting $\varepsilon\downarrow 0$, so that $\hat{x}\to x_{0}$, proves the upper inequality. The lower one follows from the same argument with $-\varphi$, for which the discrete supersolution equation reverses the inequalities and the singular term tends to $-\infty$. ∎

When $g_{h,i}^{N_{t}}=G(x_{i},M^{N_{t}})$, with $M^{N_{t}}$ the nodal sample of the prescribed $m(T)$, the consistency in (H1) follows from the continuity of $G$.

### B.10 Proof of Proposition 4.3 and of Lemma B.5(i) and (iii)

*Monotonicity.* At each dynamic row (H3) gives nonnegative off-center Laplacian and fan coefficients with zero row sum. Hence for any policy the fixed-policy matrix is an M-matrix by Theorem 3.7(ii), and the supremum of the corresponding affine residuals is monotone in the Barles–Souganidis sense.

*Consistency.* Let $K\Subset\Omega$. For small $h$ no face is within reach of the nodes approaching $K$, so (H3) gives them rows of type (P). Proposition B.1 gives convergence of the diffusion and fan blocks on smooth test functions. Compactness or coercivity confines the active controls on a bounded test gradient, and the estimate therefore passes uniformly through the Bellman supremum. Since $M_{i}^{n}=m(t_{n},x_{i})$ with $m$ uniformly continuous on $[0,T]\times\overline{\Omega}$, and $b,\mathcal{L}$ are uniformly continuous on the compact active set of (H2), $H(x_{i},p,M_{i}^{n})\to H(x_{0},p,m(t_{0},x_{0}))$ along the grid points, uniformly for bounded $p$, which identifies the continuous Hamiltonian.

*Stability.* Let $C_{0}$ bound the imposed terminal and absorbing-Dirichlet data. Because both spatial generators annihilate constants on interior and homogeneous reflecting rows, the grid functions

$$\overline{U}_{i}^{n}=C_{0}+C_{H}(T-t_{n}),\qquad\underline{U}_{i}^{n}=-C_{0}-C_{H}(T-t_{n})$$

are respectively a discrete supersolution and subsolution. Indeed, on a constant state the row residual is the time slope plus $\sup_{\alpha\in\mathcal{A}}\{-\mathcal{L}(x_{i},M_{i}^{n},\alpha)\}$, whose absolute value is bounded by $C_{H}$. The discrete comparison principle is Theorem 4.2, whose hypotheses (H3) provides, so it yields $\lvert U_{i}^{n}\rvert\leq C_{0}+C_{H}T$, uniformly in $h$ and $\Delta t$.

*Half-relaxed limits.* This uniform bound makes $\overline{u}=\limsup{}^{*}u_{h}$ and $\underline{u}=\liminf{}_{*}u_{h}$ finite. If $\overline{u}-\varphi$ has a strict local maximum at $(t_{0},x_{0})\in[0,T)\times\Omega$, choose nearby discrete maxima of $u_{h}-\pi_{h}\varphi$. Monotonicity of the same residual (3.7), constant invariance of its spatial part, and consistency give $F[\varphi;m](t_{0},x_{0})\leq 0$. The symmetric minimum argument gives the supersolution inequality for $\underline{u}$. Thus these are interior viscosity subsolutions and supersolutions.

Lemma B.6gives the terminal inequalities in $\Omega$. Under the hypotheses of Lemma B.5(iii), comparison (C) gives $\overline{u}\leq\underline{u}$ on $Q_{\mathrm{c}}$. The reverse inequality is automatic. Hence the limits coincide and the discrete solutions converge locally uniformly. Without spatial boundary identification the argument yields only the interior subsolution and supersolution conclusions.

### B.11 Comparison off the boundary vertices

Neumann-type comparison theorems assume $\partial\Omega$ of class $W^{3,\infty}$ [5, Thm. II.1], or of class $C^{1}$ under stronger conditions on $H$ [29]. The nonsmooth result [19, Thm. 2.1] is elliptic, under strict monotonicity in $u$ and a uniform exterior cone along the reflection direction, which the outward normal does not provide at a re-entrant corner. Among monotone schemes, the finite element treatment of mixed conditions assumes comparison outright [30, Assump. 8.2], and the game-based scheme needs a $C^{2}$ domain [17]. None of these provides (C) on the evacuation geometry. Convexity in the gradient does, because it lets a strict subsolution that tends to $-\infty$ remove the boundary vertices and the terminal exit from the comparison.

###### Proposition B.7 (Comparison for convex Hamiltonians of at most quadratic growth).

Let $\Omega\subset\mathbb{R}^{2}$ be bounded and lie locally on one side of its boundary, and let $\partial\Omega\setminus\Gamma_{\mathrm{c}}$ be of class $C^{2}$. Near each point of $\Gamma_{\mathrm{c}}$ let $\partial\Omega$ consist of two straight segments ending at that point, at an interior angle in $(0,2\pi)$, let $\Gamma_{\mathrm{abs}}\setminus\Gamma_{\mathrm{c}}$ be a finite union of open straight segments, and let each point of $\Gamma_{\mathrm{refl}}\cap\overline{\Gamma_{\mathrm{abs}}}$ lie in the relative interior of a straight segment of $\partial\Omega$. Let $g_{T}$ and $g_{\mathrm{exit}}$ be bounded, with $g_{\mathrm{exit}}$ continuous on $[0,T)\times\Gamma_{\mathrm{abs}}$, and assume (H4). Then (C) holds.

Every Hamiltonian of the form (2.3) is convex in $p$, being a supremum of affine functions, and convexity with (4.2) makes $H_{m}$ continuous. The other conditions hold in two cases.

- *Separable.* $H_{m}(t,x,p)=H_{0}(p)-f(t,x)$, with $H_{0}$ convex of at most quadratic growth and $f$ continuous. Then $L=0$ and $\omega_{H}$ is the modulus of $f$.

- *Compact controls.* $\mathcal{A}$ is compact, $b(x,m(t,x),\alpha)$ is bounded and Lipschitz in $(t,x)$, and $\mathcal{L}(x,m(t,x),\alpha)$ is uniformly continuous in $(t,x)$, each uniformly in $\alpha$. Then $H_{m}$ grows linearly.

The growth condition (4.1) is an addition to (H2). The evacuation game is separable, with $H_{0}=\lvert p\rvert^{2}/2$ and $f=V_{\mathrm{wall}}+V_{\mathrm{obs}}+\zeta m$ for a prescribed continuous $m$. Its domain meets the geometric hypotheses: the box corners and wall feet have interior angle $\pi/2$, the door jambs $3\pi/2$ and the exit ends $\pi$, the exit windows lie inside straight outer-wall segments, and the circle is a $C^{2}$ curve away from $\Gamma_{\mathrm{c}}$. The LQ benchmark is also separable at a prescribed density, and its square frame, absorbing on every side, has no junction of reflecting and absorbing parts.

###### Proof.

Let $u$ be a subsolution and $v$ a supersolution, and let $\Sigma_{\mathrm{c}}:=([0,T]\times\Gamma_{\mathrm{c}})\cup(\{T\}\times\overline{\Gamma_{\mathrm{abs}}})$ be the complement of $Q_{\mathrm{c}}$ in $[0,T]\times\overline{\Omega}$. We build a strict subsolution $\varphi$ that tends to $-\infty$ at $\Sigma_{\mathrm{c}}$, so that $\theta u-v+(1-\theta)\varphi$ attains its maximum off $\Sigma_{\mathrm{c}}$, and we exclude a positive maximum by doubling variables. The limit $\theta\uparrow 1$ then gives $u\leq v$ on $Q_{\mathrm{c}}$.

*Step 1: a logarithmic identity.* A supporting plane of $H_{m}$ at $p=0$ has slope at most $2\sup_{\lvert p\rvert\leq 1}\lvert H_{m}\rvert$, which is finite. Enlarging $C_{\mathrm{q}}$, we may therefore also assume $H_{m}\geq-C_{\mathrm{q}}(1+\lvert p\rvert)$. Put $\varkappa:=\sigma^{2}/(2C_{\mathrm{q}})$. For a smooth positive $\psi$ and $\varphi:=-\varkappa\log\psi$,

$$-\partial_{t}\varphi-\frac{\sigma^{2}}{2}\Delta\varphi+C_{\mathrm{q}}\lvert\nabla\varphi\rvert^{2}=\frac{\varkappa}{\psi}\Big(\partial_{t}\psi+\frac{\sigma^{2}}{2}\Delta\psi\Big),\qquad\partial_{\nu}\varphi=-\varkappa\frac{\partial_{\nu}\psi}{\psi},$$

so (4.1) gives

$$F[\varphi;m]\leq\frac{\varkappa}{\psi}\Big(\partial_{t}\psi+\frac{\sigma^{2}}{2}\Delta\psi\Big)+C_{\mathrm{q}}.$$

*Step 2: the Dirichlet data are attained.* Let $x_{0}\in\Gamma_{\mathrm{abs}}\setminus\Gamma_{\mathrm{c}}$ and $t_{0}<T$. Let $r$ be the inward distance to the line carrying $x_{0}$, fix $A$ with $\sigma^{2}A>C_{\mathrm{q}}$, and put

$$\Theta:=K(r-Ar^{2})+K_{2}\big(\lvert x-x_{0}\rvert^{4}+(t-t_{0})^{2}\big)$$

on a cylinder of radius $\varrho\leq 1/(4A)$ about $(t_{0},x_{0})$, with $t_{0}+\varrho<T$, $\varrho<\operatorname{dist}(x_{0},\Gamma_{\mathrm{c}})$ and $\overline{B(x_{0},\varrho)}\cap\partial\Omega\subset\Gamma_{\mathrm{abs}}$. There $r-Ar^{2}\geq 0$ and $\lvert\nabla(r-Ar^{2})\rvert\leq 1$, and $-\frac{\sigma^{2}}{2}\Delta\Theta\mp\partial_{t}\Theta\geq\sigma^{2}AK-C(K_{2},\varrho)$, with $C(K_{2},\varrho)$ independent of $K$. A contact at $t=0$ is covered by the solution concept.

Suppose $u(t_{0},x_{0})>g_{\mathrm{exit}}(t_{0},x_{0})$. Choose $\varrho$ so that $g_{\mathrm{exit}}$ varies by less than the difference, then $K_{2}$, independent of $K$ because $K(r-Ar^{2})\geq 0$, so that $u-\Theta$ cannot attain its maximum where $\lvert x-x_{0}\rvert=\varrho$ or $\lvert t-t_{0}\rvert=\varrho$. At the maximum point $u\geq u(t_{0},x_{0})$, so $u>g_{\mathrm{exit}}$, and the relaxed condition gives $F[\Theta;m]\leq 0$. The lower bound on $H_{m}$ gives $F[\Theta;m]\geq K(\sigma^{2}A-C_{\mathrm{q}})-C(K_{2},\varrho)$, which is positive for $K$ large, a contradiction. Hence $u\leq g_{\mathrm{exit}}$ on $[0,T)\times(\Gamma_{\mathrm{abs}}\setminus\Gamma_{\mathrm{c}})$.

Suppose $v(t_{0},x_{0})<g_{\mathrm{exit}}(t_{0},x_{0})$. Put $w:=e^{-v/\varkappa}$, which is upper semicontinuous with $w\leq M_{v}:=e^{\lVert v\rVert_{\infty}/\varkappa}$, and $\Theta_{0}:=w(t_{0},x_{0})+\Theta$. Choose $\varrho$ as before and $K_{2}$, again independent of $K$, so that $w-\Theta_{0}$ attains its maximum $c^{\prime}\geq 0$ away from those faces. There $w\geq\Theta_{0}\geq w(t_{0},x_{0})$, so $v\leq v(t_{0},x_{0})<g_{\mathrm{exit}}$. The function $\xi:=-\varkappa\log(\Theta_{0}+c^{\prime})$ touches $v$ from below at that point, so the relaxed condition gives $F[\xi;m]\geq 0$. For $K$ large the bracket in (B.6) is negative, and $\Theta_{0}+c^{\prime}=w\leq M_{v}$ at the contact, so

$$F[\xi;m]\leq-\frac{\varkappa}{M_{v}}\big(\sigma^{2}AK-C(K_{2},\varrho)\big)+C_{\mathrm{q}},$$

which is negative for $K$ large, a contradiction. Hence $v\geq g_{\mathrm{exit}}$ on $[0,T)\times(\Gamma_{\mathrm{abs}}\setminus\Gamma_{\mathrm{c}})$.

*Step 3: the barrier.* Choose $r_{0}>0$ so small that the balls $B(x_{c},2r_{0})$, $x_{c}\in\Gamma_{\mathrm{c}}$, are disjoint and each meets $\partial\Omega$ only in the two straight segments at $x_{c}$. Let $\beta\in C^{\infty}((0,\infty))$ be nonnegative, with $\beta(r)=\log(r_{0}/r)$ on $(0,r_{0}/2)$ and $\beta=0$ on $[r_{0},\infty)$, and set $\Psi_{\mathrm{c}}(x):=\sum_{x_{c}\in\Gamma_{\mathrm{c}}}\beta(\lvert x-x_{c}\rvert)$. Then $\Psi_{\mathrm{c}}\geq 0$ tends to $+\infty$ at $\Gamma_{\mathrm{c}}$, $\Delta\Psi_{\mathrm{c}}$ is bounded because $\log r$ is harmonic in two dimensions, and $\partial_{\nu}\Psi_{\mathrm{c}}=0$ on $\partial\Omega\setminus\Gamma_{\mathrm{c}}$, because a radial function has zero normal derivative on a straight segment through its center.

Let $\Gamma$ be a connected component of $\Gamma_{\mathrm{abs}}\setminus\Gamma_{\mathrm{c}}$, lying on a line $\ell$, and let $\varepsilon>0$ be so small that the $3\varepsilon$-neighborhood of $\overline{\Gamma}$ meets $\Gamma_{\mathrm{refl}}$ only in $\ell$. Let $\chi_{1}\geq 0$ be smooth, with $\chi_{1}=1$ near $0$ and $\chi_{1}=0$ on $[\varepsilon,\infty)$, and put

$$\beta_{\Gamma}(x):=\int_{\Gamma}\frac{\chi_{1}(\lvert x-z\rvert)}{\lvert x-z\rvert}\mathop{}\!\mathrm{d}z,\qquad\vartheta_{\Gamma}(\tau,x):=\mathbb{E}\big[\beta_{\Gamma}(x+\sigma\sqrt{\tau}Z)\big],\qquad x\in\mathbb{R}^{2},$$

with $Z$ standard normal in $\mathbb{R}^{2}$. The function $\beta_{\Gamma}\geq 0$ is integrable, smooth off $\overline{\Gamma}$, even across $\ell$, supported in the $\varepsilon$-neighborhood of $\overline{\Gamma}$, and tends to $+\infty$ at $\overline{\Gamma}$. Hence $\vartheta_{\Gamma}\geq 0$ solves $\partial_{\tau}\vartheta_{\Gamma}=\frac{\sigma^{2}}{2}\Delta\vartheta_{\Gamma}$, is even across $\ell$, is smooth up to $\tau=0$ off $\overline{\Gamma}$, and tends to $+\infty$ as $(\tau,x)\to(0,z)$, $z\in\overline{\Gamma}$, by Fatou’s lemma. Let $\chi\in C_{c}^{\infty}(\mathbb{R}^{2})$ be nonnegative and even across $\ell$, with $\chi=1$ on the $2\varepsilon$-neighborhood of $\overline{\Gamma}$ and with support in the $3\varepsilon$-neighborhood, and set $\Psi_{\Gamma}(t,x):=\chi(x)\vartheta_{\Gamma}(T-t,x)$. Then $\partial_{\nu}\Psi_{\Gamma}=0$ on $\Gamma_{\mathrm{refl}}\setminus\overline{\Gamma}$, and

$$-\partial_{t}\Psi_{\Gamma}-\frac{\sigma^{2}}{2}\Delta\Psi_{\Gamma}=-\frac{\sigma^{2}}{2}\big(2\nabla\chi\cdot\nabla\vartheta_{\Gamma}+\vartheta_{\Gamma}\Delta\chi\big),$$

which is bounded, because $\nabla\chi$ is supported at distance at least $\varepsilon$ from the support of $\beta_{\Gamma}$, where the Gaussian kernel and its gradient are bounded uniformly in $\tau$.

Set $\Psi:=1+\Psi_{\mathrm{c}}+\sum_{\Gamma}\Psi_{\Gamma}$, $\psi:=e^{\Lambda(T-t)}\Psi$, $\varphi:=-\varkappa\log\psi-C_{0}$ and $\lambda_{0}:=(1+C_{\mathrm{q}})/\varkappa$. Since $\Psi\geq 1$ and $\partial_{t}\Psi+\frac{\sigma^{2}}{2}\Delta\Psi$ is bounded,

$$-\partial_{t}\psi-\frac{\sigma^{2}}{2}\Delta\psi-\lambda_{0}\psi=e^{\Lambda(T-t)}\Big((\Lambda-\lambda_{0})\Psi-\partial_{t}\Psi-\frac{\sigma^{2}}{2}\Delta\Psi\Big)\geq 0$$

for $\Lambda$ large, and (B.6) gives $F[\varphi;m]\leq-1$ off $\Sigma_{\mathrm{c}}$. Moreover, $\varphi$ is smooth off $\Sigma_{\mathrm{c}}$, $\varphi\to-\infty$ at $\Sigma_{\mathrm{c}}$, and $\partial_{\nu}\varphi=0$ on $\Gamma_{\mathrm{refl}}\setminus\Gamma_{\mathrm{c}}$. Choose $C_{0}$ so that $\varphi\leq g_{T}$ and $\varphi\leq g_{\mathrm{exit}}$.

*Step 4: the convex combination.* Suppose $u>v$ at a point of $Q_{\mathrm{c}}$. Fix $\theta\in(0,1)$ so close to $1$ that $\Phi_{0}:=\theta u-v+(1-\theta)\varphi$ is positive there. Extended by $-\infty$ on $\Sigma_{\mathrm{c}}$, this function is upper semicontinuous on $[0,T]\times\overline{\Omega}$, so it attains a positive maximum at some $(\hat{t},\hat{x})\in Q_{\mathrm{c}}$. If $\hat{t}=T$, the terminal condition gives $\Phi_{0}\leq(1-\theta)(\varphi-g_{T})\leq 0$. If $\hat{x}\in\Gamma_{\mathrm{abs}}$, Step 2 gives $\Phi_{0}\leq(1-\theta)(\varphi-g_{\mathrm{exit}})\leq 0$. So $\hat{t}<T$, and $\hat{x}$ lies in $\Omega$ or on $\Gamma_{\mathrm{refl}}\setminus\Gamma_{\mathrm{c}}$.

Put $\varpi(t,x):=\lvert x-\hat{x}\rvert^{4}+(t-\hat{t})^{2}$. If $\hat{x}\in\Gamma_{\mathrm{refl}}$, let $n:=\nu(\hat{x})$ and $\rho>0$. If $\hat{x}\in\Omega$, take $\rho=0$. On a small closed neighborhood of $(\hat{t},\hat{x})$ in $[0,T)\times\overline{\Omega}$, maximize

$$\Phi:=\theta u(s,y)-v(t,x)+(1-\theta)\varphi(t,x)-\varpi(t,x)-\frac{\lvert x-y\rvert^{2}+(t-s)^{2}}{2\eta}-\rho\,n\cdot(x+y-2\hat{x}).$$

As $\eta\to 0$, maximizers converge along a subsequence to a maximizer $(\bar{t},\bar{x})$ of $\Phi_{0}-\varpi-2\rho\,n\cdot(x-\hat{x})$, with $(\lvert x-y\rvert^{2}+(t-s)^{2})/\eta\to 0$ [15, Lem. 3.1]. As $\rho\to 0$, $(\bar{t},\bar{x})\to(\hat{t},\hat{x})$, and since $\Phi_{0}$ is largest at $(\hat{t},\hat{x})$, we have $\varpi(\bar{t},\bar{x})\leq 2\rho\lvert n\cdot(\bar{x}-\hat{x})\rvert$.

The test gradients are $q_{u}:=((y-x)/\eta+\rho n)/\theta$ for $u$ at $(s,y)$, and

$$q_{v}=\theta q_{u}+(1-\theta)\nabla\widehat{\varphi}(t,x),\qquad\widehat{\varphi}:=\varphi-\frac{\varpi+2\rho\,n\cdot x}{1-\theta},$$

for $v$ at $(t,x)$. The normal $n$ is frozen, so that $x$ and $y$ see opposite gradients of the penalty and the remainder of $q_{v}$ falls on $\widehat{\varphi}$, whose gradient stays bounded.

Now take $x$ or $y$ on $\Gamma_{\mathrm{refl}}$, within a neighborhood where $n\cdot\nu\geq\frac{1}{2}$. The exterior sphere property of a $C^{2}$ boundary [15, (7.13), (7.21)] gives $(x-y)\cdot\nu(y)\leq C\lvert x-y\rvert^{2}$ and $(y-x)\cdot\nu(x)\leq C\lvert x-y\rvert^{2}$, so we have $\theta\,\nu(y)\cdot q_{u}\geq\rho\,n\cdot\nu(y)-C\lvert x-y\rvert^{2}/\eta>0$, and, using $\partial_{\nu}\varphi=0$,

$$\nu(x)\cdot q_{v}\leq\lvert\nabla\varpi(t,x)\rvert+\frac{C\lvert x-y\rvert^{2}}{\eta}-\rho\,n\cdot\nu(x)<0$$

for small $\eta$ and $\rho$. Here $\bar{x}$ on $\Gamma_{\mathrm{refl}}$ has $\lvert n\cdot(\bar{x}-\hat{x})\rvert\leq C\lvert\bar{x}-\hat{x}\rvert^{2}$, so the bound on $\varpi$ gives $\lvert\bar{x}-\hat{x}\rvert^{2}\leq C\rho$ and $\lvert\nabla\varpi\rvert\leq C\rho^{3/2}$. If $\bar{x}\in\Omega$, then $x$ and $y$ lie in $\Omega$ for small $\eta$. By the continuity of $\nu$, these signs persist at the approximating points of the closed jets, so the relaxed conditions yield the equations on both sides.

Apply [15, Thm. 3.2] on the locally compact set $[0,T)\times\overline{\Omega}$ to $\theta u-\rho\,n\cdot y$ and $v-(1-\theta)\varphi+\varpi+\rho\,n\cdot x$. This gives $X\leq Y$ for the two spatial Hessians, with the same time slope $(s-t)/\eta$, and it covers $\hat{t}=0$ under the convention of the solution concept. Subtract $\theta$ times the subsolution inequality from the supersolution inequality. The time slope and the Hessians combine to the derivatives of $(1-\theta)\widehat{\varphi}$, and the term $\frac{\sigma^{2}}{2}\operatorname{tr}(X-Y)\leq 0$ is dropped. The convexity of $H_{m}$ gives $H_{m}(t,x,q_{v})\leq\theta H_{m}(t,x,q_{u})+(1-\theta)H_{m}(t,x,\nabla\widehat{\varphi})$. Therefore

$$0\leq(1-\theta)F[\widehat{\varphi};m](t,x)+\theta\big(H_{m}(t,x,q_{u})-H_{m}(s,y,q_{u})\big).$$

At fixed $\theta$, the derivatives of $(\varpi+2\rho\,n\cdot x)/(1-\theta)$ at $(\bar{t},\bar{x})$ tend to $0$ as $\rho\to 0$, so $F[\widehat{\varphi};m]\leq-\frac{1}{2}$ near $(\bar{t},\bar{x})$ for small $\rho$. By (4.2) and $\lvert q_{u}\rvert\leq(\lvert x-y\rvert/\eta+\rho)/\theta$, the last term tends to $0$ as $\eta\to 0$, because $(\lvert t-s\rvert+\lvert x-y\rvert)\lvert x-y\rvert/\eta\leq 2(\lvert t-s\rvert^{2}+\lvert x-y\rvert^{2})/\eta$. This gives $0\leq-(1-\theta)/2$, a contradiction. ∎

The convex combination is that of [16], who work on $\mathbb{R}^{N}$. The frozen normal and the quartic localization follow the proof of [15, Thm. 7.5]. The barrier at the vertices is the PDE form of [43, Thm. 2.2]. For normal reflection, their parameter $\alpha$ vanishes on a wedge of any angle in $(0,2\pi)$, and Brownian motion started away from the vertex does not reach it. Boundedness cannot be dropped. On a domain star-shaped about a vertex $x_{c}$, with all sides reflecting, $g_{T}\equiv 0$ and $H_{m}=\lvert p\rvert^{2}/(2c)$, the function $u\equiv 0$ is a solution, and, with $E_{1}(z):=\int_{z}^{\infty}e^{-s}s^{-1}\mathop{}\!\mathrm{d}s$, $\varkappa=c\sigma^{2}$ and any $a>0$,

$$v(t,x)=-\varkappa\log\Big(1+aE_{1}\Big(\frac{\lvert x-x_{c}\rvert^{2}}{2\sigma^{2}(T-t)}\Big)\Big)$$

is a supersolution with the same terminal value off $x_{c}$, unbounded below near $x_{c}$ for $t<T$, and $v<u$.

### B.12 Proof of Theorem 4.4

Call a closed straight segment of $\partial\Omega$ with endpoints in $\Gamma_{\mathrm{c}}$ and no point of $\Gamma_{\mathrm{c}}$ in its relative interior a *side*, and write $\alpha_{v}$ for the interior angle at $v\in\Gamma_{\mathrm{c}}$.

###### Lemma B.8 (Balls away from the vertices).

Under the geometric hypotheses of Theorem 4.4 there are $C_{\Gamma}\geq 1$ and $r_{0}>0$ such that, for $r<r_{0}$ and $x\in\overline{\Omega}$ with $\operatorname{dist}(x,\Gamma_{\mathrm{c}})\geq C_{\Gamma}r$, the intersection $B(x,r)\cap\partial\Omega$ is empty or is a chord of the ball on one side.

###### Proof.

Let $2r_{0}$ be the least distance between two disjoint sides, with $r_{0}:=1$ if there are none. Let $y$ and $z$ lie on two sides with common endpoint $v$, put $\beta_{v}:=\min(\alpha_{v},2\pi-\alpha_{v})$, and put $\sigma_{v}:=\sin\beta_{v}$ if $\beta_{v}<\pi/2$ and $\sigma_{v}:=1$ otherwise. The distance from $y$ to the second side is at least $\sigma_{v}\lvert y-v\rvert$, so $\lvert y-z\rvert\geq\sigma_{v}\lvert y-v\rvert$. If $B(x,r)$, $r<r_{0}$, met two sides at $y$ and $z$, then $\lvert y-z\rvert<2r<2r_{0}$ would make them adjacent, and then $\lvert x-v\rvert\leq r+\lvert y-v\rvert<r+2r/\sigma_{v}$. So $C_{\Gamma}:=1+2/\min_{v}\sigma_{v}$ excludes two sides. Since $C_{\Gamma}\geq 1$, the ball contains no endpoint, and its intersection with the one side it meets is a chord. ∎

Put $C_{\mathrm{v}}:=C_{\Gamma}C_{\delta}$.

###### Lemma B.9 (Copy sources).

Under the hypotheses of Theorem 4.4 there are $C_{\mathrm{cl}},h_{0}>0$ such that, for $h<h_{0}$, each interior node within $C_{\mathrm{v}}h$ of $\Gamma_{\mathrm{c}}$ to which none of (P), (D), (R) applies has a node with a dynamic row within $C_{\mathrm{cl}}h$.

###### Proof.

Let $v\in\Gamma_{\mathrm{c}}$. If both sides at $v$ are absorbing, a node near $v$ at distance at least $C_{r}h_{i}$ from $\partial\Omega$ receives a row of type (P), and a nearer node has an absorbing nearest face within $\kappa\delta_{i}$, so it receives a row of type (P) or (D). Otherwise let $e$ be the unit vector bisecting the interior angle at $v$. Near $v$ the domain is a wedge $W$ with apex $v$. If $x\in W$, then $x+te\in W$ for $t\geq 0$. For $\alpha_{v}\leq\pi$ this holds because $W$ is a convex cone containing $e$. For $\alpha_{v}>\pi$, the complement of $W$ is a closed convex cone $K$ with apex $v$ containing the direction $-e$, so $x+te\in K$ would give $x\in K$.

Let $x_{i}$ be near $v$. The point $y:=x_{i}+\frac{1}{2}\delta_{i}e$ lies in $B(x_{i},\delta_{i})\cap\Omega$ and is visible from $x_{i}$, so Definition 3.1 gives $x_{j}\in\mathcal{V}_{i}$ with $\lvert x_{j}-y\rvert\leq h$. Hence

$$(x_{j}-v)\cdot e\geq(x_{i}-v)\cdot e+\Big(\frac{c_{\delta}}{2}-1\Big)h,\qquad\lvert x_{j}-x_{i}\rvert\leq C_{\delta}h.$$

The node $x_{j}$ is interior, because no reflecting node is sampled and $y$ lies farther than $h$ from any exit, so the step repeats. From $(x_{i}-v)\cdot e\geq-C_{\mathrm{v}}h$, a number of steps depending only on $c_{\delta},C_{\mathrm{v}},C_{r}$ reaches a node with $(x-v)\cdot e\geq(C_{\mathrm{v}}+C_{r})h$. For small $h$ this walk of bounded length stays in $W$ and away from the other points of $\Gamma_{\mathrm{c}}$, so its end lies outside the $C_{\mathrm{v}}h$-neighborhood of $\Gamma_{\mathrm{c}}$, and Lemma B.8 and Lemma A.4 give it a row. If both sides at $v$ are reflecting, this row is dynamic. Otherwise one side is absorbing and $\alpha_{v}=\pi$ by the hypothesis on $\Gamma_{\mathrm{refl}}\cap\overline{\Gamma_{\mathrm{abs}}}$, so $(x-v)\cdot e$ is the distance to the line of the sides at $v$, $B(x,C_{r}h_{i})\subset\Omega$, and the row is of type (P). ∎

We now prove Theorem 4.4. Take $h$ so small that $C_{\delta}h<r_{0}$. A node with $\operatorname{dist}(x_{i},\Gamma_{\mathrm{c}})\geq C_{\mathrm{v}}h$ has $\operatorname{dist}(x_{i},\Gamma_{\mathrm{c}})\geq C_{\Gamma}\delta_{i}$, so Lemma B.8 and Lemma A.4 give it a row of type (P), (D) or (R). A nearer node takes such a row or the copy row that (H3) allows, whose source exists by Lemma B.9. So (H3) holds.

A point of $\partial\Omega\setminus\Gamma_{\mathrm{c}}$ lies in the relative interior of a side, so it lies in a segment $\Gamma_{0}$ or a set $\Gamma_{1}$ of Lemma B.5(ii). So the relaxed boundary inequalities hold on all of $[0,T)\times(\partial\Omega\setminus\Gamma_{\mathrm{c}})$. Lemma B.6 gives the terminal inequalities on $\overline{\Omega}\setminus(\Gamma_{\mathrm{c}}\cup\overline{\Gamma_{\mathrm{abs}}})$. Proposition B.7 gives (C), and Lemma B.5(iii) gives the convergence and identifies $\overline{u}=\underline{u}$ on $Q_{\mathrm{c}}$ as the unique solution there.

## Appendix C Numerical details

In this appendix, we collect the settings shared by all runs, then the parameters of each benchmark, a cost comparison with a five-point scheme, and the census of row types and fans.

The numerical experiments use the open-source MFGArchon framework [44] (post-v0.21) and the positive-Laplacian fan-upwind construction analyzed in the main text. Low-discrepancy clouds are generated from Sobol sequences [35], inset from the boundary by a fraction of the nominal spacing. The base kernel $K$ is Gaussian and $h_{\mathrm{KDE}}$ is an absolute length in all studies. The source-free exact MFG uses the spectral realization, which is (3.12) itself, at $h_{\mathrm{KDE}}=0.016$, chosen against $m^{*}$’s feature scale $1/\omega=0.0796$. The evacuation uses the ghost-image reconstruction $\mathcal{K}^{\mathrm{gh}}_{h_{\mathrm{KDE}}}$ at $h_{\mathrm{KDE}}=0.49$, close to the nominal spacing of the $N_{\mathrm{int}}=1200$ cloud, held at that value on the finer clouds so that the refinement ladder varies the collocation cloud alone. In the floor-plan, source-free and evacuation runs, a row first takes the ball of radius $\delta$, about $2h$, and then the pool of radius $5\delta/2$, about $5h$, with $\kappa=3/5$. At this $\delta$, a pool of $2.25h$ refuses nodes far from $\Gamma_{\mathrm{c}}$. From $3h$, on the $31$ clouds we scanned, every refused node lies within about $2h$ of $\Gamma_{\mathrm{c}}$, and from $3h$ to $5h$ their number falls by about a quarter. A larger radius increases the error. Scaling $\delta$ and the pool together by $5/2$ multiplies the floor-plan error by $2$ to $3$ on $u_{1}$ and by $8$ to $20$ on $u_{2}$ from $N_{\mathrm{int}}=1300$ to $5200$. The transfer $\mathcal{I}^{\mathrm{vec}}$ uses inverse-distance weights over the four nearest nodes on the reflecting square, and in the evacuation piecewise-linear interpolation on a Delaunay triangulation of the cloud, with the nearest node outside its hull. All randomized clouds, particle resampling, and Euler–Maruyama increments are seeded.

### C.1 The LQ benchmark

The solver is the fan-upwind scheme with the exact fan policy (A.4), the positive simplicial-fan advection $A_{\mathrm{fan}}^{\alpha}$ and the positive-Laplacian program, and it involves none of the KDE and particle terms. This domain has no reflecting wall, and a row takes nearest nodes in place of a pool. The Laplacian uses the $21$ nearest, enlarged to $31$, $41$ and $61$ where the program is infeasible, and the fan searches over the $40$ nearest. The $21$, $61$ and $40$ nearest nodes reach about $2.6h$, $4.4h$ and $3.6h$. We refine space and time jointly, with $\Delta t=h/40$. Errors are taken at $t=T/2$.

A jittered cloud places some nodes so close to the frame, within $0.3h$, that the two frame nodes bracketing such a node subtend more than $120^{\circ}$ with no node between them. Such rows make up $1.5$–$3.6\%$ of the interior on the jittered clouds of this subsection (none on the Sobol clouds). Their fans use the smallest aperture cap that admits a complete fan, at most $140^{\circ}$, which Definition 3.4 allows, and then $C_{\theta}=2.92$. All other rows keep the aperture cap $120^{\circ}$. We report errors in $L^{2}$ and in $L^{\infty}$, the norm that the discrete comparison principle and Corollary B.3 control.

### C.2 Comparison with a five-point scheme

On a single-thread run of the decoupled LQ problem (Sobol seed $42$, five levels, $\Delta t=h/67$), both methods perform one sparse LU factorization per policy update, stop Howard’s iteration on the same test, and count stencil assembly and solve. The offline positive-QP and fan construction is inside the meshfree time, and the FDM has no counterpart to it. At $N_{\mathrm{int}}=1225$ the meshfree method spends $7.52$ s offline against $0.01$ s, and $17.76$ s in the solve against $13.06$ s. Across the five levels the offline share falls from $55.9\%$ to $29.7\%$ while the solve-only ratio rises from $1.08$ to $1.36$, so the total ratio falls with refinement over this range. The positive-$\mathsf{P}_{2}$ Laplacian stores $21$ nonzeros per interior row against the five-point stencil’s five. The fitted $L^{2}$ EOCs are $0.867$ for the meshfree scheme and $1.010$ for the FDM (Figure 5).

Figure 5: Error versus wall-clock for the positive-$\mathsf{P}_{2}$/guarded-fan HJB discretization and a five-point FDM on the decoupled 2D LQ problem. Five matched-DOF levels are shown from a single-thread run. Labels give interior DOFs. Particle and KDE costs are excluded.

### C.3 Source-free exact MFG

Each run activates the HJB solve, drift interpolation, reflected Euler–Maruyama particles, density reconstruction, and twelve fictitious-play steps with $\eta_{k}=1/(k+1)$. It uses $N_{p}=10^{6}$ and, for this reflecting square, the spectral realization on a $512^{2}$ transform grid. On samples of $m^{*}$, the $512^{2}$ and $1024^{2}$ transforms agree to four digits in the reported norm, so the reconstruction is grid-converged. The nominal spacing is $h=N_{\mathrm{int}}^{-1/2}$ and $\Delta t=T/N_{t}$. Within each seed, the initial ensemble and the increment stream are seeded identically across levels. For seeds $42$, $1$, and $2$, define the mid-time interior-quadrature error

$$E_{m}^{(s)}:=\lVert m_{h}^{(s)}(T/2)-m^{*}\rVert_{L^{1}(\Omega)}.$$

The levels $N_{\mathrm{int}}=400,900,1600,2500$ use $N_{t}=125$, and the sample standard deviation over seeds $42$, $1$ and $2$ is at most $3.9\%$ of the mean.

Since $\lVert m^{*}\rVert_{1}=1$, the finest value is a $3.56\%$ relative $L^{1}$ error. The time step is held because refining it with the cloud does not isolate the cloud. At $N_{t}=20,45,80,125$ on these levels the mean error falls from $0.136$ to $0.0356$, and particles driven by the exact drift at the same time steps give $0.143,\ 0.073,\ 0.045,\ 0.032$ on seed $42$.

### C.4 Evacuation discretization

Table 3collects the parameters at $N_{\mathrm{int}}=1200$. The nine runs use five seeds at $N_{\mathrm{int}}=1200$, two of them also at $1800$ and $2400$, and all particles have exited by $T=40$. An exact segment test removes every edge that meets solid material at assembly.

*Wall reflection.* One Euler step can span the wall, since $\sigma\sqrt{\Delta t}+\lvert\nabla u\rvert\Delta t$ is comparable to $w$. Contact is therefore solved in closed form, on the two axis-aligned boxes of the door wall and the quadratic of the obstacle, and the reflection of (3.11) iterates up to a bounce cap. On all nine clouds no segment of any reflection polyline meets wall material and the cap is never reached.

Table 3: Discretization parameters for the evacuation at $N_{\mathrm{int}}=1200$.

| Stage | Parameter | Value |
|---|---|---|
| Interior cloud | Sobol quasi-Monte Carlo points $N_{\mathrm{int}}$ | $1200$ |
|  | further nodes in $[12.25,15.75]\times[4.25,7.75]$ | $280$ |
|  | outer-boundary sampling margin | $0.15$ |
| Boundary cloud | exit nodes at spacing $0.1$ | $80$ |
| Stencil | pool radius $\delta_{i}$, with $\delta=0.911$ at $N_{\mathrm{int}}=1200$ | $5\delta/2$ |
|  | reach, so that $\kappa=3/5$ | $3\delta/2$ |
| Outer MFG | outer iterations | $6$ |
|  | fictitious-play step $\eta_{k}$ | $1/(k{+}1)$ |
| Forward FP | particles $N_{p}$ | $2\times 10^{4}$ |
|  | time steps $N_{t}$ | $162$ |
|  | horizon $T$ | $40$ |
|  | diffusion $\sigma$ | $0.5$ |

### C.5 Row and fan census

Table 4gives the outcomes of the row classification on the evacuation clouds. Table 5 summarizes the rest of the census: the installed fans on the LQ benchmark clouds, and the apertures and obliqueness margins on the evacuation clouds. Each installed fan is found by a search over the visible pool, which keeps adjacent rays at least $25^{\circ}$ apart and caps the aperture. Off-center Laplacian weights go down to $-1.3\times 10^{-8}$, at solver tolerance. Setting them to zero moves each off-diagonal entry of $A^{\alpha}$ by at most $\tfrac{\sigma^{2}}{2}\cdot 1.3\times 10^{-8}$ and gives rows with the signs that Theorem 3.7 assumes. The runs use the weights as computed.

Table 4: Outcomes of Definition 3.6 over the nine-cloud evacuation ensemble. Rows of type (P) are listed by stencil, initial or visibility-safe enlarged.

| Outcome | Stencil | Count |
|---|---|---|
| (P) PDE row | initial | $14{,}939$ |
| (P) PDE row | visibility-safe enlarged | $256$ |
| (R) mirror row |  | $1684$ |
| (D) absorbing-Dirichlet identity row |  | $0$ |
| Copy row next to a boundary vertex |  | $41$ |
| Interior-cloud rows |  | $16{,}920$ |

Table 5: Fan and obliqueness census. Upper block: the five Sobol levels of the LQ benchmark ($3375$ interior rows). Lower block: the nine-cloud evacuation ensemble ($16{,}920$ interior rows), with signs stated to solver tolerance.

| Quantity | Value |
|---|---|
| *LQ benchmark clouds* |  |
| Adjacent-ray angle | $25.0^{\circ}$ to $119.7^{\circ}$ |
| Fan constant $C_{\theta}$ | $1.99$ |
| *Evacuation ensemble* |  |
| Largest installed aperture | at most $120^{\circ}$ on PDE rows, $134.8^{\circ}$ on mirror rows |
| $\min\widehat{\gamma}_{i,h}$ at $\gamma_{0}=1.25$ | $1.25$, set by three clouds, and from $1.28$ to $1.56$ on the six where the constraint is slack |
| Moment residual | below $1.4\times 10^{-11}$ |
| Smallest off-center weight | $-1.3\times 10^{-8}$ |
