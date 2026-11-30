---
url: https://arxiv.org/abs/2611.26544v1
published: 2026-11-19T18:18:47+00:00
source: arxiv
domain: math
license: CC0-1.0
---

# Pathwise uniqueness for the stochastic heat equation with a $3/4$-Hölder diffusion coefficient

For every $\gamma\in[3/4,1]$, we prove pathwise uniqueness and strong existence for the stochastic heat equation on $\mathbb{R}$ with space-time white noise, Lipschitz drift, and a diffusion coefficient locally $\gamma$-Hölder under suitable growth bounds. The result settles the critical case $\gamma=3/4$ left open by Mueller, Mytnik and Perkins. The proof is based on a newly developed short-time linear comparison method. On each short interval, we compare the difference of two solutions with an auxiliary linear process. An expected weighted $L^{1}$ bound independent of the noise multiplier, together with a vanishing sum of approximation errors, yields pathwise uniqueness. The method may also apply to other SPDEs admitting analogous linear comparison and stochastic convolution estimates.

## 1 Introduction and main results

We consider the stochastic heat equation

$$\partial_{t}u_{t}(x)=\tfrac{1}{2}\partial_{xx}u_{t}(x)+b(t,x,u_{t}(x))+\sigma(t,x,u_{t}(x))\dot{W}(t,x),\qquad t>0,\ x\in\mathbb{R},$$

where $\dot{W}$ is space-time Gaussian white noise and $b,\sigma:\mathbb{R}_{+}\times\mathbb{R}^{2}\to\mathbb{R}$ are Borel functions. The initial function $u_{0}$ is deterministic and belongs to

$$C_{\rm tem}\coloneqq\bigl\{f\in C(\mathbb{R}):|f|_{\mu}<\infty\text{ for every }\mu>0\bigr\},\qquad|f|_{\mu}\coloneqq\sup_{x\in\mathbb{R}}\mathrm{e}^{-\mu|x|}|f(x)|.$$

We equip $C_{\rm tem}$ with the topology induced by these seminorms.

For Lipschitz coefficients of linear growth, existence and pathwise uniqueness follow by Picard iteration; see Walsh [11, Chapter 3] on a bounded interval and Shiga [10, Theorem 2.2] on $\mathbb{R}$.

Branching particle models give a reason to weaken the Lipschitz condition on $\sigma$. Konno and Shiga [5, Theorem 1.4] derived the equation for the nonnegative density $u_{t}$ of a one-dimensional super-Brownian motion $X_{t}(\mathop{}\!\mathrm{d}x)=u_{t}(x)\,\mathop{}\!\mathrm{d}x$. With the usual normalization, $u$ satisfies (1.1) with $b=0$ and $\sigma(z)=\sqrt{z}$ for $z\geq 0$. Exponential duality gives uniqueness in law among nonnegative solutions, but pathwise uniqueness remains open (see [7, Example 1]). See also Xiong [12] for a related SPDE formulation and Chen [1] for super-Brownian motion with immigration.

If particles branch at a rate $r(z)$ determined by the local density $z\geq 0$, the noise coefficient becomes $\sqrt{z\,r(z)}$ (see [8, Section 1]). For instance, the choice $r(z)=\sqrt{z}$ gives $\sigma(z)=z^{3/4}$. Particles can also interact by annihilating on contact. In the model of Mueller, Mytnik and Perkins [7, Example 4], each collision between particles of opposite sign removes equal positive and negative mass. If $u^{+}$ and $u^{-}$ are the two densities in a scaling limit, their difference $u=u^{+}-u^{-}$ can take either sign and satisfies (1.1) with $b=0$ and $\sigma(z)=\sqrt{|z|}$ for $z\in\mathbb{R}$. These models lead us to study Hölder continuous diffusion coefficients. It is natural to ask the following question.

*How far can the regularity of $\sigma$ be weakened while retaining pathwise uniqueness among real-valued solutions?*

For Hölder diffusion coefficients, this problem remained open only at the critical exponent $\gamma=3/4$. Mytnik and Perkins [8, Theorem 1.2] proved pathwise uniqueness for (1.1) when $\sigma$ is locally Hölder continuous of order $\gamma>3/4$, under their growth hypotheses. For every $0<\gamma<3/4$, Mueller, Mytnik and Perkins [7, Theorem 1.1] proved nonuniqueness in law and pathwise nonuniqueness by constructing a nontrivial real-valued solution with $b=0$, $\sigma(z)=|z|^{\gamma}$ and zero initial data.

Our main aim is to settle the critical case $\gamma=3/4$. We give a concise proof for all $\gamma\in[3/4,1]$ using the short-time linear comparison method introduced in Subsection 1.1.

###### Condition (H).

For some $\gamma\in[3/4,1]$ and every $T<\infty$, there exist constants $C,L,K,a,m\geq 0$ such that the following hold for $0\leq t\leq T$ and $x,z,w\in\mathbb{R}$.

- (i) The coefficients have linear growth:

  $$|b(t,x,z)|+|\sigma(t,x,z)|\leq C(1+|z|).$$

- (ii) The drift is Lipschitz:

  $$|b(t,x,z)-b(t,x,w)|\leq L|z-w|.$$

- (iii) For $|z-w|\leq 1$, the diffusion coefficient satisfies

  $$|\sigma(t,x,z)-\sigma(t,x,w)|\leq K\mathrm{e}^{a|x|}(1+|z|+|w|)^{m}|z-w|^{\gamma}.$$

All filtered probability spaces $(\Omega,\mathcal{F},(\mathcal{F}_{t})_{t\geq 0},\mathbb{P})$ considered below satisfy the usual conditions. For a space-time Gaussian white noise $W$ with intensity $\mathop{}\!\mathrm{d}t\,\mathop{}\!\mathrm{d}x$ on such a space, we require that the noise up to time $t$ is $\mathcal{F}_{t}$-measurable and its future increments are independent of $\mathcal{F}_{t}$. The natural filtration of $W$ is understood to be completed and right-continuous.

On a measure space $(E,\nu)$ we identify measurable functions $f:E\to\mathbb{R}$ that agree $\nu$-almost everywhere. For $1\leq p<\infty$, set

$$L^{p}(E,\nu)\coloneqq\bigl\{f:\|f\|_{L^{p}(E,\nu)}<\infty\bigr\},\qquad\|f\|_{L^{p}(E,\nu)}\coloneqq\left(\int_{E}|f|^{p}\mathop{}\!\mathrm{d}\nu\right)^{1/p}.$$

For $p=\infty$ the norm is the $\nu$-essential supremum of $|f|$. For $\lambda>0$, set $\rho(x)\coloneqq\mathrm{e}^{-\lambda\sqrt{1+x^{2}}}$. On $\mathbb{R}$ we write $\|f\|_{p}\coloneqq\|f\|_{L^{p}(\mathbb{R},\mathop{}\!\mathrm{d}x)}$ and $\|f\|_{p,\rho}\coloneqq\|f\|_{L^{p}(\mathbb{R},\rho(x)\mathop{}\!\mathrm{d}x)}$. For $fg\in L^{1}(\mathbb{R},\mathop{}\!\mathrm{d}x)$ we write $\langle f,g\rangle\coloneqq\int_{\mathbb{R}}f(x)g(x)\mathop{}\!\mathrm{d}x$.

###### Definition 1.1 (Weak and strong solutions).

Let $u_{0}\in C_{\rm tem}$ be deterministic, and let $u=(u_{t}(x))_{t\geq 0,\,x\in\mathbb{R}}$ be a real-valued predictable random field on some filtered probability space.

- (i) We call $u$ a *weak solution* of (1.1) with initial function $u_{0}$ if $(t\mapsto u_{t})\in C(\mathbb{R}_{+};C_{\rm tem})$ almost surely and there exists a space-time Gaussian white noise $W$ on the same probability space such that, for each $\phi\in C_{c}^{\infty}(\mathbb{R})$, all integrals below are well defined and the following identity holds almost surely for all $t\geq 0$:

  $$\displaystyle\langle u_{t},\phi\rangle={} \displaystyle\langle u_{0},\phi\rangle+\int_{0}^{t}\!\bigl[\tfrac{1}{2}\langle u_{s},\phi^{\prime\prime}\rangle+\langle b(s,\cdot,u_{s}),\phi\rangle\bigr]\mathop{}\!\mathrm{d}s$$

  $$\displaystyle+\int_{0}^{t}\!\int_{\mathbb{R}}\phi(x)\sigma(s,x,u_{s}(x))W(\mathop{}\!\mathrm{d}s,\mathop{}\!\mathrm{d}x).$$

- (ii) A weak solution $u$ driven by $W$ is called a *strong solution* if $u$ is adapted to the natural filtration of $W$.

Unless otherwise specified, a *solution* of (1.1) means a weak solution. We say that *pathwise uniqueness* holds if any two solutions on the same filtered probability space, driven by the same white noise and with the same initial function, are indistinguishable.

###### Theorem 1.2.

Suppose that (H) holds. Then, for every deterministic $u_{0}\in C_{\rm tem}$, equation (1.1) has a pathwise unique strong solution with initial function $u_{0}$.

The joint law of $(u,W)$ is therefore uniquely determined by $u_{0}$. In particular, consider

$$\partial_{t}u=\tfrac{1}{2}\partial_{xx}u+|u|^{3/4}\dot{W}$$

with zero initial function. Since $\big||z|^{3/4}-|w|^{3/4}\big|\leq\big||z|-|w|\big|^{3/4}\leq|z-w|^{3/4}$ and $u\equiv 0$ is a solution, Theorem 1.2 gives $u\equiv 0$ almost surely for every real-valued solution.

It is worth noting that we impose no nondegeneracy condition on $\sigma$. This is important for branching models, where the noise vanishes at zero population density. Under uniform nondegeneracy, Han [2] proved uniqueness in law for stochastic heat equations on bounded intervals with locally Hölder drift and $\gamma$-Hölder diffusion, $\gamma>3/4$. His recent work [3, Theorem 1.1] extends uniqueness in law to every positive global Hölder order for bounded, uniformly nondegenerate diffusion in the drift-free scalar equation on the one-dimensional torus.

### 1.1 The short-time linear comparison method

In this subsection, we briefly describe our method for proving pathwise uniqueness. Let $u,v$ be two solutions driven by the same white noise $W$. At each time $r$ and position $x$, define the solution difference $D_{r}(x)$, the noise coefficient difference $A_{r}(x)$, and the drift difference $G_{r}(x)$ by

$$\displaystyle D_{r}(x) \displaystyle\coloneqq u_{r}(x)-v_{r}(x),$$

$$\displaystyle A_{r}(x) \displaystyle\coloneqq\sigma(r,x,u_{r}(x))-\sigma(r,x,v_{r}(x)),$$

$$\displaystyle G_{r}(x) \displaystyle\coloneqq b(r,x,u_{r}(x))-b(r,x,v_{r}(x)).$$

Fix $\lambda>0$. For equal initial functions, our goal is to show that $\mathbb{E}\|D_{t}\|_{1,\rho}=0$ for every $t$.

Mytnik and Perkins [8] use the Yamada–Watanabe method [13] to prove pathwise uniqueness for $\gamma>3/4$. To control the local-time term arising from Itô’s formula, they obtain bounds of order $a_{n}^{\gamma-3/4}$, where $a_{n}\downarrow 0$ (see [8, (3.18)]). At $\gamma=3/4$, this factor provides no decay.

To treat the endpoint $\gamma=3/4$, we introduce the *short-time linear comparison method*. Fix $t>0$, put $h=t/N$ and $t_{j}=jh$. On each interval $[t_{j},t_{j+1}]$, we introduce the following auxiliary linear equation for the *linear comparison process* $Z^{j}$.

$$\partial_{r}Z^{j}=\tfrac{1}{2}\partial_{xx}Z^{j}+G+\beta^{(h)}Z^{j}\dot{W},\qquad Z^{j}_{t_{j}}=D_{t_{j}}.$$

Here $\beta^{(h)}$ is the quotient $A/D$ (zero where $D=0$) truncated to $[-\tfrac{1}{2}h^{-1/4},\tfrac{1}{2}h^{-1/4}]$. We compare $Z^{j}$ with the difference $D=u-v$, which satisfies

$$\partial_{r}D=\tfrac{1}{2}\partial_{xx}D+G+A\dot{W}.$$

Subtracting the equation for $Z^{j}$ cancels the drift $G$ and gives

$$\partial_{r}(D-Z^{j})=\tfrac{1}{2}\partial_{xx}(D-Z^{j})+\bigl[\beta^{(h)}(D-Z^{j})+(A-\beta^{(h)}D)\bigr]\dot{W},\qquad(D-Z^{j})_{t_{j}}=0.$$

We have

$$\mathbb{E}\|D_{t_{j+1}}\|_{1,\rho}\leq\mathbb{E}\|Z^{j}_{t_{j+1}}\|_{1,\rho}+\underbrace{\mathbb{E}\|D_{t_{j+1}}-Z^{j}_{t_{j+1}}\|_{1,\rho}}_{\varepsilon_{j}}.$$

*Step 1.* We first estimate $\mathbb{E}\|Z^{j}_{t_{j+1}}\|_{1,\rho}$ in terms of the difference at $t_{j}$ and the drift on $[t_{j},t_{j+1}]$. As $h\downarrow 0$, the stochastic integral is taken over a shorter time interval, while $|\beta^{(h)}|$ may grow. Therefore we need a precise estimate that controls both effects. Proposition 2.1(ii) gives

$$\mathbb{E}\|Z^{j}_{t_{j+1}}\|_{1,\rho}\leq\mathrm{e}^{ch}\mathbb{E}\|D_{t_{j}}\|_{1,\rho}+L\int_{t_{j}}^{t_{j+1}}\mathrm{e}^{c(t_{j+1}-s)}\mathbb{E}\|D_{s}\|_{1,\rho}\,\mathop{}\!\mathrm{d}s.$$

