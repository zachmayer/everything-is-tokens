---
url: https://arxiv.org/abs/2611.25844v1
published: 2026-11-19T09:58:58+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# Polynomial spaces are locally Paley-Wiener: local spectral geometry, sampling, and interpolation

We prove a bulk universality limit for total-degree polynomial spaces on symmetric convex bodies. For a Bernstein–Markov measure with a positive continuous density near an interior point, the rescaled reproducing kernel converges to the Fourier integral over the dual unit ball of the Baran metric, which we call the local spectral body. After diagonal normalization, the limit is the Fourier transform of the uniform probability measure on this body. The result holds uniformly on compact subsets where the local density assumption holds and yields the corresponding Christoffel asymptotic. Its main constructive ingredient is recovery, with the exact rescaled $L^{2}$ norm, of Paley–Wiener functions at arbitrary interior centres by Chebyshev ridge polynomials. This extends the classical polynomial–entire-function limit at the symmetry centre to a position-dependent local spectrum. Ellipsoidal spectral bodies recover the known Bessel profile on the ball; polytopal spectral bodies give other Fourier profiles. For rectangles, the two-dimensional profile is a product of two sinc functions. On a regular hexagon, the local spectral body changes from a hexagon to a parallelogram across the inscribed circle; explicit Fourier profiles are available in both regimes. The proof uses the Siciak extremal function and does not require a differential operator or an explicit orthogonal-polynomial kernel.

## 1 Introduction

Bulk universality describes the microscopic behaviour of reproducing kernels of polynomial spaces. In one variable its basic profile is the sine kernel, $\sin\pi(a-b)/(\pi(a-b))$. Riemann–Hilbert methods provide precise asymptotics for varying analytic exponential weights [6], while Lubinsky’s comparison method establishes bulk universality for broad classes of fixed regular measures under local density assumptions [17]. Christoffel asymptotics relate the diagonal kernel to the equilibrium density; see Nevai [18] and Totik [21]. Levin and Lubinsky [16] formulate one-dimensional Christoffel and universality problems in Paley–Wiener spaces. For a recent treatment through tangent measures and chains of de Branges spaces, see Eichinger, Lukić, and Woracek [8].

Kroó and Lubinsky [15] prove multivariate Christoffel and kernel comparison theorems and derive explicit bulk universality limits on the ball and simplex. Their reference kernels use Xu’s formulas [24, 23]; Jacobi Mehler–Heine asymptotics [20] then give normalized Bessel functions. Earlier Christoffel asymptotics for the classical ball and simplex weights were obtained by Xu [22, 25]. Their Theorems 1.1 and 1.5 isolate the transfer from a reference measure to other regular measures, subject to a degree-stability hypothesis. The explicit shape of a reference limit and its transfer between weights are therefore distinct issues. General background on multivariate Christoffel–Darboux kernels is given in Dunkl and Xu [7, Section 3.6].

We identify the established Baran co-ball as the local spectral region and determine the full local kernel for every symmetric convex body. Here symmetric means symmetric about a point. Translation preserves the total-degree filtration, so we normalize the symmetry centre to the origin. Let $E=-E\subset\mathbb{R}^{d}$ be such a body and let

$$E^{*}=\{y\in\mathbb{R}^{d}:t\cdot y\leq 1\text{ for every }t\in E\}$$

be its polar. At $x\in\operatorname{int}E$, the Baran metric and its dual unit ball are

$$F_{E}(x;v)=\sup_{y\in\partial E^{*}}\frac{|y\cdot v|}{\sqrt{1-(x\cdot y)^{2}}},\qquad\mathcal{A}_{x}=\operatorname{conv}\left\{\frac{y}{\sqrt{1-(x\cdot y)^{2}}}:y\in\partial E^{*}\right\}.$$

$$h_{\mathcal{A}_{x}}(v)=F_{E}(x;v).$$

These geometric formulas are established results. They follow from the Lundin–Baran representation of the extremal function, in the form recorded by Bos, Calvi, and Levenberg [3, Proposition 1.2]; see also Bos, Levenberg, and Waldron [4]. Kroó [14] surveys the broader connection between polynomial inequalities and convex geometry. We call $\mathcal{A}_{x}$ the *local spectral body* at $x$; its geometry will be referred to as the local spectral shape.

The polynomial–Paley–Wiener connection itself is classical. Ganzburg’s expanding-domain approximation theorem [9, Theorem 5.2] already identifies the polar body $E^{*}$ as the limiting spectrum at the symmetry centre. As a consequence of that theorem at $p=2$, convergence of best-approximation distances gives strong convergence of the corresponding orthogonal projections; standard local polynomial estimates then yield the full unweighted centre kernel limit. His later sharp-constant theorem [10, Theorem 1.2] gives the centre Christoffel constant explicitly. We do not claim these centre limits as new. The compactness-and-recovery passage to extremal limits likewise belongs to an established method; see, for example, [11].

There are also direct geometric and spectral antecedents. Bedford and Taylor [1] express the equilibrium density through the volume of this dual unit ball; Burns, Levenberg, Ma’u, and Révész [5] extend that formula to general convex bodies. Piazzon [19] identifies polynomial eigenspaces of the Baran Laplacian on the ball and simplex. Berman and Ortega-Cerdà [2] relate real polynomial sampling to Paley–Wiener sampling and pluripotential equilibrium measures. In Section 1.7 of that paper, they also distinguish weak Bergman-measure convergence from microscopic universality and explicitly raise the higher-dimensional local-kernel problem beyond the known examples.

The result proved here concerns *every interior centre* of an arbitrary centrally symmetric convex body, including bodies with nonsmooth boundary and non-ellipsoidal Baran unit balls. Under global Bernstein–Markov control and a positive continuous local density $w$, we prove

$$n^{-d}K_{n}^{\mu}(x+u/n,x+v/n)\longrightarrow\frac{1}{(2\pi)^{d}w(x)}\int_{\mathcal{A}_{x}}e^{i(u-v)\cdot\xi}\,d\xi,$$

uniformly for $x$ in compact interior sets and $u,v$ in bounded sets. The substantive step is an exact-norm recovery construction at arbitrary $x$, where the allowed spectrum varies with position. Translating a centre theorem does not supply this step: translating the base point to zero generally destroys symmetry about zero.

The proof has two parts. The local expansion of the Siciak extremal function bounds the Fourier support of every bounded-energy polynomial limit. Conversely, products of finitely many Chebyshev ridge polynomials, with a smooth amplitude on a degree-allocation simplex, recover a dense class in $\operatorname{PW}(\mathcal{A}_{x})$ with the exact rescaled norm. Convergence of finite evaluation-functional norms then identifies the kernel. The diagonal gives the Christoffel limit. The familiar Bessel profile is thereby recovered as the Fourier transform of an ellipsoid; this Fourier identity and the previously known ball and simplex limits are examples of the result’s interpretation, rather than separate novelty claims. Rectangles give a simple non-ellipsoidal profile, while the regular hexagon in section 8.3 shows a more striking phenomenon: the combinatorial type of the local spectral body changes with the interior base point.

## 2 Setting and main result

We write $\|\cdot\|$ for the Euclidean norm on $\mathbb{R}^{d}$; absolute-value bars denote scalar absolute values.

Throughout, $E\subset\mathbb{R}^{d}$ is a centrally symmetric convex body:

$$E=-E,\qquad 0\in E^{\circ},\qquad\operatorname{int}E\neq\varnothing.$$

Its polar is $E^{*}=\{y:x\cdot y\leq 1\text{ for all }x\in E\}$. We write

$$\Pi_{n}^{d}=\{p\in\mathbb{C}[x_{1},\ldots,x_{d}]:\deg p\leq n\},\qquad N_{n}=\dim\Pi_{n}^{d}=\binom{n+d}{d}.$$

Let $\mu$ be a finite positive measure with $\operatorname{supp}\mu=E$. We assume the following $L^{2}$ Bernstein–Markov condition: there are constants $M_{n}\geq 1$ such that

$$\|p\|_{L^{\infty}(E)}\leq M_{n}\|p\|_{L^{2}(\mu)},\qquad p\in\Pi_{n}^{d},\qquad\log M_{n}=o(n).$$

We also assume that on an open set $U\subset\operatorname{int}E$,

$$d\mu(t)=w(t)\,dt,\qquad w\in C(U),\quad w(t)>0\quad(t\in U).$$

The equality in (3) is an equality of restricted measures, so there is no singular part in $U$. The measure may have an arbitrary finite part outside $U$, subject to (2).

For $x\in\operatorname{int}E$, define

$$g_{x}(y)=\frac{y}{\sqrt{1-(x\cdot y)^{2}}},\qquad y\in E^{*},$$

and let $\mathcal{A}_{x}$ be the convex hull defined in the introduction, with support function (1). Since $x$ is an interior point, $|x\cdot y|<1$ uniformly for $y\in E^{*}$, so $\mathcal{A}_{x}$ is a compact, full-dimensional, centrally symmetric convex body.

