---
url: https://arxiv.org/abs/2611.04450v1
published: 2026-11-03T07:41:59+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# A Bayesian-Geometric Reading of Classical Model-Based Optimal Design

The classical model-based optimal design criteria (D-, T-, L-, C-, and A-optimality) are usually motivated via the Cramér–Rao bound as optimizing scalar functions of the Fisher information matrix (FIM). This paper offers a complementary reading in which each criterion appears asymptotically as $N\to\infty$ as the leading-order term of an expected dissimilarity between prior and posterior, with the FIM entering through the Bernstein–von Mises limit. The Kullback–Leibler (KL) divergence of the posterior relative to the prior recovers D-optimality (classically known); a reverse KL of the prior relative to the posterior recovers T-optimality (here defined as maximization of the trace of the FIM, following one common convention) and its weighted-trace generalization; and a first-order approximation of the squared 2-Wasserstein distance recovers L-, C- and A-optimality. The five criteria emerge as instances of a common Bayesian-geometric template, indexed by three choices: the dissimilarity, the prior parametrization, and the approximation scheme used to evaluate it (e.g. Taylor expansions of the matrix square root). For the weighted criteria, the Gaussian prior covariance encodes the criterion’s weight matrix, so any choice of weights corresponds to a specific prior in the family. The T-, L-, C-, and A-optimality derivations appear novel to the best of my knowledge. A sixth criterion, E-optimality, is recovered not as an independent expected-dissimilarity limit but as a min-max robustification of C-optimality against uncertainty in the modeler’s prior direction. The framework is extended to distinguish between a designer’s prior over unknown parameters at design time and a modeler’s prior used for posterior inference, recovering the classical expected information gain objective as a special case.

## 1 Introduction

Optimal design selects an experimental configuration $\delta$ from a feasible set $\mathcal{D}$ so as to maximize information gained about the parameters $\theta\in\mathbb{R}^{k}$ of a probabilistic model from observed data (Kiefer, 1959; Fedorov, 1972; Silvey, 1980; Pukelsheim, 1993; Atkinson, Donev and Tobias, 2007; Pronzato and Pázman, 2013). Throughout this paper, $y$ denotes the random variable associated with a single observation under design $\delta$, with likelihood $p(y\mid\theta,\delta)$. A dataset of $N$ independent observations of $y$ under design $\delta$ is denoted by $D=\{y_{i}\}_{i=1}^{N}$, with joint likelihood $p(D\mid\theta,\delta)=\prod_{i=1}^{N}p(y_{i}\mid\theta,\delta)$. We write $\theta_{0}$ for the true (but unknown) value of the parameters that generated the data, $\hat{\theta}_{N}(D,\delta)$ for the maximum likelihood estimator of $\theta$ from $D$ under design $\delta$, $\mathcal{I}$ for the $k\times k$ identity matrix, and $\lambda_{\min}(M)$ (resp. $\lambda_{\max}(M)$) for the smallest (resp. largest) eigenvalue of a symmetric matrix $M$. The per-observation Fisher information matrix (FIM) is

$$\displaystyle F(\theta,\delta) \displaystyle=\mathbb{E}_{y\mid\theta,\delta}\!\Bigl[\Bigl(\frac{\partial}{\partial\theta}\log p(y\mid\theta,\delta)\Bigr)$$

$$\displaystyle\qquad\Bigl(\frac{\partial}{\partial\theta}\log p(y\mid\theta,\delta)\Bigr)^{\!T}\Bigr],$$

and the prior, prior predictive, and posterior are denoted by $p(\theta)$, $p(D\mid\delta)=\int p(D\mid\theta,\delta)\,p(\theta)\,\mathrm{d}\theta$, and $p(\theta\mid D,\delta)$, respectively.

The classical model-based criteria (D-, T-, L-, C-, and A-optimality) are typically stated as optimizing scalar functions of $F(\theta_{0},\delta)$, the locally optimal design setup of Chernoff (1953):

$$\displaystyle\delta^{*}_{D} \displaystyle=\argmax_{\delta\in\mathcal{D}}\log\det F(\theta_{0},\delta)$$

$$\displaystyle\delta^{*}_{T} \displaystyle=\argmax_{\delta\in\mathcal{D}}\tr(F(\theta_{0},\delta))$$

$$\displaystyle\delta^{*}_{L} \displaystyle=\argmin_{\delta\in\mathcal{D}}\tr(LF(\theta_{0},\delta)^{-1}L^{T})$$

$$\displaystyle\delta^{*}_{A} \displaystyle=\argmin_{\delta\in\mathcal{D}}\tr(F(\theta_{0},\delta)^{-1})$$

$$\displaystyle\delta^{*}_{C} \displaystyle=\argmin_{\delta\in\mathcal{D}}c^{T}F(\theta_{0},\delta)^{-1}c,$$

where $L$ is a weight matrix and $c^{T}$ is a weight row vector; the $c^{T}F^{-1}c$ functional underlying C-optimality is due to Elfving (1952), developed in the context of linear regression where $F$ does not depend on $\theta_{0}$. The standard motivation is the asymptotic normality of the maximum likelihood estimator (van der Vaart, 1998), whose asymptotic covariance is $N^{-1}F(\theta_{0},\delta)^{-1}$: each criterion is a particular way of shrinking this covariance. This paper offers a complementary, Bayesian-geometric reading, in the tradition of Bayesian experimental design (Lindley, 1956; DeGroot, 1962; Chaloner and Verdinelli, 1995; Ryan et al., 2016; Rainforth et al., 2024). The model structure is assumed to be true, but the parameters are unknown. A single set of unknown parameters $\theta_{0}$ is assumed to have generated the data, and the goal is to learn about $\theta_{0}$ from $D$.

The modeler has a prior distribution $p(\theta)$ over the values of $\theta$, encoding beliefs about the parameters before observing any data. After the data is observed, the modeler updates their beliefs using Bayes’ rule,

$$p(\theta\mid D,\delta)=\frac{p(D\mid\theta,\delta)\,p(\theta)}{p(D\mid\delta)},$$

to obtain the posterior $p(\theta\mid D,\delta)$. The design $\delta$ determines the likelihood $p(D\mid\theta,\delta)$ but the prior $p(\theta)$ is independent of the design. The prior predictive $p(D\mid\delta)$ is not generally the same as the true data-generating distribution of $D$ under design $\delta$, which is $p(D\mid\theta_{0},\delta)$, because the prior may be misspecified.

In this setting, the experiment is informative to the extent that it has the potential to significantly change our beliefs about $\theta$ from the prior to the posterior. Let $d(p_{0},p_{1})\geq 0$ be a measure of dissimilarity on the space of distributions over $\theta$, with $d(p_{0},p_{1})=0$ only when $p_{0}=p_{1}$ almost everywhere; $d$ may be either a proper distance metric or an asymmetric divergence. The potential of an experiment to change our beliefs can then be quantified as the expected dissimilarity between the prior and the posterior, where the expectation is taken over the true data-generating distribution of $D$ under design $\delta$