Here $c=\lambda^{2}/2$ depends only on the weight $\rho$, and $L$ is the Lipschitz constant of the drift. Both are independent of $h$ and $\beta^{(h)}$.

*Step 2.* We next show that the sum of the errors $\varepsilon_{j}$ tends to zero as $h\downarrow 0$. Under the bound $|A|\leq K|D|^{\gamma}$ with $\gamma\geq 3/4$, summing the errors over the $t/h$ intervals as in (3.20) gives

$$\sum_{j=0}^{N-1}\varepsilon_{j}=\left(\frac{t}{h}\right)^{3/4}o(h^{\gamma})=o\bigl(h^{\gamma-3/4}\bigr)\longrightarrow 0\qquad\text{as }h\downarrow 0.$$

Substituting (1.2) into the bound for $\mathbb{E}\|D_{t_{j+1}}\|_{1,\rho}$, multiplying by $\mathrm{e}^{-ct_{j+1}}$, and summing over $j$, we obtain, with $Y(s)=\mathrm{e}^{-cs}\mathbb{E}\|D_{s}\|_{1,\rho}$,

$$Y(t)\leq Y(0)+L\int_{0}^{t}Y(s)\,\mathop{}\!\mathrm{d}s+\sum_{j=0}^{N-1}\mathrm{e}^{-ct_{j+1}}\varepsilon_{j}.$$

The sum tends to zero by (1.3). Since $Y(0)=0$, Gronwall’s inequality gives $Y(t)=0$ for every $t$.

## 2 The linear comparison estimate

Let $W$ be a space-time Gaussian white noise on the given filtered probability space with filtration $(\mathcal{F}_{r})_{r\geq 0}$. Let $(P_{r})_{r\geq 0}$ denote the heat semigroup on $\mathbb{R}$ for $\tfrac{1}{2}\partial_{xx}$. Thus $P_{0}f=f$ and, for $r>0$,

$$(P_{r}f)(x)=\int_{\mathbb{R}}p_{r}(x-y)f(y)\mathop{}\!\mathrm{d}y,\qquad p_{r}(z)\coloneqq(2\pi r)^{-1/2}\mathrm{e}^{-z^{2}/(2r)}.$$

Fix $\lambda>0$ and put $c\coloneqq\lambda^{2}/2$. Throughout this section, equalities and inequalities between random functions are understood in $L^{2}(\mathbb{R},\rho(x)\mathop{}\!\mathrm{d}x)$ almost surely at each fixed time.

Fix $0\leq s<t$. Let $\xi$ be an $\mathcal{F}_{s}$-measurable $L^{2}(\mathbb{R},\rho(x)\mathop{}\!\mathrm{d}x)$-valued random variable, and let $G,\beta$ be predictable real-valued random fields on $(s,t]\times\mathbb{R}$. Consider the linear equation

$$\displaystyle Z_{r}(x) \displaystyle=(P_{r-s}\xi)(x)+\int_{s}^{r}(P_{r-q}G_{q})(x)\,\mathop{}\!\mathrm{d}q$$

$$\displaystyle+\int_{s}^{r}\!\int_{\mathbb{R}}p_{r-q}(x-y)\beta_{q}(y)Z_{q}(y)\,W(\mathop{}\!\mathrm{d}q,\mathop{}\!\mathrm{d}y),\qquad s\leq r\leq t.$$

###### Proposition 2.1 (Linear comparison estimate).

Assume that $\mathbb{E}\|\xi\|_{2,\rho}^{2}<\infty$, $\int_{s}^{t}\mathbb{E}\|G_{q}\|_{2,\rho}^{2}\mathop{}\!\mathrm{d}q<\infty$ and $|\beta|\leq K_{\beta}$ for some deterministic constant $K_{\beta}<\infty$. Then (2.1) has a unique predictable solution $Z$ in the class $\sup_{s\leq r\leq t}\mathbb{E}\|Z_{r}\|_{2,\rho}^{2}<\infty$.

- (i) If $\xi$ and $G$ are nonnegative, then $Z_{r}\geq 0$ for each $r\in[s,t]$.

- (ii) For signed data and each $r\in[s,t]$, we have

  $$\mathbb{E}\|Z_{r}\|_{1,\rho}\leq\mathrm{e}^{c(r-s)}\mathbb{E}\|\xi\|_{1,\rho}+\int_{s}^{r}\mathrm{e}^{c(r-q)}\mathbb{E}\|G_{q}\|_{1,\rho}\mathop{}\!\mathrm{d}q.$$

To prove (2.2), we first establish nonnegativity for the equation with spatially smoothed noise and pass to the white-noise limit. For signed data, linearity then bounds $|Z|$ by the solution with initial value $|\xi|$ and drift $|G|$. Taking expectations in its mild equation removes the stochastic integral and gives (2.2).

###### Lemma 2.2.

For $q\geq 0$ and $f\in L^{2}(\mathbb{R},\rho(x)\mathop{}\!\mathrm{d}x)$, we have

$$P_{q}\rho\leq\mathrm{e}^{cq}\rho,\qquad\|P_{q}f\|_{2,\rho}^{2}\leq\mathrm{e}^{cq}\|f\|_{2,\rho}^{2}.$$

###### Proof.

Differentiating $p_{q}(z)$ for $q>0$, we obtain

$$\partial_{q}p_{q}(z)=\left(\frac{z^{2}}{2q^{2}}-\frac{1}{2q}\right)p_{q}(z)=\tfrac{1}{2}\partial_{zz}p_{q}(z).$$

Using integration by parts and (2.3), we obtain

$$\displaystyle\partial_{q}(P_{q}\rho)(x) \displaystyle=\int_{\mathbb{R}}\partial_{q}p_{q}(x-y)\rho(y)\mathop{}\!\mathrm{d}y$$

$$\displaystyle=\tfrac{1}{2}\int_{\mathbb{R}}\partial_{yy}p_{q}(x-y)\rho(y)\mathop{}\!\mathrm{d}y=\tfrac{1}{2}(P_{q}\rho^{\prime\prime})(x).$$

Differentiating $\rho$ twice, we obtain

$$\frac{\rho^{\prime\prime}(x)}{2\rho(x)}=\frac{\lambda^{2}x^{2}}{2(1+x^{2})}-\frac{\lambda}{2(1+x^{2})^{3/2}}\leq c.$$

By (2.4), (2.5) and positivity of $P_{q}$, we obtain

$$\partial_{q}\bigl(\mathrm{e}^{-cq}P_{q}\rho\bigr)=\mathrm{e}^{-cq}P_{q}\bigl(\tfrac{1}{2}\rho^{\prime\prime}-c\rho\bigr)\leq 0.$$

By monotonicity and $\lim_{q\downarrow 0}P_{q}\rho=\rho$, we obtain the first bound. Finally, applying Jensen’s inequality and the first bound, we obtain

$$\|P_{q}f\|_{2,\rho}^{2}\leq\int_{\mathbb{R}}\rho(x)P_{q}(|f|^{2})(x)\mathop{}\!\mathrm{d}x=\langle P_{q}\rho,|f|^{2}\rangle\leq\mathrm{e}^{cq}\|f\|_{2,\rho}^{2},$$

which is the second bound. ∎

###### Lemma 2.3.

Fix $0\leq s<r$ and let $B=(B_{q}(y))_{s<q<r,\,y\in\mathbb{R}}$ be a real-valued predictable random field satisfying

$$\int_{s}^{r}\frac{\mathbb{E}\|B_{q}\|_{2,\rho}^{2}}{2\sqrt{\pi(r-q)}}\,\mathop{}\!\mathrm{d}q<\infty.$$

Set $H_{q,x}(y)\coloneqq p_{r-q}(x-y)B_{q}(y)$. Then the integral below is well defined in $L^{2}(\mathbb{R},\rho(x)\mathop{}\!\mathrm{d}x)$, and we have

$$\displaystyle\mathbb{E}\left\|\int_{s}^{r}\!\int_{\mathbb{R}}H_{q,\cdot}(y)\,W(\mathop{}\!\mathrm{d}q,\mathop{}\!\mathrm{d}y)\right\|_{2,\rho}^{2} \displaystyle=\int_{\mathbb{R}}\rho(x)\,\mathbb{E}\int_{s}^{r}\|H_{q,x}\|_{2}^{2}\,\mathop{}\!\mathrm{d}q\,\mathop{}\!\mathrm{d}x$$

$$\displaystyle\leq\int_{s}^{r}\frac{\mathrm{e}^{c(r-q)/2}}{2\sqrt{\pi(r-q)}}\mathbb{E}\|B_{q}\|_{2,\rho}^{2}\,\mathop{}\!\mathrm{d}q.$$

###### Proof.

Using $p_{\ell}^{2}=p_{\ell/2}/(2\sqrt{\pi\ell})$ and Lemma 2.2, we obtain

$$\int_{\mathbb{R}}\rho(x)p_{\ell}(x-y)^{2}\mathop{}\!\mathrm{d}x=\frac{(P_{\ell/2}\rho)(y)}{2\sqrt{\pi\ell}}\leq\frac{\mathrm{e}^{c\ell/2}\rho(y)}{2\sqrt{\pi\ell}},\qquad\ell>0.$$

Taking $\ell=r-q$ in (2.8) gives

$$\displaystyle\int_{s}^{r}\!\int_{\mathbb{R}}\mathbb{E}|B_{q}(y)|^{2}\left(\int_{\mathbb{R}}\rho(x)p_{r-q}(x-y)^{2}\mathop{}\!\mathrm{d}x\right)\mathop{}\!\mathrm{d}y\,\mathop{}\!\mathrm{d}q$$

$$\displaystyle\leq\int_{s}^{r}\frac{\mathrm{e}^{c(r-q)/2}}{2\sqrt{\pi(r-q)}}\mathbb{E}\|B_{q}\|_{2,\rho}^{2}\,\mathop{}\!\mathrm{d}q<\infty,$$

where the last integral is finite by (2.6) and $\mathrm{e}^{c(r-q)/2}\leq\mathrm{e}^{c(r-s)/2}$. Since $\rho>0$, we have $\mathbb{E}\int_{s}^{r}\|H_{q,x}\|_{2}^{2}\,\mathop{}\!\mathrm{d}q<\infty$ for almost every $x$. The white-noise isometry now gives the equality in (2.7). ∎

###### Lemma 2.4.

Fix $\varepsilon>0$. Then the random field

$$(r,z)\longmapsto\int_{0}^{r}\!\int_{\mathbb{R}}p_{\varepsilon}(z-y)\,W(\mathop{}\!\mathrm{d}q,\mathop{}\!\mathrm{d}y),\qquad(r,z)\in\mathbb{R}_{+}\times\mathbb{R},$$

admits a jointly continuous version, which we denote by $(W^{\varepsilon}_{r}(z))_{r\geq 0,\,z\in\mathbb{R}}$. For each fixed $z$, $(W^{\varepsilon}_{r}(z))_{r\geq 0}$ is an $(\mathcal{F}_{r})_{r\geq 0}$-Brownian motion with variance rate $p_{2\varepsilon}(0)$.

###### Proof.

Every finite linear combination of the values of the field is a white-noise integral with a deterministic integrand and hence is centered Gaussian. By the white-noise isometry and the heat semigroup property, we obtain

$$\mathbb{E}[W^{\varepsilon}_{r}(x)W^{\varepsilon}_{q}(z)]=(r\wedge q)\int_{\mathbb{R}}p_{\varepsilon}(x-y)p_{\varepsilon}(z-y)\,\mathop{}\!\mathrm{d}y=(r\wedge q)p_{2\varepsilon}(x-z).$$

For $r,q\leq T$, this gives

$$\displaystyle\mathbb{E}|W^{\varepsilon}_{r}(x)-W^{\varepsilon}_{q}(z)|^{2} \displaystyle=|r-q|p_{2\varepsilon}(0)+2(r\wedge q)\bigl(p_{2\varepsilon}(0)-p_{2\varepsilon}(x-z)\bigr)$$

$$\displaystyle\leq C_{\varepsilon,T}\bigl(|r-q|+|x-z|^{2}\bigr).$$

Using Gaussian sixth moments and Kolmogorov’s continuity theorem in $(r,x)$, we obtain the stated jointly continuous version. For fixed $z$ and $q<r$, the increment $W^{\varepsilon}_{r}(z)-W^{\varepsilon}_{q}(z)$ uses only the white noise on $(q,r]\times\mathbb{R}$. It is independent of $\mathcal{F}_{q}$ and has law $N(0,(r-q)p_{2\varepsilon}(0))$. Since $W^{\varepsilon}_{0}(z)=0$, this proves the Brownian motion assertion. ∎

We use martingale measures in the sense of Walsh [11, Chapter 2, pp. 287–291]. For each bounded Borel set $A\subset\mathbb{R}$, $M(A)=(M_{r}(A))_{r\geq 0}$ is a square-integrable martingale starting at zero. At each time $r$, the map $A\mapsto M_{r}(A)$ is countably additive in $L^{2}(\Omega)$. We call $M$ continuous if each $M(A)$ has continuous paths. For a rectangle $D=A\times B\times(a,b]$, write $Q(D)\coloneqq\langle M(A),M(B)\rangle_{b}-\langle M(A),M(B)\rangle_{a}$. The martingale measure is *worthy* if $|Q(D)|\leq K(D)$ on rectangles for a random measure $K$ that is symmetric and positive definite in the space variables and has finite expected mass on bounded sets, with $r\mapsto K(A\times B\times(0,r])$ predictable for each $A,B$.

For $H_{q}(z)=\eta\mathbf{1}_{(a,b]}(q)\mathbf{1}_{A}(z)$ with $\eta$ bounded and $\mathcal{F}_{a}$-measurable, the Walsh integral is $\eta(M_{b}(A)-M_{a}(A))$. For a predictable field $H$ on $(0,T]\times\mathbb{R}$, set

