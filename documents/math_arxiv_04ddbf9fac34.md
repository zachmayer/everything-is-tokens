---
url: https://arxiv.org/abs/2611.14885v1
published: 2026-11-11T01:23:11+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# An Inexact Augmented Lagrangian Method for Semidefinite Complementarity Optimization with Applications

Semidefinite complementarity constraints arise in applications such as inverse semidefinite programming and rank-constrained matrix optimization. We develop a structure-preserving augmented Lagrangian method (SPALM) for mathematical programs with these constraints. The method augments the smooth constraints and retains matrix complementarity in its subproblems. We handle these subproblems by an inexact proximal alternating framework with verifiable descent and stationarity conditions. With vanishing absolute subproblem errors, feasible accumulation points of infinite outer sequences are asymptotically M-stationary. Under AM-regularity, these points are M-stationary; we prove that active-set SDCMPCC-LICQ is sufficient for this regularity. For each AL subproblem, the full stationarity residual converges to zero along infinite accepted inner sequences if the initial sublevel set is bounded, the proximal parameters are bounded above and away from zero, and the block errors vanish. If the block errors are also square-summable, an $O(T^{-1/2})$ best-residual bound holds over $T$ accepted iterations. Huber–Stiefel and fixed-basis procedures generate feasible matrix candidates, whose acceptance is verified by descent tests and computable limiting-normal certificates. For rank-constrained correlation matrix approximation, we construct a lifting that preserves the projected feasible set and global optimal value and satisfies active-set SDCMPCC-LICQ at every feasible point. The stationarity guarantees apply to this lifted model. Finite-budget experiments on this lifting and a single-equality observation-fitting inverse SDP meet the prescribed numerical feasibility and stationarity tests in all $120$ runs.

Key words: semidefinite cone complementarity constraints; augmented Lagrangian method; asymptotic stationarity; proximal alternating method

## 1 Introduction

Mathematical programs with equilibrium constraints (MPECs) arise in equilibrium models, variational inequalities, and bilevel programming, with applications in engineering and economics. Mathematical programs with complementarity constraints (MPCCs) form a basic subclass Luo et al. (1996); Scheel and Scholtes (2000). Complementarity constraints also enter optimality-based reformulations of constrained bilevel problems. Bilevel models appear, for example, in hyperparameter optimization and meta-learning Franceschi et al. (2018), and in domain reweighting for large language model pretraining Fan et al. (2024). These connections motivate the study of complementarity-constrained optimization. Although optimality theory and numerical methods for vector MPCCs are well developed, optimization with matrix-valued complementarity constraints has received less attention.

Matrix complementarity arises naturally in inverse optimization, where observed decisions are used to infer parameters of a forward optimization model Chan et al. (2025). For a linear semidefinite forward problem, the Karush–Kuhn–Tucker (KKT) conditions consist of primal–dual feasibility and complementarity between a positive semidefinite primal matrix $X$ and a positive semidefinite dual slack $S$:

$$X\succeq 0,\qquad S\succeq 0,\qquad XS=0.$$

Imposing these KKT conditions in an inverse model introduces a semidefinite complementarity constraint; see, for example, Wu et al. (2016).

Low-rank correlation matrix approximation provides another application. In financial model calibration, one seeks a correlation matrix that approximates a given target under a prescribed rank bound Wu (2003); Brigo and Mercurio (2002); Li and Qi (2011). The approximating matrix must be positive semidefinite and have unit diagonal. An auxiliary matrix allows the rank restriction to be expressed through semidefinite complementarity and additional constraints Ding et al. (2014); Section 6.2 develops the lifting used here. Further applications, including certain robust optimization models, can be found in Ding et al. (2014).

Motivated by these applications, we develop a numerical method for mathematical programs with semidefinite cone complementarity constraints (SDCMPCCs) of the form

$$\min_{w}f(w)\quad\text{s.t.}\quad g(w)\leq 0,\ h(w)=0,\ \mathbb{S}^{n}_{+}\ni G(w)\perp H(w)\in\mathbb{S}^{n}_{-},$$

Here $w\in\mathcal{Z}$, where $\mathcal{Z}$ is a finite-dimensional real Euclidean space. The mappings $f:\mathcal{Z}\to\mathbb{R}$, $g:\mathcal{Z}\to\mathbb{R}^{p}$, $h:\mathcal{Z}\to\mathbb{R}^{q}$, and $G,H:\mathcal{Z}\to\mathbb{S}^{n}$ are continuously differentiable. SDCMPCCs are matrix analogues of MPCCs and include them as a special case. The complementarity constraint is described by the set

$$\Omega:=\operatorname{gph}N_{\mathbb{S}^{n}_{+}}=\bigl\{(Y,Z)\in\mathbb{S}^{n}_{+}\times\mathbb{S}^{n}_{-}:\ YZ=0\bigr\}.$$

Thus the complementarity condition in (1) is $(G(w),H(w))\in\Omega$. Even for vector MPCCs, complementarity causes standard constraint qualifications to fail, and classical KKT conditions need not hold at local minimizers Luo et al. (1996); Scheel and Scholtes (2000). SDCMPCCs combine this degeneracy with the nonpolyhedral geometry of $\mathbb{S}^{n}_{+}$ and the nonconvexity of $\Omega$. Stationarity analysis and algorithm design therefore require the geometry of the semidefinite complementarity set.

On the theoretical side, Ding et al. Ding et al. (2014) showed that the Robinson constraint qualification fails in the direct conic formulation of SDCMPCCs. Their proximal and limiting normal-cone formulas for $\Omega$ give explicit spectral characterizations of S- and M-stationarity, while a projection reformulation yields C-stationarity conditions. Wu et al. Wu et al. (2014) established a tangent-cone formula and characterized B-stationarity. They also studied its relationships with S-, M-, and C-stationarity under SDCMPCC-tailored constraint qualifications, together with related second-order sufficient conditions. Madariaga and Ramírez Madariaga and Ramírez (2025) study stationarity for general cone complementarity constraints from a facial viewpoint. These results provide the geometric basis for the stationarity conditions used in SDCMPCC algorithms.

Algorithmic research on vector MPCCs includes regularization and relaxation methods Scholtes (2001); Kadrani et al. (2009); Kanzow and Schwartz (2013), penalty and exact-penalty methods Ralph and Wright (2004); Hu and Ralph (2004); Lin and Fukushima (2003), and augmented Lagrangian methods Izmailov et al. (2012); Andreani et al. (2018); Guo and Deng (2022). In particular, Guo and Deng Guo and Deng (2022) retain vector complementarity explicitly in the augmented Lagrangian subproblems and solve them by a nonmonotone projected gradient method. This inner method uses an explicit projection onto the vector complementarity set, which separates into independent scalar problems.

For the matrix case, Yan and Fukushima Yan and Fukushima (2011) proposed a smoothing method for symmetric-cone complementarity constraints, including the semidefinite case, based on a nonsmooth projection reformulation. Under suitable assumptions, limits of stationary points of the smoothed problems are C-stationary. For general SDCMPCCs, Wu and Zhang Wu and Zhang (2015) studied a bilinear penalty framework and proved S-stationarity of feasible accumulation points under their assumptions. The resulting subproblems are nonlinear semidefinite programs, but their numerical solution is outside the scope of that analysis. For an inverse linear SDP, Wu et al. Wu et al. (2016) developed a sequential convex programming method that exploits the DC structure of a nonsmooth partial penalty reformulation.

More recently, Santos et al. Santos et al. (2026) analyze an augmented Lagrangian method based on a slack reformulation that retains semidefinite complementarity explicitly. They impose an approximate KKT condition on the separate semidefinite and scalar complementarity constraints. Their analysis gives AW-stationarity at feasible accumulation points and AC-stationarity under a multiplier-dependent accuracy requirement; a subsequent C-stationarity result uses an SDCMPCC-Robinson condition. These stationarity notions are defined in their formulation.

For second-order cone complementarity, Liang et al. Liang et al. (2026) study an augmented Lagrangian method for a direct cone-and-scalar formulation. Its K-stationarity target is the KKT condition of that formulation. Ye and Zhou (Ye and Zhou, 2016, Proposition 7.1 and Corollary 7.4) show that K-stationarity implies S-stationarity, while the converse can fail when a cone has dimension at least three. Thus a finite-multiplier target may impose an additional representation requirement; our M-stationarity guarantee is not stronger than K-stationarity. Conic subproblems and positive-parameter relaxations are different objects from the unrelaxed scalar-orthogonality formulation.

For the semidefinite problem, the choice of a subproblem stationarity criterion depends on how complementarity is represented. Replacing $\Omega$ with two semidefinite constraints and one scalar orthogonality constraint preserves the feasible set, but the resulting finite multipliers need not represent all regular normals to $\Omega$. This representation also has a nonzero abnormal multiplier at every feasible point, so convergence results requiring Robinson’s constraint qualification cannot be invoked directly. Section 2.1 derives these properties, and Example 1 exhibits a missing coupled normal even at a strictly complementary point. These limitations motivate accuracy criteria based on the normal cone to $\Omega$; they do not rule out conic algorithms.

For approaches that retain complementarity explicitly, the matrix projection is a central computational difficulty. The general augmented Lagrangian framework of Jia et al. Jia et al. (2023) retains a closed set and penalizes the remaining smooth constraints. Its projected-gradient inner method requires projections onto the retained set. For semidefinite complementarity, a fixed common orthogonal basis reduces the projection problem to scalar problems with explicit solutions. Finding an optimal basis remains, in general, a coupled nonconvex optimization problem. Thus the inexpensive projection available for vector MPCCs does not directly extend to SDCMPCCs.

Building on this retained-set framework and the asymptotic stationarity analysis in Andreani et al. (2019); Mehlitz (2020); Jia et al. (2023), we develop SPALM for SDCMPCCs. Its slack candidates satisfy complementarity, and the outer method controls the smooth linking errors. Inexact proximal alternation produces candidates that must pass both descent and same-point limiting-normal tests. The stationarity target includes the coupled normals omitted by the scalar representation. Vanishing absolute errors yield AM-stationarity at feasible accumulation points, and AM-regularity permits passage to M-stationarity without assuming bounded raw multipliers for the degenerate scalar reformulation. Generating and certifying matrix candidates remains a computational cost. Section 3 compares the resulting accuracy requirement with the separate-constraint tests of Santos et al. (2026); no general cost or runtime ordering follows from the different interfaces.

The main contributions are as follows.

- (i) We specialize the asymptotic stationarity framework to SPALM and establish AM-stationarity of feasible accumulation points of infinite outer sequences when the absolute subproblem errors vanish (Theorem 3.1). We characterize active-set SDCMPCC-LICQ and prove that it implies AM-regularity, which yields M-stationarity. Feasibility of accumulation points is treated separately from this stationarity implication.

- (ii) To solve the augmented Lagrangian subproblem at each outer iteration, we develop an inexact proximal alternating framework with verifiable block descent and stationarity conditions. Boundedness of the initial sublevel set, two-sided bounds on the proximal parameters, and vanishing block errors yield convergence of the full residual to zero along infinite accepted sequences (Theorem 4.1). Square-summable block errors give an $O(T^{-1/2})$ best-residual bound over $T$ accepted iterations (Corollary 3).

- (iii) We construct Huber–Stiefel and fixed-basis procedures for generating feasible slack candidates, together with computable limiting-normal certificates for their verification. Acceptance requires both true descent and the prescribed normal-residual bound. We also derive spectral objective-gap bounds for the fixed-basis candidates.

- (iv) We construct a compact rank lifting that preserves the projected feasible set and global optimal value of the rank-constrained correlation problem and satisfies active-set SDCMPCC-LICQ at every feasible point. The M-stationarity guarantees apply to this lifted formulation (Remark 7). For this lifting and a single-equality observation-fitting inverse SDP, we verify active-set SDCMPCC-LICQ and boundedness of the augmented Lagrangian sublevel sets under the stated model assumptions. For each fixed instance, comparing the inner initial point with an explicit feasible reference point gives a common upper bound on the outer AL values. With completed inner solves and vanishing absolute errors, this yields bounded primal iterates and M-stationary accumulation points (Lemma 2 and Corollary 5).

The numerical study evaluates SPALM on $24$ parameter groups with five seeds per group. All $120$ runs satisfy the prescribed numerical success tests, combining absolute feasibility and stationarity tests with a normalized witness-based residual target. Retained joint spectral data and independent numerical verification support the residual evaluations. The tables and figures summarize final residuals and solver wall-clock times. The finite-precision interpretation is given in Remark 6. The inverse SDP experiments assess fitting to an observed primal target included in the objective.

The remainder of the paper follows the analysis and computation outlined above. Section 2 develops the slack reformulation and stationarity framework. Section 3 presents SPALM and its outer convergence results. Section 4 analyzes accepted proximal alternating sequences, and Section 5 develops slack-candidate procedures and their verification. Section 6 presents the models and numerical results. The final section concludes the paper.

#### Notation.

We denote by $\mathbb{S}^{n}$ the space of $n\times n$ real symmetric matrices, by $\mathbb{S}_{+}^{n}$ and $\mathbb{S}_{-}^{n}$ the cones of positive- and negative-semidefinite matrices, and by $\mathbb{O}^{n}$ the set of $n\times n$ orthogonal matrices. For $A,B\in\mathbb{R}^{n\times n}$, the Frobenius inner product is defined by $\langle A,B\rangle:=\operatorname{tr}(A^{\top}B)$, and the corresponding Frobenius norm is $\|A\|_{F}:=\sqrt{\langle A,A\rangle}$. The notation $\|\cdot\|$ denotes the norm induced by the given inner product on a Euclidean space; in particular, it is the Euclidean norm for vectors. For explicit matrix arguments, we write $\|\cdot\|_{F}$ for the Frobenius norm and $\|\cdot\|_{2}$ for the spectral norm. Product spaces are equipped with the canonical product norms induced by their component norms. In particular, for $u=(Y,Z)\in\mathbb{S}^{n}\times\mathbb{S}^{n}$, $\|u\|^{2}=\|Y\|_{F}^{2}+\|Z\|_{F}^{2}$. For a differentiable mapping $F$, $F^{\prime}(w)$ and $F^{\prime}(w)^{*}$ denote its derivative and adjoint derivative, respectively. For a scalar $s\in\mathbb{R}$, define $s_{+}:=\max\{s,0\}\ \text{and}\ s_{-}:=\max\{-s,0\}$. These operations are applied componentwise to vectors. Moreover, $\operatorname{Diag}(x)$ denotes the diagonal matrix generated by $x$, whereas $\operatorname{diag}(A)$ denotes the vector of diagonal entries of $A$. The eigenvalues $\lambda_{i}(A)$ follow the order in the stated spectral decomposition; $\lambda_{j}^{\downarrow}(A)$ denotes the $j$-th largest eigenvalue. Any spectral reordering also reorders the corresponding eigenvector columns. For a nonempty closed convex set $D$, $\Pi_{D}$ denotes its Euclidean projection, and

$$N_{D}(x):=\{v:\langle v,z-x\rangle\leq 0\ \text{for every }z\in D\}\quad(x\in D),\qquad N_{D}(x):=\varnothing\quad(x\notin D).$$

Regular and limiting normals to closed nonconvex sets are defined below.

## 2 Problem reformulation and stationarity framework

We separate the smooth constraints from semidefinite complementarity, establish M-stationarity equivalence under the unique slack lift, and introduce the asymptotic stationarity framework used by SPALM. Active-set SDCMPCC-LICQ and the absence of singular M-multipliers provide sufficient conditions for the required AM-regularity.

### 2.1 Slack reformulation and normal-cone geometry

To fit problem (1) into the structured geometric constraint framework of Jia et al. (2023), we introduce $u=(Y,Z)\in\mathcal{U}:=\mathbb{S}^{n}\times\mathbb{S}^{n}$ and $x=(w,u)\in\mathcal{X}:=\mathcal{Z}\times\mathcal{U}$. Problem (1) can be equivalently reformulated as

$$\min_{w,Y,Z}f(w)\quad\text{s.t.}\quad g(w)\leq 0,\quad h(w)=0,\quad G(w)=Y,\quad H(w)=Z,\quad(Y,Z)\in\Omega.$$

Set $\varphi(x):=f(w)$ and

$$\Psi(x):=(g(w),h(w),G(w)-Y,H(w)-Z),\qquad C:=\mathbb{R}_{-}^{p}\times\{0\}^{q}\times\{0\}^{\mathbb{S}^{n}}\times\{0\}^{\mathbb{S}^{n}}.$$

Thus (2) minimizes $\varphi(x)$ subject to $\Psi(x)\in C$ and $x\in\mathcal{Z}\times\Omega$. Write

$$\mathcal{F}:=\{w:g(w)\leq 0,\ h(w)=0,\ (G(w),H(w))\in\Omega\},\qquad\widetilde{\mathcal{F}}:=\{x\in\mathcal{Z}\times\Omega:\Psi(x)\in C\}.$$

The map $w\mapsto(w,(G(w),H(w)))$ is a bijection from $\mathcal{F}$ to $\widetilde{\mathcal{F}}$ and preserves objective values. In particular, the optimal values of the two formulations coincide. For any $u=(Y,Z)\in\Omega$, the linking error also bounds the distance of the matrix image to complementarity:

$$\operatorname{dist}((G(w),H(w)),\Omega)\leq\bigl(\|G(w)-Y\|_{F}^{2}+\|H(w)-Z\|_{F}^{2}\bigr)^{1/2}.$$

We recall the following standard notions from variational analysis Rockafellar and Wets (1998). For a closed subset $S$ of a finite-dimensional Euclidean space, $x^{k}\to_{S}\bar{x}$ means $x^{k}\in S$ and $x^{k}\to\bar{x}$. The outer limit is defined by

$$\operatorname*{Limsup}_{x\to\bar{x}}\mathcal{T}(x):=\{v:\exists\,x^{k}\to\bar{x},\ v^{k}\to v,\ v^{k}\in\mathcal{T}(x^{k})\text{ for all }k\}.$$

###### Definition 1 (Regular and limiting normal cones)

For $\bar{x}\in S$, define

$$\widehat{N}_{S}(\bar{x}):=\left\{v:\limsup_{\begin{subarray}{c}x\to_{S}\bar{x}\\ x\neq\bar{x}\end{subarray}}\frac{\left\langle v,x-\bar{x}\right\rangle}{\|x-\bar{x}\|}\leq 0\right\},\qquad N^{\operatorname{lim}}_{S}(\bar{x}):=\operatorname*{Limsup}_{x\to_{S}\bar{x}}\widehat{N}_{S}(x).$$

Both cones are empty outside $S$. We have $\widehat{N}_{S}\subseteq N^{\operatorname{lim}}_{S}$, and the limiting normal-cone mapping $N^{\operatorname{lim}}_{S}$ is outer semicontinuous.

For $u=(Y,Z)\in\Omega$, consider the common spectral representation (Ding et al., 2014, Sections 2.3 and 3):

$$\mathcal{E}(u):=Y+Z=P\operatorname{Diag}(\Lambda_{\alpha\alpha},0,\Lambda_{\gamma\gamma})P^{\top},\qquad\Lambda_{\alpha\alpha}\succ 0,\quad\Lambda_{\gamma\gamma}\prec 0.$$

Here $\alpha,\beta,\gamma$ are the positive, zero, and negative spectral index sets; $P=(P_{\alpha},P_{\beta},P_{\gamma})\in\mathbb{O}^{n}$, $Y=P_{\alpha}\Lambda_{\alpha\alpha}P_{\alpha}^{\top}$, and $Z=P_{\gamma}\Lambda_{\gamma\gamma}P_{\gamma}^{\top}$.

$$\Sigma_{ij}:=\frac{\lambda_{i}(\mathcal{E}(u))}{\lambda_{i}(\mathcal{E}(u))-\lambda_{j}(\mathcal{E}(u))}\quad(i\in\alpha,\ j\in\gamma),\qquad\widetilde{\Gamma}^{Y}:=P^{\top}\Gamma^{Y}P,\quad\widetilde{\Gamma}^{Z}:=P^{\top}\Gamma^{Z}P.$$

Let $E_{IJ}$ denote the all-ones matrix on $I\times J$, and let $\circ$ denote the Hadamard product. The common multiplier space is

$$\displaystyle\mathcal{K}_{W}(u):=\Bigl\{(\Gamma^{Y},\Gamma^{Z})\in\mathbb{S}^{n}\times\mathbb{S}^{n}: \displaystyle\widetilde{\Gamma}^{Y}_{\alpha\alpha}=\widetilde{\Gamma}^{Y}_{\alpha\beta}=\widetilde{\Gamma}^{Y}_{\beta\alpha}=0,\quad\widetilde{\Gamma}^{Z}_{\gamma\gamma}=\widetilde{\Gamma}^{Z}_{\beta\gamma}=\widetilde{\Gamma}^{Z}_{\gamma\beta}=0,$$

$$\displaystyle\Sigma_{\alpha\gamma}\circ\widetilde{\Gamma}^{Y}_{\alpha\gamma}+(E_{\alpha\gamma}-\Sigma_{\alpha\gamma})\circ\widetilde{\Gamma}^{Z}_{\alpha\gamma}=0\Bigr\}.$$

Multiplication in the basis $P$ gives the basis-independent identity

$$(\Gamma^{Y},\Gamma^{Z})\in\mathcal{K}_{W}(u)\quad\Longleftrightarrow\quad Y\Gamma^{Y}-\Gamma^{Z}Z=0.$$

Indeed, the $\alpha\alpha$ and $\alpha\beta$ blocks of $\widetilde{\Gamma}^{Y}$ and the $\beta\gamma$ and $\gamma\gamma$ blocks of $\widetilde{\Gamma}^{Z}$ vanish by invertibility of the nonzero spectral blocks. For $i\in\alpha$ and $j\in\gamma$, the remaining relation is $\lambda_{i}(\mathcal{E}(u))\widetilde{\Gamma}^{Y}_{ij}-\lambda_{j}(\mathcal{E}(u))\widetilde{\Gamma}^{Z}_{ij}=0$, which gives the $\alpha\gamma$ condition by (5). A simultaneous rotation of the positive and negative eigenspaces gives a geometric interpretation of this coupling in dimension two.

###### Example 1 (Coupled normals at a strictly complementary pair)

Let $n=2$ and set

$$Y_{0}=\begin{pmatrix}1&0\\ 0&0\end{pmatrix},\qquad Z_{0}=-\begin{pmatrix}0&0\\ 0&1\end{pmatrix},\qquad W=\begin{pmatrix}0&1\\ 1&0\end{pmatrix}.$$

The pair $u_{0}=(Y_{0},Z_{0})$ is strictly complementary since $Y_{0}-Z_{0}=I_{2}$. With $p_{\theta}=(\cos\theta,\sin\theta)^{\top}$ and $q_{\theta}=(-\sin\theta,\cos\theta)^{\top}$, every feasible pair near $u_{0}$ has the form $(ap_{\theta}p_{\theta}^{\top},-bq_{\theta}q_{\theta}^{\top})$ for $a,b>0$. Differentiating this local parameterization at $(a,b,\theta)=(1,1,0)$ gives

$$T_{\Omega}(u_{0})=\operatorname{span}\{(Y_{0},0),(0,Z_{0}),(W,W)\}.$$

Orthogonality to the rotation direction $(W,W)$ imposes $\Gamma^{Y}_{12}+\Gamma^{Z}_{12}=0$ on each normal pair. Taking the orthogonal complement of the tangent space of this local manifold gives

$$\widehat{N}_{\Omega}(u_{0})=N^{\operatorname{lim}}_{\Omega}(u_{0})=\left\{\left(\begin{pmatrix}0&r\\ r&s\end{pmatrix},\begin{pmatrix}t&-r\\ -r&0\end{pmatrix}\right):r,s,t\in\mathbb{R}\right\}.$$

To compute the finite multiplier image at the same pair, write the scalar representation in its general form $\Omega=F^{-1}(D)$, where $F(Y,Z)=(Y,Z,\langle Y,Z\rangle)$ and $D=\mathbb{S}^{n}_{+}\times\mathbb{S}^{n}_{-}\times\mathbb{R}_{+}$. On $\mathbb{S}^{n}_{+}\times\mathbb{S}^{n}_{-}$, the inner product $\langle Y,Z\rangle$ is nonpositive and vanishes exactly when $YZ=0$. At $u=(Y,Z)\in\Omega$, the finite multiplier image is

$$\displaystyle\mathcal{N}^{\mathrm{img}}(Y,Z) \displaystyle:=F^{\prime}(u)^{*}N_{D}(F(u))$$

$$\displaystyle=\bigl(N_{\mathbb{S}^{n}_{+}}(Y)\times N_{\mathbb{S}^{n}_{-}}(Z)\bigr)+\mathbb{R}_{-}(Z,Y)\subseteq\widehat{N}_{\Omega}(u).$$

For $u+(\Delta Y,\Delta Z)\in\Omega$, orthogonality at both feasible pairs gives $\langle Z,\Delta Y\rangle+\langle Y,\Delta Z\rangle=-\langle\Delta Y,\Delta Z\rangle=O(\|(\Delta Y,\Delta Z)\|^{2})$. Together with the two cone-normal inequalities, this proves the inclusion in (9).

