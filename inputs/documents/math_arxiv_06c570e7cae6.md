---
url: https://arxiv.org/abs/2611.02020v1
published: 2026-11-01T16:07:56+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# Reverse Transportation and Harnack Inequalities for Underdamped Langevin in the Non-convex Setting

We establish a dimension-free long-time reverse transportation, respectively Harnack inequality for the underdamped Langevin dynamics with non-convex potential. Specifically, we prove that for any two initial points $z,z^{\prime}$ and $P_{t}$ the underdamped Langevin semigroup, it holds

$$\mathrm{KL}(\delta_{z}P_{t}|\delta_{z^{\prime}}P_{t})\leq C\mathrm{e}^{-\chi t}|z-z^{\prime}|(\mathcal{R}\vee|z-z^{\prime}|)$$

for all $t>\delta$ where $\delta>0$ is arbitrarily small and $C=C(\delta),\mathcal{R},\chi>0$ are dimension free constants. In particular, our proof extends recent results which are restricted to either the convex underdamped or the non-convex but overdamped setting.

## 1 Introduction

In this article we are interested in the underdamped Langevin stochastic differential equation (SDE), that is, the stochastic process $Z_{t}=(X_{t},V_{t})$ satisfying

$$\begin{cases}\mathrm{d}X_{t}=&V_{t}\mathrm{d}t\\ \mathrm{d}V_{t}=&\{-\gamma V_{t}-\nabla U(X_{t})\}\mathrm{d}t+\sqrt{2\gamma}\mathrm{d}W_{t}\end{cases}$$

with Brownian motion $(W_{t})_{t}$, a friction parameter $\gamma>0$ and a potential $U:\mathbb{R}^{d}\rightarrow\mathbb{R}$. Specifically, for possibly non-convex $U$ we derive a *reverse transportation inequality* for ULD. That is, denoting the semigroup induced by ULD as $P_{t}$, we prove the existence of dimension-free constants $C,\chi,R>0$ such that

$$\displaystyle\mathrm{KL}(\delta_{z}P_{t}|\delta_{z^{\prime}}P_{t})\leq C\mathrm{e}^{-\chi t}|z-z^{\prime}|(\mathcal{R}\vee|z-z^{\prime}|),$$

where $\mathrm{KL}$ denotes the Kullback–Leibler divergence. We may represent $\delta_{z}P_{t}$ and $\delta_{z^{\prime}}P_{t}$ as the laws of $Z_{t}$ respectively $Z^{\prime}_{t}$ which solve ULD with initial condition $Z_{0}=z$ , $Z^{\prime}_{0}=z^{\prime}$ and $z,z^{\prime}\in\mathbb{R}^{2d}$, that is,

$$\displaystyle\begin{cases}\mathrm{d}X_{t}&=V_{t}\mathrm{d}t\\ \mathrm{d}V_{t}&=\{-\gamma V_{t}-\nabla U(X_{t})\}\mathrm{d}t+\sqrt{2\gamma}\mathrm{d}W_{t},\\ (X_{0},V_{0})&=z\end{cases}$$

$$\displaystyle\begin{cases}\mathrm{d}X^{\prime}_{t}&=V^{\prime}_{t}\mathrm{d}t\\ \mathrm{d}V^{\prime}_{t}&=\{-\gamma V^{\prime}_{t}-\nabla U(X^{\prime}_{t})\}\mathrm{d}t+\sqrt{2\gamma}\mathrm{d}W_{t}\\ (X^{\prime}_{0},V^{\prime}_{0})&=z^{\prime}.\end{cases}$$

Moreover, 2 is equivalent to a log-Harnack inequality, that is, for any sufficiently well-behaved $f:\mathbb{R}^{2d}\rightarrow(0,\infty)$

$$P_{t}(\log f)(z)\leq\log P_{t}f(z^{\prime})+C\mathrm{e}^{-\chi t}|z-z^{\prime}|(R\vee|z-z^{\prime}|).$$

We refer to section 4.6 for a short proof via Donsker-Varadhan variational formula.

A main obstruction in proving 2 is the fact that the initial distributions $\delta_{z},\delta_{z^{\prime}}$ are mutually singular whenever $z\neq z^{\prime}$ prohibiting many arguments based on a direct application of Girsanov’s theorem to compare the two SDEsin 3.

As a remedy, one may consider coupling techniques using a third auxiliary process, a technique referred to as *shifted Girsanov*, cf. (Lu and Wang, 2026; Altschuler and Chewi, 2025; Altschuler et al., 2026; Arnaudon et al., 2006). More specifically, we consider an auxiliary bridge process $(Z^{{}^{\text{aux}}}_{t})_{t}$ interpolating between $z^{\prime}$ and $Z_{T}$, i.e., $Z^{{}^{\text{aux}}}_{0}=z^{\prime}$ and $Z^{{}^{\text{aux}}}_{T}=Z_{T}$ at a prescribed time $T>0$. This allows us to write, $\mathrm{KL}(Z_{T}\mid Z_{T}^{\prime})=\mathrm{KL}(Z^{{}^{\text{aux}}}_{T}\mid Z_{T}^{\prime})$. By designing the process $(Z^{{}^{\text{aux}}}_{t})_{t}$ appropriately, we can ensure that the path measures of $(Z^{{}^{\text{aux}}}_{t})_{t}$ and $(Z_{t}^{\prime})_{t}$ are, indeed, mutually absolutely continuous hence allowing to estimate $\mathrm{KL}(Z^{{}^{\text{aux}}}_{T}\mid Z_{T}^{\prime})$ using Girsanov.

## 2 Related Work and Contributions

#### Underdamped Langevin

Due to its accelerating properties there is a vast literature on underdamped Langevin dynamics. The main technical difficulty of underdamped Langevin is the degeneracy of the Brownian motion, which led to Villani’s development of hypocoercivity (Villani, 2006). In the machine learning community the research on underdamped Langevin was largely incited by (Cheng et al., 2018). For works considering the convex setting and synchronous coupling, see (Dalalyan and Riou-Durand, 2018; Cheng et al., 2018; Leimkuhler et al., 2024). In the non-convex setting, reflection coupling with carefully designed distance functions has been fruitfully used to derive contraction results in Wasserstein distances (Schuh, 2024; Eberle et al., 2019; Eberle and Lörler, 2026). Furthermore, there is a vast literature on different discretizations of underdamped Langevin dynamics. Most notably, its structure is amenable to splitting methods where individual components of the drift are integrated alternatingly (Leimkuhler and Matthews, 2012; Leimkuhler et al., 2024). A discretization scheme that has been particularly successful is the randomized midpoint scheme (Altschuler et al., 2026; Shen and Lee, 2019). Of all the cited works, the most closely related is undoubtedly (Altschuler et al., 2026). There the authors employ the shifted Girsanov argument that is also used in the present article and leads to improved scaling in the condition number $\kappa$.

#### Shifted Girsanov and reverse-Transport- and Harnack Inequalities

Dimension-free Harnack inequalities were first shown for heat semigroups on manifolds via semigroup methods in (Wang, 1997) and afterward via coupling techniques in (Arnaudon et al., 2006). By now there is an extensive body of literature regarding Harnack inequalities and their applications and we refer to (Wang, 2010a; Wang, 2013; Wang, 2010b; Wang and Yuan, 2011) for some overviews. In fact, (Arnaudon et al., 2006) is the work pioneering the idea of using a third auxiliary process together with Girsanov’s theorem to derive Harnack type inequalities. More recently, the works of (Altschuler and Chewi, 2025) and (Altschuler et al., 2026) used a shifted Girsanov arguments to establish reverse transport inequalities for the overdamped and underdamped Langevin dynamics. In (Lu and Wang, 2026) the techniques from (Altschuler et al., 2026) are applied to the overdamped Langevin diffusion in the non-logconcave setting. Finally, (Guillin and Wang, 2012) derived reverse transportation inequalities for the underdamped Langevin diffusion via a chain of implications (cf. (Wang, 2013, Section 1.3)). However, in contrast to our results, their bounds do not converge to $0$ as $T\rightarrow\infty$.

