---
url: https://arxiv.org/abs/2611.27802v1
published: 2026-11-20T16:31:25+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# Brownian Twins of Fractional Diffusion Models

We study generative diffusion models in which the Brownian motion driving the noising dynamics is replaced by fractional Brownian motion or by a Markovian approximation of it. In the standard linear-Gaussian setting, we show that the memory of the noise acts only through the noise schedule. To every such model we associate a Brownian twin, a classical diffusion model with the same drift and an explicit variance schedule, and prove that everything the reverse-time process knows about the data is contained in one linear statistic which follows the reverse-time equation of the twin. Consequently, the denoising score matching losses of the two models coincide for every network, and access to the full path or to the augmented state does not reduce the loss. Moreover, we characterize when the reduction degenerates and describe where the reduction ends.

60G22, 60G15, 60J60, 68T07

## 1 Introduction

Diffusion models generate data by reversing a noising process [8, 21]. In the standard construction, the noise is a Brownian motion, so that the noising process is Markovian and the reverse-time process needs only its current state and the score of the current marginal density. Several recent works replace the Brownian motion by a noise with memory, namely by a fractional Brownian motion (fBM) or by a Markovian approximation of it through finitely many Ornstein–Uhlenbeck processes [3, 15, 16].

In this paper, we investigate the effect of memory in the driving noise on these models. In the standard linear-Gaussian setting, the answer is that it changes only the noise schedule. More precisely, we consider forward processes $X$ and associate with each of them a classical diffusion model $X^{\mathrm{B}}$, which we call its *Brownian twin*, where

$$X_{t}=c(t)\bigl(X_{0}+G_{t}\bigr)\qquad\text{and}\qquad X^{\mathrm{B}}_{t}\defined c(t)\bigl(X_{0}+W_{v(t)}\bigr),\qquad t\in[0,T].$$

Here $X_{0}$ are the data, $c$ is a deterministic scale, $G$ is a Gaussian noise process independent of $X_{0}$, $W$ is a Brownian motion independent of $X_{0}$, and the variance schedule $v$ is computed from the covariance of $G$ alone. This covers forward processes driven by fBM and the generative fractional diffusion models (GFDM) of [15].

The reduction rests on an elementary observation. Whatever the reverse-time process has observed at time $t$, the noisy path on $[t,T]$ or an augmented state, the data enter these observations linearly and the noise is Gaussian. We first show that such observations can be split into the best linear unbiased estimate $m_{t}$ of $X_{0}$ and a remainder which is independent of the data and of $m_{t}$, so that $m_{t}$ is a sufficient statistic and equals $X_{0}$ plus Gaussian noise of some variance $v(t)$. Using the fact that the reverse-time process gains information as it moves towards time zero, we then show that the errors of these estimates are nested like the values of a Brownian motion. From this, we are able to argue that *the statistic $m_{t}$ follows the reverse-time equation of the Brownian twin*, and that it does so in the filtration of everything the reverse-time process has observed. As a consequence, *the denoising score matching losses of the fractional model and of its twin coincide for every network*, and no network with access to the full path or to the augmented state achieves a smaller loss.

We then make the reduction explicit. For forward processes driven by fBM, the statistic is a linear filter of the noisy path, the schedule is given by the Molchan–Golosov kernel of the time-reversed noise, and we obtain the time reversal of the fractional path itself: The reversed noise is again an fBM plus a drift, and this drift is the classical score evaluated at the filter. For GFDM, the statistic is the network input already used in [15]; here the reduction requires a nondegeneracy condition which can fail, and we characterize when it does.

Let us highlight what these results do and do not imply in practice. A fractional model and its Brownian twin share the schedule, the regression problem solved in training, and the approximation made when the reverse-time dynamics are started from a Gaussian law at the final time. They can still differ after discretization, since the two models integrate different equations, and in the optimization if the network is given a different input. The Brownian model with the effective schedule is therefore the natural control experiment for any reported effect of memory.

#### Related Literature.

Parts of the reduction are known for Markovian approximations. For augmented linear diffusions in which the state given the data is Gaussian, [2, Proposition 3.1] show that the posterior mean of the data depends on the augmented state only through the best linear unbiased estimator, so that the training objective is that of a conventional diffusion model; an equivalence of the dynamics is not stated there. For GFDM, the fixed-time part of our statements is implicit in [15, Proposition 4.3 and (17)]: The score network takes the statistic as its input, and the scores of the auxiliary components are explicit functions of the learned one. The bridge models of [16] have the same structure. In contrast to these works, our argument also covers genuine fBM, for which the reverse-time process observes a path instead of a finite-dimensional state.

Most closely related to our paper is [6], who considers diffusion models driven by an exponential-sum approximation of a Volterra process, without drift and with isotropic noise. There it is shown that the normalized residual has the path law of the data plus a time-changed Brownian motion, with a variance-preserving counterpart, and that pretrained denoisers can be reused at the effective noise level; see [6, Propositions 4, 6, and 7]. In comparison, our argument applies to arbitrary linear-Gaussian observations and arbitrary data distributions, and it yields the reverse-time equation in the filtration of everything observed, which is stronger than an equality in law. Moreover, for GFDM we include the drift, determine the effective schedule, and a criterion for degeneracy.

Filtering and estimation for signals observed in fBM noise go back to [11].

The remainder of this paper is organized as follows. In Section 2 we fix the setting and recall Brownian diffusion models with a given schedule. Section 3 contains the reduction in its abstract form. In Sections 4 and 5 we apply it to forward processes driven by fBM and to GFDM, respectively. Finally, Section 6 describes the limits of the reduction, and Appendix A and B collect auxiliary results.

#### Notation.

Throughout, we fix a complete probability space $(\Om,\Sig,\Prob)$, a time horizon $T>0$, and a dimension $d\in\N$, and all $\sigma$-fields and filtrations are augmented by the $\Prob$-null sets. We denote by $\Abs{\argDot}$ the Euclidean norm on $\R^{d}$, by $\IdMat_{d}$ the identity matrix, and by $x^{(j)}$ the $j$th coordinate of $x\in\R^{d}$; scalars act on vectors coordinatewise.

## 2 Setting

In this section, we fix the data distribution and its Gaussian smoothings and recall Brownian diffusion models with a prescribed schedule, which serve as the reference class of the reduction. We then introduce the common form of the fractional models studied in Sections 4 and 5.

#### Gaussian Smoothing and Scores.

The *data distribution* $\pi$ is a Borel probability measure on $\R^{d}$, and the data are a random vector $X_{0}\sim\pi$. We assume neither a density nor finite moments, so that empirical distributions are included. For $v>0$ we denote by $\varphi_{v}$ the density of $\NormalDist(0,v\IdMat_{d})$ and by $\xi$ a standard normal vector in $\R^{d}$ independent of $X_{0}$. The random vector $X_{0}+\sqrt{v}\,\xi$ then has the density

$$p_{v}(y)\defined\int_{\R^{d}}\varphi_{v}(y-x)\,\pi(\de x),\qquad y\in\R^{d},$$

and we refer to $s_{v}\defined\nabla\log p_{v}$ as the *score at noise level $v$*. The conditional law of $X_{0}$ given $X_{0}+\sqrt{v}\,\xi=y$ is the *posterior*

$$\pi_{v,y}(\de x)\defined\frac{\varphi_{v}(y-x)}{p_{v}(y)}\,\pi(\de x).$$

The following classical identity expresses the score through the posterior; see [20, 5].

###### Lemma 2.1 (Tweedie’s Formula).

The function $(v,y)\mapsto p_{v}(y)$ is smooth and strictly positive on $(0,\infty)\times\R^{d}$. Moreover, for all $v>0$ and $y\in\R^{d}$, it holds that $\int\Abs{y-x}\,\pi_{v,y}(\de x)<\infty$ and

$$s_{v}(y)=-\frac{1}{v}\int_{\R^{d}}(y-x)\,\pi_{v,y}(\de x).$$

#### Brownian Diffusion Models.

The reference class consists of the classical diffusion models driven by Brownian motion [8, 21]. We index these models by their schedule.

###### Definition 2.2.

A *schedule* is a pair $(c,v)$ of continuous functions $c\colon[0,T]\to(0,\infty)$ and $v\colon[0,T]\to[0,\infty)$ such that $c(0)=1$, $v(0)=0$, and $v$ is nondecreasing. The *Brownian diffusion model with schedule $(c,v)$* is the process

$$X^{\mathrm{B}}_{t}\defined c(t)\bigl(X_{0}+W_{v(t)}\bigr),\qquad t\in[0,T],$$

where $W$ is a standard Brownian motion in $\R^{d}$ independent of $X_{0}$.

Here $c$ scales the signal, and $v$ is the variance of the noise measured in units of the data. If $c(t)=\exp(\int_{0}^{t}\mu(r)\de r)$ for some $\mu\in C([0,T])$ and $v$ is absolutely continuous, then $X^{\mathrm{B}}$ is a weak solution of

$$\de X^{\mathrm{B}}_{t}=\mu(t)X^{\mathrm{B}}_{t}\de t+c(t)\sqrt{v^{\prime}(t)}\de\widetilde{W}_{t},\qquad t\in[0,T],$$

for a Brownian motion $\widetilde{W}$. The variance-exploding and the variance-preserving model of [21] correspond to $c\equiv 1$ and to $v=c^{-2}-1$, respectively. Given $X_{0}$, the state $X^{\mathrm{B}}_{t}$ has the law $\NormalDist(c(t)X_{0},c(t)^{2}v(t)\IdMat_{d})$. For $v(t)>0$ it therefore has a density $p^{\mathrm{B}}_{t}$, and its score is given by

$$\nabla\log p^{\mathrm{B}}_{t}(x)=\frac{1}{c(t)}\,s_{v(t)}\bigl(x/c(t)\bigr),\qquad x\in\R^{d}.$$

The score is learned by regression on the conditional score of $X^{\mathrm{B}}_{t}$ given $X_{0}$, which is explicit. More precisely, let $v>0$ on $(0,T]$, let $\lambda\colon(0,T]\to[0,\infty)$ be a measurable weight, and let $\tau$ be a random time with values in $(0,T]$ which is independent of all other random variables. The *denoising score matching loss* of a measurable function $f\colon(0,T]\times\R^{d}\to\R^{d}$, which plays the role of the network, is

$$\mathbb{L}^{\mathrm{B}}(f)\defined\E\biggl[\lambda(\tau)\,\Bigl\lvert f(\tau,X^{\mathrm{B}}_{\tau})+\frac{X^{\mathrm{B}}_{\tau}-c(\tau)X_{0}}{c(\tau)^{2}v(\tau)}\Bigr\rvert^{2}\biggr]\in[0,\infty].$$

By the classical argument of [22], this loss is minimized by $f(t,\argDot)=\nabla\log p^{\mathrm{B}}_{t}$. The minimal value may be infinite, which is why implementations bound $\tau$ away from zero or choose $\lambda$ accordingly; all identities below hold in $[0,\infty]$. Noise prediction and data prediction are reparametrizations of the score, and all statements below about scores apply to them as well.

Generation runs in reverse time $s=T-t$, and we mark time-reversed objects with a bar. In units of the data, the state of the Brownian model is $X^{\mathrm{B}}_{t}/c(t)=X_{0}+W_{v(t)}$. If $v$ is absolutely continuous with $v^{\prime}>0$ almost everywhere, then its time reversal $\bar{M}^{\mathrm{B}}_{s}\defined X_{0}+W_{v(T-s)}$ solves the classical reverse-time equation [1, 7]

$$\de\bar{M}^{\mathrm{B}}_{s}=v^{\prime}(T-s)\,s_{v(T-s)}\bigl(\bar{M}^{\mathrm{B}}_{s}\bigr)\de s+\sqrt{v^{\prime}(T-s)}\de\bar{\beta}_{s},\qquad\bar{M}^{\mathrm{B}}_{0}\sim p_{v(T)},$$

for a Brownian motion $\bar{\beta}$ in the filtration generated by $\bar{M}^{\mathrm{B}}$. In the present generality, this is a special case of Theorem 3.4 below. A generative model simulates (4), or its rescaled version for $X^{\mathrm{B}}$, with a learned score in place of $s_{v}$.

#### Diffusion Models Driven by Gaussian Noise.

The fractional models of Sections 4 and 5 share a drift coefficient $\mu\in C([0,T])$ and a diffusion coefficient $g\in C^{1}([0,T])$ with $g>0$, and they differ in the noise. We set

$$c(t)\defined\exp\Bigl(\int_{0}^{t}\mu(r)\de r\Bigr)\qquad\text{and}\qquad h\defined g/c\in C^{1}([0,T]).$$

The forward equation and its solution then read

$$\de X_{t}=\mu(t)X_{t}\de t+g(t)\de N_{t}\quad\text{and}\quad X_{t}=c(t)\Bigl(X_{0}+\int_{0}^{t}h(r)\de N_{r}\Bigr),\quad t\in[0,T],$$

where the noise $N$ is a centered Gaussian process independent of $X_{0}$, namely a fractional Brownian motion in Section 4 and a Markovian approximation of it in Section 5. The variance-exploding and variance-preserving choices of [15] are of this form. When the exact reverse-time process has reached time $t$, it has generated everything the model observes on $[t,T]$. Since the data enter (5) linearly and the noise is Gaussian, these observations are of the form studied in the next section.

## 3 Reduction to a Brownian Model

In this section, we establish the reduction in an abstract form which covers both fractional models at once. We first show that a family of linear-Gaussian observations carries the same information about the data as a single noisy copy of the data. We then let the family grow, as it does for the reverse-time process on its way from time $T$ to time $0$, and show that these noisy copies evolve like a Brownian diffusion model run backwards. Finally, we draw the consequences for training.

### 3.1 Linear-Gaussian Observations

Both fractional models observe the data through linear Gaussian channels. We formulate this structure once.

###### Definition 3.1.

Let $I$ be an index set, and for every $i\in I$ let $a_{i}\in\R$ and let $G_{i}$ be a random vector in $\R^{d}$ such that

- (i) the family $(G_{i})_{i\in I}$ is independent of $X_{0}$, and

- (ii) the coordinate families $(G^{(1)}_{i})_{i\in I},\dots,(G^{(d)}_{i})_{i\in I}$ are independent centered Gaussian families with the same covariance function.

The random vectors $O_{i}\defined a_{i}X_{0}+G_{i}$, $i\in I$, are called *linear-Gaussian observations* of $X_{0}$. For $J\subseteq I$ we set $\mathcal{F}_{J}\defined\sigma(O_{i}:i\in J)$, and we say that $J$ *sees the data* if $a_{i}\neq 0$ for some $i\in J$.

One may think of an index $i$ as a time $u\in[t,T]$, of $O_{i}$ as the observed state, of $a_{i}$ as the deterministic factor in front of $X_{0}$, and of $G_{i}$ as the noise. For a finitely supported family $c=(c_{i})_{i\in J}$ of real numbers we write $c\cdot O\defined\sum_{i}c_{i}O_{i}$ and $c\cdot G\defined\sum_{i}c_{i}G_{i}$. The linear statistic $c\cdot O$ is called *unbiased* if $\sum_{i}c_{i}a_{i}=1$. In this case, $c\cdot O=X_{0}+c\cdot G$ is the data plus centered Gaussian noise, and we denote by

$$v_{J}\defined\inf\Bigl\{\tfrac{1}{d}\,\E\bigl[\Abs{c\cdot G}^{2}\bigr]:c\text{ finitely supported on }J\text{ with }\textstyle\sum_{i}c_{i}a_{i}=1\Bigr\}$$

the smallest mean squared error per coordinate of an unbiased linear statistic.

The following result shows that all observations in $J$ together are worth exactly one noisy copy $m_{J}$ of the data with noise variance $v_{J}$. In view of part (i), we call $m_{J}$ the *best linear unbiased estimator* of $X_{0}$ from the observations in $J$. Everything else in the observations is noise which is independent of the data and of $m_{J}$. This splitting is the key ingredient for all that follows.

