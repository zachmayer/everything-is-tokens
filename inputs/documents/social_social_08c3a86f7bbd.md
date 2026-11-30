---
url: https://arxiv.org/abs/2611.07240v1
published: 2026-11-04T23:43:52+00:00
source: social
domain: social
license: CC-BY-4.0
---

# Nonparametric Subgraph Regression

Estimation and inference on a single large network are challenging due to dependence among observations. This paper studies nonparametric regression for outcomes defined on groups of $p$ agents, such as the indicator that three agents in a network form a triangle. Outcomes on groups that share an agent may be dependent, while outcomes on disjoint groups are independent. I call this problem subgraph regression; it nests dyadic regression as the special case $p=2$. Its leading application concerns subgraphs of a network, but the methods apply to any outcome defined on groups of agents. I establish a variance bound, uniform convergence rates in probability, and pointwise asymptotic normality for the subgraph analogue of the Nadaraya-Watson kernel regression estimator. The setting differs from regression with i.i.d. data in two ways: (i) the number of observations, of order $N^{p}$, overstates the effective sample size, which is $N$, and (ii) the rate of convergence depends on the dimension of the covariates of a single agent rather than of all $p$ agents, which mitigates the curse of dimensionality.

[Click here for the latest version]

## 1 Introduction

Many economic outcomes belong to groups of agents rather than to individuals, and the groups come in different sizes. Trade flows and military alliances link pairs or larger coalitions of countries (Poast, 2010); risk-sharing arrangements bind pairs or small groups of households; and a transitive friendship involves three students at once. A recurring empirical question is how the distribution of such an outcome varies with the characteristics of the agents involved. For instance, how does the probability that three students are all friends with one another depend on their ages, incomes, and ethnicities? Subgraph frequencies of this kind are central to the analysis of network formation, where clustering and transitivity are leading summaries of strategic and homophilous linking (Jackson, 2008; Mele, 2017; Sheng, 2020; Graham, 2020). This paper develops nonparametric regression methods for such outcomes when they are observed on a single large network.

The setting is as follows. A researcher samples $N$ agents from a large population and observes a vector of covariates $X_{i}\in\mathbb{R}^{d_{X}}$ for each agent. For every ordered $p$-tuple of distinct agents $\mathbf{i}_{p}=(i_{1},\dots,i_{p})$, the researcher also observes a *polyadic* outcome $Y_{\mathbf{i}_{p}}$. The object of interest is the regression function

$$m(w)=E\bigl[Y_{\mathbf{i}_{p}}\mid X_{\mathbf{i}_{p}}=w\bigr],$$

for $w\in\mathbb{R}^{pd_{X}}$, where $X_{\mathbf{i}_{p}}=(X_{i_{1}}^{\prime},\dots,X_{i_{p}}^{\prime})^{\prime}\in\mathbb{R}^{pd_{X}}$ stacks the covariates of the $p$ agents. Other than smoothness, $m$ is left unrestricted. The running example is the conditional subgraph probability. For a fixed pattern $S$ of links among $p$ agents, such as a triangle, $Y_{\mathbf{i}_{p}}$ is the indicator that the links among the agents in $\mathbf{i}_{p}$ form $S$, and $m(w)$ is the probability of this pattern given the agents’ covariates. I use the term *subgraph regression* because this is the leading application. Nothing in the theory, however, requires the outcome to be a function of the network or a binary variable. The results apply to any polyadic outcome that satisfies the moment conditions of Section 2, including the trade, alliance, and risk-sharing outcomes above.

In this setting, outcomes on disjoint tuples are independent, but those on tuples that share an agent are generally dependent through the characteristics of the agents they share. In the terminology of Davezies et al. (2021), this structure is referred to as *polyadic dependence*. It arises under the exchangeable random graph models that underlie much of the econometrics of networks (Aldous, 1981; Lovász and Szegedy, 2006; Graham, 2020; Kitamura and Laage, 2024). When $p=2$, it reduces to the dyadic dependence studied by Aronow et al. (2015) and Graham et al. (2021).

Polyadic dependence complicates estimation and inference in two ways. First, the $N!/(N-p)!$ observed outcomes contain far less information than an independent sample of the same size, because every agent appears in $O(N^{p-1})$ tuples. Second, standard tools for nonparametric regression with dependent data, which rely on mixing or on a temporal or spatial ordering, do not apply. For $p=2$, Graham et al. (2021) show that dyadic dependence changes both the effective sample size and the effective dimension of the estimation problem. To the best of my knowledge, no corresponding results are available for groups of three or more agents.

I study the subgraph analogue of the Nadaraya-Watson kernel regression estimator and make four contributions. First, I show that the variance of the kernel numerator is of order $(Nh_{N}^{d_{X}})^{-1}$, where $h_{N}$ is the bandwidth. The bound follows from counting overlapping tuples and from localized moment conditions. Second, I establish that the kernel numerator converges uniformly in probability at the rate $(\ln N/(Nh_{N}^{d_{X}}))^{1/2}$ over a region that expands at a polynomial rate. The proof combines the covering argument of Hansen (2008) with a truncation argument for heavy-tailed outcomes. Bernstein’s inequality controls the Hájek projection, the exponential inequalities of Arcones and Giné (1993) control the degenerate components of the Hoeffding decomposition, and a bounded-differences inequality controls the component driven by the link shocks. Third, I combine these results with a bias calculation for higher-order kernels to obtain the uniform convergence rate of the regression estimator. Fourth, I establish pointwise asymptotic normality of the estimator at the rate $(Nh_{N}^{d_{X}})^{1/2}$. The asymptotic variance is determined by the first Hoeffding projections of the numerator and the denominator. To the best of my knowledge, no such result is available even for dyadic regression ($p=2$). Graham et al. (2021) establish minimax lower bounds and convergence rates for dyadic regression but do not derive a limiting distribution. The distributional results of Graham et al. (2024), Chiang and Tan (2023), and Cattaneo et al. (2024) concern dyadic density estimation rather than regression.

The results deliver two lessons, both of which extend those of Graham et al. (2021) from dyads to groups of any size. First, the relevant sample size is the number of agents, $N$, not the number of tuples, which is of order $N^{p}$. This formalizes, for nonparametric regression with polyadic data, the intuition that dependence between overlapping observations makes inference less precise than a naive count of observations would suggest (Aronow et al., 2015). Second, the convergence rate depends on $d_{X}$, the dimension of a single agent’s covariates, rather than on $pd_{X}$, the dimension of the argument of $m$. With $N$ i.i.d. observations and $pd_{X}$ regressors, the optimal uniform rate would be $(\ln N/N)^{\beta/(2\beta+pd_{X})}$ (Stone, 1982). The rate obtained here, $(\ln N/N)^{\beta/(2\beta+d_{X})}$, is instead that of a $d_{X}$-dimensional problem, whatever the size of the group. As Graham et al. (2021) observe for dyads, the reason is that the Hájek projection of the estimator holds one agent’s covariates fixed and averages over those of the other $p-1$ agents. The same averaging improves the rate of partial means and marginal integration estimators (Newey, 1994; Linton and Nielsen, 1995) and appears in the analysis of conditional $U$-statistics (Stute, 1991). For $p=2$, the uniform rate coincides with the minimax lower bound of Graham et al. (2021) when the covariate density is bounded away from zero, so the estimator is rate-optimal in the dyadic case. Extending their lower bound to $p\geq 3$ is left for future work.

The analysis faces technical challenges that do not arise in the dyadic case. When $p\geq 3$, two distinct tuples can share two or more agents, and hence the link shocks attached to the shared pairs, rather than a single agent. The kernel numerator is therefore not a $U$-statistic in the agent primitives. I decompose it into a $U$-statistic of order $p$ in the agent primitives and a remainder that has mean zero conditional on those primitives. Given the agent primitives, the remainder depends only on the independent link shocks, so I bound it with McDiarmid’s bounded-differences inequality and a count of the agents whose covariates fall in the support of the kernel. The $U$-statistic component has $p-1$ degenerate Hoeffding projections, each with its own rate of concentration. These rates determine the admissible range of truncation thresholds and hence the bandwidth conditions for the uniform results. For pointwise inference, I treat the numerator and the random denominator jointly. I obtain the limiting distribution of the ratio from a Hájek reduction, a Lindeberg–Feller central limit theorem for the leading projection, and the delta method.

This paper contributes to three literatures. The first is the theory of nonparametric estimation. With independent observations, it includes the optimal rates of Stone (1980); Stone (1982) and the textbook treatment in Tsybakov (2008). With weakly dependent observations, it includes the uniform convergence rates of Hansen (2008) for kernel estimators and of Chen and Christensen (2015) for series estimators, and the sup-norm rates and uniform inference of Chen and Christensen (2018) for nonparametric instrumental variables. The second studies estimation and inference with dyadic and exchangeable array data. Examples include dyadic density estimation (Graham et al., 2024; Chiang and Tan, 2023; Cattaneo et al., 2024), dyadic regression (Graham et al., 2021), empirical process theory for exchangeable arrays (Davezies et al., 2021), the bootstrap under multiway dependence (Menzel, 2021), and double machine learning with multiway clustering (Chiang et al., 2022). I extend the nonparametric regression results in this literature from dyads to groups of any fixed size. The third uses subgraph frequencies to learn about network formation. Examples include the method of moments based on subgraph counts (Bickel et al., 2011) and structural models of network formation identified from subnetworks (Sheng, 2020). The conditional subgraph probabilities studied here are nonparametric, covariate-dependent analogues of these frequencies.

The rest of the paper is organized as follows. Section 2 introduces the model and the subgraph Nadaraya-Watson estimator. Section 3 establishes the variance bound and the uniform convergence rates of the kernel numerator and the regression estimator. Section 4 establishes pointwise asymptotic normality. Section 5 concludes. All proofs are in the Appendix.

## 2 Nadaraya-Watson estimator for subgraph regression

Let $i\in[N]:=\{1,2,\dots,N\}$ index the random sample of $N$ agents. Consider a scalar outcome $Y_{\mathbf{i}_{p}}$ for every ordered $p$-tuple $\mathbf{i}_{p}=(i_{1},\dots,i_{p})$ of distinct agents. Also, each agent $i$ has primitives $\Xi_{i}:=(X_{i}^{\prime},U_{i})^{\prime}$ consisting of the observed covariates $X_{i}\in\mathbb{R}^{d_{X}}$ and a latent heterogeneity $U_{i}\in\mathbb{R}$, both of which are continuously distributed and i.i.d. across agents. The covariate vector $X_{i}$ has a density $f$, and I write $X_{\mathbf{i}_{p}}:=(X_{i_{1}}^{\prime},\dots,X_{i_{p}}^{\prime})^{\prime}\in\mathbb{R}^{d_{W}}$, with $d_{W}:=pd_{X}$, for the stacked covariates of its agents. Without loss of generality, I normalize $U_{i}$ to be uniformly distributed on $[0,1]$. Moreover, I assume $U_{i}$ is independent of $X_{i}$.

Let $\mathcal{P}_{p,N}$ be the set of ordered $p$-tuples of distinct agents, with cardinality $M_{N}:=|\mathcal{P}_{p,N}|=N!/(N-p)!$. For each $\mathbf{i}_{p}\in\mathcal{P}_{p,N}$, I assume $Y_{\mathbf{i}_{p}}$ is generated by the model

$$Y_{\mathbf{i}_{p}}=H\!\left(\Xi_{i_{1}},\ldots,\Xi_{i_{p}},(V_{\{i_{a}:\,a\in B\}})_{B\subseteq\{1,\dots,p\},\,|B|\geq 2}\right),$$

where $H$ is a fixed measurable function that depends on neither $\mathbf{i}_{p}$ nor $N$, and $V$ denotes the idiosyncratic shocks, indexed by different levels ranging from dyads with $|B|=2$ to the whole tuple with $|B|=p$. The shocks are assumed to be i.i.d. uniform on $[0,1]$ and independent of all primitives. This model nests the dyadic regression model of Graham et al. (2021): when $p=2$, the only subset with $|B|\geq 2$ is the pair itself, so (1) reduces to $Y_{ij}=H(\Xi_{i},\Xi_{j},V_{\{i,j\}})$, with a single shock at the dyad level. For $p\geq 3$, the model allows shocks at every intermediate level, from pairs up to the whole tuple. This model is also related to the Aldous–Hoover representation of a dissociated, jointly exchangeable array (Aldous, 1981; Davezies et al., 2021).

Two features of the model are worth noting. First, tuples with no agent in common have no shared primitives or shocks, so their outcomes are independent. Second, because $H$ is common to all tuples, and the primitives and shocks are i.i.d., the data are invariant to relabeling the agents: for every permutation $\pi$ of $[N]$,

$$\bigl(X_{\pi(i)},\,Y_{\pi(\mathbf{i}_{p})}\bigr)_{i\in[N],\,\mathbf{i}_{p}\in\mathcal{P}_{p,N}}\overset{d}{=}\bigl(X_{i},\,Y_{\mathbf{i}_{p}}\bigr)_{i\in[N],\,\mathbf{i}_{p}\in\mathcal{P}_{p,N}},$$

with $\pi(\mathbf{i}_{p}):=(\pi(i_{1}),\dots,\pi(i_{p}))$.

The statistical problem is to estimate the regression function

$$m(w):=E[Y_{\mathbf{i}_{p}}\mid X_{\mathbf{i}_{p}}=w]$$

for $w\in\mathbb{R}^{d_{W}}$ when the only restriction on it is that it belongs to a Hölder class of functions. The framework covers any polyadic outcome of the form (1). I use the conditional subgraph probability in Example 2.1 as a running example throughout the paper, and show how the conditions simplify in this more structured case.

###### Definition 2.1 (Hölder smoothness).

Let $\beta,L>0$, and let $\ell:=\max\{r\in\mathbb{Z}:r<\beta\}$. For a multi-index $\eta=(\eta_{1},\dots,\eta_{d_{W}})$, write $|\eta|:=\eta_{1}+\cdots+\eta_{d_{W}}$ and the derivative

$$D^{\eta}:=\frac{\partial^{|\eta|}}{\partial w_{1}^{\eta_{1}}\cdots\partial w_{d_{W}}^{\eta_{d_{W}}}}.$$

A function $a:\mathbb{R}^{d_{W}}\to\mathbb{R}$ belongs to $\Sigma(\beta,L)$ if it is $\ell$ times continuously differentiable and, for every multi-index $\eta$ with $|\eta|=\ell$ and all $w,w^{\prime}\in\mathbb{R}^{d_{W}}$,

$$|D^{\eta}a(w)-D^{\eta}a(w^{\prime})|\leq L\|w-w^{\prime}\|_{\infty}^{\beta-\ell}.$$

For an open set $\mathcal{U}\subseteq\mathbb{R}^{d_{W}}$, a function belongs to $\Sigma(\beta,L)$ on $\mathcal{U}$ if it is $\ell$ times continuously differentiable on $\mathcal{U}$ and the inequality holds for all $w,w^{\prime}\in\mathcal{U}$.

Let $K:\mathbb{R}^{d_{W}}\to\mathbb{R}$ be a fixed multivariate kernel and $h_{N}$ a bandwidth sequence with $h_{N}\to 0$. A common choice is the product kernel $K(u)=\prod_{a=1}^{p}k(u_{a})$ for $u=(u_{1}^{\prime},\dots,u_{p}^{\prime})^{\prime}$, built from a kernel $k$ on $\mathbb{R}^{d_{X}}$; for $d_{X}=1$, common choices of $k$ are the Epanechnikov kernel $k(t)=\frac{3}{4}(1-t^{2})\mathbf{1}\{|t|\leq 1\}$ and the Gaussian kernel $k(t)=(2\pi)^{-1/2}e^{-t^{2}/2}$.

The kernel weight of a tuple $\mathbf{i}_{p}\in\mathcal{P}_{p,N}$ at $w\in\mathbb{R}^{d_{W}}$ is

$$K_{\mathbf{i}_{p}}(w):=h_{N}^{-d_{W}}K\!\left(\frac{X_{\mathbf{i}_{p}}-w}{h_{N}}\right).$$

For $w=(w_{1}^{\prime},\dots,w_{p}^{\prime})^{\prime}$, let $f_{W}(w):=\prod_{a=1}^{p}f(w_{a})$ be the density of $X_{\mathbf{i}_{p}}$, and let $\Psi(w):=m(w)f_{W}(w)$. Define the kernel-weighted averages