We use the Fourier transform convention, initially for $f\in L^{1}\cap L^{2}$ and then extended to $L^{2}$ by Plancherel,

$$\widehat{f}(\xi)=\int_{\mathbb{R}^{d}}f(u)e^{-iu\cdot\xi}\,du.$$

For complex arguments, choose a real-valued orthonormal basis $\{p_{j,n}\}_{j=1}^{N_{n}}$ of $\Pi_{n}^{d}$ in $L^{2}(\mu)$ and use the holomorphic continuation

$$K_{n}^{\mu}(z,w)=\sum_{j=1}^{N_{n}}p_{j,n}(z)p_{j,n}(w),\qquad z,w\in\mathbb{C}^{d}.$$

This agrees with the usual reproducing kernel for real $z,w$; the Hermitian reproducing kernel on complex arguments is $K_{n}^{\mu}(z,\overline{w})$. All complexified kernel statements below refer to the displayed holomorphic continuation. The Christoffel function is

$$\lambda_{n}^{\mu}(x)=\frac{1}{K_{n}^{\mu}(x,x)}=\inf\left\{\int_{E}|p|^{2}\,d\mu:p\in\Pi_{n}^{d},\ p(x)=1\right\}.$$

For a compact convex body $A\subset\mathbb{R}^{d}$, the Paley–Wiener space is

$$\operatorname{PW}(A)=\{f\in L^{2}(\mathbb{R}^{d}):\operatorname{supp}\widehat{f}\subseteq A\},$$

where each member is identified with its canonical entire extension. It is equipped below with the squared norm $w(x)\|f\|_{2}^{2}$.

###### Theorem 2.1 (Local Paley–Wiener limit).

Assume (2)–(3). Let $D\Subset U$ be compact and let $R>0$. Then, uniformly for $x\in D$ and $u,v\in\mathbb{R}^{d}$ with $\|u\|,\|v\|\leq R$,

$$\frac{1}{n^{d}}K_{n}^{\mu}\left(x+\frac{u}{n},x+\frac{v}{n}\right)\longrightarrow\frac{1}{(2\pi)^{d}w(x)}\int_{\mathcal{A}_{x}}e^{i(u-v)\cdot\xi}\,d\xi.$$

The convergence also holds locally uniformly for the complexifications of $u$ and $v$.

###### Corollary 2.2 (Bulk universality).

Under the hypotheses of theorem 2.1, uniformly for $x$ in compact subsets of $U$ and for $u,v$ in bounded subsets of $\mathbb{R}^{d}$,

$$\frac{K_{n}^{\mu}(x+u/n,x+v/n)}{K_{n}^{\mu}(x,x)}\longrightarrow\frac{1}{\operatorname{vol}(\mathcal{A}_{x})}\int_{\mathcal{A}_{x}}e^{i(u-v)\cdot\xi}\,d\xi.$$

###### Proof.

Divide eq. 5 by its diagonal specialization $u=v=0$. The limiting diagonal is strictly positive because $\mathcal{A}_{x}$ has nonempty interior. ∎

###### Corollary 2.3 (Christoffel asymptotics).

Under the hypotheses of theorem 2.1, uniformly for $x$ in compact subsets of $U$,

$$N_{n}\lambda_{n}^{\mu}(x)\longrightarrow\frac{(2\pi)^{d}}{d!}\frac{w(x)}{\operatorname{vol}(\mathcal{A}_{x})}.$$

###### Proof.

The diagonal specialization of the main kernel limit gives the diagonal-kernel asymptotic. The Christoffel limit then follows from the dimension asymptotic and the defining relation between the Christoffel function and the diagonal kernel. ∎

###### Remark 2.4 (Known phase-volume formula).

For the probability-normalized pluripotential equilibrium measure, the established formula of Bedford–Taylor [1], also given in [5, Theorem 1.1], is

$$\rho_{E}(x)=\frac{d!}{(2\pi)^{d}}\operatorname{vol}(\mathcal{A}_{x}).$$

Thus corollary 2.3 reads $N_{n}\lambda_{n}^{\mu}(x)\to w(x)/\rho_{E}(x)$. The volume identity is an established geometric result used here for interpretation. Neither it nor weak convergence of Bergman measures alone identifies the two-point limit in theorem 2.1.

###### Remark 2.5 (Scope of the theorem).

The theorem is an interior result. No smoothness of $\partial E$ is assumed, and no boundary asymptotics are asserted. The density $w$ need not be symmetric. The central symmetry assumption is imposed on the domain, where it is needed for the global extremal-function representation.

## 3 The local extremal geometry

We first identify the local exponential type of degree-$n$ polynomials. Let $V_{E}$ denote the Siciak extremal function of $E$.

###### Lemma 3.1 (BCL representation and local blow-up).

For a centrally symmetric convex body $E$,

$$V_{E}(z)=\sup_{y\in\partial E^{*}}V_{[-1,1]}(y\cdot z),\qquad z\in\mathbb{C}^{d}.$$

For every compact $D\Subset\operatorname{int}E$ and every compact $C\subset\mathbb{C}^{d}$,

$$nV_{E}\left(x+\frac{\zeta}{n}\right)=h_{\mathcal{A}_{x}}(\operatorname{Im}\zeta)+O_{D,C}(n^{-1}),\qquad x\in D,\ \zeta\in C.$$

###### Proof.

The identity (9) is the consequence of Lundin’s and Baran’s results stated in Proposition 1.2 of Bos–Calvi–Levenberg [3], after normalizing each nonzero real linear functional $y\cdot x$ by $\max_{t\in E}|y\cdot t|=1$. This normalization is exactly $y\in\partial E^{*}$.

For $s$ in a compact subinterval of $(-1,1)$ and $h\in\mathbb{C}$ sufficiently small, the interval extremal function satisfies

$$V_{[-1,1]}(s+h)=\frac{|\operatorname{Im}h|}{\sqrt{1-s^{2}}}+O(|h|^{2}),$$

uniformly in $s$ and $h$. Indeed, locally $V_{[-1,1]}(z)=|\operatorname{Im}\arccos z|$, and Taylor expansion of the analytic branch of $\arccos$ gives (11).

If $x\in D$, compactness of $D$ and $\partial E^{*}$ gives $|x\cdot y|\leq 1-\delta_{D}$ for some $\delta_{D}>0$. Apply (11) with $s=x\cdot y$ and $h=(y\cdot\zeta)/n$. Uniformly in $x\in D$, $y\in\partial E^{*}$, and $\zeta\in C$,

$$nV_{[-1,1]}\left(x\cdot y+\frac{y\cdot\zeta}{n}\right)=\frac{|y\cdot\operatorname{Im}\zeta|}{\sqrt{1-(x\cdot y)^{2}}}+O(n^{-1}).$$

Taking the supremum over $y$ and using (4) yields (10). ∎

###### Lemma 3.2 (Interior ridge directions generate the co-ball).

For every $x\in\operatorname{int}E$,

$$\mathcal{A}_{x}=\overline{\operatorname{conv}\{g_{x}(y):y\in\operatorname{int}E^{*}\}}.$$

Consequently, if $C\Subset\operatorname{int}\mathcal{A}_{x}$, there exist finitely many points $y_{1},\ldots,y_{r}\in\operatorname{int}E^{*}$, including $d$ linearly independent directions and their negatives, such that

$$C\subset\operatorname{int}P\subset P\subset\mathcal{A}_{x},\qquad P=\operatorname{conv}\{0,g_{x}(y_{1}),\ldots,g_{x}(y_{r})\}.$$

###### Proof.

Fix $y_{0}\in\partial E^{*}$ and $0<t<1$. Then $ty_{0}\in\operatorname{int}E^{*}$, and

$$g_{x}(ty_{0})=\frac{t\sqrt{1-(x\cdot y_{0})^{2}}}{\sqrt{1-t^{2}(x\cdot y_{0})^{2}}}\,g_{x}(y_{0}).$$

The scalar factor belongs to $(0,1)$ and tends to $1$ as $t\uparrow 1$. Since $0\in\mathcal{A}_{x}$ and $\mathcal{A}_{x}$ is convex, $g_{x}(ty_{0})\in\mathcal{A}_{x}$ and converges to $g_{x}(y_{0})$. This proves the closure identity.

For the finite assertion, choose $0<\rho<\rho^{\prime}<1$ such that $C\subset\rho\mathcal{A}_{x}$. Since $\mathcal{A}_{x}$ contains a ball about zero, uniform approximation of its support function by finite subsets of the generating set gives a polytope $P$ with $h_{P}\geq\rho^{\prime}h_{\mathcal{A}_{x}}$ and $P\subset\mathcal{A}_{x}$. Therefore $C\subset\rho\mathcal{A}_{x}\subset\operatorname{int}(\rho^{\prime}\mathcal{A}_{x})\subset\operatorname{int}P$. Add independent interior directions and their negatives, ordering the first $d$ to be independent. This does not shrink $P$. ∎