$$U(\delta)=\mathbb{E}_{D\mid\theta_{0},\delta}\bigl[d(p(\theta),p(\theta\mid D,\delta))\bigr].$$

Since $D$ is unobserved at design time, one can ask which design would, on average over hypothetical repetitions of the experiment, generate the largest expected change in belief about $\theta$, i.e., the largest expected dissimilarity between the prior and the posterior. The optimal design is then

$$\delta^{*}=\argmax_{\delta\in\mathcal{D}}U(\delta).$$

The same construction applies to any derived quantity $q=g(\theta)$ of interest (e.g. a transformation of the parameters or a future observation): replacing $p(\theta)$ and $p(\theta\mid D,\delta)$ with the corresponding prior predictive distribution $p(q)$ and posterior predictive distribution $p(q\mid D,\delta)$ yields an analogous criterion targeting that quantity.

As a motivating example, consider selecting sample times in a pharmacokinetic experiment to estimate a drug’s absorption and elimination parameters (Mentré, Mallet and Baccar, 1997). Suppose the drug is given at time 0 and is fully cleared well before 24 hours. As a modeler, I may choose to have a prior over the absorption and elimination rates that predicts that concentrations fall below the limit of quantification at 48 hours. This prior is not too informative, in the sense that it is diffuse over a wide range of absorption and elimination rates, yet sufficiently informative to exclude sustained high levels after 48 hours. Given that prior, a non-informative design would measure concentrations 2 or more days after dosing. The data collected would merely confirm the near-zero drug concentration prediction of the prior (up to measurement noise). Therefore, the posterior would remain essentially identical to the prior. An informative design instead samples within the first 24 hours, when concentrations vary rapidly and different parameters produce markedly different trajectories. The data can then discriminate among a-priori plausible values, driving the posterior to concentrate on a much smaller region of the parameter space than the prior. The expected dissimilarity between prior and posterior over all possible datasets $D$ quantifies precisely this potential for an experiment to change our beliefs.

More broadly, this viewpoint admits a range of criteria based on choices of:

- the dissimilarity measure on distributions over $\theta$,

- the prior distribution, and

- the approximation scheme used to evaluate the dissimilarity, e.g. asymptotic limits or Taylor expansions.

Five classical (D-, T-, L-, C-, and A-) criteria arise as particular choices of these three ingredients, where the FIM enters through the Bernstein–von Mises (BvM) limit (Bernstein, 1917; von Mises, 1931; Cam, 1953; van der Vaart, 1998; Fischer, 2025) (formally introduced in Section 3), exposing each criterion as a particular notion of geometric separation between prior and posterior.

Each criterion arises from its own combination of these three ingredients, and for T-, L-, and C-optimality the Gaussian prior covariance is chosen so that it encodes the criterion’s weight matrix. The five criteria are therefore special cases of a single Bayesian-geometric template. The main contribution is presenting all five classical criteria under this template; the T-, L-, C-, and A-optimality derivations appear novel to the best of my knowledge.

A relaxation of the standard setup is then developed. The assumption that the designer knows $\theta_{0}$ is relaxed by distinguishing the *designer’s prior*, used to average over plausible values of $\theta_{0}$ at design time, from the *modeler’s prior*, used for posterior inference; when both priors coincide and the dissimilarity is the Kullback–Leibler (KL) divergence of the posterior relative to the prior, this recovers the classical expected information gain (EIG) objective.

The rest of the paper is organized as follows. Section 2 situates the contribution within the Bayesian experimental design literature. Section 3 states the asymptotic setup and the BvM limit used throughout. Section 4 introduces the expected prior–posterior dissimilarity objective and its prior-predictive approximation, the classical EIG. Sections 5–7 derive five classical criteria as (approximate) leading-order limits of expected dissimilarities: D-optimality from $\KL(\text{posterior}\parallel\text{prior})$ (Section 5), T- and weighted-trace optimality from $\KL(\text{prior}\parallel\text{posterior})$ (Section 6), and L-, C- and A-optimality from a first-order approximation of the squared 2-Wasserstein distance (Section 7). Section 8 shows that E-optimality arises as a min-max robustification of C-optimality against uncertainty in the modeler’s prior direction. Section 9 relaxes the assumption that the designer knows $\theta_{0}$ by introducing a designer’s prior, recovering the classical EIG objective when the designer’s and modeler’s priors coincide. Section 10 concludes.

## 2 Related works

Selecting experiments by maximizing an expected utility, such as the dissimilarity between prior and posterior, has a long history in Bayesian optimal design. Lindley (1956) formulated experimental design as maximizing an expected utility, with a natural choice being the expected reduction in uncertainty about $\theta$, expressed via entropy or equivalently the KL divergence between prior and posterior. This information-gain perspective became dominant in Bayesian optimal design, and the resulting expected utility is the classical EIG (formally defined in Eq. 4.1 below); under a Gaussian prior, maximizing the EIG recovers D-optimality in the large-$N$ limit (Stone, 1959; Chaloner and Verdinelli, 1995), as re-derived in Section 5. A parallel thread, also rooted in Bayesian decision theory, measures discrepancy through squared Euclidean distance in parameter space, giving rise to the negative squared distance (NSD) criterion,

$$\displaystyle U_{\text{NSD}}(\delta) \displaystyle=-\mathbb{E}_{\theta,D\mid\delta}\bigl[\|\theta-\mu_{1}(D,\delta)\|^{2}\bigr]$$

$$\displaystyle=-\mathbb{E}_{D\mid\delta}\bigl[\tr(\Var(\theta\mid D,\delta))\bigr],$$

where $\mu_{1}(D,\delta)=\mathbb{E}[\theta\mid D,\delta]$ denotes the posterior mean, $\theta$ is drawn from the prior $p(\theta)$, and $D$ from the model $p(D\mid\theta,\delta)$ rather than from the true data-generating distribution $p(D\mid\theta_{0},\delta)$. Under the BvM limit, $\Var(\theta\mid D,\delta)\approx N^{-1}F(\theta_{0},\delta)^{-1}$, so maximizing the NSD asymptotically recovers A-optimality. Both threads were unified under the general expected-utility framework reviewed by Chaloner and Verdinelli (1995), where a design is chosen to maximize an expected posterior improvement, whether information-theoretic or geometric. The present paper continues in this tradition: it offers an alternative, transport-based route to A-optimality via an approximate 2-Wasserstein distance (Section 7) and reads T-, L-, and C-optimality as further leading-order limits of approximate expected prior–posterior dissimilarities.