###### Proposition 3.2 (Sufficiency).

Let $J\subseteq I$ see the data. Then there exists an $\mathcal{F}_{J}$-measurable random vector $m_{J}$ with the following properties.

- (i) If $(c_{n})_{n\in\N}$ are unbiased with $\frac{1}{d}\E[\Abs{c_{n}\cdot G}^{2}]\to v_{J}$, then $\E[\Abs{c_{n}\cdot O-m_{J}}^{2}]\to 0$.

- (ii) It holds that $m_{J}=X_{0}+e_{J}$, where $e_{J}\sim\NormalDist(0,v_{J}\IdMat_{d})$ is independent of $X_{0}$.

- (iii) There is a $\sigma$-field $\mathcal{S}_{J}\subseteq\mathcal{F}_{J}$, generated by Gaussian random variables, such that $\mathcal{F}_{J}=\sigma(m_{J})\vee\mathcal{S}_{J}$ and such that $X_{0}$, $e_{J}$, and $\mathcal{S}_{J}$ are independent.

- (iv) If $v_{J}>0$, then for every measurable $F\colon\R^{d}\times\R^{d}\to[0,\infty]$ it holds that

  $$\E\bigl[F(X_{0},m_{J})\given\mathcal{F}_{J}\bigr]=\int_{\R^{d}}F(x,m_{J})\,\pi_{v_{J},m_{J}}(\de x).$$

  In particular, the conditional law of $X_{0}$ given $\mathcal{F}_{J}$ is the posterior $\pi_{v_{J},m_{J}}$, and $\E[e_{J}\given\mathcal{F}_{J}]=-v_{J}\,s_{v_{J}}(m_{J})$. If $v_{J}=0$, then $X_{0}=m_{J}$ almost surely.

###### Proof 3.3.

By Definition 3.1 (ii), the closed linear spans $\mathcal{H}^{(j)}$ of $\{G^{(j)}_{i}:i\in I\}$ in $\Lp^{2}(\Prob)$, $j=1,\dots,d$, are mutually orthogonal, and there are isometries $\iota_{j}\colon\mathcal{H}^{(1)}\to\mathcal{H}^{(j)}$ with $\iota_{j}G^{(1)}_{i}=G^{(j)}_{i}$. For $\zeta\in\mathcal{H}^{(1)}$ we write $\vec{\zeta}\defined(\iota_{1}\zeta,\dots,\iota_{d}\zeta)$, which is a random vector with independent $\NormalDist(0,\E[\zeta^{2}])$ coordinates.

*Step 1.* We construct $m_{J}$. Fix $i_{0}\in J$ with $a_{i_{0}}\neq 0$ and consider the *signal-free combinations*

$$S_{i}\defined O_{i}-\frac{a_{i}}{a_{i_{0}}}\,O_{i_{0}}=G_{i}-\frac{a_{i}}{a_{i_{0}}}\,G_{i_{0}},\qquad i\in J,$$

which are $\mathcal{F}_{J}$-measurable and do not contain $X_{0}$. Let $\mathcal{H}_{J}\subseteq\mathcal{H}^{(1)}$ be the closed linear span of $\{S^{(1)}_{i}:i\in J\}$, let $P$ be the orthogonal projection onto $\mathcal{H}_{J}$, and set

$$\zeta\defined\frac{G^{(1)}_{i_{0}}}{a_{i_{0}}},\qquad e\defined\zeta-P\zeta,\qquad e_{J}\defined\vec{e},\qquad m_{J}\defined\frac{O_{i_{0}}}{a_{i_{0}}}-\overrightarrow{P\zeta}.$$

Since the maps $\iota_{j}$ are linear and satisfy $\iota_{j}G^{(1)}_{i_{0}}=G^{(j)}_{i_{0}}$, we have $\vec{\zeta}=G_{i_{0}}/a_{i_{0}}$ and $\vec{\zeta}-\overrightarrow{P\zeta}=\vec{e}$, and therefore

$$m_{J}=X_{0}+\vec{\zeta}-\overrightarrow{P\zeta}=X_{0}+e_{J}.$$

Each coordinate of $\overrightarrow{P\zeta}$ is an $\Lp^{2}$-limit of linear combinations of the variables $S^{(j)}_{i}$, $i\in J$, so $m_{J}$ is $\mathcal{F}_{J}$-measurable. The coordinates of $e_{J}$ are independent and $\NormalDist(0,\E[e^{2}])$, and $e_{J}$ is a function of $(G_{i})_{i\in I}$ and hence independent of $X_{0}$ by Definition 3.1 (i).

*Step 2.* We show that $\E[e^{2}]=v_{J}$ and prove (i); together with Step 1, this also proves (ii). Let $c$ be unbiased. Then $c\cdot G^{(1)}=\zeta+h$ with $h\defined\sum_{i}c_{i}S^{(1)}_{i}\in\mathcal{H}_{J}$, and since $e$ is orthogonal to $\mathcal{H}_{J}$, we obtain

$$\tfrac{1}{d}\,\E\bigl[\Abs{c\cdot G}^{2}\bigr]=\E\bigl[(c\cdot G^{(1)})^{2}\bigr]=\E[e^{2}]+\E\bigl[(P\zeta+h)^{2}\bigr]\geq\E[e^{2}].$$

Conversely, every finite combination $h=\sum_{i}d_{i}S^{(1)}_{i}$ arises in this way from an unbiased $c$, since $S_{i_{0}}=0$ leaves the coefficient $c_{i_{0}}$ free. Choosing $h$ close to $-P\zeta$ in $\Lp^{2}$ therefore shows that $\E[e^{2}]=v_{J}$. Now let $\frac{1}{d}\E[\Abs{c_{n}\cdot G}^{2}]\to v_{J}$, and let $h_{n}\in\mathcal{H}_{J}$ be associated with $c_{n}$ as above. Then $\E[(P\zeta+h_{n})^{2}]\to 0$ by (6). Since $c_{n}\cdot O=X_{0}+c_{n}\cdot G$ and, by linearity of the $\iota_{j}$, $c_{n}\cdot G=\overrightarrow{\zeta+h_{n}}$, we obtain $c_{n}\cdot O-m_{J}=\overrightarrow{P\zeta+h_{n}}$, which tends to zero in $\Lp^{2}$ because the $\iota_{j}$ are isometries. In particular, $m_{J}$ does not depend on the choice of $i_{0}$.

*Step 3.* We prove (iii) with $\mathcal{S}_{J}\defined\sigma(S^{(j)}_{i}:i\in J,\ j=1,\dots,d)$, which is contained in $\mathcal{F}_{J}$. Since $O_{i_{0}}/a_{i_{0}}=m_{J}+\overrightarrow{P\zeta}$ and $O_{i}=(a_{i}/a_{i_{0}})O_{i_{0}}+S_{i}$, every observation in $J$ is measurable with respect to $\sigma(m_{J})\vee\mathcal{S}_{J}$, and hence $\mathcal{F}_{J}=\sigma(m_{J})\vee\mathcal{S}_{J}$. The $\sigma$-field $\mathcal{S}_{J}$ is generated by the subspace $\iota_{1}\mathcal{H}_{J}\oplus\dots\oplus\iota_{d}\mathcal{H}_{J}$. The coordinate $\iota_{j}e$ of $e_{J}$ is orthogonal to $\iota_{j}\mathcal{H}_{J}$, because $\iota_{j}$ is an isometry, and to $\iota_{k}\mathcal{H}_{J}$ for $k\neq j$, because different coordinates are independent. Lemma A.1 (ii) thus shows that $e_{J}$ and $\mathcal{S}_{J}$ are independent. Both are functions of $(G_{i})_{i\in I}$ and hence independent of $X_{0}$, so $X_{0}$, $e_{J}$, and $\mathcal{S}_{J}$ are independent.

*Step 4.* We prove (iv). By (iii), the pair $(X_{0},m_{J})$ is independent of $\mathcal{S}_{J}$, and the sets $D_{1}\cap D_{2}$ with $D_{1}\in\sigma(m_{J})$ and $D_{2}\in\mathcal{S}_{J}$ form a generator of $\mathcal{F}_{J}$ which is stable under intersections. It follows that $\E[F(X_{0},m_{J})\given\mathcal{F}_{J}]=\E[F(X_{0},m_{J})\given m_{J}]$, first for bounded $F$ and then, by monotone convergence, for all measurable $F\geq 0$. If $v_{J}>0$, then $(X_{0},m_{J})$ has the law $\varphi_{v_{J}}(m-x)\,\pi(\de x)\de m$, so the conditional law of $X_{0}$ given $m_{J}$ is $\pi_{v_{J},m_{J}}$. Applying this to the positive and negative parts of the coordinates of $m_{J}-X_{0}$ and using Lemma 2.1, we obtain

$$\E\bigl[e_{J}\given\mathcal{F}_{J}\bigr]=\int_{\R^{d}}(m_{J}-x)\,\pi_{v_{J},m_{J}}(\de x)=-v_{J}\,s_{v_{J}}(m_{J}).$$

If $v_{J}=0$, then $e_{J}=0$ almost surely, and the proof is complete.

### 3.2 Nested Observations and the Brownian Twin

We now let the set of observations grow. Let $(I_{t})_{t\in(0,T]}$ be subsets of $I$ such that $I_{t^{\prime}}\supseteq I_{t}$ for $t^{\prime}\leq t$ and such that $I_{T}$ sees the data, and write

$$\mathcal{F}_{t}\defined\mathcal{F}_{I_{t}},\qquad m_{t}\defined m_{I_{t}},\qquad e_{t}\defined e_{I_{t}},\qquad v(t)\defined v_{I_{t}},\qquad t\in(0,T].$$

In reverse time, we set

$$\bar{M}_{s}\defined m_{T-s},\quad\bar{\mathcal{F}}_{s}\defined\mathcal{F}_{T-s}\quad\text{for }s\in[0,T),\qquad\bar{M}_{T}\defined X_{0},\quad\bar{\mathcal{F}}_{T}\defined\bigvee_{s<T}\bar{\mathcal{F}}_{s},$$

so that $\bar{\mathcal{F}}$ is a filtration. Under the hypothesis of part (ii) below, $v(t)\to 0$ as $t\downarrow 0$, and the value $\bar{M}_{T}=X_{0}$ is the limit of $\bar{M}_{s}$ as $s\uparrow T$; equivalently, $X_{0}=m_{I_{0}}$ almost surely for $I_{0}\defined\bigcup_{t>0}I_{t}$ by Proposition 3.2, since $v_{I_{0}}\leq v(t)$ for every $t>0$. As the reverse-time process observes more, its estimate of the data improves, and the next theorem, which is the main result of this section, shows that the errors of the estimates are nested like the values of a Brownian motion. A notable feature is that the reverse-time equation in part (ii) holds in the filtration of everything observed and not only in the filtration generated by the estimates: Knowing the whole observed path does not change the drift, which is the classical score of the data distribution evaluated at the estimate.

###### Theorem 3.4 (Brownian Twin).

In the situation described above, the following hold.

- (i) It holds that $\Cov[e_{t},e_{t^{\prime}}]=v(t\wedge t^{\prime})\IdMat_{d}$ for all $t,t^{\prime}\in(0,T]$, and $v$ is nondecreasing. Consequently, if $W$ is a standard Brownian motion in $\R^{d}$ independent of $X_{0}$, then $(X_{0},(m_{t})_{t\in(0,T]})$ and $(X_{0},(X_{0}+W_{v(t)})_{t\in(0,T]})$ have the same finite-dimensional distributions.

- (ii) Suppose that $v$ extends to an absolutely continuous function on $[0,T]$ with $v(0)=0$ and that $v>0$ on $(0,T]$. Then $m$ can be chosen to be continuous with $m_{t}\to X_{0}$ as $t\downarrow 0$. Moreover, the process $\bar{M}$ is $\bar{\mathcal{F}}$-adapted, it holds that $\E\int_{0}^{T}v^{\prime}(T-r)\Abs{s_{v(T-r)}(\bar{M}_{r})}\de r<\infty$, and

  $$\bar{N}_{s}\defined\bar{M}_{s}-\bar{M}_{0}-\int_{0}^{s}v^{\prime}(T-r)\,s_{v(T-r)}\bigl(\bar{M}_{r}\bigr)\de r,\qquad s\in[0,T],$$

  is a continuous $\bar{\mathcal{F}}$-martingale with $\langle\bar{N}^{(i)},\bar{N}^{(j)}\rangle_{s}=\delta_{ij}(v(T)-v(T-s))$. If, in addition, $v^{\prime}>0$ almost everywhere, then

  $$\bar{\beta}_{s}\defined\int_{0}^{s}v^{\prime}(T-r)^{-1/2}\de\bar{N}_{r},\qquad s\in[0,T],$$

  is an $\bar{\mathcal{F}}$-Brownian motion, and $\bar{M}$ solves the reverse-time equation (4) of the Brownian model with schedule $(1,v)$ in the filtration $\bar{\mathcal{F}}$.

###### Proof 3.5.

We use the same $i_{0}\in I_{T}$ with $a_{i_{0}}\neq 0$ in the construction of Proposition 3.2 for every $t$. We write $\mathcal{H}_{t}\defined\mathcal{H}_{I_{t}}$, $P_{t}$ for the projection onto $\mathcal{H}_{t}$, and $e^{(1)}_{t}=\zeta-P_{t}\zeta$ for the first coordinate of $e_{t}$, and we note that $\mathcal{H}_{t^{\prime}}\supseteq\mathcal{H}_{t}$ for $t^{\prime}\leq t$.

*Step 1.* We prove (i). For $t^{\prime}\leq t$, the difference $e^{(1)}_{t}-e^{(1)}_{t^{\prime}}=P_{t^{\prime}}\zeta-P_{t}\zeta$ lies in $\mathcal{H}_{t^{\prime}}$ and is therefore orthogonal to $e^{(1)}_{t^{\prime}}$. Hence $\E[e^{(1)}_{t}e^{(1)}_{t^{\prime}}]=\E[(e^{(1)}_{t^{\prime}})^{2}]=v(t^{\prime})$, which gives the covariance since the coordinates are independent copies, and $v(t^{\prime})^{2}\leq v(t)v(t^{\prime})$ by the Cauchy–Schwarz inequality. The processes $(e_{t})_{t\in(0,T]}$ and $(W_{v(t)})_{t\in(0,T]}$ are thus centered Gaussian with the same covariance and independent of $X_{0}$, which implies the claim on the finite-dimensional distributions.

*Step 2.* We construct the continuous modification of $m$. Let $\mathbb{D}\subseteq(0,T]$ be countable and dense. Since $t\mapsto W_{v(t)}$ is continuous on $[0,T]$ and vanishes at zero, its restriction to $\mathbb{D}$ is almost surely uniformly continuous and tends to zero at zero. This is an event determined by countably many coordinates, so by (i) the same holds for $(e_{t})_{t\in\mathbb{D}}$. The continuous extension $\tilde{e}$ of $(e_{t})_{t\in\mathbb{D}}$ to $[0,T]$ satisfies $\tilde{e}_{t}=e_{t}$ almost surely for every $t\in(0,T]$, because $\E\Abs{e_{r}-e_{t}}^{2}=d\Abs{v(r)-v(t)}\to 0$ as $r\to t$. Hence $X_{0}+\tilde{e}$ is a continuous modification of $m$, and it is adapted to $(\mathcal{F}_{t})_{t\in(0,T]}$ since these $\sigma$-fields are complete. We write $e$ and $m$ for the modifications and set $\bar{e}_{s}\defined e_{T-s}$, so that $\bar{M}=X_{0}+\bar{e}$ is continuous on $[0,T]$ and $\bar{\mathcal{F}}$-adapted on $[0,T)$. At $s=T$, the value $\bar{M}_{T}=X_{0}=\lim_{s\uparrow T}\bar{M}_{s}$ is $\bar{\mathcal{F}}_{T}$-measurable since $\bar{\mathcal{F}}_{T}$ contains all $\bar{\mathcal{F}}_{s}$, $s<T$, and is complete.