## 4 Recovery: Chebyshev ridge wave packets

This section proves that the entire Paley–Wiener space is locally recoverable by total-degree polynomials. The construction is explicit and does not use an orthogonal basis adapted to $E$.

### 4.1 A smooth lifting lemma

Let $y_{1},\ldots,y_{r}$ be chosen as in lemma 3.2, and abbreviate $g_{j}=g_{x}(y_{j})$. Define

$$B:\mathbb{R}^{r}\to\mathbb{R}^{d},\qquad B\lambda=\sum_{j=1}^{r}\lambda_{j}g_{j},$$

and the open frequency-allocation simplex

$$\Delta_{r}=\{\lambda\in\mathbb{R}^{r}:\lambda_{j}>0,\ \lambda_{1}+\cdots+\lambda_{r}<1\}.$$

Since $B$ has rank $d$, $B(\Delta_{r})=\operatorname{int}P$.

###### Lemma 4.1 (Smooth amplitude lifting).

For every $b\in C_{c}^{\infty}(\operatorname{int}P)$ there exists $a\in C_{c}^{\infty}(\Delta_{r})$ such that

$$B_{*}(a(\lambda)\,d\lambda)=b(\xi)\,d\xi.$$

Equivalently, for every continuous $\varphi$,

$$\int_{\Delta_{r}}a(\lambda)\varphi(B\lambda)\,d\lambda=\int_{\mathbb{R}^{d}}b(\xi)\varphi(\xi)\,d\xi.$$

###### Proof.

Choose a linear right inverse $S:\mathbb{R}^{d}\to\mathbb{R}^{r}$ of $B$ and a linear isomorphism $R:\mathbb{R}^{r-d}\to\ker B$. The map

$$T(\xi,\eta)=S\xi+R\eta$$

is an invertible linear map from $\mathbb{R}^{d}\times\mathbb{R}^{r-d}$ to $\mathbb{R}^{r}$, and $BT(\xi,\eta)=\xi$. Write $d\lambda=J\,d\xi\,d\eta$, where $J=|\det T|$.

For every $\xi_{0}\in\operatorname{supp}b\Subset\operatorname{int}P$, the fiber $B^{-1}(\xi_{0})$ meets $\Delta_{r}$. Hence there are neighbourhoods $U_{\xi_{0}}$ of $\xi_{0}$ and $V_{\xi_{0}}$ in $\mathbb{R}^{r-d}$ such that $T(U_{\xi_{0}}\times V_{\xi_{0}})\Subset\Delta_{r}$. By compactness, choose finitely many such product neighbourhoods $U_{\ell}\times V_{\ell}$ covering $\operatorname{supp}b$. Take a smooth partition of unity $\{\psi_{\ell}\}$ near $\operatorname{supp}b$, with $\operatorname{supp}\psi_{\ell}\Subset U_{\ell}$, and choose $\chi_{\ell}\in C_{c}^{\infty}(V_{\ell})$ with $\int\chi_{\ell}=1$.

Define, in the $(\xi,\eta)$ coordinates,

$$a(T(\xi,\eta))=J^{-1}b(\xi)\sum_{\ell}\psi_{\ell}(\xi)\chi_{\ell}(\eta),$$

and extend by zero. The support is compactly contained in $\Delta_{r}$, so $a\in C_{c}^{\infty}(\Delta_{r})$. Integrating first in $\eta$ gives

$$\int a(\lambda)\varphi(B\lambda)\,d\lambda=\int b(\xi)\varphi(\xi)\sum_{\ell}\psi_{\ell}(\xi)\,d\xi=\int b(\xi)\varphi(\xi)\,d\xi.$$

∎

### 4.2 The wave-packet construction

For $y_{j}\in\operatorname{int}E^{*}$, define on the real body $E$

$$\theta_{j}(t)=\arccos(y_{j}\cdot t).$$

There is $\varepsilon_{j}>0$ such that

$$\varepsilon_{j}\leq\theta_{j}(t)\leq\pi-\varepsilon_{j},\qquad t\in E.$$

Moreover,

$$\nabla\theta_{j}(x)=-g_{j},\qquad\theta_{j}\left(x+\frac{u}{n}\right)=\theta_{j}(x)-\frac{g_{j}\cdot u}{n}+O(n^{-2}),$$

uniformly for $u$ in bounded sets.

Let $b\in C_{c}^{\infty}(\operatorname{int}\mathcal{A}_{x})$. Choose the finite directions so that $\operatorname{supp}b\Subset\operatorname{int}P$, and let $a$ be given by lemma 4.1. Set $\Theta(x)=(\theta_{1}(x),\ldots,\theta_{r}(x))$ and define

$$P_{n}(t)=2^{r}n^{-r}\sum_{\begin{subarray}{c}k\in\mathbb{Z}^{r}\\ a(k/n)\neq 0\end{subarray}}a(k/n)e^{ik\cdot\Theta(x)}\prod_{j=1}^{r}T_{k_{j}}(y_{j}\cdot t).$$

Since $a$ is compactly supported in $\Delta_{r}$, every nonzero summand has $k_{j}\geq 1$ and $|k|_{1}\leq(1-\eta)n$ for a fixed $\eta>0$. Thus no negative-index Chebyshev polynomial occurs. Thus

$$P_{n}\in\Pi_{n}^{d}.$$

###### Lemma 4.2 (Poisson estimate).

For $a\in C_{c}^{\infty}(\mathbb{R}^{r})$, define

$$S_{n}(t)=n^{-r}\sum_{k\in\mathbb{Z}^{r}}a(k/n)e^{ik\cdot t}.$$

For every $M>0$ there is $C_{M}$ such that

$$|S_{n}(t)|\leq C_{M}\bigl(1+n\operatorname{dist}(t,2\pi\mathbb{Z}^{r})\bigr)^{-M},\qquad t\in\mathbb{R}^{r}.$$

###### Proof.

Poisson summation gives

$$S_{n}(t)=\sum_{\ell\in\mathbb{Z}^{r}}\widehat{a}\bigl(n(2\pi\ell-t)\bigr),$$

with $\widehat{a}(\eta)=\int a(\lambda)e^{-i\lambda\cdot\eta}\,d\lambda$. Since $a$ is smooth and compactly supported, $\widehat{a}$ is rapidly decreasing. Summing the resulting lattice estimates yields (17). ∎

###### Lemma 4.3 (Global localization of the wave packet).

For every $M>0$ there is $C_{M}$, independent of $n$ and $t\in E$, such that

$$|P_{n}(t)|\leq C_{M}(1+n\|t-x\|)^{-M}+C_{M}n^{-M}.$$

###### Proof.

Use

$$2T_{k}(s)=e^{ik\arccos s}+e^{-ik\arccos s}.$$

Expanding the product in (15) gives $2^{r}$ phase branches indexed by $\sigma\in\{-1,1\}^{r}$, with phase vector

$$t_{j}^{\sigma}(t)=\sigma_{j}\theta_{j}(t)+\theta_{j}(x).$$

The branch $\sigma=(-1,\ldots,-1)$ is the main branch. Its phase coordinates are $\theta_{j}(x)-\theta_{j}(t)$. By (13), these differences lie strictly between $-\pi$ and $\pi$, so their nearest lattice point in $2\pi\mathbb{Z}$ is zero. For the first $d$ directions, which are linearly independent,

$$|\theta_{j}(t)-\theta_{j}(x)|\geq|y_{j}\cdot(t-x)|.$$

Indeed, $|\frac{d}{ds}\arccos s|\geq 1$ on $(-1,1)$. If $Y$ is the matrix with rows $y_{1}^{T},\ldots,y_{d}^{T}$, then $\|Y(t-x)\|\geq c\|t-x\|$. Hence

$$\operatorname{dist}(t^{-}(t),2\pi\mathbb{Z}^{r})\geq c\|t-x\|.$$

Lemma 4.2 bounds the main branch by $C_{M}(1+n\|t-x\|)^{-M}$.

For every other branch, at least one coordinate has $\sigma_{j}=1$, so

$$t_{j}^{\sigma}(t)=\theta_{j}(t)+\theta_{j}(x)\in[2\varepsilon_{j},2\pi-2\varepsilon_{j}].$$

That coordinate stays a fixed positive distance from $2\pi\mathbb{Z}$. Lemma 4.2 therefore bounds every non-main branch by $C_{M}n^{-M}$. Summing the finitely many branches proves (18). ∎

###### Theorem 4.4 (Ridge–Chebyshev recovery).

Let $b\in C_{c}^{\infty}(\operatorname{int}\mathcal{A}_{x})$ and define

$$f_{b}(u)=\int_{\mathcal{A}_{x}}b(\xi)e^{iu\cdot\xi}\,d\xi.$$

There exist $P_{n}\in\Pi_{n}^{d}$ such that