At $u_{0}$, the two cone normals are $N_{\mathbb{S}^{n}_{+}}(Y_{0})=\mathbb{R}_{+}Z_{0}$ and $N_{\mathbb{S}^{n}_{-}}(Z_{0})=\mathbb{R}_{+}Y_{0}$. Hence the finite multiplier image consists of the diagonal pairs

$$\mathcal{N}^{\mathrm{img}}(Y_{0},Z_{0})=\{(sZ_{0},tY_{0}):s,t\in\mathbb{R}\}.$$

The scalar equality $\langle Y,Z\rangle=0$ gives the same image at $u_{0}$. The off-diagonal pair $\xi_{0}=(W,-W)$ belongs to the normal space in (7) and is orthogonal to this multiplier image. Since $\|\xi_{0}\|=2$, the two distances are

$$\operatorname{dist}\bigl(\xi_{0},N^{\operatorname{lim}}_{\Omega}(u_{0})\bigr)=0,\qquad\operatorname{dist}\bigl(\xi_{0},\mathcal{N}^{\mathrm{img}}(Y_{0},Z_{0})\bigr)=2.$$

A path with derivative $\xi_{0}$ illustrates the local scaling of the scalar orthogonality residual. Consider the positive and negative semidefinite matrices

$$Y(t)=\begin{pmatrix}1&t\\ t&t^{2}\end{pmatrix},\qquad Z(t)=-\begin{pmatrix}t^{2}&t\\ t&1\end{pmatrix}.$$

Along this path, $|\langle Y(t),Z(t)\rangle|=4t^{2}$. Since $(Y^{\prime}(0),Z^{\prime}(0))=\xi_{0}$ is normal to the local manifold at $u_{0}$ and has norm $2$, the distance to $\Omega$ satisfies $\operatorname{dist}((Y(t),Z(t)),\Omega)=2|t|+o(|t|)$ as $t\to 0$.

In Example 1, the common kernel is trivial and the $\alpha\gamma$ coupling is already present. When $Y$ and $Z$ have a nontrivial common kernel, the conditions on the $\beta\beta$ blocks distinguish the following spectral multiplier sets Ding et al. (2014).

###### Definition 2 (Spectral multiplier sets)

For $u\in\Omega$, define

$$\displaystyle\mathcal{K}_{S}(u) \displaystyle:=\{(\Gamma^{Y},\Gamma^{Z})\in\mathcal{K}_{W}(u):\widetilde{\Gamma}^{Y}_{\beta\beta}\preceq 0,\ \widetilde{\Gamma}^{Z}_{\beta\beta}\succeq 0\},$$

$$\displaystyle\mathcal{K}_{M}(u) \displaystyle:=N^{\operatorname{lim}}_{\Omega}(u),$$

$$\displaystyle\mathcal{K}_{C}(u) \displaystyle:=\{(\Gamma^{Y},\Gamma^{Z})\in\mathcal{K}_{W}(u):\langle\widetilde{\Gamma}^{Y}_{\beta\beta},\widetilde{\Gamma}^{Z}_{\beta\beta}\rangle\leq 0\}.$$

Appendix A recalls the full spectral characterization of $\mathcal{K}_{M}(u)$.

These sets satisfy

$$\mathcal{K}_{S}(u)=\widehat{N}_{\Omega}(u)\subseteq\mathcal{K}_{M}(u)\subseteq\mathcal{K}_{C}(u)\subseteq\mathcal{K}_{W}(u),\qquad\operatorname{span}\widehat{N}_{\Omega}(u)=\operatorname{span}N^{\operatorname{lim}}_{\Omega}(u)=\mathcal{K}_{W}(u).$$

The span identities follow from the inclusion chain and the fact that every symmetric $\beta\beta$ block is a difference of two positive semidefinite matrices. The remaining block relations are homogeneous and independent of the $\beta\beta$ blocks.

### 2.2 Stationarity and asymptotic stationarity

Using the spectral multiplier sets introduced above and the stationarity framework of Ding et al. (2014), we define the S-, M-, C-, and W-stationarity conditions and describe their relationships.

###### Definition 3 (M-stationarity for the SDCMPCC)

A feasible point $\bar{w}\in\mathcal{F}$, with $\bar{u}=(G(\bar{w}),H(\bar{w}))$, is M-stationary if there exist $\lambda\in\mathbb{R}^{p}$, $\mu\in\mathbb{R}^{q}$, and $\Gamma^{Y},\Gamma^{Z}\in\mathbb{S}^{n}$ such that

$$0=\nabla f(\bar{w})+g^{\prime}(\bar{w})^{*}\lambda+h^{\prime}(\bar{w})^{*}\mu+G^{\prime}(\bar{w})^{*}\Gamma^{Y}+H^{\prime}(\bar{w})^{*}\Gamma^{Z},$$

$$\lambda\geq 0,\qquad\langle\lambda,g(\bar{w})\rangle=0,$$

and

$$(\Gamma^{Y},\Gamma^{Z})\in\mathcal{K}_{M}(\bar{u}).$$

For (2), M-stationarity at $(\bar{w},\bar{u})\in\widetilde{\mathcal{F}}$ involves additional linking multipliers $M^{G},M^{H}\in\mathbb{S}^{n}$ satisfying

$$0=\nabla f(\bar{w})+g^{\prime}(\bar{w})^{*}\lambda+h^{\prime}(\bar{w})^{*}\mu+G^{\prime}(\bar{w})^{*}M^{G}+H^{\prime}(\bar{w})^{*}M^{H},$$

$$M^{G}=\Gamma^{Y},\qquad M^{H}=\Gamma^{Z},$$

together with (12)–(13).

The following equivalence allows stationarity results for the slack reformulation to be transferred to the original problem.

###### Proposition 1 (Equivalence of M-stationarity)

For $\bar{w}\in\mathcal{F}$ and $\bar{u}=(G(\bar{w}),H(\bar{w}))$, $\bar{w}$ is M-stationary for (1) if and only if $(\bar{w},\bar{u})$ is M-stationary for (2).

###### Proof

Eliminating $M^{G},M^{H}$ from (14)–(15) yields (11). Conversely, setting $M^{G}=\Gamma^{Y}$ and $M^{H}=\Gamma^{Z}$ gives the M-stationarity conditions for (2).

Replacing $\mathcal{K}_{M}$ in (13) by $\mathcal{K}_{S}$, $\mathcal{K}_{C}$, or $\mathcal{K}_{W}$ defines S-, C-, or W-stationarity, respectively. The inclusions among these multiplier sets yield

$$\text{S-stationarity}\ \Longrightarrow\ \text{M-stationarity}\ \Longrightarrow\ \text{C-stationarity}\ \Longrightarrow\ \text{W-stationarity}$$

We next specialize the asymptotic stationarity and regularity framework of (Jia et al., 2023, Section 2.2) to the slack reformulation (2). Define the multiplier image

$$\mathcal{M}(w,u,z):=\Psi^{\prime}(w,u)^{*}N_{C}(\Psi(w,u)-z)+(\{0\}\times N^{\operatorname{lim}}_{\Omega}(u)),$$

where $w\in\mathcal{Z}$, $u\in\mathcal{U}$, and $z\in\mathbb{R}^{p}\times\mathbb{R}^{q}\times\mathbb{S}^{n}\times\mathbb{S}^{n}$. Since $\nabla\varphi(w,u)=(\nabla f(w),0,0)$ and $N^{\operatorname{lim}}_{\mathcal{Z}\times\Omega}(w,u)=\{0\}\times N^{\operatorname{lim}}_{\Omega}(u)$, exact M-stationarity is

$$0\in\nabla\varphi(\bar{w},\bar{u})+\mathcal{M}(\bar{w},\bar{u},0).$$

###### Definition 4 (AM-stationarity and AM-regularity)

Let $(\bar{w},\bar{u})\in\widetilde{\mathcal{F}}$.

- (i) The point is asymptotically M-stationary (AM-stationary) if there exist $(w^{k},u^{k})\to(\bar{w},\bar{u})$, $z^{k}\to 0$, and $e^{k}\to 0$ with $e^{k}\in\nabla\varphi(w^{k},u^{k})+\mathcal{M}(w^{k},u^{k},z^{k})$ for every $k$.

- (ii) Problem (2) is AM-regular at this point if

  $$\operatorname*{Limsup}_{(w,u,z)\to(\bar{w},\bar{u},0)}\mathcal{M}(w,u,z)\subseteq\mathcal{M}(\bar{w},\bar{u},0).$$

Condition (i) requires $u^{k}\in\Omega$ and $\Psi(w^{k},u^{k})-z^{k}\in C$, while $(w^{k},u^{k})$ need not be feasible for (2). AM-regularity ensures the outer semicontinuity of the multiplier image, under which AM-stationarity implies M-stationarity.

### 2.3 Active-set SDCMPCC-LICQ

To establish AM-regularity for the slack reformulation, we adapt the spectral SDCMPCC-LICQ condition in (Ding et al., 2014, Theorem 6.1(ii)) to the active inequality constraints and derive an equivalent local uniform estimate.

For $\Upsilon=(\lambda,\mu,M^{G},M^{H})$ and $\Gamma=(\Gamma^{Y},\Gamma^{Z})$, define

$$\mathcal{J}_{w}(\Upsilon,\Gamma):=\Psi^{\prime}(w,u)^{*}\Upsilon+(0,\Gamma)=\begin{pmatrix}g^{\prime}(w)^{*}\lambda+h^{\prime}(w)^{*}\mu+G^{\prime}(w)^{*}M^{G}+H^{\prime}(w)^{*}M^{H}\\ -M^{G}+\Gamma^{Y}\\ -M^{H}+\Gamma^{Z}\end{pmatrix}.$$

Call $(w,u,z)$ admissible if $u\in\Omega$ and $s:=\Psi(w,u)-z\in C$. For such a triple, set $\mathcal{I}(s_{g}):=\{i:(s_{g})_{i}=0\}$ and

$$\mathfrak{L}(w,u,z):=\operatorname{span}N_{C}(s)\times\mathcal{K}_{W}(u).$$

###### Lemma 1 (Closedness of the linearized multiplier space)

For an admissible triple with $u=(Y,Z)$,

$$\mathfrak{L}(w,u,z)=\{(\lambda,\mu,M^{G},M^{H},\Gamma^{Y},\Gamma^{Z}):\operatorname{Diag}(s_{g})\lambda=0,\quad Y\Gamma^{Y}-\Gamma^{Z}Z=0\}.$$

The mapping $\mathfrak{L}$ has a closed graph on admissible triples.

###### Proof

The activity condition is exactly $\operatorname{Diag}(s_{g})\lambda=0$, and (6) gives the spectral condition. These equalities are preserved under limits, as is admissibility by continuity of $\Psi$ and closedness of $C$ and $\Omega$.

###### Definition 5 (Active-set SDCMPCC-LICQ)

Active-set SDCMPCC-LICQ holds at $(\bar{w},\bar{u})\in\widetilde{\mathcal{F}}$ if $\ker\mathcal{J}_{\bar{w}}\cap\mathfrak{L}(\bar{w},\bar{u},0)=\{0\}$.

###### Proposition 2 (Reduced and uniform characterizations of LICQ)

For $(\bar{w},\bar{u})\in\widetilde{\mathcal{F}}$, with $\bar{u}=(\bar{Y},\bar{Z})$, the following are equivalent:

- (i) Active-set SDCMPCC-LICQ holds at $(\bar{w},\bar{u})$.

- (ii) The only tuple $(\lambda,\mu,\Gamma^{Y},\Gamma^{Z})$ satisfying

  $$\displaystyle g^{\prime}(\bar{w})^{*}\lambda+h^{\prime}(\bar{w})^{*}\mu+G^{\prime}(\bar{w})^{*}\Gamma^{Y}+H^{\prime}(\bar{w})^{*}\Gamma^{Z} \displaystyle=0,$$

  $$\displaystyle\lambda_{i}=0\quad(i\notin\mathcal{I}(g(\bar{w}))),\qquad\bar{Y}\Gamma^{Y}-\Gamma^{Z}\bar{Z} \displaystyle=0$$

  is zero.

- (iii) There exist a neighborhood $\mathcal{N}$ of $(\bar{w},\bar{u},0)$ and $c>0$ such that

  $$\|\mathcal{J}_{w}t\|\geq c\|t\|\quad\text{for every admissible }(w,u,z)\in\mathcal{N},\quad t\in\mathfrak{L}(w,u,z).$$

###### Proof

The last two equations of $\mathcal{J}_{\bar{w}}t=0$ give $M^{G}=\Gamma^{Y}$ and $M^{H}=\Gamma^{Z}$; elimination proves (i)$\Leftrightarrow$(ii). If (iii) fails, choose admissible triples within $1/k$ of $(\bar{w},\bar{u},0)$ and nonzero tuples with $\|\mathcal{J}_{w^{k}}t^{k}\|<\|t^{k}\|/k$. Normalize them and pass to a convergent subsequence on the unit sphere. Lemma 1 and continuity of $\mathcal{J}_{w}$ give a unit tuple in $\ker\mathcal{J}_{\bar{w}}\cap\mathfrak{L}(\bar{w},\bar{u},0)$, contradicting (i). Conversely, (iii) applied at the base point implies (i).

###### Proposition 3 (AM-regularity under active-set SDCMPCC-LICQ)

If active-set SDCMPCC-LICQ holds at $(\bar{w},\bar{u})\in\widetilde{\mathcal{F}}$, then (2) is AM-regular there.

###### Proof

Let admissible triples $(w^{k},u^{k},z^{k})\to(\bar{w},\bar{u},0)$ and $v^{k}\in\mathcal{M}(w^{k},u^{k},z^{k})$ satisfy $v^{k}\to\bar{v}$. Choose representations $v^{k}=\mathcal{J}_{w^{k}}t^{k}$, where

$$t^{k}=(\Upsilon^{k},\Gamma^{k})\in N_{C}(\Psi(w^{k},u^{k})-z^{k})\times N^{\operatorname{lim}}_{\Omega}(u^{k})\subseteq\mathfrak{L}(w^{k},u^{k},z^{k}).$$

The uniform estimate (19) gives $c\|t^{k}\|\leq\|v^{k}\|$ for all sufficiently large $k$. Thus, after passing to a subsequence, $t^{k}\to(\bar{\Upsilon},\bar{\Gamma})$. By the closed-graph properties of the normal-cone mappings, $(\bar{\Upsilon},\bar{\Gamma})\in N_{C}(\Psi(\bar{w},\bar{u}))\times N_{\Omega}^{\lim}(\bar{u})$. Continuity then gives $\bar{v}=\mathcal{J}_{\bar{w}}(\bar{\Upsilon},\bar{\Gamma})\in\mathcal{M}(\bar{w},\bar{u},0)$.

###### Remark 1 (NNAMCQ and AM-regularity)

A weaker sufficient condition for AM-regularity is the absence of singular M-multipliers. Following (Ding et al., 2014, Definition 6.1), a nonzero tuple $(\lambda,\mu,\Gamma^{Y},\Gamma^{Z})$ is called a *singular M-multiplier* for (1) at $\bar{w}\in\mathcal{F}$ if

$$\displaystyle g^{\prime}(\bar{w})^{*}\lambda+h^{\prime}(\bar{w})^{*}\mu+G^{\prime}(\bar{w})^{*}\Gamma^{Y}+H^{\prime}(\bar{w})^{*}\Gamma^{Z} \displaystyle=0,$$

$$\displaystyle\lambda\in N_{\mathbb{R}_{-}^{p}}(g(\bar{w})),\qquad(\Gamma^{Y},\Gamma^{Z}) \displaystyle\in N^{\operatorname{lim}}_{\Omega}(\bar{u}),$$

where $\bar{u}=(G(\bar{w}),H(\bar{w}))$. The absence of such multipliers is equivalent to the no nonzero abnormal multiplier constraint qualification (NNAMCQ) for (2), since the linking multipliers satisfy $M^{G}=\Gamma^{Y}$ and $M^{H}=\Gamma^{Z}$.

Since

$$N_{C}(\Psi(\bar{w},\bar{u}))\times N^{\operatorname{lim}}_{\Omega}(\bar{u})\subseteq\mathfrak{L}(\bar{w},\bar{u},0),$$

active-set SDCMPCC-LICQ implies NNAMCQ, which in turn implies AM-regularity by (Jia et al., 2023, Section 2.2, Eq. (2.2)).

The first implication is strict. Let $n=1$, $G(w)=w$, and $H(w)=-w$, with no other constraints. At the unique feasible point $w=0$, the homogeneous stationarity equation is $\Gamma^{Y}=\Gamma^{Z}$. While $\mathcal{K}_{W}(0,0)=\mathbb{R}^{2}$ admits the nonzero solution $(1,1)$, we have

$$\{(\Gamma^{Y},\Gamma^{Z})\in N^{\operatorname{lim}}_{\Omega}(0,0):\Gamma^{Y}=\Gamma^{Z}\}=\{(0,0)\}.$$

Hence, active-set SDCMPCC-LICQ fails, whereas NNAMCQ holds.

###### Remark 2 (Scalar complementarity specialization)

For $\Omega_{\mathrm{cc}}=\operatorname{gph}N_{\mathbb{R}_{+}^{m}}$, write $y=G(w)$ and $\zeta=-H(w)$. The usual nonnegative pair $(y,\zeta)$ defines $I^{+0},I^{0+},I^{00}$, and

$$\mathcal{K}_{W}^{\mathrm{cc}}(y,-\zeta)=\{(\Gamma^{Y},\Gamma^{Z}):\Gamma_{i}^{Y}=0\ (i\in I^{+0}),\ \Gamma_{i}^{Z}=0\ (i\in I^{0+})\}.$$

In this scalar setting, the active-set SDCMPCC-LICQ reduces to the classical MPCC-LICQ (Anitescu et al., 2007, Definition 2), with $\Gamma^{Z}$ corresponding to $H=-\zeta$. However, diagonal-valued maps into the full matrix cone need not yield the same LICQ, since off-diagonal multipliers remain admissible.

## 3 Structure-preserving augmented Lagrangian method

SPALM penalizes the smooth constraints of (2) and retains $\Omega$ explicitly. We separate feasibility of accumulation points from their AM-stationarity; AM-regularity then gives M-stationarity.

### 3.1 Augmented Lagrangian function

Following the partial-penalization strategy in Guo and Deng (2022); Jia et al. (2023), we incorporate $\Psi(x)\in C$ into the objective and retain $x\in\mathcal{Z}\times\Omega$.

For $\rho>0$ and $\Upsilon=(\lambda,\mu,M^{G},M^{H})$, define the augmented Lagrangian function by

$$\mathcal{L}_{\rho}(x;\Upsilon):=\varphi(x)+\frac{\rho}{2}\operatorname{dist}^{2}\left(\Psi(x)+\frac{\Upsilon}{\rho},C\right).$$

Using the product structure of $C$, we obtain the following expression in $x=(w,Y,Z)$:

$$\displaystyle\mathcal{L}_{\rho}(w,Y,Z;\lambda,\mu,M^{G},M^{H})={} \displaystyle f(w)+\frac{\rho}{2}\left\|\left(g(w)+\frac{\lambda}{\rho}\right)_{+}\right\|^{2}+\frac{\rho}{2}\left\|h(w)+\frac{\mu}{\rho}\right\|^{2}$$

$$\displaystyle+\frac{\rho}{2}\left\|G(w)-Y+\frac{M^{G}}{\rho}\right\|_{F}^{2}+\frac{\rho}{2}\left\|H(w)-Z+\frac{M^{H}}{\rho}\right\|_{F}^{2}.$$

At the $k$-th outer iteration, let $\bar{\Upsilon}^{k}:=(\bar{\lambda}^{k},\bar{\mu}^{k},\bar{M}^{G,k},\bar{M}^{H,k})$ be the safeguarded multiplier vector, and define

$$L_{k}(x):=\mathcal{L}_{\rho_{k}}(x;\bar{\Upsilon}^{k}).$$

The corresponding augmented Lagrangian subproblem is

$$\min_{x\in\mathcal{Z}\times\Omega}\ L_{k}(x).$$

Step 3 below requires approximate M-stationarity for this subproblem.

### 3.2 SPALM for SDCMPCCs

The penalty update and stopping test use a common feasibility measure. For $x=(w,u)$, with $u=(Y,Z)$, $\lambda\in\mathbb{R}^{p}$, and $\rho>0$, define

$$\mathcal{V}_{\rho}(x;\lambda):=\max\Bigg\{\left\|g(w)-\Pi_{\mathbb{R}_{-}^{p}}\left(g(w)+\frac{\lambda}{\rho}\right)\right\|,\|h(w)\|,\|G(w)-Y\|_{F},\|H(w)-Z\|_{F}\Bigg\}.$$

This projection-based measure bounds the perturbation in the smooth constraints and in the normal-cone relation for the updated multipliers, as shown below. The first term vanishes when the inequality constraints and the corresponding multiplier conditions are satisfied.

#### Feasible-reference comparison.

When a fixed feasible point $x^{\mathrm{ref}}=(w^{\mathrm{ref}},u^{\mathrm{ref}})$ of (2) is available, we use the following optional rule in Step 3:

$$x^{k,0}\in\operatorname*{arg\,min}_{x\in\{x^{k},x^{\mathrm{ref}}\}}L_{k}(x),\qquad L_{k}(x^{k+1})\leq L_{k}(x^{k,0}).$$

The reference point remains fixed across outer iterations, and both AL values are evaluated with the current parameters $(\rho_{k},\bar{\Upsilon}^{k})$. Accepted inner descent ensures the second inequality in (23).

Algorithm 1 Structure-preserving augmented Lagrangian method (SPALM)

An initial point $x^{0}=(w^{0},u^{0})\in\mathcal{Z}\times\Omega$, with $u^{0}=(Y^{0},Z^{0})$; initial multipliers $\Upsilon^{0}=(\lambda^{0},\mu^{0},M^{G,0},M^{H,0})$; a penalty parameter $\rho_{0}>0$; parameters $\beta_{\rho}>1$ and $\eta\in(0,1)$; safeguards $\lambda_{\max}>0$, $\mu_{\min}<\mu_{\max}$, $M_{\max}^{G}>0$, and $M_{\max}^{H}>0$; a feasibility tolerance $\varepsilon_{\mathrm{feas}}>0$; a stationarity tolerance $\varepsilon_{\mathrm{stat}}>0$; and a nonincreasing positive sequence $\{\nu_{k}\}$ satisfying $\nu_{k}\to 0$.

A computed iterate $x^{k}=(w^{k},u^{k})$, with $u^{k}=(Y^{k},Z^{k})$, its updated multipliers $\Upsilon^{k}$, and a normal certificate for the slack stationarity test.

Set $k=0$ and $V_{0}:=\mathcal{V}_{\rho_{0}}(x^{0};0)$.

Step 1: feasibility and stationarity termination test.

If $k\geq 1$ and

$$V_{k}\leq\varepsilon_{\mathrm{feas}},\hskip 17.00024pt\left\|\nabla_{w}L_{k-1}(x^{k})\right\|\leq\varepsilon_{\mathrm{stat}},\hskip 17.00024pt\operatorname{dist}\left(-\nabla_{u}L_{k-1}(x^{k}),N_{\Omega}^{\lim}(u^{k})\right)\leq\varepsilon_{\mathrm{stat}},$$

output $x^{k}$ and $\Upsilon^{k}$, retain a normal certificate for the slack test, and terminate.

Step 2: safeguard the multipliers.

Project the vector multipliers onto their prescribed boxes and the matrix multipliers onto Frobenius balls:

$$\bar{\lambda}^{k}:=\Pi_{[0,\lambda_{\max}]^{p}}(\lambda^{k}),\hskip 17.00024pt\bar{\mu}^{k}:=\Pi_{[\mu_{\min},\mu_{\max}]^{q}}(\mu^{k}).$$

$$\bar{M}^{G,k}:=\frac{M^{G,k}}{\max\{1,\|M^{G,k}\|_{F}/M^{G}_{\max}\}},\hskip 17.00024pt\bar{M}^{H,k}:=\frac{M^{H,k}}{\max\{1,\|M^{H,k}\|_{F}/M^{H}_{\max}\}}.$$

Set $\bar{\Upsilon}^{k}:=(\bar{\lambda}^{k},\bar{\mu}^{k},\bar{M}^{G,k},\bar{M}^{H,k})$.

Step 3: approximately solve the AL subproblem.

If $x^{\mathrm{ref}}$ is supplied, use (23).

Compute $x^{k+1}=(w^{k+1},u^{k+1})\in\mathcal{Z}\times\Omega$, with $u^{k+1}=(Y^{k+1},Z^{k+1})$ such that

$$\left\|\nabla_{w}L_{k}(x^{k+1})\right\|\leq\nu_{k+1},\hskip 17.00024pt\operatorname{dist}\left(-\nabla_{u}L_{k}(x^{k+1}),N_{\Omega}^{\lim}(u^{k+1})\right)\leq\nu_{k+1}.$$