*Step 3.* We show that $\bar{e}$ is a Gaussian bridge in the filtration $\FiltAlt_{s}\defined\bar{\mathcal{F}}_{s}\vee\sigma(X_{0})$. Let $\rho(s)\defined v(T-s)$, let $0\leq s\leq s^{\prime}<T$, and put $t\defined T-s$ and $t^{\prime}\defined T-s^{\prime}$. By Proposition 3.2 (iii), we have $\FiltAlt_{s}=\sigma(X_{0})\vee\sigma(e_{t})\vee\mathcal{S}_{I_{t}}$. As in Step 3 of the proof of Proposition 3.2, the $\sigma$-field $\sigma(e_{t})\vee\mathcal{S}_{I_{t}}$ is generated by the closed subspace $\mathcal{K}_{t}$ of $\Lp^{2}(\Prob)$ spanned by the coordinates $\iota_{1}e^{(1)}_{t},\dots,\iota_{d}e^{(1)}_{t}$ of $e_{t}$ and by the spaces $\iota_{1}\mathcal{H}_{t},\dots,\iota_{d}\mathcal{H}_{t}$. Since $e^{(1)}_{t}$ is orthogonal to $\mathcal{H}_{t}$ and different coordinates are independent, $\mathcal{K}_{t}$ is the orthogonal sum of the spaces $\iota_{k}\mathcal{H}_{t}$ and of the one-dimensional spaces spanned by $\iota_{k}e^{(1)}_{t}$, $k=1,\dots,d$. We fix a coordinate $j$ and compute the orthogonal projection of $\iota_{j}e^{(1)}_{t^{\prime}}$, the $j$th coordinate of $e_{t^{\prime}}$, onto each of these spaces. The variable $\iota_{j}e^{(1)}_{t^{\prime}}$ is orthogonal to $\iota_{j}\mathcal{H}_{t}$, because $e^{(1)}_{t^{\prime}}$ is orthogonal to $\mathcal{H}_{t^{\prime}}\supseteq\mathcal{H}_{t}$, and it is orthogonal to all spaces with index $k\neq j$, because different coordinates are independent. By (i), the projection of $\iota_{j}e^{(1)}_{t^{\prime}}$ onto the span of $\iota_{j}e^{(1)}_{t}$ is

$$\frac{\E\bigl[e^{(1)}_{t^{\prime}}e^{(1)}_{t}\bigr]}{\E\bigl[(e^{(1)}_{t})^{2}\bigr]}\,\iota_{j}e^{(1)}_{t}=\frac{v(t^{\prime})}{v(t)}\,\iota_{j}e^{(1)}_{t}.$$

Hence the projection of $\iota_{j}e^{(1)}_{t^{\prime}}$ onto $\mathcal{K}_{t}$ is $(v(t^{\prime})/v(t))\,\iota_{j}e^{(1)}_{t}$. Since $X_{0}$ is independent of all Gaussian variables involved, Lemma A.1 (iii) yields

$$\E\bigl[\bar{e}_{s^{\prime}}\given\FiltAlt_{s}\bigr]=\frac{v(t^{\prime})}{v(t)}\,e_{t}=\frac{\rho(s^{\prime})}{\rho(s)}\,\bar{e}_{s}.$$

Moreover, by (i), the coordinates of $\bar{e}$ are independent centered Gaussian processes with covariance $\rho(s\vee s^{\prime})$. Lemma A.4 in the appendix therefore applies to $\bar{e}$ and shows that

$$A_{s}\defined\bar{e}_{s}-\bar{e}_{0}-\int_{0}^{s}b_{r}\de r\qquad\text{with}\qquad b_{r}\defined\frac{\rho^{\prime}(r)}{\rho(r)}\,\bar{e}_{r}$$

is a continuous $\FiltAlt$-martingale with $\langle A^{(i)},A^{(j)}\rangle_{s}=\delta_{ij}(\rho(0)-\rho(s))$ and that $\E\int_{0}^{T}\Abs{b_{r}}\de r<\infty$.

*Step 4.* We project the drift onto the observed information. We have $\bar{M}_{s}-\bar{M}_{0}=\int_{0}^{s}b_{r}\de r+A_{s}$ with an $\bar{\mathcal{F}}$-adapted left-hand side, and Proposition 3.2 (iv) with $J=I_{T-r}$ gives

$$\E\bigl[b_{r}\given\bar{\mathcal{F}}_{r}\bigr]=\frac{\rho^{\prime}(r)}{\rho(r)}\,\E\bigl[e_{T-r}\given\mathcal{F}_{T-r}\bigr]=-\rho^{\prime}(r)\,s_{\rho(r)}(\bar{M}_{r})=v^{\prime}(T-r)\,s_{v(T-r)}(\bar{M}_{r})$$

for almost every $r\in[0,T)$. The right-hand side is $\bar{\mathcal{F}}$-progressively measurable, because $(v,y)\mapsto s_{v}(y)$ is continuous by Lemma 2.1 and $\bar{M}$ is continuous and adapted, and it is integrable by Jensen’s inequality. Lemma A.2 now shows that $\bar{N}$ is an $\bar{\mathcal{F}}$-martingale. Since $\bar{N}-A$ is continuous and of finite variation and quadratic covariations do not depend on the filtration, $\bar{N}$ has the same brackets as $A$, and $\rho(0)-\rho(s)=v(T)-v(T-s)$.

*Step 5.* We identify the Brownian motion. If $v^{\prime}>0$ almost everywhere, then $\bar{\beta}$ is a continuous $\bar{\mathcal{F}}$-local martingale with $\langle\bar{\beta}^{(i)},\bar{\beta}^{(j)}\rangle_{s}=\delta_{ij}s$ and hence an $\bar{\mathcal{F}}$-Brownian motion by Lévy’s characterization. Since $\bar{N}_{s}=\int_{0}^{s}\sqrt{v^{\prime}(T-r)}\de\bar{\beta}_{r}$ and $\bar{M}_{0}=X_{0}+e_{T}$ has the density $p_{v(T)}$, this is (4), and the proof is complete.

### 3.3 Consequences for Training

Let $c\colon[0,T]\to(0,\infty)$ be continuous with $c(0)=1$, and suppose that the hypotheses of Theorem 3.4 (ii) hold, so that $(c,v)$ is a schedule. We call the Brownian diffusion model $X^{\mathrm{B}}$ with schedule $(c,v)$ the *Brownian twin* of the observation model. Moreover, we refer to

$$\tilde{x}_{t}\defined c(t)m_{t}\qquad\text{and}\qquad\Lambda_{t}\defined-\frac{\tilde{x}_{t}-c(t)X_{0}}{c(t)^{2}v(t)},\qquad t\in(0,T],$$

as the *network input* and the *regression target*, respectively. In analogy to (3), the denoising score matching loss of the observation model is

$$\mathbb{L}(f)\defined\E\bigl[\lambda(\tau)\,\Abs{f(\tau,\tilde{x}_{\tau})-\Lambda_{\tau}}^{2}\bigr]\in[0,\infty]$$

for measurable $f\colon(0,T]\times\R^{d}\to\R^{d}$. The following corollary shows that a network trained on the observation model and a network trained on its Brownian twin solve the same regression problem, and that no additional input improves it.

###### Corollary 3.6 (Score Matching).

In the situation described above, the following hold.

- (i) The pairs $(X_{0},\tilde{x})$ and $(X_{0},X^{\mathrm{B}})$ have the same law. Consequently, $\E[\ell(\tau,X_{0},\tilde{x}_{\tau})]=\E[\ell(\tau,X_{0},X^{\mathrm{B}}_{\tau})]$ for every measurable $\ell\geq 0$, and in particular $\mathbb{L}(f)=\mathbb{L}^{\mathrm{B}}(f)$ for every $f$, every weight $\lambda$, and every law of $\tau$.

- (ii) Both losses are minimized by the score of the twin,

  $$f^{*}(t,x)\defined\nabla\log p^{\mathrm{B}}_{t}(x)=\frac{1}{c(t)}\,s_{v(t)}\bigl(x/c(t)\bigr),$$

  and if the minimum is finite, then every minimizer agrees with $f^{*}$ almost everywhere on $\{\lambda>0\}$ with respect to the law of $(\tau,X^{\mathrm{B}}_{\tau})$.

- (iii) For every $t\in(0,T]$ and every $\mathcal{F}_{t}$-measurable random vector $\Phi$, it holds that

  $$\E\Big[\Abs{\Phi-\Lambda_{t}}^{2}\Big]\geq\E\Big[\Abs{f^{*}(t,\tilde{x}_{t})-\Lambda_{t}}^{2}\Big],$$

  with equality if and only if $\Phi=f^{*}(t,\tilde{x}_{t})$ almost surely.

###### Proof 3.7.

The first claim in (i) is Theorem 3.4 (i), multiplied by $c(t)$, and using that the law of a process is determined by its finite-dimensional distributions. For the second claim, we note that $\tilde{x}$ and $X^{\mathrm{B}}$ are continuous on $(0,T]$ and hence jointly measurable, and that $\tau$ is independent of all other random variables. Writing $\vartheta$ for the law of $\tau$, Fubini’s theorem therefore gives

$$\E\bigl[\ell(\tau,X_{0},\tilde{x}_{\tau})\bigr]=\int\E\bigl[\ell(t,X_{0},\tilde{x}_{t})\bigr]\,\vartheta(\de t)=\int\E\bigl[\ell(t,X_{0},X^{\mathrm{B}}_{t})\bigr]\,\vartheta(\de t)=\E\bigl[\ell(\tau,X_{0},X^{\mathrm{B}}_{\tau})\bigr].$$

To prove (iii), we observe that $\Lambda_{t}=-e_{t}/(c(t)v(t))$ is square integrable, and that Proposition 3.2 (iv) with $J=I_{t}$ and (2) show that

$$\E\bigl[\Lambda_{t}\given\mathcal{F}_{t}\bigr]=-\frac{\E[e_{t}\given\mathcal{F}_{t}]}{c(t)v(t)}=\frac{s_{v(t)}(m_{t})}{c(t)}=f^{*}(t,\tilde{x}_{t}).$$

Hence, for every square integrable $\mathcal{F}_{t}$-measurable $\Phi$,

$$\E\Big[\Abs{\Phi-\Lambda_{t}}^{2}\Big]=\E\Big[\Abs{\Phi-f^{*}(t,\tilde{x}_{t})}^{2}\Big]+\E\Big[\Abs{f^{*}(t,\tilde{x}_{t})-\Lambda_{t}}^{2}\Big],$$

while the left-hand side is infinite if $\Phi$ is not square integrable. This is (iii). Finally, applying this identity to $\Phi=f(t,\tilde{x}_{t})$ and integrating against $\lambda(t)\,\vartheta(\de t)$ yields

$$\mathbb{L}(f)=\E\bigl[\lambda(\tau)\,\Abs{f(\tau,\tilde{x}_{\tau})-f^{*}(\tau,\tilde{x}_{\tau})}^{2}\bigr]+\mathbb{L}(f^{*}),$$

which proves (ii) for $\mathbb{L}$ and, by (i), for $\mathbb{L}^{\mathrm{B}}$.

It follows, in particular, that the continuous processes $\bar{M}$ and $(X^{\mathrm{B}}_{T-s}/c(T-s))_{s\in[0,T]}$ have the same law, and both end in $X_{0}\sim\pi$. With the exact score, the observation model and its Brownian twin thus generate the data distribution along the same reverse-time dynamics. It remains to identify the statistic $m_{t}$ and the schedule $v$ for the two fractional models, which is the content of the following two sections.

## 4 Forward Processes Driven by Fractional Brownian Motion

In this section, the noise in (5) is a fractional Brownian motion. We show that the reverse-time process, although it observes the whole path up to a given point in time, sees the data only through one linear statistic, and we compute the schedule of its Brownian twin explicitly. The key ingredient is the Molchan–Golosov representation of the reversed noise, which turns the observed path into the filtration of a Brownian motion; an initial enlargement of this filtration then yields the reverse-time dynamics.

Let $H\in(0,1)$. Following [13], a *fractional Brownian motion* (fBM) with Hurst index $H$ is a centered real Gaussian process $B=(B_{t})_{t\geq 0}$ with continuous paths and covariance

$$\E[B_{s}B_{t}]=R_{H}(s,t)\defined\tfrac{1}{2}\bigl(s^{2H}+t^{2H}-\Abs{t-s}^{2H}\bigr),\qquad s,t\geq 0.$$

An fBM in $\R^{d}$ consists of independent fBM coordinates with the same Hurst index. For $H=\frac{1}{2}$ this is Brownian motion, while for $H\neq\frac{1}{2}$ the increments are correlated, positively for $H>\frac{1}{2}$ and negatively for $H<\frac{1}{2}$. Its increments are stationary with $\E[(B_{a}-B_{b})^{2}]=\Abs{a-b}^{2H}$, so polarization shows that the reversed increments $\bar{B}_{s}\defined B_{T-s}-B_{T}$, $s\in[0,T]$, form again an fBM with the same Hurst index.

We use the Volterra representation of fBM with respect to a Brownian motion which generates the same filtration. It can be found in [4, 14, 17] and [18], and the equality of the filtrations is stated explicitly in [19].

###### Lemma 4.1 (Molchan–Golosov Representation).

There is a measurable kernel $K_{H}\colon\{(t,r):0<r<t\}\to(0,\infty)$ with

$$\int_{0}^{t\wedge u}K_{H}(t,r)K_{H}(u,r)\de r=R_{H}(t,u),\qquad t,u>0,$$

in particular $\int_{0}^{t}K_{H}(t,r)^{2}\de r=t^{2H}$, such that the following holds. For every fBM $B$ with Hurst index $H$ on $[0,T]$ there is a standard Brownian motion $W$ on $[0,T]$, defined on the same probability space, with

$$B_{t}=\int_{0}^{t}K_{H}(t,r)\de W_{r}\qquad\text{and}\qquad\Filt^{B}_{t}=\Filt^{W}_{t},\qquad t\in[0,T],$$

where $\Filt^{B}$ and $\Filt^{W}$ denote the augmented natural filtrations. For $H=\frac{1}{2}$, we have $K_{H}\equiv 1$ and $W=B$.

The kernel is given in Appendix B, where Lemma B.1 collects the properties we need. Integrals of deterministic functions with respect to fBM are defined by integration by parts, that is, for $f\in C^{1}([0,T])$ and an fBM $B$ we set

$$\int_{0}^{t}f(r)\de B_{r}\defined f(t)B_{t}-\int_{0}^{t}f^{\prime}(r)B_{r}\de r,\qquad t\in[0,T].$$

For $H=\frac{1}{2}$ this is the Itô integral, for $H>\frac{1}{2}$ the pathwise Riemann–Stieltjes integral, and for all $H$ it agrees with the Wiener integral of $f\Ind{[0,t]}$ with respect to $B$; see [18].

Let $B$ be an fBM in $\R^{d}$ with Hurst index $H\in(0,1)$, independent of $X_{0}$. With the coefficients $\mu$, $g$, $c$, and $h=g/c$ of Section 2, the forward process is (5) with $N=B$, that is,

$$X_{t}=c(t)\bigl(X_{0}+G_{t}\bigr)\qquad\text{with}\qquad G_{t}\defined\int_{0}^{t}h(r)\de B_{r},\qquad t\in[0,T].$$

When the exact reverse-time process has reached time $t$, it has generated the path of $X$ on $[t,T]$, so its information is

$$\mathcal{F}^{\mathrm{A}}_{t}\defined\sigma\bigl(X_{u}:u\in[t,T]\bigr),\qquad t\in[0,T].$$

For $H\neq\frac{1}{2}$, the Markov property is not available, so a priori the reverse-time process depends on the whole path.