#### Contributions

As mentioned above, our work can be seen as an extension of some of the results in (Altschuler et al., 2026; Lu and Wang, 2026). In particular, (Altschuler et al., 2026) provide a corresponding convergence result only for convex potentials and (Lu and Wang, 2026) for non-convex potentials but for the overdamped Langevin dynamics. Conversely the results in the present article cover the non-convex and underdamped setting. It should be mentioned, however, that (Altschuler et al., 2026; Lu and Wang, 2026) provide additional results in other contexts. In particular, in (Altschuler et al., 2026) the authors also consider the discrete setting and in (Lu and Wang, 2026) results are also obtained for the, more general, Rényi divergence.

## 3 Notation and Assumptions

#### Notation

Throughout $x$ will be used for the position variable, $v$ for the velocity, and $z=(x,v)$ for the position-velocity pair and we note that several different variations of these symbols will appear ($x$, $X$, $X^{\prime}$, $X^{{}^{\text{aux}}}$ etc.). The set of probability measures on $\mathbb{R}^{d}$ is denoted as $\mathcal{P}(\mathbb{R}^{d})$. We write $\mu\ll\nu$ when $\mu$ is absolutely continuous w.r.t. $\nu$, and with $\frac{\mathrm{d}\mu}{\mathrm{d}\nu}$ for the Radon-Nikodym derivative of $\mu$ w.r.t. $\nu$. We define the Kullback-Leibler divergence as

$$\displaystyle\mathrm{KL}:\mathcal{P}(\mathbb{R}^{d})\times\mathcal{P}(\mathbb{R}^{d}) \displaystyle\rightarrow[0,\infty]$$

$$\displaystyle(\mu,\nu) \displaystyle\mapsto\mathrm{KL}(\mu|\nu)=\begin{cases}\int\log(\frac{\mathrm{d}\mu}{\mathrm{d}\nu})\frac{\mathrm{d}\mu}{\mathrm{d}\nu}\,\mathrm{d}\nu\quad&\text{if \(\mu\ll\nu\)}\\ \infty\quad&\text{else.}\end{cases}$$

We will denote for simplicity for two random variables $X,Y$

$$\mathrm{KL}(X|Y)\coloneqq\mathrm{KL}(\law(X)|\law(Y)).$$

The symbol $\tilde{\mathcal{O}}$ is used to denote complexity results omitting logarithmic factors.

Our main assumptions about the potential $U$ are $L$-smoothness and strong convexity outside a ball:

###### Assumption 3.1.

The potential $U\in C^{2}(\mathbb{R}^{d})$ and there exist $L,m,R>0$ such that we have

$$\displaystyle LI\succeq\nabla^{2}U(x)\succeq \displaystyle-LI,\quad x\in\mathbb{R}^{d}$$

$$\displaystyle\nabla^{2}U(x)\succeq \displaystyle mI,\quad|x|\geq R.$$

## 4 Proof of the main result

### 4.1 Set-up

To prove the above stated reverse transportation inequality we rely on the *shifted composition* principle introduced in (Arnaudon et al., 2006) and recently *rediscovered* in (Altschuler and Chewi, 2025; Altschuler et al., 2026). We explain and motivate the approach in the following.

Our goal is to bound the $\mathrm{KL}$ divergence between the law of two solutions of ULD initialized at $z_{0},z^{\prime}_{0}\in\mathbb{R}^{2d}$, respectively

$$\displaystyle\begin{cases}\mathrm{d}X_{t}&=V_{t}\mathrm{d}t\\ \mathrm{d}V_{t}&=\{-\gamma V_{t}-\nabla U(X_{t})\}\,\mathrm{d}t+\sqrt{2\gamma}\mathrm{d}W_{t}\\ Z_{0}=z_{0}\end{cases}$$

$$\displaystyle\begin{cases}\mathrm{d}X_{t}^{\prime}&=V^{\prime}_{t}\mathrm{d}t\\ \mathrm{d}V_{t}^{\prime}&=\{-\gamma V_{t}^{\prime}-\nabla U(X_{t}^{\prime})\}\,\mathrm{d}t+\sqrt{2\gamma}\mathrm{d}W_{t}\\ Z^{\prime}_{0}=z_{0}^{\prime}.\end{cases}$$

Recall, however, that a naïve application of Girsanov’s theorem to these processes as-is will not lead to meaningful bounds as the different initializations render the respective path measures mutually singular. As a remedy, we introduce a deliberately designed interpolating auxiliary process $Z^{{}^{\text{aux}}}$ which satisfies on one hand $Z^{{}^{\text{aux}}}_{0}=z^{\prime}_{0}$ so that we may apply Girsanov’s theorem to compare $Z^{{}^{\text{aux}}}$ and $Z^{\prime}$. On the other hand, we design $Z^{{}^{\text{aux}}}$ such that at a finite time $T>0$ it holds $\law(Z^{{}^{\text{aux}}}_{T})=\law(Z_{T})$ which implies $\mathrm{KL}(Z_{T}|Z^{\prime}_{T})=\mathrm{KL}(Z^{{}^{\text{aux}}}_{T}|Z^{\prime}_{T})$. In other words, the process $Z^{{}^{\text{aux}}}$ constitutes a bridge from $Z^{\prime}_{0}$ to $Z_{T}$. Let us now make this construction more concrete:

For $z_{0},z_{0}^{\prime}\in\mathbb{R}^{2d}$ we define the coupled SDE,

$$\displaystyle\begin{cases}\mathrm{d}X_{t}&=V_{t}\mathrm{d}t\\ \mathrm{d}V_{t}&=\{-\gamma V_{t}-\nabla U(X_{t})\}\,\mathrm{d}t+\sqrt{2\gamma}\mathrm{d}W_{t}\\ \mathrm{d}X_{t}^{{{}^{\text{aux}}}}&=V_{t}^{{{}^{\text{aux}}}}\mathrm{d}t\\ \mathrm{d}V_{t}^{{{}^{\text{aux}}}}&=\begin{aligned} &\{-\gamma V_{t}^{{{}^{\text{aux}}}}-\nabla U(X^{{}^{\text{aux}}}_{t})\\ &+\eta_{t}^{x}(X_{t}-X_{t}^{{{}^{\text{aux}}}})+\eta_{t}^{v}(V_{t}-V_{t}^{{{}^{\text{aux}}}})\}\mathrm{d}t+\sqrt{2\gamma}\,\mathrm{d}\bar{W}_{t}.\end{aligned}\\ Z_{0}&=z_{0}\\ Z_{0}^{{}^{\text{aux}}}&=z_{0}^{\prime}\\ \end{cases}$$

where $(W_{t})_{t}$ and $(\bar{W}_{t})_{t}$ are two Brownian motions coupled in a deliberate way, which will be explained below. Crucially, the shift parameters $\eta^{v}_{t}$, $\eta^{x}_{t}$ will be chosen to satisfy $\eta^{v}_{t},\eta^{x}_{t}\rightarrow\infty$ as $t\rightarrow T$ ensuring that $Z^{{}^{\text{aux}}}_{T}=Z_{T}$ at a finite time $T$. In addition, we have a second solution of ULD initialized at $z_{0}^{\prime}$