$$P_{n}\left(x+\frac{u}{n}\right)\longrightarrow f_{b}(u)$$

locally uniformly for $u\in\mathbb{R}^{d}$, and

$$n^{d}\int_{E}|P_{n}(t)|^{2}\,d\mu(t)\longrightarrow(2\pi)^{d}w(x)\int_{\mathcal{A}_{x}}|b(\xi)|^{2}\,d\xi.$$

###### Proof.

The degree bound is (16). Expanding the Chebyshev factors, the main branch is

$$S_{n}\bigl(\Theta(x)-\Theta(t)\bigr),$$

where $S_{n}$ is as in lemma 4.2. By (14), for $t=x+u/n$,

$$\Theta(x)-\Theta\left(x+\frac{u}{n}\right)=\frac{1}{n}(g_{1}\cdot u,\ldots,g_{r}\cdot u)+O(n^{-2}).$$

Consequently, the main branch converges, by a Riemann-sum argument, to

$$\int_{\Delta_{r}}a(\lambda)e^{i(B\lambda)\cdot u}\,d\lambda=\int_{\mathcal{A}_{x}}b(\xi)e^{iu\cdot\xi}\,d\xi,$$

where the last equality is (12). The other branches tend to zero locally uniformly by the proof of lemma 4.3. This proves (19).

For the norm, choose a neighbourhood $U_{x}\Subset U$ on which $d\mu=w(t)dt$. Split the integral into $U_{x}$ and $E\setminus U_{x}$. On the complement, the distance from $x$ is positive, and (18) gives a contribution $O(n^{d-2M})$, which tends to zero for $2M>d$. On $U_{x}$, set $u=n(t-x)$. Then

$$n^{d}\int_{U_{x}}|P_{n}(t)|^{2}w(t)dt=\int_{n(U_{x}-x)}\left|P_{n}\left(x+\frac{u}{n}\right)\right|^{2}w\left(x+\frac{u}{n}\right)du.$$

The localization estimate gives an integrable majorant after choosing $2M>d$; the residual $n^{-M}$ term contributes $O(n^{d-2M})$. Dominated convergence and (19) yield

$$w(x)\int_{\mathbb{R}^{d}}|f_{b}(u)|^{2}du.$$

Finally, Plancherel’s theorem gives

$$\int_{\mathbb{R}^{d}}|f_{b}(u)|^{2}du=(2\pi)^{d}\int_{\mathcal{A}_{x}}|b(\xi)|^{2}d\xi,$$

which proves (20). ∎

###### Remark 4.5 (Density of the recovery class).

The functions $f_{b}$, $b\in C_{c}^{\infty}(\operatorname{int}\mathcal{A}_{x})$, form a dense subspace of $\operatorname{PW}(\mathcal{A}_{x})$ in $L^{2}(\mathbb{R}^{d})$. Indeed, $\partial\mathcal{A}_{x}$ has Lebesgue measure zero and $C_{c}^{\infty}(\operatorname{int}\mathcal{A}_{x})$ is dense in $L^{2}(\mathcal{A}_{x})$.

## 5 Compactness of rescaled polynomial spaces

We now prove the reverse inclusion: every bounded-energy local limit belongs to $\operatorname{PW}(\mathcal{A}_{x})$.

###### Proposition 5.1 (Local compactness).

Let $x\in U$, and let $p_{n}\in\Pi_{n}^{d}$ satisfy

$$\sup_{n}n^{d}\|p_{n}\|_{L^{2}(\mu)}^{2}<\infty.$$

Then the rescaled functions $q_{n}(u)=p_{n}(x+u/n)$ have a subsequence converging locally uniformly on $\mathbb{C}^{d}$ to an entire function $f$. Every such limit satisfies

$$w(x)\|f\|_{L^{2}(\mathbb{R}^{d})}^{2}\leq\liminf_{j\to\infty}n_{j}^{d}\|p_{n_{j}}\|_{L^{2}(\mu)}^{2},$$

where $q_{n_{j}}\to f$ is the chosen convergent subsequence, and

$$\operatorname{supp}\widehat{f}\subseteq\mathcal{A}_{x}.$$

The same assertion holds when $n$ is restricted at the outset to any increasing subsequence.

###### Proof.

The proof is divided into three steps.

*Step 1: local normality.* Choose nested cubes $Q_{1}\Subset Q_{0}\Subset U$ around $x$. Since $w$ is positive and continuous, $w\geq c>0$ on $Q_{0}$. By (21),

$$\int_{Q_{0}}|p_{n}(t)|^{2}dt\leq Cn^{-d}.$$

Here is a direct interior evaluation estimate. On $I^{d}=[-1,1]^{d}$, set $R(t)=p(t)\prod_{j}(1-t_{j}^{2})$ and use the probability measure $d\nu=\pi^{-d}\prod_{j}(1-t_{j}^{2})^{-1/2}dt$. Then

$$\|R\|_{L^{2}(\nu)}^{2}\leq\pi^{-d}\|p\|_{L^{2}(I^{d})}^{2}.$$

The univariate orthonormal system is $1,\sqrt{2}T_{1},\sqrt{2}T_{2},\ldots$, whose diagonal kernel through degree $n+2$ is at most $2n+5$. Tensor-product Cauchy–Schwarz gives

$$|p(s)|^{2}\leq\frac{(2n+5)^{d}}{\pi^{d}\prod_{j}(1-s_{j}^{2})^{2}}\|p\|_{L^{2}(I^{d})}^{2},\qquad s\in(-1,1)^{d}.$$

Affine rescaling to the nested cubes, followed by the preceding integral bound, gives

$$\|p_{n}\|_{L^{\infty}(Q_{1})}\leq C.$$

Applying the one-variable Bernstein–Walsh inequality successively in the coordinates of $Q_{1}$ bounds $|p_{n}(z)|$ by $C\exp(n\sum_{j}V_{I_{j}}(z_{j}))$, where $Q_{1}=\prod_{j}I_{j}$. The interval expansion (11) therefore implies that

$$\sup_{\zeta\in C}\left|p_{n}\left(x+\frac{\zeta}{n}\right)\right|\leq C_{C}$$

for every compact $C\subset\mathbb{C}^{d}$. Thus $q_{n}$ is a normal family. Montel’s theorem gives a locally uniformly convergent subsequence with entire limit $f$.

*Step 2: the $L^{2}$ bound.* For every fixed $R>0$ and all sufficiently large $n$, the set $x+B_{R}/n$ lies in $U$. Changing variables gives

$$n^{d}\int_{x+B_{R}/n}|p_{n}(t)|^{2}d\mu(t)=\int_{B_{R}}|q_{n}(u)|^{2}w\left(x+\frac{u}{n}\right)du.$$

Along the chosen convergent subsequence, local uniform convergence and continuity of $w$ imply

$$w(x)\int_{B_{R}}|f(u)|^{2}du\leq\liminf_{j\to\infty}n_{j}^{d}\|p_{n_{j}}\|_{L^{2}(\mu)}^{2}.$$

Letting $R\to\infty$ proves (22), and in particular $f|_{\mathbb{R}^{d}}\in L^{2}(\mathbb{R}^{d})$.

*Step 3: Fourier support.* The local bound (24) is not a global bound on $E$. By (2) and (21),

$$\|p_{n}\|_{L^{\infty}(E)}\leq CM_{n}n^{-d/2}.$$

Choose

$$m_{n}=\left\lceil\sqrt{n(1+\log M_{n})}\right\rceil.$$

Then $m_{n}=o(n)$ and $\log M_{n}/m_{n}\to 0$. Choose $\varepsilon>0$ so small that

$$0<1-\varepsilon\|t-x\|^{2}\leq 1,\qquad t\in E,$$

and define the polynomial localizer

$$r_{n}(z)=\left(1-\varepsilon\sum_{j=1}^{d}(z_{j}-x_{j})^{2}\right)^{m_{n}}.$$

On the real body,

$$0<r_{n}(t)\leq e^{-\varepsilon m_{n}\|t-x\|^{2}}.$$

Near $x$, (24) bounds $p_{n}$ uniformly. Away from a fixed neighbourhood of $x$, the decay of $r_{n}$ dominates $M_{n}$, because $\log M_{n}=o(m_{n})$. Hence

$$\|p_{n}r_{n}\|_{L^{\infty}(E)}\leq C.$$

Also, $\deg(p_{n}r_{n})\leq n+2m_{n}=n(1+o(1))$, and

$$r_{n}\left(x+\frac{\zeta}{n}\right)=\left(1-\frac{\varepsilon}{n^{2}}\sum_{j=1}^{d}\zeta_{j}^{2}\right)^{m_{n}}\longrightarrow 1$$

locally uniformly on $\mathbb{C}^{d}$. Thus $p_{n}r_{n}$ has the same local limit $f$ as $p_{n}$.

The Bernstein–Walsh inequality now gives

