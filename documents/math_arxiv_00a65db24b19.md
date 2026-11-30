---
url: https://arxiv.org/abs/2611.29522v1
published: 2026-11-22T14:49:31+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# Convergence of Nonmonotone Schemes to Viscosity Solutions via Local Comparison

We develop a convergence criterion for nonmonotone approximation schemes for Hamilton–Jacobi and fully nonlinear second-order equations. Under stability, consistency and suitable boundary assumptions, a local comparison hypothesis replaces monotonicity and yields convergence to viscosity solutions. For a semi-Lagrangian CWENO scheme for one-dimensional Hamilton–Jacobi equations, we establish convergence for bounded uniformly continuous initial data under $h=o(\tau)$, relaxing the previously required mesh condition $h=O(\tau^{2})$. We also prove convergence of a nonmonotone one-dimensional $Q^{2}$ scheme for Isaacs equations whose operator cannot be written as a monotone operator plus a perturbation vanishing uniformly on bounded grid functions.

## 1 Introduction

The convergence theorem of Barles and Souganidis [4] is a basic tool in the numerical analysis of Hamilton–Jacobi equations and fully nonlinear second-order equations. Stability, consistency, and monotonicity, together with comparison for the limiting equation, yield convergence to the viscosity solution. The order-preserving property is difficult to retain in higher-order polynomial reconstructions and finite element stencils. Positive-type discretizations of second-order HJB and fully nonlinear equations were studied in [8, 16]. Oberman [19] discussed monotonicity criteria and showed that stability alone need not ensure convergence; see also [3] for convergence rates of monotone HJB schemes.

We write the discrete equation as $S(\rho,x,r,V)=0$, where $\rho$ denotes the discretization parameters, $x$ is a grid node, $r$ is the value at that node, and $V$ contains the grid values entering the scheme. With our sign convention, Barles–Souganidis monotonicity reads

$$V\geq W\quad\Longrightarrow\quad S(\rho,x,r,V)\leq S(\rho,x,r,W).$$

Several approaches have been developed to deal with schemes that do not satisfy this condition, including filtered and nearly monotone schemes [14, 6], $\varepsilon$-monotonicity and related constructions [5, 22], filtered approximations for second-order HJB equations [7], and methods based on numerical moments and g-monotonicity [12, 13]. Another relaxation of monotonicity, based on comparison with smooth test functions and allowing for a different consistent comparison operator, was used in [9, 1]. In a different direction, Jensen and Smears [15] used elliptic projections to establish convergence of monotone finite element schemes for HJB equations that do not satisfy the usual consistency condition; see also [21] for a two-scale approximation of Isaacs equations.

Our starting point is that classical monotonicity is used when a numerical solution is compared with a smooth test function near a half-relaxed-limit contact point. We therefore require only the comparison needed in this situation, on finite grid patches and their stencil boundaries. If the numerical family crosses a shifted test function inside a patch while remaining ordered on its boundary, a suitable discrete inequality must hold at some interior node, not necessarily at a maximal crossing. Intermediate shifts and vanishing comparison errors are allowed. For earlier local comparison arguments, see, e.g., [18].

We incorporate this local comparison into a convergence criterion based on half-relaxed limits. The criterion retains the usual stability and consistency requirements, but allows comparison to be verified for an auxiliary numerical family and a local auxiliary operator. The auxiliary family must remain close to the original solution and satisfy the auxiliary equation up to a vanishing error; the auxiliary operator must be consistent with the same limiting equation. This makes it possible to recover the viscosity inequalities without assuming monotonicity of the original scheme. The usefulness of the criterion depends, of course, on whether its local comparison hypothesis can be checked in concrete examples.

The applications illustrate two sufficient conditions. For the semi-Lagrangian CWENO scheme of [10], we relax the mesh condition from $h=O(\tau^{2})$ to $h=o(\tau)$, allowing bounded uniformly continuous initial data. The proof uses the *monotone transfer mechanism*, which gives the local comparison by proposition 3.2. For the nonmonotone one-dimensional $Q^{2}$ Isaacs scheme, we prove convergence outside the class of monotone operators with perturbations vanishing uniformly on bounded grid functions. Here, local comparison follows from a *strict patchwise comparison* on aligned grid intervals, by proposition 3.5.

The paper is organized as follows. Section 2 introduces the local comparison hypothesis and proves the convergence criterion. Section 3 gives sufficient conditions based on monotone transfer and patchwise comparison. Section 4 establishes the CWENO convergence result, while Section 5 develops the one-dimensional $Q^{2}$ Isaacs application. Numerical tests are reported in Section 6, and Appendix A contains the technical auxiliary proofs.

## 2 A convergence criterion beyond monotonicity

Let $\Omega\subset\mathbb{R}^{d}$ be a bounded open set. We consider the fully nonlinear second order equation

$$\begin{cases}F(D^{2}u(x),Du(x),u(x),x)=0,&x\in\Omega,\\ u=g,&x\in\partial\Omega,\end{cases}$$

where $F:\mathbb{S}^{d}\times\mathbb{R}^{d}\times\mathbb{R}\times\overline{\Omega}\longrightarrow\mathbb{R}$ is a possibly discontinuous degenerate elliptic operator. Here $\mathbb{S}^{d}$ denotes the space of real symmetric $d\times d$ matrices. When $F$ is discontinuous, we denote by $F_{*}$ and $F^{*}$ its lower and upper semicontinuous envelopes, respectively.

###### Definition 2.1.

An upper semicontinuous function $u$ is a viscosity subsolution in $\Omega$ of (2.1) if, whenever $\phi\in C^{2}(\Omega)$ and $u-\phi$ has a local maximum at $x\in\Omega$,

$$F_{*}(D^{2}\phi(x),D\phi(x),u(x),x)\leq 0.$$

Similarly, a lower semicontinuous function $u$ is a viscosity supersolution of (2.1) if, whenever $u-\phi$ has a local minimum at $x$,

$$F^{*}(D^{2}\phi(x),D\phi(x),u(x),x)\geq 0.$$

A continuous function which is both a subsolution and a supersolution is a viscosity solution.

See [11] for viscosity solutions. The theorem below concerns the interior; boundary conditions and convergence are treated in remarks 2.6 and 2.7.

We now describe the discrete approximation. Let $\mathcal{R}\subset(0,\infty)$ be a set of discretization parameters having $0$ as an accumulation point. For each $\rho\in\mathcal{R}$, let $\mathcal{G}_{\rho}\subset\overline{\Omega}$ be a finite grid satisfying

$$\sup_{x\in\overline{\Omega}}\operatorname{dist}_{\star}(x,\mathcal{G}_{\rho})\longrightarrow 0\qquad\text{as }\rho\to 0,$$

where $|\cdot|_{\star}$ is a fixed norm on $\mathbb{R}^{d}$. All limits below are understood along $\rho\in\mathcal{R}$. A numerical scheme is written in the form

$$S(\rho,x,U^{\rho}(x),U^{\rho})=0,\qquad x\in\mathcal{G}_{\rho}\cap\Omega,$$

where $U^{\rho}:\mathcal{G}_{\rho}\to\mathbb{R}$ is a grid function. Here $\rho$ denotes the discretization, $x$ the grid node, $r=U^{\rho}(x)$ the central value, and $V=U^{\rho}$ the grid values. Write $\mathcal{S}_{\rho}[V](x):=S(\rho,x,V(x),V)$. We assume locality: for every $x\in\mathcal{G}_{\rho}\cap\Omega$ there is a finite set

$$\operatorname{St}_{\rho}(x)\subset\mathcal{G}_{\rho},\qquad x\in\operatorname{St}_{\rho}(x),$$

called the stencil of the scheme at $x$, such that $\mathcal{S}_{\rho}[V](x)$ depends on $V$ only through its values on $\operatorname{St}_{\rho}(x)$. We also require the stencil diameter to vanish locally: for every compact set $K\Subset\Omega$,

$$\sup_{x\in\mathcal{G}_{\rho}\cap K}\sup_{y\in\operatorname{St}_{\rho}(x)}|y-x|_{\star}\longrightarrow 0.$$

We retain stability and consistency and replace monotonicity by local comparison.

(H1) Stability. For all sufficiently small $\rho$, the discrete problem admits a grid function $u^{\rho}:\mathcal{G}_{\rho}\to\mathbb{R}$ satisfying the prescribed discrete boundary conditions and

$$\mathcal{S}_{\rho}[u^{\rho}](x)=0,\qquad x\in\mathcal{G}_{\rho}\cap\Omega.$$

Moreover, the family of discrete solutions is uniformly bounded:

$$\sup_{\rho}\|u^{\rho}\|_{\ell^{\infty}(\mathcal{G}_{\rho})}<\infty.$$

(H2) Consistency. For every $x\in\Omega$ and every $\phi\in C_{b}^{2}(\mathbb{R}^{d})$,

$$\displaystyle\limsup_{\begin{subarray}{c}\rho\downarrow 0,\ y\to x,\ \xi\to 0\\ y\in\mathcal{G}_{\rho}\cap\Omega\end{subarray}}\mathcal{S}_{\rho}[\phi+\xi](y) \displaystyle\leq F^{*}(D^{2}\phi(x),D\phi(x),\phi(x),x),$$

$$\displaystyle\liminf_{\begin{subarray}{c}\rho\downarrow 0,\ y\to x,\ \xi\to 0\\ y\in\mathcal{G}_{\rho}\cap\Omega\end{subarray}}\mathcal{S}_{\rho}[\phi+\xi](y) \displaystyle\geq F_{*}(D^{2}\phi(x),D\phi(x),\phi(x),x).$$

Here, as throughout the paper, a smooth function is identified with its restriction to the grid.

The operator is normalized as in (2.5): it corresponds to $S_{\mathrm{BS}}/\rho$ in [4]. This normalization matters when discrete inequalities include errors that must vanish with the mesh.

### 2.1 Local comparison

A *grid patch* is a nonempty finite set $D\subseteq\mathcal{G}_{\rho}\cap\Omega$. Because the stencils of nodes in $D$ may extend outside it, we define its stencil boundary by

$$\partial_{\rho}D:=\left(\bigcup_{x\in D}\operatorname{St}_{\rho}(x)\right)\setminus D,$$

. Thus $\partial_{\rho}D$ contains precisely the nodes outside $D$ needed to evaluate the scheme inside it. For each $\rho$ we select a family $\mathfrak{D}_{\rho}$ of such patches.