$$\|H\|_{M}^{2}\coloneqq\mathbb{E}\int_{\mathbb{R}^{2}\times(0,T]}|H_{q}(x)H_{q}(y)|\,K(\mathop{}\!\mathrm{d}x,\mathop{}\!\mathrm{d}y,\mathop{}\!\mathrm{d}q).$$

When $\|H\|_{M}<\infty$, we approximate $H$ in this norm by finite sums of elementary fields and take the limit of their integrals in $L^{2}(\Omega)$ (see [11, Chapter 2, pp. 292–295]).

For $\varepsilon\geq 0$, $r\geq 0$ and bounded Borel sets $A\subset\mathbb{R}$, define

$$M^{\varepsilon}_{r}(A)\coloneqq\int_{0}^{r}\!\int_{\mathbb{R}}(P_{\varepsilon}\mathbf{1}_{A})(y)\,W(\mathop{}\!\mathrm{d}q,\mathop{}\!\mathrm{d}y).$$

For $\varepsilon>0$ this gives the spatial convolution of $W$ with $p_{\varepsilon}$. Since $P_{0}$ is the identity, $M^{0}$ is the original white noise $W$. In particular, for $0\leq a<b$ we have

$$M^{0}_{b}(A)-M^{0}_{a}(A)=W((a,b]\times A).$$

###### Lemma 2.5.

For every $\varepsilon\geq 0$, $M^{\varepsilon}$ is a continuous worthy martingale measure. If $0\leq s<r<\infty$ and $H$ is predictable with $\mathbb{E}\int_{s}^{r}\|H_{q}\|_{2}^{2}\,\mathop{}\!\mathrm{d}q<\infty$, then both integrals below are square integrable and

$$\int_{s}^{r}\!\int_{\mathbb{R}}H_{q}(z)\,M^{\varepsilon}(\mathop{}\!\mathrm{d}q,\mathop{}\!\mathrm{d}z)=\int_{s}^{r}\!\int_{\mathbb{R}}(P_{\varepsilon}H_{q})(y)\,W(\mathop{}\!\mathrm{d}q,\mathop{}\!\mathrm{d}y)\qquad\text{a.s.}$$

###### Proof.

For $\varepsilon=0$, the white-noise martingales $M^{0}(A)$ have continuous paths and covariations $r|A\cap B|$. Their covariance measure is supported on the spatial diagonal and serves as a dominating measure. Identity (2.9) follows from $P_{0}H_{q}=H_{q}$. Now fix $\varepsilon>0$. For a bounded Borel set $A$, the stochastic Fubini theorem [11, Theorem 2.6] gives

$$\displaystyle\int_{A}W^{\varepsilon}_{r}(z)\,\mathop{}\!\mathrm{d}z \displaystyle=\int_{A}\left(\int_{0}^{r}\!\int_{\mathbb{R}}p_{\varepsilon}(z-y)\,W(\mathop{}\!\mathrm{d}q,\mathop{}\!\mathrm{d}y)\right)\mathop{}\!\mathrm{d}z$$

$$\displaystyle=\int_{0}^{r}\!\int_{\mathbb{R}}\left(\int_{A}p_{\varepsilon}(z-y)\,\mathop{}\!\mathrm{d}z\right)W(\mathop{}\!\mathrm{d}q,\mathop{}\!\mathrm{d}y)$$

$$\displaystyle=\int_{0}^{r}\!\int_{\mathbb{R}}(P_{\varepsilon}\mathbf{1}_{A})(y)\,W(\mathop{}\!\mathrm{d}q,\mathop{}\!\mathrm{d}y)=M^{\varepsilon}_{r}(A).$$

The integrability condition in [11, Theorem 2.6] is

$$\int_{A}\!\int_{0}^{r}\!\int_{\mathbb{R}}p_{\varepsilon}(z-y)^{2}\,\mathop{}\!\mathrm{d}y\,\mathop{}\!\mathrm{d}q\,\mathop{}\!\mathrm{d}z=r|A|p_{2\varepsilon}(0)<\infty.$$

By its white-noise representation, each $M^{\varepsilon}(A)$ is a continuous square-integrable martingale. For bounded Borel sets $A,B$,

$$\langle M^{\varepsilon}(A),M^{\varepsilon}(B)\rangle_{r}=r\langle P_{\varepsilon}\mathbf{1}_{A},P_{\varepsilon}\mathbf{1}_{B}\rangle=r\int_{A}\!\int_{B}p_{2\varepsilon}(z-y)\,\mathop{}\!\mathrm{d}y\,\mathop{}\!\mathrm{d}z.$$

The bound $\mathbb{E}|M^{\varepsilon}_{r}(A)|^{2}=r\|P_{\varepsilon}\mathbf{1}_{A}\|_{2}^{2}\leq r|A|$ gives countable additivity in $L^{2}(\Omega)$ on bounded sets. The covariance measure $p_{2\varepsilon}(z-y)\,\mathop{}\!\mathrm{d}z\,\mathop{}\!\mathrm{d}y\,\mathop{}\!\mathrm{d}q$ also serves as the dominating measure, so $M^{\varepsilon}$ is worthy.

For $H_{q}(z)=\eta\mathbf{1}_{(a,b]}(q)\mathbf{1}_{A}(z)$, with $s\leq a<b\leq r$ and $\eta$ bounded and $\mathcal{F}_{a}$-measurable, both sides of (2.9) equal

$$\eta\bigl(M^{\varepsilon}_{b}(A)-M^{\varepsilon}_{a}(A)\bigr)=\eta\int_{a}^{b}\!\int_{\mathbb{R}}(P_{\varepsilon}\mathbf{1}_{A})(y)\,W(\mathop{}\!\mathrm{d}q,\mathop{}\!\mathrm{d}y).$$

For general $H$, extended by zero outside $(s,r]$, the covariance kernel gives

$$\|H\|_{M^{\varepsilon}}^{2}=\mathbb{E}\int_{s}^{r}\|P_{\varepsilon}|H_{q}|\|_{2}^{2}\,\mathop{}\!\mathrm{d}q\leq\mathbb{E}\int_{s}^{r}\|H_{q}\|_{2}^{2}\,\mathop{}\!\mathrm{d}q.$$

The white-noise isometry and $L^{2}$-contractivity of $P_{\varepsilon}$ give the same upper bound for the second moment of the right-hand side of (2.9). Approximating $H$ in predictable $L^{2}$ by finite sums of the elementary fields above proves the identity. ∎

We now fix $s,t,\xi,G$ and $\beta$ as in the hypotheses of Proposition 2.1. For $\varepsilon\geq 0$, we consider the mild equation

$$\displaystyle Z^{\varepsilon}_{r}(x) \displaystyle=(P_{r-s}\xi)(x)+\int_{s}^{r}(P_{r-q}G_{q})(x)\,\mathop{}\!\mathrm{d}q$$

$$\displaystyle+\int_{s}^{r}\!\int_{\mathbb{R}}p_{r-q}(x-y)\beta_{q}(y)Z^{\varepsilon}_{q}(y)\,M^{\varepsilon}(\mathop{}\!\mathrm{d}q,\mathop{}\!\mathrm{d}y),\qquad s\leq r\leq t.$$

The stochastic integral in (2.11) is the Walsh integral of Lemma 2.5.

###### Lemma 2.6.

- (i) For each $\varepsilon\geq 0$, (2.11) has a unique predictable solution $Z^{\varepsilon}$ in the class $\sup_{s\leq r\leq t}\mathbb{E}\|Z^{\varepsilon}_{r}\|_{2,\rho}^{2}<\infty$. Moreover,

  $$\sup_{\varepsilon\geq 0}\sup_{s\leq r\leq t}\mathbb{E}\|Z^{\varepsilon}_{r}\|_{2,\rho}^{2}<\infty.$$

- (ii) For each fixed $r\in[s,t]$, we have

  $$\lim_{\varepsilon\downarrow 0}\mathbb{E}\|Z^{\varepsilon}_{r}-Z^{0}_{r}\|_{2,\rho}^{2}=0.$$

###### Proof.

*(i)* We construct the solution by a contraction argument. For $\upsilon>0$ and predictable real-valued random fields $Y$ on $[s,t]\times\mathbb{R}$, set

$$\lvert\mkern-2.0mu\lvert\mkern-2.0mu\lvert Y\rvert\mkern-2.0mu\rvert\mkern-2.0mu\rvert_{\upsilon}\coloneqq\sup_{s\leq r\leq t}\mathrm{e}^{-\upsilon(r-s)/2}\big(\mathbb{E}\|Y_{r}\|_{2,\rho}^{2}\big)^{1/2},\qquad\mathcal{X}_{s,t}\coloneqq\{Y:\lvert\mkern-2.0mu\lvert\mkern-2.0mu\lvert Y\rvert\mkern-2.0mu\rvert\mkern-2.0mu\rvert_{\upsilon}<\infty\}.$$

Since $[s,t]$ is bounded, $\lvert\mkern-2.0mu\lvert\mkern-2.0mu\lvert Y\rvert\mkern-2.0mu\rvert\mkern-2.0mu\rvert_{\upsilon}<\infty$ is equivalent to $\sup_{s\leq r\leq t}\mathbb{E}\|Y_{r}\|_{2,\rho}^{2}<\infty$, so $\mathcal{X}_{s,t}$ does not depend on $\upsilon$. Write (2.11) as $Z^{\varepsilon}=I+\mathcal{T}_{\varepsilon}Z^{\varepsilon}$, where

$$\displaystyle I_{r} \displaystyle\coloneqq P_{r-s}\xi+\int_{s}^{r}P_{r-q}G_{q}\,\mathop{}\!\mathrm{d}q,\qquad\text{and}$$

$$\displaystyle(\mathcal{T}_{\varepsilon}Y)_{r}(x) \displaystyle\coloneqq\int_{s}^{r}\!\int_{\mathbb{R}}p_{r-q}(x-y)\beta_{q}(y)Y_{q}(y)\,M^{\varepsilon}(\mathop{}\!\mathrm{d}q,\mathop{}\!\mathrm{d}y).$$

By Jensen’s inequality and Lemma 2.2, we have

$$\displaystyle\sup_{s\leq r\leq t}\mathbb{E}\|I_{r}\|_{2,\rho}^{2} \displaystyle\leq 2\sup_{s\leq r\leq t}\left(\mathbb{E}\|P_{r-s}\xi\|_{2,\rho}^{2}+(r-s)\int_{s}^{r}\mathbb{E}\|P_{r-q}G_{q}\|_{2,\rho}^{2}\mathop{}\!\mathrm{d}q\right)$$

$$\displaystyle\leq 2\sup_{s\leq r\leq t}\left(\mathrm{e}^{c(r-s)}\mathbb{E}\|\xi\|_{2,\rho}^{2}+(r-s)\int_{s}^{r}\mathrm{e}^{c(r-q)}\mathbb{E}\|G_{q}\|_{2,\rho}^{2}\mathop{}\!\mathrm{d}q\right)$$

$$\displaystyle\leq 2\mathrm{e}^{c(t-s)}\left(\mathbb{E}\|\xi\|_{2,\rho}^{2}+(t-s)\int_{s}^{t}\mathbb{E}\|G_{q}\|_{2,\rho}^{2}\mathop{}\!\mathrm{d}q\right).$$

Hence $I\in\mathcal{X}_{s,t}$. For $Y\in\mathcal{X}_{s,t}$ and $s<r\leq t$, set $H_{q,x}(y)\coloneqq p_{r-q}(x-y)\beta_{q}(y)Y_{q}(y)$. Applying (2.7) with $B=\beta Y$ and using $\int_{s}^{r}\frac{\mathop{}\!\mathrm{d}q}{2\sqrt{\pi(r-q)}}=\sqrt{(r-s)/\pi}$, we obtain

$$\int_{\mathbb{R}}\rho(x)\,\mathbb{E}\int_{s}^{r}\|H_{q,x}\|_{2}^{2}\,\mathop{}\!\mathrm{d}q\,\mathop{}\!\mathrm{d}x\leq K_{\beta}^{2}\mathrm{e}^{c(r-s)/2}\sqrt{\frac{r-s}{\pi}}\,\sup_{s\leq q\leq r}\mathbb{E}\|Y_{q}\|_{2,\rho}^{2}<\infty.$$

Since $\rho>0$, for almost every $x$ we may apply (2.9) to $H_{\cdot,x}$. By the white-noise isometry, $L^{2}$-contractivity of $P_{\varepsilon}$ and (2.7), we obtain

$$\displaystyle\mathbb{E}\|(\mathcal{T}_{\varepsilon}Y)_{r}\|_{2,\rho}^{2} \displaystyle=\int_{\mathbb{R}}\rho(x)\,\mathbb{E}\int_{s}^{r}\|P_{\varepsilon}H_{q,x}\|_{2}^{2}\,\mathop{}\!\mathrm{d}q\,\mathop{}\!\mathrm{d}x$$

$$\displaystyle\leq\int_{\mathbb{R}}\rho(x)\,\mathbb{E}\int_{s}^{r}\|H_{q,x}\|_{2}^{2}\,\mathop{}\!\mathrm{d}q\,\mathop{}\!\mathrm{d}x$$

$$\displaystyle\leq K_{\beta}^{2}\int_{s}^{r}\frac{\mathrm{e}^{c(r-q)/2}}{2\sqrt{\pi(r-q)}}\mathbb{E}\|Y_{q}\|_{2,\rho}^{2}\,\mathop{}\!\mathrm{d}q.$$

Choose $\upsilon>c/2+4K_{\beta}^{4}$. Multiplying (2.14) by $\mathrm{e}^{-\upsilon(r-s)}$ and using $\mathbb{E}\|Y_{q}\|_{2,\rho}^{2}\leq\mathrm{e}^{\upsilon(q-s)}\lvert\mkern-2.0mu\lvert\mkern-2.0mu\lvert Y\rvert\mkern-2.0mu\rvert\mkern-2.0mu\rvert_{\upsilon}^{2}$, we obtain

