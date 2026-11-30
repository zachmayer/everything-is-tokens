---
url: https://arxiv.org/abs/2611.10464v1
published: 2026-11-07T04:27:40+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# Beyond Discrete Ancestry Groups: Distribution-Aware In-Context Learning for Cancer Outcome Prediction Across the Genetic Ancestry Continuum

Machine learning models for omics-based prediction of cancer outcomes are commonly built on aggregated data without distinguishing ancestry groups, or under an ancestry-discrete design, which partitions samples into ancestry groups and fits a separate model within each group. Recent evidence shows that this approach is inherently limited: predictive accuracy declines with genetic distance from the training samples, even within a single ancestry group, because the data distribution shifts continuously rather than only between predefined categories. In this paper, we propose distribution-aware in-context learning (DA-ICL) for ancestry-continuum modeling. Our method extends conventional ancestry-discrete modeling to ancestry-continuum modeling, capturing the nonstationary omics-endpoint relationship across the genetic continuum while enabling efficient modeling through an in-context learning foundation model. We provide theoretical analysis demonstrating the superiority of the ancestry-continuum over ancestry-discrete modeling, along with empirical results supporting the proposed framework. Source code is available at https://github.com/ai4pm/DA-ICL-Continuum.

## I Introduction

(a) ICL for ancestry-continuum modeling

(b) Distribution-aware context enhancement

Fig. 1: Distribution-aware ICL for the ancestry-continuum modeling.

Machine learning models are increasingly used to predict cancer-related risks and clinical outcomes from omics data. However, modeling without incorporating ancestral background often results in performance disparities across ancestry groups. This is fundamentally attributable to shifts in omics-feature distributions and in the relationships between omics features and phenotypes or clinical endpoints across populations with different ancestral backgrounds. A line of existing research [28, 23, 7, 10, 21, 35] has performed ancestry-discrete modeling, which divides samples into ancestry groups, such as African (AFR) and European (EUR) populations, and conducts group-based analysis or prediction using omics features and phenotype or clinical-endpoint labels within each ancestry group. Such ancestry-discrete modeling has achieved predictive success, often outperforming global modeling approaches that do not incorporate ancestry information.

However, a recent study [6] indicates that ancestry-discrete modeling is inherently limited. Using large biobanks, the authors of [6] quantified genomic prediction performance at the individual level and showed that accuracy decreases approximately linearly with genetic distance from the training set, even within groups traditionally labeled as the same ancestry. Although a subsequent study [32] disagrees on how strongly genetic distance predicts accuracy, both studies identify the fundamental limitations of relying on broad, categorical ancestry labels in omics-based prediction of diseases and phenotypes.

In this paper, we propose distribution-aware in-context learning (DA-ICL) to address omics-based prediction along an ancestry continuum. To construct the ancestry continuum, we project genotype data into a low-dimensional space using principal component analysis (PCA). Recent studies [22, 24, 15] have demonstrated that such low-dimensional genetic spaces can effectively capture ancestral disparities. Here we therefore perform omics-based modeling by incorporating continuous ancestry-genetic variables, aiming to capture the continuously shifting relationship between omics features and clinical-endpoint labels along the ancestry-genetic continuum.

Our proposed framework, illustrated in Figure 1, provides two natural components for ancestry-genetic continuum modeling. First, as shown in Figure 1(a), we apply a foundation model pretrained for in-context learning (ICL) to model the relationship between omics features and clinical endpoints at each ancestral point in the genetic continuum, using samples that are genetically close to that point. For each ancestral point, omics-endpoint data from local samples are used to construct a localized context. The ICL foundation model then adapts its prediction at inference time by conditioning on this context, enabling modeling along the genetic continuum without target-task parameter updates to the foundation model. Second, as shown in Figure 1(b), we propose distribution-aware context enhancement (DACE), which leverages informative samples across the entire ancestry-genetic continuum to augment the localized context for a target ancestral point. Specifically, DACE searches for samples that are similar to the nearby samples of the target ancestral point in terms of the distributional proximity of their omics features and endpoint labels, and incorporates them to construct a more informative context.

Our contributions can be summarized as follows:

- We propose DA-ICL to enable efficient modeling along the ancestry-genetic continuum without target-task parameter updates to the foundation model.

- We provide theoretical analysis showing that the Bayes-optimal ancestry-continuum classifier has error no greater than the Bayes-optimal ancestry-discrete classifier under the stated data-generating process.

- We substantiate DA-ICL using TabPFN [13] and conduct experiments with synthetic data and omics data from The Cancer Genome Atlas Program (TCGA). The empirical evaluations demonstrate task-dependent benefits of ancestry-genetic continuum modeling and DACE.

## II Related Work

Many large-scale omics studies, including TCGA, TARGET, and GTEx, which are available through the National Cancer Institute’s Genomic Data Commons (GDC) [11], exhibit substantial imbalance in ancestral representation. Individuals of European (EUR) ancestry comprise the dominant proportion of samples, e.g., 83.3% in TCGA, 69.7% in TARGET, and 85% in GTEx. Consequently, most existing machine-learning approaches for equitable omics-based prediction have been developed under a discrete-ancestry design.

A wide range of modeling approaches has been explored to mitigate ancestry bias in omics-based prediction under the ancestry-discrete modeling setting. Conventional tabular ML methods, such as elastic net [36], XGBoost [3], and random forest [12], are typically trained using samples from the target ancestry group to make predictions for that population. Transfer learning (TL) further leverages information from data-rich populations to improve prediction for underrepresented groups: a model is first pretrained using samples from data-rich ancestry groups and then fine-tuned on samples from the target data-disadvantaged ancestry group. Recent studies [30, 7, 9] have extensively explored TL pipelines in which machine-learning models, such as neural networks, are pretrained on data-rich ancestry data and subsequently fine-tuned for data-disadvantaged ancestry groups, showing promising results in improving predictive performance for underrepresented populations [9, 30, 7].