###### Definition 2.2 (Localizing family of patches).

We say that $\mathfrak{D}=(\mathfrak{D}_{\rho})_{\rho}$ is a *localizing family of patches* if, for every $x_{0}\in\Omega$ and every pair of radii $0<r<R$ such that $\overline{B}_{R}(x_{0})\Subset\Omega$, there exists, for all sufficiently small $\rho$, a grid patch $D\in\mathfrak{D}_{\rho}$ satisfying

$$\mathcal{G}_{\rho}\cap B_{r}(x_{0})\subseteq D\subseteq\mathcal{G}_{\rho}\cap B_{R}(x_{0}),\qquad\partial_{\rho}D\subseteq\mathcal{G}_{\rho}\cap\bigl(B_{R}(x_{0})\setminus B_{r}(x_{0})\bigr).$$

Condition (2.6) keeps the patch within $B_{R}(x_{0})$, contains $B_{r}(x_{0})\cap\mathcal{G}_{\rho}$, and separates its stencil boundary from $x_{0}$; see figure 1.

The balls in (2.6) are taken in the fixed norm $|\cdot|_{\star}$. In applications, the family must also support a required comparison argument that will be subsequently described; the admissible patch geometry is therefore part of each application, as illustrated by the aligned intervals in section 5. A general geometric construction useful for the applications may be to choose an intermediate radius $r<s<R$ and set $D=\mathcal{G}_{\rho}\cap B_{s}(x_{0}).$ By (2.4), for sufficiently small $\rho$ the stencil radius on $\overline{B}_{R}(x_{0})$ is smaller than $R-s$. Every stencil node used in $D$ then lies in $B_{R}(x_{0})$. Since $D$ contains every grid node of $B_{s}(x_{0})$, its stencil boundary lies in $B_{R}(x_{0})\setminus B_{s}(x_{0})$, which gives (2.6). Grid density ensures that $D$ is nonempty for small $\rho$, and the finiteness of the grid makes it a finite patch. Taking all such grid balls therefore provides a localizing family.

Figure 1: A localizing patch $D$ contains the inner grid ball, while its stencil boundary $\partial_{\rho}D$ lies in $B_{R}(x_{0})\setminus B_{r}(x_{0})$.

Let $\mathcal{A}_{\rho}$ be a local discrete operator and $Z^{\rho}$ a numerical family. Denote their stencils, stencil boundaries, and localizing patches by $\operatorname{St}^{\mathcal{A}}_{\rho}(x)$, $\partial^{\mathcal{A}}_{\rho}D$, and $\mathfrak{D}^{\mathcal{A}}$. The auxiliary stencils may differ from those of the original scheme.

Discrete comparison (DC) requires an operator inequality when a shifted smooth test function and $Z^{\rho}$ are ordered on the stencil boundary but cross inside the patch.

###### Definition 2.3 (DC).

We say that $(\mathcal{A}_{\rho},Z^{\rho})$ satisfies (DC) if there exists a localizing family of patches $\mathfrak{D}^{\mathcal{A}}$ with the following property. For every compact $K\Subset\Omega$ and every test function $\phi\in C_{b}^{2}(\mathbb{R}^{d})$, there exist $\rho_{0},c_{0}>0$ such that, for every $0<\rho<\rho_{0}$, every $|c|<c_{0}$, and every patch $D\in\mathfrak{D}^{\mathcal{A}}_{\rho}$ satisfying $D\cup\partial^{\mathcal{A}}_{\rho}D\subset K$, we require:

- (i) *Upper crossing.* If

  $$Z^{\rho}\leq\phi+c\quad\text{on }\partial^{\mathcal{A}}_{\rho}D,\qquad m:=\max_{D}(Z^{\rho}-\phi-c)>0,$$

  then there exist $z\in D$ and $\theta\in[0,m]$ such that

  $$\mathcal{A}_{\rho}[Z^{\rho}](z)\geq\mathcal{A}_{\rho}[\phi+c+\theta](z).$$

- (ii) *Lower crossing.* If

  $$\phi+c\leq Z^{\rho}\quad\text{on }\partial^{\mathcal{A}}_{\rho}D,\qquad m:=\max_{D}(\phi+c-Z^{\rho})>0,$$

  then there exist $z\in D$ and $\theta\in[0,m]$ such that

  $$\mathcal{A}_{\rho}[Z^{\rho}](z)\leq\mathcal{A}_{\rho}[\phi+c-\theta](z).$$

The two conditions correspond to crossings from below and from above; $\theta$ allows an intermediate vertical shift.

For a Barles–Souganidis monotone operator, (DC) holds. In the upper-crossing case, let $z$ maximize $Z^{\rho}-\phi-c$ in $D$ and take $\theta=m$. The two grid functions have the same value at $z$, while $Z^{\rho}\leq\phi+c+m$ on the stencil of $z$; monotonicity gives (2.7). The lower-crossing case is analogous. Thus (DC) retains precisely the local comparison step used in the classical proof, but requires it only for the selected grid family and smooth test functions, rather than for arbitrary ordered grid functions.

For a grid function $V$ we write $\|V\|_{K}:=\|V\|_{\ell^{\infty}(K\cap\mathcal{G}_{\rho})},$ with the convention that the norm is zero when $K\cap\mathcal{G}_{\rho}$ is empty.

We replace the monotonicity assumption of the Barles–Souganidis framework by the following hypothesis:

(H3) Local comparison. There exist a local discrete operator $\mathcal{M}_{\rho}[V](x)=M(\rho,x,V(x),V)$ and grid functions $v^{\rho}:\mathcal{G}_{\rho}\to\mathbb{R}$ such that, for every compact $K\Subset\Omega$, the following conditions hold.

- (a) *Consistency.* (H2) applies to $\mathcal{M}_{\rho}$.

- (b) *Approximation and vanishing residual.*

  $$\displaystyle\|v^{\rho}-u^{\rho}\|_{K}\longrightarrow 0,$$

  $$\displaystyle\eta_{\rho}(K):=\|\mathcal{M}_{\rho}[v^{\rho}]\|_{K}\longrightarrow 0.$$

- (c) *Discrete comparison.* The pair $(\mathcal{M}_{\rho},v^{\rho})$ satisfies (DC) on a localizing family of patches associated with the stencils of $\mathcal{M}_{\rho}$.

Condition (a) identifies the limiting equation; (b) gives the same interior half-relaxed limits and a vanishing auxiliary equation error; (c) provides the order comparison needed for smooth tests.

For a monotone scheme one takes $\mathcal{M}_{\rho}=\mathcal{S}_{\rho}$ and $v^{\rho}=u^{\rho}$; (DC) also allows a different comparison node and an intermediate shift $\theta$.

###### Remark 2.4 (The auxiliary residual and the shift $\theta$).

The defect $\eta_{\rho}(K)$ of (2.10) is essential: in section 4, the numerical solution of the original scheme satisfies the monotone auxiliary equation only up to a locally uniform $o(1)$ residual. The interval $[0,m]$ for the shift $\theta$ allows a single formulation to cover both verification mechanisms: monotonicity produces (2.7)–(2.8) with $\theta=m$, whereas patchwise comparison produces them with $\theta=0$.

Define the half-relaxed limits of the original numerical family by

$$\overline{u}(x):=\limsup_{\begin{subarray}{c}\rho\downarrow 0,\ y\to x\\ y\in\mathcal{G}_{\rho}\end{subarray}}u^{\rho}(y),\qquad\underline{u}(x):=\liminf_{\begin{subarray}{c}\rho\downarrow 0,\ y\to x\\ y\in\mathcal{G}_{\rho}\end{subarray}}u^{\rho}(y).$$

###### Theorem 2.5 (Interior half-relaxed limits).

Assume the grid-density and locality conditions (2.2)–(2.4), together with (H1)-(H3). Then $\overline{u}$ is a viscosity subsolution and $\underline{u}$ is a viscosity supersolution of

$$F(D^{2}u,Du,u,x)=0\qquad\text{in }\Omega.$$

###### Proof.

By (2.9), $u^{\rho}$ and $v^{\rho}$ have the same upper and lower half-relaxed limits at every interior point. We may therefore prove the viscosity inequalities using the auxiliary family. As usual, it is enough to consider strict contacts. A local $C^{2}$ test function can be modified away from the contact point so as to belong to $C_{b}^{2}(\mathbb{R}^{d})$. Let $\phi\in C_{b}^{2}(\mathbb{R}^{d})$ touch $\overline{u}$ strictly from above at $x_{0}\in\Omega$, with $\phi(x_{0})=\overline{u}(x_{0})$. We prove

$$F_{*}(D^{2}\phi(x_{0}),D\phi(x_{0}),\phi(x_{0}),x_{0})\leq 0.$$

Suppose, to the contrary, that this quantity is positive. By lower semicontinuity, and by shrinking the neighbourhood of the strict contact, we may choose $0<r<R$, $\sigma>0$, and $K=\overline{B}_{R}(x_{0})\Subset\Omega$ such that

$$F_{*}(D^{2}\phi(x),D\phi(x),\phi(x),x)\geq 2\sigma\qquad(x\in K),$$

and

$$\overline{u}-\phi<0\qquad\text{on }K\setminus B_{r}(x_{0}).$$

Compactness of the annulus and the definition of the upper half-relaxed limit yield $\gamma>0$ such that, for all sufficiently small $\rho$,

$$v^{\rho}-\phi\leq-\gamma\qquad\text{on }\mathcal{G}_{\rho}\cap(K\setminus B_{r}(x_{0})).$$

Choose $\rho_{n}\downarrow 0$ and $x_{n}\to x_{0}$ such that

$$d_{n}:=v^{\rho_{n}}(x_{n})-\phi(x_{n})\longrightarrow 0,$$

and set $c_{n}:=d_{n}-\frac{1}{n}.$ Since $c_{n}\to 0$, we may restrict to indices $n$ so large that $|c_{n}|<\min\{\gamma,c_{0}\}$, with $c_{0}$ as in definition 2.3; the shift $c_{n}$ is then admissible in (DC) and does not destroy the ordering on the annulus. For each such $n$, choose from the localizing family a patch $D_{n}$ associated with the inner ball $B_{r}(x_{0})$ and the outer ball $B_{R}(x_{0})$. For large $n$, $x_{n}\in D_{n}$, and (2.13) gives

