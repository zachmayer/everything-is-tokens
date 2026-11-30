---
url: https://arxiv.org/abs/2611.35070v1
published: 2026-11-25T16:51:27+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# The Geometry of Multiclass Classification: From Primal-Dual Probability Coordinates to Euclidean Realization

Multiclass classification associates each input with a categorical prediction and compares that prediction with a target label. Existing work on its geometry has concentrated on learned features, classifier weights, and the conditions under which a simplex equiangular tight frame (ETF) appears, notably in neural collapse. We study a complementary question: what geometry is already specified by the conventional one-hot, softmax, cross-entropy formulation, and how does it lead toward a Euclidean realization? We first develop probability distributions and relative logits as two coupled descriptions of the categorical model. Negative entropy and log-sum-exp are Legendre-dual convex potentials, and the cross-entropy objective is the KL divergence from a one-hot target to a prediction, equivalently a Fenchel–Young gap. To distinguish the geometric roles of direction and magnitude, we further analyze these coordinates through an angular–radial decomposition, after centering the logits to remove the common-shift redundancy of softmax. In centered logit coordinates, direction determines the pattern of relative log-odds and the class decision, while radius controls their magnitude and the concentration of the prediction. To investigate this geometry, we combine two complementary explanatory paths. The geometric path uses class-permutation symmetry to identify a barycenter-to-vertex probability segment whose inverse-softmax image is a canonical logit ray. The optimization path proves that cross-entropy uniquely selects this ray at every prescribed positive Euclidean logit radius. Their common origin in class symmetry yields a canonical equiangular configuration, which is recognized as a simplex ETF once Euclidean angles are measured. Finally, for a bias-free head, we characterize how logit directions and angular margins relate to feature geometry, and why balanced minimum-norm factorization, rather than logit geometry alone, produces aligned feature and classifier ETFs. Beyond recovering the known simplex configuration, the construction separates three levels of implication: the geometry specified by categorical supervision and class symmetry, the geometry conditionally selected by cross-entropy, and the geometry realized through Euclidean features and classifier weights. Making the relations and limits of implication between these levels explicit shows which properties of neural-collapse-type configurations are inherent to classification, which depend on the loss and a prescribed radius, and which require additional assumptions on the representation. The framework makes no claim about the convergence of neural-network training.

## 1 Introduction

In a $k$-class problem the label of an observation is a one-hot distribution, the classifier predicts another categorical distribution, and cross-entropy compares the two. A neural implementation, however, first produces real scores (logits) from learned Euclidean features and only then converts them into probabilities. Even before any question of training arises, this pipeline involves three different geometric objects: a simplex of distributions, a space of relative scores, and a feature space equipped with vectors and inner products.

### 1.1 The geometric framework

We organize the investigation around three geometric levels, each with its own objects and its own notion of comparison: (i) the *probability geometry* of the categorical model, in which one-hot targets and predicted distributions lie on the simplex and are compared through the KL divergence; (ii) the *Legendre-dual logit geometry*, in which the same interior distributions are described by relative scores, or natural coordinates; and (iii) the *Euclidean realization geometry* of learned features and classifier weights, which generate those scores. This three-level organization is the framework we adopt to state the problem. It is not a theorem, and none of the individual spaces is new.

The first two levels are coupled through convex duality. A probability $p$ and a centered logit vector $z$ are two coordinate descriptions of the same interior categorical distribution, and the convex duality between negative Shannon entropy and log-sum-exp governs their relationship. A target label, which may lie on the boundary, is compared with the prediction through a single divergence that can be written from either side of this duality.

The third level is connected to the others in a different way. Features $h\in\mathbb{R}^{d}$ and classifier weights $W$ generate centered logits through $\Pi Wh$, where $\Pi$ is the centering projector (introduced in Section 2). This is a linear map chosen or learned by a model, not a second convex-dual coordinate change. It may have a kernel, distort angles, or fail to reach some logit directions. Our direction of explanation therefore runs from categorical supervision and its dual coordinates toward the additional conditions under which a corresponding Euclidean configuration can be realized. Understanding the geometry of classification thus requires examining the relations between the levels, and not only the objects within each.

The first two levels rest on established information-geometric foundations. The categorical simplex carries mixture coordinates, exponential-family natural coordinates, and the Fisher–Rao metric; negative Shannon entropy generates the KL divergence as a Bregman divergence, log-sum-exp is its convex conjugate, and softmax is the gradient map between them [2, 9]. Fenchel–Young losses make the resulting target–prediction gap explicit [3], and centered log-ratio coordinates from compositional data analysis likewise remove the unobservable common scale of a positive vector [1]. Aitchison geometry, Fisher–Rao geometry, and KL/Bregman divergence are nevertheless distinct metric or divergence structures on the same simplex, and our analysis does not identify them. We take these statements as established starting points and use them to build a single geometric interpretation, rather than treating KL, likelihood, and convex duality as competing explanations. The detailed construction is given in Section 2.

### 1.2 Related Work and Positioning

Neural collapse is an important motivation for this work. Papyan, Han, and Donoho [10] documented neural collapse (class-mean collapse, equiangular class means, aligned classifier weights, and the nearest-center decision rule) near the terminal phase of training, and gave a coding-theoretic rationale for the simplex structure.

A substantial theoretical literature has since derived simplex configurations from optimization models. Lu and Steinerberger [7] obtained simplex configurations for a constrained cross-entropy variational problem. Zhu et al. [13] analyzed regularized unconstrained-feature models, Thrampoulidis et al. [11] related label encodings to learned factors through a singular-value perspective, including imbalanced settings, and Hong and Ling [5] studied further imbalanced cross-entropy models. These results are derived for explicitly stated optimization models: the configurations obtained depend on the constraints or regularization imposed, on the model adopted for the features, and, in the imbalanced settings, on the class distribution. The relationship between labels and learned geometry has therefore been investigated extensively.

Angular-margin methods such as SphereFace [6] and ArcFace [4] deliberately modify the loss; we analyze directions and radial scales in ordinary softmax–CE without modification. Attraction–repulsion interpretations also appear in the neural-collapse literature [12]. Massion, Makhlouf, and Massart [8] study encoding and centering in MSE-based feature models; their results bear on the realization question but differ from the categorical cross-entropy construction developed here.

These studies establish important properties of learned representations, constrained optimization problems, and their simplex configurations. Our investigation takes a complementary direction: it constructs the geometric relationships specified by the classification formulation, beginning with targets and predictions, before examining how canonical configurations can be realized in Euclidean feature space. We therefore do not assume a simplex configuration in order to derive it again; we construct the relationships step by step and identify the simplex ETF when it appears in the argument. What we seek is an integrated, constructive geometric account, together with an explicit separation of what is implied at each level.

### 1.3 Research Questions and Contributions

The shared notation can hide the differences. A class label is a vertex of the probability simplex, but regarding that vertex as a vector in $\mathbb{R}^{k}$ is an additional representation. A logit direction organizes relative class preferences, yet it is not a probability distribution. Two feature configurations can produce exactly the same logits while having different Euclidean angles. A coherent geometry of classification must therefore describe the objects in each space, the relations between the spaces, and the properties that those relations do or do not preserve.

This motivates the central question of the paper:

> *What geometry is specified by the mathematical formulation of multiclass classification, how is it expressed through probability and Legendre-dual logit coordinates, and under what conditions is this geometry realized in learned Euclidean representations?*

A secondary question supplies an interpretive instrument:

> *How does angular–radial decomposition clarify the respective roles of class preference and probability concentration, and which directional relationships survive the passage from probability coordinates to logits and then to Euclidean features?*