$$\displaystyle\begin{cases}\mathrm{d}X_{t}^{\prime}&=V_{t}^{\prime}\mathrm{d}t\\ \mathrm{d}V_{t}^{\prime}&=\begin{aligned} &\{-\gamma V_{t}^{\prime}-\nabla U(X_{t}^{\prime})\}\mathrm{d}t+\sqrt{2\gamma}\,\mathrm{d}W_{t}^{\prime}.\end{aligned}\\ Z^{\prime}_{0}&=z_{0}^{\prime}\end{cases}$$

where we note that, technically, 10 is not defined on the same probability space as AUX (see appendix A for details). Applying Girsanov’s theorem to compare $Z^{{{}^{\text{aux}}}}$ with $Z^{\prime}$ then yields

$$\displaystyle\mathrm{KL}(Z_{T}|Z_{T}^{\prime})=\mathrm{KL}(Z^{{{}^{\text{aux}}}}_{T}|Z^{\prime}_{T}) \displaystyle\leq\mathrm{KL}((Z^{{{}^{\text{aux}}}}_{t})_{t\in[0,T]}|(Z^{\prime}_{t})_{t\in[0,T]})$$

$$\displaystyle=\frac{1}{4\gamma}\int_{0}^{T}\mathbb{E}[|\eta_{t}^{x}(X_{t}-X_{t}^{{{}^{\text{aux}}}})+\eta_{t}^{v}(V_{t}-V_{t}^{{{}^{\text{aux}}}})|^{2}]\mathrm{d}t$$

where we used the hitting condition $\law(Z^{{}^{\text{aux}}}_{T})=\law(Z_{T})$ and the data processing inequality. To now obtain the desired bounds, 2 respectively 4, it remains to estimate the above integral.

#### Proof outline

The proof consists of the following steps:

1.  Inspired by (Lu and Wang, 2026) we define a time $\hat{t}\in[0,T]$ at which a *regime transition* happens. For $t\geq\hat{t}$ we will choose $\eta^{x}_{t},\eta^{v}_{t}\gg 0$. In this regime the shifts are strong, and a synchronous coupling, that is, $\mathrm{d}W_{t}=\mathrm{d}\bar{W}_{t}$ in AUX is sufficient to show contraction and prove the hitting condition $Z^{{}^{\text{aux}}}_{T}=Z_{T}$.

2.  Conversely, for $t<\hat{t}$ we set $\eta^{x}_{t}=\eta^{v}_{t}=0$. In this regime, $Z^{{}^{\text{aux}}}_{t}$ and $Z_{t}$ are two conventional ULD processes. Thus, we employ a reflection coupling for $W_{t}$ and $\bar{W}_{t}$ (cf. (Eberle et al., 2019; Schuh, 2024)) which allows us to derive contraction in a deliberately designed distance without any shifts.

3.  The result follows by concatenating the bounds in the two regimes.

The remainder of the article contains the proof details.

### 4.2 Coupling construction

It is well-known in the literature that purely synchronous coupling is unsuitable to derive contraction results for ULD in the non-convex setting (cf. (Eberle et al., 2019)). Thus, we rely on a combination of synchronous and reflection coupling. More precisely, building on (Eberle et al., 2019; Schuh, 2024) we first introduce new coordinates. Specifically, let us denote

$$P_{t}=X_{t}+\gamma^{-1}V_{t}$$

and analogously for the auxiliary process. Then ULD reads as

$$\begin{cases}\mathrm{d}X_{t}=&-\gamma X_{t}\mathrm{d}t+\gamma P_{t}\mathrm{d}t\\ \mathrm{d}P_{t}=&-\gamma^{-1}\nabla U(X_{t})\mathrm{d}t+\sqrt{2\gamma^{-1}}\mathrm{d}W_{t}.\end{cases}$$

Now we define the processes $(W_{t})_{t}$ and $(\bar{W}_{t})_{t}$ in AUX using a combination of synchronous and reflection coupling as

$$\displaystyle W_{t} \displaystyle=\int_{0}^{t}\mathrm{rc}(Z_{s},Z_{s}^{{}^{\text{aux}}})\mathrm{d}W_{s}^{\mathrm{rc}}+\int_{0}^{t}\mathrm{sc}(Z_{s},Z_{s}^{{}^{\text{aux}}})\mathrm{d}W_{s}^{\mathrm{sc}},$$

$$\displaystyle\bar{W}_{t} \displaystyle=\begin{cases}\int_{0}^{t}\mathrm{rc}(Z_{s},Z_{s}^{{}^{\text{aux}}})R_{s}\mathrm{d}W_{s}^{\mathrm{rc}}+\int_{0}^{t}\mathrm{sc}(Z_{s},Z_{s}^{{}^{\text{aux}}})\mathrm{d}W_{s}^{\mathrm{sc}}\quad\text{for \(t<\hat{t}\)}\\ W_{t}-W_{\hat{t}}+\bar{W}_{\hat{t}}\quad\text{for \(t\geq\hat{t}\)}\end{cases}$$

with $(W^{\mathrm{rc}}_{t})_{t}$, $(W^{\mathrm{sc}}_{t})_{t}$ two independent Brownian motions and the reflector $R_{s}=(I-2e_{s}e_{s}^{\top})$ with $e_{t}=Q_{t}/|Q_{t}|$ and $Q_{t}=P_{t}-P^{{}^{\text{aux}}}_{t}$. The two smooth cut-off functions $\mathrm{sc},\mathrm{rc}:\mathbb{R}^{2d}\times\mathbb{R}^{2d}\rightarrow[0,1]$ satisfy $\mathrm{sc}^{2}+\mathrm{rc}^{2}=1$. One may then check that $W_{t}$ and $\bar{W}_{t}$ are, indeed, Brownian motions by Levy’s characterization (Karatzas and Shreve, 2014, Theorem 3.16). While for $t>\hat{t}$ we have standard synchronous coupling, the construction for $t<\hat{t}$ is exactly the one from (Schuh, 2024) and we refer to this work for the details and limit ourselves to a high-level explanation here.

Essentially, the coupling should be synchronous whenever $Q_{t}=0$ or $Z_{t}-Z^{{}^{\text{aux}}}_{t}$ is large. The reason therefore is that in the first case, $P_{t}=P^{{}^{\text{aux}}}_{t}$ and thus the first equation in 13 yields a contraction also in the $X$-component. In the second case, on the other hand, the convexity outside a ball of $U$ provides contraction with synchronous coupling. Thus, the reflection coupling is active only in the intermediate regime, where $Z_{t}-Z^{{}^{\text{aux}}}_{t}$ is small but not zero.

### 4.3 Contraction for $t>\hat{t}$

We begin by investigating the regime $t>\hat{t}$. In this setting, we define a slightly different twisted coordinate system than 12. Specifically, we set

$$\displaystyle\begin{bmatrix}X_{t}\\ \bar{P}_{t}\end{bmatrix}\coloneqq\begin{bmatrix}X_{t}\\ X_{t}+\frac{2}{\gamma_{t}}V_{t}\end{bmatrix}=A_{t}\begin{bmatrix}X_{t}\\ V_{t}\end{bmatrix},\quad A_{t}\coloneqq\begin{bmatrix}1&0\\ 1&\frac{2}{\gamma_{t}}\end{bmatrix},\quad\gamma_{t}=\gamma+\eta^{v}_{t}.$$