$$\left|p_{n}r_{n}\left(x+\frac{\zeta}{n}\right)\right|\leq C\exp\left((n+2m_{n})V_{E}\left(x+\frac{\zeta}{n}\right)\right).$$

By lemma 3.1,

$$|f(\zeta)|\leq C\exp\bigl(h_{\mathcal{A}_{x}}(\operatorname{Im}\zeta)\bigr),\qquad\zeta\in\mathbb{C}^{d}.$$

The constant $C$ is the same for all $\zeta$: it comes from (25), not from a compact-dependent normal-family bound. The $L^{2}$ Paley–Wiener theorem for compact convex spectral sets (see, e.g., [13]) therefore implies (23). This completes the proof. ∎

###### Remark 5.2 (Why the localizer is sufficient).

The multiplier $r_{n}$ is a simple quadratic polynomial raised to a sublinear power. Its degree is $o(n)$, so it does not change the limiting exponential type, while its real restriction decays like $e^{-cm_{n}\|t-x\|^{2}}$. The only global growth to suppress is the subexponential Bernstein–Markov factor. No boundary regularity or needle-polynomial construction is needed.

## 6 Convergence of the local reproducing kernels

We now use the standard two-sided extremal argument associated with recovery and compactness; compare the general framework in [11]. The additional polarization step identifies all finite kernel matrices. For fixed $x\in U$, define

$$\mathcal{H}_{n,x}=\{u\mapsto p(x+u/n):p\in\Pi_{n}^{d}\}$$

with norm

$$\|q\|_{n,x}^{2}=n^{d}\int_{E}|p(t)|^{2}d\mu(t),\qquad q(u)=p(x+u/n).$$

Its reproducing kernel is

$$k_{n,x}(u,v)=n^{-d}K_{n}^{\mu}(x+u/n,x+v/n).$$

The candidate limit is $\mathcal{H}_{x}=\operatorname{PW}(\mathcal{A}_{x})$ with norm

$$\|f\|_{x}^{2}=w(x)\int_{\mathbb{R}^{d}}|f(u)|^{2}du.$$

Using the Fourier representation $f(u)=\int_{\mathcal{A}_{x}}b(\xi)e^{iu\cdot\xi}d\xi$, Plancherel gives

$$\|f\|_{x}^{2}=(2\pi)^{d}w(x)\int_{\mathcal{A}_{x}}|b(\xi)|^{2}d\xi.$$

Its reproducing kernel is

$$k_{x}(u,v)=\frac{1}{(2\pi)^{d}w(x)}\int_{\mathcal{A}_{x}}e^{i(u-v)\cdot\xi}d\xi.$$

###### Lemma 6.1 (Convergence of evaluation functionals).

Let $u_{1},\ldots,u_{m}\in\mathbb{R}^{d}$ and $c_{1},\ldots,c_{m}\in\mathbb{C}$. Define $L(f)=\sum_{j=1}^{m}c_{j}f(u_{j})$. Then

$$\|L\|_{\mathcal{H}_{n,x}^{*}}\longrightarrow\|L\|_{\mathcal{H}_{x}^{*}}.$$

###### Proof.

The local evaluation bound from Step 1 of proposition 5.1 makes the dual norms uniformly bounded. For the upper bound, first select a subsequence along which these norms tend to their limsup; relabel it by $n$. Choose near-extremizers $q_{n}\in\mathcal{H}_{n,x}$ with $\|q_{n}\|_{n,x}\leq 1$ and $|L(q_{n})|\geq\|L\|_{\mathcal{H}_{n,x}^{*}}-o(1)$. Proposition 5.1 gives a subsequence converging locally uniformly to $q\in\mathcal{H}_{x}$ with $\|q\|_{x}\leq 1$. Hence

$$\limsup_{n\to\infty}\|L\|_{\mathcal{H}_{n,x}^{*}}\leq\|L\|_{\mathcal{H}_{x}^{*}}.$$

For the lower bound, take any nonzero $f$ in the dense recovery class from theorem 4.4. There are $q_{n}\in\mathcal{H}_{n,x}$ with $q_{n}\to f$ locally uniformly and $\|q_{n}\|_{n,x}\to\|f\|_{x}$. Thus

$$\liminf_{n\to\infty}\|L\|_{\mathcal{H}_{n,x}^{*}}\geq\frac{|L(f)|}{\|f\|_{x}}.$$

Taking the supremum over the dense recovery class gives the reverse inequality. ∎

###### Proof of theorem 2.1.

For any finite set of real points $u_{1},\ldots,u_{m}$, the squared norm of a linear combination of evaluations is the corresponding quadratic form in the kernel matrix $(k_{n,x}(u_{j},u_{k}))_{j,k}$. By lemma 6.1, these quadratic forms converge to those of $(k_{x}(u_{j},u_{k}))_{j,k}$. Polarization therefore gives

$$k_{n,x}(u,v)\longrightarrow k_{x}(u,v),\qquad u,v\in\mathbb{R}^{d}.$$

We upgrade this to local uniform convergence. If $q\in\mathcal{H}_{n,x}$ has norm at most one, then its representing polynomial has $L^{2}(\mu)$ norm at most $n^{-d/2}$. The local Nikolskii estimate and the Bernstein–Walsh inequality on a fixed interior cube, as in Step 1 of proposition 5.1, show that evaluation at any complex point in a fixed compact set has uniformly bounded norm on $\mathcal{H}_{n,x}$. Cauchy–Schwarz therefore gives local uniform bounds for the complexified kernels. They form a normal family. Every subsequential limit agrees with $k_{x}$ on $\mathbb{R}^{d}\times\mathbb{R}^{d}$, and the identity theorem in each variable identifies the limit uniquely with (28). Thus convergence is locally uniform in the complex variables, in particular uniformly for real $u,v$ in compact sets.

For uniformity in $x$ on compact subsets of $U$, argue by contradiction. Suppose that there are $n_{j}\to\infty$, $x_{j}\in D$, and bounded $u_{j},v_{j}$ for which the asserted convergence fails. After passing to a subsequence, assume $x_{j}\to x_{\infty}\in D$ and $u_{j}\to u$, $v_{j}\to v$.

The compactness argument is uniform for these moving centres. Since $D\Subset U$, choose a fixed $r>0$ such that the cubes $Q_{0,j}=x_{j}+[-2r,2r]^{d}$ and $Q_{1,j}=x_{j}+[-r,r]^{d}$ lie in $U$ for every $j$. The density $w$ has a uniform positive lower bound on their union. The elementary cube estimate, the local Bernstein–Walsh bound, and the polynomial localizer centred at $x_{j}$ therefore have constants independent of $j$. The uniform extremal expansion in lemma 3.1 then gives the Fourier-support constraint with limiting body $\mathcal{A}_{x_{\infty}}$.

For recovery, take $b\in C_{c}^{\infty}(\operatorname{int}\mathcal{A}_{x_{\infty}})$ and choose the finite directions $y_{1},\ldots,y_{r}$ and lifting amplitude $a$ at $x_{\infty}$. For each $j$, use the same directions and amplitude, but centre the wave packet at $x_{j}$, with phases $\theta_{\ell}(x_{j})$. Since $g_{x_{j}}(y_{\ell})\to g_{x_{\infty}}(y_{\ell})$, the main Riemann sums converge locally uniformly to

$$\int_{\Delta_{r}}a(\lambda)e^{i(B_{x_{\infty}}\lambda)\cdot u}\,d\lambda=\int_{\mathcal{A}_{x_{\infty}}}b(\xi)e^{iu\cdot\xi}\,d\xi.$$

The global localization constants are uniform in $j$: the directions are fixed in $\operatorname{int}E^{*}$, and the first $d$ remain linearly independent. The same dominated-convergence argument gives convergence of the rescaled norms, with $w(x_{j})\to w(x_{\infty})$. Thus recovery also holds along the moving centres.

The compactness and recovery arguments now give convergence of all finite evaluation Gram matrices to those of the limiting Paley–Wiener space at $x_{\infty}$. Finally, $x\mapsto\mathcal{A}_{x}$ is continuous in the Hausdorff metric, because $g_{x}(y)$ is jointly continuous on $D\times\partial E^{*}$. Convex bodies with nonempty interior have boundary of Lebesgue measure zero; Hausdorff convergence here therefore gives $\mathbf{1}_{\mathcal{A}_{x_{j}}}\to\mathbf{1}_{\mathcal{A}_{x_{\infty}}}$ in $L^{1}$ on a common bounded set. Consequently their Fourier integrals converge locally uniformly, contradicting the assumed discrepancy. This proves the stated compact-uniform convergence. ∎

## 7 Classical bulk profiles as Fourier transforms of local spectral bodies

The main theorem gives the limiting normalized kernel in the form

$$\mathcal{U}_{x}(z)=\frac{1}{\operatorname{vol}(\mathcal{A}_{x})}\int_{\mathcal{A}_{x}}e^{iz\cdot\xi}\,d\xi,\qquad z=u-v.$$