Recently, the Tabular Prior-Fitted Network (TabPFN) [13], a pretrained tabular foundation model, has demonstrated strong predictive performance and scalability relative to traditional tabular learning methods. TabPFN is trained on a large number of synthetic tasks using a transformer architecture [31], and it enables in-context learning by adapting predictions to the provided context at inference time. Several extensions [26, 34, 16] have since been proposed, including TabPFN-Wide [16], which has shown effectiveness in cancer risk prediction tasks using TCGA data. These developments highlight a shift from traditional model-optimization-based tabular methods toward in-context-learning-based foundation models for omics-based prediction tasks.

Recent work [6, 29, 4, 32] has discussed the inherent limitations of ancestry-discrete modeling, highlighting the need for ancestry-continuum modeling to advance precision medicine. However, existing approaches either originate from ancestry-discrete models, rather than directly characterizing the omics–clinical endpoint relationship for samples along the ancestry continuum, or rely on oversimplified statistical modeling assumptions for omics features and endpoints. In this paper, we propose DA-ICL, which incorporates a state-of-the-art tabular foundation model to directly model omics-endpoint relationships for each ancestry point along the continuum.

## III Data-generating process

We write $\left(\mathbf{X},\mathbf{Y}\right)$ to denote a pair consisting of omics features and clinical-endpoint labels, and write $p\left(\mathbf{x},\mathbf{y}\right)$ to denote the probability density function (pdf) from which a set of i.i.d. pairs $\mathcal{D}=\left\{\left(\mathbf{X}_{i},\mathbf{Y}_{i}\right)\right\}_{i=1}^{n}$ are generated. In addition, we use $\mathbf{S}$ to denote genetic ancestry variables, representing genetic features that characterize ancestral disparities. Similarly, we write $p\left(\mathbf{s}\right)$ to denote the pdf from which the i.i.d. sequence $\left\{\mathbf{S}_{i}\right\}_{i=1}^{n}$ is generated. Lastly, we use $\mathcal{X}$ and $\mathcal{S}$ to denote the omics-feature space and the ancestry-genetic space that support $p\left(\mathbf{x}\right)$ and $p\left(\mathbf{s}\right)$, respectively.

One can condition the omics-endpoint variables $\left(\mathbf{X},\mathbf{Y}\right)$ on the ancestry-genetic variable $\mathbf{S}$, resulting in $p\left(\mathbf{x},\mathbf{y}\mid\mathbf{s}\right)$, which indicates that the joint pdf of the omics-endpoint variables varies along $\mathbf{s}$. In a large body of literature (e.g., [30, 9, 14, 8]), the ancestry-genetic space $\mathcal{S}$ is divided into $C$ disjoint partitions $\{\mathcal{P}_{1},\cdots,\mathcal{P}_{C}\}$, such as European, African, and Asian ancestry groups. Using $c$ to denote the ancestry assignment, $p\left(\mathbf{x},\mathbf{y}\mid c\right),1\leq c\leq C$ then indicates that the distribution of the omics-endpoint variables varies across ancestry group $c$.

By the rules of probability, we have

$$\displaystyle p\left(\mathbf{x},\mathbf{y}\right) \displaystyle=\int_{\mathcal{S}}p\left(\mathbf{x},\mathbf{y}\mid\mathbf{s}\right)p(\mathbf{s})d\mathbf{s}$$

$$\displaystyle=\sum_{c=1}^{C}p\left(\mathbf{x},\mathbf{y}\mid c\right)P\left(\mathbf{S}\in\mathcal{P}_{c}\right),$$

which indicates the relationship between the joint pdf of $\left(\mathbf{X},\mathbf{Y}\right)$ and its conditional pdfs given the ancestry-genetic variable $\mathbf{s}$ and ancestry group variable $c$, respectively.

## IV Superiority of Ancestry-Continuum Modeling over Ancestry-Discrete Modeling

### IV-A Ancestry-Continuum vs. Ancestry-Discrete Probabilistic Modeling

Ancestry-discrete probabilistic modeling divides the observed triples of omics features, clinical-endpoint labels, and ancestry-genetic variables, $\mathcal{D}=\left\{\left(\mathbf{x}_{i},\mathbf{y}_{i},\mathbf{s}_{i}\right)\right\}_{i=1}^{n}$, into $C$ disjoint ancestry groups $\left\{\mathcal{D}_{c}\right\}_{c=1}^{C}$, according to the genetic distance between $\mathbf{s}_{i}$ and the centroid of $\mathcal{P}_{c}$ for $1\leq c\leq C$, where $\mathcal{D}=\bigcup_{c=1}^{C}\mathcal{D}_{c}$. The omics-based prediction task is then performed separately for each ancestry group using $\mathcal{D}_{c}$, resulting in models that approximate $p\left(\mathbf{y}\mid\mathbf{x},c\right)$ for $1\leq c\leq C$. As a result, the prediction for an omics feature vector $\mathbf{x}$ is made using $p\left(\mathbf{y}\mid\mathbf{x},c\right)$, depending on the ancestry group $c$ to which the corresponding ancestry-genetic variable $\mathbf{s}$ is assigned. Therefore, ancestry-discrete modeling makes group-specific but within-group homogeneous predictions for samples in the same ancestry partition.