In order to state the main result of this section, we need to introduce some notation. First, we denote by $\bar{W}$ the Brownian motion of the Molchan–Golosov representation of the reversed fBM $\bar{B}$, so that

$$\bar{B}_{s}=\int_{0}^{s}K_{H}(s,r)\de\bar{W}_{r}\qquad\text{and}\qquad\Filt^{\bar{B}}_{s}=\Filt^{\bar{W}}_{s},\qquad s\in[0,T].$$

Second, the *reversed noise* is given by

$$\bar{G}_{s}\defined G_{T-s}-G_{T}=\int_{0}^{s}h(T-r)\de\bar{B}_{r},\qquad s\in[0,T],$$

where the integral is understood in the sense of (8); we verify this identity in the proof below. Third, we define the *terminal kernel*

$$k_{h}(r)\defined h(0)K_{H}(T,r)+\int_{r}^{T}h^{\prime}(T-u)K_{H}(u,r)\de u,\qquad r\in(0,T).$$

We will see that $k_{h}\in\Lp^{2}(0,T)$ and that $\bar{G}_{T}=-G_{T}=\int_{0}^{T}k_{h}\de\bar{W}$. With this notation in place, the main result of this section can be stated as follows.

###### Theorem 4.2 (Effective Schedule of Fractional Noise).

The following hold.

- (i) For $t\in(0,T]$, the random vector

  $$m_{t}\defined\frac{X_{T}}{c(T)}-\E\bigl[G_{T}\given G_{u}-G_{T},\ u\in[t,T]\bigr]$$

  is the best linear unbiased estimator of $X_{0}$ from the path of $X$ on $[t,T]$. That is, in the notation of Theorem 3.4 with $I_{t}\defined[t,T]$ and the observations $X_{u}/c(u)$, $u\in[0,T]$, we have $m_{t}=m_{I_{t}}$ and $v(t)=v_{\mathrm{A}}(t)$, where

  $$v_{\mathrm{A}}(t)\defined\int_{T-t}^{T}k_{h}(r)^{2}\de r>0.$$

  Moreover, $v_{\mathrm{A}}$ with $v_{\mathrm{A}}(0)\defined 0$ is absolutely continuous on $[0,T]$ with

  $$v_{\mathrm{A}}^{\prime}(t)=k_{h}(T-t)^{2},\qquad v_{\mathrm{A}}(T)=\Var\bigl[G^{(1)}_{T}\bigr],\qquad\text{and}\qquad v_{\mathrm{A}}(t)\leq\Var\bigl[G^{(1)}_{t}\bigr],$$

  and if $h^{\prime}\geq 0$, then $k_{h}>0$ on $(0,T)$, so that $v_{\mathrm{A}}^{\prime}>0$ almost everywhere.

- (ii) In reverse time, the statistic is a Wiener integral with respect to $\bar{W}$, namely

  $$\bar{M}_{s}\defined m_{T-s}=\frac{X_{T}}{c(T)}+\int_{0}^{s}k_{h}(r)\de\bar{W}_{r},\qquad s\in[0,T).$$

- (iii) Let $\bar{v}(s)\defined v_{\mathrm{A}}(T-s)$. The process

  $$\widehat{W}_{s}\defined\bar{W}_{s}-\int_{0}^{s}k_{h}(r)\,s_{\bar{v}(r)}\bigl(\bar{M}_{r}\bigr)\de r,\qquad s\in[0,T),$$

  is a Brownian motion in the filtration $(\mathcal{F}^{\mathrm{A}}_{T-s})_{s\in[0,T)}$ and extends continuously to a Brownian motion on $[0,T]$. Consequently, for $s\in[0,T)$, the reversed path $\bar{X}_{s}\defined X_{T-s}/c(T-s)$ satisfies

  $$\displaystyle\bar{X}_{s} \displaystyle=\bar{X}_{0}+\int_{0}^{s}h(T-r)\de\bar{B}_{r},$$

  $$\displaystyle\bar{B}_{s} \displaystyle=\int_{0}^{s}K_{H}(s,r)\Bigl(\de\widehat{W}_{r}+k_{h}(r)\,s_{\bar{v}(r)}\bigl(\bar{M}_{r}\bigr)\de r\Bigr),$$

  and the martingale part of $\bar{M}$ is $\int_{0}^{\argDot}k_{h}\de\widehat{W}$.

In particular, the hypotheses of Theorem 3.4 (ii) hold, so that Proposition 3.2, Theorem 3.4, and Corollary 3.6 apply with $v=v_{\mathrm{A}}$ and $\mathcal{F}_{t}=\mathcal{F}^{\mathrm{A}}_{t}$.

###### Proof 4.3.

We first express the information $\mathcal{F}^{\mathrm{A}}_{t}$ and the terminal noise $G_{T}$ through the Brownian motion $\bar{W}$. Parts (i) and (ii) then follow from Proposition 3.2, and part (iii) follows from an initial enlargement of the filtration of $\bar{W}$.

*Step 1.* We verify (9) and identify the information $\mathcal{F}^{\mathrm{A}}_{t}$. By (8) and $B_{r}=\bar{B}_{T-r}+B_{T}$, we have

$$\displaystyle\bar{G}_{s}=G_{T-s}-G_{T} \displaystyle=h(T-s)B_{T-s}-h(T)B_{T}+\int_{T-s}^{T}h^{\prime}(r)B_{r}\de r$$

$$\displaystyle=h(T-s)\bar{B}_{s}+\int_{0}^{s}h^{\prime}(T-q)\,\bar{B}_{q}\de q$$

$$\displaystyle\hskip 85.35826pt+B_{T}\Bigl(h(T-s)-h(T)+\int_{T-s}^{T}h^{\prime}(r)\de r\Bigr),$$

and the last bracket vanishes. With $\bar{h}(q)\defined h(T-q)$, so that $\bar{h}^{\prime}(q)=-h^{\prime}(T-q)$, we conclude

$$\bar{G}_{s}=G_{T-s}-G_{T}=h(T-s)\bar{B}_{s}+\int_{0}^{s}h^{\prime}(T-q)\,\bar{B}_{q}\de q=\bar{h}(s)\bar{B}_{s}-\int_{0}^{s}\bar{h}^{\prime}(q)\bar{B}_{q}\de q,$$

which is (9). Conversely, the reversed noise determines the reversed fBM. Since $h$ is positive and continuously differentiable, dividing the identity above by $\bar{h}(s)$ shows that every path of $\bar{B}$ solves the linear Volterra equation of the second kind

$$\bar{B}_{s}=\frac{\bar{G}_{s}}{\bar{h}(s)}+\int_{0}^{s}\frac{\bar{h}^{\prime}(q)}{\bar{h}(s)}\,\bar{B}_{q}\de q,\qquad s\in[0,T],$$

whose kernel is continuous on $\{0\leq q\leq s\leq T\}$. This equation has a unique continuous solution, the uniform limit of the Picard iterates started at $\bar{G}/\bar{h}$, and uniqueness follows from Gronwall’s inequality. The value of each iterate at time $s$ is a measurable functional of $(\bar{G}_{q})_{q\leq s}$, so $\bar{B}_{s}$ is $\Filt^{\bar{G}}_{s}$-measurable for every $s\in[0,T]$. As $\bar{G}_{s}$ is in turn a functional of $(\bar{B}_{q})_{q\leq s}$ by the identity above, we obtain $\Filt^{\bar{G}}_{s}=\Filt^{\bar{B}}_{s}$, and $\Filt^{\bar{B}}_{s}=\Filt^{\bar{W}}_{s}$ from Lemma 4.1. Since $X_{u}/c(u)=X_{T}/c(T)+(G_{u}-G_{T})$ and $\sigma(G_{u}-G_{T}:u\in[t,T])=\Filt^{\bar{G}}_{T-t}$, we obtain

$$\mathcal{F}^{\mathrm{A}}_{t}=\sigma\bigl(X_{T}/c(T)\bigr)\vee\Filt^{\bar{W}}_{T-t},\qquad t\in[0,T].$$

*Step 2.* We show that $k_{h}\in\Lp^{2}(0,T)$ with $\bar{G}_{T}=\int_{0}^{T}k_{h}\de\bar{W}$, and that $k_{h}$ is positive near $T$. The map $u\mapsto\bar{B}_{u}=\int_{0}^{u}K_{H}(u,r)\de\bar{W}_{r}$ is continuous from $[0,T]$ into $\Lp^{2}(\Prob)$. By Lemma 4.1, we have $\Norm{K_{H}(u,\argDot)}_{\Lp^{2}}=u^{H}$, so that $\int_{0}^{T}\Abs{h^{\prime}(T-u)}\,\Norm{K_{H}(u,\argDot)}_{\Lp^{2}}\de u<\infty$. Since the Wiener integral is an isometry from $\Lp^{2}(0,T)$ into $\Lp^{2}(\Prob)$, it commutes with the corresponding Bochner integral. Using (9) for $s=T$ and (8), we therefore obtain

$$\displaystyle\bar{G}_{T} \displaystyle=h(0)\bar{B}_{T}+\int_{0}^{T}h^{\prime}(T-u)\,\bar{B}_{u}\de u$$

$$\displaystyle=\int_{0}^{T}\Bigl(h(0)K_{H}(T,r)+\int_{r}^{T}h^{\prime}(T-u)K_{H}(u,r)\de u\Bigr)\de\bar{W}_{r}=\int_{0}^{T}k_{h}(r)\de\bar{W}_{r},$$

coordinatewise, and in particular $k_{h}\in\Lp^{2}(0,T)$. It remains to compare the two terms in (10) near $T$. By Lemma B.1 (iii), the first term satisfies $h(0)K_{H}(T,r)\geq\frac{1}{2}h(0)c^{\prime}_{H}(T-r)^{H-1/2}$ for $r$ close to $T$, where $h(0)>0$ and $c^{\prime}_{H}>0$. By Lemma B.1 (ii) with $\delta=T/2$, the second term is bounded in absolute value by $C\Norm{h^{\prime}}_{\infty}(T-r)^{H+1/2}$ for $r\geq T/2$, which is of smaller order as $r\uparrow T$. Hence $k_{h}>0$ on an interval $(T-\eps,T)$ for some $\eps>0$.

*Step 3.* We prove (i) and (ii). The observations $O_{u}\defined X_{u}/c(u)=X_{0}+G_{u}$, $u\in[0,T]$, are linear-Gaussian in the sense of Definition 3.1 with $a_{u}=1$. Indeed, the coordinates of $B$ are independent fBMs, and $G$ is a linear functional of $B$. With $I_{t}\defined[t,T]$ we have $\mathcal{F}_{I_{t}}=\mathcal{F}^{\mathrm{A}}_{t}$, the sets $I_{t}$ are nested, and $I_{T}=\{T\}$ sees the data. In the construction of the proof of Proposition 3.2 we take $i_{0}=T$, so that $\zeta=G^{(1)}_{T}$ and the signal-free combinations are $S_{u}=G_{u}-G_{T}$. By Lemma A.1 (iii), applied coordinatewise, the projection of $\zeta$ yields the conditional expectation in (i), so that $m_{I_{t}}=m_{t}$. Proposition 3.2 (i) thus shows that $m_{t}$ is the best linear unbiased estimator of $X_{0}$ from the path of $X$ on $[t,T]$.

To compute $m_{t}$, recall that $\sigma(G_{u}-G_{T}:u\in[t,T])=\Filt^{\bar{W}}_{T-t}$ by Step 1 and that $G_{T}=-\bar{G}_{T}=-\int_{0}^{T}k_{h}\de\bar{W}$ by Step 2. Hence

$$\E\bigl[G_{T}\given G_{u}-G_{T},\ u\in[t,T]\bigr]=-\E\Bigl[\int_{0}^{T}k_{h}\de\bar{W}\given[\Big]\Filt^{\bar{W}}_{T-t}\Bigr]=-\int_{0}^{T-t}k_{h}\de\bar{W},$$

which is the formula for $\bar{M}$ in (ii), and it follows that

$$m_{t}-X_{0}=G_{T}+\int_{0}^{T-t}k_{h}\de\bar{W}=-\int_{T-t}^{T}k_{h}\de\bar{W}.$$

By the Itô isometry, the variance per coordinate of this error is $v(t)=v_{I_{t}}=\int_{T-t}^{T}k_{h}(r)^{2}\de r=v_{\mathrm{A}}(t)$. This function is positive by Step 2, absolutely continuous with derivative $k_{h}(T-t)^{2}$, tends to zero as $t\downarrow 0$, and equals $\Var[G^{(1)}_{T}]$ for $t=T$. The bound $v_{\mathrm{A}}(t)\leq\Var[G^{(1)}_{t}]$ holds because $X_{t}/c(t)=X_{0}+G_{t}$ is itself an unbiased linear statistic. If $h^{\prime}\geq 0$, both terms in (10) are nonnegative, and the first one is positive by Lemma B.1 (i), so that $k_{h}>0$ on $(0,T)$. In particular, $v_{\mathrm{A}}$ satisfies the hypotheses of Theorem 3.4 (ii), and the right-hand side in (ii) is continuous in $s$, so it is the continuous modification used there.

*Step 4.* We prove (iii). For $s\in[0,T)$, let $\bar{\mathcal{F}}_{s}\defined\mathcal{F}^{\mathrm{A}}_{T-s}$ and $\FiltAlt_{s}\defined\bar{\mathcal{F}}_{s}\vee\sigma(X_{0})$. With $\Phi\defined\int_{0}^{T}k_{h}\de\bar{W}$, we have $X_{T}/c(T)=X_{0}+G_{T}=X_{0}-\Phi$, so (16) gives $\FiltAlt_{s}=\sigma(X_{0},\Phi)\vee\Filt^{\bar{W}}_{s}$. The Brownian motion $\bar{W}$ is a functional of $B$ and hence independent of $X_{0}$. Lemma A.6 in the appendix, applied with $U=X_{0}$, $k=k_{h}$, and $\rho=\bar{v}$, therefore shows that $\bar{W}-\int_{0}^{\argDot}b_{r}\de r$ is a $\FiltAlt$-Brownian motion on $[0,T)$, where

$$b_{r}\defined\frac{k_{h}(r)}{\bar{v}(r)}\,R_{r}\qquad\text{with}\qquad R_{r}\defined\int_{r}^{T}k_{h}\de\bar{W}=X_{0}-\bar{M}_{r}.$$

Fix $S<T$. On $[0,S]$, the drift $b$ is $\FiltAlt$-progressively measurable, and since $\E[\Abs{R_{r}}]\leq\sqrt{d\,\bar{v}(r)}$ and $\bar{v}$ is nonincreasing, it satisfies

$$\E\int_{0}^{S}\Abs{b_{r}}\de r\leq\sqrt{d}\,\bar{v}(S)^{-1/2}\int_{0}^{S}\Abs{k_{h}(r)}\de r<\infty.$$

Moreover, $\bar{W}$ is $\bar{\mathcal{F}}$-adapted by (16), and $R_{r}=-e_{T-r}$ in the notation of Proposition 3.2. Part (iv) of that proposition with $J=I_{T-r}$ therefore gives

$$\E\bigl[b_{r}\given\bar{\mathcal{F}}_{r}\bigr]=-\frac{k_{h}(r)}{\bar{v}(r)}\,\E\bigl[e_{T-r}\given\mathcal{F}^{\mathrm{A}}_{T-r}\bigr]=k_{h}(r)\,s_{\bar{v}(r)}\bigl(\bar{M}_{r}\bigr),\qquad r\in[0,S].$$

Lemma A.2 in the appendix now shows that $\widehat{W}$ is a continuous $\bar{\mathcal{F}}$-martingale on $[0,S]$. Since $\widehat{W}-\bar{W}$ has finite variation on $[0,S]$, we have $\langle\widehat{W}^{(i)},\widehat{W}^{(j)}\rangle_{s}=\delta_{ij}s$, and Lévy’s characterization shows that $\widehat{W}$ is an $\bar{\mathcal{F}}$-Brownian motion on $[0,T)$. As a Brownian motion on $[0,T)$, it has an almost sure limit at $T$, which gives the extension.