A note on terminology: the label “T-optimality” is used in this paper for the trace of the FIM, in line with one common convention. A different criterion, also called T-optimality, was introduced by Atkinson and Fedorov (1975a) and Atkinson and Fedorov (1975b) for discriminating between rival models; the two criteria share a name but address different problems and should not be confused.

The Bayesian experimental design literature is large and has explored information-theoretic, expected-utility, and transport-based criteria from many angles (Lindley, 1956; DeGroot, 1962; Chaloner and Verdinelli, 1995; Ryan et al., 2016; Rainforth et al., 2024; Helin, Marzouk and Rojo-Garcia, 2025), with modern computational developments built on simulation-based and variational EIG estimation (Huan and Marzouk, 2013; Foster et al., 2019).

The D- and A-criteria are themselves unified on the classical side by the $\Phi_{p}$-criterion family of Kiefer (1974), for $p\in(-\infty,\infty)$, which recovers D-optimality in the limit as $p\to 0$, T-optimality at $p=1$, A-optimality at $p=-1$, and E-optimality in the limit as $p\to-\infty$. In the current paper, a different unification is offered on the Bayesian-geometric side, where D- and A-optimality arise from different dissimilarities rather than from a single family of criteria. Whether additional dissimilarities can recover the intermediate $\Phi_{p}$ criteria for other values of $p$ remains an open question.

One recent closely related work is Helin, Marzouk and Rojo-Garcia (2025), who, restricting attention to the linear Gaussian model, show that minimizing the 2-Wasserstein distance between the prior and posterior is equivalent to minimizing the sum of the square roots of the eigenvalues of the posterior covariance matrix, equivalent to $p=-1/2$ in the $\Phi_{p}$ family. That derivation is not approximate (unlike the one in Section 7) but it is confined to the linear Gaussian setting, does not invoke the BvM theorem to extend to nonlinear models in the large-$N$ limit, and does not account for the data-dependent posterior mean that arises once $D$ is treated as random under the true data-generating distribution.

In a different direction, the robust-design and simulation-based design literature (Pronzato and Walter, 1985; Müller, 1999) has developed expected-utility formulations under a designer’s prior over $\theta_{0}$, with Pronzato and Walter (1985) in particular treating expected functionals of the FIM as design objectives. Section 9 places the dissimilarity-based objectives inside this standard framework.

## 3 Asymptotic setup

Assume the parameters $\theta$ of the model are identifiable and that the standard regularity conditions hold under which $F(\theta_{0},\delta)$ is positive definite and the score function is well behaved. Under these conditions, the maximum likelihood estimator $\hat{\theta}_{N}(D,\delta)$ is asymptotically Gaussian,

$$\hat{\theta}_{N}(D,\delta)\,\dot{\sim}\,\mathcal{N}\!\bigl(\theta_{0},N^{-1}F(\theta_{0},\delta)^{-1}\bigr).$$

The BvM theorem (Bernstein, 1917; von Mises, 1931; Cam, 1953; van der Vaart, 1998; Fischer, 2025) implies that for any prior $p(\theta)$ that is positive and continuous in a neighborhood of $\theta_{0}$, the posterior is asymptotically Gaussian, centered at the maximum likelihood estimator, for a large sample size $N$,

$$p(\theta\mid D,\delta)\approx\mathcal{N}\!\bigl(\hat{\theta}_{N}(D,\delta),N^{-1}F(\theta_{0},\delta)^{-1}\bigr).$$

The asymptotic posterior *covariance* is independent of $D$ to leading order, but the asymptotic posterior *mean* is not.

## 4 Expected dissimilarity between prior and posterior

Recall from Section 1 the expected prior–posterior dissimilarity

$$U(\delta)=\mathbb{E}_{D\mid\theta_{0},\delta}\bigl[d(p(\theta),p(\theta\mid D,\delta))\bigr],$$

where the outer expectation is taken under the true data-generating distribution $p(D\mid\theta_{0},\delta)$ and not under the model’s prior predictive $p(D\mid\delta)$. An optimal design is one that maximizes this expected dissimilarity for some choice of $d$. As noted in Section 1, the same construction applies to any derived quantity $q=g(\theta)$ by replacing $p(\theta)$ and $p(\theta\mid D,\delta)$ with the prior predictive $p(q)$ and posterior predictive $p(q\mid D,\delta)$; we develop the parameter-space case below, but the derivations carry over to any such $q$.

Since we do not know the true parameters $\theta_{0}$ at design time, we cannot compute $U(\delta)$ exactly. In the Bayesian optimal design literature, it is common to instead compute $U(\delta)$ under the model’s own prior predictive distribution $p(D\mid\delta)$. This is a convenient approximation that allows us to compute $U(\delta)$ without knowing $\theta_{0}$, but it is important to keep in mind that this approximation presupposes that the model is correctly specified and that the prior is not too misspecified. We denote the approximate expected dissimilarity under the model’s own prior predictive distribution as

$$U_{\text{prior}}(\delta)=\mathbb{E}_{D\mid\delta}\bigl[d(p(\theta),p(\theta\mid D,\delta))\bigr],$$

where $D$ is assumed to be sampled from the prior predictive distribution $p(D\mid\delta)$. If we further define $d(p_{0},p_{1})=\KL(p_{1}\parallel p_{0})$ as the KL divergence (Kullback and Leibler, 1951) of the posterior relative to the prior, $U_{\text{prior}}(\delta)$ becomes the classical EIG (Lindley, 1956):

$$\displaystyle U_{\text{prior}}(\delta) \displaystyle=\mathbb{E}_{D\mid\delta}\bigl[\KL(p(\theta\mid D,\delta)\parallel p(\theta))\bigr]$$

$$\displaystyle=H(\theta)-\mathbb{E}_{D\mid\delta}\bigl[H(\theta\mid D,\delta)\bigr]\geq 0,$$

where $H(\theta)=-\mathbb{E}_{\theta}[\log p(\theta)]$ is the prior entropy, and $H(\theta\mid D,\delta)=-\mathbb{E}_{\theta\mid D,\delta}[\log p(\theta\mid D,\delta)]$ is the posterior entropy. Reading entropy as a measure of uncertainty, the EIG is the expected reduction in uncertainty about $\theta$ from observing $D$ under design $\delta$, and an optimal design is one that maximizes this expected reduction. The non-negativity in Eq. 4.1 is a direct consequence of the non-negativity of the KL divergence: the *expected* posterior entropy is no larger than the prior entropy under *any* design; a poor $\delta$ can drive the gap to zero, but never below.

This guarantee can seem counter-intuitive when the prior is over-confident and badly placed: one would expect data generated under any plausible $\delta$ to be inconsistent with the bad prior, making the posterior more diffuse than the prior, i.e. $H(\theta\mid D,\delta)>H(\theta)$. This apparent contradiction is resolved by noting that:

1.  The expectation is taken under the model’s *own* prior predictive distribution $p(D\mid\delta)$, so the non-negativity presupposes that both the prior and the likelihood are correctly specified. Under prior misspecification, the actual data are drawn from some $p(D\mid\theta_{0},\delta)\neq p(D\mid\delta)$, so $U_{\text{prior}}(\delta)$ would be averaging dissimilarities against a fictitious data distribution, decoupling it from how much an experiment would actually teach us about $\theta_{0}$.

2.  Even under correct specification, the non-negativity is a statement about the *expectation* over $D$, not about any particular realization. Individual $D$ can produce a posterior whose entropy *exceeds* the prior’s; only the mean over the prior predictive distribution is guaranteed not to increase.

## 5 D-optimality from $\KL(\text{posterior}\parallel\text{prior})$

Let the dissimilarity function be the forward KL divergence of the posterior relative to the prior,

$$d(p_{0},p_{1})=\KL(p_{1}\parallel p_{0}).$$

The optimal design in this case is:

$$\displaystyle\delta^{*} \displaystyle=\argmax_{\delta\in\mathcal{D}}\mathbb{E}_{D\mid\theta_{0},\delta}\bigl[d(p(\theta),p(\theta\mid D,\delta))\bigr]$$

$$\displaystyle=\argmax_{\delta\in\mathcal{D}}\mathbb{E}_{D\mid\theta_{0},\delta}\bigl[\KL(p(\theta\mid D,\delta)\parallel p(\theta))\bigr].$$

Using the asymptotic posterior Eq. 3.2, the divergence is approximately

$$\KL(p(\theta\mid D,\delta)\parallel p(\theta))\\ \approx\KL\!\Bigl(\mathcal{N}(\hat{\theta}_{N}(D,\delta),N^{-1}F(\theta_{0},\delta)^{-1})\parallel p(\theta)\Bigr).$$

Take a Gaussian prior $p(\theta)=p_{0}=\mathcal{N}(\mu_{0},\Sigma_{0})$ with arbitrary mean $\mu_{0}$ and arbitrary positive-definite covariance $\Sigma_{0}$. Let the asymptotic posterior be $p_{1}=\mathcal{N}(\mu_{1},\Sigma_{1})$ with $\mu_{1}=\hat{\theta}_{N}(D,\delta)$ and $\Sigma_{1}=N^{-1}F(\theta_{0},\delta)^{-1}$. The KL divergence in this case is:

$$\KL(p_{1}\parallel p_{0})=\tfrac{1}{2}\Bigl(\log\tfrac{\det\Sigma_{0}}{\det\Sigma_{1}}-k+\tr(\Sigma_{0}^{-1}\Sigma_{1})\\ +(\mu_{1}-\mu_{0})^{T}\Sigma_{0}^{-1}(\mu_{1}-\mu_{0})\Bigr).$$

Substituting the asymptotic posterior parameters, the trace term is

$$\tr(\Sigma_{0}^{-1}\Sigma_{1})=N^{-1}\tr(\Sigma_{0}^{-1}F(\theta_{0},\delta)^{-1}),$$

the log-determinant term, using $\det(cA)=c^{k}\det A$ for a $k\times k$ matrix $A$, is

$$\displaystyle\log\frac{\det\Sigma_{0}}{\det\Sigma_{1}} \displaystyle=\log\det\Sigma_{0}+\log\det(NF(\theta_{0},\delta))$$

$$\displaystyle=\log\det\Sigma_{0}+k\log N+\log\det F(\theta_{0},\delta),$$

and the mean-difference term is the only one that depends on $D$. Taking the outer expectation and using Eq. 3.1,

$$\mathbb{E}_{D\mid\theta_{0},\delta}\bigl[(\hat{\theta}_{N}-\mu_{0})^{T}\Sigma_{0}^{-1}(\hat{\theta}_{N}-\mu_{0})\bigr]\\ =(\theta_{0}-\mu_{0})^{T}\Sigma_{0}^{-1}(\theta_{0}-\mu_{0})+\tfrac{1}{N}\tr(\Sigma_{0}^{-1}F(\theta_{0},\delta)^{-1}),$$

of which the first piece does not depend on $\delta$ and the second contributes a design-dependent $O(N^{-1})$ term. Collecting all design-dependent contributions of $\mathbb{E}_{D\mid\theta_{0},\delta}[\KL(p_{1}\parallel p_{0})]$,

$$\displaystyle U(\delta) \displaystyle=\underbrace{\tfrac{1}{2}\log\det F(\theta_{0},\delta)}_{O(1)}$$

$$\displaystyle\quad+\underbrace{\tfrac{1}{N}\tr(\Sigma_{0}^{-1}F(\theta_{0},\delta)^{-1})}_{O(N^{-1})}+\text{const},$$

where “const” collects all terms that do not depend on $\delta$. The log-determinant dominates for large $N$, so

$$U(\delta)\approx\tfrac{1}{2}\log\det F(\theta_{0},\delta)+\text{const},$$

and

$$\displaystyle\delta^{*} \displaystyle=\argmax_{\delta\in\mathcal{D}}U(\delta)$$

$$\displaystyle\approx\argmax_{\delta\in\mathcal{D}}\log\det F(\theta_{0},\delta),$$

which is D-optimality. This is a classical result (Stone, 1959; Chaloner and Verdinelli, 1995). One can alternatively write D-optimality as:

$$\displaystyle\delta^{*}_{D} \displaystyle=\argmax_{\delta\in\mathcal{D}}\bigl[\tfrac{1}{2}\log\det F(\theta_{0},\delta)\bigr]$$

$$\displaystyle\approx\argmax_{\delta\in\mathcal{D}}\bigl[U(\delta)-\tfrac{1}{N}\tr(\Sigma_{0}^{-1}F(\theta_{0},\delta)^{-1})\bigr],$$

exposing the negative trace term as a sub-leading $O(N^{-1})$ correction that vanishes as $N\to\infty$ and so does not enter the asymptotic criterion.

## 6 T- and weighted-trace optimality from $\KL(\text{prior}\parallel\text{posterior})$

This section recovers T-optimality and its weighted-trace generalization. Throughout this paper, T-optimality means the trace-of-FIM criterion

$$\delta^{*}_{T}=\argmax_{\delta\in\mathcal{D}}\tr(F(\theta_{0},\delta)),$$

which is one of the two distinct criteria sharing the name in the literature; it is *not* the model-discrimination criterion of Atkinson and Fedorov (1975a). The weighted-trace generalization is

$$\delta^{*}_{\text{wT}}=\argmax_{\delta\in\mathcal{D}}\tr(LF(\theta_{0},\delta)L^{T})$$

for a weight matrix $L$, and reduces to T-optimality when $L=\mathcal{I}$.