$$\displaystyle\lvert\mkern-2.0mu\lvert\mkern-2.0mu\lvert\mathcal{T}_{\varepsilon}Y\rvert\mkern-2.0mu\rvert\mkern-2.0mu\rvert_{\upsilon}^{2} \displaystyle\leq K_{\beta}^{2}\sup_{s\leq r\leq t}\mathrm{e}^{-\upsilon(r-s)}\int_{s}^{r}\frac{\mathrm{e}^{c(r-q)/2}}{2\sqrt{\pi(r-q)}}\mathbb{E}\|Y_{q}\|_{2,\rho}^{2}\,\mathop{}\!\mathrm{d}q$$

$$\displaystyle\leq K_{\beta}^{2}\lvert\mkern-2.0mu\lvert\mkern-2.0mu\lvert Y\rvert\mkern-2.0mu\rvert\mkern-2.0mu\rvert_{\upsilon}^{2}\sup_{s\leq r\leq t}\int_{0}^{r-s}\frac{\mathrm{e}^{-(\upsilon-c/2)\ell}}{2\sqrt{\pi\ell}}\,\mathop{}\!\mathrm{d}\ell$$

$$\displaystyle\leq K_{\beta}^{2}\lvert\mkern-2.0mu\lvert\mkern-2.0mu\lvert Y\rvert\mkern-2.0mu\rvert\mkern-2.0mu\rvert_{\upsilon}^{2}\int_{0}^{\infty}\frac{\mathrm{e}^{-(\upsilon-c/2)\ell}}{2\sqrt{\pi\ell}}\,\mathop{}\!\mathrm{d}\ell$$

$$\displaystyle=\frac{K_{\beta}^{2}}{2\sqrt{\upsilon-c/2}}\lvert\mkern-2.0mu\lvert\mkern-2.0mu\lvert Y\rvert\mkern-2.0mu\rvert\mkern-2.0mu\rvert_{\upsilon}^{2}\leq\tfrac{1}{4}\lvert\mkern-2.0mu\lvert\mkern-2.0mu\lvert Y\rvert\mkern-2.0mu\rvert\mkern-2.0mu\rvert_{\upsilon}^{2}.$$

For $Y_{1},Y_{2}\in\mathcal{X}_{s,t}$, linearity gives

$$\lvert\mkern-2.0mu\lvert\mkern-2.0mu\lvert(I+\mathcal{T}_{\varepsilon}Y_{1})-(I+\mathcal{T}_{\varepsilon}Y_{2})\rvert\mkern-2.0mu\rvert\mkern-2.0mu\rvert_{\upsilon}=\lvert\mkern-2.0mu\lvert\mkern-2.0mu\lvert\mathcal{T}_{\varepsilon}(Y_{1}-Y_{2})\rvert\mkern-2.0mu\rvert\mkern-2.0mu\rvert_{\upsilon}\leq\tfrac{1}{2}\lvert\mkern-2.0mu\lvert\mkern-2.0mu\lvert Y_{1}-Y_{2}\rvert\mkern-2.0mu\rvert\mkern-2.0mu\rvert_{\upsilon}.$$

Thus $Y\mapsto I+\mathcal{T}_{\varepsilon}Y$ is a contraction of the Banach space $\mathcal{X}_{s,t}$ into itself. Banach’s fixed point theorem gives the unique fixed point $Z^{\varepsilon}=I+\mathcal{T}_{\varepsilon}Z^{\varepsilon}$. In particular, $\lvert\mkern-2.0mu\lvert\mkern-2.0mu\lvert Z^{\varepsilon}\rvert\mkern-2.0mu\rvert\mkern-2.0mu\rvert_{\upsilon}\leq 2\lvert\mkern-2.0mu\lvert\mkern-2.0mu\lvert I\rvert\mkern-2.0mu\rvert\mkern-2.0mu\rvert_{\upsilon}$ for every $\varepsilon\geq 0$, which gives the uniform second-moment bound.

*(ii)* Write $Z\coloneqq Z^{0}$. Subtracting (2.11) at $\varepsilon=0$ from the same equation at $\varepsilon>0$, we obtain

$$Z^{\varepsilon}-Z=\mathcal{T}_{\varepsilon}(Z^{\varepsilon}-Z)+(\mathcal{T}_{\varepsilon}-\mathcal{T}_{0})Z.$$

Fix $s<r\leq t$ and take $Y=Z$ in the definition of $H_{q,x}$ in (i). By (2.9) and the white-noise isometry, we obtain

$$\mathbb{E}\|[(\mathcal{T}_{\varepsilon}-\mathcal{T}_{0})Z]_{r}\|_{2,\rho}^{2}=\int_{s}^{r}\!\int_{\mathbb{R}}\rho(x)\mathbb{E}\|P_{\varepsilon}H_{q,x}-H_{q,x}\|_{2}^{2}\,\mathop{}\!\mathrm{d}x\,\mathop{}\!\mathrm{d}q\longrightarrow 0\qquad(\varepsilon\downarrow 0).$$

Indeed, by strong continuity on $L^{2}(\mathbb{R},\mathop{}\!\mathrm{d}y)$, the squared difference tends to zero for almost every $(\omega,q,x)$. By contractivity it is bounded by $4\|H_{q,x}\|_{2}^{2}$, which is integrable by (2.13). It remains to control $\mathcal{T}_{\varepsilon}(Z^{\varepsilon}-Z)$. For any sequence $\varepsilon_{n}\downarrow 0$, set $d(r)\coloneqq\limsup_{n}\mathbb{E}\|Z^{\varepsilon_{n}}_{r}-Z_{r}\|_{2,\rho}^{2}$. Since the other term tends to zero in mean square, the $L^{2}$ triangle inequality and (2.14) give

$$\displaystyle d(r) \displaystyle\leq K_{\beta}^{2}\limsup_{n\to\infty}\int_{s}^{r}\frac{\mathrm{e}^{c(r-q)/2}}{2\sqrt{\pi(r-q)}}\mathbb{E}\|Z_{q}^{\varepsilon_{n}}-Z_{q}\|_{2,\rho}^{2}\,\mathop{}\!\mathrm{d}q$$

$$\displaystyle\leq K_{\beta}^{2}\int_{s}^{r}\frac{\mathrm{e}^{c(r-q)/2}}{2\sqrt{\pi(r-q)}}d(q)\,\mathop{}\!\mathrm{d}q.$$

The last inequality uses the integrable bound $C/\sqrt{r-q}$ from the uniform second-moment estimate in (i). Using the same exponential weight as in (i), we obtain

$$\sup_{s\leq r\leq t}\mathrm{e}^{-\upsilon(r-s)}d(r)\leq\tfrac{1}{4}\sup_{s\leq r\leq t}\mathrm{e}^{-\upsilon(r-s)}d(r).$$

Since $d$ is nonnegative and bounded, we have $d(r)=0$ for every $r$. The sequence $\varepsilon_{n}\downarrow 0$ was arbitrary, which proves (2.12). ∎

###### Lemma 2.7.

Under the assumptions of Proposition 2.1, fix $\varepsilon>0$ and let $Z^{\varepsilon}$ solve (2.11). If $\xi$ and $G$ are nonnegative, then $Z^{\varepsilon}_{r}\geq 0$ for each $r\in[s,t]$.

###### Proof.

To detect the negative part, set $z^{-}\coloneqq\max\{-z,0\}$ and $\psi(z)\coloneqq(z^{-})^{3}/(1+z^{-})^{2}$. Then $\psi\in C^{2}(\mathbb{R})$, $\psi(z)=0$ exactly when $z\geq 0$, and $-1\leq\psi^{\prime}\leq 0$. Since $\psi^{\prime\prime}(z)=6z^{-}/(1+z^{-})^{4}$, we have

$$0\leq z^{2}\psi^{\prime\prime}(z)=\frac{6\psi(z)}{(1+z^{-})^{2}}\leq 6\psi(z).$$

Let $K_{q}(x,y)\coloneqq\beta_{q}(x)Z^{\varepsilon}_{q}(x)p_{\varepsilon}(x-y)$. By (2.9), the stochastic integral in (2.11) has integrand $P_{r-q}^{x}K_{q}$ against $W$, where $P_{h}^{x}$ acts on the first space variable. Since $\|p_{\varepsilon}\|_{2}^{2}=1/(2\sqrt{\pi\varepsilon})$, Lemma 2.6(i) gives

$$\mathbb{E}\int_{s}^{t}\!\int_{\mathbb{R}}\rho(x)\|K_{q}(x,\cdot)\|_{2}^{2}\,\mathop{}\!\mathrm{d}x\,\mathop{}\!\mathrm{d}q\leq\frac{K_{\beta}^{2}}{2\sqrt{\pi\varepsilon}}\int_{s}^{t}\mathbb{E}\|Z^{\varepsilon}_{q}\|_{2,\rho}^{2}\,\mathop{}\!\mathrm{d}q<\infty.$$

For $\delta>0$, set $\widetilde{Z}_{q}\coloneqq P_{\delta}Z^{\varepsilon}_{q}$ and $K_{q}^{\delta}\coloneqq P_{\delta}^{x}K_{q}$. Applying $P_{\delta}$ to (2.11) and using the semigroup property, we obtain

$$\widetilde{Z}_{r}(x)=(P_{\delta+r-s}\xi)(x)+\int_{s}^{r}(P_{\delta+r-q}G_{q})(x)\,\mathop{}\!\mathrm{d}q+\int_{s}^{r}\!\int_{\mathbb{R}}(P_{\delta+r-q}^{x}K_{q})(x,y)\,W(\mathop{}\!\mathrm{d}q,\mathop{}\!\mathrm{d}y).$$

By the heat equation, we have

$$P_{\delta+r-q}=P_{\delta}+\tfrac{1}{2}\int_{q}^{r}\partial_{xx}P_{\delta+\ell-q}\,\mathop{}\!\mathrm{d}\ell.$$

Fix $x\in\mathbb{R}$. Substituting this identity and applying the stochastic Fubini theorem [11, Theorem 2.6], we obtain a version of $(\widetilde{Z}_{r}(x))_{s\leq r\leq t}$ satisfying

$$\displaystyle\widetilde{Z}_{r}(x) \displaystyle=(P_{\delta}\xi)(x)+\int_{s}^{r}\big(\tfrac{1}{2}\partial_{xx}\widetilde{Z}_{q}(x)+(P_{\delta}G_{q})(x)\big)\,\mathop{}\!\mathrm{d}q+N_{r}^{x},$$

$$\displaystyle N_{r}^{x} \displaystyle\coloneqq\int_{s}^{r}\!\int_{\mathbb{R}}K_{q}^{\delta}(x,y)\,W(\mathop{}\!\mathrm{d}q,\mathop{}\!\mathrm{d}y).$$

For the spatial interchange, $f\mapsto(P_{\delta}f)(x)$ is bounded on $L^{2}(\mathbb{R},\rho(z)\mathop{}\!\mathrm{d}z)$ and Lemma 2.2 applies to $P_{r-q}^{x}K_{q}$. For the time interchange, we use the square integrability of $K$ above and $\sup_{\delta\leq h\leq\delta+t-s}\int_{\mathbb{R}}|\partial_{xx}p_{h}(x-z)|^{2}/\rho(z)\,\mathop{}\!\mathrm{d}z<\infty$.

The same pointwise bounds give an absolutely integrable drift and $\mathbb{E}\int_{s}^{t}\|K_{q}^{\delta}(x,\cdot)\|_{2}^{2}\,\mathop{}\!\mathrm{d}q<\infty$. Thus $N^{x}$ is a real-valued continuous square-integrable martingale with $[N^{x}]_{r}=\int_{s}^{r}\|K_{q}^{\delta}(x,\cdot)\|_{2}^{2}\,\mathop{}\!\mathrm{d}q$ (see [11, Theorem 2.5, (2.10)]). Applying the one-dimensional Itô formula to the continuous semimartingale in (2.16), we obtain

$$\displaystyle\psi(\widetilde{Z}_{r}(x))-\psi(\widetilde{Z}_{s}(x)) \displaystyle=\int_{s}^{r}\psi^{\prime}(\widetilde{Z}_{q}(x))\big(\tfrac{1}{2}\partial_{xx}\widetilde{Z}_{q}(x)+(P_{\delta}G_{q})(x)\big)\,\mathop{}\!\mathrm{d}q+\int_{s}^{r}\psi^{\prime}(\widetilde{Z}_{q}(x))\,\mathop{}\!\mathrm{d}N_{q}^{x}$$

$$\displaystyle+\tfrac{1}{2}\int_{s}^{r}\psi^{\prime\prime}(\widetilde{Z}_{q}(x))\|K_{q}^{\delta}(x,\cdot)\|_{2}^{2}\,\mathop{}\!\mathrm{d}q.$$

We now take expectations and integrate against $\rho(x)\mathop{}\!\mathrm{d}x$. The integral against $N^{x}$ has mean zero since $|\psi^{\prime}|\leq 1$. We have $\psi(P_{\delta}\xi)=0$ and $\psi^{\prime}(\widetilde{Z}_{q})P_{\delta}G_{q}\leq 0$. Using integration by parts and (2.5), we obtain

$$\tfrac{1}{2}\langle\rho,\psi^{\prime}(\widetilde{Z}_{q})\partial_{xx}\widetilde{Z}_{q}\rangle=\tfrac{1}{2}\langle\rho^{\prime\prime},\psi(\widetilde{Z}_{q})\rangle-\tfrac{1}{2}\langle\rho,\psi^{\prime\prime}(\widetilde{Z}_{q})|\partial_{x}\widetilde{Z}_{q}|^{2}\rangle\leq c\langle\rho,\psi(\widetilde{Z}_{q})\rangle.$$

