---
url: https://arxiv.org/abs/2611.01366v1
published: 2026-11-01T00:05:20+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# Strict rearrangement inequalities for logarithmic p-Laplacians

We prove a Pólya–Szegő inequality for the logarithmic $p$-Laplacian, $1<p<\infty$, for real-valued functions in its natural form space. The inequality holds under a logarithmic integrability condition, without any restriction on the support. This condition is also necessary for the rearranged function to have finite logarithmic energy. For a nonzero function, equality holds if and only if the function has one sign and its modulus is radially nonincreasing about some point. As a consequence, balls uniquely minimize the first Dirichlet eigenvalue among bounded open sets of prescribed measure, up to translations and null sets. These results answer the equality questions raised by Chen and Weth [7] for $p=2$ and by Dyda, Jarohs and Sk [9] for general $p$. The proof combines strict rearrangement for supermodular interactions with monotonicity of regularized interaction deficits, which allows us to retain the equality information in the singular limit.

Keywords: Logarithmic $p$-Laplacian, Schwarz rearrangement, Pólya–Szegő inequality, Faber–Krahn inequality

MSC (2020): Primary 35R11, 35P30; Secondary 26D10, 35A23

## 1. Introduction

### 1.1. Background and main ideas

The logarithmic Laplacian $L_{\Delta}$ arises by differentiating the fractional Laplacian with respect to its order at zero. For $u\in C_{c}^{\infty}(\mathbb{R}^{N})$, we have

$$(-\Delta)^{s}u=u+sL_{\Delta}u+o(s)\qquad\text{as }s\to 0^{+},$$

and the Fourier symbol of $L_{\Delta}$ is $2\log|\xi|$. Chen and Weth [7] developed the variational and spectral theory of the corresponding Dirichlet problem on bounded domains. This theory was extended to the nonlinear setting by Dyda, Jarohs and Sk [9], who introduced the logarithmic $p$-Laplacian for $1<p<\infty$.

Several aspects of the nonlinear theory have since been studied. Arora, Giacomoni, Hajaiej and Vaishnavi [1] established the $p$-logarithmic Sobolev inequality and sharp embeddings into Orlicz-type spaces, and studied Dirichlet problems with critical growth. Arora, Hajaiej and Perera [2] constructed an unbounded sequence of minimax eigenvalues and obtained existence results for superlinear subcritical Dirichlet problems. For positive fractional orders, Bahrouni, Gouasmia, Hajaiej and Ouannasser [3] studied the fractional logarithmic $p$-Laplacian, obtained by differentiating the fractional $p$-Laplacian with respect to its order at $s>0$.

Symmetrization for the logarithmic energy requires some care. The energy consists of a positive short-range term, a renormalized long-range interaction, and a multiple of the $L^{p}$-mass. Its kernel $|x-y|^{-N}$ is singular at the diagonal and is not integrable at infinity. Moreover, for real-valued functions the numerator of the long-range interaction may have either sign. The cancellation in the energy must therefore be preserved, and rearrangement cannot be applied separately to terms that are only formally defined.

Chen and Weth [7, Corollary 3.6] proved that balls minimize the first Dirichlet eigenvalue among bounded Lipschitz domains of prescribed measure. Their argument uses a first-order expansion of fractional Dirichlet eigenvalues. They left open the equality case and the question of a direct symmetrization proof; see [7, Remark 3.7]. By a similar asymptotic argument, Dyda, Jarohs and Sk obtained the Faber–Krahn inequality for the logarithmic $p$-Laplacian and asked whether equality characterizes balls [9, Remark 1.5]. Although fractional eigenvalue asymptotics imply the spectral comparison, the equality information need not pass to the limit. Indeed, a fractional spectral deficit that is positive for every $s>0$ may still be $o(s)$ as $s\to 0^{+}$. Thus the equality results for fractional Pólya–Szegő inequalities, such as [10, Theorem A.1], do not by themselves resolve these questions.

In this paper, we establish a direct Pólya–Szegő inequality for the logarithmic $p$-energy and determine all equality cases for real-valued functions. A nonzero function attains equality precisely when it has one sign and its modulus is a translate of its Schwarz rearrangement. The result holds on $\mathbb{R}^{N}$ without any boundedness or finite-measure assumption on the support. Applying it to a positive first eigenfunction, we prove that balls are the unique minimizers of the first Dirichlet eigenvalue among bounded open sets of fixed measure, up to translations and null sets. In particular, no boundary regularity is needed for this conclusion.

An essential point is to identify the integrability condition under which the rearranged energy is finite. We assume that

$$\mathsf{S}_{p}(u):=\int_{\mathbb{R}^{N}}|u|^{p}\log^{-}|u|\,\mathrm{d}x<\infty,\qquad\log^{-}t:=\max\{0,-\log t\}.$$