It remains to prove the representation of the reversed path. For $s<T$ we have $\bar{X}_{s}=X_{0}+G_{T-s}=X_{T}/c(T)+\bar{G}_{s}$, so the first identity is (9). For the second identity and for the martingale part of $\bar{M}$, we show that every $f\in\Lp^{2}(0,s)$ satisfies

$$\int_{0}^{s}f(r)\de\bar{W}_{r}=\int_{0}^{s}f(r)\de\widehat{W}_{r}+\int_{0}^{s}f(r)k_{h}(r)\,s_{\bar{v}(r)}\bigl(\bar{M}_{r}\bigr)\de r.$$

The last integral converges absolutely. Indeed, Proposition 3.2 (iv) gives $\E\Abs{s_{\bar{v}(r)}(\bar{M}_{r})}\leq\sqrt{d/\bar{v}(r)}$, and the Cauchy–Schwarz inequality yields

$$\E\int_{0}^{s}\Abs{f(r)k_{h}(r)}\,\Abs[\big]{s_{\bar{v}(r)}\bigl(\bar{M}_{r}\bigr)}\de r\leq\sqrt{d}\,\bar{v}(s)^{-1/2}\Norm{f}_{\Lp^{2}}\Norm{k_{h}}_{\Lp^{2}}.$$

For step functions $f$, the identity is the definition of $\widehat{W}$. For general $f$, we choose step functions $f_{n}\to f$ in $\Lp^{2}(0,s)$. Then the Wiener integrals with respect to $\bar{W}$ and $\widehat{W}$ converge in $\Lp^{2}(\Prob)$ by the Itô isometry, and the drift integrals converge in $\Lp^{1}(\Prob)$ by the bound above with $f$ replaced by $f_{n}-f$. With $f=K_{H}(s,\argDot)$, the identity gives the representation of $\bar{B}_{s}$. With $f=k_{h}$, the identity and (ii) show that

$$\bar{M}_{s}-\bar{M}_{0}=\int_{0}^{s}k_{h}\de\widehat{W}+\int_{0}^{s}k_{h}(r)^{2}\,s_{\bar{v}(r)}\bigl(\bar{M}_{r}\bigr)\de r,\qquad s\in[0,T),$$

so the martingale part of $\bar{M}$ is $\int_{0}^{\argDot}k_{h}\de\widehat{W}$, and the proof is complete.

For $H=\frac{1}{2}$ we have $k_{h}=h(T-\argDot)$ and $m_{t}=X_{t}/c(t)$, and Theorem 4.2 is the classical time reversal of a diffusion model. For pure fBM noising, the schedule is explicit and can be compared with the variance $t^{2H}$ of the noise in $X_{t}$ alone.

###### Proposition 4.4 (Pure fBM Noising).

Let $\mu=0$ and $g=1$, so that $X_{t}=X_{0}+B_{t}$. Then the schedule of Theorem 4.2 is given by

$$v_{\mathrm{A}}(t)=\int_{T-t}^{T}K_{H}(T,r)^{2}\de r,\qquad t\in[0,T],$$

it is strictly increasing with $v_{\mathrm{A}}(T)=T^{2H}$, and the following hold.

- (i) If $H=\frac{1}{2}$, then $v_{\mathrm{A}}(t)=t$ for all $t\in[0,T]$, and if $H\neq\frac{1}{2}$, then $v_{\mathrm{A}}(t)<t^{2H}$ for all $t\in(0,T)$.

- (ii) As $t\downarrow 0$, the ratio $v_{\mathrm{A}}(t)/t^{2H}$ converges to

  $$\kappa_{H}\defined\frac{\Gamma(\frac{3}{2}-H)}{\Gamma(H+\frac{1}{2})\,\Gamma(2-2H)}.$$

The Brownian twin is the variance-exploding model $\de X^{\mathrm{B}}_{t}=K_{H}(T,T-t)\de\widetilde{W}_{t}$ started at $X_{0}$, whose law at time $T$ is $\pi\conv\NormalDist(0,T^{2H}\IdMat_{d})$, the same as that of $X_{T}$.

###### Proof 4.5.

Here $c\equiv 1$ and $h\equiv 1$, so $k_{h}=K_{H}(T,\argDot)$, and the formula for $v_{\mathrm{A}}$ is Theorem 4.2 (i). Since $K_{H}>0$ by Lemma B.1 (i), the schedule is strictly increasing, and Lemma 4.1 gives $v_{\mathrm{A}}(T)=\int_{0}^{T}K_{H}(T,r)^{2}\de r=T^{2H}$. The statement on the twin follows from (1) with $\mu=0$ and $v_{\mathrm{A}}^{\prime}(t)=K_{H}(T,T-t)^{2}$.

We prove (i). The statistic $X_{t}=X_{0}+B_{t}$ is unbiased with error variance $t^{2H}$ per coordinate, so $v_{\mathrm{A}}(t)\leq t^{2H}$. By (6) with $i_{0}=T$, equality holds if and only if $B^{(1)}_{t}$ is orthogonal to all signal-free combinations, that is, to $B^{(1)}_{u}-B^{(1)}_{T}$ for all $u\in[t,T]$. These covariances are

$$\Cov\bigl[B^{(1)}_{t},B^{(1)}_{u}-B^{(1)}_{T}\bigr]=R_{H}(t,u)-R_{H}(t,T)=\tfrac{1}{2}\bigl(f(u)-f(T)\bigr),\quad f(u)\defined u^{2H}-(u-t)^{2H}.$$

For $u>t$, the derivative $f^{\prime}(u)=2H(u^{2H-1}-(u-t)^{2H-1})$ vanishes if and only if $H=\frac{1}{2}$. So for $H\neq\frac{1}{2}$ and $t<T$, the function $f$ is strictly monotone on $[t,T]$, the covariance is nonzero for $u\in[t,T)$, and $v_{\mathrm{A}}(t)<t^{2H}$. For $H=\frac{1}{2}$, the covariance vanishes and $v_{\mathrm{A}}(t)=t$.

We prove (ii). By Lemma B.1 (iii), we have $K_{H}(T,r)^{2}/(T-r)^{2H-1}\to(c^{\prime}_{H})^{2}$ as $r\uparrow T$, and therefore

$$v_{\mathrm{A}}(t)=\int_{0}^{t}K_{H}(T,T-q)^{2}\de q\sim(c^{\prime}_{H})^{2}\int_{0}^{t}q^{2H-1}\de q=\frac{(c^{\prime}_{H})^{2}}{2H}\,t^{2H}\qquad\text{as }t\downarrow 0.$$

Since $(c^{\prime}_{H})^{2}/(2H)=\kappa_{H}$ by Lemma B.1 (iv), the proof is complete.

## 5 Generative Fractional Diffusion Models

We now turn to the generative fractional diffusion models (GFDM) of [15], in which the noise is a weighted sum of Ornstein–Uhlenbeck processes driven by one Brownian motion. Here the reverse-time process runs on an augmented state, which is Markovian, so the question is how much of the augmented state is needed. We show that a single linear statistic of it is sufficient, identify the schedule of the Brownian twin together with its derivative, and characterize when this schedule degenerates.

Let $K\in\N$, let $0<\gamma_{1}<\dots<\gamma_{K}$ be speeds and $\omega=(\omega_{1},\dots,\omega_{K})\in\R^{K}$ weights, and let $B$ be a standard Brownian motion in $\R^{d}$ independent of $X_{0}$. Following [15], we define the Ornstein–Uhlenbeck processes $Y^{1},\dots,Y^{K}$ and the Markovian approximation $\widehat{B}$ of fractional Brownian motion of type II by

$$Y^{k}_{t}\defined\int_{0}^{t}e^{-\gamma_{k}(t-r)}\de B_{r}\qquad\text{and}\qquad\widehat{B}_{t}\defined\sum_{k=1}^{K}\omega_{k}Y^{k}_{t},\qquad t\in[0,T].$$

In this setting, the noise in (5) is $N=\widehat{B}$, with $\mu$, $g$, $c$, and $h=g/c$ as in Section 2, so that

$$X_{t}=c(t)\bigl(X_{0}+\Gamma_{t}\bigr)\qquad\text{with}\qquad\Gamma_{t}\defined\int_{0}^{t}h(r)\de\widehat{B}_{r},\qquad t\in[0,T],$$

where the integral is an Itô integral. The *augmented state* $Z_{t}\defined(X_{t},Y^{1}_{t},\dots,Y^{K}_{t})\in(\R^{d})^{1+K}$ solves a linear stochastic differential equation with continuous coefficients driven by $B$, see equations (33)–(36) in [15]. The reverse-time process of GFDM runs on the augmented state, so its information at time $t$ is

$$\mathcal{F}^{\mathrm{B}}_{t}\defined\sigma\bigl(Z_{u}:u\in[t,T]\bigr),\qquad t\in[0,T].$$

Given $X_{0}$, the augmented state $Z_{t}$ is Gaussian with mean $(c(t)X_{0},0,\dots,0)$ and covariance $\Sigma_{t}\otimes\IdMat_{d}$, where the matrix $\Sigma_{t}\in\R^{(1+K)\times(1+K)}$ does not depend on $X_{0}$. We denote its blocks by $\Sigma^{xx}_{t}\in\R$, $\Sigma^{xy}_{t}=(\Sigma^{yx}_{t})^{\tp}\in\R^{1\times K}$, and $\Sigma^{yy}_{t}\in\R^{K\times K}$. For $t>0$ the block $\Sigma^{yy}_{t}$ is positive definite, since $a^{\tp}\Sigma^{yy}_{t}a=\int_{0}^{t}(\sum_{k}a_{k}e^{-\gamma_{k}(t-r)})^{2}\de r$ for $a\in\R^{K}$ and exponentials with distinct rates are linearly independent on every interval. We may therefore define

$$\eta_{t}\defined\bigl(\Sigma^{yy}_{t}\bigr)^{-1}\Sigma^{yx}_{t}\in\R^{K}\qquad\text{and}\qquad v_{\mathrm{B}}(t)\defined\frac{\Sigma^{xx}_{t}-\Sigma^{xy}_{t}(\Sigma^{yy}_{t})^{-1}\Sigma^{yx}_{t}}{c(t)^{2}},\qquad t\in(0,T],$$

together with $v_{\mathrm{B}}(0)\defined 0$, and we write $\eta_{t}\cdot Y_{t}\defined\sum_{k}\eta^{k}_{t}Y^{k}_{t}$. In the notation of [15], the $\eta^{k}_{t}$ are the coefficients of their equation (67), $\Sigma^{xx}_{t}=c(t)^{2}\sigma^{2}(t)$, and $\Sigma^{xy}_{t}(\Sigma^{yy}_{t})^{-1}\Sigma^{yx}_{t}=\tau^{2}_{t}$, so that $c(t)^{2}v_{\mathrm{B}}(t)=c(t)^{2}\sigma^{2}(t)-\tau^{2}_{t}$.

Finally, we describe the augmented path as a family of observations in the sense of Definition 3.1. It consists of

$$O_{(u,0)}\defined\frac{X_{u}}{c(u)}=X_{0}+\Gamma_{u}\qquad\text{and}\qquad O_{(u,k)}\defined Y^{k}_{u},\quad k=1,\dots,K,$$

indexed by $(u,k)\in I\defined[0,T]\times\{0,\dots,K\}$. When the reverse-time process has reached time $t$, it has observed those indexed by $I_{t}\defined[t,T]\times\{0,\dots,K\}$.

We assume that $v_{\mathrm{B}}(t)>0$ for every $t\in(0,T]$.

The assumption is needed for the statistic of Theorem 5.1 below to have a density, so that its posterior and its score are defined. It is not automatic, and Proposition 5.3 below shows that it can fail.

Since the augmented state is Markovian, one expects the augmented path on $[t,T]$ to carry no more information about the data than the current state $Z_{t}$. The question is then how much of $Z_{t}$ is needed. The following theorem shows that the answer is a single vector, the residual of the regression of $X_{t}$ on $Y_{t}$, and that this vector is the data plus independent Gaussian noise of variance $v_{\mathrm{B}}(t)$.

###### Theorem 5.1 (Reduction of GFDM).

Suppose that Assumption 5 holds, let $t\in(0,T]$, and let

$$\tilde{x}_{t}\defined X_{t}-\eta_{t}\cdot Y_{t}\qquad\text{and}\qquad m_{t}\defined\frac{\tilde{x}_{t}}{c(t)}.$$

Then the following hold.

- (i) The statistic satisfies $m_{t}=X_{0}+e_{t}$ with $e_{t}\sim\NormalDist(0,v_{\mathrm{B}}(t)\IdMat_{d})$, and $X_{0}$, $e_{t}$, and $Y_{t}$ are independent. The density of $Z_{t}$ factorizes as

  $$p_{t}(x,y)=q_{t}(y)\,c(t)^{-d}\,p_{v_{\mathrm{B}}(t)}\Bigl(\frac{x-\eta_{t}\cdot y}{c(t)}\Bigr),\qquad(x,y)\in\R^{d}\times(\R^{d})^{K},$$

  where $q_{t}$ is the Gaussian density of $Y_{t}$, and consequently, for $k=1,\dots,K$,

  $$\displaystyle\nabla_{x}\log p_{t}(x,y) \displaystyle=\frac{1}{c(t)}\,s_{v_{\mathrm{B}}(t)}\Bigl(\frac{x-\eta_{t}\cdot y}{c(t)}\Bigr),$$

  $$\displaystyle\nabla_{y^{k}}\log p_{t}(x,y) \displaystyle=\nabla_{y^{k}}\log q_{t}(y)-\eta^{k}_{t}\,\nabla_{x}\log p_{t}(x,y).$$

- (ii) The conditional law of $X_{0}$ given the augmented path on $[t,T]$ depends only on $m_{t}$, namely

  $$\Prob\bigl(X_{0}\in\de x\given\mathcal{F}^{\mathrm{B}}_{t}\bigr)=\Prob\bigl(X_{0}\in\de x\given Z_{t}\bigr)=\pi_{v_{\mathrm{B}}(t),m_{t}}(\de x).$$

  Moreover, $m_{t}$ is the best linear unbiased estimator of $X_{0}$ from the augmented path on $[t,T]$, that is, $m_{t}=m_{I_{t}}$ and $v_{\mathrm{B}}(t)=v_{I_{t}}$ in the notation of Theorem 3.4.

- (iii) The function $v_{\mathrm{B}}$ is nondecreasing and absolutely continuous on $[0,T]$, continuously differentiable on $(0,T]$, and satisfies $v_{\mathrm{B}}(t)\leq\Sigma^{xx}_{t}/c(t)^{2}$.

In particular, Theorem 3.4 and Corollary 3.6 apply with $v=v_{\mathrm{B}}$ and $\mathcal{F}_{t}=\mathcal{F}^{\mathrm{B}}_{t}$.

###### Proof 5.2.

The last claim follows from parts (ii) and (iii) and Assumption 5, together with Step 1 below, which puts the augmented path into the situation of Theorem 3.4; it remains to prove (i)–(iii). We first split the augmented path on $[t,T]$ into the current state $Z_{t}$ and innovations which are independent of the past, and then treat the three parts in turn.

*Step 1.* We show that the observations are linear-Gaussian and split them at time $t$. Their noises are $G_{(u,0)}=\Gamma_{u}$ and $G_{(u,k)}=Y^{k}_{u}$, which are linear functionals of $B$. Since $B$ is independent of $X_{0}$ and has independent coordinates, Definition 3.1 holds with $a_{(u,0)}=1$ and $a_{(u,k)}=0$ for $k\geq 1$. Moreover, the sets $I_{t}$ decrease in $t$, we have $\mathcal{F}_{I_{t}}=\mathcal{F}^{\mathrm{B}}_{t}$, and $I_{T}$ sees the data. Now fix $t$ and let $u\in[t,T]$. From $\de Y^{k}_{r}=-\gamma_{k}Y^{k}_{r}\de r+\de B_{r}$ and $\de\Gamma_{r}=h(r)\sum_{k}\omega_{k}\de Y^{k}_{r}$ we obtain