Here we may remove compact cutoffs since $|\rho^{\prime}|+|\rho^{\prime\prime}|\leq C_{\lambda}\rho$ and $|\partial_{x}^{j}p_{\delta}|\leq C_{\delta,j}p_{2\delta}$ for $j=1,2$. It follows that

$$\mathbb{E}\langle\rho,\psi(\widetilde{Z}_{r})\rangle\leq c\int_{s}^{r}\mathbb{E}\langle\rho,\psi(\widetilde{Z}_{q})\rangle\,\mathop{}\!\mathrm{d}q+\tfrac{1}{2}\mathbb{E}\int_{s}^{r}\!\int_{\mathbb{R}}\rho(x)\psi^{\prime\prime}(\widetilde{Z}_{q}(x))\|K_{q}^{\delta}(x,\cdot)\|_{2}^{2}\,\mathop{}\!\mathrm{d}x\,\mathop{}\!\mathrm{d}q.$$

By density and Lemma 2.2, $P_{\delta}$ converges strongly to the identity in $L^{2}(\mathbb{R},\rho(x)\mathop{}\!\mathrm{d}x)$, also for $L^{2}(\mathbb{R},\mathop{}\!\mathrm{d}y)$-valued functions. Thus $\widetilde{Z}_{q}\to Z^{\varepsilon}_{q}$ in weighted mean square at each $q$ and after integration in $q$. Likewise $K^{\delta}\to K$ in weighted mean square after integration in $q$, so $\|K_{q}^{\delta}(x,\cdot)\|_{2}^{2}\to\|K_{q}(x,\cdot)\|_{2}^{2}$ in $L^{1}(\mathop{}\!\mathrm{d}\mathbb{P}\,\mathop{}\!\mathrm{d}q\,\rho(x)\mathop{}\!\mathrm{d}x)$. Since $\psi^{\prime\prime}$ is bounded and continuous, $\psi^{\prime\prime}(\widetilde{Z})\to\psi^{\prime\prime}(Z^{\varepsilon})$ in measure, which justifies passing to the limit in the Itô correction. Set $m(r)\coloneqq\mathbb{E}\langle\rho,\psi(Z^{\varepsilon}_{r})\rangle$. Letting $\delta\downarrow 0$ and using $\|K_{q}(x,\cdot)\|_{2}^{2}=|\beta_{q}(x)Z^{\varepsilon}_{q}(x)|^{2}/(2\sqrt{\pi\varepsilon})$ and (2.15), we obtain

$$m(r)\leq\left(c+\frac{3K_{\beta}^{2}}{2\sqrt{\pi\varepsilon}}\right)\int_{s}^{r}m(q)\,\mathop{}\!\mathrm{d}q.$$

Gronwall’s inequality gives $m(r)=0$. Since $\rho>0$ and $\psi(z)>0$ for $z<0$, we obtain $Z^{\varepsilon}_{r}\geq 0$. ∎

###### Proof of Proposition 2.1.

Since $M^{0}=W$, equation (2.11) at $\varepsilon=0$ coincides with (2.1). Lemma 2.6(i) therefore gives the asserted existence and uniqueness, with $Z=Z^{0}$.

*(i)* Fix $r\in[s,t]$. For $\xi,G\geq 0$, Lemma 2.7 gives $Z^{\varepsilon}_{r}\geq 0$ for every $\varepsilon>0$. Recall that $Z_{r}^{-}$ denotes the negative part of $Z_{r}$. By (2.12), we have

$$\mathbb{E}\|Z_{r}^{-}\|_{2,\rho}^{2}\leq\mathbb{E}\|Z_{r}-Z^{\varepsilon}_{r}\|_{2,\rho}^{2}\longrightarrow 0.$$

Hence $Z_{r}\geq 0$.

*(ii)* For signed data, apply the existence assertion just proved to (2.1) with initial value $|\xi|$, drift $|G|$ and the same $\beta$ and $W$. Denote the resulting solution by $\overline{Z}$. By linearity, $\overline{Z}\pm Z$ solve the equations with nonnegative data $|\xi|\pm\xi$ and $|G|\pm G$. Applying (i) to both gives $|Z_{r}|\leq\overline{Z}_{r}$. Pairing the mild equation for $\overline{Z}_{r}$ with $\rho$ and taking expectations, we obtain

$$\displaystyle\mathbb{E}\|Z_{r}\|_{1,\rho} \displaystyle\leq\mathbb{E}\langle\rho,\overline{Z}_{r}\rangle$$

$$\displaystyle=\mathbb{E}\langle P_{r-s}\rho,|\xi|\rangle+\int_{s}^{r}\mathbb{E}\langle P_{r-q}\rho,|G_{q}|\rangle\,\mathop{}\!\mathrm{d}q.$$

By Lemma 2.3, the stochastic convolution is centered and square integrable in $L^{2}(\mathbb{R},\rho(x)\mathop{}\!\mathrm{d}x)$. Hence its pairing with $\rho$ has mean zero, since $|\langle\rho,f\rangle|\leq\|\rho\|_{1}^{1/2}\|f\|_{2,\rho}$. Applying the first bound in Lemma 2.2 gives (2.2). ∎

## 3 Stability and pathwise uniqueness

Let $u$ be a solution in the sense of Definition 1.1(i) with initial function $u_{0}$ and driving noise $W$. Then, for each fixed $r>0$ and $x\in\mathbb{R}$, the equivalence of the weak and mild formulations [10, Theorem 2.1] gives the almost sure identity

$$\displaystyle u_{r}(x)={} \displaystyle(P_{r}u_{0})(x)+\int_{0}^{r}\!\int_{\mathbb{R}}p_{r-\tau}(x-y)b(\tau,y,u_{\tau}(y))\,\mathop{}\!\mathrm{d}y\,\mathop{}\!\mathrm{d}\tau$$

$$\displaystyle+\int_{0}^{r}\!\int_{\mathbb{R}}p_{r-\tau}(x-y)\sigma(\tau,y,u_{\tau}(y))\,W(\mathop{}\!\mathrm{d}\tau,\mathop{}\!\mathrm{d}y).$$

For a predictable field $B$ for which the integral is defined, write

$$\mathcal{W}_{s,r}(B)(x)\coloneqq\int_{s}^{r}\!\int_{\mathbb{R}}p_{r-q}(x-y)B_{q}(y)\,W(\mathop{}\!\mathrm{d}q,\mathop{}\!\mathrm{d}y),\qquad 0\leq s\leq r.$$

On $[s,t]$, let $Z$ be the auxiliary process with initial value $\xi$, drift $G$ and noise coefficient $\beta$ from Proposition 2.1. We can now write its mild equation (2.1) as

$$Z_{r}=P_{r-s}\xi+\int_{s}^{r}P_{r-q}G_{q}\,\mathop{}\!\mathrm{d}q+\mathcal{W}_{s,r}(\beta Z),\qquad s\leq r\leq t.$$

###### Proposition 3.1.

Suppose that (H) holds. Let $u,v$ be solutions with initial functions $u_{0},v_{0}\in C_{\rm tem}$ on the same filtered space and driven by the same white noise. Fix $T<\infty$ and take the constants $L,a$ in (H) on $[0,T]$. Then, for every $\lambda>8a$ and the corresponding weight $\rho$, we have, for $0\leq t\leq T$,

$$\mathbb{E}\|u_{t}-v_{t}\|_{1,\rho}\leq\mathrm{e}^{(\lambda^{2}/2+L)t}\|u_{0}-v_{0}\|_{1,\rho}.$$

###### Proof of Proposition 3.1.

*Step 1.* We localize the two solutions and establish the integrability bounds needed for the comparison argument.

Fix $0<t\leq T$ and $\lambda>8a$. We may take $K\geq 2C$ and $m\geq 1$ in (H). Choose $\kappa>0$ sufficiently small that

$$8(a+m\kappa)\mathbin{+}2\kappa<\lambda.$$

For the two solutions $u,v$ in the proposition, define the coefficient differences by

$$A_{r}(x)=\sigma(r,x,u_{r}(x))-\sigma(r,x,v_{r}(x)),\qquad G_{r}(x)=b(r,x,u_{r}(x))-b(r,x,v_{r}(x)).$$

For each integer $n>|u_{0}|_{\kappa}\vee|v_{0}|_{\kappa}$, define the stopping time and the stopped coefficients by

$$\tau_{n}=T\wedge\inf\{r\geq 0:|u_{r}|_{\kappa}\vee|v_{r}|_{\kappa}\geq n\},\qquad(A^{n}_{r},G^{n}_{r})=\mathbf{1}_{\{r\leq\tau_{n}\}}(A_{r},G_{r}).$$

For $w=u,v$, define

$$w^{n}_{r}\coloneqq\begin{cases}w_{r},&0\leq r\leq\tau_{n},\\ P_{r-\tau_{n}}w_{\tau_{n}},&\tau_{n}<r\leq T.\end{cases}$$

Using the weak equation up to $\tau_{n}$ and the heat equation afterwards, we obtain the mild form

$$\displaystyle w^{n}_{r}(x) \displaystyle=(P_{r}w_{0})(x)+\int_{0}^{r\wedge\tau_{n}}\!\int_{\mathbb{R}}p_{r-q}(x-y)b(q,y,w^{n}_{q}(y))\,\mathop{}\!\mathrm{d}y\,\mathop{}\!\mathrm{d}q$$

$$\displaystyle+\int_{0}^{r\wedge\tau_{n}}\!\int_{\mathbb{R}}p_{r-q}(x-y)\sigma(q,y,w^{n}_{q}(y))\,W(\mathop{}\!\mathrm{d}q,\mathop{}\!\mathrm{d}y),\qquad 0\leq r\leq T.$$

Set $D^{n}\coloneqq u^{n}-v^{n}$. Subtracting the two mild equations and using $u^{n}=u$, $v^{n}=v$ up to $\tau_{n}$, we obtain

$$D^{n}_{r}=P_{r}(u_{0}-v_{0})+\int_{0}^{r}P_{r-\tau}G^{n}_{\tau}\mathop{}\!\mathrm{d}\tau+\mathcal{W}_{0,r}(A^{n}),\qquad 0\leq r\leq T.$$

By construction, almost surely for all $(r,x)\in[0,T]\times\mathbb{R}$, we have

$$\mathbf{1}_{\{r\leq\tau_{n}\}}D^{n}_{r}(x)=\mathbf{1}_{\{r\leq\tau_{n}\}}\bigl(u_{r}(x)-v_{r}(x)\bigr).$$

On $\{r\leq\tau_{n}\}$, we have $|u_{r}(x)|,\,|v_{r}(x)|\leq n\mathrm{e}^{\kappa|x|}$, so $1+|u_{r}(x)|+|v_{r}(x)|\leq(1+2n)\mathrm{e}^{\kappa|x|}$. Set

$$J_{n}(x)\coloneqq K(1+2n)^{m}\mathrm{e}^{(a+m\kappa)|x|}.$$

Using (H)(i), $K\geq 2C$ and $m\geq 1$, we obtain on this event

$$|A^{n}_{r}(x)|+|G^{n}_{r}(x)|\leq 2C(1+n\mathrm{e}^{\kappa|x|})\leq J_{n}(x).$$

On $\{r\leq\tau_{n},\ |D^{n}_{r}(x)|\leq 1\}$, applying (H)(iii) and (3.4), we obtain

$$\displaystyle|A^{n}_{r}(x)| \displaystyle\leq K\mathrm{e}^{a|x|}(1+|u_{r}(x)|+|v_{r}(x)|)^{m}|D^{n}_{r}(x)|^{\gamma}$$

$$\displaystyle\leq J_{n}(x)|D^{n}_{r}(x)|^{\gamma}.$$

Combining these estimates and using $A^{n}=G^{n}=0$ after $\tau_{n}$, we obtain almost surely for all $(r,x)\in[0,T]\times\mathbb{R}$

$$|A^{n}_{r}(x)|\leq J_{n}(x)\bigl(1\wedge|D^{n}_{r}(x)|^{\gamma}\bigr),\qquad|G^{n}_{r}(x)|\leq L|D^{n}_{r}(x)|,$$

where the second inequality follows from (H)(ii).

Using (3.5) and $\sqrt{1+x^{2}}\geq|x|$, we obtain

$$\displaystyle\rho(x)J_{n}(x)^{8}\mathrm{e}^{2\kappa|x|} \displaystyle=\mathrm{e}^{-\lambda\sqrt{1+x^{2}}}\bigl[K(1+2n)^{m}\mathrm{e}^{(a+m\kappa)|x|}\bigr]^{8}\mathrm{e}^{2\kappa|x|}$$

$$\displaystyle\leq K^{8}(1+2n)^{8m}\mathrm{e}^{-[\lambda-8(a+m\kappa)-2\kappa]|x|}.$$

By (3.2), $\lambda-8(a+m\kappa)-2\kappa>0$. Integrating this bound over $\mathbb{R}$ therefore gives

$$\int_{\mathbb{R}}\rho(x)J_{n}(x)^{8}\,\mathop{}\!\mathrm{d}x\leq\int_{\mathbb{R}}\rho(x)J_{n}(x)^{8}\mathrm{e}^{2\kappa|x|}\,\mathop{}\!\mathrm{d}x\leq\frac{2K^{8}(1+2n)^{8m}}{\lambda-8(a+m\kappa)-2\kappa}<\infty.$$

As $\rho\in L^{1}(\mathbb{R},\mathop{}\!\mathrm{d}x)$, we also have $\|J_{n}\|_{2,\rho}<\infty$. For $0\leq r\leq T$, applying Lemma 2.2 to the defining formula for $D^{n}$ gives

$$\displaystyle\|D^{n}_{r}\|_{2,\rho}^{2} \displaystyle=\bigl\|P_{r-(r\wedge\tau_{n})}(u_{r\wedge\tau_{n}}-v_{r\wedge\tau_{n}})\bigr\|_{2,\rho}^{2}$$