KL divergence is asymmetric, and reversing its arguments isolates a different leading order. Let the dissimilarity function be the KL divergence of the prior relative to the posterior, scaled by $1/N$,

$$d(p_{0},p_{1})=\tfrac{1}{N}\,\KL(p_{0}\parallel p_{1}).$$

Using the same Gaussian prior and asymptotic posterior as above, the un-scaled divergence is

$$\displaystyle\KL(p(\theta)\parallel p(\theta\mid D,\delta))$$

$$\displaystyle\quad=\tfrac{1}{2}\Bigl(\log\tfrac{\det\Sigma_{1}}{\det\Sigma_{0}}-k+\tr(\Sigma_{1}^{-1}\Sigma_{0})$$

$$\displaystyle\qquad+(\mu_{0}-\hat{\theta}_{N})^{T}\Sigma_{1}^{-1}(\mu_{0}-\hat{\theta}_{N})\Bigr).$$

Using the asymptotic posterior parameters, the trace term can be written as

$$\tr(\Sigma_{1}^{-1}\Sigma_{0})=N\tr(F(\theta_{0},\delta)\,\Sigma_{0}),$$

the log-determinant term is

$$\displaystyle\log\frac{\det\Sigma_{1}}{\det\Sigma_{0}} \displaystyle=\log\det(N^{-1}F(\theta_{0},\delta)^{-1})-\log\det\Sigma_{0}$$

$$\displaystyle=-\log\det\Sigma_{0}-k\log N-\log\det F(\theta_{0},\delta),$$

and the mean-difference term is the only one carrying $D$-dependence. Using the asymptotic distribution of the MLE and taking the outer expectation, using Eq. 3.1 and the identity $a^{T}Ma=\tr(Maa^{T})$,

$$\displaystyle\mathbb{E}_{D\mid\theta_{0},\delta}\bigl[(\mu_{0}-\hat{\theta}_{N})^{T}\Sigma_{1}^{-1}(\mu_{0}-\hat{\theta}_{N})\bigr]$$

$$\displaystyle\qquad=N(\mu_{0}-\theta_{0})^{T}F(\theta_{0},\delta)(\mu_{0}-\theta_{0})+k$$

$$\displaystyle\qquad=N\tr(F(\theta_{0},\delta)\,(\mu_{0}-\theta_{0})(\mu_{0}-\theta_{0})^{T})+k.$$

Collecting the design-dependent contributions of $\mathbb{E}_{D\mid\theta_{0},\delta}[\KL(p(\theta)\parallel p(\theta\mid D,\delta))]$ and dividing by $N$,

$$\displaystyle U(\delta) \displaystyle=\mathbb{E}_{D\mid\theta_{0},\delta}\bigl[d(p(\theta),p(\theta\mid D,\delta))\bigr]$$

$$\displaystyle=\tfrac{1}{2}\tr(F(\theta_{0},\delta)\,\Sigma_{0})$$

$$\displaystyle\quad+\tfrac{1}{2}(\mu_{0}-\theta_{0})^{T}F(\theta_{0},\delta)(\mu_{0}-\theta_{0})$$

$$\displaystyle\quad-\tfrac{1}{2N}\log\det F(\theta_{0},\delta)+\text{const},$$

where “const” collects all terms that do not depend on $\delta$.

The first term, $\tfrac{1}{2}\tr(F(\theta_{0},\delta)\,\Sigma_{0})$, is a weighted trace of the FIM with the prior covariance $\Sigma_{0}$ playing the role of the weight matrix. The second term,

$$\displaystyle R(\delta) \displaystyle=\tfrac{1}{2}(\mu_{0}-\theta_{0})^{T}F(\theta_{0},\delta)(\mu_{0}-\theta_{0})$$

$$\displaystyle=\tfrac{1}{2}\tr(F(\theta_{0},\delta)\,(\mu_{0}-\theta_{0})(\mu_{0}-\theta_{0})^{T}),$$

is non-negative because $F(\theta_{0},\delta)$ is positive-definite. Dropping the second term yields a lower bound

$$U(\delta)\geq\tfrac{1}{2}\tr(F(\theta_{0},\delta)\,\Sigma_{0})-\tfrac{1}{2N}\log\det F(\theta_{0},\delta)+\text{const}.$$

For large $N$, the $O(N^{-1})$ log-determinant term is sub-leading, and maximizing the lower bound reduces to

$$\delta^{*}\approx\argmax_{\delta\in\mathcal{D}}\tr(F(\theta_{0},\delta)\,\Sigma_{0}),$$

a weighted-trace criterion with weight matrix $\Sigma_{0}$. Taking $\Sigma_{0}=\mathcal{I}$ gives plain T-optimality. Thus T-optimality arises as the limit of a lower bound on the reverse-KL objective.

The two terms can also be combined:

$$\tr(F(\theta_{0},\delta)\,\Sigma_{0})+\tr(F(\theta_{0},\delta)\,(\mu_{0}-\theta_{0})(\mu_{0}-\theta_{0})^{T})\\ =\tr(F(\theta_{0},\delta)\,M),$$

where $M=\Sigma_{0}+(\mu_{0}-\theta_{0})(\mu_{0}-\theta_{0})^{T}$. Since $M$ is positive-definite, it admits a factorization $M=L^{T}L$, yielding

$$\tr(F(\theta_{0},\delta)\,M)=\tr(LF(\theta_{0},\delta)L^{T}).$$

The full expected reverse-KL therefore has $\tfrac{1}{2}\tr(LF(\theta_{0},\delta)L^{T})$ as its leading-order term, with the weight matrix $L$ encoding both the prior covariance and the mean-offset. Notably, when the prior’s covariance is sufficiently diffuse

$$\Sigma_{0}+(\mu_{0}-\theta_{0})(\mu_{0}-\theta_{0})^{T}\approx\Sigma_{0},$$

resulting in the lower bound being approximately tight and the leading-order term being approximately $\tfrac{1}{2}\tr(F(\theta_{0},\delta)\,\Sigma_{0})$, so the weighted-trace criterion is recovered even when the prior mean is not centered at the truth, provided the prior covariance is sufficiently large.

## 7 L-, C- and A-optimality from 2-Wasserstein distance

Let the dissimilarity function be the squared 2-Wasserstein distance (Villani, 2009),

$$d(p_{0},p_{1})=N\cdot W_{2}^{2}(p_{0},p_{1}).$$

The Wasserstein distance is computed between the Gaussian prior $p_{0}=\mathcal{N}(\mu_{0},\Sigma_{0})$ and the BvM Gaussian limit of the posterior, $p_{1}=\mathcal{N}(\hat{\theta}_{N}(D,\delta),N^{-1}F(\theta_{0},\delta)^{-1})$. For two Gaussians, there is a closed form (Dowson and Landau, 1982; Olkin and Pukelsheim, 1982; Givens and Shortt, 1984):