The definition of the time-dependent friction parameter $\gamma_{t}=\gamma+\eta^{v}_{t}$ follows naturally from collecting the $V^{{}^{\text{aux}}}_{t}$-terms in AUX. Note that $\bar{P}$ differs from $P$ by the factor $2$ in the bottom right entry of $A_{t}$. Moreover, we introduce the notation

$$D_{t}\coloneqq\begin{bmatrix}X_{t}-X_{t}^{{}^{\text{aux}}}\\ V_{t}-V^{{}^{\text{aux}}}_{t}\end{bmatrix},\quad T_{t}\coloneqq A_{t}D_{t}$$

for the difference processes in regular and twisted coordinates. Next, we fix the precise definition of the shift parameters.

###### Definition 4.1 (Shift parameters).

We define the shift parameters for $c_{0}>0$, as

$$\eta^{v}_{t}=\bm{1}_{t\geq\hat{t}}\frac{c_{0}\omega}{\mathrm{e}^{\omega(T-t)}-1},\quad\eta^{x}_{t}=\frac{\gamma_{t}\eta^{v}_{t}}{2}$$

where

$$\omega=\begin{cases}-\frac{L}{3\gamma}\quad&\text{if \(\gamma\geq\sqrt{32L}\) (high friction)}\\ -\frac{\sqrt{L}}{3}\quad&\text{if \(\gamma<\sqrt{32L}\) (low friction)}\end{cases}$$

Note that, indeed, $\eta^{v}_{t},\eta^{x}_{t}\rightarrow\infty$ as $t\rightarrow T$. The following result is shown in (Altschuler et al., 2026). We include the proof for completeness.

###### Lemma 4.1.

There exist absolute constants $c^{\prime},c_{0}>0$ such that for any $s,t\in[\hat{t},T]$, $s<t$ it holds

$$\mathbb{E}[|T_{t}|^{2}]\leq\bigg(\frac{1-\mathrm{e}^{-\omega(T-t)}}{1-\mathrm{e}^{-\omega(T-s)}}\bigg)^{c^{\prime}c_{0}}\mathbb{E}[|T_{s}|^{2}].$$

Moreover, choosing $c_{0}>0$ sufficiently large it holds $\mathbb{E}[|Z_{t}-Z^{{}^{\text{aux}}}_{t}|^{2}]\rightarrow 0$ as $t\to T$.

###### Proof.

Recall that for $t>\hat{t}$ we have a synchronous coupling (cf. 14) and it holds

$$\displaystyle\mathrm{d}|T_{t}|^{2}=2\langle T_{t},\mathrm{d}T_{t}\rangle$$

where, since $T_{t}=A_{t}D_{t}$,

$$\displaystyle\mathrm{d}T_{t} \displaystyle=\dot{A}_{t}D_{t}\mathrm{d}t+A_{t}\mathrm{d}D_{t}.$$

For the second term we find,

$$\displaystyle\mathrm{d}D_{t} \displaystyle=\begin{bmatrix}0&I\\ -\eta_{t}^{x}I-\mathcal{H}_{t}&-\gamma_{t}I\end{bmatrix}D_{t}\mathrm{d}t=M_{t}D_{t}\mathrm{d}t$$

where we used that by the fundamental theorem of calculus

