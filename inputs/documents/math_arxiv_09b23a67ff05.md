---
url: https://arxiv.org/abs/2611.23524v1
published: 2026-11-17T21:25:02+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# Balancing Partition Forest for Causal Weighting

## Abstract

Balancing weights are used in observational causal inference to construct a population in which the treatment is independent of observed pretreatment covariates. The ideal weight is the ratio between the product of the covariate and treatment marginals and their joint distribution, for binary and continuous treatments alike. We propose Balancing Partition Tree (BPT) and Balancing Partition Forest (BPF), which estimate this ratio on a learned rectangular partition of covariate–treatment space. Each split maximizes the gain in a Bregman divergence computed from joint and marginal counts. Two choices of divergence yield criteria that maximize the mutual information captured by the partition or reduce the squared error of the weights. We show that the population residual of either criterion bounds the bias of inverse-probability-weighted and doubly robust response estimators that use the population partition weights. Across 17 synthetic and semi-synthetic settings and three response estimators, BPF obtains the lowest mean RMSE rank among seven weight estimators, and a single tree fits in 0.14 seconds on 16,512 observations.

## 1 Introduction

Estimating causal effects from observational data requires accounting for systematic differences in treatment assignment across individuals. When treatment depends on pretreatment covariates, comparisons across treatment levels may conflate treatment effects with differences in the underlying covariate distributions. A widely used strategy is to reweight the observed data to construct a population in which treatment and covariates are independent (Rosenbaum and Rubin, 1983; Robins et al., 2000). Let $P_{XT}$ denote the observed joint distribution of covariates $X$ and treatment $T$, with marginals $P_{X}$ and $P_{T}$. The target distribution is their product $Q=P_{X}\otimes P_{T}$, and the corresponding stabilized balancing weight is the density ratio $w=dQ/dP_{XT}$. This formulation applies to binary, categorical, and continuous treatments, providing a unified view of balancing-weight estimation.

Despite this simple characterization of the population, estimating balancing weights remains challenging. Propensity-score and conditional-density approaches require modeling treatment assignment, potentially producing inaccurate or highly variable weights when treatment–covariate relationships are complex. Covariate-balancing methods instead target selected balance conditions, which need not eliminate general forms of dependence. More flexible density-ratio approaches, such as permutation weighting (Arbour et al., 2021), learn to distinguish observed treatment–covariate pairs from pairs generated under an empirical independence distribution. Although this avoids specifying a conditional treatment model, generating reference pairs and fitting classifiers can introduce additional computational costs, particularly when multiple permutations are used. These considerations motivate an alternative research question which comprises: can balancing weights be learned flexibly and efficiently by directly exploiting the structure of the independence distribution, without explicitly generating reference observations?

We address this question by proposing Balancing Partition Tree (BPT) and Balancing Partition Forest (BPF), which are adaptations of Partition Tree and Partition Forest (Angelim and Leite, 2026) for causal weighting. Our central observation is that rectangular partitions of covariate–treatment space provide a natural representation of the target density ratio. For a cell $A=A_{X}\times A_{T}$, the product structure of $Q$ gives $Q(A)=P_{X}(A_{X})P_{T}(A_{T})$. Consequently, its balancing weight can be estimated directly as the ratio of the product of empirical marginal masses to the empirical joint mass. This reduces cell-wise density-ratio estimation to counting observations, without fitting a conditional treatment density or generating permuted samples.

The partition is learned adaptively by selecting splits that improve a Bregman-divergence objective. We develop two instances of this framework: a mutual-information criterion that greedily increases the treatment–covariate dependence captured by the partition, and a squared-error criterion that reduces the population approximation error of the balancing weights. Both criteria depend only on joint and marginal cell counts and admit efficient split evaluation through cumulative statistics. Because marginal splits alone cannot reveal dependence at the root, the tree also permits exploration splits that expose treatment–covariate interactions. To reduce sensitivity to individual partitions, BPF aggregates bootstrap trees through the harmonic mean of their estimated weights. Figure 1 illustrates the resulting construction.

Beyond the computational formulation, we establish a theoretical connection between partition quality and causal estimation error. A Bregman decomposition separates the approximation error induced by the partition from the error associated with estimating its cell weights. For the two splitting objectives, the population approximation residual can be expressed, respectively, in terms of residual mutual information and squared weight error. Under appropriate regularity conditions, these quantities yield bounds on the bias of inverse-probability-weighted and doubly robust causal-response estimators when population partition weights are used. Thus, the partition criteria are connected not only to density-ratio approximation but also to the downstream causal estimation problem.

We evaluate the proposed methods across seven synthetic data-generating processes, two sample sizes, and three semi-synthetic datasets, yielding 17 experimental settings. We compare seven weight estimators for response estimation using the Marginal Structural Model (Robins et al., 2000), the Generalized Propensity Score (Hirano and Imbens, 2004), and the Doubly Robust (Kennedy et al., 2017) approaches under a common tuning protocol. BPF achieves the lowest overall mean response-RMSE rank under all three estimators, with ranks of 2.29, 2.12, and 2.24, respectively. Forest aggregation generally improves accuracy over individual partition trees, while weight-range diagnostics yield fewer extreme estimates than some competing approaches across the evaluated settings. The method also offers efficient fitting: on 16,512 observations, a single BPT fits in 0.142 seconds, compared with 107.478 seconds for the evaluated permutation-weighting implementation using 100 permutations, under the single-thread, fixed-configuration timing protocol.

Our contributions are threefold. First, we introduce an adaptive partition-based framework for balancing-weight estimation, with two count-based Bregman splitting criteria and harmonic forest aggregation (Sec. 3). Second, we establish a Bregman risk decomposition and population causal-bias bounds that connect the quality of partition approximations to weighted and doubly robust estimation (Sec. 4). Third, we provide an empirical evaluation across binary and continuous treatments, multiple causal-response estimators, and diverse synthetic and semi-synthetic settings, including analyses of weight stability and computational cost (Sec. 5).

## 2 Related work

#### Balancing weights.

Inverse-probability weighting has roots in the Horvitz–Thompson estimator (Horvitz and Thompson, 1952). Rosenbaum and Rubin (1983) established the balancing property of the propensity score, and Robins et al. (2000) used inverse-probability weights to fit marginal structural models. Later methods target sample balance directly. Entropy balancing (Hainmueller, 2012) calibrates weights to covariate moments, CBPS (Imai and Ratkovic, 2014; Fong et al., 2018) adds balance conditions to the propensity model for binary and continuous treatments, and stable balancing weights (Zubizarreta, 2015) minimize weight variance under approximate balance. For continuous treatments, independence weights (Huling et al., 2024) minimize a measure of dependence between treatment and covariates.

#### Density ratios and permutation weighting.

Permutation weighting (Arbour et al., 2021) estimates balancing weights with a classifier that separates observed pairs from pairs with permuted treatments, and relates classifier regret to causal estimation error through Bregman divergences. Averaging over permutations reduces their variability at the cost of additional classifier fits. We obtain the reference mass of each cell directly from marginal counts, so fitting a tree requires no permuted pairs. Our tuning protocol in the experiments section uses the held-out permutation log loss of Arbour et al. (2021).

#### Density-ratio estimation.

Direct density-ratio estimators fit the ratio without estimating the two densities, by Kullback–Leibler importance estimation (Sugiyama et al., 2007), by least squares (Kanamori et al., 2009) or by convex risk minimization (Nguyen et al., 2010). Sugiyama et al. (2012) unify these methods as density-ratio matching under a Bregman divergence. Our two criteria belong to this family, restricted to piecewise-constant functions on a learned partition and with the product of the empirical marginals as the reference sample.

#### Adaptive partitions and information divergence.

Darbellay and Vajda (1999) estimate mutual information on adaptive rectangular partitions refined at marginal quantiles. On a fixed partition, our cell weights are the reciprocals of their joint-to-product ratios. Their decomposition of mutual information into a partition term and a within-cell residual is a precursor of our residual mutual information. Silva and Narayanan (2010) give consistency conditions for data-dependent, non-product partitions, and Wang et al. (2005) estimate divergences on data-dependent partitions. We select splits by a Bregman gain (Banerjee et al., 2005) and relate the remaining residual to causal bias in Sec. 4.

## 3 Methodology

Figure 1: Balancing partition trees on 80 observed pairs. (a) Treatment–covariate dependence. (b) Each cell’s weight is computed from its joint and marginal counts. (c) The partition and its corresponding tree, with leaf weights shown numerically. Red cells are down-weighted; blue cells are up-weighted to approximate independence.

### 3.1 Notation and setup

We observe a dataset $\mathcal{D}=\{(x_{i},t_{i},y_{i})\}_{i=1}^{N}$ of independent observations drawn from the distribution of $(X,T,Y)$, where $X\in\mathcal{X}$ denotes pretreatment covariates, $T\in\mathcal{T}$ denotes treatment, and $Y\in\mathbb{R}$ denotes the outcome. Both $\mathcal{X}$ and $\mathcal{T}$ may contain continuous and categorical coordinates. Let $Y(t)$ denote the potential outcome under treatment $t$. Our downstream target is the Average Response Function (ARF) $\mu(t)=\mathbb{E}[Y(t)]$, assumed finite.

Balancing weights aim to make treatment independent of the observed covariates while preserving their marginal distributions. Let $P_{XT}$ denote the joint distribution of $(X,T)$, with marginals $P_{X}$ and $P_{T}$. The target distribution is therefore

$$Q:=P_{X}\otimes P_{T}.$$

We assume that $P_{XT}$ and $Q$ are mutually absolutely continuous. This allows us to define the stabilized weight:

$$w:=\frac{dQ}{dP_{XT}}.$$

Since $w\,dP_{XT}=dQ$, weighting the joint distribution by $w$ makes $X$ and $T$ independent.

A causal interpretation additionally requires consistency, $Y=Y(T)$, and conditional exchangeability, $Y(t)\perp T\mid X$ for each treatment value under consideration. The condition $Q\ll P_{XT}$ supplies overlap: combinations of covariates and treatment with positive probability under the target distribution must also be supported by the observed distribution.

Our estimation task is to learn $w$ from the observed pairs $\{(x_{i},t_{i})\}_{i=1}^{N}$ and use its estimate $\widehat{w}$ as balancing weights. Outcomes enter the subsequent causal-response estimator. We write $\widehat{P}_{XT}$, $\widehat{P}_{X}$, and $\widehat{P}_{T}$ for the empirical joint and marginal measures, and $\widehat{Q}=\widehat{P}_{X}\otimes\widehat{P}_{T}$ for their product. For measurable sets $A,B\subseteq\mathcal{X}\times\mathcal{T}$ with $P_{XT}(A)>0$, define $P_{A}(B):=P_{XT}(B\cap A)/P_{XT}(A)$. Similarly, $Q_{A}(B):=Q(B\cap A)/Q(A)$ when $Q(A)>0$.

### 3.2 Cell-wise weight estimation

A balancing tree estimates $w$ by comparing joint and marginal frequencies within rectangular regions of covariate–treatment space. Its leaves form a partition $\pi=\{A_{1},\ldots,A_{L}\}$ of $\mathcal{X}\times\mathcal{T}$, and the estimated weight is constant within each leaf. Each cell has the form $A=A_{X}\times A_{T}$, with continuous coordinates restricted to intervals and categorical coordinates to subsets of their categories.

The rectangular structure makes the reference probability factor: $Q(A)=P_{X}(A_{X})P_{T}(A_{T})$. We therefore estimate the weight within an occupied leaf by

$$\widehat{w}_{A}=\frac{\widehat{P}_{X}(A_{X})\widehat{P}_{T}(A_{T})}{\widehat{P}_{XT}(A)}=\frac{n_{X}(A_{X})n_{T}(A_{T})}{N\,n_{XT}(A)},$$

where $n_{XT}(A)$ counts observed pairs in $A$, while $n_{X}(A_{X})$ and $n_{T}(A_{T})$ count observations in its respective projections. A weight below one indicates that the cell occurs more frequently than expected under independence.

For arbitrary cell values $g_{A}\geq 0$, define

$$g_{\pi}(x,t)=\sum_{A\in\pi}\mathbf{1}\{(x,t)\in A\}g_{A}.$$

The population cell-average approximation takes $g_{A}=w_{A}$:

$$w_{\pi}(x,t)=\sum_{A\in\pi}\mathbf{1}\{(x,t)\in A\}w_{A},\qquad w_{A}:=\frac{Q(A)}{P_{XT}(A)}=\mathbb{E}_{P_{XT}}[w\mid(X,T)\in A],$$

where cells with $P_{XT}(A)=0$ are omitted. Equivalently, $w_{\pi}=\mathbb{E}_{P_{XT}}[w\mid\sigma(\pi)]$. The tree estimate takes $g_{A}=\widehat{w}_{A}$ from Equation 2: for a pair $(x,t)$ in an occupied leaf $A$, it returns $\widehat{w}_{\pi}(x,t)=\widehat{w}_{A}$.

