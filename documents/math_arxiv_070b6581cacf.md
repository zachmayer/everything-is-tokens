---
url: https://arxiv.org/abs/2611.34587v1
published: 2026-11-25T15:46:50+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# A consequence of the classical Lindelöf Hypothesis for the density of zeros of general Dirichlet series

Supposing the Lindelöf hypothesis for the Riemann zeta function we prove that the density hypothesis holds for $\text{\rm Re }s>3/4$ for a large class of Dirichlet series. The first result of similar type was reached by Gábor Halász and Paul Turán in 1969.

## 1 Introduction

The very recently announced proof of the Riemann Hypothesis (RH),

$$\zeta(s)\neq 0\ \ \text{ for }\ \ \sigma\neq 1/2\qquad(s=\sigma+it)$$

(verified by Lean according to the announcement) has clearly many highly important consequences. Thus, the Lindelöf hypothesis (LH)

$$\zeta(s)\ll_{\varepsilon}(|t|+2)^{\varepsilon}\ \ \text{ for any }\ \ \sigma\geq 1/2,\ \ \varepsilon>0,$$

and trivially the Density hypothesis (DH)

$$N(\sigma,T):=\sum_{\varrho;\beta\geq\sigma}1=O_{\varepsilon}\bigl(T^{2(1-\sigma)+\varepsilon}\bigr)\ \text{ for any }\varepsilon>0,$$

where $\varrho=\beta+i\gamma$ denotes the non-trivial zeros of the zeta function.

As Turán formulates ([Tur1984], p. 366) it came as a surprise that Ingham [Ing1937] proved that $LH$ implies $DH$. Three decades later Halász and Turán showed [HT1969] the groundbreaking result that $LH$ implies the much stronger

$$N(\sigma,T)<T^{\varepsilon}\ \text{ for any }\sigma>3/4\ \text{ and }\ \varepsilon>0.$$

In the same work they showed that for a large class of Dirichlet series $f(s)$ (different from the one we will treat in the present work) the analogue of (1.4) is true for the number $N_{f}(\sigma,T)$ if both the zeta function and the function $f(s)$ satisfy the Lindelöf hypothesis.

In a recent work [Pin2026] we showed for a large class of $\mathcal{F}$ of general Dirichlet series that the DH is true for $\sigma>9/10$ without any hypothesis (using a large value theorem of Heath-Brown [HB1979] which used his twelfth power moment estimate [HB1978] and the same idea of Halász which was crucial in proving (1.4)).

Our present goal is to show that supposing LH only for the Riemann zeta function, and therefore the truth of the announced, Lean verified RH implies the density hypothesis for $\sigma>3/4$ for a large class of Dirichlet series.

The conditions for the elements of the class $\mathcal{F}$ of Dirichlet series will be

(i) a mean value estimate on the line $\sigma=1/2$;

(ii) Ramanujan’s condition;

(iii) a very weak growth condition for $\sigma\geq 1/2$.

## 2 Statement of the result. Notation

As outlined at the end of Section 1 we define the class $\mathcal{F}$ of Dirichlet series $F(s)$ as those satisfying for $\sigma\geq 1/2$

$$F(s)=\sum_{n=1}a_{n}n^{-s}\qquad(s=\sigma+it)\ \ a_{n}\in C$$

which is regular in the halfplane $\sigma\geq 1/2$ up to a possible pole of finite order at $s=0$,

$$F(s)\ll_{\varepsilon}e^{|s|^{\varepsilon}}\ \text{ for any }\ \varepsilon>0\ \text{ and }\ \sigma\geq 1/2.$$

Further, we suppose that for $a_{n}$ and the coefficients $a^{*}(n)$ of the series $1/F(s)$ we have

$$a_{n}\ll n^{\varepsilon},\ \ \ a^{*}(n)\ll n^{\varepsilon}\ \text{ for any }\ \varepsilon>0.$$

Finally we suppose

$$\int\limits_{-T}^{T}\left|F\left(\frac{1}{2}+it\right)\right|^{2}dt\ll_{\varepsilon}T^{1+\varepsilon}\ \text{ for any }\ \varepsilon>0,\ T\geq 1.$$

In the following let $\varrho=\beta+i\gamma$ denote the zeros of $F(s)$ (we do not work further on with zeros of $\zeta(s)$). Let $\varepsilon$ be an arbitrary small positive generic constant and