Thus the universal profile is the characteristic function (Fourier transform) of the uniform probability measure on the local spectral body. This section explains how the familiar sine and Bessel profiles arise from this formula.

### 7.1 Ellipsoids and normalized Bessel functions

For $\nu>-1$, write

$$J_{\nu}^{*}(r)=r^{-\nu}J_{\nu}(r),\qquad J_{\nu}^{*}(0)=\frac{1}{2^{\nu}\Gamma(\nu+1)},$$

where the formula for positive real $r$ is extended by the even entire power series

$$J_{\nu}^{*}(r)=2^{-\nu}\sum_{k=0}^{\infty}\frac{(-r^{2}/4)^{k}}{k!\,\Gamma(k+\nu+1)}.$$

This convention removes any branch ambiguity.

###### Proposition 7.1 (Fourier transform of an ellipsoid).

Let $M$ be a real symmetric positive-definite $d\times d$ matrix and let

$$\mathcal{E}_{M}=\{\xi\in\mathbb{R}^{d}:\xi^{\mathsf{T}}M\xi\leq 1\}.$$

Then

$$\operatorname{vol}(\mathcal{E}_{M})=\frac{\omega_{d}}{\sqrt{\det M}},\qquad\omega_{d}=\frac{\pi^{d/2}}{\Gamma(d/2+1)},$$

and, for $z\in\mathbb{R}^{d}$,

$$\frac{1}{\operatorname{vol}(\mathcal{E}_{M})}\int_{\mathcal{E}_{M}}e^{iz\cdot\xi}\,d\xi=\frac{J_{d/2}^{*}\!\left(\sqrt{z^{\mathsf{T}}M^{-1}z}\right)}{J_{d/2}^{*}(0)}.$$

The identity extends to complex $z$ by analytic continuation, with the right-hand side interpreted through the entire power series in $z^{\mathsf{T}}M^{-1}z$.

###### Proof.

Use the change of variables $\xi=M^{-1/2}\eta$. The ellipsoid is mapped to the unit ball $B_{d}$, and the Jacobian $(\det M)^{-1/2}$ cancels after normalization. Rotational invariance reduces the remaining integral to

$$\frac{1}{\omega_{d}}\int_{B_{d}}e^{i(M^{-1/2}z)\cdot\eta}\,d\eta.$$

The standard Fourier transform of the indicator of the unit ball is

$$\int_{B_{d}}e^{i\zeta\cdot\eta}\,d\eta=(2\pi)^{d/2}\frac{J_{d/2}(\|\zeta\|)}{\|\zeta\|^{d/2}}.$$

Dividing by $\omega_{d}$ and using $J_{d/2}^{*}(0)=1/(2^{d/2}\Gamma(d/2+1))$ gives (30). ∎

The proposition shows that the normalized Bessel function is not tied to a particular orthogonal-polynomial basis. It is the Fourier transform of uniform volume measure on a Euclidean ball, transported by a linear map. The dimension fixes the Bessel order $d/2$, while the ellipsoid’s shape enters only through the quadratic form $z^{\mathsf{T}}M^{-1}z$.

The same Fourier form has a classical spectral antecedent. Piazzon [19, Theorems 1 and 2] identifies the total-degree polynomial spaces on the ball and simplex, for their equilibrium weights, with spectral subspaces of the Baran Laplacians. Combining this identification with Hörmander’s local spectral-function theorem [12, Theorem 5.1] gives the interior Fourier integral over the principal-symbol unit co-ball, and hence the Bessel profile. Here the degree-$n$ spectral threshold is $n^{2}+O(n)$; the local Weyl remainder is of lower order on compact interior sets. This consequence of the two results is distinct from the direct recovery proof for general, possibly non-ellipsoidal, co-balls given above.

### 7.2 The interval and the sine kernel

For $E=[-1,1]$, the Baran co-ball at $x\in(-1,1)$ is

$$\mathcal{A}_{x}=\left[-\frac{1}{\sqrt{1-x^{2}}},\frac{1}{\sqrt{1-x^{2}}}\right].$$

Consequently,

$$\mathcal{U}_{x}(z)=\frac{1}{\operatorname{vol}(\mathcal{A}_{x})}\int_{\mathcal{A}_{x}}e^{iz\xi}\,d\xi=\frac{\sin\!\left(z/\sqrt{1-x^{2}}\right)}{z/\sqrt{1-x^{2}}}.$$

For $d=1$, the Christoffel consequence of the main theorem gives

$$w(x)K_{n}^{\mu}(x,x)\sim\frac{n}{\pi\sqrt{1-x^{2}}}.$$

Thus the microscopic displacement $a/(w(x)K_{n}^{\mu}(x,x))$ is asymptotic to $\pi a\sqrt{1-x^{2}}/n$. Substituting this scale into (31) yields

$$\frac{\sin\pi(a-b)}{\pi(a-b)},$$

the classical sine-kernel profile in Lubinsky’s one-dimensional bulk universality theorem [17]. In this sense, the sine kernel is the one-dimensional instance of the same local Fourier-geometric principle.

### 7.3 The ball: the Bessel profile of Kroó–Lubinsky

For the unit ball $B^{d}$, the Baran co-ball is the ellipsoid

$$\mathcal{A}_{x}^{B}=\{\xi:\xi^{\mathsf{T}}M_{B}(x)\xi\leq 1\},\qquad M_{B}(x)=I-xx^{\mathsf{T}}.$$

The matrix determinant lemma and the Sherman–Morrison formula give

$$\det M_{B}(x)=1-\|x\|^{2},\qquad M_{B}(x)^{-1}=I+\frac{xx^{\mathsf{T}}}{1-\|x\|^{2}}.$$

Hence, for $z=u-v$,

$$z^{\mathsf{T}}M_{B}(x)^{-1}z=\|u-v\|^{2}+\frac{(x\cdot(u-v))^{2}}{1-\|x\|^{2}}=:G(x,u,v).$$

Proposition 7.1 therefore yields

$$\mathcal{U}_{x}^{B}(u-v)=\frac{J_{d/2}^{*}\!\left(\sqrt{G(x,u,v)}\right)}{J_{d/2}^{*}(0)}.$$

This is exactly the normalized Bessel profile in Theorem 1.7 of Kroó and Lubinsky [15]. Their theorem establishes the limit for regular measures on the ball. The reference-kernel identity is based on Xu’s formula for Jacobi-weight Fourier series on the ball [24]; Kroó and Lubinsky combine it with the Mehler–Heine formula and then transfer the limit to general measures. Formula (32) supplies a geometric explanation for the resulting special function: the local spectral body is an ellipsoid, and its normalized Fourier transform is Bessel.

### 7.4 The simplex: a parallel ellipsoidal example

The standard simplex is not centrally symmetric, so it is not covered by the main theorem. It nevertheless provides an instructive parallel example. Write

$$\Sigma^{d}=\{x_{j}>0,\ \sum_{j=1}^{d}x_{j}<1\},\qquad x_{d+1}=1-\sum_{j=1}^{d}x_{j}.$$

The Baran metric of the simplex is Riemannian; its inverse metric matrix, equivalently the quadratic form defining the local co-ball, is

$$M_{T}(x)=\operatorname{diag}(x_{1},\ldots,x_{d})-xx^{\mathsf{T}}.$$

The Sherman–Morrison formula gives

$$M_{T}(x)^{-1}=\operatorname{diag}(x_{1}^{-1},\ldots,x_{d}^{-1})+\frac{\mathbf{1}\mathbf{1}^{\mathsf{T}}}{x_{d+1}}.$$

Thus, with $z_{j}=u_{j}-v_{j}$ for $1\leq j\leq d$ and $z_{d+1}=-\sum_{j=1}^{d}z_{j}$,

$$z^{\mathsf{T}}M_{T}(x)^{-1}z=\sum_{j=1}^{d+1}\frac{z_{j}^{2}}{x_{j}}=:H(x,u,v).$$

The corresponding ellipsoid Fourier transform is therefore

$$\frac{J_{d/2}^{*}\!\left(\sqrt{H(x,u,v)}\right)}{J_{d/2}^{*}(0)},$$

which is precisely the profile in Theorem 1.8 of Kroó and Lubinsky [15]. Their reference-kernel representation uses Xu’s Jacobi-weight Fourier-series formula for the simplex [23]. The Riemannian Baran geometry of the simplex and its relation to polynomial eigenfunctions are established by Piazzon [19]. We include the simplex as a comparison, not as an application of the centrally symmetric theorem.

### 7.5 Beyond ellipsoids

The Bessel function is therefore not the universal bulk kernel for multivariate polynomials. The universal object is the normalized Fourier transform of the local spectral body $\mathcal{A}_{x}$. Bessel functions occur when $\mathcal{A}_{x}$ is an ellipsoid. For the cube, $\mathcal{A}_{x}$ is a weighted cross-polytope; for other centrally symmetric polytopes it can be a position-dependent polytope. Their limiting kernels are the corresponding polyhedral Fourier profiles, not in general Bessel functions.