Ancestry-continuum probabilistic modeling incorporates the continuous ancestry-genetic variable $\mathbf{s}$ into the modeling, rather than stratifying $\left(\mathbf{x},\mathbf{y}\right)$ by discrete ancestry groups. It models the relationship between the label variable $\mathbf{y}$ and the feature variable $\mathbf{x}$ across the ancestry-genetic space $\mathcal{S}$, and therefore approximates $p\left(\mathbf{y}\mid\mathbf{x},\mathbf{s}\right)$. Ancestry-continuum modeling makes predictions adapted to the ancestry-genetic variable $\mathbf{s}$ rather than to a discrete ancestry group $c$.

A study [27] has illustrated the empirical performance degradation of ancestry-discrete modeling for samples whose genetic features $\mathbf{s}$ are distant from the centroids of the ancestry partitions over $\mathcal{S}$. In Section IV-B, we provide a theoretical analysis characterizing the superiority of ancestry-continuum modeling over ancestry-discrete modeling.

### IV-B Superiority of Optimal Ancestry-Continuum Modeling over Ancestry-Discrete Modeling

Ancestry-continuum and ancestry-discrete modeling make predictions given $\left(\mathbf{x},\mathbf{s}\right)$ and $\left(\mathbf{x},c\right)$, respectively. Under the data-generating process (DGP) defined in Section III, this leads to the optimal classifiers

$$\displaystyle\hat{\mathbf{y}}_{\text{cont}} \displaystyle=\arg\max_{\mathbf{y}}p\left(\mathbf{y}\mid\mathbf{x},\mathbf{s}\right),$$

$$\displaystyle\hat{\mathbf{y}}_{\text{dis}} \displaystyle=\arg\max_{\mathbf{y}}p\left(\mathbf{y}\mid\mathbf{x},c\right),$$

for ancestry-continuum and ancestry-discrete modeling. Consequently, we have the following theorem.

###### Theorem 1.

Define a classification problem with joint distribution $\left(\mathbf{X},\mathbf{Y},\mathbf{S}\right)\sim p\left(\mathbf{x},\mathbf{y},\mathbf{s}\right)$, and let $\left\{\mathcal{P}_{1},\cdots,\mathcal{P}_{C}\right\}$ be $C$ disjoint ancestry partitions such that $\mathcal{S}=\bigcup_{c=1}^{C}\mathcal{P}_{c}$. Then, the optimal solutions of ancestry-continuum and ancestry-discrete modeling achieve error rates $\epsilon^{*}_{\text{cont}}$ and $\epsilon^{*}_{\text{dis}}$, respectively, where

$$\displaystyle\epsilon_{\text{cont}}^{*} \displaystyle=\int_{\mathcal{S}}\int_{\mathcal{X}}\left(1-p\left(\hat{\mathbf{y}}_{\text{cont}}\mid\mathbf{x},\mathbf{s}\right)\right)p\left(\mathbf{x}\mid\mathbf{s}\right)p\left(\mathbf{s}\right)d\mathbf{x}d\mathbf{s},$$

$$\displaystyle\epsilon_{\text{dis}}^{*} \displaystyle=\sum_{c=1}^{C}P\left(\mathbf{S}\in\mathcal{P}_{c}\right)\int_{\mathcal{X}}\left(1-p\left(\hat{\mathbf{y}}_{\text{dis}}\mid\mathbf{x},c\right)\right)p\left(\mathbf{x}\mid c\right)d\mathbf{x}.$$

In addition, given the Bayes error rate $\epsilon^{*}$, which denotes the lowest achievable error rate for the considered classification problem, we have $\epsilon^{*}=\epsilon^{*}_{\text{cont}}\leq\epsilon^{*}_{\text{dis}}.$

###### Proof.

Let $\mathbb{C}(\mathbf{s})$ denote the ancestry-group assignment of $\mathbf{s}$, i.e., $\mathbb{C}(\mathbf{s})=c$ if $\mathbf{s}\in\mathcal{P}_{c}$. The ancestry-discrete optimal classifier can then be written as $\hat{\mathbf{y}}_{\text{dis}}\left(\mathbf{x},\mathbb{C}(\mathbf{s})\right)$. Rewriting (3) over the continuous ancestry space $\mathcal{S}$ gives $\epsilon^{*}_{\text{dis}}=\int_{\mathcal{S}}\int_{\mathcal{X}}\left(1-p\left(\hat{\mathbf{y}}_{\text{dis}}\left(\mathbf{x},\mathbb{C}(\mathbf{s})\right)\mid\mathbf{x},\mathbf{s}\right)\right)p\left(\mathbf{x}\mid\mathbf{s}\right)p\left(\mathbf{s}\right)d\mathbf{x}d\mathbf{s}.$ Therefore,

$$\displaystyle\epsilon^{*}_{\text{dis}}-\epsilon^{*}_{\text{cont}} \displaystyle=\int_{\mathcal{S}}\int_{\mathcal{X}}\left[p\left(\hat{\mathbf{y}}_{\text{cont}}\mid\mathbf{x},\mathbf{s}\right)-p\left(\hat{\mathbf{y}}_{\text{dis}}\left(\mathbf{x},\mathbb{C}(\mathbf{s})\right)\mid\mathbf{x},\mathbf{s}\right)\right]$$

$$\displaystyle\qquad\times p\left(\mathbf{x}\mid\mathbf{s}\right)p\left(\mathbf{s}\right)d\mathbf{x}d\mathbf{s}.$$

Since $\hat{\mathbf{y}}_{\text{cont}}$ is the Bayes-optimal classification label given $\left(\mathbf{x},\mathbf{s}\right)$, we have $p\left(\hat{\mathbf{y}}_{\text{cont}}\mid\mathbf{x},\mathbf{s}\right)\geq p\left(\hat{\mathbf{y}}_{\text{dis}}\left(\mathbf{x},\mathbb{C}(\mathbf{s})\right)\mid\mathbf{x},\mathbf{s}\right)$ for all $\left(\mathbf{x},\mathbf{s}\right)$. Hence, $\epsilon^{*}=\epsilon^{*}_{\text{cont}}\leq\epsilon^{*}_{\text{dis}}.$ ∎