Step 4: update the multipliers.

Set

$$\lambda^{k+1}:=\left(\bar{\lambda}^{k}+\rho_{k}g(w^{k+1})\right)_{+},\hskip 17.00024pt\mu^{k+1}:=\bar{\mu}^{k}+\rho_{k}h(w^{k+1}),$$

$$M^{G,k+1}:=\bar{M}^{G,k}+\rho_{k}\bigl(G(w^{k+1})-Y^{k+1}\bigr),\hskip 17.00024ptM^{H,k+1}:=\bar{M}^{H,k}+\rho_{k}\bigl(H(w^{k+1})-Z^{k+1}\bigr).$$

Step 5: compute the new feasibility measure.

Set

$$V_{k+1}:=\mathcal{V}_{\rho_{k}}(x^{k+1};\bar{\lambda}^{k}).$$

Step 6: update the penalty parameter.

Set

$$\rho_{k+1}:=\begin{cases}\rho_{k},&\text{if }V_{k+1}\leq\eta V_{k},\\[2.84526pt] \beta_{\rho}\rho_{k},&\text{otherwise}.\end{cases}$$

Set $k\leftarrow k+1$ and return to Step 1.

Multiplier relations. The safeguards give $M_{\mathrm{saf}}:=\sup_{k}\|\bar{\Upsilon}^{k}\|<\infty$, while the updated multipliers $\Upsilon^{k+1}$ may be unbounded. To express the multiplier update and the subproblem gradient, define

$$z^{k+1}:=\Psi(x^{k+1})-\Pi_{C}\left(\Psi(x^{k+1})+\frac{\bar{\Upsilon}^{k}}{\rho_{k}}\right).$$

Projection optimality and the multiplier update give

$$\Upsilon^{k+1}=\bar{\Upsilon}^{k}+\rho_{k}z^{k+1}\in N_{C}\bigl(\Psi(x^{k+1})-z^{k+1}\bigr).$$

Differentiating the squared-distance expression for $L_{k}$ gives

$$\nabla L_{k}(x^{k+1})=\nabla\varphi(x^{k+1})+\Psi^{\prime}(x^{k+1})^{*}\Upsilon^{k+1}.$$

In particular, $\nabla_{u}L_{k}(x^{k+1})=-(M^{G,k+1},M^{H,k+1})$, so the slack test in Step 3 measures the distance of the updated linking multipliers to $N^{\operatorname{lim}}_{\Omega}(u^{k+1})$.

Perturbation bounds. The four blocks of $z^{k+1}$ are the residuals in (22); hence

$$V_{k+1}\leq\|z^{k+1}\|\leq 2V_{k+1},\qquad\operatorname{dist}\bigl(\Psi(x^{k+1}),C\bigr)\leq\|z^{k+1}\|.$$

Since projection onto $C$ does not increase distances, we also obtain

$$\|z^{k+1}\|\leq\operatorname{dist}\bigl(\Psi(x^{k+1}),C\bigr)+\frac{\|\bar{\Upsilon}^{k}\|}{\rho_{k}}\leq\operatorname{dist}\bigl(\Psi(x^{k+1}),C\bigr)+\frac{M_{\mathrm{saf}}}{\rho_{k}}.$$

Termination and error bounds. Suppose that Step 1 terminates at $x^{k}$. Choose $\Gamma^{k}\in N^{\operatorname{lim}}_{\Omega}(u^{k})$ satisfying $\|\nabla_{u}L_{k-1}(x^{k})+\Gamma^{k}\|\leq\varepsilon_{\mathrm{stat}}$; such a normal exists because $N^{\operatorname{lim}}_{\Omega}(u^{k})$ is nonempty and closed. A retained inner normal with residual at most $\nu_{k}$ can be reused when $\nu_{k}\leq\varepsilon_{\mathrm{stat}}$; cf. (Jia et al., 2023, equations (4.4)–(4.5)). With $z^{k}$ defined by (24) and $e^{k}:=\nabla L_{k-1}(x^{k})+(0,\Gamma^{k})$, the projection and gradient identities, together with the stopping test, give

$$\begin{gathered}x^{k}\in\mathcal{Z}\times\Omega,\qquad\Psi(x^{k})-z^{k}\in C,\\ \Upsilon^{k}\in N_{C}\bigl(\Psi(x^{k})-z^{k}\bigr),\qquad\Gamma^{k}\in N^{\operatorname{lim}}_{\Omega}(u^{k}),\\ e^{k}=\nabla\varphi(x^{k})+\Psi^{\prime}(x^{k})^{*}\Upsilon^{k}+(0,\Gamma^{k}),\\ \|z^{k}\|\leq 2\varepsilon_{\mathrm{feas}},\qquad\|e^{k}\|\leq\sqrt{2}\,\varepsilon_{\mathrm{stat}}.\end{gathered}$$

Thus the returned point satisfies the perturbed M-stationarity system (29) with the stated residual bounds. For the inequality block $z_{g}^{k}$, the normal relation yields $\lambda_{i}^{k}g_{i}(w^{k})=\lambda_{i}^{k}z_{g,i}^{k}$ for $i=1,\ldots,p$, so bounds on the unperturbed complementarity products also depend on the magnitudes of the updated multipliers.

### 3.3 Global convergence analysis

We first establish sufficient conditions for feasibility of accumulation points and then analyze their AM- and M-stationarity. For the slack reformulation (2), the objective is $\varphi(x)=f(w)$, the smooth constraint mapping is $\Psi$, and the retained set is $\mathcal{Z}\times\Omega$.

Jia et al. (Jia et al., 2023, Proposition 4.1) gave sufficient conditions for feasibility of accumulation points. Our feasibility measure (22) uses the maximum of the four residual block norms. In view of the norm equivalence in (27), their result yields the following proposition.

###### Proposition 4 (Feasibility of accumulation points)

Suppose that Algorithm 1 generates an infinite sequence $\{x^{k+1}\}$. If either of the following conditions holds, then every accumulation point of this sequence is feasible for (2):

- (i) The sequence $\{\rho_{k}\}$ is bounded.

- (ii) There exists $\bar{L}\in\mathbb{R}$ such that

  $$L_{k}(x^{k+1})\leq\bar{L}\qquad\text{for all }k.$$

The next lemma ensures condition *(ii)* by comparison with a fixed feasible reference point.

###### Lemma 2 (Uniform AL bound from a feasible reference point)

Let $x^{\mathrm{ref}}$ be feasible for (2). Suppose that $\rho_{k}\geq\rho_{0}>0$, $\|\bar{\Upsilon}^{k}\|\leq M_{\mathrm{saf}}$, and the returned points satisfy (23). Then

$$L_{k}(x^{k+1})\leq L_{k}(x^{\mathrm{ref}})\leq f(w^{\mathrm{ref}})+\frac{M_{\mathrm{saf}}^{2}}{2\rho_{0}}=:\bar{L}_{\mathrm{ref}}\qquad\text{for every }k.$$

###### Proof

Feasibility gives $\Psi(x^{\mathrm{ref}})\in C$, so

$$\operatorname{dist}\left(\Psi(x^{\mathrm{ref}})+\frac{\bar{\Upsilon}^{k}}{\rho_{k}},C\right)\leq\frac{\|\bar{\Upsilon}^{k}\|}{\rho_{k}}.$$

Substitution into the squared-distance definition of $L_{k}$ gives $L_{k}(x^{\mathrm{ref}})\leq f(w^{\mathrm{ref}})+\|\bar{\Upsilon}^{k}\|^{2}/(2\rho_{k})$. The initialization comparison and descent in (23) give $L_{k}(x^{k+1})\leq L_{k}(x^{\mathrm{ref}})$. The bounds on $\rho_{k}$ and $\bar{\Upsilon}^{k}$ yield (30).

Jia et al. (Jia et al., 2023, Theorem 4.3 and Corollary 4.4) established AM-stationarity of feasible accumulation points and M-stationarity under AM-regularity. In our algorithm, the two stationarity tests in Step 3 yield an overall stationarity error bounded by $\sqrt{2}\,\nu_{k+1}$. Applying their results, together with Proposition 4 and the regularity and stationarity equivalence results in Section 2, gives the following theorem.

###### Theorem 3.1 (AM- and M-stationarity of accumulation points)

Suppose that Algorithm 1 generates an infinite sequence $\{x^{k+1}\}$ and that $\nu_{k}\to 0$. Then the following statements hold:

- (i) Every feasible accumulation point of this sequence is AM-stationary for (2).

- (ii) Furthermore, if either condition *(i)* or *(ii)* in Proposition 4 holds, then every accumulation point of this sequence is feasible and AM-stationary for (2).

For any feasible accumulation point $\bar{x}=(\bar{w},\bar{u})$, if (2) is AM-regular at $\bar{x}$, then $\bar{x}$ is M-stationary for (2), and $\bar{w}$ is M-stationary for (1).

By Section 2.3, the AM-regularity required in the last assertion of Theorem 3.1 holds if (1) admits no singular M-multiplier at $\bar{w}$, in particular if active-set SDCMPCC-LICQ holds at $\bar{x}$.

Suppose that each Step 3 solve is completed and $\nu_{k}\to 0$. For a run continued with Step 1 omitted, the argument of (Jia et al., 2023, proof of Proposition 4.1(a) and discussion following Theorem 4.3), together with (27), gives $V_{k+1}\to 0$ if $\{\rho_{k}\}$ is bounded and $z^{k+1}\to_{\mathcal{K}}0$ along every subsequence $x^{k+1}\to_{\mathcal{K}}\bar{x}\in\widetilde{\mathcal{F}}$. Since $V_{k+1}\leq\|z^{k+1}\|$ and both stationarity residuals at $x^{k+1}$ are at most $\nu_{k+1}$, the test in Step 1 is satisfied after finitely many iterations for any positive stopping tolerances whenever $\{\rho_{k}\}$ is bounded or the iterates have a feasible accumulation point.

###### Corollary 1 (Local multiplier convergence)

Let $x^{j}=(w^{j},u^{j})\to\bar{x}=(\bar{w},\bar{u})\in\widetilde{\mathcal{F}}$, where active-set SDCMPCC-LICQ holds, and let $z^{j},e^{j}\to 0$. If $t^{j}\in N_{C}(\Psi(x^{j})-z^{j})\times N^{\operatorname{lim}}_{\Omega}(u^{j})$ satisfies $\mathcal{J}_{w^{j}}t^{j}=e^{j}-\nabla\varphi(x^{j})$, then $t^{j}$ converges to the unique M-stationarity multiplier tuple at $\bar{x}$.

###### Proof

The normal relations give $t^{j}\in\mathfrak{L}(w^{j},u^{j},z^{j})$, so (19) yields $c\|t^{j}\|\leq\|e^{j}\|+\|\nabla f(w^{j})\|$ for all sufficiently large $j$. By continuity and closedness of the normal-cone graphs, every cluster point is an M-stationarity multiplier tuple at $\bar{x}$. Any two such tuples differ by an element of $\ker\mathcal{J}_{\bar{w}}\cap\mathfrak{L}(\bar{w},\bar{u},0)=\{0\}$, proving convergence.

Along any subsequence converging to a feasible point satisfying active-set SDCMPCC-LICQ, Corollary 1 applies to the updated multipliers and any Step 3 normal witness. Indeed, (25) and (26) give the required relations for $t^{k+1}=(\Upsilon^{k+1},\Gamma^{k+1})$ with $e^{k+1}=\nabla L_{k}(x^{k+1})+(0,\Gamma^{k+1})$ and $\|e^{k+1}\|\leq\sqrt{2}\,\nu_{k+1}$.

###### Remark 3 (Comparison with Santos et al. Santos et al. (2026))

Both methods retain semidefinite complementarity and penalize smooth linking constraints. Santos et al. impose approximate KKT conditions for the scalar representation of semidefinite complementarity. Their Theorem 6.1 gives AW-stationarity at feasible limits and AC-stationarity under the additional coupling $\delta_{k}\leq\epsilon_{k}/(1+\gamma_{k})$ in their Assumption 6.1. SPALM instead tests the limiting-normal distance directly in Step 3.

The next two sections give verifiable block conditions and procedures for generating slack candidates.

## 4 An inexact proximal alternating framework with verifiable block conditions

We solve the augmented Lagrangian subproblem at each outer iteration by proximal alternating updates. The analysis concerns accepted iterates satisfying the prescribed descent and stationarity tests.

### 4.1 Proximal block subproblems and the shifted projection formula

Throughout this section, consider the subproblem at the $k$-th outer iteration and write $(\rho,\Upsilon):=(\rho_{k},\bar{\Upsilon}^{k})$. These parameters remain unchanged during the inner solve. Set

$$L_{\rho}(w,u):=\mathcal{L}_{\rho}(w,u;\Upsilon),$$

where the augmented Lagrangian is given in (20). The AL subproblem is

$$\min_{w\in\mathcal{Z},\;u\in\Omega}L_{\rho}(w,u).$$

For fixed $w$, define the unregularized slack center

$$c_{\rho}(w):=\left(G(w)+\frac{M^{G}}{\rho},H(w)+\frac{M^{H}}{\rho}\right)\in\mathcal{U}.$$

Up to a term independent of $u$, the slack-dependent part of $L_{\rho}(w,u)$ is $\frac{\rho}{2}\|u-c_{\rho}(w)\|^{2}$. Thus minimizing it over $\Omega$ is equivalent to projecting $c_{\rho}(w)$ onto $\Omega$.

To stabilize both block updates and obtain sufficient decrease, we introduce proximal regularization. For proximal parameters $a_{t}>0$ and $b_{t}>0$, define

$$\Theta^{t}(w):=L_{\rho}(w,u^{t})+\frac{a_{t}}{2}\left\lVert w-w^{t}\right\rVert^{2}$$

and

$$\Phi^{t}(u):=L_{\rho}(w^{t+1},u)+\frac{b_{t}}{2}\left\lVert u-u^{t}\right\rVert^{2},\qquad u\in\Omega.$$

Completing the square shows that $\Phi^{t}(u)$ differs from $\frac{\rho+b_{t}}{2}\|u-\widehat{c}^{t}\|^{2}$ by a term independent of $u$, where

$$\widehat{c}^{t}:=\frac{\rho c_{\rho}(w^{t+1})+b_{t}u^{t}}{\rho+b_{t}}.$$

Hence an exact proximal slack update satisfies

$$u_{\star}^{t+1}\in\operatorname*{argmin}_{u\in\Omega}\|u-\widehat{c}^{t}\|^{2}.$$

Since $\Omega$ is nonempty and closed, (34) has a solution. Every exact projection gives $\Phi^{t}(u_{\star}^{t+1})\leq\Phi^{t}(u^{t})$ and

$$-\nabla_{u}\Phi^{t}(u_{\star}^{t+1})=(\rho+b_{t})(\widehat{c}^{t}-u_{\star}^{t+1})\in\widehat{N}_{\Omega}(u_{\star}^{t+1})\subset N^{\operatorname{lim}}_{\Omega}(u_{\star}^{t+1}).$$

###### Lemma 3 (Lipschitz dependence of $\nabla_{w}L_{\rho}$ on slack variables)

Assume $f,g,h,G,H\in C^{1}$. For every bounded set $\mathcal{B}\subset\mathcal{Z}$, there exists $L_{wu}<\infty$ such that

$$\|\nabla_{w}L_{\rho}(w,u)-\nabla_{w}L_{\rho}(w,u^{\prime})\|\leq L_{wu}\|u-u^{\prime}\|\qquad\forall w\in\mathcal{B},\quad\forall u,u^{\prime}\in\mathcal{U}.$$

Here, for a linear operator $\mathcal{A}$ between finite-dimensional Euclidean spaces, $\left\lVert\mathcal{A}\right\rVert_{\mathrm{op}}$ denotes its induced operator norm. One may take

$$L_{wu}:=\sqrt{2}\rho\sup_{w\in\mathcal{B}}\max\{\left\lVert G^{\prime}(w)\right\rVert_{\mathrm{op}},\left\lVert H^{\prime}(w)\right\rVert_{\mathrm{op}}\}.$$

###### Proof

Differentiating (20) and subtracting at $u=(Y,Z)$ and $u^{\prime}=(Y^{\prime},Z^{\prime})$ gives

$$\displaystyle\nabla_{w}L_{\rho}(w,u)-\nabla_{w}L_{\rho}(w,u^{\prime})$$

$$\displaystyle=-\rho G^{\prime}(w)^{*}(Y-Y^{\prime})-\rho H^{\prime}(w)^{*}(Z-Z^{\prime}).$$

The triangle inequality, $\|Y-Y^{\prime}\|_{F}+\|Z-Z^{\prime}\|_{F}\leq\sqrt{2}\|u-u^{\prime}\|$, and boundedness of the continuous derivatives on $\overline{\mathcal{B}}$ prove the claim.

For later use, define the pointwise slack Lipschitz factor

$$L_{wu}(w):=\sqrt{2}\rho\max\left\{\left\lVert G^{\prime}(w)\right\rVert_{\mathrm{op}},\left\lVert H^{\prime}(w)\right\rVert_{\mathrm{op}}\right\}.$$

Then, at the $(t+1)$-st accepted iterate, we write $L_{wu}^{t+1}:=L_{wu}(w^{t+1})$.

For (85) and (89), $G(w)=X$ and $H(w)=-S$ act on separate components. The product norm in (36) therefore permits the smaller cross-Lipschitz constant $\rho$ in the subsequent residual bounds, in place of the generic factor $L_{wu}(w)$ defined above.

### 4.2 Verifiable block updates and accepted iterates

A trial point becomes an accepted iterate only after both block tests below pass.

Algorithm 2 Inexact proximal alternating framework with verifiable block conditions

An initial accepted point $x^{0}=(w^{0},u^{0})$ with $u^{0}\in\Omega$; positive proximal-parameter sequences $\{a_{t}\}$ and $\{b_{t}\}$; nonnegative tolerance sequences $\{\delta_{w}^{t}\}$ and $\{\delta_{u}^{t}\}$; a prescribed target $\nu>0$.

Accepted iterates $\{x^{t}\}$ satisfying the prescribed block conditions, together with normals $\Gamma^{t+1}\in N^{\operatorname{lim}}_{\Omega}(u^{t+1})$ certifying the slack residuals.

Set $t=0$.

Step 1: inexact proximal $w$-update.

Invoke a $w$-block oracle to generate trial points for the proximal objective $\Theta^{t}$ in (32).

Accept a trial point as $w^{t+1}$ only if

$$\Theta^{t}(w^{t+1})\leq\Theta^{t}(w^{t})$$

and

$$\left\lVert\nabla_{w}L_{\rho}(w^{t+1},u^{t})+a_{t}(w^{t+1}-w^{t})\right\rVert\leq\delta_{w}^{t}.$$

Step 2: inexact proximal slack update.

Invoke a $u$-block oracle to generate feasible trial points for the proximal objective $\Phi^{t}$ in (33).

Accept a trial point as $u^{t+1}\in\Omega$ only if

$$\Phi^{t}(u^{t+1})\leq\Phi^{t}(u^{t})$$

and

$$\operatorname{dist}\left(-\nabla_{u}\Phi^{t}(u^{t+1}),N^{\operatorname{lim}}_{\Omega}(u^{t+1})\right)\leq\delta_{u}^{t}.$$

Retain a normal $\Gamma^{t+1}\in N^{\operatorname{lim}}_{\Omega}(u^{t+1})$ such that $\|\nabla_{u}\Phi^{t}(u^{t+1})+\Gamma^{t+1}\|\leq\delta_{u}^{t}$. The computable sufficient test (82) supplies such a normal.

Step 3: iterate update.

Set $x^{t+1}:=(w^{t+1},u^{t+1})$. If $\widehat{\mathcal{R}}_{\rho}^{\,t+1}\leq\nu$, return this point and its normal. Otherwise increase $t$ and repeat.

The slack residual condition (40) is equivalently

$$\operatorname{dist}\left(-\nabla_{u}L_{\rho}(w^{t+1},u^{t+1})-b_{t}(u^{t+1}-u^{t}),N_{\Omega}^{\lim}(u^{t+1})\right)\leq\delta_{u}^{t}.$$

For example, L-BFGS with line search Liu and Nocedal (1989) can generate $w$-trials, and Section 5 supplies feasible slack trials. Budget exhaustion before acceptance is reported as *target not verified*.

For target $\nu>0$, the full-residual bound (51) is checked after both updates. Returning $x^{t+1}$ and its retained normal when $\widehat{\mathcal{R}}_{\rho}^{\,t+1}\leq\nu$ implies Step 3 of Algorithm 1. Conversely, its two componentwise tests only imply a combined residual at most $\sqrt{2}\nu$. Omitting the stopping test defines the infinite accepted sequences below.

Both the existence argument and the convergence analysis use the initial sublevel set

$$\mathcal{S}_{\rho}(x^{0}):=\{x\in\mathcal{Z}\times\Omega:L_{\rho}(x)\leq L_{\rho}(x^{0})\}.$$

If this set is bounded, it is compact, since $L_{\rho}$ is continuous and $\mathcal{Z}\times\Omega$ is closed. In particular, $L_{\rho}$ attains a finite minimum on it.

###### Proposition 5 (Existence of accepted block updates)

Assume that $f,g,h,G,H\in C^{1}$ and that $\mathcal{S}_{\rho}(x^{0})$ is bounded. At every accepted iterate $x^{t}$, and for any $a_{t},b_{t}>0$, exact minimizers

$$w_{\star}^{t+1}\in\operatorname*{arg\,min}_{w\in\mathcal{Z}}\Theta^{t}(w),\qquad u_{\star}^{t+1}\in\operatorname*{arg\,min}_{u\in\Omega}\Phi^{t}(u)$$

exist, where $w^{t+1}=w_{\star}^{t+1}$ is used to define $\Phi^{t}$. These minimizers satisfy the two block acceptance conditions with zero residuals.

###### Proof

The accepted descent conditions give $L_{\rho}(x^{t})\leq L_{\rho}(x^{0})$. The set $\{w:\Theta^{t}(w)\leq\Theta^{t}(w^{t})\}$ is nonempty and closed. Every point in this set satisfies

$$L_{\rho}(w,u^{t})\leq\Theta^{t}(w)\leq L_{\rho}(x^{t})\leq L_{\rho}(x^{0}),$$

so the set is bounded by the assumption on $\mathcal{S}_{\rho}(x^{0})$. Thus $\Theta^{t}$ attains a global minimum, and its gradient vanishes there. This gives (37) and (38) with zero residual. The projection representation (34) provides an exact slack update satisfying (39) and (40) with zero residual. Induction therefore gives accepted updates at every iteration when exact block minimizers are available.

### 4.3 Convergence and finite-accuracy guarantees for accepted sequences

We establish convergence and finite-accuracy guarantees using sufficient decrease and estimates of the full stationarity residual.

###### Lemma 4 (Sufficient decrease and vanishing steps)

Suppose that Algorithm 2 generates a finite or infinite accepted sequence $\{x^{t}=(w^{t},u^{t})\}$, with a constant $\underline{c}>0$ such that

$$a_{t}\geq\underline{c},\qquad b_{t}\geq\underline{c}\qquad\forall t.$$

Then every accepted transition satisfies

$$L_{\rho}(w^{t},u^{t})-L_{\rho}(w^{t+1},u^{t})\geq\frac{a_{t}}{2}\left\lVert w^{t+1}-w^{t}\right\rVert^{2},$$

and

$$L_{\rho}(w^{t+1},u^{t})-L_{\rho}(w^{t+1},u^{t+1})\geq\frac{b_{t}}{2}\left\lVert u^{t+1}-u^{t}\right\rVert^{2}.$$

Consequently,

$$L_{\rho}(x^{t})-L_{\rho}(x^{t+1})\geq\frac{\underline{c}}{2}\left\lVert x^{t+1}-x^{t}\right\rVert^{2}.$$

If $\mathcal{S}_{\rho}(x^{0})$ is bounded and the sequence is infinite, then

$$\sum_{t=0}^{\infty}\left\lVert x^{t+1}-x^{t}\right\rVert^{2}<\infty,$$

and hence

$$\left\lVert x^{t+1}-x^{t}\right\rVert\to 0.$$

In particular,

$$\left\lVert w^{t+1}-w^{t}\right\rVert\to 0,\qquad\left\lVert u^{t+1}-u^{t}\right\rVert\to 0.$$

###### Proof

Expanding (37) and (39) gives (43) and (44); adding them proves (45). All accepted points remain in $\mathcal{S}_{\rho}(x^{0})$. If this set is bounded, continuity gives a finite lower bound $m_{\rho}$ for $L_{\rho}$ there. Summation yields

$$\frac{\underline{c}}{2}\sum_{t=0}^{T}\|x^{t+1}-x^{t}\|^{2}\leq L_{\rho}(x^{0})-L_{\rho}(x^{T+1})\leq L_{\rho}(x^{0})-m_{\rho},$$

which proves square summability and (46).