### 3.3 Learning the partition

We grow the tree by successive binary refinements, starting from $\pi^{(0)}=\{\mathcal{X}\times\mathcal{T}\}$. At iteration $k$, a candidate split divides a leaf $A\in\pi^{(k)}$ into two disjoint children $A_{\ell}$ and $A_{r}$. Each split acts on one coordinate of either $X$ or $T$: continuous coordinates are split at a threshold, while categorical coordinates are split by membership in a subset of categories. Both children therefore retain the rectangular structure of their parent. The candidate partition is

$$\pi^{\prime}=\bigl(\pi^{(k)}\setminus\{A\}\bigr)\cup\{A_{\ell},A_{r}\}.$$

For a differentiable, strictly convex function $f:(0,\infty)\to\mathbb{R}$ with $f(1)=0$, the Bregman divergence between $a,b>0$ is $B_{f}(a,b):=f(a)-f(b)-f^{\prime}(b)(a-b)$, and the $f$-divergence between probability measures $Q\ll P$ is $D_{f}(Q\mid\mid P):=\mathbb{E}_{P}[f(dQ/dP)]$. We search for the partition and cell values that minimize the population risk $R(g_{\pi}):=\mathbb{E}_{P_{XT}}[B_{f}(w,g_{\pi})]$. Theorem 1, which follows the Bregman information decomposition of Banerjee et al. (2005), splits $R(g_{\pi})$ into the divergence between $Q$ and $P_{XT}$, which does not depend on the partition, and a term that does.

###### Theorem 1 (Bregman decomposition (Banerjee et al., 2005)).

Let $P$ and $Q$ be probability measures on a common space with $Q\ll P$ and $D_{f}(Q\mid\mid P)<\infty$. Let $g_{\pi}$ be a cell-constant approximation of the Radon–Nikodym derivative $w=dQ/dP$ on a finite partition $\pi$, as defined in Equation 3, with $g_{A}>0$ and cells of positive mass under both measures. Let $P_{\pi}$ and $Q_{\pi}$ denote the measures induced on the cells of $\pi$, with $p_{A}:=P(A)$, $q_{A}:=Q(A)$ and $w_{A}:=q_{A}/p_{A}$ for any cell $A\in\pi$. The population risk $R(g_{\pi}):=\mathbb{E}_{P}[B_{f}(w,g_{\pi})]$ satisfies

$$R(g_{\pi})=D_{f}(Q\mid\mid P)-J(g_{\pi}),\quad J(g_{\pi})=D_{f}(Q_{\pi}\mid\mid P_{\pi})-\sum_{A\in\pi}p_{A}B_{f}(w_{A},g_{A})$$

with $D_{f}$ the $f$-divergence induced by $f$. In particular, if $g_{A}=w_{A}$ for all $A\in\pi$, then:

$$R(w_{\pi})=D_{f}(Q\mid\mid P)-D_{f}(Q_{\pi}\mid\mid P_{\pi}).$$

The proof is given in App. A. In the remainder, we apply the theorem with $P=P_{XT}$ and $Q=P_{X}\otimes P_{T}$. Theorem 1 shows that the population risk is minimized by maximizing the $f$-divergence between the induced measures $Q_{\pi}$ and $P_{\pi}$. This motivates the following definition of the gain of a split. Let $g_{\pi^{\prime}}$ agree with $g_{\pi}$ outside $A$ and take the values $g_{A_{\ell}}$ and $g_{A_{r}}$ on the children. Since every other cell keeps its contribution, Equation 5 gives the gain of the split:

$$G(\pi,\pi^{\prime}) =R(g_{\pi})-R(g_{\pi^{\prime}})$$

$$=\sum_{B\in\{A_{\ell},A_{r}\}}p_{B}\big(f(w_{B})-f(w_{A})\big)+p_{A}B_{f}(w_{A},g_{A})-\sum_{B\in\{A_{\ell},A_{r}\}}p_{B}B_{f}(w_{B},g_{B}).$$

When $g_{C}=w_{C}$ for every cell $C$, the Bregman terms vanish and

$$G(\pi,\pi^{\prime})=\sum_{B\in\{A_{\ell},A_{r}\}}p_{B}\big(f(w_{B})-f(w_{A})\big).$$

By Jensen’s inequality, the gain in Equation 8 is nonnegative, since $w_{A}$ is the average of $w_{A_{\ell}}$ and $w_{A_{r}}$ with weights $p_{A_{\ell}}/p_{A}$ and $p_{A_{r}}/p_{A}$. The choice of $f$ determines the gain criterion and how error is penalized. We focus on two choices. Corollary 2 shows that we can choose $f$ to minimize the squared error between the true ratio $w$ and its cell-constant approximation $g_{\pi}$, with a gain criterion that depends only on the cell statistics $p_{A}$, $q_{A}$ and $g_{A}$.

###### Corollary 2 (Squared-error gain).

Let $f(t)=(t-1)^{2}$. Then $B_{f}(a,b)=(a-b)^{2}$, $D_{f}(Q\mid\mid P)=\chi^{2}(Q\mid\mid P)$ and $D_{f}(Q_{\pi}\mid\mid P_{\pi})=\sum_{A\in\pi}p_{A}(w_{A}-1)^{2}=\chi^{2}(Q_{\pi}\mid\mid P_{\pi})$. The population Bregman divergence is the expected squared error of the weights,

$$R(g_{\pi})=\mathbb{E}_{P}[(w-g_{\pi})^{2}]=\chi^{2}(Q\mid\mid P)-\chi^{2}(Q_{\pi}\mid\mid P_{\pi})+\sum_{A\in\pi}p_{A}(w_{A}-g_{A})^{2},$$

and the gain of a split is

$$G_{L^{2}}(\pi,\pi^{\prime})=\sum_{B\in\{A_{\ell},A_{r}\}}p_{B}(w_{B}-1)^{2}-p_{A}(w_{A}-1)^{2}+p_{A}(w_{A}-g_{A})^{2}-\sum_{B\in\{A_{\ell},A_{r}\}}p_{B}(w_{B}-g_{B})^{2}.$$

In particular, if $g_{C}=w_{C}$ for every cell $C$, the gain is the increase in the chi-squared divergence between the induced measures:

$$G_{L^{2}}(\pi,\pi^{\prime})=\sum_{B\in\{A_{\ell},A_{r}\}}p_{B}(w_{B}-1)^{2}-p_{A}(w_{A}-1)^{2}.$$

When $\chi^{2}(Q\mid\mid P_{XT})<\infty$, define the squared-error partition residual by

$$\Delta_{\pi}^{L^{2}}:=\chi^{2}(Q\mid\mid P_{XT})-\chi^{2}(Q_{\pi}\mid\mid P_{\pi})=\mathbb{E}_{P_{XT}}[(w-w_{\pi})^{2}].$$

Since $w_{\pi}$ has mean one under $P_{XT}$, the chi-squared divergence $\chi^{2}(Q_{\pi}\mid\mid P_{\pi})$ equals the variance of the weights $\mathrm{Var}_{P_{XT}}[w_{\pi}]$.

Corollary 3 shows that, with $f=-\log$, the gain equals the increase in the mutual information between $X$ and $T$ captured by the partition.

###### Corollary 3 (Mutual-information gain).

Let $P=P_{XT}$, $Q=P_{X}\otimes P_{T}$ and $f(t)=-\log t$. Then $B_{f}(a,b)=a/b-\log(a/b)-1$ is the Itakura–Saito divergence, $D_{f}(Q\mid\mid P)=D_{\mathrm{KL}}(P\mid\mid Q)=I(X;T)$, and $D_{f}(Q_{\pi}\mid\mid P_{\pi})=\sum_{A\in\pi}p_{A}\log(p_{A}/q_{A})=D_{\mathrm{KL}}(P_{\pi}\mid\mid Q_{\pi})=:I_{\pi}$ is the mutual information captured by the partition. The population Bregman divergence is

$$R(g_{\pi})=\mathbb{E}_{P}\left[\frac{w}{g_{\pi}}-\log\frac{w}{g_{\pi}}-1\right]=I(X;T)-I_{\pi}+\sum_{A\in\pi}p_{A}\left(\frac{w_{A}}{g_{A}}-\log\frac{w_{A}}{g_{A}}-1\right),$$

and the gain of a split is

$$G_{\mathrm{MI}}(\pi,\pi^{\prime})=\sum_{B\in\{A_{\ell},A_{r}\}}p_{B}\log\frac{p_{B}}{q_{B}}-p_{A}\log\frac{p_{A}}{q_{A}}+p_{A}B_{f}(w_{A},g_{A})-\sum_{B\in\{A_{\ell},A_{r}\}}p_{B}B_{f}(w_{B},g_{B}).$$

In particular, if $g_{C}=w_{C}$ for every cell $C$, the gain is the increase in the mutual information captured by the partition:

$$G_{\mathrm{MI}}(\pi,\pi^{\prime})=I_{\pi^{\prime}}-I_{\pi}=\sum_{B\in\{A_{\ell},A_{r}\}}p_{B}\log\frac{p_{B}}{q_{B}}-p_{A}\log\frac{p_{A}}{q_{A}}.$$

When $I(X;T)<\infty$, define the residual mutual information by

$$\Delta_{\pi}^{\mathrm{MI}}:=I(X;T)-I_{\pi}=\mathbb{E}_{P_{XT}}\left[\frac{w}{w_{\pi}}-\log\frac{w}{w_{\pi}}-1\right].$$

Both residuals $\Delta_{\pi}^{\mathrm{MI}}$ and $\Delta_{\pi}^{L^{2}}$ measure population partition approximation error, while the cell-estimation terms in Equations 9 and 13 account for the use of fitted cell values.

### 3.4 Split search

The gains of Cors. 2 and 3 require the masses $p_{B}$ and $q_{B}$ of each candidate child $B$. We use their empirical counterparts $\widehat{p}_{B}$ and $\widehat{q}_{B}$, computed from the counts $n_{XT}$, $n_{X}$ and $n_{T}$ of Equation 2, and evaluate the gains with $g_{C}=w_{C}$, that is, Equations 11 and 15. The search follows Partition Tree (Angelim and Leite, 2026).

#### Ordered coordinates.

We sort each ordered coordinate once and visit its candidate thresholds in increasing order, updating the three counts of the left child cumulatively. Evaluating a coordinate therefore takes a single scan, as in decision trees (Breiman et al., 1984). To reduce the cost further, we restrict thresholds to the boundaries of at most $H$ quantile bins per coordinate and scan bin histograms, as in histogram-based gradient boosting (Ke et al., 2017).

#### Categorical coordinates.

For a categorical coordinate $j$, let $A_{j,c}$ denote the part of the leaf whose coordinate $j$ equals category $c$. We sort the categories by the ratio $\widehat{p}_{A_{j,c}}/\widehat{q}_{A_{j,c}}$ and evaluate each prefix of the sorted categories as a candidate left child, following Partition Tree (Angelim and Leite, 2026).

#### Exploration splits.

Every single-coordinate split of the root has zero gain. A child of the root has the form $A_{X}\times\mathcal{T}$ or $\mathcal{X}\times A_{T}$, so its joint mass equals its product mass and its weight is one. When no candidate has positive gain, the tree takes an exploration split, which divides a leaf into two children with balanced joint counts along one coordinate, alternating between covariate and treatment coordinates. A tree takes at most $k_{e}$ exploration splits, and positive-gain splits always take priority.

#### Stopping.

A child is admissible only if its joint count reaches a tuned minimum and each marginal count is at least $\kappa\sqrt{N}$, where $\kappa>0$ is the tuned marginal floor factor and $N$ is the training sample size. Growth stops when no admissible split has gain above a minimum, or at a maximum number of leaves. Appendix B gives the details of the search.

### 3.5 Balancing Partition Forests

A Balancing Partition Forest grows $N_{F}$ trees, each on a bootstrap resample of the training pairs. The forest averages the joint-to-product ratios $1/\widehat{w}_{\pi}$ of its trees, which is the harmonic mean of their weights. For a set of trees $F=\{\pi_{1},\ldots,\pi_{N_{F}}\}$, the forest estimate is

$$\widehat{w}_{F}(x,t)=\left(\frac{1}{N_{F}}\sum_{\pi\in F}\widehat{w}_{\pi}(x,t)^{-1}\right)^{-1}.$$

The harmonic mean is at most the geometric and arithmetic means, so a single tree with a large cell weight cannot dominate the forest weight.

## 4 Causal bias bounds

We relate the partition residuals to population causal-response bias. Let $m(x,t)=\mathbb{E}[Y\mid X=x,T=t]$ denote the conditional outcome mean and $\widehat{m}(x,t)$ an approximation. For the population analysis, treat the nuisance approximations as fixed and define the outcome error by