$$W_{2}^{2}(p_{0},p_{1})=\|\mu_{0}-\mu_{1}\|^{2}\\ +\tr\!\left(\Sigma_{0}+\Sigma_{1}-2(\Sigma_{0}^{1/2}\Sigma_{1}\Sigma_{0}^{1/2})^{1/2}\right).$$

To linearize the matrix-square-root term, recall that the Sylvester equation $AY+YB=Z$ admits a unique solution $Y$ if and only if the spectra of $A$ and $-B$ are disjoint, $\sigma(A)\cap\sigma(-B)=\emptyset$ (Bhatia, 1997, Theorem VII.2.1). For the Lyapunov form $AY+YA=Z$ with positive-definite $A$, one has $\sigma(A)\subset(0,\infty)$ and $\sigma(-A)\subset(-\infty,0)$, so this disjointness condition holds automatically and the inverse Lyapunov operator $L_{A}^{-1}[Z]=Y$ is well-defined. The Fréchet derivative of the matrix square root at a positive-definite $X_{1}$ is precisely $L_{X_{1}^{1/2}}^{-1}$ (Higham, 2008). Hence

$$X^{1/2}=X_{1}^{1/2}+L_{X_{1}^{1/2}}^{-1}[X-X_{1}]+O(\|X-X_{1}\|^{2}).$$

Substituting $X_{1}=\epsilon^{2}\mathcal{I}$ for some $\epsilon>0$ gives $X_{1}^{1/2}=\epsilon\mathcal{I}$ and the Sylvester equation $\epsilon Y+Y\epsilon=Z$ has solution $Y=Z/(2\epsilon)$, so $L_{X_{1}^{1/2}}^{-1}[Z]=Z/(2\epsilon)$ and the square root term is

$$(\Sigma_{0}^{1/2}\Sigma_{1}\Sigma_{0}^{1/2})^{1/2}=\epsilon\mathcal{I}+\tfrac{1}{2\epsilon}(\Sigma_{0}^{1/2}\Sigma_{1}\Sigma_{0}^{1/2}-\epsilon^{2}\mathcal{I})\\ +O(\|\Sigma_{0}^{1/2}\Sigma_{1}\Sigma_{0}^{1/2}-\epsilon^{2}\mathcal{I}\|^{2}).$$

For $\epsilon$ small enough but positive, this linearization is accurate at large $N$: the posterior covariance has norm $\|\Sigma_{1}\|=O(N^{-1})$, so the matrix $\Sigma_{0}^{1/2}\Sigma_{1}\Sigma_{0}^{1/2}$ being expanded vanishes with $N$ and $\epsilon$ can be picked small enough that $\|\Sigma_{0}^{1/2}\Sigma_{1}\Sigma_{0}^{1/2}-\epsilon^{2}\mathcal{I}\|$ is small.

Dropping the higher order term, the Wasserstein distance is approximately

$$\displaystyle W_{2}^{2}(p_{0},p_{1}) \displaystyle\approx\|\mu_{0}-\mu_{1}\|^{2}+\tr\!\left(\Sigma_{0}+\Sigma_{1}-2\epsilon\mathcal{I}\right.$$

$$\displaystyle\qquad\left.{}-\tfrac{1}{\epsilon}(\Sigma_{0}^{1/2}\Sigma_{1}\Sigma_{0}^{1/2}-\epsilon^{2}\mathcal{I})\right)$$

$$\displaystyle=\|\mu_{0}-\mu_{1}\|^{2}+\tr(\Sigma_{0}+\Sigma_{1}-\epsilon\mathcal{I})$$

$$\displaystyle\quad-\tfrac{1}{\epsilon}\tr(\Sigma_{0}^{1/2}\Sigma_{1}\Sigma_{0}^{1/2}).$$

Using the linear and cyclic properties of the trace, the last term is

$$\tr(\Sigma_{0}^{1/2}\Sigma_{1}\Sigma_{0}^{1/2})=\tr(\Sigma_{1}\Sigma_{0})=\tr(\Sigma_{0}\Sigma_{1}),$$

and the Wasserstein distance is approximately

$$\displaystyle W_{2}^{2}(p_{0},p_{1}) \displaystyle\approx\|\mu_{0}-\mu_{1}\|^{2}+\tr(\Sigma_{0}+\Sigma_{1}-\epsilon\mathcal{I}-\tfrac{1}{\epsilon}\Sigma_{0}\Sigma_{1})$$

$$\displaystyle=\|\mu_{0}-\mu_{1}\|^{2}+\tr(\Sigma_{0})-\epsilon k$$

$$\displaystyle\quad+\tr\!\left((\mathcal{I}-\tfrac{1}{\epsilon}\Sigma_{0})\Sigma_{1}\right).$$

Substituting the asymptotic posterior parameters $\mu_{1}=\hat{\theta}_{N}(D,\delta)$ and $\Sigma_{1}=N^{-1}F(\theta_{0},\delta)^{-1}$,

$$W_{2}^{2}(p(\theta),p(\theta\mid D,\delta))\approx\|\mu_{0}-\hat{\theta}_{N}(D,\delta)\|^{2}\\ +\tr(\Sigma_{0})-\epsilon k+N^{-1}\tr\!\left((\mathcal{I}-\tfrac{1}{\epsilon}\Sigma_{0})F(\theta_{0},\delta)^{-1}\right).$$

The first term is the only one with $D$-dependence. Taking the outer expectation over $D$ and using Eq. 3.1,

$$\displaystyle\mathbb{E}_{D\mid\theta_{0},\delta}\bigl[\|\mu_{0}-\hat{\theta}_{N}(D,\delta)\|^{2}\bigr]$$

$$\displaystyle\quad=\|\mu_{0}-\theta_{0}\|^{2}+N^{-1}\tr(F(\theta_{0},\delta)^{-1}),$$

of which the first piece does not depend on $\delta$ and the second is a design-dependent $O(N^{-1})$ contribution. Collecting all design-dependent contributions,

$$\mathbb{E}_{D\mid\theta_{0},\delta}\bigl[W_{2}^{2}(p(\theta),p(\theta\mid D,\delta))\bigr]\\ \approx N^{-1}\tr\!\left((2\mathcal{I}-\tfrac{1}{\epsilon}\Sigma_{0})F(\theta_{0},\delta)^{-1}\right)+\text{const}.$$

where “const” collects all terms that do not depend on $\delta$.

Let $\Sigma_{0}=2\epsilon\mathcal{I}+\epsilon B$ for some arbitrary positive semi-definite matrix $B$. This parameterization does not lose generality because for a given prior covariance $\Sigma_{0}$ and $\epsilon$, we can always solve for $B$ so that $\Sigma_{0}=2\epsilon\mathcal{I}+\epsilon B$ holds. Additionally, the result below is agnostic to the scale of $B$ as long as it does not depend on $N$. The above means that $2\mathcal{I}-\tfrac{1}{\epsilon}\Sigma_{0}=-B$. The expected Wasserstein distance is then approximately