Theorem 1 follows from the fact that the optimal ancestry-continuum classifier accounts for variation in $\mathbf{s}$, whereas ancestry-discrete modeling discards within-group ancestry heterogeneity. As a result, ancestry-discrete modeling makes predictions based only on the discrete ancestry group $c$, which is generally suboptimal when the omics-endpoint relationship varies along the ancestry-genetic space. When Bayes-optimal classifiers are selected under both the ancestry-continuum and ancestry-stratified settings, the ancestry-continuum classifier achieves an error rate no greater than that of the ancestry-stratified classifier. This comparison concerns optimal classifiers under the stated data-generating process and does not guarantee that a finite-sample implementation of DA-ICL will outperform an ancestry-stratified model.

## V Distribution-Aware In-Context Learning for Ancestry-Continuum Modeling

Figure 1 illustrates our proposed method, distribution-aware in-context learning (DA-ICL), for ancestry-continuum modeling. Section V-A presents ancestry-continuum modeling using ICL. Section V-B presents distribution-aware context enhancement (DACE), which is proposed to address the sparse-context issue in ancestry-continuum modeling.

### V-A Efficient Ancestry-Continuum Modeling via ICL

ICL is a capability of transformer-based foundation models, popularized by large language models, that enables predictions to be generated from a context provided at inference time without target-task parameter updates to the foundation model. Figure 1(a) illustrates that ICL efficiently models along the ancestry continuum by constructing omics and clinical-endpoint contexts $\mathcal{C}$ that vary along the ancestry-genetic space and by making predictions for each target ancestry point $\mathbf{s}\in\mathcal{S}$.

The authors of [24] demonstrate that projecting genotype data into a low-dimensional space $\mathcal{S}$ using principal component analysis (PCA) can capture ancestral disparities. Herein, we posit that ancestry-continuum modeling is performed along the low-dimensional space $\mathcal{S}$ projected from the original genotype data using PCA.

Let $\mathcal{D}=\{(\mathbf{x}_{i},\mathbf{y}_{i})\}_{i=1}^{n}$ denote the full omics-endpoint dataset, where $\mathbf{x}_{i}$ is the omics feature vector and $\mathbf{y}_{i}$ is the corresponding clinical-endpoint label. For a target ancestral point $\mathbf{s}_{t}\in\mathcal{S}$, let $\mathcal{B}_{t}\subseteq\mathcal{S}$ denote its neighborhood in the ancestry-genetic space $\mathcal{S}$. The ICL context set is then constructed as the subset of samples whose ancestry points lie in $\mathcal{B}_{t}$: $\mathcal{C}_{t}=\{(\mathbf{x}_{i},y_{i})\in\mathcal{D}:\mathbf{s}_{i}\in\mathcal{B}_{t}\},$ where $|\mathcal{C}_{t}|=n_{t}$. In practice, $\mathcal{C}_{t}$ can be developed using a $k$-nearest-neighbor (KNN) search based on the proximity to $\mathbf{s}_{t}$ in the space of $\mathcal{S}$. The omics feature vector $\mathbf{x}_{t}$ associated with the target ancestral point $\mathbf{s}_{t}$ is treated as the query input $\mathcal{Q}_{t}$.

The context set $\mathcal{C}_{t}$ represents omics-endpoint pairs and, depending on the biological setting, may include omics features obtained from non-inherited molecular profiling, such as transcriptomics, or inherited omics, such as significant SNPs identified from GWAS, along with disease phenotypes or clinical outcomes. The omics features provided for $\mathcal{Q}_{t}$ at the target ancestral point are of the same type as those included in $\mathcal{C}_{t}$. Given $(\mathcal{C}_{t},\mathcal{Q}_{t})$, a pretrained foundation model, such as TabPFN [13], predicts the corresponding query label $\hat{\mathbf{y}}_{t}$, e.g., cancer status or clinical outcome, without target-task parameter updates. $\hat{\mathbf{y}}_{t}$ is then treated as the classification prediction for the target omics-ancestry pair $\left(\mathbf{x}_{t},\mathbf{s}_{t}\right)$.

### V-B Distribution-Aware Context Enhancement (DACE)

This section introduces an approach to enhance the context $\mathcal{C}_{t}$ for a target ancestry point $\mathbf{s}_{t}$ by leveraging informative examples from $\mathcal{D}\setminus\mathcal{C}_{t}$. $\mathcal{D}\setminus\mathcal{C}_{t}$ consists of omics-feature and clinical-endpoint pairs that are not included in $\mathcal{C}_{t}$ because their corresponding genetic ancestry points are distant from $\mathbf{s}_{t}$.

Our approach is inspired by the nonparametric $f$-divergence estimation method proposed in [1] and subsequently extended to a range of applications in [20, 19, 17, 18]. We use $p_{t}\left(\mathbf{x},\mathbf{y}\mid\mathcal{B}_{t}\right)$ and $p_{\text{all}\setminus t}\left(\mathbf{x},\mathbf{y}\mid\mathcal{S}\setminus\mathcal{B}_{t}\right)$ to denote the pdfs from which samples in $\mathcal{C}_{t}$ and $\mathcal{D}\setminus\mathcal{C}_{t}$ are i.i.d. generated, respectively. Figure 1(b) illustrates DACE, which leverages samples from $\mathcal{D}\setminus\mathcal{C}_{t}$ that are close to $\mathcal{C}_{t}$ in terms of distributional proximity, measured by $f$-divergence.