This distinction is important: the Christoffel function sees only the volume of $\mathcal{A}_{x}$, whereas the full near-diagonal kernel sees its shape. The phase-space description therefore predicts not just a local density, but the entire directional correlation profile of the polynomial space.

## 8 Non-ellipsoidal examples

Throughout this section,

$$\operatorname{sinc}(t)=\begin{cases}\sin(t)/t,&t\neq 0,\\ 1,&t=0.\end{cases}$$

For the local spectral body $\mathcal{A}_{x}$, write

$$\Phi_{x}(z)=\frac{1}{\operatorname{vol}(\mathcal{A}_{x})}\int_{\mathcal{A}_{x}}e^{iz\cdot\xi}\,d\xi.$$

For a centrally symmetric polytope with $E^{*}=\operatorname{conv}\{\pm y_{1},\ldots,\pm y_{m}\}$, the co-ball reduces to

$$\mathcal{A}_{x}=\operatorname{conv}\{\pm g_{x}(y_{1}),\ldots,\pm g_{x}(y_{m})\}.$$

Indeed, fix $v$ and put $M=\max_{j}|v\cdot g_{x}(y_{j})|$. The convex quadratic function $(v\cdot y)^{2}+M^{2}(x\cdot y)^{2}$ is at most $M^{2}$ at every vertex, and therefore throughout $E^{*}$. Since $|x\cdot y|<1$ there, $|v\cdot g_{x}(y)|\leq M$. Equality of support functions proves (33).

### 8.1 The cube

For $Q_{d}=[-1,1]^{d}$, the polar is the cross-polytope $\{y:\sum_{j}|y_{j}|\leq 1\}$. The Baran metric is

$$F_{Q}(x;v)=\max_{1\leq j\leq d}\frac{|v_{j}|}{\sqrt{1-x_{j}^{2}}},$$

and its dual unit ball is

$$\mathcal{A}_{x}=\left\{\xi:\sum_{j=1}^{d}\sqrt{1-x_{j}^{2}}|\xi_{j}|\leq 1\right\}.$$

This is a weighted cross-polytope, not an ellipsoid. Its volume is

$$\operatorname{vol}(\mathcal{A}_{x})=\frac{2^{d}}{d!\prod_{j=1}^{d}\sqrt{1-x_{j}^{2}}}.$$

The main theorem yields

$$N_{n}\lambda_{n}^{\mu}(x)\longrightarrow\pi^{d}w(x)\prod_{j=1}^{d}\sqrt{1-x_{j}^{2}}.$$

For the product Chebyshev measure, the near-diagonal kernel can also be computed directly by an elementary Riemann-sum calculation from its tensor-product Chebyshev basis with a total-degree cutoff. We include this example as a consistency check, without a novelty claim for the cube. The resulting Fourier region is exactly the cross-polytope above. Its Fourier transform is generally not a Bessel function, illustrating that the local spectral geometry, rather than the name of the orthogonal-polynomial family, determines the universal profile.

### 8.2 Rectangles and boxes

Let

$$B=\prod_{j=1}^{d}[\alpha_{j},\beta_{j}],\qquad x\in\operatorname{int}B,$$

and put

$$\ell_{j}(x)=\sqrt{(x_{j}-\alpha_{j})(\beta_{j}-x_{j})}.$$

The product property of the Siciak extremal function, together with the one-dimensional interval formula, gives

$$F_{B}(x;v)=\max_{1\leq j\leq d}\frac{|v_{j}|}{\ell_{j}(x)}.$$

Consequently the local spectral body is the weighted cross-polytope

$$\mathcal{A}_{x}=\left\{\xi\in\mathbb{R}^{d}:\sum_{j=1}^{d}\ell_{j}(x)|\xi_{j}|\leq 1\right\},\qquad\operatorname{vol}(\mathcal{A}_{x})=\frac{2^{d}}{d!\prod_{j=1}^{d}\ell_{j}(x)}.$$

The normalized Fourier profile can be written in every dimension as

$$\Phi_{x}(z)=d!\int_{\Delta_{d}}\prod_{j=1}^{d}\cos\left(\frac{z_{j}t_{j}}{\ell_{j}(x)}\right)\,dt,\qquad\Delta_{d}=\{t_{j}\geq 0:\ t_{1}+\cdots+t_{d}\leq 1\}.$$

Thus the main theorem yields

$$N_{n}\lambda_{n}^{\mu}(x)\longrightarrow\pi^{d}w(x)\prod_{j=1}^{d}\ell_{j}(x).$$

In dimension two, write $q_{j}=z_{j}/\ell_{j}(x)$. The diamond $\{|\eta_{1}|+|\eta_{2}|\leq 1\}$ becomes the square $[-1,1]^{2}$ under $s=\eta_{1}+\eta_{2}$, $t=\eta_{1}-\eta_{2}$, with $d\eta_{1}d\eta_{2}=\frac{1}{2}\,ds\,dt$. Hence the Fourier integral separates:

$$\Phi_{x}(z)=\operatorname{sinc}\left(\frac{q_{1}+q_{2}}{2}\right)\operatorname{sinc}\left(\frac{q_{1}-q_{2}}{2}\right).$$

In particular, for a rectangle $[\alpha_{1},\beta_{1}]\times[\alpha_{2},\beta_{2}]$, the normalized bulk kernel has the explicit limit

$$\frac{K_{n}^{\mu}(x+u/n,x+v/n)}{K_{n}^{\mu}(x,x)}\longrightarrow\operatorname{sinc}\left[\frac{1}{2}\left(\frac{u_{1}-v_{1}}{\ell_{1}(x)}+\frac{u_{2}-v_{2}}{\ell_{2}(x)}\right)\right]\operatorname{sinc}\left[\frac{1}{2}\left(\frac{u_{1}-v_{1}}{\ell_{1}(x)}-\frac{u_{2}-v_{2}}{\ell_{2}(x)}\right)\right].$$

A rectangle in physical space therefore gives a diamond, not a rectangle, in local spectral space. This reflects the total-degree constraint. By contrast, a tensor-product degree cutoff would produce a box-shaped spectral region and a product of coordinate sinc functions. More generally, an affine image $c+L[-1,1]^{d}$ has local spectral body

$$L^{-\mathsf{T}}\left\{\eta:\sum_{j=1}^{d}\sqrt{1-s_{j}^{2}}\,|\eta_{j}|\leq 1\right\},\qquad s=L^{-1}(x-c),$$

so the same calculation covers rotated rectangles and parallelepipeds.

### 8.3 The regular hexagon: a change of local spectral shape

Let

$$H=\operatorname{conv}\{(\cos(k\pi/3),\sin(k\pi/3)):0\leq k<6\}.$$

Its polar has vertices $\pm y_{1},\pm y_{2},\pm y_{3}$, where

$$y_{1}=(1,1/\sqrt{3}),\qquad y_{2}=(0,2/\sqrt{3}),\qquad y_{3}=(-1,1/\sqrt{3}),\qquad y_{2}=y_{1}+y_{3}.$$

For an arbitrary interior base point $x=(x_{1},x_{2})$, set

$$q_{j}=x\cdot y_{j},\qquad h_{j}=\sqrt{1-q_{j}^{2}},\qquad b_{j}=\frac{y_{j}}{h_{j}},\qquad S=h_{1}+h_{2}+h_{3}.$$

The finite-polar formula (33) gives

$$\mathcal{A}_{x}=\operatorname{conv}\{\pm b_{1},\pm b_{2},\pm b_{3}\}.$$

The vectors satisfy

$$y_{1}=y_{2}-y_{3},\qquad y_{2}=y_{1}+y_{3},\qquad y_{3}=y_{2}-y_{1}.$$

It follows that the pair $\pm b_{j}$ is redundant precisely when

$$h_{j}\geq h_{k}+h_{\ell},\qquad\{j,k,\ell\}=\{1,2,3\}.$$

For example, if $h_{2}\geq h_{1}+h_{3}$, then

$$b_{2}=\frac{h_{1}}{h_{2}}b_{1}+\frac{h_{3}}{h_{2}}b_{3}$$

lies in $\operatorname{conv}\{\pm b_{1},\pm b_{3}\}$; the other cases follow cyclically.

The location of the transition has a particularly simple description. The identity

$$S(-h_{1}+h_{2}+h_{3})(h_{1}-h_{2}+h_{3})(h_{1}+h_{2}-h_{3})=3-4\|x\|^{2}$$

follows by substituting $q_{1}=x_{1}+x_{2}/\sqrt{3}$, $q_{2}=2x_{2}/\sqrt{3}$, $q_{3}=-x_{1}+x_{2}/\sqrt{3}$ and using $q_{2}=q_{1}+q_{3}$ and $q_{1}^{2}+q_{2}^{2}+q_{3}^{2}=2\|x\|^{2}$. Since all $h_{j}$ are positive in the interior, (39) shows that