For $x=(w,u)\in\mathcal{Z}\times\Omega$, define the full M-stationarity residual of the inner subproblem by

$$\mathcal{R}_{\rho}(x):=\left(\left\lVert\nabla_{w}L_{\rho}(w,u)\right\rVert^{2}+\operatorname{dist}^{2}\left(-\nabla_{u}L_{\rho}(w,u),N^{\operatorname{lim}}_{\Omega}(u)\right)\right)^{1/2}.$$

###### Lemma 5 (One-step residual bound and normal-certificate transfer)

Assume that $f,g,h,G,H\in C^{1}$. Let $x^{t}=(w^{t},u^{t})$ and $x^{t+1}=(w^{t+1},u^{t+1})$ be consecutive accepted iterates of Algorithm 2, with $a_{t},b_{t}>0$. Write

$$\Delta w^{t}:=w^{t+1}-w^{t},\qquad\Delta u^{t}:=u^{t+1}-u^{t}=(\Delta Y^{t},\Delta Z^{t}).$$

There exists $\Gamma^{t+1}\in N^{\operatorname{lim}}_{\Omega}(u^{t+1})$ such that the block errors

$$e_{w}^{t}:=\nabla_{w}L_{\rho}(w^{t+1},u^{t})+a_{t}\Delta w^{t},\qquad e_{u}^{t}:=\nabla_{u}\Phi^{t}(u^{t+1})+\Gamma^{t+1}$$

satisfy $\|e_{w}^{t}\|\leq\delta_{w}^{t}$ and $\|e_{u}^{t}\|\leq\delta_{u}^{t}$. For any such normal,

$$\displaystyle\nabla_{w}L_{\rho}(x^{t+1}) \displaystyle=e_{w}^{t}-a_{t}\Delta w^{t}-\rho G^{\prime}(w^{t+1})^{*}\Delta Y^{t}-\rho H^{\prime}(w^{t+1})^{*}\Delta Z^{t},$$

$$\displaystyle\nabla_{u}L_{\rho}(x^{t+1})+\Gamma^{t+1} \displaystyle=e_{u}^{t}-b_{t}\Delta u^{t}.$$

Consequently,

$$\|\nabla_{w}L_{\rho}(x^{t+1})\|\leq L_{wu}^{t+1}\|\Delta u^{t}\|+a_{t}\|\Delta w^{t}\|+\delta_{w}^{t}$$

and

$$\displaystyle\operatorname{dist}\bigl(-\nabla_{u}L_{\rho}(x^{t+1}),N^{\operatorname{lim}}_{\Omega}(u^{t+1})\bigr) \displaystyle\leq\|\nabla_{u}L_{\rho}(x^{t+1})+\Gamma^{t+1}\|$$

$$\displaystyle\leq b_{t}\|\Delta u^{t}\|+\delta_{u}^{t}.$$

Define the computable upper bound

$$\widehat{\mathcal{R}}_{\rho}^{\,t+1}:=\left[\bigl(L_{wu}^{t+1}\|\Delta u^{t}\|+a_{t}\|\Delta w^{t}\|+\delta_{w}^{t}\bigr)^{2}+\bigl(b_{t}\|\Delta u^{t}\|+\delta_{u}^{t}\bigr)^{2}\right]^{1/2}$$

and the full error vector

$$E^{t+1}:=\bigl(\nabla_{w}L_{\rho}(x^{t+1}),\nabla_{u}L_{\rho}(x^{t+1})+\Gamma^{t+1}\bigr).$$

Then

$$\mathcal{R}_{\rho}(x^{t+1})\leq\|E^{t+1}\|\leq\widehat{\mathcal{R}}_{\rho}^{\,t+1}.$$

###### Proof

The distance to the nonempty closed set $N^{\operatorname{lim}}_{\Omega}(u^{t+1})$ is attained; a normal retained from (82) also suffices. The definitions of $e_{w}^{t},e_{u}^{t}$ and (36) give (48). Taking norms and applying Lemma 3 proves the bounds. The same normal is used throughout; the proximal term $-b_{t}\Delta u^{t}$ is part of the error.

###### Theorem 4.1 (Residual convergence and M-stationarity)

Assume that $f,g,h,G,H\in C^{1}$, and that there exist constants $0<\underline{c}\leq\overline{c}<\infty$ such that

$$\underline{c}\leq a_{t},b_{t}\leq\overline{c}\qquad\text{for all }t.$$

Suppose that Algorithm 2 generates an infinite accepted sequence $\{x^{t}=(w^{t},u^{t})\}$, that $\mathcal{S}_{\rho}(x^{0})$ is bounded, and that $\delta_{w}^{t},\delta_{u}^{t}\to 0$. Then:

- (i) The accepted sequence $\{x^{t}\}$ is bounded.

- (ii) The computable upper bound and the full residual satisfy

  $$\widehat{\mathcal{R}}_{\rho}^{\,t+1}\to 0,\qquad\mathcal{R}_{\rho}(x^{t+1})\to 0.$$

- (iii) Every accumulation point $\bar{x}=(\bar{w},\bar{u})$ of $\{x^{t}\}$ is M-stationary for the AL subproblem (31); that is,

  $$\nabla_{w}L_{\rho}(\bar{w},\bar{u})=0,\qquad-\nabla_{u}L_{\rho}(\bar{w},\bar{u})\in N^{\operatorname{lim}}_{\Omega}(\bar{u}).$$

###### Proof

Lemma 4 places all accepted iterates in the compact set $\mathcal{S}_{\rho}(x^{0})$ and gives $\|x^{t+1}-x^{t}\|\to 0$. This proves (i). Continuity of $G^{\prime}$ and $H^{\prime}$ implies boundedness of $\{L_{wu}^{t+1}\}$. Together with the parameter bounds and vanishing block errors, (51) gives $\widehat{\mathcal{R}}_{\rho}^{\,t+1}\to 0$. Lemma 5 then proves (ii).

Let $x^{t_{j}}\to\bar{x}$. Vanishing steps give $x^{t_{j}+1}\to\bar{x}$, and closedness of $\Omega$ gives $\bar{u}\in\Omega$. Use the normals $\Gamma^{t_{j}+1}$ from Lemma 5. Since $\|E^{t_{j}+1}\|\to 0$, continuity of the two gradients yields

$$\nabla_{w}L_{\rho}(\bar{x})=0,\qquad\Gamma^{t_{j}+1}\to-\nabla_{u}L_{\rho}(\bar{x}).$$

The closed graph of the limiting normal-cone mapping implies $-\nabla_{u}L_{\rho}(\bar{x})\in N^{\operatorname{lim}}_{\Omega}(\bar{u})$, proving (iii).

Propositions 10 and 12 verify the sublevel-set boundedness assumption for our numerical models.

###### Corollary 2 (Finite-accuracy output)

Assume $C^{1}$ data, boundedness of $\mathcal{S}_{\rho}(x^{0})$, $0<\underline{c}\leq a_{t},b_{t}\leq\overline{c}<\infty$, and an infinite accepted sequence. Fix $\nu>0$. If either *(i)* $\delta_{w}^{t},\delta_{u}^{t}\to 0$, or *(ii)* $0\leq\delta_{w}^{t}\leq c_{w}\nu$, $0\leq\delta_{u}^{t}\leq c_{u}\nu$ with $\kappa:=\sqrt{c_{w}^{2}+c_{u}^{2}}<1$, then eventually

$$\mathcal{R}_{\rho}(x^{t+1})\leq\|E^{t+1}\|\leq\widehat{\mathcal{R}}_{\rho}^{\,t+1}<\nu.$$

For the AL subproblem at outer iteration $k$ with parameters $(\rho_{k},\bar{\Upsilon}^{k})$, choose $x^{k,0}\in\mathcal{Z}\times\Omega$, and impose the preceding assumptions on its initial sublevel set and accepted sequence. Denote its accepted iterates, retained normals and bounds by $x^{k,t}$, $\Gamma^{k,t+1}$ and $\widehat{\mathcal{R}}_{k}^{\,t+1}$. The initial point need not equal $x^{k}$, and the sublevel-set bound need not be uniform in $k$. If a feasible reference point is supplied, choose $x^{k,0}$ by (23). Lemma 4 then gives $L_{k}(x^{k,t})\leq L_{k}(x^{k,0})$ for every accepted iterate, so the returned point also satisfies the value comparison. Under either regime with target $\nu_{k+1}$, the index

$$t_{k}:=\min\{t\in\mathbb{N}_{0}:\widehat{\mathcal{R}}_{k}^{\,t+1}\leq\nu_{k+1}\}$$

is finite. Returning $x^{k+1}=x^{k,t_{k}+1}$ and $\Gamma^{k+1}=\Gamma^{k,t_{k}+1}\in N^{\operatorname{lim}}_{\Omega}(u^{k+1})$ gives

$$\|\bigl(\nabla_{w}L_{k}(x^{k+1}),\nabla_{u}L_{k}(x^{k+1})+\Gamma^{k+1}\bigr)\|\leq\nu_{k+1},$$

and hence both conditions in Step 3 of Algorithm 1.

###### Proof

In case *(i)*, apply Theorem 4.1. In case *(ii)*, Lemma 4 gives vanishing steps, while $L_{wu}^{t+1},a_{t},b_{t}$ are bounded. Thus (51) gives $\limsup_{t}\widehat{\mathcal{R}}_{\rho}^{\,t+1}\leq\kappa\nu<\nu$. The returned bound follows from Lemma 5 at that same point and normal.

For example, $c_{w}=c_{u}=1/2$ is valid. The retained normal can also be used in (29) when $\nu_{k+1}\leq\varepsilon_{\mathrm{stat}}$, or when its slack residual is directly verified against $\varepsilon_{\mathrm{stat}}$.

###### Corollary 3 (Explicit residual bounds in accepted iterations)

Assume that $f,g,h,G,H\in C^{1}$, that $\mathcal{S}_{\rho}(x^{0})$ is bounded, and that $0<\underline{c}\leq a_{t},b_{t}\leq\overline{c}<\infty$ for all accepted transitions. Let $\mathcal{B}_{\rho}$ be the projection of $\mathcal{S}_{\rho}(x^{0})$ onto the $w$-space, and define

$$\displaystyle m_{\rho} \displaystyle:=\min_{x\in\mathcal{S}_{\rho}(x^{0})}L_{\rho}(x), \displaystyle\Delta_{\rho} \displaystyle:=L_{\rho}(x^{0})-m_{\rho},$$

$$\displaystyle\overline{L}_{wu} \displaystyle:=\sup_{w\in\mathcal{B}_{\rho}}L_{wu}(w), \displaystyle K_{\rho} \displaystyle:=\sqrt{2\overline{c}^{\,2}+\overline{L}_{wu}^{\,2}}.$$

These constants are finite. For any $N\geq 1$ accepted transitions, put

$$\epsilon_{t}:=\sqrt{(\delta_{w}^{t})^{2}+(\delta_{u}^{t})^{2}},\qquad E_{N}:=\sum_{t=0}^{N-1}\epsilon_{t}^{2}.$$

Then

$$\min_{0\leq t<N}\bigl(\widehat{\mathcal{R}}_{\rho}^{\,t+1}\bigr)^{2}\leq\frac{4K_{\rho}^{2}\Delta_{\rho}/\underline{c}+2E_{N}}{N}.$$

In particular, along an infinite accepted sequence with $E_{\infty}:=\sum_{t=0}^{\infty}\epsilon_{t}^{2}<\infty$,

$$\min_{0\leq t<N}\widehat{\mathcal{R}}_{\rho}^{\,t+1}\leq\sqrt{\frac{4K_{\rho}^{2}\Delta_{\rho}/\underline{c}+2E_{\infty}}{N}}=O(N^{-1/2}).$$

If instead $\epsilon_{t}\leq\kappa\nu$ for a fixed $\nu>0$ and $0\leq\kappa<1$, then

$$\min_{0\leq t<N}\widehat{\mathcal{R}}_{\rho}^{\,t+1}\leq\kappa\nu+K_{\rho}\sqrt{\frac{2\Delta_{\rho}}{\underline{c}N}}.$$

The same upper bounds hold with $\mathcal{R}_{\rho}(x^{t+1})$ in place of $\widehat{\mathcal{R}}_{\rho}^{\,t+1}$.

###### Proof

Compactness of $\mathcal{S}_{\rho}(x^{0})$ and continuity of the data and their derivatives ensure finiteness of the constants. Let $s_{t}:=\|x^{t+1}-x^{t}\|$. By the product-norm triangle inequality in (51) and

$$\left\|\begin{pmatrix}a_{t}&L_{wu}^{t+1}\\ 0&b_{t}\end{pmatrix}\right\|_{\mathrm{op}}\leq\left\|\begin{pmatrix}a_{t}&L_{wu}^{t+1}\\ 0&b_{t}\end{pmatrix}\right\|_{F}\leq K_{\rho},$$

we obtain $\widehat{\mathcal{R}}_{\rho}^{\,t+1}\leq K_{\rho}s_{t}+\epsilon_{t}$. Summing the finite-transition decrease inequality (45) gives

$$\sum_{t=0}^{N-1}s_{t}^{2}\leq\frac{2\bigl(L_{\rho}(x^{0})-L_{\rho}(x^{N})\bigr)}{\underline{c}}\leq\frac{2\Delta_{\rho}}{\underline{c}}.$$

Squaring the pointwise residual bound, using $(p+q)^{2}\leq 2p^{2}+2q^{2}$, and averaging over $t=0,\ldots,N-1$ proves (55). The square-summable case follows by replacing $E_{N}$ with $E_{\infty}$. If $\epsilon_{t}\leq\kappa\nu$, choose an index minimizing $s_{t}$ to obtain

$$\min_{0\leq t<N}\widehat{\mathcal{R}}_{\rho}^{\,t+1}\leq\kappa\nu+K_{\rho}\min_{0\leq t<N}s_{t}\leq\kappa\nu+K_{\rho}\sqrt{\frac{2\Delta_{\rho}}{\underline{c}N}}.$$

Finally, Lemma 5 gives the bounds for $\mathcal{R}_{\rho}$.

Under the fixed-accuracy allocation in Corollary 2, (56) guarantees a point with $\widehat{\mathcal{R}}_{\rho}^{\,t+1}<\nu$ among the first $N$ accepted transitions whenever

$$N>B_{\nu}:=\frac{2K_{\rho}^{2}\Delta_{\rho}}{\underline{c}(1-\kappa)^{2}\nu^{2}}.$$

Thus $\lfloor B_{\nu}\rfloor+1$ is a sufficient number of accepted transitions for the first tolerance hit.

A known lower bound for $L_{\rho}$ on $\mathcal{S}_{\rho}(x^{0})$ may replace $m_{\rho}$ in these estimates. Usable bounds for the remaining constants then give a numerical upper bound on the number of accepted transitions required to reach the target.

For a fixed AL subproblem and initial sublevel set, the bound is $O(\nu^{-2})$ when $\underline{c}>0$, $\overline{c}$, and $\kappa<1$ are independent of $\nu$. It counts accepted transitions; the cost of generating and verifying trial points is additional, and the constants may vary across outer iterations.

In the next section, we use the shifted projection representation to generate feasible slack candidates, which are then checked against the descent and stationarity tests.

## 5 The slack $u$-subproblem: feasible-candidate generation

At the $t$-th inner iteration, write

$$\widehat{c}^{t}=(A^{t},B^{t}),\qquad A^{t},B^{t}\in\mathbb{S}^{n}.$$

Since the projection routines developed below apply to a generic center, we suppress the iteration index and write $(A,B)=(A^{t},B^{t})$. The exact proximal slack update then reduces to

$$\min_{(Y,Z)\in\Omega}\ \left\lVert Y-A\right\rVert_{F}^{2}+\left\lVert Z-B\right\rVert_{F}^{2}.$$

###### Remark 4 (Complexity of exact projection)

When $n$ is part of the input, deciding whether the optimal value of (57) is at most a given rational threshold is NP-hard for rational $A,B$. A reduction from Simple Max-Cut Garey et al. (1976) constructs centers $A=D+\varepsilon C$ and $B=-D+\varepsilon C$, with $D$ positive diagonal and $C$ encoding the graph. A uniform second-order estimate allows the maximum cut size to be recovered from the projection value. The rational construction is computable in polynomial time, yielding the claimed reduction. The complete proof is given in Appendix E.

An exact solution of (57) is computationally expensive. We therefore use a common diagonal reconstruction to generate feasible candidates through either a Huber–Stiefel search or a fixed eigenbasis of $A$ or $B$.

For the proximal slack update, set $q_{t}(u):=\|u-\widehat{c}^{t}\|^{2}$. Completing the square in (33) gives

$$\Phi^{t}(u)=C_{t}+\frac{\rho+b_{t}}{2}q_{t}(u),\qquad\Phi^{t}(u_{\mathrm{cand}})\leq\Phi^{t}(u^{t})\ \Longleftrightarrow\ q_{t}(u_{\mathrm{cand}})\leq q_{t}(u^{t}),$$

where $C_{t}$ is independent of $u$. Thus candidate generation is followed by a comparison of the true squared distances and a separate normal-residual test at the same candidate.

### 5.1 Diagonal decoupling for a fixed orthogonal matrix

Every $(Y,Z)\in\Omega$ has a joint representation $Y=P\operatorname{Diag}(y)P^{\top}$, $Z=P\operatorname{Diag}(z)P^{\top}$, with $P\in\mathbb{O}^{n}$, $y,z\in\mathbb{R}^{n}$, $y\geq 0$, $z\leq 0$ and $y_{i}z_{i}=0$; conversely, these conditions imply membership in $\Omega$.

For such a matrix $P$, define the diagonal vectors

$$d_{A}(P):=\operatorname{diag}(P^{\top}AP),\qquad d_{B}(P):=\operatorname{diag}(P^{\top}BP),$$

whose $i$-th components are denoted by $d_{A,i}(P)$ and $d_{B,i}(P)$, respectively.

For fixed $P$, orthogonal invariance of the Frobenius norm implies that the off-diagonal terms are independent of $y$ and $z$. Hence, the minimization over $y$ and $z$ separates into the following scalar complementarity problems, one for each $i=1,\ldots,n$, as in (Guo and Deng, 2022, Section 4, equations (27)–(29)):

$$\min_{y_{i},z_{i}}\ (y_{i}-d_{A,i}(P))^{2}+(z_{i}-d_{B,i}(P))^{2}\quad\text{s.t.}\quad y_{i}\geq 0,\ z_{i}\leq 0,\ y_{i}z_{i}=0.$$

The minimizers over the two complementarity branches are

$$(y_{i},z_{i})=((d_{A,i}(P))_{+},0)\quad\text{and}\quad(y_{i},z_{i})=(0,-(d_{B,i}(P))_{-}),$$

respectively. Select the better branch by

$$\chi_{i}(P):=\begin{cases}1,&(d_{A,i}(P))_{+}^{2}\geq(d_{B,i}(P))_{-}^{2},\\ 0,&(d_{A,i}(P))_{+}^{2}<(d_{B,i}(P))_{-}^{2}.\end{cases}$$

Ties are resolved by choosing $\chi_{i}(P)=1$. Define the scalar reconstruction by

$$y_{i}(P):=\chi_{i}(P)(d_{A,i}(P))_{+},\qquad z_{i}(P):=-(1-\chi_{i}(P))(d_{B,i}(P))_{-}.$$

Collect these coefficients into the vectors

$$y(P):=\bigl(y_{1}(P),\ldots,y_{n}(P)\bigr)^{\top},\qquad z(P):=\bigl(z_{1}(P),\ldots,z_{n}(P)\bigr)^{\top}.$$

The corresponding matrices are

$$Y(P):=P\operatorname{Diag}(y(P))P^{\top},\qquad Z(P):=P\operatorname{Diag}(z(P))P^{\top}.$$

Thus $u(P):=(Y(P),Z(P))\in\Omega$.

For each fixed $P$, the reconstructed candidate minimizes the diagonal subproblem. Its objective value is

$$\displaystyle V(P) \displaystyle:=\|Y(P)-A\|_{F}^{2}+\|Z(P)-B\|_{F}^{2}$$

$$\displaystyle=\|A\|_{F}^{2}+\|B\|_{F}^{2}-F(P),$$

where

$$\displaystyle F(P) \displaystyle:=\sum_{i=1}^{n}\max\{(d_{A,i}(P))_{+}^{2},(d_{B,i}(P))_{-}^{2}\}$$

$$\displaystyle=\sum_{i=1}^{n}\bigl(\max\{d_{A,i}(P),-d_{B,i}(P),0\}\bigr)^{2}.$$

Thus, the search over $P$ reduces to the nonsmooth maximization problem $\displaystyle\max_{P\in\mathbb{O}^{n}}F(P)$.

### 5.2 Huber–Stiefel feasible-candidate generation

To obtain a continuously differentiable approximation of $F$, we smooth the maximum of $d_{A,i}(P)$ and $-d_{B,i}(P)$ in each summand. For a smoothing parameter $\delta>0$, we use the following Huber-type approximation of the absolute value Huber (1964):

$$H_{\delta}(s):=\begin{cases}\dfrac{s^{2}}{2\delta}+\dfrac{\delta}{2},&|s|\leq\delta,\\[6.99997pt] |s|,&|s|>\delta,\end{cases}$$

with derivative

$$H_{\delta}^{\prime}(s):=\begin{cases}s/\delta,&|s|\leq\delta,\\ \operatorname{sign}(s),&|s|>\delta.\end{cases}$$

A continuously differentiable approximation of $\max\{a,b\}$ is

$$M_{\delta}(a,b):=\frac{a+b+H_{\delta}(a-b)}{2}.$$

Since $0\leq H_{\delta}(s)-|s|\leq\frac{\delta}{2}$, the smoothed maximum satisfies

$$0\leq M_{\delta}(a,b)-\max\{a,b\}\leq\frac{\delta}{4}.$$

Thus $M_{\delta}(a,b)$ converges uniformly to $\max\{a,b\}$ as $\delta\downarrow 0$.

Set

$$m_{i}(P):=M_{\delta}(d_{A,i}(P),-d_{B,i}(P))=\frac{d_{A,i}(P)-d_{B,i}(P)+H_{\delta}(d_{A,i}(P)+d_{B,i}(P))}{2}.$$

The smoothed Stiefel objective is

$$F_{\delta}(P):=\sum_{i=1}^{n}\bigl(m_{i}(P)\bigr)_{+}^{2},\qquad P\in\mathbb{O}^{n}.$$

Since the scalar function $s\mapsto(s_{+})^{2}$ is continuously differentiable and $M_{\delta}$ is $C^{1}$, the function $F_{\delta}$ is continuously differentiable on $\mathbb{O}^{n}$.

The following result quantifies the approximation error uniformly over $\mathbb{O}^{n}$.

###### Proposition 6 (Uniform approximation of the Stiefel objective)

Let

$$R_{0}:=\max\{\|A\|_{2},\|B\|_{2}\}.$$

Then, for every $\delta>0$ and every $P\in\mathbb{O}^{n}$,

$$0\leq F_{\delta}(P)-F(P)\leq n\left(\frac{R_{0}\delta}{2}+\frac{\delta^{2}}{16}\right).$$

Hence $F_{\delta}\to F$ uniformly on $\mathbb{O}^{n}$ as $\delta\downarrow 0$.

###### Proof

For $P\in\mathbb{O}^{n}$, set $q_{i}(P):=\max\{d_{A,i}(P),-d_{B,i}(P)\}$. By (61), $0\leq m_{i}(P)-q_{i}(P)\leq\delta/4$. Since the mapping $s\mapsto s_{+}$ is nondecreasing and $1$-Lipschitz,

$$0\leq(m_{i}(P))_{+}-(q_{i}(P))_{+}\leq\delta/4.$$

Since $0\leq(q_{i}(P))_{+}\leq R_{0}$, the difference of squares is at most $(\delta/4)(2R_{0}+\delta/4)$. Summing over $i$ proves (63).

To carry out the Stiefel search, we compute the Euclidean gradient of $F_{\delta}$. Let

$$\zeta_{i}:=H_{\delta}^{\prime}(d_{A,i}(P)+d_{B,i}(P)),\qquad\gamma_{i}:=2(m_{i}(P))_{+},$$

and define

$$D_{\gamma}:=\operatorname{Diag}(\gamma_{1},\ldots,\gamma_{n}),\qquad D_{\gamma\zeta}:=\operatorname{Diag}(\gamma_{1}\zeta_{1},\ldots,\gamma_{n}\zeta_{n}).$$

By direct differentiation and the chain rule, the Euclidean gradient of $F_{\delta}$ is

$$\nabla_{P}F_{\delta}(P)=(A-B)PD_{\gamma}+(A+B)PD_{\gamma\zeta}.$$

Under the Frobenius metric, projection onto $T_{P}\mathbb{O}^{n}=\{\eta:P^{\top}\eta+\eta^{\top}P=0\}$ gives the Riemannian gradient Edelman et al. (1998); Absil et al. (2008):