$$\displaystyle\leq\mathrm{e}^{cT}\|u_{r\wedge\tau_{n}}-v_{r\wedge\tau_{n}}\|_{2,\rho}^{2}$$

$$\displaystyle\leq 4n^{2}\mathrm{e}^{cT}\int_{\mathbb{R}}\rho(x)\mathrm{e}^{2\kappa|x|}\,\mathop{}\!\mathrm{d}x<\infty.$$

Here $2\kappa<\lambda$ by (3.2), and the final bound is deterministic and uniform in $r$. Using $|A^{n}|+|G^{n}|\leq J_{n}$, we also obtain

$$\displaystyle\|A^{n}_{r}\|_{2,\rho}^{2}+\|G^{n}_{r}\|_{2,\rho}^{2} \displaystyle=\int_{\mathbb{R}}\rho(x)\bigl(|A^{n}_{r}(x)|^{2}+|G^{n}_{r}(x)|^{2}\bigr)\,\mathop{}\!\mathrm{d}x$$

$$\displaystyle\leq\|J_{n}\|_{2,\rho}^{2}<\infty.$$

Taking expectations and then the supremum over $r\leq T$ in these bounds, we conclude that

$$\sup_{r\leq T}\mathbb{E}\big[\|A^{n}_{r}\|_{2,\rho}^{2}+\|G^{n}_{r}\|_{2,\rho}^{2}+\|D^{n}_{r}\|_{2,\rho}^{2}\big]<\infty.$$

*Step 2.* We construct the auxiliary processes and reduce the desired estimate to controlling the sum of the comparison errors.

Fix $n$. Put $h\coloneqq t/N$ and $t_{j}\coloneqq jh$. To construct the auxiliary processes with a bounded coefficient, define

$$\beta\coloneqq\begin{cases}A^{n}/D^{n},&D^{n}\neq 0,\\ 0,&D^{n}=0,\end{cases}\qquad\beta^{(h)}\coloneqq\begin{cases}-\tfrac{1}{2}h^{-1/4},&\beta<-\tfrac{1}{2}h^{-1/4},\\ \beta,&|\beta|\leq\tfrac{1}{2}h^{-1/4},\\ \tfrac{1}{2}h^{-1/4},&\beta>\tfrac{1}{2}h^{-1/4}.\end{cases}$$

For $j=0,\ldots,N-1$, consider the equation

$$Z^{j}_{r}=P_{r-t_{j}}D^{n}_{t_{j}}+\int_{t_{j}}^{r}P_{r-q}G^{n}_{q}\,\mathop{}\!\mathrm{d}q+\mathcal{W}_{t_{j},r}(\beta^{(h)}Z^{j}),\qquad t_{j}\leq r\leq t_{j+1}.$$

This is (2.1) with initial value $D^{n}_{t_{j}}$, drift $G^{n}$ and coefficient $\beta^{(h)}$. By (3.10), we have

$$\mathbb{E}\|D^{n}_{t_{j}}\|_{2,\rho}^{2}<\infty,\qquad\int_{t_{j}}^{t_{j+1}}\mathbb{E}\|G^{n}_{q}\|_{2,\rho}^{2}\,\mathop{}\!\mathrm{d}q\leq h\sup_{q\leq T}\mathbb{E}\|G^{n}_{q}\|_{2,\rho}^{2}<\infty.$$

Using these bounds and $|\beta^{(h)}|\leq\tfrac{1}{2}h^{-1/4}$, we apply Proposition 2.1 to obtain a unique predictable solution $Z^{j}$ satisfying

$$\sup_{t_{j}\leq r\leq t_{j+1}}\mathbb{E}\|Z^{j}_{r}\|_{2,\rho}^{2}<\infty,$$

and

$$\mathbb{E}\|Z^{j}_{t_{j+1}}\|_{1,\rho}\leq\mathrm{e}^{ch}\mathbb{E}\|D^{n}_{t_{j}}\|_{1,\rho}+\int_{t_{j}}^{t_{j+1}}\mathrm{e}^{c(t_{j+1}-q)}\mathbb{E}\|G^{n}_{q}\|_{1,\rho}\,\mathop{}\!\mathrm{d}q.$$

To compare $D^{n}$ with $Z^{j}$, set $R_{h}\coloneqq A^{n}-\beta^{(h)}D^{n}$ and $X_{r}\coloneqq D^{n}_{r}-Z^{j}_{r}$ for $t_{j}\leq r\leq t_{j+1}$. Restarting (3.3) at $t_{j}$ and subtracting the mild equation for $Z^{j}$, we cancel the initial and drift terms and obtain

$$X_{r}=\mathcal{W}_{t_{j},r}(\beta^{(h)}X+R_{h}),\qquad t_{j}\leq r\leq t_{j+1}.$$

To transfer the $L^{1}$ estimate to $D^{n}$, set

$$\varepsilon_{j}\coloneqq\mathbb{E}\|X_{t_{j+1}}\|_{1,\rho}.$$

Applying (3.12) and the second bound in (3.8), we obtain

$$\displaystyle\mathbb{E}\|D^{n}_{t_{j+1}}\|_{1,\rho} \displaystyle\leq\mathbb{E}\|Z^{j}_{t_{j+1}}\|_{1,\rho}+\varepsilon_{j}$$

$$\displaystyle\leq\mathrm{e}^{ch}\mathbb{E}\|D^{n}_{t_{j}}\|_{1,\rho}+L\int_{t_{j}}^{t_{j+1}}\mathrm{e}^{c(t_{j+1}-q)}\mathbb{E}\|D^{n}_{q}\|_{1,\rho}\,\mathop{}\!\mathrm{d}q+\varepsilon_{j}.$$

Multiplying by $\mathrm{e}^{-ct_{j+1}}$ and summing over $j$, we obtain

$$\mathrm{e}^{-ct}\mathbb{E}\|D^{n}_{t}\|_{1,\rho}\leq\|u_{0}-v_{0}\|_{1,\rho}+L\int_{0}^{t}\mathrm{e}^{-cq}\mathbb{E}\|D^{n}_{q}\|_{1,\rho}\,\mathop{}\!\mathrm{d}q+\sum_{j=0}^{N-1}\mathrm{e}^{-ct_{j+1}}\varepsilon_{j}.$$

For fixed $n$, the process $D^{n}$ and the constants $c,L$ do not depend on $N$. Thus, to obtain a Gronwall inequality, it suffices to prove

$$\sum_{j=0}^{N-1}\varepsilon_{j}\longrightarrow 0\qquad\text{as }N\to\infty.$$

*Step 3.* We next show that (3.15) holds and complete the proof.

On the truncation event $\{|\beta_{q}(x)|>\tfrac{1}{2}h^{-1/4}\}$, we have $D^{n}_{q}(x)\neq 0$ by the definition of $\beta_{q}(x)$. Since $0\leq 4\gamma-3\leq 1$, (3.6) and (3.8) give

$$|\beta|^{4\gamma}|A^{n}|=\left(\frac{|A^{n}|}{|D^{n}|^{\gamma}}\right)^{4}|A^{n}|^{4\gamma-3}\leq J_{n}(x)^{4}|A^{n}|^{4\gamma-3}\leq C_{n}J_{n}(x)^{4}\mathrm{e}^{\kappa|x|}.$$

Using the definitions of $\beta^{(h)}$ and $R_{h}$ and applying (3.16) in the last line, we obtain

$$\displaystyle h^{-\gamma}|R_{h}| \displaystyle=h^{-\gamma}|D^{n}|\,|\beta-\beta^{(h)}|$$

$$\displaystyle=h^{-\gamma}|D^{n}|\bigl(|\beta|-\tfrac{1}{2}h^{-1/4}\bigr)^{+}$$

$$\displaystyle\leq h^{-\gamma}|A^{n}|\mathbf{1}_{\{|\beta|>\frac{1}{2}h^{-1/4}\}}$$

$$\displaystyle\leq 2^{4\gamma}|\beta|^{4\gamma}|A^{n}|\mathbf{1}_{\{|\beta|>\frac{1}{2}h^{-1/4}\}}$$

$$\displaystyle\leq C_{n}J_{n}(x)^{4}\mathrm{e}^{\kappa|x|}\mathbf{1}_{\{|\beta|>\frac{1}{2}h^{-1/4}\}}.$$

To bound $\varepsilon_{j}$ on $I_{j}=[t_{j},t_{j+1}]$, we first square (3.17) to obtain

$$h^{-2\gamma}\mathbb{E}\|R_{h}(q)\|_{2,\rho}^{2}\leq C_{n}\,\mathbb{E}\int_{\mathbb{R}}\rho(x)J_{n}(x)^{8}\mathrm{e}^{2\kappa|x|}\mathbf{1}_{\{|\beta_{q}(x)|>\frac{1}{2}h^{-1/4}\}}\,\mathop{}\!\mathrm{d}x.$$

The indicator tends to zero pointwise as $h\downarrow 0$. By (3.9) and dominated convergence,

$$\sup_{0\leq q\leq t}\mathbb{E}\|R_{h}(q)\|_{2,\rho}^{2}=O(h^{2\gamma}),\qquad\int_{0}^{t}\mathbb{E}\|R_{h}(q)\|_{2,\rho}^{2}\,\mathop{}\!\mathrm{d}q=o(h^{2\gamma}).$$

Take $h$ small enough that $\mathrm{e}^{ch/2}\leq\sqrt{\pi}$. Applying (2.7) to (3.13) gives, for $r\in I_{j}$,

$$\displaystyle\mathbb{E}\|X_{r}\|_{2,\rho}^{2} \displaystyle\leq\int_{t_{j}}^{r}\frac{\mathrm{e}^{c(r-q)/2}}{2\sqrt{\pi(r-q)}}\,\mathbb{E}\|\beta_{q}^{(h)}X_{q}+R_{h}(q)\|_{2,\rho}^{2}\,\mathop{}\!\mathrm{d}q$$

$$\displaystyle\leq\int_{t_{j}}^{r}\frac{\mathbb{E}\|\beta_{q}^{(h)}X_{q}\|_{2,\rho}^{2}+\mathbb{E}\|R_{h}(q)\|_{2,\rho}^{2}}{\sqrt{r-q}}\,\mathop{}\!\mathrm{d}q$$

$$\displaystyle\leq\underbrace{\bigl(\tfrac{1}{2}h^{-1/4}\bigr)^{2}\int_{t_{j}}^{r}\frac{\mathop{}\!\mathrm{d}q}{\sqrt{r-q}}}_{=\,\frac{1}{2}\sqrt{(r-t_{j})/h}\,\leq\,1/2}\,\sup_{s\in I_{j}}\mathbb{E}\|X_{s}\|_{2,\rho}^{2}+\int_{t_{j}}^{r}\frac{\mathbb{E}\|R_{h}(q)\|_{2,\rho}^{2}}{\sqrt{r-q}}\,\mathop{}\!\mathrm{d}q,$$

where the last inequality uses $|\beta_{q}^{(h)}|\leq\tfrac{1}{2}h^{-1/4}$.

The supremum is finite by (3.10) and (3.11). Squaring the last integral and using symmetry gives

$$\displaystyle\left(\int_{t_{j}}^{r}\frac{\mathbb{E}\|R_{h}(q)\|_{2,\rho}^{2}}{\sqrt{r-q}}\,\mathop{}\!\mathrm{d}q\right)^{2}$$

$$\displaystyle=2\int_{t_{j}}^{r}\frac{\mathbb{E}\|R_{h}(q)\|_{2,\rho}^{2}}{\sqrt{r-q}}\,\underbrace{\int_{q}^{r}\frac{\mathbb{E}\|R_{h}(v)\|_{2,\rho}^{2}}{\sqrt{r-v}}\,\mathop{}\!\mathrm{d}v}_{\leq\,2\sqrt{r-q}\,\sup_{0\leq s\leq t}\mathbb{E}\|R_{h}(s)\|_{2,\rho}^{2}}\,\mathop{}\!\mathrm{d}q$$

$$\displaystyle\leq 4\left(\sup_{0\leq s\leq t}\mathbb{E}\|R_{h}(s)\|_{2,\rho}^{2}\right)\int_{I_{j}}\mathbb{E}\|R_{h}(q)\|_{2,\rho}^{2}\,\mathop{}\!\mathrm{d}q.$$

Taking the supremum over $r\in I_{j}$ in the estimate for $\mathbb{E}\|X_{r}\|_{2,\rho}^{2}$ and moving the first term to the left gives

$$\frac{1}{2}\sup_{r\in I_{j}}\mathbb{E}\|X_{r}\|_{2,\rho}^{2}\leq 2\left(\sup_{0\leq s\leq t}\mathbb{E}\|R_{h}(s)\|_{2,\rho}^{2}\int_{I_{j}}\mathbb{E}\|R_{h}(q)\|_{2,\rho}^{2}\,\mathop{}\!\mathrm{d}q\right)^{1/2}.$$

By Cauchy–Schwarz,

$$\varepsilon_{j}^{2}=\bigl(\mathbb{E}\|X_{t_{j+1}}\|_{1,\rho}\bigr)^{2}\leq\|\rho\|_{1}\,\mathbb{E}\|X_{t_{j+1}}\|_{2,\rho}^{2}.$$

Applying (3.19) gives

$$\varepsilon_{j}\leq 2\|\rho\|_{1}^{1/2}\left[\left(\sup_{0\leq s\leq t}\mathbb{E}\|R_{h}(s)\|_{2,\rho}^{2}\right)\int_{I_{j}}\mathbb{E}\|R_{h}(q)\|_{2,\rho}^{2}\,\mathop{}\!\mathrm{d}q\right]^{1/4}.$$

Summing over the $N=t/h$ intervals and using the concavity of $z\mapsto z^{1/4}$, we obtain