This condition controls small values of the function on sets that may be unbounded. It is invariant under rearrangement and is weaker than the additional assumption $u\in L^{q}(\mathbb{R}^{N})$ for some $0<q<p$. We prove that, for $u\in X^{p}(\mathbb{R}^{N})$, it is necessary and sufficient for $u^{\#}=(|u|)^{*}$ to have finite logarithmic energy. More precisely, it is equivalent both to a logarithmic spatial moment of $u^{\#}$ and to finiteness of its long-range interaction. If the condition fails, the short-range term of $u^{\#}$ remains finite, whereas its long-range term equals $-\infty$.

To prove the inequality and its equality statement, we write the interaction in terms of the strictly supermodular function

$$H_{p}(a,b)=a^{p}+b^{p}-|a-b|^{p},\qquad a,b\geq 0,$$

and regularize the kernel by $K_{\varepsilon}(z)=(|z|^{2}+\varepsilon^{2})^{-N/2}$. We first estimate these interactions in terms of the distribution of the function and $\mathsf{S}_{p}(u)$. The logarithmic energy deficit can then be expressed as the limit of the regularized rearrangement deficits. The key observation is that these deficits increase as $\varepsilon\downarrow 0$, because the difference of two regularized kernels is positive and strictly radially decreasing. Consequently, equality in the limiting comparison forces equality at every fixed regularization scale. By strict rearrangement at one such scale, the function is a translate of its Schwarz rearrangement. A separate comparison between $u$ and $|u|$ determines the sign of a real-valued equality case.

The use of monotonicity in this argument is motivated by the work of De Luca, Novaga and Ponsiglione [8]. For characteristic functions in the linear case, they proved that balls uniquely minimize the $0$-fractional perimeter at fixed volume; see [8, Theorem 7.2]. Their proof also uses monotonicity of regularized interaction differences. Here we combine this property with the strict rearrangement theorem of Burchard and Hajaiej [6] for supermodular integrands. This allows us to treat general real-valued functions, all $1<p<\infty$, and the precise logarithmic finiteness condition. For the classical equality theory of the Riesz rearrangement inequality, we refer to Burchard [5].

### 1.2. Main results

Let $N\geq 1$ and $1<p<\infty$. Following [9], we set

$$C_{N,p}:=\frac{p\Gamma(N/2)}{2\pi^{N/2}}=\frac{p}{|S^{N-1}|},\qquad\rho_{N,p}:=2\log 2-\gamma+\frac{p}{2}\psi\!\left(\frac{N}{2}\right),$$

where $\gamma$ is Euler’s constant and $\psi=\Gamma^{\prime}/\Gamma$. We write

$$[u]_{X^{p}}^{p}:=\iint_{|x-y|<1}\frac{|u(x)-u(y)|^{p}}{|x-y|^{N}}\,\mathrm{d}x\,\mathrm{d}y,$$

and define $X^{p}(\mathbb{R}^{N}):=\{u\in L^{p}(\mathbb{R}^{N}):[u]_{X^{p}}<\infty\}$. For a nonnegative function $u$, let $u^{*}$ denote its Schwarz rearrangement. For real-valued $u$, set $u^{\#}:=(|u|)^{*}$.

We also set

$$\mathsf{S}_{p}(u):=\int_{\mathbb{R}^{N}}|u(x)|^{p}\log^{-}|u(x)|\,\mathrm{d}x,$$

with the convention $0^{p}\log^{-}0=0$. This quantity is unchanged by rearrangement. Its finiteness is also preserved under multiplication by a nonzero constant, since

$$|\log^{-}(ct)-\log^{-}t|\leq|\log c|\qquad(c,t>0).$$

For $u\in X^{p}(\mathbb{R}^{N})$ satisfying $\mathsf{S}_{p}(u)<\infty$, the logarithmic $p$-energy is

$$\displaystyle\mathcal{E}_{L,p}(u):={} \displaystyle\frac{C_{N,p}}{2}\iint_{|x-y|<1}\frac{|u(x)-u(y)|^{p}}{|x-y|^{N}}\,\mathrm{d}x\,\mathrm{d}y$$

$$\displaystyle+\frac{C_{N,p}}{2}\iint_{|x-y|\geq 1}\frac{|u(x)-u(y)|^{p}-|u(x)|^{p}-|u(y)|^{p}}{|x-y|^{N}}\,\mathrm{d}x\,\mathrm{d}y$$

$$\displaystyle+\rho_{N,p}\int_{\mathbb{R}^{N}}|u|^{p}\,\mathrm{d}x.$$

The absolute convergence of the long-range integral follows from Lemma 2.2 and (2.3) below. With this definition, Schwarz rearrangement decreases the energy, and equality determines both the sign and the radial profile of the function.

###### Theorem 1.1.

Let $N\geq 1$ and $1<p<\infty$. Suppose that $u\in X^{p}(\mathbb{R}^{N})$ is real-valued and satisfies $\mathsf{S}_{p}(u)<\infty$. Then $u^{\#}\in X^{p}(\mathbb{R}^{N})$, $\mathsf{S}_{p}(u^{\#})=\mathsf{S}_{p}(u)$, and

$$\mathcal{E}_{L,p}(u^{\#})\leq\mathcal{E}_{L,p}(u).$$

If $u\not\equiv 0$, equality holds in (1.5) if and only if there exist $x_{0}\in\mathbb{R}^{N}$ and $\sigma\in\{-1,1\}$ such that

$$u=\sigma u^{\#}(\cdot-x_{0})\qquad\text{a.e. in }\mathbb{R}^{N}.$$

The logarithmic condition is satisfied whenever $|\{u\neq 0\}|<\infty$, even if this set is unbounded. It is also satisfied if $u\in L^{q}(\mathbb{R}^{N})$ for some $0<q<p$. Indeed, for $0<t<1$,

$$t^{p}\log\frac{1}{t}\leq\frac{1}{pe},\qquad t^{p}\log\frac{1}{t}\leq\frac{t^{q}}{e(p-q)}.$$

Hence Theorem 1.1 applies to all compactly supported functions in $X^{p}(\mathbb{R}^{N})$ and to all functions in $X^{p}(\mathbb{R}^{N})\cap L^{1}(\mathbb{R}^{N})$. Remark 2.4 contains admissible functions that satisfy none of these stronger assumptions.

The logarithmic condition is also necessary for the rearranged energy to be finite. More precisely, for every real-valued $u\in X^{p}(\mathbb{R}^{N})$, one has $u^{\#}\in X^{p}(\mathbb{R}^{N})$ and

$$\mathcal{E}_{L,p}(u^{\#})\in\mathbb{R}\quad\Longleftrightarrow\quad\mathsf{S}_{p}(u)<\infty.$$

If $\mathsf{S}_{p}(u)=\infty$, the short-range term of $u^{\#}$ remains finite, whereas its long-range term equals $-\infty$. These assertions follow from Proposition 2.3 and Lemma 3.2.

We next consider the first Dirichlet eigenvalue. For a bounded nonempty open set $\Omega\subset\mathbb{R}^{N}$, let

$$X_{0}^{p}(\Omega):=\{u\in X^{p}(\mathbb{R}^{N}):u=0\text{ a.e. in }\mathbb{R}^{N}\setminus\Omega\}.$$

The first Dirichlet eigenvalue is defined by

$$\lambda_{1,L,p}(\Omega):=\inf_{u\in X_{0}^{p}(\Omega)\setminus\{0\}}\frac{\mathcal{E}_{L,p}(u)}{\left\lVert u\right\rVert_{L^{p}(\mathbb{R}^{N})}^{p}}.$$

By (1.6), every function in $X_{0}^{p}(\Omega)$ satisfies the logarithmic integrability condition. Theorem 1.1 therefore yields the following Faber–Krahn inequality and equality classification.

###### Theorem 1.2.

Let $N\geq 1$, $1<p<\infty$, and let $\Omega\subset\mathbb{R}^{N}$ be a bounded nonempty open set. If $B\subset\mathbb{R}^{N}$ is a ball with $|B|=|\Omega|$, then

$$\lambda_{1,L,p}(B)\leq\lambda_{1,L,p}(\Omega).$$

Equality holds if and only if $|\Omega\mathbin{\triangle}(B+x_{0})|=0$ for some $x_{0}\in\mathbb{R}^{N}$. In particular, if $\Omega$ has Lipschitz boundary, equality holds if and only if $\Omega$ is a ball.

For general open sets, equality of the domains must be understood up to null sets: both the space in (1.8) and the quotient in (1.9) are unchanged by null modifications of the domain. The Lipschitz assumption in the last assertion allows us to recover equality of the domains themselves.

The equality case in Theorem 1.1 rests on a comparison of regularized interaction deficits. For $u\geq 0$, define

$$J_{\varepsilon}(u):=\iint_{\mathbb{R}^{N}\times\mathbb{R}^{N}}K_{\varepsilon}(x-y)H_{p}(u(x),u(y))\,\mathrm{d}x\,\mathrm{d}y.$$

Under the hypotheses of Theorem 1.1, these interactions are finite for both $u$ and $u^{*}$. We prove that

$$\mathcal{E}_{L,p}(u)-\mathcal{E}_{L,p}(u^{*})=\frac{C_{N,p}}{2}\lim_{\varepsilon\downarrow 0}\bigl(J_{\varepsilon}(u^{*})-J_{\varepsilon}(u)\bigr).$$

The deficits on the right-hand side are nonnegative and increase as $\varepsilon\downarrow 0$. Hence the energy deficit bounds the Riesz deficit at each fixed scale from below. When the energy deficit vanishes, we may apply the strict rearrangement theorem at any one of these scales.

The paper is organized as follows. Section 2 establishes the long-range estimates and characterizes finiteness of the long-range term after rearrangement. Section 3 proves the regularized rearrangement inequality and preservation of $X^{p}(\mathbb{R}^{N})$. Sections 4 and 5 prove Theorems 1.1 and 1.2, respectively. Section 6 discusses sharpness of the logarithmic condition, the equality case at $p=1$, and the geometric and scaling conclusions of Theorem 1.2. Appendix A presents an alternative proof of Theorem 1.1 by polarization.

## 2. Long-range integrability

We first establish the long-range estimates needed to define the energy in (1.4). Since $|z|^{-N}$ is not integrable at infinity, the logarithmic condition is used to control the contribution of small values of the function. Throughout this section, $C$ denotes a positive constant that may vary from line to line; its dependence is specified in each estimate.

For $a,b\geq 0$, let

$$H_{p}(a,b):=a^{p}+b^{p}-|a-b|^{p},\qquad G(z):=\min\{1,|z|^{-N}\},$$

where $G(0)=1$. Then $0\leq H_{p}(a,b)\leq a^{p}+b^{p}$ and $H_{p}(a,0)=0$. For $0\leq b\leq a$, we also have

$$a^{p-1}b\leq H_{p}(a,b)\leq(p+1)a^{p-1}b.$$

The lower bound follows from $(1-t)^{p}\leq 1-t$ for $0\leq t\leq 1$. The upper bound follows from the mean value theorem and $b^{p}\leq a^{p-1}b$.

To treat real-valued functions, we shall also use the following consequence of (2.2): for all $a,b\in\mathbb{R}$,

$$\bigl||a-b|^{p}-|a|^{p}-|b|^{p}\bigr|\leq C_{p}H_{p}(|a|,|b|).$$

If $ab\geq 0$, the left-hand side equals $H_{p}(|a|,|b|)$. If $ab<0$, set $A=\max\{|a|,|b|\}$ and $B=\min\{|a|,|b|\}$. By the mean value theorem,

$$0\leq(A+B)^{p}-A^{p}-B^{p}\leq p2^{p-1}A^{p-1}B\leq p2^{p-1}H_{p}(A,B).$$

Thus (2.3) holds with $C_{p}=\max\{1,p2^{p-1}\}$.

We begin with an estimate on sets of finite measure. Its logarithmic dependence on the measure will be used in the superlevel-set decomposition below.

###### Lemma 2.1.

There exists $C=C(N)>0$ such that, for every measurable set $E\subset\mathbb{R}^{N}$ of finite measure,

$$\sup_{x\in\mathbb{R}^{N}}\int_{E}G(x-y)\,\mathrm{d}y\leq C\log(e+|E|).$$

###### Proof.

Set $R=\max\{1,|E|^{1/N}\}$. By the definition of $G$,

$$\int_{E}G(x-y)\,\mathrm{d}y\leq\int_{B_{R}}G(z)\,\mathrm{d}z+R^{-N}|E|\leq|B_{1}|+|S^{N-1}|\log R+1.$$

The right-hand side is bounded by $C\log(e+|E|)$, independently of $x$. This proves (2.4). ∎

We next estimate the interaction against $G$ in terms of $\mathsf{S}_{p}(v)$. Since the bound depends only on the distribution of $v$, it remains valid after rearrangement.

###### Lemma 2.2.

Let $v\in L^{p}(\mathbb{R}^{N})$ be nonnegative and satisfy $\mathsf{S}_{p}(v)<\infty$. Then

$$J_{G}(v):=\iint_{\mathbb{R}^{N}\times\mathbb{R}^{N}}G(x-y)H_{p}(v(x),v(y))\,\mathrm{d}x\,\mathrm{d}y<\infty.$$

Moreover, if $\left\lVert v\right\rVert_{L^{p}(\mathbb{R}^{N})}=1$, then

$$J_{G}(v)\leq C\bigl(1+\mathsf{S}_{p}(v)\bigr),$$

where $C=C(N,p)>0$.

###### Proof.

The assertion is immediate if $v=0$. By the homogeneity of $H_{p}$ and the estimate following (1.3), we may assume that $\left\lVert v\right\rVert_{L^{p}(\mathbb{R}^{N})}=1$. Let $\mu(t):=|\{v>t\}|$. By Chebyshev’s inequality, we have $\mu(t)\leq t^{-p}$ for $t>0$.

For $a>0$ and $x\in\mathbb{R}^{N}$, Tonelli’s theorem and Lemma 2.1 yield

$$\displaystyle\int_{\{0<v\leq a\}}G(x-y)v(y)\,\mathrm{d}y \displaystyle\leq\int_{0}^{a}\int_{\{v>t\}}G(x-y)\,\mathrm{d}y\,\mathrm{d}t$$

$$\displaystyle\leq C\int_{0}^{a}\log(e+\mu(t))\,\mathrm{d}t$$

$$\displaystyle\leq C\int_{0}^{a}(1+\log^{-}t)\,\mathrm{d}t$$

$$\displaystyle\leq Ca(1+\log^{-}a).$$

The last inequality follows by direct integration, treating $(0,1)$ and $(1,a)$ separately when $a>1$.

By symmetry, (2.2), and (2.7) with $a=v(x)$, we have

$$\displaystyle J_{G}(v) \displaystyle\leq 2(p+1)\int_{\mathbb{R}^{N}}v(x)^{p-1}\int_{\{0<v\leq v(x)\}}G(x-y)v(y)\,\mathrm{d}y\,\mathrm{d}x$$

$$\displaystyle\leq C\int_{\mathbb{R}^{N}}v(x)^{p}(1+\log^{-}v(x))\,\mathrm{d}x$$

$$\displaystyle=C\bigl(1+\mathsf{S}_{p}(v)\bigr).$$

This proves (2.6) and completes the proof. ∎

By Lemma 2.2 and (2.3), the long-range integral in (1.4) is absolutely convergent for $u\in X^{p}(\mathbb{R}^{N})$ with $\mathsf{S}_{p}(u)<\infty$. We shall also use a translation formula for the energy. For $w\in L^{p}(\mathbb{R}^{N})$, set

$$M_{w}:=\left\lVert w\right\rVert_{L^{p}(\mathbb{R}^{N})}^{p},\qquad\tau_{w}(z):=\int_{\mathbb{R}^{N}}|w(x+z)-w(x)|^{p}\,\mathrm{d}x.$$

Then $0\leq\tau_{w}(z)\leq 2^{p}M_{w}$. For nonnegative $w$,

$$I_{w}(z):=\int_{\mathbb{R}^{N}}H_{p}(w(x),w(x+z))\,\mathrm{d}x=2M_{w}-\tau_{w}(z)\geq 0.$$

Let $w\in X^{p}(\mathbb{R}^{N})$ be real-valued and satisfy $\mathsf{S}_{p}(w)<\infty$. By the preceding integrability estimates, we may make the change of variables $y=x+z$ in (1.4) and obtain

$$\displaystyle\mathcal{E}_{L,p}(w)={} \displaystyle\frac{C_{N,p}}{2}\int_{|z|<1}\frac{\tau_{w}(z)}{|z|^{N}}\,\mathrm{d}z$$

$$\displaystyle+\frac{C_{N,p}}{2}\int_{|z|\geq 1}\frac{\tau_{w}(z)-2M_{w}}{|z|^{N}}\,\mathrm{d}z+\rho_{N,p}M_{w}.$$

In particular, the energy is invariant under translations and multiplication by $-1$.

For rearranged functions, the logarithmic condition is also necessary. The following result requires only $L^{p}$-integrability.

###### Proposition 2.3.

Let $u\in L^{p}(\mathbb{R}^{N})$ be real-valued, and put $v=u^{\#}$. Define

$$T_{p}(v):=\iint_{|x-y|\geq 1}\frac{H_{p}(v(x),v(y))}{|x-y|^{N}}\,\mathrm{d}x\,\mathrm{d}y\in[0,\infty].$$

The following three conditions are equivalent:

$$\mathsf{S}_{p}(u)<\infty,\qquad\int_{\mathbb{R}^{N}}v(x)^{p}\log(e+|x|)\,\mathrm{d}x<\infty,\qquad T_{p}(v)<\infty.$$

###### Proof.

By equimeasurability, $\mathsf{S}_{p}(v)=\mathsf{S}_{p}(u)$. The bound $T_{p}(v)\leq J_{G}(v)$ and Lemma 2.2 show that the first condition implies the third.

Suppose that the third condition holds. Choose a radial nonincreasing representative of $v$. For $x\in\mathbb{R}^{N}$ with $r=|x|\geq 4$, let

$$A_{x}:=\left\{z\in\mathbb{R}^{N}:1\leq|z|\leq\frac{r}{2},\quad x\cdot z\leq-\frac{1}{2}r|z|\right\}.$$

For $z\in A_{x}$, one has $|x+z|\leq|x|$, hence $v(x+z)\geq v(x)$. It follows that

$$H_{p}(v(x),v(x+z))\geq v(x)^{p}.$$

The set of directions defining $A_{x}$ has positive measure depending only on $N$; when $N=1$, it consists of the direction towards the origin. Consequently,

$$\int_{A_{x}}\frac{\,\mathrm{d}z}{|z|^{N}}=c_{N}\log(r/2)\geq\frac{c_{N}}{2}\log r.$$

By Tonelli’s theorem, we have

$$T_{p}(v)\geq c\int_{|x|\geq 4}v(x)^{p}\log|x|\,\mathrm{d}x,$$

where $c=c(N)>0$. Since $v\in L^{p}(\mathbb{R}^{N})$, the logarithmically weighted integral over $|x|<4$ is finite. Thus the second condition holds.

It remains to show that the second condition implies the first. For $t,r\geq 0$,

$$t^{p}\log^{-}t\leq\frac{N+1}{p}t^{p}\log(e+r)+\frac{1}{pe}(e+r)^{-N-1}.$$

For $t\geq 1$, this is immediate. For $0<t<1$, set $a=t^{p}$ and $b=(e+r)^{-N-1}$. Since $s\log(1/s)\leq 1/e$ for $s>0$,

$$a\log\frac{1}{a}=a\log\frac{1}{b}+b\frac{a}{b}\log\frac{b}{a}\leq(N+1)a\log(e+r)+\frac{b}{e}.$$

After division by $p$, this is (2.14). The inequality also holds at $t=0$ by continuity. Applying it with $t=v(x)$ and $r=|x|$ and integrating over $\mathbb{R}^{N}$, we obtain $\mathsf{S}_{p}(v)<\infty$. ∎

The next example shows both that the logarithmic condition cannot be omitted and that it is weaker than additional $L^{q}$-integrability for $q<p$.

###### Remark 2.4.

For $\alpha>1$, set

$$v_{\alpha}(x):=\frac{1}{(1+|x|^{2})^{N/(2p)}[\log(e+|x|^{2})]^{\alpha/p}}.$$

Then $v_{\alpha}$ is positive, smooth and radially nonincreasing. As $r=|x|\to\infty$,

$$v_{\alpha}(x)^{p}\asymp r^{-N}(\log r)^{-\alpha},\qquad|\nabla v_{\alpha}(x)|^{p}\leq Cr^{-N-p}(\log r)^{-\alpha}.$$

Thus $v_{\alpha}\in W^{1,p}(\mathbb{R}^{N})\subset X^{p}(\mathbb{R}^{N})$. The latter inclusion follows by integrating $\tau_{w}(z)\leq|z|^{p}\left\lVert\nabla w\right\rVert_{L^{p}(\mathbb{R}^{N})}^{p}$ over $B_{1}$ against $|z|^{-N}$. Moreover, $v_{\alpha}\notin L^{q}(\mathbb{R}^{N})$ for every $0<q<p$, whereas

$$\mathsf{S}_{p}(v_{\alpha})<\infty\quad\Longleftrightarrow\quad\int^{\infty}\frac{\,\mathrm{d}r}{r(\log r)^{\alpha-1}}<\infty\quad\Longleftrightarrow\quad\alpha>2.$$

Hence Theorem 1.1 applies when $\alpha>2$. If $1<\alpha\leq 2$, then $T_{p}(v_{\alpha})=\infty$ by Proposition 2.3, and the expression in (1.4) equals $-\infty$.

## 3. A regularized rearrangement inequality

We now apply the strict rearrangement theorem for supermodular integrands to $H_{p}$. The resulting comparison will also be used with truncated kernels to prove that Schwarz rearrangement preserves $X^{p}(\mathbb{R}^{N})$.

The interaction $H_{p}$ in (2.1) is strictly supermodular. More precisely, for $a,b\geq 0$ and $h,k>0$,

$$\displaystyle H_{p}(a+h,b+k)+H_{p}(a,b)-H_{p}(a+h,b)-H_{p}(a,b+k)$$

$$\displaystyle=p(p-1)\int_{0}^{h}\int_{0}^{k}|a-b+s-t|^{p-2}\,\mathrm{d}t\,\mathrm{d}s>0.$$

Indeed, the derivative of $t\mapsto|t|^{p}$ is locally absolutely continuous for every $p>1$. Two applications of the fundamental theorem of calculus imply (3.1). When $1<p<2$, the possible singularity at $a-b+s-t=0$ is locally integrable, so the argument remains valid.

For a bounded nonnegative nonincreasing function $\kappa:[0,\infty)\to[0,\infty)$ and a nonnegative $w\in L^{p}(\mathbb{R}^{N})$, define

$$J_{\kappa}(w):=\iint_{\mathbb{R}^{N}\times\mathbb{R}^{N}}\kappa(|x-y|)H_{p}(w(x),w(y))\,\mathrm{d}x\,\mathrm{d}y\in[0,\infty].$$

The following proposition is the form of the strict rearrangement theorem of Burchard and Hajaiej [6, Theorem 2] needed here.

###### Proposition 3.1.

Let $w\in L^{p}(\mathbb{R}^{N})$ be nonnegative, and let $\kappa:[0,\infty)\to[0,\infty)$ be bounded and nonincreasing. Then

$$J_{\kappa}(w)\leq J_{\kappa}(w^{*}).$$

Suppose, in addition, that $w\not\equiv 0$, that $\kappa$ is positive and strictly decreasing, and that $J_{\kappa}(w^{*})<\infty$. Equality holds in (3.3) if and only if $w=w^{*}(\cdot-x_{0})$ almost everywhere for some $x_{0}\in\mathbb{R}^{N}$.

###### Proof.

Since $w\in L^{p}(\mathbb{R}^{N})$, all its positive superlevel sets have finite measure. By (3.1), $H_{p}$ is strictly supermodular; it is also continuous, nonnegative and vanishes when either variable is zero. We may therefore apply [6, Theorem 2] with $m=2$, $u_{1}=u_{2}=w$, $F=H_{p}$, and $K_{12}=\kappa$ to obtain (3.3).

Under the additional assumptions, both interactions are finite, and the nonzero $L^{p}$ function $w$ cannot be constant almost everywhere on $\mathbb{R}^{N}$. If equality holds in (3.3), the equality assertion of the same theorem implies that $w$ is a translate of $w^{*}$. The converse follows from translation invariance. ∎

Applying Proposition 3.1 to integrable truncated kernels, we obtain the next comparison of the short-range terms. This step requires no logarithmic integrability assumption.

###### Lemma 3.2.

Let $w\in X^{p}(\mathbb{R}^{N})$ be real-valued. Then $w^{\#}\in X^{p}(\mathbb{R}^{N})$ and

$$[w^{\#}]_{X^{p}}^{p}\leq[|w|]_{X^{p}}^{p}\leq[w]_{X^{p}}^{p}.$$

###### Proof.

The second inequality follows from the reverse triangle inequality. We may therefore assume that $w\geq 0$. For $0<\delta<1$, let

$$k_{\delta}(z):=\mathbf{1}_{\{|z|<1\}}\min\{\delta^{-N},|z|^{-N}\}.$$

The kernel $k_{\delta}$ is bounded, radially nonincreasing and belongs to $L^{1}(\mathbb{R}^{N})$. Since $H_{p}(a,b)\leq a^{p}+b^{p}$, both interactions against $k_{\delta}$ are bounded by $2M_{w}\left\lVert k_{\delta}\right\rVert_{1}$. By Proposition 3.1 and (2.9), we have

$$\int_{\mathbb{R}^{N}}k_{\delta}(z)(2M_{w}-\tau_{w}(z))\,\mathrm{d}z\leq\int_{\mathbb{R}^{N}}k_{\delta}(z)(2M_{w}-\tau_{w^{*}}(z))\,\mathrm{d}z,$$

where $M_{w^{*}}=M_{w}$. The common mass term is finite, so

$$\int_{\mathbb{R}^{N}}k_{\delta}(z)\tau_{w^{*}}(z)\,\mathrm{d}z\leq\int_{\mathbb{R}^{N}}k_{\delta}(z)\tau_{w}(z)\,\mathrm{d}z.$$

Letting $\delta\downarrow 0$ and applying the monotone convergence theorem proves (3.4). ∎

For $u\in X^{p}(\mathbb{R}^{N})$, the short-range term of $u^{\#}$ is finite by Lemma 3.2, whereas its long-range term is $-C_{N,p}T_{p}(u^{\#})/2$. Proposition 2.3 therefore proves (1.7).

For $\varepsilon>0$, set

$$\kappa_{\varepsilon}(r):=(r^{2}+\varepsilon^{2})^{-N/2},\qquad K_{\varepsilon}(z):=\kappa_{\varepsilon}(|z|),\qquad J_{\varepsilon}:=J_{\kappa_{\varepsilon}}.$$

By definition,

$$K_{\varepsilon}(z)\leq\max\{1,\varepsilon^{-N}\}G(z).$$

Lemma 2.2 and equimeasurability imply that $J_{\varepsilon}(w)$ and $J_{\varepsilon}(w^{*})$ are finite whenever $w\in L^{p}(\mathbb{R}^{N})$ is nonnegative and $\mathsf{S}_{p}(w)<\infty$. By Tonelli’s theorem and (2.9), we have

$$J_{\varepsilon}(w)=\int_{\mathbb{R}^{N}}K_{\varepsilon}(z)I_{w}(z)\,\mathrm{d}z=\int_{\mathbb{R}^{N}}K_{\varepsilon}(z)(2M_{w}-\tau_{w}(z))\,\mathrm{d}z.$$

The cancellation in $2M_{w}-\tau_{w}(z)$ is needed in this identity, since the two terms need not be integrable separately.

## 4. Proof of Theorem 1.1

We first treat nonnegative functions. Using the estimates of Section 2, we express the energy difference as the limit of regularized interaction deficits. Their monotonicity will allow us to pass the equality information to the limit.

For nonnegative $u\in X^{p}(\mathbb{R}^{N})$ with $\mathsf{S}_{p}(u)<\infty$, define

$$D_{\varepsilon}(u):=J_{\varepsilon}(u^{*})-J_{\varepsilon}(u),\qquad\varepsilon>0.$$

By Lemma 2.2 and (3.6), both interactions are finite, and $D_{\varepsilon}(u)\geq 0$ by Proposition 3.1. The next lemma identifies the limit of these deficits and proves their monotonicity.

###### Lemma 4.1.

Let $u\in X^{p}(\mathbb{R}^{N})$ be nonnegative and satisfy $\mathsf{S}_{p}(u)<\infty$. Then

$$\displaystyle\mathcal{E}_{L,p}(u)-\mathcal{E}_{L,p}(u^{*}) \displaystyle=\frac{C_{N,p}}{2}\int_{\mathbb{R}^{N}}\frac{\tau_{u}(z)-\tau_{u^{*}}(z)}{|z|^{N}}\,\mathrm{d}z$$

$$\displaystyle=\frac{C_{N,p}}{2}\lim_{\varepsilon\downarrow 0}D_{\varepsilon}(u),$$

where the integral is absolutely convergent. Furthermore, if $0<\varepsilon_{1}<\varepsilon_{2}$, then

$$D_{\varepsilon_{1}}(u)\geq D_{\varepsilon_{2}}(u)\geq 0.$$

Both inequalities in (4.3) are strict unless $u$ is a translate of $u^{*}$.

###### Proof.

By Lemma 3.2, we have $u^{*}\in X^{p}(\mathbb{R}^{N})$. Since $\mathsf{S}_{p}(u^{*})=\mathsf{S}_{p}(u)$, both energies in (4.2) are finite. Near the origin,

$$|\tau_{u}(z)-\tau_{u^{*}}(z)|\leq\tau_{u}(z)+\tau_{u^{*}}(z),$$

and integrability follows from $u,u^{*}\in X^{p}(\mathbb{R}^{N})$. For $|z|\geq 1$, (2.9) and $M_{u}=M_{u^{*}}$ yield

$$|\tau_{u}(z)-\tau_{u^{*}}(z)|=|I_{u^{*}}(z)-I_{u}(z)|\leq I_{u}(z)+I_{u^{*}}(z).$$

The right-hand side is integrable against $|z|^{-N}$ on $|z|\geq 1$ by Lemma 2.2. Subtracting the two identities in (2.10) therefore proves the first equality in (4.2).

By (3.7), we have

$$D_{\varepsilon}(u)=\int_{\mathbb{R}^{N}}K_{\varepsilon}(z)(\tau_{u}(z)-\tau_{u^{*}}(z))\,\mathrm{d}z.$$

Since $K_{\varepsilon}(z)\leq|z|^{-N}$ for $z\neq 0$, the dominated convergence theorem proves the second equality in (4.2).

To prove (4.3), let $0<\varepsilon_{1}<\varepsilon_{2}$ and set

$$\ell(r):=(r^{2}+\varepsilon_{1}^{2})^{-N/2}-(r^{2}+\varepsilon_{2}^{2})^{-N/2}.$$

The function $\ell$ is bounded and positive. Moreover, for $r>0$,

$$\ell^{\prime}(r)=-Nr\bigl((r^{2}+\varepsilon_{1}^{2})^{-N/2-1}-(r^{2}+\varepsilon_{2}^{2})^{-N/2-1}\bigr)<0.$$

Since $0<\ell\leq\kappa_{\varepsilon_{1}}$, both interactions against $\ell$ are finite. By Proposition 3.1, we have

$$D_{\varepsilon_{1}}(u)-D_{\varepsilon_{2}}(u)=J_{\ell}(u^{*})-J_{\ell}(u)\geq 0.$$

Applying the equality assertion of the same proposition to $\ell$ and $\kappa_{\varepsilon_{2}}$ shows that both inequalities in (4.3) are strict unless $u$ is a translate of $u^{*}$. ∎

We can now prove Theorem 1.1. Lemma 4.1 settles the nonnegative case; a comparison with the modulus then handles real-valued functions and determines the sign of the equality cases.

###### Proof of Theorem 1.1.

The assertion is immediate if $u=0$, so assume that $u\not\equiv 0$. Suppose first that $u\geq 0$. Lemmas 3.2 and 4.1 yield $u^{*}\in X^{p}(\mathbb{R}^{N})$ and

$$\mathcal{E}_{L,p}(u)-\mathcal{E}_{L,p}(u^{*})=\frac{C_{N,p}}{2}\lim_{\varepsilon\downarrow 0}D_{\varepsilon}(u)\geq 0.$$

If equality holds, then by (4.3), for every $\varepsilon_{0}>0$ we have

$$0\leq D_{\varepsilon_{0}}(u)\leq\lim_{\varepsilon\downarrow 0}D_{\varepsilon}(u)=0.$$

Proposition 3.1 implies that $u=u^{*}(\cdot-x_{0})$ almost everywhere for some $x_{0}\in\mathbb{R}^{N}$. The converse follows from translation invariance.

Now let $u$ be real-valued. By the reverse triangle inequality, $|u|\in X^{p}(\mathbb{R}^{N})$, and clearly $\mathsf{S}_{p}(|u|)=\mathsf{S}_{p}(u)$. Both energies are finite by Lemma 2.2 and (2.3). Subtracting their expressions in (1.4) yields

$$\displaystyle\mathcal{E}_{L,p}(u)-\mathcal{E}_{L,p}(|u|)$$

$$\displaystyle=\frac{C_{N,p}}{2}\iint_{\mathbb{R}^{N}\times\mathbb{R}^{N}}\frac{|u(x)-u(y)|^{p}-\bigl||u(x)|-|u(y)|\bigr|^{p}}{|x-y|^{N}}\,\mathrm{d}x\,\mathrm{d}y\geq 0.$$

The integrand is nonnegative. For $|x-y|<1$, it is bounded by the short-range integrand of $u$. For $|x-y|\geq 1$, integrability follows from (2.3) and Lemma 2.2.

If both $\{u>0\}$ and $\{u<0\}$ have positive measure, the numerator in (4.5) is strictly positive on their product. Thus equality in (4.5) holds if and only if $u$ does not change sign. Together with the nonnegative case, this implies

$$\mathcal{E}_{L,p}(u)\geq\mathcal{E}_{L,p}(|u|)\geq\mathcal{E}_{L,p}((|u|)^{*})=\mathcal{E}_{L,p}(u^{\#}).$$

If equality holds, $u$ has one sign and $|u|$ is a translate of $u^{\#}$. Conversely, these properties imply equality by invariance of the energy under translations and multiplication by $-1$. ∎

The preceding proof also controls the deficit at each fixed regularization scale.

###### Remark 4.2.

Let $u\in X^{p}(\mathbb{R}^{N})$ be nonnegative and satisfy $\mathsf{S}_{p}(u)<\infty$. By Lemma 4.1, for every $\varepsilon_{0}>0$ we have

$$\mathcal{E}_{L,p}(u)-\mathcal{E}_{L,p}(u^{*})\geq\frac{C_{N,p}}{2}\bigl(J_{\varepsilon_{0}}(u^{*})-J_{\varepsilon_{0}}(u)\bigr).$$

The right-hand side is positive unless $u$ is a translate of $u^{*}$.

The assumption $p>1$ is used in the strict supermodularity of $H_{p}$ in (3.1). At $p=1$, one has $H_{1}(a,b)=2\min\{a,b\}$, which is not strictly supermodular, so the preceding equality argument does not apply.

## 5. Proof of Theorem 1.2

By [9, Theorem 7.1], the infimum in (1.9) is attained by a function $\phi_{\Omega}\in X_{0}^{p}(\Omega)$ satisfying

$$\left\lVert\phi_{\Omega}\right\rVert_{L^{p}(\mathbb{R}^{N})}=1,\qquad\phi_{\Omega}>0\quad\text{a.e. in }\Omega.$$

These conclusions hold without any regularity assumption on $\partial\Omega$. Since $\phi_{\Omega}$ vanishes almost everywhere outside the bounded set $\Omega$, we also have $\mathsf{S}_{p}(\phi_{\Omega})<\infty$ by (1.6). Thus Theorem 1.1 applies to $\phi_{\Omega}$.

###### Proof of Theorem 1.2.

By translation invariance, we may assume that $B$ is centered at the origin. Let $\phi_{\Omega}$ be the normalized positive first eigenfunction in (5.1), extended by zero outside $\Omega$. By positivity and equimeasurability, we have

$$|\{\phi_{\Omega}>0\}\mathbin{\triangle}\Omega|=0,\qquad|\{\phi_{\Omega}^{*}>0\}\mathbin{\triangle}B|=0.$$

Therefore $\phi_{\Omega}^{*}\in X_{0}^{p}(B)$ and $\left\lVert\phi_{\Omega}^{*}\right\rVert_{L^{p}(\mathbb{R}^{N})}=1$. By Theorem 1.1,

$$\lambda_{1,L,p}(B)\leq\mathcal{E}_{L,p}(\phi_{\Omega}^{*})\leq\mathcal{E}_{L,p}(\phi_{\Omega})=\lambda_{1,L,p}(\Omega).$$

This proves (1.10).

If equality holds, it holds throughout (5.2), and Theorem 1.1 implies that $\phi_{\Omega}=\phi_{\Omega}^{*}(\cdot-x_{0})$ almost everywhere for some $x_{0}\in\mathbb{R}^{N}$. Taking the positivity sets and using (5.1), we obtain

$$|\Omega\mathbin{\triangle}(B+x_{0})|=0.$$

Conversely, if this identity holds, then $X_{0}^{p}(\Omega)=X_{0}^{p}(B+x_{0})$ as spaces of almost-everywhere equivalence classes. Translation invariance yields $\lambda_{1,L,p}(\Omega)=\lambda_{1,L,p}(B)$.

Finally, assume that $\Omega$ has Lipschitz boundary and set $D=B+x_{0}$. Suppose that $x\in D\setminus\Omega$. Since $D$ is open, a sufficiently small ball centered at $x$ lies in $D$. If $x$ is an interior point of $\Omega^{c}$, then $|D\setminus\Omega|>0$. If $x\in\partial\Omega$, the same conclusion follows from the local Lipschitz representation of the boundary. Both cases contradict $|\Omega\mathbin{\triangle}D|=0$, so $D\subset\Omega$. By the same argument, with $\Omega$ and $D$ interchanged and using the smooth boundary of $D$, we obtain $\Omega\subset D$. Hence $\Omega=D$. ∎

## 6. Sharpness of the main theorems

We conclude the main part of the paper with several observations on sharpness. They concern the logarithmic condition, the assumption $p>1$ in the equality case, and the dependence of the spectral bound on the domain and its volume.

### 6.1. The logarithmic finiteness condition

By Proposition 2.3 and Lemma 3.2, for every real-valued $u\in X^{p}(\mathbb{R}^{N})$,

$$\mathcal{E}_{L,p}(u^{\#})\in\mathbb{R}\quad\Longleftrightarrow\quad\mathsf{S}_{p}(u)<\infty.$$

Thus the logarithmic condition in Theorem 1.1 is necessary and sufficient for the rearranged energy to be finite. If it fails, the short-range term of $u^{\#}$ remains finite, whereas its long-range term equals $-\infty$.

The functions $v_{\alpha}$ defined in (2.15) make the threshold explicit. For every $\alpha>1$, one has $v_{\alpha}\in W^{1,p}(\mathbb{R}^{N})\subset X^{p}(\mathbb{R}^{N})$, while

$$\mathsf{S}_{p}(v_{\alpha})<\infty\quad\Longleftrightarrow\quad\alpha>2.$$

In particular, $W^{1,p}$-regularity alone does not ensure finiteness of the rearranged logarithmic energy.

The power of the logarithm cannot be decreased. Fix $0<\beta<1$ and choose $1+\beta<\alpha\leq 2$. Since

$$v_{\alpha}(x)^{p}\asymp r^{-N}(\log r)^{-\alpha},\qquad\log^{-}v_{\alpha}(x)\asymp\log r\quad\text{as }r=|x|\to\infty,$$

we have

$$\int_{\mathbb{R}^{N}}v_{\alpha}^{p}(\log^{-}v_{\alpha})^{\beta}\,\mathrm{d}x<\infty,\qquad\mathsf{S}_{p}(v_{\alpha})=\infty.$$

Indeed, in polar coordinates the tail of the first integral is comparable to

$$\int^{\infty}\frac{\,\mathrm{d}r}{r(\log r)^{\alpha-\beta}},$$

which is finite because $\alpha-\beta>1$. Hence no smaller positive power of $\log^{-}|u|$ can replace the logarithm in the finiteness criterion. The same family with $1<\alpha\leq 2$ shows that $L^{p}$-integrability alone is insufficient.

For $\alpha>2$, the function $v_{\alpha}$ satisfies all hypotheses of Theorem 1.1, although it is positive on $\mathbb{R}^{N}$ and belongs to no $L^{q}(\mathbb{R}^{N})$ with $0<q<p$. These functions show that neither a restriction on the support nor additional $L^{q}$-integrability is needed in Theorem 1.1.

### 6.2. The equality case at $p=1$

The assumption $p>1$ is essential for the equality classification in Theorem 1.1. To see this, let $\mathcal{E}_{L,1}$ denote the functional obtained by setting $p=1$ in (1.1) and (1.4). Choose $R>r>0$ and $a\neq 0$ such that $|a|+r<R$, and set

$$E:=B_{R}(0),\qquad F:=B_{r}(a),\qquad u:=\mathbf{1}_{E}+\mathbf{1}_{F}.$$

Then $F\subset E$ and

$$u^{*}=\mathbf{1}_{B_{R}(0)}+\mathbf{1}_{B_{r}(0)}.$$

Both functions have finite endpoint energy. Indeed, for a ball $D$,

$$\int_{\mathbb{R}^{N}}|\mathbf{1}_{D}(x+z)-\mathbf{1}_{D}(x)|\,\mathrm{d}x=|D\mathbin{\triangle}(D-z)|\leq C_{D}\min\{|z|,1\}.$$

Integrating over $|z|<1$ against $|z|^{-N}$ proves short-range integrability. The corresponding term for $u$ is bounded by the sum of those for $\mathbf{1}_{E}$ and $\mathbf{1}_{F}$. The long-range term is finite because $u$ is bounded and compactly supported, and $H_{1}(a,b)=2\min\{a,b\}$ for $a,b\geq 0$.

For nonnegative $u$, the layer-cake identity reads

$$|u(x)-u(y)|=\int_{0}^{\infty}\bigl|\mathbf{1}_{\{u>t\}}(x)-\mathbf{1}_{\{u>t\}}(y)\bigr|\,\mathrm{d}t.$$

In the present example, $\{u>t\}=E$ for $0<t<1$ and $\{u>t\}=F$ for $1<t<2$. The short-range terms therefore add, as do the mass terms and the renormalized long-range integrands. Consequently,

$$\mathcal{E}_{L,1}(u)=\mathcal{E}_{L,1}(\mathbf{1}_{E})+\mathcal{E}_{L,1}(\mathbf{1}_{F}).$$

By translation invariance,

$$\mathcal{E}_{L,1}(u)=\mathcal{E}_{L,1}(u^{*}).$$

However, $u$ is not a translate of $u^{*}$, since its two nontrivial superlevel sets are balls with different centers. Therefore equality does not imply a common center at $p=1$, even for nonnegative compactly supported functions.

### 6.3. Equality cases and null modifications of the domain

Equality in Theorem 1.1 is attained by every admissible nonzero function $\sigma v(\cdot-x_{0})$, where $v$ is nonnegative and radially nonincreasing and $\sigma\in\{-1,1\}$. Hence the inequality cannot be improved by a positive additive constant on the whole admissible class. The sign condition is also necessary: by (4.5), $\mathcal{E}_{L,p}(u)>\mathcal{E}_{L,p}(|u|)$ whenever both $\{u>0\}$ and $\{u<0\}$ have positive measure.

Balls attain the bound in Theorem 1.2, so the spectral inequality admits no positive additive improvement at fixed volume. The qualification by null sets in its equality statement is necessary for general open sets. For example, let $B$ be a ball containing the origin and set

$$\Omega:=B\setminus\{0\}.$$

Then $\Omega$ is a bounded open set that is not a ball, but

$$|\Omega|=|B|,\qquad X_{0}^{p}(\Omega)=X_{0}^{p}(B),\qquad\lambda_{1,L,p}(\Omega)=\lambda_{1,L,p}(B).$$

Indeed, the zero-exterior condition in (1.8) is imposed almost everywhere. Removing a null set therefore leaves the admissible space unchanged. For domains with Lipschitz boundary, equality modulo null sets implies equality of the domains, as proved in Section 5.

### 6.4. Dilation and volume dependence

To determine the dependence on volume in Theorem 1.2, we first compute the effect of dilation on the energy. For $t>0$ and $u\in X^{p}(\mathbb{R}^{N})$ with $\mathsf{S}_{p}(u)<\infty$, set

$$u_{t}(x):=t^{-N/p}u(x/t).$$

With the notation in (2.8), we have $M_{u_{t}}=M_{u}$ and $\tau_{u_{t}}(z)=\tau_{u}(z/t)$. Dilation preserves $X^{p}(\mathbb{R}^{N})$, since changing the cutoff radius in the defining integral adds or removes only an annulus, on which $\tau_{u}\leq 2^{p}M_{u}$. It also preserves the logarithmic condition, because

$$\mathsf{S}_{p}(u_{t})\leq\mathsf{S}_{p}(u)+\frac{N}{p}|\log t|M_{u}.$$

For $s>0$, define

$$A_{s}(u):=\int_{|z|<s}\frac{\tau_{u}(z)}{|z|^{N}}\,\mathrm{d}z+\int_{|z|\geq s}\frac{\tau_{u}(z)-2M_{u}}{|z|^{N}}\,\mathrm{d}z.$$

Both integrals are finite, and comparison of the cutoff radii yields

$$A_{s}(u)=A_{1}(u)+2M_{u}|S^{N-1}|\log s.$$

The change of variables $z=tw$ implies $A_{1}(u_{t})=A_{1/t}(u)$. By (2.10) and $C_{N,p}|S^{N-1}|=p$, we obtain

$$\mathcal{E}_{L,p}(u_{t})=\mathcal{E}_{L,p}(u)-p\log t\,\left\lVert u\right\rVert_{L^{p}(\mathbb{R}^{N})}^{p}.$$

The map $u\mapsto u_{t}$ is a bijection from $X_{0}^{p}(\Omega)$ onto $X_{0}^{p}(t\Omega)$ and preserves the $L^{p}$-norm. Taking infima of the Rayleigh quotients in (6.8), we conclude that

$$\lambda_{1,L,p}(t\Omega)=\lambda_{1,L,p}(\Omega)-p\log t.$$

Writing $\omega_{N}:=|B_{1}|$, we may therefore express Theorem 1.2 as

$$\lambda_{1,L,p}(\Omega)\geq\lambda_{1,L,p}(B_{1})-\frac{p}{N}\log\!\left(\frac{|\Omega|}{\omega_{N}}\right).$$

Equality holds if and only if $\Omega$ agrees with a ball up to a null set. The coefficient $p/N$ is determined by dilation: for $\Omega=B_{R}$, formula (6.9) yields equality for every $R>0$. Any other coefficient with the same unit-ball normalization would violate the bound for either $R>1$ or $0<R<1$.

The fixed-scale estimate (4.6) bounds the energy deficit from below by a regularized Riesz deficit. A bound in terms of the distance to the equality family would require a further quantitative argument.

###### Remark 6.1.

The argument in Section 4 and the polarization proof in Appendix A apply to the same admissible class and establish the same equality statement. In Section 4, monotonicity in Lemma 4.1 reduces equality for the logarithmic energy to equality in a rearrangement inequality at a fixed scale. The strict rearrangement theorem then identifies the center. The same argument proves (4.6).

For the polarization proof, the starting point is an exact deficit for a single reflection. Iterated polarizations lead to the Schwarz comparison, and equality for all affine half-spaces implies radial monotonicity about a common center. To pass to the logarithmic energy, one must also control the long-range interactions. The estimates of Section 2 and a cutoff argument ensure this control for functions of arbitrary support.

## Appendix A An alternative proof of Theorem 1.1

For completeness, we present a proof of Theorem 1.1 by polarization. We first compute the deficit for a single polarization and characterize its equality cases. We then justify passage to Schwarz rearrangement and show that equality forces the reflection orderings to have a common center.

### A.1. Polarization and the sorting inequality

Let $H\subset\mathbb{R}^{N}$ be an open affine half-space, and let $\sigma_{H}$ denote reflection across $\partial H$. For a real-valued measurable function $u$, define

$$u^{H}(x):=\begin{cases}\max\{u(x),u(\sigma_{H}x)\},&x\in H,\\ \min\{u(x),u(\sigma_{H}x)\},&x\notin H.\end{cases}$$

The value on $\partial H$ is immaterial. Polarization permutes the two values on each reflection pair and therefore preserves their distribution. In particular,

$$\left\lVert u^{H}\right\rVert_{L^{p}(\mathbb{R}^{N})}^{p}=\left\lVert u\right\rVert_{L^{p}(\mathbb{R}^{N})}^{p},\qquad\mathsf{S}_{p}(u^{H})=\mathsf{S}_{p}(u).$$

For $a,b,c,d\in\mathbb{R}$, set

$$a_{+}:=\max\{a,b\},\quad a_{-}:=\min\{a,b\},\quad c_{+}:=\max\{c,d\},\quad c_{-}:=\min\{c,d\},$$

and define

$$\displaystyle Q_{p}(a,b,c,d):={} \displaystyle|a-c|^{p}+|b-d|^{p}$$

$$\displaystyle-|a_{+}-c_{+}|^{p}-|a_{-}-c_{-}|^{p}.$$

For $p>1$, we have

$$Q_{p}(a,b,c,d)\geq 0,\qquad Q_{p}(a,b,c,d)>0\quad\Longleftrightarrow\quad(a-b)(c-d)<0.$$

Indeed, if $(a-b)(c-d)\geq 0$, the two sums in (A.3) coincide. If $a>b$ and $d>c$, then

$$\displaystyle Q_{p}(a,b,c,d) \displaystyle=|a-c|^{p}+|b-d|^{p}-|a-d|^{p}-|b-c|^{p}$$

$$\displaystyle=p(p-1)\int_{b}^{a}\int_{c}^{d}|s-t|^{p-2}\,\mathrm{d}t\,\mathrm{d}s>0.$$

The other case follows by interchanging the two entries in each pair. When $1<p<2$, the possible singularity at $s=t$ is locally integrable, as in (3.1).

### A.2. The inequality and equality for one polarization

We next apply the sorting inequality to the short-range form and to the full logarithmic energy. The resulting deficit identity also determines the equality cases for a single polarization.

###### Proposition A.1.

Let $1<p<\infty$, let $u\in X^{p}(\mathbb{R}^{N})$ be real-valued, and let $H$ be an open affine half-space. Then $u^{H}\in X^{p}(\mathbb{R}^{N})$ and

$$[u^{H}]_{X^{p}}^{p}\leq[u]_{X^{p}}^{p}.$$

If $\mathsf{S}_{p}(u)<\infty$, both logarithmic energies are finite and

$$\mathcal{E}_{L,p}(u^{H})\leq\mathcal{E}_{L,p}(u).$$

Equality holds in (A.6) if and only if

$$u(x)\geq u(\sigma_{H}x)\quad\text{for a.e. }x\in H,$$

or the reverse inequality holds for almost every $x\in H$. Equivalently, equality holds if and only if $u^{H}=u$ almost everywhere or $u^{H}=u\circ\sigma_{H}$ almost everywhere.

###### Proof.

For $x,y\in H$, write

$$a=u(x),\quad b=u(\sigma_{H}x),\qquad c=u(y),\quad d=u(\sigma_{H}y).$$

Reflection geometry implies $|x-y|<|x-\sigma_{H}y|$. Let $k$ be a bounded, integrable, radial nonincreasing kernel. Grouping the interaction into the four pairs associated with $x,y\in H$, we obtain

$$\displaystyle\iint_{\mathbb{R}^{N}\times\mathbb{R}^{N}}k(x-y)\bigl(|u(x)-u(y)|^{p}-|u^{H}(x)-u^{H}(y)|^{p}\bigr)\,\mathrm{d}x\,\mathrm{d}y$$

$$\displaystyle=\iint_{H\times H}\bigl(k(x-y)-k(x-\sigma_{H}y)\bigr)Q_{p}(a,b,c,d)\,\mathrm{d}x\,\mathrm{d}y\geq 0.$$

This identity follows because sorting preserves the sum of the four differences. Apply (A.8) to

$$k_{\delta}(z):=\mathbf{1}_{\{|z|<1\}}\min\{\delta^{-N},|z|^{-N}\},\qquad 0<\delta<1.$$

Letting $\delta\downarrow 0$, the monotone convergence theorem proves (A.5). By (A.2), Lemma 2.2 and (2.3), both energies are finite when $\mathsf{S}_{p}(u)<\infty$.

We may now group the logarithmic energies into the same reflection pairs. The mass terms cancel. The sum of the long-range subtraction terms on each group is

$$-(f_{1}+f_{2})(|a|^{p}+|b|^{p}+|c|^{p}+|d|^{p}),$$

where

$$f_{1}:=\frac{\mathbf{1}_{\{|x-y|\geq 1\}}}{|x-y|^{N}},\qquad f_{2}:=\frac{\mathbf{1}_{\{|x-\sigma_{H}y|\geq 1\}}}{|x-\sigma_{H}y|^{N}}.$$

This expression is unchanged by sorting. Consequently,

$$\displaystyle\mathcal{E}_{L,p}(u)-\mathcal{E}_{L,p}(u^{H})=\frac{C_{N,p}}{2}\iint_{H\times H} \displaystyle\left(\frac{1}{|x-y|^{N}}-\frac{1}{|x-\sigma_{H}y|^{N}}\right)$$

$$\displaystyle\times Q_{p}(a,b,c,d)\,\mathrm{d}x\,\mathrm{d}y\geq 0.$$

These regroupings are justified by finiteness of the short-range terms and absolute convergence of the long-range terms. The kernel difference in (A.9) is strictly positive almost everywhere on $H\times H$.

Set

$$A:=\{x\in H:u(x)>u(\sigma_{H}x)\},\qquad B:=\{x\in H:u(x)<u(\sigma_{H}x)\}.$$

If both sets have positive measure, (A.4) implies that the integrand in (A.9) is strictly positive on $A\times B$. Equality therefore forces $|A|=0$ or $|B|=0$, which is precisely the asserted ordering. Conversely, either ordering makes $u^{H}$ equal to $u$ or its reflection. Reflection invariance of the energy then proves equality. ∎

###### Remark A.2.

For real-valued $u$ under the hypotheses of Theorem 1.1, Proposition A.1 and (4.5) yield

$$\mathcal{E}_{L,p}((|u|)^{H})\leq\mathcal{E}_{L,p}(|u|)\leq\mathcal{E}_{L,p}(u).$$

If $u\not\equiv 0$, equality holds throughout if and only if $u$ has one sign and $|u|$ satisfies one of the two orderings across $\partial H$ in Proposition A.1.

Equality for signed polarization (A.1) does not require one sign, since every reflection-invariant function is fixed by that operation. Nor does equality for a single polarization imply radial symmetry. For example, every nonnegative smooth compactly supported function whose support is contained in $H$ satisfies $u^{H}=u$, regardless of the shape of its level sets.

### A.3. Passage to Schwarz rearrangement

For nonnegative $u\in L^{p}(\mathbb{R}^{N})$, the approximation theorem of Brock and Solynin [4] and the constructive version of Hajaiej [11] provide finite iterated polarizations $u_{n}$ toward half-spaces containing the origin such that

$$u_{n}\longrightarrow u^{*}\quad\text{in }L^{p}(\mathbb{R}^{N}).$$

More precisely, the constructive scheme uses a dense sequence $(H_{j})$ of half-spaces containing the origin in their interior, with $u_{0}=u$ and $u_{n+1}=u_{n}^{H_{1}\cdots H_{n+1}}$. The repeated finite blocks are part of the convergence statement; an arbitrary sequence of half-spaces need not converge to $u^{*}$.

To use (A.11), we first consider functions with bounded support, for which the long-range term is continuous under $L^{p}$-convergence. We then use the estimates of Section 2 to remove the support restriction.

###### Proposition A.3.

Let $u\in X^{p}(\mathbb{R}^{N})$ be real-valued and satisfy $\mathsf{S}_{p}(u)<\infty$. Then $u^{\#}\in X^{p}(\mathbb{R}^{N})$, $\mathsf{S}_{p}(u^{\#})=\mathsf{S}_{p}(u)$, and $\mathcal{E}_{L,p}(u^{\#})\leq\mathcal{E}_{L,p}(u)$.

###### Proof.

Suppose first that $u\geq 0$ and $u=0$ outside $B_{R}$. All iterates in (A.11) also vanish outside $B_{R}$, since polarization toward a half-space containing the origin places the larger value at the point closer to the origin. By Proposition A.1,

$$\mathcal{E}_{L,p}(u_{n})\leq\mathcal{E}_{L,p}(u)\quad\text{for every }n.$$

On functions supported in a common bounded set, the long-range term is continuous under $L^{p}$-convergence. Indeed, its numerator vanishes when either argument is zero, so the interaction is confined to a bounded product set. The kernel is bounded on $|x-y|\geq 1$, and the standard $L^{p}$ estimates for differences of $p$th powers imply continuity of the integral. The mass terms also converge. After passing to an almost everywhere convergent subsequence, Fatou’s lemma for the short-range term yields $u^{*}\in X^{p}(\mathbb{R}^{N})$ and

$$\mathcal{E}_{L,p}(u^{*})\leq\liminf_{n\to\infty}\mathcal{E}_{L,p}(u_{n})\leq\mathcal{E}_{L,p}(u).$$

Now let $u\geq 0$ have arbitrary support and satisfy $\mathsf{S}_{p}(u)<\infty$. Choose a smooth radial nonincreasing function $\chi$, equal to $1$ on $B_{1}$ and to $0$ outside $B_{2}$, with $0\leq\chi\leq 1$. Set $\chi_{R}(x):=\chi(x/R)$ and $u_{R}:=\chi_{R}u$ for $R\geq 1$. Then $u_{R}\uparrow u$ almost everywhere and $u_{R}\to u$ in $L^{p}(\mathbb{R}^{N})$. To verify convergence in $X^{p}(\mathbb{R}^{N})$, put $w_{R}:=(1-\chi_{R})u$. By the Lipschitz bound for $\chi_{R}$,

$$\displaystyle[w_{R}]_{X^{p}}^{p} \displaystyle\leq 2^{p-1}\iint_{|x-y|<1}\frac{(1-\chi_{R}(x))^{p}|u(x)-u(y)|^{p}}{|x-y|^{N}}\,\mathrm{d}x\,\mathrm{d}y$$

$$\displaystyle\quad+CR^{-p}\left\lVert u\right\rVert_{L^{p}(\mathbb{R}^{N})}^{p},$$

where $C$ is independent of $R$. The first term tends to zero by dominated convergence, so $u_{R}\to u$ in $X^{p}(\mathbb{R}^{N})$.

The function $H_{p}$ is increasing in each nonnegative argument. Since $u_{R}\uparrow u$ and $u_{R}^{*}\uparrow u^{*}$ almost everywhere, monotone convergence applies to both long-range interactions. Their limits are finite by Lemma 2.2, since $\mathsf{S}_{p}(u^{*})=\mathsf{S}_{p}(u)$. It follows that $\mathcal{E}_{L,p}(u_{R})\to\mathcal{E}_{L,p}(u)$, while Fatou’s lemma for the rearranged short-range term yields $u^{*}\in X^{p}(\mathbb{R}^{N})$ and

$$\mathcal{E}_{L,p}(u^{*})\leq\liminf_{R\to\infty}\mathcal{E}_{L,p}(u_{R}^{*})\leq\lim_{R\to\infty}\mathcal{E}_{L,p}(u_{R})=\mathcal{E}_{L,p}(u).$$

Here the second inequality follows from the bounded-support case applied to $u_{R}$.

For real-valued $u$, apply the nonnegative case to $|u|$ and use (4.5). Equimeasurability implies $\mathsf{S}_{p}(u^{\#})=\mathsf{S}_{p}(u)$. ∎

### A.4. Equality and the common center

It remains to identify the equality cases. By Proposition A.1, equality for every affine half-space imposes a reflection ordering across each hyperplane. The next lemma shows that these orderings determine a common center.

###### Lemma A.4.

Let $0\neq v\in L^{p}(\mathbb{R}^{N})$ be nonnegative. Suppose that, for every open affine half-space $H$, either $v(x)\geq v(\sigma_{H}x)$ almost everywhere on $H$, or the reverse inequality holds almost everywhere on $H$. Then $v=v^{*}(\cdot-x_{0})$ almost everywhere for some $x_{0}\in\mathbb{R}^{N}$.

###### Proof.

Set $w:=v^{p}\in L^{1}(\mathbb{R}^{N})$, $\Phi(x):=e^{-|x|^{2}}$ and $F:=\Phi*w$. The function $F$ is positive and continuous and tends to zero at infinity. Hence it attains its maximum at some point $x_{0}\in\mathbb{R}^{N}$. The reflection orderings of $v$ also hold for $w$.

Let $H$ contain $x_{0}$ in its interior. If $w(y)\leq w(\sigma_{H}y)$ almost everywhere on $H$, with strict inequality on a set of positive measure, then

$$\displaystyle F(x_{0})-F(\sigma_{H}x_{0})=\int_{H} \displaystyle\bigl(\Phi(x_{0}-y)-\Phi(x_{0}-\sigma_{H}y)\bigr)$$

$$\displaystyle\times\bigl(w(y)-w(\sigma_{H}y)\bigr)\,\mathrm{d}y<0.$$

Indeed, the first factor is strictly positive for $y\in H$. This contradicts maximality at $x_{0}$. Therefore $v(x)\geq v(\sigma_{H}x)$ almost everywhere on $H$ for every half-space containing $x_{0}$ in its interior. Thus $v^{H}=v$ for all such half-spaces. By the characterization of Schwarz rearrangement through inward polarizations [11], translated from the origin to $x_{0}$, $v$ is radially nonincreasing about $x_{0}$. Equimeasurability identifies its profile with that of $v^{*}$. ∎

We now combine this geometric fact with the polarization inequality to recover the equality statement of Theorem 1.1.

###### Proposition A.5.

Under the hypotheses of Theorem 1.1, equality holds for $u\not\equiv 0$ if and only if there exist $x_{0}\in\mathbb{R}^{N}$ and $\sigma\in\{-1,1\}$ such that $u=\sigma u^{\#}(\cdot-x_{0})$ almost everywhere.

###### Proof.

Suppose first that $u\geq 0$ and $\mathcal{E}_{L,p}(u)=\mathcal{E}_{L,p}(u^{*})$. For every open affine half-space $H$, Propositions A.1 and A.3 yield

$$\mathcal{E}_{L,p}(u^{*})\leq\mathcal{E}_{L,p}(u^{H})\leq\mathcal{E}_{L,p}(u),$$

since $(u^{H})^{*}=u^{*}$. Equality therefore holds for every polarization. By Proposition A.1, $u$ satisfies one of the two reflection orderings for each $H$. Lemma A.4 implies that $u=u^{*}(\cdot-x_{0})$ almost everywhere for some $x_{0}\in\mathbb{R}^{N}$. The converse follows from translation invariance.

For real-valued $u$, equality in

$$\mathcal{E}_{L,p}(u)\geq\mathcal{E}_{L,p}(|u|)\geq\mathcal{E}_{L,p}(u^{\#})$$

forces $u$ to have one sign by (4.5). The nonnegative case then shows that $|u|$ is a translate of $u^{\#}$. Conversely, these properties imply equality by invariance of the energy under translations and multiplication by $-1$. ∎

### A.5. Comparison of the two arguments

Equality for one polarization requires only an ordering across the corresponding hyperplane. It allows nonradial functions and, for signed polarization, sign-changing functions. In the proof above, radial monotonicity follows from equality for every affine half-space and Lemma A.4. The sign condition follows separately from (4.5).

The passage from iterated polarizations to the logarithmic energy also requires more than $L^{p}$-convergence. For nonnegative functions, the long-range contribution is negative, so Fatou’s lemma for the short-range term alone does not imply lower semicontinuity of the full energy. Bounded support ensures continuity of the long-range term in (A.13); the estimates of Section 2 and the cutoff argument in (A.14) remove this restriction. Thus the polarization proof applies under the same logarithmic condition as Theorem 1.1, without additional fractional regularity or $L^{q}$-integrability for $q<p$. In particular, it includes the functions $v_{\alpha}$ with $\alpha>2$ from Remark 2.4. In Section 4, the same equality conclusion follows from monotonicity of the regularized interaction deficits, and the proof also establishes (4.6).

Finally, $p>1$ is essential for strictness in (A.4). At $p=1$, opposite orderings need not produce a positive deficit. The nested-ball example in (6.4) and (6.6) shows that the common-center equality classification fails at that endpoint.

### Data availability

No data were used in the research described in this article.

### Competing interests

The authors declare that they have no competing interests.