$$e(x,t):=m(x,t)-\widehat{m}(x,t).$$

The doubly robust pseudo-outcome (Kennedy et al., 2017) is

$$\xi(\widehat{w},\widehat{m})=\widehat{w}(X,T)(Y-\widehat{m}(X,T))+\int\widehat{m}(x,T)\,dP_{X}(x).$$

Under consistency, conditional exchangeability and positivity, $\mathbb{E}[\xi(\widehat{w},\widehat{m})\mid T=t]=\mu(t)$ whenever either $\widehat{m}=m$ or $\widehat{w}=w$, provided the expectations exist. For the population partition weights, the conditional bias is

$$b_{\pi}(t) :=\mathbb{E}[\xi(w_{\pi},\widehat{m})\mid T=t]-\mu(t)$$

$$=\mathbb{E}_{P_{X}}\left[\frac{w_{\pi}(X,t)-w(X,t)}{w(X,t)}e(X,t)\right]$$

$$=\mathbb{E}_{P_{XT}}[(w_{\pi}-w)e\mid T=t].$$

The second equality takes the conditional expectation of $Y-\widehat{m}(X,T)$ given $(X,T)$, writes $\mu(t)=\int m(x,t)\,dP_{X}(x)$ by consistency and conditional exchangeability, and uses $dP_{X\mid T=t}=w(X,t)^{-1}dP_{X}$ for $P_{T}$-almost every $t$. The third applies the same change of measure in reverse. Pure IPW corresponds to $\widehat{m}\equiv 0$, in which case $e=m$. The bias $b_{\pi}$ concerns the population weights $w_{\pi}$ on a fixed partition.

###### Proposition 4 (Causal bias bounds from the squared-error residual).

Suppose $\chi^{2}(Q\mid\mid P_{XT})<\infty$ and $\mathbb{E}_{P_{XT}}[e^{2}]<\infty$. Then

$$\mathbb{E}_{P_{T}}[|b_{\pi}(T)|]\leq\sqrt{\Delta_{\pi}^{L^{2}}}\sqrt{\mathbb{E}_{P_{XT}}[e^{2}]}.$$

If additionally $|e|\leq M$ almost surely, then

$$\mathbb{E}_{P_{T}}[b_{\pi}(T)^{2}]\leq M^{2}\Delta_{\pi}^{L^{2}}.$$

###### Lemma 5 (Total variation and absolute weight error).

For probability measures $U,V$ with $V\ll U$, let $\mathrm{TV}(U,V):=\frac{1}{2}\int|1-dV/dU|\,dU$ denote the total variation distance. The expected absolute error of $w_{\pi}$ satisfies

$$\mathbb{E}_{P_{XT}}[|w_{\pi}-w|]=2\sum_{A\in\pi}q_{A}\mathrm{TV}(P_{A},Q_{A})\leq\sum_{A\in\pi}q_{A}\sqrt{2D_{\mathrm{KL}}(P_{A}\mid\mid Q_{A})}.$$

The next result connects causal bias to the residual mutual information. The proofs of this section are given in App. A.

###### Proposition 6 (Causal bias bounds from residual mutual information).

Suppose $I(X;T)<\infty$ and $|e|\leq M$ almost surely. Then

$$\mathbb{E}_{P_{T}}[|b_{\pi}(T)|]\leq M\sqrt{2\mathbb{E}_{P_{XT}}[w_{\pi}^{2}]\Delta_{\pi}^{\mathrm{MI}}}.$$

If additionally $0<w\leq W$ almost surely, then

$$\mathbb{E}_{P_{T}}[|b_{\pi}(T)|] \leq M\sqrt{2W\Delta_{\pi}^{\mathrm{MI}}},$$

$$\mathbb{E}_{P_{T}}[b_{\pi}(T)^{2}] \leq 2M^{2}W^{2}\Delta_{\pi}^{\mathrm{MI}}.$$

## 5 Experiments

### 5.1 Setup and estimators

We use a common experimental protocol across all weight estimators, holding the datasets, seeds, hyperparameter budget and causal-response estimators fixed. Therefore, comparisons within a causal-response estimator differ only in the estimated weights.

We evaluate seven synthetic data-generating processes: the Kang–Schafer design (Kang and Schafer, 2007) with binary treatment, a continuous-treatment version of it, a misspecified variant of each, a Beta-mixture design that we introduce, with binary and continuous treatment, and SyntheticVCNet (Nie et al., 2021). We use training sizes $N\in\{500,2{,}000\}$ and five seeds. For each seed, we draw an independent evaluation sample of $10{,}000$ observations from the same data-generating process used for training.

We also consider three semi-synthetic settings based on the covariates of three datasets: Digits ($1{,}797$ observations, 64 covariates), ACIC 2016 ($4{,}802$, 58) and California housing ($20{,}640$, 8). We generate a continuous treatment and an outcome using nonlinear random functions of the observed covariates. We use five outer folds, training on four folds and evaluating on the remaining fold. The seed determines both the simulated data-generating process and the held-out fold. Hyperparameter selection uses only the corresponding training sample. We give the complete data-generating processes in Sec. C.3 and the tuning protocol and search spaces in Sec. C.2. We consider the following weight estimators:

- Balancing Partition Tree and Balancing Partition Forest (BPT and BPF). BPT and BPF use the mutual-information gain in Equation 15, while BPT${}_{L^{2}}$ and BPF${}_{L^{2}}$ use the squared-error gain in Equation 11. All variants return the cell weight of Equation 2, and pairs outside the training support receive a weight of one. BPF and BPF${}_{L^{2}}$ combine 50 bootstrap trees. We tune the marginal and joint count floors.

- Permutation Weighting with Gradient Boosting (PW-GB) (Arbour et al., 2021). A histogram gradient-boosting classifier distinguishes observed pairs from pairs with permuted treatment; we average probabilities over 100 permutations to estimate the weight.

- Conditional probability model (Cond.). Histogram gradient boosting estimates treatment probabilities for binary treatment and a Gaussian conditional density for continuous treatment.

- CBPS (Imai and Ratkovic, 2014; Fong et al., 2018). We use the overidentified covariate-balancing propensity score estimator with multinomial-logit and Gaussian treatment models for categorical and continuous treatments, respectively.

We only fit estimators that support the treatment type of the dataset. Implementation details appear in Sec. C.1. The experimental workflow follows two steps:

1.  Weight estimation. We select each tunable estimator by three-fold cross-validation using the held-out permutation log loss of Arbour et al. (2021). All four partition variants use this same selection criterion, irrespective of their split objective. We use 25 trials per tunable model; Sec. C.2 gives the loss and search spaces.

2.  Causal-response estimation. We combine the weight and outcome models using three response estimators:

    - (a) A Marginal Structural Model (MSM) (Robins et al., 2000), which fits a treatment-only cubic-spline ridge regression using three-fold out-of-fold weights.

    - (b) A Generalized Propensity Score (GPS) estimator (Hirano and Imbens, 2004), which regresses $Y$ on $(T,\widehat{w}(X,T))$ with an untuned histogram gradient-boosting model using three-fold out-of-fold scores. We average predictions over at most 500 covariate samples.

    - (c) Pseudo-outcome doubly robust estimation (Kennedy et al., 2017), as in Equation 19, using three outer folds. Within each fold, we fit the weight and outcome models on disjoint halves of the training sample and smooth the resulting pseudo-outcome over treatment. The outcome model $\widehat{m}(x,t)$ is a histogram gradient-boosting regressor whose configuration is selected by cross-validated $R^{2}$.

We evaluate response RMSE at both treatment levels for binary treatment and on a 100-point grid for continuous treatment; App. C specifies the grid and reference curve. The detailed response tables show the mean and sample standard deviation over five seeds or folds. Ranks use the unrounded means. Overall mean ranks in the response tables weight each dataset–sample-size combination equally.

### 5.2 Results

Dataset BPT BPF BPT${}_{L^{2}}$ BPF${}_{L^{2}}$ PW-GB CBPS Cond. Synthetic, $N=500$ KS binary ${2.803}$ $\pm 0.907$ ${\mathbf{1.809}}$ $\pm 0.947$ ${3.186}$ $\pm 0.953$ ${2.190}$ $\pm 1.256$ ${3.296}$ $\pm 1.895$ ${2.357}$ $\pm 1.176$ ${17.112}$ $\pm 6.014$ KS binary, misspec. ${2.646}$ $\pm 0.929$ ${\mathbf{2.235}}$ $\pm 1.683$ ${2.269}$ $\pm 1.786$ ${2.632}$ $\pm 1.551$ ${4.205}$ $\pm 1.546$ ${7.513}$ $\pm 6.094$ ${25.864}$ $\pm 12.536$ Beta-mixture binary ${0.220}$ $\pm 0.083$ ${0.140}$ $\pm 0.060$ ${0.230}$ $\pm 0.061$ ${0.162}$ $\pm 0.067$ ${0.225}$ $\pm 0.065$ ${\mathbf{0.076}}$ $\pm 0.033$ ${0.729}$ $\pm 0.436$ KS continuous ${12.871}$ $\pm 2.089$ ${12.180}$ $\pm 1.013$ ${12.579}$ $\pm 1.765$ ${10.873}$ $\pm 1.589$ ${12.113}$ $\pm 1.866$ ${\mathbf{10.064}}$ $\pm 4.002$ ${13.614}$ $\pm 1.840$ KS continuous, misspec. ${13.928}$ $\pm 1.901$ ${12.015}$ $\pm 0.896$ ${12.072}$ $\pm 2.722$ ${\mathbf{10.716}}$ $\pm 1.110$ ${14.397}$ $\pm 1.175$ ${30.229}$ $\pm 16.424$ ${17.468}$ $\pm 4.950$ Beta-mixture continuous ${0.492}$ $\pm 0.215$ ${0.322}$ $\pm 0.166$ ${0.474}$ $\pm 0.219$ ${0.371}$ $\pm 0.177$ ${0.389}$ $\pm 0.131$ ${0.378}$ $\pm 0.086$ ${\mathbf{0.272}}$ $\pm 0.051$ SyntheticVCNet ${0.136}$ $\pm 0.042$ ${\mathbf{0.113}}$ $\pm 0.029$ ${0.126}$ $\pm 0.012$ ${0.121}$ $\pm 0.029$ ${0.118}$ $\pm 0.029$ ${0.144}$ $\pm 0.059$ ${0.179}$ $\pm 0.078$ Mean rank 4.86 1.86 4.43 2.43 4.43 4.00 6.00 Synthetic, $N=2{,}000$ KS binary ${1.897}$ $\pm 0.855$ ${1.441}$ $\pm 0.481$ ${1.785}$ $\pm 0.557$ ${1.456}$ $\pm 0.468$ ${2.077}$ $\pm 0.449$ ${\mathbf{1.061}}$ $\pm 0.662$ ${30.319}$ $\pm 18.128$ KS binary, misspec. ${2.287}$ $\pm 0.911$ ${2.090}$ $\pm 0.685$ ${\mathbf{1.723}}$ $\pm 0.758$ ${2.095}$ $\pm 0.545$ ${3.497}$ $\pm 0.566$ ${3.997}$ $\pm 0.707$ ${26.521}$ $\pm 14.857$ Beta-mixture binary ${0.106}$ $\pm 0.069$ ${0.081}$ $\pm 0.032$ ${0.134}$ $\pm 0.074$ ${0.093}$ $\pm 0.048$ ${0.141}$ $\pm 0.065$ ${\mathbf{0.052}}$ $\pm 0.028$ ${1.043}$ $\pm 0.942$ KS continuous ${10.884}$ $\pm 3.300$ ${9.665}$ $\pm 0.834$ ${7.186}$ $\pm 1.796$ ${\mathbf{6.465}}$ $\pm 1.020$ ${8.291}$ $\pm 1.727$ ${8.511}$ $\pm 5.715$ ${13.376}$ $\pm 11.102$ KS continuous, misspec. ${10.955}$ $\pm 3.256$ ${8.989}$ $\pm 0.649$ ${8.730}$ $\pm 2.504$ ${\mathbf{6.050}}$ $\pm 1.229$ ${10.252}$ $\pm 0.733$ ${22.977}$ $\pm 7.362$ ${9.274}$ $\pm 1.882$ Beta-mixture continuous ${0.283}$ $\pm 0.139$ ${\mathbf{0.181}}$ $\pm 0.108$ ${0.297}$ $\pm 0.159$ ${0.201}$ $\pm 0.117$ ${0.235}$ $\pm 0.064$ ${0.470}$ $\pm 0.238$ ${0.382}$ $\pm 0.211$ SyntheticVCNet ${\mathbf{0.073}}$ $\pm 0.037$ ${0.083}$ $\pm 0.016$ ${0.075}$ $\pm 0.012$ ${0.075}$ $\pm 0.021$ ${0.098}$ $\pm 0.021$ ${0.161}$ $\pm 0.041$ ${0.189}$ $\pm 0.073$ Mean rank 4.29 2.71 3.14 2.14 4.71 4.57 6.43 Semi-synthetic Digits ${0.778}$ $\pm 0.306$ ${\mathbf{0.672}}$ $\pm 0.246$ ${0.781}$ $\pm 0.312$ ${0.690}$ $\pm 0.262$ ${0.739}$ $\pm 0.291$ ${1.167}$ $\pm 0.671$ ${0.676}$ $\pm 0.242$ ACIC ${0.782}$ $\pm 0.125$ ${0.527}$ $\pm 0.162$ ${0.796}$ $\pm 0.112$ ${0.523}$ $\pm 0.160$ ${0.502}$ $\pm 0.142$ ${\mathbf{0.458}}$ $\pm 0.367$ ${4.685}$ $\pm 6.110$ California ${0.501}$ $\pm 0.234$ ${0.410}$ $\pm 0.168$ ${0.553}$ $\pm 0.182$ ${0.447}$ $\pm 0.161$ ${0.420}$ $\pm 0.186$ ${6.785}$ $\pm 11.895$ ${\mathbf{0.319}}$ $\pm 0.166$ Mean rank 5.00 2.33 6.00 3.33 3.00 5.00 3.33 Overall mean rank 4.65 2.29 4.18 2.47 4.29 4.41 5.71