$$Y^{k}_{u}=e^{-\gamma_{k}(u-t)}Y^{k}_{t}+\varpi^{k}_{u,t}\qquad\text{and}\qquad\frac{X_{u}}{c(u)}=\frac{X_{t}}{c(t)}+\alpha_{u,t}\cdot Y_{t}+\varpi^{0}_{u,t},$$

where $\varpi_{u,t}=(\varpi^{0}_{u,t},\dots,\varpi^{K}_{u,t})$ is a linear functional of $(B_{r}-B_{t})_{r\in[t,u]}$. The vector $\alpha_{u,t}\in\R^{K}$ is deterministic with entries $\alpha^{k}_{u,t}=-\omega_{k}\gamma_{k}\int_{t}^{u}h(r)e^{-\gamma_{k}(r-t)}\de r$. Let $(\FiltAlt_{t})_{t\in[0,T]}$ be the augmented natural filtration of $B$. Then $(\varpi_{u,t})_{u\in[t,T]}$ is independent of $\FiltAlt_{t}\vee\sigma(X_{0})$. By (22), each $Z_{u}$ is a function of $Z_{t}$ and $\varpi_{u,t}$, and conversely $\varpi_{u,t}$ is a function of $Z_{t}$ and $Z_{u}$, so that

$$\mathcal{F}^{\mathrm{B}}_{t}=\sigma(Z_{t})\vee\sigma\bigl(\varpi_{u,t}:u\in[t,T]\bigr).$$

*Step 2.* We prove (i). Given $X_{0}$, the noise of $Z_{t}$ is $(c(t)\Gamma_{t},Y_{t})$, whose covariance is $\Sigma_{t}\otimes\IdMat_{d}$. Let $\eps_{t}\defined c(t)\Gamma_{t}-\eta_{t}\cdot Y_{t}$, and let $Y^{(1)}_{t}\in\R^{K}$ collect the first coordinates of $Y^{1}_{t},\dots,Y^{K}_{t}$. By (19), the first coordinate of $\eps_{t}$ satisfies

$$\displaystyle\Cov\bigl[\eps^{(1)}_{t},Y^{(1)}_{t}\bigr] \displaystyle=\Sigma^{xy}_{t}-\eta_{t}^{\tp}\Sigma^{yy}_{t}=0,$$

$$\displaystyle\Var\bigl[\eps^{(1)}_{t}\bigr] \displaystyle=\Sigma^{xx}_{t}-\Sigma^{xy}_{t}\bigl(\Sigma^{yy}_{t}\bigr)^{-1}\Sigma^{yx}_{t}=c(t)^{2}v_{\mathrm{B}}(t),$$

and the same holds in every other coordinate. As different coordinates are independent, $\eps_{t}$ and $Y_{t}$ are uncorrelated jointly Gaussian vectors, hence independent, and both are independent of $X_{0}$ as functionals of $B$. Since $\tilde{x}_{t}=c(t)X_{0}+\eps_{t}$, we obtain $m_{t}=X_{0}+e_{t}$ with $e_{t}\defined\eps_{t}/c(t)\sim\NormalDist(0,v_{\mathrm{B}}(t)\IdMat_{d})$, and $X_{0}$, $e_{t}$, and $Y_{t}$ are independent. By Assumption 5, $m_{t}$ therefore has the density $p_{v_{\mathrm{B}}(t)}$, and since $\Sigma^{yy}_{t}$ is positive definite, $Y_{t}$ has a Gaussian density $q_{t}$. The linear map $(m,y)\mapsto(c(t)m+\eta_{t}\cdot y,y)$ has Jacobian determinant $c(t)^{d}$ and maps $(m_{t},Y_{t})$ to $Z_{t}$, which gives the factorization of $p_{t}$. The two formulas for the scores follow from the factorization by the chain rule.

*Step 3.* We prove (ii). We first identify the conditional laws. By (23) and $\sigma(Z_{t})=\sigma(m_{t})\vee\sigma(Y_{t})$, we have

$$\mathcal{F}^{\mathrm{B}}_{t}=\sigma(m_{t})\vee\mathcal{S}_{t}\qquad\text{with}\qquad\mathcal{S}_{t}\defined\sigma\bigl(Y_{t},\varpi_{u,t}:u\in[t,T]\bigr).$$

The variables $X_{0}$, $e_{t}$, $Y_{t}$, and $(\varpi_{u,t})_{u\in[t,T]}$ are independent, because $e_{t}$ and $Y_{t}$ are $\FiltAlt_{t}$-measurable and, by Step 2, independent of each other and of $X_{0}$, while $(\varpi_{u,t})_{u\in[t,T]}$ is independent of $\FiltAlt_{t}\vee\sigma(X_{0})$ by Step 1. Hence $(X_{0},m_{t})$ is independent of $\mathcal{S}_{t}$, and the argument in the proof of Proposition 3.2 (iv) shows that the conditional law of $X_{0}$ given $\mathcal{F}^{\mathrm{B}}_{t}$, and likewise given $Z_{t}$, is the conditional law given $m_{t}$, which is $\pi_{v_{\mathrm{B}}(t),m_{t}}$.

It remains to show that $m_{t}$ is the best linear unbiased estimator. Let $\mathcal{L}_{t}$ be the closed linear span of the first coordinates of $Y_{t}$ and of $\varpi_{u,t}$, $u\in[t,T]$, which is independent of and hence orthogonal to the first coordinate $e^{(1)}_{t}$ of $e_{t}$. By (22), the terms $X_{t}/c(t)$ cancel in every signal-free combination of observations in $I_{t}$, that is, in every $c\cdot O$ with $\sum_{i}c_{i}a_{i}=0$, so the first coordinate of its noise lies in $\mathcal{L}_{t}$. Now let $c\cdot O$ be unbiased. Then $c\cdot O-m_{t}$ is signal-free, so $c\cdot G^{(1)}=e^{(1)}_{t}+\ell$ with $\ell\in\mathcal{L}_{t}$, and

$$\E\bigl[(c\cdot G^{(1)})^{2}\bigr]=v_{\mathrm{B}}(t)+\E\bigl[\ell^{2}\bigr]\geq v_{\mathrm{B}}(t).$$

Since $m_{t}$ is itself an unbiased linear statistic, this shows that $v_{\mathrm{B}}(t)=v_{I_{t}}$, and Proposition 3.2 (i), applied to the coefficients of $m_{t}$, gives $m_{t}=m_{I_{t}}$ almost surely.

*Step 4.* We prove (iii). We first show that $v_{\mathrm{B}}$ is nondecreasing. By part (ii), we have $v_{\mathrm{B}}(t)=v_{I_{t}}$ for $t\in(0,T]$. For $0<t^{\prime}\leq t$, the set $I_{t^{\prime}}$ contains $I_{t}$, so the infimum defining $v_{I_{t^{\prime}}}$ runs over more unbiased linear statistics than the one defining $v_{I_{t}}$, and hence $v_{\mathrm{B}}(t^{\prime})\leq v_{\mathrm{B}}(t)$. Since $v_{\mathrm{B}}(0)=0$ and $v_{\mathrm{B}}\geq 0$, the function $v_{\mathrm{B}}$ is nondecreasing on $[0,T]$.

Next, we show that $\Sigma$ is continuously differentiable on $[0,T]$. Let $\chi_{t}\in\R^{1+K}$ collect the first coordinates of the noise $(c(t)\Gamma_{t},Y^{1}_{t},\dots,Y^{K}_{t})$ of $Z_{t}$, so that $\Sigma_{t}=\E[\chi_{t}\chi_{t}^{\tp}]$. From $\de Y^{k}_{t}=-\gamma_{k}Y^{k}_{t}\de t+\de B_{t}$, $\de\Gamma_{t}=h(t)\sum_{k}\omega_{k}\de Y^{k}_{t}$, $c^{\prime}=\mu c$, and $ch=g$, we obtain the linear equation

$$\de\chi_{t}=F(t)\chi_{t}\de t+G(t)\de B^{(1)}_{t},\qquad\chi_{0}=0,$$

with the continuous coefficients

$$F(t)=\begin{pmatrix}\mu(t)&-g(t)\omega_{1}\gamma_{1}&\cdots&-g(t)\omega_{K}\gamma_{K}\\ 0&-\gamma_{1}&&\\ \vdots&&\ddots&\\ 0&&&-\gamma_{K}\end{pmatrix}\qquad\text{and}\qquad G(t)=\begin{pmatrix}g(t)\sum_{k}\omega_{k}\\ 1\\ \vdots\\ 1\end{pmatrix}.$$

Itô’s product rule gives $\de(\chi_{t}\chi_{t}^{\tp})=(F\chi_{t}\chi_{t}^{\tp}+\chi_{t}\chi_{t}^{\tp}F^{\tp}+GG^{\tp})(t)\de t+(G\chi_{t}^{\tp}+\chi_{t}G^{\tp})(t)\de B^{(1)}_{t}$. The stochastic integral has mean zero because its integrand is square integrable, so taking expectations yields the Lyapunov equation

$$\Sigma_{t}=\int_{0}^{t}\bigl(F(r)\Sigma_{r}+\Sigma_{r}F(r)^{\tp}+G(r)G(r)^{\tp}\bigr)\de r,\qquad t\in[0,T].$$

The integrand is bounded, so $\Sigma$ is continuous with $\Sigma_{0}=0$. Hence the integrand is continuous as well, and $\Sigma$ is continuously differentiable on $[0,T]$.

We now turn to the regularity of $v_{\mathrm{B}}$. For $t>0$, the block $\Sigma^{yy}_{t}$ is positive definite, and matrix inversion is smooth on the set of invertible matrices, so $t\mapsto(\Sigma^{yy}_{t})^{-1}$ is continuously differentiable on $(0,T]$. Moreover, $c$ is positive and continuously differentiable, since $c^{\prime}=\mu c$ with $\mu$ continuous. By (19), the function $v_{\mathrm{B}}$ is therefore continuously differentiable on $(0,T]$. Since $(\Sigma^{yy}_{t})^{-1}$ is positive definite, the subtracted term in (19) is nonnegative, and therefore

$$0\leq v_{\mathrm{B}}(t)\leq\frac{\Sigma^{xx}_{t}}{c(t)^{2}},\qquad t\in(0,T].$$

The right-hand side is the noise variance of the unbiased statistic $X_{t}/c(t)$ alone. As $\Sigma$ is continuous with $\Sigma_{0}=0$ and $c(0)=1$, it tends to zero as $t\downarrow 0$, so $v_{\mathrm{B}}$ is continuous also at $t=0$.

Finally, we show that $v_{\mathrm{B}}$ is absolutely continuous on $[0,T]$. As $v_{\mathrm{B}}$ is nondecreasing and continuously differentiable on $(0,T]$, its derivative is nonnegative there, and the fundamental theorem of calculus gives

$$v_{\mathrm{B}}(t)-v_{\mathrm{B}}(\eps)=\int_{\eps}^{t}v_{\mathrm{B}}^{\prime}(r)\de r,\qquad 0<\eps<t\leq T.$$

As $\eps\downarrow 0$, the left-hand side tends to $v_{\mathrm{B}}(t)$ by the continuity at zero, and the right-hand side tends to $\int_{0}^{t}v_{\mathrm{B}}^{\prime}(r)\de r$ by monotone convergence. Hence $v_{\mathrm{B}}^{\prime}$ is integrable on $(0,T]$ and $v_{\mathrm{B}}(t)=\int_{0}^{t}v_{\mathrm{B}}^{\prime}(r)\de r$ for every $t\in[0,T]$, that is, $v_{\mathrm{B}}$ is absolutely continuous on $[0,T]$ with $v_{\mathrm{B}}(0)=0$. This is the regularity required in Theorem 3.4 (ii), and the proof is complete.

The vector $\tilde{x}_{t}=c(t)m_{t}$, which is the network input of Corollary 3.6, is the network input used by GFDM. Moreover, by part (i), the law of $X_{t}$ given $(X_{0},Y_{t})$ is $\NormalDist(c(t)X_{0}+\eta_{t}\cdot Y_{t},c(t)^{2}v_{\mathrm{B}}(t)\IdMat_{d})$, so the target of the augmented score matching loss of [15] is

$$\nabla_{x}\log p_{t|0}\bigl(X_{t}\given Y_{t},X_{0}\bigr)=-\frac{\tilde{x}_{t}-c(t)X_{0}}{c(t)^{2}v_{\mathrm{B}}(t)}=\Lambda_{t},$$

and this loss is the loss $\mathbb{L}$ of Corollary 3.6 with constant weight and uniform time.

Whether Assumption 5 holds is decided by a conserved quantity of the augmented dynamics.

###### Proposition 5.3 (Degeneracy).

It holds that

$$\frac{X_{t}}{c(t)}-h(t)\sum_{k=1}^{K}\omega_{k}Y^{k}_{t}=X_{0}-\int_{0}^{t}h^{\prime}(r)\widehat{B}_{r}\de r,\qquad t\in[0,T].$$

- (i) If $h$ is constant on $[0,t_{0}]$ for some $t_{0}>0$, then $v_{\mathrm{B}}=0$ on $[0,t_{0}]$, and for $t\in[0,t_{0}]$ the data $X_{0}$ equal the left-hand side of (26), which is a linear function of the augmented state $Z_{t}$.

- (ii) Let $\mu=0$ and $g(t)=a\,e^{\lambda t}$ with $a,\lambda>0$ and $\lambda\notin\{\gamma_{1},\dots,\gamma_{K}\}$. Then, for every $t\in(0,T]$,

  $$v_{\mathrm{B}}(t)>0\qquad\text{if and only if}\qquad\sum_{k=1}^{K}\frac{\omega_{k}}{\lambda-\gamma_{k}}\neq 0.$$

  In particular, Assumption 5 holds if and only if this sum is nonzero.

###### Proof 5.4.

We first prove (26). Since $h$ is deterministic and continuously differentiable, Itô’s product rule gives

$$\Gamma_{t}=\int_{0}^{t}h(r)\de\widehat{B}_{r}=h(t)\widehat{B}_{t}-\int_{0}^{t}h^{\prime}(r)\widehat{B}_{r}\de r,$$

and (26) follows from $X_{t}/c(t)=X_{0}+\Gamma_{t}$ and $\widehat{B}_{t}=\sum_{k}\omega_{k}Y^{k}_{t}$.

We prove (i). If $h^{\prime}=0$ on $[0,t_{0}]$, then the right-hand side of (26) equals $X_{0}$ for $t\leq t_{0}$. Hence $X_{0}$ is an unbiased linear statistic of $Z_{t}$ without error, and $v_{\mathrm{B}}(t)=0$.

We prove (ii). Here $c\equiv 1$ and $h=g$. By Step 2 of the proof of Theorem 5.1, $v_{\mathrm{B}}(t)$ is the variance of the residual of $\Gamma^{(1)}_{t}$ after regression on $Y^{(1)}_{t}$, so $v_{\mathrm{B}}(t)=0$ if and only if $\Gamma^{(1)}_{t}$ lies in the span of the first coordinates $Y^{(1),1}_{t},\dots,Y^{(1),K}_{t}$ of $Y^{1}_{t},\dots,Y^{K}_{t}$. By (26), this is the case if and only if $J_{t}\defined\int_{0}^{t}h^{\prime}(r)\widehat{B}^{(1)}_{r}\de r$ lies in this span. We write $Y^{(1),k}_{r}=\int_{0}^{r}e^{-\gamma_{k}(r-u)}\de B^{(1)}_{u}$ and exchange the integrals, which is justified because the Wiener integral is an isometry from $\Lp^{2}(0,t)$ into $\Lp^{2}(\Prob)$ and hence commutes with the Bochner integral of the continuous $\Lp^{2}(\Prob)$-valued map $r\mapsto h^{\prime}(r)\widehat{B}^{(1)}_{r}$. With $h^{\prime}(r)=a\lambda e^{\lambda r}$, a direct calculation gives $J_{t}=\int_{0}^{t}\psi(u)\de B^{(1)}_{u}$ with