$$v^{\rho_{n}}\leq\phi+c_{n}\qquad\text{on }\partial^{\mathcal{M}}_{\rho_{n}}D_{n}.$$

At $x_{n}$ the reverse inequality is strict, since $v^{\rho_{n}}(x_{n})-\phi(x_{n})-c_{n}=1/n$. Hence

$$m_{n}:=\max_{D_{n}}(v^{\rho_{n}}-\phi-c_{n})>0.$$

Moreover, $m_{n}\to 0$. Otherwise, a subsequence of maximizing nodes would converge to a point of $K$ at which $\overline{u}-\phi>0$, contradicting the choice of the test function.

Apply (2.7) with the shift $c_{n}$. There exist $z_{n}\in D_{n}$ and $\theta_{n}\in[0,m_{n}]$ such that

$$\mathcal{M}_{\rho_{n}}[\phi+c_{n}+\theta_{n}](z_{n})\leq\mathcal{M}_{\rho_{n}}[v^{\rho_{n}}](z_{n})\leq\eta_{\rho_{n}}(K)\longrightarrow 0.$$

Here $c_{n}\to 0$ and $0\leq\theta_{n}\leq m_{n}\to 0$. After extracting a subsequence, $z_{n}\to z\in K$. The lower relaxed consistency of $\mathcal{M}_{\rho}$ gives

$$F_{*}(D^{2}\phi(z),D\phi(z),\phi(z),z)\leq\liminf_{n\to\infty}\mathcal{M}_{\rho_{n}}[\phi+c_{n}+\theta_{n}](z_{n}),$$

whereas (2.14) makes the right-hand side nonpositive. This contradicts (2.12). Thus $\overline{u}$ is a viscosity subsolution.

The supersolution argument is symmetric. Let $\phi$ touch $\underline{u}$ strictly from below at $x_{0}$ and assume, by contradiction,

$$F^{*}(D^{2}\phi(x_{0}),D\phi(x_{0}),\phi(x_{0}),x_{0})<0.$$

Choose $0<r<R$, $\sigma>0$, and $K=\overline{B}_{R}(x_{0})\Subset\Omega$ so that

$$F^{*}(D^{2}\phi,D\phi,\phi,x)\leq-2\sigma\qquad\text{on }K,$$

and, for small $\rho$,

$$v^{\rho}-\phi\geq\gamma\qquad\text{on }\mathcal{G}_{\rho}\cap(K\setminus B_{r}(x_{0})).$$

Take $\rho_{n}\downarrow 0$ and $x_{n}\to x_{0}$ such that $d_{n}:=v^{\rho_{n}}(x_{n})-\phi(x_{n})\to 0$, and set

$$c_{n}=d_{n}+\frac{1}{n}.$$

For the corresponding patches $D_{n}$, one has

$$\phi+c_{n}\leq v^{\rho_{n}}\quad\text{on }\partial^{\mathcal{M}}_{\rho_{n}}D_{n},\qquad m_{n}:=\max_{D_{n}}(\phi+c_{n}-v^{\rho_{n}})>0,$$

with $m_{n}\to 0$ by the same compactness argument as above. Hence (2.8) gives points $z_{n}\in D_{n}$ and $0\leq\theta_{n}\leq m_{n}$ such that

$$\mathcal{M}_{\rho_{n}}[\phi+c_{n}-\theta_{n}](z_{n})\geq-\eta_{\rho_{n}}(K)\longrightarrow 0.$$

Passing to a subsequence and using the upper relaxed consistency of $\mathcal{M}_{\rho}$ contradicts the strict negativity of $F^{*}$ on $K$. Therefore $\underline{u}$ is a viscosity supersolution.

This proves the viscosity subsolution and supersolution properties of $\overline{u}$ and $\underline{u}$ in $\Omega$. ∎

###### Remark 2.6 (Boundary conditions).

The preceding theorem is intentionally an interior result. Its proof uses only patches compactly contained in $\Omega$ and therefore does not address the behavior of the half-relaxed limits on $\partial\Omega$.

To obtain convergence for a boundary-value problem associated with (2.1), one must additionally verify that $\overline{u}$ and $\underline{u}$ satisfy the prescribed boundary condition in a form compatible with the comparison principle. This boundary analysis depends on the equation, the geometry of the domain, and the discretization of the boundary data. For examples where the Dirichlet condition must be understood in the generalized viscosity sense, and for the corresponding comparison principles, see [2]. As in the Barles–Souganidis framework, it is logically separate from the local crossing mechanism used here to replace monotonicity in the interior.

###### Corollary 2.7 (Convergence).

Assume the hypotheses of theorem 2.5. Suppose in addition that $\overline{u}$ and $\underline{u}$ are, respectively, a viscosity subsolution and a viscosity supersolution of the full boundary-value problem associated with (2.1), in a class for which comparison holds. Then

$$\overline{u}=\underline{u}=:u\qquad\text{on }\overline{\Omega},$$

$u\in C(\overline{\Omega})$, and

$$\max_{z\in\mathcal{G}_{\rho}}|u^{\rho}(z)-u(z)|\longrightarrow 0.$$

###### Proof.

Comparison gives $\overline{u}\leq\underline{u}$ on $\overline{\Omega}$, while by definition $\underline{u}\leq\overline{u}$. Hence $\overline{u}=\underline{u}=:u$, and $u$ is continuous since it is both upper and lower semicontinuous.

To prove uniform convergence, suppose that (2.16) fails. Then, for some $\varepsilon>0$, there are $\rho_{n}\downarrow 0$ and $z_{n}\in\mathcal{G}_{\rho_{n}}$ such that

$$|u^{\rho_{n}}(z_{n})-u(z_{n})|\geq\varepsilon.$$

After extracting a subsequence, $z_{n}\to z\in\overline{\Omega}$. Stability and continuity of $u$, together with the definitions of the half-relaxed limits, imply

$$\underline{u}(z)\leq\liminf_{n}u^{\rho_{n}}(z_{n})\leq\limsup_{n}u^{\rho_{n}}(z_{n})\leq\overline{u}(z)=u(z),$$

and therefore $u^{\rho_{n}}(z_{n})\to u(z)$, contradicting the preceding inequality. ∎

###### Remark 2.8 (Evolutionary problems).

The argument also applies to space–time grids: consistency then includes the time derivative in $u_{t}+F(D_{x}^{2}u,D_{x}u,u,t,x)=0$, while the initial condition is handled separately through comparison for the Cauchy problem. Periodic grids need no lateral boundary analysis; see the CWENO application in section 4.

###### Remark 2.9 (Generalized monotonicity).

Condition (DC) can allow a different consistent operator on smooth test functions and an additive error $\omega_{\rho}\geq 0$: subtract $\omega_{\rho}$ in the upper-crossing inequality and add it in the lower-crossing inequality. The error must vanish jointly with the mesh and constant shift, uniformly over admissible patches and comparison points. The argument of theorem 2.5 then uses consistency of the comparison operator. This is related to generalized monotonicity in [9, 1].

###### Remark 2.10 (Locally finite grids and unbounded domains).

The interior proof also works on unbounded domains with locally finite grids and finite patches, provided density, locality, and patch conditions hold on compact sets and (H1) supplies uniform stability. This includes the Cauchy problem in section 4.

###### Corollary 2.11 (Cauchy problems).

Let $Q=(0,\infty)\times\mathbb{R}^{d}$ and let $\mathcal{G}_{\rho}\subset\overline{Q}$ be locally finite grids, asymptotically dense on compact subsets of $\overline{Q}$. Assume that $u^{\rho}$ is uniformly bounded on $[0,T]\times\mathbb{R}^{d}$ for every $T>0$ and that (H3) holds locally in space–time, with consistency for

$$u_{t}+F(D_{x}^{2}u,D_{x}u,u,t,x)=0.$$

If $\overline{u}(0,\cdot)\leq u_{0}\leq\underline{u}(0,\cdot)$ and comparison holds for bounded sub- and supersolutions on every finite time strip, then $\overline{u}=\underline{u}=:u\in C(\overline{Q})$ and

$$\sup_{z\in K\cap\mathcal{G}_{\rho}}|u^{\rho}(z)-u(z)|\longrightarrow 0\qquad\text{for every compact }K\subset\overline{Q}.$$

###### Proof.

The proof of theorem 2.5, applied locally in space–time, gives the sub- and supersolution properties in $Q$. The initial inequalities and comparison on $[0,T]\times\mathbb{R}^{d}$ for every $T>0$ yield $\overline{u}=\underline{u}=:u$, with $u(0,\cdot)=u_{0}$. Continuity follows from the semicontinuity of the half-relaxed limits, and local nodal convergence follows from the compactness argument of corollary 2.7. ∎

## 3 Verification of the local comparison hypothesis

We give two complementary criteria for verifying (H3). The first replaces the original nonmonotone operator with a nearby monotone auxiliary one, while keeping the numerical family suitably close. The second establishes a patchwise comparison property for the original scheme. Throughout this section, (BS) denotes precisely (1.1): monotonicity in the grid-function argument with the scalar argument fixed.

### 3.1 The transfer mechanism

Assume (H1)–(H2). Transfer replaces the original numerical family by a nearby one that approximately solves a monotone auxiliary scheme. The latter admits standard localizing grid patches by locality and grid density, without alignment to the original stencil.

###### Definition 3.1 (Local averaging family).

A family of linear operators $J_{\rho}$ on grid functions is called a *local averaging family* if

$$(J_{\rho}V)(x)=\sum_{y\in\mathcal{G}_{\rho}}j_{\rho}(x,y)V(y),\qquad j_{\rho}(x,y)\geq 0,\qquad\sum_{y\in\mathcal{G}_{\rho}}j_{\rho}(x,y)=1,$$

and, for every $K\Subset\Omega$,

$$r_{\rho,K}:=\sup_{x\in K\cap\mathcal{G}_{\rho}}\sup_{\{y:\,j_{\rho}(x,y)>0\}}|y-x|_{\star}\longrightarrow 0.$$

The supremum is interpreted as zero when $K\cap\mathcal{G}_{\rho}$ is empty. The identity $J_{\rho}=I$ is allowed.

Local averaging preserves constants and is a contraction in the uniform norm. Shrinking supports alone, however, do not imply $J_{\rho}u^{\rho}-u^{\rho}\to 0$ for an arbitrary bounded numerical family.