Table 1: MSM response RMSE (mean $\pm$ sample SD, five seeds/folds). Bold marks the smallest mean. Mean ranks use unrounded means, midranks for ties, and equal weights for settings.

Response estimator BPT BPF BPT${}_{L^{2}}$ BPF${}_{L^{2}}$ PW-GB CBPS Cond. MSM 4.65 2.29 4.18 2.47 4.29 4.41 5.71 GPS 5.65 2.12 5.71 2.47 2.59 4.06 5.41 DR 3.29 2.24 3.94 2.71 3.47 5.65 6.71

Table 2: Overall mean response-RMSE ranks across 17 equally weighted settings; lower is better.

#### Causal-response accuracy.

BPF achieves the lowest overall mean MSM RMSE rank across the 17 dataset–sample-size settings: 2.29, compared with 4.29 for PW-GB. Table 1 reports MSM RMSE means and standard deviations for all 17 settings.

BPF has lower mean MSM RMSE than PW-GB in 14 of 17 settings. For example, on misspecified binary Kang–Schafer at $N=500$, BPF obtains $2.235\pm 1.683$, compared with $4.205\pm 1.546$ for PW-GB. Many pairwise differences are within one standard deviation across the five seeds. CBPS remains competitive in several binary settings, achieving the lowest MSM error on Beta-mixture binary at both sample sizes.

BPF also achieves the lowest overall mean RMSE rank under GPS and DR, although the ordering varies by dataset and response estimator. Section E.1 reports the full GPS and DR results and analyzes their accuracy, forest gains and weight-related instability.

#### Forests and split objectives.

Forest aggregation generally improves MSM response accuracy over individual partition trees: BPF improves on BPT in 16 of 17 settings, and BPF${}_{L^{2}}$ improves on BPT${}_{L^{2}}$ in 15 of 17. Although BPF has a better overall mean MSM rank than BPF${}_{L^{2}}$, the squared-error objective offers substantial gains in some settings. On continuous Kang–Schafer at $N=2{,}000$, BPF${}_{L^{2}}$ reduces mean MSM RMSE from 9.665 to 6.465; on its misspecified counterpart, it reduces RMSE from 8.989 to 6.050.

#### Forest aggregation.

We compare harmonic, geometric and arithmetic means of the tree weights, independently retuning each variant. Harmonic averaging has the lowest mean rank for MSM response RMSE under both split objectives (Tab. 3). Appendix D gives the protocol and results.

#### Computational cost.

We time fits on nested California subsamples ($d=8$) of 500 to 16,512 rows, fixing each method’s selected configuration from the first training fold. At $N=16{,}512$, single-thread median fit times are 0.142 seconds for BPT, 13.004 for BPF, 0.136 for CBPS and 107.478 for PW-GB. With four threads, they are 0.091, 3.259, 0.137 and 85.293 seconds. PW-GB fits one classifier per permutation, and its time covers the 100 permutations of the selected configuration. The timing protocol, scaling curves (Fig. 2) and aggregate refit timings (Tab. 7) appear in Sec. E.3.

## 6 Conclusion

Estimating balancing weights requires capturing treatment–covariate dependence while keeping estimation computationally practical. We introduced Balancing Partition Tree and Balancing Partition Forest, which estimate the balancing weight $d(P_{X}\otimes P_{T})/dP_{XT}$ on learned rectangular partitions. Each split maximizes a Bregman divergence gain computed from joint and marginal counts. The population residuals bound the absolute and squared bias of inverse-probability-weighted and doubly robust estimators that use the population partition weights. In the experiments, BPF obtained the lowest mean RMSE rank under all three response estimators. These findings support adaptive partition forests as a practical approach to balancing-weight estimation for binary and continuous treatments. Future work includes statistical guarantees for learned partitions and forest aggregation, and applications of BPT to interpretable balancing-weight estimation in real-world settings.

## Appendix A Proofs

See 1

###### Proof.

Expand the Bregman divergence and use $\mathbb{E}_{P}[f(w)]=D_{f}(Q\mid\mid P)$:

$$\mathbb{E}_{P}[B_{f}(w,g_{\pi})] =\mathbb{E}_{P}[f(w)]-\mathbb{E}_{P}[f(g_{\pi})]-\mathbb{E}_{P}[f^{\prime}(g_{\pi})(w-g_{\pi})]$$

$$=D_{f}(Q\mid\mid P)-(\mathbb{E}_{P}[f(g_{\pi})-f^{\prime}(g_{\pi})(g_{\pi}-w)])$$

$$=D_{f}(Q\mid\mid P)-(\mathbb{E}_{P}[f(g_{\pi})-f^{\prime}(g_{\pi})g_{\pi}]+\mathbb{E}_{Q}[f^{\prime}(g_{\pi})])$$

$$=D_{f}(Q\mid\mid P)-\sum_{A\in\pi}\Big(p_{A}\left(f(g_{A})-f^{\prime}(g_{A})g_{A}\right)+q_{A}f^{\prime}(g_{A})\Big)$$

$$=D_{f}(Q\mid\mid P)-\sum_{A\in\pi}\Big(p_{A}\left(f(g_{A})-f^{\prime}(g_{A})g_{A}\right)+p_{A}w_{A}f^{\prime}(g_{A})\Big)$$

$$=D_{f}(Q\mid\mid P)-\sum_{A\in\pi}\Big(p_{A}\left(f(g_{A})-f^{\prime}(g_{A})g_{A}\right)+p_{A}w_{A}f^{\prime}(g_{A})$$

$$\qquad+p_{A}f(w_{A})-p_{A}f(w_{A})\Big)$$

$$=D_{f}(Q\mid\mid P)-D_{f}(Q_{\pi}\mid\mid P_{\pi})+\sum_{A\in\pi}p_{A}B_{f}(w_{A},g_{A})$$

The last equality follows from the definitions of the $f$-divergence and the Bregman divergence. Since $B_{f}(w_{A},w_{A})=0$, the last term vanishes when $g_{A}=w_{A}$ for all $A\in\pi$.

∎

See 4

###### Proof.

Conditional Jensen’s inequality followed by the Cauchy–Schwarz inequality gives

$$\mathbb{E}_{P_{T}}[|b_{\pi}(T)|] \leq\mathbb{E}_{P_{XT}}[|w_{\pi}-w|\,|e|]$$

$$\leq\sqrt{\mathbb{E}_{P_{XT}}[(w_{\pi}-w)^{2}]}\sqrt{\mathbb{E}_{P_{XT}}[e^{2}]}=\sqrt{\Delta_{\pi}^{L^{2}}}\sqrt{\mathbb{E}_{P_{XT}}[e^{2}]}.$$

For squared bias, apply conditional Jensen’s inequality before integrating:

$$b_{\pi}(t)^{2}\leq\mathbb{E}_{P_{XT}}[(w_{\pi}-w)^{2}e^{2}\mid T=t]\leq M^{2}\mathbb{E}_{P_{XT}}[(w_{\pi}-w)^{2}\mid T=t].$$

Integration over $P_{T}$ and Equation 12 give the second bound. ∎

###### Proof.

(of Lem. 5) For each cell $A\in\pi$,

$$\int_{A}|w_{\pi}-w|\,d{P_{XT}} =p_{A}\int|w_{A}-w|\,dP_{A}=p_{A}w_{A}\int\Bigl|1-\frac{w}{w_{A}}\Bigr|\,dP_{A}$$

$$=q_{A}\int\Bigl|1-\frac{dQ_{A}}{dP_{A}}\Bigr|\,dP_{A}=2q_{A}\mathrm{TV}(P_{A},Q_{A})\leq q_{A}\sqrt{2D_{\mathrm{KL}}(P_{A}\mid\mid Q_{A})},$$

where the inequality is Pinsker’s inequality. Summing over $A\in\pi$ gives the result. ∎

See 6

###### Proof.

The KL chain rule on the partition gives

$$\sum_{A\in\pi}p_{A}D_{\mathrm{KL}}(P_{A}\mid\mid Q_{A}) =\sum_{A\in\pi}\int_{A}\left[\log\frac{dP_{XT}}{dQ}-\log\frac{p_{A}}{q_{A}}\right]dP_{XT}$$

$$=I(X;T)-I_{\pi}=\Delta_{\pi}^{\mathrm{MI}}.$$

By Equation 23 and the Cauchy–Schwarz inequality,

$$\mathbb{E}_{P_{XT}}[|w_{\pi}-w|] \leq\sqrt{2}\sum_{A\in\pi}\frac{q_{A}}{\sqrt{p_{A}}}\sqrt{p_{A}D_{\mathrm{KL}}(P_{A}\mid\mid Q_{A})}$$

$$\leq\sqrt{2\left(\sum_{A\in\pi}\frac{q_{A}^{2}}{p_{A}}\right)\Delta_{\pi}^{\mathrm{MI}}}=\sqrt{2\mathbb{E}_{P_{XT}}[w_{\pi}^{2}]\Delta_{\pi}^{\mathrm{MI}}}.$$

Since $\mathbb{E}_{P_{T}}[|b_{\pi}(T)|]\leq M\mathbb{E}_{P_{XT}}[|w_{\pi}-w|]$, this proves Equation 24. If $w\leq W$, then $w_{\pi}=\mathbb{E}_{P_{XT}}[w\mid\sigma(\pi)]\leq W$ and $\mathbb{E}_{P_{XT}}[w_{\pi}^{2}]\leq W\mathbb{E}_{P_{XT}}[w_{\pi}]=W$, since $\mathbb{E}_{P_{XT}}[w_{\pi}]=1$, giving Equation 25.

For squared bias, $f(u)=-\log u$ satisfies $f^{\prime\prime}(u)=u^{-2}\geq W^{-2}$ on $(0,W]$. For $a,b\in(0,W]$, Taylor’s formula gives

$$f(a)=f(b)+f^{\prime}(b)(a-b)+\frac{1}{2}f^{\prime\prime}(\eta)(a-b)^{2}$$

for some $\eta$ between $a$ and $b$, so that

$$B_{f}(a,b)=f(a)-f(b)-f^{\prime}(b)(a-b)\geq\frac{1}{2W^{2}}(a-b)^{2}.$$

Setting $a=w$ and $b=w_{\pi}$, taking expectations and using Equations 12 and 16 gives

$$\Delta_{\pi}^{L^{2}}\leq 2W^{2}\Delta_{\pi}^{\mathrm{MI}}.$$

The squared-error residual is finite because $w\leq W$. Applying Equation 22 proves Equation 26. ∎

## Appendix B Implementation of the split search

BPT and each member of BPF use the same binary partition builder. This section describes how it constructs and evaluates candidates for ordered and categorical coordinates. The two gain objectives use the same candidate sets and child statistics.

### B.1 Joint and marginal statistics

For a cell $A=A_{X}\times A_{T}$, the builder maintains three collections of training-row indices:

$$\mathcal{I}_{XT}(A)=\{i:(X_{i},T_{i})\in A\},\qquad\mathcal{I}_{X}(A)=\{i:X_{i}\in A_{X}\},\qquad\mathcal{I}_{T}(A)=\{i:T_{i}\in A_{T}\}.$$

The marginal collections are not restricted to the joint collection. For example, $\mathcal{I}_{X}(A)$ includes rows whose treatments lie outside $A_{T}$. During forest growth, these collections retain bootstrap multiplicities. Write $n_{XT}(B)$, $n_{X}(B)$ and $n_{T}(B)$ for their counts in a cell $B$, and $N_{0}$ for the number of row occurrences at the root of the growing tree, so that $N_{0}=N$ for a single tree. Candidate scores use