$$N_{F}(\sigma,T):=\sum_{\begin{subarray}{c}\varrho;F(\varrho)=0\\ \beta\geq\sigma,|\gamma|\leq T\end{subarray}}1.$$

###### Theorem 1.

If the classical LH is true for $\zeta(s)$ and $\sigma\geq\theta$ (denoted by LH$(\theta)$) then we have for any function $F\in\mathcal{F}$

$$N_{F}(\sigma,T)=\mathcal{O}_{\varepsilon}\left(T^{2(1-\sigma)+\varepsilon}\right)\ \text{ for }\ \sigma>(1+\theta)/2,$$

i.e. the DH is true for $F(s)$ in the halfplane $\sigma>(1+\theta)/2$.

###### Corollary 1.

If LH is true for $\zeta(s)$ with $\theta=7/8$ then (2.6) is true for $F\in\mathcal{F}$. Specifically for $\theta=7/8$, the DH is true for $\sigma>15/16$ and for $\theta=1/2$ for $\sigma>3/4$.

Thus, accepting the Lean verified proof of RH, DH is unconditionally true for $\sigma>3/4$ for all elements $F\in\mathcal{F}$.

## 3 Proof of Theorem 1

We will use Montgomery’s zero detection method [Mon1971] and a simple but ingenious idea of Halász. In view of the growth condition (2.2) by Jensen’s formula we have

$$N_{F}(\theta,T+1)-N_{F}(\theta,T)\ll T^{\varepsilon}.$$

Hence, it is sufficient to prove the estimate (2.6) for any set $\mathcal{R}$ of $T^{\delta}$ separated zeros ($\delta>0$ small, but fixed arbitrary) $\varrho_{k}=\beta_{k}+i\gamma_{k}=1-\eta_{k}+i\gamma_{k}$ with the property

$$\left|\gamma_{k}-\gamma_{\ell}\right|\geq T^{\delta},\ \ \ |\gamma_{k}|\leq T,\ \ \beta_{k}\geq\sigma:=1-\eta.$$

Let $|\mathcal{R}|=K$ and with a fixed but arbitrary small $\delta>0$

$$X=T^{\delta},\ \ \mathcal{L}=\log T,\ \ \ M_{X}(s)=\sum_{n\leq X}a_{n}^{*}n^{-s}.$$

The usual Mellin transform gives

$$e^{-1/T}+\sum_{n>X}b_{n}n^{-\varrho_{k}}e^{-n/T}=\frac{1}{2\pi i}\int\limits_{(2)}F(\varrho_{k}+s)M_{X}(\varrho_{k}+s)T^{s}\Gamma(s)ds$$

where $b_{n}$ is the $n\textsuperscript{th}$ coefficient of $G(s):=F(s)M_{X}(s)$

We have for the zeros $\varrho_{k}=\beta_{k}+i\gamma_{k}$ of $F(s)$

$$I(\varrho_{k})\!:=\frac{1}{2\pi i}\!\int\limits_{(2)}\!\!G(\varrho_{k}+s)T^{s}\Gamma(s)ds\!=\!\frac{1}{2\pi i}\!\!\int\limits_{(1/2-\beta_{k})}\!\!\!\!G(\varrho_{k}+s)T^{s}\Gamma(s)ds\ +\ r(X,T,\varrho_{k})$$

where $r(X,T,\varrho_{k})$ denotes the residue of the integrand at $s=1-\varrho_{k}$ (since the integrand is regular at $s=0$). If $m$ is the order of the pole of $F(s)$ at $s=1$, then

$$r(X,T,\varrho_{k})\ll\sum_{0\leq j\leq m}\left|\bigl(M_{X}(\varrho_{k}+s)T^{s}\Gamma(s)\bigr)^{(j)}_{s=1-\varrho_{k}}\right|\ll T^{\delta}T^{1-\beta_{k}}e^{-T}=o(1).$$

Due to (3.6) and the exponential decay of the $\Gamma$-function we have

$$\widetilde{I}(\varrho_{k}):=\frac{1}{2\pi i}\int\limits^{1/2-\varrho_{k}+i\mathcal{L}^{2}}_{1/2-\varrho_{k}-i\mathcal{L}^{2}}G(\varrho_{k}+s)T^{s}\Gamma(s)ds=1+\sum_{n>X}b_{n}n^{-\varrho_{k}}e^{-n/T}+o(1).$$

Let us define $\mathcal{R}_{1}\subset\mathcal{R}$ as the class of zeros where the above integral is $>1/3$. The mean value estimate (2.4) and the separation condition (3.2) imply