To investigate these questions within the coupled probability–logit description, we combine two complementary explanatory paths. The *geometric encoding path* follows the class-symmetric segment from the uniform distribution to a label vertex and identifies its dual logit ray without reference to any loss. The *optimization path* asks which direction on a fixed Euclidean logit sphere brings the prediction closest to the same vertex under KL divergence. Both express the same class-permutation symmetry of categorical supervision, so their agreement is structurally motivated; it is neither presented as a coincidence nor as a statement about learning trajectories.

The contribution is a geometric account supported by explicit identities, conditional theorems, and counterexamples. Convex duality, the centered label simplex, and balanced matrix factorization are established tools that we use as such.

First, we construct probability and centered-logit coordinates together and show that the KL/Bregman divergence and the Fenchel–Young gap are two faces of one classification objective. This separates what is inherent in the categorical model from what requires an additional metric choice. Second, we use angular–radial coordinates to distinguish class preference from log-odds magnitude, while keeping the Fisher metric distinct from the Euclidean norm on logits. Third, we show how class symmetry singles out a canonical ray and how cross-entropy uniquely selects the corresponding direction at every prescribed Euclidean logit radius; the equiangular configuration then appears as a consequence of the class orbit. Finally, we characterize how a bias-free Euclidean classifier can realize or distort these directions, including explicit non-implications between canonical logits and feature-space ETFs.

The paper is thus a constructive explanatory synthesis rather than a new general convergence theorem. Its aim is to state precisely which geometric relationships follow from classification itself, which follow from conditional selection by the loss, and which require further assumptions on representations. Figure 1 summarizes the architecture of the argument.

Figure 1: The probability and centered-logit spaces are paired by an invertible dual-coordinate correspondence on the simplex interior. Learned features realize logits through a separate head that is generally not an isometry. The two paths characterize the canonical class rays; their Euclidean configuration and its realization are examined afterwards.

### 1.4 Model, scope, and notation

We study the conventional one-hot, softmax, cross-entropy model with $k\geq 2$ classes. The final classifier is bias-free, $p(x)=\operatorname{softmax}(Wh(x))$ with $W\in\mathbb{R}^{k\times d}$. The conditional logit theorem treats a centered logit vector as a freely variable quantity; this is not equivalent to optimizing a constrained nonlinear network. The feature-realization analysis treats the final head as fixed when examining its geometry, and then studies factorizations of selected logit configurations.

| Symbol | Meaning |
|---|---|
| $\Delta^{k-1},\ \Delta^{\circ}$ | Closed categorical probability simplex and its relative interior |
| $\xi$ | Unnormalized probability-mass vector, $\xi\in\mathbb{R}^{k}_{\geq 0}\setminus\{0\}$, with $p_{i}=\xi_{i}/\sum_{j}\xi_{j}$ |
| $e_{c},\ b,\ u_{c}$ | One-hot target, uniform distribution $\mathbf{1}/k$, and $e_{c}-b$ |
| $\mathcal{H},\ \Pi$ | Centered-logit subspace and orthogonal projector $I_{k}-\mathbf{1}\mathbf{1}^{\top}/k$ |
| $F,\ A$ | Negative-entropy and log-sum-exp potentials |
| $v,\ p,\ z$ | Target distribution, prediction, centered natural logits |
| $\rho,\ q$ | Centered-logit Euclidean radius and unit direction |
| $r,\ s$ | Feature radius and unit direction, $h=rs$ |
| $W$ | Classifier matrix with class rows $w_{c}^{\top}$ |
| $M$ | Pullback quadratic form $W^{\top}\Pi W$ |
| $H,\ Z$ | Matrices of class-representative feature rows and logits, $Z=HW^{\top}$ |

The centering projector $\Pi=I_{k}-\tfrac{1}{k}\mathbf{1}\mathbf{1}^{\top}$ will appear in three geometric roles that do not have the same logical status: as the operation that measures deviations from the class barycenter, as the matrix underlying canonical logit configurations, and as the structure through which features and classifier weights may realize those configurations. Each role requires different assumptions, which are stated where the corresponding construction is developed (Sections 2, 5, and 6); recognizing the same projector in all three places would conceal them.

#### Organization of the paper.

Section 2 develops the coupled probability–logit geometry and its angular–radial interpretation. Sections 3 and 4 construct, respectively, the symmetry-preserving geometric path and the fixed-radius cross-entropy path. Section 5 relates these paths and identifies the resulting simplex configuration. Section 6 then examines which logit structures a Euclidean classifier can attain and when its feature and weight geometry realizes them. Sections 7 and 8 discuss the implications and conclude; supplementary arguments and examples are collected in the appendices.

## 2 The Primal–Dual Geometry of Multiclass Classification

### 2.1 Two coordinate spaces for one statistical prediction

A label and a prediction are both categorical distributions, whereas a neural classifier produces a vector of real scores. To connect them geometrically we must determine what the probability and score descriptions share and what they do not. We begin with the spaces themselves, before giving them any Euclidean angles.

The closed probability simplex and its relative interior are

$$\Delta^{k-1}=\Big\{p\in\mathbb{R}^{k}:\ p_{i}\geq 0,\ \sum_{i=1}^{k}p_{i}=1\Big\},\qquad\Delta^{\circ}=\{p\in\Delta^{k-1}:\ p_{i}>0\}.$$

The one-hot labels $e_{1},\dots,e_{k}$ are precisely its vertices, and finite softmax predictions lie in $\Delta^{\circ}$. Although the simplex has a standard affine embedding in $\mathbb{R}^{k}$, the information-theoretic comparison of two distributions does not require us to treat its drawn edges and angles as Euclidean distances.

Probability normalization has a useful property: a common positive scale carries no information. Every nonzero *unnormalized probability-mass vector* $\xi\in\mathbb{R}^{k}_{\geq 0}\setminus\{0\}$ (not a classifier weight) represents one distribution after normalization,

$$p_{i}=\frac{\xi_{i}}{\sum_{j}\xi_{j}},\qquad\xi\sim\lambda\xi\quad(\lambda>0).$$

The simplex is thus a section of the nonnegative cone, each positive ray giving one probability vector. These positive rays of unnormalized masses, which are exactly equivalent under normalization, should not be confused with logit rays, along which predicted probabilities generally change.

The standard learning objective is cross-entropy. For a target $v\in\Delta^{k-1}$ and an interior prediction $p$,

$$\mathrm{CE}(v,p)=-\sum_{i}v_{i}\log p_{i}=H(v)+D_{\mathrm{KL}}(v\,\|\,p),\qquad H(v)=-\sum_{i}v_{i}\log v_{i}.$$

For a one-hot target this reduces to

$$\mathrm{CE}(e_{c},p)=D_{\mathrm{KL}}(e_{c}\,\|\,p)=-\log p_{c}.$$

This is also the categorical negative log-likelihood. The likelihood and divergence views are not competing theories; they are exact descriptions of the same expression. The KL form has the advantage of making the directed comparison between target vertex and prediction explicit. Over the closed simplex the divergence is minimized at $p=e_{c}$, so a finite softmax prediction can only approach that boundary vertex, whereas $D_{\mathrm{KL}}(p\|e_{c})$ is infinite for every interior $p$. The direction of the divergence therefore matters.

The geometric question is now unavoidable: *how can a comparison defined between probability distributions be expressed in the real-valued score coordinates of the network without changing the statistical objective?*

### 2.2 Convex potentials linking probabilities and logits

The softmax map is a modeling choice, not a consequence of the existence of one-hot labels, but the convex structure beneath it can be made exact. Consider negative Shannon entropy on the simplex,

$$F(p)=\sum_{i}p_{i}\log p_{i},\qquad 0\log 0:=0.$$

A strictly convex potential assigns to each interior distribution a tangent hyperplane, and the gap between the potential and its tangent approximation at another point is a Bregman divergence. For interior $p$ and any target $v$,

$$D_{F}(v,p)=F(v)-F(p)-\langle\nabla F(p),v-p\rangle=D_{\mathrm{KL}}(v\,\|\,p).$$