$$\displaystyle\sum_{j=0}^{N-1}\varepsilon_{j} \displaystyle\leq 2\|\rho\|_{1}^{1/2}\left(\sup_{0\leq s\leq t}\mathbb{E}\|R_{h}(s)\|_{2,\rho}^{2}\right)^{1/4}\sum_{j=0}^{N-1}\left(\int_{I_{j}}\mathbb{E}\|R_{h}(q)\|_{2,\rho}^{2}\,\mathop{}\!\mathrm{d}q\right)^{1/4}$$

$$\displaystyle\leq 2\|\rho\|_{1}^{1/2}\left(\sup_{0\leq s\leq t}\mathbb{E}\|R_{h}(s)\|_{2,\rho}^{2}\right)^{1/4}N\left(\frac{1}{N}\sum_{j=0}^{N-1}\int_{I_{j}}\mathbb{E}\|R_{h}(q)\|_{2,\rho}^{2}\,\mathop{}\!\mathrm{d}q\right)^{1/4}$$

$$\displaystyle=2\|\rho\|_{1}^{1/2}\left(\frac{t}{h}\right)^{3/4}\Biggl[\underbrace{\left(\sup_{0\leq s\leq t}\mathbb{E}\|R_{h}(s)\|_{2,\rho}^{2}\right)}_{O(h^{2\gamma})}\,\underbrace{\int_{0}^{t}\mathbb{E}\|R_{h}(q)\|_{2,\rho}^{2}\,\mathop{}\!\mathrm{d}q}_{o(h^{2\gamma})}\Biggr]^{1/4}=o\bigl(h^{\gamma-3/4}\bigr)$$

as $h\downarrow 0$, by (3.18).

Applying (3.20) in (3.14) and letting $N\to\infty$ with $n$ and $t$ fixed, we obtain

$$\mathrm{e}^{-ct}\mathbb{E}\|D^{n}_{t}\|_{1,\rho}\leq\|u_{0}-v_{0}\|_{1,\rho}+L\int_{0}^{t}\mathrm{e}^{-cq}\mathbb{E}\|D^{n}_{q}\|_{1,\rho}\,\mathop{}\!\mathrm{d}q,\qquad 0\leq t\leq T.$$

By (3.10), $r\mapsto\mathbb{E}\|D^{n}_{r}\|_{1,\rho}$ is bounded on $[0,T]$, so Gronwall’s inequality gives

$$\mathbb{E}\|D^{n}_{t}\|_{1,\rho}\leq\mathrm{e}^{(c+L)t}\|u_{0}-v_{0}\|_{1,\rho}.$$

Almost surely the paths are bounded in $|\cdot|_{\kappa}$ on $[0,T]$, so eventually $\tau_{n}=T$ and $D^{n}=u-v$ on $[0,T]$ by (3.4). Fatou’s lemma gives

$$\mathbb{E}\|u_{t}-v_{t}\|_{1,\rho}\leq\liminf_{n\to\infty}\mathbb{E}\|D^{n}_{t}\|_{1,\rho}\leq\mathrm{e}^{(c+L)t}\|u_{0}-v_{0}\|_{1,\rho}.$$

If $u_{0}=v_{0}$, spatial continuity gives equality for every $x$ at each rational time almost surely, and time continuity gives indistinguishability. ∎

## 4 Existence and uniqueness in law

First, we regularize the diffusion coefficient and construct approximate solutions by Picard iteration. Lemma 4.1 gives the convergence of the iteration and uniform moment bounds. Second, Lemma 4.2 proves weak existence. Finally, we establish Theorem 1.2 by combining weak existence from Lemma 4.2 with pathwise uniqueness from Proposition 3.1.

Let $\pi_{n}z=(-n)\vee(z\wedge n)$. Choose a smooth probability density $\varphi$ supported on $[-1,1]$. Set $\varphi_{n}(v):=n\varphi(nv)$ and put

$$\sigma_{n}(r,x,z):=\int_{\mathbb{R}}\varphi_{n}(v)\sigma(r,x,\pi_{n}(z-v))\mathop{}\!\mathrm{d}v.$$

Fix $u_{0}\in C_{\rm tem}$ and $T>0$. By (H)(i) and (iii), we have

$$|\sigma_{n}(r,x,z)|\leq C(2+|z|),\qquad|\partial_{z}\sigma_{n}(r,x,z)|\leq C(1+n)\|\varphi_{n}^{\prime}\|_{1}$$

and

$$\displaystyle\sup_{\begin{subarray}{c}r\leq T,~|x|,|z|\leq R\end{subarray}}|\sigma_{n}(r,x,z)-\sigma(r,x,z)|\leq K\mathrm{e}^{aR}(2+2R)^{m}n^{-\gamma},\quad n>R+1.$$

Let $W(\mathop{}\!\mathrm{d}s,\mathop{}\!\mathrm{d}u)$ be a space-time white noise with intensity $\mathop{}\!\mathrm{d}s\mathop{}\!\mathrm{d}u$.

###### Lemma 4.1.

For each $n\geq 1$, equation (1.1) with $\sigma$ replaced by $\sigma_{n}$ admits a predictable mild solution $u^{n}$ with initial condition $u_{0}$, driven by the given white noise $W$. Moreover, for each $T>0$, $\mu>0$ and $p>8$,

$$\sup_{n\geq 1,\,0\leq t\leq T,\,x\in\mathbb{R}}\mathrm{e}^{-2\mu|x|}\|u^{n}_{t}(x)\|_{L^{p}(\Omega)}^{2}<\infty.$$

###### Proof.

Fix $p>8$ and $\mu>0$. For each $n$, set $V_{n}^{0}(t,x)=P_{t}u_{0}(x)$, with $P_{0}u_{0}=u_{0}$. For $j\geq 0$, set $V_{n}^{j+1}(0,x)=u_{0}(x)$. For $0<t\leq T$, define

$$\displaystyle V_{n}^{j+1}(t,x) \displaystyle:=P_{t}u_{0}(x)+\int_{0}^{t}\int_{\mathbb{R}}p_{t-v}(x-y)b(v,y,V_{n}^{j}(v,y))\,\mathop{}\!\mathrm{d}y\,\mathop{}\!\mathrm{d}v$$

$$\displaystyle+\int_{0}^{t}\int_{\mathbb{R}}p_{t-v}(x-y)\sigma_{n}(v,y,V_{n}^{j}(v,y))\,W(\mathop{}\!\mathrm{d}v,\mathop{}\!\mathrm{d}y).$$

Let

$$D_{n,j}(t)=\sup_{x}\mathrm{e}^{-2\mu|x|}\|V_{n}^{j+1}(t,x)-V_{n}^{j}(t,x)\|_{L^{p}(\Omega)}^{2}.$$

Let $L_{n}=C(1+n)\|\varphi_{n}^{\prime}\|_{1}$. For $j\geq 1$, define the coefficient differences

$$\displaystyle\Delta b_{v}(y) \displaystyle=b(v,y,V_{n}^{j}(v,y))-b(v,y,V_{n}^{j-1}(v,y)),$$

$$\displaystyle\Delta\sigma_{v}(y) \displaystyle=\sigma_{n}(v,y,V_{n}^{j}(v,y))-\sigma_{n}(v,y,V_{n}^{j-1}(v,y)).$$

It follows from (H)(ii) and (4.1) that

$$\displaystyle\|\Delta b_{v}(y)\|_{L^{p}(\Omega)} \displaystyle\leq L\|V_{n}^{j}(v,y)-V_{n}^{j-1}(v,y)\|_{L^{p}(\Omega)}\leq L\mathrm{e}^{\mu|y|}D_{n,j-1}(v)^{1/2},$$

$$\displaystyle\|\Delta\sigma_{v}(y)\|_{L^{p}(\Omega)} \displaystyle\leq L_{n}\mathrm{e}^{\mu|y|}D_{n,j-1}(v)^{1/2}.$$

By (4.3),

$$V_{n}^{j+1}(t,x)-V_{n}^{j}(t,x)=I_{t}(x)+J_{t}(x),$$

where

$$\displaystyle I_{t}(x) \displaystyle=\int_{0}^{t}\int_{\mathbb{R}}p_{t-v}(x-y)\Delta b_{v}(y)\mathop{}\!\mathrm{d}y\,\mathop{}\!\mathrm{d}v,$$

$$\displaystyle J_{t}(x) \displaystyle=\int_{0}^{t}\int_{\mathbb{R}}p_{t-v}(x-y)\Delta\sigma_{v}(y)W(\mathop{}\!\mathrm{d}v,\mathop{}\!\mathrm{d}y).$$

Observe that there is a constant $\tilde{C}_{T}>0$ such that

$$\|\mathrm{e}^{\mu|\cdot|}p_{s}\|_{1}+s^{1/2}\|\mathrm{e}^{\mu|\cdot|}p_{s}\|_{2}^{2}\leq\tilde{C}_{T},\qquad 0<s\leq T.$$

Then Minkowski’s inequality and Cauchy-Schwarz’s inequality give

$$\mathrm{e}^{-\mu|x|}\|I_{t}(x)\|_{L^{p}(\Omega)}\leq L\int_{0}^{t}\|\mathrm{e}^{\mu|\cdot|}p_{t-v}\|_{1}D_{n,j-1}(v)^{1/2}\mathop{}\!\mathrm{d}v\leq L\tilde{C}_{T}T^{1/2}\Big[\int_{0}^{t}D_{n,j-1}(v)\mathop{}\!\mathrm{d}v\Big]^{1/2}.$$

Applying the Burkholder–Davis–Gundy inequality and then Minkowski’s inequality one obtains

$$\displaystyle\mathrm{e}^{-2\mu|x|}\|J_{t}(x)\|_{L^{p}(\Omega)}^{2} \displaystyle\leq C_{p}\mathrm{e}^{-2\mu|x|}\left\|\int_{0}^{t}\int_{\mathbb{R}}p_{t-v}(x-y)^{2}|\Delta\sigma_{v}(y)|^{2}\,\mathrm{d}y\,\mathrm{d}v\right\|_{L^{p/2}(\Omega)}$$

$$\displaystyle\leq C_{p}\mathrm{e}^{-2\mu|x|}\int_{0}^{t}\int_{\mathbb{R}}p_{t-v}(x-y)^{2}\|\Delta\sigma_{v}(y)\|_{L^{p}(\Omega)}^{2}\mathop{}\!\mathrm{d}y\,\mathop{}\!\mathrm{d}v$$

$$\displaystyle\leq C_{p}L_{n}^{2}\int_{0}^{t}\|\mathrm{e}^{\mu|\cdot|}p_{t-v}\|_{2}^{2}D_{n,j-1}(v)\mathop{}\!\mathrm{d}v$$

$$\displaystyle\leq C_{p}L_{n}^{2}\tilde{C}_{T}\int_{0}^{t}(t-v)^{-1/2}D_{n,j-1}(v)\mathop{}\!\mathrm{d}v$$

for some constant $C_{p}>0$. Combining (4.5) and (4.6) gives, for some $C_{n}$ independent of $j$ and $t$,

$$D_{n,j}(t)\leq C_{n}\int_{0}^{t}\bigl(1+(t-v)^{-1/2}\bigr)D_{n,j-1}(v)\mathop{}\!\mathrm{d}v,\qquad j\geq 1,\quad 0\leq t\leq T.$$

Let $n\geq 1$ be fixed. Define

$$\|X\|_{\beta,T}:=\sup_{0\leq t\leq T,\,x\in\mathbb{R}}\mathrm{e}^{-\beta t/2-\mu|x|}\|X(t,x)\|_{L^{p}(\Omega)}.$$

Multiplying (4.7) by $\mathrm{e}^{-\beta t}$ and taking the supremum gives

$$\|V_{n}^{j+1}-V_{n}^{j}\|_{\beta,T}^{2}\leq q\,\|V_{n}^{j}-V_{n}^{j-1}\|_{\beta,T}^{2},\qquad q=C_{n}\int_{0}^{\infty}\mathrm{e}^{-\beta s}(1+s^{-1/2})\,\mathop{}\!\mathrm{d}s=C_{n}(\beta^{-1}+\sqrt{\pi/\beta}).$$

Choose $\beta$ so that $q<1$. The linear growth bounds and $|P_{v}u_{0}(y)|\leq\tilde{C}_{T}|u_{0}|_{\mu}\mathrm{e}^{\mu|y|}$ give $\|V_{n}^{1}-V_{n}^{0}\|_{\beta,T}<\infty$ by the same convolution estimates. Thus the successive differences are summable in $\|\cdot\|_{\beta,T}$ and absolutely summable almost surely at each $(t,x)$. Their pointwise sum, added to $V_{n}^{0}$ and defined as zero where the series diverges, gives a predictable field $u^{n}$ with $\|V_{n}^{j}-u^{n}\|_{\beta,T}\to 0$. Applying (4.5) and (4.6) to the coefficient differences between $V_{n}^{j}$ and $u^{n}$ shows that both convolutions in (4.3) converge in $L^{p}(\Omega)$. Hence $u^{n}$ satisfies the mild equation with coefficients $(b,\sigma_{n})$. The recursion uses the same noise on each finite horizon, so its limits on overlapping horizons agree and define $u^{n}$ on $\mathbb{R}_{+}$.

Set $M_{n}(t)=\sup_{x}\mathrm{e}^{-2\mu|x|}\|u^{n}(t,x)\|_{L^{p}(\Omega)}^{2}$. By (H)(i) and (4.1), there is a constant $C_{1}>0$ independent of $n$ such that

$$\mathrm{e}^{-\mu|y|}\max\!\left\{\|b(v,y,u^{n}(v,y))\|_{L^{p}(\Omega)},\|\sigma_{n}(v,y,u^{n}(v,y))\|_{L^{p}(\Omega)}\right\}\leq C_{1}(2+M_{n}(v)^{1/2}).$$

Then, by the estimates in (4.5) and (4.6), the mild equation gives

$$M_{n}(t)\leq C_{3}+C_{3}\int_{0}^{t}\bigl(1+(t-v)^{-1/2}\bigr)M_{n}(v)\mathop{}\!\mathrm{d}v$$

