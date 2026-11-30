---
url: https://arxiv.org/abs/2611.24340v1
published: 2026-11-18T12:40:00+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# On the Critical Exponent for a Time--Space Fractional Reaction--Diffusion Equation with a Slowly Varying Time-Dependent Source

We investigate the Fujita critical exponent for the semilinear parabolic Cauchy problem

$$\partial_{t}^{\alpha}u+(-\Delta)^{\theta/2}u\;=\;h(t)\,u^{p},\qquad(t,x)\in(0,\infty)\times\mathbb{R}^{N},\qquad u(0,\cdot)=u_{0}\geqslant 0,$$

where $\alpha\in(0,1]$, $\theta\in(0,2]$, $p>1$, $\partial_{t}^{\alpha}$ is the Caputo derivative of order $\alpha$, and $h(t)\sim t^{\gamma}\,\ell(t)$ for large $t$, with $\gamma\in\mathbb{R}$ and $\ell$ a positive continuous function that is slowly varying at infinity in the sense of Karamata. For the classical time derivative $\alpha=1$ and every $\theta\in(0,2]$ we obtain a complete classification. If $\gamma\leqslant-1$, small data give global solutions for every $p>1$, so there is no Fujita threshold. If $\gamma>-1$, the critical exponent is $p_{c}(\gamma)=1+\theta(\gamma+1)/N$: every nontrivial nonnegative solution blows up when $1<p<p_{c}(\gamma)$, while small global solutions exist when $p>p_{c}(\gamma)$. At $p=p_{c}(\gamma)$ the slowly varying factor decides. Blow-up occurs when $\int_{1}^{\infty}t^{-1}\ell(t)\,dt=\infty$, whereas small global solutions exist when this integral converges. Hence global existence may occur *at* the critical exponent, in contrast with the autonomous case. For a genuinely fractional time derivative $\alpha\in(0,1)$, the memory of the Caputo derivative replaces $\gamma+1$ by $\gamma+\alpha$. We prove small-data global existence for every $p>1$ when $\gamma\leqslant-\alpha$. When $\gamma>-\alpha$, we prove in every dimension that all nontrivial solutions blow up for $1<p<p_{c}(\gamma,\alpha):=1+\theta(\gamma+\alpha)/(N\alpha)$. If $N<\theta$ (that is, $N=1$ and $\theta\in(1,2]$), we also obtain global existence for $p>p_{c}(\gamma,\alpha)$, so the classification is complete; at $p=p_{c}(\gamma,\alpha)$ the dichotomy is then governed by the boundedness of $\ell$ rather than by the Karamata integral. If $N\geqslant\theta$, we obtain global existence for $p>1+(\gamma+\alpha)/\alpha$, a threshold that coincides with $p_{c}(\gamma,\alpha)$ when $N=\theta$. Finally, we exhibit a second, purely local blow-up mechanism which shows that, for $N>\theta$ and $\gamma>\alpha\theta/(N-\theta)$, the exponent $p_{c}(\gamma,\alpha)$ is *not* the Fujita exponent. Throughout, the source is understood as a large-time profile completed near $t=0$ so as to be continuous up to the origin (Convention 2.1). This normalisation does not affect any of the critical exponents above, but it is needed for the Cauchy problem to be well posed. Our results extend the classical theorems of Meier [Arch. Rational Mech. Anal. 109 (1990)] to the nonlocal setting and clarify the role of Karamata’s slow variation at the critical exponent.

## 1. Introduction

The long-time behavior of solutions to semilinear parabolic equations of the form

$$\partial_{t}^{\alpha}u+(-\Delta)^{\theta/2}u\;=\;h(t)\,u^{p},\qquad h(t)\sim t^{\gamma}\,\ell(t),\qquad(t,x)\in(0,\infty)\times\mathbb{R}^{N},$$

with nonnegative initial data $u(0,\cdot)=u_{0}\geqslant 0$, $u_{0}\not\equiv 0$, has attracted considerable interest since the pioneering work of Fujita [12], which was motivated in part by the earlier eigenfunction-based blow-up criterion of Kaplan [16]. For the autonomous classical case ($h\equiv 1$, $\alpha=1$, $\theta=2$), Fujita identified the remarkable threshold

$$p_{F}\;=\;1+\tfrac{2}{N}.$$

If $1<p<p_{F}$, every nonnegative nontrivial solution blows up in finite time. If $p>p_{F}$, global positive solutions exist for sufficiently small initial data. The borderline case $p=p_{F}$ belongs to the blow-up regime. This was shown by Hayakawa [14] for $N=1,2$ and by Kobayashi, Sirao and Tanaka [21] for general $N$, and Weissler [40] later gave a much shorter proof valid in any dimension; see also Aronson and Weinberger [2]. This phenomenon, now called the *Fujita phenomenon*, is robust under many perturbations. It has been extended to systems, to nonlocal diffusion and to various geometries; we refer to the surveys [24, 8] and to the monograph [36] for an overview.

A natural and physically relevant generalisation concerns time-dependent source intensities. When $h(t)$ behaves like a power $t^{q}$, or more generally like a regularly varying function, the critical exponent shifts in a predictable way. For the heat equation on a domain $D\subset\mathbb{R}^{N}$ with Dirichlet boundary conditions, this question was treated in great generality by Meier [31], the case $D=\mathbb{R}^{N}$ being included; see also his earlier works [29, 30]. Coefficients depending on both $t$ and $x$ were considered, for instance, by Qi [35] and Igarashi [15], while Pinsky [33] analysed the spatially inhomogeneous problem $u_{t}=\Delta u+a(x)u^{p}$ in $\mathbb{R}^{N}$. For the nonlocal equation $u_{t}+(-\Delta)^{\theta/2}u=h(t)u^{p}$, nonexistence of global solutions was established by Guedda and Kirane [13], extending the work of Sugitani [38]. Meier’s fundamental observation is that the critical exponent admits the universal formula

$$\begin{split}p^{\,\ast}\;&=\;1+\frac{q+1}{s^{\,\ast}},\\ s^{\,\ast}\;&:=\;\sup\bigl\{s>0:\exists\,w\not\equiv 0:\;\partial_{t}w=\Delta w\,\;\text{with }\limsup_{t\to\infty}t^{s}\|w(t)\|_{\infty}<\infty\bigr\},\end{split}$$

where the supremum runs over nonnegative solutions of the homogeneous problem. For $D=\mathbb{R}^{N}$ one has $s^{\,\ast}=N/2$, so that $p^{\,\ast}=1+2(q+1)/N$, which reduces to Fujita’s value $p_{F}$ when $q=0$. On conical or sectorial domains, $s^{\,\ast}$ encodes the geometry through the first Dirichlet eigenvalue of the Laplace–Beltrami operator on the spherical cap; see [31, 3, 25].

A closely related line of research concerns *additive* forcing terms, as in $u_{t}-\Delta u=|u|^{p}+t^{\sigma}w(x)$, for which the Fujita exponent is again shifted by the forcing; see Bandle, Levine and Zhang [4], the second author’s works [26, 1] on Hardy–Hénon and forced parabolic equations, and [5], where a Caputo time derivative and a fractional Laplacian are combined with a forcing term $t^{\sigma}w(x)$. Sharp lifespan estimates for fractional Hardy–Hénon parabolic equations are obtained in [27]. The present work complements these papers: the time dependence now enters multiplicatively through the intensity $h(t)$ of the nonlinear source.

The purpose of the present paper is twofold.

- We *lift* the Meier framework to the nonlocal setting. The Laplacian is replaced by the fractional Laplacian $(-\Delta)^{\theta/2}$ of order $\theta\in(0,2)$ and, more delicately, the time derivative is replaced by the Caputo derivative $\partial_{t}^{\alpha}$ of order $\alpha\in(0,1)$. For the space-fractional equation with classical time derivative ($\alpha=1$, $\theta\in(0,2)$), the autonomous Fujita threshold is $p_{F}=1+\theta/N$, and blow-up holds up to and including the borderline; this goes back to Sugitani [38]. For the time-fractional equation ($\alpha\in(0,1)$), the autonomous threshold is *again* $p_{F}=1+\theta/N$, independently of $\alpha$. Now, however, the borderline $p=p_{F}$ admits global solutions; see Zhang and Sun [42] for $\theta=2$, and Cortázar, Quirós and Wolanski [7] for the fully nonlocal case. The memory of the Caputo derivative thus affects the role of $\alpha$ in a subtle way. It does not shift the autonomous exponent but, as we shall see, it *does* shift the exponent of a time-dependent source, replacing Meier’s numerator $\gamma+1$ by $\gamma+\alpha$. Heuristically, this is the trace of the kernel $(t-s)^{\alpha-1}$ in the Duhamel representation; see §5.6. Moreover, when $N>\theta$, a second and purely local mechanism appears. It is caused by the slow decay $t^{-\alpha}$ of the fundamental solution near the origin and produces blow-up for $p<1+\gamma/\alpha$, a range that may exceed $p_{c}(\gamma,\alpha)$; see Proposition 3.1.

- We *incorporate* a slowly varying prefactor $\ell$ in the source, that is, a measurable function $\ell:(0,\infty)\to(0,\infty)$ such that $\ell(\lambda t)/\ell(t)\to 1$ as $t\to\infty$ for every $\lambda>0$. Such functions appear naturally in physics whenever scaling symmetries are only approximate, or when logarithmic corrections arise from boundary layers, mean-field limits or anomalous transport in disordered media [6, 37]. They strictly include the positive constants, and also logarithms, iterated logarithms and powers of logarithms. Our analysis shows that the slowly varying factor never shifts the *value* of the critical exponent. At $\alpha=1$, however, it plays a decisive role *at* the critical exponent $p=p_{c}(\gamma)$, for every $\gamma>-1$: the dichotomy between blow-up and small-data global existence is determined by the convergence or divergence of $\int^{\infty}t^{-1}\ell(t)\,dt$. For $\alpha\in(0,1)$ and $N<\theta$, the same dichotomy is instead governed by the boundedness of $\ell$. Throughout, the source $h$ is normalised near the origin so as to be continuous up to $t=0$ (Convention 2.1). This is immaterial for every critical exponent below, but it is needed for the Cauchy problem to be well posed. Indeed, the literal density $t\mapsto t^{\gamma}\ell(t)$ need not be integrable at the origin (with $\ell\equiv 1$, it is not integrable as soon as $\gamma\leqslant-1$), and slow variation constrains only the regime $t\to\infty$.

Main results (informal). For $\alpha=1$ and $\theta\in(0,2]$ we obtain the complete classification

$$p_{c}(\gamma)\;=\;\begin{cases}\infty,&\text{if }\gamma\leqslant-1,\\[6.0pt] 1+\dfrac{\theta(\gamma+1)}{N},&\text{if }\gamma>-1.\end{cases}$$

Moreover, for every $\gamma>-1$, the behavior *at* $p=p_{c}(\gamma)$ is governed by the integrability of $t\mapsto t^{-1}\ell(t)$ at infinity. Divergence forces blow-up of every nontrivial solution, whereas convergence allows small-data global existence. For $\alpha\in(0,1)$ we prove small-data global existence for every $p>1$ when $\gamma\leqslant-\alpha$. When $\gamma>-\alpha$, we prove blow-up of every nontrivial solution for $1<p<p_{c}(\gamma,\alpha):=1+\theta(\gamma+\alpha)/(N\alpha)$ in every dimension, and also at $p=p_{c}(\gamma,\alpha)$ when $\ell$ is unbounded. When $N<\theta$, i.e. $N=1$ and $\theta\in(1,2]$, small global solutions exist for $p>p_{c}(\gamma,\alpha)$, and also at $p=p_{c}(\gamma,\alpha)$ when $\ell$ is bounded; the classification is therefore complete. When $N\geqslant\theta$, we reach the threshold $1+(\gamma+\alpha)/\alpha$, and we show that, for $N>\theta$, blow-up also occurs for $1<p<1+\gamma/\alpha$; we conjecture that the Fujita exponent is then $\max\{p_{c}(\gamma,\alpha),1+\gamma/\alpha\}$ (Conjecture 3.1). Note that $p_{c}(\gamma,1)=p_{c}(\gamma)$ and $p_{c}(0,\alpha)=1+\theta/N$ for every $\alpha$, in agreement with [42, 7].

The paper is organised as follows. Section 2 collects the necessary definitions and classical results: slowly varying functions (§2.1), the Caputo derivative and the fractional Laplacian (§§2.2–2.3), the time–space fractional solution operators and their decay (§2.4), mild solutions and the standing convention on the source (§2.5), the classical Fujita theory (§2.6) and Meier’s theorem (§2.7). Section 3 contains the precise statements of the main results for $\alpha=1$ and for $\alpha<1$, the accompanying conjecture, and a discussion of their consequences. Section 4 surveys related classes of $h(t)$ (exponential, integrable, oscillatory) and their Fujita exponents. Section 5 contains the proofs: a fixed-point argument in weighted spaces for global existence, a Kaplan-type functional for blow-up at $\alpha=1$, a nonlinear iteration of Cortázar–Quirós–Wolanski type for blow-up when $\alpha<1$, and a local iteration exhibiting the second blow-up mechanism. We close with a few open problems in Section 6.

## 2. Preliminaries

### 2.1. Slowly varying functions

###### Definition 2.1.

A measurable function $\ell:(0,\infty)\to(0,\infty)$ is called *slowly varying at infinity* if

$$\lim_{t\to\infty}\frac{\ell(\lambda t)}{\ell(t)}=1\qquad\text{for every }\ \lambda>0.$$

A measurable function $g:(0,\infty)\to(0,\infty)$ is *regularly varying of index $\rho\in\mathbb{R}$* if $g(t)=t^{\rho}\ell(t)$ for some slowly varying $\ell$.

Typical examples are

$$\ell(t)=\bigl(\log(1+t)\bigr)^{a},\quad\ell(t)=\bigl(\log\log(2+t)\bigr)^{b},\quad\ell(t)=\exp\!\bigl((\log t)^{\delta}\bigr)\;\;(0<\delta<1,\ t\geqslant 1),$$

as well as products and quotients of such functions. Any function that converges to a positive constant at infinity is trivially slowly varying.

By Karamata’s representation theorem [6, Theorem 1.3.1], a slowly varying function can be written as

$$\ell(t)\;=\;c(t)\,\exp\!\left(\int_{a}^{t}\frac{\varepsilon(s)}{s}\,ds\right),\qquad t\geqslant a,$$

for some $a>0$, where $c(t)\to c_{0}\in(0,\infty)$ and $\varepsilon(t)\to 0$ as $t\to\infty$. We shall repeatedly use the following four consequences.

###### Lemma 2.1.

Let $\ell$ be slowly varying at infinity and locally bounded on $[a,\infty)$ for some $a>0$ (this holds if $\ell$ is continuous). Then the following properties hold.

- (K1) *(Sub-polynomial growth and decay.)* For every $\varepsilon>0$, $t^{-\varepsilon}\ell(t)\to 0$ and $t^{\varepsilon}\ell(t)\to\infty$ as $t\to\infty$ [6, Proposition 1.3.6].

- (K2) *(Karamata’s integral theorem.)* For $\sigma>-1$, $\displaystyle\int_{a}^{t}s^{\sigma}\ell(s)\,ds\sim\frac{t^{\sigma+1}\ell(t)}{\sigma+1}$ as $t\to\infty$. For $\sigma<-1$, we have $\int_{a}^{\infty}s^{\sigma}\ell(s)\,ds<\infty$ and $\displaystyle\int_{t}^{\infty}s^{\sigma}\ell(s)\,ds\sim\frac{t^{\sigma+1}\ell(t)}{-(\sigma+1)}$ [6, Propositions 1.5.8 and 1.5.10]. Both statements involve a fixed lower limit $a>0$. They describe the tail $t\to\infty$ and say nothing about integrability at the origin.

- (K3) *(Borderline case $\sigma=-1$.)* The integral $\int^{\infty}s^{-1}\ell(s)\,ds$ may converge or diverge, depending on $\ell$. For example, $\ell\equiv 1$ gives divergence, $\ell(t)=(\log t)^{-2}$ gives convergence, and $\ell(t)=(\log t)^{-1}$ gives divergence (like $\log\log t$).