$$\hat{\Psi}_{N}(w):=\frac{1}{M_{N}}\sum_{\mathbf{i}_{p}\in\mathcal{P}_{p,N}}K_{\mathbf{i}_{p}}(w)Y_{\mathbf{i}_{p}},\qquad\hat{f}_{N}(w):=\frac{1}{M_{N}}\sum_{\mathbf{i}_{p}\in\mathcal{P}_{p,N}}K_{\mathbf{i}_{p}}(w),$$

which estimate $\Psi(w)$ and $f_{W}(w)$. I estimate $m(w)$ by their ratio, a subgraph analogue of the Nadaraya-Watson estimator

$$\hat{m}_{N}(w):=\frac{\hat{\Psi}_{N}(w)}{\hat{f}_{N}(w)}=\frac{\sum_{\mathbf{i}_{p}\in\mathcal{P}_{p,N}}K_{\mathbf{i}_{p}}(w)Y_{\mathbf{i}_{p}}}{\sum_{\mathbf{i}_{p}\in\mathcal{P}_{p,N}}K_{\mathbf{i}_{p}}(w)}.$$

###### Example 2.1 (Conditional subgraph probability).

The leading example concerns the conditionally independent dyad (CID) network formation model, in which agents $i\neq j$ are linked according to the binary variable $D_{ij}:=\mathbf{1}\{V_{\{i,j\}}\leq g(X_{i},X_{j},U_{i},U_{j})\}$, and the links are independent Bernoulli variables conditional on the primitives. The graphon $g$ is symmetric in its two agents, measurable, and takes values in $[0,1]$.

Let $G_{N}$ be the graph of $N$ agents with adjacency matrix $(D_{ij})$. Define $G_{N}[\mathbf{i}_{p}]$ to be the subgraph induced by the $p$ agents in $\mathbf{i}_{p}$, and let $\simeq$ denote graph isomorphism.

The polyadic outcome of the running example is the subgraph indicator $Y_{\mathbf{i}_{p},S}:=\mathbf{1}\{G_{N}[\mathbf{i}_{p}]\simeq S\}$ for a fixed graph $S$ on $p$ vertices, such as a triangle when $p=3$. Since each $D_{i_{a}i_{b}}$ is a function of $\Xi_{i_{a}}$, $\Xi_{i_{b}}$, and $V_{\{i_{a},i_{b}\}}$, the indicator has the form (1). Its regression function $m(w)$ is the conditional subgraph probability

$$P(S,w):=E[\mathbf{1}\{G_{N}[\mathbf{i}_{p}]\simeq S\}\mid X_{\mathbf{i}_{p}}=w]=P\bigl(G_{N}[\mathbf{i}_{p}]\simeq S\mid X_{\mathbf{i}_{p}}=w\bigr).$$

Explicitly, conditional on $X_{\mathbf{i}_{p}}=w$ and on the latent variables $U_{1},\dots,U_{p}$ of the agents in positions $1,\dots,p$, agents $a$ and $b$ are linked independently with probability $g(w_{a},w_{b},U_{a},U_{b})$. Summing over the labeled graphs $G$ on $\{1,\dots,p\}$ that are isomorphic to $S$, with adjacency indicators $G_{ab}$, and integrating over the independent uniform $U_{1},\dots,U_{p}$ gives

$$P(S,w)=E\Bigl[\sum_{G\simeq S}\prod_{1\leq a<b\leq p}g(w_{a},w_{b},U_{a},U_{b})^{G_{ab}}\bigl(1-g(w_{a},w_{b},U_{a},U_{b})\bigr)^{1-G_{ab}}\Bigr].$$

For instance, for a triangle,

$$P(\text{triangle},w)=E\bigl[g(w_{1},w_{2},U_{1},U_{2})\,g(w_{1},w_{3},U_{1},U_{3})\,g(w_{2},w_{3},U_{2},U_{3})\bigr].$$

The estimator $\hat{m}_{N}(w)$, denoted $\hat{P}_{N}(S,w)$, is

$$\hat{P}_{N}(S,w)=\frac{\sum_{\mathbf{i}_{p}\in\mathcal{P}_{p,N}}K_{\mathbf{i}_{p}}(w)\,\mathbf{1}\{G_{N}[\mathbf{i}_{p}]\simeq S\}}{\sum_{\mathbf{i}_{p}\in\mathcal{P}_{p,N}}K_{\mathbf{i}_{p}}(w)},$$

the fraction of $p$-tuples whose induced subgraph is isomorphic to $S$, in which each tuple is weighted by $K_{\mathbf{i}_{p}}(w)$, the kernel weight of its stacked covariates at $w$. Tuples whose covariates lie far from $w$ receive little or no weight, so $\hat{P}_{N}(S,w)$ is a local version of the sample frequency of $S$ with covariates $w$.

## 3 Rates of convergence

This section derives the rates of convergence of $\hat{m}_{N}(w)$ in three steps. Section 3.1 bounds the variance of the kernel numerator at a fixed point. Section 3.2 strengthens this to a uniform bound over a region that expands at a polynomial rate. Section 3.3 combines the uniform bounds for the numerator and the denominator to obtain the uniform rate of $\hat{m}_{N}(w)$.

Two conventions for tuples are used throughout. First, set operations on tuples ($\cup$, $\cap$, $\setminus$, $\subseteq$, $\in$) apply to the sets of their entries. Second, a set used as a subscript selects the corresponding elements of a vector: for a set $A$ of agents, $X_{A}$ and $x_{A}$ stack the covariates of the agents in $A$, so that $X_{\mathbf{i}_{p}\cup\mathbf{j}_{p}}$ collects the covariates of the agents that appear in $\mathbf{i}_{p}$ or $\mathbf{j}_{p}$. I begin with two mild regularity conditions.

###### Assumption 3.1 (Regularity conditions).

1.  (i) The covariate density is bounded: $\sup_{x\in\mathbb{R}^{d_{X}}}f(x)\leq B_{1}<\infty.$

2.  (ii) For all $\mathbf{i}_{p},\mathbf{j}_{p}\in\mathcal{P}_{p,N}$ that share at least one agent,

    $$\sup_{x_{\mathbf{i}_{p}\cup\mathbf{j}_{p}}}E\!\left[|Y_{\mathbf{i}_{p}}Y_{\mathbf{j}_{p}}|\,\middle|\,X_{\mathbf{i}_{p}\cup\mathbf{j}_{p}}=x_{\mathbf{i}_{p}\cup\mathbf{j}_{p}}\right]\prod_{d\in\mathbf{i}_{p}\cup\mathbf{j}_{p}}f(x_{d})\leq B_{2}<\infty.$$

Part (i) is standard in kernel estimation. Part (ii) bounds the cross moments of outcomes on overlapping tuples, weighted by the joint density of the covariates involved.

###### Example (Example 2.1 continued).

In Example 2.1, part (i) of Assumption 3.1 is a condition on the covariates and is maintained. Because the outcome is a subgraph indicator with values in $\{0,1\}$, part (ii) holds with $B_{2}=\max\{1,B_{1}\}^{2p-1}$, since two tuples that share an agent involve at most $2p-1$ agents.

###### Assumption 3.2 (Kernel).

The kernel $K:\mathbb{R}^{d_{W}}\to\mathbb{R}$ satisfies:

1.  (i) $\int_{\mathbb{R}^{d_{W}}}|K(u)|\,du\leq C_{1}<\infty$.

2.  (ii) For every $A\subseteq\{1,\dots,p\}$, $\sup_{u_{A}}\int|K(u)|\,du_{\{1,\dots,p\}\setminus A}\leq C_{2}<\infty$.

3.  (iii) $\sup_{u\in\mathbb{R}^{d_{W}}}|K(u)|\leq K_{\max}<\infty$.

Parts (i) on integrability and (iii) on boundedness are standard in kernel estimation. Part (ii) requires that integrating $|K|$ over any subset of the $p$ blocks of its argument leaves a bounded function of the remaining blocks. In fact, it contains parts (i) and (iii) as the cases $A=\varnothing$ and $A=\{1,\dots,p\}$. The proofs use part (ii) whenever they condition on the covariates of some agents in a tuple and integrate out those of the others.

### 3.1 Variance bound

The first result bounds the variance of the kernel numerator at a fixed point.

###### Theorem 3.1 (Variance bound).

Under Assumptions 3.1 and 3.2, and the bandwidth condition $Nh_{N}^{d_{X}}\to\infty$, there exists a constant $M_{0}<\infty$ such that, for all sufficiently large $N$ and all $w\in\mathbb{R}^{d_{W}}$,

$$\Var\left[\hat{\Psi}_{N}(w)\right]\leq\frac{M_{0}}{Nh_{N}^{d_{X}}}.$$

The proof is in Appendix B. The idea is to group the pairs of tuples in the variance by the number $k$ of agents they share. There are $O(N^{2p-k})$ such pairs, and the covariance of their kernel-weighted outcomes is of order $h_{N}^{-kd_{X}}$. After normalization, the pairs that share a single agent dominate and give the bound. Notice that the bound has an effective sample-size interpretation. About $N^{p}h_{N}^{pd_{X}}$ ordered tuples are within the bandwidth of $w$, so if their outcomes were independent, the variance of $\hat{\Psi}_{N}(w)$ would be of order $(N^{p}h_{N}^{pd_{X}})^{-1}$. Theorem 3.1 gives $(Nh_{N}^{d_{X}})^{-1}$ instead: the effective number of observations is the number of agents in the kernel window, not the number of tuples.

### 3.2 Uniform convergence of the kernel numerator

Uniform convergence of $\hat{\Psi}_{N}(w)$ requires higher moments of the outcomes and a smoothness condition on the kernel. Let $\|\cdot\|$ denote the sup norm on $\mathbb{R}^{d_{W}}$.

###### Assumption 3.3 (Regularity conditions).

Assume that:

1.  (i) For some $s>2$, $E|Y_{\mathbf{i}_{p}}|^{s}\leq B_{3}<\infty$, and $\sup_{x_{\mathbf{i}_{p}}}E\left[|Y_{\mathbf{i}_{p}}|^{s}\mid X_{\mathbf{i}_{p}}=x_{\mathbf{i}_{p}}\right]\prod_{d\in\mathbf{i}_{p}}f(x_{d})\leq B_{2,s}<\infty$ for all $\mathbf{i}_{p}\in\mathcal{P}_{p,N}$.

2.  (ii) For some $\Lambda_{1}<\infty$ and $L_{K}<\infty$, $K(u)=0$ for $\|u\|>L_{K}$, and $|K(u)-K(v)|\leq\Lambda_{1}\|u-v\|$ for all $u,v\in\mathbb{R}^{d_{W}}$.

Assumption 3.3(i) strengthens the moment conditions in Assumption 3.1. Assumption 3.3(ii) coincides with the compactly supported case of Assumption 3 in Hansen (2008). It provides the envelope that the covering argument in the proof requires: for all $\|w_{1}-w_{2}\|\leq\delta\leq L_{K}$, $|K(w_{2})-K(w_{1})|\leq\delta K^{*}(w_{1})$, where $K^{*}(u):=\Lambda_{1}\mathbf{1}\{\|u\|\leq 2L_{K}\}$. Indeed, if $\|w_{1}\|>2L_{K}$, both $K(w_{1})$ and $K(w_{2})$ vanish, and otherwise the Lipschitz bound applies. The envelope $K^{*}$ is bounded, integrable, and compactly supported, so it satisfies Assumption 3.2 as well.

Define $a_{N}:=(\ln N/(Nh_{N}^{d_{X}}))^{1/2}$. The proof truncates the outcomes at a threshold $\tau_{N}$, which must be large enough for the truncation error to be negligible and small enough for the truncated statistic to concentrate. Two sequences describe the admissible range. Let $\phi_{N}\to\infty$, for example $\phi_{N}=(\ln(\ln N))^{2}\ln N$, and define

$$\underline{\tau}_{N}:=\max\left\{a_{N}^{-1/(s-1)},\;\min\left[(a_{N}h_{N}^{pd_{X}})^{-1/(s-1)},\;(N^{p}\phi_{N})^{1/s}\right]\right\},$$

and

$$\overline{\tau}_{N}:=\min\left\{a_{N}^{-1},\;\min_{2\leq k\leq p}\left(\frac{N}{\ln N}\right)^{k/2}h_{N}^{(2k-1)d_{X}/2}\right\}.$$

For positive sequences $x_{N}$ and $y_{N}$, $x_{N}\ll y_{N}$, or equivalently $y_{N}\gg x_{N}$, means that $x_{N}/y_{N}\to 0$, and $x_{N}\asymp y_{N}$ means that $x_{N}/y_{N}$ is bounded away from zero and infinity.

###### Theorem 3.2 (Uniform convergence in probability).

Under Assumptions 3.1, 3.2, and 3.3, and the bandwidth conditions $(N/\ln N)h_{N}^{d_{X}}\to\infty$ and $\underline{\tau}_{N}\ll\overline{\tau}_{N}$, for any $q>0$ and any sequence $c_{N}$ with $0<c_{N}\leq N^{q}$,

$$\sup_{\|w\|\leq c_{N}}\left|\hat{\Psi}_{N}(w)-E\hat{\Psi}_{N}(w)\right|=O_{p}(a_{N}).$$

The theorem establishes convergence in probability uniformly over any ball whose radius grows at most polynomially, including a fixed ball. The proof is in Appendix C, in which I split $\hat{\Psi}_{N}$ into a statistic in which the outcomes are truncated at $\tau_{N}$ and a residual. The centered truncated statistic is the sum of a $U$-statistic of order $p$ in the agent primitives and a link-shock remainder, which has mean zero given the agent primitives. Bernstein’s inequality controls the Hájek projection of the $U$-statistic, the concentration inequalities of Arcones and Giné (1993) control its higher-order canonical projections, and McDiarmid’s bounded-differences inequality, applied conditionally on the agent primitives, controls the link-shock remainder. These bounds require $\tau_{N}$ to be small. The residual is controlled through its expected supremum or the probability that it is nonzero, which requires $\tau_{N}$ to be large. The condition $\underline{\tau}_{N}\ll\overline{\tau}_{N}$ ensures that a threshold satisfying both requirements exists, and a covering argument as in Hansen (2008) extends the bounds from a fixed point to the supremum over the region.

###### Example (Example 2.1 continued).

In Example 2.1, the outcome is a subgraph indicator bounded by $1$, which simplifies the conditions of Theorem 3.2. Assumption 3.3(i) holds for every $s$, with $B_{3}=1$ and $B_{2,s}=\max\{1,B_{1}\}^{p}$. With $\tau_{N}>1$, the truncation in the proof has no effect, so the lower restriction on $\tau_{N}$ is not needed, and the upper restrictions in $\overline{\tau}_{N}$ reduce to

$$\left(\frac{N}{\ln N}\right)^{k/2}h_{N}^{(2k-1)d_{X}/2}\to\infty,$$

for $k=2,\dots,p$. Since $h_{N}\to 0$, the strongest of these restrictions is attained at $k=p$, which is $(N/\ln N)h_{N}^{(2-1/p)d_{X}}\to\infty.$ For $h_{N}\asymp(\ln N/N)^{1/(2\beta+d_{X})}$, the bandwidth choice in Theorem 3.3, this condition holds if and only if $\beta>(p-1)d_{X}/(2p)$. For triangles with scalar covariates, the condition is $(N/\ln N)h_{N}^{5/3}\to\infty$.

### 3.3 Uniform convergence of the Nadaraya-Watson estimator

I now turn to the regression estimator $\hat{m}_{N}(w)=\hat{\Psi}_{N}(w)/\hat{f}_{N}(w)$. Theorem 3.2 controls the stochastic error of the numerator and the denominator. A smoothing bias arises because the kernel averages over a neighborhood of $w$; controlling it requires a higher-order kernel.

###### Assumption 3.4 (Higher-order kernel).

The kernel satisfies $\int_{\mathbb{R}^{d_{W}}}K(u)\,du=1$, and, for every multi-index $\eta=(\eta_{1},\dots,\eta_{d_{W}})\in\mathbb{Z}_{+}^{d_{W}}$ with $1\leq|\eta|<\beta$, $\int_{\mathbb{R}^{d_{W}}}u^{\eta}K(u)\,du=0$, where $u^{\eta}:=u_{1}^{\eta_{1}}\cdots u_{d_{W}}^{\eta_{d_{W}}}$. Also, $\int_{\mathbb{R}^{d_{W}}}\|u\|^{\beta}|K(u)|\,du<\infty$.

I now give a uniform convergence result for the regression estimator over a sequence of expanding sets. With $c_{N}$ as in Theorem 3.2, define $\delta_{N}:=\inf_{\|w\|\leq c_{N}}f_{W}(w)$ and