The tangent is taken at the interior prediction, so the first argument may be the boundary vertex $e_{c}$. This gives the probability-side geometric meaning of cross-entropy without imposing Euclidean angles on the simplex.

Convex conjugacy supplies the corresponding potential in score coordinates:

$$A(z)=F^{*}(z)=\sup_{p\in\Delta^{k-1}}\{z^{\top}p-F(p)\}=\log\sum_{i}e^{z_{i}}.$$

The maximizer in (7) is the softmax prediction, so

$$p=\nabla A(z)=\operatorname{softmax}(z),\qquad\nabla^{2}A(z)=\operatorname{diag}(p)-pp^{\top}.$$

Probability coordinates and natural logit coordinates are therefore linked by the gradients of a pair of convex potentials. In the interior, their tangent constructions carry the same statistical information, although the two coordinate systems do not share a Euclidean metric.

To make this correspondence one-to-one we must remove a redundancy. For a strictly positive $\xi$, write $z_{i}=\log\xi_{i}$ (all components must be positive for the logarithm to exist). This turns the multiplicative scaling freedom in (2) into an additive common shift of the logits:

$$\xi\sim\lambda\xi\iff z\sim z+(\log\lambda)\mathbf{1}.$$

Multiplicative rescaling of unnormalized masses and additive shifting of logits are thus the same redundancy, and neither changes the distribution. Radial scaling of a centered logit vector is different: it generally changes the prediction (Section 2.4). To remove the redundancy we choose the zero-sum representative,

$$\mathcal{H}=\{z\in\mathbb{R}^{k}:\ \mathbf{1}^{\top}z=0\},\qquad\Pi=I_{k}-\tfrac{1}{k}\mathbf{1}\mathbf{1}^{\top}.$$

On $\mathcal{H}$, softmax is a diffeomorphism onto $\Delta^{\circ}$ with inverse

$$z=\Pi\log p.$$

This inverse is the centered log-ratio representation of a positive composition. One-hot vertices have no finite coordinate under (11); this is why the statistical problem has a boundary optimum while its centered-logit expression has no finite optimizer.

### 2.3 The target-dependent objective as a single geometric gap

Duality describes more than the relation between an input score and a probability vector; it also gives two equivalent descriptions of the objective. For an interior prediction $p=\nabla A(z)$, Fenchel equality reads $F(p)+A(z)=p^{\top}z$. Replacing $p$ by a prescribed target $v$, the supporting-hyperplane inequality gives $F(v)+A(z)-v^{\top}z\geq 0$, and the gap is exactly

$$D_{\mathrm{KL}}(v\,\|\,\operatorname{softmax}(z))=A(z)+F(v)-v^{\top}z.$$

Equations (6) and (12) describe the same discrepancy, the first through the negative-entropy potential and the second through its conjugate. For $v=e_{c}$ we have $F(e_{c})=0$, hence

$$L_{c}(z)=A(z)-z_{c}=\log\Big(1+\sum_{j\neq c}e^{z_{j}-z_{c}}\Big).$$

The target selects a linear tilt of the log-partition potential. A finite minimizer would require the tangent orientation $p=\nabla A(z)$ to equal $e_{c}$, which is impossible in the simplex interior; the gap instead tends to zero along suitable unbounded logit sequences.

For an interior target $v$, with $z_{v}=\Pi\log v$, the same relationship is the dual Bregman identity

$$D_{\mathrm{KL}}(v\,\|\,\operatorname{softmax}(z))=D_{A}(z,z_{v}).$$

A one-hot target has no finite $z_{v}$, so the Fenchel–Young form (12) remains the appropriate expression. These identities state what Legendre duality preserves, namely the statistical divergence and its convex structure. Euclidean distances and angles are not generally preserved.

The Fisher geometry sharpens this limit. At the uniform distribution $b=\mathbf{1}/k$, the Fisher–Rao metric on zero-sum probability tangent vectors $a,d$ is $g_{b}(a,d)=k\,a^{\top}d$, and at the corresponding logit $z=0$ the Fisher information is $\nabla^{2}A(0)=\Pi/k$. This local isotropy at the class-symmetric point does not identify the Fisher metric globally with a constant Euclidean metric. We therefore defer all statements about angles between class directions until those directions have been constructed.

### 2.4 Relative-logit coordinates and angular–radial separation

With a unique centered coordinate $z$ for each interior prediction in hand, we can ask what the orientation and the magnitude of that coordinate describe. Legendre duality supplies the coordinate system; a Euclidean norm on $\mathcal{H}$ then permits an angular–radial analysis. Take the standard Euclidean inner product on $\mathcal{H}$ and write

$$z=\rho q,\qquad\rho=\|z\|_{2}\geq 0,\quad q\in\mathcal{H},\ \|q\|_{2}=1\ \ (\rho>0).$$

Then

$$\log\frac{p_{i}}{p_{j}}=z_{i}-z_{j}=\rho\,(q_{i}-q_{j}).$$

The unit direction $q$ specifies the pattern of relative log-odds, including the ordering of the classes, and the radius $\rho$ scales all differences simultaneously. A positive radial movement therefore stays within one decision cone:

$$\argmax_{i}\ \operatorname{softmax}(\rho q)_{i}=\argmax_{i}\ q_{i},\qquad\rho>0.$$

This statement concerns the class decision, not the whole distribution. If $p=\operatorname{softmax}(z)$, then along the same logit ray

$$\operatorname{softmax}(tz)_{i}=\frac{p_{i}^{\,t}}{\sum_{j}p_{j}^{\,t}},\qquad t>0,$$

so the concentration of the distribution changes. More precisely, for $S(\rho)=H(\operatorname{softmax}(\rho q))$,

$$S^{\prime}(\rho)=-\rho\,\mathrm{Var}_{\operatorname{softmax}(\rho q)}(q)<0\qquad(\rho>0).$$

The radius thus increases concentration along any fixed nonzero direction. It does not necessarily increase confidence in the correct class: a direction pointing into a wrong decision cone becomes ever more confident in the wrong label. In this sense angular geometry organizes categorical decisions and radial magnitude controls their strength, while the full KL objective is sensitive to both.

The Euclidean metric is compatible with the symmetry of the labels. A constant positive-definite quadratic form on $\mathcal{H}$ that is invariant under every class permutation must be a scalar multiple of the Euclidean form, because a symmetric matrix commuting with all coordinate permutations has the form $aI+b\mathbf{1}\mathbf{1}^{\top}$ and restricts to $aI$ on $\mathcal{H}$. This is a uniqueness statement about constant permutation-invariant quadratic metrics; it does not replace the Fisher metric by the Euclidean one.

A one-hot target lies on the boundary, beyond the finite natural-coordinate chart. Every logit direction with a unique preferred class $c$ approaches $e_{c}$ as its radius grows, so the boundary objective does not by itself select a single ray. This observation motivates the two constructions that follow: which approach to $e_{c}$ is distinguished by symmetry alone, and which direction does the objective prefer at a finite, prescribed magnitude?

### 2.5 The third level: a Euclidean realization, not another dual chart

The standard bias-free model generates scores from features:

$$p(x)=\operatorname{softmax}(Wh(x)),\qquad W\in\mathbb{R}^{k\times d}.$$

Only $z=\Pi Wh$ affects the predicted probabilities. Unlike the nonlinear but invertible dual map between $\mathcal{H}$ and $\Delta^{\circ}$, the linear head $\Pi W$ may have a kernel, may miss some logit directions, and generally does not preserve Euclidean angles. For a feature decomposition $h=rs$, positive rescaling preserves the predicted class because $z=r\,\Pi Ws$; this is one reason for using a bias-free head in the geometric analysis. Its exact angular and radial effects are treated in Section 6, after the canonical class directions have been identified without assuming any feature configuration.