(MTM) Monotone Transfer Mechanism.

Let $J_{\rho}$ be a local averaging family and let $\mathcal{M}_{\rho}$ be a local auxiliary operator satisfying (BS), with $M$ in place of $S$ in (1.1). Set $v^{\rho}=J_{\rho}u^{\rho}$. These operators realize the *monotone transfer mechanism*, abbreviated (MTM), if, for every $K\Subset\Omega$, the following conditions hold:

- (TM1) *Smooth-test compatibility.* For every $\phi\in C_{b}^{2}(\mathbb{R}^{d})$,

  $$\lim_{\begin{subarray}{c}\rho\to 0\\ \xi\to 0\end{subarray}}\|\mathcal{M}_{\rho}[\phi+\xi]-\mathcal{S}_{\rho}[\phi+\xi]\|_{K}=0.$$

- (TM2) *Approximation of the numerical family.*

  $$\|v^{\rho}-u^{\rho}\|_{K}\longrightarrow 0.$$

- (TM3) *Vanishing transfer defect.*

  $$\|\mathcal{M}_{\rho}[v^{\rho}]-J_{\rho}(\mathcal{S}_{\rho}[u^{\rho}])\|_{K}\longrightarrow 0.$$

###### Proposition 3.2.

If (MTM) holds, then (H3) holds with the auxiliary pair $(\mathcal{M}_{\rho},J_{\rho}u^{\rho})$. In particular, this pair satisfies (DC).

###### Proof.

Condition (TM1) transfers the relaxed consistency in (H2) to $\mathcal{M}_{\rho}$, while (TM2) gives the approximation required in (H3). For $K\Subset\Omega$, locality of $J_{\rho}$ ensures that, for small $\rho$, all averaging nodes used at points of $K$ lie in $\Omega$. Thus (H1) gives $J_{\rho}(\mathcal{S}_{\rho}[u^{\rho}])=0$ on $K\cap\mathcal{G}_{\rho}$, and (TM3) implies $\|\mathcal{M}_{\rho}[v^{\rho}]\|_{K}\to 0$. The residual may be extended arbitrarily to boundary nodes, since these extensions do not enter this argument for sufficiently small $\rho$.

Locality of $\mathcal{M}_{\rho}$ and grid density provide a localizing family of grid balls: if $0<r<s<R$ and $\overline{B}_{R}(x_{0})\Subset\Omega$, then $D=\mathcal{G}_{\rho}\cap B_{s}(x_{0})$ contains the inner grid ball and its stencil boundary lies in $B_{R}(x_{0})\setminus B_{s}(x_{0})$ for small $\rho$. In an upper crossing, choose $z\in D$ maximizing $v^{\rho}-\phi-c$, and let $m=v^{\rho}(z)-\phi(z)-c>0$. Then $v^{\rho}\leq\phi+c+m$ on the stencil of $z$, with equality at its central node. Locality and (BS) give

$$\mathcal{M}_{\rho}[v^{\rho}](z)\geq\mathcal{M}_{\rho}[\phi+c+m](z).$$

In a lower crossing, maximize $\phi+c-v^{\rho}$ instead and obtain

$$\mathcal{M}_{\rho}[\phi+c-m](z)\geq\mathcal{M}_{\rho}[v^{\rho}](z).$$

These are the two inequalities in definition 2.3, with $\theta=m$. ∎

###### Remark 3.3 (The identity transfer).

If $\mathcal{S}_{\rho}$ is monotone, taking $J_{\rho}=I$ and $\mathcal{M}_{\rho}=\mathcal{S}_{\rho}$ gives (MTM) directly. The general averaging formulation also permits a regularized family $J_{\rho}u^{\rho}$ when smoother grid data are needed.

###### Remark 3.4 (Transfer to a nonmonotone auxiliary operator).

Monotonicity of $\mathcal{M}_{\rho}$ is needed only to obtain (DC). If (DC) holds directly for $(\mathcal{M}_{\rho},J_{\rho}u^{\rho})$, (TM1)–(TM3) still give the more general transfer mechanism (TM): $\textnormal{(MTM)}\Longrightarrow\textnormal{(TM)}\Longrightarrow\textnormal{(H3)}$.

### 3.2 Patchwise comparison

The direct route requires strict patchwise comparison (SPC) for the original operator. It implies (DC), and hence (H3) under (H1)–(H2).

(SPC) Strict Patchwise Comparison.

We say that $\mathcal{S}_{\rho}$ satisfies (SPC) if it admits a localizing family of patches $\mathfrak{D}^{\mathcal{S}}$ such that, for every $\rho$, every $D\in\mathfrak{D}^{\mathcal{S}}_{\rho}$, every pair of grid functions $v,w$, and every $\delta>0$,

$$v\leq w\quad\text{on }\partial_{\rho}D,\qquad\mathcal{S}_{\rho}[v]\leq\mathcal{S}_{\rho}[w]-\delta\quad\text{on }D$$

imply $v\leq w$ on $D$.

###### Proposition 3.5.

Assume (H1)–(H2). Then

$$\textnormal{(SPC)}\Longrightarrow\textnormal{(H3)}.$$

Under (SPC), the pair $(\mathcal{S}_{\rho},u^{\rho})$ satisfies (DC) with $\theta=0$.

###### Proof.

Suppose that (SPC) holds and that $v\leq w$ on $\partial_{\rho}D$ but $\max_{D}(v-w)>0$. If $\mathcal{S}_{\rho}[v](x)<\mathcal{S}_{\rho}[w](x)$ for every $x\in D$, finiteness of $D$ gives

$$\delta:=\min_{x\in D}\bigl(\mathcal{S}_{\rho}[w](x)-\mathcal{S}_{\rho}[v](x)\bigr)>0.$$

Property (SPC) would imply $v\leq w$ on $D$, a contradiction. Thus there is $z\in D$ with $\mathcal{S}_{\rho}[v](z)\geq\mathcal{S}_{\rho}[w](z)$.

Apply this observation to $(v,w)=(u^{\rho},\phi+c)$ in the upper-crossing configuration to obtain (2.7), and to $(v,w)=(\phi+c,u^{\rho})$ in the lower-crossing configuration to obtain (2.8), both with $\theta=0$. Hence $(\mathcal{S}_{\rho},u^{\rho})$ satisfies (DC). Taking $\mathcal{M}_{\rho}=\mathcal{S}_{\rho}$ and $v^{\rho}=u^{\rho}$, consistency follows from (H2), approximation is exact, and the auxiliary equation is exact by (H1). This proves (H3). ∎

###### Proposition 3.6 (Comparison under constant shifts).

Suppose that

$$\mathcal{S}_{\rho}[V+t](x)\geq\mathcal{S}_{\rho}[V](x)\qquad\text{for every grid function }V,\ t\geq 0,\text{ and }x\in\mathcal{G}_{\rho}\cap\Omega.$$

Then

$$\textnormal{(BS)}\Longrightarrow\textnormal{(SPC)}.$$

###### Proof.

Suppose that (BS) holds. Use the localizing family of grid balls constructed in the proof of proposition 3.2, with the stencils of $\mathcal{S}_{\rho}$. Suppose that the hypotheses of (SPC) hold but $m=\max_{D}(v-w)>0$, and choose $z\in D$ maximizing $v-w$. Then $v\leq w+m$ on the stencil of $z$, with equality at the central node. Locality, (BS), and (3.6) give

$$\mathcal{S}_{\rho}[v](z)\geq\mathcal{S}_{\rho}[w+m](z)\geq\mathcal{S}_{\rho}[w](z),$$

contradicting the strict operator gap. ∎

###### Remark 3.7.

A useful way to verify (SPC) for Bellman and Isaacs schemes is through inverse positivity of the discrete operators obtained by freezing the controls. Related matrix-based discrete comparison arguments for nonmonotone elliptic discretizations are studied in [20]. Suppose that, on a patch $D$, every row policy $\pi$ defines an affine operator of the form

$$\mathcal{F}_{\rho,D}^{\pi}[V]=A_{D,\rho}^{\pi}V_{D}+C_{D,\rho}^{\pi}V_{\partial_{\rho}D}-f_{D,\rho}^{\pi}.$$

If, for every patch in a local patch basis and every admissible row policy,

$$(A_{D,\rho}^{\pi})^{-1}\geq 0,\qquad-(A_{D,\rho}^{\pi})^{-1}C_{D,\rho}^{\pi}\geq 0$$

entrywise, then the corresponding frozen problem is order preserving with respect to both the interior forcing and the stencil-boundary data.

For Bellman and Isaacs operators, suitable rowwise choices of the controls reduce the comparison of two nonlinear residuals to such a frozen linear problem. Hence (3.7) yields (SPC), and therefore the discrete comparison condition required in (H3). The main scheme-dependent issue is thus to construct an appropriate local patch basis and to prove (3.7) uniformly over all row policies. This strategy is carried out explicitly for the one-dimensional $Q^{2}$ Isaacs scheme below.

## 4 Application of the transfer mechanism: CWENO for one-dimensional Hamilton–Jacobi equations

For the one-dimensional semi-Lagrangian CWENO scheme of [10], we establish convergence under the weaker mesh condition $h=o(\tau)$, instead of $h=O(\tau^{2})$, and for bounded uniformly continuous initial data, without requiring Lipschitz continuity. The proof relies on comparison of the nonmonotone CWENO update with a monotone scheme.

Consider

$$\begin{cases}u_{t}+H(u_{x})=0,&(t,x)\in(0,\infty)\times\mathbb{R},\\ u(0,x)=u_{0}(x),&x\in\mathbb{R},\end{cases}$$

where $u_{0}\in\operatorname{BUC}(\mathbb{R})$ (the space of bounded uniformly continuous functions), $H\in C^{2}(\mathbb{R})$, and $H^{\prime\prime}\geq m_{H}>0$. Let $L=H^{*}$, where ^(∗) denotes the Legendre–Fenchel transform, $x_{i}=ih$, and $t_{n}=n\tau$.

In the autonomous setting considered in [10, Section 4 and Appendix A], the scheme can be written as

$$U_{i}^{n+1}=\min_{a\in\mathbb{R}}\left\{R_{h}[U^{n}](x_{i}-\tau a)+\tau L(a)\right\},\qquad U_{i}^{0}=u_{0}(x_{i}),$$