$$\nabla_{x}U(X_{t})-\nabla_{x}U(X_{t}^{{}^{\text{aux}}})=\underbrace{\int_{0}^{1}\nabla^{2}U(X_{t}^{{}^{\text{aux}}}+\lambda(X_{t}-X^{{}^{\text{aux}}}_{t})\mathrm{d}\lambda}_{\eqqcolon\mathcal{H}_{t}}\,(X_{t}-X_{t}^{{}^{\text{aux}}}).$$

Inserting in 21 yields

$$\displaystyle\mathrm{d}|T_{t}|^{2}= \displaystyle 2\left\langle T_{t},(\dot{A}_{t}+A_{t}M_{t})A_{t}^{-1}T_{t}\right\rangle\mathrm{d}t=-2\left\langle T_{t},\mathcal{Q}_{t}T_{t}\right\rangle\mathrm{d}t$$

where we introduce the notation $\mathcal{Q}_{t}=-\mathrm{sym}((\dot{A}_{t}+A_{t}M_{t})A_{t}^{-1})$ with the symmetrization $\mathrm{sym}(M)\coloneqq(M+M^{\top})/2$ for any quadratic matrix $M$. By (Altschuler et al., 2026, Lemma 3.13) for $c_{0}\geq 24$, it holds for the smallest eigenvalue of $\mathcal{Q}$

$$\lambda_{\min}(\mathcal{Q}_{t})\geq\frac{\eta^{v}_{t}}{48}$$

where we note that this bound is proven in (Altschuler et al., 2026, Lemma 3.13) in both the high and low friction settings. Inserting the lower bound and the definition of $\eta^{v}_{t}$ yields with $c^{\prime}=\frac{1}{48}$

$$\mathrm{d}|T_{t}|^{2}\leq-\frac{c^{\prime}c_{0}\omega}{\mathrm{e}^{\omega(T-t)}-1}|T_{t}|^{2}\mathrm{d}t.$$

By Grönwall it follows for any $\hat{t}\leq s<t$

$$\displaystyle\mathbb{E}[|T_{t}|^{2}]\leq \displaystyle\left(\frac{1-\mathrm{e}^{-\omega(T-t)}}{1-\mathrm{e}^{-\omega(T-s)}}\right)^{c^{\prime}c_{0}}\mathbb{E}[|T_{s}|^{2}].$$

To proof the hitting condition, note that since $\mathbb{E}[|X_{t}-X^{{}^{\text{aux}}}_{t}|^{2}]\leq\mathbb{E}[|T_{t}|^{2}]\to 0$ as $t\to T$ we directly obtain convergence of the $x$-component. For the $v$-component we have for $c^{\prime}c_{0}>2$

$$\displaystyle\mathbb{E}[|V_{t}-V^{{}^{\text{aux}}}_{t}|^{2}]\lesssim\gamma_{t}^{2}\mathbb{E}[|T_{t}|^{2}]\lesssim \displaystyle\frac{1}{(\mathrm{e}^{\omega(T-t)}-1)^{2}}\left(\frac{1-\mathrm{e}^{-\omega(T-t)}}{1-\mathrm{e}^{-\omega(T-{\hat{t}})}}\right)^{c^{\prime}c_{0}}\mathbb{E}[|T_{\hat{t}}|^{2}]$$

$$\displaystyle\lesssim \displaystyle\frac{1}{\mathrm{e}^{2\omega(T-t)}}\frac{(1-\mathrm{e}^{-\omega(T-t)})^{c^{\prime}c_{0}-2}}{(1-\mathrm{e}^{-\omega(T-{\hat{t}})})^{c^{\prime}c_{0}}}\mathbb{E}[|T_{\hat{t}}|^{2}]\to 0$$

as $t\to T$. ∎

As a consequence we obtain the following intermediate upper bound for the $\mathrm{KL}$ divergence.

###### Lemma 4.2.

It holds

$$\displaystyle\mathrm{KL}(Z_{T}|Z^{\prime}_{T})\lesssim\bigg(\frac{|\omega|^{3}(\mathrm{e}^{-4\omega(T-\hat{t})}-1)}{(1-\mathrm{e}^{-\omega(T-\hat{t})})^{4}}+\frac{|\omega|\gamma^{2}(\mathrm{e}^{-2\omega(T-\hat{t})}-1)}{(1-\mathrm{e}^{-\omega(T-\hat{t})})^{2}}\bigg)\mathbb{E}[|T_{\hat{t}}|^{2}].$$

###### Proof.

By lemma 4.1 $Z_{t}-Z^{{}^{\text{aux}}}_{t}\to 0$ as $t\to T$ in $L^{2}(\P)$. By $L^{2}(\P)$-continuity of $(Z_{t})_{t}$ it follows

$$\mathbb{E}[|Z_{T}-Z^{{}^{\text{aux}}}_{t}|^{2}]^{1/2}\leq\mathbb{E}[|Z_{T}-Z_{t}|^{2}]^{1/2}+\mathbb{E}[|Z_{t}-Z^{{}^{\text{aux}}}_{t}|^{2}]^{1/2}\to 0.$$

Thus, it holds $Z^{{}^{\text{aux}}}_{t}\to Z_{T}$ and $Z_{t}^{\prime}\to Z_{T}^{\prime}$ both in $L^{2}$. Indeed, $L^{2}$ convergence implies weak convergence of the laws and therefore, by (joint) weak lower semicontinuity of the $\mathrm{KL}$ we do, in fact, have

$$\mathrm{KL}(Z_{T}|Z_{T}^{\prime})\leq\liminf_{t\to T}\mathrm{KL}(Z^{{{}^{\text{aux}}}}_{t}|Z^{\prime}_{t})\leq\frac{1}{4\gamma}\int_{0}^{T}\mathbb{E}[|\eta_{t}^{x}(X_{t}-X_{t}^{{{}^{\text{aux}}}})+\eta_{t}^{v}(V_{t}-V_{t}^{{{}^{\text{aux}}}})|^{2}]\mathrm{d}t$$

where we used Girsanov’s theorem in the last inequality. Using lemma 4.1 we obtain

$$\displaystyle\mathrm{KL}(Z_{T}|Z_{T}^{\prime})\leq \displaystyle\frac{1}{4\gamma}\int_{\hat{t}}^{T}(\eta^{v}_{t})^{2}\gamma_{t}^{2}\mathbb{E}[|T_{t}|^{2}]\mathrm{d}t$$

$$\displaystyle\leq \displaystyle\frac{1}{4\gamma}\int_{\hat{t}}^{T}(\eta^{v}_{t})^{2}\gamma_{t}^{2}\left(\frac{1-\mathrm{e}^{-\omega(T-t)}}{1-\mathrm{e}^{-\omega(T-\hat{t})}}\right)^{c^{\prime}c_{0}}\mathrm{d}t\,\mathbb{E}[|T_{\hat{t}}|^{2}]$$

The integral can be estimated as follows,

$$\displaystyle\int_{\hat{t}}^{T} \displaystyle(\eta^{v}_{t})^{2}\gamma_{t}^{2}\left(\frac{1-\mathrm{e}^{-\omega(T-t)}}{1-\mathrm{e}^{-\omega(T-\hat{t})}}\right)^{c^{\prime}c_{0}}\mathrm{d}t$$

$$\displaystyle\lesssim \displaystyle\int_{\hat{t}}^{T}\frac{\omega^{4}}{(\mathrm{e}^{\omega(T-s)}-1)^{4}}\bigg(\frac{1-\mathrm{e}^{-\omega(T-s)}}{1-\mathrm{e}^{-\omega(T-\hat{t})}}\bigg)^{c^{\prime}c_{0}}\mathrm{d}s+\int_{\hat{t}}^{T}\frac{\omega^{2}\gamma^{2}}{(\mathrm{e}^{\omega(T-s)}-1)^{2}}\bigg(\frac{1-\mathrm{e}^{-\omega(T-s)}}{1-\mathrm{e}^{-\omega(T-\hat{t})}}\bigg)^{c^{\prime}c_{0}}\mathrm{d}s$$

$$\frac{1-\mathrm{e}^{-\omega(T-s)}}{1-\mathrm{e}^{-\omega(T-\hat{t})}}\in[0,1] c_{0}>0 c^{\prime}c_{0}\geq 4$$

$$\displaystyle\lesssim \displaystyle\int_{\hat{t}}^{T}\frac{\omega^{4}}{(\mathrm{e}^{\omega(T-s)}-1)^{4}}\bigg(\frac{1-\mathrm{e}^{-\omega(T-s)}}{1-\mathrm{e}^{-\omega(T-\hat{t})}}\bigg)^{4}\mathrm{d}s+\int_{\hat{t}}^{T}\frac{\omega^{2}\gamma^{2}}{(\mathrm{e}^{\omega(T-s)}-1)^{2}}\bigg(\frac{1-\mathrm{e}^{-\omega(T-s)}}{1-\mathrm{e}^{-\omega(T-\hat{t})}}\bigg)^{2}\mathrm{d}s$$

$$\frac{1-1/u}{u-1}=\frac{1}{u}$$

$$\displaystyle\lesssim \displaystyle\int_{\hat{t}}^{T}\frac{\omega^{4}}{\mathrm{e}^{4\omega(T-s)}}\frac{1}{(1-\mathrm{e}^{-\omega(T-\hat{t})})^{4}}\mathrm{d}s+\int_{\hat{t}}^{T}\frac{1}{\mathrm{e}^{2\omega(T-s)}}\frac{\omega^{2}\gamma^{2}}{(1-\mathrm{e}^{-\omega(T-\hat{t})})^{2}}\mathrm{d}s$$

$$\displaystyle\lesssim \displaystyle\frac{|\omega|^{3}(\mathrm{e}^{-4\omega(T-\hat{t})}-1)}{(1-\mathrm{e}^{-\omega(T-\hat{t})})^{4}}+\frac{|\omega|\gamma^{2}(\mathrm{e}^{-2\omega(T-\hat{t})}-1)}{(1-\mathrm{e}^{-\omega(T-\hat{t})})^{2}}$$

yielding the desired result. ∎

###### Remark 4.1.

Note that, if we were to set $\hat{t}=0$ the bound in 29 would not tend to zero as $T\to\infty$ since $\omega<0$. The exponential decay therefore has to be established in $[0,\hat{t}]$.

###### Remark 4.2.

Note that the above arguments – especially the application of Girsanov to bound the $\mathrm{KL}$ – rely on strong existence and uniqueness of solutions of the occurring SDEswhich is not trivially given due to the singular coefficients $\eta^{v},\eta^{x}$. However, for any $t<T$, strong existence and uniqueness on $[0,t]$ follow from standard results due to Lipschitz-continuity. While $\eta^{v}_{s},\eta^{x}_{s}$ exhibit a discontinuity at $s=\hat{t}$, we have strong existence and uniqueness, on $[0,\hat{t})$ as well as $[t,\hat{t}]$ leading to a unique solution on $[0,t]$ by *concatenation*. This is sufficient for the limit argument in 31.

### 4.4 Contraction for $t<\hat{t}$

In view of 29 it remains to bound $\mathbb{E}[|T_{\hat{t}}|^{2}]$. Given that $\eta^{v}_{t}=\eta^{x}_{t}=0$ for $t\in[0,\hat{t})$ this means we have to obtain a contraction result for *regular* ULD. Readily available results, however, do not directly yield satisfying rates. Indeed, we can identify three groups of contraction results:

1.  Strongly convex: For instance (Cheng et al., 2018; Dalalyan and Riou-Durand, 2018) provide contraction in the $L^{2}$-norm under the assumption of a strongly logconcave target using synchronous coupling. However, since we consider the non-logconcave setting, we cannot apply these results.

2.  Non-logconcave: In (Eberle et al., 2019) exponential decay in $L^{2}$ is established using reflection and synchronous coupling even in the non-logconcave case. However, the convergence deteriorates exponentially in the dimension.

3.  Lastly, using similar techniques as in (Eberle et al., 2019), in (Schuh, 2024) dimension-free exponential decay was proven in the $L^{1}$-norm.

Our goal is to apply the above mentioned $L^{1}$-convergence result from (Schuh, 2024) which we state explicitly in the following.

###### Lemma 4.3 (Adapted from Theorem 5 and Remark 3 in (Schuh, 2024)).

Let assumption 3.1 hold. Let further $\gamma^{2}>\frac{2(L+m)^{2}}{m}$ then it holds for some dimension free constants $\chi,C>0$ and all $0\leq s\leq t<\hat{t}$

$$\mathbb{E}_{\P}[|T_{t}|]\leq C\mathrm{e}^{-\chi(t-s)}\mathbb{E}_{\P}[|T_{s}|].$$

In order to apply lemma 4.3 we have to go from the $L^{2}$ to the $L^{1}$ norm. By Hölder’s inequality we have

$$\mathbb{E}[|T_{\hat{t}}|^{2}]\leq\mathbb{E}[|T_{\hat{t}}|]\;\|T_{\hat{t}}\|_{L^{\infty}(\P)}.$$

Thus, to conclude, we are left to derive an a.s. uniform bound of $T_{\hat{t}}$.

###### Lemma 4.4.

Let assumption 3.1 hold and assume $\gamma\geq\sqrt{2L}$. Then, for $t\in[0,\hat{t}]$ a.s.

$$|T_{t}|\lesssim(1\vee\gamma^{-1})(\mathcal{R}\vee|z_{0}-z_{0}^{\prime}|).$$

where

$$\mathcal{R}\asymp\max\left\{\frac{L}{m}R,\;(\gamma^{2}/L)\max(1,\frac{\sqrt{L/m}}{\gamma})(m^{-1/2}+(L/m)^{3/2}R)\right\}$$

###### Proof.

Carefully tracking constants in (Schuh, 2024), one can check that $\mathrm{rc}=0$ if

$$|T_{t}|\gtrsim(\gamma^{2}/L)\max(1,\frac{\sqrt{L/m}}{\gamma})(m^{-1/2}+(L/m)^{3/2}R).$$

By Itô’s lemma for such $T_{t}$ due to the purely synchronous coupling

$$\displaystyle\mathrm{d}T_{t} \displaystyle=\begin{bmatrix}-\frac{\gamma}{2}(X_{t}-X^{{}^{\text{aux}}}_{t})+\frac{\gamma}{2}(\bar{P}_{t}-\bar{P}^{{}^{\text{aux}}}_{t})\\ -\frac{\gamma}{2}(\bar{P}_{t}-\bar{P}^{{}^{\text{aux}}}_{t})+\frac{\gamma}{2}(X_{t}-X^{{}^{\text{aux}}}_{t})-\frac{2}{\gamma}(\nabla U(X_{t})-\nabla U(X_{t}^{{}^{\text{aux}}}))\end{bmatrix}\mathrm{d}t$$

and, thus,

$$\displaystyle\mathrm{d}|T_{t}|^{2}= \displaystyle 2T_{t}^{\top}\begin{bmatrix}-\frac{\gamma}{2}&\frac{\gamma}{2}\\ \frac{\gamma}{2}&-\frac{\gamma}{2}\end{bmatrix}T_{t}\mathrm{d}t-\frac{4}{\gamma}(\bar{P}_{t}-\bar{P}^{{}^{\text{aux}}}_{t})^{\top}\mathcal{H}_{t}(X_{t}-X_{t}^{{}^{\text{aux}}})\mathrm{d}t$$

where

$$\mathcal{H}_{t}\coloneqq\int_{0}^{1}\nabla^{2}U(X_{t}^{{}^{\text{aux}}}+s(X_{t}-X_{t}^{{}^{\text{aux}}}))\mathrm{d}s.$$

Now we make a case distinction. Let $\tilde{R}>0$ be such that for $|X_{t}-X_{t}^{{}^{\text{aux}}}|\geq\tilde{R}$ it holds $\mathcal{H}_{t}\succeq\frac{m}{2}I$. This can be ensured for $\tilde{R}\asymp\frac{L}{m}R$, cf. lemma B.1. Then, for $|X_{t}-X_{t}^{{}^{\text{aux}}}|\leq\tilde{R}$ the second row of 43 yields

$$\displaystyle\mathrm{d}|\bar{P}_{t}-\bar{P}^{{}^{\text{aux}}}_{t}|^{2}\leq|\bar{P}_{t}-\bar{P}^{{}^{\text{aux}}}_{t}|\big(-\gamma|\bar{P}_{t}-\bar{P}^{{}^{\text{aux}}}_{t}|+\big(\frac{4L}{\gamma}+\gamma\big)\tilde{R}\big)$$

and in particular, $t\mapsto|\bar{P}_{t}-\bar{P}^{{}^{\text{aux}}}_{t}|^{2}$ decreases whenever $|\bar{P}_{t}-\bar{P}^{{}^{\text{aux}}}_{t}|\geq\big(\frac{4L}{\gamma^{2}}+1\big)\tilde{R}$. On the other hand-side, for $|X_{t}-X_{t}^{{}^{\text{aux}}}|\geq\tilde{R}$, 44 gives

$$\displaystyle\mathrm{d}|T_{t}|^{2}\leq \displaystyle 2T_{t}^{\top}\begin{bmatrix}-\frac{\gamma}{2}&\frac{\gamma}{2}\\ \frac{\gamma}{2}-\frac{2}{\gamma}\mathcal{H}_{t}&-\frac{\gamma}{2}\end{bmatrix}T_{t}\mathrm{d}t$$

$$\displaystyle= \displaystyle 2T_{t}^{\top}\begin{bmatrix}-\frac{\gamma}{2}&\frac{\gamma}{2}-\frac{1}{\gamma}\mathcal{H}_{t}\\ *&-\frac{\gamma}{2}\end{bmatrix}T_{t}\mathrm{d}t.$$

where we symmetrized the matrix for the last equality. The eigenvalues of the above matrix are the solutions $\lambda$ of the equation

$$0=(\frac{\gamma}{2}+\lambda)^{2}-(\frac{\gamma}{2}-\frac{\mu}{\gamma})^{2}$$

with $\mu$ an eigenvalue of $\mathcal{H}_{t}$. An explicit computation reveals that if $\gamma^{2}\geq 2\mu$ the largest eigenvalue is $-\tfrac{\mu}{\gamma}$ and since $\mu>\tfrac{m}{2}$ it holds

$$\displaystyle\mathrm{d}|T_{t}|^{2}\leq-\frac{m}{\gamma}|T_{t}|^{2}\mathrm{d}t.$$

In total, since $\gamma\geq\sqrt{2L}$ it follows that $\ t\mapsto|T_{t}|^{2}$ is decreasing when

$$|T_{t}|^{2}\gtrsim\tilde{R}^{2}\gtrsim\frac{L^{2}}{m^{2}}R^{2}.$$

Combining both cases, noting a.s. path-continuity, accounting for the initialization distance and equivalence of the twisted norm to the Euclidean norm yields the desired result. ∎

### 4.5 Putting everything together

###### Theorem 4.1.

Let assumption 3.1 be satisfied and $\gamma^{2}>\frac{2(L+m)^{2}}{m}$. Fix $\delta>0$. There exist dimension free constants $C,\mathcal{R},\chi$ depending only on the problem parameters $L,m,R$ and $C$ in addition on $\delta$ such that for $T>\delta$

$$\displaystyle\mathrm{KL}(Z_{T}|Z^{\prime}_{T})\leq C(\mathcal{R}\vee|z_{0}-z^{\prime}_{0}|)\mathrm{e}^{-\chi T}|z_{0}-z^{\prime}_{0}|.$$

The constants $\mathcal{R}$ is polynomial in the problem parameters.

###### Proof.

Note that

$$\displaystyle|T_{\hat{t}}|^{2}= \displaystyle|X_{\hat{t}}-X_{\hat{t}}^{{}^{\text{aux}}}|^{2}+|X_{\hat{t}}-X_{\hat{t}}^{{}^{\text{aux}}}+\frac{2}{\gamma_{\hat{t}}}(V_{\hat{t}}-V_{\hat{t}}^{{}^{\text{aux}}})|^{2}$$

$$\displaystyle\lesssim \displaystyle|X_{\hat{t}}-X_{\hat{t}}^{{}^{\text{aux}}}|^{2}+|X_{\hat{t}}-X_{\hat{t}}^{{}^{\text{aux}}}+\frac{2}{\gamma}(V_{\hat{t}}-V_{\hat{t}}^{{}^{\text{aux}}})|^{2}$$

since $\gamma_{\hat{t}}\geq\gamma$. Then, combining lemmas 4.2, 4.3 and 4.4 we find

$$\displaystyle\mathrm{KL}(Z_{T}|Z^{\prime}_{T})\lesssim \displaystyle\bigg(\frac{|\omega|^{3}(\mathrm{e}^{-4\omega(T-\hat{t})}-1)}{\gamma(\mathrm{e}^{-\omega(T-\hat{t})}-1)^{4}}+\frac{|\omega|\gamma(\mathrm{e}^{-2\omega(T-\hat{t})}-1)}{(\mathrm{e}^{-\omega(T-\hat{t})}-1)^{2}}\bigg)(1\vee\gamma^{-1})^{2}(\mathcal{R}\vee|z_{0}-z^{\prime}_{0}|)C\mathrm{e}^{-\chi\hat{t}}|z_{0}-z^{\prime}_{0}|$$

Using that $1+t\leq\mathrm{e}^{t}$, $T-\hat{t}=\delta$ and overwriting the constant $C$ we obtain

$$\displaystyle\mathrm{KL}(Z_{T}|Z^{\prime}_{T})\lesssim \displaystyle\big(\frac{1}{\delta^{3}}+\frac{1}{\delta}\big)C(\mathcal{R}\vee|z_{0}-z^{\prime}_{0}|)|z_{0}-z^{\prime}_{0}|\mathrm{e}^{-\chi T}.$$

∎

###### Remark 4.3.

Note that the rate $\chi$ is the exact same convergence rate of (Schuh, 2024). While $\mathcal{R}$ is only polynomial, $C,\chi$ deteriorate exponentially in the problem parameters. All constants are independent of the dimension $d$.

### 4.6 Harnack inequalities

It is well known that reverse transportation inequalities, such as in theorem 4.1, are dual to Harnack inequalities. We give a proof for completeness.

###### Lemma 4.5 (Logarithmic Harnack Inequality).

Let $P_{t}$ be the semigroup of ULD and $z,z^{\prime}\in\mathbb{R}^{2d}$. Then theorem 4.1 is equivalent to

$$P_{t}\log f(z)\leq C(\mathcal{R}\vee|z-z^{\prime}|)\mathrm{e}^{-\chi t}|z-z^{\prime}|+\log P_{t}f(z^{\prime}),$$

for all measurable, bounded, and strictly positive $f$.

###### Proof.

“$\Rightarrow$”: By the Donsker–Varadhan theorem (Chewi, 2026, Theorem 1.5.7) we have

$$\mathbb{E}_{\mu}[g]\leq\mathrm{KL}(\mu\mid\nu)+\log\mathbb{E}_{\nu}[\mathrm{e}^{g}],$$

for probability measures $\mu,\nu$ and any bounded and measurable test function $g$. Now let $z,z^{\prime}\in\mathbb{R}^{2d}$ and set $\mu=\delta_{z}P_{t}$, $\nu=\delta_{z^{\prime}}P_{t}$ and set $g=\log f$ for smooth, bounded $f$ satisfying $f\geq\varepsilon>0$ for some $\varepsilon$. Inserting into 56 and using theorem 4.1 to bound the KL term yields

$$\displaystyle P_{t}\log f(z) \displaystyle=\int\log f\mathrm{d}(\delta_{z}P_{t})\leq\mathrm{KL}(\delta_{z}P_{t}\mid\delta_{z^{\prime}}P_{t})+\log\int f\mathrm{d}(\delta_{z^{\prime}}P_{t})$$

$$\displaystyle\leq\mathrm{KL}(\delta_{z}P_{t}\mid\delta_{z^{\prime}}P_{t})+\log P_{t}f(z^{\prime}).$$

The result then follows by inserting the upper bound of the $\mathrm{KL}$ from theorem 4.1. For arbitrary bounded, measurable and strictly positive $f$, we may approximate $f$ by $f_{n}=f\vee\frac{1}{n}$. Then, by monotonicity we have

$$\displaystyle P_{t}\log f(z)\leq P_{t}\log f_{n}(z) \displaystyle\leq\mathrm{KL}(\delta_{z}P_{t}\mid\delta_{z^{\prime}}P_{t})+\log\int f_{n}\mathrm{d}(\delta_{z^{\prime}}P_{t})$$

$$\displaystyle\to\mathrm{KL}(\delta_{z}P_{t}\mid\delta_{z^{\prime}}P_{t})+\log P_{t}f(z^{\prime}).$$

where the convergence follows from the monotone convergence theorem. “$\Leftarrow$”: Inserting $f=\mathrm{e}^{g}$ with $g$ bounded and measurable into 55 yields

$$\mathbb{E}_{\delta_{z}P_{t}}[g]-\log E_{\delta_{z^{\prime}}P_{t}}[\mathrm{e}^{g}]\leq C(\mathcal{R}\vee|z-z^{\prime}|)\mathrm{e}^{-\chi t}|z-z^{\prime}|.$$

Taking the supremum over $g$ yields the result again by Donsker–Varadhan. ∎

## 5 Conclusion, limitations and future work

We provided a proof for a long-term reverse transportation, respectively, Harnack inequality for the underdamped Langevin dynamics in the non-logconcave setting. The proof relies on a coupling construction with an interpolating auxiliary process. In particular, we retain the Wasserstein-1 convergence rates for the underdamped Langevin dynamics from (Schuh, 2024).

#### Limitations and Future work

An interesting direction for future work is the adaptation of the results for convergence in Rényi divergence. As pointed out in (Lu and Wang, 2026) in this case it seems necessary to rely on a shift construction with bounded shifts. Moreover, we plan to combine our results with (Nagler et al., 2026) to obtain convergence results for annealed underdamped Langevin dynamics in the non-convex setting.

## Acknowledgements

This research was funded in whole or in part by the Austrian Science Fund (FWF) [10.55776/PAT4839425, 10.55776/F100800]. For open access purposes, the author has applied a CC BY public copyright license to any author-accepted manuscript version arising from this submission.

## Appendix A Rigorous arguments for the application of Girsanov’s theorem

Let $(\Omega,\mathcal{A},(\mathcal{F}_{t})_{t\geq 0},\P)$ denote a filtered probability space satisfying the *usual assumptions*. For $z_{0},z_{0}^{\prime}\in\mathbb{R}^{2d}$ and $\hat{t}\in[0,T]$ we define the coupled SDE,

$$\displaystyle\begin{cases}\mathrm{d}X_{t}&=V_{t}\mathrm{d}t\\ \mathrm{d}V_{t}&=\{-\gamma V_{t}-\nabla U(X_{t})\}\,\mathrm{d}t+\sqrt{2\gamma}\mathrm{d}W_{t}\\ \mathrm{d}X_{t}^{{{}^{\text{aux}}}}&=V_{t}^{{{}^{\text{aux}}}}\mathrm{d}t,\\ \mathrm{d}V_{t}^{{{}^{\text{aux}}}}&=\begin{aligned} &\{-\gamma V_{t}^{{{}^{\text{aux}}}}-\nabla U(X^{{}^{\text{aux}}}_{t})\\ &+\eta_{t}^{x}(X_{t}-X_{t}^{{{}^{\text{aux}}}})+\eta_{t}^{v}(V_{t}-V_{t}^{{{}^{\text{aux}}}})\}\mathrm{d}t+\sqrt{2\gamma}\,\mathrm{d}\bar{W}_{t}.\end{aligned}\end{cases}$$

$$\displaystyle Z_{0}=z_{0},\;Z_{0}^{{}^{\text{aux}}}=z_{0}^{\prime}$$

where the shift parameters $\eta^{x}_{t},\eta^{v}_{t}$ are to be defined later. For the coupling of the Brownian motions $(W_{t})_{t}$, $(\bar{W}_{t})_{t}$ we refer to section 4.2, respectively, [Schuh, 2024].

Next, define the measure $\Q$ via $N_{t}\coloneqq-\eta_{t}^{x}(X_{t}-X_{t}^{{{}^{\text{aux}}}})-\eta_{t}^{v}(V_{t}-V_{t}^{{{}^{\text{aux}}}})$ and

$$\frac{\mathrm{d}\Q}{\mathrm{d}\P}=\mathrm{e}^{\frac{1}{\sqrt{2\gamma}}\int_{0}^{t}N_{s}\mathrm{d}\bar{W}_{s}-\frac{1}{4\gamma}\int_{0}^{t}|N_{s}|^{2}\mathrm{d}s}.$$

respectively,

$$\frac{\mathrm{d}\P}{\mathrm{d}\Q}=\mathrm{e}^{\frac{1}{\sqrt{2\gamma}}\int_{0}^{t}-N_{s}\mathrm{d}\bar{W}_{s}+\frac{1}{4\gamma}\int_{0}^{t}|N_{s}|^{2}\mathrm{d}s}\eqqcolon M_{t}((Z_{s},Z^{{}^{\text{aux}}}_{s})_{s\leq t})$$

where $M_{t}$ is a function purely of $(Z_{s},Z^{{}^{\text{aux}}}_{s})_{s\leq t}$ since also the Brownian motion $(\bar{W}_{t})_{t}$ can be expressed in terms of this process. By Girsanov’s theorem $(B_{t})_{t}$ defined via $B_{0}=0$ and

$$\sqrt{2\gamma}\mathrm{d}B_{t}=\{\eta_{t}^{x}(X_{t}-X_{t}^{{{}^{\text{aux}}}})+\eta_{t}^{v}(V_{t}-V_{t}^{{{}^{\text{aux}}}})\}\mathrm{d}t+\sqrt{2\gamma}\,\mathrm{d}\bar{W}_{t}.$$

is a $\Q$-Brownian motion and AUX satisfies $\Q$-a.s.

$$\displaystyle\begin{cases}&\mathrm{d}X_{t}^{{{}^{\text{aux}}}}=V_{t}^{{{}^{\text{aux}}}}\mathrm{d}t\\ &\mathrm{d}V_{t}^{{{}^{\text{aux}}}}=\begin{aligned} &\{-\gamma V_{t}^{{{}^{\text{aux}}}}-\nabla U(X_{t}^{{{}^{\text{aux}}}})\}\mathrm{d}t+\sqrt{2\gamma}\,\mathrm{d}B_{t}.\end{aligned}\\ &(X_{0}^{{}^{\text{aux}}},V_{0}^{{}^{\text{aux}}})=(x_{0}^{\prime},v_{0}^{\prime})\end{cases}$$

The $\Q$-distribution of the first components $(X_{t},V_{t})_{t}$ in AUX is not directly tractable as it is unclear how the Brownian motion $(W_{t})_{t}$ behaves under the change of measure, but it is also irrelevant for our purposes. If we denote as $\mu^{z_{0}}_{{{}^{\text{SHIFT}}}}$ the path measure of AUX in $\P$ and as $\mu^{z_{0}}_{\mathrm{UD}}$ the one in $\Q$ we have

$$\frac{\mathrm{d}\mu^{z_{0}}_{{{}^{\text{SHIFT}}}}}{\mu^{z_{0}}_{\mathrm{UD}}}((z_{s},z^{{}^{\text{aux}}}_{s})_{s\leq t})=M_{t}((z_{s},z^{{}^{\text{aux}}}_{s})_{s\leq t})$$

It follows

$$\displaystyle\mathrm{KL}(Z^{{}^{\text{aux}}}|Z)= \displaystyle\mathbb{E}_{\P}[\log\frac{\mathrm{d}\mu^{z_{0}}_{{{}^{\text{SHIFT}}}}}{\mu^{z_{0}}_{\mathrm{UD}}}((Z_{s},Z^{{}^{\text{aux}}}_{s})_{s\leq t})]$$

$$\displaystyle= \displaystyle\int_{0}^{t}\mathbb{E}_{\P}[\frac{1}{4\gamma}|\eta_{t}^{x}(X_{t}-X_{t}^{{{}^{\text{aux}}}})+\eta_{t}^{v}(V_{t}-V_{t}^{{{}^{\text{aux}}}})|^{2}]\mathrm{d}s.$$

###### Remark A.1.

The application of Girsanov’s theorem can be justified using standard localization techniques.

## Appendix B Helper Results

###### Lemma B.1.

Let assumption 3.1 hold. Define

$$\mathcal{H}(x,y)\coloneqq\int_{0}^{1}\nabla^{2}U(y+t(x-y))\mathrm{d}t.$$

Then $|x-y|\geq R^{\prime}$ implies $\mathcal{H}(x,y)\succeq m^{\prime}\coloneqq\frac{R^{\prime}-2R}{R^{\prime}}m-L\frac{2R}{R^{\prime}}$. In particular, if $|x-y|\geq 4(1+\tfrac{L}{m})R$, then $\mathcal{H}(x,y)\succeq\tfrac{m}{2}$.

###### Proof.

Let $w\in\mathbb{R}^{d}\setminus\{0\}$. Indeed, by assumption 3.1

$$\displaystyle w^{\top}\int_{0}^{1}\nabla^{2}U(y+t(x-y))\mathrm{d}tw\geq \displaystyle|w|^{2}\int_{0}^{1}\bm{1}_{|y+t(x-y)|\geq R}m-\bm{1}_{|y+t(x-y)|<R}L\mathrm{d}t$$

$$\displaystyle\geq \displaystyle((1-\lambda)m-\lambda L)|w|^{2}$$

where we define $\lambda\in[0,1]$ is defined as

$$\lambda=|\{t\in[0,1]\;|\;|y+t(x-y)|<R\}|$$

with $|\cdot|$ the Lebesgue measure. One can easily verify that for $|x-y|\geq R^{\prime}$, $\lambda\leq 1\wedge\frac{2R}{R^{\prime}}$ implying the desired result. ∎