$$a_{N}^{*}:=\left(\frac{\ln N}{Nh_{N}^{d_{X}}}\right)^{1/2}+h_{N}^{\beta}.$$

###### Theorem 3.3 (Uniform convergence in probability of the Nadaraya-Watson estimator).

Suppose that $f_{W},m\in\Sigma(\beta,L)$, $m$ is bounded, $\delta_{N}>0$, and $\delta_{N}^{-1}a_{N}^{*}\to 0$. Under the assumptions of Theorem 3.2 and Assumption 3.4,

$$\sup_{\|w\|\leq c_{N}}|\hat{m}_{N}(w)-m(w)|=O_{p}(\delta_{N}^{-1}a_{N}^{*}).$$

If, in addition, $h_{N}\asymp(\ln N/N)^{1/(2\beta+d_{X})}$ satisfies the bandwidth conditions of Theorem 3.2, then

$$\sup_{\|w\|\leq c_{N}}|\hat{m}_{N}(w)-m(w)|=O_{p}\left(\delta_{N}^{-1}\left(\frac{\ln N}{N}\right)^{\beta/(2\beta+d_{X})}\right).$$

The proof is in Appendix E. Notice that the additional term $\delta_{N}^{-1}$ comes from the estimated density. Because $f_{W}$ integrates to one, $\delta_{N}(2c_{N})^{d_{W}}\leq 1$, so $\delta_{N}\to 0$ whenever $c_{N}\to\infty$, i.e., the density must decay somewhere on a growing region. Theorem 3.3 allows this because $\delta_{N}$ enters the rate. For light-tailed covariates, the decay is fast. For example, with standard Gaussian covariates, $\delta_{N}$ is of order $\exp(-d_{W}c_{N}^{2}/2)$, and $\delta_{N}^{-1}a_{N}^{*}\to 0$ allows $c_{N}$ to grow at most like $(\ln N)^{1/2}$. The leading case is a fixed $c_{N}$ such that $f_{W}$ is bounded away from zero on $\{w:\|w\|\leq c_{N}\}$. Then $\delta_{N}$ is a positive constant, and the rate is $O_{p}(a_{N}^{*})$, which equals $(\ln N/N)^{\beta/(2\beta+d_{X})}$ for the balanced bandwidth.

###### Example (Example 2.1 continued).

Theorem 3.3 applies to the conditional subgraph probability in Example 2.1 when $f$ and $g(\cdot,\cdot,u,u^{\prime})$ are smooth enough, uniformly in $(u,u^{\prime})$, that $f_{W}$ and $P(S,\cdot)$ belong to $\Sigma(\beta,L)$. For triangles with scalar covariates and $\beta=2$, on a fixed ball on which $f_{W}$ is bounded away from zero, the balanced bandwidth gives $\hat{P}_{N}(S,w)$ the rate $(\ln N/N)^{2/5}$, the rate of a one-dimensional problem, although $P(S,\cdot)$ is a function of three covariates. With $N$ i.i.d. observations of three regressors, the optimal rate would be $(\ln N/N)^{2/7}$.

## 4 Pointwise asymptotic normality

In this section, I prove a pointwise asymptotic normality result for the estimator at the rate $(Nh_{N}^{d_{X}})^{1/2}$. Since the estimator $\hat{m}_{N}(w)=\hat{\Psi}_{N}(w)/\hat{f}_{N}(w)$ is a ratio of two random quantities built from the same kernel weights on the same tuples, it is convenient to treat the numerator and denominator jointly. Let

$$\hat{A}_{N}(w):=\begin{pmatrix}\hat{\Psi}_{N}(w)\\[2.0pt]
\hat{f}_{N}(w)\end{pmatrix},\qquad A(w):=\begin{pmatrix}\Psi(w)\\[2.0pt]
f_{W}(w)\end{pmatrix},$$

so that $\hat{m}_{N}(w)=r(\hat{A}_{N}(w))$ and $m(w)=r(A(w))$ with $r(a,b):=a/b$. The proof uses the Hájek reduction of $\hat{A}_{N}(w)$ as a sum of the first Hoeffding projections over agents. For agent primitives $\xi$ and any $\mathbf{i}_{p}\in\mathcal{P}_{p,N}$, define

$$h_{N,1}(\xi;w):=\frac{1}{p}\sum_{a=1}^{p}E\!\left[K_{\mathbf{i}_{p}}(w)\begin{pmatrix}Y_{\mathbf{i}_{p}}\\
1\end{pmatrix}\,\middle|\,\Xi_{i_{a}}=\xi\right]-E\!\left[K_{\mathbf{i}_{p}}(w)\begin{pmatrix}Y_{\mathbf{i}_{p}}\\
1\end{pmatrix}\right].$$

Lemma F.1 in Appendix F shows

$$\hat{A}_{N}(w)-E\hat{A}_{N}(w)=\frac{p}{N}\sum_{i=1}^{N}h_{N,1}(\Xi_{i};w)+o_{p}\bigl((Nh_{N}^{d_{X}})^{-1/2}\bigr).$$

Conditioning on one agent localizes only the $d_{X}$ coordinates of its covariates, so $\Var\left[h_{N,1}(\Xi_{1};w)\right]$ is of order $h_{N}^{-d_{X}}$ (coinciding with the $k=1$ bound in Theorem 3.1). Hence, the leading term in (3) has covariance of order $(Nh_{N}^{d_{X}})^{-1}$. The next assumption asks that this covariance has a limit.

###### Assumption 4.1 (Limiting first-projection variance).

At the fixed point $w$ with $f_{W}(w)>0$, the limit $\Omega(w):=\lim_{N\to\infty}p^{2}h_{N}^{d_{X}}\Var\left[h_{N,1}(\Xi_{1};w)\right]<\infty$. And $\sigma_{m}^{2}(w):=\nabla r(A(w))^{\prime}\Omega(w)\nabla r(A(w))>0$, where $\nabla r(A(w))=(f_{W}(w)^{-1},\,-m(w)f_{W}(w)^{-1})^{\prime}$.

###### Theorem 4.1 (Pointwise asymptotic distribution).

Fix $w$ with $f_{W}(w)>0$, and suppose $f_{W}$ and $m$ belong to $\Sigma(\beta,L)$ on an open neighborhood of $w$. Suppose Assumptions 3.1, 3.2, 3.3(i), 3.4, and 4.1 hold, and $Nh_{N}^{d_{X}}\to\infty$. Let $m_{N}^{0}(w):=E\hat{\Psi}_{N}(w)/E\hat{f}_{N}(w)$. Then

$$\sqrt{Nh_{N}^{d_{X}}}\bigl(\hat{m}_{N}(w)-m_{N}^{0}(w)\bigr)\to_{d}N(0,\sigma_{m}^{2}(w)).$$

If, in addition, $\sqrt{Nh_{N}^{d_{X}}}\,h_{N}^{\beta}\to 0$, then

$$\sqrt{Nh_{N}^{d_{X}}}\bigl(\hat{m}_{N}(w)-m(w)\bigr)\to_{d}N(0,\sigma_{m}^{2}(w)).$$

The proof, in Appendix F, has four steps.

1.  (i) *Hájek reduction.* Lemma F.1 proves (3).

2.  (ii) *Central limit theorem for $\hat{A}_{N}(w)$.* The leading term in (3) is a sum of $N$ i.i.d. vectors with covariance converging to $\Omega(w)$ by Assumption 4.1. The Lyapunov condition

    $$\sum_{i=1}^{N}E\bigl\|p\sqrt{h_{N}^{d_{X}}/N}\,h_{N,1}(\Xi_{i};w)\bigr\|^{s}=O\bigl((Nh_{N}^{d_{X}})^{1-s/2}\bigr)\to 0$$

    follows from the $s$-th moment bound in Assumption 3.3(i) and the partial-integration bound of Assumption 3.2(ii), so the Lindeberg–Feller theorem gives $\sqrt{Nh_{N}^{d_{X}}}(\hat{A}_{N}(w)-E\hat{A}_{N}(w))\to_{d}N(0,\Omega(w))$.

3.  (iii) *Delta method.* Since $f_{W}(w)>0$, $\hat{f}_{N}(w)$ is positive with probability tending to one, and the delta method applied to $r$ gives the first conclusion: asymptotic normality of $\hat{m}_{N}(w)$ centered at $m_{N}^{0}(w)$, with variance $\nabla r(A(w))^{\prime}\Omega(w)\nabla r(A(w))=\sigma_{m}^{2}(w)$.

4.  (iv) *Undersmoothing.* Lemma E.1 gives the bias calculation $E\hat{A}_{N}(w)-A(w)=O(h_{N}^{\beta})$ and hence $m_{N}^{0}(w)-m(w)=O(h_{N}^{\beta})$. Under $\sqrt{Nh_{N}^{d_{X}}}\,h_{N}^{\beta}\to 0$ this is negligible at the $(Nh_{N}^{d_{X}})^{-1/2}$ scale, which gives the second conclusion of asymptotic normality of $\hat{m}_{N}(w)$ centered at $m(w)$.

## 5 Conclusion

This paper studies nonparametric regression for polyadic outcomes, which are defined on groups of a fixed number of agents. I establish a variance bound, uniform convergence rates in probability, and pointwise asymptotic normality for the subgraph analogue of the Nadaraya-Watson kernel regression estimator. The framework nests dyadic regression. Its leading application is the conditional probability that a group of agents forms a given subgraph, such as a triangle, but the results apply to any polyadic outcome. Two questions remain open. The minimax lower bound of Graham et al. (2021) has not been extended to $p\geq 3$. Also, Theorem 4.1 is only a starting point for inference, and consistent variance estimation needs further study.

## Appendix A Notation

Extending the notation of Section 2 to tuples of length $r\leq p$, let $\mathcal{P}_{r,N}$ be the set of ordered $r$-tuples of distinct elements of $[N]$, and let $\mathcal{C}_{r,N}:=\{(q_{1},\ldots,q_{r}):1\leq q_{1}<\cdots<q_{r}\leq N\}$ be the set of unordered $r$-tuples. For $\mathbf{q}_{p}\in\mathcal{C}_{p,N}$, let $\mathcal{P}(\mathbf{q}_{p})\subset\mathcal{P}_{p,N}$ be the set of its $p!$ orderings. Throughout the appendix, $C$ denotes a generic positive constant that depends on neither $N$ nor $w$ and whose value may change from line to line.

## Appendix B Proof of Theorem 3.1

###### Proof.

Grouping the ordered tuples by the set of their entries gives

$$\hat{\Psi}_{N}(w)=\binom{N}{p}^{-1}\sum_{\mathbf{q}_{p}\in\mathcal{C}_{p,N}}Z_{N,\mathbf{q}_{p}}(w),$$

with $Z_{N,\mathbf{q}_{p}}(w):=\frac{1}{p!}\sum_{\mathbf{i}_{p}\in\mathcal{P}(\mathbf{q}_{p})}K_{\mathbf{i}_{p}}(w)Y_{\mathbf{i}_{p}}.$

Hence

$$\Var\left[\hat{\Psi}_{N}(w)\right]=\binom{N}{p}^{-2}\sum_{\mathbf{q}_{p}\in\mathcal{C}_{p,N}}\sum_{\mathbf{r}_{p}\in\mathcal{C}_{p,N}}\Cov\bigl(Z_{N,\mathbf{q}_{p}}(w),Z_{N,\mathbf{r}_{p}}(w)\bigr).$$

For $k=0,1,\dots,p$, define the overlap class

$$\mathcal{I}_{N,k}:=\left\{(\mathbf{q}_{p},\mathbf{r}_{p})\in\mathcal{C}_{p,N}^{2}:|\mathbf{q}_{p}\cap\mathbf{r}_{p}|=k\right\}.$$

Then

$$\Var\left[\hat{\Psi}_{N}(w)\right]=\binom{N}{p}^{-2}\sum_{k=0}^{p}\sum_{(\mathbf{q}_{p},\mathbf{r}_{p})\in\mathcal{I}_{N,k}}\Cov\bigl(Z_{N,\mathbf{q}_{p}}(w),Z_{N,\mathbf{r}_{p}}(w)\bigr).$$

If $k=0$, the two tuples depend on disjoint collections of agent primitives and link shocks. Consequently, $\Cov\bigl(Z_{N,\mathbf{q}_{p}}(w),Z_{N,\mathbf{r}_{p}}(w)\bigr)=0$. Only the classes $k=1,\dots,p$ contribute to the variance.

For $1\leq k\leq p-1$, fix $(\mathbf{q}_{p},\mathbf{r}_{p})\in\mathcal{I}_{N,k}$. By (2), I may relabel the agents and assume $\mathbf{q}_{p}=(q_{1},\dots,q_{p})$ and $\mathbf{r}_{p}=(q_{1},\dots,q_{k},r_{k+1},\dots,r_{p})$. Then

$$\left|\Cov\bigl(Z_{N,\mathbf{q}_{p}}(w),Z_{N,\mathbf{r}_{p}}(w)\bigr)\right|\leq E\left|Z_{N,\mathbf{q}_{p}}(w)Z_{N,\mathbf{r}_{p}}(w)\right|+\left|EZ_{N,\mathbf{q}_{p}}(w)\right|\left|EZ_{N,\mathbf{r}_{p}}(w)\right|.$$

I bound these two terms separately.

First, I show that $\sup_{w\in\mathbb{R}^{d_{W}}}\left|EZ_{N,\mathbf{q}_{p}}(w)\right|$ is bounded. By the triangle inequality,

$$\left|EZ_{N,\mathbf{q}_{p}}(w)\right|\leq\frac{1}{p!}\sum_{\mathbf{i}_{p}\in\mathcal{P}(\mathbf{q}_{p})}E\left|K_{\mathbf{i}_{p}}(w)Y_{\mathbf{i}_{p}}\right|.$$

Fix $\mathbf{i}_{p}\in\mathcal{P}(\mathbf{q}_{p})$. Conditioning on $X_{\mathbf{i}_{p}}$ and writing $x_{\mathbf{i}_{p}}$ for a value of $X_{\mathbf{i}_{p}}$ gives

$$E\left|K_{\mathbf{i}_{p}}(w)Y_{\mathbf{i}_{p}}\right|=h_{N}^{-d_{W}}\int\left|K\!\left(\frac{x_{\mathbf{i}_{p}}-w}{h_{N}}\right)\right|m_{1}(x_{\mathbf{i}_{p}})\prod_{d\in\mathbf{q}_{p}}f(x_{d})\,dx_{\mathbf{q}_{p}},$$

where $m_{r}(x_{\mathbf{i}_{p}}):=E[|Y_{\mathbf{i}_{p}}|^{r}\mid X_{\mathbf{i}_{p}}=x_{\mathbf{i}_{p}}]$ denotes the conditional absolute moment of order $r$. By Jensen’s inequality, $m_{1}\leq m_{2}^{1/2}$, so

$$m_{1}(x_{\mathbf{i}_{p}})\prod_{d\in\mathbf{q}_{p}}f(x_{d})\leq\Bigl(m_{2}(x_{\mathbf{i}_{p}})\prod_{d\in\mathbf{q}_{p}}f(x_{d})\Bigr)^{1/2}\Bigl(\prod_{d\in\mathbf{q}_{p}}f(x_{d})\Bigr)^{1/2}\leq B_{2}^{1/2}B_{1}^{p/2},$$

where the last step applies Assumption 3.1 with both tuples equal to $\mathbf{i}_{p}$ and the density bound $f\leq B_{1}$. It follows that

$$E\left|K_{\mathbf{i}_{p}}(w)Y_{\mathbf{i}_{p}}\right|\leq B_{2}^{1/2}B_{1}^{p/2}h_{N}^{-d_{W}}\int\left|K\!\left(\frac{x_{\mathbf{i}_{p}}-w}{h_{N}}\right)\right|\,dx_{\mathbf{q}_{p}}.$$

The change of variables $u=(x_{\mathbf{i}_{p}}-w)/h_{N}$, with $dx_{\mathbf{q}_{p}}=h_{N}^{d_{W}}\,du$, and Assumption 3.2(i) give

$$h_{N}^{-d_{W}}\int\left|K\!\left(\frac{x_{\mathbf{i}_{p}}-w}{h_{N}}\right)\right|\,dx_{\mathbf{q}_{p}}=\int_{\mathbb{R}^{d_{W}}}|K(u)|\,du\leq C_{1}.$$