$$\int\limits^{\gamma_{k}+\mathcal{L}^{2}}_{\gamma_{k}-\mathcal{L}^{2}}|G(1/2+it)|dt\gg T^{\beta_{k}-1/2+o(1)}\gg T^{1/2-\eta},$$

$$\int\limits^{\gamma_{k}-\mathcal{L}^{2}\gamma_{k}+\mathcal{L}^{2}}_{\gamma_{k}-\mathcal{L}^{2}}|G(1/2+it)|^{2}dt\gg T^{1-2\eta+o(1)},$$

hence, by $G(s)\ll F(s)T^{\delta}$ we have

$$\left|\mathcal{R}_{1}\right|T^{1-2\eta}\ll T^{1+\delta+\varepsilon}\Longrightarrow\left|\mathcal{R}_{1}\right|\ll T^{2\eta+\delta+\varepsilon}.$$

We now turn our attention to the remaining zeros $\varrho_{k}\in\mathcal{R}_{2}:=\mathcal{R}\setminus\mathcal{R}_{1}$ which satisfy

$$\biggl|\sum_{X<n<T\mathcal{L}^{2}}b_{n}n^{-\varrho_{k}}e^{-n/T}\biggr|>1/2$$

since by $b_{n}=n^{o(1)}$ we can neglect all terms with $n\geq T\mathcal{L}^{2}$. Let $|\mathcal{R}_{2}|=K_{2}$. We have by the choice $X=T^{\delta}$ in (3.3) trivially with $X_{1}=\sqrt{X}$ by $b_{n}=n^{o(1)}$ from (3.11)

$$\Bigl|\sum_{X<n<T\mathcal{L}^{2}}b_{n}n^{-\varrho_{k}}\left(e^{-n/T}-e^{n/X_{1}}\right)\Bigr|>\frac{1}{3}.$$

Further on we will use the following lemma, valid under the assumption that

$$\zeta(\sigma+it)\ll(|t|+2)^{\varepsilon}\ \ \text{ for }\ \sigma\geq\theta,$$

denoted by $LH(\theta)$. Let $\nu(n)=e^{-n/T}-e^{-n/X_{1}}$, $a>0$ fixed.

Lemma. Under $LH(\theta)$ we have for $\alpha>\theta$, $T^{a}\leq|\gamma|\leq 2T$

$$S:=\sum_{X<n<T\mathcal{L}^{2}}\frac{\nu(n)}{n^{\alpha+i\gamma}}\ll T^{\theta-\alpha+o(1)}.$$

We emphasize that the Lemma refers for a modified partial sum of $\zeta(s)$ (not $F(s)$).

###### Proof.

Similarly to (3.4)–(3.5) we have now

$$\displaystyle S \displaystyle=\frac{1}{2\pi i}\int\limits_{(2)}\zeta(\alpha+i\gamma+s)\left(T^{s}-X_{1}^{s}\right)\Gamma(s)ds=$$

$$\displaystyle=\frac{1}{2\pi i}\int\limits_{-\infty}^{\infty}\!\!\zeta(\theta+i\gamma+it)\bigl(T^{it+\theta-\alpha}-X_{1}^{it+\theta-\alpha}\bigr)\Gamma(it+\theta-\alpha)dt+O\left(e^{-T^{a/3}}\right)$$

since the integrand is regular at $s=0$ and the residum at $s=1-\alpha-i\gamma$ is $\ll T^{1-\alpha}|\Gamma(1-\alpha-i\gamma)|\ll e^{-T^{a}}$. Hence, by the exponential decay of the $\Gamma$ function we have by $LH(\theta)$ and $\alpha>\theta$

$$S\ll T^{\theta-\alpha+o(1)}.\qquad\hfill\qed$$

Now we are able to apply Halász’s idea to the sum (3.12), i.e. to write now for every $\varrho_{k}=\varrho=1-\eta_{k}+i\gamma_{k}\in\mathcal{R}_{2}$ with the notation $\nu(n)=e^{-n/T}-e^{-n/X_{1}}$

$$\biggl|\sum_{X<n<T\mathcal{L}^{2}}b_{n}\nu(n)n^{-\varrho_{k}}\biggr|=\varphi_{k}\sum_{X<n<T\mathcal{L}^{2}}b_{n}\nu(n)n^{-\varrho_{k}}$$