$$\widehat{p}_{B}=\frac{n_{XT}(B)}{N_{0}},\qquad\widehat{q}_{B}=\frac{n_{X}(B)n_{T}(B)}{N_{0}^{2}}.$$

An $X$-split divides the joint and $X$ collections, while both children inherit the parent’s $T$ collection. A $T$-split divides the joint and $T$ collections and preserves the $X$ collection. Thus, reference masses are computed from two marginal counts without constructing the Cartesian product of the samples. These statistics choose the partition. The fitted cell weights use the counts of the full training sample, as in Equation 2.

The score of a candidate $A\to\{A_{\ell},A_{r}\}$ is

$$\widehat{G}_{\mathrm{MI}} =\sum_{B\in\{A_{\ell},A_{r}\}}\widehat{p}_{B}\log\frac{\widehat{p}_{B}}{\widehat{q}_{B}}-\widehat{p}_{A}\log\frac{\widehat{p}_{A}}{\widehat{q}_{A}},$$

$$\widehat{G}_{L^{2}} =\sum_{B\in\{A_{\ell},A_{r}\}}\frac{\widehat{q}_{B}^{2}}{\widehat{p}_{B}}-\frac{\widehat{q}_{A}^{2}}{\widehat{p}_{A}}.$$

The second expression equals the empirical gain in Equation 11: expanding $p(w-1)^{2}$ with $w=q/p$ leaves $q^{2}/p$, since the terms linear in $p$ and $q$ cancel between parent and children. Both children must contain joint observations and satisfy the joint and marginal count floors. Candidates with non-finite gain are discarded.

### B.2 Histogram boundaries for ordered coordinates

A bin limit $H$ controls the resolution of each ordered coordinate. Each ordered coordinate is sorted once on the training data, and consecutive equal values are grouped into indivisible runs. If there are at most $H$ distinct values, each run receives its own bin. Otherwise, bins combine consecutive runs using approximately equal-frequency boundaries: for bin $b=1,\ldots,H$, the desired cumulative row count is $\lceil bN/H\rceil$. Starting from the next unassigned run, the bin extends through the first run that reaches this rank. If the number of remaining runs is at most the number of remaining bins, each remaining run receives its own bin. Ties therefore stay together, and the resulting bins need not have equal sizes or widths.

Each row stores a bin identifier, and each bin stores its smallest and largest observed values. The bins are fitted on the training sample supplied to a fit, before bootstrap sampling, and remain fixed throughout growth. BPF shares these bin assignments across its members.

At a node, an $X$ coordinate uses the bins occupied by $\mathcal{I}_{X}(A)$, and a $T$ coordinate uses those occupied by $\mathcal{I}_{T}(A)$. For each pair of consecutive occupied bins, the search proposes one cut separating the lower bins from the upper bins. Empty bins between them are skipped. For continuous values, the threshold is the midpoint between the upper endpoint of the lower bin and the lower endpoint of the upper bin. Integer coordinates use the lower endpoint of the upper bin with a strict less-than comparison. Thus a coordinate with $K$ occupied bins supplies at most $K-1\leq H-1$ cuts.

The experiments use $H=1{,}024$ for every ordered coordinate and no additional cap on the number of candidate cuts. When every distinct training value receives its own bin, histogram search retains the exact candidate boundaries between consecutive distinct observed values. In particular, the limit does not coarsen a training sample of 500 observations. At $N=2{,}000$ and on the semi-synthetic tables, coordinates with more than $1{,}024$ distinct values are binned. Binning restricts the available thresholds, while the counts at each retained threshold are still computed from the actual observations.

### B.3 Evaluating numeric candidates efficiently

When every coordinate is numeric and binned, a leaf stores histograms for the joint, $X$-marginal and $T$-marginal collections. For an $X$-split, a cumulative scan of the joint and $X$-marginal histograms gives $n_{XT}(A_{\ell})$ and $n_{X}(A_{\ell})$ at each cut; right-child counts follow by subtraction, and $n_{T}(A_{\ell})=n_{T}(A_{r})=n_{T}(A)$. The roles reverse for a $T$-split. Once the histograms are available, scanning a coordinate takes $O(H)$ operations.

After selecting a split, the builder partitions the row collections that the split refines. For each such collection, it constructs the histogram of the child with fewer row occurrences and obtains the other by subtracting from the parent histogram when that histogram is retained. The unaffected marginal collection and its histograms are shared by the two children. Histograms can be released to bound memory use and rebuilt from row indices when needed.

If any coordinate is categorical or has no bin limit, the builder instead retains sorted row-index lists for the three collections. Numeric candidates still use the histogram boundaries when a bin limit is set. Prefix sums and a forward-moving cursor through the sorted joint rows evaluate these candidates in a single pass. Including candidate generation, the work is linear in the relevant row-list lengths, the number of bins when binning is enabled, and the number of candidate cuts. Children inherit the sorted order, so re-sorting by coordinate value is unnecessary.

### B.4 Categorical coordinates and treatment classes

Categorical covariates and treatment classes use subset-membership splits. For an $X$ coordinate $j$, let $\mathcal{C}_{A}$ contain the categories present in $\mathcal{I}_{X}(A)$. For each $c\in\mathcal{C}_{A}$, compute

$$a_{c}=\sum_{i\in\mathcal{I}_{XT}(A)}\mathbf{1}\{X_{ij}=c\},\qquad b_{c}=\sum_{i\in\mathcal{I}_{X}(A)}\mathbf{1}\{X_{ij}=c\},\qquad s_{c}=\frac{a_{c}}{b_{c}}.$$

For a treatment coordinate, replace $\mathcal{I}_{X}(A)$ by $\mathcal{I}_{T}(A)$ and $X_{ij}$ by the treatment coordinate. Since $\widehat{p}_{A_{j,c}}/\widehat{q}_{A_{j,c}}=N_{0}s_{c}/n_{T}(A)$ for $A_{j,c}=A\cap\{X_{j}=c\}$, ordering by $s_{c}$ is equivalent to ordering by the local joint-to-product-marginal ratio.

For gain-based search, sort the $C=|\mathcal{C}_{A}|$ categories in increasing order of $s_{c}$, breaking score ties by their first occurrence in the full training data. The category order is recomputed at each node; first-occurrence indices are cached and shared across forest members. For the ordered levels $(c_{1},\ldots,c_{C})$, the candidate left subsets are

$$\{c_{1}\},\ \{c_{1},c_{2}\},\ \ldots,\ \{c_{1},\ldots,c_{C-1}\}.$$

The complement goes right. The same ordering is used for both gain objectives. A binary treatment supplies one nontrivial class separation; a coordinate with $C$ active categories supplies $C-1$ subsets before validity checks. The numeric bin limits do not merge categories.

The implementation aggregates category masses to determine the ordering, then explicitly routes the joint and relevant marginal row collections for each candidate subset. Consequently, its candidate evaluation can require $O(Cm)$ work for $m$ relevant row occurrences, in addition to $O(C\log C)$ category sorting.

### B.5 Selection and exploration

The builder selects the largest positive gain among the eligible coordinates and leaves. Ties are resolved deterministically using node creation order, coordinate order and a canonical ordering of the child row-index collections. Gains within a floating-point tolerance of zero are treated as zero. A split whose positive gain is below the minimum gain consumes one unit of the exploration budget $k_{e}$. If no positive-gain candidate exists, the builder visits pending leaves in creation order and seeks a balanced admissible split, minimizing the difference in the children’s joint row counts. Coordinates are visited cyclically in an interleaved $X,T$ order, and after a split the children’s search starts on the opposite side. Categorical exploration orders levels by first occurrence instead of their ratio scores. Each such exploration split also consumes one budget unit. Thus exploration can expose interactions after a zero-gain root split, while positive-gain splits take priority whenever available. Growth stops at the leaf limit or when no permitted split remains under the count, gain and exploration constraints.

## Appendix C Experimental setup

#### Response evaluation.

We approximate the population response by averaging the known structural outcome function over the evaluation covariates. For synthetic datasets, this uses the independent evaluation sample of 10,000 observations; for semi-synthetic datasets, it uses the held-out fold. Continuous-treatment grids contain 100 equally spaced points: between the empirical 1st and 99th treatment percentiles of the evaluation sample for Kang–Schafer, between the 2.5th and 97.5th percentiles of the full generated sample for semi-synthetic datasets, and over $[0,1]$, including both endpoints, for Beta-mixture and SyntheticVCNet. RMSE weights all grid points equally.

### C.1 Weight estimators

- Permutation Weighting with Gradient Boosting (PW-GB) (Arbour et al., 2021). We fit a histogram gradient-boosting classifier to distinguish the observed pairs $(X,T)$ from pairs obtained by permuting $T$. The classifier receives the original variables and the covariate–treatment interactions. We average the class probabilities over 100 permutations before computing the observed-to-permuted odds, whose reciprocal is $\widehat{w}$.

- Conditional probability model (Cond.). We model $P(T\mid X)$ with histogram gradient boosting, the same learner as PW-GB. For binary treatment, a boosted classifier returns $P(T\mid X)$ directly. For continuous treatment, we fit a Gaussian conditional density with skpro (Gressmann et al., 2018): one boosted regressor predicts the conditional mean, and the variance is a single constant, the mean of the squared residuals computed out of fold by three-fold cross-fitting. We estimate $P(T)$ by integrating the conditional model over the empirical covariate distribution.

- CBPS (Imai and Ratkovic, 2014; Fong et al., 2018). For categorical treatment, we fit a multinomial-logit propensity model by two-step GMM, combining likelihood-score moments with inverse-probability-weighted covariate-balance moments. For continuous treatment, we use a Gaussian treatment model and analogous GMM conditions that drive the weighted covariance between treatment and each covariate to zero. Both estimators use the overidentified specification and return the stabilized ratio $p(t\mid x)/p(t)$, whose reciprocal is $\widehat{w}$. For continuous treatment, the fit falls back to the exactly identified specification, which keeps only the balance conditions, when the GMM weighting matrix is not positive definite. Our implementation follows the routines in the R CBPS package (Fong et al., 2019).

### C.2 Hyperparameter selection

For a validation fold $\mathcal{I}_{k}$ of size $n_{k}$ and a derangement $\sigma$ of its indices, define the permutation log loss as

$$\widehat{L}_{k}(\widehat{w})=\frac{1}{2n_{k}}\sum_{i\in\mathcal{I}_{k}}\Bigl[\log\bigl(1+\widehat{w}(X_{i},T_{i})\bigr)+\log\bigl(1+\widehat{w}(X_{i},T_{\sigma(i)})^{-1}\bigr)\Bigr].$$

This is the logistic loss of a classifier that separates observed pairs from pairs with permuted treatment using the score $\log\widehat{w}$. We draw the permutation once per fold and use it for every candidate. All four partition estimators are selected by this common criterion, irrespective of the objective used to grow their trees.

We optimize every tunable weight estimator and the outcome model using 25 Optuna (Akiba et al., 2019) trials with three-fold cross-validation and a fixed search seed. CBPS has no tuning parameters. Weight estimators minimize the permutation log loss of Equation 33, averaged over the three validation folds. BPT and BPF grow trees using the mutual-information objective, whereas BPT${}_{L^{2}}$ and BPF${}_{L^{2}}$ use the squared-error objective. All four variants are selected using Equation 33.

For the partition estimators, we sample the marginal floor factor $\kappa$ and the joint count floor independently on log scales, with $\kappa\in[0.25,20]$ and the joint floor in $[1,50]$. Each child must keep at least $\kappa\sqrt{N}$ observations in each of its two marginal projections and at least the joint floor in the cell. We fix the exploration budget to $k_{e}=2$, the maximum number of leaves to 10,000, the minimum gain to $10^{-6}$ and the bin limit to $H=1{,}024$. Each forest combines 50 trees, each grown on a bootstrap resample of the training sample with every coordinate eligible at every node.

For PW-GB, we sample the number of boosting iterations log-uniformly from 100 to 1,000, the maximum depth from $\{2,4,6,8\}$ and the learning rate log-uniformly from $[0.01,0.3]$. Each candidate is evaluated using one permutation; the selected model is refitted on 100 permutations, and the resulting class probabilities are averaged before forming the density ratio.

Both conditional models share the boosting search space of PW-GB: we sample the number of boosting iterations log-uniformly from 100 to 1,000, the maximum depth from $\{2,4,6,8\}$ and the learning rate log-uniformly from $[0.01,0.3]$. The continuous model applies the sampled configuration to its mean regressor. Both conditional models approximate the marginal treatment density using at most 1,000 empirical covariate observations.