Thus $E\left|K_{\mathbf{i}_{p}}(w)Y_{\mathbf{i}_{p}}\right|\leq B_{2}^{1/2}B_{1}^{p/2}C_{1}$. This bound is uniform in $w$, $N$, and $\mathbf{i}_{p}$, so $\sup_{w\in\mathbb{R}^{d_{W}}}|EZ_{N,\mathbf{q}_{p}}(w)|$ is bounded, as desired. As a result, since $h_{N}\to 0$, for all sufficiently large $N$,

$$\left|EZ_{N,\mathbf{q}_{p}}(w)\right|\left|EZ_{N,\mathbf{r}_{p}}(w)\right|\leq Ch_{N}^{-kd_{X}}.$$

Second,

$$E\left|Z_{N,\mathbf{q}_{p}}(w)Z_{N,\mathbf{r}_{p}}(w)\right|\leq\frac{1}{(p!)^{2}}\sum_{\mathbf{i}_{p}\in\mathcal{P}(\mathbf{q}_{p})}\sum_{\mathbf{j}_{p}\in\mathcal{P}(\mathbf{r}_{p})}E\left|K_{\mathbf{i}_{p}}(w)Y_{\mathbf{i}_{p}}K_{\mathbf{j}_{p}}(w)Y_{\mathbf{j}_{p}}\right|.$$

For fixed $\mathbf{i}_{p},\mathbf{j}_{p}$,

$$E\left|K_{\mathbf{i}_{p}}(w)Y_{\mathbf{i}_{p}}K_{\mathbf{j}_{p}}(w)Y_{\mathbf{j}_{p}}\right|$$ $$\quad=h_{N}^{-2pd_{X}}\int E\!\left[|Y_{\mathbf{i}_{p}}Y_{\mathbf{j}_{p}}|\,\middle|\,X_{\mathbf{q}_{p}\cup\mathbf{r}_{p}}=x_{\mathbf{q}_{p}\cup\mathbf{r}_{p}}\right]\left|K\!\left(\frac{x_{\mathbf{i}_{p}}-w}{h_{N}}\right)\right|\left|K\!\left(\frac{x_{\mathbf{j}_{p}}-w}{h_{N}}\right)\right|\prod_{d\in\mathbf{q}_{p}\cup\mathbf{r}_{p}}f(x_{d})\,dx_{d}$$ $$\quad\leq B_{2}h_{N}^{-2pd_{X}}\int\left|K\!\left(\frac{x_{\mathbf{i}_{p}}-w}{h_{N}}\right)\right|\left|K\!\left(\frac{x_{\mathbf{j}_{p}}-w}{h_{N}}\right)\right|\,dx_{\mathbf{q}_{p}\cup\mathbf{r}_{p}}$$ $$\quad\leq B_{2}h_{N}^{-kd_{X}}\int|K(u_{\mathbf{q}_{p}})|\,|K(u_{\mathbf{r}_{p}})|\,du_{\mathbf{q}_{p}}\,du_{\mathbf{r}_{p}\setminus\mathbf{q}_{p}},$$

where the first inequality is by Assumption 3.1(ii) and the second by the change of variables in the covariates of the $2p-k$ distinct agents, which yields a factor $h_{N}^{(2p-k)d_{X}}$. Lastly, the remaining integral $\int|K(u_{\mathbf{q}_{p}})|\,|K(u_{\mathbf{r}_{p}})|\,du_{\mathbf{q}_{p}}\,du_{\mathbf{r}_{p}\setminus\mathbf{q}_{p}}$ is bounded by $C_{2}C_{1}$, uniformly in $w,\mathbf{i}_{p},\mathbf{j}_{p}$, which holds by integrating the $p-k$ coordinates corresponding to $\mathbf{r}_{p}\setminus\mathbf{q}_{p}$ in the second kernel and then applying Assumptions 3.2(ii) and 3.2(i). Hence,

$$E\left|Z_{N,\mathbf{q}_{p}}(w)Z_{N,\mathbf{r}_{p}}(w)\right|\leq Ch_{N}^{-kd_{X}}.$$

Combining the two bounds proves that for $1\leq k\leq p-1$,

$$\sup_{(\mathbf{q}_{p},\mathbf{r}_{p})\in\mathcal{I}_{N,k}}\left|\Cov\bigl(Z_{N,\mathbf{q}_{p}}(w),Z_{N,\mathbf{r}_{p}}(w)\bigr)\right|\leq Ch_{N}^{-kd_{X}}.$$

For the diagonal class $k=p$, $\sup_{\mathbf{q}_{p}\in\mathcal{C}_{p,N}}\Var\left[Z_{N,\mathbf{q}_{p}}(w)\right]\leq\sup_{\mathbf{q}_{p}\in\mathcal{C}_{p,N}}E\bigl[Z_{N,\mathbf{q}_{p}}(w)^{2}\bigr].$ Using $(\sum_{m=1}^{p!}a_{m})^{2}\leq p!\sum_{m=1}^{p!}a_{m}^{2}$, exchangeability as in (2), and Assumption 3.2(iii),

$$E\bigl[Z_{N,\mathbf{q}_{p}}(w)^{2}\bigr]$$ $$\leq\frac{1}{p!}\sum_{\mathbf{i}_{p}\in\mathcal{P}(\mathbf{q}_{p})}E\left[K_{\mathbf{i}_{p}}(w)^{2}Y_{\mathbf{i}_{p}}^{2}\right]$$ $$\leq h_{N}^{-2pd_{X}}\int E\!\left[Y_{\mathbf{q}_{p}}^{2}\,\middle|\,X_{\mathbf{q}_{p}}=x_{\mathbf{q}_{p}}\right]K\!\left(\frac{x_{\mathbf{q}_{p}}-w}{h_{N}}\right)^{2}\prod_{d\in\mathbf{q}_{p}}f(x_{d})\,dx_{d}$$ $$\leq Ch_{N}^{-pd_{X}},$$

where the last inequality uses $K^{2}\leq K_{\max}|K|$, Assumption 3.1(ii) with $\mathbf{i}_{p}=\mathbf{j}_{p}$, and the change of variables above, so that $C=B_{2}C_{1}K_{\max}$. Therefore,

$$\sup_{\mathbf{q}_{p}\in\mathcal{C}_{p,N}}\Var\left[Z_{N,\mathbf{q}_{p}}(w)\right]\leq Ch_{N}^{-pd_{X}}.$$

For any fixed $\mathbf{q}_{p}\in\mathcal{C}_{p,N}$, the number of $\mathbf{r}_{p}\in\mathcal{C}_{p,N}$ sharing exactly $k$ agents is $\binom{p}{k}\binom{N-p}{p-k}$. Thus $|\mathcal{I}_{N,k}|=\binom{N}{p}\binom{p}{k}\binom{N-p}{p-k}$. Using (4) and (5), $\Var\left[\hat{\Psi}_{N}(w)\right]$ is bounded above by

$$\binom{N}{p}^{-2}\sum_{k=1}^{p-1}|\mathcal{I}_{N,k}|\sup_{(\mathbf{q}_{p},\mathbf{r}_{p})\in\mathcal{I}_{N,k}}\left|\Cov\bigl(Z_{N,\mathbf{q}_{p}}(w),Z_{N,\mathbf{r}_{p}}(w)\bigr)\right|+\binom{N}{p}^{-2}|\mathcal{I}_{N,p}|\sup_{\mathbf{q}_{p}\in\mathcal{C}_{p,N}}\Var\left[Z_{N,\mathbf{q}_{p}}(w)\right],$$

which is bounded by $C\binom{N}{p}^{-1}\sum_{k=1}^{p}\binom{p}{k}\binom{N-p}{p-k}h_{N}^{-kd_{X}}$. Since $p$ is fixed, for $k=1,\dots,p$

$$\frac{\binom{N-p}{p-k}}{\binom{N}{p}}=O(N^{-k}).$$

It follows that

$$\Var\left[\hat{\Psi}_{N}(w)\right]\leq C\sum_{k=1}^{p}N^{-k}h_{N}^{-kd_{X}}=\frac{C}{Nh_{N}^{d_{X}}}\sum_{j=0}^{p-1}(Nh_{N}^{d_{X}})^{-j}.$$

The bandwidth condition $Nh_{N}^{d_{X}}\to\infty$ bounds the last sum uniformly for all sufficiently large $N$. Hence there exists $M_{0}<\infty$ such that $\Var\left[\hat{\Psi}_{N}(w)\right]\leq M_{0}/(Nh_{N}^{d_{X}})$ for all $w\in\mathbb{R}^{d_{W}}$, as claimed. ∎

## Appendix C Proof of Theorem 3.2

### C.1 Truncation and decomposition

Let $\tau_{N}$ be a truncation threshold with $\underline{\tau}_{N}\ll\tau_{N}\ll\overline{\tau}_{N}$, which exists by the bandwidth condition $\underline{\tau}_{N}\ll\overline{\tau}_{N}$, and decompose $\hat{\Psi}_{N}(w)=\widetilde{\Psi}_{N}(w)+R_{N}(w)$, where

$$\widetilde{\Psi}_{N}(w)=\frac{1}{M_{N}}\sum_{\mathbf{i}_{p}\in\mathcal{P}_{p,N}}K_{\mathbf{i}_{p}}(w)Y_{\mathbf{i}_{p}}\mathbf{1}\{|Y_{\mathbf{i}_{p}}|<\tau_{N}\}$$

is the truncated statistic and $R_{N}(w)$ is the residual. Define

$$\widetilde{Z}_{N,\mathbf{q}_{p}}(w):=\frac{1}{p!}\sum_{\mathbf{i}_{p}\in\mathcal{P}(\mathbf{q}_{p})}K_{\mathbf{i}_{p}}(w)Y_{\mathbf{i}_{p}}\mathbf{1}\{|Y_{\mathbf{i}_{p}}|<\tau_{N}\},$$

so that

$$\widetilde{\Psi}_{N}(w)=\binom{N}{p}^{-1}\sum_{\mathbf{q}_{p}\in\mathcal{C}_{p,N}}\widetilde{Z}_{N,\mathbf{q}_{p}}(w).$$

The statistic $\widetilde{\Psi}_{N}$ is not a $U$-statistic, because $\widetilde{Z}_{N,\mathbf{q}_{p}}(w)$ depends not only on the primitives of the agents in $\mathbf{q}_{p}$ but also on the link shocks among them, which tuples sharing two or more agents have in common. Let $\Xi_{\mathbf{q}_{p}}:=(\Xi_{q}:q\in\mathbf{q}_{p})$. To separate the two sources of randomness, average out the link shocks and define the projected kernel:

$$\overline{Z}_{N,\mathbf{q}_{p}}(w):=E\bigl[\widetilde{Z}_{N,\mathbf{q}_{p}}(w)\,\big|\,\Xi_{\mathbf{q}_{p}}\bigr].$$

Then, I use the following decomposition

$$\widetilde{\Psi}_{N}(w)-E\widetilde{\Psi}_{N}(w)=U_{N}(w)+V_{N}(w),$$

where

$$U_{N}(w):=\binom{N}{p}^{-1}\sum_{\mathbf{q}_{p}\in\mathcal{C}_{p,N}}\left(\overline{Z}_{N,\mathbf{q}_{p}}(w)-E\overline{Z}_{N,\mathbf{q}_{p}}(w)\right)$$

and

$$V_{N}(w):=\binom{N}{p}^{-1}\sum_{\mathbf{q}_{p}\in\mathcal{C}_{p,N}}\left(\widetilde{Z}_{N,\mathbf{q}_{p}}(w)-\overline{Z}_{N,\mathbf{q}_{p}}(w)\right).$$

The term $U_{N}$ now is an order-$p$ $U$-statistic in the i.i.d. agent primitives. The term $V_{N}$ is the conditionally mean-zero remainder from link shocks.

Let $\theta_{N}(w):=E[\overline{Z}_{N,\{1,\dots,p\}}(w)]$. Define the canonical Hoeffding kernels recursively by

$$\tilde{h}_{N,1}(\xi_{1};w):=E[\overline{Z}_{N,\{1,\dots,p\}}(w)\mid\Xi_{1}=\xi_{1}]-\theta_{N}(w),$$

and, for $2\leq k\leq p$,

$$\tilde{h}_{N,k}(\xi_{1},\dots,\xi_{k};w):=E[\overline{Z}_{N,\{1,\dots,p\}}(w)\mid\Xi_{1}=\xi_{1},\dots,\Xi_{k}=\xi_{k}]-\theta_{N}(w)-\sum_{j=1}^{k-1}\sum_{\begin{subarray}{c}A\subseteq\{1,\dots,k\}\\
|A|=j\end{subarray}}\tilde{h}_{N,j}(\xi_{A};w).$$

Then

$$U_{N}(w)=\sum_{k=1}^{p}U_{N,k}(w),\qquad U_{N,k}(w):=\frac{\binom{p}{k}}{\binom{N}{k}}\sum_{\mathbf{q}_{k}\in\mathcal{C}_{k,N}}\tilde{h}_{N,k}(\Xi_{\mathbf{q}_{k}};w).$$

In particular, the first-order term (the Hájek projection) is

$$U_{N,1}(w)=\frac{p}{N}\sum_{j=1}^{N}\tilde{h}_{N,1}(\Xi_{j};w).$$

It is an average of i.i.d. mean-zero random variables, whereas $U_{N,k}(w)$ for $k\geq 2$ is a degenerate $k$th-order $U$-statistic:

$$E[\tilde{h}_{N,k}(\Xi_{1},\dots,\Xi_{k};w)\mid\Xi_{1},\dots,\Xi_{k-1}]=0\qquad\text{a.s.}$$

### C.2 Concentration inequality and truncation bounds

For the proof, I use the following lemma that supplies the concentration and truncation bounds for the terms in subsection C.1.

###### Lemma C.1.

Suppose Assumptions 3.1 and 3.2 hold. For any $\alpha>0$, there exists $M_{\alpha}<\infty$ such that:

1.  (i) If $\tau_{N}\ll a_{N}^{-1}$, then $\sup_{w\in\mathbb{R}^{d_{W}}}P\bigl(|U_{N,1}(w)|>M_{\alpha}a_{N}\bigr)=O(N^{-\alpha}).$

2.  (ii) If $\tau_{N}\ll\min_{2\leq k\leq p}\left(\frac{N}{\ln N}\right)^{k/2}h_{N}^{(2k-1)d_{X}/2}$ and $a_{N}=o(1)$, then, for every $2\leq k\leq p$,

    $$\sup_{w\in\mathbb{R}^{d_{W}}}P\bigl(|U_{N,k}(w)|>M_{\alpha}a_{N}\bigr)=O(N^{-\alpha}).$$

3.  (iii) If, for some $s>1$, the density-weighted conditional moment bound of Assumption 3.3(i) holds with constant $B_{2,s}$, and $\tau_{N}\gg a_{N}^{-1/(s-1)}$, then

    $$\sup_{w\in\mathbb{R}^{d_{W}}}\left|E[\hat{\Psi}_{N}(w)-\widetilde{\Psi}_{N}(w)]\right|=o(a_{N}).$$

4.  (iv) If, for some $s>1$, $E|Y_{\mathbf{i}_{p}}|^{s}\leq B_{3}$ and $\tau_{N}\gg(a_{N}h_{N}^{pd_{X}})^{-1/(s-1)}$, then

    $$\sup_{w\in\mathbb{R}^{d_{W}}}|\hat{\Psi}_{N}(w)-\widetilde{\Psi}_{N}(w)|=o_{p}(a_{N}).$$

5.  (v) If, for some $s>1$, $E|Y_{\mathbf{i}_{p}}|^{s}\leq B_{3}$ and $\tau_{N}\geq(N^{p}\phi_{N})^{1/s}$ with $\phi_{N}=(\ln(\ln N))^{2}\ln N$, then

    $$P(\hat{\Psi}_{N}=\widetilde{\Psi}_{N})=P\bigl(\hat{\Psi}_{N}(w)=\widetilde{\Psi}_{N}(w)\text{ for all }w\in\mathbb{R}^{d_{W}}\bigr)\to 1.$$

6.  (vi) If $\tau_{N}\ll a_{N}^{-1}$, $a_{N}=o(1)$, and $K(u)=0$ for $\|u\|>L_{0}$, for some $L_{0}<\infty$, then

    $$\sup_{w\in\mathbb{R}^{d_{W}}}P\bigl(|V_{N}(w)|>M_{\alpha}a_{N}\bigr)=O(N^{-\alpha}).$$

Lemma C.1 is proved in Appendix D.

### C.3 Proof of the theorem