## 3 Geometric Encoding Path: A Canonical Approach to Each Vertex

### 3.1 Many approaches, one class symmetry

A one-hot target $e_{c}$ is a vertex of the closed simplex, while a softmax prediction remains in the interior. An interior point can approach the same vertex along infinitely many curves, corresponding in logit space to different rates at which the off-target probabilities vanish. Before any loss is minimized we can therefore ask: *does the class encoding itself distinguish a particular approach to its target vertex?*

The $k$ class names play symmetric roles. Permuting the class coordinates exchanges the one-hot vertices, and the only distribution fixed by all such permutations is the uniform barycenter,

$$b=\tfrac{1}{k}\mathbf{1}.$$

Once a target class $c$ is selected, the remaining $k-1$ classes are still interchangeable. Consider predictions that do not distinguish among the incorrect classes and give the target class at least as much probability as any of them. These distributions form exactly the barycenter-to-vertex segment

$$p_{c}(t)=(1-t)\,b+t\,e_{c},\qquad 0\leq t\leq 1.$$

This is a construction in affine probability geometry, requiring neither a divergence nor a Euclidean angle. The symmetry group fixing class $c$ determines the line, and the favored-class condition fixes its orientation; without that condition the same symmetry-fixed line continues in the opposite direction, to distributions in which class $c$ is less probable than its competitors.

The segment (22) is canonical, not exhaustive: it is the approach to $e_{c}$ that treats every competitor identically, and other approaches, including ones that favor some incorrect classes, are possible. The natural next step is to describe this distinguished segment in the dual coordinates of Section 2.

### 3.2 The dual image: a probability segment becomes a logit ray

Along (22) the target and competitor probabilities are

$$p_{c,c}(t)=\frac{1+(k-1)t}{k},\qquad p_{c,j}(t)=\frac{1-t}{k}\quad(j\neq c).$$

All off-target probabilities coincide, so their mutual log-ratios vanish and every target-versus-competitor log-ratio takes the same value. Applying the centered inverse-softmax map (11) gives

$$\boxed{\,z_{c}(t)=\Pi\log p_{c}(t)=\alpha(t)\,u_{c},\qquad u_{c}=e_{c}-b,\qquad\alpha(t)=\log\frac{1+(k-1)t}{1-t}\,.}$$

For $0<t<1$ we have $\alpha(t)>0$, and $\alpha(t)\to\infty$ as $t\uparrow 1$. The nonlinearity of the dual map reparametrizes $t$ as $\alpha(t)$, but the *locus* becomes a single positive ray in centered logits. Class symmetry has thus selected the direction $u_{c}$ without any optimization criterion (Figure 2).

Figure 2: Left: the label-preserving symmetry distinguishes the segment from the uniform barycenter to the favored vertex. Right: centered inverse softmax represents that segment as a straight positive logit ray, $z_{1}(t)=\alpha(t)(e_{1}-b)$ with $\alpha(t)=\log\frac{1+2t}{1-t}$ for $k=3$. The figure does not suggest that arbitrary lines in probability space map to lines, nor that the map preserves Euclidean angles.

The construction also shows that the boundary has no finite dual coordinate. As the prediction approaches the target along its symmetric segment, the natural coordinate runs to infinity while its direction stays fixed. The dual ray is therefore a useful object for understanding classification, without any assumption that an actual training trajectory follows it.

### 3.3 What is canonical about the approach to the boundary?

For $k=3$, the logit rays $t(2,-1,-1)$ and $t(2,0,-2)$ both lead under softmax to $e_{1}$ as $t\to\infty$. The first keeps the two incorrect classes equivalent; the second does not. More generally, every fixed centered $q$ with $q_{c}>q_{j}$ for all $j\neq c$ leads to the same vertex as its radius grows.

This observation is essential for the logic of the paper. Label geometry does not compel every vanishing-loss sequence to have a fixed orientation; it distinguishes *one permutation-symmetric direction within an entire cone of successful directions*. The optimization path asks whether the ordinary classification objective assigns this distinguished ray a special status at finite magnitude.

4 Optimization Path: The Geometric Preference of
Cross-Entropy
-------------------------------------------------

### 4.1 From target–prediction discrepancy to a centered force field

The classification objective already interpreted as a Bregman tangent gap also has a differential description in logit coordinates. For a fixed target $v$ and $p=\operatorname{softmax}(z)$,

$$\nabla_{z}L(z;v)=p-v,\qquad\nabla_{z}^{2}L(z;v)=G(p)=\operatorname{diag}(p)-pp^{\top}.$$

Since target and prediction are normalized distributions,

$$\mathbf{1}^{\top}(p-v)=0,$$

so the loss gradient lies in the centered hyperplane automatically and has no component along the unobservable common shift. For a one-hot label the negative gradient decomposes as

$$-\nabla_{z}L_{c}=e_{c}-p=(1-p_{c})\,e_{c}-\sum_{j\neq c}p_{j}\,e_{j}.$$

The positive target component balances the total negative competitor mass. This is a precise attraction–repulsion decomposition in logit coordinates, not a literal physical force and not a statement about individual feature trajectories. If the logits are realized as $z=Wh$, the corresponding feature gradient is

$$\nabla_{h}L_{c}=W^{\top}(p-e_{c})=\sum_{j}p_{j}w_{j}-w_{c},\qquad-\nabla_{h}L_{c}=w_{c}-\sum_{j}p_{j}w_{j}.$$

The classifier weights determine which feature-space directions result from the same residual, and a nonlinear network adds further Jacobians and coupling between samples. For this reason the optimization path developed here concerns the geometric objective, not a universal description of training dynamics.

### 4.2 Why the metric must be stated

The Hessian $G(p)$ in (25) also represents Fisher information in natural coordinates. In probability coordinates, the Fisher–Rao metric on zero-sum tangent vectors $a,d$ is

$$g_{p}(a,d)=\sum_{i}\frac{a_{i}d_{i}}{p_{i}}.$$

These are corresponding forms of an information-geometric metric; they are not the constant Euclidean metric used below to define the spherical constraint. The distinction is already visible in formal gradient flows. Euclidean logit descent induces

$$\dot{z}=-(p-v),\qquad\dot{p}=-G(p)(p-v),$$

whereas Fisher natural-gradient descent on the simplex yields $\dot{p}_{\mathrm{FR}}=v-p$. The comparison only demonstrates that the metric matters; it makes no claim about temporal training regimes or the convergence of neural networks.

### 4.3 Conditioning on a radius as a geometric question

A logit direction in the correct-class decision cone satisfies $q_{c}>q_{j}$ for every $j\neq c$, and every such ray produces predictions approaching $e_{c}$ as its radius tends to infinity. The free-logit cross-entropy objective therefore has many successful asymptotic directions, and sending the radius to infinity cannot distinguish a canonical one. The question becomes informative when directions are compared at equal Euclidean magnitude:

> *Among centered logit vectors of a prescribed positive radius, which direction brings the predicted distribution closest to the target under the original KL divergence?*

This is neither a hidden regularization nor an assertion that training keeps the logit norm constant. It is a controlled geometric comparison: a sphere isolates orientation so that the loss can be studied as a function of direction alone, and the resulting direction can be compared with the canonical ray obtained without any loss.

### 4.4 Exact angular selection at fixed logit radius

Let $S_{\rho}=\{z\in\mathcal{H}:\ \|z\|_{2}=\rho\}$ for $\rho>0$.

###### Theorem 1 (Unique fixed-radius CE direction).

For $k\geq 2$ and every class $c$, the problem

$$\min_{z\in S_{\rho}}L_{c}(z)=\min_{z\in S_{\rho}}\big(A(z)-z_{c}\big)$$

has the unique solution

$$z_{c}^{\star}(\rho)=\rho\sqrt{\frac{k}{k-1}}\Big(e_{c}-\frac{1}{k}\mathbf{1}\Big).$$