$$\mathbb{E}_{D\mid\theta_{0},\delta}\bigl[W_{2}^{2}(p(\theta),p(\theta\mid D,\delta))\bigr]\\ \approx-N^{-1}\tr(BF(\theta_{0},\delta)^{-1})+\text{const}.$$

Since $B$ is positive semi-definite, we can always decompose it as $B=L^{T}L$ for some matrix $L$ (does not have to be triangular). By the cyclic property of the trace, the expected Wasserstein distance is approximately

$$\mathbb{E}_{D\mid\theta_{0},\delta}\bigl[W_{2}^{2}(p(\theta),p(\theta\mid D,\delta))\bigr]\\ \approx-N^{-1}\tr(LF(\theta_{0},\delta)^{-1}L^{T})+\text{const}.$$

The optimal design is then

$$\displaystyle\delta^{*} \displaystyle=\argmax_{\delta\in\mathcal{D}}U(\delta)$$

$$\displaystyle=\argmax_{\delta\in\mathcal{D}}\mathbb{E}_{D\mid\theta_{0},\delta}\bigl[N\cdot W_{2}^{2}(p(\theta),p(\theta\mid D,\delta))\bigr]$$

$$\displaystyle\approx\argmax_{\delta\in\mathcal{D}}-\tr(LF(\theta_{0},\delta)^{-1}L^{T})$$

$$\displaystyle=\argmin_{\delta\in\mathcal{D}}\tr(LF(\theta_{0},\delta)^{-1}L^{T}).$$

This is known as L-optimality (Pukelsheim, 1993). When $L$ is an arbitrary positive scalar $\alpha$ times the identity matrix, this reduces to A-optimality:

$$\displaystyle\delta^{*}_{A} \displaystyle=\argmin_{\delta\in\mathcal{D}}\alpha^{2}\tr(F(\theta_{0},\delta)^{-1})$$

$$\displaystyle=\argmin_{\delta\in\mathcal{D}}\tr(F(\theta_{0},\delta)^{-1}).$$

If $B$ is instead rank-1

$$B=\alpha^{2}\cdot c\cdot c^{T},$$

where $\alpha>0$ is an arbitrary positive scalar and $c$ is a unit vector, then setting $L=\alpha c^{T}$ reduces to C-optimality:

$$\displaystyle\delta^{*}_{C} \displaystyle=\argmin_{\delta\in\mathcal{D}}\alpha^{2}c^{T}F(\theta_{0},\delta)^{-1}c$$

$$\displaystyle=\argmin_{\delta\in\mathcal{D}}c^{T}F(\theta_{0},\delta)^{-1}c.$$

Therefore, L-, A- and C-optimality arise as the leading-order term of the expected approximate 2-Wasserstein distance between the prior and the BvM Gaussian posterior, under a Gaussian prior.

C-optimality also admits a predictive-distribution interpretation: applying the derived-quantity construction of Section 4 to the scalar $q=c^{T}\theta$ (the linear functional originally targeted by Elfving (1952)), it can be read as the optimal design for maximizing the expected dissimilarity between the prior predictive $p(q)$ and posterior predictive $p(q\mid D,\delta)$ of that quantity, with the same $c^{T}F(\theta_{0},\delta)^{-1}c$ objective emerging as the leading-order term.

## 8 Robustness to the modeler’s prior: E-optimality as robust C-optimality

The L-/C-/A-optimality derivation in Section 7 parametrizes the prior covariance as $\Sigma_{0}=2\epsilon\mathcal{I}+\epsilon B$, where $B=L^{T}L$ encodes the criterion’s weight matrix. C-optimality arises when $B$ is rank-1, so $B=\alpha^{2}\cdot c\cdot c^{T}$ for some unit vector $c$ and positive scalar $\alpha$, yielding the objective $c^{T}F(\theta_{0},\delta)^{-1}c$. The direction $c$ and scalar $\alpha$ are determined by the modeler’s prior.

A natural robust-design question arises when the designer does not know, or does not fully trust, the modeler’s choice of direction $c$. Suppose the modeler believes that only a single linear combination $c^{T}\theta$ matters, but the designer is uncertain about which combination. The designer may then seek a design that performs well in the worst case over plausible directions. If we assume that any direction $c$ with $\|c\|=1$ is possible, the robustified C-optimality objective becomes

$$\delta^{*}=\argmin_{\delta\in\mathcal{D}}\max_{\|c\|=1}c^{T}F(\theta_{0},\delta)^{-1}c.$$

By the Rayleigh quotient theorem, the inner maximum is the largest eigenvalue of $F(\theta_{0},\delta)^{-1}$:

$$\displaystyle\max_{\|c\|=1}c^{T}F(\theta_{0},\delta)^{-1}c \displaystyle=\lambda_{\max}(F(\theta_{0},\delta)^{-1})$$

$$\displaystyle=\frac{1}{\lambda_{\min}(F(\theta_{0},\delta))}.$$

The robust objective is therefore

$$\delta^{*}=\argmax_{\delta\in\mathcal{D}}\lambda_{\min}(F(\theta_{0},\delta)),$$

which is exactly E-optimality.

This derivation places E-optimality not as an independent Bayesian-geometric criterion, but as the robustification of C-optimality against uncertainty in the modeler’s prior direction. Where C-optimality assumes the modeler knows exactly which linear functional $c^{T}\theta$ is of interest, E-optimality assumes the designer guards against the worst-case choice of $c$, a connection known in the classical literature (Kiefer, 1974).

## 9 Designer’s prior

The objective $U(\delta)$ in Section 4 was written as an expectation under $p(D\mid\theta_{0},\delta)$, presupposing that the designer knows the true parameters $\theta_{0}$. In practice, the designer does not know $\theta_{0}$ but may have a prior distribution over it. Notably, this prior does not have to coincide with the modeler’s prior $p(\theta)$, which is used in Bayes’ rule to form the posterior *after* observing $D$. There are therefore two distinct prior distributions in play:

1.  The *modeler’s prior* $p(\theta)$, which encodes the modeler’s beliefs about $\theta$ before observing $D$, and is used in Bayes’ rule to form the posterior.

2.  The *designer’s prior* $p_{0}(\theta)$, which encodes the designer’s beliefs about plausible values of the unknown $\theta_{0}$ at design time, and is used to take an outer expectation over $\theta_{0}$ in the design objective.

Consider the following thought experiment to clarify the distinction. A teacher is designing a synthetic data experiment to teach a student about Bayesian inference. The teacher chooses a model and a set of parameters $\theta_{0}$ from which data will be generated. The teacher knows the student always picks some Gaussian prior $p(\theta)=\mathcal{N}(\mu_{0},\Sigma_{0})$. Using the methods in this paper, the teacher can design an experiment optimal for the student to learn about $\theta_{0}$ under that prior:

$$\delta^{*}=\argmax_{\delta\in\mathcal{D}}\mathbb{E}_{D\mid\theta_{0},\delta}\bigl[d(p(\theta),p(\theta\mid D,\delta))\bigr].$$

In this example, the teacher is the designer, the student is the modeler, $\theta_{0}$ is the true parameters from which data will be generated, and $p(\theta)$ is the modeler’s prior. The teacher knows $\theta_{0}$ but the student does not, and the teacher designs an experiment to maximize the expected learning of the student about $\theta_{0}$ under the student’s prior. The asymptotic derivations of Sections 5–7 all sit inside this asymmetric setup. Etzioni and Kadane (1993) refer to this as designing an experiment for another’s analysis.

In practice, the designer does not know the true parameters but may have a prior distribution over them (Pronzato and Walter, 1985; Chaloner and Verdinelli, 1995). Denote this by $p_{0}(\theta)$ and its prior predictive by $p_{0}(D\mid\delta)=\int p_{0}(\theta)\,p(D\mid\theta,\delta)\,\mathrm{d}\theta$. The designer then chooses

$$\displaystyle\delta^{*} \displaystyle=\argmax_{\delta\in\mathcal{D}}\mathbb{E}_{p_{0}(D\mid\delta)}\bigl[d(p(\theta),p(\theta\mid D,\delta))\bigr]$$

$$\displaystyle=\argmax_{\delta\in\mathcal{D}}\mathbb{E}_{\theta_{0}\sim p_{0}(\theta)}\bigl[\mathbb{E}_{D\mid\theta_{0},\delta}\bigl[d(p(\theta),$$

$$\displaystyle\qquad\qquad p(\theta\mid D,\delta))\bigr]\bigr].$$

For each sample of $\theta_{0}$ from $p_{0}(\theta)$, that sample is treated as the true parameters in the inner expectation.

The designer’s prior $p_{0}(\theta)$ may or may not coincide with the modeler’s prior $p(\theta)$. If the designer chooses to use the same prior that the designer thinks the modeler will use (e.g. because they are the same person) and if the dissimilarity is the KL divergence of the posterior relative to the prior, Eq. 9.1 recovers the classical EIG objective (Lindley, 1956; Bernardo, 1979; Chaloner and Verdinelli, 1995):

$$\displaystyle\delta^{*} \displaystyle=\argmax_{\delta\in\mathcal{D}}\mathbb{E}_{\theta_{0}\sim p(\theta)}$$

$$\displaystyle\qquad\bigl[\mathbb{E}_{D\mid\theta_{0},\delta}\bigl[\KL(p(\theta\mid D,\delta)\parallel p(\theta))\bigr]\bigr]$$

$$\displaystyle=\argmax_{\delta\in\mathcal{D}}\mathbb{E}_{D\mid\delta}\bigl[\KL(p(\theta\mid D,\delta)\parallel p(\theta))\bigr],$$

where $\mathbb{E}_{D\mid\delta}$ denotes expectation under the prior predictive $p(D\mid\delta)=\int p(\theta)\,p(D\mid\theta,\delta)\,\mathrm{d}\theta$. The asymptotic derivations in Sections 5–7 produce design-dependent objectives of the form $g(F(\theta_{0},\delta))$; under the designer’s prior these are averaged to $\mathbb{E}_{\theta_{0}\sim p_{0}(\theta)}[g(F(\theta_{0},\delta))]$, recovering the standard “Bayesian alphabetic” criteria of Chaloner and Verdinelli (1995).

Averaging over $\theta_{0}$ under a designer’s prior to handle this is a standard move in the robust- and Bayesian-design literature (Pronzato and Walter, 1985; Chaloner and Verdinelli, 1995), so there is no claim to novelty in this section. It is included for completeness and to clarify how the alphabetic criteria derived above interact with the designer’s prior as well as to highlight the distinction between the modeler’s and designer’s priors.

## 10 Conclusion

I have laid out five classical model-based optimal design criteria (D-, T-, L-, C-, and A-optimality) as the leading-order term, as $N\to\infty$, of five different expected (approximate) prior–posterior dissimilarities under a Gaussian prior and the BvM asymptotic posterior:

- the expected $\KL(\text{posterior}\parallel\text{prior})$ reproduces the classical D-optimality result of Stone (1959) and Chaloner and Verdinelli (1995);

- the expected $\KL(\text{prior}\parallel\text{posterior})$ gives T-optimality (the trace-of-FIM criterion) and its weighted-trace generalization;

- the expected first-order approximation of the squared 2-Wasserstein distance yields L-, C- and A-optimality.

While the D-optimality recovery is a classical result, the derivations of T-, L-, C-, and A-optimality from their respective expected dissimilarities are new. These recoveries place the five criteria as special cases of a single Bayesian-geometric template, each obtained by a different setting of the dissimilarity, prior parametrization, and approximation scheme. A sixth classical criterion, E-optimality, is recovered not as an independent expected-dissimilarity limit but as a min-max robustification of C-optimality against uncertainty in the modeler’s prior direction.

An extension relaxes the standard assumptions of the asymptotic setup. The assumption that the designer knows the true parameters $\theta_{0}$ is replaced by a designer’s prior $p_{0}(\theta)$ used to average over plausible $\theta_{0}$ at design time; this designer’s prior is conceptually distinct from the modeler’s prior $p(\theta)$ used for posterior inference, and when the two coincide and the dissimilarity is the KL divergence of the posterior relative to the prior, the resulting objective is the classical EIG. While no claim to novelty is made for this extension, it is included for completeness and to clarify how the alphabetic criteria interact with the designer’s prior as well as to highlight the distinction between the modeler’s and designer’s priors.

A few limitations and open directions are worth noting. First, the asymptotic approximations rely on $N$ being large enough for the BvM theorem to apply; at moderate $N$, the prior shape matters and the Gaussian posterior approximation can be less accurate, especially in nonlinear models with multi-modal posteriors. Second, the Bayesian formulation can be more computationally demanding than classical FIM-based design, since evaluating expected dissimilarities often calls for nested Monte Carlo or variational approximation; whether the Bayesian perspective also enables new computational tools is an interesting question. Third, the connection to Kiefer’s $\Phi_{p}$-family suggests asking whether other values of $p$ can be associated with natural dissimilarity functions. Fourth, the paper assumes identifiability and correct model specification, and extensions to locally non-identifiable or misspecified models would involve modified BvM limits, which we leave to future work. Finally, concrete numerical examples, comparing the finite-$N$ behavior of the Bayesian objectives to their asymptotic limits, would be valuable as a complement to the theoretical derivations.