###### Proof of Theorem 3.2.

The bandwidth condition $\underline{\tau}_{N}\ll\overline{\tau}_{N}$ ensures that a truncation threshold $\tau_{N}$ satisfying the following conditions exists:

1.  1. $\tau_{N}\ll a_{N}^{-1}$;

2.  2. $\tau_{N}\ll\min_{2\leq k\leq p}(N/\ln N)^{k/2}h_{N}^{(2k-1)d_{X}/2}$;

3.  3. $\tau_{N}\gg a_{N}^{-1/(s-1)}$;

4.  4. $\tau_{N}\geq(N^{p}\phi_{N})^{1/s}$ or $\tau_{N}\gg(a_{N}h_{N}^{pd_{X}})^{-1/(s-1)}$.

Let $\alpha:=(q+1/2)d_{W}+p+1$. Let $M_{\alpha}$ be the constant of Lemma C.1 for this $\alpha$, chosen so that the lemma holds both for $\widetilde{\Psi}_{N}$ and for the envelope statistic $\breve{\Psi}_{N}$ (defined below), and fix $M\geq\max\{M_{\alpha},B_{2}^{1/2}B_{1}^{p/2}\int|K^{*}(w)|\,dw\}$.

For any $\mathcal{W}_{N}\subset\mathbb{R}^{d_{W}}$,

$$P\left(\sup_{w\in\mathcal{W}_{N}}|\hat{\Psi}_{N}(w)-E\hat{\Psi}_{N}(w)|>(2p+6)Ma_{N}\right)$$ $$\quad\leq\underbrace{P\left(\sup_{w\in\mathcal{W}_{N}}|\widetilde{\Psi}_{N}(w)-E\widetilde{\Psi}_{N}(w)|>(2p+4)Ma_{N}\right)}_{(\star)}+\underbrace{P\left(\sup_{w\in\mathcal{W}_{N}}|R_{N}(w)-ER_{N}(w)|>2Ma_{N}\right)}_{(\star\star)}.$$

First, the residual term $(\star\star)=o(1)$ because

$$\begin{split}(\star\star)&\leq P\Bigl(\sup_{w\in\mathbb{R}^{d_{W}}}|R_{N}(w)-ER_{N}(w)|>2Ma_{N}\Bigr)\\
&\leq P\Bigl(\sup_{w\in\mathbb{R}^{d_{W}}}|R_{N}(w)|>Ma_{N}\Bigr)+\mathbf{1}\Bigl\{\sup_{w\in\mathbb{R}^{d_{W}}}|ER_{N}(w)|>Ma_{N}\Bigr\}.\end{split}$$

Part (iii) of Lemma C.1 implies the indicator term becomes zero for sufficiently large $N$. Also,

$$P\left(\sup_{w\in\mathbb{R}^{d_{W}}}|R_{N}(w)|>Ma_{N}\right)\leq\min\left\{1-P(\hat{\Psi}_{N}=\widetilde{\Psi}_{N}),\frac{E\sup_{w\in\mathbb{R}^{d_{W}}}|R_{N}(w)|}{Ma_{N}}\right\}.$$

On the right-hand side, depending on which alternative in condition 4 holds, either Lemma C.1 part (v) gives $P(\hat{\Psi}_{N}=\widetilde{\Psi}_{N})\to 1$, or part (iv) gives $E\sup_{w}|R_{N}(w)|=o(a_{N})$.

Second, for $(\star)$, a covering argument reduces the supremum over the region to a maximum over finitely many points, at which the pointwise concentration bounds of Lemma C.1 apply. This part closely follows Hansen (2008) and Graham et al. (2021). Cover a compact region $\mathcal{W}_{N}\subset\mathbb{R}^{d_{W}}$ by finitely many balls of radius $a_{N}h_{N}$. Denote their centers by $w_{N,1},\dots,w_{N,L_{N}}$, and for $j=1,\dots,L_{N}$, let

$$A_{N,j}:=\{w\in\mathbb{R}^{d_{W}}:\|w-w_{N,j}\|\leq a_{N}h_{N}\}.$$

For sufficiently large $N$, $a_{N}<L_{K}$. For $w\in A_{N,j}$, Assumption 3.3(ii) implies

$$\left|K\!\left(\frac{X_{\mathbf{i}_{p}}-w}{h_{N}}\right)-K\!\left(\frac{X_{\mathbf{i}_{p}}-w_{N,j}}{h_{N}}\right)\right|\leq a_{N}K^{*}\!\left(\frac{X_{\mathbf{i}_{p}}-w_{N,j}}{h_{N}}\right).$$

Replacing $K$ by $K^{*}$ and $Y_{\mathbf{i}_{p}}$ by $|Y_{\mathbf{i}_{p}}|$ in $\widetilde{\Psi}_{N}(w)$, I define the envelope statistic

$$\breve{\Psi}_{N}(w):=\frac{1}{M_{N}}\sum_{\mathbf{i}_{p}\in\mathcal{P}_{p,N}}|Y_{\mathbf{i}_{p}}|\mathbf{1}\{|Y_{\mathbf{i}_{p}}|<\tau_{N}\}K^{*}_{\mathbf{i}_{p}}(w)$$

with $K^{*}_{\mathbf{i}_{p}}(w):=h_{N}^{-d_{W}}K^{*}\!\left(\frac{X_{\mathbf{i}_{p}}-w}{h_{N}}\right)$. Since $K^{*}\geq 0$, $\breve{\Psi}_{N}(w)\geq 0$.

By the triangle inequality and (6), for $w\in A_{N,j}$,

$$\begin{split}|\widetilde{\Psi}_{N}(w)-\widetilde{\Psi}_{N}(w_{N,j})|&\leq\frac{1}{M_{N}}\sum_{\mathbf{i}_{p}\in\mathcal{P}_{p,N}}|Y_{\mathbf{i}_{p}}|\mathbf{1}\{|Y_{\mathbf{i}_{p}}|<\tau_{N}\}h_{N}^{-d_{W}}\left|K\!\left(\frac{X_{\mathbf{i}_{p}}-w}{h_{N}}\right)-K\!\left(\frac{X_{\mathbf{i}_{p}}-w_{N,j}}{h_{N}}\right)\right|\\
&\leq a_{N}\breve{\Psi}_{N}(w_{N,j})\end{split}$$

with $0\leq E\breve{\Psi}_{N}(w_{N,j})\leq B_{2}^{1/2}B_{1}^{p/2}\int|K^{*}(w)|\,dw<\infty$, by the first-moment bound in the proof of Theorem 3.1 with $K^{*}$ in place of $K$. Taking expectations gives $|E[\widetilde{\Psi}_{N}(w)-\widetilde{\Psi}_{N}(w_{N,j})]|\leq a_{N}E\breve{\Psi}_{N}(w_{N,j})$. Thus, using these together with triangle inequalities,

$$\sup_{w\in A_{N,j}}|\widetilde{\Psi}_{N}(w)-E\widetilde{\Psi}_{N}(w)|$$ $$\quad\leq|\widetilde{\Psi}_{N}(w_{N,j})-E\widetilde{\Psi}_{N}(w_{N,j})|+\sup_{w\in A_{N,j}}|\widetilde{\Psi}_{N}(w)-\widetilde{\Psi}_{N}(w_{N,j})|+\sup_{w\in A_{N,j}}|E[\widetilde{\Psi}_{N}(w)-\widetilde{\Psi}_{N}(w_{N,j})]|$$ $$\quad\leq|\widetilde{\Psi}_{N}(w_{N,j})-E\widetilde{\Psi}_{N}(w_{N,j})|+a_{N}\breve{\Psi}_{N}(w_{N,j})+a_{N}E\breve{\Psi}_{N}(w_{N,j})$$ $$\quad\leq|\widetilde{\Psi}_{N}(w_{N,j})-E\widetilde{\Psi}_{N}(w_{N,j})|+a_{N}|\breve{\Psi}_{N}(w_{N,j})-E\breve{\Psi}_{N}(w_{N,j})|+2a_{N}E\breve{\Psi}_{N}(w_{N,j})$$ $$\quad\leq|\widetilde{\Psi}_{N}(w_{N,j})-E\widetilde{\Psi}_{N}(w_{N,j})|+|\breve{\Psi}_{N}(w_{N,j})-E\breve{\Psi}_{N}(w_{N,j})|+2a_{N}E\breve{\Psi}_{N}(w_{N,j}),$$

where the last inequality uses $a_{N}\leq 1$.

By the choice of $M$ mentioned at the beginning, $E\breve{\Psi}_{N}(w_{N,j})\leq M$, hence

$$\begin{split}&P\Bigl(\sup_{w\in A_{N,j}}|\widetilde{\Psi}_{N}(w)-E\widetilde{\Psi}_{N}(w)|>(2p+4)Ma_{N}\Bigr)\\
&\quad\leq P\bigl(|\widetilde{\Psi}_{N}(w_{N,j})-E\widetilde{\Psi}_{N}(w_{N,j})|>(p+1)Ma_{N}\bigr)+P\bigl(|\breve{\Psi}_{N}(w_{N,j})-E\breve{\Psi}_{N}(w_{N,j})|>(p+1)Ma_{N}\bigr).\end{split}$$

Summing over the covering balls gives

$$\begin{split}(\star)&\leq L_{N}\max_{1\leq j\leq L_{N}}P\bigl(|\widetilde{\Psi}_{N}(w_{N,j})-E\widetilde{\Psi}_{N}(w_{N,j})|>(p+1)Ma_{N}\bigr)\\
&\quad+L_{N}\max_{1\leq j\leq L_{N}}P\bigl(|\breve{\Psi}_{N}(w_{N,j})-E\breve{\Psi}_{N}(w_{N,j})|>(p+1)Ma_{N}\bigr).\end{split}$$

The bounding argument is the same for these two quantities, as both $K$ and $K^{*}$ satisfy Assumption 3.2. The truncation and decomposition in subsection C.1 and the bounds in subsection C.2 for $\widetilde{\Psi}_{N}(w_{N,j})$ also apply to $\breve{\Psi}_{N}$, with outcome $|Y_{\mathbf{i}_{p}}|$ and kernel $K^{*}$. In particular, Lemma C.1 part (vi) applies to $\breve{\Psi}_{N}$, because $K^{*}$ vanishes outside $\{\|u\|\leq 2L_{K}\}$.

Since $\widetilde{\Psi}_{N}-E\widetilde{\Psi}_{N}=\sum_{k=1}^{p}U_{N,k}+V_{N}$ and $M\geq M_{\alpha}$, parts (i), (ii), and (vi) of Lemma C.1 give

$$\begin{split}&\sup_{w\in\mathbb{R}^{d_{W}}}P\bigl(|\widetilde{\Psi}_{N}(w)-E\widetilde{\Psi}_{N}(w)|>(p+1)Ma_{N}\bigr)\\
&\quad\leq\sum_{k=1}^{p}\sup_{w\in\mathbb{R}^{d_{W}}}P\bigl(|U_{N,k}(w)|>Ma_{N}\bigr)+\sup_{w\in\mathbb{R}^{d_{W}}}P\bigl(|V_{N}(w)|>Ma_{N}\bigr)=O(N^{-\alpha}),\end{split}$$

and the same bound holds for $\breve{\Psi}_{N}$. These bounds are uniform in $w$, so they apply at every center $w_{N,j}$, $j=1,\dots,L_{N}$. Hence each of the two maxima over $j$ in the bound on $(\star)$ is $O(N^{-\alpha})$, and $(\star)=O(L_{N}N^{-\alpha})$.

For $\mathcal{W}_{N}=\{w:\|w\|\leq c_{N}\}$ with $c_{N}\leq N^{q}$, the number of covering balls can be taken as $L_{N}=C(c_{N}/(a_{N}h_{N}))^{d_{W}}$. $L_{N}$ is bounded by a power of $N$. First, for large $N$, $Nh_{N}^{d_{X}}\geq\ln N\geq 1$, so $a_{N}^{-1}=(Nh_{N}^{d_{X}}/\ln N)^{1/2}\leq N^{1/2}$. Second, $h_{N}^{d_{X}}\geq\ln N/N\geq N^{-1}$ for large $N$, so $h_{N}^{-d_{X}}\leq N$ and hence $h_{N}^{-d_{W}}=(h_{N}^{-d_{X}})^{p}\leq N^{p}$. Together with $c_{N}\leq N^{q}$,

$$L_{N}\leq C\,c_{N}^{d_{W}}\,a_{N}^{-d_{W}}\,h_{N}^{-d_{W}}\leq C\,N^{qd_{W}}\,N^{d_{W}/2}\,N^{p}=C\,N^{(q+1/2)d_{W}+p}.$$

The choice $\alpha=(q+1/2)d_{W}+p+1$ exceeds this exponent, so $L_{N}N^{-\alpha}=O(N^{-1})=o(1)$. Therefore, $(\star)=o(1)$. ∎

## Appendix D Proof of Lemma C.1

### D.1 Part (i)

###### Proof of Lemma C.1, part (i).

The proof applies Bernstein’s inequality to the Hájek projection. Recall that

$$U_{N,1}(w)=\frac{p}{N}\sum_{j=1}^{N}\tilde{h}_{N,1}(\Xi_{j};w),\qquad\tilde{h}_{N,1}(\xi_{1};w)=E[\overline{Z}_{N,\{1,\dots,p\}}(w)\mid\Xi_{1}=\xi_{1}]-\theta_{N}(w),$$

with $\theta_{N}(w)=E[\overline{Z}_{N,\{1,\dots,p\}}(w)]$. Define $Q_{j}(w):=\tau_{N}^{-1}h_{N}^{d_{X}}\tilde{h}_{N,1}(\Xi_{j};w)$. For fixed $w$, the variables $Q_{1}(w),\dots,Q_{N}(w)$ are i.i.d. with mean zero, because the $\Xi_{j}$ are i.i.d. and $E[\tilde{h}_{N,1}(\Xi_{1};w)]=0$.

*Step 1: the summands are bounded.* Writing out $\overline{Z}_{N,\{1,\dots,p\}}(w)$ as the average over the $p!$ orderings $\mathbf{i}_{p}\in\mathcal{P}(\{1,\dots,p\})$,

$$\tau_{N}^{-1}h_{N}^{d_{X}}\bigl|E[\overline{Z}_{N,\{1,\dots,p\}}(w)\mid\Xi_{j}]\bigr|$$ $$=\tau_{N}^{-1}h_{N}^{d_{X}}\Bigl|E\Bigl[\frac{1}{p!}\sum_{\mathbf{i}_{p}}Y_{\mathbf{i}_{p}}\mathbf{1}\{|Y_{\mathbf{i}_{p}}|<\tau_{N}\}h_{N}^{-d_{W}}K\Bigl(\frac{X_{\mathbf{i}_{p}}-w}{h_{N}}\Bigr)\Bigm|\Xi_{j}\Bigr]\Bigr|$$ $$\leq h_{N}^{d_{X}}E\Bigl[h_{N}^{-d_{W}}\Bigl|K\Bigl(\frac{X_{\mathbf{i}_{p}}-w}{h_{N}}\Bigr)\Bigr|\Bigm|\Xi_{j}\Bigr]$$ $$=h_{N}^{(1-p)d_{X}}\int\Bigl|K\Bigl(\frac{X_{j}-w_{1}}{h_{N}},\frac{x_{q_{2}}-w_{2}}{h_{N}},\dots,\frac{x_{q_{p}}-w_{p}}{h_{N}}\Bigr)\Bigr|\prod_{r=2}^{p}f(x_{q_{r}})\,dx_{q_{r}}$$ $$=\int\Bigl|K\Bigl(\frac{X_{j}-w_{1}}{h_{N}},s_{2},\dots,s_{p}\Bigr)\Bigr|\prod_{r=2}^{p}f(w_{r}+s_{r}h_{N})\,ds_{r}$$ $$\leq C_{2}B_{1}^{p-1}.$$

The first inequality uses $|Y_{\mathbf{i}_{p}}|\mathbf{1}\{|Y_{\mathbf{i}_{p}}|<\tau_{N}\}<\tau_{N}$ and (2), by which every ordering contributes the same conditional expectation up to a permutation of the blocks of $w$; it therefore suffices to bound one ordering, in which agent $j$ occupies the first position. The second equality conditions on $X_{j}$ and integrates out the covariates of the other $p-1$ agents, which are independent of $\Xi_{j}$. The third substitutes $x_{q_{r}}=w_{r}+s_{r}h_{N}$, which produces a factor $h_{N}^{(p-1)d_{X}}$. The last inequality applies Assumption 3.2(ii) and the density bound Assumption 3.1(i). Taking expectations of the left side gives the same bound for $\tau_{N}^{-1}h_{N}^{d_{X}}|\theta_{N}(w)|$. Hence