Its normalized direction is independent of the prescribed radius,

$$q_{c}^{\star}=\frac{z_{c}^{\star}(\rho)}{\rho}=\sqrt{\frac{k}{k-1}}\,u_{c},\qquad u_{c}=e_{c}-b,$$

and the minimum loss at radius $\rho$ is

$$\ell^{\star}(\rho)=\log\Big(1+(k-1)\exp\Big[-\sqrt{\tfrac{k}{k-1}}\,\rho\Big]\Big).$$

###### Proof.

The centering constraint gives $\sum_{j\neq c}z_{j}=-z_{c}$. For a fixed target coordinate, the competitors’ exponential contribution is smallest when their logits agree; Jensen’s inequality formalizes this:

$$\sum_{j\neq c}e^{z_{j}-z_{c}}\ \geq\ (k-1)\exp\Big(-\frac{k}{k-1}\,z_{c}\Big).$$

Next, the target coordinate on the Euclidean sphere is bounded by its projection on the centered target direction. Since $z_{c}=\langle z,u_{c}\rangle$, Cauchy–Schwarz gives

$$z_{c}\leq\rho\|u_{c}\|_{2}=\rho\sqrt{\frac{k-1}{k}}.$$

The right-hand side of (35) is decreasing in $z_{c}$, so substituting (35) and (36) into the dual loss (13) yields the lower bound (34). Equality requires both equal competitor logits and positive alignment $z\parallel u_{c}$; together with $\|z\|=\rho$ this gives exactly (32), which establishes existence and uniqueness. ∎

The proof exposes the geometric mechanism rather than merely producing a minimizer. Symmetry indicates which direction could be canonical; Jensen’s inequality identifies the optimal equality among competitors; Cauchy–Schwarz uses the Euclidean radius to maximize the target advantage; and the two equality conditions pick out the same ray. Convexity of the loss alone would not suffice to infer uniqueness on the nonconvex sphere.

It is equally important to state what the theorem does not assert. It does not follow from Legendre duality alone, and it does not claim that ordinary gradient descent follows $q_{c}^{\star}$. Its content is the exact conditional optimality of a class-symmetric logit direction, with its orientation, uniqueness, and radial loss profile.

## 5 The Meeting of the Paths and the Resulting Simplex Geometry

### 5.1 One class symmetry, expressed in two ways

The loss-independent construction of Section 3 produced $z_{c}(t)=\alpha(t)u_{c}$, while Theorem 1 selected $z_{c}^{\star}(\rho)=\rho\,u_{c}/\|u_{c}\|$. Both paths therefore distinguish the same positive ray in the canonical centered-logit coordinates. This agreement is not unexplained: both problems respect the permutations that fix the target class and exchange its competitors.

To make the role of symmetry precise, note that the subgroup $S_{k-1}$ of these permutations fixes, within $\mathcal{H}$, exactly the line $\operatorname{span}\{u_{c}\}$. An invariant vector must have a common off-target coordinate, and the zero-sum condition leaves one free scalar. Consequently, if an invariant optimization problem on a centered logit sphere has a unique minimizer, that minimizer lies at one of the two intersections of this line with the sphere. Symmetry alone does not guarantee existence, uniqueness, or the correct sign; for cross-entropy these are established by Theorem 1.

The geometric path thus shows how the canonical line is carried from a symmetry-preserving probability segment into dual coordinates, and the optimization path shows which orientation on that line best realizes the target at a given magnitude. Together they exhibit one underlying geometric organization in two descriptions of classification.

### 5.2 From the orbit of class directions to an equiangular configuration

Only now that the canonical directions have been constructed do we introduce the Euclidean angles between them. Relabeling the classes permutes coordinates, so the $k$ unit directions $q_{c}^{\star}$ form a single orbit of the class-permutation group. All have equal length, and since the symmetry carries any ordered pair of distinct labels to any other, all pairwise inner products are equal; their sum vanishes because each direction is centered. The standard coordinate calculation confirms this:

$$\sum_{c=1}^{k}u_{c}=0,\qquad\|u_{c}\|_{2}^{2}=\frac{k-1}{k},\qquad u_{i}^{\top}u_{j}=-\frac{1}{k}\quad(i\neq j).$$

A coordinate-free argument shows why the cosine must take one particular value: if $\sum_{c}q_{c}^{\star}=0$ and every off-diagonal inner product equals $\gamma$, then $0=\|\sum_{c}q_{c}^{\star}\|_{2}^{2}=k+k(k-1)\gamma$, and therefore

$$(q_{i}^{\star})^{\top}q_{j}^{\star}=-\frac{1}{k-1},\qquad i\neq j.$$

###### Corollary 1 (Canonical simplex configuration).

The $k$ unit class directions $q_{1}^{\star},\dots,q_{k}^{\star}$ form a regular simplex equiangular tight frame in the centered $(k-1)$-dimensional Euclidean logit space.

This is a classical consequence of permutation symmetry and centering, not a new ETF theorem. The one-hot labels were already vertices of an affine simplex, and centering did not create those vertices. What the construction explains is why categorical symmetry identifies the same canonical directions in the dual-coordinate description, and why they acquire the familiar equiangular form under the chosen Euclidean logit metric (Figure 3).

Figure 3: Canonical rays and the class-1 decision sector in centered logits for $k=3$. Every direction inside the class-1 cone ($z_{1}>z_{2}$, $z_{1}>z_{3}$) approaches the class-1 vertex after sufficient radial scaling, but only the permutation-symmetric bisector $q_{1}^{\star}$ is the unique finite-radius CE optimum. Repeating the construction for each class gives the common equiangular configuration, with mutual angles of $120^{\circ}$.

### 5.3 From directions to a common-scale matrix

The ETF statement concerns normalized directions. To obtain an equal-norm logit configuration with one representative per class we must also choose equal radii. For $\rho>0$ this yields

$$Z^{\star}(\rho)=a\,\Pi,\qquad a=\rho\sqrt{\frac{k}{k-1}},\qquad\Pi=I_{k}-\frac{1}{k}\mathbf{1}\mathbf{1}^{\top}.$$

The rows have equal norm and the canonical angles. The scale $a$, however, is not selected by unregularized one-hot cross-entropy, since the loss keeps decreasing as the canonical radius grows. Equal radii must either be imposed as an additional assumption or follow from an explicit symmetric resource-allocation problem. As an example, prescribe a common squared-logit budget $R^{2}>0$ across one representative per class:

$$\min_{z^{(1)},\dots,z^{(k)}\in\mathcal{H}}\ \sum_{c=1}^{k}L_{c}\big(z^{(c)}\big)\quad\text{subject to}\quad\sum_{c=1}^{k}\|z^{(c)}\|_{2}^{2}=R^{2}.$$

###### Proposition 1 (Common radii under a shared budget).

Problem (40) has the unique solution

$$z^{(c)\star}=\frac{R}{\sqrt{k}}\,q_{c}^{\star},\qquad c=1,\dots,k,$$

and hence $Z^{\star}=a\Pi$ with $a=R/\sqrt{k-1}$.

###### Proof.

Set $s=\|z\|_{2}^{2}$. Theorem 1 reduces each class’s best achievable loss to the common function

$$g(s)=\log\Big(1+(k-1)e^{-\beta\sqrt{s}}\Big),\qquad\beta=\sqrt{\frac{k}{k-1}}.$$

By Appendix A, $g$ is strictly convex on $[0,\infty)$. Jensen’s inequality gives $\sum_{c}g(s_{c})\geq k\,g(R^{2}/k)$, with equality only if all $s_{c}=R^{2}/k$. Theorem 1 then fixes the corresponding class directions uniquely. ∎

The result is conditional: it shows how a shared symmetric constraint can select a common radial scale, not that balancing occurs automatically in network training.