where, on $[x_{j},x_{j+1}]$,

$$R_{h}[V]=\omega_{0}P_{0}+\omega_{L}P_{L}+\omega_{R}P_{R},\qquad P_{0}=\frac{4}{3}Q-\frac{1}{6}(P_{L}+P_{R}).$$

Here $Q,P_{L},P_{R}$ are the Lagrange interpolants of $V$ on $\{x_{j-1},x_{j},x_{j+1},x_{j+2}\}$, $\{x_{j-1},x_{j},x_{j+1}\}$ and $\{x_{j},x_{j+1},x_{j+2}\}$, respectively. For $k\in\{0,L,R\}$,

$$\omega_{k}=\frac{\alpha_{k}}{\alpha_{0}+\alpha_{L}+\alpha_{R}},\qquad\alpha_{k}=\begin{cases}d_{k}(h^{2}+\beta_{k})^{-2},&\text{CWENO},\\ d_{k}[1+(\Theta/(h^{2}+\beta_{k}))^{2}],&\text{CWENOZ},\end{cases}$$

with $(d_{0},d_{L},d_{R})=(3/4,1/8,1/8)$, $\Theta=|2\beta_{0}-\beta_{L}-\beta_{R}|$, and

$$(\beta_{0},\beta_{L},\beta_{R})=(\mathcal{I}_{j}[Q],\mathcal{I}_{j}[P_{L}],\mathcal{I}_{j}[P_{R}]),\qquad\mathcal{I}_{j}[P]=\sum_{\ell=2}^{3}h^{2\ell-3}\int_{x_{j}}^{x_{j+1}}\bigl(P^{(\ell)}(x)\bigr)^{2}\,dx;$$

see [10, Section 3.1].

Let $T_{R}$ denote the update operator in (4.2), and define $T_{I}$ by replacing $R_{h}$ with the piecewise-linear interpolant $I_{h}$. Both updates attain their minima for bounded grid functions, since the reconstructions are continuous and bounded and $L$ is superlinear. Moreover, $L\in C^{2}(\mathbb{R})$ and $0<L^{\prime\prime}\leq 1/m_{H}$. Set $\delta_{j}^{2}V=V_{j+1}-2V_{j}+V_{j-1}$, and let $\omega_{u_{0}}(r)=\sup_{|x-y|\leq r}|u_{0}(x)-u_{0}(y)|$.

The key comparison estimate is the following.

###### Lemma 4.1 (One-sided reconstruction and comparison of updates).

If $V$ is bounded and $\delta_{j}^{2}V\leq Kh^{2}$ for all $j$, with $K\geq 0$, then

$$R_{h}[V]\geq I_{h}[V]-\frac{Kh^{2}}{8},\qquad T_{I}V-\frac{Kh^{2}}{8}\leq T_{R}V\leq T_{I}V+\frac{h^{2}}{8m_{H}\tau}.$$

The proof is given in Appendix A.1.

The reconstruction identity (A.1), established there, also yields

$$\|R_{h}[\phi]-I_{h}[\phi]\|_{\infty}\leq\frac{h^{2}}{8}\|\phi_{xx}\|_{\infty},\qquad\|R_{h}[U^{0}]-I_{h}[U^{0}]\|_{\infty}\leq\frac{\omega_{u_{0}}(h)}{4},$$

and $\|R_{h}[V]\|_{\infty}\leq\tfrac{3}{2}\|V\|_{\infty}$ for bounded $V$.

To specify convergence away from the nodes, define

$$\widetilde{U}_{h,\tau}(t,x)=R_{h}[U^{n}](x),\qquad t_{n}\leq t<t_{n+1}.$$

###### Theorem 4.2 (CWENO convergence under a relaxed mesh condition).

Under the preceding assumptions and $h=o(\tau)$, the scheme (4.2) realizes (MTM) with $J_{h,\tau}=I$ on each finite time strip. The extensions $\widetilde{U}_{h,\tau}$ converge locally uniformly on $[0,T]\times\mathbb{R}$, for every $T>0$, to the bounded uniformly continuous viscosity solution of (4.1).

###### Proof.

First, every update is semiconcave at the grid nodes:

$$\delta_{j}^{2}U^{n}\leq\frac{h^{2}}{m_{H}\tau},\qquad n\geq 1.$$

To see this, use a minimizing foot $y_{*}$ for $(T_{R}V)_{j}$ as a competitor at $x_{j}-h$ and $x_{j}+h$. The reconstruction values cancel in the second difference, and $L^{\prime\prime}\leq 1/m_{H}$ proves (4.5) for any bounded input $V$. Consequently, lemma 4.1 gives

$$\|T_{R}U^{n}-T_{I}U^{n}\|_{\infty}\leq\frac{h^{2}}{8m_{H}\tau},\qquad n\geq 1.$$

For stability and the initial condition, let $W^{0}=U^{0}$ and $W^{n+1}=T_{I}W^{n}$. Monotonicity and preservation of constant differences make $T_{I}$ nonexpansive in the uniform norm, and comparison with constants gives $\|W^{n}\|_{\infty}\leq\|u_{0}\|_{\infty}+t_{n}|H(0)|$. The first-step error is at most $\omega_{u_{0}}(h)/4$ by (4.4). Iterating (4.6) therefore gives

$$\max_{n\tau\leq T}\|U^{n}-W^{n}\|_{\infty}\leq\frac{\omega_{u_{0}}(h)}{4}+\frac{Th^{2}}{8m_{H}\tau^{2}}\longrightarrow 0.$$

This proves a uniform bound $\|U^{n}\|_{\infty}\leq M_{T}$. The family $W$ inherits $u_{0}$ uniformly at $t=0$: approximate $u_{0}$ uniformly by a bounded Lipschitz function $v_{0}$. If $P$ is its Lipschitz constant, the bounds $I_{h}[v_{0}](x_{i}-\tau a)\geq v_{0}(x_{i})-P\tau|a|$ and the competitor $a=0$ give $\|T_{I}v_{0}-v_{0}\|_{\infty}\leq C_{P}\tau$. Nonexpansivity then gives $\|W^{n}-u_{0}\|_{\infty}\leq 2\|v_{0}-u_{0}\|_{\infty}+C_{P}t_{n}$. Together with (4.7), this also proves inheritance of the initial condition for $U$.

We next localize the controls. For either reconstruction applied to $U^{n}$, comparison of a minimizer with $a=0$ gives $\tau L(a)\leq\tfrac{5}{2}M_{T}+\tau L(0)$. Choose $C_{T}>\tfrac{5}{2}M_{T}$ and set

$$A_{\tau}=\max\{|a|:L(a)\leq L(0)+C_{T}/\tau\},\qquad\mathcal{A}_{\tau}=[-A_{\tau},A_{\tau}].$$

Superlinearity implies $A_{\tau}\to\infty$ and $\tau A_{\tau}\to 0$. Restricting both updates to $\mathcal{A}_{\tau}$ therefore preserves their values on $U^{n}$, while their stencil radius is at most $\tau A_{\tau}+2h\to 0$. Define the normalized operators by

$$\displaystyle\mathcal{S}^{\rm C}_{h,\tau}[V](t_{n+1},x_{i}) \displaystyle=\frac{V_{i}^{n+1}-\min_{a\in\mathcal{A}_{\tau}}\{R_{h}[V^{n}](x_{i}-\tau a)+\tau L(a)\}}{\tau},$$

$$\displaystyle\mathcal{M}_{h,\tau}[V](t_{n+1},x_{i}) \displaystyle=\frac{V_{i}^{n+1}-\min_{a\in\mathcal{A}_{\tau}}\{I_{h}[V^{n}](x_{i}-\tau a)+\tau L(a)\}}{\tau}.$$

The latter is monotone in the Barles–Souganidis sense. For a fixed bounded smooth test $\phi$, minimizing velocities remain in a fixed compact set: by (4.4), they satisfy

$$L(a)-\|\phi_{x}\|_{\infty}|a|\leq L(0)+Ch^{2}/\tau.$$

Since $h^{2}/\tau\to 0$, superlinearity proves this claim. Taylor expansion on that fixed set gives consistency of both normalized operators with $\phi_{t}+H(\phi_{x})$, including vanishing constant shifts.

Take $J_{h,\tau}=I$ and $v^{h,\tau}=U$. For (TM1), (4.4) and the uniform-norm nonexpansivity of the minimum give

$$\|\mathcal{M}_{h,\tau}[\phi+\xi]-\mathcal{S}^{\rm C}_{h,\tau}[\phi+\xi]\|_{K}\leq\frac{h^{2}}{8\tau}\|\phi_{xx}\|_{\infty}\longrightarrow 0,$$

uniformly in $\xi$. Condition (TM2) is an identity. For (TM3), (4.6) gives

$$\|\mathcal{M}_{h,\tau}[U]-\mathcal{S}^{\rm C}_{h,\tau}[U]\|_{K}\leq\frac{h^{2}}{8m_{H}\tau^{2}}\longrightarrow 0.$$

Every $K\Subset(0,T)\times\mathbb{R}$ excludes the first time step for sufficiently small $\tau$; that step has already been treated in (4.7). Thus (H1)–(H2) hold, proposition 3.2 gives (H3), and corollary 2.11 yields nodal convergence. Applying the argument on a slightly longer time strip includes the time $T$ in the conclusion.

For $x\in[x_{j},x_{j+1}]$, (A.1) gives

$$|R_{h}[U^{n}](x)-I_{h}[U^{n}](x)|\leq\frac{1}{8}\max\{|\delta_{j}^{2}U^{n}|,|\delta_{j+1}^{2}U^{n}|\}.$$

Nodal convergence to the continuous function $u$ makes these second differences tend to zero locally uniformly. The piecewise-linear spatial interpolants, extended constantly on each time interval, converge to $u$ by uniform continuity on compact sets. Hence $\widetilde{U}_{h,\tau}\to u$ locally uniformly as claimed. ∎

## 5 Application of patchwise comparison: $Q^{2}$ for one-dimensional Isaacs equations

We apply the direct comparison mechanism to a one-dimensional $Q^{2}$ scheme. The key observation is that eliminating the odd-index unknowns produces a tridiagonal $M$-matrix on the even-index nodes. Throughout this application, use $|x|_{\star}=|x|$ for the norm in (2.2).

Let $\mathcal{A},\mathcal{B}$ be finite nonempty control sets and consider