$$\operatorname{grad}F_{\delta}(P)=\nabla_{P}F_{\delta}(P)-P\operatorname{sym}\!\left(P^{\top}\nabla_{P}F_{\delta}(P)\right).$$

Here $\operatorname{sym}(C):=(C+C^{\top})/2$ for any square matrix $C$.

For the manifold search below, we use the standard QR-based retraction Absil et al. (2008),

$$R_{P}(\eta):=\operatorname{qf}(P+\eta),$$

where $\operatorname{qf}(X)$ denotes the orthogonal factor $Q$ in the QR factorization $X=QR$, with the diagonal entries of $R$ chosen to be positive.

Since $F_{\delta}$ is continuously differentiable and $R_{P}$ is a retraction, whenever $\operatorname{grad}F_{\delta}(P)\neq 0$, the ascent direction $\eta=\operatorname{grad}F_{\delta}(P)$ satisfies the standard ascent Armijo condition for all sufficiently small $\tau>0$. Hence, the backtracking procedure in the algorithm below terminates after finitely many reductions.

Algorithm 3 Huber–Stiefel feasible-candidate generator

$A,B\in\mathbb{S}^{n}$; initial $P^{0}\in\mathbb{O}^{n}$; smoothing parameter $\delta>0$; Armijo parameters $\alpha>0$, $\beta_{\mathrm{ls}}\in(0,1)$, $\sigma\in(0,1)$; stopping tolerances $\eta_{\mathrm{st}}>0$, $\eta_{F}>0$; maximum number of iterations $K_{\max}$.

A feasible candidate $u_{\mathrm{cand}}=(Y_{\mathrm{cand}},Z_{\mathrm{cand}})\in\Omega$.

Set $s=0$.

Step 1: Gradient and ascent direction.

Compute $\operatorname{grad}F_{\delta}(P^{s})$ from (65)–(66) and set $\eta^{s}:=\operatorname{grad}F_{\delta}(P^{s})$.

Step 2: Armijo backtracking and update.

Starting from $\tau=\alpha$, reduce $\tau\leftarrow\beta_{\mathrm{ls}}\tau$ until, with

$$P_{\mathrm{cand}}:=R_{P^{s}}(\tau\eta^{s}),$$

the Armijo condition

$$F_{\delta}(P_{\mathrm{cand}})-F_{\delta}(P^{s})\geq\sigma\tau\left\langle\operatorname{grad}F_{\delta}(P^{s}),\eta^{s}\right\rangle$$

holds. Set $P^{s+1}:=P_{\mathrm{cand}}$.

Step 3: Stiefel stopping tests.

If

$$\|\operatorname{grad}F_{\delta}(P^{s+1})\|_{F}<\eta_{\mathrm{st}},\hskip 17.00024pt\text{or}\hskip 17.00024pt|F_{\delta}(P^{s+1})-F_{\delta}(P^{s})|<\eta_{F},$$

or if $s+1\geq K_{\max}$, proceed to Step 4. Otherwise, set $s\leftarrow s+1$ and return to Step 1.

Step 4: Feasible reconstruction.

Set

$$u_{\mathrm{cand}}:=\bigl(Y(P^{s+1}),Z(P^{s+1})\bigr)$$

using (59), and return $u_{\mathrm{cand}}\in\Omega$.

#### Post-verification and acceptance.

By (60), $q_{t}(u(P))=V(P)$. If $P^{0}$ is a common eigenbasis of the current feasible point $u^{t}$, scalar minimization yields $V(P^{0})\leq q_{t}(u^{t})$. Increasing $F_{\delta}$, however, need not preserve this bound.

Define

$$E_{\delta}:=n\left(\frac{R_{0}\delta}{2}+\frac{\delta^{2}}{16}\right).$$

By (63), for any $P_{0},P_{1}\in\mathbb{O}^{n}$,

$$F(P_{1})-F(P_{0})\geq F_{\delta}(P_{1})-F_{\delta}(P_{0})-E_{\delta}.$$

Thus, under the above initialization, a smoothed gain of at least $E_{\delta}$ from $P^{0}$ ensures $q_{t}(u(P_{1}))=V(P_{1})\leq V(P^{0})\leq q_{t}(u^{t})$.

The gain condition is sufficient but not necessary for descent. Acceptance is determined by the true-value comparison in (58) and the certificate test (82). The following example explains why the normal-residual test is needed in addition to the Stiefel stopping criteria.

###### Remark 5 (Stiefel stopping versus slack verification)

A zero Stiefel residual need not give a small slack residual. Take

$$A=\operatorname{Diag}(2,0),\quad B=0,\quad P=2^{-1/2}\begin{pmatrix}1&-1\\ 1&1\end{pmatrix},\quad 0<\delta<1.$$

Then $d_{A}(P)=(1,1)^{\top}$, $d_{B}(P)=0$, $m_{i}=1$, $\gamma_{i}=2$ and $\zeta_{i}=1$. Thus $\nabla_{P}F_{\delta}(P)=4AP$ and $\operatorname{grad}F_{\delta}(P)=0$, but $u(P)=(I,0)$ and

$$\operatorname{dist}\bigl((\rho+b_{t})(A-I,B),N_{\Omega}^{\lim}(I,0)\bigr)=(\rho+b_{t})\|A-I\|_{F}=(\rho+b_{t})\sqrt{2}.$$

Here $N_{\Omega}^{\lim}(I,0)=\{0\}\times\mathbb{S}^{2}$, so the Stiefel stopping tests cannot replace the normal-residual test.

### 5.3 Fixed-basis feasible-candidate generation

Feasible candidates can also be generated using a fixed eigenbasis of either $A$ or $B$. We describe this construction below and derive computable objective-gap bounds in the next subsection. Let $A=P_{A}\Lambda_{A}P_{A}^{\top}$ and $B=P_{B}\Lambda_{B}P_{B}^{\top}$ be orthogonal eigendecompositions, where $\Lambda_{A}=\operatorname{Diag}(\lambda(A)),\Lambda_{B}=\operatorname{Diag}(\lambda(B))$. For each $i=1,\ldots,n$, the scalar branch rule in Subsection 5.1 gives

$$\displaystyle y_{i}(P_{A}) \displaystyle=\chi_{i}(P_{A})(\lambda_{i}(A))_{+}, \displaystyle z_{i}(P_{A}) \displaystyle=-(1-\chi_{i}(P_{A}))\bigl((P_{A}^{\top}BP_{A})_{ii}\bigr)_{-},$$

$$\displaystyle y_{i}(P_{B}) \displaystyle=\chi_{i}(P_{B})\bigl((P_{B}^{\top}AP_{B})_{ii}\bigr)_{+}, \displaystyle z_{i}(P_{B}) \displaystyle=-(1-\chi_{i}(P_{B}))(\lambda_{i}(B))_{-}.$$

Reconstructing the matrices in their respective bases according to (59), we obtain

$$\displaystyle Y_{A} \displaystyle:=P_{A}\operatorname{Diag}(y(P_{A}))P_{A}^{\top},\qquad Z_{A}:=P_{A}\operatorname{Diag}(z(P_{A}))P_{A}^{\top},\qquad V_{A}:=V(P_{A}),$$

$$\displaystyle Y_{B} \displaystyle:=P_{B}\operatorname{Diag}(y(P_{B}))P_{B}^{\top},\qquad Z_{B}:=P_{B}\operatorname{Diag}(z(P_{B}))P_{B}^{\top},\qquad V_{B}:=V(P_{B}).$$

Both candidates lie in $\Omega$, so $V_{A}$ and $V_{B}$ are upper bounds on the optimal value of the slack projection problem. They may be tried before or alongside the Stiefel search, subject to the same descent and normal-residual tests.

### 5.4 Objective-gap bounds for fixed-basis candidates

Let

$$v_{\star}:=\min_{(Y,Z)\in\Omega}\left\{\|Y-A\|_{F}^{2}+\|Z-B\|_{F}^{2}\right\}$$

denote the optimal value of (57).

Keeping the eigenpair ordering of $A$ fixed, define

$$U_{\mathrm{spec}}:=\max_{\pi}\sum_{i=1}^{n}\max\left\{(\lambda_{i}(A))_{+}^{2},(\lambda_{\pi(i)}(B))_{-}^{2}\right\},$$

where $\pi$ ranges over all permutations of $\{1,\ldots,n\}$. Equivalently, $U_{\mathrm{spec}}$ is the sum of the $n$ largest of the $2n$ values $(\lambda_{i}(A))_{+}^{2}$ and $(\lambda_{i}(B))_{-}^{2}$, $i=1,\ldots,n$. Set

$$L_{\mathrm{spec}}:=\|A\|_{F}^{2}+\|B\|_{F}^{2}-U_{\mathrm{spec}}.$$

To attain the maximum in (72), pair the values $(\lambda_{i}(A))_{+}^{2}$ and $(\lambda_{j}(B))_{-}^{2}$ in opposite sorted orders. Keep the eigenpair ordering of $A$ fixed and reorder the eigenvalues of $B$ and the corresponding columns of $P_{B}$ accordingly. Relabelling the reordered eigenvalues gives

$$U_{\mathrm{spec}}=\sum_{i=1}^{n}\max\left\{(\lambda_{i}(A))_{+}^{2},(\lambda_{i}(B))_{-}^{2}\right\}.$$

Using the resulting eigenvector matrices, define

$$T:=(P_{A}^{\top}P_{B})\circ(P_{A}^{\top}P_{B}),$$

where $\circ$ denotes the Hadamard product. The following bound relates the fixed-$A$ objective gap to the alignment of the paired eigenbases.

###### Proposition 7 (Objective-gap bound for the fixed-$A$ candidate)

Under the pairing (74), with $R_{0}=\max\{\|A\|_{2},\|B\|_{2}\}$, we have

$$0\leq V_{A}-v_{\star}\leq V_{A}-L_{\mathrm{spec}}\leq 2\sqrt{n}\,R_{0}\,\|I-T\|_{2}\,\|B\|_{F}.$$

The proof, including the pairing argument, is given in Appendix B.

By symmetry, the fixed-$B$ candidate satisfies

$$0\leq V_{B}-v_{\star}\leq V_{B}-L_{\mathrm{spec}}\leq 2\sqrt{n}\,R_{0}\,\|I-T\|_{2}\,\|A\|_{F},$$

since $\|I-T^{\top}\|_{2}=\|I-T\|_{2}$.

The factor $\|I-T\|_{2}$ depends on the chosen eigenbases and the pairing (74), including choices within repeated eigenspaces. $AB=BA$ guarantees neither $T=I$ under this pairing nor $v_{\star}=L_{\mathrm{spec}}$. Under the same pairing condition, $T=I$ implies $V_{A}=V_{B}=v_{\star}=L_{\mathrm{spec}}$.

Thus, with $V_{\min}:=\min\{V_{A},V_{B}\}$,

$$0\leq V_{\min}-v_{\star}\leq V_{\min}-L_{\mathrm{spec}}.$$

$V_{\min}-L_{\mathrm{spec}}$ is a computable upper bound on the objective gap of the better fixed-basis candidate. A zero value certifies global optimality, whereas a positive value leaves optimality undecided. Acceptance is evaluated separately through the descent and normal-residual tests.

### 5.5 Limiting-normal certificates and slack verification

We now turn to the normal-residual condition required for slack acceptance. For $u=(Y,Z)\in\Omega$ and a test vector $\xi=(\xi^{Y},\xi^{Z})\in\mathcal{U}$, we construct computable bounds on $\operatorname{dist}(\xi,N_{\Omega}^{\lim}(u))$. Throughout this subsection, $u\in\Omega$ and $\alpha,\beta,\gamma$ are the exact positive, zero, and negative spectral index sets of $Y+Z$. We use the joint spectral representation from Subsection 2.1 to express the test vector in spectral coordinates:

$$\widetilde{\xi}^{Y}:=P^{\top}\xi^{Y}P,\qquad\widetilde{\xi}^{Z}:=P^{\top}\xi^{Z}P,\qquad A_{\beta}:=\widetilde{\xi}^{Y}_{\beta\beta},\quad B_{\beta}:=\widetilde{\xi}^{Z}_{\beta\beta}.$$

For a symmetric matrix $C=U\operatorname{Diag}(c)U^{\top}$, define its spectral positive and negative parts by $C_{\pm}:=U\operatorname{Diag}(c_{\pm})U^{\top}$. We construct certificate branches and compute their projections, obtaining both distance bounds and explicit normals for slack verification.

#### Certificate sets.

To make limiting-normal certificates easier to compute, we construct a finite family of branches by imposing additional conditions on the zero spectral block of $\mathcal{K}_{W}(u)$. We begin with the two pure branches

$$\displaystyle\mathcal{B}_{Y}(u) \displaystyle:=\{(\Gamma^{Y},\Gamma^{Z})\in\mathcal{K}_{W}(u):\widetilde{\Gamma}^{Y}_{\beta\beta}=0\},$$

$$\displaystyle\mathcal{B}_{Z}(u) \displaystyle:=\{(\Gamma^{Y},\Gamma^{Z})\in\mathcal{K}_{W}(u):\widetilde{\Gamma}^{Z}_{\beta\beta}=0\},$$

and let

$$\mathcal{N}_{\mathrm{base}}(u):=\mathcal{K}_{S}(u)\cup\mathcal{B}_{Y}(u)\cup\mathcal{B}_{Z}(u).$$

For $\beta\neq\varnothing$, let $\mathcal{P}(\beta)$ be the set of all ordered partitions $\pi=(I_{+},I_{0},I_{-})$ of $\{1,\ldots,|\beta|\}$, with empty parts allowed. Choose finite sets $\mathcal{Q}(u;\xi)\subseteq\mathbb{O}^{|\beta|}$ and $\Theta_{\mathrm{cert}}\subseteq[0,1]$. The selected bases may depend on both $u$ and $\xi$. For $\pi\in\mathcal{P}(\beta)$, $Q\in\mathcal{Q}(u;\xi)$, and $\theta\in\Theta_{\mathrm{cert}}$, write

$$G_{Y}:=Q^{\top}\widetilde{\Gamma}^{Y}_{\beta\beta}Q,\qquad G_{Z}:=Q^{\top}\widetilde{\Gamma}^{Z}_{\beta\beta}Q,$$

and define

$$\displaystyle\mathcal{B}_{\pi,Q,\theta}(u):=\bigl\{(\Gamma^{Y},\Gamma^{Z})\in\mathcal{K}_{W}(u): \displaystyle(G_{Y})_{++}=(G_{Y})_{+0}=0,$$

$$\displaystyle(G_{Y})_{00}\preceq 0,\quad(G_{Z})_{00}\succeq 0,$$

$$\displaystyle(G_{Z})_{0-}=(G_{Z})_{--}=0,$$

$$\displaystyle\theta(G_{Y})_{+-}+(1-\theta)(G_{Z})_{+-}=0\bigr\}.$$

Here the block subscripts refer to the partition $\pi$, and the transposed block conditions follow from symmetry. Set

$$\mathcal{N}_{\mathrm{cert}}(u;\xi):=\mathcal{N}_{\mathrm{base}}(u)\cup\bigcup_{\begin{subarray}{c}\pi\in\mathcal{P}(\beta),\ Q\in\mathcal{Q}(u;\xi)\\ \theta\in\Theta_{\mathrm{cert}}\end{subarray}}\mathcal{B}_{\pi,Q,\theta}(u).$$

If $\beta=\varnothing$ or no mixed branches are selected, set $\mathcal{N}_{\mathrm{cert}}(u;\xi):=\mathcal{N}_{\mathrm{base}}(u)$.

###### Proposition 8 (Limiting-normal certificates)

For every $u\in\Omega$ and $\xi\in\mathcal{U}$,

$$\mathcal{N}_{\mathrm{cert}}(u;\xi)\subseteq N_{\Omega}^{\lim}(u)=\mathcal{K}_{M}(u)\subseteq\mathcal{K}_{W}(u).$$

Consequently,

$$\operatorname{dist}(\xi,\mathcal{K}_{W}(u))\leq\operatorname{dist}(\xi,N_{\Omega}^{\lim}(u))\leq\operatorname{dist}\bigl(\xi,\mathcal{N}_{\mathrm{cert}}(u;\xi)\bigr).$$

If $\beta=\varnothing$, all sets in (76) coincide, and both inequalities in (77) are equalities.

###### Proof

We use the spectral characterization in (Ding et al., 2014, Proposition 3.3 and Theorem 3.1), recalled in Appendix A. Fix $\pi=(I_{+},I_{0},I_{-})$ and $Q$. Absorb a permutation of the partition into $Q$ so that the positive, zero, and negative coordinates occur in this order. For $s\downarrow 0$, assign a common value $a_{+}(s)$ to the coordinates in $I_{+}$, zero to those in $I_{0}$, and $a_{-}(s)$ to those in $I_{-}$. Choose

$$\begin{array}[]{c|ccc}&a_{+}(s)&a_{-}(s)&a_{+}(s)/(a_{+}(s)-a_{-}(s))\\ \hline\cr 0<\theta<1&s\theta&-s(1-\theta)&\theta\\ \theta=0&s^{2}&-s&s/(1+s)\\ \theta=1&s&-s^{2}&1/(1+s)\end{array}$$

The resulting vectors $a(s)$ are ordered and converge to zero. Their divided-difference matrices converge to an element of $\mathbb{U}_{|\beta|}$ whose $+-$ block is the constant $\theta$. The other blocks have exactly the values specified in Appendix A. Hence the degenerate-block conditions defining $\mathcal{B}_{\pi,Q,\theta}(u)$ satisfy that characterization, including the two endpoint values of $\theta$.

The all-positive, all-negative, and all-zero partitions give $\mathcal{B}_{Y}(u)$, $\mathcal{B}_{Z}(u)$, and $\mathcal{K}_{S}(u)$, respectively. Empty parts impose no conditions. This proves the first inclusion in (76); the equality and the last inclusion follow from the same characterization. Distances reverse set inclusion, giving (77). When $\beta=\varnothing$, no degenerate-block restrictions remain, so all the sets coincide.

For fixed $(u,\xi)$ and selected bases, each branch is a nonempty closed convex cone. Comparing the branch projections therefore yields a closest normal in $\mathcal{N}_{\mathrm{cert}}(u;\xi)$. The number of branches is at most $3+|\mathcal{Q}(u;\xi)|\,|\Theta_{\mathrm{cert}}|\,3^{|\beta|}$.

#### Explicit distance formulas.

To evaluate the resulting certificate distances, we first compute the contribution from the common linear block constraints. Write $d_{W}:=\operatorname{dist}(\xi,\mathcal{K}_{W}(u))$. These constraints give

$$\displaystyle d_{W}^{2} \displaystyle=\|\widetilde{\xi}^{Y}_{\alpha\alpha}\|_{F}^{2}+2\|\widetilde{\xi}^{Y}_{\alpha\beta}\|_{F}^{2}+\|\widetilde{\xi}^{Z}_{\gamma\gamma}\|_{F}^{2}+2\|\widetilde{\xi}^{Z}_{\beta\gamma}\|_{F}^{2}$$

$$\displaystyle+2\sum_{\begin{subarray}{c}i\in\alpha\\ j\in\gamma\end{subarray}}\frac{\bigl(\Sigma_{ij}\widetilde{\xi}^{Y}_{ij}+(1-\Sigma_{ij})\widetilde{\xi}^{Z}_{ij}\bigr)^{2}}{\Sigma_{ij}^{2}+(1-\Sigma_{ij})^{2}}.$$

The basic certificate distance is

$$\displaystyle\operatorname{dist}^{2}\bigl(\xi,\mathcal{N}_{\mathrm{base}}(u)\bigr)$$

$$\displaystyle=d_{W}^{2}+\min\bigl\{\|(A_{\beta})_{+}\|_{F}^{2}+\|(B_{\beta})_{-}\|_{F}^{2},\ \|A_{\beta}\|_{F}^{2},\ \|B_{\beta}\|_{F}^{2}\bigr\}.$$

For a mixed branch, set $\widehat{A}:=Q^{\top}A_{\beta}Q$ and $\widehat{B}:=Q^{\top}B_{\beta}Q$. Then

$$\displaystyle\operatorname{dist}^{2}\bigl(\xi,\mathcal{B}_{\pi,Q,\theta}(u)\bigr)$$

$$\displaystyle=d_{W}^{2}+\|\widehat{A}_{++}\|_{F}^{2}+2\|\widehat{A}_{+0}\|_{F}^{2}+\|(\widehat{A}_{00})_{+}\|_{F}^{2}$$

$$\displaystyle+\|\widehat{B}_{--}\|_{F}^{2}+2\|\widehat{B}_{0-}\|_{F}^{2}+\|(\widehat{B}_{00})_{-}\|_{F}^{2}$$

$$\displaystyle+\frac{2\|\theta\widehat{A}_{+-}+(1-\theta)\widehat{B}_{+-}\|_{F}^{2}}{\theta^{2}+(1-\theta)^{2}}.$$

The squared distance to $\mathcal{N}_{\mathrm{cert}}(u;\xi)$ is the minimum of the squared distances to its included branches.

These formulas follow from blockwise orthogonal projections, with the factors $2$ accounting for transposed off-diagonal blocks in the Frobenius norm. The same projections also provide an explicit normal witness for the slack verification below. For a pair of scalar entries or equally sized blocks $(U_{0},V_{0})$ subject to $aU+bV=0$, with $a^{2}+b^{2}>0$, set

$$E:=aU_{0}+bV_{0},\qquad U_{*}:=U_{0}-\frac{aE}{a^{2}+b^{2}},\qquad V_{*}:=V_{0}-\frac{bE}{a^{2}+b^{2}}.$$

For the common $\alpha\gamma$ block, apply this formula entrywise with $(a,b)=(\Sigma_{ij},1-\Sigma_{ij})$. For a mixed $+-$ block, apply it with $(a,b)=(\theta,1-\theta)$ to $(\widehat{A}_{+-},\widehat{B}_{+-})$, and fill the transpose blocks by symmetry. Set all blocks required to vanish equal to zero and retain all free blocks.

For the basic branches, the projected $\beta\beta$ pair is $(-(A_{\beta})_{-},(B_{\beta})_{+})$, $(0,B_{\beta})$, or $(A_{\beta},0)$ for $\mathcal{K}_{S}$, $\mathcal{B}_{Y}$, or $\mathcal{B}_{Z}$, respectively. For a mixed branch, use

$$(G_{Y})_{00}=-(\widehat{A}_{00})_{-},\qquad(G_{Z})_{00}=(\widehat{B}_{00})_{+}.$$

Rotate the mixed degenerate block back by $Q$, then rotate the full pair back by $P$. These orthogonal transformations preserve the product Frobenius norm. Return the minimizing normal $\Gamma=(\Gamma^{Y},\Gamma^{Z})$, its branch type, the spectral data $P$ and $(\alpha,\beta,\gamma)$, and, where applicable, $Q,\pi,\theta$, together with $r=\|\xi-\Gamma\|$. The returned branch data permit an independent check of membership, while (79) or (80) gives the squared residual.

#### Slack verification.

To use these certificates in the slack update, consider a feasible trial point $u^{t+1}\in\Omega$ and set

$$\xi^{t+1}:=-\nabla_{u}\Phi^{t}(u^{t+1})=(\rho+b_{t})(\widehat{c}^{t}-u^{t+1}).$$

The computable test is

$$\operatorname{dist}\bigl(\xi^{t+1},\mathcal{N}_{\mathrm{cert}}(u^{t+1};\xi^{t+1})\bigr)\leq\delta_{u}^{t}.$$

Let $\Gamma^{t+1}$ be a closest certificate normal returned by the preceding block projections, attaining the distance in this test. When the test passes, Proposition 8 gives

$$\Gamma^{t+1}\in N_{\Omega}^{\lim}(u^{t+1}),\qquad\|\nabla_{u}\Phi^{t}(u^{t+1})+\Gamma^{t+1}\|\leq\delta_{u}^{t}.$$

Thus the slack residual condition (40) holds, and the candidate is accepted if it also satisfies the descent condition (39). Retain this normal and its branch data for evaluating the full inner residual in Lemma 5. At inner termination, the retained normal may also be used in the outer slack test whenever $\|\nabla_{u}L_{k}(x^{k+1})+\Gamma^{k+1}\|\leq\varepsilon_{\mathrm{stat}}$.

The candidate-generation routines and certificate choices used in the numerical experiments will be specified in Section 6.

## 6 Numerical experiments

We evaluate SPALM on two test families, denoted by Families $\mathrm{I}$ and $\mathrm{II}$. We use two relative noise levels, $\eta_{\mathrm{rel}}\in\{0.01,0.05\}$, and five seeds for each parameter group. Both families fit the SDCMPCC model (1) and its slack reformulation (2). We describe the implementation, evaluation criteria, models, and data generation below.

### 6.1 Implementation and evaluation criteria

We evaluate finite-budget runs using the final complete outer tuple, its updated multipliers, and normal witnesses constructed from retained joint spectral data. The formulas in Section 5.5 define the certificate calculations; Remark 6 specifies their interpretation in floating-point arithmetic. All matrix blocks use the Frobenius metric and all other blocks the Euclidean metric, with the canonical product norm. An isometric vectorization of symmetric matrices weights off-diagonal upper-triangular entries by $\sqrt{2}$.