### 5.4 Why a correct decision or vanishing CE does not imply an ETF

The unconditional one-hot logit problem has infimum zero, but every finite logit has strictly positive cross-entropy:

$$\inf_{z\in\mathcal{H}}L_{c}(z)=0,\qquad L_{c}(z)>0\ \text{for every finite }z.$$

Different correct-class rays can approach the same target vertex. For three classes, consider

$$Z(t)=t\begin{pmatrix}2&0&-2\\ -2&2&0\\ -2&0&2\end{pmatrix},\qquad t\to\infty.$$

In every row the correct-class logit dominates the other two, so each cross-entropy tends to zero. Yet the normalized row-pair cosines are $-1/2$, $-1$, and $+1/2$ for the pairs $(1,2)$, $(1,3)$, and $(2,3)$, not a common equiangular value. Vanishing classification loss therefore does not force the canonical logit ETF without further conditions. Likewise, a canonical logit configuration does not fix the geometry of the feature vectors that produce it; that is the separate question of Euclidean realization, taken up next.

## 6 Euclidean Realization: From Canonical Logits to Feature Geometry

### 6.1 The bias-free feature head

The first two levels describe the categorical statistical model. The third begins when a neural classifier realizes logits as linear scores of a learned feature $h$. Which geometric relationships of centered logits can be attributed to features, and which depend on the head that maps one space into the other? Answering this requires studying the map itself before appealing to any ETF factorization.

For a bias-free classifier, $p=\operatorname{softmax}(Wh)$ with rows $w_{j}^{\top}$ of $W$. Decompose a nonzero feature as $h=rs$ with $r=\|h\|_{2}>0$ and $\|s\|_{2}=1$. The exact log-odds between the target class $c$ and a competitor $j$ are

$$\log\frac{p_{c}}{p_{j}}=(w_{c}-w_{j})^{\top}h=r\,(w_{c}-w_{j})^{\top}s.$$

The relevant Euclidean objects are therefore not only the classifier vectors themselves but their *differences*, which define the separating hyperplanes. Substitution into the one-hot objective gives

$$L_{c}(r,s)=\log\Big(1+\sum_{j\neq c}\exp\big[-r\,(w_{c}-w_{j})^{\top}s\big]\Big).$$

When $w_{c}\neq w_{j}$, let $\theta_{cj}$ be the Euclidean angle between $s$ and $w_{c}-w_{j}$. Each exponential is then governed by the angular margin

$$-r\,\|w_{c}-w_{j}\|_{2}\cos\theta_{cj}.$$

Equations (45)–(47) are exact and require no equal-norm assumption on the classifier weights. They show why angular geometry matters for a bias-free classifier: class decisions are determined by the signs of directional margins, and the feature radius scales their magnitudes. If two class rows coincide, their mutual margin vanishes identically and the corresponding angle is not needed.

The strict class-$c$ decision region is the cone

$$C_{c}(W)=\{h:\ (w_{c}-w_{j})^{\top}h>0\ \text{for all }j\neq c\}.$$

Every positive rescaling $rs$ of an interior cone direction predicts the same class. Along a direction with all correct margins strictly positive, cross-entropy decreases to zero as $r$ grows; along a direction favoring another class, radial growth can increase the target loss. The feature-space picture thus reproduces the decision-versus-concentration distinction found in centered logits, but only after the head has transformed one direction into another.

### 6.2 Which angles does the head preserve?

It is tempting to identify the angle of a feature with the angle of the logit vector it produces. This is false in general. After removal of the unobservable common shift, the head acts as

$$z=\Pi Wh=r\,\Pi Ws.$$

If $\Pi Ws\neq 0$, the centered-logit radius and unit direction are

$$\rho=r\|\Pi Ws\|_{2},\qquad q=\frac{\Pi Ws}{\|\Pi Ws\|_{2}}.$$

Hence the logit radius can vary even between two features of the same Euclidean radius, because the head stretches some feature directions more than others (Figure 4). This geometry is captured exactly by the positive-semidefinite matrix

$$M=W^{\top}\Pi W.$$

For two features with nonzero centered logit images,

$$\cos\angle(\Pi Wh_{1},\Pi Wh_{2})=\frac{h_{1}^{\top}Mh_{2}}{\sqrt{h_{1}^{\top}Mh_{1}}\sqrt{h_{2}^{\top}Mh_{2}}}.$$

This is the exact pullback of Euclidean logit angles through the head. It is not the Fisher metric of the categorical simplex, and it generally differs from the original Euclidean metric on features. A fixed centered-logit radius means

$$\|\Pi Wh\|_{2}^{2}=\rho^{2}\iff h^{\top}Mh=\rho^{2},$$

which is in general an ellipsoidal or cylindrical constraint in feature coordinates, not a feature sphere. The metric for which the head is an isometry onto its image is the induced one, not the raw Euclidean metric on features.

Figure 4: Left: a bias-free head partitions feature space into conical decision regions; positive radial scaling stays inside a cone but changes the loss. Right: the Euclidean logit-radius constraint pulls back to a generally anisotropic quadratic constraint (ellipse) in feature coordinates, in contrast to the feature sphere.

The distinction sharpens further when the head has an invisible subspace,

$$\mathcal{N}=\ker(\Pi W).$$

If $n\in\mathcal{N}$, then $h$ and $h+n$ give identical categorical probabilities, so the classifier cannot distinguish features that may be far apart in Euclidean feature space. The geometry relevant to predicted probabilities lives on the quotient $\mathbb{R}^{d}/\mathcal{N}$, where $M$ defines a positive-definite quadratic metric. This separates the geometry the model contains from the geometry its class predictions can observe.

### 6.3 Can the head realize every canonical class direction?

The directions $u_{c}=e_{c}-b$ of Section 5 span the centered hyperplane $\mathcal{H}$. Whether a fixed head can produce them is a linear-algebraic question, distinct from whether the feature vectors themselves form an ETF.

###### Proposition 2 (Attainability of canonical class rays).

The class-$c$ canonical ray is attainable under $\Pi W$ if and only if $u_{c}\in\operatorname{im}(\Pi W)$. Every canonical class ray is attainable if and only if

$$\operatorname{rank}(\Pi W)=k-1.$$

In particular, complete attainability requires $d\geq k-1$.

###### Proof.

Reaching the positive ray generated by $u_{c}$ means finding $h_{c}$ and $a_{c}>0$ with $\Pi Wh_{c}=a_{c}u_{c}$. Since the image of a linear map is a vector space, this is equivalent to $u_{c}\in\operatorname{im}(\Pi W)$. The class directions span $\mathcal{H}$, so all are reachable precisely when the image equals $\mathcal{H}$, which has dimension $k-1$. ∎

Surjectivity of $\Pi W$ guarantees access to the canonical logit rays, not uniqueness of their feature preimages: invisible directions and anisotropic stretching remain possible. The rank criterion marks the boundary between logit attainability and the much stronger question of Euclidean feature geometry.

### 6.4 The factorization problem: same logits, different features

Suppose now that one representative feature is chosen for every class and the canonical directions share a common radial scale, so that the centered logit matrix is $a\Pi$ with $a>0$. Let the rows of $H\in\mathbb{R}^{k\times d}$ be the class-representative features and the rows of $W\in\mathbb{R}^{k\times d}$ the classifier weights. The realization condition is

$$HW^{\top}=a\Pi.$$

Its rank forces $d\geq k-1$, but it does not determine feature lengths, angles, or alignment. To make the ambiguity concrete, put $m=k-1$ and choose $U\in\mathbb{R}^{k\times m}$ with $U^{\top}U=I_{m}$ and $UU^{\top}=\Pi$. A particularly symmetric realization is

$$H_{0}=W_{0}=\sqrt{a}\,U,\qquad H_{0}W_{0}^{\top}=a\Pi.$$