$$\begin{cases}\displaystyle\max_{\alpha\in\mathcal{A}}\min_{\beta\in\mathcal{B}}\{-a^{\alpha\beta}(x)u^{\prime\prime}+b^{\alpha\beta}(x)u^{\prime}+u-f^{\alpha\beta}(x)\}=0,&x\in(0,1),\\ u(0)=g_{0},\qquad u(1)=g_{1}.\end{cases}$$

Assume comparison for this continuous Dirichlet problem and $a^{\alpha\beta},b^{\alpha\beta},f^{\alpha\beta}\in C([0,1])$, with

$$0<a_{0}\leq a^{\alpha\beta}(x)\leq a_{1},\qquad|b^{\alpha\beta}(x)|\leq B.$$

On $x_{i}=ih$, $h=1/(2M)$, use the one-dimensional $Q^{2}$ stencil from the finite-difference realization studied in [17]:

$$(\mathcal{Q}_{h}U)_{i}=\begin{cases}\displaystyle\frac{2U_{i}-U_{i-1}-U_{i+1}}{h^{2}},&i\ \text{odd},\\[5.69054pt] \displaystyle\frac{U_{i-2}-8U_{i-1}+14U_{i}-8U_{i+1}+U_{i+2}}{4h^{2}},&i\ \text{even}.\end{cases}$$

Odd nodes are element centres and even nodes are element endpoints; the element width is $2h$. With $(D_{h}^{0}U)_{i}=(U_{i+1}-U_{i-1})/(2h)$, the scheme is

$$\mathcal{S}_{h,i}[U]=\max_{\alpha}\min_{\beta}\{a_{i}^{\alpha\beta}(\mathcal{Q}_{h}U)_{i}+b_{i}^{\alpha\beta}(D_{h}^{0}U)_{i}+U_{i}-f_{i}^{\alpha\beta}\}=0,\quad 1\leq i\leq 2M-1,$$

with $U_{0}=g_{0}$, $U_{2M}=g_{1}$.

###### Remark 5.1 (Nonmonotonicity and the choice of patches).

The positive distance-$2h$ coefficient at each even node violates (1.1). It also prevents uniform near-monotonicity on bounded grid functions: for interior even-index nodes $x_{i}$ tending to $1/2$, put $V=0$ and $W=h^{2}\mathbf{1}_{\{x_{i+2}\}}$. Each affine expression increases by at least $a_{0}/4$ at $x_{i}$, so $\mathcal{S}_{h,i}[W]-\mathcal{S}_{h,i}[V]\geq a_{0}/4$. If $\mathcal{S}_{h}=\mathcal{T}_{h}+\mathcal{P}_{h}$ with $\mathcal{T}_{h}$ satisfying (1.1), the central values agree and $V\leq W$ gives

$$a_{0}/4\leq|\mathcal{P}_{h}[W](x_{i})|+|\mathcal{P}_{h}[V](x_{i})|.$$

This rules out a perturbation tending uniformly to zero on bounded grid functions.

Even patchwise comparison fails on a single even node. For one control with $a=1$ and $b=f=0$, take $D=\{x_{i}\}$, $V=0$, and prescribe $W_{i-2}=1$, $W_{i}=-1/(28+8h^{2})$, all other stencil values being zero. Then $V\leq W$ on $\partial_{h}D$ and $\mathcal{S}_{h,i}[V]=0<\mathcal{S}_{h,i}[W]=1/(8h^{2})$, yet $V_{i}>W_{i}$. Including the two neighbouring odd nodes changes the boundary response. On $D=\{x_{i-1},x_{i},x_{i+1}\}$, the homogeneous equations give

$$U_{i}=\frac{6-h^{2}}{12+22h^{2}+4h^{4}}(U_{i-2}+U_{i+2}),\qquad U_{i\pm 1}=\frac{U_{i}+U_{i\pm 2}}{2+h^{2}}.$$

For sufficiently small $h$, all these boundary coefficients are positive. Eliminating the odd nodes is therefore the natural way to recover comparison.

Accordingly, take the aligned intervals

$$D_{p,q}^{h}=\{x_{2p+1},\ldots,x_{2q-1}\},\qquad\partial_{h}D_{p,q}^{h}=\{x_{2p},x_{2q}\},\quad 0\leq p<q\leq M.$$

Their endpoints have even indices, so the stencils do not cross the endpoints and the intermediate odd nodes remain inside the patch. To check (2.6), fix $x_{0}$ and $0<r<R$ with $[x_{0}-R,x_{0}+R]\Subset(0,1)$. Choose even-index endpoints

$$x_{2p}\in(x_{0}-R,x_{0}-r),\qquad x_{2q}\in(x_{0}+r,x_{0}+R).$$

Both choices are possible when $2h<R-r$, independently of the position of $x_{0}$ relative to the grid. The resulting patch contains every node of $B_{r}(x_{0})$, lies in $B_{R}(x_{0})$, and its two stencil-boundary nodes belong to $B_{R}(x_{0})\setminus B_{r}(x_{0})$. Thus these intervals form a localizing family.

###### Theorem 5.2 (Convergence of the one-dimensional $Q^{2}$ Isaacs scheme).

Under the preceding assumptions, if

$$h^{2}+6hB<6a_{0},$$

the scheme (5.4) satisfies (SPC) on the aligned intervals and has a unique solution $U^{h}$ with the prescribed endpoint values. As $h\to 0$,

$$\max_{0\leq i\leq 2M}|U_{i}^{h}-u(x_{i})|\longrightarrow 0,$$

where $u\in C([0,1])$ is the viscosity solution of (5.1).

A row policy $\pi$ chooses a pair $(\alpha_{i},\beta_{i})$ at each node of $D=D_{p,q}^{h}$. Write $A_{D}^{\pi}$ for its interior coefficient matrix and $C_{D}^{\pi}$ for its two boundary columns.

###### Lemma 5.3 (Policywise inverse positivity).

Under (5.6), every aligned interval and every row policy satisfy

$$(A_{D}^{\pi})^{-1}\geq 0,\qquad-(A_{D}^{\pi})^{-1}C_{D}^{\pi}\geq 0.$$

The proof in Appendix A.2 eliminates the odd unknowns. The resulting even-node coefficients are nonpositive off the diagonal and strictly dominant on the diagonal.

###### Proof of Theorem 5.2.

Write $L_{h,i}^{\alpha\beta}$ for the affine operator associated with the controls $(\alpha,\beta)$ in (5.4). At each interior node choose

$$\alpha_{W}\in\operatorname*{arg\,max}_{\alpha}\min_{\beta}L_{h,i}^{\alpha\beta}[W],\qquad\beta_{V}\in\operatorname*{arg\,min}_{\beta}L_{h,i}^{\alpha_{W}\beta}[V].$$

Then

$$\displaystyle\mathcal{S}_{h,i}[V] \displaystyle\geq\min_{\beta}L_{h,i}^{\alpha_{W}\beta}[V]=L_{h,i}^{\alpha_{W}\beta_{V}}[V],$$

$$\displaystyle\mathcal{S}_{h,i}[W] \displaystyle=\min_{\beta}L_{h,i}^{\alpha_{W}\beta}[W]\leq L_{h,i}^{\alpha_{W}\beta_{V}}[W].$$

The asymmetric choices give the directions needed on subtraction. The forcing cancels, and the resulting row policy satisfies

$$A_{D}^{\pi}(V-W)_{D}+C_{D}^{\pi}(V-W)_{\partial_{h}D}\leq\mathcal{S}_{h}[V]-\mathcal{S}_{h}[W]\leq 0.$$

Multiplication by the nonnegative interior inverse gives

$$(V-W)_{D}\leq-(A_{D}^{\pi})^{-1}C_{D}^{\pi}(V-W)_{\partial_{h}D}\leq 0.$$

The last inequality uses the nonnegative boundary-transfer matrix in (5.7) and the ordering on $\partial_{h}D$. We thus obtained (SPC) on the localizing family and uniqueness on the full interval $D=D_{0,M}^{h}$. We prove existence by two finite Bellman policy iterations. For a fixed rowwise outer policy $\boldsymbol{\alpha}=(\alpha_{i})_{x_{i}\in D}$, define the inner Bellman operator

$$F_{h}^{\boldsymbol{\alpha}}[V]_{i}=\min_{\beta\in\mathcal{B}}L_{h,i}^{\alpha_{i}\beta}[V].$$

First solve $F_{h}^{\boldsymbol{\alpha}}[Z]=0$ with the prescribed endpoints. Start with the solution $Z^{(0)}$ of any inner row policy. If $Z^{(k)}$ solves a policy equation, then $F_{h}^{\boldsymbol{\alpha}}[Z^{(k)}]\leq 0$. Choose $\boldsymbol{\beta}^{(k+1)}$ attaining the minimum at $Z^{(k)}$ and solve its linear equations for $Z^{(k+1)}$. Their difference gives

$$A_{D}^{\boldsymbol{\alpha},\boldsymbol{\beta}^{(k+1)}}(Z^{(k+1)}-Z^{(k)})_{D}=-F_{h}^{\boldsymbol{\alpha}}[Z^{(k)}]\geq 0.$$

There is no boundary contribution because both iterates have the same endpoint values. Inverse positivity implies $Z^{(k+1)}\geq Z^{(k)}$. Only finitely many inner row policies exist, each with a unique linear solution; a monotone sequence in this finite set must become stationary. The displayed identity then gives $F_{h}^{\boldsymbol{\alpha}}[Z]=0$. Comparison gives uniqueness of this inner Bellman solution.

Now start with any outer row policy $\boldsymbol{\alpha}^{(0)}$ and let $U^{(m)}$ be the unique inner Bellman solution for $\boldsymbol{\alpha}^{(m)}$. Since the full operator maximizes over the outer control, $\mathcal{S}_{h}[U^{(m)}]\geq 0$. Select $\boldsymbol{\alpha}^{(m+1)}$ attaining this maximum at every node and solve the new inner Bellman problem completely. Then

$$F_{h}^{\boldsymbol{\alpha}^{(m+1)}}[U^{(m)}]=\mathcal{S}_{h}[U^{(m)}]\geq 0,\qquad F_{h}^{\boldsymbol{\alpha}^{(m+1)}}[U^{(m+1)}]=0.$$