#### Reported residuals.

At a complete tuple $(w,Y,Z,\lambda,\mu,M^{G},M^{H})$, define

$$\displaystyle r_{\mathrm{pri}}:=\max\{ \displaystyle\|g(w)_{+}\|_{2},\|h(w)\|,\|G(w)-Y\|_{F},\|H(w)-Z\|_{F},$$

$$\displaystyle\operatorname{dist}(Y,\mathbb{S}_{+}^{n}),\operatorname{dist}(Z,\mathbb{S}_{-}^{n}),\|YZ\|_{F}\},$$

$$\displaystyle r_{\lambda}:= \displaystyle\frac{\|(-\lambda)_{+}\|_{2}}{1+\|\lambda\|_{2}},\qquad r_{\lambda g}:=\frac{\|\lambda\circ g(w)\|_{2}}{1+\|\lambda\|_{2}+\|g(w)\|_{2}},$$

$$\displaystyle s_{w}:= \displaystyle\nabla f(w)+g^{\prime}(w)^{*}\lambda+h^{\prime}(w)^{*}\mu+G^{\prime}(w)^{*}M^{G}+H^{\prime}(w)^{*}M^{H},$$

$$\displaystyle r_{\mathrm{stat}}:= \displaystyle\frac{\|s_{w}\|}{1+\|\nabla f(w)\|+\|\lambda\|_{2}+\|\mu\|+\|M^{G}\|_{F}+\|M^{H}\|_{F}}.$$

The inequality residuals are zero for Family $\mathrm{II}$. The primal residual vanishes exactly at feasible points, while $V_{k}$ in (22) instead controls the penalty update. Model-specific expressions for $s_{w}$ are given below.

To evaluate the slack-stationarity component, we use the retained joint spectral representation of $u=(Y,Z)$. Following Section 5.5, the signs and structural zeros of the retained coefficients determine the spectral partition used for normal-witness evaluation. With $\xi=(M^{G},M^{H})$, let $A_{\beta}$ and $B_{\beta}$ denote its zero-block spectral coordinates in this representation.

The selected certificate family contains the three basic branches. For $1\leq|\beta|\leq 6$, it also includes mixed branches constructed using

$$\mathcal{Q}=\{I,Q(A_{\beta}),Q(B_{\beta}),Q(A_{\beta}+B_{\beta}),Q(A_{\beta}-B_{\beta})\},\qquad\Theta_{\mathrm{cert}}=\{0,1\},$$

where $Q(C)$ is a selected orthogonal eigenbasis and duplicate bases are discarded. All ordered partitions of the zero block are tested. For $|\beta|=0$ or $|\beta|>6$, the three basic branches are used.

At the same slack point $u=(Y,Z)$, the reporting witness $\Gamma_{\mathrm{rep}}$ minimizes $\|\xi-\Gamma\|$ over the retained inner witness and the projections onto the selected certificate branches. Define the normalization factor and the reporting residual by

$$s_{N}:=1+\sqrt{\|M^{G}\|_{F}^{2}+\|M^{H}\|_{F}^{2}},\qquad r_{M,\Gamma}:=\frac{\|\xi-\Gamma_{\mathrm{rep}}\|}{s_{N}},$$

and

$$R_{M,\Gamma}:=\max\{r_{\mathrm{pri}},r_{\lambda},r_{\lambda g},r_{\mathrm{stat}},r_{M,\Gamma}\}.$$

A run is counted as successful when the absolute feasibility and stationarity tests associated with Algorithm 1, the reporting test $R_{M,\Gamma}\leq 10^{-4}$, and the independent numerical checks are satisfied. The absolute feasibility and stationarity tolerances are both $10^{-4}$. The absolute slack test in Algorithm 1 uses the retained inner normal, whereas $\Gamma_{\mathrm{rep}}$ is used for the reporting residual.

Tables report the final complete outer tuple and its updated multipliers. Here $N$ is the number of planned runs and $M$ is the number of successful runs. Each numerical column reports the median of its per-run values; $R_{M,\Gamma}$ is evaluated for each tuple before aggregation. Solver wall-clock time includes candidate generation, witness evaluation, and checkpoint storage. Independent-verification time is recorded separately.

#### Inner schedule and finite budgets.

At outer iteration $k=0,1,\ldots$, we choose the inner initial point $x^{k,0}$ according to (23), using the fixed feasible reference specified below for each family. We set

$$a_{t}=b_{t}=10^{-2},\qquad\nu_{k+1}=\max\{10^{-6},10^{-1}(0.8)^{k+1}\},\qquad\delta_{w}^{t}=\delta_{u}^{t}=\nu_{k+1}/4.$$

Each accepted block update is checked against the proximal descent condition and the corresponding absolute error test. The retained slack normal is used in the full residual evaluation. For the separated linear maps $G(w)=X$ and $H(w)=-S$, the inner return criterion is

$$\widehat{\mathcal{R}}_{\rho_{k}}^{\,t+1}=\left[\bigl(\rho_{k}\|\Delta u^{t}\|+a_{t}\|\Delta w^{t}\|+\delta_{w}^{t}\bigr)^{2}+\bigl(b_{t}\|\Delta u^{t}\|+\delta_{u}^{t}\bigr)^{2}\right]^{1/2}\leq\nu_{k+1}.$$

The outer and inner iteration limits are $400$ and $200$, respectively. We use $\rho_{0}=0.2$, penalty growth factor $1.5$, and feasibility reduction factor $0.8$. A requested penalty increase exceeding $30$ terminates the run. Iteration, search, and time budgets have separately recorded termination statuses.

L-BFGS and conjugate gradients use iteration limits of $160$ and $500$, respectively, with a CG relative tolerance of $10^{-13}$. The Huber–Stiefel search uses smoothing parameter $10^{-3}$, gradient tolerance $10^{-10}$, and an iteration limit of $480$. Fixed-support polishing uses at most two initial bases, an iteration limit of $240$, and gradient tolerance $10^{-10}$. Three seeds are executed concurrently with one BLAS thread per process.

#### Slack-candidate generation.

Slack candidates are generated by fixed-basis projections, Huber–Stiefel searches, and fixed-support polishing. For a proximal center $(A,B)$, let $P=[P_{+},P_{-}]\in\mathbb{O}^{n}$ have a fixed column partition. Compressed spectral projections give

$$Y=P_{+}\Pi_{\mathbb{S}_{+}}(P_{+}^{\top}AP_{+})P_{+}^{\top},\qquad Z=P_{-}\Pi_{\mathbb{S}_{-}}(P_{-}^{\top}BP_{-})P_{-}^{\top},$$

where the projections act on symmetric matrices of the appropriate dimensions. The compressed eigendecompositions produce the joint spectral basis retained for normal-witness evaluation.

To improve the candidate while keeping the column partition fixed, fixed-support polishing varies $P$ to maximize

$$F_{\mathrm{sup}}(P)=\|\Pi_{\mathbb{S}_{+}}(P_{+}^{\top}AP_{+})\|_{F}^{2}+\|\Pi_{\mathbb{S}_{-}}(P_{-}^{\top}BP_{-})\|_{F}^{2}.$$

Each generated candidate is evaluated by the proximal descent and absolute normal-residual tests.

###### Remark 6 (Finite-precision implementation)

The implementation uses finite search budgets, an accuracy floor $\nu_{\min}=10^{-6}$, and an absolute descent-comparison tolerance of $10^{-11}$. Structural spectral representations, normal witnesses, and residuals are checked in floating-point arithmetic. The reported verification is at the numerical-witness level; rigorous roundoff certification requires validated error enclosures. The selected certificate family provides a sufficient test for normal-residual accuracy. The asymptotic results in Sections 3–4 concern infinite sequences satisfying the stated vanishing-error assumptions.

### 6.2 Family $\mathrm{I}$: a compact low-rank correlation formulation

Numerical methods for nearest low-rank correlation matrix problems include Li and Qi (2011); Zhang and Wu (2003); Bi et al. (2013). Given an observed symmetric matrix $C_{\mathrm{obs}}\in\mathbb{S}^{n}$ and an integer $1\leq r\leq n$, we consider

$$\displaystyle\min_{X\in\mathbb{S}^{n}} \displaystyle\frac{1}{2}\left\lVert X-C_{\mathrm{obs}}\right\rVert_{F}^{2}$$

$$\displaystyle\mathrm{s.t.} \displaystyle\operatorname{diag}(X)=\mathbf{1},\qquad X\succeq 0,\qquad\operatorname{rank}(X)\leq r.$$

The representation in Ding et al. (2014) uses a trace equality and an additional semidefinite constraint on an auxiliary matrix. For a fixed lifting parameter $\vartheta\in(0,1)$, we use the following compact two-matrix SDCMPCC formulation:

$$\displaystyle\min_{X,S\in\mathbb{S}^{n}} \displaystyle\frac{1}{2}\left\lVert X-C_{\mathrm{obs}}\right\rVert_{F}^{2}$$

$$\displaystyle\mathrm{s.t.} \displaystyle\operatorname{diag}(X)=\mathbf{1},$$

$$\displaystyle\left\lVert I-S\right\rVert_{F}^{2}\leq r+\vartheta,$$

$$\displaystyle X\succeq 0,\qquad S\succeq 0,\qquad XS=0.$$

Set

$$w=(X,S),\quad g(w)=\|I-S\|_{F}^{2}-r-\vartheta,\quad h(w)=\operatorname{diag}(X)-\mathbf{1},\quad G(w)=X,\ H(w)=-S.$$

For this model, the reporting stationarity vector $s_{w}=(s_{X},s_{S})$ has the explicit blocks

$$\displaystyle s_{X} \displaystyle=X-C_{\mathrm{obs}}+\operatorname{Diag}(\mu)+M^{G},$$

$$\displaystyle s_{S} \displaystyle=2\lambda(S-I)-M^{H},\qquad\|s_{w}\|^{2}=\|s_{X}\|_{F}^{2}+\|s_{S}\|_{F}^{2}.$$

The projection of the feasible set of (84) onto the $X$-space is exactly the feasible set of the rank-constrained correlation problem (83). Indeed, if $k=\operatorname{rank}(X)$, then $XS=0$ implies $\operatorname{range}(X)\subseteq\ker S$. Hence $S$ has at least $k$ zero eigenvalues and

$$k\leq\left\lVert I-S\right\rVert_{F}^{2}\leq r+\vartheta<r+1.$$

Since $k$ is an integer, this gives $k\leq r$. Conversely, for any $X\succeq 0$ with $\operatorname{rank}(X)=k\leq r$, let $P_{X}$ be the orthogonal projector onto $\operatorname{range}(X)$ and set $S=I-P_{X}$. Then $S\succeq 0$, $XS=0$, and $\left\lVert I-S\right\rVert_{F}^{2}=k\leq r<r+\vartheta$.

The lifted feasible set is also compact. Indeed, every feasible pair satisfies

$$\|X\|_{F}\leq\operatorname{tr}(X)=n,\qquad\|S\|_{F}\leq\sqrt{n}+\sqrt{r+\vartheta}.$$

The constraints are closed, and the set is nonempty, as shown by $X=\mathbf{1}\mathbf{1}^{\top}$ and $S=I-X/n$. The continuous objective therefore attains its minimum.

###### Remark 7 (Scope of the exact lifting)

The preceding argument proves equality of the projected feasible sets. Since the objective is independent of $S$, the two formulations have the same global optimal value and corresponding global minimizers under projection. Lifted local minimizers need not project to local minimizers, and lifted M-stationarity need not imply stationarity with respect to feasible tangent directions of the original rank-constrained problem, because the auxiliary matrix $S$ changes the local feasible geometry. Accordingly, M-stationarity and its residual estimates below concern the lifted SDCMPCC (84) (equivalently, its slack reformulation by Proposition 1), not an intrinsic stationarity notion for (83). A concrete counterexample is given in Appendix D.

#### Constraint qualification and inner level boundedness.

We next verify the constraint qualification used in the outer analysis and the level-boundedness assumption for the inner subproblems.

###### Proposition 9 (Active-set SDCMPCC-LICQ for Family $\mathrm{I}$)

The slack reformulation induced by (84) satisfies the active-set SDCMPCC-LICQ of Definition 5 at every feasible point. Equivalently, the unique slack lift $((X,S),(X,-S))$ of every feasible $(X,S)$ satisfies this condition. This conclusion does not require strict complementarity or $\operatorname{rank}(X)=r$.

The proof is given in Appendix C.1. The threshold $r+\vartheta\in(r,r+1)$ enforces the integer rank bound. At a feasible pair with $S$ an orthogonal projector, $\left\lVert I-S\right\rVert_{F}^{2}=n-\operatorname{rank}(S)$ is an integer, so the scalar inequality is strict.

###### Corollary 4 (Absence of singular M-multipliers for Family $\mathrm{I}$)

For the constraint representation (85) of Family $\mathrm{I}$, no feasible point of (84) admits a singular M-multiplier.

The proof is given in Appendix C.1.

###### Remark 8 (Dependence on the constraint representation)

The formulation in Ding et al. (2014) uses an auxiliary matrix $U$ satisfying

$$\operatorname{tr}(U)=r,\qquad U\succeq 0,\qquad(X,U-I)\in\Omega,$$

in addition to $\operatorname{diag}(X)=\mathbf{1}$. If $\operatorname{rank}(X)=r$, complementarity implies that $U$ acts as the identity on $\operatorname{range}(X)$. Positive semidefiniteness and the trace equality then force $U=P_{X}$, where $P_{X}$ is the orthogonal projector onto $\operatorname{range}(X)$. At this point, the pair $(X,U-I)$ is strictly complementary. Set the trace multiplier to $\tau=1$, the diagonal-equality multiplier to zero, and

$$W=-(I-P_{X}),\qquad(\Gamma^{G},\Gamma^{H})=(0,-P_{X}).$$

Then $W\in N_{\mathbb{S}^{n}_{+}}(U)$ and

$$(\Gamma^{G},\Gamma^{H})\in\widehat{N}_{\Omega}(X,U-I)\subseteq N^{\operatorname{lim}}_{\Omega}(X,U-I),$$

as follows from the normal-cone formula in (Ding et al., 2014, Proposition 3.2). Moreover,

$$\Gamma^{G}=0,\qquad\tau I+W+\Gamma^{H}=0.$$

Thus the earlier constraint representation admits a nonzero abnormal multiplier at every feasible point with $\operatorname{rank}(X)=r$. In contrast, Corollary 4 excludes singular M-multipliers at every feasible point of (84).

###### Proposition 10 (Inner level boundedness for Family $\mathrm{I}$)

Fix $\rho>0$ and any safeguarded multiplier vector $\Upsilon$. For every $x^{0}$ in the inner domain, the sublevel set $\mathcal{S}_{\rho}(x^{0})$ in (42) is bounded.

The proof is given in Appendix C.1.

#### A feasible reference point for Family $\mathrm{I}$.

For $e=\mathbf{1}\in\mathbb{R}^{n}$, set

$$X^{\mathrm{ref}}=ee^{\top},\qquad S^{\mathrm{ref}}=I-\frac{ee^{\top}}{n},\qquad x^{\mathrm{ref}}=((X^{\mathrm{ref}},S^{\mathrm{ref}}),(X^{\mathrm{ref}},-S^{\mathrm{ref}})).$$

This point is feasible: $\operatorname{diag}X^{\mathrm{ref}}=e$, $X^{\mathrm{ref}}S^{\mathrm{ref}}=0$, both matrices are positive semidefinite, and $\|I-S^{\mathrm{ref}}\|_{F}^{2}=1<r+\vartheta$ for $r\geq 1$. Lemma 2 therefore applies with $f(w^{\mathrm{ref}})=\tfrac{1}{2}\|ee^{\top}-C_{\mathrm{obs}}\|_{F}^{2}$. For the inequality term, $g(w^{\mathrm{ref}})=1-r-\vartheta<0$ and $\bar{\lambda}^{k}\geq 0$ give $(g(w^{\mathrm{ref}})+\bar{\lambda}^{k}/\rho_{k})_{+}\leq\bar{\lambda}^{k}/\rho_{k}$. The reference point is determined by the dimension $n$.

#### Planted instances and exact relative noise.

We first construct a planted feasible pair $(X^{\star},S^{\star})$ with prescribed ranks and common kernel dimension, then perturb $X^{\star}$ to obtain the observations. Let $n\geq 2$ and choose integers $r,d_{0}$ satisfying $1\leq r\leq n$ and $0\leq d_{0}\leq r-1$. Set $r_{0}:=r-d_{0}$, so $1\leq r_{0}\leq r$. Generate $\widetilde{F}\in\mathbb{R}^{n\times r_{0}}$ with independent standard normal entries and normalize every row,

$$F_{i:}:=\frac{\widetilde{F}_{i:}}{\left\lVert\widetilde{F}_{i:}\right\rVert_{2}},\qquad X^{\star}:=FF^{\top}.$$

With probability one, the normalization is well defined and preserves the full column rank of $\widetilde{F}$. Hence $X^{\star}\succeq 0$, $\operatorname{diag}(X^{\star})=\mathbf{1}$, and $\operatorname{rank}(X^{\star})=r_{0}$. Let $Q_{X}\in\mathbb{R}^{n\times r_{0}}$ have orthonormal columns spanning $\operatorname{range}(X^{\star})$, and choose $Q_{0}\in\mathbb{R}^{n\times d_{0}}$ with orthonormal columns in $\ker X^{\star}$. Define

$$S^{\star}:=I-Q_{X}Q_{X}^{\top}-Q_{0}Q_{0}^{\top}.$$

Consequently,

$$\operatorname{rank}(S^{\star})=n-r,\qquad X^{\star}S^{\star}=0,\qquad\left\lVert I-S^{\star}\right\rVert_{F}^{2}=r,$$

and $\dim(\ker X^{\star}\cap\ker S^{\star})=d_{0}$. The scalar inequality is strictly satisfied, with $g(X^{\star},S^{\star})=-\vartheta$. The parameter $d_{0}$ jointly specifies the planted common kernel dimension and rank $r_{0}=r-d_{0}$. The spectral partition at termination is determined from the retained joint spectral representation.

To obtain observations at a prescribed relative noise level, draw $\widetilde{E}\in\mathbb{R}^{n\times n}$ with independent standard normal entries and set

$$\displaystyle E_{0} \displaystyle:=\frac{\widetilde{E}+\widetilde{E}^{\top}}{2}-\operatorname{Diag}\!\left(\operatorname{diag}\!\left(\frac{\widetilde{E}+\widetilde{E}^{\top}}{2}\right)\right),$$

$$\displaystyle E \displaystyle:=\frac{E_{0}}{\left\lVert E_{0}\right\rVert_{F}},$$

$$\displaystyle C_{\mathrm{obs}} \displaystyle:=X^{\star}+\eta_{\mathrm{rel}}\left\lVert X^{\star}\right\rVert_{F}E,\qquad\eta_{\mathrm{rel}}\in\{0.01,0.05\}.$$

Since $n\geq 2$, $E_{0}$ is nonzero with probability one, so its normalization is well defined. It follows that

$$\operatorname{diag}(C_{\mathrm{obs}})=\mathbf{1},\qquad\frac{\left\lVert C_{\mathrm{obs}}-X^{\star}\right\rVert_{F}}{\left\lVert X^{\star}\right\rVert_{F}}=\eta_{\mathrm{rel}}.$$

For fixed $(n,r,d_{0},\text{seed})$, the same normalized direction $E$ is used at both relative noise levels.

All Family $\mathrm{I}$ experiments use $\vartheta=1/2$. The test grid is

$$(n,r)\in\{(20,5),(30,8),(50,10),(100,20)\},\quad d_{0}\in\{0,2\},\quad\eta_{\mathrm{rel}}\in\{0.01,0.05\},$$

with five seeds for every parameter group. The experiments use the implementation settings in Section 6.1. The $w$-block is treated by L-BFGS with an analytic blockwise fallback. The per-run time limits are $5400$ seconds. Time limits are checked at algorithmic checkpoints.

Table 1: Finite-budget results for Family $\mathrm{I}$. Residuals and solver times are medians over five runs per parameter group; $M/N$ denotes successful runs over planned runs. Time is the solver wall-clock time, including candidate generation, witness evaluation, and checkpoint storage.

| $d_{0}$ | $n$ | $r$ | $\eta_{\mathrm{rel}}$ | $M/N$ | $R_{M,\Gamma}$ | $r_{\mathrm{stat}}$ | $r_{M,\Gamma}$ | $r_{\mathrm{pri}}$ | Time (s) |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 20 | 5 | 0.01 | 5/5 | $6.74\!\times\!10^{-5}$ | $6.74\!\times\!10^{-5}$ | $2.75\!\times\!10^{-6}$ | $2.84\!\times\!10^{-5}$ | 1.18 |
| 0 | 20 | 5 | 0.05 | 5/5 | $8.72\!\times\!10^{-5}$ | $1.27\!\times\!10^{-5}$ | $7.03\!\times\!10^{-7}$ | $8.72\!\times\!10^{-5}$ | 2.31 |
| 0 | 30 | 8 | 0.01 | 5/5 | $7.11\!\times\!10^{-5}$ | $7.11\!\times\!10^{-5}$ | $4.83\!\times\!10^{-6}$ | $4.21\!\times\!10^{-5}$ | 1.02 |
| 0 | 30 | 8 | 0.05 | 5/5 | $9.21\!\times\!10^{-5}$ | $2.39\!\times\!10^{-5}$ | $1.60\!\times\!10^{-6}$ | $9.21\!\times\!10^{-5}$ | 2.40 |
| 0 | 50 | 10 | 0.01 | 5/5 | $7.05\!\times\!10^{-5}$ | $7.05\!\times\!10^{-5}$ | $3.36\!\times\!10^{-6}$ | $4.76\!\times\!10^{-5}$ | 1.83 |
| 0 | 50 | 10 | 0.05 | 5/5 | $9.06\!\times\!10^{-5}$ | $5.92\!\times\!10^{-6}$ | $3.20\!\times\!10^{-7}$ | $9.06\!\times\!10^{-5}$ | 4.65 |
| 0 | 100 | 20 | 0.01 | 5/5 | $5.25\!\times\!10^{-5}$ | $5.25\!\times\!10^{-5}$ | $2.92\!\times\!10^{-6}$ | $3.21\!\times\!10^{-5}$ | 5.91 |
| 0 | 100 | 20 | 0.05 | 5/5 | $7.96\!\times\!10^{-5}$ | $4.22\!\times\!10^{-6}$ | $3.10\!\times\!10^{-7}$ | $7.96\!\times\!10^{-5}$ | 46.02 |
| 2 | 20 | 5 | 0.01 | 5/5 | $7.43\!\times\!10^{-5}$ | $6.77\!\times\!10^{-5}$ | $6.44\!\times\!10^{-7}$ | $7.43\!\times\!10^{-5}$ | 1.74 |
| 2 | 20 | 5 | 0.05 | 5/5 | $9.11\!\times\!10^{-5}$ | $7.85\!\times\!10^{-6}$ | $1.04\!\times\!10^{-7}$ | $9.11\!\times\!10^{-5}$ | 3.69 |
| 2 | 30 | 8 | 0.01 | 5/5 | $6.78\!\times\!10^{-5}$ | $6.43\!\times\!10^{-5}$ | $1.47\!\times\!10^{-6}$ | $6.08\!\times\!10^{-5}$ | 1.69 |
| 2 | 30 | 8 | 0.05 | 5/5 | $9.65\!\times\!10^{-5}$ | $8.69\!\times\!10^{-6}$ | $2.53\!\times\!10^{-7}$ | $9.65\!\times\!10^{-5}$ | 3.41 |
| 2 | 50 | 10 | 0.01 | 5/5 | $8.06\!\times\!10^{-5}$ | $5.23\!\times\!10^{-5}$ | $1.15\!\times\!10^{-6}$ | $8.06\!\times\!10^{-5}$ | 2.57 |
| 2 | 50 | 10 | 0.05 | 5/5 | $9.02\!\times\!10^{-5}$ | $5.64\!\times\!10^{-6}$ | $1.34\!\times\!10^{-7}$ | $9.02\!\times\!10^{-5}$ | 5.34 |
| 2 | 100 | 20 | 0.01 | 5/5 | $8.60\!\times\!10^{-5}$ | $3.24\!\times\!10^{-5}$ | $1.62\!\times\!10^{-6}$ | $8.60\!\times\!10^{-5}$ | 6.90 |
| 2 | 100 | 20 | 0.05 | 5/5 | $8.64\!\times\!10^{-5}$ | $4.10\!\times\!10^{-6}$ | $2.05\!\times\!10^{-7}$ | $8.64\!\times\!10^{-5}$ | 59.44 |

### 6.3 Family $\mathrm{II}$: inverse linear SDP with a primal observation