Its feature and classifier vectors have equal norms and ETF angles, but this representation is not forced by the product.

###### Proposition 3 (Factorization ambiguity).

Suppose $H,W\in\mathbb{R}^{k\times d}$ both have rank $m$ and satisfy $HW^{\top}=a\Pi$. Then there exist full-row-rank matrices $B,C\in\mathbb{R}^{m\times d}$ with

$$H=\sqrt{a}\,UB,\qquad W=\sqrt{a}\,UC,\qquad BC^{\top}=I_{m}.$$

Conversely, any such pair has product $a\Pi$. The feature and classifier Gram matrices are

$$HH^{\top}=a\,UBB^{\top}U^{\top},\qquad WW^{\top}=a\,UCC^{\top}U^{\top},$$

and need not be multiples of $\Pi$.

###### Proof.

Since $HW^{\top}$ has rank $m$ and both factors have rank $m$, their column spaces equal $\operatorname{im}\Pi=\operatorname{col}U$. Writing them as in (58) and multiplying the product by $U^{\top}$ on the left and $U$ on the right gives $BC^{\top}=I_{m}$. The converse follows by multiplication. ∎

At the minimal dimension $d=m$, any invertible $B$ together with $C=B^{-\top}$ preserves the product but in general deforms the individual feature and classifier geometries. For example, with $k=3$,

$$U=\begin{pmatrix}1/\sqrt{2}&1/\sqrt{6}\\ -1/\sqrt{2}&1/\sqrt{6}\\ 0&-2/\sqrt{6}\end{pmatrix},\qquad B=\operatorname{diag}(t,t^{-1}),\quad C=B^{-1},\quad t>0.$$

With $H=\sqrt{a}\,UB$, the first and third feature rows have squared norms

$$\|h_{1}\|_{2}^{2}=a\Big(\frac{t^{2}}{2}+\frac{1}{6t^{2}}\Big),\qquad\|h_{3}\|_{2}^{2}=\frac{2a}{3t^{2}}.$$

For generic $t$ these differ, although the logits remain exactly $a\Pi$. A network can thus realize the canonical logit ETF while its feature vectors are not an ETF (Figure 5).

Figure 5: Two realizations of the same canonical logit product $HW^{\top}=\Pi$. Left: the balanced realization $H=W=U$. Right: an anisotropic realization $H=UP$, $W=UP^{-\top}$, with $P$ invertible. The feature Gram geometry is not determined by the product alone.

### 6.5 Balance as an additional realization principle

How, then, can canonical logit geometry become an aligned feature and classifier ETF? The factorization problem needs an extra selection rule. A standard one is to minimize the combined squared Frobenius norm of the two factors; the following is the classical balanced-factorization identity specialized to our product.

###### Theorem 2 (Minimum-norm factorization).

For $d\geq k-1$ and $a>0$,

$$\min_{HW^{\top}=a\Pi}\ \frac{1}{2}\big(\|H\|_{F}^{2}+\|W\|_{F}^{2}\big)=a(k-1),$$

with equality precisely when

$$H=W=\sqrt{a}\,UR,\qquad R\in\mathbb{R}^{(k-1)\times d},\quad RR^{\top}=I_{k-1}.$$

###### Proof.

The product has fixed trace $\operatorname{tr}(HW^{\top})=a(k-1)$. Therefore

$$\frac{1}{2}\big(\|H\|_{F}^{2}+\|W\|_{F}^{2}\big)=a(k-1)+\frac{1}{2}\|H-W\|_{F}^{2}.$$

Equality in the lower bound requires $H=W$, and then $HH^{\top}=a\Pi$ yields the stated parametrization. Conversely, each such factorization attains the bound. ∎

The ETF rows arise from $HH^{\top}=WW^{\top}=a\Pi$, and the classwise alignment from $H=W$. The theorem does not predict that weight decay in an arbitrary nonlinear network imposes the canonical product or produces balanced factors; it identifies a realization principle that would suffice once the product is specified. Appendix B records the corresponding balance statement for minimal-rank realizations.

### 6.6 Where the construction meets neural-collapse geometry

Neural collapse describes properties observed in trained representations. The present account reaches a matching classwise Euclidean configuration through a sequence of conditional geometric statements, and the logical order of these statements must not be reversed. Table 1 separates what is established at each level from what is not implied.

Table 1: Logical status of the geometric conclusions.

| Geometric conclusion | What is established | What is not implied |
|---|---|---|
| Target/prediction geometry | Label vertices and KL comparison | Any prescribed feature configuration |
| Canonical logit directions | Symmetry-fixed ray; unique fixed-radius CE optimum | Every near-zero-loss sequence follows the ray |
| Equal-scale canonical logits | $Z=a\Pi$ under equal radii or a shared budget | Unregularized CE chooses a finite common radius |
| Availability under a fixed head | All canonical rays iff $\operatorname{rank}(\Pi W)=k-1$ | Unique feature preimages or angle preservation |
| Feature ETF (NC2) | A balanced factorization realizes it | Arbitrary factors of the same logits are ETFs |
| Feature–classifier alignment (NC3) | Holds under Theorem 2 | Logits alone determine alignment |
| Within-class collapse (NC1) | Not established here | The training model forces classwise feature collapse |
| Nearest-center rule (NC4) | Holds for aligned, equal-norm class prototypes | Actual network training converges to them |

Indeed, if $w_{c}=\gamma h_{c}$ with $\gamma>0$ and all class prototypes $h_{c}$ have the same norm, then

$$\argmax_{c}\ w_{c}^{\top}h=\argmin_{c}\ \|h-h_{c}\|_{2}^{2}.$$

The framework thus meets neural-collapse geometry at a distinguished Euclidean realization of canonical classification logits. It does not assert that all training problems reach that realization, that any finite-loss model exhibits neural collapse, or that the within-class configuration has been explained.

### 6.7 Remark on affine classifiers

An affine head $z=Wh+\beta$ becomes a linear map after augmenting the feature vector:

$$\tilde{h}=\begin{pmatrix}h\\ 1\end{pmatrix},\qquad\tilde{W}=\begin{pmatrix}W&\beta\end{pmatrix},\qquad z=\tilde{W}\tilde{h}.$$

This is an algebraic equivalence, not a preservation of the original angular–radial feature geometry: the augmented features lie in the affine hyperplane with last coordinate $1$, and $h\mapsto rh$ does not correspond to scaling $\tilde{h}$ by $r$. Conical decision regions in the original feature space are therefore a property of the bias-free head, not an automatic consequence of homogeneous-coordinate notation. (The bias is written $\beta$ here to avoid confusion with the barycenter $b$.)

## 7 Discussion: What Has Been Geometrically Constructed?

### 7.1 Specification, selection, and realization

The construction crosses two different kinds of mathematical link. Between probability distributions and centered logits, Legendre duality provides alternative coordinates for the same interior statistical model and the same KL-based objective. Between logits and features, a model-dependent linear map generates scores from representations and may distort or erase Euclidean directions. These two connections should not be conflated.

Within the first connection, permutation symmetry singles out the canonical class rays independently of the objective, and cross-entropy then assigns those rays a conditional optimality at every prescribed Euclidean logit radius. Across classes, the orbit of rays is equiangular. Neither an arbitrary near-zero-loss sequence nor an arbitrary factorization of $a\Pi$ need exhibit this geometry. These boundaries of implication are part of the geometric explanation itself.

### 7.2 Angular–radial geometry as an interpretive instrument

Angles are primary for categorical decisions in centered logit space: scaling a fixed nonzero logit direction does not change the ordering of the classes. They are equally central in bias-free feature space, where classifier-difference vectors define conical regions. Radial scale, however, cannot be removed from the probabilistic objective: it changes log-odds gaps and entropy, and may increase correct or incorrect confidence depending on direction. The induced form $M=W^{\top}\Pi W$ explains why an angular relation in logits need not coincide with the Euclidean angle between features.

