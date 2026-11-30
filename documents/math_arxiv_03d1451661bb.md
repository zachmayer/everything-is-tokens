---
url: https://arxiv.org/abs/2611.22319v1
published: 2026-11-17T07:17:40+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# Synchronized Normalized Solutions for a Critical Caffarelli--Kohn--Nirenberg System

We study positive synchronized normalized solutions to the critical Caffarelli–Kohn–Nirenberg system:

$$\left\{\begin{aligned} -\operatorname{div}(|x|^{-2a}\nabla u)&=\lambda_{1}|x|^{-2a}u+\beta_{1}|x|^{-bq}|u|^{q-2}u\\ &\quad+|x|^{-bp}\left(\mu_{1}|u|^{p-2}u+\nu\alpha|u|^{\alpha-2}u|v|^{\gamma}\right),\quad\text{in }\mathbb{R}^{N},\\ -\operatorname{div}(|x|^{-2a}\nabla v)&=\lambda_{2}|x|^{-2a}v+\beta_{2}|x|^{-bq}|v|^{q-2}v\\ &\quad+|x|^{-bp}\left(\mu_{2}|v|^{p-2}v+\nu\gamma|u|^{\alpha}|v|^{\gamma-2}v\right),\quad\text{in }\mathbb{R}^{N},\end{aligned}\right.$$

subject to the prescribed weighted masses

$$\int_{\mathbb{R}^{N}}|x|^{-2a}u^{2}\,dx=\rho_{1}^{2},\qquad\int_{\mathbb{R}^{N}}|x|^{-2a}v^{2}\,dx=\rho_{2}^{2},$$

where $N\geq 5$, $0\leq a<\frac{N-4}{2}$, $a<b<a+1$, $\alpha,\gamma>1$, $\alpha+\gamma=p=\frac{2N}{N-2(1+a-b)}$, $2<q<p$, $\beta_{i},\mu_{i},\rho_{i}>0$ for $i=1,2$, and $\nu>0$. The associated Lagrange multipliers $\lambda_{1},\lambda_{2}\in\mathbb{R}$ are unknown.

Under suitable algebraic compatibility conditions, we establish existence and multiplicity results for positive synchronized normalized solutions. The construction is based on synchronized reduction and critical energy estimates involving a finite-mass Caffarelli–Kohn–Nirenberg extremal. In the mass-subcritical regime, we find two positive solutions with opposite energies when $\beta=\beta_{1}\rho_{1}^{q-2}=\beta_{2}\rho_{2}^{q-2}$ is sufficiently small. In the mass-critical and mass-supercritical regimes, we obtain a synchronized Pohozaev ground state below the critical energy threshold for sufficiently small $\beta$ and for all $\beta>0$, respectively. All these solutions satisfy $\lambda_{1}=\lambda_{2}<0$. For symmetric mass-critical data with unit weighted masses, we further show that the full vector Pohozaev level is strictly lower than the synchronized one under a weak coupling condition.

Keywords: Caffarelli–Kohn–Nirenberg inequality; Normalized solution; Elliptic system; Critical exponent; Pohozaev constraint.

2020 Mathematics Subject Classification. 35J20; 35J47; 35J60; 35B33; 35B38; 49J35.

## 1 Introduction and main results

Coupled nonlinear Schrödinger equations arise in the study of interacting wave components, particularly in multicomponent Bose–Einstein condensates [16, 24] and nonlinear optics [9]. The interactions between different components play an important role in the existence and structure of standing waves [2, 25]. In normalized problems, the masses of the components are prescribed, while the corresponding frequencies are determined as Lagrange multipliers. This formulation connects the search for standing-wave profiles with critical points of the energy under mass constraints. For two components, the coupling must be treated together with two prescribed masses and two unknown multipliers.

The variational theory of normalized solutions for scalar nonlinear Schrödinger equations has attracted considerable attention. In the mass-subcritical regime, Cazenave and Lions [8] established the connection between constrained minimization, existence, and orbital stability of standing waves. When the energy is unbounded from below on the mass constraint, direct minimization is no longer applicable. Jeanjean [17] introduced a constrained mountain-pass framework based on a scaling parameter and the Pohozaev identity, which yields bounded Palais–Smale sequences. Further developments in the variational theory of normalized Schrödinger equations can be found in [1, 3, 18, 20, 21, 26].

For problems involving combined nonlinearities with Sobolev critical growth, a representative normalized model is

$$\begin{cases}-\Delta u=\lambda u+\mu|u|^{q-2}u+|u|^{2^{*}-2}u,&\text{in }\mathbb{R}^{N},\\[5.69054pt] \displaystyle\int_{\mathbb{R}^{N}}|u|^{2}\,dx=\rho^{2},\end{cases}$$

where $N\geq 3$, $2<q<2^{*}=\frac{2N}{N-2}$, $\mu,\rho>0$, and $\lambda\in\mathbb{R}$ is an unknown Lagrange multiplier. Soave [27] investigated normalized ground states for this type of problem and raised the question of the existence of a second solution of mountain-pass type in addition to the local minimizer. In the mass-subcritical regime and under suitable smallness assumptions, Jeanjean–Le [19] and Wei–Wu [28] subsequently established the corresponding multiplicity results for $N\geq 4$ and $N=3$, respectively. Related results for coupled Schrödinger systems, including least-energy solutions and solutions with prescribed masses, can be found in [2, 10, 25, 31, 32]. These developments naturally motivate the study of normalized Schrödinger systems in weighted critical settings, where singular weights introduce additional variational difficulties.

For weighted critical problems, the Caffarelli–Kohn–Nirenberg (CKN) inequality provides a natural framework for the analysis of such singular and critical nonlinearities. The sharp CKN inequality takes the form

$$S(a,b)\left(\int_{\mathbb{R}^{N}}|x|^{-bp}|w|^{p}\,dx\right)^{2/p}\leq\int_{\mathbb{R}^{N}}|x|^{-2a}|\nabla w|^{2}\,dx,$$

where $S(a,b)$ denotes the best constant, $p=\frac{2N}{N-2(1+a-b)}$, $0\leq a<\frac{N-4}{2}$, and $a<b<a+1$. The inequality was introduced by Caffarelli, Kohn and Nirenberg [5]. Catrina and Wang [7] investigated sharp constants and extremal functions, while Felli and Schneider [12] established symmetry-breaking results. Further developments concerning rigidity and stability can be found in [11, 13, 29, 30, 33]. The condition $a\geq 0$ places the sharp extremal in the radial-symmetry range, while $a<\frac{N-4}{2}$ ensures its square integrability with respect to the weight $|x|^{-2a}$. This finite-mass property is used in the critical energy estimates.

For normalized inhomogeneous Schrödinger equations with critical Hardy–Sobolev-type nonlinearities, Cardoso, de Oliveira and Miyagaki [6] established related existence results. Their work provides a relevant scalar framework for comparison, particularly in the case $a=0$, where the diffusion operator reduces to the standard Laplacian. More recently, Goel and Rai [15] studied a scalar weighted equation with the CKN critical exponent in a radial setting. Under suitable parameter restrictions, they obtained two positive radial normalized solutions in the mass-subcritical regime and established the existence of a positive radial normalized ground state in the mass-critical and mass-supercritical regimes. Their approach uses mass-preserving fiber maps to analyze the Pohozaev geometry and construct constrained Palais–Smale sequences. Strict energy estimates are then used to establish compactness at the relevant variational levels.

The present study concerns the coupled CKN system, which we treat through synchronized reduction. The resulting scalar variational problem is analyzed in the full weighted energy space of real-valued functions, without imposing radial symmetry. The main contributions of this paper concern the existence and multiplicity of compatible synchronized solutions to the coupled CKN system, together with a strict comparison between the synchronized and full vector Pohozaev levels.

For prescribed masses $\rho_{1},\rho_{2}>0$, we consider the system

$$\left\{\begin{aligned} -\operatorname{div}(|x|^{-2a}\nabla u)&=\lambda_{1}|x|^{-2a}u+\beta_{1}|x|^{-bq}|u|^{q-2}u\\ &\quad+|x|^{-bp}\left(\mu_{1}|u|^{p-2}u+\nu\alpha|u|^{\alpha-2}u|v|^{\gamma}\right),\quad\text{in }\mathbb{R}^{N},\\ -\operatorname{div}(|x|^{-2a}\nabla v)&=\lambda_{2}|x|^{-2a}v+\beta_{2}|x|^{-bq}|v|^{q-2}v\\ &\quad+|x|^{-bp}\left(\mu_{2}|v|^{p-2}v+\nu\gamma|u|^{\alpha}|v|^{\gamma-2}v\right),\quad\text{in }\mathbb{R}^{N},\\ \int_{\mathbb{R}^{N}}|x|^{-2a}u^{2}\,dx&=\rho_{1}^{2},\qquad\int_{\mathbb{R}^{N}}|x|^{-2a}v^{2}\,dx=\rho_{2}^{2},\end{aligned}\right.$$

where $N\geq 5$, $0\leq a<\frac{N-4}{2}$, $a<b<a+1$, $d=1+a-b$, $p=\frac{2N}{N-2d}$, and $2<q<p$. Here $\lambda_{1},\lambda_{2}\in\mathbb{R}$ are unknown Lagrange multipliers. The coupling exponents satisfy

$$\alpha>1,\qquad\gamma>1,\qquad\alpha+\gamma=p,$$

and the coefficients satisfy

$$\mu_{1}>0,\qquad\mu_{2}>0,\qquad\nu>0,\qquad\beta_{1}>0,\qquad\beta_{2}>0.$$

To construct synchronized solutions, we impose the compatibility conditions

$$\beta_{1}\rho_{1}^{q-2}=\beta_{2}\rho_{2}^{q-2}=\beta>0$$

and

$$\mu_{1}\rho_{1}^{p-2}+\nu\alpha\rho_{1}^{\alpha-2}\rho_{2}^{\gamma}=\mu_{2}\rho_{2}^{p-2}+\nu\gamma\rho_{1}^{\alpha}\rho_{2}^{\gamma-2}=\kappa>0.$$

Under these conditions, the synchronized ansatz

$$u=\rho_{1}w,\qquad v=\rho_{2}w$$

necessarily yields $\lambda_{1}=\lambda_{2}=:\lambda$. Consequently, the system (1.2) reduces, within the synchronized class, to the scalar normalized problem

$$\left\{\begin{aligned} -\operatorname{div}(|x|^{-2a}\nabla w)&=\lambda|x|^{-2a}w+\beta|x|^{-bq}|w|^{q-2}w+\kappa|x|^{-bp}|w|^{p-2}w,\\ \int_{\mathbb{R}^{N}}|x|^{-2a}w^{2}\,dx&=1,\end{aligned}\right.$$

where $\lambda\in\mathbb{R}$ is an unknown Lagrange multiplier.

The main compactness difficulties arise from critical concentration and the possible loss of prescribed masses under weak convergence. Moreover, the vector Pohozaev identity alone does not determine the signs of the two Lagrange multipliers separately. The synchronized reduction allows us to work with a single multiplier, while recovering the prescribed mass and excluding critical concentration remain essential.

Define the interpolation exponent and the mass-critical exponent by

$$\delta_{q}=\frac{(N-2a+2b)q-2N}{2q},\qquad q_{c}=\frac{2N+4}{N-2a+2b}.$$

The exponent $q_{c}$ is determined by the mass-preserving scaling (2.1). Accordingly, $2<q<q_{c}$, $q=q_{c}$, and $q_{c}<q<p$ correspond to the mass-subcritical, mass-critical, and mass-supercritical regimes, respectively.

Let $E$ denote the energy functional associated with (1.2), defined in (2.12), and let $\mathcal{S}_{\rm syn}$ and $\mathcal{P}_{\rm syn}$ be the synchronized mass constraint and Pohozaev set defined in (2.13). We denote by $K_{q}$ the optimal constant in the weighted Gagliardo–Nirenberg inequality (2.6), and by $T_{\kappa}$ the critical energy threshold for the reduced scalar problem, defined in Section 2. In the mass-subcritical regime, $\mathcal{P}_{\rm syn}^{-}$ denotes the upper branch of $\mathcal{P}_{\rm syn}$, while the positive smallness threshold $\beta_{0}$ is specified in Section 3. A synchronized Pohozaev ground state is understood as a minimizer of $E$ over $\mathcal{P}_{\rm syn}$. Our first main result is as follows.

###### Theorem 1.1.

Let $N\geq 5,0\leq a<\frac{N-4}{2},a<b<a+1,2<q<p$. Assume that (1.3), (1.4), and the compatibility conditions (1.5) and (1.6) hold.

- (i) If $2<q<q_{c}$, there exists

  $$\beta_{0}=\beta_{0}(N,a,b,q,\kappa)>0$$

  such that, for $0<\beta<\beta_{0}$, system (1.2) admits two positive synchronized normalized solutions

  $$(u^{+},v^{+})=(\rho_{1}w^{+},\rho_{2}w^{+}),\qquad(u^{-},v^{-})=(\rho_{1}w^{-},\rho_{2}w^{-}).$$

  The first is a local minimizer of $E$ on $\mathcal{S}_{\rm syn}$, while the second minimizes $E$ on $\mathcal{P}^{-}_{\rm syn}$. Their energies satisfy

  $$E(u^{+},v^{+})<0<E(u^{-},v^{-}).$$

- (ii) Assume that either $q=q_{c}$ and

  $$0<\beta<\frac{1}{\delta_{q}K_{q}},$$

  or $q_{c}<q<p$ and $\beta>0$ hold. Then system (1.2) admits a positive ground state on $\mathcal{P}_{\rm syn}$ of the form

  $$(u,v)=(\rho_{1}w,\rho_{2}w).$$

  Its energy satisfies

  $$0<E(u,v)<(\rho_{1}^{2}+\rho_{2}^{2})T_{\kappa}.$$

In all cases, the Lagrange multipliers satisfy

$$\lambda_{1}=\lambda_{2}=\lambda=(\delta_{q}-1)\beta\int_{\mathbb{R}^{N}}|x|^{-bq}|w|^{q}\,dx<0.$$

###### Remark 1.1.

In the mass-critical case $q=q_{c}$, $\delta_{q}=2/q_{c}$. Thus, condition (1.9) is equivalent to $\beta<q_{c}/(2K_{q})$. For unit weighted mass and parameters in the common range, the corresponding threshold in Goel and Rai [15] has the same form, with their interpolation coefficient $C_{a,b}^{q_{c}}$ in place of $K_{q}$.

###### Remark 1.2.

The compatibility conditions (1.5) and (1.6) hold for the symmetric data $\rho_{1}=\rho_{2}=\rho$, $\beta_{1}=\beta_{2}$, $\mu_{1}=\mu_{2}$, and $\alpha=\gamma=p/2$, with $\beta=\beta_{1}\rho^{q-2},\kappa=\rho^{p-2}\left(\mu_{1}+\frac{p}{2}\nu\right).$

More generally, these conditions also allow nonsymmetric data. With the masses, coupling exponents, and $\nu$ fixed, a family of compatible positive coefficients is given by

$$\beta_{i}=\beta\rho_{i}^{2-q},\quad i=1,2,\qquad\mu_{1}=\rho_{1}^{2-p}\left(\kappa-\nu\alpha\rho_{1}^{\alpha-2}\rho_{2}^{\gamma}\right),\qquad\mu_{2}=\rho_{2}^{2-p}\left(\kappa-\nu\gamma\rho_{1}^{\alpha}\rho_{2}^{\gamma-2}\right),$$

where $\beta>0$ and $\kappa>\nu\max\left\{\alpha\rho_{1}^{\alpha-2}\rho_{2}^{\gamma},\,\gamma\rho_{1}^{\alpha}\rho_{2}^{\gamma-2}\right\}.$

The next result compares the synchronized and full vector Pohozaev levels. The levels $m_{\rm vec}$, $m_{\rm syn}$, and $m_{\chi}$ are defined in Section 2.

###### Theorem 1.2 (Strict vector comparison).

Assume that $N\geq 5$, $0\leq a<\frac{N-4}{2}$, $a<b<a+1$, and $q=q_{c}$, and that (1.9) holds. Let

$$\displaystyle\rho_{1}=\rho_{2}=1,\qquad\beta_{1}=\beta_{2}=\beta,\qquad\mu_{1}=\mu_{2}=\mu>0,$$

$$\displaystyle\alpha=\gamma=p/2,\qquad\nu>0,\qquad\kappa=\mu+\frac{p}{2}\nu.$$

Then

$$0<m_{\rm vec}<m_{\mu},\qquad m_{\rm syn}=2m_{\kappa},\qquad m_{\chi}=\chi^{-2/(p-2)}m_{1}\quad(\chi>0).$$

In particular, if

$$0<\nu\leq\frac{2\mu}{p}\left(2^{(p-2)/2}-1\right),$$

then $m_{\rm vec}<m_{\rm syn}$. Every synchronized Pohozaev ground state provided by Theorem 1.1 has energy strictly greater than the full vector Pohozaev infimum.

The proof of Theorem 1.1 combines synchronized reduction with constrained variational methods. The mass-preserving fiber maps characterize the Pohozaev geometry and are used to construct bounded constrained Palais–Smale sequences. Compactness at the relevant energy levels is recovered through weighted subcritical embeddings and an energy-splitting argument in the spirit of Lions’ concentration–compactness principle [22, 23]. More precisely, Brezis–Lieb splitting [4] and the sharp CKN inequality yield the critical energy threshold $T_{\kappa}$ for nontrivial concentration, while the Lagrange multiplier identity recovers the prescribed mass of any nontrivial weak limit. To exclude critical concentration, we use a sharp CKN extremal with finite weighted mass to derive strict energy estimates without cutoff errors. In the mass-subcritical regime, the lower-branch solution is obtained by local minimization, while the upper-branch level lies strictly below the sum of the lower-branch level and $T_{\kappa}$. In the mass-critical and mass-supercritical regimes, the scalar Pohozaev level lies strictly below $T_{\kappa}$. These estimates yield the required compactness and establish the scalar existence results, which are then lifted to positive synchronized solutions of the original system.

The proof of Theorem 1.2 is based on a quantitative perturbation argument. We construct a vector test pair whose first component is a scalar ground state, while the second is a mass-normalized combination of a small multiple of the same ground state and a diffuse profile carrying the remaining mass. After mass normalization and a common mass-preserving dilation, an energy expansion yields $m_{\rm vec}<m_{\mu}$. The scaling law for $m_{\chi}$ and the identity $m_{\rm syn}=2m_{\kappa}$ then imply $m_{\rm vec}<m_{\rm syn}$ under the stated weak-coupling condition. Attainment of $m_{\rm vec}$ requires a separate compactness argument for both components and is not asserted here.

The remainder of the paper is organized as follows. Section 2 introduces the functional framework and establishes the synchronized reduction. In Section 3, we analyze the geometry of the fiber maps and construct constrained Palais–Smale sequences. Regularity properties, Pohozaev identities, and compactness results are established in Section 4. The scalar existence results in the different mass regimes are proved in Sections 5 and 6. Finally, Section 7 completes the analysis of the vector system with a strict comparison between the synchronized and full vector Pohozaev levels.

## 2 Functional framework

We introduce the weighted functional framework and establish the estimates and synchronized reduction used in the proofs.

For real-valued functions, we use the following notation to facilitate subsequent computations:

$$\displaystyle A(w) \displaystyle=\int|x|^{-2a}|\nabla w|^{2}, \displaystyle M(w) \displaystyle=\int|x|^{-2a}w^{2},$$

$$\displaystyle B(w) \displaystyle=\int|x|^{-bq}|w|^{q}, \displaystyle C(w) \displaystyle=\int|x|^{-bp}|w|^{p}.$$

Let $D_{a}^{1,2}$ be the completion of $C_{c}^{\infty}(\mathbb{R}^{N})$ with respect to the norm $A^{1/2}$, and set

$$X=D_{a}^{1,2}(\mathbb{R}^{N})\cap L^{2}(\mathbb{R}^{N};|x|^{-2a}),\quad\mathcal{S}=\{w\in X:M(w)=1\},$$

where $\|w\|_{X}^{2}=A(w)+M(w).$ Unless otherwise specified, all spatial integrals are taken over $\mathbb{R}^{N}$.

For $t\in\mathbb{R}$ and $w\in X$, define the mass-preserving dilation

$$(t\star w)(x)=e^{(N-2a)t/2}w(e^{t}x).$$

A change of variables yields

$$\displaystyle M(t\star w) \displaystyle=M(w), \displaystyle A(t\star w) \displaystyle=e^{2t}A(w),$$

$$\displaystyle B(t\star w) \displaystyle=e^{q\delta_{q}t}B(w), \displaystyle C(t\star w) \displaystyle=e^{pt}C(w).$$

In particular, $t\star w\in\mathcal{S}$ whenever $w\in\mathcal{S}$.

For comparison with the scalar formulation in [15], the rescaling $y=\kappa^{\frac{1}{p-2}}w,\widehat{\beta}=\beta\kappa^{-\frac{q-2}{p-2}}$ transforms (1.7) into an equivalent scalar problem with unit critical coefficient, prescribed mass $M(y)=\kappa^{2/(p-2)}$, and the same Lagrange multiplier $\lambda$. We retain $\kappa$ to make the synchronization compatibility conditions explicit.

For later use, we record the following ground-state transform, which relates the weighted space $X$ to the standard Sobolev space.

###### Lemma 2.1 (Ground-state transform).

The map $w\mapsto|x|^{-a}w$ is an isomorphism from $X$ onto $H^{1}(\mathbb{R}^{N})$. For $z=|x|^{-a}w$, we have

$$M(w)=\|z\|_{2}^{2},\qquad A(w)=\int|\nabla z|^{2}-\mu_{a}\int|x|^{-2}z^{2},\qquad\mu_{a}=a(N-2-a).$$

Smooth functions compactly supported away from the origin are dense in $X$.

###### Proof.

For any $w\in C_{c}^{\infty}(\mathbb{R}^{N}\setminus\{0\})$, using

$$\operatorname{div}(|x|^{-2a-2}x)=(N-2-2a)|x|^{-2a-2},$$

integration by parts and the Hölder inequality yield

$$\displaystyle(N-2-2a)\int_{\mathbb{R}^{N}}|x|^{-2a-2}w^{2}\,dx \displaystyle=-2\int_{\mathbb{R}^{N}}|x|^{-2a-2}w\,x\cdot\nabla w\,dx$$

$$\displaystyle\leq 2\left(\int_{\mathbb{R}^{N}}|x|^{-2a-2}w^{2}\,dx\right)^{1/2}A(w)^{1/2}.$$

Since $N-2-2a>0$, it follows that

$$\int_{\mathbb{R}^{N}}|x|^{-2a-2}w^{2}\,dx\leq\frac{4}{(N-2-2a)^{2}}A(w).$$

For any $\varphi\in C_{c}^{\infty}(\mathbb{R}^{N})$, let $\eta_{\varepsilon}$ be a smooth cutoff satisfying $\eta_{\varepsilon}=0$ on $B_{\varepsilon}$, $\eta_{\varepsilon}=1$ outside $B_{2\varepsilon}$, and $|\nabla\eta_{\varepsilon}|\leq C/\varepsilon$. Then $\eta_{\varepsilon}\varphi\in C_{c}^{\infty}(\mathbb{R}^{N}\setminus\{0\})$, and

$$A(\eta_{\varepsilon}\varphi-\varphi)\leq C_{\varphi}\left(\varepsilon^{N-2a}+\varepsilon^{N-2-2a}\right)\longrightarrow 0\quad\text{as }\varepsilon\to 0^{+},$$

since $N-2-2a>0$. Consequently, $C_{c}^{\infty}(\mathbb{R}^{N}\setminus\{0\})$ is dense in $D_{a}^{1,2}(\mathbb{R}^{N})$, and (2.4) extends to all $w\in D_{a}^{1,2}(\mathbb{R}^{N})$ by continuity.

We next establish the density in $X$. For any $w\in X$, choose a smooth radial cutoff $\chi_{\varepsilon,R}$ such that $\chi_{\varepsilon,R}=1$ on $\{2\varepsilon\leq|x|\leq R\}$, $\chi_{\varepsilon,R}=0$ on $\{|x|\leq\varepsilon\}\cup\{|x|\geq 2R\}$, and $|\nabla\chi_{\varepsilon,R}|\leq C/|x|$. By the product rule,

$$\displaystyle\|w-\chi_{\varepsilon,R}w\|_{X}^{2} \displaystyle\leq C\int_{\{|x|<2\varepsilon\}\cup\{|x|>R\}}|x|^{-2a}(|\nabla w|^{2}+w^{2})\,dx$$

$$\displaystyle\quad+C\int_{\{\varepsilon<|x|<2\varepsilon\}\cup\{R<|x|<2R\}}|x|^{-2a-2}w^{2}\,dx\longrightarrow 0$$

as $\varepsilon\to 0^{+}$ and $R\to\infty$. Indeed, the convergence follows from $w\in X$ and the integrability of $|x|^{-2a-2}w^{2}$ ensured by (2.4). For fixed $\varepsilon$ and $R$, the weights are bounded above and below on the annulus containing the support of $\chi_{\varepsilon,R}w$. Standard mollification therefore yields an approximation in $C_{c}^{\infty}(\mathbb{R}^{N}\setminus\{0\})$ converging to $\chi_{\varepsilon,R}w$ in $X$. Hence $C_{c}^{\infty}(\mathbb{R}^{N}\setminus\{0\})$ is dense in $X$.

For $w\in C_{c}^{\infty}(\mathbb{R}^{N}\setminus\{0\})$, setting $z=|x|^{-a}w$, a direct computation followed by integration by parts yields (2.3). By the classical Hardy inequality,

$$\int_{\mathbb{R}^{N}}|x|^{-2}z^{2}\,dx\leq\frac{4}{(N-2)^{2}}\int_{\mathbb{R}^{N}}|\nabla z|^{2}\,dx,$$

we obtain

$$\left(1-\frac{4\mu_{a}}{(N-2)^{2}}\right)\|\nabla z\|_{2}^{2}\leq A(w)\leq\|\nabla z\|_{2}^{2}.$$

Since

$$1-\frac{4\mu_{a}}{(N-2)^{2}}=\left(\frac{N-2-2a}{N-2}\right)^{2}>0,$$

the gradient norms are equivalent. Together with the mass identity $M(w)=\|z\|_{2}^{2}$ and the density established above, this shows that the transformation $T:w\mapsto|x|^{-a}w$ extends to a continuous linear map from $X$ into $H^{1}(\mathbb{R}^{N})$.

To establish surjectivity, let $z\in H^{1}(\mathbb{R}^{N})$. Since $N\geq 3$, $C_{c}^{\infty}(\mathbb{R}^{N}\setminus\{0\})$ is dense in $H^{1}(\mathbb{R}^{N})$. Thus, there exists a sequence $\{z_{n}\}\subset C_{c}^{\infty}(\mathbb{R}^{N}\setminus\{0\})$ such that $z_{n}\to z$ in $H^{1}(\mathbb{R}^{N})$. Setting $w_{n}=|x|^{a}z_{n}$, the preceding estimates imply that $\{w_{n}\}$ is Cauchy in $X$. Hence $w_{n}\to w$ in $X$ for some $w\in X$. Since

$$\|w_{n}-|x|^{a}z\|_{L^{2}(\mathbb{R}^{N};|x|^{-2a})}=\|z_{n}-z\|_{2}\longrightarrow 0,$$

we have $w=|x|^{a}z$, and consequently $Tw=z$. Moreover, the same estimates yield

$$\|T^{-1}z\|_{X}^{2}\leq\|z\|_{H^{1}(\mathbb{R}^{N})}^{2}.$$

Therefore, $T$ is a topological isomorphism from $X$ onto $H^{1}(\mathbb{R}^{N})$. ∎

The dilation (2.1) satisfies

$$\|t\star h\|_{X}^{2}=e^{2t}A(h)+M(h)\leq e^{2|t|}\|h\|_{X}^{2},\qquad t\in\mathbb{R},\quad h\in X.$$

By the density result in Lemma 2.1 and the estimate (2.5), the map $t\mapsto t\star h$ is continuous from $\mathbb{R}$ into $X$ for every $h\in X$.

###### Lemma 2.2.

For every $q\in(2,p]$, there exists an optimal constant $K_{q}>0$ such that

$$\int_{\mathbb{R}^{N}}|x|^{-bq}|w|^{q}\,dx\leq K_{q}A(w)^{\frac{q\delta_{q}}{2}}M(w)^{\frac{q(1-\delta_{q})}{2}},\qquad w\in X,$$

where

$$\delta_{q}=\frac{(N-2a+2b)q-2N}{2q}.$$

In particular, $\delta_{p}=1$, and (2.6) coincides with the sharp Caffarelli–Kohn–Nirenberg inequality (1.1) when $q=p$.

###### Proof.

For $q\in(2,p]$,

$$\delta_{q}=b-a+N\left(\frac{1}{2}-\frac{1}{q}\right),\qquad b-a<\delta_{q}\leq 1.$$

Moreover,

$$\frac{1}{q}-\frac{b}{N}=\delta_{q}\left(\frac{1}{2}-\frac{a+1}{N}\right)+(1-\delta_{q})\left(\frac{1}{2}-\frac{a}{N}\right).$$

Setting $\sigma_{q}=-a-\frac{b-a}{\delta_{q}},$ we obtain

$$-b=\delta_{q}\sigma_{q}+(1-\delta_{q})(-a),\qquad 0<-a-\sigma_{q}=\frac{b-a}{\delta_{q}}<1.$$

Since $a<(N-2)/2$ and $bq\leq bp<N$, the Caffarelli–Kohn–Nirenberg inequality [5] yields

$$\||x|^{-b}w\|_{q}\leq C_{q}\||x|^{-a}\nabla w\|_{2}^{\delta_{q}}\||x|^{-a}w\|_{2}^{1-\delta_{q}}$$

for all $w\in C_{c}^{\infty}(\mathbb{R}^{N})$. Raising both sides to the power $q$ and using the density of $C_{c}^{\infty}(\mathbb{R}^{N})$ in $X$, we obtain (2.6). The optimal constant $K_{q}$ is therefore positive and finite. ∎

The functionals $B$ and $C$ are of class $C^{1}$ on $X$. Indeed, for $r>2$ and real $s,t$,

$$\left||s|^{r-2}s-|t|^{r-2}t\right|\leq(r-1)(|s|+|t|)^{r-2}|s-t|.$$

Applying this scalar inequality to $|x|^{-b}w$ and using the Hölder inequality and Lemma 2.2, we find that the derivatives of $B$ and $C$ are locally Lipschitz from $X$ to its dual. In particular, $A,B,C$ are uniformly Lipschitz on bounded subsets of $X$.

###### Proposition 2.1.

For every $q\in(2,p)$, the embedding

$$X\hookrightarrow L^{q}(\mathbb{R}^{N};|x|^{-bq})$$

is compact.

###### Proof.

Let $w_{n}\rightharpoonup w$ in $X$. Put $z_{n}=w_{n}-w$. Fix $0<R_{0}<R_{1}$. The weights are bounded above and below on

$$\Omega_{R_{0},R_{1}}=\{x:R_{0}<|x|<R_{1}\}.$$

Hence $z_{n}\rightharpoonup 0$ in $H^{1}(\Omega_{R_{0},R_{1}})$. Since $p<2^{*}=\frac{2N}{N-2}$, Rellich’s theorem gives

$$\int_{\Omega_{R_{0},R_{1}}}|x|^{-bq}|z_{n}|^{q}\,dx\longrightarrow 0.$$

For $0<R<1$, the Hölder inequality and (1.1) give

$$\displaystyle\int_{|x|<R}|x|^{-bq}|z_{n}|^{q}\,dx=\int_{|x|<R}\left(|x|^{-bp}|z_{n}|^{p}\right)^{\frac{q}{p}}\,dx\leq|B_{R}|^{1-\frac{q}{p}}C(z_{n})^{\frac{q}{p}}\leq CR^{N\left(1-\frac{q}{p}\right)}.$$

Next, choose $\vartheta\in(0,1)$ such that $\frac{1}{q}=\frac{\vartheta}{2}+\frac{1-\vartheta}{p}.$ For $R>1$, the Hölder inequality yields

$$\displaystyle\int_{|x|>R}|x|^{-bq}|z_{n}|^{q}\,dx\leq R^{-\vartheta q(b-a)}M(z_{n})^{\frac{\vartheta q}{2}}C(z_{n})^{\frac{(1-\vartheta)q}{p}}\leq CR^{-\vartheta q(b-a)}.$$

The bounds in (2.9) and (2.10) are uniform in $n$. Letting $R_{0}\to 0^{+}$ and $R_{1}\to\infty$, we conclude that

$$w_{n}\longrightarrow w\quad\text{in }L^{q}(\mathbb{R}^{N};|x|^{-bq}).$$

∎

The following lemma provides a sharp CKN extremal with finite weighted mass. This property is essential for the subsequent critical energy estimates.

###### Lemma 2.3.

Let $N\geq 5,0\leq a<\frac{N-4}{2},a<b<a+1.$ Then, the sharp constant $S(a,b)$ is attained by a positive radial function $W\in X$. Up to multiplication and dilation, this function has the form

$$W(x)=c_{0}\left(1+|x|^{\sigma}\right)^{-m},\qquad\sigma=\frac{2d(N-2-2a)}{N-2d},\qquad m=\frac{N-2d}{2d}.$$

In particular,

$$\frac{A(W)}{C(W)^{2/p}}=S(a,b),\qquad M(W)<\infty.$$

###### Proof.

The existence and radiality follow from the sharp Caffarelli–Kohn–Nirenberg theory in the range $a\geq 0$; see [7]. The Emden–Fowler reduction gives (2.11). The profile is bounded near the origin. At infinity,

$$W(x)\asymp|x|^{-(N-2-2a)}.$$

Thus the weighted mass density is comparable to

$$r^{N-1-2a}r^{-2(N-2-2a)}=r^{-N+3+2a}.$$

It is integrable at infinity exactly when $a<(N-4)/2$. Hence $W\in X$. ∎

For the scalar problem (1.7), we define the critical energy threshold

$$T_{\kappa}=\frac{d}{N}S(a,b)^{\frac{N}{2d}}\kappa^{-\frac{N-2d}{2d}}$$

and the energy functional

$$J(w)=\frac{1}{2}A(w)-\frac{\beta}{q}B(w)-\frac{\kappa}{p}C(w).$$

The corresponding Pohozaev functional is

$$P(w)=\left.\frac{d}{dt}J(t\star w)\right|_{t=0}=A(w)-\delta_{q}\beta B(w)-\kappa C(w),$$

and the scalar Pohozaev set is

$$\mathcal{P}=\{w\in\mathcal{S}:P(w)=0\}.$$

The energy functional of the original coupled system is

$$\displaystyle E(u,v) \displaystyle=\frac{1}{2}\int_{\mathbb{R}^{N}}|x|^{-2a}\left(|\nabla u|^{2}+|\nabla v|^{2}\right)\,dx-\frac{1}{q}\int_{\mathbb{R}^{N}}|x|^{-bq}\left(\beta_{1}|u|^{q}+\beta_{2}|v|^{q}\right)\,dx$$

$$\displaystyle\quad-\frac{1}{p}\int_{\mathbb{R}^{N}}|x|^{-bp}\left(\mu_{1}|u|^{p}+\mu_{2}|v|^{p}+p\nu|u|^{\alpha}|v|^{\gamma}\right)\,dx.$$

We denote the mixed nonlinear term by

$$D(u,v)=\int_{\mathbb{R}^{N}}|x|^{-bp}|u|^{\alpha}|v|^{\gamma}\,dx.$$

By the Hölder inequality, $D(u,v)\leq C(u)^{\alpha/p}C(v)^{\gamma/p}.$ Since $\alpha,\gamma>1$, the weighted Sobolev embeddings imply that $E\in C^{1}(X^{2},\mathbb{R})$. The corresponding mass constraint and Pohozaev set are defined by

$$\mathcal{S}_{\rm vec}=\{(u,v)\in X^{2}:M(u)=\rho_{1}^{2},\ M(v)=\rho_{2}^{2}\},$$

and

$$\mathcal{P}_{\rm vec}=\left\{(u,v)\in\mathcal{S}_{\rm vec}:\left.\frac{d}{dt}E(t\star u,t\star v)\right|_{t=0}=0\right\},$$

respectively.

Finally, we introduce the synchronized mass constraint and Pohozaev set

$$\mathcal{S}_{\rm syn}=\{(\rho_{1}w,\rho_{2}w):w\in\mathcal{S}\},\quad\mathcal{P}_{\rm syn}=\{(\rho_{1}w,\rho_{2}w):w\in\mathcal{P}\}.$$

In the mass-subcritical regime, we further define

$$\mathcal{P}_{\rm syn}^{-}=\{(\rho_{1}w,\rho_{2}w):w\in\mathcal{P}^{-}\},$$

where $\mathcal{P}^{-}$ denotes the upper scalar Pohozaev branch characterized in Lemma 3.1. Set

$$m_{\rm vec}=\inf_{\mathcal{P}_{\rm vec}}E,\qquad m_{\rm syn}=\inf_{\mathcal{P}_{\rm syn}}E.$$

For $\chi>0$, write

$$J_{\chi}=\frac{1}{2}A-\frac{\beta}{q}B-\frac{\chi}{p}C,\qquad\mathcal{P}_{\chi}=\{w\in\mathcal{S}:A(w)-\delta_{q}\beta B(w)-\chi C(w)=0\},$$

and let $m_{\chi}=\inf_{\mathcal{P}_{\chi}}J_{\chi}$.

###### Proposition 2.2.

Assume that (1.5) and (1.6) hold. If $w\in\mathcal{S}$ is a constrained critical point of $J$, then

$$(u,v)=(\rho_{1}w,\rho_{2}w)$$

is a normalized solution of (1.2) with $\lambda_{1}=\lambda_{2}=\lambda$. Moreover,

$$E(\rho_{1}w,\rho_{2}w)=(\rho_{1}^{2}+\rho_{2}^{2})J(w).$$

###### Proof.

Since $w$ is a constrained critical point of $J$ on $\mathcal{S}$, it satisfies (1.7) for some $\lambda\in\mathbb{R}$. The compatibility conditions (1.5) and (1.6) give

$$\beta\rho_{i}=\beta_{i}\rho_{i}^{q-1},\qquad i=1,2,$$

and

$$\kappa\rho_{1}=\mu_{1}\rho_{1}^{p-1}+\nu\alpha\rho_{1}^{\alpha-1}\rho_{2}^{\gamma},\qquad\kappa\rho_{2}=\mu_{2}\rho_{2}^{p-1}+\nu\gamma\rho_{1}^{\alpha}\rho_{2}^{\gamma-1}.$$

Multiplying (1.7) by $\rho_{1}$ and $\rho_{2}$, respectively, and using these identities, we obtain (1.2) with $\lambda_{1}=\lambda_{2}=\lambda$. The prescribed mass constraints follow from $M(w)=1$.

To prove (2.14), set $R=\rho_{1}^{2}+\rho_{2}^{2}$. The compatibility conditions yield

$$\beta_{1}\rho_{1}^{q}+\beta_{2}\rho_{2}^{q}=\beta R$$

and, since $\alpha+\gamma=p$,

$$\mu_{1}\rho_{1}^{p}+\mu_{2}\rho_{2}^{p}+p\nu\rho_{1}^{\alpha}\rho_{2}^{\gamma}=\kappa R.$$

Consequently, by (2.12),

$$E(\rho_{1}w,\rho_{2}w)=\frac{R}{2}A(w)-\frac{\beta R}{q}B(w)-\frac{\kappa R}{p}C(w)=RJ(w).$$

∎

The Pohozaev functional associated with the common mass-preserving dilation is given by

$$\displaystyle P_{\rm vec}(u,v) \displaystyle=A(u)+A(v)-\delta_{q}\bigl(\beta_{1}B(u)+\beta_{2}B(v)\bigr)$$

$$\displaystyle-\mu_{1}C(u)-\mu_{2}C(v)-p\nu D(u,v).$$

Indeed,

$$P_{\rm vec}(u,v)=\left.\frac{d}{dt}E(t\star u,t\star v)\right|_{t=0}.$$

By the compatibility conditions and (2.14), we obtain

$$P_{\rm vec}(\rho_{1}w,\rho_{2}w)=(\rho_{1}^{2}+\rho_{2}^{2})P(w),\qquad w\in\mathcal{S}.$$

Consequently,

$$\mathcal{P}_{\rm syn}=\mathcal{P}_{\rm vec}\cap\mathcal{S}_{\rm syn}.$$

Moreover, (2.14) shows that minimization of $J$ over $\mathcal{P}$ is equivalent to minimization of $E$ over $\mathcal{P}_{\rm syn}$. This correspondence is restricted to the synchronized class and does not characterize general vector solutions.

## 3 Fiber maps and constrained Palais–Smale sequences

In this section, we use the framework of Section 2 to establish the fiber geometry in Lemmas 3.1 and 3.2. We then develop the tools for constructing constrained Palais–Smale sequences.

For $w\in\mathcal{S}$, the mass-preserving dilation (2.1) and (2.2) give the fiber map

$$\Phi_{w}(t)=J(t\star w)=\frac{1}{2}e^{2t}A(w)-\frac{\beta}{q}e^{q\delta_{q}t}B(w)-\frac{\kappa}{p}e^{pt}C(w).$$

Writing $\theta=q\delta_{q}$, its derivatives are

$$\Phi_{w}^{\prime}(t)=e^{2t}A(w)-\delta_{q}\beta e^{\theta t}B(w)-\kappa e^{pt}C(w)$$

and

$$\Phi_{w}^{\prime\prime}(t)=2e^{2t}A(w)-q\delta_{q}^{2}\beta e^{\theta t}B(w)-p\kappa e^{pt}C(w).$$

If $\theta<2$, we partition the Pohozaev set $\mathcal{P}$ according to the sign of $\Phi_{w}^{\prime\prime}(0)$ as

$$\mathcal{P}=\mathcal{P}^{+}\cup\mathcal{P}^{-}\cup\mathcal{P}^{0},$$

where

$$\displaystyle\mathcal{P}^{+} \displaystyle=\bigl\{w\in\mathcal{P}:\Phi_{w}^{\prime\prime}(0)>0\bigr\},$$

$$\displaystyle\mathcal{P}^{-} \displaystyle=\bigl\{w\in\mathcal{P}:\Phi_{w}^{\prime\prime}(0)<0\bigr\},$$

$$\displaystyle\mathcal{P}^{0} \displaystyle=\bigl\{w\in\mathcal{P}:\Phi_{w}^{\prime\prime}(0)=0\bigr\}.$$

On $\mathcal{P}$,

$$J(w)=\frac{d}{N}A(w)-\left(\frac{1}{q}-\frac{\delta_{q}}{p}\right)\beta B(w)$$

and

$$J(w)=\left(\frac{\delta_{q}}{2}-\frac{1}{q}\right)\beta B(w)+\frac{d}{N}\kappa C(w).$$

For $s\geq 0$, define

$$f_{\beta}(s)=\frac{1}{2}s^{2}-\frac{\beta K_{q}}{q}s^{\theta}-\frac{\kappa}{pS(a,b)^{p/2}}s^{p}.$$

In the mass-subcritical case, $0<\theta<2$. To specify the smallness constant used below, set

$$c_{*}=\frac{p-2}{p-\theta}\left(\frac{(2-\theta)S(a,b)^{\frac{p}{2}}}{(p-\theta)\kappa}\right)^{\frac{2-\theta}{p-2}}$$

and

$$\beta_{\rm f}=\frac{c_{*}}{2\delta_{q}K_{q}}.$$

Choose

$$R_{*}=\frac{1}{2}\left(\frac{pS(a,b)^{p/2}}{8\kappa}\right)^{1/(p-2)}$$

and set

$$\beta_{\rm b}=\frac{q}{8K_{q}}R_{*}^{2-\theta}.$$

We use the constant

$$\beta_{0}=\min\{\beta_{\rm f},\beta_{\rm b}\}.$$

For the mass-critical case, assumption (1.9) ensures that

$$c_{\beta}:=1-\delta_{q}\beta K_{q}>0.$$

###### Lemma 3.1.

Let $2<q<q_{c}$ and $0<\beta<\beta_{0}$. Then $\mathcal{P}^{0}=\varnothing$. Each fiber map has exactly two critical points

$$t_{1}(w)<t_{2}(w).$$

The first is a strict local minimum with negative energy, and the second is a strict global maximum with positive energy. Moreover,

$$t_{1}(w)\star w\in\mathcal{P}^{+},\qquad t_{2}(w)\star w\in\mathcal{P}^{-}.$$

Both maps $w\mapsto t_{i}(w)$ are of class $C^{1}$.

###### Proof.

Put $s=e^{t}$. Equation (3.1) is equivalent to

$$g(s)=\delta_{q}\beta B(w),\qquad g(s)=A(w)s^{2-\theta}-\kappa C(w)s^{p-\theta}.$$

Direct differentiation shows that $g$ has a unique maximum, given by

$$\displaystyle\max_{s>0}g(s) \displaystyle=\frac{p-2}{p-\theta}A(w)\left(\frac{(2-\theta)A(w)}{(p-\theta)\kappa C(w)}\right)^{\frac{2-\theta}{p-2}}.$$

By (1.1),

$$C(w)\leq S(a,b)^{-p/2}A(w)^{p/2}.$$

Therefore

$$\max_{s>0}g(s)\geq c_{*}A(w)^{\theta/2}.$$

Since $M(w)=1$, (2.6) gives

$$\delta_{q}\beta B(w)\leq\delta_{q}\beta K_{q}A(w)^{\theta/2}<\frac{1}{2}c_{*}A(w)^{\theta/2}.$$

Thus (3.6) has exactly two positive roots. The sign pattern of $\Phi_{w}^{\prime}$ gives the local minimum and the global maximum. Since $\theta<2$,

$$\Phi_{w}(t)=-\frac{\beta}{q}e^{\theta t}B(w)+o(e^{\theta t})<0\quad\text{as }t\to-\infty.$$

Hence the first critical value is negative.

For the second value, applying (2.6) and (1.1) yields

$$\Phi_{w}(t)\geq\frac{1}{2}y^{2}-\frac{\beta K_{q}}{q}y^{\theta}-\frac{\kappa}{pS(a,b)^{p/2}}y^{p},\qquad y=e^{t}A(w)^{1/2}.$$

Taking $y=R_{*}$ and using (3.5), we obtain

$$\Phi_{w}(t_{R})\geq f_{\beta}(R_{*})\geq\frac{1}{4}R_{*}^{2}>0,\qquad e^{t_{R}}A(w)^{1/2}=R_{*}.$$

Thus the global maximum is positive.

The strict inequality in (3.7) rules out double roots of (3.6), and hence $\mathcal{P}^{0}=\varnothing$. The final assertion follows from the implicit function theorem. ∎

###### Lemma 3.2.

Let $q_{c}\leq q<p$. If $q=q_{c}$, assume in addition that (1.9) holds. Then, for every $w\in\mathcal{S}$, the fiber map $\Phi_{w}$ has exactly one critical point $t_{*}(w)$, which is a strict global maximum. Moreover, the map $w\mapsto t_{*}(w)$ is of class $C^{1}$ on $\mathcal{S}$.

###### Proof.

If $q>q_{c}$, then $\theta>2$. Dividing (3.1) by $e^{2t}$ gives

$$A(w)=\delta_{q}\beta e^{(\theta-2)t}B(w)+\kappa e^{(p-2)t}C(w).$$

The right-hand side increases strictly from $0$ to $+\infty$, so the equation has a unique root.

If $q=q_{c}$, then $\theta=2$. By (2.6),

$$A(w)-\delta_{q}\beta B(w)\geq c_{\beta}A(w)>0.$$

Equation (3.1) therefore admits a unique root $t_{*}(w)$. In both cases, $\Phi_{w}^{\prime}(t)$ changes sign from positive to negative at $t_{*}(w)$, so that $t_{*}(w)$ is the unique strict global maximizer of $\Phi_{w}$. Moreover, the identity $\Phi_{w}^{\prime}(t_{*}(w))=0$ gives

$$\Phi_{w}^{\prime\prime}(t_{*}(w))={}-\delta_{q}\beta(\theta-2)e^{\theta t_{*}(w)}B(w)-(p-2)\kappa e^{pt_{*}(w)}C(w)<0.$$

The implicit function theorem then implies that the map $w\mapsto t_{*}(w)$ is of class $C^{1}$ on $\mathcal{S}$. ∎

We now establish the variational properties common to the three mass regimes. Throughout the remainder of this section, we set

$$\mathcal{H}=\begin{cases}\mathcal{P}^{-},&2<q<q_{c},\\ \mathcal{P},&q_{c}\leq q<p.\end{cases}$$

We denote by $t_{*}(w)$ the unique global maximizer of $\Phi_{w}$, with $t_{*}(w)=t_{2}(w)$ when $q<q_{c}$. We assume $\beta<\beta_{0}$ in the mass-subcritical case and (1.9) in the mass-critical case.

###### Lemma 3.3 (Uniform fiber gap).

There exists a constant $c_{1}>0$ such that

$$-\Phi_{z}^{\prime\prime}(0)\geq c_{1}\qquad(z\in\mathcal{H}).$$

Moreover, for every $L>0$, there exist constants $r_{L},C_{L}>0$ such that

$$|t_{*}(y)|\leq C_{L}\|y-z\|_{X}$$

whenever $z\in\mathcal{H}$, $\|z\|_{X}\leq L$, $y\in\mathcal{S}$, and $\|y-z\|_{X}<r_{L}$.

###### Proof.

Suppose $\theta<2$. For $z\in\mathcal{P}^{-}$, the conditions $P(z)=0$ and $\Phi_{z}^{\prime\prime}(0)<0$ imply that

$$A(z)<\frac{p-\theta}{2-\theta}\kappa C(z).$$

Together with (1.1), this implies

$$A(z)\geq A_{*}:=\left(\frac{(2-\theta)S(a,b)^{p/2}}{(p-\theta)\kappa}\right)^{2/(p-2)}.$$

Since $c_{*}=\frac{p-2}{p-\theta}A_{*}^{(2-\theta)/2},$ the assumption $\beta<\beta_{\rm f}$, together with Lemma 2.2, gives

$$\displaystyle-\Phi_{z}^{\prime\prime}(0) \displaystyle=(p-2)A(z)-\delta_{q}(p-\theta)\beta B(z)$$

$$\displaystyle\geq\left(p-2-\delta_{q}(p-\theta)\beta K_{q}A_{*}^{(\theta-2)/2}\right)A(z)$$

$$\displaystyle\geq\frac{p-2}{2}A(z)\geq\frac{p-2}{2}A_{*}>0.$$

Next, suppose $\theta>2$. The identity $P(z)=0$ yields

$$-\Phi_{z}^{\prime\prime}(0)=\delta_{q}(\theta-2)\beta B(z)+(p-2)\kappa C(z)\geq\min\{\theta-2,p-2\}A(z).$$

By Lemma 2.2 and (1.1), we obtain

$$1\leq\delta_{q}\beta K_{q}A(z)^{(\theta-2)/2}+\kappa S(a,b)^{-p/2}A(z)^{(p-2)/2}.$$

Since $\theta>2$ and $p>2$, this inequality implies that $A(z)\geq A_{0}>0$ for some constant $A_{0}$ independent of $z$. Consequently, $-\Phi_{z}^{\prime\prime}(0)$ admits a uniform positive lower bound. Finally, suppose $\theta=2$. Recalling that $c_{\beta}=1-\delta_{q}\beta K_{q}>0$, we have

$$-\Phi_{z}^{\prime\prime}(0)=(p-2)\kappa C(z)\geq(p-2)c_{\beta}A(z).$$

Moreover, $P(z)=0$ and (1.1) imply $A(z)\geq\left(\frac{c_{\beta}S(a,b)^{p/2}}{\kappa}\right)^{\frac{2}{p-2}}.$ Thus (3.9) holds in all three cases.

We next prove (3.10). Define

$$H(t,y)=\Phi_{y}^{\prime}(t)=e^{2t}A(y)-\delta_{q}\beta e^{\theta t}B(y)-\kappa e^{pt}C(y).$$

Fix $L>0$ and let $z\in\mathcal{H}$ satisfy $\|z\|_{X}\leq L$. Since $t_{*}(z)=0$, we have

$$H(0,z)=0,\qquad H_{t}(0,z)=\Phi_{z}^{\prime\prime}(0)\leq-c_{1}.$$

Choose $r_{L}\leq 1$ so that $\|y\|_{X}\leq L+1$ whenever $\|y-z\|_{X}<r_{L}$. Since $A$, $B$, and $C$ are uniformly Lipschitz on bounded subsets of $X$, and $H(0,z)=0$, there exists a constant $K_{L}>0$, independent of $y$ and $z$, such that

$$|H(0,y)|+|H_{t}(0,y)-H_{t}(0,z)|\leq K_{L}\|y-z\|_{X}.$$

Furthermore, the explicit expression for $H$ yields a constant $M_{L}>0$ such that

$$|H_{tt}(t,y)|\leq M_{L}$$

for $|t|\leq 1$ and $\|y\|_{X}\leq L+1$. Consequently,

$$H_{t}(t,y)\leq-c_{1}+M_{L}|t|+K_{L}\|y-z\|_{X}.$$

Choose $h_{L},r_{L}\in(0,1)$ sufficiently small so that $M_{L}h_{L}+K_{L}r_{L}\leq\frac{c_{1}}{2},K_{L}r_{L}<\frac{c_{1}h_{L}}{4}.$ Then, whenever $\|y-z\|_{X}<r_{L}$,

$$H_{t}(t,y)\leq-\frac{c_{1}}{2}\qquad(|t|\leq h_{L}).$$

It follows that

$$H(-h_{L},y)>0,\qquad H(h_{L},y)<0.$$

Therefore, $H(\cdot,y)$ has a unique zero in $(-h_{L},h_{L})$. By the fiber geometry established in Lemma 3.1 and Lemma 3.2, this zero coincides with $t_{*}(y)$. Finally, the mean value theorem yields

$$\frac{c_{1}}{2}|t_{*}(y)|\leq|H(0,y)|\leq K_{L}\|y-z\|_{X}.$$

Thus (3.10) follows with $C_{L}=2K_{L}/c_{1}$. ∎

###### Lemma 3.4 (Maximum functional).

The functional

$$F(w)=\max_{t\in\mathbb{R}}J(t\star w)=\frac{1}{2}e^{2t_{*}(w)}A(w)-\frac{\beta}{q}e^{\theta t_{*}(w)}B(w)-\frac{\kappa}{p}e^{pt_{*}(w)}C(w)$$

is of class $C^{1}$ on $\mathcal{S}$, and its derivative is given by

$$dF(w)[h]=J^{\prime}(t_{*}(w)\star w)[t_{*}(w)\star h]\quad(h\in T_{w}\mathcal{S}).$$

Every local minimizer of $J$ on $\mathcal{H}$ is a constrained critical point of $J$ on $\mathcal{S}$.

###### Proof.

Differentiate (3.11). The coefficient of $dt_{*}(w)[h]$ vanishes because $H(t_{*}(w),w)=0$. The remaining terms yield (3.12), since the dilation is bounded and linear on $X$. Since $t_{*}$ is continuous on $\mathcal{S}$, the strong continuity of the dilation and (2.5) imply that the map $w\mapsto t_{*}(w)\star w$ is continuous from $\mathcal{S}$ into $\mathcal{H}$. Let $z\in\mathcal{H}$ be a local minimizer of $J$ on $\mathcal{H}$. Since $t_{*}(z)=0$, it follows that $z$ is a local minimizer of $F$ on $\mathcal{S}$. Consequently, $dF(z)=0$, and (3.12) yields $d(J|_{\mathcal{S}})(z)=0.$ ∎

###### Proposition 3.1 (Constrained Palais–Smale sequence).

Let $c=\inf_{\mathcal{H}}J$. If there exists a bounded minimizing sequence for $c$ in $\mathcal{H}$, then there exists a bounded Palais–Smale sequence $\{w_{n}\}\subset\mathcal{H}$ for $J|_{\mathcal{S}}$ at level $c$ satisfying

$$J(w_{n})\to c,\qquad P(w_{n})=0,\qquad\|d(J|_{\mathcal{S}})(w_{n})\|\to 0.$$

###### Proof.

The fiber lemmas give $F>0$ and $\inf_{\mathcal{S}}F=\inf_{\mathcal{H}}J=c$. Let $\{z_{n}\}\subset\mathcal{H}$ be a bounded minimizing sequence such that

$$J(z_{n})\leq c+\varepsilon_{n}^{2},\qquad\varepsilon_{n}\to 0^{+}.$$

Since $\mathcal{S}$ is closed in $X$, it is complete with respect to the induced metric. Applying Ekeland’s variational principle to $F$ on $\mathcal{S}$, we obtain $\{y_{n}\}\subset\mathcal{S}$ satisfying

$$\|y_{n}-z_{n}\|_{X}\leq\varepsilon_{n},\quad c\leq F(y_{n})\leq F(z_{n}),\quad\|dF(y_{n})\|_{(T_{y_{n}}\mathcal{S})^{*}}\leq\varepsilon_{n}.$$

The derivative estimate follows by applying Ekeland’s variational inequality along the normalized curves $\gamma(t)=\frac{y_{n}+th}{M(y_{n}+th)^{1/2}},h\in T_{y_{n}}\mathcal{S},$ which satisfy $\gamma(0)=y_{n}$ and $\gamma^{\prime}(0)=h$.

Since $\{z_{n}\}$ is bounded, there exists $L>0$ such that $\|z_{n}\|_{X}\leq L$ for all $n$. By (3.10), for all sufficiently large $n$,

$$|s_{n}|:=|t_{*}(y_{n})|\leq C_{L}\|y_{n}-z_{n}\|_{X}\leq C_{L}\varepsilon_{n}\to 0.$$

Set $w_{n}=s_{n}\star y_{n}$. Then $w_{n}\in\mathcal{H}$ and

$$J(w_{n})=F(y_{n})\to c,\qquad P(w_{n})=0.$$

Moreover, since $\{y_{n}\}$ is bounded and $s_{n}\to 0$, it follows from (2.5) that $\{w_{n}\}$ is bounded in $X$. Finally, for any $k\in T_{w_{n}}\mathcal{S}$, the mass-preserving dilation implies that $(-s_{n})\star k\in T_{y_{n}}\mathcal{S}$. Hence, by (3.12) and (2.5),

$$|J^{\prime}(w_{n})[k]|=|dF(y_{n})[(-s_{n})\star k]|\leq\|dF(y_{n})\|_{(T_{y_{n}}\mathcal{S})^{*}}\|(-s_{n})\star k\|_{X}\leq\varepsilon_{n}e^{|s_{n}|}\|k\|_{X}.$$

Consequently,

$$\|d(J|_{\mathcal{S}})(w_{n})\|\leq\varepsilon_{n}e^{|s_{n}|}\to 0,$$

which completes the proof. ∎

## 4 Compactness below the critical level

In this section, we establish compactness results below the critical energy level for use in the existence proofs in Sections 5 and 6.

###### Lemma 4.1 (Annular regularity and Pohozaev identity).

Let $w\in X$ be a nonzero weak solution of

$$-\operatorname{div}(|x|^{-2a}\nabla w)=\lambda|x|^{-2a}w+\beta|x|^{-bq}|w|^{q-2}w+\kappa|x|^{-bp}|w|^{p-2}w.$$

Then $w\in L^{\infty}_{\rm loc}\cap H^{2}_{\rm loc}$ away from the origin, and

$$P(w)=0,\qquad\lambda M(w)=(\delta_{q}-1)\beta B(w)<0.$$

If $w\geq 0$, then $w>0$ on $\mathbb{R}^{N}\setminus\{0\}$.

###### Proof.

Let $\Omega^{\prime}$ and $\Omega$ be bounded annuli centered at the origin such that $\Omega^{\prime}\Subset\Omega\Subset\mathbb{R}^{N}\setminus\{0\}$. Set

$$g(x)=|x|^{-2a},\qquad 2^{*}=\frac{2N}{N-2}.$$

There are constants $g_{0},g_{1}>0$ such that

$$g_{0}\leq g(x)\leq g_{1}\qquad(x\in\Omega).$$

Since $d=1+a-b\in(0,1)$, we have

$$p=\frac{2N}{N-2d}<2^{*},\qquad h:=\frac{2^{*}}{p-2}=\frac{N(N-2d)}{2d(N-2)}>\frac{N}{2}.$$

On $\Omega$, write (4.1) as

$$-\operatorname{div}(g\nabla w)=Vw,\qquad V=\lambda|x|^{-2a}+\beta|x|^{-bq}|w|^{q-2}+\kappa|x|^{-bp}|w|^{p-2}.$$

The embedding $H^{1}(\Omega)\hookrightarrow L^{2^{*}}(\Omega)$ gives

$$|w|^{p-2}\in L^{h}(\Omega),\qquad|w|^{q-2}\in L^{\frac{2^{*}}{q-2}}(\Omega)\subset L^{h}(\Omega).$$

Hence $V\in L^{h}(\Omega)$.

Let $s\geq 1$ and $L>0$. Choose $\eta\in C_{c}^{\infty}(\Omega)$ such that $0\leq\eta\leq 1$ and $\eta\equiv 1$ on $\Omega^{\prime}$. Set

$$w_{L}=\min\{|w|,L\},\qquad f_{L}=\eta ww_{L}^{s-1}.$$

Testing the weak equation with $\eta^{2}ww_{L}^{2s-2}$ gives

$$\int g\nabla w\cdot\nabla\bigl(\eta^{2}ww_{L}^{2s-2}\bigr)=\int V\eta^{2}w^{2}w_{L}^{2s-2}.$$

Expanding the left-hand side and applying the Cauchy–Schwarz and Young inequalities, we obtain

$$\|\nabla f_{L}\|_{2}^{2}\leq Cs^{2}\int|\nabla\eta|^{2}w^{2}w_{L}^{2s-2}+Cs^{2}\int|V|f_{L}^{2},$$

where $C>0$ is independent of $s$ and $L$. Set

$$r=\frac{2h}{h-1},\qquad\vartheta=\frac{N}{2h}\in(0,1).$$

Since

$$\frac{1}{r}=\frac{\vartheta}{2^{*}}+\frac{1-\vartheta}{2},$$

the Hölder inequality and the interpolation inequality yield

$$\int|V|f_{L}^{2}\leq\|V\|_{h}\|f_{L}\|_{r}^{2}\leq C\|\nabla f_{L}\|_{2}^{2\vartheta}\|f_{L}\|_{2}^{2(1-\vartheta)}\leq\varepsilon\|\nabla f_{L}\|_{2}^{2}+C\varepsilon^{-\frac{N}{2h-N}}\|f_{L}\|_{2}^{2}$$

for every $\varepsilon>0$, where the last inequality follows from the Young inequality. Choosing $\varepsilon=\frac{1}{2Cs^{2}}$ in (4.3) and absorbing the gradient term, we obtain

$$\|\nabla f_{L}\|_{2}^{2}\leq Cs^{\ell}\int\bigl(|\nabla\eta|^{2}+\eta^{2}\bigr)w^{2}w_{L}^{2s-2},$$

where $\ell=2+\frac{2N}{2h-N}.$ Here and below, $C>0$ denotes a constant independent of $s$ and $L$. Assume that $w\in L^{2s}(\Omega)$. Applying the Sobolev inequality to $f_{L}$ and then letting $L\to\infty$, we deduce from (4.4) and Fatou’s lemma that

$$\|w\|_{L^{2^{*}s}(\Omega^{\prime})}\leq\bigl(Cs^{\ell}(1+\|\nabla\eta\|_{\infty}^{2})\bigr)^{\frac{1}{2s}}\|w\|_{L^{2s}(\Omega)}.$$

Choose a decreasing sequence of annuli $\{\Omega_{j}\}_{j\geq 0}$ such that

$$\Omega^{\prime}\Subset\Omega_{j+1}\Subset\Omega_{j}\Subset\Omega,\qquad\bigcap_{j=0}^{\infty}\Omega_{j}=\overline{\Omega^{\prime}}.$$

For each $j\geq 0$, let $\eta_{j}\in C_{c}^{\infty}(\Omega_{j})$ satisfy

$$0\leq\eta_{j}\leq 1,\qquad\eta_{j}\equiv 1\ \text{on }\Omega_{j+1},\qquad\|\nabla\eta_{j}\|_{\infty}\leq C2^{j}.$$

Set

$$\sigma=\frac{N}{N-2}>1,\qquad s_{j}=\sigma^{j}.$$

Since $2^{*}s_{j}=2s_{j+1}$, applying (4.5) with $s=s_{j}$ and $\eta=\eta_{j}$ yields

$$\|w\|_{L^{2s_{j+1}}(\Omega_{j+1})}\leq\bigl(C4^{j}s_{j}^{\ell}\bigr)^{1/(2s_{j})}\|w\|_{L^{2s_{j}}(\Omega_{j})}.$$

Moreover,

$$\sum_{j=0}^{\infty}\frac{\log C+j\log 4+\ell\log s_{j}}{2s_{j}}<\infty,$$

since $s_{j}=\sigma^{j}$ with $\sigma>1$. Consequently, iterating the preceding inequality and letting $j\to\infty$, we obtain

$$\|w\|_{L^{\infty}(\Omega^{\prime})}\leq C\|w\|_{L^{2}(\Omega)}.$$

As $\Omega^{\prime}$ is arbitrary, it follows that

$$w\in L^{\infty}_{\mathrm{loc}}(\mathbb{R}^{N}\setminus\{0\}).$$

Dividing the equation by $g(x)=|x|^{-2a}$ on $\Omega$ gives

$$-\Delta w+2a\frac{x}{|x|^{2}}\cdot\nabla w=\lambda w+\beta|x|^{2a-bq}|w|^{q-2}w+\kappa|x|^{2a-bp}|w|^{p-2}w.$$

Its right-hand side is locally bounded. Interior estimates give

$$w\in H^{2}_{\rm loc}(\mathbb{R}^{N}\setminus\{0\})\cap W^{2,r}_{\rm loc}(\mathbb{R}^{N}\setminus\{0\})\qquad(1<r<\infty);$$

see [14, Chapters 8–9].

Let $0<2\varepsilon<R$. Choose a cutoff function $\chi_{\varepsilon,R}\in C_{c}^{\infty}(\mathbb{R}^{N}\setminus\{0\})$ satisfying $0\leq\chi_{\varepsilon,R}\leq 1$ and

$$\chi_{\varepsilon,R}=\begin{cases}1,&\text{if }\varepsilon\leq|x|\leq R,\\ 0,&\text{if }|x|\leq\varepsilon/2\text{ or }|x|\geq 2R,\end{cases}\qquad|x|\,|\nabla\chi_{\varepsilon,R}|\leq C.$$

The function

$$\varphi_{\varepsilon,R}=\chi_{\varepsilon,R}x\cdot\nabla w$$

belongs to $H_{0}^{1}(B_{2R}\setminus B_{\varepsilon/2})$ and is an admissible test function for the weak formulation. Put $\chi=\chi_{\varepsilon,R}$ and

$$\mathcal{A}_{\varepsilon,R}=\{\varepsilon/2<|x|<\varepsilon\}\cup\{R<|x|<2R\}.$$

Integration by parts gives

$$\displaystyle\int|x|^{-2a}\nabla w\cdot\nabla(\chi x\cdot\nabla w) \displaystyle=-\frac{N-2-2a}{2}\int\chi|x|^{-2a}|\nabla w|^{2}+\mathcal{R}_{A},$$

$$\displaystyle\lambda\int\chi|x|^{-2a}w(x\cdot\nabla w) \displaystyle=-\frac{N-2a}{2}\lambda\int\chi|x|^{-2a}w^{2}+\mathcal{R}_{M},$$

$$\displaystyle\beta\int\chi|x|^{-bq}|w|^{q-2}w(x\cdot\nabla w) \displaystyle=-\frac{N-bq}{q}\beta\int\chi|x|^{-bq}|w|^{q}+\mathcal{R}_{B},$$

$$\displaystyle\kappa\int\chi|x|^{-bp}|w|^{p-2}w(x\cdot\nabla w) \displaystyle=-\frac{N-bp}{p}\kappa\int\chi|x|^{-bp}|w|^{p}+\mathcal{R}_{C},$$

where

$$\displaystyle\mathcal{R}_{A} \displaystyle=\int|x|^{-2a}(x\cdot\nabla w)(\nabla\chi\cdot\nabla w)-\frac{1}{2}\int|x|^{-2a}(x\cdot\nabla\chi)|\nabla w|^{2},$$

$$\displaystyle\mathcal{R}_{M} \displaystyle=-\frac{\lambda}{2}\int|x|^{-2a}(x\cdot\nabla\chi)w^{2},$$

$$\displaystyle\mathcal{R}_{B} \displaystyle=-\frac{\beta}{q}\int|x|^{-bq}(x\cdot\nabla\chi)|w|^{q},$$

$$\displaystyle\mathcal{R}_{C} \displaystyle=-\frac{\kappa}{p}\int|x|^{-bp}(x\cdot\nabla\chi)|w|^{p}.$$

Set

$$e_{w}=|x|^{-2a}|\nabla w|^{2}+|\lambda||x|^{-2a}w^{2}+\beta|x|^{-bq}|w|^{q}+\kappa|x|^{-bp}|w|^{p}.$$

Then

$$|\mathcal{R}_{A}|+|\mathcal{R}_{M}|+|\mathcal{R}_{B}|+|\mathcal{R}_{C}|\leq C\int_{\mathcal{A}_{\varepsilon,R}}e_{w}.$$

Lemma 2.2 and (1.1) imply $e_{w}\in L^{1}(\mathbb{R}^{N})$. Therefore

$$\lim_{\varepsilon\to 0^{+}}\int_{|x|<\varepsilon}e_{w}=0,\qquad\lim_{R\to+\infty}\int_{|x|>R}e_{w}=0.$$

Letting $\varepsilon\to 0^{+}$ and $R\to+\infty$ gives

$$\frac{N-2-2a}{2}A(w)=\frac{N-2a}{2}\lambda M(w)+\frac{N-bq}{q}\beta B(w)+\frac{N-bp}{p}\kappa C(w).$$

Testing (4.1) with $w$ yields

$$A(w)=\lambda M(w)+\beta B(w)+\kappa C(w).$$

Set

$$c_{a}=\frac{N-2-2a}{2}.$$

By the definitions of $p$ and $\delta_{q}$, we have

$$\frac{N-2a}{2}=c_{a}+1,\qquad\frac{N-bq}{q}=c_{a}+1-\delta_{q},\qquad\frac{N-bp}{p}=c_{a}.$$

Subtracting $c_{a}$ times (4.7) from (4.6), we obtain

$$\lambda M(w)=(\delta_{q}-1)\beta B(w).$$

Consequently,

$$P(w)=A(w)-\delta_{q}\beta B(w)-\kappa C(w)=\lambda M(w)+(1-\delta_{q})\beta B(w)=0.$$

The function

$$r\longmapsto\delta_{r}=\frac{N-2a+2b}{2}-\frac{N}{r}$$

is strictly increasing on $(0,\infty)$, so $q<p$ implies $\delta_{q}<\delta_{p}=1$. Since $w\not\equiv 0$, both $M(w)$ and $B(w)$ are positive, so (4.8) yields $\lambda<0$.

Finally, assume $w\geq 0$. On every annulus,

$$-\operatorname{div}(|x|^{-2a}\nabla w)-\lambda|x|^{-2a}w=\beta|x|^{-bq}w^{q-1}+\kappa|x|^{-bp}w^{p-1}\geq 0.$$

The operator is uniformly elliptic there, and its zero-order coefficient is positive. If $w(x_{0})=0$ for some $x_{0}\neq 0$, choose a bounded connected domain compactly contained in $\mathbb{R}^{N}\setminus\{0\}$ that contains $x_{0}$ and a point where $w>0$. The strong maximum principle gives a contradiction. Thus $w>0$ on $\mathbb{R}^{N}\setminus\{0\}$. ∎

###### Lemma 4.2.

Let $w_{n}\rightharpoonup w$ in $X$ and set $z_{n}=w_{n}-w$. Then, after passing to a subsequence,

$$A(w_{n})=A(w)+A(z_{n})+o(1),$$

$$M(w_{n})=M(w)+M(z_{n})+o(1),$$

$$B(w_{n})=B(w)+o(1),$$

and

$$C(w_{n})=C(w)+C(z_{n})+o(1).$$

###### Proof.

The first two identities follow from weak convergence in the two Hilbert structures. By Proposition 2.1, $w_{n}\to w$ strongly in the weighted $L^{q}$ space, which yields (4.9). Applying the Brezis–Lieb lemma [4] to $|x|^{-b}w_{n}$ gives (4.10). ∎

The following proposition establishes mass recovery for nontrivial weak limits of bounded constrained Palais–Smale sequences and quantifies the possible energy loss due to critical concentration.

###### Proposition 4.1 (Mass recovery and critical energy defect).

Let $\{w_{n}\}\subset\mathcal{S}$ be a bounded Palais–Smale sequence for $J|_{\mathcal{S}}$ at level $c$, satisfying $P(w_{n})\to 0$. Then, up to a subsequence, there exist $w\in X$ and $\lambda\in\mathbb{R}$ such that $w_{n}\rightharpoonup w\ \text{in }X,\lambda_{n}\to\lambda,$ where $\lambda_{n}$ denotes the associated Lagrange multiplier.

If $w\not\equiv 0$, then $w$ satisfies (4.1), and

$$M(w)=1,\qquad M(w_{n}-w)\to 0,\qquad\lambda=(\delta_{q}-1)\beta B(w)<0.$$

Whether or not $w\equiv 0$, there exists $\Lambda\geq 0$ such that

$$A(w_{n}-w)\to\Lambda,\qquad\kappa C(w_{n}-w)\to\Lambda,\qquad c=J(w)+\frac{d}{N}\Lambda.$$

Furthermore, either $\Lambda=0$, or

$$\Lambda\geq S(a,b)^{\frac{N}{2d}}\kappa^{-\frac{N-2d}{2d}},\qquad J(w)\leq c-T_{\kappa}.$$

In particular, if $\Lambda=0$ and $c\neq 0$, then $w_{n}\to w$ strongly in $X$ and $w\in\mathcal{S}$.

###### Proof.

Since $\{w_{n}\}$ is bounded in $X$, passing to a subsequence if necessary, we may assume that $w_{n}\rightharpoonup w\ \text{in }X.$ By the constrained Palais–Smale condition and the standard Lagrange multiplier principle, there exists a sequence $\{\lambda_{n}\}\subset\mathbb{R}$ such that, for every $\varphi\in X$,

$$\displaystyle\int|x|^{-2a}\nabla w_{n}\cdot\nabla\varphi-\lambda_{n}\int|x|^{-2a}w_{n}\varphi-\beta\int|x|^{-bq}|w_{n}|^{q-2}w_{n}\varphi$$

$$\displaystyle\qquad-\kappa\int|x|^{-bp}|w_{n}|^{p-2}w_{n}\varphi=o(1)\|\varphi\|_{X}.$$

Testing (4.14) with $w_{n}$ and using $M(w_{n})=1$ yields

$$\lambda_{n}=P(w_{n})+(\delta_{q}-1)\beta B(w_{n})+o(1)\longrightarrow(\delta_{q}-1)\beta B(w)=:\lambda,$$

where the convergence follows from $P(w_{n})\to 0$ and Proposition 2.1.

Since $\{|x|^{-b}w_{n}\}$ is bounded in $L^{p}$ and converges almost everywhere to $|x|^{-b}w$, the corresponding critical nonlinearities converge weakly in $X^{*}$. Using this convergence, the strong convergence of the subcritical nonlinearities in $X^{*}$, and $\lambda_{n}\to\lambda$, we pass to the limit in (4.14) and conclude that $w$ satisfies (4.1).

If $w\neq 0$, Lemma 4.1 yields

$$P(w)=0,\qquad\lambda M(w)=(\delta_{q}-1)\beta B(w)<0.$$

Comparing these identities with (4.15), we obtain $\lambda<0$ and $M(w)=1$. The Hilbert space splitting of the mass then gives (4.11). If $w=0$, the identity $P(w)=0$ also holds.

Set $z_{n}=w_{n}-w$. Lemma 4.2, together with $P(w_{n})\to 0$ and $P(w)=0$, gives

$$A(z_{n})-\kappa C(z_{n})=o(1),\qquad J(w_{n})=J(w)+\frac{1}{2}A(z_{n})-\frac{\kappa}{p}C(z_{n})+o(1).$$

Since $\{z_{n}\}$ is bounded in $X$, passing to a subsequence, we may assume that

$$A(z_{n})\to\Lambda\geq 0,\qquad\kappa C(z_{n})\to\Lambda.$$

Since $J(w_{n})\to c$, it follows that

$$c=J(w)+\frac{d}{N}\Lambda,$$

which proves (4.12). By (1.1), $S(a,b)\left(\frac{\Lambda}{\kappa}\right)^{2/p}\leq\Lambda.$ Since $p>2$, it follows that either $\Lambda=0$ or $\Lambda\geq S(a,b)^{\frac{N}{2d}}\kappa^{-\frac{N-2d}{2d}}.$ In the latter case, (4.12) gives

$$J(w)=c-\frac{d}{N}\Lambda\leq c-T_{\kappa},$$

which proves (4.13). Finally, if $\Lambda=0$ and $w=0$, the energy splitting gives $c=0$. Hence, when $\Lambda=0$ and $c\neq 0$, we have $w\neq 0$. The vanishing gradient defect, together with (4.11), then yields strong convergence in $X$. ∎

###### Lemma 4.3 (Mass-dependent coercivity).

Let $2<q<q_{c}$. Set

$$a_{0}=\frac{d}{N},\qquad b_{0}=\left(\frac{1}{q}-\frac{\delta_{q}}{p}\right)K_{q},\qquad s_{0}=\frac{\theta}{2},\qquad C_{0}=a_{0}\frac{1-s_{0}}{s_{0}}\left(\frac{b_{0}s_{0}}{a_{0}}\right)^{\frac{1}{1-s_{0}}}.$$

Every $w\in X$ with $P(w)=0$ satisfies

$$J(w)\geq a_{0}A(w)-b_{0}\beta M(w)^{q(1-\delta_{q})/2}A(w)^{s_{0}}\geq-C_{0}\beta^{2/(2-\theta)}M(w)^{q(1-\delta_{q})/(2-\theta)}.$$

In particular, $J$ is coercive as a function of $A$ on $\{w:P(w)=0,M(w)\leq 1\}$.

###### Proof.

Combining (3.2) with (2.6), we obtain

$$J(w)\geq a_{0}A(w)-b_{0}\beta M(w)^{q(1-\delta_{q})/2}A(w)^{s_{0}}.$$

Since $0<s_{0}<1$, minimizing the right-hand side over $A(w)\geq 0$ yields the second estimate in (4.16). The first estimate also gives coercivity for $M(w)\leq 1$. ∎

## 5 Two solutions in the mass-subcritical case

In this section, we prove the existence of two solutions with opposite energies in the mass-subcritical regime, corresponding to a local minimizer and an upper Pohozaev branch minimizer.

Throughout this section, we assume that

$$2<q<q_{c},\qquad 0<\beta<\beta_{0}.$$

The inequalities (1.1) and (2.6) imply

$$J(w)\geq f_{\beta}(A(w)^{1/2}),\qquad w\in\mathcal{S}.$$

Since $\beta<\beta_{0}\leq\beta_{\rm b}$, the definitions of $R_{*}$ and $\beta_{\rm b}$ yield

$$f_{\beta}(R_{*})\geq\frac{1}{4}R_{*}^{2}>0.$$

Define

$$\mathcal{G}=\{w\in\mathcal{S}:A(w)^{1/2}<R_{*}\},\qquad m^{+}=\inf_{\mathcal{G}}J.$$

###### Proposition 5.1.

Every minimizing sequence for $m^{+}$ has a strongly convergent subsequence in $X$. This level is attained by a nonnegative local minimizer $w^{+}$ of $J|_{\mathcal{S}}$, and

$$J(w^{+})=m^{+}<0,\qquad w^{+}\in\mathcal{P}^{+},\qquad m^{+}=\inf_{\mathcal{P}^{+}}J.$$

Every point of $\mathcal{P}^{+}$ belongs to $\mathcal{G}$.

###### Proof.

By (5.1) and the definition of $\mathcal{G}$, we have $m^{+}\geq\min_{0\leq s\leq R_{*}}f_{\beta}(s)>-\infty.$ For any $w\in\mathcal{S}$, as $t\to-\infty$,

$$J(t\star w)=-\frac{\beta}{q}e^{\theta t}B(w)+o(e^{\theta t})<0,\qquad A(t\star w)^{1/2}\to 0.$$

Hence $m^{+}<0$. By the continuity of $f_{\beta}$ and (5.2), there exists $\varepsilon_{*}>0$ such that

$$J(w)>0\quad\text{whenever}\quad R_{*}-\varepsilon_{*}\leq A(w)^{1/2}\leq R_{*},\qquad w\in\mathcal{S}.$$

Thus, any minimizing sequence $\{w_{n}\}\subset\mathcal{G}$ satisfies $A(w_{n})^{1/2}<R_{*}-\varepsilon_{*}$ for all sufficiently large $n$. Since $\{w_{n}\}$ is bounded in $X$, up to a subsequence, we have $w_{n}\rightharpoonup w\ \text{in }X,A(w)^{1/2}\leq R_{*}-\varepsilon_{*}.$ Set $z_{n}=w_{n}-w$. Then

$$A(z_{n})=A(w_{n})-A(w)+o(1)\leq R_{*}^{2}+o(1).$$

It follows from Lemma 4.2 and (1.1) that

$$\displaystyle J(w_{n})-J(w) \displaystyle=\frac{1}{2}A(z_{n})-\frac{\kappa}{p}C(z_{n})+o(1)$$

$$\displaystyle\geq\left(\frac{1}{2}-\frac{\kappa R_{*}^{p-2}}{pS(a,b)^{p/2}}\right)A(z_{n})+o(1)$$

$$\displaystyle=c_{2}A(z_{n})+o(1),$$

where $c_{2}>0$ by (3.4). Consequently, $J(w)\leq m^{+}<0$, and hence $w\neq 0$.

Write $M(w)=\sigma^{2}\leq 1$. If $\sigma<1$, define

$$\widehat{w}(x)=\sigma^{(N-2-2a)/2}w(\sigma x).$$

The critical scaling properties yield

$$M(\widehat{w})=1,\quad A(\widehat{w})=A(w),\quad C(\widehat{w})=C(w),\quad B(\widehat{w})=\sigma^{-q(1-\delta_{q})}B(w).$$

Since $q(1-\delta_{q})>0$ and $B(w)>0$, we have $\widehat{w}\in\mathcal{G}$ and

$$J(\widehat{w})=J(w)-\frac{\beta}{q}\bigl(\sigma^{-q(1-\delta_{q})}-1\bigr)B(w)<J(w)\leq m^{+},$$

a contradiction. Thus $M(w)=1$ and $J(w)=m^{+}$. Together with $J(w_{n})\to m^{+}$, (5.4) and the mass splitting yield $A(z_{n})\to 0$ and $M(z_{n})\to 0$, respectively. Hence $w_{n}\to w$ strongly in $X$. As an interior minimizer of $J$ on $\mathcal{G}$ relative to $\mathcal{S}$, $w$ is a constrained critical point of $J$ on $\mathcal{S}$. Lemma 4.1 gives $P(w)=0$, and $J(w)=m^{+}<0$ then implies $w\in\mathcal{P}^{+}$ by Lemma 3.1. Since replacing $w$ by $|w|$ preserves $A$, $M$, $B$, and $C$, the minimizer may be chosen nonnegative.

Finally, let $z\in\mathcal{P}^{+}$. Since the lower fiber critical point occurs at $t=0$, we have $J(t\star z)<0$ for all $t\leq 0$. On the other hand, (3.8) gives $J(t_{R}\star z)>0$, where $e^{t_{R}}A(z)^{1/2}=R_{*}.$ Hence $t_{R}>0$, which implies $A(z)^{1/2}<R_{*}$ and thus $\mathcal{P}^{+}\subset\mathcal{G}$. Together with the minimizer obtained above, this yields the last identity in (5.3). ∎

We define the upper-branch energy level by

$$m^{-}:=\inf_{w\in\mathcal{P}^{-}}J(w).$$

###### Lemma 5.1.

The upper-branch energy level satisfies

$$m^{-}\geq\frac{R_{*}^{2}}{4}>0.$$

###### Proof.

For $w\in\mathcal{P}^{-}$, Lemma 3.1 and (3.8) give

$$J(w)=\max_{t}J(t\star w)\geq f_{\beta}(R_{*})\geq R_{*}^{2}/4.$$

Take the infimum over $\mathcal{P}^{-}$. ∎

For $\varepsilon>0$, define the rescaling of the finite-mass extremal $W$ by

$$W_{\varepsilon}(x)=\varepsilon^{-(N-2-2a)/2}W(x/\varepsilon).$$

Then

$$A(W_{\varepsilon})=A(W),\quad C(W_{\varepsilon})=C(W),\quad M(W_{\varepsilon})=\varepsilon^{2}M(W),\quad B(W_{\varepsilon})=\varepsilon^{q(1-\delta_{q})}B(W).$$

Let

$$J_{0}(w)=\frac{1}{2}A(w)-\frac{\kappa}{p}C(w).$$

The function $W$ is an extremal for the sharp CKN inequality (1.1), so

$$\max_{s>0}J_{0}(sW)=T_{\kappa}.$$

###### Lemma 5.2.

Let $w^{+}$ be the minimizer obtained in Proposition 5.1. Then the upper Pohozaev branch level satisfies

$$m^{-}<m^{+}+T_{\kappa}.$$

###### Proof.

Recall that the Lagrange multiplier associated with $w^{+}$ satisfies $\lambda=(\delta_{q}-1)\beta B(w^{+})<0.$ For $\varepsilon>0$ and $s\geq 0$, set

$$h_{\varepsilon,s}=w^{+}+sW_{\varepsilon},\qquad\tau_{\varepsilon,s}=M(h_{\varepsilon,s})^{1/2},$$

and define the normalized path

$$v_{\varepsilon,s}(x)=\tau_{\varepsilon,s}^{(N-2-2a)/2}h_{\varepsilon,s}(\tau_{\varepsilon,s}x).$$

The scaling properties of the critical dilation yield

$$M(v_{\varepsilon,s})=1,\quad A(v_{\varepsilon,s})=A(h_{\varepsilon,s}),\quad C(v_{\varepsilon,s})=C(h_{\varepsilon,s}),\quad B(v_{\varepsilon,s})=\tau_{\varepsilon,s}^{-q(1-\delta_{q})}B(h_{\varepsilon,s}).$$

Set

$$m_{\varepsilon}=\int|x|^{-2a}w^{+}W_{\varepsilon},\qquad Q_{\varepsilon}=\int|x|^{-bq}(w^{+})^{q-1}W_{\varepsilon}.$$

The Hölder inequality and the scaling properties of $W_{\varepsilon}$ give

$$0\leq m_{\varepsilon}\leq\varepsilon M(W)^{1/2},\qquad 0\leq Q_{\varepsilon}\leq\varepsilon^{1-\delta_{q}}B(w^{+})^{(q-1)/q}B(W)^{1/q}.$$

Moreover, expanding $M(h_{\varepsilon,s})$ gives

$$\tau_{\varepsilon,s}^{2}=1+2sm_{\varepsilon}+s^{2}\varepsilon^{2}M(W).$$

For $r\geq 2$ and $x,y\geq 0$,

$$(x+y)^{r}\geq x^{r}+y^{r}+rx^{r-1}y.$$

Testing the equation for $w^{+}$ with $W_{\varepsilon}$ gives

$$\int|x|^{-2a}\nabla w^{+}\cdot\nabla W_{\varepsilon}=\lambda m_{\varepsilon}+\beta Q_{\varepsilon}+\kappa\int|x|^{-bp}(w^{+})^{p-1}W_{\varepsilon}.$$

Applying (5.8) to the $q$- and $p$-power terms and using (5.9), we obtain, uniformly for $s$ in bounded intervals,

$$\displaystyle J(v_{\varepsilon,s})-J(w^{+})-J_{0}(sW) \displaystyle\leq s\lambda m_{\varepsilon}+\frac{\beta}{q}(1-\tau_{\varepsilon,s}^{-q(1-\delta_{q})})B(w^{+})$$

$$\displaystyle\quad+\beta s(1-\tau_{\varepsilon,s}^{-q(1-\delta_{q})})Q_{\varepsilon}-\frac{\beta}{q}\tau_{\varepsilon,s}^{-q(1-\delta_{q})}s^{q}\varepsilon^{q(1-\delta_{q})}B(W).$$

To estimate the first two terms, we use

$$1-x^{-q(1-\delta_{q})/2}\leq\frac{q(1-\delta_{q})}{2}(x-1),\qquad x\geq 1.$$

Since $\tau_{\varepsilon,s}^{2}\geq 1$ and

$$-\lambda=\beta(1-\delta_{q})B(w^{+}),$$

it follows from (5.7) that

$$s\lambda m_{\varepsilon}+\frac{\beta}{q}(1-\tau_{\varepsilon,s}^{-q(1-\delta_{q})})B(w^{+})\leq-\frac{\lambda}{2}s^{2}\varepsilon^{2}M(W).$$

Moreover, the estimates for $m_{\varepsilon}$ and $Q_{\varepsilon}$, together with (5.7), yield

$$0\leq\beta s(1-\tau_{\varepsilon,s}^{-q(1-\delta_{q})})Q_{\varepsilon}\leq C\left(\varepsilon^{2-\delta_{q}}+\varepsilon^{3-\delta_{q}}\right),$$

uniformly for $s$ in bounded intervals. We next establish an estimate that holds uniformly down to $s=0$. Since $2<q<q_{c}<p$, we have

$$0<q(1-\delta_{q})=N-\frac{N-2d}{2}q<2d<2.$$

Moreover,

$$2-\delta_{q}-q(1-\delta_{q})=1-d+(q-2)\left(\frac{N(q-1)}{2q}-d\right)>1-d>0,$$

since $\frac{N(q-1)}{2q}>\frac{N}{4}>d$. Consequently,

$$\zeta_{0}:=\min\left\{2-q(1-\delta_{q}),2-\delta_{q}-q(1-\delta_{q})\right\}>0.$$

For any fixed $L>0$, (5.7) and $m_{\varepsilon}=O(\varepsilon)$ yield

$$1\leq\tau_{\varepsilon,s}^{2}\leq 1+C_{L}\varepsilon,\qquad 0\leq s\leq L,$$

where $C_{L}>0$ is independent of $s$ and $\varepsilon$. Consequently, $\tau_{\varepsilon,s}^{-q(1-\delta_{q})}\geq\frac{1}{2}$ for sufficiently small $\varepsilon$, uniformly in $s\in[0,L]$. Combining (5.10), (5.11), and (5.12), we obtain

$$J(v_{\varepsilon,s})\leq m^{+}+J_{0}(sW)-\frac{\beta}{2q}s^{q}B(W)\varepsilon^{q(1-\delta_{q})}+C_{L}\varepsilon^{q(1-\delta_{q})+\zeta_{0}},\quad 0\leq s\leq L.$$

Since (5.13) is valid only for bounded $s$ and its negative correction degenerates as $s\to 0$, we first choose the path parameters independently of $\varepsilon$ and then treat different ranges of $s$ separately. By (5.6) and the nonnegativity of $w^{+}$ and $W_{\varepsilon}$, we have

$$J(v_{\varepsilon,s})\leq H(s):=A(w^{+})+s^{2}A(W)-\frac{\kappa}{p}s^{p}C(W),\qquad s\geq 0.$$

Let $s_{*}>0$ be the unique maximizer in (5.5). Since $H(s)\to-\infty$ as $s\to\infty$, we may fix $s_{1}>s_{*}$ sufficiently large such that

$$H(s)\leq m^{+}+T_{\kappa}-1,\qquad s\geq 2s_{1}.$$

Choose $s_{0}\in(0,s_{*})$ and set

$$\zeta=\frac{1}{4}\min\left\{1,\,T_{\kappa}-J_{0}(s_{0}W),\,T_{\kappa}-J_{0}(s_{1}W)\right\}>0.$$

By the monotonicity of the pure critical fiber,

$$J_{0}(sW)\leq T_{\kappa}-3\zeta,\qquad s\in[0,s_{0}]\cup[s_{1},2s_{1}].$$

Applying (5.13) with $L=2s_{1}$, we choose $\varepsilon_{0}\in(0,1)$ sufficiently small such that the estimate holds for $0<\varepsilon\leq\varepsilon_{0}$ and

$$C_{2s_{1}}\varepsilon_{0}^{\zeta_{0}}\leq\frac{\beta}{4q}s_{0}^{q}B(W),\qquad C_{2s_{1}}\varepsilon_{0}^{q(1-\delta_{q})+\zeta_{0}}\leq\zeta.$$

For $s\in[s_{0},s_{1}]$,

$$J(v_{\varepsilon,s})\leq m^{+}+T_{\kappa}-\frac{\beta}{4q}s_{0}^{q}B(W)\varepsilon^{q(1-\delta_{q})}.$$

On $[0,s_{0}]\cup[s_{1},2s_{1}]$, (5.13) and (5.14) give

$$J(v_{\varepsilon,s})\leq m^{+}+T_{\kappa}-2\zeta.$$

For $s\geq 2s_{1}$, the bound involving $H$ yields

$$J(v_{\varepsilon,s})\leq m^{+}+T_{\kappa}-1.$$

Therefore, for every $0<\varepsilon\leq\varepsilon_{0}$,

$$\sup_{s\geq 0}J(v_{\varepsilon,s})<m^{+}+T_{\kappa}.$$

It remains to show that the path intersects $\mathcal{P}^{-}$. Let $t_{2}(v_{\varepsilon,s})$ be the upper fiber parameter given by Lemma 3.1. Since $v_{\varepsilon,0}=w^{+}\in\mathcal{P}^{+}$, we have $t_{2}(v_{\varepsilon,0})>0.$ The Pohozaev identity at the upper fiber critical point gives

$$e^{(p-2)t_{2}(v_{\varepsilon,s})}\leq\frac{A(v_{\varepsilon,s})}{\kappa C(v_{\varepsilon,s})}.$$

Moreover,

$$A(v_{\varepsilon,s})\leq 2A(w^{+})+2s^{2}A(W),\qquad C(v_{\varepsilon,s})\geq s^{p}C(W).$$

Consequently, for $s\geq 1$,

$$e^{(p-2)t_{2}(v_{\varepsilon,s})}\leq Cs^{2-p},$$

where $C>0$ is independent of $\varepsilon$ and $s$. Thus

$$t_{2}(v_{\varepsilon,s})\leq\frac{\log C}{p-2}-\log s.$$

In particular, there exists $L_{1}>0$, independent of $\varepsilon$, such that $t_{2}(v_{\varepsilon,L_{1}})<0.$ By continuity, there exists $s_{\varepsilon}\in(0,L_{1})$ such that

$$t_{2}(v_{\varepsilon,s_{\varepsilon}})=0,\qquad v_{\varepsilon,s_{\varepsilon}}\in\mathcal{P}^{-}.$$

Combining this with (5.15), we conclude that

$$m^{-}\leq J(v_{\varepsilon,s_{\varepsilon}})\leq\sup_{s\geq 0}J(v_{\varepsilon,s})<m^{+}+T_{\kappa}.$$

∎

###### Proposition 5.2.

The level $m^{-}$ is attained by a nonnegative constrained critical point $w^{-}\in\mathcal{P}^{-}$ of $J|_{\mathcal{S}}$.

###### Proof.

Let $\{w_{n}\}\subset\mathcal{P}^{-}$ be a minimizing sequence for $m^{-}$. By (4.16), the sequence $\{w_{n}\}$ is bounded in $X$. Proposition 3.1 then yields a bounded Palais–Smale sequence, still denoted by $\{w_{n}\}$, satisfying (3.13) with $c=m^{-}$.

If critical loss occurs, Proposition 4.1 and Lemma 5.2 give

$$J(w)\leq m^{-}-T_{\kappa}<m^{+}<0.$$

Thus $w\neq 0$. By (4.11), we have $M(w)=1$, while Lemma 4.1 gives $P(w)=0$. Since $J(w)<0$, the fiber geometry in Lemma 3.1 implies that $w\in\mathcal{P}^{+}$. Therefore, Proposition 5.1 yields

$$m^{+}\leq J(w)<m^{+},$$

which is impossible. Since $m^{-}>0$, the compactness alternative yields, up to a subsequence, $w_{n}\to w^{-}$ strongly in $X$ for a nontrivial limit $w^{-}$. Moreover, $P(w^{-})=0,$ and (3.9) implies that $w^{-}\in\mathcal{P}^{-}$. Consequently,

$$J(w^{-})=m^{-}.$$

Finally, replacing $w^{-}$ by $|w^{-}|$ preserves the four scalar quantities appearing in $J$ and $P$. Hence $|w^{-}|$ is also a minimizer on $\mathcal{P}^{-}$. By Lemma 3.4, it is a constrained critical point as well. ∎

###### Proof of Theorem 1.1 (i).

Propositions 5.1 and 5.2 yield scalar solutions $w^{+}$ and $w^{-}$ with negative and positive energies, respectively. Lemma 4.1 gives their positivity away from the origin and the multiplier formula (1.11). Proposition 2.2 lifts these scalar solutions to synchronized normalized solutions.

The map $w\mapsto(\rho_{1}w,\rho_{2}w)$ is a homeomorphism from $\mathcal{S}$ onto $\mathcal{S}_{\rm syn}$. By (2.14), it transfers the local minimizer on $\mathcal{S}$ and the minimizer on $\mathcal{P}^{-}$ to the corresponding minimizers on $\mathcal{S}_{\rm syn}$ and $\mathcal{P}^{-}_{\rm syn}$, and yields (1.8). ∎

## 6 The mass-critical and mass-supercritical cases

In this section, we consider the case

$$q_{c}\leq q<p.$$

By Lemma 3.2, each fiber map admits a unique critical point, which is the global maximum. Hence the variational analysis is performed on the whole Pohozaev set $\mathcal{P}$.

In the mass-critical case, assume that (1.9) holds. Define

$$m=\inf_{\mathcal{P}}J.$$

###### Lemma 6.1.

The variational level satisfies $m>0$.

###### Proof.

Suppose first that $q>q_{c}$. Then $\theta>2$. For any $w\in\mathcal{P}$, the Pohozaev identity, Lemma 2.2 and (1.1) imply

$$1\leq\delta_{q}\beta K_{q}A(w)^{(\theta-2)/2}+\kappa S(a,b)^{-p/2}A(w)^{(p-2)/2}.$$

Since the right-hand side tends to zero as $A(w)\to 0^{+}$, there exists a constant $A_{0}>0$, independent of $w\in\mathcal{P}$, such that $A(w)\geq A_{0}$. On $\mathcal{P}$, using the Pohozaev identity

$$A(w)=\delta_{q}\beta B(w)+\kappa C(w),$$

we obtain

$$J(w)=\frac{\theta-2}{2q}\beta B(w)+\frac{d}{N}\kappa C(w)\geq c_{0}A(w)\geq c_{0}A_{0}>0,\quad w\in\mathcal{P},$$

where $c_{0}=\min\left\{\frac{\theta-2}{2q\delta_{q}},\frac{d}{N}\right\}>0.$ Consequently, $m=\inf_{\mathcal{P}}J>0.$

If $q=q_{c}$, then $\theta=2$. The condition (1.9) gives

$$c_{\beta}A(w)\leq\kappa C(w)\leq\kappa S(a,b)^{-p/2}A(w)^{p/2}.$$

Therefore,

$$A(w)\geq\left(\frac{c_{\beta}S(a,b)^{p/2}}{\kappa}\right)^{\frac{2}{p-2}}>0,\qquad w\in\mathcal{P}.$$

Moreover, on $\mathcal{P}$,

$$J(w)=\frac{d}{N}\kappa C(w)\geq\frac{d}{N}c_{\beta}A(w)>0.$$

Consequently,

$$m=\inf_{\mathcal{P}}J\geq\frac{d}{N}c_{\beta}\left(\frac{c_{\beta}S(a,b)^{p/2}}{\kappa}\right)^{\frac{2}{p-2}}>0.$$

∎

###### Lemma 6.2.

We have

$$0<m<T_{\kappa}.$$

###### Proof.

The lower bound follows from Lemma 6.1. For the upper bound, let $W$ be the extremal from Lemma 2.3 and set

$$Z=\frac{W}{M(W)^{1/2}}\in\mathcal{S}.$$

For the pure critical functional, equality in the sharp CKN inequality (1.1) gives

$$\max_{t\in\mathbb{R}}\left(\frac{1}{2}e^{2t}A(Z)-\frac{\kappa}{p}e^{pt}C(Z)\right)=\frac{d}{N}\left(\frac{A(Z)}{(\kappa C(Z))^{2/p}}\right)^{\frac{N}{2d}}=T_{\kappa}.$$

Since

$$J(t\star Z)<\frac{1}{2}e^{2t}A(Z)-\frac{\kappa}{p}e^{pt}C(Z),\qquad t\in\mathbb{R},$$

we have

$$\max_{t\in\mathbb{R}}J(t\star Z)<T_{\kappa}.$$

Let $t_{Z}$ be the unique maximizer of the fiber map $t\mapsto J(t\star Z)$, whose existence follows from Lemma 3.2. Since $P(t_{Z}\star Z)=0$, we have $t_{Z}\star Z\in\mathcal{P}$. Therefore,

$$m\leq J(t_{Z}\star Z)=\max_{t\in\mathbb{R}}J(t\star Z)<T_{\kappa}.$$

∎

###### Proposition 6.1.

The level $m$ is attained by a nonnegative function $w\in\mathcal{P}$, which is a constrained critical point of $J|_{\mathcal{S}}$. Moreover,

$$J(w)=m\in(0,T_{\kappa}).$$

The level admits the minimax characterization

$$m=\inf_{z\in\mathcal{S}}\max_{t\in\mathbb{R}}J(t\star z).$$

###### Proof.

We first establish (6.2). For every $w\in\mathcal{S}$, (2.2) and (3.1) give $t\star w\in\mathcal{S}$ and $\Phi_{w}^{\prime}(t)=P(t\star w)$ for all $t\in\mathbb{R}$. By Lemma 3.2, $t_{*}(w)$ is the unique critical point of $\Phi_{w}$ and its strict global maximizer. Thus $t_{*}(w)\star w\in\mathcal{P}$ and

$$m\leq J(t_{*}(w)\star w)=\max_{t\in\mathbb{R}}J(t\star w).$$

Taking the infimum over $w\in\mathcal{S}$, we obtain

$$m\leq\inf_{w\in\mathcal{S}}\max_{t\in\mathbb{R}}J(t\star w).$$

Conversely, for $z\in\mathcal{P}$, $\Phi_{z}^{\prime}(0)=P(z)=0$, so the uniqueness of the critical point gives $t_{*}(z)=0$. Since $\mathcal{P}\subset\mathcal{S}$,

$$\inf_{w\in\mathcal{S}}\max_{t\in\mathbb{R}}J(t\star w)\leq\inf_{z\in\mathcal{P}}\max_{t\in\mathbb{R}}J(t\star z)=\inf_{z\in\mathcal{P}}J(z)=m.$$

Combining the two inequalities proves (6.2).

To prove attainment of $m$, let $\{z_{n}\}\subset\mathcal{P}$ be a minimizing sequence, so that $J(z_{n})\to m$. If $q>q_{c}$, then $\delta_{q}/2-1/q>0$, so (3.3) and the boundedness of $\{J(z_{n})\}$ imply that both $\{B(z_{n})\}$ and $\{C(z_{n})\}$ are bounded. Since $P(z_{n})=0$, we have

$$A(z_{n})=\delta_{q}\beta B(z_{n})+\kappa C(z_{n}),$$

which implies that $\{A(z_{n})\}$ is bounded.

If $q=q_{c}$, then $q\delta_{q}=2$ and $c_{\beta}=1-\delta_{q}\beta K_{q}>0$ by (1.9). Using (2.6) and (3.3), together with $M(z_{n})=1$ and $P(z_{n})=0$, we obtain

$$c_{\beta}A(z_{n})\leq A(z_{n})-\delta_{q}\beta B(z_{n})=\kappa C(z_{n})=\frac{N}{d}J(z_{n}).$$

Thus, in both cases, $\{z_{n}\}$ is bounded in $X$, since $\|z_{n}\|_{X}^{2}=A(z_{n})+1$.

Proposition 3.1 yields a bounded Palais–Smale sequence $\{w_{n}\}\subset\mathcal{P}$ satisfying (3.13) with $c=m$. Passing to a subsequence, we may assume that $w_{n}\rightharpoonup w$ in $X$. If critical loss occurs, Proposition 4.1 and Lemma 6.2 give

$$J(w)\leq m-T_{\kappa}<0.$$

Thus $w\not\equiv 0$. By (4.11), we have $M(w)=1$, while Lemma 4.1 gives $P(w)=0$. Hence $w\in\mathcal{P}$, and the definition of $m$ yields

$$0<m\leq J(w)<0,$$

which is impossible. Since $m>0$, Proposition 4.1 then implies that, up to a subsequence, $w_{n}\to w\ \text{in }X.$ By continuity, $w\in\mathcal{P}$ and $J(w)=m.$ Replacing $w$ by $|w|$ gives a nonnegative minimizer. By Lemma 3.4, it is a constrained critical point of $J$ on $\mathcal{S}$. ∎

###### Proof of Theorem 1.1 (ii).

Proposition 6.1 yields a scalar Pohozaev ground state with energy in $(0,T_{\kappa})$. Lemma 4.1 gives its positivity away from the origin and the multiplier formula (1.11). Proposition 2.2 lifts this scalar solution to a synchronized normalized solution.

The map $w\mapsto(\rho_{1}w,\rho_{2}w)$ is a homeomorphism from $\mathcal{S}$ onto $\mathcal{S}_{\rm syn}$. By (2.14), it transfers the minimizer of $J$ on $\mathcal{P}$ to a minimizer of $E$ on $\mathcal{P}_{\rm syn}$, hence to a synchronized Pohozaev ground state. Finally, (2.14), together with $J(w)=m\in(0,T_{\kappa})$, yields (1.10). ∎

## 7 Synchronized solutions and the full vector level

###### Proof of Theorem 1.2.

Throughout this proof, $q=q_{c}$, both prescribed masses are one, and $c_{\beta}=1-\delta_{q}\beta K_{q}>0$. For $w\in\mathcal{S}$, set $L(w)=A(w)-\delta_{q}\beta B(w)$. Since $\delta_{q}=2/q$, we have $L(w)\geq c_{\beta}A(w)>0$ and

$$J_{\chi}(t\star w)=\frac{1}{2}e^{2t}L(w)-\frac{\chi}{p}e^{pt}C(w).$$

The unique maximum of this fiber is given by

$$\max_{t}J_{\chi}(t\star w)=\frac{d}{N}\frac{L(w)^{p/(p-2)}}{(\chi C(w))^{2/(p-2)}}.$$

Taking the infimum over $\mathcal{S}$ proves $m_{\chi}=\chi^{-2/(p-2)}m_{1}$ by (6.2). The positivity and attainment of these levels follow from Proposition 6.1. The energy factorization for synchronized pairs gives $m_{\rm syn}=2m_{\kappa}$.

For $(u,v)\in\mathcal{S}_{\rm vec}$, define

$$L_{2}=L(u)+L(v),\qquad K_{2}=\mu(C(u)+C(v))+p\nu D(u,v).$$

Since $L_{2},K_{2}>0$, the fiber map has a unique global maximum, given by

$$\max_{t}E(t\star u,t\star v)=\frac{d}{N}\frac{L_{2}^{p/(p-2)}}{K_{2}^{2/(p-2)}}.$$

Each fiber intersects $\mathcal{P}_{\rm vec}$ at its maximizing point. To establish a positive lower bound, set $A_{2}=A(u)+A(v)$. The Hölder inequality gives

$$D(u,v)\leq C(u)^{1/2}C(v)^{1/2}\leq\frac{1}{2}(C(u)+C(v)),$$

and hence

$$K_{2}\leq\kappa(C(u)+C(v))\leq\kappa S(a,b)^{-p/2}A_{2}^{p/2}.$$

On $\mathcal{P}_{\rm vec}$, $K_{2}=L_{2}\geq c_{\beta}A_{2}$. It follows that

$$A_{2}\geq\left(\frac{c_{\beta}S(a,b)^{p/2}}{\kappa}\right)^{2/(p-2)},\qquad E(u,v)=\frac{d}{N}K_{2}\geq\frac{d}{N}c_{\beta}A_{2}>0.$$

Since this lower bound is uniform, $m_{\rm vec}>0$.

Let $U\in\mathcal{P}_{\mu}$ be a positive minimizer with $J_{\mu}(U)=m_{\mu}$, so that $L(U)=\mu C(U)$. Choose a nonnegative function $Z\in C_{c}^{\infty}(\mathbb{R}^{N})\cap\mathcal{S}$ with $\operatorname{supp}Z\subset\{x\in\mathbb{R}^{N}:1<|x|<2\}$, and define $Z_{s}=s\star Z$ for $s<0$. Since $q=q_{c}$, the scaling identities yield

$$M(Z_{s})=1,\quad A(Z_{s})=e^{2s}A(Z),\quad B(Z_{s})=e^{2s}B(Z),\quad C(Z_{s})=e^{ps}C(Z).$$

Moreover,

$$\operatorname{supp}Z_{s}\subset\{x\in\mathbb{R}^{N}:e^{-s}<|x|<2e^{-s}\}.$$

Hence, by the Cauchy–Schwarz inequality and $M(Z_{s})=1$,

$$0\leq m_{s}:=\int_{\mathbb{R}^{N}}|x|^{-2a}UZ_{s}\,dx\leq\left(\int_{|x|>e^{-s}}|x|^{-2a}U^{2}\,dx\right)^{1/2}\longrightarrow 0\qquad\text{as }s\to-\infty,$$

where the convergence follows from $U\in L^{2}(\mathbb{R}^{N};|x|^{-2a})$.

For $0<\varepsilon\leq 1/2$, define

$$h_{\varepsilon,s}=\varepsilon U+(1-\varepsilon^{2})^{1/2}Z_{s},\qquad\sigma_{\varepsilon,s}=M(h_{\varepsilon,s})^{1/2},\qquad v_{\varepsilon,s}=\frac{h_{\varepsilon,s}}{\sigma_{\varepsilon,s}}.$$

Both components of $(U,v_{\varepsilon,s})$ have unit mass. Moreover,

$$\sigma_{\varepsilon,s}^{2}=1+2\varepsilon(1-\varepsilon^{2})^{1/2}m_{s},\qquad 1\leq\sigma_{\varepsilon,s},\qquad|\sigma_{\varepsilon,s}-1|\leq Cm_{s}.$$

In the estimates below, $C$ may depend on the fixed quantities $U,Z,\beta,\mu,\nu,p,q$, but is independent of $0<\varepsilon\leq 1/2$ and $s<0$. Combining the identity

$$v_{\varepsilon,s}-\varepsilon U=(\sigma_{\varepsilon,s}^{-1}-1)\varepsilon U+\sigma_{\varepsilon,s}^{-1}(1-\varepsilon^{2})^{1/2}Z_{s}$$

with the scaling formulas yields

$$\displaystyle\||x|^{-a}\nabla(v_{\varepsilon,s}-\varepsilon U)\|_{2} \displaystyle\leq C(m_{s}+e^{s}),$$

$$\displaystyle\||x|^{-b}(v_{\varepsilon,s}-\varepsilon U)\|_{q} \displaystyle\leq C(m_{s}+e^{2s/q}),$$

$$\displaystyle\||x|^{-b}(v_{\varepsilon,s}-\varepsilon U)\|_{p} \displaystyle\leq C(m_{s}+e^{s}).$$

The preceding estimates yield convergence in the weighted gradient and nonlinear norms as $s\to-\infty$. Convergence in the weighted $L^{2}$-norm is precluded by $M(v_{\varepsilon,s})=1$ and $M(\varepsilon U)=\varepsilon^{2}$.

Set $f=|x|^{-b}U$ and $g=|x|^{-b}v_{\varepsilon,s}$. Then $f,g\geq 0$, and $\|g\|_{p}$ is bounded uniformly for $0<\varepsilon\leq 1/2$ and $s<0$. Using the elementary inequality

$$|\xi^{r}-\eta^{r}|\leq r(\xi+\eta)^{r-1}|\xi-\eta|,\qquad\xi,\eta\geq 0,\quad r>1,$$

with $r=p/2$, followed by the Hölder inequality with exponents $2$, $2p/(p-2)$, and $p$, we obtain

$$\displaystyle\left|D(U,v_{\varepsilon,s})-\varepsilon^{p/2}C(U)\right| \displaystyle=\left|\int_{\mathbb{R}^{N}}f^{p/2}\bigl(g^{p/2}-(\varepsilon f)^{p/2}\bigr)\,dx\right|$$

$$\displaystyle\leq\frac{p}{2}\int_{\mathbb{R}^{N}}f^{p/2}(g+\varepsilon f)^{p/2-1}|g-\varepsilon f|\,dx$$

$$\displaystyle\leq\frac{p}{2}\|f\|_{p}^{p/2}\bigl(\|g\|_{p}+\varepsilon\|f\|_{p}\bigr)^{p/2-1}\|g-\varepsilon f\|_{p}$$

$$\displaystyle\leq C\bigl\||x|^{-b}(v_{\varepsilon,s}-\varepsilon U)\bigr\|_{p}$$

$$\displaystyle\leq C(m_{s}+e^{s}).$$

Set

$$\displaystyle L_{\varepsilon} \displaystyle=L(U)+\varepsilon^{2}A(U)-\delta_{q}\beta\varepsilon^{q}B(U),$$

$$\displaystyle K_{\varepsilon} \displaystyle=\mu C(U)(1+\varepsilon^{p})+p\nu\varepsilon^{p/2}C(U),$$

$$\displaystyle\mathcal{E}_{s} \displaystyle=\left(\int_{|x|>e^{-s}}|x|^{-2a}U^{2}\right)^{1/2}+e^{s}+e^{2s/q}\longrightarrow 0.$$

The preceding norm estimates, together with the same power inequality, give

$$|L_{2}(U,v_{\varepsilon,s})-L_{\varepsilon}|+|K_{2}(U,v_{\varepsilon,s})-K_{\varepsilon}|\leq C\mathcal{E}_{s}.$$

All four coefficients are uniformly bounded above and bounded away from zero, with $L_{2},L_{\varepsilon}\geq L(U)$ and $K_{2},K_{\varepsilon}\geq\mu C(U)$. For $L_{\varepsilon}$, the lower bound follows from $q>2$, $\varepsilon\leq 1$, and $L(U)>0$. Consequently, the logarithmic and power functions appearing in the fiber formulas have bounded derivatives on the relevant coefficient ranges. Define

$$t_{\varepsilon,s}=\frac{1}{p-2}\operatorname{log}\frac{L_{2}(U,v_{\varepsilon,s})}{K_{2}(U,v_{\varepsilon,s})},\quad t_{\varepsilon}=\frac{1}{p-2}\operatorname{log}\frac{L_{\varepsilon}}{K_{\varepsilon}},\quad\mathcal{F}_{\varepsilon}=\frac{d}{N}\frac{L_{\varepsilon}^{p/(p-2)}}{K_{\varepsilon}^{2/(p-2)}}.$$

Thus, the mean value theorem, together with (7.2) and (7.3), yields

$$|t_{\varepsilon,s}-t_{\varepsilon}|+\left|\max_{t\in\mathbb{R}}E(t\star U,t\star v_{\varepsilon,s})-\mathcal{F}_{\varepsilon}\right|\leq C\mathcal{E}_{s}.$$

Since $0<d<1,N\geq 5$, we have $2<p=\frac{2N}{N-2d}<\frac{2N}{N-2}\leq\frac{10}{3}<4.$ The identity $L(U)=\mu C(U)$ and (7.1) give

$$\frac{\mathcal{F}_{\varepsilon}}{m_{\mu}}=\left(1+\frac{A(U)}{L(U)}\varepsilon^{2}-\frac{\delta_{q}\beta B(U)}{L(U)}\varepsilon^{q}\right)^{\frac{p}{p-2}}\left(1+\frac{p\nu}{\mu}\varepsilon^{p/2}+\varepsilon^{p}\right)^{-\frac{2}{p-2}}.$$

Since $q>2$, the first factor equals $1+O(\varepsilon^{2})$ as $\varepsilon\to 0^{+}$. Taylor’s formula applied to the second factor gives

$$\left(1+\frac{p\nu}{\mu}\varepsilon^{p/2}+\varepsilon^{p}\right)^{-\frac{2}{p-2}}=1-\frac{2p\nu}{(p-2)\mu}\varepsilon^{p/2}+O(\varepsilon^{p}).$$

Combining these expansions and using $p>2$, we find constants $C>0$ and $\varepsilon_{0}\in(0,1/2]$ such that

$$\left|\mathcal{F}_{\varepsilon}-m_{\mu}+c_{3}\varepsilon^{p/2}\right|\leq C\varepsilon^{2},\qquad c_{3}=\frac{2p\nu}{(p-2)\mu}m_{\mu}>0,$$

for every $0<\varepsilon\leq\varepsilon_{0}$.

Since $p<4$, we may fix $\varepsilon\in(0,\varepsilon_{0}]$ sufficiently small that $C\varepsilon^{2-p/2}\leq\frac{c_{3}}{4}.$ With this $\varepsilon$ fixed, the convergence $\mathcal{E}_{s}\to 0$ as $s\to-\infty$ allows us to choose $s<0$ sufficiently negative that the error term in (7.4) satisfies $C\mathcal{E}_{s}\leq\frac{c_{3}}{4}\varepsilon^{p/2}.$ By construction, $(t_{\varepsilon,s}\star U,\,t_{\varepsilon,s}\star v_{\varepsilon,s})\in\mathcal{P}_{\mathrm{vec}}.$ Combining (7.4) with (7.5), we obtain

$$m_{\mathrm{vec}}\leq\max_{t\in\mathbb{R}}E(t\star U,t\star v_{\varepsilon,s})\leq\mathcal{F}_{\varepsilon}+C\mathcal{E}_{s}\leq m_{\mu}-\frac{c_{3}}{2}\varepsilon^{p/2}<m_{\mu}.$$

This establishes the strict comparison $m_{\rm vec}<m_{\mu}$ in (1.12) for every $\nu>0$. Finally, (1.13) is equivalent to $\kappa\leq 2^{(p-2)/2}\mu.$ The scaling relation $m_{\chi}=\chi^{-2/(p-2)}m_{1}$ gives

$$m_{\rm vec}<m_{\mu}=\mu^{-2/(p-2)}m_{1}\leq 2\kappa^{-2/(p-2)}m_{1}=m_{\rm syn}.$$

∎

Acknowledgements

This work has been supported by the National Natural Science Foundation of China under Grant No. 12371121 and the Fundamental Research Funds for the Central Universities under Grant No. SWU-KF26002.

Data availability statement

No datasets were generated or analysed during the present study.

Conflict of interest

The authors declare that they have no conflicts of interest.