$$\psi(u)=\int_{u}^{t}a\lambda e^{\lambda r}\sum_{k=1}^{K}\omega_{k}e^{-\gamma_{k}(r-u)}\de r=a\lambda\sum_{k=1}^{K}\frac{\omega_{k}}{\lambda-\gamma_{k}}\bigl(e^{\lambda t}e^{-\gamma_{k}(t-u)}-e^{\lambda u}\bigr),\quad u\in[0,t].$$

The elements of the span are the integrals $\int_{0}^{t}\sum_{k}b_{k}e^{-\gamma_{k}(t-u)}\de B^{(1)}_{u}$ with $b\in\R^{K}$, so by the Itô isometry, $J_{t}$ lies in the span if and only if $\psi$ agrees almost everywhere on $[0,t]$ with a function $u\mapsto\sum_{k}b_{k}e^{\gamma_{k}u}$. Since $\lambda,\gamma_{1},\dots,\gamma_{K}$ are distinct, the functions $e^{\lambda u},e^{\gamma_{1}u},\dots,e^{\gamma_{K}u}$ are linearly independent on $[0,t]$. Hence $J_{t}$ lies in the span if and only if the coefficient $-a\lambda\sum_{k}\omega_{k}/(\lambda-\gamma_{k})$ of $e^{\lambda u}$ in $\psi$ vanishes, that is, as $a\lambda>0$, if and only if $\sum_{k}\omega_{k}/(\lambda-\gamma_{k})=0$.

For the variance-exploding choice of [15], $c\equiv 1$ and $g$ is exponential, so part (ii) decides Assumption 5 whenever $\lambda\notin\{\gamma_{1},\dots,\gamma_{K}\}$. For the variance-preserving choice, $h=\sqrt{\beta}/c$ is strictly increasing, so part (i) does not force degeneracy.

Under Assumption 5, the derivative of the schedule is explicit, and with it the diffusion coefficient of the Brownian twin.

###### Proposition 5.5 (Diffusion Coefficient of the Twin).

Suppose that Assumption 5 holds. Then, for $t\in(0,T]$,

$$v_{\mathrm{B}}^{\prime}(t)=\theta_{t}^{2}\qquad\text{with}\qquad\theta_{t}\defined\frac{1}{c(t)}\Bigl(g(t)\sum_{k=1}^{K}\omega_{k}-\sum_{k=1}^{K}\eta^{k}_{t}\Bigr),$$

and the Brownian model $X^{\mathrm{B}}$ with schedule $(c,v_{\mathrm{B}})$ solves

$$\de X^{\mathrm{B}}_{t}=\mu(t)X^{\mathrm{B}}_{t}\de t+c(t)\Abs{\theta_{t}}\de\widetilde{W}_{t}$$

for a Brownian motion $\widetilde{W}$.

###### Proof 5.6.

We compute the quadratic variation of the first coordinate of $e_{t}=m_{t}-X_{0}$ in two ways. Fix $\eps\in(0,T)$. By Step 2 of the proof of Theorem 5.1, we have $e_{t}=\Gamma_{t}-(\eta_{t}\cdot Y_{t})/c(t)$ for $t\in(0,T]$, and $t\mapsto\eta_{t}/c(t)$ is continuously differentiable on $(0,T]$. Using $\de\Gamma_{t}=h(t)\sum_{k}\omega_{k}(-\gamma_{k}Y^{k}_{t}\de t+\de B_{t})$, $\de Y^{k}_{t}=-\gamma_{k}Y^{k}_{t}\de t+\de B_{t}$, and Itô’s product rule, we see that $e$ is a continuous semimartingale on $[\eps,T]$ whose martingale part is

$$\int_{\eps}^{t}\Bigl(h(r)\sum_{k=1}^{K}\omega_{k}-\frac{1}{c(r)}\sum_{k=1}^{K}\eta^{k}_{r}\Bigr)\de B_{r}=\int_{\eps}^{t}\theta_{r}\de B_{r},\qquad t\in[\eps,T],$$

where we have used $h=g/c$. Hence

$$\bigl[e^{(1)}\bigr]_{t}-\bigl[e^{(1)}\bigr]_{\eps}=\int_{\eps}^{t}\theta_{r}^{2}\de r,\qquad t\in[\eps,T].$$

On the other hand, $m_{t}=m_{I_{t}}$ by Theorem 5.1 (ii), so by Theorem 3.4 (i), $e^{(1)}$ is a continuous centered Gaussian process with covariance $v_{\mathrm{B}}(t\wedge t^{\prime})$. The computation of the quadratic variation in the proof of Lemma A.4 uses only this covariance, and applied to the time reversal $s\mapsto e^{(1)}_{T-s}$ with $\rho(s)=v_{\mathrm{B}}(T-s)$, it gives

$$\bigl[e^{(1)}\bigr]_{t}-\bigl[e^{(1)}\bigr]_{\eps}=v_{\mathrm{B}}(t)-v_{\mathrm{B}}(\eps),\qquad t\in[\eps,T].$$

As $\theta$ is continuous on $(0,T]$ and $\eps$ is arbitrary, the two expressions yield $v_{\mathrm{B}}^{\prime}=\theta^{2}$ on $(0,T]$. Finally, the equation for $X^{\mathrm{B}}$ is (1) with $c\sqrt{v_{\mathrm{B}}^{\prime}}=c\Abs{\theta}$.

It remains to discuss the law from which the reverse-time dynamics is started. In practice, the law of the state at time $T$ is replaced by a centered Gaussian law, namely by the law $\NormalDist(0,\Sigma_{T}\otimes\IdMat_{d})$ of $Z_{T}$ given $X_{0}=0$ for the augmented state and by $\NormalDist(0,c(T)^{2}v_{\mathrm{B}}(T)\IdMat_{d})$ for the Brownian twin. We describe such a start by a change of measure whose density is a function of the state at time $T$. It changes the law of this state and leaves the conditional law of the path given this state unchanged, so the new measure is the law of the exact reverse-time dynamics started from the new law. The following result shows that the two Gaussian starts are the same approximation, so that GFDM and its Brownian twin generate the same distribution also in this case.

###### Proposition 5.7 (Gaussian Initial Law).

Suppose that Assumption 5 holds, let $X^{\mathrm{B}}$ be the Brownian diffusion model with schedule $(c,v_{\mathrm{B}})$, and let $\psi\defined\varphi_{v_{\mathrm{B}}(T)}/p_{v_{\mathrm{B}}(T)}$. Then the following hold.

- (i) The law $\NormalDist(0,\Sigma_{T}\otimes\IdMat_{d})$ is absolutely continuous with respect to the law of $Z_{T}$, and its density depends on the augmented state only through the statistic, namely

  $$\frac{\de\NormalDist(0,\Sigma_{T}\otimes\IdMat_{d})}{\de\Law(Z_{T})}(x,y)=\psi\Bigl(\frac{x-\eta_{T}\cdot y}{c(T)}\Bigr),\qquad(x,y)\in\R^{d}\times(\R^{d})^{K}.$$

  In particular, $\widetilde{\Prob}\defined\psi(m_{T})\,\Prob$ is a probability measure under which $Z_{T}\sim\NormalDist(0,\Sigma_{T}\otimes\IdMat_{d})$.

- (ii) Similarly, the measure $\widetilde{\Prob}^{\mathrm{B}}\defined\psi(X^{\mathrm{B}}_{T}/c(T))\,\Prob$ is a probability measure, and the state $X^{\mathrm{B}}_{T}$ of the twin has the law $\NormalDist(0,c(T)^{2}v_{\mathrm{B}}(T)\IdMat_{d})$ under it. Moreover, the processes

  $$\bigl(X_{0},(m_{t})_{t\in(0,T]}\bigr)\text{ under }\widetilde{\Prob}\qquad\text{and}\qquad\bigl(X_{0},(X^{\mathrm{B}}_{t}/c(t))_{t\in(0,T]}\bigr)\text{ under }\widetilde{\Prob}^{\mathrm{B}}$$

  have the same finite-dimensional distributions. In particular, the generated sample $X_{0}$ has the same law under both measures, which is given by

  $$\widetilde{\Prob}(X_{0}\in A)=\int_{\R^{d}}\pi_{v_{\mathrm{B}}(T),m}(A)\,\varphi_{v_{\mathrm{B}}(T)}(m)\de m$$

  for every Borel set $A\subseteq\R^{d}$.

###### Proof 5.8.

We write $v_{T}\defined v_{\mathrm{B}}(T)$ and $m(x,y)\defined(x-\eta_{T}\cdot y)/c(T)$, so that $m_{T}=m(Z_{T})$.

We prove (i). By Theorem 5.1 (i), the state $Z_{T}$ has the strictly positive density $p_{T}(x,y)=q_{T}(y)\,c(T)^{-d}\,p_{v_{T}}(m(x,y))$. The law $\NormalDist(0,\Sigma_{T}\otimes\IdMat_{d})$ is the law of the noise $(c(T)\Gamma_{T},Y_{T})$ of $Z_{T}$. By Step 2 of the proof of Theorem 5.1, we have $c(T)\Gamma_{T}=\eps_{T}+\eta_{T}\cdot Y_{T}$, where $\eps_{T}/c(T)\sim\NormalDist(0,v_{T}\IdMat_{d})$ is independent of $Y_{T}$. The change of variables used there therefore shows that $\NormalDist(0,\Sigma_{T}\otimes\IdMat_{d})$ has the density $q_{T}(y)\,c(T)^{-d}\,\varphi_{v_{T}}(m(x,y))$. The quotient of the two densities is $\psi(m(x,y))$, which proves the first claim, and the second claim follows from $m_{T}=m(Z_{T})$.

We prove (ii). Under $\Prob$, the random vector $X^{\mathrm{B}}_{T}/c(T)=X_{0}+W_{v_{T}}$ has the density $p_{v_{T}}$. Hence $\widetilde{\Prob}^{\mathrm{B}}$ is a probability measure under which this vector has the density $\psi\,p_{v_{T}}=\varphi_{v_{T}}$. By Theorem 5.1 (ii) and Theorem 3.4 (i), the processes $(X_{0},(m_{t})_{t\in(0,T]})$ and $(X_{0},(X^{\mathrm{B}}_{t}/c(t))_{t\in(0,T]})$ have the same finite-dimensional distributions under $\Prob$. Since the densities of $\widetilde{\Prob}$ and $\widetilde{\Prob}^{\mathrm{B}}$ are the same function $\psi$ of the values of these processes at time $T$, their finite-dimensional distributions coincide under the new measures as well. Finally, the conditional law of $X_{0}$ given $m_{T}$ under $\Prob$ is $\pi_{v_{T},m_{T}}$, and $m_{T}$ has the density $p_{v_{T}}$ by Theorem 5.1 (i). For every Borel set $A\subseteq\R^{d}$, we therefore obtain

$$\displaystyle\widetilde{\Prob}(X_{0}\in A)=\E\bigl[\psi(m_{T})\,\pi_{v_{T},m_{T}}(A)\bigr] \displaystyle=\int_{\R^{d}}\pi_{v_{T},m}(A)\,\psi(m)\,p_{v_{T}}(m)\de m$$

$$\displaystyle=\int_{\R^{d}}\pi_{v_{T},m}(A)\,\varphi_{v_{T}}(m)\de m,$$

and the proof is complete.

The proposition shows which noise level matters for the Gaussian start.

###### Remark 5.9.

The reverse-time dynamics of GFDM is started from the centered Gaussian law with covariance $\Sigma_{T}\otimes\IdMat_{d}$, that is, from the law of $Z_{T}$ given $X_{0}=0$. By Proposition 5.7, this replaces the true law $\pi\conv\NormalDist(0,v_{\mathrm{B}}(T)\IdMat_{d})$ of the statistic $m_{T}$ by $\NormalDist(0,v_{\mathrm{B}}(T)\IdMat_{d})$, exactly as the Gaussian start of the Brownian twin does. The quality of this approximation is therefore governed by $v_{\mathrm{B}}(T)$ relative to the spread of the data, and not by the marginal noise variance $\Sigma^{xx}_{T}/c(T)^{2}$ of $X_{T}/c(T)$. By Theorem 5.1 (iii), $v_{\mathrm{B}}(T)$ is the smaller of these two noise levels, and by (19) strictly so unless $\Sigma^{xy}_{T}=0$. Separately, by (26) the augmented state determines $X_{0}$ up to the error $\int_{0}^{T}h^{\prime}(r)\widehat{B}_{r}\de r$, and how small $v_{\mathrm{B}}(T)$ is depends on the speeds and weights.

## 6 Scope and Limitations of the Reduction

The reduction rests on three properties: The data enter linearly, the noise is Gaussian and independent of the data, and the loss or the cost depends on the path only through a linear statistic. In this section, we describe the situations in which one of these properties fails, so memory in the noise can change the problem itself and not only its schedule.

#### Discretization, Parametrization, and Optimization.

Our results concern continuous-time models, population losses, and exact scores. In this idealized setting, a fractional model and its Brownian twin share the schedule and, by Corollary 3.6, the regression problem solved in training. They also generate the same distribution, even when the reverse-time dynamics are started from a Gaussian law at time $T$; see Proposition 5.7 for GFDM, and note that the same argument applies to the model of Section 4, where the statistic at time $T$ is $X_{T}/c(T)$. In practice, the two models can still differ. The integrator of the augmented reverse-time equation and the integrator of (4) have different discretization errors, and the training dynamics can depend on the input representation. A fractional model and a conventional, non-twin Brownian model differ in addition in their schedules. The effective schedule $v$ is determined by the parameters of the noise and is none of the schedules commonly designed for Brownian models, and its noise level at time $T$ can be smaller than the marginal variance suggests (Remark 5.9). A comparison of a fractional model with the Brownian model with the effective schedule $v$ is therefore the natural control experiment for any reported effect of memory.

#### Riemann–Liouville Noise.

The Markovian approximation of Section 5 approximates the Riemann–Liouville process $\Gamma(H+\frac{1}{2})^{-1}\int_{0}^{t}(t-r)^{H-1/2}\de B_{r}$ and not the fractional Brownian motion of Section 4. If this process drives the forward equation (5), then the observations are still linear-Gaussian. Writing $G$ for the noise in units of the data, Proposition 3.2 and Theorem 3.4 (i) hence apply with

$$v(t)=\Var\bigl[G^{(1)}_{T}\given G^{(1)}_{u}-G^{(1)}_{T},\ u\in[t,T]\bigr],\qquad t\in(0,T],$$

and so does Theorem 3.4 (ii), provided that $v$ is positive on $(0,T]$ and absolutely continuous. The explicit formulas of Theorem 4.2, however, rely on the fact that the reversed increments of a fractional Brownian motion are again a fractional Brownian motion with a Volterra representation which generates the same filtration. Whether the reversed Riemann–Liouville process admits such a representation is left open.

## Appendix A Gaussian and Filtering Tools

This appendix collects the auxiliary results used in the proofs. The first one is classical; see, e.g., [9].

###### Lemma A.1 (Gaussian Hilbert Spaces).

Let $\mathcal{G}$ be a centered Gaussian family of real random variables, and let $\mathcal{H}$ be its closed linear span in $\Lp^{2}(\Prob)$.

- (i) The space $\mathcal{H}$ is a centered Gaussian family.

- (ii) If $\mathcal{H}_{1},\mathcal{H}_{2}\subseteq\mathcal{H}$ are orthogonal, then $\sigma(\mathcal{H}_{1})$ and $\sigma(\mathcal{H}_{2})$ are independent.