$$|Q_{j}(w)|\leq 2C_{2}B_{1}^{p-1}=:b.$$

*Step 2: Bernstein’s inequality.* Write

$$P\bigl(U_{N,1}(w)>Ma_{N}\bigr)=P\Bigl(\sum_{j=1}^{N}\tau_{N}^{-1}h_{N}^{d_{X}}\tilde{h}_{N,1}(\Xi_{j};w)>\frac{M}{p}\,Nh_{N}^{d_{X}}a_{N}\tau_{N}^{-1}\Bigr)=P(S\geq t),$$

where $S:=\sum_{j=1}^{N}Q_{j}(w)$ and $t:=(M/p)Nh_{N}^{d_{X}}a_{N}\tau_{N}^{-1}$. For i.i.d. mean-zero summands bounded by $b$, Bernstein’s inequality gives

$$P(S\geq t)\leq\exp\Bigl(-\frac{t^{2}}{2(v+bt/3)}\Bigr),$$

with $v:=\sum_{j=1}^{N}EQ_{j}(w)^{2}$. The right side is increasing in $v$, so for any $v^{\prime}\geq v$,

$$P(S\geq t)\leq\exp\Bigl(-\frac{t^{2}}{2(v^{\prime}+bt/3)}\Bigr).$$

*Step 3: the variance.* Since $\tilde{h}_{N,1}(\Xi_{j};w)=\psi_{\{1\}}(\Xi_{j};w)-\theta_{N}(w)$ is a centered version of the raw projection $\psi_{\{1\}}$ of Proposition D.2 (stated in the proof of part (ii) below), $E[\tilde{h}_{N,1}(\Xi_{j};w)^{2}]\leq E[\psi_{\{1\}}(\Xi_{j};w)^{2}]\leq B_{2}C_{1}C_{2}h_{N}^{-d_{X}}$ by the second-moment bound proved there with $r=1$. Hence

$$v=\sum_{j=1}^{N}E\bigl[\tau_{N}^{-1}h_{N}^{d_{X}}\tilde{h}_{N,1}(\Xi_{j};w)\bigr]^{2}\leq N\tau_{N}^{-2}h_{N}^{2d_{X}}\cdot B_{2}C_{1}C_{2}h_{N}^{-d_{X}}=N\tau_{N}^{-2}h_{N}^{d_{X}}B_{2}C_{2}C_{1}=:v^{\prime}.$$

*Step 4: the exponent.* Substituting $t$, $v^{\prime}$, $b$, and $a_{N}^{2}=\ln N/(Nh_{N}^{d_{X}})$ into (7),

$$\exp\Bigl(-\frac{t^{2}}{2(v^{\prime}+bt/3)}\Bigr)$$ $$=\exp\left(-\frac{(\frac{M}{p}Nh_{N}^{d_{X}}a_{N}\tau_{N}^{-1})^{2}}{2\bigl(N\tau_{N}^{-2}h_{N}^{d_{X}}B_{2}C_{2}C_{1}+2C_{2}B_{1}^{p-1}\frac{M}{p}Nh_{N}^{d_{X}}a_{N}\tau_{N}^{-1}/3\bigr)}\right)$$ $$=\exp\left(-\frac{M^{2}}{2p^{2}B_{2}C_{2}C_{1}+4pC_{2}B_{1}^{p-1}Ma_{N}\tau_{N}/3}\,\ln N\right).$$

Since $\tau_{N}\ll a_{N}^{-1}$, $a_{N}\tau_{N}\to 0$, so there is $N_{0}$ with $4pC_{2}B_{1}^{p-1}a_{N}\tau_{N}/3\leq 1$ for all $N>N_{0}$. For such $N$ the exponent is at most $-\frac{M^{2}}{2p^{2}B_{2}C_{2}C_{1}+M}\ln N$. Choosing $M=M_{\alpha}$ large enough that $M^{2}/(2p^{2}B_{2}C_{2}C_{1}+M)\geq\alpha$ gives

$$P\bigl(U_{N,1}(w)>M_{\alpha}a_{N}\bigr)\leq N^{-\alpha}\qquad\text{for all }N>N_{0}.$$

*Step 5: conclusion.* Applying the same argument to $-U_{N,1}(w)$, whose summands $-Q_{j}(w)$ satisfy the same bounds, gives the lower tail, and the union of the two gives $P(|U_{N,1}(w)|>M_{\alpha}a_{N})\leq 2N^{-\alpha}$. Neither $b$, $v^{\prime}$, $N_{0}$, nor $M_{\alpha}$ depends on $w$, so the bound holds uniformly:

$$\sup_{w\in\mathbb{R}^{d_{W}}}P\bigl(|U_{N,1}(w)|>M_{\alpha}a_{N}\bigr)=O(N^{-\alpha}).$$

∎

### D.2 Part (ii)

###### Proof of Lemma C.1, part (ii).

For $2\leq k\leq p$,

$$U_{N,k}(w)=\frac{\binom{p}{k}}{\binom{N}{k}}\sum_{\mathbf{q}_{k}\in\mathcal{C}_{k,N}}\tilde{h}_{N,k}(\Xi_{\mathbf{q}_{k}};w).$$

I use a concentration inequality in Proposition 2.3(c) of Arcones and Giné (1993).

###### Theorem D.1 (Arcones and Giné).

Let $\zeta_{1},\dots,\zeta_{N}$ be i.i.d. with distribution $P_{\zeta}$, and let $\chi$ be a bounded kernel of order $k$ that is canonical for $P_{\zeta}$, with $\|\chi\|_{\infty}\leq c$, $E\chi(\zeta_{1},\dots,\zeta_{k})=0$, and $\sigma^{2}=E\chi(\zeta_{1},\dots,\zeta_{k})^{2}$. There are constants $c_{1},c_{2}>0$, depending only on $k$, such that for all $t>0$,

$$P\left(\left|N^{-k/2}\sum_{(i_{1},\dots,i_{k})\in\mathcal{P}_{k,N}}\chi(\zeta_{i_{1}},\dots,\zeta_{i_{k}})\right|\geq t\right)\leq c_{1}\exp\left(-\frac{c_{2}t^{2/k}}{\sigma^{2/k}+(ct^{1/k}N^{-1/2})^{2/(k+1)}}\right).$$

To apply Theorem D.1, I first record a proposition that expresses the canonical kernels in terms of the raw projections; it is Möbius inversion on the lattice of subsets.

###### Proposition D.2.

For $A\subseteq\{1,\dots,k\}$, define $\psi_{A}(\xi_{A};w):=E[\overline{Z}_{N,\{1,\dots,p\}}(w)\mid\Xi_{A}=\xi_{A}]$, with $\psi_{\varnothing}(w):=\theta_{N}(w)$. Then

$$\tilde{h}_{N,k}(\xi_{1},\dots,\xi_{k};w)=\sum_{A\subseteq\{1,\dots,k\}}(-1)^{k-|A|}\psi_{A}(\xi_{A};w).$$

First, I show that $\tau_{N}^{-1}h_{N}^{kd_{X}}\|\tilde{h}_{N,k}(\cdot;w)\|_{\infty}$ is bounded. Let $r:=|A|$. Conditioning on the $r$ agents in $A$ leaves the covariates of $p-r$ agents to integrate out. Assumptions 3.1(i) and 3.2(ii) imply

$$\|\psi_{A}(\cdot;w)\|_{\infty}\leq\begin{cases}\tau_{N}C_{2}B_{1}^{p-r}h_{N}^{-rd_{X}},&1\leq r<p,\\
\tau_{N}K_{\max}h_{N}^{-pd_{X}},&r=p,\\
\tau_{N}B_{1}^{p}C_{1},&r=0.\end{cases}$$

Therefore, for all sufficiently large $N$ such that $h_{N}\leq 1$, by Proposition D.2, $\|\tilde{h}_{N,k}(\cdot;w)\|_{\infty}\leq A_{k}\tau_{N}h_{N}^{-kd_{X}}$, where the finite constant

$$A_{k}:=B_{1}^{p}C_{1}+\sum_{r=1}^{k\wedge(p-1)}\binom{k}{r}C_{2}B_{1}^{p-r}+\mathbf{1}\{k=p\}K_{\max}$$

depends only on $p,k,B_{1},C_{1},C_{2},K_{\max}$.

Second, I show that $h_{N}^{kd_{X}}E[\tilde{h}_{N,k}(\Xi_{1},\dots,\Xi_{k};w)^{2}]$ is bounded. The second-moment bounds for $\psi_{A}(\Xi_{A};w)$ are

$$E[\psi_{A}(\Xi_{A};w)^{2}]\leq\begin{cases}B_{2}C_{1}C_{2}h_{N}^{-rd_{X}},&1\leq r<p,\\
B_{2}C_{1}K_{\max}h_{N}^{-pd_{X}},&r=p,\\
B_{2}B_{1}^{p}C_{1}^{2},&r=0.\end{cases}$$

Consider $1\leq r<p$. By the tower property, $\psi_{A}(\Xi_{A};w)=E[\widetilde{Z}_{N,\{1,\dots,p\}}(w)\mid\Xi_{A}]$, so $\psi_{A}$ integrates out the link shocks $\mathcal{V}_{A}:=(V_{e}:e\subseteq A,\ |e|\geq 2)$ shared by the agents in $A$ (an empty list when $r=1$). To bound $E[\psi_{A}^{2}]$ by a cross moment of the form in Assumption 3.1(ii), compare $\widetilde{Z}_{N,\{1,\dots,p\}}(w)$ with the truncated kernel of a second $p$-set that shares exactly the agents in $A$ with $\{1,\dots,p\}$, denoted by $\widetilde{Z}^{\dagger}:=\widetilde{Z}_{N,\mathbf{q}_{p}^{\dagger}}(w),$ with $\mathbf{q}_{p}^{\dagger}:=A\cup\{p+1,\dots,2p-r\}.$ By (1), $\widetilde{Z}_{N,\{1,\dots,p\}}(w)$ is a function of $\Xi_{\{1,\dots,p\}}$ and the shocks $V_{e}$, $e\subseteq\{1,\dots,p\}$, and $\widetilde{Z}^{\dagger}$ is the same function of $\Xi_{\mathbf{q}_{p}^{\dagger}}$ and the shocks $V_{e}$, $e\subseteq\mathbf{q}_{p}^{\dagger}$. The inputs they have in common are exactly $(\Xi_{A},\mathcal{V}_{A})$. Hence, conditional on $(\Xi_{A},\mathcal{V}_{A})$, the two variables are independent and identically distributed, so

$$E[\widetilde{Z}_{N,\{1,\dots,p\}}(w)\mid\Xi_{A},\mathcal{V}_{A}]^{2}=E[\widetilde{Z}_{N,\{1,\dots,p\}}(w)\widetilde{Z}^{\dagger}\mid\Xi_{A},\mathcal{V}_{A}].$$

Since $\psi_{A}(\Xi_{A};w)=E\bigl[E[\widetilde{Z}_{N,\{1,\dots,p\}}(w)\mid\Xi_{A},\mathcal{V}_{A}]\bigm|\Xi_{A}\bigr]$, the conditional Jensen inequality gives

$$E[\psi_{A}(\Xi_{A};w)^{2}]\leq E\bigl[E[\widetilde{Z}_{N,\{1,\dots,p\}}(w)\mid\Xi_{A},\mathcal{V}_{A}]^{2}\bigr]=E\bigl[\widetilde{Z}_{N,\{1,\dots,p\}}(w)\widetilde{Z}^{\dagger}\bigr]\leq E\bigl|\widetilde{Z}_{N,\{1,\dots,p\}}(w)\widetilde{Z}^{\dagger}\bigr|,$$

with equality in the first step when $r=1$. The right side is a cross moment of outcomes on two $p$-sets that share exactly $r$ agents. Assumption 3.1 and the change of variables in the proof of Theorem 3.1 bound it by $B_{2}C_{1}C_{2}h_{N}^{-rd_{X}}$. For $r=p$, $\psi_{\{1,\dots,p\}}=\overline{Z}_{N,\{1,\dots,p\}}(w)$, and $E[\overline{Z}_{N,\{1,\dots,p\}}(w)^{2}]\leq E[\widetilde{Z}_{N,\{1,\dots,p\}}(w)^{2}]\leq B_{2}C_{1}K_{\max}h_{N}^{-pd_{X}}$ by Jensen’s inequality and the diagonal calculation in the proof of Theorem 3.1. For $r=0$, $\theta_{N}(w)^{2}\leq(E|\widetilde{Z}_{N,\{1,\dots,p\}}(w)|)^{2}\leq B_{2}B_{1}^{p}C_{1}^{2}$ by the first-moment bound there.

Hence, for all sufficiently large $N$, by Proposition D.2 and the Cauchy–Schwarz inequality over its $2^{k}$ terms, $E[\tilde{h}_{N,k}(\Xi_{1},\dots,\Xi_{k};w)^{2}]\leq D_{k}h_{N}^{-kd_{X}}$, where

$$D_{k}:=2^{k}\left[B_{2}B_{1}^{p}C_{1}^{2}+\sum_{r=1}^{k\wedge(p-1)}\binom{k}{r}B_{2}C_{1}C_{2}+\mathbf{1}\{k=p\}B_{2}C_{1}K_{\max}\right].$$

Consequently,

$$\sigma_{N,k}^{2}(w):=E\left[\left(\tau_{N}^{-1}h_{N}^{kd_{X}}\tilde{h}_{N,k}(\Xi_{\mathbf{q}_{k}};w)\right)^{2}\right]\leq D_{k}\tau_{N}^{-2}h_{N}^{kd_{X}}.$$

Third, the normalized kernel remains canonical.

Now, I apply Theorem D.1 to $U_{N,k}(w)$

$$P(|U_{N,k}(w)|\geq Ma_{N})\leq c_{1}\exp\left(-\frac{c_{2}t_{N,k}^{2/k}}{\sigma_{N,k}^{2/k}+(A_{k}t_{N,k}^{1/k}N^{-1/2})^{2/(k+1)}}\right),$$

where

$$t_{N,k}=Ma_{N}\frac{\binom{N}{k}}{\binom{p}{k}}N^{-k/2}k!h_{N}^{kd_{X}}\tau_{N}^{-1}.$$

It suffices to show that

$$\frac{t_{N,k}^{2/k}}{\sigma_{N,k}^{2/k}\ln N}\to\infty$$

and

$$\frac{t_{N,k}^{2/k}}{(A_{k}t_{N,k}^{1/k}N^{-1/2})^{2/(k+1)}\ln N}\to\infty,$$

since then the exponent in Theorem D.1 exceeds $\alpha\ln N$ for all large $N$, whatever the fixed $M$.

For the first ratio,

$$\frac{t_{N,k}^{2/k}}{\sigma_{N,k}^{2/k}\ln N}$$ $$\geq\frac{\left(Ma_{N}\frac{k!\binom{N}{k}}{\binom{p}{k}}N^{-k/2}h_{N}^{kd_{X}}\tau_{N}^{-1}\right)^{2/k}}{D_{k}^{1/k}\tau_{N}^{-2/k}h_{N}^{d_{X}}\ln N}$$ $$=\frac{M^{2/k}(k!/\binom{p}{k})^{2/k}}{D_{k}^{1/k}}\frac{\binom{N}{k}^{2/k}}{N}\frac{a_{N}^{2/k}h_{N}^{d_{X}}}{\ln N}$$ $$\geq\frac{M^{2/k}}{4D_{k}^{1/k}\binom{p}{k}^{2/k}}a_{N}^{2/k}\frac{Nh_{N}^{d_{X}}}{\ln N}$$ $$=\frac{M^{2/k}}{4D_{k}^{1/k}\binom{p}{k}^{2/k}}a_{N}^{2/k-2}\to\infty.$$

The second inequality uses the fact that for $N\geq 2k$,

$$\binom{N}{k}=\frac{N^{k}}{k!}\prod_{r=0}^{k-1}\left(1-\frac{r}{N}\right)\geq\frac{N^{k}}{2^{k}k!},$$

and the last equality uses $a_{N}^{2}=\ln N/(Nh_{N}^{d_{X}})$. Since $a_{N}=o(1)$ and $k\geq 2$, the first ratio diverges.

For the second ratio,