The outcome model is a histogram gradient-boosting regressor selected by mean cross-validated $R^{2}$. We sample its learning rate log-uniformly from $[0.01,0.3]$, maximum number of leaves log-uniformly from $[7,127]$, minimum leaf size log-uniformly from $[5,100]$ and $L^{2}$ penalty log-uniformly from $[10^{-8},10]$.

### C.3 Data-generating processes

We describe the data-generating processes used in the experiments. Throughout, $\operatorname{expit}(u)=(1+\exp(-u))^{-1}$, and random draws are mutually independent unless stated otherwise.

#### Kang–Schafer (Kang and Schafer, 2007).

Let $X=(X_{1},\ldots,X_{4})$, with $X_{j}\stackrel{{\scriptstyle\mathrm{iid}}}{{\sim}}\mathcal{N}(0,1)$, and define

$$\eta(X) =X_{1}-0.5X_{2}+0.25X_{3}+0.1X_{4},$$

$$\beta(X) =210+27.4X_{1}+13.7X_{2}+13.7X_{3}+13.7X_{4}.$$

For binary treatment, we draw

$$T\mid X\sim\operatorname{Bernoulli}\!\left(\operatorname{expit}(\eta(X))\right),\qquad Y=\beta(X)+T+\varepsilon_{Y},\qquad\varepsilon_{Y}\sim\mathcal{N}(0,1).$$

For continuous treatment, we extend the original design and instead use

$$T=\eta(X)+\varepsilon_{T},\qquad Y=\beta(X)+\operatorname{expit}(T)+\varepsilon_{Y},\qquad\varepsilon_{T},\varepsilon_{Y}\sim\mathcal{N}(0,1).$$

The correctly specified variants expose $X$. The misspecified variants expose only the nonlinear transformations

$$Z_{1} =\exp(X_{1}/2), Z_{2} =\frac{X_{2}}{1+\exp(X_{1})}+10,$$

$$Z_{3} =\left(\frac{X_{1}X_{3}}{25}+0.6\right)^{3}, Z_{4} =(X_{2}+X_{4}+20)^{2},$$

while treatment and outcome generation continue to depend on the latent $X$.

#### Beta-mixture.

We designed this process to pair a treatment whose conditional distribution is a non-Gaussian Beta mixture with a nonlinear response curve. We draw $X\sim\mathcal{N}(0,I_{6})$ and, once per seed, a projection $v\sim\mathcal{N}(0,I_{6})$. Let

$$s(X)=\operatorname{expit}\!\left(\frac{X^{\top}v}{\sqrt{6}}\right),\qquad\widetilde{s}(X)=\min\!\left\{1-10^{-6},\max\{10^{-6},s(X)\}\right\}.$$

The continuous-treatment design draws $\zeta\sim\operatorname{Bernoulli}(1/2)$ and

$$T_{1}\mid X \sim\operatorname{Beta}\!\left(\widetilde{s}(X),1-\widetilde{s}(X)\right),$$

$$T_{2}\mid X \sim\operatorname{Beta}\!\left(99\widetilde{s}(X),100-99\widetilde{s}(X)\right),\qquad T=\zeta T_{1}+(1-\zeta)T_{2}.$$

The binary design uses $T\mid X\sim\operatorname{Bernoulli}(\widetilde{s}(X))$. In both cases, the response surface and observed outcome are

$$m(X,T)=-5s(X)+5(T-0.2)^{2}-T^{3},\qquad Y=m(X,T)+\varepsilon_{Y},\qquad\varepsilon_{Y}\sim\mathcal{N}(0,0.5).$$

#### SyntheticVCNet (Nie et al., 2021).

We draw $X_{j}\stackrel{{\scriptstyle\mathrm{iid}}}{{\sim}}\operatorname{Unif}(0,1)$ for $j=1,\ldots,6$. Define

$$h(X)={} \frac{10\sin(\max\{X_{1},X_{2},X_{3}\})+\max\{X_{3},X_{4},X_{5}\}^{3}}{1+(X_{1}+X_{5})^{2}}$$

$$+\sin(0.5X_{3})\left\{1+\exp(X_{4}-0.5X_{3})\right\}+X_{3}^{2}+2\sin(X_{4})+2X_{5}-6.5.$$

Treatment and outcome are generated as

$$T =\operatorname{expit}\!\left(h(X)+\varepsilon_{T}\right), \varepsilon_{T} \sim\mathcal{N}(0,0.25),$$

$$m(X,T) =\cos\!\left(2\pi(T-0.5)\right)\left\{T^{2}+\frac{4\max\{X_{1},X_{6}\}^{3}}{1+2X_{3}^{2}}\sin(X_{4})\right\},$$

$$Y =m(X,T)+\varepsilon_{Y}, \varepsilon_{Y} \sim\mathcal{N}(0,0.25).$$

#### Semi-synthetic datasets.

The Digits (Alpaydin and Kaynak, 1998), ACIC 2016 (Dorie et al., 2019; Niswander et al., 1972) and California housing (Pace and Barry, 1997) settings share the same mechanism and differ only in their empirical covariate distribution. Inspired by ACIC 2016 (Dorie et al., 2019), we define the following semi-synthetic data-generating process. Let $X_{1},\ldots,X_{N}$ denote the column-standardized covariates from one of these tables. For each varying column $j$, we transform its average rank $R_{ij}$ to a normal score,

$$Z_{ij}=\frac{\Phi^{-1}\!\left((R_{ij}-1/2)/N\right)}{s_{j}},$$

where $s_{j}$ is the empirical standard deviation of the numerator. We then select $|\mathcal{S}|=\min\{8,\lfloor p_{v}/2\rfloor\}$ columns, where $p_{v}$ is the number of varying columns. For every selected column, we sample a coefficient $a_{j}\sim\mathcal{N}(0,1)$ and choose a transform $\phi_{j}(Z_{j})$ uniformly from

$$Z_{j},\qquad Z_{j}^{2},\qquad\mathbf{1}\{Z_{j}>\widehat{F}_{j}^{-1}(U_{j})\},\qquad U_{j}\sim\operatorname{Unif}(0.2,0.8),$$

where $\widehat{F}_{j}^{-1}$ is the empirical quantile function. We also draw $\lfloor|\mathcal{S}|/2\rfloor$ pairwise products between selected columns. Hence the unstandardized assignment function has the form

$$\widetilde{\psi}(Z)=\sum_{j\in\mathcal{S}}a_{j}\phi_{j}(Z_{j})+\sum_{\ell=1}^{\lfloor|\mathcal{S}|/2\rfloor}d_{\ell}Z_{j_{\ell}}Z_{k_{\ell}},\qquad d_{\ell}\sim\mathcal{N}(0,1),$$

and we set $\psi(Z)=(\widetilde{\psi}(Z)-\overline{\psi})/s_{\psi}$, where $\overline{\psi}$ and $s_{\psi}$ are its empirical mean and standard deviation over the table. Treatment is generated by

$$T=\psi(Z)+1.5\varepsilon_{T},\qquad\varepsilon_{T}\sim\mathcal{N}(0,1).$$

To generate the treatment effect, let $\mathbf{B}(T)\in\mathbb{R}^{K}$ be a cubic B-spline basis with six knots fitted over the observed treatment range, and draw $\theta\sim\mathcal{N}(0,I_{K}/K)$. We center $\mathbf{B}(t)^{\top}\theta$ over the observed treatments and scale it to unit empirical standard deviation, obtaining $\gamma(t)$. Finally,

$$Y=2\psi(Z)+\gamma(T)+\varepsilon_{Y},\qquad\varepsilon_{Y}\sim\mathcal{N}(0,1).$$

A new assignment function and treatment-effect curve are drawn for each seed.

## Appendix D Forest aggregation

We compare harmonic, geometric and arithmetic means of the tree weights. Each variant retains 50 trees and the main experiment’s datasets, seeds/folds and count-floor search space, with independent 25-trial permutation-log-loss tuning.

Forest configuration Weight estimation Response RMSE Weight mean Perm. log loss MSM GPS DR MI gain (BPF) Harmonic 1.00 1.53 1.47 1.59 Geometric 2.06 1.94 2.06 1.94 Arithmetic 2.94 2.53 2.47 2.47 $L^{2}$ gain (BPF${}_{L^{2}}$) Harmonic 1.00 1.71 1.53 1.53 Geometric 2.00 1.76 1.94 1.76 Arithmetic 3.00 2.53 2.53 2.71

Table 3: Forest aggregation ablation. Entries are mean ranks (lower is better) of held-out permutation log loss and response RMSE. We rank the unrounded five-seed/fold means among the three variants within each split objective, using midranks for ties, then average equally over the 17 dataset–sample-size settings. Bold marks the lowest rank in each panel and column. All variants are independently tuned.

Harmonic averaging has the lowest held-out permutation log loss in all 17 settings under both split objectives.

## Appendix E Extended experimental results

This appendix collects the full result tables and figures behind Sec. 5: GPS and DR causal-response errors, grouped ranks, weight stability, computation times and the estimated dose-response curves.

### E.1 Causal-response results

Tables 1, 4 and 5 report the response RMSE of the MSM, GPS and DR estimators, respectively, for every weight estimator, dataset and training size.