- (iii) If $P$ is the orthogonal projection onto a closed subspace $\mathcal{H}_{1}\subseteq\mathcal{H}$ and $\zeta\in\mathcal{H}$, then $\zeta-P\zeta$ is independent of $\sigma(\mathcal{H}_{1})$ and $\E[\zeta\given\sigma(\mathcal{H}_{1})]=P\zeta$.

The second result is the innovation argument of filtering theory; see, e.g., [12].

###### Lemma A.2 (Projection of Drifts).

Let $(\Filt_{s})_{s\in[0,S]}$ and $(\FiltAlt_{s})_{s\in[0,S]}$ be filtrations with $\Filt_{s}\subseteq\FiltAlt_{s}$, and let $\zeta$ be an $\Filt$-adapted process with

$$\zeta_{s}-\zeta_{0}=\int_{0}^{s}b_{r}\de r+A_{s},\qquad s\in[0,S],$$

where $b$ is $\FiltAlt$-progressively measurable with $\E\int_{0}^{S}\Abs{b_{r}}\de r<\infty$ and $A$ is a $\FiltAlt$-martingale. If $\hat{b}$ is an $\Filt$-progressively measurable process with $\hat{b}_{r}=\E[b_{r}\given\Filt_{r}]$ almost surely for almost every $r\in[0,S]$, then $\zeta_{s}-\zeta_{0}-\int_{0}^{s}\hat{b}_{r}\de r$, $s\in[0,S]$, is an $\Filt$-martingale.

###### Proof A.3.

The process $\hat{A}_{s}\defined\zeta_{s}-\zeta_{0}-\int_{0}^{s}\hat{b}_{r}\de r=A_{s}+\int_{0}^{s}(b_{r}-\hat{b}_{r})\de r$ is $\Filt$-adapted and, by Jensen’s inequality, integrable. For $s\leq s^{\prime}$ and $F\in\Filt_{s}\subseteq\FiltAlt_{s}$ we have $\E[(A_{s^{\prime}}-A_{s})\Ind{F}]=0$, and Fubini’s theorem gives

$$\E\Bigl[\Ind{F}\int_{s}^{s^{\prime}}(b_{r}-\hat{b}_{r})\de r\Bigr]=\int_{s}^{s^{\prime}}\E\bigl[\Ind{F}\bigl(b_{r}-\E[b_{r}\given\Filt_{r}]\bigr)\bigr]\de r=0,$$

because $F\in\Filt_{r}$ for $r\geq s$. Hence $\E[(\hat{A}_{s^{\prime}}-\hat{A}_{s})\Ind{F}]=0$, and the proof is complete.

The third result identifies the semimartingale decomposition of a time-changed Brownian motion run backwards in a filtration which may be larger than its own.

###### Lemma A.4 (Gaussian Bridges).

Let $\rho\colon[0,T]\to[0,\infty)$ be nonincreasing and absolutely continuous with $\rho>0$ on $[0,T)$ and $\rho(T)=0$. Let $\zeta$ be a continuous process in $\R^{d}$, adapted to a filtration $(\FiltAlt_{s})_{s\in[0,T]}$, whose coordinates are independent centered Gaussian processes with covariance $\Cov[\zeta^{(i)}_{s},\zeta^{(i)}_{s^{\prime}}]=\rho(s\vee s^{\prime})$, and suppose that

$$\E\bigl[\zeta_{s^{\prime}}\given\FiltAlt_{s}\bigr]=\frac{\rho(s^{\prime})}{\rho(s)}\,\zeta_{s},\qquad 0\leq s\leq s^{\prime}<T.$$

Then $\E\int_{0}^{T}\Abs{\rho^{\prime}(r)/\rho(r)}\Abs{\zeta_{r}}\de r\leq 2\sqrt{d\rho(0)}$, the quadratic covariations of $\zeta$ are given by $[\zeta^{(i)},\zeta^{(j)}]_{s}=\delta_{ij}(\rho(0)-\rho(s))$, and

$$A_{s}\defined\zeta_{s}-\zeta_{0}-\int_{0}^{s}\frac{\rho^{\prime}(r)}{\rho(r)}\,\zeta_{r}\de r,\qquad s\in[0,T],$$

is a continuous $\FiltAlt$-martingale with $\langle A^{(i)},A^{(j)}\rangle_{s}=\delta_{ij}(\rho(0)-\rho(s))$.

###### Proof A.5.

Since $\E\Abs{\zeta_{r}}\leq\sqrt{d\rho(r)}$ and $\sqrt{\rho}$ is absolutely continuous on $[0,T-\eps]$ for every $\eps>0$, the integral in the first claim is at most $\sqrt{d}\int_{0}^{T}(-\rho^{\prime}(r))\rho(r)^{-1/2}\de r=2\sqrt{d\rho(0)}$. For $0\leq s\leq s^{\prime}<T$, conditional Fubini and (27) give

$$\E\bigl[A_{s^{\prime}}-A_{s}\given\FiltAlt_{s}\bigr]=\frac{\zeta_{s}}{\rho(s)}\Bigl(\rho(s^{\prime})-\rho(s)-\int_{s}^{s^{\prime}}\rho^{\prime}(r)\de r\Bigr)=0,$$

and the martingale property extends to $s^{\prime}=T$, because $A_{s^{\prime}}\to A_{T}$ in $\Lp^{1}$ by the integrability just shown and by $\E\Abs{\zeta_{s^{\prime}}}^{2}=d\rho(s^{\prime})\to 0$. Since $\rho(s\vee s^{\prime})=\rho(s)\wedge\rho(s^{\prime})$, each coordinate of $\zeta$ has the covariance of $(W_{\rho(s)})_{s\in[0,T]}$ for a Brownian motion $W$, so its increments over disjoint intervals are independent with $\E[(\zeta^{(i)}_{s^{\prime}}-\zeta^{(i)}_{s})^{2}]=\rho(s)-\rho(s^{\prime})$ for $s\leq s^{\prime}$. For a partition of $[0,s]$, the sum of the squared increments of $\zeta^{(i)}$ thus has mean $\rho(0)-\rho(s)$ and a variance of at most $2(\rho(0)-\rho(s))$ times the largest increment of $\rho$ over the partition, and the sums of products of increments of two different coordinates are centered with a variance bounded in the same way. By the uniform continuity of $\rho$, this proves the claim on the quadratic covariations of $\zeta$, and $A$ has the same brackets, since $A-\zeta$ is continuous and of finite variation on $[0,s]$ for every $s<T$.

The last result of this appendix is used for the reverse-time dynamics of the path in Theorem 4.2 (iii). It describes the enlargement of a Brownian filtration by a Gaussian functional at time zero and is a special case of the classical results of [10].

###### Lemma A.6 (Initial Enlargement by a Gaussian Functional).

Let $W$ be a Brownian motion in $\R^{d}$ on $[0,T]$ with augmented natural filtration $\Filt^{W}$, let $k\in\Lp^{2}(0,T)$ with $\rho(s)\defined\int_{s}^{T}k(r)^{2}\de r>0$ for $s<T$, and let $U$ be a random vector independent of $W$. Set

$$\Phi\defined\int_{0}^{T}k(r)\de W_{r},\qquad R_{s}\defined\int_{s}^{T}k(r)\de W_{r},\qquad\FiltAlt_{s}\defined\sigma(U,\Phi)\vee\Filt^{W}_{s}.$$

Then $\int_{0}^{s}\Abs{k(r)}\,\E\Abs{R_{r}}/\rho(r)\de r<\infty$ for $s<T$, and

$$\beta_{s}\defined W_{s}-\int_{0}^{s}\frac{k(r)}{\rho(r)}\,R_{r}\de r,\qquad s\in[0,T),$$

is a $\FiltAlt$-Brownian motion.

###### Proof A.7.

We first show that $\beta$ is well defined. For $r\leq s<T$ we have $\E\Abs{R_{r}}\leq\sqrt{d\rho(r)}$ and $\rho(r)\geq\rho(s)>0$, so the integrability follows from $k\in\Lp^{2}(0,T)$. Since $R_{r}=\Phi-\int_{0}^{r}k\de W$ is continuous and $\FiltAlt$-adapted, so is $\beta$.

We next reduce the claim to the smaller filtration $\FiltAlt^{\prime}_{s}\defined\sigma(\Phi)\vee\Filt^{W}_{s}$. The random vector $U$ is independent of $(\beta,\Phi,W)$, so an increment of $\beta$ that is independent of $\FiltAlt^{\prime}_{s}$ is also independent of $\FiltAlt_{s}=\sigma(U)\vee\FiltAlt^{\prime}_{s}$.

Fix $s\leq s^{\prime}<T$ and a coordinate $i$. The increment $\beta^{(i)}_{s^{\prime}}-\beta^{(i)}_{s}$ is an $\Lp^{2}$-limit of linear combinations of values of $W$, so it lies, together with $\Phi$ and $(W_{q})_{q\leq s}$, in the Gaussian space of $W$. It is uncorrelated with $W_{q}$ for $q\leq s$, because $W_{s^{\prime}}-W_{s}$ and $R_{r}$, $r\geq s$, are. It is also uncorrelated with $\Phi^{(j)}$ for $j\neq i$, since different coordinates are independent. The key step is the covariance with $\Phi^{(i)}$. Since $\Cov[W^{(i)}_{s^{\prime}}-W^{(i)}_{s},\Phi^{(i)}]=\int_{s}^{s^{\prime}}k(r)\de r$ and $\Cov[R^{(i)}_{r},\Phi^{(i)}]=\rho(r)$, we obtain

$$\Cov\bigl[\beta^{(i)}_{s^{\prime}}-\beta^{(i)}_{s},\Phi^{(i)}\bigr]=\int_{s}^{s^{\prime}}k(r)\de r-\int_{s}^{s^{\prime}}\frac{k(r)}{\rho(r)}\,\rho(r)\de r=0.$$

Each coordinate of the increment is thus orthogonal to $\Phi$ and to $(W_{q})_{q\leq s}$, and Lemma A.1 (ii) shows that the increment is independent of $\FiltAlt^{\prime}_{s}$.

Hence $\beta$ is a continuous $\FiltAlt$-martingale on $[0,s^{\prime}]$ for every $s^{\prime}<T$. Since $\beta-W$ is continuous and of finite variation on $[0,s^{\prime}]$, we have $\langle\beta^{(i)},\beta^{(j)}\rangle_{s}=\langle W^{(i)},W^{(j)}\rangle_{s}=\delta_{ij}s$, and Lévy’s characterization shows that $\beta$ is a $\FiltAlt$-Brownian motion on $[0,T)$.

## Appendix B The Molchan–Golosov Kernel

We record the kernel of Lemma 4.1, following [18, Section 5.1.3]. For $H>\frac{1}{2}$ and $0<r<t$, it is given by

$$K_{H}(t,r)=c_{H}r^{\frac{1}{2}-H}\int_{r}^{t}(u-r)^{H-\frac{3}{2}}u^{H-\frac{1}{2}}\de u,\qquad c_{H}\defined\Bigl(\frac{H(2H-1)}{\mathrm{B}(2-2H,H-\frac{1}{2})}\Bigr)^{1/2},$$

and for $H<\frac{1}{2}$ and $0<r<t$ by

$$\displaystyle K_{H}(t,r) \displaystyle=c_{H}\Bigl[\Bigl(\frac{t}{r}\Bigr)^{H-\frac{1}{2}}(t-r)^{H-\frac{1}{2}}-\bigl(H-\tfrac{1}{2}\bigr)r^{\frac{1}{2}-H}\int_{r}^{t}u^{H-\frac{3}{2}}(u-r)^{H-\frac{1}{2}}\de u\Bigr],$$

$$\displaystyle c_{H} \displaystyle\defined\Bigl(\frac{2H}{(1-2H)\,\mathrm{B}(1-2H,H+\frac{1}{2})}\Bigr)^{1/2},$$

where $\mathrm{B}$ is the Beta function. For $H=\frac{1}{2}$, the kernel is $K_{H}\equiv 1$. We set $c^{\prime}_{H}\defined c_{H}/(H-\frac{1}{2})$ for $H>\frac{1}{2}$, $c^{\prime}_{H}\defined c_{H}$ for $H<\frac{1}{2}$, and $c^{\prime}_{H}\defined 1$ for $H=\frac{1}{2}$.

###### Lemma B.1 (Properties of the Kernel).

Let $H\in(0,1)$. Then the following hold.

- (i) The kernel is positive, that is, $K_{H}(t,r)>0$ for $0<r<t$.

- (ii) For every $\delta\in(0,T)$ there is a constant $C$ such that $K_{H}(u,r)\leq C(u-r)^{H-\frac{1}{2}}$ for $\delta\leq r<u\leq T$.

- (iii) For every $t>0$, it holds that $K_{H}(t,r)/(t-r)^{H-\frac{1}{2}}\to c^{\prime}_{H}$ as $r\uparrow t$.

- (iv) The constant $c^{\prime}_{H}$ satisfies $(c^{\prime}_{H})^{2}/(2H)=\Gamma(\frac{3}{2}-H)/(\Gamma(H+\frac{1}{2})\Gamma(2-2H))$.

###### Proof B.2.

For $H=\frac{1}{2}$, all statements are trivial, so let $H\neq\frac{1}{2}$.

We first treat the case $H>\frac{1}{2}$. Let $\delta\leq r<u\leq T$. In the integral defining $K_{H}(u,r)$, the variable of integration $q$ satisfies $r\leq q\leq u$, hence $r^{H-1/2}\leq q^{H-1/2}\leq u^{H-1/2}$. Moreover, we have $\int_{r}^{u}(q-r)^{H-3/2}\de q=(u-r)^{H-1/2}/(H-\frac{1}{2})$. This yields the two-sided bound

$$c^{\prime}_{H}(u-r)^{H-\frac{1}{2}}\leq K_{H}(u,r)\leq c^{\prime}_{H}\Bigl(\frac{u}{r}\Bigr)^{H-\frac{1}{2}}(u-r)^{H-\frac{1}{2}}.$$

The lower bound gives (i), and the upper bound gives (ii) with $C=c^{\prime}_{H}(T/\delta)^{H-1/2}$. Since $(u/r)^{H-1/2}\to 1$ as $r\uparrow u$, the two bounds together give (iii).

We now treat the case $H<\frac{1}{2}$. Both terms in the bracket are positive, since $(t/r)^{H-1/2}>0$ and $-(H-\frac{1}{2})>0$, which gives (i). Let $\delta\leq r<u\leq T$. The first term in the bracket is at most $(u-r)^{H-1/2}$, because $(u/r)^{H-1/2}\leq 1$. In the second term, we use $q^{H-3/2}\leq r^{H-3/2}$ for $q\geq r$, which shows that this term is at most

$$\bigl(\tfrac{1}{2}-H\bigr)\,r^{\frac{1}{2}-H}r^{H-\frac{3}{2}}\,\frac{(u-r)^{H+\frac{1}{2}}}{H+\frac{1}{2}}\leq\delta^{-1}(u-r)^{H+\frac{1}{2}}\leq\delta^{-1}T(u-r)^{H-\frac{1}{2}}.$$

This gives (ii) with $C=c_{H}(1+T/\delta)$. Moreover, as $r\uparrow u$, the first term divided by $(u-r)^{H-1/2}$ equals $(u/r)^{H-1/2}\to 1$, while the second term divided by $(u-r)^{H-1/2}$ is at most $\delta^{-1}(u-r)\to 0$. Since $c^{\prime}_{H}=c_{H}$ in this case, this gives (iii).

Finally, (iv) follows by a direct calculation from the definitions of $c_{H}$ and $c^{\prime}_{H}$. It uses the relation $\mathrm{B}(a,b)=\Gamma(a)\Gamma(b)/\Gamma(a+b)$ and the functional equation $x\Gamma(x)=\Gamma(x+1)$, the latter with $x=H-\frac{1}{2}$ for $H>\frac{1}{2}$ and with $x=1-2H$ for $H<\frac{1}{2}$.