$$\frac{t_{N,k}^{2/k}}{(A_{k}t_{N,k}^{1/k}N^{-1/2})^{2/(k+1)}\ln N}$$ $$\quad=\left[\frac{t_{N,k}^{2}N}{A_{k}^{2}(\ln N)^{k+1}}\right]^{1/(k+1)}$$ $$\quad=\left[\frac{M^{2}(k!/\binom{p}{k})^{2}\binom{N}{k}^{2}N^{-k}h_{N}^{(2k-1)d_{X}}\tau_{N}^{-2}}{A_{k}^{2}(\ln N)^{k}}\right]^{1/(k+1)}$$ $$\quad\geq\left[\frac{M^{2}}{A_{k}^{2}4^{k}\binom{p}{k}^{2}}\frac{N^{k}h_{N}^{(2k-1)d_{X}}}{(\ln N)^{k}\tau_{N}^{2}}\right]^{1/(k+1)}\to\infty.$$

The divergence follows from $\tau_{N}\ll(N/\ln N)^{k/2}h_{N}^{(2k-1)d_{X}/2}$. The bound does not depend on $w$, so for any $\alpha>0$ and $M=M_{\alpha}$,

$$\sup_{w\in\mathbb{R}^{d_{W}}}P\bigl(|U_{N,k}(w)|>Ma_{N}\bigr)=O(N^{-\alpha}).$$

∎

### D.3 Part (iii)

###### Proof of Lemma C.1, part (iii).

Notice that

$$\left|E[\hat{\Psi}_{N}(w)-\widetilde{\Psi}_{N}(w)]\right|$$ $$\quad\leq E\left[|Y_{\mathbf{q}_{p}}|\mathbf{1}\{|Y_{\mathbf{q}_{p}}|\geq\tau_{N}\}h_{N}^{-pd_{X}}\left|K\!\left(\frac{X_{\mathbf{q}_{p}}-w}{h_{N}}\right)\right|\right]$$ $$\quad\leq\tau_{N}^{-(s-1)}E\left[|Y_{\mathbf{q}_{p}}|^{s}h_{N}^{-pd_{X}}\left|K\!\left(\frac{X_{\mathbf{q}_{p}}-w}{h_{N}}\right)\right|\right]$$ $$\quad=\tau_{N}^{-(s-1)}\int E[|Y_{\mathbf{q}_{p}}|^{s}\mid X_{\mathbf{q}_{p}}=x_{\mathbf{q}_{p}}]h_{N}^{-pd_{X}}\left|K\!\left(\frac{x_{\mathbf{q}_{p}}-w}{h_{N}}\right)\right|\prod_{d\in\mathbf{q}_{p}}f(x_{d})\,dx_{d}$$ $$\quad\leq\tau_{N}^{-(s-1)}B_{2,s}C_{1}.$$

Since the bound does not depend on $w$ and $\tau_{N}\gg a_{N}^{-1/(s-1)}$,

$$\sup_{w\in\mathbb{R}^{d_{W}}}\left|E[\hat{\Psi}_{N}(w)-\widetilde{\Psi}_{N}(w)]\right|\leq\tau_{N}^{-(s-1)}B_{2,s}C_{1}=o(a_{N}).$$

∎

### D.4 Part (iv)

###### Proof of Lemma C.1, part (iv).

Bounding the kernel by $K_{\max}$ (Assumption 3.2(iii)) removes the supremum:

$$\sup_{w\in\mathbb{R}^{d_{W}}}|\hat{\Psi}_{N}(w)-\widetilde{\Psi}_{N}(w)|\leq\frac{K_{\max}}{h_{N}^{pd_{X}}M_{N}}\sum_{\mathbf{i}_{p}\in\mathcal{P}_{p,N}}|Y_{\mathbf{i}_{p}}|\mathbf{1}\{|Y_{\mathbf{i}_{p}}|\geq\tau_{N}\}\leq\frac{K_{\max}\tau_{N}^{-(s-1)}}{h_{N}^{pd_{X}}M_{N}}\sum_{\mathbf{i}_{p}\in\mathcal{P}_{p,N}}|Y_{\mathbf{i}_{p}}|^{s}.$$

Taking expectations,

$$E\left[\sup_{w\in\mathbb{R}^{d_{W}}}|\hat{\Psi}_{N}(w)-\widetilde{\Psi}_{N}(w)|\right]\leq K_{\max}B_{3}h_{N}^{-pd_{X}}\tau_{N}^{-(s-1)}=o(a_{N}),$$

because $\tau_{N}\gg(a_{N}h_{N}^{pd_{X}})^{-1/(s-1)}$. Markov’s inequality gives the stated result. ∎

### D.5 Part (v)

###### Proof of Lemma C.1, part (v).

If every observed outcome is smaller in absolute value than $\tau_{N}$, then the truncated and untruncated statistics agree for all $w$. Therefore,

$$P(\hat{\Psi}_{N}=\widetilde{\Psi}_{N})\geq P\left(\max_{\mathbf{i}_{p}\in\mathcal{P}_{p,N}}|Y_{\mathbf{i}_{p}}|<\tau_{N}\right).$$

A union bound and Markov’s inequality give

$$P\Bigl(\max_{\mathbf{i}_{p}\in\mathcal{P}_{p,N}}|Y_{\mathbf{i}_{p}}|\geq\tau_{N}\Bigr)\leq\sum_{\mathbf{i}_{p}\in\mathcal{P}_{p,N}}P(|Y_{\mathbf{i}_{p}}|\geq\tau_{N})\leq M_{N}B_{3}\tau_{N}^{-s}\leq\frac{B_{3}}{\phi_{N}}\to 0,$$

where the last inequality uses $M_{N}\leq N^{p}$ and $\tau_{N}^{s}\geq N^{p}\phi_{N}$; the bound is decreasing in $\tau_{N}$, so raising the threshold only helps. It follows that $P(\hat{\Psi}_{N}=\widetilde{\Psi}_{N})\to 1$. ∎

### D.6 Part (vi)

###### Proof of Lemma C.1, part (vi).

Fix $w\in\mathbb{R}^{d_{W}}$. Let $\Xi:=(\Xi_{1},\dots,\Xi_{N})$, and let $\mathcal{E}_{N}$ be the collection of sets $e\subseteq[N]$ with $2\leq|e|\leq p$. By construction, the link shocks $(V_{e})_{e\in\mathcal{E}_{N}}$ are independent of each other and of $\Xi$. For $\mathbf{q}_{p}\in\mathcal{C}_{p,N}$, $\widetilde{Z}_{N,\mathbf{q}_{p}}(w)$ depends only on $\Xi_{\mathbf{q}_{p}}$ and on the shocks $V_{e}$ with $e\subseteq\mathbf{q}_{p}$, so $\overline{Z}_{N,\mathbf{q}_{p}}(w)=E[\widetilde{Z}_{N,\mathbf{q}_{p}}(w)\mid\Xi]$. Hence, conditional on $\Xi$, $V_{N}$ is a function of the independent shocks.

Let $\bar{K}_{\mathbf{q}_{p}}:=(p!)^{-1}\sum_{\mathbf{i}_{p}\in\mathcal{P}(\mathbf{q}_{p})}|K_{\mathbf{i}_{p}}(w)|$. Changing one shock $V_{e}$ changes only the summands with $e\subseteq\mathbf{q}_{p}$, and changes each of them by at most $2\tau_{N}\bar{K}_{\mathbf{q}_{p}}$, because the truncated outcomes are smaller than $\tau_{N}$ in absolute value. McDiarmid’s inequality (McDiarmid, 1989), applied conditionally on $\Xi$, therefore gives, for every $t>0$,

$$P\bigl(|V_{N}(w)|\geq t\mid\Xi\bigr)\leq 2\exp\left(-\frac{2t^{2}}{\sum_{e\in\mathcal{E}_{N}}c_{e}^{2}}\right),\qquad c_{e}:=\frac{2\tau_{N}}{\binom{N}{p}}\sum_{\mathbf{q}_{p}\supseteq e}\bar{K}_{\mathbf{q}_{p}}.$$

Suppose $K(u)=0$ for $\|u\|>L_{0}$. Write $w=(w_{1}^{\prime},\dots,w_{p}^{\prime})^{\prime}$, let $\mathcal{B}_{N}:=\bigcup_{a=1}^{p}\{x\in\mathbb{R}^{d_{X}}:\|x-w_{a}\|\leq L_{0}h_{N}\}$, and let $n_{N}:=\sum_{i=1}^{N}\mathbf{1}\{X_{i}\in\mathcal{B}_{N}\}$. If $K_{\mathbf{i}_{p}}(w)\neq 0$, every agent in $\mathbf{q}_{p}$ has its covariate in $\mathcal{B}_{N}$. Hence $\sum_{\mathbf{q}_{p}\supseteq e}\bar{K}_{\mathbf{q}_{p}}\leq K_{\max}h_{N}^{-pd_{X}}n_{N}^{p-|e|}$ if all agents in $e$ have covariates in $\mathcal{B}_{N}$, and the sum is zero otherwise. For each $r\geq 2$, at most $n_{N}^{r}/2$ sets $e$ with $|e|=r$ have all their covariates in $\mathcal{B}_{N}$, so

$$\sum_{e\in\mathcal{E}_{N}}c_{e}^{2}\leq\frac{2\tau_{N}^{2}K_{\max}^{2}}{\binom{N}{p}^{2}}\,h_{N}^{-2pd_{X}}\sum_{r=2}^{p}n_{N}^{2p-r}.$$

The count $n_{N}$ is binomial with $N$ trials and success probability at most $pB_{1}(2L_{0}h_{N})^{d_{X}}=:c_{0}h_{N}^{d_{X}}$. With $\mu_{N}:=c_{0}Nh_{N}^{d_{X}}$, Bernstein’s inequality gives $P(n_{N}>2\mu_{N})\leq\exp(-3\mu_{N}/8)$. Since $a_{N}=o(1)$, $Nh_{N}^{d_{X}}/\ln N\to\infty$, so this probability is $O(N^{-\alpha})$ uniformly in $w$. On the event $\{n_{N}\leq 2\mu_{N}\}$, the bound $\binom{N}{p}\geq N^{p}/(2^{p}p!)$ for $N\geq 2p$ and $Nh_{N}^{d_{X}}\geq 1$ give

$$\sum_{e\in\mathcal{E}_{N}}c_{e}^{2}\leq C_{V}\tau_{N}^{2}(Nh_{N}^{d_{X}})^{-2},\qquad C_{V}:=2K_{\max}^{2}(2^{p}p!)^{2}\sum_{r=2}^{p}(2c_{0})^{2p-r}.$$

Taking $t=Ma_{N}$ in (8) and using $a_{N}^{2}(Nh_{N}^{d_{X}})^{2}=Nh_{N}^{d_{X}}\ln N$,

$$P\bigl(|V_{N}(w)|\geq Ma_{N}\bigr)\leq 2\exp\left(-\frac{2M^{2}}{C_{V}}\,\frac{Nh_{N}^{d_{X}}}{\tau_{N}^{2}}\,\ln N\right)+P(n_{N}>2\mu_{N}).$$

Because $\tau_{N}\ll a_{N}^{-1}$, $\tau_{N}^{2}\leq Nh_{N}^{d_{X}}$ for all large $N$, so the first term is at most $2N^{-2M^{2}/C_{V}}\leq 2N^{-\alpha}$ once $M^{2}\geq\alpha C_{V}/2$. The constants do not depend on $w$, which proves the claim. ∎

## Appendix E Proof of Theorem 3.3

The following lemma is used in the proofs of Theorems 3.3 and 4.1. For a multi-index $\eta$, write $\eta!:=\eta_{1}!\cdots\eta_{d_{W}}!$ and $v^{\eta}:=v_{1}^{\eta_{1}}\cdots v_{d_{W}}^{\eta_{d_{W}}}$.

###### Lemma E.1 (Smoothing bias).

Suppose Assumptions 3.2(i) and 3.4 hold, and let $g:\mathbb{R}^{d_{W}}\to\mathbb{R}$ be bounded. Suppose that, for some $\delta\in(0,\infty]$, $g$ belongs to $\Sigma(\beta,L)$ on $\{v:\|v-w\|<\delta\}$ and its derivatives of order at most $\ell$ are bounded by $D$ there. Then

$$\left|\int K(u)g(w+h_{N}u)\,du-g(w)\right|\leq C_{\mathrm{b}}h_{N}^{\beta}\int\|u\|^{\beta}|K(u)|\,du,$$

where $C_{\mathrm{b}}:=c\bigl(L+D\sum_{j=1}^{\ell}\delta^{j-\beta}\bigr)+2\delta^{-\beta}\sup_{v}|g(v)|$ and $c$ depends only on $\ell$ and $d_{W}$. When $\delta=\infty$, the terms involving $\delta$ vanish.

###### Proof.

Because $\int K(u)\,du=1$, the left side equals $|\int K(u)[g(w+h_{N}u)-g(w)]\,du|$. Let $T(u):=\sum_{1\leq|\eta|\leq\ell}D^{\eta}g(w)(h_{N}u)^{\eta}/\eta!$. Since $\ell<\beta$, the moments $\int\|u\|^{j}|K(u)|\,du$, $0\leq j\leq\ell$, are finite by Assumptions 3.2(i) and 3.4, and Assumption 3.4 gives $\int K(u)T(u)\,du=0$, so the left side also equals $|\int K(u)[g(w+h_{N}u)-g(w)-T(u)]\,du|$. If $\|h_{N}u\|<\delta$, Taylor’s expansion with the Lagrange form of the remainder and the Hölder condition give $|g(w+h_{N}u)-g(w)-T(u)|\leq cL\|h_{N}u\|^{\beta}$. If $\|h_{N}u\|\geq\delta$, then $|g(w+h_{N}u)-g(w)|\leq 2\sup_{v}|g(v)|(\|h_{N}u\|/\delta)^{\beta}$ and, because $j<\beta$, $|T(u)|\leq cD\sum_{j=1}^{\ell}\|h_{N}u\|^{j}\leq cD\sum_{j=1}^{\ell}\delta^{j-\beta}\|h_{N}u\|^{\beta}$. In both cases the integrand is at most $C_{\mathrm{b}}h_{N}^{\beta}\|u\|^{\beta}|K(u)|$. ∎

###### Proof of Theorem 3.3.

The proof follows the general approach used in Hansen (2008). Applying Theorem 3.2 to the numerator and denominator gives

$$\sup_{\|w\|\leq c_{N}}|\hat{\Psi}_{N}(w)-E\hat{\Psi}_{N}(w)|$$ $$=O_{p}(a_{N}),$$ $$\sup_{\|w\|\leq c_{N}}|\hat{f}_{N}(w)-E\hat{f}_{N}(w)|$$ $$=O_{p}(a_{N}).$$

Both $\Psi$ and $f_{W}$ are bounded: $|\Psi|\leq B_{2}^{1/2}B_{1}^{p/2}$ by the first-moment bound in the proof of Theorem 3.1, and $f_{W}\leq B_{1}^{p}$. Because $E\hat{\Psi}_{N}(w)=\int K(u)\Psi(w+h_{N}u)\,du$ and $E\hat{f}_{N}(w)=\int K(u)f_{W}(w+h_{N}u)\,du$, applying Lemma E.1 with $\delta=\infty$ gives

$$\sup_{\|w\|\leq c_{N}}|E\hat{\Psi}_{N}(w)-\Psi(w)|$$ $$=O(h_{N}^{\beta}),$$ $$\sup_{\|w\|\leq c_{N}}|E\hat{f}_{N}(w)-f_{W}(w)|$$ $$=O(h_{N}^{\beta}).$$

Combining these stochastic and bias bounds,

$$\sup_{\|w\|\leq c_{N}}|\hat{\Psi}_{N}(w)-\Psi(w)|$$ $$=O_{p}(a_{N}^{*}),$$ $$\sup_{\|w\|\leq c_{N}}|\hat{f}_{N}(w)-f_{W}(w)|$$ $$=O_{p}(a_{N}^{*}).$$

Since $\Psi=mf_{W}$,

$$\hat{\Psi}_{N}(w)-m(w)\hat{f}_{N}(w)=[\hat{\Psi}_{N}(w)-\Psi(w)]-m(w)[\hat{f}_{N}(w)-f_{W}(w)].$$

Let $E_{N}:=\{\sup_{\|w\|\leq c_{N}}|\hat{f}_{N}(w)-f_{W}(w)|\leq\delta_{N}/2\}$. Because $\delta_{N}^{-1}a_{N}^{*}\to 0$, $P(E_{N})\to 1$. On $E_{N}$, $\hat{f}_{N}(w)\geq f_{W}(w)-\delta_{N}/2\geq\delta_{N}/2$ for all $\|w\|\leq c_{N}$. Hence, on $E_{N}$,