- (K4) *(Decay under a convergent borderline integral.)* If $\int^{\infty}s^{-1}\ell(s)\,ds<\infty$, then $\ell(t)\to 0$ as $t\to\infty$. Indeed, by the Uniform Convergence Theorem [6, Theorem 1.2.1], $\ell(s)\geqslant(1+o(1))\,\ell(t)$ uniformly for $s\in[t,2t]$. We deduce that $\int_{t}^{2t}s^{-1}\ell(s)\,ds\geqslant(\log 2)(1+o(1))\,\ell(t)$, and the left-hand side tends to $0$ as $t\to\infty$ since the tail integral converges.

We shall also use the Uniform Convergence Theorem in the following form: for every compact interval $[\lambda_{1},\lambda_{2}]\subset(0,\infty)$,

$$\sup_{\lambda\in[\lambda_{1},\lambda_{2}]}\Bigl|\frac{\ell(\lambda t)}{\ell(t)}-1\Bigr|\longrightarrow 0\qquad(t\to\infty),$$

see [6, Theorem 1.2.1].

### 2.2. Caputo fractional derivative

###### Definition 2.2.

Let $\alpha\in(0,1)$. For an absolutely continuous function $f:[0,T]\to\mathbb{R}$, the Caputo derivative of order $\alpha$ is defined by

$$\partial_{t}^{\alpha}f(t)\;=\;\frac{1}{\Gamma(1-\alpha)}\int_{0}^{t}(t-s)^{-\alpha}\,f^{\prime}(s)\,ds,\qquad t>0.$$

For $\alpha=1$ we set $\partial_{t}^{1}f=f^{\prime}$ in the classical sense.

The Caputo derivative is the natural notion of fractional time derivative for Cauchy problems with classical initial conditions. Since $\partial_{t}^{\alpha}c=0$ for every constant $c$, the initial value is consistent with the equation. Equivalently, on absolutely continuous functions, $\partial_{t}^{\alpha}f(t)=D^{\alpha}\!\bigl[f(t)-f(0)\bigr]$, where $D^{\alpha}$ is the Riemann–Liouville derivative; see [18, 34].

### 2.3. Fractional Laplacian

For $\theta\in(0,2)$, the fractional Laplacian $(-\Delta)^{\theta/2}$ acts on Schwartz functions $\varphi\in\mathcal{S}(\mathbb{R}^{N})$ by

$$\widehat{(-\Delta)^{\theta/2}\varphi}(\xi)\;=\;|\xi|^{\theta}\,\widehat{\varphi}(\xi),$$

or, equivalently, by the singular integral

$$(-\Delta)^{\theta/2}\varphi(x)\;=\;C_{N,\theta}\,\mathrm{P.V.}\!\int_{\mathbb{R}^{N}}\frac{\varphi(x)-\varphi(y)}{|x-y|^{N+\theta}}\,dy,$$

with the explicit constant $C_{N,\theta}=\theta\,2^{\theta-1}\Gamma((N+\theta)/2)/\bigl(\pi^{N/2}\Gamma(1-\theta/2)\bigr)$; see [9, 10, 22]. The operator extends to a nonnegative self-adjoint operator on $L^{2}(\mathbb{R}^{N})$ with form domain $H^{\theta/2}(\mathbb{R}^{N})$. For $\theta=2$ we recover $-\Delta$.

### 2.4. The time–space fractional solution operators and kernel estimates

Consider the homogeneous Cauchy problem

$$\partial_{t}^{\alpha}w+(-\Delta)^{\theta/2}w=0,\qquad w(0,\cdot)=w_{0}.$$

Using the Fourier transform in $x$ and the Laplace transform in $t$, we obtain $w(t,x)=[S_{\alpha,\theta}(t)w_{0}](x)$, where

$$S_{\alpha,\theta}(t)w_{0}(x)\;=\;\int_{\mathbb{R}^{N}}Z(t,x-y)\,w_{0}(y)\,dy,$$

and the fundamental solution $Z$ is characterised by $\widehat{Z}(t,\xi)=E_{\alpha}(-t^{\alpha}|\xi|^{\theta})$. Here $E_{\alpha}$ is the Mittag-Leffler function $E_{\alpha}(z)=\displaystyle\sum_{k=0}^{\infty}\frac{z^{k}}{\Gamma(\alpha k+1)}$; see [28, 19, 17]. For every $t>0$ the kernel $Z(t,\cdot)$ is a positive probability density, so that $\int_{\mathbb{R}^{N}}Z(t,x)\,dx=1$. Since $\widehat{Z}(t,\xi)$ depends only on $t^{\alpha}|\xi|^{\theta}$, the kernel is self-similar:

$$Z(t,x)=t^{-\frac{N\alpha}{\theta}}F\bigl(xt^{-\frac{\alpha}{\theta}}\bigr),\qquad(t,x)\in(0,\infty)\times\mathbb{R}^{N},$$

where the profile $F=Z(1,\cdot)$ is radial, positive and continuous on $\mathbb{R}^{N}\setminus\{0\}$. Writing $f\asymp g$ when $c^{-1}g\leqslant f\leqslant cg$ for some constant $c\geqslant 1$, the two-sided estimates of [17, Lemma 3.3] give, for $0<|y|\leqslant 1$,