#### $f$-divergence estimation

Theorem 1 in [1] states that the $f$-divergence first proposed in [5] to characterize the distance between two pdfs, e.g., $p_{t}\left(\mathbf{x},\mathbf{y}\mid\mathcal{B}_{t}\right)$ and $p_{\text{all}\setminus t}\left(\mathbf{x},\mathbf{y}\mid\mathcal{S}\setminus\mathcal{B}_{t}\right)$, can be estimated by first constructing a minimum spanning tree (MST) over their two realization sets, $\mathcal{C}_{t}$ and $\mathcal{D}\setminus\mathcal{C}_{t}$, and then counting the number of cut edges that connect points across the two datasets. The proportion of such cut edges among the total number of edges provides an approximation of $1-D_{f}\left(p_{t}\,\|\,p_{\text{all}\setminus t}\right)$, where $D_{f}$ denotes the $f$-divergence between two pdfs. Under this setting,

$$\lim_{n\to\infty}\left(1-\#\text{cut-edge}\times\frac{n}{2n_{t}n_{\text{all}\setminus t}}\right)=D_{f}\left(p_{t}\,\|\,p_{\text{all}\setminus t}\right),$$

as demonstrated in [1] for a chosen $f$-function, where $n=|\mathcal{D}|$, $n_{t}=|\mathcal{C}_{t}|$, and $n_{\text{all}\setminus t}=|\mathcal{D}\setminus\mathcal{C}_{t}|$.

#### Distribution-aware context enhancement (DACE)

Box V-B illustrates DACE, which constructs a subset $\mathcal{C}_{t}^{\prime}\subseteq\mathcal{D}\setminus\mathcal{C}_{t}$ that is distributionally close to $\mathcal{C}_{t}$. The samples in $\mathcal{C}_{t}^{\prime}$ are then combined with the original context $\mathcal{C}_{t}$, due to their distributional similarity, to enrich the context for ICL. This design is motivated by $D_{f}$ estimation in Section V-B(a), where samples lying on cut edges connect $\mathcal{C}_{t}$ and $\mathcal{D}\setminus\mathcal{C}_{t}$ in regions of high distributional similarity and thus contribute most to reducing the divergence $D_{f}\left(p_{t}\,\|\,p_{\text{all}\setminus t}\right)$.

## VI Experimental results

We perform experiments using synthetic data and BRCA, KIRC, and UCEC datasets from The Cancer Genome Atlas Program (TCGA) [33]. These experiments evaluate two questions: (1) whether modeling over the ancestry-continuum improves predictive performance compared with ancestry-discrete modeling, and (2) whether incorporating DACE into ICL further enhances modeling over the ancestry-continuum.

### VI-A Data description

#### DGP for synthetic data

The ancestry-genetic variable is a two-dimensional coordinate $\mathbf{S}=\left(S_{0},S_{1}\right)\in\left[0,1\right]^{2}$, generated as a mixture of *clustered* and *admixed* ancestry samples.

Clustered samples (65%): A cluster label is drawn uniformly at random, $c\sim\text{Uniform}\left\{1,2,3\right\}$, and the ancestry-genetic coordinate is placed at the corresponding centroid with isotropic Gaussian noise: $\mathbf{S}=\boldsymbol{\mu}_{c}+\boldsymbol{\epsilon},\quad\boldsymbol{\epsilon}\sim\mathcal{N}\!\left(\mathbf{0},\,0.055^{2}\,\mathbf{I}_{2}\right),$ where the three ancestry centroids are $\boldsymbol{\mu}_{1}=\left(0.15,\,0.20\right)$, $\boldsymbol{\mu}_{2}=\left(0.85,\,0.25\right)$, and $\boldsymbol{\mu}_{3}=\left(0.50,\,0.85\right)$.

Admixed samples (35%): An anchor pair is chosen uniformly from the set of centroid pairs, $\left(\boldsymbol{\mu}_{i},\,\boldsymbol{\mu}_{j}\right)\sim\left\{\left(\boldsymbol{\mu}_{1},\boldsymbol{\mu}_{2}\right),\;\left(\boldsymbol{\mu}_{1},\boldsymbol{\mu}_{3}\right),\;\left(\boldsymbol{\mu}_{2},\boldsymbol{\mu}_{3}\right)\right\}$, and an interpolation weight is sampled as $T\sim\text{Beta}\left(1.4,\,1.4\right)$. The ancestry-genetic coordinate is then $\mathbf{S}=\left(1-T\right)\,\boldsymbol{\mu}_{i}+T\,\boldsymbol{\mu}_{j}+\boldsymbol{\epsilon},\quad\boldsymbol{\epsilon}\sim\mathcal{N}\!\left(\mathbf{0},\,0.035^{2}\,\mathbf{I}_{2}\right).$ All coordinates are clipped to the unit square. The resulting ancestry-genetic distribution thus consists of three noisy clusters connected by admixed samples along the lines joining each pair of clusters.

The omics feature vector $\mathbf{X}=\left(X_{0},\,X_{1}\right)$ is generated independently of the ancestry-genetic variable $\mathbf{S}$ as $\mathbf{X}\sim\text{Uniform}\!\left(\left[-1,1\right]^{2}\right)$. Thus, ancestry does not affect the marginal distribution of $\mathbf{X}$; instead, it determines the decision boundary used to generate a label variable $Y\in\{0,1\}$ .

The baseline decision boundary is the diagonal $X_{1}=X_{0}$, whose unit normal vector is $\mathbf{n}_{0}=\left(-1,\,1\right)/\sqrt{2}$. The first ancestry coordinate $S_{0}$ controls the rotation of this boundary, $\theta\!\left(S_{0}\right)=r\left(S_{0}-0.5\right)$, where $r$ is the rotation-degree parameter, and the second coordinate $S_{1}$ controls the boundary offset, $b\!\left(S_{1}\right)=o\left(S_{1}-0.5\right)$, where $o$ is the offset-degree parameter. Let $\mathbf{n}\!\left(S_{0}\right)=\mathbf{R}_{\theta(S_{0})}\,\mathbf{n}_{0}$ be the rotated normal vector, where $\mathbf{R}_{\theta}=\begin{bmatrix}\cos{\theta}&-\sin{\theta}\\ \sin{\theta}&\cos{\theta}\end{bmatrix}$ denotes the $2\!\times\!2$ rotation matrix. The signed margin is then $m\!\left(\mathbf{X},\,\mathbf{S}\right)=\mathbf{X}^{\top}\mathbf{n}\!\left(S_{0}\right)-b\!\left(S_{1}\right).$ The clinical-endpoint label is sampled as $Y\sim\text{Bernoulli}\!\left(\sigma\!\left(8\,m\!\left(\mathbf{X},\,\mathbf{S}\right)\right)\right),$ where $\sigma(z)$ represents a sigmoid function. In summary, the ancestry-genetic variables $S_{0}$ and $S_{1}$ determine how the diagonal decision boundary is rotated and shifted, respectively, before the binary label is sampled. Additionally, the parameters $r$ and $o$ control the rotation and shifting degree for $S_{0}$ and $S_{1}$ on the baseline decision boundary, and $r=0$ and $o=0$ indicates no impact of the ancestry-genetic variables on the label-generating process.

#### BRCA, KIRC and UCEC from TCGA

We use three cancer types from TCGA: breast invasive carcinoma (BRCA, $n\approx 900$), kidney renal clear cell carcinoma (KIRC, $n\approx 380$), and uterine corpus endometrial carcinoma (UCEC, $n\approx 408$). For each cancer type, three omics modalities—mRNA expression, microRNA expression, and DNA methylation—are paired with two clinical endpoints: overall survival (OS) and progression-free interval (PFI), yielding classification tasks to predict whether OS and PFI are shorter than 2 years. A positive label denotes an observed OS or PFI event before day 730. A negative label requires the patient to be observed event-free through at least day 730; patients censored before day 730 and patients with missing required data are excluded. This results in 18 TCGA tasks. The eligible positive/total counts for (mRNA, miRNA, methylation) were BRCA OS: (397/965, 391/938, 347/881), BRCA PFI: (397/947, 392/922, 345/860); KIRC OS: (82/405, 78/377, 81/404), KIRC PFI: (102/377, 96/349, 100/376); UCEC OS: (166/438, 165/432, 160/417), and UCEC PFI: (162/401, 160/395, 156/382). We use omics PCA100 for prediction, genotype PCA30 to construct the ancestry-genetic space $\mathcal{S}$, and an omics autoencoder embedding (AE20) for DACE. These unsupervised transformations were fitted once on the available cohort-wide measurements without outcome labels and reused across partitions.

Fig. 2: AUROCs of ancestry-discrete, oracle ancestry-continuum, and empirical ancestry-continuum modeling on synthetic data with increasing offset degree $o$ and rotation degree $r$, respectively. Setting both $o$ and $r$ to 0 indicates that the relationship between $y$ and $\mathbf{x}$ does not vary across $\mathbf{s}$.

Fig. 3: Performance of ancestry-discrete, oracle ancestry-continuum, and empirical ancestry-continuum modeling on synthetic data as a function of the distance between the ancestry-genetic variable $\mathbf{s}$ and its nearest ancestry-group centroid $\boldsymbol{\mu}\in\{\boldsymbol{\mu}_{1},\boldsymbol{\mu}_{2},\boldsymbol{\mu}_{3}\}$. Higher AUROC and lower negative log-likelihood (NLL) indicate better performance.

### VI-B Experiments with synthetic data

We generate 1,000 training and 600 test samples using the DGP defined in Section VI-A. To empirically evaluate Theorem 1, we construct logistic regression models under three approaches: (1) *ancestry-discrete modeling*, which partitions the training set into $C$ disjoint ancestry groups $\{\mathcal{P}_{1},\dots,\mathcal{P}_{C}\}$ and fits a separate model for each group (in the synthetic setting, $C=3$); (2) *oracle ancestry-continuum modeling*, which, for each test sample with ancestry-genetic feature $\mathbf{s}$, repeatedly draws 100 samples $(\mathbf{X},Y)$ from $p(\mathbf{x},y\mid\mathbf{s})$ and trains a model on them; and (3) *empirical ancestry-continuum modeling*, which, for each test sample with ancestry-genetic feature $\mathbf{s}$, trains a model on the 100 training samples whose ancestry-genetic features are closest to $\mathbf{s}$. The synthetic experiments do not evaluate DA-ICL, as their purpose is to independently assess the benefit of shifting from ancestry-discrete modeling to ancestry-continuum modeling, thereby supporting Theorem 1.

We perform the three modeling approaches under the same DGP 30 times. Figure 2 presents the AUROC as functions of the rotation-degree and offset-degree parameters, $r$ and $o$, which control the extent to which $p(\mathbf{y}\mid\mathbf{x},\mathbf{s})$ varies over $\mathbf{s}$. Both *oracle ancestry-continuum modeling* and *empirical ancestry-continuum modeling* improve relative to ancestry-discrete modeling as $r$ and $o$ increase, achieving substantially higher AUROC than ancestry-discrete modeling at large values of $r$ and $o$. This is because ancestry-discrete modeling fails to capture the varying omics-endpoint relationship within an ancestry group.

In addition, Figure 3 presents the performance of the three approaches as a function of the distance between the ancestry-genetic variable $\mathbf{s}$ and the centroid $\boldsymbol{\mu}\in\{\boldsymbol{\mu}_{1},\boldsymbol{\mu}_{2},\boldsymbol{\mu}_{3}\}$ of the ancestry group to which $\mathbf{s}$ belongs. Ancestry-discrete modeling exhibits performance degradation as the distance from the centroid increases, whereas the two ancestry-continuum approaches maintain stable performance across the range of genetic distances. This is consistent with the observation in [6], which quantified performance degradation of polygenic scores as a function of genetic distance using the UK Biobank [2].

Fig. 4: Run-level AUROC distributions of DA-ICL for ancestry-continuum modeling and conventional tabular methods for ancestry-discrete modeling across 18 TCGA tasks, evaluated on AFR test samples. The center line denotes the median, box edges indicate the first and third quartiles, whiskers indicate the non-outlier range, and individual points represent outliers.

|  | KIRC-OS-mRNA | KIRC-PFI-mRNA | UCEC-OS-mRNA | UCEC-PFI-mRNA | BRCA-OS-mRNA | BRCA-PFI-mRNA | KIRC-OS-miRNA | KIRC-PFI-miRNA | UCEC-OS-miRNA | UCEC-PFI-miRNA | BRCA-OS-miRNA | BRCA-PFI-miRNA | KIRC-OS-Meth | KIRC-PFI-Meth | UCEC-OS-Meth | UCEC-PFI-Meth | BRCA-OS-Meth | BRCA-PFI-Meth |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DA-ICL vs EN | ✓ [2pt]$<$​0.001 | ✓ [2pt]$<$​0.001 | – [2pt]0.829 | – [2pt]0.461 | – [2pt]0.059 | $\times$ [2pt]0.034 | ✓ [2pt]$<$​0.001 | ✓ [2pt]$<$​0.001 | ✓ [2pt]$<$​0.001 | ✓ [2pt]$<$​0.001 | – [2pt]0.746 | – [2pt]0.089 | – [2pt]0.502 | – [2pt]0.400 | ✓ [2pt]$<$​0.001 | – [2pt]0.428 | ✓ [2pt]$<$​0.001 | ✓ [2pt]0.011 |
| DA-ICL vs RF | ✓ [2pt]0.004 | – [2pt]0.088 | $\times$ [2pt]0.021 | – [2pt]0.187 | $\times$ [2pt]0.005 | $\times$ [2pt]0.013 | ✓ [2pt]$<$​0.001 | ✓ [2pt]$<$​0.001 | ✓ [2pt]0.008 | ✓ [2pt]$<$​0.001 | ✓ [2pt]0.036 | – [2pt]0.074 | – [2pt]0.938 | – [2pt]0.495 | ✓ [2pt]0.002 | – [2pt]0.187 | ✓ [2pt]0.001 | ✓ [2pt]0.007 |
| DA-ICL vs XGB | ✓ [2pt]0.001 | – [2pt]0.063 | $\times$ [2pt]0.026 | – [2pt]0.335 | – [2pt]0.877 | – [2pt]0.332 | ✓ [2pt]$<$​0.001 | ✓ [2pt]$<$​0.001 | ✓ [2pt]0.030 | ✓ [2pt]$<$​0.001 | ✓ [2pt]$<$​0.001 | ✓ [2pt]$<$​0.001 | – [2pt]0.821 | – [2pt]0.328 | ✓ [2pt]$<$​0.001 | – [2pt]0.185 | ✓ [2pt]$<$​0.001 | ✓ [2pt]$<$​0.001 |

TABLE I: Paired $t$-test results comparing DA-ICL with conventional tabular baselines under ancestry-discrete modeling for the AFR group. A ✓ indicates that DA-ICL significantly outperforms the baseline at $p<0.05$; $\times$ indicates significant underperformance; – indicates no significant difference.

### VI-C Experiments with real-world data

Conventional ancestry-continuum modeling requires fitting a local model for every query. DA-ICL instead conditions TabPFN 2.6 [25], a pretrained ICL model [13], on a query-specific context. All ICL experiments use 32 estimators and softmax temperature 0.9, fixed across tasks and runs.

For each of 30 seeds, patients are randomly divided into three folds; fold 0 is held out and the other two form the development pool. We report performance for AFR patients in fold 0. Conventional baselines use an internal development subset for hyperparameter selection, whereas the TabPFN settings are not selected using validation outcomes.

ICL-Discrete uses all AFR development patients. ICL-Continuum uses the $K=100$ nearest patients from the combined White and AFR development pool in Euclidean genotype-PCA30 space. DA-ICL-Continuum starts from the same KNN100 context and searches its complement in AE20 space. Within each outcome class, a separate MST is constructed and candidates incident to edges crossing into the KNN context are added. Labels define the strata but are not distance coordinates. TabPFN then uses the selected patients’ omics-PCA100 features and labels to predict the query’s omics-PCA100 features. Test patients are excluded from contexts and candidate pools; their outcomes are used only for evaluation, never for neighbor selection, DACE, fitting, or tuning. Baselines comprise ancestry-discrete elastic net, XGBoost, and random forest, plus ICL without DACE under discrete and continuum settings.

We first compare ancestry-continuum modeling using DA-ICL, evaluated on samples from the African (AFR) group, against random forest, elastic net, and XGBoost models developed under the ancestry-discrete modeling setting. Figure 4 shows that DA-ICL achieves the highest median AUROC on 11 of the 18 tabular omics-based tasks from TCGA when evaluated on AFR samples. In addition, we conduct paired $t$-tests between continuum modeling using DA-ICL and ancestry-discrete modeling using the three conventional tabular methods. Table I indicates that DA-ICL achieves significantly better results in at least 9 tasks, although the results vary by task and baseline.

Next, we compare ICL without DACE under ancestry-discrete modeling, ICL without DACE under ancestry-continuum modeling, and DA-ICL under ancestry-continuum modeling. Table II shows that DA-ICL under ancestry-continuum modeling achieves the highest mean AUROC on 10 out of 18 tasks, while ICL without DACE under ancestry-discrete modeling achieves the highest mean AUROC on 6 tasks. ICL without DACE under ancestry-continuum modeling achieves the highest mean AUROC on 2 of the 18 tasks, suggesting that a neighborhood-only context may be insufficient for some tasks. These results indicate that, for some real-world omics-based prediction tasks, constructing contexts using only samples near each target ancestry point in the genetic space may be insufficient to characterize the relationship between omics features and endpoint labels. DACE enriches the local context and yields the highest mean AUROC in a majority, but not all, of the evaluated tasks.

|  | KIRC-OS-mRNA | KIRC-PFI-mRNA | UCEC-OS-mRNA | UCEC-PFI-mRNA | BRCA-OS-mRNA | BRCA-PFI-mRNA | KIRC-OS-miRNA | KIRC-PFI-miRNA | UCEC-OS-miRNA | UCEC-PFI-miRNA | BRCA-OS-miRNA | BRCA-PFI-miRNA | KIRC-OS-Meth | KIRC-PFI-Meth | UCEC-OS-Meth | UCEC-PFI-Meth | BRCA-OS-Meth | BRCA-PFI-Meth |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ICL-Discrete | $0.68\pm 0.09$ | $0.66\pm 0.10$ | $\mathbf{0.69}\pm 0.08$ | $\mathbf{0.68}\pm 0.09$ | $\mathbf{0.67}\pm 0.05$ | $0.66\pm 0.05$ | $0.59\pm 0.13$ | $0.51\pm 0.15$ | $0.63\pm 0.08$ | $0.64\pm 0.09$ | $0.73\pm 0.05$ | $0.73\pm 0.05$ | $\mathbf{0.82}\pm 0.08$ | $\mathbf{0.76}\pm 0.10$ | $0.64\pm 0.07$ | $\mathbf{0.64}\pm 0.08$ | $0.71\pm 0.06$ | $0.69\pm 0.06$ |
| ICL-Continuum | $0.71\pm 0.13$ | $0.61\pm 0.15$ | $0.65\pm 0.09$ | $0.66\pm 0.09$ | $0.66\pm 0.05$ | $\mathbf{0.67}\pm 0.05$ | $0.70\pm 0.14$ | $0.61\pm 0.19$ | $0.66\pm 0.09$ | $\mathbf{0.70}\pm 0.08$ | $0.70\pm 0.06$ | $0.71\pm 0.05$ | $0.71\pm 0.13$ | $0.61\pm 0.10$ | $0.59\pm 0.08$ | $0.59\pm 0.07$ | $0.70\pm 0.06$ | $0.70\pm 0.07$ |
| DA-ICL-Cont. | $\mathbf{0.73}\pm 0.11$ | $\mathbf{0.68}\pm 0.11$ | $0.62\pm 0.11$ | $0.65\pm 0.09$ | $0.63\pm 0.05$ | $0.63\pm 0.05$ | $\mathbf{0.73}\pm 0.13$ | $\mathbf{0.66}\pm 0.13$ | $\mathbf{0.67}\pm 0.09$ | $0.69\pm 0.09$ | $\mathbf{0.73}\pm 0.05$ | $\mathbf{0.74}\pm 0.05$ | $0.80\pm 0.12$ | $0.73\pm 0.11$ | $\mathbf{0.67}\pm 0.07$ | $0.64\pm 0.10$ | $\mathbf{0.72}\pm 0.06$ | $\mathbf{0.72}\pm 0.06$ |

TABLE II: AUROC (mean $\pm$ std) over 30 runs on 18 TCGA tasks for AFR test patients. ICL-Discrete uses all AFR development patients; ICL-Continuum uses query-specific KNN100 contexts from White and AFR development patients; DA-ICL-Cont. adds DACE-selected patients to these contexts. Bold indicates the highest mean AUROC per task.

Fig. 5: Negative log-likelihoods (NLLs; top) and AUROCs (bottom) of DA-ICL under the ancestry-continuum setting and XGBoost under the ancestry-discrete setting. DA-ICL maintains relatively stable performance with increasing genetic distance, whereas XGBoost degrades more rapidly, with increasing NLL and decreasing AUROC.

Lastly, we compare XGBoost under the ancestry-discrete setting against DA-ICL under the ancestry-continuum setting as a function of genetic distance to the centroid of the AFR samples, using test samples from the AFR group. We divide the genetic distances from the test samples to the AFR centroid into ten bins, and evaluate AUROC and NLL within each bin across 30 runs. Figure 5 shows that DA-ICL under ancestry-continuum modeling exhibits a slower trend of performance degradation with increasing genetic distance for both NLL and AUROC.

## VII Conclusion

We present DA-ICL for ancestry-continuum modeling. We show theoretically that the Bayes-optimal ancestry-continuum classifier has error no greater than the Bayes-optimal ancestry-discrete classifier under the stated data-generating process. DA-ICL enables omics-based prediction at each ancestral point without target-task parameter updates to the foundation model and uses distribution-aware context enhancement to enrich local contexts. In the TCGA evaluation, DA-ICL achieves the highest mean AUROC in 10 of 18 tasks, indicating task-dependent empirical benefits while preserving the efficiency of in-context learning.

## Acknowledgment

This work was supported by the US National Cancer Institute grant R01CA262296.