where $|\varphi_{k}|=1$. Halász’s idea is to square the RHS of the sums in (3.17) for every $\varrho_{k}\in\mathcal{R}_{2}$ $\left(\left|\mathcal{R}_{2}\right|=K_{2}\right)$, interchange the order of summation over $k$ and $n$ and use the Cauchy–Schwarz inequality when $n$ runs in $I:=\left(X,T\mathcal{L}^{2}\right)$ with

$$b_{n}\nu(n)n^{-\varrho_{k}}=b_{n}\left(\frac{\nu(n)}{n}\right)^{1/2}\cdot\left(\frac{\nu(n)}{n}\right)^{1/2}n^{\eta_{k}-i\gamma_{k}}:=d_{n}\cdot e_{n}^{(k)}.$$

Separating the diagonal terms (those with $k=\ell$) we deduce from $b_{n}=n^{o(1)}$ and the Lemma (following from $LH((\theta))$

$$\displaystyle|\mathcal{R}_{2}|^{2}=K_{2}^{2} \displaystyle\ll\biggl(\sum_{k=1}^{K_{2}}\varphi_{k}\sum_{n\in I}b_{n}\nu(n)n^{-\varrho_{k}}\biggr)^{2}=\biggl(\sum_{n\in I}d_{n}\sum_{k=1}^{K_{2}}\varphi_{k}e^{(k)}_{n}\biggr)^{2}$$

$$\displaystyle\ll\biggl(\sum_{n\in I}\frac{|b_{n}|^{2}\nu(n)}{n}\biggr)\biggl(\sum_{k=1}^{K_{2}}\sum_{\ell=1}^{K_{2}}\varphi_{k}\overline{\varphi_{\ell}}\sum_{n\in I}\frac{\nu(n)}{n^{1-\eta_{k}-\eta_{\ell}-i(\gamma_{\ell}-\gamma_{k})}}\biggr)$$

$$\displaystyle\ll T^{o(1)}\left\{K_{2}(K_{2}-1)T^{\theta+1-2\sigma+o(1)}+K_{2}\mathcal{L}^{c}T^{2\eta}\right\}.$$

Since by $\sigma>(1+\theta)/2$ the first term in the last sum is (much) smaller than the LHS of (3.19) we have

$$\left|\mathcal{R}_{2}\right|=K_{2}\ll T^{2\eta+o(1)}.\qquad\hfill$$

## 4 An application of Theorem 1

If the coefficients $a_{n}$ of $F(s)$ represent a completely multiplicative arithmetic function, i.e. $a_{mn}=a_{m}a_{n}$, then $a_{1}=1$ and $a^{*}(n)=\mu(n)a_{n}$. Thus it is sufficient to suppose the Ramanujan condition for $F(s)$. In such a way if we consider a Beurling number system with the following three properties

(i) the generating elements are positive integers;

(ii) the counting function of the integers satisfies

$$N(x)=\kappa x+O(x^{\varepsilon})\ \text{ for any }\ \varepsilon>0;$$

(iii) the Ramanujan condition holds for the coefficients of the Beurling zeta function $\mathcal{B}(s)$ of the system

then we have

###### Corollary 2.

If LH is true for $\zeta(s)$ for $\sigma\geq\theta$ then if (i)–(iii) hold then DH is true for $\mathcal{B}(s)$ for $\sigma>(1+\theta)/2$. In particular, if LH is true for $\theta=1/2$ then DH is true for $\mathcal{B}(s)$ for $\sigma>3/4$.

###### Proof.

The mean value condition is satisfied in this case by Theorem 1.1 of Broucke and Hilberdink [BH2024]. ∎

This improves a joint result of S. G. Révész and the author [PR2025].

A further application is for all elements of the Selberg class with degree at most $2$. In this case the mean value estimate is always true as it follows from the approximate functional equation for $F(s)$ and from Montgomery–Vaughan’s mean value theorem for Dirichlet polynomials. The Ramanujan condition is satisfied for $F(s)$ and one can get around of it for $1/F(s)$ by the simple Lemma 1 of [KP2003]. So we have

###### Corollary 3.

If LH is true for $\varrho(s)$ for $\sigma\geq\theta$ then the DH is true for elements $F(s)$ of the Selberg class of degree at most $2$. In particular if LH is true for $\zeta(s)$ for $\theta=1/2$ then DH is true for the mentioned functions $F(s)$ for $\sigma>3/4$.

The above Corollary improves the recent result of the author [Pin202?] valid unconditionally for $\text{\rm Re }s\geq 0.9$.