Comparison for the fixed-outer-policy Bellman operator implies $U^{(m+1)}\leq U^{(m)}$. There are only finitely many outer row policies and one inner solution for each, so this sequence also becomes stationary. At a stationary step the two identities give $\mathcal{S}_{h}[U]=0$. Thus the nested procedure proves existence in finitely many policy solves. The monotonicity argument uses a complete inner solve before each outer update; it does not require simultaneous improvement of both controls.

Put $F_{0}=\max_{\alpha,\beta}\|f^{\alpha\beta}\|_{\infty}$ and $g_{*}=\max\{|g_{0}|,|g_{1}|\}$. Stability follows by comparison with constants. For $C_{0}=\max\{F_{0},g_{*}\}$, every affine operator satisfies

$$L_{h,i}^{\alpha\beta}[C_{0}]=C_{0}-f_{i}^{\alpha\beta}\geq 0,\qquad L_{h,i}^{\alpha\beta}[-C_{0}]=-C_{0}-f_{i}^{\alpha\beta}\leq 0.$$

The endpoint values lie between $-C_{0}$ and $C_{0}$, so comparison gives $-C_{0}\leq U^{h}\leq C_{0}$ and hence $\|U^{h}\|_{\infty}\leq C_{0}$.

We now construct upper and lower barriers to show that the numerical solutions approach the prescribed Dirichlet values. We start with the affine function $\ell(x)=(1-x)g_{0}+xg_{1}$, which agrees with the boundary data, and consider barriers of the form $\ell\pm C\psi$. Here $\psi$ is nonnegative, vanishes at both endpoints, and is chosen concave so that the diffusion dominates the drift, i.e. $a_{0}(-\psi^{\prime\prime})>B|\psi^{\prime}|$. The second derivative of an exponential gains a factor $\kappa$ relative to its first derivative, so symmetrize about $1/2$ and subtract the resulting profile from its endpoint value:

$$\psi(x)=\cosh(\kappa/2)-\cosh\bigl(\kappa(x-1/2)\bigr),\qquad\kappa>B/a_{0}.$$

Writing $\theta=\kappa(x-1/2)$ and $\mu=\kappa(a_{0}\kappa-B)>0$, every pair of controls satisfies

$$-a^{\alpha\beta}\psi^{\prime\prime}+b^{\alpha\beta}\psi^{\prime}\geq a_{0}\kappa^{2}\cosh\theta-B\kappa|\sinh\theta|\geq\mu\cosh\theta\geq\mu.$$

Here $|\sinh\theta|\leq\cosh\theta$ explains the drift domination. The parity of the stencil causes no difficulty: for a smooth profile $g$, the symmetric Taylor expansions give

$$(\mathcal{Q}_{h}g)_{i}=\begin{cases}-g^{\prime\prime}(x_{i})-\dfrac{h^{2}}{12}g^{(4)}(x_{i})+O(h^{4}),&i\ \text{odd},\\[2.84526pt] -g^{\prime\prime}(x_{i})+\dfrac{h^{2}}{6}g^{(4)}(x_{i})+O(h^{4}),&i\ \text{even},\end{cases}\qquad D_{h}^{0}g=g^{\prime}+O(h^{2}).$$

Indeed, $g(x_{i}-h)+g(x_{i}+h)=2g+h^{2}g^{\prime\prime}+h^{4}g^{(4)}/12+O(h^{6})$; the analogous sum at distance $2h$ has coefficients $4$ and $4/3$ in place of $1$ and $1/12$. Inserting these sums in (5.3) gives the two displayed formulas. For the smooth barrier the remainders are uniform, including nodes next to the endpoints. Thus, for all sufficiently small $h$,

$$a_{i}^{\alpha\beta}(\mathcal{Q}_{h}\psi)_{i}+b_{i}^{\alpha\beta}(D_{h}^{0}\psi)_{i}+\psi(x_{i})\geq\mu/2$$

uniformly in the controls. Since $\mathcal{Q}_{h}\ell=0$, $D_{h}^{0}\ell=g_{1}-g_{0}$ and $\|\ell\|_{\infty}\leq g_{*}$, choose

$$K=\frac{2(F_{0}+B|g_{1}-g_{0}|+g_{*})}{\mu}.$$

For every pair of controls $(\alpha,\beta)$, the corresponding affine discrete operator is nonnegative on $\ell+K\psi$ and nonpositive on $\ell-K\psi$. Hence, they are a supersolution and a subsolution with the prescribed endpoint values. Comparison gives

$$|U_{i}^{h}-\ell(x_{i})|\leq K\psi(x_{i})\leq K\kappa\sinh(\kappa/2)\min\{x_{i},1-x_{i}\}.$$

This uniform endpoint decay ensures the Dirichlet condition for both half-relaxed limits.

Finally, the stencil radius is $2h$, and second-order Taylor expansion gives $\mathcal{Q}_{h}\phi\to-\phi^{\prime\prime}$ and $D_{h}^{0}\phi\to\phi^{\prime}$ locally uniformly for every $C^{2}$ test function. The finite control sets and continuous coefficients yield consistency of the max–min operator. Constant shifts satisfy $\mathcal{S}_{h}[\phi+\xi]=\mathcal{S}_{h}[\phi]+\xi$. This proves (H1)–(H2), and (SPC) gives (H3) by proposition 3.5. The convergence criterion corollary 2.7 completes the proof. ∎

## 6 Numerical simulations

We test the CWENO and one-dimensional $Q^{2}$ Isaacs schemes of sections 4 and 5, respectively, focusing on the transfer estimate for non-Lipschitz data and on max–min control switching and mesh refinement.

### 6.1 A Hamilton–Jacobi problem with non-Lipschitz initial data

We consider the one-periodic version of the Hamilton–Jacobi Cauchy problem (4.1), with $H(p)=p^{2}/2$, final time $T=1/8$, and initial datum

$$u_{0}(x)=\sqrt{\operatorname{dist}(x-1/3,\mathbb{Z})}.$$

This datum is bounded and uniformly continuous, but not Lipschitz. For $k\in\{4,8,16,20\}$, we use a periodic grid with

$$N=k^{3},\qquad h=N^{-1}=k^{-3},\qquad\tau=k^{-2}.$$

Thus $h=\tau^{3/2}=o(\tau)$, as required by theorem 4.2. We use the nonlinear weights of section 4 and evaluate the reference solution by the periodic Hopf–Lax formula.

Let $U^{n}$ denote the CWENO solution and $W^{n}$ the solution of its piecewise-linear, monotone companion introduced in the proof of theorem 4.2. We measure the final-time maximum error and the difference between the two numerical families by

$$E_{\infty}(T)=\max_{i}|U_{i}^{T/\tau}-u(T,x_{i})|,\qquad\Delta_{T}=\max_{0\leq n\tau\leq T}\|U^{n}-W^{n}\|_{\infty}.$$

For this datum, $\omega_{u_{0}}(h)\leq\sqrt{h}$ and $m_{H}=1$. The estimate (4.7) therefore gives

$$\Delta_{T}\leq B_{h,\tau}:=\frac{\sqrt{h}}{4}+\frac{Th^{2}}{8\tau^{2}}.$$

Figure 2 compares the initial, exact, and CWENO profiles at the final time, and displays $E_{\infty}(T)$, $\Delta_{T}$, and $B_{h,\tau}$ under refinement. Both measured quantities decrease, and the difference from the monotone companion remains below the predicted bound. This illustrates the transfer estimate used in the convergence proof without a uniform numerical Lipschitz assumption.

Figure 2: CWENO experiment for non-Lipschitz initial data with $h=\tau^{3/2}$. Left: initial datum and exact and CWENO profiles at $T=1/8$ on the finest grid ($k=20$). Right: final-time maximum error, difference from the monotone companion, and the bound from (4.7).

### 6.2 An Isaacs problem with switching controls

We test (5.4) with two controls for each player, $r,s\in\{-1,1\}$, variable diffusion, nonzero drift and nonzero Dirichlet data. Choose

$$a^{r,s}(x)=1+\frac{1}{5}\sin(2\pi x)+\frac{r}{5}+\frac{s}{10},\qquad b^{r,s}=\frac{2}{5}r-\frac{3}{10}s+\frac{3}{5}rs.$$

For the coefficients in (5.2), we have $a_{0}=1/2$, $a_{1}=3/2$, and $B=13/10$; the sufficient mesh condition in (5.6) is $h^{2}+7.8h<3$. In particular, the diffusion contrast is $3$, and the one-dimensional positivity proof applies without any additional contrast bound.

Take the smooth exact solution

$$u_{\rm ex}(x)=0.3-0.5x+\sin(2\pi x),\qquad g_{0}=0.3,\quad g_{1}=-0.2,$$

and a common forcing computed from its continuous derivatives:

$$f(x)=\max_{r\in\{-1,1\}}\min_{s\in\{-1,1\}}\{-a^{r,s}(x)u_{\rm ex}^{\prime\prime}(x)+b^{r,s}u_{\rm ex}^{\prime}(x)+u_{\rm ex}(x)\}.$$

The forcing is continuous and independent of the grid. Its derivative may change where controls switch; the exact solution remains smooth. We use $h=1/n$ for the six even values of $n$ in table 1. All satisfy the mesh condition.

The equations are solved by nested policy iteration: for each outer policy, stabilize the inner minimizing policy, then update the outer maximizer, retaining controls at numerical ties. Each linear policy problem is solved by the odd-node elimination of Appendix A.2 and a tridiagonal solve. Stopping is checked against the full max–min residual in the original stencils, with tolerance $2\times 10^{-9}$. As an additional check, we assemble the discrete operators corresponding to the four pairs of controls and evaluate the nonlinear Isaacs operator at the computed solution. We then calculate the maximum absolute value of this operator over the interior grid nodes. The largest value obtained over all the grids is $6.02\times 10^{-10}$.

| $n$ | $E_{\infty}$ | Order | $R_{\infty}$ |
|---|---|---|---|
| 16 | $4.73\times 10^{-3}$ | – | $2.34\times 10^{-13}$ |
| 32 | $1.28\times 10^{-3}$ | 1.89 | $1.10\times 10^{-12}$ |
| 64 | $2.94\times 10^{-4}$ | 2.12 | $4.06\times 10^{-12}$ |
| 128 | $7.41\times 10^{-5}$ | 1.99 | $1.62\times 10^{-11}$ |
| 256 | $1.88\times 10^{-5}$ | 1.98 | $8.53\times 10^{-11}$ |
| 512 | $4.76\times 10^{-6}$ | 1.98 | $4.08\times 10^{-10}$ |