$$\begin{cases}\|x\|<\sqrt{3}/2:&\text{all three strict triangle inequalities hold},\\ \|x\|=\sqrt{3}/2:&\text{exactly one triangle equality holds},\\ \|x\|>\sqrt{3}/2:&\text{exactly one of the three triangle inequalities fails}.\end{cases}$$

The circle $\|x\|=\sqrt{3}/2$ is the incircle of $H$; its six tangency points lie on $\partial H$ and are excluded from the interior statement. Thus the central disk corresponds to a hexagonal local spectral body, whereas the six corner regions outside the incircle correspond to parallelograms.

#### The incircle region: hexagonal local spectral bodies.

If $\|x\|<\sqrt{3}/2$, then all six points in (38) are vertices. The area is

$$\operatorname{vol}(\mathcal{A}_{x})=\frac{2S}{\sqrt{3}\,h_{1}h_{2}h_{3}}.$$

For an explicit Fourier profile, define

$$g_{1}=\frac{b_{2}-b_{1}}{2},\qquad g_{2}=\frac{b_{3}-b_{2}}{2},\qquad g_{3}=-\frac{b_{1}+b_{3}}{2}.$$

The identities

$$b_{1}=-g_{1}-g_{2}-g_{3},\qquad b_{2}=g_{1}-g_{2}-g_{3},\qquad b_{3}=g_{1}+g_{2}-g_{3}$$

show that $\mathcal{A}_{x}\subseteq Z$, where

$$Z=[-g_{1},g_{1}]+[-g_{2},g_{2}]+[-g_{3},g_{3}].$$

The determinant identities below imply

$$\operatorname{vol}(Z)=4\sum_{i<j}\det(g_{i},g_{j})=\frac{2S}{\sqrt{3}\,h_{1}h_{2}h_{3}}.$$

This equals the shoelace area of $\mathcal{A}_{x}$, so $\mathcal{A}_{x}=Z$. We have

$$\displaystyle\det(g_{1},g_{2}) \displaystyle=\frac{h_{1}+h_{3}-h_{2}}{2\sqrt{3}\,h_{1}h_{2}h_{3}},$$

$$\displaystyle\det(g_{1},g_{3}) \displaystyle=\frac{h_{2}+h_{3}-h_{1}}{2\sqrt{3}\,h_{1}h_{2}h_{3}},$$

$$\displaystyle\det(g_{2},g_{3}) \displaystyle=\frac{h_{1}+h_{2}-h_{3}}{2\sqrt{3}\,h_{1}h_{2}h_{3}}.$$

All three determinants are positive in this regime. Put

$$\omega_{12}=\frac{h_{1}+h_{3}-h_{2}}{S},\qquad\omega_{13}=\frac{h_{2}+h_{3}-h_{1}}{S},\qquad\omega_{23}=\frac{h_{1}+h_{2}-h_{3}}{S}.$$

They are positive and sum to one. For a planar three-generator zonotope $Z=[-g_{1},g_{1}]+[-g_{2},g_{2}]+[-g_{3},g_{3}]$, the six parallelograms

$$P_{ij}^{\pm}=\pm g_{k}+[-g_{i},g_{i}]+[-g_{j},g_{j}],\qquad\{i,j,k\}=\{1,2,3\},$$

cover $Z$ exactly twice, up to boundaries. Indeed, a generic fiber of the linear map

$$[-1,1]^{3}\ni(t_{1},t_{2},t_{3})\longmapsto t_{1}g_{1}+t_{2}g_{2}+t_{3}g_{3}$$

is a line segment whose two endpoints lie on two faces of the cube. The images of those faces are precisely the six parallelograms above. Since

$$\int_{P_{ij}^{\pm}}e^{iz\cdot\xi}\,d\xi=4\det(g_{i},g_{j})e^{\pm iz\cdot g_{k}}\operatorname{sinc}(z\cdot g_{i})\operatorname{sinc}(z\cdot g_{j}),$$

the two-fold covering gives the normalized Fourier formula below. The weights $\omega_{ij}$ are exactly

$$\omega_{ij}=\frac{\det(g_{i},g_{j})}{\det(g_{1},g_{2})+\det(g_{1},g_{3})+\det(g_{2},g_{3})}.$$

The normalized Fourier transform of a planar zonotope generated by three segments therefore has the elementary formula

$$\displaystyle\Phi_{x}(z)={} \displaystyle\omega_{12}\cos(z\cdot g_{3})\,\operatorname{sinc}(z\cdot g_{1})\,\operatorname{sinc}(z\cdot g_{2})$$

$$\displaystyle+\omega_{13}\cos(z\cdot g_{2})\,\operatorname{sinc}(z\cdot g_{1})\,\operatorname{sinc}(z\cdot g_{3})$$

$$\displaystyle+\omega_{23}\cos(z\cdot g_{1})\,\operatorname{sinc}(z\cdot g_{2})\,\operatorname{sinc}(z\cdot g_{3}).$$

#### The outer corner regions: parallelogram local spectral bodies.

Suppose $\|x\|>\sqrt{3}/2$, and let $j$ be the unique index for which $h_{j}>h_{k}+h_{\ell}$, with $\{j,k,\ell\}=\{1,2,3\}$. Then $\pm b_{j}$ lie inside the parallelogram generated by the other two pairs, and

$$\mathcal{A}_{x}=\operatorname{conv}\{\pm b_{k},\pm b_{\ell}\}.$$

Put

$$a=\frac{b_{k}+b_{\ell}}{2},\qquad c=\frac{b_{k}-b_{\ell}}{2}.$$

Since

$$\mathcal{A}_{x}=[-a,a]+[-c,c],$$

its area and normalized Fourier transform are

$$\operatorname{vol}(\mathcal{A}_{x})=\frac{4}{\sqrt{3}\,h_{k}h_{\ell}},\qquad\Phi_{x}(z)=\operatorname{sinc}(z\cdot a)\operatorname{sinc}(z\cdot c).$$

At $\|x\|=\sqrt{3}/2$ in the interior, one determinant above vanishes and one pair of generators lies on an edge; the body is already a parallelogram. The two area formulas agree, and the central Fourier formula reduces continuously to the parallelogram formula.

Under the hypotheses of theorem 2.1, the Christoffel limit is, in both regimes,

$$N_{n}\lambda_{n}^{\mu}(x)\longrightarrow\frac{2\pi^{2}w(x)}{\operatorname{vol}(\mathcal{A}_{x})},\qquad N_{n}=\binom{n+2}{2}.$$

The normalized local kernel converges to $\Phi_{x}(u-v)$, with $\Phi_{x}$ given by (41) or (42) according to the position of $x$.

Along the symmetry axis $x=(r,0)$, one has $h_{1}=h_{3}=\sqrt{1-r^{2}}$ and $h_{2}=1$. Writing $t=(1-r^{2})^{-1/2}$, the hexagonal regime is $0\leq r<\sqrt{3}/2$ and the parallelogram is the axis-aligned rectangle

$$[-t,t]\times[-t/\sqrt{3},t/\sqrt{3}]$$

when $\sqrt{3}/2\leq r<1$. In this case (42) reduces to

$$\Phi_{(r,0)}(z)=\operatorname{sinc}(tz_{1})\operatorname{sinc}(tz_{2}/\sqrt{3}),\qquad\operatorname{vol}(\mathcal{A}_{(r,0)})=\begin{cases}2(t^{2}+2t)/\sqrt{3},&1\leq t\leq 2,\\ 4t^{2}/\sqrt{3},&t\geq 2.\end{cases}$$

Thus the earlier axial calculation is a special case of the full off-axis description.

Figure 1 illustrates the central and corner regimes at both axial and off-axis points.

Figure 1: The physical regular hexagon, its incircle, and local spectral bodies at representative interior points. The central disk gives hexagonal spectral bodies; outside it, the spectral body is a parallelogram. The axis-aligned rectangle is a special case of the parallelogram regime.

The example shows that the local spectral shape can change combinatorial type within the bulk, even though the domain and the total-degree filtration remain fixed. The Fourier profiles change accordingly, from the three-term zonotope formula to a product of two sinc functions. No special-function kernel for orthogonal polynomials on the hexagon is needed.

## 9 Scope and further questions

The theorem is a local limit for the entire total-degree filtration, not a construction of a second-order differential operator on an arbitrary convex body. The Baran co-ball and its equilibrium-volume formula are established geometric objects; the proof realizes that body as the full local $L^{2}$ spectrum, or local spectral body, at every interior point.

Central symmetry is used to match the extremal growth with the frequencies generated by affine Chebyshev ridges. For general convex bodies, the Baran derivative and equilibrium-volume formula are already available [5]. The unresolved step for the present method is a recovery construction attaining the entire corresponding co-ball with the correct global energy. The global ridge representation (9) need not hold without symmetry [3]; this failure alone does not disprove a general local-kernel conjecture. Boundary scaling is a separate problem and is not addressed here.