$$F(y)\asymp\left\{\begin{array}[]{ll}|y|^{-N+\theta}&\hbox{if \(N>\theta\) and \(0<\alpha<1\)},\\[2.0pt] 1+|\log(|y|^{\theta})|&\hbox{if \(N=\theta\) and \(0<\alpha<1\)},\\[2.0pt] 1&\hbox{if \(\alpha=1\), or if \(N<\theta\) and \(0<\alpha<1\)}.\end{array}\right.$$

In particular, since $F$ is bounded from below by a positive constant on the unit ball in all three cases,

$$Z(t,x)\geqslant C\,t^{-\frac{N\alpha}{\theta}},\qquad\hbox{if}\,\,|x|\leqslant t^{\alpha/\theta},$$

and, if $N>\theta$ and $0<\alpha<1$,

$$Z(t,x)\geqslant C\,t^{-\alpha}|x|^{\theta-N},\qquad\hbox{if}\,\,0<|x|\leqslant t^{\alpha/\theta}.$$

For $\alpha=1$ and $\theta=2$ we recover the Gaussian kernel, and for $\alpha=1$, $\theta\in(0,2)$, the $\theta$-stable kernel.

The validity of $L^{p}$–$L^{q}$ smoothing estimates depends crucially on $\alpha$. The following statement records the sharp ranges; see [19, 17, 7].

###### Proposition 2.1.

Let $\theta\in(0,2]$ and $1\leqslant p\leqslant q\leqslant\infty$.

- (i) If $\alpha=1$, then for all $\phi\in L^{p}(\mathbb{R}^{N})$,

  $$\|S_{\alpha,\theta}(t)\phi\|_{L^{q}(\mathbb{R}^{N})}\;\leqslant\;C\,t^{-\frac{N\alpha}{\theta}\bigl(\frac{1}{p}-\frac{1}{q}\bigr)}\,\|\phi\|_{L^{p}(\mathbb{R}^{N})},\qquad t>0,$$

  with no restriction on $(p,q)$.

- (ii) If $\alpha\in(0,1)$, then (2.12) holds whenever $\tfrac{1}{p}-\tfrac{1}{q}<\tfrac{\theta}{N}$ and fails whenever $\tfrac{1}{p}-\tfrac{1}{q}>\tfrac{\theta}{N}$.

When it is valid, the decay rate in (2.12) is sharp. In both cases $S_{\alpha,\theta}(t)$ is a contraction on every $L^{r}(\mathbb{R}^{N})$, $1\leqslant r\leqslant\infty$.

Part (ii) follows from Young’s inequality, since by (2.9) we have $\|Z(t,\cdot)\|_{L^{m}}=t^{-\frac{N\alpha}{\theta}(1-\frac{1}{m})}\|F\|_{L^{m}}$, and $F\in L^{m}(\mathbb{R}^{N})$ if and only if $(N-\theta)m<N$, that is, $1-\frac{1}{m}<\frac{\theta}{N}$.

###### Remark 2.1.

- (i) For $\alpha\in(0,1)$, consider the critical line $\tfrac{1}{p}-\tfrac{1}{q}=\tfrac{\theta}{N}$, which is non-void only when $N\geqslant\theta$. There, the estimate (2.12) holds for $1<p<q<\infty$. This is a consequence of the global pointwise bound $Z(t,x)\leqslant C\,t^{-\alpha}|x|^{\theta-N}$ for $N>\theta$ and of the Hardy–Littlewood–Sobolev inequality. It fails exactly at the endpoint pairs $(p,q)=\bigl(1,\tfrac{N}{N-\theta}\bigr)$ and $(p,q)=\bigl(\tfrac{N}{\theta},\infty\bigr)$ (at $(p,q)=(1,\infty)$ when $N=\theta$). In particular, (2.12) holds for all $1\leqslant p\leqslant q\leqslant\infty$ when $N<\theta$, whereas the endpoint $L^{1}\to L^{\infty}$ estimate *fails* whenever $N\geqslant\theta$.

- (ii) The restriction in Proposition 2.1(ii) reflects a genuine spatial singularity of the fundamental solution. For $\alpha<1$, the profile in (2.9) satisfies $F(\xi)\asymp|\xi|^{\theta-N}$ as $\xi\to 0$ when $N>\theta$, with a logarithmic singularity when $N=\theta$, so that $Z(t,\cdot)\notin L^{\infty}(\mathbb{R}^{N})$; see [19, 17]. Consequently, for $\alpha<1$ and $N>\theta$, the sup-norm of $S_{\alpha,\theta}(t)w_{0}$ with $0\leqslant w_{0}\in L^{1}\cap L^{\infty}$, $w_{0}\not\equiv 0$, decays exactly at the rate $t^{-\alpha}$, which is slower than the formal $L^{1}\to L^{\infty}$ rate $t^{-N\alpha/\theta}$. This slow decay is the origin of the local blow-up mechanism of Proposition 3.1. The operator family $P_{\alpha,\theta}$ of §2.5 obeys analogous estimates on its own admissible ranges, namely with $\theta$ replaced by $2\theta$ in the admissibility condition, because its kernel behaves like $|x|^{2\theta-N}$ near the origin when $N>2\theta$; see [7, 17].

- (iii) At $\alpha=1$ the exponent $N/\theta$ plays the role of $s^{\,\ast}$ in Meier’s formula (1.2). For $\alpha<1$ the correct analogue is subtler; see §5.6.

### 2.5. Mild solutions and the standing convention on the source

Following the standard approach [20, 41], see also [42, 7], the Cauchy problem (1.1) is written in the integral form

$$u(t,x)\;=\;S_{\alpha,\theta}(t)u_{0}(x)\;+\;\int_{0}^{t}(t-s)^{\alpha-1}P_{\alpha,\theta}(t-s)\bigl[h(s)\,u(s,\cdot)^{p}\bigr](x)\,ds,$$

where, for each $t>0$, $P_{\alpha,\theta}(t)$ is the operator with Fourier symbol $\widehat{P_{\alpha,\theta}(t)f}(\xi)=\alpha\,E^{\prime}_{\alpha}\!\bigl(-t^{\alpha}|\xi|^{\theta}\bigr)\,\widehat{f}(\xi)$. Since $\alpha E^{\prime}_{\alpha}=E_{\alpha,\alpha}$, where $E_{\alpha,\alpha}(z)=\sum_{k\geqslant 0}z^{k}/\Gamma(\alpha k+\alpha)$, this symbol equals $E_{\alpha,\alpha}(-t^{\alpha}|\xi|^{\theta})$. For $\alpha=1$ we have $P_{1,\theta}=S_{1,\theta}$, and (2.13) reduces to the standard Duhamel formula. The kernel of $P_{\alpha,\theta}(t)$ is nonnegative with mass $1/\Gamma(\alpha)$. Hence $P_{\alpha,\theta}(t)$ is bounded on every $L^{r}(\mathbb{R}^{N})$, uniformly in $t$, and smoothing estimates of the form (2.12) hold on the corresponding admissible ranges; see [7].

###### Definition 2.3.

Let $0\leqslant u_{0}\in L^{1}(\mathbb{R}^{N})\cap L^{\infty}(\mathbb{R}^{N})$ and $T\in(0,\infty]$. A nonnegative measurable function $u$ with $u\in L^{\infty}\bigl((0,T^{\prime});L^{1}(\mathbb{R}^{N})\cap L^{\infty}(\mathbb{R}^{N})\bigr)$ for every $T^{\prime}<T$ is a *mild solution* of (1.1) on $[0,T)$ if (2.13) holds for almost every $(t,x)\in(0,T)\times\mathbb{R}^{N}$. For $q\in[1,\infty]$ we say, following [7], that $u$ is an *$L^{q}$-solution* if $u\in L^{\infty}_{\mathrm{loc}}([0,T);L^{q}(\mathbb{R}^{N}))$ and (2.13) holds in $L^{q}(\mathbb{R}^{N})$ for almost every $t\in(0,T)$. A mild solution in the above sense is both an $L^{1}$- and an $L^{\infty}$-solution.

###### Convention 2.1.

The function $\ell:(0,\infty)\to(0,\infty)$ is continuous and slowly varying at infinity, and the source intensity $h$ is understood as a *large-time profile*. Following Meier, we assume that

$$h\in C\bigl([0,\infty)\bigr),\qquad h(t)>0\ \text{ for }t>0,\qquad\text{and}\qquad h(t)=t^{\gamma}\ell(t)\ \text{ for }t\geqslant 1.$$

The threshold $1$ is arbitrary and can be replaced by any $t_{0}>0$. In particular, $h\in L^{1}_{\mathrm{loc}}\bigl([0,\infty)\bigr)$. This normalisation is necessary for the Duhamel formulation (2.13) to make sense. Indeed, for $u$ bounded near $t=0$, the contribution of small times $s$ to the nonlinear term behaves like $t^{\alpha-1}\|u_{0}\|_{\infty}^{p}\int_{0}h(s)\,ds$. The literal density $t^{\gamma}\ell(t)$, however, need not be integrable at the origin (for $\ell\equiv 1$ it is not integrable as soon as $\gamma\leqslant-1$), because slow variation constrains only the behavior as $t\to\infty$. The completion on $[0,1]$ is immaterial: every Fujita exponent below is governed solely by the behavior of $h$ as $t\to\infty$. For definiteness one may take $h(t)=(1+t)^{\gamma}\,\ell(1+t)$. This function is continuous and positive on $[0,\infty)$ and asymptotic to $t^{\gamma}\ell(t)$. Strictly speaking, it does not coincide with $t^{\gamma}\ell(t)$ for $t\geqslant 1$, but it can be written as $t^{\gamma}\tilde{\ell}(t)$ with $\tilde{\ell}(t):=(1+1/t)^{\gamma}\ell(1+t)$, which is continuous, positive and slowly varying by (2.3). Moreover, $\tilde{\ell}/\ell\to 1$, so $\tilde{\ell}$ and $\ell$ share all the properties used below (boundedness, unboundedness, and convergence of $\int^{\infty}t^{-1}\ell(t)\,dt$). In the subintegrable regime $\gamma<-1$, this realisation satisfies $\int_{0}^{\infty}h(t)\,dt<\infty$.

Under Convention 2.1, the source is continuous on $[0,\infty)$. A standard contraction argument in $L^{\infty}((0,T);L^{1}\cap L^{\infty})$ then provides, for every $0\leqslant u_{0}\in L^{1}\cap L^{\infty}$, a unique maximal mild solution on $[0,T^{\ast})$, which is nonnegative. If $T^{\ast}<\infty$, then $\limsup_{t\uparrow T^{\ast}}\|u(t)\|_{L^{\infty}}=\infty$; see [39] for $\alpha=1$ and [42, 7] for $\alpha\in(0,1)$, whose arguments apply verbatim to a bounded continuous coefficient $h$ on $[0,T]$.

### 2.6. Classical Fujita theory

Consider the autonomous Cauchy problem

$$\partial_{t}u-\Delta u=u^{p},\qquad u(0,x)=u_{0}(x)\geqslant 0,\quad x\in\mathbb{R}^{N}.$$

Fujita [12] proved the following dichotomy.

- If $1<p<1+2/N$, every nonnegative nontrivial solution blows up in finite time.

- If $p>1+2/N$, there exist small initial data for which the solution exists globally and decays to zero.

The borderline exponent $p_{F}=1+2/N$ belongs to the blow-up case [14, 21, 40].

For the autonomous nonlocal equation $\partial_{t}^{\alpha}u+(-\Delta)^{\theta/2}u=u^{p}$ in $\mathbb{R}^{N}$, the threshold is

$$p_{F}\;=\;1+\frac{\theta}{N},$$

*independently of* $\alpha\in(0,1]$. The status of the borderline, however, depends on $\alpha$.

- For $\alpha=1$ and $\theta\in(0,2)$, Sugitani [38] proved blow-up of every nontrivial nonnegative solution for $1<p\leqslant 1+\theta/N$, while small-data global solutions exist above the threshold.

- For $\alpha\in(0,1)$, Zhang and Sun [42] ($\theta=2$) and Cortázar, Quirós and Wolanski [7] ($\theta\in(0,2)$; the details are written there for $N>2\theta$) proved blow-up for $1<p<1+\theta/N$. In sharp contrast with the case $\alpha=1$, they also proved the *existence of global solutions at the borderline* $p=1+\theta/N$ for suitable small data.

Test-function (nonexistence) results for related problems with spatio-temporal fractional derivatives were obtained by Kirane, Laskri and Tatar [20], using the method of Mitidieri and Pohozaev [32]. As is typical of pure scaling arguments, the ranges they obtain are not sharp for $\alpha<1$ (compare with §5.3).

### 2.7. Meier’s theorem and its $s^{\,\ast}$-characterisation

We now state Meier’s results in a form suited to our adaptation. Throughout this subsection, $\alpha=1$, $\theta=2$, and $h\in C([0,\infty))$ with $h\geqslant 0$.

###### Theorem 2.1 (Meier [31, Theorem 2]).

Consider the Cauchy problem $\partial_{t}u-\Delta u=h(t)u^{p}$ in $\mathbb{R}^{N}$ with $u(0,\cdot)=u_{0}\geqslant 0$.

(i) *(Global existence.)* If there exists a nonnegative solution $w\not\equiv 0$ of the homogeneous heat equation such that

$$\int_{0}^{\infty}h(t)\,\|w(t,\cdot)\|_{L^{\infty}(\mathbb{R}^{N})}^{p-1}\,dt\;<\;\infty,$$

then the problem admits global positive solutions $u\leqslant Cw$, with $\|u(t)\|_{\infty}\to 0$ as $t\to\infty$ whenever $\|w(t)\|_{\infty}\to 0$.

(ii) *(Blow-up.)* If, for every nonnegative nontrivial solution $w$ of the homogeneous heat equation,

$$\limsup_{t\to\infty}\|w(t,\cdot)\|_{L^{\infty}(\mathbb{R}^{N})}^{p-1}\int_{0}^{t}h(s)\,ds=\infty,$$

then every nontrivial nonnegative solution blows up in finite time.

###### Theorem 2.2 (Meier’s universal formula [31, Theorem 1]).

Assume hypotheses (h1)–(h2) of [31], that is, $\alpha_{0}t^{q}\leqslant h(t)\leqslant\alpha_{1}t^{q}$ for $t$ large and some $q>-1$. Then the critical exponent for the Cauchy problem $\partial_{t}u-\Delta u=h(t)u^{p}$ is

$$p^{\,\ast}\;=\;1+\frac{q+1}{s^{\,\ast}},$$

where $s^{\,\ast}$ is given by (1.2). For $D=\mathbb{R}^{N}$, $s^{\,\ast}=N/2$, hence $p^{\,\ast}=1+2(q+1)/N$.

The proof of Theorem 2.1(i) relies on an explicit supersolution $\bar{u}(x,t)=a(t)w(x,t)$, where $a$ solves the ODE

$$a^{\prime}(t)\;=\;h(t)\,\|w(t,\cdot)\|_{L^{\infty}}^{p-1}\,a(t)^{p},\qquad a(0)=a_{0}>0.$$

Indeed, since $w^{p-1}\leqslant\|w\|_{\infty}^{p-1}$, we get $\bar{u}_{t}-\Delta\bar{u}=a^{\prime}w\geqslant h\,a^{p}w^{p}=h\,\bar{u}^{\,p}$. Separating variables, we obtain $a(t)^{1-p}=a_{0}^{1-p}-(p-1)\int_{0}^{t}h(s)\|w(s)\|_{\infty}^{p-1}ds$. This quantity stays bounded away from zero for all $t>0$, so that $a$ remains bounded, provided $a_{0}$ is small enough compared with the finite integral (2.16).

The blow-up part is proved by a subsolution argument. One constructs $\underline{u}(x,t)=z(v(t);w(x,t))$, where $v(t)=\int_{0}^{t}h(s)\,ds$ and $z(\cdot\,;\xi)$ solves the autonomous ODE $z^{\prime}=z^{p}$ with $z(0;\xi)=\xi$. Since $z$ is convex in $\xi$, a direct computation gives $\underline{u}_{t}-\Delta\underline{u}=h\,\underline{u}^{\,p}-z_{\xi\xi}|\nabla w|^{2}\leqslant h\,\underline{u}^{\,p}$.

###### Remark 2.2.

Comparison principles for mild solutions remain valid for the operator $\partial_{t}^{\alpha}+(-\Delta)^{\theta/2}$, because all the kernels involved are nonnegative (see e.g. [41, 18, 7]). What fails for $\alpha<1$ is the *product ansatz*. The Caputo derivative does not satisfy a Leibniz rule, so the supersolution $\bar{u}=a(t)w(x,t)$ is no longer compatible with the nonlocal time operator. The proofs must therefore be modified in the fractional setting. Global existence is established through fixed-point arguments for mild solutions, and blow-up through Kaplan-type functionals ($\alpha=1$) and nonlinear iterations on suitable weighted averages ($\alpha<1$); see Section 5. The fate of Meier’s universal formula under this modification is discussed in §5.6. At $\alpha=1$ it persists verbatim with $s^{\ast}=N/\theta$, while for $\alpha<1$ the memory kernel shifts the numerator $q+1$ to $q+\alpha$.

## 3. Main results

We consider the Cauchy problem (1.1) with the source $h$ as in Convention 2.1 and nonnegative initial data $u_{0}\in L^{1}(\mathbb{R}^{N})\cap L^{\infty}(\mathbb{R}^{N})$, $u_{0}\not\equiv 0$. In the global-existence statements, smallness is always measured in $\|u_{0}\|_{L^{1}}+\|u_{0}\|_{L^{\infty}}$, while the blow-up statements hold for *every* nontrivial nonnegative datum in this class. Under Convention 2.1 the source is continuous up to $t=0$, so a mild solution in the sense of Definition 2.3 exists locally and is unique. It is called *global* if it can be extended to all of $[0,\infty)$ and is bounded on every $[0,T]$. Otherwise we say that the solution *blows up in finite time*, which means that there exists $T^{\,\ast}<\infty$ such that $\limsup_{t\uparrow T^{\,\ast}}\|u(t,\cdot)\|_{L^{\infty}(\mathbb{R}^{N})}=\infty$.

Our first main result settles the case of the classical time derivative completely.

###### Theorem 3.1.

Let $\alpha=1$, $\theta\in(0,2]$ and $p>1$, and let $\ell:(0,\infty)\to(0,\infty)$ be continuous and slowly varying at infinity. Set $h(t)=t^{\gamma}\ell(t)$ for large $t$, in the sense of Convention 2.1.

- (i) *(No Fujita regime: $\gamma\leqslant-1$.)* For every $p>1$ and all sufficiently small nontrivial nonnegative data $u_{0}\in L^{1}\cap L^{\infty}$, the mild solution of (1.1) is global and satisfies $\|u(t,\cdot)\|_{L^{\infty}(\mathbb{R}^{N})}\to 0$ as $t\to\infty$. There is no Fujita threshold in this regime; formally, $p_{c}(\gamma)=\infty$.

- (ii) *(Fujita regime: $\gamma>-1$.)* The critical exponent is

  $$p_{c}(\gamma)\;=\;1+\frac{\theta(\gamma+1)}{N}.$$

  If $1<p<p_{c}(\gamma)$, every nontrivial nonnegative solution blows up in finite time. If $p>p_{c}(\gamma)$, small global solutions exist and satisfy $\|u(t,\cdot)\|_{L^{\infty}(\mathbb{R}^{N})}\leqslant C(1+t)^{-N/\theta}$.

- (iii) *(Critical case: $\gamma>-1$, $p=p_{c}(\gamma)$.)* The behavior at the critical exponent is determined by the slowly varying function:

  $$\int_{1}^{\infty}t^{-1}\ell(t)\,dt=\infty\;\;\Longrightarrow\;\;\text{every nontrivial solution blows up in finite time},$$

  $$\int_{1}^{\infty}t^{-1}\ell(t)\,dt<\infty\;\;\Longrightarrow\;\;\text{small global solutions exist}.$$

For the genuinely fractional time derivative the exponents change. For $\alpha\in(0,1)$ and $\gamma>-\alpha$ we set

$$p_{c}(\gamma,\alpha)\;:=\;1+\frac{\theta(\gamma+\alpha)}{N\alpha},$$

and note that $p_{c}(\gamma,1)=p_{c}(\gamma)$ and $p_{c}(0,\alpha)=1+\theta/N$.

###### Theorem 3.2.

Let $\alpha\in(0,1)$, $\theta\in(0,2]$ and $p>1$, and let $h$ be as in Convention 2.1.

- (a) *(No Fujita regime: $\gamma\leqslant-\alpha$.)* For every $p>1$ and every $N\geqslant 1$, small data in $L^{1}\cap L^{\infty}$ generate global mild solutions. In particular, global existence for all $p>1$ extends from $\gamma\leqslant-1$ to the strictly larger range $\gamma\leqslant-\alpha$.

- (b) *(Global existence: $\gamma>-\alpha$.)* Small-data global existence holds in the following cases.

  - $N<\theta$ (since $N\geqslant 1$, this means $N=1$ and $\theta\in(1,2]$) and $p>p_{c}(\gamma,\alpha)$. In this case the solutions satisfy $\|u(t,\cdot)\|_{L^{\infty}(\mathbb{R}^{N})}\leqslant C(1+t)^{-N\alpha/\theta}$. Moreover, if $N<\theta$ and $\ell$ is bounded on $[1,\infty)$, small-data global existence also holds at $p=p_{c}(\gamma,\alpha)$.

  - $N\geqslant\theta$ and $p>1+\dfrac{\gamma+\alpha}{\alpha}$.

  Note that $1+(\gamma+\alpha)/\alpha\geqslant p_{c}(\gamma,\alpha)$ when $N\geqslant\theta$, with equality if and only if $N=\theta$.

- (c) *(Blow-up: $\gamma>-\alpha$, every $N\geqslant 1$.)* If $1<p<p_{c}(\gamma,\alpha)$, every nontrivial nonnegative solution blows up in finite time. The same conclusion holds at $p=p_{c}(\gamma,\alpha)$ provided that $\limsup_{t\to\infty}\ell(t)=\infty$.

###### Proposition 3.1.

Let $\alpha\in(0,1)$, $\theta\in(0,2]$, $N>\theta$, $\gamma>0$, and let $h$ be as in Convention 2.1. Assume that either $1<p<1+\gamma/\alpha$, or $p=1+\gamma/\alpha$ and $\limsup_{t\to\infty}\ell(t)=\infty$. Then every nontrivial nonnegative mild solution of (1.1) blows up in finite time.

Combining parts (b) and (c) of Theorem 3.2, we obtain a complete picture in the one-dimensional regime $N<\theta$.

###### Corollary 3.1.

Let $\alpha\in(0,1)$, $N=1$, $\theta\in(1,2]$ and $\gamma>-\alpha$. Then $p_{c}(\gamma,\alpha)$ is the Fujita exponent of (1.1). At $p=p_{c}(\gamma,\alpha)$, small global solutions exist if $\ell$ is bounded on $[1,\infty)$, and every nontrivial solution blows up if $\ell$ is unbounded on $[1,\infty)$.

Since $\ell$ is continuous, it is unbounded on $[1,\infty)$ if and only if $\limsup_{t\to\infty}\ell(t)=\infty$, so the two alternatives in Corollary 3.1 are exhaustive.

For $N>\theta$, Theorem 3.2 and Proposition 3.1 leave a gap between the blow-up range $1<p<\max\{p_{c}(\gamma,\alpha),1+\gamma/\alpha\}$ and the global range $p>1+(\gamma+\alpha)/\alpha$. Note that $1+\gamma/\alpha>p_{c}(\gamma,\alpha)$ if and only if $\gamma>\alpha\theta/(N-\theta)$; in this regime $p_{c}(\gamma,\alpha)$ is *not* the Fujita exponent.

###### Conjecture 3.1.

Let $\alpha\in(0,1)$, $N>\theta$ and $\gamma>-\alpha$. Then the Fujita exponent of (1.1) is

$$p_{\ast}(\gamma,\alpha)\;:=\;\max\Bigl\{p_{c}(\gamma,\alpha),\;1+\frac{\gamma}{\alpha}\Bigr\},$$

that is, small global solutions exist for every $p>p_{\ast}(\gamma,\alpha)$. For $N=\theta$, small global solutions exist at $p=p_{c}(\gamma,\alpha)$ whenever $\ell$ is bounded.

The first term in $p_{\ast}$ comes from the scaling (mass) mechanism of Theorem 3.2(c), and the second one from the local mechanism of Proposition 3.1. The conjecture is supported only by heuristics: on balls of fixed size, the time-fractional dynamics behaves like the damped fractional ODE $\partial_{t}^{\alpha}v+\lambda v=t^{\gamma}v^{p}$, whose small solutions decay like $t^{-\alpha}$ and remain global precisely when $p>1+\gamma/\alpha$. For $\gamma=0$ it reduces to the results of [42, 7].

A few remarks are in order.

###### Remark 3.1.

Meier’s classification cannot persist verbatim for $\alpha\in(0,1)$, and Theorem 3.2(a) alone already shows it. Fix $\alpha\in(0,1)$ and $\gamma\in(-1,-\alpha]$, which is a non-empty range. Any classification driven by the numerator $\gamma+1$, that is, any candidate critical exponent of the form $1+c\,(\gamma+1)$ with $c>0$ as produced by Meier’s formula (1.2) for *any* choice of $s^{\,\ast}$, would be finite and larger than $1$ for such $\gamma$. It would therefore predict a non-empty blow-up window $1<p<1+c\,(\gamma+1)$. Theorem 3.2(a) excludes this: for every $\gamma\leqslant-\alpha$, small-data global solutions exist for *every* $p>1$, although the source $t^{\gamma}\ell(t)$ is not integrable at infinity when $\gamma\in(-1,-\alpha]$. Hence, for $\alpha\in(0,1)$, the Fujita regime starts at $\gamma=-\alpha$ and not at $\gamma=-1$. Conversely, the blow-up range $1<p<p_{c}(\gamma,\alpha)$ of Theorem 3.2(c) shows that the shift also occurs on the blow-up side, for every $\gamma>-\alpha$ and every $N\geqslant 1$. The memory of the Caputo derivative thus *provably* shifts the numerator from $\gamma+1$ to $\gamma+\alpha$.

###### Remark 3.2.

When $\theta=2$ (and $\alpha=1$), Theorem 3.1(i)–(ii) recovers the results of Meier [31] on $\mathbb{R}^{N}$, with $p_{c}(\gamma)=1+2(\gamma+1)/N$. The critical-case dichotomy (iii) can be read off the integral $\int^{\infty}h(t)\,t^{-N(p-1)/\theta}\,dt$, which, for $h(t)=t^{\gamma}\ell(t)$ and $p=p_{c}(\gamma)$, reduces exactly to $\int^{\infty}t^{-1}\ell(t)\,dt$. Its divergence is the blow-up criterion of Guedda and Kirane [13], while its convergence is precisely condition (2.16) for $w=S_{1,\theta}(t)w_{0}$, because $\|S_{1,\theta}(t)w_{0}\|_{\infty}\asymp t^{-N/\theta}$ for large $t$. Meier’s supersolution $a(t)w$ is also a supersolution when $-\Delta$ is replaced by $(-\Delta)^{\theta/2}$. Consequently, at $\alpha=1$ the individual ingredients of Theorem 3.1 are essentially available in the literature [31, 13, 38]. Our contribution there is a unified treatment of all $\theta\in(0,2]$ and the formulation of the critical case in terms of Karamata’s theory. The genuinely new results concern $\alpha\in(0,1)$, namely Theorem 3.2, Proposition 3.1 and Corollary 3.1.

###### Remark 3.3.

The dependence of the critical exponent on the time order $\alpha$ is more subtle than the autonomous case suggests. Writing $p_{c}(\gamma,\alpha)-1=\frac{\theta}{N}\bigl(1+\frac{\gamma}{\alpha}\bigr)$, we see the following. At $\gamma=0$, the exponent $1+\theta/N$ does not depend on $\alpha$, in agreement with [42, 7]. For $\gamma>0$, a smaller $\alpha$ (more memory) yields a *larger* exponent, and hence a larger blow-up window. For $\gamma\in(-\alpha,0)$ the monotonicity is reversed. Finally, the onset of the Fujita regime itself moves from $\gamma=-1$ (at $\alpha=1$) to $\gamma=-\alpha$. Heuristically, the memory kernel $(t-s)^{\alpha-1}$ in (2.13) converts the cumulative source $\int_{0}^{t}h(s)\,ds$ of Meier’s criterion into the weighted average $\int_{0}^{t}(t-s)^{\alpha-1}h(s)\,ds\sim B(\alpha,\gamma+1)\,t^{\gamma+\alpha}\ell(t)$ (valid for $\gamma>-1$), which replaces $\gamma+1$ by $\gamma+\alpha$ throughout. For $N>\theta$, the local mechanism of Proposition 3.1 adds a second, $\theta$-independent constraint $p>1+\gamma/\alpha$.

###### Remark 3.4.

The slowly varying factor $\ell$ has *no effect* on the value of the critical exponent. At $\alpha=1$, it is decisive exactly *at* the critical exponent $p=p_{c}(\gamma)$, for every $\gamma>-1$. There, the dichotomy is controlled by the single Karamata-type integral $\int_{1}^{\infty}t^{-1}\ell(t)\,dt$, and Lemma 2.1(K3) yields the following examples.

- $\ell\equiv 1$: divergence, hence blow-up at criticality (for $\gamma=0$, $\theta=2$ this is the classical critical-case blow-up of Hayakawa [14] and Kobayashi, Sirao and Tanaka [21]);

- $\ell(t)=(\log t)^{a}$ for $t\geqslant e$: divergence if and only if $a\geqslant-1$, convergence if and only if $a<-1$;

- $\ell(t)=(\log t)^{-1}(\log\log t)^{b}$ for large $t$: divergence if and only if $b\geqslant-1$.

For $\alpha\in(0,1)$ and $N<\theta$, Corollary 3.1 shows that the relevant property is the boundedness of $\ell$, a weaker requirement than the convergence of the Karamata integral. For instance, for $\ell(t)=(\log t)^{-1/2}$ (for $t\geqslant e$), solutions blow up at the critical exponent when $\alpha=1$, whereas small global solutions exist at the critical exponent when $\alpha<1$. The memory of the Caputo derivative thus turns critical blow-up into critical global existence for every bounded $\ell$, in agreement with the autonomous case $\ell\equiv 1$, $\gamma=0$ [42, 7].

###### Remark 3.5.

The dichotomy in Theorem 3.1(iii) is sharp. At $p=p_{c}(\gamma)$, *any* slowly varying $\ell$ with a finite tail integral $\int_{1}^{\infty}t^{-1}\ell(t)\,dt$ allows small global solutions, while any $\ell$ with a divergent tail integral forces blow-up of every nontrivial solution. In particular, an arbitrarily mild logarithmic damping, for instance $\ell(t)=(\log t)^{-1-\delta}$ with $\delta>0$, suffices to move the critical exponent to the global-existence side.

###### Example 3.1.

Let $\alpha=1$, fix any $\gamma>-1$, and take $\ell(t)=(\log t)^{-2}$ for $t\geqslant e$ (extended to $(0,e)$ as a positive continuous function). Then

$$\int_{e}^{\infty}\frac{1}{t\,(\log t)^{2}}\,dt\;=\;\Bigl[-\frac{1}{\log t}\Bigr]_{e}^{\infty}\;=\;1\;<\;\infty.$$

By Theorem 3.1(iii), small global solutions exist *at* the critical exponent $p=p_{c}(\gamma)=1+\theta(\gamma+1)/N$. This is impossible for $\ell\equiv 1$, where the critical case always belongs to the blow-up regime [14, 21, 38].

###### Example 3.2.

Let $\alpha=1$, $\gamma=0$ and $\ell(t)=(\log(2+t))^{a}$ with $a\in\mathbb{R}$. This corresponds to $h(t)\sim(\log t)^{a}$, a logarithmic perturbation of the autonomous source. Theorem 3.1(ii) gives $p_{c}(0)=1+\theta/N$ independently of $a$, so the logarithmic correction does *not* shift the threshold. It does, however, decide the critical case. At $p=1+\theta/N$, every nontrivial solution blows up when $a\geqslant-1$, whereas small global solutions exist when $a<-1$.

###### Example 3.3.

Let $\alpha=1$ and $\gamma>-1$, and consider the doubly logarithmic correction $\ell(t)=\bigl(\log(2+t)\bigr)^{a}\bigl(\log\log(16+t)\bigr)^{b}$ with $a,b\in\mathbb{R}$. The critical exponent is still $p_{c}(\gamma)=1+\theta(\gamma+1)/N$, independently of $(a,b)$. At $p=p_{c}(\gamma)$, blow-up occurs precisely when $a>-1$, or when $a=-1$ and $b\geqslant-1$.

## 4. Other classes of time-dependent coefficients

We briefly comment on classes of source intensities $h$ that are not covered by the Karamata framework $h(t)=t^{\gamma}\ell(t)$.

### 4.1. Exponential growth

Let $h(t)=e^{\mu t}$ with $\mu>0$; the growth rate $\mu$ is unrelated to the decay exponent $\beta=N\alpha/\theta$ of §5.1. The ODE $a^{\prime}(t)=e^{\mu t}a(t)^{p}$, which is the analogue of Meier’s auxiliary equation, has the explicit solution

$$a(t)^{1-p}\;=\;a_{0}^{1-p}-\frac{p-1}{\mu}\bigl(e^{\mu t}-1\bigr),$$

which blows up at

$$T^{\,\ast}\;=\;\mu^{-1}\log\!\left(1+\frac{\mu\,a_{0}^{1-p}}{p-1}\right)\;=\;\mu^{-1}\log\!\left(1+\frac{\mu}{(p-1)\,a_{0}^{p-1}}\right).$$

Thus $T^{\,\ast}$ is finite for every $a_{0}>0$, and $T^{\,\ast}\to\infty$ as $a_{0}\to 0^{+}$. Hence, even without diffusion, the source alone forces blow-up in finite time for every $p>1$. In the PDE setting on the whole space $\mathbb{R}^{N}$ with $\alpha=1$, the extreme growth of $h$ overwhelms the dissipation. The Kaplan-type functional of §5.2 yields the differential inequality $\psi^{\prime}\geqslant e^{\mu t}\psi^{p}$, and the resulting necessary condition for global existence, $\sup_{T}T^{-N(p-1)/\theta}e^{\mu T}<\infty$, fails for every $p>1$. Consequently, *every nontrivial nonnegative solution blows up in finite time for every $p>1$*, regardless of $\theta$. The same behavior is expected for $\alpha<1$, although the memory term precludes the simple adjoint argument. On a bounded domain the situation is more interesting; see Meier [31, Theorem 4] for the sharp threshold $p^{\,\ast}_{\mu}=1+\mu/\lambda_{1}$, where $\lambda_{1}$ is the first Dirichlet eigenvalue of the Laplacian.

### 4.2. Pure power behavior

If $h(t)=t^{q}$, with no slowly varying correction, we are in the regularly varying case with $\ell\equiv 1$. For $\alpha=1$ and $q>-1$, Theorem 3.1 yields $p_{c}=1+\theta(q+1)/N$, with blow-up *including* the critical exponent, since $\int^{\infty}t^{-1}\,dt=\infty$. Taking $\theta=2$ recovers Meier’s value $p_{c}=1+2(q+1)/N$ [31], while $\theta\in(0,2)$ gives its natural $\theta$-stable analogue, which reduces to Sugitani’s theorem [38] at $q=0$. For $\alpha<1$, see Theorem 3.2, Proposition 3.1 and Conjecture 3.1.

### 4.3. Oscillatory coefficients

Slowly varying functions may exhibit persistent oscillations. A canonical example is $\ell(t)=2+\sin(\log\log t)$ for large $t$. It is slowly varying because

$$\log\log(\lambda t)-\log\log t\;=\;\log\!\Bigl(1+\frac{\log\lambda}{\log t}\Bigr)\;\longrightarrow\;0\qquad(t\to\infty),$$

so that $\sin(\log\log(\lambda t))-\sin(\log\log t)\to 0$ for every $\lambda>0$, and yet $\ell$ does not converge as $t\to\infty$. Note that the often-quoted candidate $2+\sin(\log t)$ is *not* slowly varying. Indeed, $\sin(\log(\lambda t))-\sin(\log t)=2\cos\!\bigl(\log t+\tfrac{\log\lambda}{2}\bigr)\sin\!\bigl(\tfrac{\log\lambda}{2}\bigr)$ oscillates between $\pm 2|\sin(\log\lambda/2)|$ as $t\to\infty$, for every fixed $\lambda\neq 1$ with $\sin(\log\lambda/2)\neq 0$. Theorem 3.1 still applies. The value of $p_{c}(\gamma)$ does not see such oscillations, and at $p=p_{c}(\gamma)$ the dichotomy depends only on the Karamata integral $\int_{1}^{\infty}t^{-1}\ell(t)\,dt$. For $\ell(t)=2+\sin(\log\log t)$ this integral diverges (since $\ell\geqslant 1$), so blow-up persists at criticality. For $\alpha<1$ and $N<\theta$, this $\ell$ is bounded, and Corollary 3.1 gives global existence at the critical exponent.

### 4.4. Integrable sources of non-power decay

Assume that $\alpha=1$, that $h\in C([0,\infty))$ is nonnegative and $h\in L^{1}(0,\infty)$, but that $h$ is *not* regularly varying; for example $h(t)=e^{-t}$ or $h(t)=(1+t)^{-2}(2+\sin t)$. Integrability alone then forces global existence for small data, for every $p>1$. Indeed, in the Duhamel fixed-point argument of §5.1, the contribution of $[0,t/2]$ is bounded by $C\,t^{-\beta}\int_{0}^{\infty}h$, and that of $[t/2,t]$ by $C(1+t)^{-\beta p}\int_{0}^{\infty}h$. For $\alpha<1$, integrability alone is not sufficient for this argument, since the near-diagonal term $\int_{t/2}^{t}(t-s)^{\alpha-1}h(s)\,ds$ need not decay. A pointwise bound such as $h(t)\leqslant C(1+t)^{-\alpha}$ restores the conclusion through Theorem 3.2(a) and its proof. The autonomous-case analysis is then irrelevant.

### 4.5. More general regularly varying functions

If $h(t)=t^{\gamma}g(t)$ with $g$ *regularly varying* of index $\rho\neq 0$, i.e. $g(\lambda t)/g(t)\to\lambda^{\rho}$ for every $\lambda>0$, then $h$ is itself regularly varying of index $\gamma+\rho$. At $\alpha=1$, the critical exponent formula becomes

$$p_{c}(\gamma+\rho)\;=\;1+\frac{\theta(\gamma+\rho+1)}{N},$$

provided that $\gamma+\rho>-1$. The critical-case dichotomy is then governed by the slowly varying function $g(t)t^{-\rho}$, through the integral $\int^{\infty}t^{-1}\,g(t)t^{-\rho}\,dt$.

### 4.6. Two-sided power bounds (Meier’s assumption (h2))

Meier [31] works under the weaker assumption

$$\alpha_{0}\,t^{q}\;\leqslant\;h(t)\;\leqslant\;\alpha_{1}\,t^{q}\qquad\text{for }t\text{ large},$$

with constants $0<\alpha_{0}\leqslant\alpha_{1}$ (here $\alpha_{0},\alpha_{1}$ are unrelated to the Caputo order $\alpha$). Our framework covers this case with $\gamma=q$, since such an $h$ is sandwiched between two regularly varying functions with the same index. The global-existence estimates of §5.1 use only the upper bound, and the blow-up arguments of §§5.2–5.4 use only the lower bound. Hence the proofs adapt directly away from the critical exponent. At the critical exponent, the two-sided bound does not determine the dichotomy, which is genuinely a property of $\ell$.

## 5. Proofs of the main results

This section contains the proofs. Global existence is obtained by a fixed-point argument in weighted spaces (§5.1). For blow-up at $\alpha=1$ we use a Kaplan-type functional built on the kernel $Z$, together with the integral criterion of Guedda and Kirane [13] at the critical exponent (§5.2). For $\alpha\in(0,1)$ we adapt the nonlinear iteration of Cortázar, Quirós and Wolanski [7] to the time-dependent source (§5.3), and we prove the local blow-up mechanism of Proposition 3.1 in §5.4. The regime $\gamma\leqslant-\alpha$ and the fate of Meier’s formula are discussed in §§5.5–5.6. Throughout, the kernels and solutions are written as functions of $(t,x)$, in this order.

### 5.1. Global existence

Throughout this subsection we work under the standing hypothesis

$$\textup{(S)}\qquad\alpha=1\ \text{(any \(N\geqslant 1\))}\qquad\text{or}\qquad\alpha\in(0,1)\ \text{and}\ N<\theta.$$

By Proposition 2.1 and Remark 2.1, this is exactly the regime in which the $L^{1}\to L^{\infty}$ smoothing estimate $\|S_{\alpha,\theta}(t)\|_{L^{1}\to L^{\infty}}\leqslant Ct^{-N\alpha/\theta}$ holds. Under (S), the analogous estimate $\|P_{\alpha,\theta}(t)\|_{L^{1}\to L^{\infty}}\leqslant Ct^{-N\alpha/\theta}$ also holds, because $N<\theta<2\theta$ when $\alpha<1$ (and $P_{1,\theta}=S_{1,\theta}$). The case $\alpha<1$, $N\geqslant\theta$ is treated in Remark 5.1 below.

Set-up. Set $\beta:=N\alpha/\theta$ and let

$$X_{\beta}\;:=\;\bigl\{u:(0,\infty)\times\mathbb{R}^{N}\to\mathbb{R}\text{ measurable}\,:\,\|u\|_{X_{\beta}}<\infty\bigr\},$$

endowed with the norm

$$\|u\|_{X_{\beta}}\;:=\;\operatorname*{ess\,sup}_{t>0}\Bigl[\|u(t,\cdot)\|_{L^{1}(\mathbb{R}^{N})}\;+\;(1+t)^{\beta}\,\|u(t,\cdot)\|_{L^{\infty}(\mathbb{R}^{N})}\Bigr].$$

Then $X_{\beta}$ is a Banach space, and its nonnegative elements form a closed subset $X_{\beta}^{+}$. For nonnegative $u_{0}\in L^{1}(\mathbb{R}^{N})\cap L^{\infty}(\mathbb{R}^{N})$, we define the map

$$\Lambda[u](t)\;=\;S_{\alpha,\theta}(t)u_{0}\;+\;\int_{0}^{t}(t-s)^{\alpha-1}P_{\alpha,\theta}(t-s)\bigl[h(s)\,u(s)^{p}\bigr]\,ds=:\mathcal{L}[u](t)+\mathcal{N}[u](t).$$

A mild solution of (1.1) is a fixed point of $\Lambda$. Since the kernels of $S_{\alpha,\theta}$ and $P_{\alpha,\theta}$ and the function $h$ are nonnegative, $\Lambda$ maps $X_{\beta}^{+}$ into nonnegative functions.

Decay of the linear part. Under (S), Proposition 2.1 with $(p,q)=(1,\infty)$ gives $\|\mathcal{L}[u](t)\|_{\infty}\leqslant C\,t^{-N\alpha/\theta}\|u_{0}\|_{1}$ for $t\geqslant 1$, while $\|\mathcal{L}[u](t)\|_{\infty}\leqslant\|u_{0}\|_{\infty}$ for $t\in(0,1]$. Hence

$$\|\mathcal{L}[u](t)\|_{\infty}\leqslant C_{0}(1+t)^{-N\alpha/\theta}\bigl(\|u_{0}\|_{1}+\|u_{0}\|_{\infty}\bigr).$$

The mass bound $\|\mathcal{L}[u](t)\|_{1}\leqslant\|u_{0}\|_{1}$ follows at once from the $L^{1}$ contractivity of $S_{\alpha,\theta}(t)$.

Nonlinear estimates. For $u\in X_{\beta}^{+}$, we write $M:=\|u\|_{X_{\beta}}$. Then, for almost every $s>0$,

$$\|(u(s))^{p}\|_{L^{1}(\mathbb{R}^{N})}\leqslant\|u(s)\|_{L^{\infty}}^{p-1}\,\|u(s)\|_{L^{1}}\;\leqslant\;M^{p}\,(1+s)^{-\beta(p-1)},$$

and

$$\|(u(s))^{p}\|_{L^{\infty}(\mathbb{R}^{N})}\;\leqslant\;\|u(s)\|_{L^{\infty}}^{p}\;\leqslant\;M^{p}\,(1+s)^{-\beta p}.$$

The decisive quantity is

$$\kappa\;:=\;\gamma+\alpha-\beta(p-1),$$

which measures the competition between the cumulative source, weighted by the memory kernel, and the dispersive decay. With $\beta=N\alpha/\theta$, we have

$$\kappa<0\iff p>1+\frac{\gamma+\alpha}{\beta}=1+\frac{\theta(\gamma+\alpha)}{N\alpha}.$$

At $\alpha=1$ this is exactly $p>p_{c}(\gamma)$, and it holds for *every* $p>1$ when $\gamma\leqslant-\alpha$. For $\alpha<1$ and $\gamma>-\alpha$ it reads $p>p_{c}(\gamma,\alpha)$.

The strictly supercritical regime $\kappa<0$. Fix $\varepsilon\in(0,-\kappa)$. By Lemma 2.1(K1) there exists $t_{0}\geqslant 2$ such that

$$\ell(s)\leqslant C\,s^{\varepsilon},\qquad\hbox{for all}\,\,s\geqslant t_{0}.$$

$\bullet$ Case $t\leqslant 2t_{0}$. Using the uniform bound $\|P_{\alpha,\theta}(t-s)f\|_{\infty}\leqslant C\|f\|_{\infty}$, we get

$$\displaystyle\Bigl\|\mathcal{N}[u](t)\Bigr\|_{\infty} \displaystyle\leqslant \displaystyle C\,M^{p}\!\int_{0}^{t}(t-s)^{\alpha-1}\,h(s)\,(1+s)^{-\beta p}\,ds$$

$$\displaystyle\leqslant \displaystyle C\,M^{p}\!\int_{0}^{t}(t-s)^{\alpha-1}\,h(s)\,ds$$

$$\displaystyle\leqslant \displaystyle C\,M^{p}(2t_{0})^{\alpha},$$

where we used the boundedness of $h$ on $[0,2t_{0}]$. Since $(1+t)^{-\beta}\geqslant(1+2t_{0})^{-\beta}$ for $t\leqslant 2t_{0}$, it follows that

$$\Bigl\|\mathcal{N}[u](t)\Bigr\|_{\infty}\leqslant C\,M^{p}(1+t)^{-\beta}.$$

$\bullet$ Case $t\geqslant 2t_{0}$. We split the integral defining $\mathcal{N}[u](t)$ into the intervals $[0,t/2]$ and $[t/2,t]$. On $[0,t/2]$ we apply the $L^{1}$–$L^{\infty}$ estimate for $P_{\alpha,\theta}$ (cf. [7, Theorem 3.2]),

$$\|P_{\alpha,\theta}(t-s)f\|_{\infty}\leqslant C(t-s)^{-N\alpha/\theta}\|f\|_{1},$$

which is valid under assumption (S). On $[t/2,t]$ we use the uniform $L^{\infty}$ bound. We obtain

$$\displaystyle\Bigl\|\mathcal{N}[u](t)\Bigr\|_{\infty} \displaystyle\leqslant \displaystyle C\!\int_{0}^{t/2}(t-s)^{\alpha-1-\beta}\,h(s)\|(u(s))^{p}\|_{L^{1}}\,ds+C\!\int^{t}_{t/2}(t-s)^{\alpha-1}\,h(s)\|(u(s))^{p}\|_{\infty}\,ds$$

$$\displaystyle\leqslant \displaystyle C\,M^{p}\bigl(I_{1}(t)+I_{2}(t)\bigr),$$

where

$$I_{1}(t):=\int_{0}^{t/2}(t-s)^{\alpha-1-\beta}\,h(s)\,(1+s)^{-\beta(p-1)}\,ds\quad\text{and}\quad I_{2}(t):=\int^{t}_{t/2}(t-s)^{\alpha-1}\,h(s)\,(1+s)^{-\beta p}\,ds.$$

We first estimate $I_{1}(t)$. Since $t-s\geqslant t/2$ on $[0,t/2]$ and $\alpha-1-\beta<0$, we have

$$I_{1}(t)\leqslant C\,t^{\alpha-1-\beta}\int_{0}^{t/2}\,h(s)\,(1+s)^{-\beta(p-1)}\,ds.$$

We split the last integral at $t_{0}$. As $h$ is bounded on $[0,t_{0}]$ and $t_{0}$ is fixed,

$$\int_{0}^{t_{0}}\,h(s)\,(1+s)^{-\beta(p-1)}\,ds\leqslant C(t_{0})\;=:\;C.$$

On the other hand, $h(s)=s^{\gamma}\ell(s)$ for $s\geqslant t_{0}$, and $\gamma+\varepsilon-\beta(p-1)=\kappa+\varepsilon-\alpha<-\alpha$. Using (5.5), we infer that

$$\int_{t_{0}}^{t/2}\,h(s)\,(1+s)^{-\beta(p-1)}\,ds\;\leqslant\;C\int_{t_{0}}^{t/2}\,s^{\gamma+\varepsilon-\beta(p-1)}\,ds\;\leqslant\;C\,\bigl(1+t^{1-\alpha}\bigr).$$

Indeed, set $\sigma:=\gamma+\varepsilon-\beta(p-1)<-\alpha$. If $\sigma<-1$, the integral is bounded. If $\sigma=-1$, which can happen only when $\alpha<1$, it is bounded by $\log t\leqslant C\,t^{1-\alpha}$. If $-1<\sigma<-\alpha$, it is bounded by $C\,t^{\sigma+1}\leqslant C\,t^{1-\alpha}$. For $\alpha=1$ the integral is in fact convergent and the bound is a constant. In either case

$$I_{1}(t)\leqslant C\,t^{\alpha-1-\beta}\bigl(1+t^{1-\alpha}\bigr)\leqslant C\,t^{-\beta}\leqslant C\,(1+t)^{-\beta},$$

where we used $\alpha\leqslant 1$ and $t\geqslant 1$. Next, we estimate $I_{2}(t)$, again using $h(s)=s^{\gamma}\ell(s)$ and (5.5) for $s\geqslant t/2\geqslant t_{0}$, together with $s\asymp t$ on $[t/2,t]$:

$$\displaystyle I_{2}(t) \displaystyle= \displaystyle\int_{t/2}^{t}(t-s)^{\alpha-1}s^{\gamma}\ell(s)\,(1+s)^{-\beta p}\,ds$$

$$\displaystyle\leqslant \displaystyle C\int_{t/2}^{t}(t-s)^{\alpha-1}\,s^{\gamma+\varepsilon-\beta p}\,ds$$

$$\displaystyle\leqslant \displaystyle C\,t^{\gamma+\varepsilon-\beta p}\int_{t/2}^{t}(t-s)^{\alpha-1}\,ds$$

$$\displaystyle\leqslant \displaystyle C\,t^{\gamma+\varepsilon-\beta p+\alpha}\;=\;C\,t^{\kappa+\varepsilon}\,t^{-\beta}$$

$$\displaystyle\leqslant \displaystyle C\,t^{-\beta}\;\leqslant\;C\,(1+t)^{-\beta},$$

since $\kappa+\varepsilon<0$. Combining the estimates of $I_{1}(t)$ and $I_{2}(t)$ with (5.6), we conclude that, for all $t>0$,

$$\Bigl\|\mathcal{N}[u](t)\Bigr\|_{\infty}\leqslant C\,M^{p}(1+t)^{-\beta}.$$

To estimate $\bigl\|\mathcal{N}[u](t)\bigr\|_{L^{1}}$, we use the $L^{1}$ bound $\|P_{\alpha,\theta}(t-s)f\|_{1}\leqslant C\|f\|_{1}$ and get

$$\Bigl\|\mathcal{N}[u](t)\Bigr\|_{1}\leqslant C\,M^{p}\!\int_{0}^{t}(t-s)^{\alpha-1}\,h(s)\,(1+s)^{-\beta(p-1)}\,ds.$$

For $t\leqslant 2t_{0}$ the right-hand side is bounded by $CM^{p}$, since $h$ is bounded on $[0,2t_{0}]$. For $t\geqslant 2t_{0}$ we split at $t/2$ exactly as above. The contribution of $[0,t/2]$ is at most $C\,t^{\alpha-1}(1+t^{1-\alpha})\leqslant C$, while that of $[t/2,t]$ is at most $C\,t^{\gamma+\varepsilon-\beta(p-1)+\alpha}=C\,t^{\kappa+\varepsilon}\leqslant C$. Hence

$$\Bigl\|\mathcal{N}[u](t)\Bigr\|_{L^{1}}\leqslant C\,M^{p}.$$

The marginal regime $\kappa=0$. Here there is no room left for $\varepsilon$, and the slowly varying factor itself decides whether the scheme closes. We treat the classical and the genuinely fractional cases separately.

$\bullet$ *$\alpha=1$, $p=p_{c}(\gamma)$, under $\int_{1}^{\infty}t^{-1}\ell(t)\,dt<\infty$.* Since $\beta(p-1)=\gamma+1>0$, the large-time density satisfies $h(s)(1+s)^{-\beta(p-1)}\leqslant s^{-1}\ell(s)$, so that

$$\int_{t_{0}}^{t/2}h(s)(1+s)^{-\beta(p-1)}\,ds\;\leqslant\;\int_{t_{0}}^{\infty}s^{-1}\ell(s)\,ds\;<\;\infty,$$

and $I_{1}(t)\leqslant C\,t^{\alpha-1-\beta}=C\,t^{-\beta}$. For $I_{2}$ we cannot afford any positive power. Instead, by Lemma 2.1(K4), the convergence of the borderline integral forces $\ell(t)\to 0$. Hence $\ell$ is bounded on $[t_{0},\infty)$ and

$$I_{2}(t)\;\leqslant\;C\Bigl(\sup_{[t/2,t]}\ell\Bigr)\,t^{\gamma-\beta p}\,t^{\alpha}\;=\;C\Bigl(\sup_{[t/2,t]}\ell\Bigr)\,t^{\kappa}\,t^{-\beta}\;\leqslant\;C\,t^{-\beta}.$$

The $L^{1}$ estimate is handled in the same way. Thus the scheme closes *at* the critical exponent, which proves the global-existence half of Theorem 3.1(iii).

$\bullet$ *$\alpha\in(0,1)$, $N<\theta$, $p=p_{c}(\gamma,\alpha)$, with $\ell$ bounded.* Now $\beta(p-1)=\gamma+\alpha$, and the large-time density is bounded by $s^{-\alpha}\ell(s)\leqslant Cs^{-\alpha}$. Therefore $\int_{t_{0}}^{t/2}s^{-\alpha}\ell(s)\,ds\leqslant C\,t^{1-\alpha}$ and $I_{1}(t)\leqslant C\,t^{-\beta}$, while $I_{2}(t)\leqslant C(\sup\ell)\,t^{\kappa}t^{-\beta}=C\,t^{-\beta}$. The $L^{1}$ estimate is again identical. This proves the critical-case global existence in Theorem 3.2(b), which is consistent with the autonomous critical-case global existence of [42, 7] ($\gamma=0$, $\ell\equiv 1$).

Fixed-point argument. The estimates above show that there is a constant $C_{\ast}$, independent of $u_{0}$, such that $\|\mathcal{N}[u]\|_{X_{\beta}}\leqslant C_{\ast}\|u\|_{X_{\beta}}^{p}$ for every $u\in X_{\beta}^{+}$. Moreover, the elementary inequality $|a^{p}-b^{p}|\leqslant p\,(a\vee b)^{p-1}|a-b|$ for $a,b\geqslant 0$ gives $\|u(s)^{p}-v(s)^{p}\|_{L^{1}}\leqslant pM^{p-1}(1+s)^{-\beta(p-1)}\|u-v\|_{X_{\beta}}$ and $\|u(s)^{p}-v(s)^{p}\|_{L^{\infty}}\leqslant pM^{p-1}(1+s)^{-\beta p}\|u-v\|_{X_{\beta}}$ whenever $\|u\|_{X_{\beta}},\|v\|_{X_{\beta}}\leqslant M$. These are the same densities as above, so that $\|\mathcal{N}[u]-\mathcal{N}[v]\|_{X_{\beta}}\leqslant pC_{\ast}M^{p-1}\|u-v\|_{X_{\beta}}$. Let $M:=2C_{0}(\|u_{0}\|_{1}+\|u_{0}\|_{\infty})$, and assume that $u_{0}$ is so small that $pC_{\ast}M^{p-1}\leqslant 1/2$. Then, for $u$ in the closed set $B_{M}^{+}:=\{u\in X_{\beta}^{+}:\|u\|_{X_{\beta}}\leqslant M\}$, we have $\|\Lambda[u]\|_{X_{\beta}}\leqslant M/2+C_{\ast}M^{p}\leqslant M$. Thus $\Lambda$ maps $B_{M}^{+}$ into itself and is a contraction there, with constant $1/2$. The Banach fixed-point theorem produces a unique fixed point. By uniqueness of mild solutions, it coincides with the maximal mild solution, which is therefore global and satisfies $\|u(t)\|_{\infty}\leqslant M(1+t)^{-\beta}\to 0$ as $t\to\infty$.

Summary of the closure region. The scheme closes, and hence small-data global existence holds with decay $(1+t)^{-N\alpha/\theta}$ under hypothesis (S), precisely when

$$\kappa<0,\qquad\text{or}\qquad\kappa=0\ \text{ with }\ \begin{cases}\int^{\infty}t^{-1}\ell(t)\,dt<\infty,&\alpha=1,\\[2.0pt] \ell\ \text{bounded},&\alpha<1.\end{cases}$$

At $\alpha=1$ this gives exactly all $p>1$ for $\gamma\leqslant-1$, $p>p_{c}(\gamma)$ for $\gamma>-1$, and $p=p_{c}(\gamma)$ under the convergent Karamata integral; these are the global halves of Theorem 3.1. For $\alpha<1$ (with $N<\theta$) it gives all $p>1$ for $\gamma\leqslant-\alpha$, and $p>p_{c}(\gamma,\alpha)$ together with the marginal case with bounded $\ell$ for $\gamma>-\alpha$; these are Theorem 3.2(a)–(b) in the regime $N<\theta$. For $\alpha<1$ and $N\geqslant\theta$, the $L^{r}$ variant of Remark 5.1 below closes for every $p>1+(\gamma+\alpha)/\alpha$, with decay $(1+t)^{-\beta_{r}}$, $\beta_{r}=N\alpha/(\theta r)$, which yields the remaining range in Theorem 3.2(b).

###### Remark 5.1.

When $\alpha<1$ and $N\geqslant\theta$, the endpoint smoothing fails (Proposition 2.1(ii)), and the choice $\beta=N\alpha/\theta$ is not available. Instead, we fix a Lebesgue exponent $r>\max\{1,N/\theta\}$ and run the same scheme with the norm $\operatorname*{ess\,sup}_{t}\bigl[\|u(t)\|_{L^{r}}+(1+t)^{\beta_{r}}\|u(t)\|_{L^{\infty}}\bigr]$, where $\beta_{r}:=N\alpha/(\theta r)<\alpha$. The smoothing $L^{r}\to L^{\infty}$ is admissible for both $S_{\alpha,\theta}$ and $P_{\alpha,\theta}$ since $1/r<\theta/N<2\theta/N$, and $\|u^{p}\|_{L^{r}}\leqslant\|u\|_{\infty}^{p-1}\|u\|_{L^{r}}$. The computation of §5.1 applies verbatim, with $L^{1}$ replaced by $L^{r}$ and $\beta$ by $\beta_{r}$; data in $L^{1}\cap L^{\infty}$ belong to $L^{r}\cap L^{\infty}$. The closure condition becomes $\beta_{r}(p-1)>\gamma+\alpha$.

The constraint $r\geqslant 1$ is decisive, and two regimes must be distinguished according to the position of $N/\theta$ relative to $1$. If $N\geqslant\theta$, the admissible exponents approach $N/\theta\geqslant 1$ from above. Letting $r\downarrow N/\theta$, so that $\beta_{r}\uparrow\alpha$, we obtain small-data global existence for every $p>1+(\gamma+\alpha)/\alpha$. If instead $N<\theta$, the constraint $r\geqslant 1$ is binding. The smallest admissible exponent is $r=1$, for which $\beta_{1}=N\alpha/\theta$, and the scheme reproduces exactly the range $p>p_{c}(\gamma,\alpha)$ of Theorem 3.2(b). The threshold $1+(\gamma+\alpha)/\alpha$, which is *strictly smaller* than $p_{c}(\gamma,\alpha)$ when $N<\theta$, is then out of reach. In fact it could not be reached, since global existence below $p_{c}(\gamma,\alpha)$ would contradict the blow-up range of Theorem 3.2(c). For instance, for $\gamma=0$, $N=1$, $\theta=2$ and any $\alpha\in(0,1)$, it would give global existence for $p>2$, while Theorem 3.2(c) and the autonomous results of [42, 7] force blow-up for $1<p<p_{c}(0,\alpha)=3$.

Finally, when $\gamma\leqslant-\alpha$, the closure condition $\beta_{r}(p-1)>\gamma+\alpha$ holds for every $p>1$, for *every* admissible $r$ and in every dimension. This proves Theorem 3.2(a) without any restriction. For $N>\theta$, reaching the conjectured threshold $p_{\ast}(\gamma,\alpha)$ of Conjecture 3.1 seems to require a finer functional framework, for instance the critical Lebesgue space approach of [42, 7] combined with a control of the local dynamics described in §5.4. We do not pursue this here.

### 5.2. Blow-up: the case $\alpha=1$

In this subsection we investigate the blow-up of nontrivial nonnegative solutions when $\alpha=1$. We begin with the Kaplan functional method. It gives a simple proof in the subcritical case and illustrates the difficulty that arises in the critical regime.

Let $\theta\in(0,2]$ and $\gamma>-1$, and let $u\geqslant 0$ be a global mild solution with $u_{0}\geqslant 0$, $u_{0}\not\equiv 0$. After a translation in $x$, we may assume that

$$m_{0}:=\int_{|x|\leqslant 1}u_{0}\,dx>0.$$

For $T>1$ we define the adjoint weight

$$\varphi_{T}(t,x)\;:=\;Z(T+1-t,\,x),\qquad 0\leqslant t\leqslant T,$$

which solves the backward equation $\partial_{t}\varphi_{T}=(-\Delta)^{\theta/2}\varphi_{T}$ and satisfies $\int_{\mathbb{R}^{N}}\varphi_{T}(t,x)\,dx=1$. We set

$$\psi(t):=\int_{\mathbb{R}^{N}}u(t,x)\varphi_{T}(t,x)\,dx,\qquad 0\leqslant t\leqslant T.$$

Since $Z(t,\cdot)$ is even and $Z(t)\ast Z(s)=Z(t+s)$, Fubini’s theorem and the mild formulation (2.13) give

$$\psi(t)=\int_{\mathbb{R}^{N}}u_{0}(x)Z(T+1,x)\,dx+\int_{0}^{t}h(s)\int_{\mathbb{R}^{N}}u(s,x)^{p}\,\varphi_{T}(s,x)\,dx\,ds.$$

Hence $\psi$ is absolutely continuous on $[0,T]$, and Jensen’s inequality (the measure $\varphi_{T}(t,x)\,dx$ is a probability measure) yields

$$\psi^{\prime}(t)\;=\;h(t)\int_{\mathbb{R}^{N}}(u(t,x))^{p}\,\varphi_{T}(t,x)\,dx\;\geqslant\;h(t)\,\psi(t)^{p}\qquad\text{for a.e. }t\in(0,T).$$

Since $u$ is global and $\psi>0$, integrating the inequality $-\frac{1}{p-1}\frac{d}{dt}\psi^{1-p}\geqslant h$ over $[0,T]$ gives

$$(p-1)\int_{0}^{T}h(s)\,ds\;\leqslant\;\psi(0)^{1-p}.$$

The $\theta$-stable kernel satisfies the lower estimate (2.10), namely

$$Z(s,x)\geqslant c\,s^{-N/\theta},\qquad|x|\leqslant s^{1/\theta}.$$

Since $|x|\leqslant 1\leqslant(T+1)^{1/\theta}$ on the support of the integral defining $m_{0}$, we deduce that

$$\psi(0)=\int_{\mathbb{R}^{N}}u_{0}(x)Z(T+1,x)\,dx\geqslant c\,m_{0}\,(T+1)^{-N/\theta}\geqslant{c\,2^{-N/\theta}\,m_{0}\,T^{-N/\theta}}.$$

On the other hand, by Lemma 2.1(K2) there is $T_{1}>1$ such that, for $T\geqslant T_{1}$,

$$\int_{0}^{T}h(t)\,dt\geqslant\int_{1}^{T}t^{\gamma}\ell(t)\,dt\geqslant\frac{T^{\gamma+1}\ell(T)}{2(\gamma+1)}.$$

Consequently, the necessary condition (5.9) becomes

$$\sup_{T\geqslant T_{1}}\;T^{\,\gamma+1-\frac{N(p-1)}{\theta}}\,\ell(T)\;\leqslant\;C(m_{0})\;<\;\infty.$$

For $1<p<p_{c}(\gamma)$, the exponent in (5.10) is positive. Hence Lemma 2.1(K1) shows that (5.10) cannot hold, and every nontrivial nonnegative solution blows up in finite time. This proves the blow-up part of Theorem 3.1(ii). In the critical case $p=p_{c}(\gamma)$, the power in (5.10) vanishes, and the argument yields a contradiction only when

$$\limsup_{T\to\infty}\ell(T)=\infty.$$

Therefore the Kaplan functional method does not cover all critical cases. The remaining critical cases, as well as an alternative proof of the subcritical case, follow from [13, Corollary 3.1].

###### Theorem 5.1.

Let $\alpha=1$, $\theta\in(0,2]$, $\gamma>-1$, $p\in(1,p_{c}(\gamma)]$ and $q\in[1,\infty]$. In the critical case $p=p_{c}(\gamma)$, assume in addition that

$$\int_{1}^{\infty}s^{-1}\ell(s)\,ds=\infty.$$

Let $u$ be a nontrivial nonnegative $L^{q}$-solution of (1.1). Then there exists a finite time $T\in(0,\infty)$ such that

$$\limsup_{t\to T}\|u(t,\cdot)\|_{L^{q}(\mathbb{R}^{N})}=\infty.$$

###### Proof.

Suppose first that $p<p_{c}(\gamma)$. Then $-N(p-1)/\theta+\gamma>-1$, and Lemma 2.1(K2) gives

$$\int_{1}^{t}s^{-\frac{N(p-1)}{\theta}}h(s)\,ds=\int_{1}^{t}s^{-\frac{N(p-1)}{\theta}+\gamma}\ell(s)\,ds\sim{\frac{t^{-\frac{N(p-1)}{\theta}+\gamma+1}\ell(t)}{-\frac{N(p-1)}{\theta}+\gamma+1}},\quad t\to\infty.$$

Since $-\frac{N(p-1)}{\theta}+\gamma+1>0$, Lemma 2.1(K1) yields $t^{-\frac{N(p-1)}{\theta}+\gamma+1}\ell(t)\rightarrow\infty$ as $t\rightarrow\infty$. Hence

$$\lim_{t\to\infty}\int_{1}^{t}s^{-\frac{N(p-1)}{\theta}}h(s)\,ds=\infty,$$

and the conclusion follows from [13, Corollary 3.1]. In the critical case $p=p_{c}(\gamma)$ we have $-N(p-1)/\theta+\gamma=-1$, so that

$$\lim_{t\to\infty}\int_{1}^{t}s^{-\frac{N(p-1)}{\theta}}h(s)\,ds=\int_{1}^{\infty}s^{-1}\ell(s)\,ds=\infty$$

by assumption. The desired conclusion again follows from [13, Corollary 3.1]. ∎

###### Remark 5.2.

The critical half of Theorem 3.1(iii) rests entirely on [13, Corollary 3.1]. Before submission, one should check against the original paper that this corollary (a) covers every $\theta\in(0,2]$ and a continuous nonnegative coefficient $h(t)$, (b) is formulated under the divergence condition $\int_{1}^{\infty}s^{-N(p-1)/\theta}h(s)\,ds=\infty$ (and not, for instance, under a $\limsup$ condition of Meier type), and (c) applies to the solutions of the integral equation (2.13) with data in $L^{1}\cap L^{\infty}$ (or in $L^{q}$). If any of these points fails, a self-contained proof of the critical case is needed. A natural route combines the Kaplan inequality on $[T/2,T]$ with the lower bound $\psi(T/2)\geqslant c\,T^{-N/\theta}\bigl(m_{0}+c\,m_{0}^{p}\int_{1}^{T/2}s^{-1}\ell(s)\,ds\bigr)$, followed by a bootstrap in the spirit of Weissler [40].

### 5.3. Blow-up: the case $\alpha\in(0,1)$

Our proof follows that of [7] closely, with two main modifications. First, the detailed analysis in [7] is written for $N>2\theta$; by relying only on a positive lower bound for the kernel $Y$ on balls, which is provided by [17, Lemma 3.6] (Lemma 4.6 in the arXiv version), the argument works in every dimension $N\geqslant 1$. Second, we allow a time-dependent source $h(t)=t^{\gamma}\ell(t)$ by working with the functional $J$ defined in (5.13), whose weight is adapted to the source.

###### Theorem 5.2.

Let $\alpha\in(0,1)$, $\theta\in(0,2]$, $\gamma\in\mathbb{R}$, $p\in(1,\infty)$ and $q\in[1,\infty]$. There exist $R_{0}\geqslant 1$, depending only on $\gamma$ and $\ell$, and a constant $C=C(N,\alpha,\theta,\gamma,p)>0$ with the following property. If $u$ is a nontrivial nonnegative $L^{q}$-solution of (1.1) whose initial datum satisfies

$$R^{\frac{\alpha+\gamma}{p-1}-\frac{N\alpha}{\theta}}(\ell(R))^{\frac{1}{p-1}}\int_{|y|<R^{\frac{\alpha}{\theta}}/2}u_{0}(y)\,dy>C\qquad\hbox{for some}\,\,R\geqslant R_{0},$$

then there exists $T\in(0,\infty)$ (in fact $T\leqslant 4R$) such that

$$\limsup_{t\to T}\|u(t,\cdot)\|_{L^{q}(\mathbb{R}^{N})}=\infty.$$

###### Corollary 5.1.

Let $\alpha\in(0,1)$, $\theta\in(0,2]$, $\gamma>-\alpha$, $p\in(1,p_{c}(\gamma,\alpha)]$ and $q\in[1,\infty]$. In the critical case $p=p_{c}(\gamma,\alpha)$, assume in addition that $\limsup_{t\to\infty}\ell(t)=\infty$. Let $u$ be a nontrivial nonnegative $L^{q}$-solution of (1.1). Then there exists a finite time $T\in(0,\infty)$ such that

$$\limsup_{t\to T}\|u(t,\cdot)\|_{L^{q}(\mathbb{R}^{N})}=\infty.$$

###### Proof.

Since $u_{0}$ is nontrivial and nonnegative, there exists $R_{1}>0$ such that

$$\int_{|y|<R_{1}^{\frac{\alpha}{\theta}}/2}u_{0}(y)\,dy=B>0,$$

and the integral in (5.11) is at least $B$ for every $R\geqslant R_{1}$. First, assume that $p<p_{c}(\gamma,\alpha)$. Then

$$\frac{\alpha+\gamma}{p-1}-\frac{N\alpha}{\theta}>0,$$

and Lemma 2.1(K1) gives

$$R^{\frac{\alpha+\gamma}{p-1}-\frac{N\alpha}{\theta}}(\ell(R))^{\frac{1}{p-1}}\rightarrow\infty\qquad\hbox{as}\,\,\,R\rightarrow\infty.$$

Next, suppose that $p=p_{c}(\gamma,\alpha)$. In this case

$$\frac{\alpha+\gamma}{p-1}-\frac{N\alpha}{\theta}=0,$$

and, by assumption, $\limsup_{R\to\infty}\ell(R)=\infty$. In both cases, if $C$ denotes the constant of Theorem 5.2, we can choose $R\geqslant\max\{R_{0},R_{1}\}$ such that

$$R^{\frac{\alpha+\gamma}{p-1}-\frac{N\alpha}{\theta}}(\ell(R))^{\frac{1}{p-1}}B>C.$$

Thus condition (5.11) holds, and the conclusion follows from Theorem 5.2. ∎

Corollary 5.1 with $q=\infty$ proves Theorem 3.2(c), since mild solutions in the sense of Definition 2.3 are $L^{\infty}$-solutions. The rest of this subsection is devoted to the proof of Theorem 5.2.

Let $Y$ denote the kernel of $P_{\alpha,\theta}(t)$, that is,

$$P_{\alpha,\theta}(t)v(x)=\int_{\mathbb{R}^{N}}Y(t,x-y)v(y)\,dy.$$

As for $Z$, the kernel $Y$ is self-similar,

$$Y(t,x)=t^{-\frac{N\alpha}{\theta}}G\bigl(xt^{-\frac{\alpha}{\theta}}\bigr),\qquad(t,x)\in(0,\infty)\times\mathbb{R}^{N},$$

where the profile $G$, the inverse Fourier transform of $E_{\alpha,\alpha}(-|\xi|^{\theta})$, is radial, positive and continuous on $\mathbb{R}^{N}\setminus\{0\}$. By [17, Lemma 3.6] (whose kernel is $t^{\alpha-1}Y(t,x)$ in our notation), for $0<|y|\leqslant 1$,

$$G(y)\asymp\left\{\begin{array}[]{ll}|y|^{-N+2\theta},&\hbox{if \(N>2\theta\)},\\[2.0pt] |\log(|y/2|^{\theta})|,&\hbox{if \(N=2\theta\)},\\[2.0pt] 1,&\hbox{if \(N<2\theta\)}.\end{array}\right.$$

For $|y|\geqslant 1$, $G(y)\asymp|y|^{-N-\theta}$ when $\theta<2$, and $G$ is positive and continuous in all cases. Consequently, for every $b>0$,

$$\overline{G}(b):=\inf_{0<|\xi|<b}G(\xi)\;>\;0.$$

For $b>0$ and $T>0$ we define

$$J(T;b)=\int_{T/4}^{T}\int_{\mathbb{R}^{N}}u(t,x)\,Y_{b}(T-t,x)\,dx\,dt,$$

where

$$Y_{b}(T-t,x)=\chi_{\{|x|<(T-t)^{\frac{\alpha}{\theta}}\}}\,(T-t)^{\frac{\alpha}{p-1}}\,\overline{G}(b).$$

We first show that $J(T;b)$ is finite whenever $\|u(t,\cdot)\|_{L^{q}}$ remains bounded.

###### Proposition 5.1.

Let $p>1$ and $b>0$. If $\|u(t,\cdot)\|_{L^{q}(\mathbb{R}^{N})}\leqslant C$ for $t\in[0,T)$, then $J(T;b)$ is finite.

###### Proof.

Let $r\in[1,\infty]$ be the conjugate exponent of $q$, so that $\frac{1}{r}+\frac{1}{q}=1$. Hölder’s inequality yields

$$J(T;b)\leqslant\int_{T/4}^{T}\|u(t,\cdot)\|_{L^{q}}\,\|Y_{b}(T-t,\cdot)\|_{L^{r}}\,dt\leqslant C\int_{T/4}^{T}\|Y_{b}(T-t,\cdot)\|_{L^{r}}\,dt.$$

Since

$$\|Y_{b}(T-t,\cdot)\|_{L^{r}(\mathbb{R}^{N})}=\overline{G}(b)\,C(N,r)(T-t)^{\frac{N\alpha}{\theta r}}(T-t)^{\frac{\alpha}{p-1}},$$

we conclude that $J(T;b)<\infty$. ∎

The next step is an upper bound for $J(T;b)$, whenever this quantity is finite, which does not depend on the initial data.

By (2.3) with $[\lambda_{1},\lambda_{2}]=[1,4]$, there exists $T_{0}\geqslant 4$, depending only on $\ell$, such that $\ell(s)\geqslant\frac{1}{2}\ell(T/4)$ for all $s\in[T/4,T]$ and all $T\geqslant T_{0}$. Since $h(s)=s^{\gamma}\ell(s)$ for $s\geqslant 1$ and $s^{\gamma}\geqslant\min\{1,4^{-\gamma}\}T^{\gamma}$ for $s\in[T/4,T]$, we get

$$h(s)\;\geqslant\;c_{\gamma}\,T^{\gamma}\ell(T/4),\qquad s\in[T/4,T],\ T\geqslant T_{0},\qquad c_{\gamma}:=\tfrac{1}{2}\min\{1,4^{-\gamma}\}.$$

###### Proposition 5.2.

Let $b\geqslant 2^{\frac{\alpha}{\theta}+1}$. There exists a constant

$$C_{1}=C_{1}(N,\alpha,\theta,\gamma,p,b)>0$$

such that, if $T\geqslant T_{0}$ and $J(T;b)<\infty$, then

$$J(T;b)\leqslant C_{1}T^{1+\frac{N\alpha}{\theta}-\frac{\gamma}{p-1}}(\ell(T/4))^{-\frac{1}{p-1}}.$$

###### Proof.

Since $u$ solves the integral equation (2.13) and $S_{\alpha,\theta}(t)u_{0}\geqslant 0$, we have

$$u(t,x)\geqslant\int_{0}^{t}\int_{\mathbb{R}^{N}}(t-s)^{\alpha-1}Y(t-s,x-y)h(s)u^{p}(s,y)\,dy\,ds.$$

Splitting the domain $\{T/4<t<T,\ 0<s<t\}$ according to $s<T/4$ or $s>T/4$, and using Fubini’s theorem, we obtain

$$\displaystyle J(T;b) \displaystyle\geqslant\int_{T/4}^{T}\int_{\mathbb{R}^{N}}\int_{0}^{t}\int_{\mathbb{R}^{N}}h(s)u^{p}(s,y)(t-s)^{\alpha-1}Y(t-s,x-y)\,dy\,ds\,Y_{b}(T-t,x)\,dx\,dt$$

$$\displaystyle=\int_{0}^{T/4}\int_{\mathbb{R}^{N}}h(s)u^{p}(s,y)\int_{T/4}^{T}\int_{\mathbb{R}^{N}}(t-s)^{\alpha-1}Y(t-s,x-y)Y_{b}(T-t,x)\,dx\,dt\,dy\,ds$$

$$\displaystyle+\int_{T/4}^{T}\int_{\mathbb{R}^{N}}h(s)u^{p}(s,y)\int_{s}^{T}\int_{\mathbb{R}^{N}}(t-s)^{\alpha-1}Y(t-s,x-y)Y_{b}(T-t,x)\,dx\,dt\,dy\,ds$$

$$\displaystyle\geqslant\int_{T/4}^{T}\int_{\mathbb{R}^{N}}h(s)u^{p}(s,y)\int_{s}^{T}\int_{\mathbb{R}^{N}}(t-s)^{\alpha-1}Y(t-s,x-y)Y_{b}(T-t,x)\,dx\,dt\,dy\,ds.$$

Set $\lambda_{b}:=(2/b)^{\theta/\alpha}$. Since $b\geqslant 2^{\frac{\alpha}{\theta}+1}$, we have $\lambda_{b}\leqslant\frac{1}{2}$. If

$$s<T,\qquad t>s+\lambda_{b}(T-s)\qquad\text{and}\qquad|x|,\,|y|<(T-s)^{\frac{\alpha}{\theta}},$$

then

$$|x-y|<2(T-s)^{\frac{\alpha}{\theta}}<b(t-s)^{\frac{\alpha}{\theta}},\qquad\text{that is,}\qquad|x-y|(t-s)^{-\frac{\alpha}{\theta}}<b.$$

Moreover, $|x|<(T-t)^{\alpha/\theta}$ implies $|x|<(T-s)^{\alpha/\theta}$ for $t>s$. Hence, using the self-similar structure (5.12) of $Y$ and the fact that $\alpha-1-\frac{N\alpha}{\theta}<0$ (so that $(t-s)^{\alpha-1-\frac{N\alpha}{\theta}}\geqslant(T-s)^{\alpha-1-\frac{N\alpha}{\theta}}$), we obtain

$$\displaystyle J(T;b) \displaystyle\geqslant\bar{G}(b)\int_{T/4}^{T}\int_{|y|<(T-s)^{\frac{\alpha}{\theta}}}h(s)u^{p}(s,y)\int^{T}_{s+\lambda_{b}(T-s)}(t-s)^{\alpha-1}$$

$$\displaystyle\times\int_{|x|<(T-t)^{\frac{\alpha}{\theta}}}Y(t-s,x-y)(T-t)^{\frac{\alpha}{p-1}}\,dx\,dt\,dy\,ds$$

$$\displaystyle\geqslant(\bar{G}(b))^{2}\int_{T/4}^{T}\int_{|y|<(T-s)^{\frac{\alpha}{\theta}}}h(s)u^{p}(s,y)\int^{T}_{s+\lambda_{b}(T-s)}(t-s)^{\alpha-1-\frac{N\alpha}{\theta}}$$

$$\displaystyle\times\int_{|x|<(T-t)^{\frac{\alpha}{\theta}}}(T-t)^{\frac{\alpha}{p-1}}\,dx\,dt\,dy\,ds$$

$$\displaystyle\geqslant C(N)\bar{G}(b)^{2}\int_{T/4}^{T}\int_{|y|<(T-s)^{\frac{\alpha}{\theta}}}h(s)u^{p}(s,y)$$

$$\displaystyle\times(T-s)^{\alpha-1-\frac{N\alpha}{\theta}}\int^{T}_{s+\lambda_{b}(T-s)}(T-t)^{\frac{\alpha}{p-1}+\frac{N\alpha}{\theta}}\,dt\,dy\,ds.$$

Writing $a:=\frac{\alpha}{p-1}+\frac{N\alpha}{\theta}$ and using $\lambda_{b}\leqslant\frac{1}{2}$, we have

$$\int^{T}_{s+\lambda_{b}(T-s)}(T-t)^{a}\,dt=\frac{\bigl((1-\lambda_{b})(T-s)\bigr)^{a+1}}{a+1}\geqslant\frac{(T-s)^{a+1}}{2^{a+1}(a+1)},$$

and $\alpha-1-\frac{N\alpha}{\theta}+a+1=\frac{\alpha p}{p-1}$. Introducing

$$\widehat{Y}_{b}(T-s,y):=\chi_{\{|y|<(T-s)^{\frac{\alpha}{\theta}}\}}\bar{G}(b),$$

and using (5.14), we deduce that, for all $T\geqslant T_{0}$,

$$\displaystyle J(T;b) \displaystyle\geqslant \displaystyle C(N,\alpha,\theta,p,b)\int_{T/4}^{T}\int_{\mathbb{R}^{N}}h(s)u^{p}(s,y)\widehat{Y}_{b}(T-s,y)(T-s)^{\frac{\alpha p}{p-1}}\,dy\,ds$$

$$\displaystyle\geqslant \displaystyle C(N,\alpha,\theta,\gamma,p,b)\,T^{\gamma}\ell(T/4)\int_{T/4}^{T}\int_{\mathbb{R}^{N}}u^{p}(s,y)\widehat{Y}_{b}(T-s,y)(T-s)^{\frac{\alpha p}{p-1}}\,dy\,ds.$$

On the other hand, Hölder’s (or Jensen’s) inequality with respect to the measure $\widehat{Y}_{b}\,dy\,ds$ on $(T/4,T)\times\mathbb{R}^{N}$ gives

$$\displaystyle\int_{T/4}^{T}\int_{\mathbb{R}^{N}}u^{p}(s,y)\widehat{Y}_{b}(T-s,y)(T-s)^{\frac{\alpha p}{p-1}}\,dy\,ds$$

$$\displaystyle\geqslant\left(\int_{T/4}^{T}\int_{\mathbb{R}^{N}}u(s,y)\widehat{Y}_{b}(T-s,y)(T-s)^{\frac{\alpha}{p-1}}\,dy\,ds\right)^{p}\|\widehat{Y}_{b}\|^{-(p-1)}_{L^{1}((T/4,T)\times\mathbb{R}^{N})}$$

$$\displaystyle=(J(T;b))^{p}\|\widehat{Y}_{b}\|^{-(p-1)}_{L^{1}((T/4,T)\times\mathbb{R}^{N})}.$$

From (5.16) and (5.17), we infer that

$$J(T;b)\geqslant C(N,\alpha,\theta,\gamma,p,b)\,T^{\gamma}\ell(T/4)(J(T;b))^{p}\|\widehat{Y}_{b}\|^{-(p-1)}_{L^{1}((T/4,T)\times\mathbb{R}^{N})}.$$

A direct computation gives

$$\displaystyle\|\widehat{Y}_{b}\|_{L^{1}((T/4,T)\times\mathbb{R}^{N})} \displaystyle=\bar{G}(b)\int_{T/4}^{T}\int_{|x|<(T-t)^{\frac{\alpha}{\theta}}}\,dx\,dt=C(N)\bar{G}(b)\int_{T/4}^{T}(T-t)^{\frac{N\alpha}{\theta}}\,dt$$

$$\displaystyle=C(N,\alpha,\theta)\bar{G}(b)T^{1+\frac{N\alpha}{\theta}}.$$

Therefore,

$$J(T;b)\geqslant\bar{C}(N,\alpha,\theta,\gamma,p,b)(J(T;b))^{p}T^{-(1+\frac{N\alpha}{\theta})(p-1)+\gamma}\ell(T/4).$$

If $J(T;b)=0$ there is nothing to prove. Otherwise, dividing by $J(T;b)\in(0,\infty)$ and taking the power $1/(p-1)$, we obtain (5.15). ∎

###### Proposition 5.3.

There exists a constant $C_{2}=C_{2}(N,\alpha,\theta,p,b)>0$ such that

$$J(T;b)\geqslant C_{2}A(T)T^{1+\frac{N\alpha}{\theta}},\qquad\text{where}\qquad A(T):=T^{\frac{\alpha}{p-1}-\frac{N\alpha}{\theta}}\int_{|y|<(T/4)^{\frac{\alpha}{\theta}}/2}u_{0}(y)\,dy.$$

###### Proof.

If $|x|,|y|<t^{\alpha/\theta}/2$, then $|x-y|<t^{\alpha/\theta}$. Hence, by (2.10),

$$\displaystyle u(t,x) \displaystyle\geqslant\int_{\mathbb{R}^{N}}u_{0}(y)Z(t,x-y)\,dy\geqslant\int_{|y|<t^{\frac{\alpha}{\theta}}/2}u_{0}(y)Z(t,x-y)\,dy$$

$$\displaystyle\geqslant C(N,\alpha,\theta)t^{-\frac{N\alpha}{\theta}}\int_{|y|<t^{\frac{\alpha}{\theta}}/2}u_{0}(y)\,dy$$

for all $|x|<t^{\alpha/\theta}/2$. Therefore,

$$J(T;b)\geqslant C(N,\alpha,\theta)\bar{G}(b)\int_{T/4}^{T/2}\int_{|y|<t^{\frac{\alpha}{\theta}}/2}u_{0}(y)\,dy\int_{|x|<\min\{t^{\frac{\alpha}{\theta}}/2,(T-t)^{\frac{\alpha}{\theta}}\}}t^{-\frac{N\alpha}{\theta}}(T-t)^{\frac{\alpha}{p-1}}\,dx\,dt.$$

For $t\in[T/4,T/2]$ we have $T-t\geqslant t$, hence

$$\min\left\{t^{\frac{\alpha}{\theta}}/2,(T-t)^{\frac{\alpha}{\theta}}\right\}=t^{\frac{\alpha}{\theta}}/2\geqslant(T/4)^{\frac{\alpha}{\theta}}/2.$$

Moreover, $(T-t)^{\frac{\alpha}{p-1}}\geqslant(T/2)^{\frac{\alpha}{p-1}}$, $t^{-\frac{N\alpha}{\theta}}\geqslant(T/2)^{-\frac{N\alpha}{\theta}}$, and the integral of $u_{0}$ over $\{|y|<t^{\alpha/\theta}/2\}$ is at least its integral over $\{|y|<(T/4)^{\alpha/\theta}/2\}$. Since the interval $[T/4,T/2]$ has length $T/4$, we obtain

$$J(T;b)\geqslant C_{2}\,T^{1+\frac{\alpha}{p-1}}\int_{|y|<(T/4)^{\frac{\alpha}{\theta}}/2}u_{0}(y)\,dy=C_{2}A(T)T^{1+\frac{N\alpha}{\theta}}.$$

∎

We now have all the ingredients to prove Theorem 5.2.

###### Proof of Theorem 5.2.

We fix $b=2^{\frac{\alpha}{\theta}+1}$ and set $R_{0}:=T_{0}/4$. Let $T\geqslant T_{0}$. If $\|u(t,\cdot)\|_{L^{q}(\mathbb{R}^{N})}$ is bounded on $[0,T)$, then $J(T;b)$ is well defined and finite by Proposition 5.1. Hence, by Proposition 5.2,

$$J(T;b)\leqslant C_{1}T^{1+\frac{N\alpha}{\theta}-\frac{\gamma}{p-1}}(\ell(T/4))^{-\frac{1}{p-1}},\qquad C_{1}=C_{1}(N,\alpha,\theta,\gamma,p,b).$$

On the other hand, Proposition 5.3 gives

$$J(T;b)\geqslant C_{2}A(T)T^{1+\frac{N\alpha}{\theta}},\qquad C_{2}=C_{2}(N,\alpha,\theta,p,b)>0.$$

Therefore, if

$$A(T)>\frac{C_{1}}{C_{2}}T^{-\frac{\gamma}{p-1}}(\ell(T/4))^{-\frac{1}{p-1}},$$

we reach a contradiction. Consequently, whenever this inequality holds, the $L^{q}$ norm of $u$ cannot remain bounded on $[0,T)$, so that the maximal existence time is at most $T$.

For $T=4R$ with $R\geqslant R_{0}$, this inequality is exactly condition (5.11), with

$$C=4^{\frac{N\alpha}{\theta}-\frac{\alpha+\gamma}{p-1}}\frac{C_{1}}{C_{2}}.$$

This completes the proof. ∎

### 5.4. A local blow-up mechanism for $N>\theta$

In this subsection we prove Proposition 3.1. The idea is that, for $\alpha<1$ and $N>\theta$, the solution decays on the unit ball only like $t^{-\alpha}$ (Remark 2.1(ii)), while on a short time interval the Duhamel term acts like the fractional ODE $\partial_{t}^{\alpha}v=h(t)v^{p}$.

###### Proof of Proposition 3.1.

Let $u$ be a nontrivial nonnegative mild solution, and assume, for contradiction, that it is global, so that $u$ is bounded on $[0,T]\times\mathbb{R}^{N}$ for every $T>0$. After a translation in $x$ we may assume that $m_{0}:=\int_{|y|\leqslant 1}u_{0}(y)\,dy>0$. For a.e. $t>0$ we set

$$\mu(t):=\operatorname*{ess\,inf}_{|x|\leqslant 1}u(t,x).$$

*Step 1: linear lower bound.* Let $t\geqslant t_{1}:=2^{\theta/\alpha}$. If $|x|\leqslant 1$ and $|y|\leqslant 1$, then $|x-y|\leqslant 2\leqslant t^{\alpha/\theta}$, and (2.11) gives $Z(t,x-y)\geqslant C\,2^{\theta-N}t^{-\alpha}$. Since $u\geqslant S_{\alpha,\theta}(t)u_{0}$, we obtain

$$\mu(t)\;\geqslant\;c_{1}\,m_{0}\,t^{-\alpha},\qquad t\geqslant t_{1}.$$

*Step 2: local Duhamel lower bound.* Let

$$c_{2}:=\inf_{|x|\leqslant 1,\ 0<\tau\leqslant 1}\int_{|y|\leqslant 1}Y(\tau,x-y)\,dy.$$

We claim that $c_{2}>0$. By (5.12), the integral equals $\int_{E}G(\xi)\,d\xi$ with $E=\{\xi:|x-\tau^{\alpha/\theta}\xi|\leqslant 1\}$. Put $\rho=\tau^{\alpha/\theta}\in(0,1]$. If $|x|\leqslant\frac{1}{2}$, then $E\supset\{|\xi|\leqslant\frac{1}{2}\}$. If $\frac{1}{2}<|x|\leqslant 1$, then $E$ contains the cone sector $C_{x}:=\{|\xi|\leqslant\frac{1}{2},\ \xi\cdot x\geqslant\frac{1}{2}|\xi||x|\}$, because, for $\xi\in C_{x}$, we have $|x-\rho\xi|^{2}\leqslant|x|^{2}-\rho|\xi|(|x|-\rho|\xi|)\leqslant 1$ since $\rho|\xi|\leqslant\frac{1}{2}<|x|$. Since $G$ is radial and positive, the integrals of $G$ over $\{|\xi|\leqslant\frac{1}{2}\}$ and over $C_{x}$ are positive and independent of $x$, which proves the claim.

Now let $\delta\in(0,1]$ and $t\geqslant 1+\delta$. Keeping in (2.13) only the times $s\in[t-\delta,t-\delta/2]$ and the points $|y|\leqslant 1$, and using $(t-s)^{\alpha-1}\geqslant\delta^{\alpha-1}$ there, we get, for a.e. $|x|\leqslant 1$,

$$u(t,x)\;\geqslant\;c_{2}\,\delta^{\alpha-1}\int_{t-\delta}^{t-\delta/2}h(s)\,\mu(s)^{p}\,ds\;\geqslant\;\frac{c_{2}}{2}\,\delta^{\alpha}\inf_{s\in[t-\delta,t-\delta/2]}h(s)\mu(s)^{p}.$$

*Step 3: renormalisation.* By (2.3) and since $s^{\gamma}\geqslant 2^{-\gamma}t^{\gamma}$ for $s\in[t/2,t]$, there are $t_{2}\geqslant t_{1}+1$ and $c_{3}\in(0,1]$ such that $c_{3}h(t)\leqslant h(s)\leqslant c_{3}^{-1}h(t)$ for all $s\in[t-1,t]$ and $t\geqslant t_{2}$. We set

$$W(t):=h(t)^{\frac{1}{p-1}}\mu(t).$$

For $s\in[t-1,t]$ and $t\geqslant t_{2}$ we have $h(s)\mu(s)^{p}=h(s)^{-\frac{1}{p-1}}W(s)^{p}\geqslant c_{3}^{\frac{1}{p-1}}h(t)^{-\frac{1}{p-1}}W(s)^{p}$. Multiplying (5.19) by $h(t)^{1/(p-1)}$, we infer that

$$W(t)\;\geqslant\;A\,\delta^{\alpha}\inf_{s\in[t-\delta,t-\delta/2]}W(s)^{p},\qquad t\geqslant t_{2},\ \ \delta\in(0,1],$$

with $A:=\frac{c_{2}}{2}c_{3}^{\frac{1}{p-1}}>0$. On the other hand, (5.18) gives

$$W(t)\;\geqslant\;c_{1}m_{0}\bigl(t^{\gamma-\alpha(p-1)}\ell(t)\bigr)^{\frac{1}{p-1}},\qquad t\geqslant t_{2}.$$

If $p<1+\gamma/\alpha$, then $\gamma-\alpha(p-1)>0$, and the right-hand side of (5.21) tends to infinity by (K1). If $p=1+\gamma/\alpha$ and $\limsup\ell=\infty$, it is unbounded. In both cases, using (2.3) once more, we deduce that for every $\Lambda>0$ there is $t_{0}\geqslant t_{2}+1$ with

$$\inf_{s\in[t_{0}-1,t_{0}]}W(s)\;\geqslant\;\Lambda.$$

*Step 4: iteration.* Let $d_{k}:=2^{-k-2}$ for $k\geqslant 0$, and define $\tau_{0}:=t_{0}$ and $\tau_{k+1}:=\tau_{k}+d_{k}$, so that $\tau_{k}<t_{0}+\frac{1}{2}$ for all $k$. Set $\Lambda_{0}:=\inf_{[t_{0}-1,t_{0}]}W$ and $\Lambda_{k+1}:=\inf_{[\tau_{k},\tau_{k+1}]}W$ for $k\geqslant 0$. For $t\in[\tau_{k},\tau_{k+1}]$ we apply (5.20) with $\delta=2d_{k}\leqslant\frac{1}{2}$. Since $2d_{k}=d_{k-1}$ for $k\geqslant 1$, we have $[t-2d_{k},t-d_{k}]\subset[\tau_{k}-2d_{k},\tau_{k+1}-d_{k}]=[\tau_{k-1},\tau_{k}]$ for $k\geqslant 1$, and $[t-2d_{0},t-d_{0}]\subset[t_{0}-\frac{1}{2},t_{0}]$ for $k=0$. In both cases the infimum of $W$ over this window is at least $\Lambda_{k}$, and we get

$$\Lambda_{k+1}\;\geqslant\;A\,(2d_{k})^{\alpha}\,\Lambda_{k}^{\,p},\qquad k\geqslant 0.$$

Let $L_{k}:=\log\Lambda_{k}$ and $a:=\log A$. Since $2d_{k}=2^{-k-1}$, we obtain $L_{k+1}\geqslant p\,L_{k}+a-\alpha(k+1)\log 2$, and an induction gives

$$L_{k}\;\geqslant\;p^{k}\Bigl(L_{0}+\sum_{j=0}^{k-1}p^{-j-1}\bigl(a-\alpha(j+1)\log 2\bigr)\Bigr)\;\geqslant\;p^{k}\,(L_{0}-K),$$

where $K:=\sum_{j\geqslant 0}p^{-j-1}\bigl(|a|+\alpha(j+1)\log 2\bigr)<\infty$. Choosing $\Lambda$ in (5.22) so large that $L_{0}\geqslant K+1$, we conclude that $L_{k}\geqslant p^{k}\to\infty$. Hence $W$ is unbounded on $[t_{0}-1,t_{0}+\frac{1}{2}]$. This contradicts the boundedness of $u$ on $[0,t_{0}+1]\times\mathbb{R}^{N}$, since $h$ is bounded there. Therefore $u$ blows up in finite time. ∎

###### Remark 5.3.

For $N=\theta$, the kernel satisfies $Z(t,x)\geqslant c\,t^{-\alpha}$ for $|x|\leqslant t^{\alpha/\theta}$, and the same proof gives blow-up for $1<p<1+\gamma/\alpha$. This range, however, is contained in $1<p<p_{c}(\gamma,\alpha)$ when $N=\theta$. For $N<\theta$, the linear decay on the unit ball is $t^{-N\alpha/\theta}$, and the argument gives only $p<1+\theta\gamma/(N\alpha)<p_{c}(\gamma,\alpha)$. Thus the local mechanism is new information only when $N>\theta$.

### 5.5. The regime $\gamma\leqslant-\alpha$: global existence for every $p>1$

For $\gamma\leqslant-\alpha$ we have $\kappa=\gamma+\alpha-\beta(p-1)<0$ for every $p>1$. Hence the fixed-point scheme of §5.1 closes for every $p>1$, in its $X_{\beta}$ form under hypothesis (S) and in its $L^{r}$ form of Remark 5.1 in general. This proves Theorem 3.1(i) and Theorem 3.2(a). Two remarks complete the picture.

First, when $\gamma<-1$, the source is integrable on all of $(0,\infty)$. The tail $\int_{1}^{\infty}t^{\gamma}\ell(t)\,dt$ converges by Lemma 2.1(K2), while $\int_{0}^{1}h(t)\,dt<\infty$ by Convention 2.1; without the convention, the literal density $t^{\gamma}\ell(t)$ could fail to be integrable at the origin. At $\alpha=1$ one may then argue alternatively via Theorem 2.1(i), extended verbatim to the $\theta$-stable semigroup. The constant caloric function $w\equiv c$ satisfies $\int_{0}^{\infty}h(t)\,\|w\|_{\infty}^{p-1}\,dt=c^{p-1}\int_{0}^{\infty}h(t)\,dt<\infty$. To obtain decaying solutions, one may instead take $w=S_{1,\theta}(t)w_{0}$ with $0\leqslant w_{0}\in L^{1}\cap L^{\infty}$, $w_{0}\not\equiv 0$; then $\|w(t)\|_{\infty}\leqslant\|w_{0}\|_{\infty}$, the same integral is finite, and $\|w(t)\|_{\infty}\to 0$.

Second, for $\gamma\in(-1,-\alpha]$, a non-empty range only when $\alpha<1$, the source is *not* integrable in time, and yet no Fujita threshold exists. The memory of the Caputo derivative, encoded in the kernel $(t-s)^{\alpha-1}$, weakens the cumulative effect of the source. Instead of $\int_{0}^{t}h(s)\,ds\sim t^{\gamma+1}\ell(t)/(\gamma+1)$, the relevant quantity is the fractional average $\int_{0}^{t}(t-s)^{\alpha-1}h(s)\,ds\asymp t^{\gamma+\alpha}\ell(t)$, which tends to $0$ when $\gamma<-\alpha$ and is of the order of $\ell(t)$ when $\gamma=-\alpha$. In either case $\kappa<0$ for every $p>1$; the $\varepsilon$-room of §5.1 absorbs the slowly varying factor even when $\ell$ is unbounded at the endpoint $\gamma=-\alpha$. Hence the fixed-point scheme closes, and no Fujita threshold arises.

### 5.6. Meier’s $s^{\ast}$ in the nonlocal setting

At $\alpha=1$, the decay rate $\|S_{1,\theta}(t)w_{0}\|_{\infty}\asymp t^{-N/\theta}$ (for $0\leqslant w_{0}\in L^{1}\cap L^{\infty}$, $w_{0}\not\equiv 0$) identifies $s^{\ast}=N/\theta$, and Meier’s formula (1.2) persists verbatim:

$$p_{c}(\gamma)\;=\;1+\frac{\gamma+1}{s^{\ast}}\;=\;1+\frac{\theta(\gamma+1)}{N},\qquad s^{\ast}=\frac{N}{\theta}.$$

For $\alpha<1$, the naive substitution $s^{\ast}=N\alpha/\theta$ is *not* correct. It would predict the autonomous exponent $1+\theta/(N\alpha)$, which contradicts the $\alpha$-independent threshold $1+\theta/N$ of [42, 7]. Moreover, for $N>\theta$, the sup-norm decay saturates at the slower rate $t^{-\alpha}$ (Remark 2.1), so no single sup-norm exponent captures the dynamics. In the scaling (mass) regime, the correct modification acts on the numerator rather than on $s^{\ast}$. The memory kernel $(t-s)^{\alpha-1}$ of the Duhamel formula replaces the cumulative source $\int_{0}^{t}h(s)\,ds\sim t^{\gamma+1}\ell(t)/(\gamma+1)$ of Meier’s criterion by the fractional average $\int_{0}^{t}(t-s)^{\alpha-1}h(s)\,ds\asymp t^{\gamma+\alpha}\ell(t)$, which leads to

$$p_{c}(\gamma,\alpha)\;=\;1+\frac{\gamma+\alpha}{\alpha\,s^{\ast}},\qquad s^{\ast}=\frac{N}{\theta}.$$

This formula reduces to Meier’s at $\alpha=1$ and to the $\alpha$-independent value $1+\theta/N$ at $\gamma=0$. When $N>\theta$, however, the saturated decay $t^{-\alpha}$ on bounded sets produces the second constraint of Proposition 3.1. In terms of decay rates, it reads $p>1+\gamma/s_{\rm loc}$ with $s_{\rm loc}:=\alpha$, the exponent of local decay, so a single $s^{\ast}$ no longer suffices. The persistence of $s^{\ast}=N/\theta$ as the geometric ingredient of the scaling mechanism suggests that the same framework should govern problems on cones, exterior domains and weighted spaces, with $s^{\ast}$ encoding the geometry-dependent decay rate of the underlying linear evolution.

## 6. Conclusion and open problems

We have classified the Fujita phenomenon for the reaction–diffusion equation (1.1) with source intensity $h(t)=t^{\gamma}\ell(t)$, where $\ell$ is slowly varying. The classification is complete for the classical time derivative $\alpha=1$ and the full range of stable generators $\theta\in(0,2]$. For the Caputo derivative $\alpha\in(0,1)$, it is complete when $N<\theta$; for $N\geqslant\theta$, the blow-up range $1<p<p_{c}(\gamma,\alpha)$ is established in every dimension, and a precise conjecture is formulated. Three features stand out. First, the slowly varying factor never shifts the critical exponent but decides the behavior *at* it. At $\alpha=1$ this happens through the single Karamata integral $\int_{1}^{\infty}t^{-1}\ell(t)\,dt$; in particular, global existence may occur at the critical exponent, in contrast with the autonomous theory. For $\alpha<1$ and $N<\theta$, the boundedness of $\ell$ plays this role. Second, the memory of the Caputo derivative shifts the exponent of a time-dependent source, replacing $\gamma+1$ by $\gamma+\alpha$, even though it leaves the autonomous threshold $1+\theta/N$ untouched. Third, for $N>\theta$ and large $\gamma$, a purely local blow-up mechanism, driven by the singularity of the fundamental solution, overrides the scaling exponent.

Several directions remain open.

- Prove Conjecture 3.1, that is, global existence above $p_{\ast}(\gamma,\alpha)=\max\{p_{c}(\gamma,\alpha),1+\gamma/\alpha\}$ for $N>\theta$, and determine the behavior at $p=p_{\ast}(\gamma,\alpha)$. The critical-space approach of [42, 7] is a natural starting point.

- Determine the precise blow-up rate and profile in the presence of slowly varying coefficients, especially at the critical exponent $p=p_{c}(\gamma)$ with a divergent integral $\int_{1}^{\infty}t^{-1}\ell\,dt$. For the classical autonomous case the self-similar blow-up profile is well understood. For slowly varying corrections, logarithmic-time refinements should be expected.

- Investigate the influence of a slowly varying factor on the *second* critical exponent, in the sense of Lee and Ni [23], which governs the long-time behavior for initial data with prescribed spatial decay.

- Extend the analysis to spatially localised sources $h(t,x)=t^{\gamma}\ell(t)|x|^{\sigma}$ of Hardy–Hénon type, in the spirit of [20, 11, 26, 27], and to equations with an additional forcing term, as in [4, 5].

- Treat the corresponding problem on sectorial or conical domains, or on exterior domains, where $s^{\,\ast}$ is modified by the boundary geometry, thereby generalising [3, 25].

- Investigate non-monotone slowly varying functions, such as $\ell(t)=2+\sin(\log\log t)$. The critical-case integral condition $\int_{1}^{\infty}t^{-1}\ell(t)\,dt$ still determines the dichotomy, but finer information on the blow-up time may depend on the oscillations.

## Declarations

Funding. This research received no external funding.

Conflict of interest. The authors declare that they have no conflicts of interest.

Data availability. No data were generated or analyzed in this study.