Table 1: One-dimensional $Q^{2}$ Isaacs test. Here $E_{\infty}=\max_{i}|U_{i}^{h}-u_{\rm ex}(x_{i})|$, the observed order is $\log_{2}(E_{\infty}(2h)/E_{\infty}(h))$, and $R_{\infty}=\max_{1\leq i\leq n-1}|\mathcal{S}_{h,i}[U^{h}]|$ is evaluated in the original stencils.

The maximum error decreases from $4.73\times 10^{-3}$ to $4.76\times 10^{-6}$, with final observed order 1.98. These results are consistent with second-order convergence for this test; they do not assert an accuracy rate for general continuous data. Figure 3 shows the solution, the selected controls and the refinement errors.

The game involves both optimizations. Declare a selected pair strictly active only when the outer maximizing gap and its inner minimizing gap both exceed $10^{-6}$. On $n=512$, the pairs $(-1,-1),(-1,1),(1,-1),(1,1)$ are strictly active on 17.22%, 23.87%, 48.73%, 10.18% of the interior nodes, respectively. Moreover, evaluating $\min_{s}\max_{r}L_{h}^{r,s}[U^{h}]$ instead of $\max_{r}\min_{s}L_{h}^{r,s}[U^{h}]$ gives a positive difference greater than $10^{-6}$ on 18.98% of these nodes, with maximum 3.58. Thus the order of the two optimizations matters in this test.

Figure 3: One-dimensional Isaacs experiment. Left: exact solution and sampled numerical values on $n=512$, with the strictly active pairs $(r,s)$ below. Right: maximum nodal error under refinement and a reference line proportional to $h^{2}$.

## Appendix A Technical proofs

### A.1 CWENO reconstruction and update comparison

###### Proof of Lemma 4.1.

For $x=x_{j}+sh$, $0\leq s\leq 1$, we have $I_{h}[V](x)=(1-s)V_{j}+sV_{j+1}$. The Newton interpolation formulas for the polynomials defined in section 4 give

$$\displaystyle P_{L}(x)-I_{h}[V](x) \displaystyle=\frac{s(s-1)}{2}\,\delta_{j}^{2}V,$$

$$\displaystyle P_{R}(x)-I_{h}[V](x) \displaystyle=\frac{s(s-1)}{2}\,\delta_{j+1}^{2}V,$$

$$\displaystyle Q(x)-P_{L}(x) \displaystyle=\frac{(s+1)s(s-1)}{6}\bigl(\delta_{j+1}^{2}V-\delta_{j}^{2}V\bigr).$$

Combining the first and third identities yields

$$Q(x)-I_{h}[V](x)=-\frac{s(1-s)}{2}\left(\frac{2-s}{3}\,\delta_{j}^{2}V+\frac{1+s}{3}\,\delta_{j+1}^{2}V\right).$$

Using the definition of $P_{0}$, we obtain

$$P_{0}(x)-I_{h}[V](x)=-\frac{s(1-s)}{2}\left(\frac{13-8s}{18}\,\delta_{j}^{2}V+\frac{5+8s}{18}\,\delta_{j+1}^{2}V\right).$$

For both CWENO and CWENOZ, the nonlinear weights are nonnegative and sum to one. The definition of $R_{h}$ and the preceding identities therefore give

$$R_{h}[V](x)-I_{h}[V](x)=-\frac{s(1-s)}{2}\bigl(\lambda_{j}(s)\delta_{j}^{2}V+(1-\lambda_{j}(s))\delta_{j+1}^{2}V\bigr),$$

where

$$\lambda_{j}(s)=\omega_{L}+\omega_{0}\frac{13-8s}{18},\qquad 1-\lambda_{j}(s)=\omega_{R}+\omega_{0}\frac{5+8s}{18}.$$

Both coefficients are nonnegative for $0\leq s\leq 1$ and sum to one. The semiconcavity assumption therefore yields

$$R_{h}[V](x)-I_{h}[V](x)\geq-\frac{s(1-s)}{2}\,Kh^{2}\geq-\frac{Kh^{2}}{8}.$$

Adding $\tau L((x_{i}-y)/\tau)$ to this inequality at $x=y$ and minimizing over $y\in\mathbb{R}$ gives $(T_{R}V)_{i}\geq(T_{I}V)_{i}-Kh^{2}/8$.

For the upper bound, let $y_{*}$ minimize $F_{i}(y)=I_{h}[V](y)+\tau L((x_{i}-y)/\tau)$. If $y_{*}$ is a node, interpolation gives $(T_{R}V)_{i}\leq(T_{I}V)_{i}$. Otherwise $y_{*}$ lies inside a cell, where $F_{i}^{\prime}(y_{*})=0$ and $F_{i}^{\prime\prime}\leq 1/(m_{H}\tau)$. At the closest endpoint $x_{k}$, whose distance from $y_{*}$ is at most $h/2$, Taylor’s formula gives

$$(T_{R}V)_{i}\leq V_{k}+\tau L((x_{i}-x_{k})/\tau)=F_{i}(x_{k})\leq F_{i}(y_{*})+\frac{h^{2}}{8m_{H}\tau}.$$

∎

### A.2 Odd-node elimination for the one-dimensional policy matrices

###### Proof of Lemma 5.3.

Fix an aligned interval $D_{p,q}^{h}$ and any row policy. Suppress its superscript and write the frozen equations with an arbitrary forcing:

$$a_{i}(\mathcal{Q}_{h}U)_{i}+b_{i}(D_{h}^{0}U)_{i}+U_{i}=d_{i},\qquad x_{i}\in D_{p,q}^{h}.$$

The selected coefficients may change independently at every node. Scale row $i$ by $h^{2}/a_{i}>0$ and put

$$r_{i}=\frac{h^{2}}{a_{i}},\qquad\theta_{i}=\frac{hb_{i}}{2a_{i}},\qquad g_{j}^{o}=\frac{h^{2}d_{2j+1}}{a_{2j+1}},\qquad g_{k}^{e}=\frac{h^{2}d_{2k}}{a_{2k}}.$$

With $v_{k}=U_{2k}$, $w_{j}=U_{2j+1}$, the odd equation contains only its two adjacent even nodes, so it can be solved explicitly:

$$w_{j}=\frac{g_{j}^{o}+(1+\theta_{2j+1})v_{j}+(1-\theta_{2j+1})v_{j+1}}{2+r_{2j+1}}.$$

The even equation before elimination is

$$\tfrac{1}{4}v_{k-1}-(2+\theta_{2k})w_{k-1}+(\tfrac{7}{2}+r_{2k})v_{k}-(2-\theta_{2k})w_{k}+\tfrac{1}{4}v_{k+1}=g_{k}^{e}.$$

Substitute (A.2). Each formerly positive $1/4$ coupling is offset by a path through the neighbouring odd node. Collecting terms gives the tridiagonal Schur complement

$$-\eta_{k}^{-}v_{k-1}+(\eta_{k}^{-}+\eta_{k}^{+}+\sigma_{k})v_{k}-\eta_{k}^{+}v_{k+1}=G_{k},\qquad p<k<q,$$

where

$$\eta_{k}^{-}=\frac{(2+\theta_{2k})(1+\theta_{2k-1})}{2+r_{2k-1}}-\frac{1}{4},\qquad\eta_{k}^{+}=\frac{(2-\theta_{2k})(1-\theta_{2k+1})}{2+r_{2k+1}}-\frac{1}{4},$$

$$\sigma_{k}=r_{2k}+\frac{(2+\theta_{2k})r_{2k-1}}{2+r_{2k-1}}+\frac{(2-\theta_{2k})r_{2k+1}}{2+r_{2k+1}},$$

$$G_{k}=g_{k}^{e}+\frac{(2+\theta_{2k})g_{k-1}^{o}}{2+r_{2k-1}}+\frac{(2-\theta_{2k})g_{k}^{o}}{2+r_{2k+1}}.$$

The diagonal identity follows by combining each eliminated-node contribution with its adjacent off-diagonal coefficient; the remaining positive reaction terms are exactly $\sigma_{k}$.

Put $\vartheta=hB/(2a_{0})$. The mesh condition gives $\vartheta<1/2$, $|\theta_{i}|\leq\vartheta$ and $r_{i}\leq h^{2}/a_{0}$. In particular, all coefficients in the odd-node recovery and in $G_{k}$ are nonnegative. More decisively,

$$\displaystyle 4(2-\vartheta)(1-\vartheta)-(2+h^{2}/a_{0}) \displaystyle=6-12\vartheta+4\vartheta^{2}-h^{2}/a_{0}$$

$$\displaystyle=\frac{6a_{0}-6hB-h^{2}}{a_{0}}+4\vartheta^{2}>0.$$

Consequently

$$\eta_{k}^{\pm}\geq\frac{(2-\vartheta)(1-\vartheta)}{2+h^{2}/a_{0}}-\frac{1}{4}>0,\qquad\sigma_{k}>0.$$

This calculation explains the sufficient mesh restriction. Only the lower diffusion bound enters; arbitrarily large diffusion contrast does not obstruct this one-dimensional elimination.

With $v_{p},v_{q}$ prescribed, the reduced matrix has positive diagonal, nonpositive off-diagonal entries and strict row diagonal dominance. It is nonsingular: applying the equation at a component of maximum absolute value rules out a nonzero kernel. It also has a nonnegative inverse. Indeed, if its right-hand side is nonnegative and an interior minimum $v_{k}<0$ existed with zero endpoint values, then

$$\eta_{k}^{-}(v_{k}-v_{k-1})+\eta_{k}^{+}(v_{k}-v_{k+1})+\sigma_{k}v_{k}<0,$$

a contradiction. Nonnegative endpoint values enter the reduced right-hand side with coefficients $\eta_{k}^{\pm}>0$, so the even-node solution is nonnegative whenever $d$ and the endpoint values are nonnegative. Formula (A.2) preserves this property at odd nodes. If $q=p+1$, there are no interior even nodes, and the same conclusion follows directly from the single odd equation.

Because $d$ was arbitrary and all row scalings are positive, this proves $(A_{D}^{\pi})^{-1}\geq 0$ and $-(A_{D}^{\pi})^{-1}C_{D}^{\pi}\geq 0$. ∎