Angular–radial separation is accordingly proposed neither as a replacement for information geometry nor as an independent source of the ETF. It is a lens that shows what classification uses direction for, what magnitude contributes, and where those roles are transformed in passing between geometric levels.

### 7.3 Limitations and directions

The construction is confined to standard one-hot softmax cross-entropy, a chosen constant Euclidean metric on centered logits, and a bias-free final head. The fixed-radius result optimizes free class logits, whereas an actual head may realize only part of the centered-logit hyperplane, and the factorization statements concern a particular target product under additional norm or balance assumptions. We do not establish a training-convergence theorem, within-class collapse, or a temporal phase transition.

The framework nevertheless suggests precise follow-up questions: which structures change for other class encodings or convex potentials; how anisotropic logit metrics alter the class directions; which geometries persist under class imbalance; and which feature metrics permit faithful realization of canonical logit angles. Each requires its own assumptions. Appendix E shows, for an interior target, how the radial but not the directional configuration changes.

## 8 Conclusion

Multiclass classification has a geometric structure before any training trajectory is considered. Labels and predictions define a categorical probability problem; negative entropy and log-sum-exp equip its probability and natural-logit descriptions with a common convex-dual organization; and the one-hot objective is a directed KL divergence that can equally be read as a Fenchel–Young gap. Angular–radial decomposition then shows how the dual coordinates separate categorical ordering from the scale of log-odds.

The loss-independent geometric path follows the symmetry of the labels from the uniform distribution toward a target vertex and obtains a canonical centered-logit ray. The cross-entropy path proves that the same positive ray uniquely minimizes the classification divergence at every fixed Euclidean logit radius. Their agreement reflects a common class symmetry, whose classwise orbit yields the regular simplex ETF once Euclidean angles are introduced. Equal-scale logit configurations and aligned feature and classifier ETFs require additional, separate conditions.

Studying the head $\Pi W$ directly identifies the feature directions visible to classification, the metric induced by the logits, the criterion for attaining the canonical rays, and the ambiguity of their Euclidean factorizations. Balanced minimum-norm realization provides a distinguished meeting point with neural-collapse geometry. The result is a progressive construction from the geometry specified by classification toward the geometry a model can realize, with explicit mathematical boundaries between the two.

## Appendix A Strict Convexity of the Shared-Budget Radial Function

Let $b_{0}=k-1>0$, $\beta=\sqrt{k/(k-1)}>0$, and

$$g(s)=\log\big(1+b_{0}e^{-\beta\sqrt{s}}\big),\qquad s\geq 0.$$

Set $\phi(t)=\log(1+b_{0}e^{-\beta t})$ for $t\geq 0$. Then

$$\phi^{\prime}(t)=-\beta\frac{b_{0}e^{-\beta t}}{1+b_{0}e^{-\beta t}}<0,\qquad\phi^{\prime\prime}(t)=\beta^{2}\frac{b_{0}e^{-\beta t}}{(1+b_{0}e^{-\beta t})^{2}}>0.$$

For $s>0$,

$$g^{\prime\prime}(s)=\frac{\phi^{\prime\prime}(\sqrt{s})}{4s}-\frac{\phi^{\prime}(\sqrt{s})}{4s^{3/2}}>0.$$

The continuous extension at $s=0$ remains strictly convex on $[0,\infty)$: $\phi$ is strictly decreasing and strictly convex while $s\mapsto\sqrt{s}$ is strictly concave, so for two distinct values of $s$ and $0<\lambda<1$, strict concavity followed by strict decrease and convexity gives the strict convexity inequality. Hence $\sum_{c}g(s_{c})$ is uniquely minimized at equal allocation under $\sum_{c}s_{c}=R^{2}$.

## Appendix B A Balance Fact for Minimal-Rank Realizations

Assume the setting of Proposition 3 and let $H=\sqrt{a}\,UA$, $W=\sqrt{a}\,UB$ with $A,B$ of full row rank and $AB^{\top}=I_{r}$. If $H^{\top}H=W^{\top}W$, then $A^{\top}A=B^{\top}B$. Since both have full row rank, there exists an orthogonal $Q\in O(r)$ with $B=QA$. The product condition gives

$$AA^{\top}Q^{\top}=I_{r}\ \Longrightarrow\ AA^{\top}=Q.$$

The matrix $AA^{\top}$ is symmetric positive definite and $Q$ is orthogonal; therefore $Q=I_{r}$, $AA^{\top}=I_{r}$, and $B=A$. Balanced minimal-rank realizations thus satisfy $H=W$ and are precisely the ETF factors of Theorem 2. This is an algebraic statement, not a prediction that arbitrary network optimization establishes balance.

## Appendix C Pullback Geometry and Class-Ray Realizability

For arbitrary feature vectors $h_{1},h_{2}$, the centered logit inner product is

$$\langle\Pi Wh_{1},\Pi Wh_{2}\rangle=h_{1}^{\top}W^{\top}\Pi^{\top}\Pi Wh_{2}=h_{1}^{\top}Mh_{2},\qquad M=W^{\top}\Pi W,$$

because $\Pi^{\top}\Pi=\Pi$. The null space of $M$ equals $\ker(\Pi W)$, since $h^{\top}Mh=\|\Pi Wh\|_{2}^{2}$, and the induced inner product is strictly positive definite on the quotient by this null space. For $h=rs$ the transformed logit radius is $\rho=r\sqrt{s^{\top}Ms}$; it depends on direction unless $M$ restricts to a scalar multiple of the identity on the subspace under study. If $\operatorname{rank}(\Pi W)<k-1$, the image cannot contain all $k$ canonical class directions simultaneously, because they span $\mathcal{H}$.

## Appendix D Three-Class Verification and a Noncanonical Ray

For $k=3$ the centered directions are

$$u_{1}=\tfrac{1}{3}(2,-1,-1),\quad u_{2}=\tfrac{1}{3}(-1,2,-1),\quad u_{3}=\tfrac{1}{3}(-1,-1,2).$$

Each has squared norm $2/3$ and every distinct pair has inner product $-1/3$, giving cosine $-1/2$. For target class $1$ and fixed radius $\rho$,

$$z_{1}^{\star}=\frac{\rho}{\sqrt{6}}(2,-1,-1),\qquad\operatorname{softmax}(z_{1}^{\star})_{1}=\frac{1}{1+2e^{-\sqrt{3/2}\,\rho}}.$$

The alternative centered ray $z=t(2,0,-2)$ also approaches the same target vertex as $t\to\infty$, but it lacks off-target permutation symmetry and is not the CE optimum at fixed Euclidean radius.

## Appendix E Interior Symmetric Targets and Finite Canonical Scale

One-hot supervision requires a boundary prediction and therefore has no finite centered-logit optimum. To see how an interior target changes this without changing the canonical symmetric direction, take

$$v_{c}^{(\varepsilon)}=(1-\varepsilon)\,e_{c}+\frac{\varepsilon}{k}\mathbf{1},\qquad 0<\varepsilon<1.$$

This distribution lies on the class-symmetric barycenter-to-vertex segment at $t=1-\varepsilon$. Since its coordinates are strictly positive, its KL optimum is attained at the finite centered inverse-softmax coordinate

$$z_{c}^{\star}=\log\Big(\frac{k-(k-1)\varepsilon}{\varepsilon}\Big)\Big(e_{c}-\frac{1}{k}\mathbf{1}\Big)=\Pi\log v_{c}^{(\varepsilon)}.$$

The canonical direction is unchanged, whereas the radial coefficient is finite and depends nonlinearly on the smoothing parameter. The directly centered target is $(1-\varepsilon)u_{c}$, which should not be confused with the dual logit coefficient in (75). This is an elementary inverse-softmax calculation and not a claim about feature-space neural collapse under label smoothing.