$$\begin{split}\sup_{\|w\|\leq c_{N}}|\hat{m}_{N}(w)-m(w)|&=\sup_{\|w\|\leq c_{N}}\frac{|\hat{\Psi}_{N}(w)-m(w)\hat{f}_{N}(w)|}{\hat{f}_{N}(w)}\\
&\leq\frac{2}{\delta_{N}}\left(\sup_{\|w\|\leq c_{N}}|\hat{\Psi}_{N}(w)-\Psi(w)|+\sup_{w}|m(w)|\sup_{\|w\|\leq c_{N}}|\hat{f}_{N}(w)-f_{W}(w)|\right)\\
&=O_{p}(\delta_{N}^{-1}a_{N}^{*}).\end{split}$$

Substituting $h_{N}\asymp(\ln N/N)^{1/(2\beta+d_{X})}$ into $a_{N}^{*}$ gives the second display. ∎

## Appendix F Proofs for Section 4

Recall $Z_{N,\mathbf{q}_{p}}(w)$ from Appendix B, and define its analogue for the denominator,

$$Z^{f}_{N,\mathbf{q}_{p}}(w):=\frac{1}{p!}\sum_{\mathbf{i}_{p}\in\mathcal{P}(\mathbf{q}_{p})}K_{\mathbf{i}_{p}}(w).$$

Stack them as

$$A_{N,\mathbf{q}_{p}}(w):=\begin{pmatrix}Z_{N,\mathbf{q}_{p}}(w)\\[2.0pt]
Z^{f}_{N,\mathbf{q}_{p}}(w)\end{pmatrix}.$$

Let $\overline{A}_{N,\mathbf{q}_{p}}(w):=E[A_{N,\mathbf{q}_{p}}(w)\mid\Xi_{\mathbf{q}_{p}}]$.

By the tower property and (2), the first projection defined in Section 4 can be written as

$$h_{N,1}(\xi;w)=E[\overline{A}_{N,\{1,\dots,p\}}(w)\mid\Xi_{1}=\xi]-E[\overline{A}_{N,\{1,\dots,p\}}(w)]=:\begin{pmatrix}h^{\Psi}_{N,1}(\xi;w)\\[2.0pt]
h^{f}_{N,1}(\xi;w)\end{pmatrix}.$$

###### Lemma F.1 (Hájek reduction).

Suppose Assumptions 3.1, 3.2, and 3.3(i) hold, and $Nh_{N}^{d_{X}}\to\infty$. At any fixed $w$,

$$\sqrt{Nh_{N}^{d_{X}}}\left[\hat{A}_{N}(w)-E\hat{A}_{N}(w)-\frac{p}{N}\sum_{i=1}^{N}h_{N,1}(\Xi_{i};w)\right]=o_{p}(1).$$

The triangular array $\{p\sqrt{h_{N}^{d_{X}}/N}\,h_{N,1}(\Xi_{i};w):1\leq i\leq N\}$ satisfies the Lindeberg condition.

###### Proof.

*Hájek reduction.* The argument is the same for the two coordinates in $\hat{A}_{N}(w)$; I give it for the numerator and note the change for the denominator at the end. Let $T_{N}(w):=\frac{p}{N}\sum_{i=1}^{N}h^{\Psi}_{N,1}(\Xi_{i};w)$ be the leading term. By Chebyshev’s inequality, it suffices to show $\Var\left[\hat{\Psi}_{N}(w)-T_{N}(w)\right]=o((Nh_{N}^{d_{X}})^{-1})$.

Conditioning first on $\Xi_{\mathbf{q}_{p}}$ and then on $\Xi_{i}$, and relabeling the agents by (2), the expression for $h_{N,1}$ above gives, for every $\mathbf{q}_{p}\in\mathcal{C}_{p,N}$ and every agent $i\in\mathbf{q}_{p}$,

$$E[Z_{N,\mathbf{q}_{p}}(w)\mid\Xi_{i}]=EZ_{N,\mathbf{q}_{p}}(w)+h^{\Psi}_{N,1}(\Xi_{i};w).$$

Hence $\Cov(Z_{N,\mathbf{q}_{p}}(w),h^{\Psi}_{N,1}(\Xi_{i};w))=E[h^{\Psi}_{N,1}(\Xi_{1};w)^{2}]$ if $i\in\mathbf{q}_{p}$, while $Z_{N,\mathbf{q}_{p}}(w)$ is independent of $\Xi_{i}$ if $i\notin\mathbf{q}_{p}$. Each agent belongs to $\binom{N-1}{p-1}=\frac{p}{N}\binom{N}{p}$ sets in $\mathcal{C}_{p,N}$, so

$$\Cov\bigl(\hat{\Psi}_{N}(w),T_{N}(w)\bigr)=\frac{p}{N}\sum_{i=1}^{N}\Cov\bigl(\hat{\Psi}_{N}(w),h^{\Psi}_{N,1}(\Xi_{i};w)\bigr)=\frac{p^{2}}{N}E[h^{\Psi}_{N,1}(\Xi_{1};w)^{2}]=\Var\left[T_{N}(w)\right],$$

and therefore $\Var\left[\hat{\Psi}_{N}(w)-T_{N}(w)\right]=\Var\left[\hat{\Psi}_{N}(w)\right]-\Var\left[T_{N}(w)\right]$.

To bound $\Var\left[\hat{\Psi}_{N}(w)\right]$, recall from the proof of Theorem 3.1 that $\mathcal{I}_{N,k}$ is the set of ordered pairs $(\mathbf{q}_{p},\mathbf{r}_{p})\in\mathcal{C}_{p,N}^{2}$ that share exactly $k$ agents, so that

$$\Var\left[\hat{\Psi}_{N}(w)\right]=\binom{N}{p}^{-2}\sum_{k=0}^{p}\sum_{(\mathbf{q}_{p},\mathbf{r}_{p})\in\mathcal{I}_{N,k}}\Cov\bigl(Z_{N,\mathbf{q}_{p}}(w),Z_{N,\mathbf{r}_{p}}(w)\bigr).$$

Pairs in $\mathcal{I}_{N,0}$ are independent and contribute zero. If $(\mathbf{q}_{p},\mathbf{r}_{p})\in\mathcal{I}_{N,1}$ share the agent $i$, then $Z_{N,\mathbf{q}_{p}}(w)$ and $Z_{N,\mathbf{r}_{p}}(w)$ share no other agent primitive and no link shock, so they are independent given $\Xi_{i}$, and (9) gives $\Cov(Z_{N,\mathbf{q}_{p}}(w),Z_{N,\mathbf{r}_{p}}(w))=E[h^{\Psi}_{N,1}(\Xi_{1};w)^{2}]$. Since $|\mathcal{I}_{N,1}|=p\binom{N}{p}\binom{N-p}{p-1}$,

$$\Var\left[\hat{\Psi}_{N}(w)\right]-\Var\left[T_{N}(w)\right]$$ $$=\left(\frac{p\binom{N-p}{p-1}}{\binom{N}{p}}-\frac{p^{2}}{N}\right)E[h^{\Psi}_{N,1}(\Xi_{1};w)^{2}]$$ $$\quad+\binom{N}{p}^{-2}\sum_{k=2}^{p}\sum_{(\mathbf{q}_{p},\mathbf{r}_{p})\in\mathcal{I}_{N,k}}\Cov\bigl(Z_{N,\mathbf{q}_{p}}(w),Z_{N,\mathbf{r}_{p}}(w)\bigr).$$

The first term is nonpositive because $\binom{N-p}{p-1}\leq\binom{N-1}{p-1}$. The second is at most $C\sum_{k=2}^{p}(Nh_{N}^{d_{X}})^{-k}$ by (4), (5), and the counting step in the proof of Theorem 3.1. Hence

$$\Var\left[\sqrt{Nh_{N}^{d_{X}}}\,\bigl(\hat{\Psi}_{N}(w)-T_{N}(w)\bigr)\right]\leq C\sum_{k=2}^{p}(Nh_{N}^{d_{X}})^{1-k}\to 0.$$

The same argument with $Y\equiv 1$, which satisfies Assumption 3.1 with $B_{2}=\max\{1,B_{1}\}^{2p}$, gives the denominator coordinate, with $\hat{f}_{N}(w)$, $Z^{f}_{N,\mathbf{q}_{p}}(w)$, and $h^{f}_{N,1}$ in place of $\hat{\Psi}_{N}(w)$, $Z_{N,\mathbf{q}_{p}}(w)$, and $h^{\Psi}_{N,1}$. The higher-order Hoeffding projections and the link-shock remainder need no separate treatment: both enter the variance only through the pairs with $k\geq 2$.

*Lindeberg condition.* Fix an ordered tuple $\mathbf{i}_{p}$ and a position $a$, and let $g_{a}(\xi):=E[K_{\mathbf{i}_{p}}(w)Y_{\mathbf{i}_{p}}\mid\Xi_{i_{a}}=\xi]$. By the definition of $h_{N,1}$ and (2),

$$h^{\Psi}_{N,1}(\xi;w)=\frac{1}{p}\sum_{a=1}^{p}\bigl(g_{a}(\xi)-Eg_{a}(\Xi_{1})\bigr),\qquad E|h^{\Psi}_{N,1}(\Xi_{1};w)|^{s}\leq\frac{2^{s}}{p}\sum_{a=1}^{p}E|g_{a}(\Xi_{1})|^{s},$$

the second by convexity. Write $\xi=(x,u)$, write $x_{-a}$ for the covariates of the agents other than $i_{a}$, and let $\kappa_{x}(x_{-a}):=h_{N}^{-d_{W}}|K((x_{\mathbf{i}_{p}}-w)/h_{N})|\prod_{b\neq a}f(x_{b})$, with $x_{i_{a}}=x$ in $x_{\mathbf{i}_{p}}$, be the kernel weight times the density of the other agents’ covariates. Conditioning on $X_{\mathbf{i}_{p}}$ and $U_{i_{a}}$ and integrating out $x_{-a}$,

$$|g_{a}(x,u)|\leq\int E\bigl[|Y_{\mathbf{i}_{p}}|\bigm|X_{\mathbf{i}_{p}}=x_{\mathbf{i}_{p}},\,U_{i_{a}}=u\bigr]\kappa_{x}(x_{-a})\,dx_{-a}.$$

The total mass of $\kappa_{x}$ is at most $\bar{\kappa}_{N}:=C_{2}B_{1}^{p-1}h_{N}^{-d_{X}}$, by the change of variables in Step 1 of the proof of Lemma C.1(i) with $A=\{a\}$. Jensen’s inequality, applied to the probability measure $\kappa_{x}/\int\kappa_{x}$ and then to the conditional expectation, gives

$$|g_{a}(x,u)|^{s}\leq\bar{\kappa}_{N}^{s-1}\int E\bigl[|Y_{\mathbf{i}_{p}}|^{s}\bigm|X_{\mathbf{i}_{p}}=x_{\mathbf{i}_{p}},\,U_{i_{a}}=u\bigr]\kappa_{x}(x_{-a})\,dx_{-a}.$$

Integrating over $\Xi_{i_{a}}=(x,u)$, and using that $U_{i_{a}}$ is independent of the covariates, replaces the conditional moment by $E[|Y_{\mathbf{i}_{p}}|^{s}\mid X_{\mathbf{i}_{p}}=x_{\mathbf{i}_{p}}]$ and $\kappa_{x}$ by the kernel weight times $\prod_{b=1}^{p}f(x_{b})$; the resulting integral is bounded by $B_{2,s}C_{1}$ exactly as in the proof of Lemma C.1(iii). Hence $E|g_{a}(\Xi_{1})|^{s}\leq\bar{\kappa}_{N}^{s-1}B_{2,s}C_{1}$ and $E|h^{\Psi}_{N,1}(\Xi_{1};w)|^{s}=O(h_{N}^{-(s-1)d_{X}})$; the same argument with $Y\equiv 1$ gives the bound for $h^{f}_{N,1}$. For the scaled summands,

$$\sum_{i=1}^{N}E\left\|p\sqrt{h_{N}^{d_{X}}/N}\;h_{N,1}(\Xi_{i};w)\right\|^{s}\leq CN^{1-s/2}h_{N}^{sd_{X}/2}h_{N}^{-(s-1)d_{X}}=C(Nh_{N}^{d_{X}})^{1-s/2}\to 0.$$

Since $s>2$, this Lyapunov condition implies the Lindeberg condition. ∎

###### Proof of Theorem 4.1.

By Lemma F.1,

$$\sqrt{Nh_{N}^{d_{X}}}\bigl(\hat{A}_{N}(w)-E\hat{A}_{N}(w)\bigr)=p\sqrt{\frac{h_{N}^{d_{X}}}{N}}\sum_{i=1}^{N}h_{N,1}(\Xi_{i};w)+o_{p}(1).$$

For each $N$, the summands on the right are i.i.d. with mean zero, and their sum has covariance matrix $p^{2}h_{N}^{d_{X}}\Var\left[h_{N,1}(\Xi_{1};w)\right]\to\Omega(w)$ by Assumption 4.1. They satisfy the Lindeberg condition by Lemma F.1, so the Lindeberg–Feller central limit theorem and the Cramér–Wold device give

$$\sqrt{Nh_{N}^{d_{X}}}\bigl(\hat{A}_{N}(w)-E\hat{A}_{N}(w)\bigr)\to_{d}N(0,\Omega(w)).$$

For the bias, choose $\delta\in(0,1]$ such that the closed ball $\{v:\|v-w\|\leq\delta\}$ lies in the neighborhood of $w$ on which $f_{W}$ and $m$ belong to $\Sigma(\beta,L)$. Their derivatives of order at most $\ell$ are continuous, hence bounded, on this compact ball, so by the product rule $\Psi=mf_{W}$ and $f_{W}$ satisfy the conditions of Lemma E.1 on $\{v:\|v-w\|<\delta\}$. Both functions are bounded on $\mathbb{R}^{d_{W}}$: $|\Psi|\leq B_{2}^{1/2}B_{1}^{p/2}$ by the first-moment bound in the proof of Theorem 3.1, and $f_{W}\leq B_{1}^{p}$. Because $E\hat{\Psi}_{N}(w)=\int K(u)\Psi(w+h_{N}u)\,du$ and $E\hat{f}_{N}(w)=\int K(u)f_{W}(w+h_{N}u)\,du$, Lemma E.1 gives $E\hat{A}_{N}(w)-A(w)=O(h_{N}^{\beta})$. Since $r$ is continuously differentiable near $A(w)$, it follows that $m_{N}^{0}(w)-m(w)=r(E\hat{A}_{N}(w))-r(A(w))=O(h_{N}^{\beta})$.

Applying Theorem 3.1 to the numerator and, with $Y\equiv 1$, to the denominator shows that the variance of $\hat{A}_{N}(w)$ tends to zero; together with $E\hat{A}_{N}(w)\to A(w)$, this gives $\hat{A}_{N}(w)\to_{p}A(w)$. Because $f_{W}(w)>0$, the event on which $\hat{f}_{N}(w)$ and $E\hat{f}_{N}(w)$ are both positive has probability tending to one. On this event, every point on the segment between $E\hat{A}_{N}(w)$ and $\hat{A}_{N}(w)$ has a positive second coordinate, so $r$ is continuously differentiable along the segment and the mean value theorem gives

$$\sqrt{Nh_{N}^{d_{X}}}\bigl(\hat{m}_{N}(w)-m_{N}^{0}(w)\bigr)=\nabla r(\bar{A}_{N})^{\prime}\sqrt{Nh_{N}^{d_{X}}}\bigl(\hat{A}_{N}(w)-E\hat{A}_{N}(w)\bigr)$$

for some $\bar{A}_{N}$ on the segment. Since $\bar{A}_{N}\to_{p}A(w)$ and $\nabla r$ is continuous at $A(w)$, Slutsky’s lemma gives the first result, with asymptotic variance $\nabla r(A(w))^{\prime}\Omega(w)\nabla r(A(w))=\sigma_{m}^{2}(w)$. Under $\sqrt{Nh_{N}^{d_{X}}}\,h_{N}^{\beta}\to 0$, the bias $m_{N}^{0}(w)-m(w)$ is $o((Nh_{N}^{d_{X}})^{-1/2})$, which gives the second result. ∎

## Notes

1.  Here the covariates enter through the agent primitives, and the regression function conditions on them, which neither paper considers.