for a constant $C_{3}>0$ independent of $n$. Put $B_{n}=\sup_{0\leq t\leq T}\mathrm{e}^{-\theta t}M_{n}(t)$, which is finite for each $n$ by Picard convergence. Multiplying (4.8) by $\mathrm{e}^{-\theta t}$ and taking the supremum gives

$$B_{n}\leq C_{3}+C_{3}(\theta^{-1}+\sqrt{\pi}\,\theta^{-1/2})B_{n}.$$

Choose one $\theta>0$ so that the coefficient of $B_{n}$ is at most $1/2$. Then (4.2) follows. ∎

###### Lemma 4.2 (Weak existence).

Assume (H). Then, for every deterministic $u_{0}\in C_{\rm tem}$, there is a filtered probability space carrying a space-time white noise $W$ and a weak solution $u$ with initial function $u_{0}$ in the sense of Definition 1.1.

###### Proof.

Let $u^{n}$ be the approximate solutions from Lemma 4.1. The proof has two steps. First, we use the Kolmogorov–Chentsov theorem for continuous modifications and its tightness corollary for local tightness [4, Theorem 3.23 and Corollary 16.9], then use a spatial tail estimate to obtain tightness in $C(\mathbb{R}_{+};C_{\rm tem})$. Second, we take a joint limit of the approximate solutions and the Brownian coordinates of the noise. We pass the martingale and covariation identities to the limit to recover the Walsh integral in the original equation. This is the approximation strategy of [8, proof of Theorem 1.1].

*Step 1.* The estimates below hold for every choice of $\mu>0$; we may therefore choose the weight parameter separately for each seminorm of $C_{\rm tem}$. Fix $p>8$ and $T>0$, and write $Y^{n}_{t}=u^{n}_{t}-P_{t}u_{0}$. The constant $\widehat{C}$ below is uniform in $n,j$ and the space-time variables. It may depend on $p,T,\mu$, $|u_{0}|_{\mu}$ and the coefficient bounds. By (4.2), (H)(i) and (4.1),

$$\|b(v,z,u^{n}_{v}(z))\|_{L^{p}(\Omega)}+\|\sigma_{n}(v,z,u^{n}_{v}(z))\|_{L^{p}(\Omega)}\leq\widehat{C}\mathrm{e}^{\mu|z|},\qquad v\leq T.$$

For $i=0,1,2$, $q=1,2$, the Gaussian kernel satisfies

$$\|\mathrm{e}^{\mu|\cdot|}\partial_{x}^{i}p_{a}\|_{q}\leq\widehat{C}a^{-i/2-(1-1/q)/2},\qquad 0<a\leq T.$$

For $j\in\mathbb{Z}$, fix $x,y\in[j,j+1]$, put $d=|x-y|$, and take $0\leq s<t\leq T$ with $\ell=t-s$. The triangle inequality for the exponential weight and the spatial derivative estimate give

$$\|\mathrm{e}^{\mu|\cdot|}(p_{a}(\cdot+x-y)-p_{a})\|_{q}\leq\widehat{C}a^{-(1-1/q)/2}\min\{1,d/\sqrt{a}\}.$$

Similarly, $\partial_{a}p_{a}=\tfrac{1}{2}\partial_{xx}p_{a}$ gives

$$\|\mathrm{e}^{\mu|\cdot|}(p_{a+\ell}-p_{a})\|_{q}\leq\widehat{C}a^{-(1-1/q)/2}\min\{1,\ell/a\},\qquad a+\ell\leq T.$$

The same estimates as in (4.5) and (4.6) give

$$\displaystyle\|Y^{n}_{t}(x)-Y^{n}_{s}(y)\|_{L^{p}(\Omega)}$$

$$\displaystyle\leq C_{1}\mathrm{e}^{\mu|j|}\left[d+\ell(2+\log(T/\ell))\right.$$

$$\displaystyle\qquad\left.+\left(\int_{0}^{T}a^{-1/2}\min\{1,d^{2}/a\}\mathop{}\!\mathrm{d}a\right)^{1/2}+\left(\int_{0}^{T}a^{-1/2}\min\{1,\ell^{2}/a^{2}\}\mathop{}\!\mathrm{d}a+2\sqrt{\ell}\right)^{1/2}\right]$$

$$\displaystyle\leq C_{2}\mathrm{e}^{\mu|j|}(d^{1/2}+\ell^{1/4})$$

for some constants $C_{1},C_{2}>0$ independent of $n$. On $Q_{j}=[0,T]\times[j,j+1]$, the increment estimate reads

$$\mathbb{E}|Y^{n}(z)-Y^{n}(z^{\prime})|^{p}\leq C_{3}\mathrm{e}^{p\mu|j|}|z-z^{\prime}|^{p/4},\qquad z,z^{\prime}\in Q_{j},$$

for some constant $C_{3}>0$ independent of $n$ and $j$. For $0<\alpha<1$, let $C^{\alpha}(Q_{j})$ be the space of functions $f:Q_{j}\to\mathbb{R}$ with finite norm

$$\|f\|_{C^{\alpha}(Q_{j})}\coloneqq\sup_{z\in Q_{j}}|f(z)|+\sup_{\begin{subarray}{c}z,z^{\prime}\in Q_{j}\\ z\neq z^{\prime}\end{subarray}}\frac{|f(z)-f(z^{\prime})|}{|z-z^{\prime}|^{\alpha}},$$

where $|z-z^{\prime}|$ is the Euclidean distance. By the dyadic estimate in the proof of [4, Theorem 3.23] and $Y^{n}(0,j)=0$, $(t,x)\mapsto Y^{n}_{t}(x)$ has a continuous modification for each $n$, and

$$\mathbb{E}\|Y^{n}\|_{C^{\alpha}(Q_{j})}^{p}\leq C_{\alpha}\mathrm{e}^{p\mu|j|},\qquad 0<\alpha<\frac{1}{4}-\frac{2}{p},$$

for some constant $C_{\alpha}>0$ independent of $n$ and $j$. By [4, Corollary 16.9], the laws of $Y^{n}|_{Q_{j}}$ are tight in $C(Q_{j})$.

For $\lambda>\mu$, let $H^{n}_{R}=\sup_{|j|>R,\,(t,x)\in Q_{j}}\mathrm{e}^{-\lambda|x|}|Y^{n}_{t}(x)|$. Since $|x|\geq|j|-1$ on $Q_{j}$, the union bound, Markov’s inequality and (4.10) give

$$\mathbb{P}(H^{n}_{R}>\delta)\leq\delta^{-p}\sum_{|j|>R}\mathrm{e}^{-p\lambda(|j|-1)}\mathbb{E}\|Y^{n}\|_{C^{\alpha}(Q_{j})}^{p}\leq C_{\alpha}\mathrm{e}^{p\lambda}\delta^{-p}\sum_{|j|>R}\mathrm{e}^{-p(\lambda-\mu)|j|}\longrightarrow 0$$

uniformly in $n$ as $R\to\infty$. For each $n$, $H^{n}_{R}$ decreases in $R$, so the above probability bound implies $H^{n}_{R}\downarrow 0$ almost surely. For $t,s\in[0,T]$ and integers $R\geq 1$,

$$|Y^{n}_{t}-Y^{n}_{s}|_{\lambda}\leq\sup_{|x|\leq R+1}|Y^{n}_{t}(x)-Y^{n}_{s}(x)|+2H^{n}_{R}.$$

The first term of (4.12) tends to zero as $s\to t$ by local continuity. Letting $R\to\infty$ in (4.12) proves continuity in $|\cdot|_{\lambda}$. Taking $T=m$ and $\lambda=1/k$ for $m,k\geq 1$, with $\mu<1/k$, gives $Y^{n}\in C(\mathbb{R}_{+};C_{\rm tem})$ almost surely, and hence the same for $u^{n}=Y^{n}+P_{\cdot}u_{0}$.

Local tightness on $K_{R}=[0,m]\times[-R,R]$, together with (4.11) and the Arzelà–Ascoli theorem [9, Theorem 7.25], gives tightness of $\{Y^{n}\}_{n\geq 1}$ on $[0,m]$ in the norm $|\cdot|_{1/k}$. A diagonal argument over $m,k\in\mathbb{N}$ then gives tightness of $(Y^{n})$, and hence of $(u^{n})$, in the Polish space $C(\mathbb{R}_{+};C_{\rm tem})$.

*Step 2.* Let $(e_{k})_{k\geq 1}$ be a real orthonormal basis of $L^{2}(\mathbb{R},\mathop{}\!\mathrm{d}x)$ and set $B_{t}^{k}:=W(1_{[0,t]}e_{k})$. The joint laws of $(u^{n},(B^{k})_{k\geq 1})$ are tight in $C(\mathbb{R}_{+};C_{\rm tem})\times C(\mathbb{R}_{+};\mathbb{R})^{\mathbb{N}}$, since the law of the Brownian coordinates is fixed. By the Skorokhod representation theorem, after taking a subsequence and changing probability space, we may assume that $(u^{n},(B^{n,k})_{k\geq 1})\to(u,(B^{k})_{k\geq 1})$ almost surely. For $\phi\in C_{c}^{\infty}(\mathbb{R})$, define

$$\displaystyle M_{t}^{\phi} \displaystyle:=\langle u_{t}-u_{0},\phi\rangle-\int_{0}^{t}\left[\tfrac{1}{2}\langle u_{v},\phi^{\prime\prime}\rangle+\langle b(v,\cdot,u_{v}),\phi\rangle\right]\mathop{}\!\mathrm{d}v,$$

$$\displaystyle g_{v}(x) \displaystyle:=\phi(x)\sigma(v,x,u_{v}(x)).$$

Define $M^{n,\phi}$ and $g^{n}$ by the same formulas with $(u,\sigma)$ replaced by $(u^{n},\sigma_{n})$. Write $W^{n}$ for the white noise represented by $(B^{n,k})_{k\geq 1}$ in the filtration of the $n$th pair. The martingale identities below hold for each represented pair because they depend only on its joint law. Testing the mild equation for $u^{n}$ against $\phi$ (see [10, Theorem 2.1]) gives

$$M_{t}^{n,\phi}=\int_{0}^{t}\int_{\mathbb{R}}g_{v}^{n}(x)\,W^{n}(\mathop{}\!\mathrm{d}v,\mathop{}\!\mathrm{d}x).$$

It follows that

$$[B^{n,i},B^{n,k}]_{t}=\mathbf{1}_{\{i=k\}}t,\qquad[M^{n,\phi}]_{t}=\int_{0}^{t}\|g_{v}^{n}\|_{2}^{2}\,\mathop{}\!\mathrm{d}v,\qquad[M^{n,\phi},B^{n,k}]_{t}=\int_{0}^{t}\langle g_{v}^{n},e_{k}\rangle\,\mathop{}\!\mathrm{d}v.$$

The locally uniform convergence $u^{n}\to u$, the local convergence $\sigma_{n}\to\sigma$, and (H)(ii)–(iii) imply $\sup_{t\leq T}|M_{t}^{n,\phi}-M_{t}^{\phi}|\to 0$ and $\int_{0}^{T}\|g_{v}^{n}-g_{v}\|_{2}^{2}\,\mathop{}\!\mathrm{d}v\to 0$ as $n\to\infty$ almost surely. Test increments of the martingales and their compensated products, such as $M^{n,\phi}_{t}B^{n,k}_{t}-\int_{0}^{t}\langle g_{v}^{n},e_{k}\rangle\,\mathop{}\!\mathrm{d}v$, against bounded continuous functions of the joint past. At each fixed time, (4.2) and the Brownian moment bounds give uniform integrability. Passing to the limit shows that $M^{\phi}$ and the $B^{k}$ are continuous martingales in the joint filtration, with $[B^{i},B^{k}]_{t}=\mathbf{1}_{\{i=k\}}t$. Hence $[M^{\phi}]_{t}=\int_{0}^{t}\|g_{v}\|_{2}^{2}\,\mathop{}\!\mathrm{d}v$ and $[M^{\phi},B^{k}]_{t}=\int_{0}^{t}\langle g_{v},e_{k}\rangle\,\mathop{}\!\mathrm{d}v$. Lévy’s characterization makes the $B^{k}$ independent Brownian motions in this filtration. They define a space-time white noise $W$ on the basis $(e_{k})_{k\geq 1}$. By the bracket identities and Parseval’s identity,

$$\mathbb{E}\left|M_{t}^{\phi}-\sum_{k=1}^{l}\int_{0}^{t}\langle g_{v},e_{k}\rangle\,\mathop{}\!\mathrm{d}B_{v}^{k}\right|^{2}=\mathbb{E}\int_{0}^{t}\left(\|g_{v}\|_{2}^{2}-\sum_{k=1}^{l}|\langle g_{v},e_{k}\rangle|^{2}\right)\mathop{}\!\mathrm{d}v\longrightarrow 0$$

as $l\to\infty$. Hence

$$M_{t}^{\phi}=\int_{0}^{t}\int_{\mathbb{R}}\phi(x)\sigma(v,x,u_{v}(x))\,W(\mathop{}\!\mathrm{d}v,\mathop{}\!\mathrm{d}x).$$

Thus $u$ is a weak solution to (1.1). ∎

###### Proof of Theorem 1.2.

Lemma 4.2 supplies a weak solution, while Proposition 3.1 gives pathwise uniqueness for solutions driven by the same white noise in the same filtration. For each $t$, the noise increments after $t$ are independent of the solution and the noise up to $t$, so the solution is temporally compatible with the noise. Kurtz’s Yamada–Watanabe theorem for stochastic models [6, Theorem 1.5 and Lemma 2.10] then yields a solution measurable with respect to the prescribed noise (and hence adapted to its natural filtration by [6, Proposition 2.13]), together with uniqueness of the joint law of the solution and its driving noise. ∎