Applications of inverse conic programming include portfolio selection and utility identification Iyengar and Kang (2005). Inverse SDP models also arise in structural design: Ghatrani and Ghate Ghatrani and Ghate (2024) study the recovery of constraint matrices and include inverse truss design among their applications. We use an observation-fitting inverse SDP with fixed constraint data, as described below.

Given an observed cost matrix $\widehat{C}\in\mathbb{S}^{n}$ and a primal observation $X_{\mathrm{obs}}\in\mathbb{S}^{n}$, we fit a cost matrix and a corresponding primal optimizer of the forward SDP $\min\{\langle C,U\rangle:\langle A,U\rangle=1,\ U\succeq 0\}$. Following the minimum-distance approach to noisy observations Aswani et al. (2018); Chan et al. (2025), the objective penalizes deviations from $\widehat{C}$ and $X_{\mathrm{obs}}$. This fixes the constraint data, unlike left-hand-side recovery in Ghatrani and Ghate (2024); related inverse SDCMPCC formulations also adjust right-hand sides Wu et al. (2016).

The dual of the forward SDP is

$$\max_{y\in\mathbb{R},\ S\in\mathbb{S}^{n}}\ y\quad\text{s.t.}\quad C-yA=S\succeq 0,$$

where $y$ is the scalar equality multiplier and $S$ is the dual slack. Write $A=\overline{A}/b_{0}$, with $b_{0}>0$ and $\overline{A}$ indefinite. The working dual coordinate $\widetilde{y}=y/b_{0}$ converts $yA+S=C$ into $C-\widetilde{y}\overline{A}-S=0$, giving

$$\displaystyle\min_{C,X,S,\widetilde{y}} \displaystyle\frac{1}{2}\left\lVert C-\widehat{C}\right\rVert_{F}^{2}+\frac{1}{2}\left\lVert X-X_{\mathrm{obs}}\right\rVert_{F}^{2}$$

$$\displaystyle\mathrm{s.t.} \displaystyle\langle A,X\rangle=1,$$

$$\displaystyle C-\widetilde{y}\,\overline{A}-S=0,$$

$$\displaystyle X\succeq 0,\qquad S\succeq 0,\qquad XS=0.$$

To express (88) in the form of (1), set

$$w=(C,X,S,\widetilde{y}),\qquad h(w)=\bigl(\langle A,X\rangle-1,\,C-\widetilde{y}\,\overline{A}-S\bigr).$$

Consistently with the sign convention in (1), define

$$G(w)=X,\qquad H(w)=-S.$$

Writing the equality multiplier as $\mu=(\sigma,T)\in\mathbb{R}\times\mathbb{S}^{n}$, the stationarity blocks are

$$\displaystyle s_{C} \displaystyle=C-\widehat{C}+T, \displaystyle s_{X} \displaystyle=X-X_{\mathrm{obs}}+\sigma A+M^{G},$$

$$\displaystyle s_{S} \displaystyle=-T-M^{H}, \displaystyle s_{\widetilde{y}} \displaystyle=-\langle\overline{A},T\rangle.$$

Thus

$$\displaystyle\|s_{w}\|^{2} \displaystyle=\|s_{C}\|_{F}^{2}+\|s_{X}\|_{F}^{2}+\|s_{S}\|_{F}^{2}+|s_{\widetilde{y}}|^{2},$$

$$\displaystyle\|h(w)\|^{2} \displaystyle=(\langle A,X\rangle-1)^{2}+\|C-\widetilde{y}\overline{A}-S\|_{F}^{2},\qquad\|\mu\|^{2}=\sigma^{2}+\|T\|_{F}^{2}.$$

In physical coordinates, the other stationarity blocks are unchanged and

$$s_{y}=-\langle A,T\rangle=\frac{s_{\widetilde{y}}}{b_{0}},\qquad\|s_{w}^{\mathrm{phys}}\|^{2}=\|s_{C}\|_{F}^{2}+\|s_{X}\|_{F}^{2}+\|s_{S}\|_{F}^{2}+b_{0}^{-2}|s_{\widetilde{y}}|^{2}.$$

For each fixed $b_{0}>0$, this invertible change of variables preserves exact stationarity. A common finite tolerance in working coordinates does not give a common physical-coordinate tolerance across instances with small $b_{0}$.

The forward single-equality SDP is strictly feasible. To see this, choose a unit eigenvector $v$ of $A$ with eigenvalue $\alpha>0$ and take $\epsilon>0$ small enough that $1-\epsilon\operatorname{tr}(A)>0$. Then

$$U_{\epsilon}:=\epsilon I+\frac{1-\epsilon\operatorname{tr}(A)}{\alpha}vv^{\top}\succ 0,\qquad\langle A,U_{\epsilon}\rangle=1.$$

By Slater’s theorem, a finite optimal value of the forward problem is attained by its dual. Every forward optimal solution can therefore be paired with $y$ and $S=C-yA\succeq 0$ satisfying $XS=0$. Thus the KKT representation is complete for this family whenever a forward optimum exists. Strict feasibility alone does not guarantee a finite forward optimal value for every cost matrix $C$.

#### Constraint qualification and inner level boundedness.

###### Proposition 11 (Active-set SDCMPCC-LICQ for Family $\mathrm{II}$)

The unique slack lift $((C,X,S,\widetilde{y}),(X,-S))$ of every feasible point of (88) satisfies the active-set SDCMPCC-LICQ of Definition 5.

The proof in Appendix C.2 uses the single equality $\langle A,X\rangle=1$ and does not require $A$ to be indefinite. The following level-boundedness result uses indefiniteness.

###### Proposition 12 (Inner level boundedness for Family $\mathrm{II}$)

Suppose that $\overline{A}$ is indefinite. Fix $\rho>0$ and any safeguarded multiplier vector $\Upsilon$. For every $x^{0}$ in the inner domain, the sublevel set $\mathcal{S}_{\rho}(x^{0})$ in (42) is bounded.

The proof is given in Appendix C.2.

#### A feasible reference point for Family $\mathrm{II}$.

Choose a unit eigenvector $v$ of $A$ with $Av=\alpha v$ and $\alpha>0$, and set

$$X^{\mathrm{ref}}=\frac{vv^{\top}}{\alpha},\qquad C^{\mathrm{ref}}=S^{\mathrm{ref}}=0,\qquad\widetilde{y}^{\mathrm{ref}}=0.$$

Then $\langle A,X^{\mathrm{ref}}\rangle=1$, the matrix equality holds, and the complementarity conditions hold. Pairing these variables with $(Y^{\mathrm{ref}},Z^{\mathrm{ref}})=(X^{\mathrm{ref}},0)$ gives a feasible reference for (2), with $f(w^{\mathrm{ref}})=\tfrac{1}{2}\|\widehat{C}\|_{F}^{2}+\tfrac{1}{2}\|vv^{\top}/\alpha-X_{\mathrm{obs}}\|_{F}^{2}$. A positive eigenvalue suffices for this construction. Indefiniteness is still used to bound the remaining variables in the model-level convergence result below.

The model bounds and the reference-point comparison give the following conclusion for both families.

###### Corollary 5 (Outer boundedness with feasible-reference comparison)

Fix an instance of Family $\mathrm{I}$ or Family $\mathrm{II}$, with $\overline{A}$ indefinite in the latter case. Consider an infinite run of Algorithm 1 with Step 1 omitted, completed Step 3 solves, and $\nu_{k}\to 0$. Supply the corresponding feasible reference point in (86) or (90) and enforce (23) at every outer iteration. Then the primal outer sequence is bounded and has a nonempty set of accumulation points. Every accumulation point is M-stationary for the corresponding SDCMPCC and its slack reformulation. If Step 1 is retained with positive stopping tolerances, the algorithm terminates after finitely many outer iterations, provided every inner solve completes.

The proof is given in Appendix C.3. A common AL upper bound yields the stated convergence conclusions, and Lemma 2 provides this bound under the feasible-reference comparison. For Family $\mathrm{I}$, the stationarity conclusion concerns the lifting, with the scope described in Remark 7. In all reported runs, $L_{k}(x^{k})<L_{k}(x^{\mathrm{ref}})$ at every outer iteration, so $x^{k,0}=x^{k}$. Accepted inner updates satisfy $L_{k}(x^{k+1})\leq L_{k}(x^{k,0})$.

Propositions 10 and 12 also ensure that each AL subproblem attains a global minimum: its initial sublevel set is nonempty and compact, and points outside it have larger objective values. At a minimizer $x_{*}=(w_{*},u_{*})$, the Fermat rule gives

$$\nabla_{w}L_{k}(x_{*})=0,\qquad-\nabla_{u}L_{k}(x_{*})\in\widehat{N}_{\Omega}(u_{*})\subseteq N^{\operatorname{lim}}_{\Omega}(u_{*}).$$

Thus a point satisfying Step 3 exists for every positive target. Proposition 5 and Corollary 2 further give finitely many accepted transitions under ideal block oracles and the stated parameter and error conditions. These existence statements do not guarantee that the practical routines return a candidate passing both acceptance tests within the allotted budget.

#### Planted instances and exact relative noise.

For integers $n\geq 2$ and $1\leq r\leq n-1$, draw an orthogonal matrix $Q=[Q_{X},Q_{S}]$, with $Q_{X}\in\mathbb{R}^{n\times r}$ and $Q_{S}\in\mathbb{R}^{n\times(n-r)}$, and use positive eigenvalues geometrically spaced from $1$ to $0.1$ to construct complementary matrices

$$X^{\star}=Q_{X}D_{X}Q_{X}^{\top},\qquad\overline{S}=Q_{S}D_{S}Q_{S}^{\top},$$

which are subsequently normalized to unit Frobenius norm. Thus, $X^{\star}\overline{S}=0$, $\operatorname{rank}(X^{\star})=r$, and $\operatorname{rank}(\overline{S})=n-r$. Both normalizations have nonzero denominators. Independently generate an indefinite matrix $\overline{A}$ with $\left\lVert\overline{A}\right\rVert_{F}=1$. The construction requires $\langle\overline{A},X^{\star}\rangle\neq 0$; resample if this inner product vanishes. Otherwise, change the sign of $\overline{A}$ if necessary so that $b_{0}:=\langle\overline{A},X^{\star}\rangle>0$, and set

$$A=\frac{\overline{A}}{b_{0}},\qquad\kappa=\left\lVert\overline{A}+\overline{S}\right\rVert_{F},$$

$$C^{\star}=\frac{\overline{A}+\overline{S}}{\kappa},\qquad S^{\star}=\frac{\overline{S}}{\kappa},\qquad\widetilde{y}^{\star}=\frac{1}{\kappa},\qquad y^{\star}=b_{0}\widetilde{y}^{\star}=\frac{b_{0}}{\kappa}.$$

Here $\kappa>0$: otherwise $\overline{A}=-\overline{S}\preceq 0$, contradicting indefiniteness. It follows that $\langle A,X^{\star}\rangle=1$, $C^{\star}-\widetilde{y}^{\star}\overline{A}-S^{\star}=0$, $X^{\star}S^{\star}=0$, and $\left\lVert C^{\star}\right\rVert_{F}=\left\lVert X^{\star}\right\rVert_{F}=1$. Equivalently, the physical dual multiplier satisfies $y^{\star}A+S^{\star}=C^{\star}$.

To construct the observed cost matrix, draw $\widetilde{E}_{ij}\overset{\mathrm{iid}}{\sim}\mathcal{N}(0,1)$ and set

$$E_{0}=\frac{\widetilde{E}+\widetilde{E}^{\top}}{2}-\left\langle\frac{\widetilde{E}+\widetilde{E}^{\top}}{2},\overline{A}\right\rangle\overline{A},\qquad E=\frac{E_{0}}{\left\lVert E_{0}\right\rVert_{F}}.$$

Since $\|\overline{A}\|_{F}=1$, this construction gives $\langle E_{0},\overline{A}\rangle=0$. For $n\geq 2$, $E_{0}\neq 0$ with probability one, and hence $\|E\|_{F}=1$ and $\langle E,\overline{A}\rangle=0$. The observations are

$$\widehat{C}=C^{\star}+\eta_{\mathrm{rel}}E,\qquad X_{\mathrm{obs}}=X^{\star},\qquad\eta_{\mathrm{rel}}\in\{0.01,0.05\}.$$

Because $\left\lVert C^{\star}\right\rVert_{F}=\left\lVert E\right\rVert_{F}=1$,

$$\frac{\left\lVert\widehat{C}-C^{\star}\right\rVert_{F}}{\left\lVert C^{\star}\right\rVert_{F}}=\eta_{\mathrm{rel}}.$$

The noise affects only the objective observation, so the planted primal–dual point remains feasible for every relative noise level.

We use $(n,r)\in\{(20,5),(30,8),(50,10),(100,20)\}$ and five seeds for each $(n,r,\eta_{\mathrm{rel}})$ group. The experiments use the implementation settings in Section 6.1 and a per-run time limit of $7200$ seconds. The quadratic $w$-block is solved by matrix-free conjugate gradients with absolute block-residual tests.

Table 2: Finite-budget results for Family $\mathrm{II}$. Each numerical column reports the median over five final complete outer tuples. $M/N$ denotes successful runs over planned runs. Time is the solver wall-clock time, including candidate generation, witness evaluation, and checkpoint storage.

| $n$ | $r$ | $\eta_{\mathrm{rel}}$ | $M/N$ | $R_{M,\Gamma}$ | $r_{\mathrm{stat}}$ | $r_{M,\Gamma}$ | $r_{\mathrm{pri}}$ | Time (s) |
|---|---|---|---|---|---|---|---|---|
| 20 | 5 | 0.01 | 5/5 | $8.67\!\times\!10^{-5}$ | $8.67\!\times\!10^{-5}$ | $8.64\!\times\!10^{-6}$ | $1.91\!\times\!10^{-6}$ | 4.09 |
| 20 | 5 | 0.05 | 5/5 | $7.44\!\times\!10^{-5}$ | $2.56\!\times\!10^{-5}$ | $6.76\!\times\!10^{-5}$ | $1.82\!\times\!10^{-5}$ | 2.34 |
| 30 | 8 | 0.01 | 5/5 | $8.71\!\times\!10^{-5}$ | $8.71\!\times\!10^{-5}$ | $6.75\!\times\!10^{-7}$ | $1.25\!\times\!10^{-6}$ | 9.65 |
| 30 | 8 | 0.05 | 5/5 | $8.57\!\times\!10^{-5}$ | $8.13\!\times\!10^{-5}$ | $3.00\!\times\!10^{-7}$ | $4.82\!\times\!10^{-6}$ | 5.76 |
| 50 | 10 | 0.01 | 5/5 | $8.61\!\times\!10^{-5}$ | $8.61\!\times\!10^{-5}$ | $3.02\!\times\!10^{-5}$ | $2.16\!\times\!10^{-6}$ | 42.03 |
| 50 | 10 | 0.05 | 5/5 | $8.09\!\times\!10^{-5}$ | $8.09\!\times\!10^{-5}$ | $2.95\!\times\!10^{-5}$ | $2.30\!\times\!10^{-6}$ | 40.20 |
| 100 | 20 | 0.01 | 5/5 | $8.38\!\times\!10^{-5}$ | $8.38\!\times\!10^{-5}$ | $3.02\!\times\!10^{-5}$ | $3.15\!\times\!10^{-6}$ | 82.42 |
| 100 | 20 | 0.05 | 5/5 | $8.12\!\times\!10^{-5}$ | $7.97\!\times\!10^{-5}$ | $2.95\!\times\!10^{-5}$ | $3.48\!\times\!10^{-6}$ | 91.41 |

For Family $\mathrm{II}$, we also report

$$e_{C}:=\frac{\|C-C^{\star}\|_{F}}{\|C^{\star}\|_{F}},\qquad e_{X}:=\frac{\|X-X^{\star}\|_{F}}{\|X^{\star}\|_{F}}.$$

Both denominators are one. The quantity $e_{C}$ measures the relative deviation from the clean cost matrix, while $e_{X}$ measures agreement with the observed primal target $X_{\mathrm{obs}}=X^{\star}$. The following rounded ranges summarize groupwise medians across the four tested dimensions:

$$\begin{array}[]{c|cc}\eta_{\mathrm{rel}}&e_{C}&e_{X}\\ \hline\cr 0.01&[7.70,8.26]\times 10^{-3}&[1.82,2.15]\times 10^{-3}\\ 0.05&[3.85,4.13]\times 10^{-2}&[9.11\times 10^{-3},1.08\times 10^{-2}]\end{array}$$

### 6.4 Discussion of the results

All $120$ planned runs satisfied the success criteria in Section 6.1 within the prescribed budgets: $80$ for Family $\mathrm{I}$ and $40$ for Family $\mathrm{II}$ (Tables 1 and 2). Across parameter groups, the median $R_{M,\Gamma}$ ranges from $5.25\times 10^{-5}$ to $9.65\times 10^{-5}$ for Family $\mathrm{I}$ and from $7.44\times 10^{-5}$ to $8.71\times 10^{-5}$ for Family $\mathrm{II}$.

Figures 1 and 2 summarize the final residuals and solver times. Median solver times range from $1.02$ to $59.44$ seconds for Family $\mathrm{I}$ and from $2.34$ to $91.41$ seconds for Family $\mathrm{II}$. For Family $\mathrm{I}$, the median time is larger at $\eta_{\mathrm{rel}}=0.05$ than at $\eta_{\mathrm{rel}}=0.01$ for every tested $(n,r,d_{0})$. Family $\mathrm{II}$ exhibits no consistent ordering of solver time between the two noise levels.

For Family $\mathrm{II}$, the group medians of both $e_{C}$ and $e_{X}$ are larger at $\eta_{\mathrm{rel}}=0.05$ than at $\eta_{\mathrm{rel}}=0.01$ in all four tested dimensions, as reported in Section 6.3. Here $e_{C}$ measures deviation from the clean cost matrix, while $e_{X}$ measures agreement with the observed primal target $X_{\mathrm{obs}}=X^{\star}$.

Figure 1: Final residuals and solver times for Family $\mathrm{I}$, using the group medians in Table 1. Each marker summarizes five runs at the indicated $(n,r)$, noise level, and $d_{0}$. Residuals are displayed in units of $10^{-5}$; the dashed line corresponds to $R_{M,\Gamma}=10^{-4}$. The time axis is logarithmic.

Figure 2: Final residuals and solver times for Family $\mathrm{II}$, using the group medians in Table 2. Each marker summarizes five runs at the indicated $(n,r)$ and noise level. The residual scale, reporting threshold, and logarithmic time axis are as in Figure 1.

## 7 Conclusion

SPALM applies the safeguarded augmented Lagrangian framework of Jia et al. Jia et al. (2023) to SDCMPCCs with a subproblem accuracy target defined by the limiting normal cone to $\Omega$. This target includes coupled first-order normals that a scalar orthogonality representation can omit even at strictly complementary points. Feasible slack candidates enforce complementarity, while smooth linking residuals control the distance of the matrix image to $\Omega$. For infinite outer sequences with vanishing absolute subproblem errors, feasible accumulation points are AM-stationary and, under AM-regularity, M-stationary. Active-set SDCMPCC-LICQ is sufficient for this regularity. When solving an augmented Lagrangian subproblem, the proximal alternating framework gives convergence of the full residual to zero along infinite accepted sequences under the stated level-boundedness, proximal-parameter, and error conditions. Square-summable block errors yield an $O(T^{-1/2})$ best-residual bound in accepted iterations.

Huber–Stiefel and fixed-basis procedures generate feasible slack candidates, whose acceptance requires descent tests and limiting-normal certificates. Spectral bounds quantify the objective gap of the fixed-basis candidates, but finite-budget candidate generation need not produce an accepted update. The correlation-matrix lifting has a compact feasible set and satisfies active-set SDCMPCC-LICQ at every feasible point. It preserves the projected feasible set and global optimal value. Its local geometry differs from that of the rank-constrained problem: a lifted M-stationary local minimizer can project to a point with a feasible first-order descent direction, as shown in Appendix D.

For the two model families, explicit feasible references and the comparison rule (23) give a uniform outer AL upper bound. Under the stated model assumptions, completed inner solves, and vanishing absolute errors, the resulting outer sequence is bounded and all its accumulation points are M-stationary.

The finite-budget experiments report successful termination in all $120$ runs for the lifting and a single-equality observation-fitting inverse SDP. Success combines absolute feasibility and stationarity tests with a normalized residual evaluated using a retained normal witness. These floating-point checks provide numerical evidence for the tested implementation. Further work should quantify the work required to generate accepted updates and develop validated error bounds for the normal-witness calculations.

## Appendix A Complete spectral characterization of $\mathcal{K}_{M}$

This appendix gives the full spectral characterization of $\mathcal{K}_{M}(u)=N^{\operatorname{lim}}_{\Omega}(u)$ from (Ding et al., 2014, Proposition 3.3 and Theorem 3.1). Fix $u=(Y,Z)\in\Omega$ and use the joint decomposition, spectral coordinates, and common multiplier space $\mathcal{K}_{W}(u)$ introduced in Subsection 2.1.

Let $\beta$ be the zero spectral index set associated with $u=(Y,Z)\in\Omega$. Within the zero block, identify $\beta$ with the local indices $\{1,\ldots,|\beta|\}$. Let $\mathcal{P}(\beta)$ consist of ordered triples of pairwise disjoint subsets whose union is $\beta$, with empty subsets allowed. Write

$$\mathbb{R}_{\succeq}^{|\beta|}:=\left\{a\in\mathbb{R}^{|\beta|}:a_{1}\geq\cdots\geq a_{|\beta|}\right\}.$$

For $a\in\mathbb{R}_{\succeq}^{|\beta|}$, let $D(a)$ denote the generalized first divided-difference matrix of $t\mapsto\max\{t,0\}$ at $a$, namely,

$$(D(a))_{ij}=\begin{cases}\displaystyle\frac{\max\{a_{i},0\}-\max\{a_{j},0\}}{a_{i}-a_{j}},&a_{i}\neq a_{j},\\[5.69054pt] 1,&a_{i}=a_{j}>0,\\ 0,&a_{i}=a_{j}\leq 0,\end{cases}\qquad i,j=1,\ldots,|\beta|.$$

Define

$$\mathbb{U}_{|\beta|}:=\left\{\overline{\Xi}\in\mathbb{S}^{|\beta|}:\overline{\Xi}=\lim_{k\to\infty}D(a^{k}),\ a^{k}\to 0,\ a^{k}\in\mathbb{R}_{\succeq}^{|\beta|}\right\}.$$

For any $\Xi_{1}\in\mathbb{U}_{|\beta|}$, choose a sequence $a^{k}$ realizing its divided-difference limit. After passing to a subsequence, the sign sets

$$\beta_{+}:=\{i:a_{i}^{k}>0\},\qquad\beta_{0}:=\{i:a_{i}^{k}=0\},\qquad\beta_{-}:=\{i:a_{i}^{k}<0\}$$

are independent of $k$. We call the resulting partition associated with $\Xi_{1}$; the same matrix $\Xi_{1}$ may admit more than one associated partition. Since the vectors $a^{k}$ are ordered, these sets occur in positive, zero, and negative order. Thus there is a partition

$$\pi(\beta):=(\beta_{+},\beta_{0},\beta_{-})\in\mathcal{P}(\beta)$$

such that

$$\Xi_{1}=\begin{bmatrix}E_{\beta_{+}\beta_{+}}&E_{\beta_{+}\beta_{0}}&(\Xi_{1})_{\beta_{+}\beta_{-}}\\ E_{\beta_{+}\beta_{0}}^{\top}&0&0\\ (\Xi_{1})_{\beta_{+}\beta_{-}}^{\top}&0&0\end{bmatrix},$$

where every entry of $(\Xi_{1})_{\beta_{+}\beta_{-}}$ belongs to $[0,1]$.

For this choice of the realizing sequence and partition, define

$$\Xi_{2}:=\begin{bmatrix}0&0&E_{\beta_{+}\beta_{-}}-(\Xi_{1})_{\beta_{+}\beta_{-}}\\ 0&0&E_{\beta_{0}\beta_{-}}\\ \bigl(E_{\beta_{+}\beta_{-}}-(\Xi_{1})_{\beta_{+}\beta_{-}}\bigr)^{\top}&E_{\beta_{0}\beta_{-}}^{\top}&E_{\beta_{-}\beta_{-}}\end{bmatrix}.$$

For $Q\in\mathbb{O}^{|\beta|}$, $Q_{\beta_{0}}$ denotes the submatrix of $Q$ formed by the columns corresponding to the index set $\beta_{0}$.

With these objects, the limiting normal cone has the following spectral representation:

$$\displaystyle\mathcal{K}_{M}(u)=\Bigl\{(\Gamma^{Y},\Gamma^{Z})\in\mathcal{K}_{W}(u): \displaystyle\text{there exist }Q\in\mathbb{O}^{|\beta|}\text{ and }\Xi_{1}\in\mathbb{U}_{|\beta|}\text{ with an associated partition }$$

$$\displaystyle\pi(\beta)=(\beta_{+},\beta_{0},\beta_{-})\text{ and matrix }\Xi_{2}\text{ such that}$$

$$\displaystyle\Xi_{1}\circ\bigl(Q^{\top}\widetilde{\Gamma}^{Y}_{\beta\beta}Q\bigr)+\Xi_{2}\circ\bigl(Q^{\top}\widetilde{\Gamma}^{Z}_{\beta\beta}Q\bigr)=0,$$

$$\displaystyle Q_{\beta_{0}}^{\top}\widetilde{\Gamma}^{Y}_{\beta\beta}Q_{\beta_{0}}\preceq 0,\qquad Q_{\beta_{0}}^{\top}\widetilde{\Gamma}^{Z}_{\beta\beta}Q_{\beta_{0}}\succeq 0\Bigr\}.$$

All conditions involving empty index sets are vacuous. If $\beta=\varnothing$, the degenerate-block conditions disappear and $\mathcal{K}_{M}(u)=\mathcal{K}_{W}(u)$. If $Y+Z=0$, then $Y=Z=0$ and $\mathcal{K}_{W}(u)=\mathbb{S}^{n}\times\mathbb{S}^{n}$; the formula reduces to the limiting normal cone at the origin. The union in this characterization ranges over all such choices of $Q$, $\Xi_{1}$, and associated partition. Both the divided-difference limit and its associated sign partition are required; entrywise bounds on the mixed block alone do not characterize the admissible choices.

## Appendix B Proof of the fixed-basis objective-gap bound

###### Proof (Proof of Proposition 7)

Set $\mathcal{D}:=\begin{pmatrix}A_{+}^{2}&0\\ 0&B_{-}^{2}\end{pmatrix}\in\mathbb{S}^{2n}$, with $A_{+},B_{-}$ the spectral positive and negative parts. For each column $p_{i}$ of $P\in\mathbb{O}^{n}$, choose $q_{i}=(p_{i},0)$ if $(p_{i}^{\top}Ap_{i})_{+}\geq(p_{i}^{\top}Bp_{i})_{-}$, and $q_{i}=(0,p_{i})$ otherwise. The vectors $q_{i}$ are orthonormal. Jensen’s inequality for $t\mapsto(t_{+})^{2}$, applied in an eigenbasis of $A$ or $-B$, gives

$$F(P)\leq\sum_{i=1}^{n}q_{i}^{\top}\mathcal{D}q_{i}\leq\sum_{j=1}^{n}\lambda_{j}^{\downarrow}(\mathcal{D})=U_{\mathrm{spec}}.$$

For the second inequality, write the rank-$n$ orthogonal projector $\sum_{i}q_{i}q_{i}^{\top}$ in an eigenbasis of $\mathcal{D}$: its diagonal entries lie in $[0,1]$ and sum to $n$, so their weighted sum is at most the sum of the $n$ largest eigenvalues. Equation (60) now gives $L_{\mathrm{spec}}\leq v_{\star}\leq V_{A}$.

To obtain (74), select $n$ entries attaining $U_{\mathrm{spec}}$ from the two spectral lists. If $k$ come from the $A$-list, pair these with the $k$ unselected $B$ entries, and pair the other $A$ entries with the selected $B$ entries. Each selected entry is at least its partner, so the sum of maxima is $U_{\mathrm{spec}}$. Ties are arbitrary but the orderings of $P_{B}$ and $\lambda(B)$ must agree.

Finally, $\operatorname{diag}(P_{A}^{\top}BP_{A})=T\lambda(B)$. On $[-R_{0},R_{0}]$, the functions $\phi_{i}(s):=\max\{(\lambda_{i}(A))_{+}^{2},(s_{-})^{2}\}$ are $2R_{0}$-Lipschitz. Hence

$$\displaystyle V_{A}-L_{\mathrm{spec}} \displaystyle=\sum_{i}\bigl[\phi_{i}(\lambda_{i}(B))-\phi_{i}((T\lambda(B))_{i})\bigr]$$

$$\displaystyle\leq 2R_{0}\|(I-T)\lambda(B)\|_{1}\leq 2\sqrt{n}\,R_{0}\|I-T\|_{2}\|B\|_{F}.$$

Together with $L_{\mathrm{spec}}\leq v_{\star}\leq V_{A}$, this proves the claim.

## Appendix C Verification of the assumptions for the numerical models

### C.1 Family $\mathrm{I}$

###### Proof (Proof of Proposition 9)

Let $((\bar{X},\bar{S}),(\bar{Y},\bar{Z}))\in\widetilde{\mathcal{F}}$ be a feasible point of the induced slack reformulation. The linking equalities give $\bar{Y}=\bar{X}$ and $\bar{Z}=-\bar{S}$. By Proposition 2, consider a scalar $\lambda$, a vector $\mu\in\mathbb{R}^{n}$, and matrices $\Gamma^{Y},\Gamma^{Z}\in\mathbb{S}^{n}$ satisfying the homogeneous reduced system. With $D:=\operatorname{Diag}(\mu)$, its two stationarity equations and spectral relation are

$$D+\Gamma^{Y}=0,\qquad 2\lambda(\bar{S}-I)-\Gamma^{Z}=0,\qquad\bar{X}\Gamma^{Y}+\Gamma^{Z}\bar{S}=0,$$

where $\lambda=0$ whenever the scalar inequality is inactive and $\lambda$ is unrestricted when it is active. Eliminating $\Gamma^{Y}$ and $\Gamma^{Z}$ gives

$$-\bar{X}D+2\lambda(\bar{S}-I)\bar{S}=0.$$

Since $\bar{X}\bar{S}=0$, the two terms are orthogonal because

$$\left\langle\bar{X}D,(\bar{S}-I)\bar{S}\right\rangle=\operatorname{tr}\!\bigl(D\bar{X}(\bar{S}-I)\bar{S}\bigr)=0.$$

Hence

$$\left\lVert\bar{X}D\right\rVert_{F}^{2}+4\lambda^{2}\left\lVert(\bar{S}-I)\bar{S}\right\rVert_{F}^{2}=0.$$

Thus $\bar{X}D=0$; since $\operatorname{diag}(\bar{X})=\mathbf{1}$, $(\bar{X}D)_{ii}=\bar{X}_{ii}\mu_{i}=\mu_{i}$, and hence $\mu=0$. If the inequality is inactive, then $\lambda=0$. If it is active and $\lambda\neq 0$, then $(\bar{S}-I)\bar{S}=0$, so $\bar{S}$ is an orthogonal projector. Consequently $\left\lVert I-\bar{S}\right\rVert_{F}^{2}$ is an integer, contradicting $\left\lVert I-\bar{S}\right\rVert_{F}^{2}=r+\vartheta\in(r,r+1)$. Therefore $\lambda=0$, and the stationarity equations yield $\Gamma^{Y}=\Gamma^{Z}=0$.

###### Proof (Proof of Corollary 4)

Proposition 9 excludes nonzero homogeneous tuples in the full linearized multiplier space, and hence in the smaller set of actual normal-cone multipliers.

###### Proof (Proof of Proposition 10)

Fix $\rho>0$ and the multipliers. Let $c:=L_{\rho}(x^{0})$ and take any $x=(X,S,Y,Z)\in\mathcal{S}_{\rho}(x^{0})$. All terms in (20) are nonnegative. The objective therefore bounds $X$, while

$$\left(g(X,S)+\frac{\lambda}{\rho}\right)_{+}\leq\sqrt{\frac{2c}{\rho}}$$

implies

$$\|I-S\|_{F}^{2}\leq r+\vartheta+\sqrt{\frac{2c}{\rho}}-\frac{\lambda}{\rho}.$$

Thus $S$ is bounded. Keeping the multiplier shifts in the linking terms gives

$$\|X-Y\|_{F}\leq\sqrt{\frac{2c}{\rho}}+\frac{\|M^{G}\|_{F}}{\rho},\qquad\|S+Z\|_{F}\leq\sqrt{\frac{2c}{\rho}}+\frac{\|M^{H}\|_{F}}{\rho}.$$

Hence $Y$ and $Z$ are bounded as well. These bounds depend on $\rho$ and the multipliers.

### C.2 Family $\mathrm{II}$

###### Proof (Proof of Proposition 11)

Let $(\bar{w},(\bar{Y},\bar{Z}))\in\widetilde{\mathcal{F}}$ be feasible for the induced slack reformulation, where $\bar{w}=(\bar{C},\bar{X},\bar{S},\widetilde{y}_{0})$. Thus $\bar{Y}=\bar{X}$ and $\bar{Z}=-\bar{S}$. In the reduced system of Proposition 2, write the equality multiplier as $(\sigma,T)\in\mathbb{R}\times\mathbb{S}^{n}$. The stationarity equations with respect to $C,X,S,\widetilde{y}$, respectively, are

$$T=0,\qquad\sigma A+\Gamma^{Y}=0,\qquad-T-\Gamma^{Z}=0,\qquad-\langle\overline{A},T\rangle=0.$$

Thus $T=\Gamma^{Z}=0$ and $\Gamma^{Y}=-\sigma A$. The spectral relation gives $\sigma\bar{X}A=0$. Taking the trace and using $\langle A,\bar{X}\rangle=1$ yields $\sigma=0$. Hence all equality and spectral multipliers vanish.

###### Proof (Proof of Proposition 12)

Fix $\rho>0$ and the multipliers, and write the equality multiplier as $\mu=(\sigma,T)$. Set $c:=L_{\rho}(x^{0})$ and $\delta:=\sqrt{2c/\rho}$. For any point in $\mathcal{S}_{\rho}(x^{0})$, the nonnegative objective terms in (20) bound $C$ and $X$. Set $Q:=S+Z$ and $E:=C-\widetilde{y}\,\overline{A}-S$. The shifted linking and equality penalties give

$$\displaystyle\|X-Y\|_{F} \displaystyle\leq\delta+\frac{\|M^{G}\|_{F}}{\rho},\qquad\|Q\|_{F}\leq\delta+\frac{\|M^{H}\|_{F}}{\rho},$$

$$\displaystyle\|E\|_{F} \displaystyle\leq\delta+\frac{\|T\|_{F}}{\rho}.$$

Thus $Y$, $Q$, and $E$ are bounded throughout the sublevel set. Since $P:=-Z\succeq 0$ and $S=Q+P$,

$$R:=\widetilde{y}\,\overline{A}+P=C-Q-E$$

is bounded. Let $v_{+}$ and $v_{-}$ be unit eigenvectors of $\overline{A}$ associated with eigenvalues $\alpha_{+}>0$ and $\alpha_{-}<0$. Since $P\succeq 0$,

$$\widetilde{y}\alpha_{+}\leq v_{+}^{\top}Rv_{+},\qquad\widetilde{y}\alpha_{-}\leq v_{-}^{\top}Rv_{-}.$$

Choose $M$ so that $\left\lVert R\right\rVert_{2}\leq M$ throughout the sublevel set. Then

$$-\frac{M}{|\alpha_{-}|}\leq\widetilde{y}\leq\frac{M}{\alpha_{+}}.$$

Consequently $P=R-\widetilde{y}\,\overline{A}$ is bounded, and hence so are $Z=-P$ and $S=Q+P$.

These sublevel-set bounds depend on both signs of the spectrum of $\overline{A}$ and need not be uniform across instances or outer iterations. The indefiniteness assumption cannot be discarded from this result. For example, if $0\neq\overline{A}\succeq 0$, the inner-domain ray

$$C=X=Y=0,\qquad\widetilde{y}=-t,\qquad S=t\overline{A},\qquad Z=-t\overline{A},\qquad t\geq 0,$$

has $(Y,Z)\in\Omega$, zero linking and matrix-equality residuals, and scalar-equality residual $-1$. For fixed multipliers and $\rho$, the augmented Lagrangian is constant along this unbounded ray. Hence any sublevel set whose reference point lies on the ray is unbounded.

### C.3 Uniform bounds across outer iterations

###### Proof (Proof of Corollary 5)

Lemma 2 gives $L_{k}(x^{k+1})\leq\bar{L}:=\bar{L}_{\mathrm{ref}}$ for every $k$. Both objectives are nonnegative, so $\bar{L}\geq 0$. Using $\rho_{k}\geq\rho_{0}>0$ and $\|\bar{\Upsilon}^{k}\|\leq M_{\mathrm{saf}}$ in the squared-distance form of $L_{k}$ gives

$$\displaystyle\operatorname{dist}(\Psi(x^{k+1}),C) \displaystyle\leq\operatorname{dist}\left(\Psi(x^{k+1})+\frac{\bar{\Upsilon}^{k}}{\rho_{k}},C\right)+\frac{M_{\mathrm{saf}}}{\rho_{k}}$$

$$\displaystyle\leq\sqrt{\frac{2\bar{L}}{\rho_{k}}}+\frac{M_{\mathrm{saf}}}{\rho_{k}}\leq D:=\sqrt{\frac{2\bar{L}}{\rho_{0}}}+\frac{M_{\mathrm{saf}}}{\rho_{0}}.$$

Thus every equality residual, linking residual and inequality positive part is uniformly bounded by $D$, without an upper bound on $\rho_{k}$.

For Family $\mathrm{I}$, the objective and the inequality positive part yield

$$\|X^{k+1}\|_{F}\leq\|C_{\mathrm{obs}}\|_{F}+\sqrt{2\bar{L}},\qquad\|I-S^{k+1}\|_{F}^{2}\leq r+\vartheta+D.$$

Hence $X,S$ are bounded, and the linking residuals bound $Y,Z$. These estimates apply to the possibly infeasible outer points.

For Family $\mathrm{II}$, the objective bounds $C,X$. Suppress the superscript $k+1$ and set $E=C-\widetilde{y}\overline{A}-S$, $Q=S+Z$ and $P=-Z\succeq 0$. Then $\|E\|_{F},\|Q\|_{F}\leq D$, and

$$R:=C-Q-E=\widetilde{y}\overline{A}+P,\qquad\|R\|_{2}\leq M:=\|\widehat{C}\|_{F}+\sqrt{2\bar{L}}+2D.$$

For fixed unit eigenvectors $v_{+},v_{-}$ of $\overline{A}$ with eigenvalues $\alpha_{+}>0>\alpha_{-}$, positive semidefiniteness of $P$ gives

$$\widetilde{y}\alpha_{\pm}\leq v_{\pm}^{\top}Rv_{\pm},\qquad-\frac{M}{|\alpha_{-}|}\leq\widetilde{y}\leq\frac{M}{\alpha_{+}}.$$

Consequently $P$, $Z=-P$, $S=Q+P$ and $Y$ are bounded. The constants depend on the fixed instance and need not be uniform as its spectral gaps or $b_{0}$ vary.

Boundedness gives an accumulation point. Proposition 4(ii) makes every accumulation point feasible. Theorem 3.1, the model LICQ results, and Proposition 3 then give M-stationarity, with Proposition 1 transferring it through the unique slack lift. With positive stopping tolerances, any infinite run would have a feasible accumulation point and hence would satisfy Step 1 at a finite iteration by the stopping argument following Theorem 3.1.

## Appendix D A local limitation of the Family $\mathrm{I}$ lifting

Consider $n=3$, $r=2$, $C_{\mathrm{obs}}=I_{3}$, and

$$X_{0}=\mathbf{1}\mathbf{1}^{\top},\qquad S_{0}=I_{3}-\frac{1}{3}\mathbf{1}\mathbf{1}^{\top}.$$

Then $X_{0},S_{0}\succeq 0$, $X_{0}S_{0}=0$, and $\left\lVert I_{3}-S_{0}\right\rVert_{F}^{2}=1<r+\vartheta$, so $(X_{0},S_{0})$ is feasible for (84). The matrix $S_{0}$ has two positive eigenvalues. Hence every sufficiently close positive semidefinite matrix $S$ has rank at least two, and $XS=0$ then implies $\operatorname{rank}(X)\leq 1$. A rank-one correlation matrix has the form $ss^{\top}$ with $s\in\{\pm 1\}^{3}$; this is a finite set, and $X_{0}$ is its only member sufficiently close to $X_{0}$. Thus every lifted feasible point sufficiently close to $(X_{0},S_{0})$ has $X=X_{0}$ and the same objective value. In particular, $(X_{0},S_{0})$ is a non-strict local minimizer of the lifted problem.

For the original rank-constrained problem, let

$$X_{\theta}=\begin{pmatrix}1&\cos\theta&\cos\theta\\ \cos\theta&1&\cos(2\theta)\\ \cos\theta&\cos(2\theta)&1\end{pmatrix}.$$

This is the Gram matrix of the unit vectors $(1,0)^{\top}$, $(\cos\theta,\sin\theta)^{\top}$, and $(\cos\theta,-\sin\theta)^{\top}$. Therefore $X_{\theta}\succeq 0$, $\operatorname{diag}(X_{\theta})=\mathbf{1}$, $\operatorname{rank}(X_{\theta})\leq 2$, and $X_{\theta}\to X_{0}$. For all sufficiently small nonzero $\theta$,

$$\frac{1}{2}\left\lVert X_{\theta}-I_{3}\right\rVert_{F}^{2}=2\cos^{2}\theta+\cos^{2}(2\theta)<3=\frac{1}{2}\left\lVert X_{0}-I_{3}\right\rVert_{F}^{2}.$$

Moreover, with $t=\theta^{2}$ the path $X_{\sqrt{t}}$ is differentiable from the right at $t=0$, with

$$X_{\sqrt{t}}=X_{0}+tH+o(t),\qquad H=\begin{pmatrix}0&-\tfrac{1}{2}&-\tfrac{1}{2}\\ -\tfrac{1}{2}&0&-2\\ -\tfrac{1}{2}&-2&0\end{pmatrix}.$$

Thus $H$ is a Bouligand tangent direction to the original feasible set at $X_{0}$, and $\langle X_{0}-I_{3},H\rangle=-6$. Equivalently,

$$\left.\frac{d}{dt}\frac{1}{2}\left\lVert X_{\sqrt{t}}-I_{3}\right\rVert_{F}^{2}\right|_{t=0+}=-6<0.$$

Thus $X_{0}$ is neither a local minimizer nor first-order stationary with respect to feasible tangent directions of (83).

Nevertheless, $(X_{0},S_{0})$ is M-stationary for the lifted formulation. Indeed, the scalar inequality is inactive, and the multipliers

$$\lambda=0,\qquad\mu=-2\mathbf{1},\qquad\Gamma^{Y}=3S_{0},\qquad\Gamma^{Z}=0$$

satisfy

$$(X_{0}-I_{3})+\operatorname{Diag}(\mu)+\Gamma^{Y}=0,\qquad 2\lambda(S_{0}-I_{3})-\Gamma^{Z}=0.$$

At $u_{0}=(X_{0},-S_{0})$, the spectrum of $X_{0}-S_{0}$ is $\{3,-1,-1\}$, so the common zero block is empty and $\mathcal{K}_{M}(u_{0})=\mathcal{K}_{W}(u_{0})$. The pair $(\Gamma^{Y},\Gamma^{Z})$ satisfies the corresponding spectral relations: $\Gamma^{Y}=3S_{0}$ has only a $\gamma\gamma$ block, while $\Gamma^{Z}=0$. This example shows that a lifted M-stationary local minimizer need not project to a local minimizer or a point stationary with respect to feasible tangent directions of the original rank-constrained problem.

## Appendix E NP-hardness of exact slack projection

###### Proof

We establish the hardness claim in Remark 4 by reducing Simple Max-Cut Garey et al. (1976). Let $G$ be a simple unweighted graph on $n\geq 2$ vertices with adjacency entries $g_{ij}$, and denote its maximum cut size by $\operatorname{mc}(G)$. Set

$$\begin{gathered}d_{i}=i^{2},\qquad D=\operatorname{Diag}(d_{1},\ldots,d_{n}),\qquad C_{ij}=g_{ij}\frac{|d_{i}-d_{j}|}{ij},\\ \varepsilon=(1024n^{16})^{-1},\qquad A=D+\varepsilon C,\qquad B=-D+\varepsilon C.\end{gathered}$$

Throughout, $\|\cdot\|=\|\cdot\|_{F}$ and $[U,V]=UV-VU$. Put $b=\|C\|$, $H=DC+CD$, and $M=\|H\|$. Then $b\leq n^{2}$, $M\leq 2n^{4}$, and $\varepsilon b<1$, so $A\succ 0$ and $B\prec 0$.

Let $\mathcal{P}=\{R\in\mathbb{S}^{n}:R^{2}=R\}$. Every complementary pair has orthogonal supports. For fixed $R\in\mathcal{P}$, the minimizing supported pair is $Y=RAR$, $Z=(I-R)B(I-R)$. Writing $v(A,B)$ for the value of (57), expansion therefore gives

$$\displaystyle v(A,B) \displaystyle=c_{0}-\max_{R\in\mathcal{P}}h(R),\qquad c_{0}=\|D\|^{2}+\varepsilon^{2}b^{2},$$

$$\displaystyle h(R) \displaystyle=-\|[D,R]\|^{2}+2\varepsilon\langle H,R\rangle-\varepsilon^{2}\|[C,R]\|^{2}.$$

For a cut $S$, set $R_{S}=\operatorname{Diag}(\mathbf{1}_{S})$ and $Q_{S}=I-R_{S}$. On symmetric matrices $T=R_{S}TQ_{S}+Q_{S}TR_{S}$, define

$$q_{S}(T)=-\|[D,T]\|^{2}+2\varepsilon\langle H,T\rangle-\varepsilon^{2}\|[C,R_{S}]\|^{2}.$$

Let $T_{S}$ have cross-block entries $(T_{S})_{ij}=\varepsilon H_{ij}/(d_{i}-d_{j})^{2}$ for $i\in S$, $j\notin S$, with symmetric counterparts and zero same-side blocks. Completing squares yields

$$q_{S}(T)=8\varepsilon^{2}\operatorname{cut}_{G}(S)-\|[D,T-T_{S}]\|^{2},\qquad\|T_{S}\|\leq\varepsilon M.$$

Take a global maximizer $R$ of $h$, which exists by compactness of $\mathcal{P}$. Since $H$ has zero diagonal and $|d_{i}-d_{j}|\geq 1$ for $i\neq j$,

$$0\leq h(R)\leq-t^{2}+2\varepsilon Mt,\qquad t:=\|\operatorname{offdiag}R\|\leq 2\varepsilon M\leq\tfrac{1}{2}.$$

Round the diagonal of $R$ to obtain $R_{S}$ and write $\Delta=R-R_{S}=T+W$, where $T$ is the cross-block part. The identities $R_{ii}(1-R_{ii})=\sum_{j\neq i}R_{ij}^{2}$ and $R_{S}\Delta+\Delta R_{S}+\Delta^{2}=\Delta$ imply $\|\Delta\|\leq 2t$ and $\|W\|\leq\|\Delta\|^{2}\leq 4t^{2}$. The matrices $[D,T]$ and $[D,W]$ have disjoint block supports. Using $\|[C,R_{S}]\|\leq 2b$ and $\|[C,\Delta]\|\leq 4bt$, expansion gives

$$\displaystyle h(R) \displaystyle\leq q_{S}(T)+8\varepsilon Mt^{2}+24\varepsilon^{2}b^{2}t$$

$$\displaystyle\leq 8\varepsilon^{2}\operatorname{mc}(G)+32\varepsilon^{3}M^{3}+48\varepsilon^{3}b^{2}M$$

$$\displaystyle\leq 8\varepsilon^{2}\operatorname{mc}(G)+352\varepsilon^{3}n^{12}.$$

For the reverse bound, fix any cut $S$ and set $K=T_{S}R_{S}-R_{S}T_{S}$ and $\widetilde{R}=e^{K}R_{S}e^{-K}$. Then $K^{\top}=-K$, $[K,R_{S}]=T_{S}$, and $q:=\|K\|=\|T_{S}\|\leq\varepsilon M\leq\tfrac{1}{4}$. The first and second derivatives of $e^{sK}R_{S}e^{-sK}$ have norms at most $q$ and $2q^{2}$. Thus, for $\widetilde{\Delta}=\widetilde{R}-R_{S}$,

$$\|\widetilde{\Delta}\|\leq q,\qquad\|\widetilde{\Delta}-T_{S}\|\leq q^{2}.$$

Expanding $h$ and using these bounds yields

$$\displaystyle h(\widetilde{R}) \displaystyle\geq q_{S}(T_{S})-9n^{4}q^{3}-2\varepsilon Mq^{2}-9\varepsilon^{2}b^{2}q$$

$$\displaystyle\geq 8\varepsilon^{2}\operatorname{cut}_{G}(S)-106\varepsilon^{3}n^{16}.$$

Taking a maximum cut and combining both bounds gives

$$\left|v(A,B)-c_{0}+8\varepsilon^{2}\operatorname{mc}(G)\right|\leq 512\varepsilon^{3}n^{16}=\frac{\varepsilon^{2}}{2}.$$

Hence, for every integer $k$,

$$\operatorname{mc}(G)\geq k\quad\Longleftrightarrow\quad v(A,B)\leq c_{0}-8\varepsilon^{2}\left(k-\tfrac{1}{2}\right).$$

The matrices and threshold are rational, have polynomial encoding length, and can be constructed in polynomial time. This completes the reduction.