Dataset BPT BPF BPT${}_{L^{2}}$ BPF${}_{L^{2}}$ PW-GB CBPS Cond. Synthetic, $N=500$ KS binary ${8.156}^{(6)}$ $\pm 3.412$ ${2.740}^{(2)}$ $\pm 1.148$ ${9.433}^{(7)}$ $\pm 5.371$ ${3.216}^{(4)}$ $\pm 1.065$ ${\mathbf{1.895}}^{(1)}$ $\pm 1.365$ ${2.939}^{(3)}$ $\pm 1.163$ ${6.003}^{(5)}$ $\pm 1.583$ KS binary, misspec. ${7.692}^{(7)}$ $\pm 2.079$ ${3.120}^{(2)}$ $\pm 0.759$ ${5.799}^{(6)}$ $\pm 1.819$ ${\mathbf{2.458}}^{(1)}$ $\pm 1.309$ ${3.548}^{(3)}$ $\pm 1.643$ ${4.775}^{(4)}$ $\pm 1.412$ ${5.733}^{(5)}$ $\pm 2.800$ Beta-mixture binary ${0.298}^{(6)}$ $\pm 0.089$ ${0.212}^{(4)}$ $\pm 0.064$ ${0.336}^{(7)}$ $\pm 0.114$ ${0.207}^{(3)}$ $\pm 0.054$ ${0.160}^{(2)}$ $\pm 0.011$ ${\mathbf{0.106}}^{(1)}$ $\pm 0.031$ ${0.252}^{(5)}$ $\pm 0.069$ KS continuous ${10.564}^{(3)}$ $\pm 2.568$ ${10.254}^{(2)}$ $\pm 1.272$ ${13.594}^{(6)}$ $\pm 3.743$ ${\mathbf{9.560}}^{(1)}$ $\pm 0.550$ ${12.483}^{(5)}$ $\pm 2.356$ ${11.824}^{(4)}$ $\pm 1.507$ ${14.414}^{(7)}$ $\pm 1.379$ KS continuous, misspec. ${12.381}^{(4)}$ $\pm 2.113$ ${\mathbf{10.118}}^{(1)}$ $\pm 1.540$ ${12.728}^{(5)}$ $\pm 3.035$ ${10.952}^{(2)}$ $\pm 1.954$ ${11.625}^{(3)}$ $\pm 2.033$ ${21.426}^{(7)}$ $\pm 4.431$ ${17.393}^{(6)}$ $\pm 1.946$ Beta-mixture continuous ${0.618}^{(7)}$ $\pm 0.155$ ${0.314}^{(2)}$ $\pm 0.087$ ${0.574}^{(6)}$ $\pm 0.173$ ${0.356}^{(3)}$ $\pm 0.125$ ${0.356}^{(4)}$ $\pm 0.090$ ${\mathbf{0.284}}^{(1)}$ $\pm 0.044$ ${0.426}^{(5)}$ $\pm 0.084$ SyntheticVCNet ${0.209}^{(6)}$ $\pm 0.038$ ${\mathbf{0.188}}^{(1)}$ $\pm 0.033$ ${0.206}^{(4)}$ $\pm 0.047$ ${0.202}^{(3)}$ $\pm 0.032$ ${0.200}^{(2)}$ $\pm 0.044$ ${0.207}^{(5)}$ $\pm 0.052$ ${0.213}^{(7)}$ $\pm 0.037$ Mean rank 5.57 2.00 5.86 2.43 2.86 3.57 5.71 Synthetic, $N=2{,}000$ KS binary ${5.183}^{(6)}$ $\pm 1.729$ ${2.053}^{(3)}$ $\pm 0.836$ ${8.435}^{(7)}$ $\pm 4.130$ ${2.275}^{(4)}$ $\pm 0.539$ ${1.847}^{(2)}$ $\pm 0.669$ ${\mathbf{1.642}}^{(1)}$ $\pm 1.259$ ${4.692}^{(5)}$ $\pm 0.420$ KS binary, misspec. ${5.462}^{(6)}$ $\pm 2.055$ ${2.865}^{(2)}$ $\pm 0.906$ ${8.049}^{(7)}$ $\pm 3.908$ ${\mathbf{2.682}}^{(1)}$ $\pm 1.046$ ${3.021}^{(3)}$ $\pm 0.611$ ${4.462}^{(4)}$ $\pm 0.501$ ${4.862}^{(5)}$ $\pm 0.798$ Beta-mixture binary ${0.253}^{(6)}$ $\pm 0.123$ ${0.130}^{(3)}$ $\pm 0.058$ ${0.264}^{(7)}$ $\pm 0.119$ ${0.140}^{(4)}$ $\pm 0.065$ ${0.095}^{(2)}$ $\pm 0.049$ ${\mathbf{0.067}}^{(1)}$ $\pm 0.038$ ${0.212}^{(5)}$ $\pm 0.100$ KS continuous ${8.271}^{(5)}$ $\pm 1.665$ ${\mathbf{6.600}}^{(1)}$ $\pm 1.311$ ${9.212}^{(6)}$ $\pm 0.998$ ${6.953}^{(2)}$ $\pm 1.000$ ${7.722}^{(3)}$ $\pm 1.906$ ${8.033}^{(4)}$ $\pm 1.412$ ${12.490}^{(7)}$ $\pm 1.758$ KS continuous, misspec. ${10.080}^{(5)}$ $\pm 2.929$ ${7.417}^{(2)}$ $\pm 1.192$ ${9.808}^{(4)}$ $\pm 2.062$ ${\mathbf{6.883}}^{(1)}$ $\pm 1.168$ ${9.779}^{(3)}$ $\pm 2.053$ ${21.464}^{(7)}$ $\pm 2.805$ ${11.171}^{(6)}$ $\pm 1.695$ Beta-mixture continuous ${0.369}^{(6)}$ $\pm 0.134$ ${0.207}^{(2)}$ $\pm 0.064$ ${0.391}^{(7)}$ $\pm 0.159$ ${0.243}^{(4)}$ $\pm 0.101$ ${\mathbf{0.200}}^{(1)}$ $\pm 0.040$ ${0.208}^{(3)}$ $\pm 0.047$ ${0.300}^{(5)}$ $\pm 0.042$ SyntheticVCNet ${0.162}^{(4)}$ $\pm 0.014$ ${0.156}^{(3)}$ $\pm 0.029$ ${\mathbf{0.141}}^{(1)}$ $\pm 0.011$ ${0.146}^{(2)}$ $\pm 0.022$ ${0.163}^{(5)}$ $\pm 0.022$ ${0.239}^{(7)}$ $\pm 0.027$ ${0.178}^{(6)}$ $\pm 0.034$ Mean rank 5.43 2.29 5.57 2.57 2.71 3.86 5.57 Semi-synthetic Digits ${0.924}^{(7)}$ $\pm 0.366$ ${\mathbf{0.632}}^{(1)}$ $\pm 0.261$ ${0.844}^{(5)}$ $\pm 0.346$ ${0.689}^{(2)}$ $\pm 0.280$ ${0.714}^{(3)}$ $\pm 0.294$ ${0.867}^{(6)}$ $\pm 0.354$ ${0.758}^{(4)}$ $\pm 0.298$ ACIC ${0.713}^{(6)}$ $\pm 0.171$ ${0.427}^{(3)}$ $\pm 0.120$ ${0.734}^{(7)}$ $\pm 0.203$ ${0.420}^{(2)}$ $\pm 0.108$ ${\mathbf{0.351}}^{(1)}$ $\pm 0.046$ ${0.433}^{(4)}$ $\pm 0.115$ ${0.530}^{(5)}$ $\pm 0.125$ California ${0.504}^{(6)}$ $\pm 0.079$ ${0.275}^{(2)}$ $\pm 0.060$ ${0.499}^{(5)}$ $\pm 0.116$ ${0.281}^{(3)}$ $\pm 0.048$ ${\mathbf{0.254}}^{(1)}$ $\pm 0.057$ ${0.904}^{(7)}$ $\pm 0.267$ ${0.326}^{(4)}$ $\pm 0.029$ Mean rank 6.33 2.00 5.67 2.33 1.67 5.67 4.33 Overall mean rank 5.65 2.12 5.71 2.47 2.59 4.06 5.41

Table 4: GPS response RMSE. Mean $\pm$ sample SD over five seeds/folds. Parenthesized ranks use unrounded means per dataset, with midranks for ties and bold for the smallest mean. BPT and BPF grow trees with the mutual-information gain and the $L^{2}$ variants with the squared-error gain. Mean rank averages the ranks of each panel. Overall mean rank gives equal weight to each dataset–sample-size combination. Lower ranks are better.

Dataset BPT BPF BPT${}_{L^{2}}$ BPF${}_{L^{2}}$ PW-GB CBPS Cond. Synthetic, $N=500$ KS binary ${1.411}^{(4)}$ $\pm 1.514$ ${\mathbf{1.315}}^{(1)}$ $\pm 1.499$ ${1.434}^{(5)}$ $\pm 1.499$ ${1.345}^{(2)}$ $\pm 1.467$ ${1.404}^{(3)}$ $\pm 1.361$ ${1.556}^{(6)}$ $\pm 1.367$ ${35.468}^{(7)}$ $\pm 28.141$ KS binary, misspec. ${\mathbf{1.757}}^{(1)}$ $\pm 1.420$ ${1.807}^{(2)}$ $\pm 1.469$ ${1.908}^{(4)}$ $\pm 1.385$ ${1.945}^{(5)}$ $\pm 1.267$ ${1.850}^{(3)}$ $\pm 1.221$ ${2.496}^{(6)}$ $\pm 1.231$ ${175.097}^{(7)}$ $\pm 134.516$ Beta-mixture binary ${0.145}^{(5)}$ $\pm 0.036$ ${0.105}^{(2)}$ $\pm 0.033$ ${0.147}^{(6)}$ $\pm 0.034$ ${0.112}^{(4)}$ $\pm 0.033$ ${0.110}^{(3)}$ $\pm 0.018$ ${\mathbf{0.053}}^{(1)}$ $\pm 0.029$ ${18.421}^{(7)}$ $\pm 25.641$ KS continuous ${2.570}^{(2)}$ $\pm 1.144$ ${\mathbf{2.466}}^{(1)}$ $\pm 1.208$ ${2.630}^{(4)}$ $\pm 1.181$ ${2.601}^{(3)}$ $\pm 1.097$ ${2.905}^{(5)}$ $\pm 1.265$ ${3.856}^{(6)}$ $\pm 0.829$ ${5.095}^{(7)}$ $\pm 2.767$ KS continuous, misspec. ${\mathbf{4.286}}^{(1)}$ $\pm 0.662$ ${4.564}^{(2)}$ $\pm 0.511$ ${4.570}^{(3)}$ $\pm 0.622$ ${4.810}^{(4)}$ $\pm 0.410$ ${4.866}^{(5)}$ $\pm 0.694$ ${1.57\mathrm{e}{+4}}^{(7)}$ $\pm 3.11\mathrm{e}{+4}$ ${37.433}^{(6)}$ $\pm 65.443$ Beta-mixture continuous ${0.232}^{(5)}$ $\pm 0.054$ ${0.184}^{(2)}$ $\pm 0.066$ ${0.209}^{(4)}$ $\pm 0.078$ ${0.188}^{(3)}$ $\pm 0.072$ ${\mathbf{0.183}}^{(1)}$ $\pm 0.050$ ${0.649}^{(6)}$ $\pm 0.475$ ${1.151}^{(7)}$ $\pm 1.241$ SyntheticVCNet ${0.160}^{(5)}$ $\pm 0.062$ ${0.148}^{(3)}$ $\pm 0.042$ ${\mathbf{0.143}}^{(1)}$ $\pm 0.044$ ${0.146}^{(2)}$ $\pm 0.046$ ${0.151}^{(4)}$ $\pm 0.036$ ${0.264}^{(6)}$ $\pm 0.127$ ${1.453}^{(7)}$ $\pm 2.194$ Mean rank 3.29 1.86 3.86 3.29 3.43 5.43 6.86 Synthetic, $N=2{,}000$ KS binary ${0.700}^{(5)}$ $\pm 0.690$ ${0.676}^{(3)}$ $\pm 0.722$ ${0.691}^{(4)}$ $\pm 0.721$ ${0.676}^{(2)}$ $\pm 0.736$ ${\mathbf{0.640}}^{(1)}$ $\pm 0.753$ ${0.723}^{(6)}$ $\pm 0.654$ ${40.776}^{(7)}$ $\pm 59.821$ KS binary, misspec. ${\mathbf{0.824}}^{(1)}$ $\pm 0.538$ ${0.836}^{(2)}$ $\pm 0.560$ ${0.859}^{(4)}$ $\pm 0.555$ ${0.841}^{(3)}$ $\pm 0.581$ ${0.886}^{(5)}$ $\pm 0.552$ ${1.118}^{(6)}$ $\pm 0.772$ ${63.458}^{(7)}$ $\pm 75.931$ Beta-mixture binary ${0.049}^{(3)}$ $\pm 0.027$ ${0.051}^{(5)}$ $\pm 0.026$ ${0.056}^{(6)}$ $\pm 0.028$ ${0.048}^{(2)}$ $\pm 0.023$ ${0.050}^{(4)}$ $\pm 0.022$ ${\mathbf{0.038}}^{(1)}$ $\pm 0.022$ ${4.618}^{(7)}$ $\pm 7.484$ KS continuous ${0.977}^{(3)}$ $\pm 0.644$ ${\mathbf{0.823}}^{(1)}$ $\pm 0.525$ ${1.114}^{(5)}$ $\pm 0.588$ ${0.917}^{(2)}$ $\pm 0.490$ ${1.026}^{(4)}$ $\pm 0.469$ ${2.011}^{(6)}$ $\pm 0.748$ ${4.473}^{(7)}$ $\pm 6.308$ KS continuous, misspec. ${1.684}^{(3)}$ $\pm 0.379$ ${1.553}^{(2)}$ $\pm 0.312$ ${1.742}^{(4)}$ $\pm 0.401$ ${\mathbf{1.548}}^{(1)}$ $\pm 0.341$ ${2.413}^{(5)}$ $\pm 1.457$ ${88.121}^{(7)}$ $\pm 187.817$ ${4.608}^{(6)}$ $\pm 5.017$ Beta-mixture continuous ${0.123}^{(5)}$ $\pm 0.053$ ${\mathbf{0.102}}^{(1)}$ $\pm 0.046$ ${0.122}^{(4)}$ $\pm 0.051$ ${0.109}^{(2)}$ $\pm 0.045$ ${0.109}^{(3)}$ $\pm 0.022$ ${0.997}^{(7)}$ $\pm 1.818$ ${0.323}^{(6)}$ $\pm 0.182$ SyntheticVCNet ${0.130}^{(4)}$ $\pm 0.027$ ${0.117}^{(3)}$ $\pm 0.017$ ${\mathbf{0.109}}^{(1)}$ $\pm 0.027$ ${0.114}^{(2)}$ $\pm 0.004$ ${0.136}^{(6)}$ $\pm 0.044$ ${0.134}^{(5)}$ $\pm 0.049$ ${0.333}^{(7)}$ $\pm 0.197$ Mean rank 3.43 2.43 4.00 2.00 4.00 5.43 6.71 Semi-synthetic Digits ${0.472}^{(4)}$ $\pm 0.166$ ${0.469}^{(2)}$ $\pm 0.153$ ${0.473}^{(5)}$ $\pm 0.171$ ${0.469}^{(3)}$ $\pm 0.164$ ${\mathbf{0.459}}^{(1)}$ $\pm 0.152$ ${2.60\mathrm{e}{+6}}^{(7)}$ $\pm 5.42\mathrm{e}{+6}$ ${2.46\mathrm{e}{+6}}^{(6)}$ $\pm 5.49\mathrm{e}{+6}$ ACIC ${0.315}^{(3)}$ $\pm 0.110$ ${\mathbf{0.311}}^{(1)}$ $\pm 0.113$ ${0.319}^{(4)}$ $\pm 0.113$ ${0.312}^{(2)}$ $\pm 0.113$ ${0.335}^{(5)}$ $\pm 0.175$ ${1.44\mathrm{e}{+6}}^{(6)}$ $\pm 3.21\mathrm{e}{+6}$ ${2.23\mathrm{e}{+6}}^{(7)}$ $\pm 3.09\mathrm{e}{+6}$ California ${0.268}^{(2)}$ $\pm 0.165$ ${0.273}^{(5)}$ $\pm 0.166$ ${0.271}^{(3)}$ $\pm 0.160$ ${0.273}^{(4)}$ $\pm 0.163$ ${\mathbf{0.257}}^{(1)}$ $\pm 0.163$ ${1.11\mathrm{e}{+5}}^{(7)}$ $\pm 1.45\mathrm{e}{+5}$ ${0.308}^{(6)}$ $\pm 0.143$ Mean rank 3.00 2.67 4.00 3.00 2.33 6.67 6.33 Overall mean rank 3.29 2.24 3.94 2.71 3.47 5.65 6.71

Table 5: DR response RMSE. Mean $\pm$ sample SD over five seeds/folds. Parenthesized ranks use unrounded means per dataset, with midranks for ties and bold for the smallest mean. BPT and BPF grow trees with the mutual-information gain and the $L^{2}$ variants with the squared-error gain. Mean rank averages the ranks of each panel. Overall mean rank gives equal weight to each dataset–sample-size combination. Lower ranks are better.

#### GPS and DR accuracy.

Across the 17 dataset–sample-size settings, BPF has the lowest mean RMSE ranks under GPS and DR: 2.12 and 2.24, respectively, compared with 2.59 and 3.47 for PW-GB (Tab. 2). Ranking BPF against the three baselines alone gives mean ranks of 1.65 and 1.41, compared with 1.88 for PW-GB under both estimators. The ordering depends on the dataset: PW-GB achieves the lowest GPS error on ACIC and California and the lowest DR error on Digits and California. CBPS achieves the lowest GPS and DR errors on Beta-mixture binary at both sample sizes.

#### Forests and split objectives under GPS and DR.

Under GPS, BPF improves on BPT in all 17 settings, and BPF${}_{L^{2}}$ improves on BPT${}_{L^{2}}$ in 16 of 17. The improvement is less uniform under DR, where each forest improves on its corresponding tree in 12 of 17 settings. In the semi-synthetic DR experiments, the partition methods have similar mean errors relative to their between-fold variation. BPF has a better overall mean rank than BPF${}_{L^{2}}$ under both GPS and DR. Harmonic averaging also has the lowest mean rank for GPS and DR response RMSE under both split objectives (Tab. 3).

#### Large errors under doubly robust estimation.

The DR results reveal pronounced instability for some baseline weights, despite a numerical cap of $10^{8}$ on the weights used in the pseudo-outcome. On Digits and ACIC, mean RMSE exceeds $10^{6}$ for both CBPS and Cond., whereas the partition estimators and PW-GB remain below 0.5. This behavior is consistent with amplification of outcome residuals by extreme estimated weights in Equation 19. Across the 55 continuous-treatment fits of the weight-estimation stage, CBPS produces a maximum held-out weight above $10^{3}$ in 17 fits and reaches approximately $4\times 10^{9}$. The partition estimators remain below 60 and PW-GB below 160 (Tab. 6). These diagnostics report raw estimated weights before the numerical cap used in DR estimation.

### E.2 Weight stability

Table 6 reports the largest held-out weight of each selected weight estimator on the continuous-treatment datasets, together with the number of runs whose largest weight exceeds $10^{3}$.

Dataset BPT BPF BPT${}_{L^{2}}$ BPF${}_{L^{2}}$ PW-GB CBPS Cond. Synthetic, $N=500$ KS continuous $9.21$ 0/5 $14.77$ 0/5 $9.17$ 0/5 $14.65$ 0/5 $80.01$ 0/5 $1318.57$ 1/5 $7217.38$ 1/5 KS continuous, misspec. $6.39$ 0/5 $16.90$ 0/5 $9.86$ 0/5 $14.93$ 0/5 $106.13$ 0/5 $4.00\mathrm{e}{+9}$ 3/5 $498.19$ 0/5 Beta-mixture continuous $6.21$ 0/5 $17.81$ 0/5 $11.56$ 0/5 $14.83$ 0/5 $80.68$ 0/5 $1.66\mathrm{e}{+5}$ 2/5 $2143.92$ 2/5 SyntheticVCNet $19.93$ 0/5 $21.84$ 0/5 $10.52$ 0/5 $18.02$ 0/5 $8.40$ 0/5 $288.56$ 0/5 $3.62\mathrm{e}{+4}$ 3/5 Synthetic, $N=2{,}000$ KS continuous $20.06$ 0/5 $21.41$ 0/5 $20.49$ 0/5 $22.44$ 0/5 $107.15$ 0/5 $776.38$ 0/5 $1747.91$ 1/5 KS continuous, misspec. $18.33$ 0/5 $22.82$ 0/5 $18.51$ 0/5 $33.13$ 0/5 $151.29$ 0/5 $6.06\mathrm{e}{+6}$ 4/5 $251.96$ 0/5 Beta-mixture continuous $9.11$ 0/5 $33.73$ 0/5 $8.60$ 0/5 $19.46$ 0/5 $62.55$ 0/5 $3.32\mathrm{e}{+5}$ 3/5 $3844.31$ 1/5 SyntheticVCNet $59.08$ 0/5 $34.25$ 0/5 $29.20$ 0/5 $38.54$ 0/5 $29.49$ 0/5 $217.80$ 0/5 $9058.52$ 5/5 Semi-synthetic Digits $2.65$ 0/5 $3.15$ 0/5 $2.09$ 0/5 $3.50$ 0/5 $3.13$ 0/5 $4.65\mathrm{e}{+8}$ 3/5 $214.65$ 0/5 ACIC $2.76$ 0/5 $3.47$ 0/5 $2.13$ 0/5 $3.52$ 0/5 $7.76$ 0/5 $70.27$ 0/5 $5.48\mathrm{e}{+8}$ 2/5 California $27.11$ 0/5 $12.58$ 0/5 $22.86$ 0/5 $12.54$ 0/5 $105.55$ 0/5 $1238.72$ 1/5 $49.77$ 0/5

Table 6: Maximum held-out weights of the selected weight estimators, by continuous-treatment dataset and method. Each cell shows the largest weight across all evaluation observations and five seeds/folds, with the number of runs whose largest weight exceeds $10^{3}$ underneath. The panels cover four synthetic datasets at each training size and three semi-synthetic datasets, totaling 55 runs per method. Weights are capped at $10^{12}$.

### E.3 Computation

We measure fit-only scaling on California ($d=8$), fixing each method’s selected configuration from the first training fold (seed 0). We fit each method on six nested subsamples of 500 to 16,512 rows, sharing the same shuffled rows and generated treatments across methods. With an untimed warmup per method and process, we time three fresh fits per size in randomized order, running fits sequentially in separate processes with one- and four-thread budgets on an Apple M4 Pro. Both budgets use the same configurations and training data. Timing excludes data preparation, cloning, tuning and prediction. Figure 2 shows the resulting fit times. Table 7 reports refit times of the selected configurations aggregated over all benchmark datasets and seeds/folds. Table 8 reports the full density-fitting time, which adds the hyperparameter search to the refit.

Figure 2: Fit-only wall-clock time on nested California subsamples with fixed selected configurations, on log–log axes. Solid lines use one thread; dashed lines allow up to four threads through each implementation’s existing parallelism. Points show the median of three repetitions; shading shows their min–max range. CBPS uses its exactly identified fallback for some fits.

Method Synthetic, $N=500$ Synthetic, $N=2{,}000$ Semi-synthetic BPT ${0.006}^{(2)}$ $\pm 0.006$ ${0.018}^{(2)}$ $\pm 0.013$ ${0.053}^{(2)}$ $\pm 0.037$ BPF ${0.040}^{(5)}$ $\pm 0.027$ ${0.192}^{(5)}$ $\pm 0.155$ ${0.932}^{(5)}$ $\pm 0.654$ BPT${}_{L^{2}}$ ${\mathbf{0.006}}^{(1)}$ $\pm 0.004$ ${\mathbf{0.017}}^{(1)}$ $\pm 0.012$ ${\mathbf{0.051}}^{(1)}$ $\pm 0.038$ BPF${}_{L^{2}}$ ${0.034}^{(4)}$ $\pm 0.023$ ${0.157}^{(4)}$ $\pm 0.123$ ${0.763}^{(4)}$ $\pm 0.470$ PW-GB ${27.901}^{(7)}$ $\pm 29.453$ ${62.085}^{(7)}$ $\pm 77.239$ ${59.364}^{(7)}$ $\pm 67.147$ CBPS ${0.029}^{(3)}$ $\pm 0.009$ ${0.067}^{(3)}$ $\pm 0.023$ ${0.174}^{(3)}$ $\pm 0.146$ Cond. ${2.006}^{(6)}$ $\pm 2.071$ ${2.414}^{(6)}$ $\pm 1.452$ ${5.037}^{(6)}$ $\pm 1.145$

Table 7: Selected-model fit-only wall-clock time in seconds: each tuned configuration is refitted once on its training sample, excluding search, data generation and prediction. Refits run sequentially. Entries are mean $\pm$ sample SD over all datasets and seeds/folds of the panel; the SD combines dataset and seed variation. Parenthesized superscripts rank unrounded column means, with midranks for ties and bold for the smallest mean. CBPS is untuned.

Method Synthetic, $N=500$ Synthetic, $N=2{,}000$ Semi-synthetic BPT ${0.403}^{(2)}$ $\pm 0.102$ ${1.298}^{(3)}$ $\pm 0.646$ ${6.510}^{(3)}$ $\pm 3.757$ BPF ${1.668}^{(5)}$ $\pm 0.744$ ${8.049}^{(5)}$ $\pm 5.173$ ${63.778}^{(5)}$ $\pm 49.912$ BPT${}_{L^{2}}$ ${0.412}^{(3)}$ $\pm 0.116$ ${1.232}^{(2)}$ $\pm 0.598$ ${5.881}^{(2)}$ $\pm 3.256$ BPF${}_{L^{2}}$ ${1.458}^{(4)}$ $\pm 0.674$ ${6.789}^{(4)}$ $\pm 4.296$ ${58.998}^{(4)}$ $\pm 45.598$ PW-GB ${67.580}^{(7)}$ $\pm 53.225$ ${97.929}^{(6)}$ $\pm 73.816$ ${145.672}^{(6)}$ $\pm 99.028$ CBPS ${\mathbf{0.037}}^{(1)}$ $\pm 0.014$ ${\mathbf{0.070}}^{(1)}$ $\pm 0.024$ ${\mathbf{0.292}}^{(1)}$ $\pm 0.229$ Cond. ${36.641}^{(6)}$ $\pm 16.777$ ${195.080}^{(7)}$ $\pm 120.260$ ${313.435}^{(7)}$ $\pm 131.094$

Table 8: Weight-estimation wall-clock time in seconds, including the 25-trial permutation-log-loss search and the selected-model refit, excluding data generation and prediction. Entries are mean $\pm$ sample SD over all datasets and seeds/folds of the panel; the SD combines dataset and seed variation. Parenthesized superscripts rank unrounded column means, with midranks for ties and bold for the smallest mean. CBPS is untuned. The searches ran at different times under different machine loads.

### E.4 Dose-response curves

Figures 3, 4, 5 and 6 show the MSM response curves behind the RMSEs of Tab. 1. Figure 3 combines the $N=2{,}000$ synthetic and the semi-synthetic settings in one figure. Figures 4 and 5 cover the continuous synthetic settings at $N=500$ and $N=2{,}000$, and Fig. 6 covers the semi-synthetic settings. Besides BPF and PW-GB, each panel includes Unit, the constant weight $\widehat{w}\equiv 1$ that yields the unweighted estimator. The gap between its estimated curve and the true curve shows how much confounding the weights have to remove.

Figure 3: MSM response curves of BPF, PW-GB and Unit, the constant weight $\widehat{w}\equiv 1$. Top: the four continuous synthetic settings at $N=2{,}000$. Bottom: the three semi-synthetic settings. Lines show mean estimates over five seeds/folds, and shaded bands show the min–max range across them; the dashed black line is the true response $\mu(t)$. Each semi-synthetic fold has its own response curve, so in these settings the dashed line shows the average of five true curves and the bands mostly reflect variation across those curves.

Figure 4: MSM dose-response curves, continuous synthetic settings, $N=500$. Lines show mean estimates over five seeds/folds, and shaded bands show the min–max range across them; the dashed black line is the true response $\mu(t)$.

Figure 5: MSM dose-response curves, continuous synthetic settings, $N=2{,}000$. Lines show mean estimates over five seeds/folds, and shaded bands show the min–max range across them; the dashed black line is the true response $\mu(t)$.

Figure 6: MSM dose-response curves, semi-synthetic settings. Lines show mean estimates over five seeds/folds, and shaded bands show the min–max range across them; the dashed black line is the true response $\mu(t)$. Each semi-synthetic fold has its own response curve, so in these settings the dashed line shows the average of five true curves and the bands mostly reflect variation across those curves.
