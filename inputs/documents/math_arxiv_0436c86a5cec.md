---
url: https://arxiv.org/abs/2611.19041v1
published: 2026-11-14T00:33:30+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# Learning-Enhanced Reduce-Repair-Refine-Optimize Framework for Real-Time Train Platforming

Real-time train platforming under disruptions requires rapid revision of routing, platforming, and timing decisions. Dense traffic and shared infrastructure create tightly coupled conflicts, making real-time optimization computationally demanding. This paper proposes a learning-enhanced Reduce–Repair–Refine–Optimize framework that reduces and selectively relaxes the routing search space to balance computational efficiency, feasibility, and solution quality. The reduction stage constructs a restricted MILP by fixing selected routing decisions using route-specific predictive models and thresholds, thereby accounting for heterogeneity across routes. Two adaptive mechanisms subsequently modify the reduced search space: repair selectively releases route fixings to restore feasibility, while refinement releases additional fixings to recover routing alternatives and improve solution quality without reverting to the unrestricted problem. Computational experiments on real-life disrupted station-area instances show that the framework matches or improves upon a recent rTPP heuristic in more than 80% of instances within 60 s. Under the common 180 s budget, the framework obtains strictly better terminal incumbents than the unrestricted MILP in 56.7% of all instances and 77.4% of hard instances. Moreover, it obtains better terminal incumbents than an otherwise identical variant without refinement in 71.9% of hard instances. The results demonstrate that learning-based search-space reduction is most effective when the reduced search space remains adaptable during optimization, enabling high-quality feasible solutions within the real-time computation budget.

||
|---|

## 1 Introduction

Train station areas are particularly vulnerable to disruptions because dense traffic, complex track layouts, and limited routing and platform capacity create strong interactions among train movements. Disruptions can render the nominal timetable infeasible and require rapid revision of train routing, platforming, sequencing, and timing decisions. The resulting station-area rescheduling problem is commonly referred to as the real-time train platforming problem (rTPP) (García-Ródenas et al., 2024). The objective is to obtain a feasible and conflict-free operating plan within the limited computational budget after a disruption, while limiting deviations from the nominal timetable, including delays, platform changes, route changes, and cancellations. The computational complexity of the rTPP arises from the strong interdependence among routing, platforming, and timing decisions. Each additional routing alternative expands the set of potential route-platform assignments and train interactions, which in turn constrains feasible timing decisions. Consequently, finding a high-quality operating plan within the limited computation time available constitutes a challenging combinatorial optimization problem (COP).

Train routing and platforming have been studied across planning levels: strategic infrastructure capacity assessment (Zwaneveld et al., 1996), tactical routing and platform assignment Billionnet (2003); Caprara et al. (2011); Lusby et al. (2011), and operational applications, including platform assignment in response to short-term demand fluctuations (Yang et al., 2026) and real-time rescheduling under disruptions (Lusby et al., 2013; García-Ródenas et al., 2024). Within the real-time setting, the need to obtain high-quality feasible solutions under tight computational budgets has motivated heuristic and metaheuristic methods, search-space reduction strategies, and emerging learning-based approaches for the rTPP (García-Ródenas et al., 2024; Sehmisch et al., 2025; Sehmisch et al., 2026; Zhang et al., 2026; Gao et al., 2026). A recurring challenge is to obtain high-quality solutions within the limited computation time while retaining the detailed infrastructure representation and operational constraints needed to produce a feasible and conflict-free plan.A growing body of research has explored the use of machine learning (ML) in COPs to guide the optimization process and reduce computational effort (Bengio et al., 2021; Gasse and Lodi, 2022; Hızır et al., 2026; Rashedi et al., 2025). Learning-based methods have shown promising results across several problem classes, including the traveling salesman problem, maximum clique enumeration, and fixed charge transportation problem (Sun et al., 2021; Tayebi et al., 2022; Lauri et al., 2023; Spieckermann et al., 2025). However, their effectiveness is strongly problem-dependent (Ding et al., 2020; Gasse et al., 2019), and these results do not directly transfer to other COPs, including the rTPP.

For station-area rescheduling, ML-induced variable fixing has recently been explored to reduce the routing search space by predicting the stability of routes prescribed in the nominal timetable (Sehmisch et al., 2025; Sehmisch et al., 2026). A route is considered *stable* if all trains nominally assigned to it retain that route in the corresponding rescheduled solution. While these studies demonstrate the potential of learning-based search-space reduction, its use in the rTPP raises three important challenges: (i) route-specific variation in predictability, such that no single ML model performs uniformly well across routing decisions; (ii) infeasibility when prediction errors induce incorrect fixings that over-restrict the optimization problem; and (iii) solution-quality loss when the restricted problem remains feasible but excludes routing alternatives that could yield high-quality solutions.

Motivated by these challenges, we propose a multi-stage learning-and-optimization framework for the rTPP, referred to as the reduce–repair–refine–optimize (3RO) paradigm. The framework targets the routing decisions, which constitute a major source of combinatorial complexity. The reduction stage uses supervised ML at the route level to identify nominal routes expected to remain stable and fixes the associated routing binaries, thereby reducing the routing search space (Samà et al., 2016; Nygren et al., 2023; Sehmisch et al., 2025). Because ML-induced fixings may over-restrict the search space, the subsequent stages adapt this restriction through selective release of fixings. The repair stage releases a subset of route fixings to restore feasibility when the reduced model is infeasible, whereas the refinement stage releases a targeted subset of additional fixings to expand the restricted feasible region and recover routing alternatives that may improve solution quality, without reverting to the unrestricted mixed-integer linear program (MILP). The resulting restricted MILP is then optimized within the available real-time computation budget.

The main contributions of the paper are as follows: (1) We propose a learning-enhanced 3RO framework for the rTPP that integrates predictive route fixing, feasibility repair, refinement, and optimization within a common real-time computation budget. (2) We formulate route-stability prediction as a heterogeneous binary-relevance task in which the model class and decision threshold are selected separately for each route label, thereby accounting for route-specific heterogeneity in predictive performance. (3) We introduce selective release of ML-induced route fixings as an adaptive mechanism for addressing two distinct consequences of learning-based search-space reduction: repair restores feasibility when the restricted MILP is infeasible, whereas refinement releases additional fixings to recover routing alternatives for solution-quality improvement. (4) We characterize the downstream effects of learning-based reduction and evaluate the resulting computational trade-offs. The analysis shows that infeasibility depends more strongly on which routing decisions are incorrectly fixed than on the aggregate number of prediction errors, with the fixings requiring release concentrating on a small subset of routes. We further compare alternative repair strategies, quantify the contribution of refinement to primal progress and terminal solution quality, and benchmark 3RO against both a recent rTPP heuristic and the unrestricted MILP. Under the common 180 s budget, 3RO obtains strictly better incumbents than the unrestricted MILP in 56.7% of all instances and 77.4% of the hard instances.

## 2 Literature Review

This study relates to two main research streams: real-time train platforming and learning-enhanced solution methods for COPs. The first stream focuses on solution approaches for the rTPP and draws selective broader rRTMP literature for solution mechanisms, such as decomposition, rerouting search, and route selection, that are relevant to managing the computational complexity of station-area rescheduling despite differences in problem scope and decision structure (Section 2.1). The second stream reviews learning-enhanced solution methods for COPs and provides the methodological context for how ML can support computationally challenging optimization problems (Section 2.2). Finally, Section 2.3 summarizes the resulting research gaps.

### 2.1 Real-time train platforming and related solution approaches

Early work on rTPP concentrated on platform reassignment and retiming, using exact optimization or heuristic search without explicitly optimizing train routes (Chakroborty and Vikram, 2008; Zhang et al., 2020). With routing incorporated, computational complexity has been mitigated through the decomposition of interrelated decisions or by limiting the optimization scope. Ning et al. (2019) construct an iterative decomposition into a platform-route assignment with predetermined train schedules and later adjust for conflicting trains, whereas Bai et al. (2021) implement event-driven feasibility assessment followed by route and platform reassignment. Alternative approaches employ temporal decomposition or sequential construction. Teng et al. (2024) utilize a rolling-horizon approach that addresses smaller subproblems over successive time periods, while García-Ródenas et al. (2024) develop a greedy constructive heuristic that sequentially optimizes train routing and scheduling while preserving earlier decisions.

In addition to rTPP-specific methodologies, associated rRTMP research decreases computational complexity by reducing the decision space examined during optimization. Acuna-Agost et al. (2011) integrate variable fixing with local branching to constrain deviations from the nominal timetable. Fischetti and Monaci (2017) utilize heuristic bound tightening and variable fixing to refine variable domains and reduce the routing alternatives available to each train. At the scope level, Van Thielen et al. (2018) establish a dynamic impact zone that focuses on conflict resolution on relevant trains and associated conflicts. Route-set reduction is explicitly outlined in the Train Routing Selection Problem (TRSP), which identifies a reduced set of alternate routes for each train prior to addressing the rRTMP (Samà et al., 2016; Pascariu et al., 2022; Pascariu et al., 2024). A related iterative method is presented in ROMA-based neighborhood search, which solves scheduling problems with predetermined routes and selectively modifies routing decisions through rerouting (D’Ariano et al., 2008; Corman et al., 2011; Samà et al., 2017).

Learning-based methods shift some computational effort to offline training and use the learned information to accelerate online rescheduling. In the context of rTPP, Zhang et al. (2026) employ a deep reinforcement learning policy to generate platforming and rescheduling decisions. Related studies in railway rescheduling combine learning with optimization by fixing selected decisions prior to optimizing, using reinforcement learning and supervised learning, respectively (Zhang et al., 2024; Su et al., 2024). Nygren et al. (2023) define a *core problem* at a high level of aggregation, where the optimization is limited to trains and related decisions that need to be rescheduled, while decisions outside the scope are fixed. More directly for the rTPP, Sehmisch et al. (2025); Sehmisch et al. (2026) implement a learning-driven approach to route reduction by predicting the stability of nominal routes in the rescheduled solution and subsequently adjusting the relevant route-selection binaries prior to optimization.

Overall, existing studies improve computational tractability through decomposition, sequential solution construction, and restriction of the rescheduling problem or its search space. The effectiveness of these methods depends on how much coordination and decision flexibility are preserved. Decomposition requires coordination across subproblems, sequential construction may limit the revision of prior decisions, and variable fixing may exclude alternatives needed for feasibility or objective improvement. The common challenge is therefore to reduce computational effort while preserving sufficient coordination and flexibility to obtain high-quality feasible solutions within real-time computation budgets.

### 2.2 Learning-enhanced solution methods for COPs

Learning-enhanced optimization integrates ML into an explicit optimization model or solution algorithm, either to support internal solver decisions or to restrict the optimization problem by identifying promising decision components (Bengio et al., 2021; Scavuzzo et al., 2024; Sehmisch et al., 2025). The latter, often referred to as learning-based problem reduction, is particularly relevant for time-critical combinatorial optimization: predictions from previously solved instances are used to remove, fix, or prioritize decision components before the resulting restricted problem is solved.

Beyond the railway domain, learning-based reduction has been applied by predicting relevant decision components and restricting the subsequent optimization accordingly, including vertices in clique problems (Sun et al., 2019; Lauri et al., 2023), edges in routing problems (Fitzpatrick et al., 2023), and partial variable assignments in MILPs (Ding et al., 2020; Nair et al., 2020). More recently, Spieckermann et al. (2025) formalize a reduce–then–optimize approach for the fixed-charge transportation problem and augment the predicted edge set with a greedily constructed feasible solution. Although this construction preserves feasibility before optimization, their results show that strong predictive scores can coexist with large optimality gaps when a solution edge falls just outside the retained set. In airline disruption recovery, Rashedi et al. (2025) prune the aircraft-recovery search space, while Hızır et al. (2026) impose learned crew-recovery restrictions through soft cuts, as hard enforcement was found to produce infeasible or low-quality solutions. The latter further show that downstream solution quality is more closely related to correctly identifying a small subset of solution-relevant decisions than to aggregate predictive performance. Related studies have also introduced explicit mechanisms to address infeasible learned decisions, including infeasibility elimination before variable fixing (Yilmaz and Büyüktahtakın, 2024) and optimization-based correction of ML predictions (Ojha et al., 2025).

Overall, these studies show that learning-based reduction can improve computational tractability, but aggregate predictive metrics alone do not fully characterize its effects on the subsequent optimization. These effects depend not only on the number of prediction errors but also on which decisions they affect.

### 2.3 Scientific gaps

The reviewed literature highlights several gaps that motivate the present study and are as follows:

1.  Existing rTPP and related railway rescheduling methods reduce computational effort through decomposition, sequential solution construction, and restrictions on the optimization scope or routing alternatives. Learning-based reduction shifts part of the restriction-selection process to offline prediction. However, limited attention has been given to adapting the resulting reduced search space during optimization when the imposed restrictions render the problem infeasible or exclude routing alternatives that could improve solution quality.

2.  Evaluations of learning-based reduction typically emphasize aggregate predictive metrics, runtime, and terminal solution quality. Evidence from related COPs nevertheless shows that similar predictive performance can lead to different optimization outcomes depending on which decisions are predicted incorrectly. Consequently, how prediction errors induce infeasibility, which fixings must be released to restore feasibility, and how recovering routing alternatives affects primal progress and terminal solution quality under a real-time computation budget remain insufficiently characterized in railway rescheduling.

3.  Learning-based reduction often applies a common model class and decision threshold across decision components. Although existing approaches recognize differences in predictability through component selection or classifier aggregation, component-specific selection of both the predictive model and decision threshold remains insufficiently examined. This is particularly relevant for the rTPP, where route labels may differ substantially in class balance and predictive performance.

## 3 Problem Description

We consider a station area composed of track segments, switches, platform tracks, and signaling, as illustrated in Figure 1(a). The physical station area infrastructure is represented as a mixed graph $\mathcal{G}^{\mathcal{I}}=(\mathcal{V},\mathcal{E},\mathcal{A})$, where vertices $\mathcal{V}$ denote track segments, including platform tracks; undirected edges $\mathcal{E}$ represent bidirectional movements; and directed arcs $\mathcal{A}$ represent one-way movements between adjacent segments, as determined by the track layout, switch positions, and signaling rules (see Figure 1(b)). Let $\mathcal{V}^{\mathrm{pf}}\subseteq\mathcal{V}$ denote the platform tracks $p_{k}$, and let $\mathcal{V}^{\mathrm{b}}\subseteq\mathcal{V}$ the entry vertices $e_{h}$ and exit vertices $s_{o}$; the remaining vertices represent intermediate track segments. A feasible train path on $\mathcal{G}^{\mathcal{I}}$ is an ordered sequence of adjacent vertices connected by edges or arcs from an entry vertex $e_{h}$ to an exit vertex $s_{o}$, passing through a platform track $p_{k}$. Because routing and platforming decisions are jointly determined, we decompose each feasible train path at the platform track $p_{k}$ into an inbound and an outbound route. An *inbound route* $r\in\mathcal{R}^{+}$ is a feasible path from an entry vertex to a platform track, and an *outbound route* $r\in\mathcal{R}^{-}$ is a feasible path from a platform track to an exit vertex, with $\mathcal{R}=\mathcal{R}^{+}\cup\mathcal{R}^{-}$. We denote by $\mathcal{V}(r)\subseteq\mathcal{V}$ the set of vertices traversed by route $r$. An inbound and an outbound route are *compatible* if they serve the same platform track. The resulting compatible inbound–outbound route pair defines a feasible train path from an entry vertex to an exit vertex via the common platform track.

(a) A station area representation

(b) Infrastructure-graph representation

Figure 1: Illustrative infrastructure and graph-based representation of a station-area train movement

The nominal timetable specifies, for each train $t\in\mathcal{T}$, its scheduled arrival and departure times, assigned platform track, and inbound-outbound route pair. For each route $r\in\mathcal{R}$, let $\mathcal{T}_{r}=\{t\in\mathcal{T}:r\text{ belongs to the inbound--outbound route pair assigned to }t\text{ in the nominal timetable}\}$. The set of nominal routes is then defined as $\mathcal{R}^{\mathrm{nom}}=\{r\in\mathcal{R}:\mathcal{T}_{r}\neq\emptyset\}$. For rescheduling, each train $t\in\mathcal{T}$ is associated with feasible inbound and outbound route sets $\mathcal{R}^{+}_{t}\subseteq\mathcal{R}^{+}$ and $\mathcal{R}^{-}_{t}\subseteq\mathcal{R}^{-}$, respectively, determined by its entry and exit vertices, direction, and platform-use restrictions. The compatible inbound–outbound route pairs in $\mathcal{R}^{+}_{t}\times\mathcal{R}^{-}_{t}$ constitute the routing and platforming alternatives available to train $t$. Routes in $\mathcal{R}\setminus\mathcal{R}^{\mathrm{nom}}$ may serve as rerouting alternatives during rescheduling.

Disruptions are modeled as the temporary unavailability of vertices, edges, or arcs in $\mathcal{G}^{\mathcal{I}}$, representing blocked tracks and restricted movements caused by switch or signaling failures. Such disruptions reduce effective station capacity and may render the nominal timetable infeasible. The resulting rTPP determines revised routing, platforming, sequencing, and timing decisions to obtain a feasible and conflict-free operating plan under the reduced station capacity. Let $u=(\alpha,\beta)$ denote the routing binaries, where $\alpha^{r}_{t}=1$ if train $t$ is assigned inbound route $r\in\mathcal{R}^{+}_{t}$, and $\beta^{r}_{t}=1$ if train $t$ is assigned outbound route $r\in\mathcal{R}^{-}_{t}$. All remaining variables are collected in $v=(d,q)$, where $d$ contains operational-deviation variables representing cancellations, modeled by assigning a dummy route, as well as delays, platform changes, and route changes, while $q$ contains auxiliary timing and sequencing variables. To keep the presentation compact, we express the rTPP in block-matrix form. For each constraint family indexed by $\kappa$, $A_{x}^{\kappa}$ denotes the coefficient matrix associated with variable block $x$ and $b^{\kappa}$, where applicable, denotes the corresponding right-hand-side vector. The rTPP can then be formulated as

$$\displaystyle\text{(rTPP)}\quad\min_{u,v}\quad \displaystyle c_{d}^{\top}d$$

$$\text{s.t.} \displaystyle A^{\mathrm{time}}_{u}u+A^{\mathrm{time}}_{v}v\geq b^{\mathrm{time}}$$

$$\displaystyle A^{\mathrm{flow}}_{u}u+A^{\mathrm{flow}}_{d}d=b^{\mathrm{flow}}$$

$$\displaystyle A^{\mathrm{head}}_{u}u+A^{\mathrm{head}}_{v}v\geq b^{\mathrm{head}}$$

$$\displaystyle A^{\mathrm{dev}}_{u}u+A^{\mathrm{dev}}_{v}v\leq d$$

$$\displaystyle u_{i}\in\{0,1\}\quad i\in B^{r}$$

$$\displaystyle v_{i}\in\{0,1\}\quad i\in B^{o}$$

$$\displaystyle v_{i}\in\mathbb{Z}_{+}\quad i\in I$$

$$\displaystyle v_{i}\in\mathbb{R}_{+}\quad i\in C$$

The objective (1) minimizes the weighted cost of operational deviations. The timing constraints (2) determine arrival and departure times within the station area and the resulting delays relative to the nominal timetable. The flow conservation constraints (3) ensure that each train is either assigned a compatible pair of inbound and outbound routes or cancelled. The headway constraints (4) enforce infrastructure-capacity and conflict-avoidance requirements for inbound, outbound, and crossing movements. Finally, constraints (5) define the deviation variables for platform and route changes relative to the nominal timetable. The index set $B^{r}$ corresponds to the routing binaries, whereas $B^{o}$, $I$, and $C$ define the binary, integer, and continuous components of $v$. The detailed MILP formulation of the station-area train rescheduling problem is provided in Appendix.

The computational cost of the rTPP is primarily driven by the number of routing variables and operational constraints (Pascariu et al., 2022), together with the strongly coupled structure induced by shared infrastructure and train interactions. Additional inbound and outbound route alternatives enlarge the binary routing space, while higher traffic density increases the number of sequencing and headway interactions (Corman et al., 2011). These effects are amplified under disruptions, which reduce the available station capacity and increase competition for the remaining routes and platforms. However, disruptions are often spatially localized (Van Thielen et al., 2018; Sehmisch et al., 2025), their operational effects are therefore typically concentrated on a subset of trains and route assignments. Consequently, many trains can retain their nominal routes, whereas rerouting is required primarily for trains affected directly or through propagated route, platform, and headway interactions. This structure provides the basis for route-stability prediction: nominal routes predicted to remain stable can be fixed, thereby reducing the routing search space while leaving the remaining routing decisions and all timing, sequencing, and deviation variables available for optimization.

## 4 Methodology

We propose a reduce–repair–refine–optimize (3RO) framework for solving the rTPP in real time. The framework combines learning-based search-space reduction with adaptive release of selected variable fixings to balance computational tractability, feasibility, and solution quality. It adopts an offline–online architecture, with model training conducted offline and reduction, repair, refinement, and optimization performed online. Figure 2 provides an overview of this architecture and the information flow between its offline and online phases.

In the offline phase, reference disruption instances are solved to obtain rescheduling solutions from which route-stability labels are derived. These labels are used to train route-specific binary classifiers that collectively constitute the *Scoper*. Online, the trained Scoper predicts which nominal routes remain stable for a disrupted rTPP instance. The reduction stage maps these predictions to a subset of routing binaries that are fixed to their nominal values, thereby reducing the routing search space and yielding the restricted MILP $\mathrm{rTPP}_{\mathrm{red}}$, with a smaller routing search space than the original rTPP (Section 4.1). Since ML-induced route fixings may render $\mathrm{rTPP}_{\mathrm{red}}$ infeasible, the repair stage is invoked when feasibility is not preserved (Section 4.2). It solves an auxiliary repair problem to identify and release a limited subset of route fixings, thereby restoring feasibility while preserving most of the ML-induced reduction. Once feasibility is established, the resulting restricted model and its incumbent are passed to the refinement stage (Section 4.3). The remaining route fixings may still exclude routing alternatives that could better accommodate disruption-specific routing, platforming, and headway interactions and thereby improve solution quality. Refinement therefore selectively releases additional active route fixings to recover such alternatives, yielding the refined model $\mathrm{rTPP}_{\mathrm{ref}}$. This expands the reduced routing search space while the model remains restricted relative to the original rTPP. Finally, the optimization stage solves $\mathrm{rTPP}_{\mathrm{ref}}$ within the remaining real-time computation budget to obtain a high-quality feasible solution.

Figure 2: Overview of the 3RO framework, consisting an offline learning and online solution process for rTPP

### 4.1 Learning-based search-space reduction

The reduction stage decreases the combinatorial complexity of the rTPP by fixing selected routing binaries $u=(\alpha,\beta)$. These variables are natural candidates for learning-based reduction because they define the discrete route-choice structure and largely determine the number of route-platform combinations and train interactions that must be resolved through headway and sequencing constraints. Route alternatives are indexed over the base infrastructure graph $\mathcal{G}^{\mathcal{I}}$, which provides a consistent route-label space across different disruption instances. The remaining variables $v=(d,q)$, including timing, sequencing, and operational-deviation decisions, remain endogenous MILP variables whose values are determined by the realized route, platform, and headway interactions.

The resulting search-space reduction is determined by the Scoper’s route-stability predictions. For each disruption instance, a binary outcome is predicted for every nominal route; the resulting prediction task is therefore formulated as a multi-label classification problem. We address this task using the binary-relevance strategy (Herrera et al., 2016), under which a separate binary classifier is trained for each route label.

#### 4.1.1 Offline training

The Scoper is trained offline using reference disruption instances and their corresponding rescheduling solutions obtained from the original rTPP, (1)–-(9). Each instance is described by spatial, temporal, and operational features, including the disruption location, affected routes, topological characteristics of the disrupted element, disruption start time, and number of affected trains. These features are constructed from the disruption declaration and the nominal timetable and are therefore available when 3RO is invoked online. The corresponding rescheduling solutions provide the route-stability labels. For each disruption instance $j$ and nominal route $r\in\mathcal{R}^{\mathrm{nom}}$, the binary label $y_{jr}$ indicates whether all trains nominally assigned to $r$ retain that route in the reference solution for instance $j$:

$$y_{jr}=\begin{cases}1,&\text{if route }r\text{ is retained,}\\ 0,&\text{otherwise}.\end{cases}$$

A positive label $y_{jr}=1$, therefore, indicates that route $r$ remains stable under the disruption instance $j$, whereas a negative label $y_{jr}=0$ indicates that at least one train nominally assigned to route $r$ requires rerouting. Since the rTPP may admit multiple optimal solutions, the labels are defined relative to the selected reference solution for each instance and may differ across alternative reference solutions. The resulting labels therefore provide a consistent, but not necessarily unique, representation of route stability.

Let $\mathcal{M}$ denote the set of candidate model classes. A separate classifier is trained for each model class $m\in\mathcal{M}$ and route label $r$ using five-fold cross-validation on the training data. Average precision (AP) is used as the performance criterion throughout offline training because it summarizes the precision–recall curve over the predicted probabilities without requiring a fixed decision threshold, which has not yet been selected at this stage. For a set of predictions ranked by decreasing predicted probability, AP is computed as $\mathrm{AP}=\sum_{n}(R_{n}-R_{n-1})\,P_{n}$, where $P_{n}$ and $R_{n}$ denote the precision and recall obtained when the $n$-th highest predicted probability is used as the cutoff, i.e., aggregating performance across all possible cutoffs rather than a single fixed decision threshold. Within the five-fold cross-validation procedure, AP is computed on the held-out predictions of each fold and averaged across folds to obtain the criterion used for recursive feature elimination and hyperparameter tuning. To reduce input dimensionality and improve generalization, recursive feature elimination (Guyon and Elisseeff, 2003; Haider et al., 2024) selects the most informative subset of the engineered features, while hyperparameters are tuned by grid search. For each trained classifier, two candidate decision thresholds are considered for converting predicted route-stability probabilities into binary predictions: the default threshold $\phi^{\mathrm{def}}$ and a route- and model-specific threshold $\phi_{r,m}^{\mathrm{ROC}}$, obtained from receiver operating characteristic (ROC) analysis (Fawcett, 2006) on the cross-validated predictions. The ROC-based threshold balances the true-positive rate, defined as the proportion of stable cases correctly classified, against the false-positive rate, defined as the proportion of potentially affected cases incorrectly classified as stable. Together, these thresholds form the candidate set $\Phi_{r,m}=\{\phi^{\mathrm{def}},\phi_{r,m}^{\mathrm{ROC}}\}$ used in the subsequent label-wise threshold selection procedure.

#### 4.1.2 Heterogeneous Scoper ensemble

We construct the heterogeneous Scoper by selecting the model class and decision threshold separately for each route label, thereby accommodating variation in predictive performance across labels. Model and threshold selection follows a two-step procedure using a validation set disjoint from the training data. First, the model class attaining the highest label-specific average precision ($\mathrm{AP}_{r}$) is selected:

$$m^{*}{(r)}=\arg\max_{m\in\mathcal{M}}\mathrm{AP}_{r}(m),$$

Here, $\mathrm{AP}_{r}(m)$ measures the threshold-independent ranking performance of model class $m$ for route label $r$; the same criterion is used for feature selection and hyperparameter tuning. Conditional on the selected model class $m^{*}(r)$, the threshold-selection step determines

$$\phi^{*}(r)=\arg\max_{\phi\in\Phi_{r,m^{*}(r)}}F_{1,r}\bigl(m^{*}(r),\phi\bigr),$$

where $F_{1,r}$ denotes the $F_{1}$-score for route label $r$, computed as the harmonic mean of precision and recall (Herrera et al., 2016). Ties in the model-selection step are resolved by applying the threshold-selection criterion to each tied model class and retaining the resulting model–threshold pairs with the highest $F_{1}$-score. If multiple model classes attain the same $F_{1}$-score, the tie is resolved using a predefined model-class priority, discussed in Section 5.3. The resulting heterogeneous Scoper is $\mathcal{S}=\{f_{r}^{m^{*}(r),\phi^{*}{(r)}}:r\in\mathcal{R}^{\mathrm{nom}}\}$, where $f_{r}^{m^{*}(r),\phi^{*}(r)}$ denotes the route-specific classifier and its associated decision threshold. The classifiers and thresholds are selected offline and remain fixed during online application.

#### 4.1.3 Online route fixing and restricted rTPP

In the online phase, the trained heterogeneous Scoper is applied to a newly observed disruption instance $j^{\prime}$. For each route label $r$, the route-specific classifier produces a stability probability $\hat{p}_{j^{\prime}r}\in[0,1]$, which is converted into a binary route-stability prediction using the corresponding decision threshold $\phi^{*}{(r)}$:

$$\hat{y}_{j^{\prime}r}=\begin{cases}1,&\text{if }\hat{p}_{j^{\prime}r}\geq\phi^{*}(r),\\ 0,&\text{otherwise}.\end{cases}$$

Routes are classified as stable if $\hat{y}_{j^{\prime}r}=1$ and as potentially affected otherwise. The route-level predictions are then mapped to train-level routing variables ($\alpha,\beta$) through the nominal timetable. If the nominal route of a train is predicted as stable, the corresponding inbound or outbound route-selection binaries are fixed to their nominal values. Variables associated with routes predicted as potentially affected remain unfixed and optimizable. Consequently, the routing search space is reduced by partially or fully restricting the routing alternatives available to individual trains. Figure 3 illustrates this reduction through a train–route compatibility graph, in which edges represent admissible train–inbound-route assignments and compatible inbound–outbound route pairs, while directed paths represent complete routing alternatives. To formalize these fixings, let $\mathcal{F}^{\mathrm{ML}}\subseteq B^{r}$ denote the set of route-selection binaries fixed by the Scoper, and let $\hat{u}_{i}\in\{0,1\}$ denote the corresponding nominal assignment for each $i\in\mathcal{F}^{\mathrm{ML}}$. The reduced rTPP is obtained by adding these fixing constraints to the original formulation:

$$\displaystyle\text{(\(\mathrm{rTPP}_{\mathrm{red}}\))}:\quad \text{(1)–(9)}$$

$$\displaystyle u_{i}=\hat{u}_{i}\quad\forall i\in\mathcal{F}^{\mathrm{ML}}$$

Since $\mathcal{F}^{\mathrm{ML}}$ contains only route-selection binaries, $\mathrm{rTPP}_{\mathrm{red}}$ reduces the routing search space while preserving the original objective, operational constraints, and domains of all unfixed variables. The unfixed routing variables and the remaining variables $v=(d,q)$ are therefore jointly optimized in the resulting restricted MILP. Because $\mathcal{F}^{\mathrm{ML}}$ is derived from route-stability predictions, two types of prediction error may arise. A false negative (FN) classifies a stable route as potentially affected and leaves the associated routing variable unfixed, thereby forgoing part of the attainable search-space restriction. A false positive (FP), in contrast, classifies an affected route as stable and imposes route fixings that may exclude routing alternatives needed in the rescheduled solution. Because waiting time, dwell time, and delay extensions are bounded in realistic railway operations, an incorrect fixing may induce route, platform, or headway conflicts that cannot be resolved by timing adjustments alone. Consequently, $\mathrm{rTPP}_{\mathrm{red}}$ may be infeasible even when the original rTPP remains feasible.

The predictions could alternatively be imposed as soft restrictions through an additional objective penalty. We retain hard route fixings because the original rTPP already penalizes deviation from the nominal routes through $\lambda_{\mathcal{R}}$ (see Appendix), while the learned fixings are intended to restrict the corresponding routing decisions. An additional soft penalty would therefore penalize the same route deviation twice, causing its effective cost to depend on the predicted route status and requiring calibration against the existing cost components. Hard route fixings provide an explicit search-space reduction without altering the original objective, with feasibility restored by repair and solution quality addressed by refinement.

(a) Original

(b) Reduced

Figure 3: Impact of full ($T_{1}$) and partial ($T_{2},T_{n}$) ML-induced route fixing on the routing search space.

### 4.2 Feasibility repair

The repair stage restores feasibility by selectively relaxing the ML-induced route-fixing constraints indexed by $\mathcal{F}^{\mathrm{ML}}$ in $\mathrm{rTPP}_{\mathrm{red}}$, while preserving all original operational constraints of the rTPP. We consider two repair strategies. The first is an iterative conflict-guided repair, which uses solver-identified conflicts to restrict the candidate fixings for relaxation. The second is a globally scoped repair, which considers all ML-induced route fixings simultaneously and is implemented through an increasing sequence of cardinality-restricted MILPs.

#### 4.2.1 Conflict-guided repair

The conflict-guided repair restricts each repair MILP to fixings implicated in the current infeasibility. Let $\mathcal{F}^{k}\subseteq\mathcal{F}^{\mathrm{ML}}$ denote the set of active ML-induced route fixings at repair iteration $k$, with $\mathcal{F}^{0}=\mathcal{F}^{\mathrm{ML}}$. The corresponding reduced model $\mathrm{rTPP}_{\mathrm{red}}^{k}$ enforces $u_{i}=\hat{u}_{i}$ for all $i\in\mathcal{F}^{k}$. When $\mathrm{rTPP}_{\mathrm{red}}^{k}$ is infeasible, the solver’s conflict refiner identifies a minimal set of mutually incompatible constraints and variable bounds. Let $\mathcal{J}^{k}$ denote the original rTPP constraints in this conflict, each represented as $g_{j}(u,v),\bowtie_{j},b_{j}$, where $\bowtie_{j}\in\{\leq,=,\geq\}$.

Let $\mathcal{Q}^{k}\subseteq\mathcal{F}^{k}$ denote the active fixings associated with routing variables that appear in at least one constraint of $\mathcal{J}^{k}$. Because the constraints in $\mathcal{J}^{k}$ and the fixings in $\mathcal{Q}^{k}$ are jointly infeasible, releasing an arbitrary fixing from $\mathcal{Q}^{k}$ need not resolve the conflict. The auxiliary repair MILP therefore considers only $\mathcal{Q}^{k}$ as release candidates and replaces their hard fixing constraints with release-controlled constraints controlled by binary release variables $\rho_{i}$:

$$\displaystyle(\mathrm{Repair}_{\mathrm{CG}}^{k})\quad\min_{u,v,\rho}\quad \displaystyle\sum_{i\in\mathcal{Q}^{k}}\rho_{i}$$

$$\text{s.t.} \displaystyle g_{j}(u,v)\bowtie_{j},b_{j} \displaystyle\forall j\in\mathcal{J}^{k}$$

$$\displaystyle u_{i}\leq\hat{u}_{i}+\rho_{i} \displaystyle\forall i\in\mathcal{Q}^{k}$$

$$\displaystyle u_{i}\geq\hat{u}_{i}-\rho_{i} \displaystyle\forall i\in\mathcal{Q}^{k}$$

$$\displaystyle\rho_{i}\in\{0,1\} \displaystyle\forall i\in\mathcal{Q}^{k}$$

$$\displaystyle(u,v)\in\mathcal{D}$$

At repair iteration $k$, the objective (13) minimizes the number of released fixings in $\mathcal{Q}^{k}$, thereby identifying a minimum-cardinality release that renders the current conflict subsystem satisfiable. For each $i\in\mathcal{Q}^{k}$, the binary variable $\rho_{i}$ determines whether the prescribed value of the route-selection variable $u_{i}$ is retained or released. Constraints (14) retain the original senses of the rTPP constraints contained in the conflict, while $\mathcal{D}$ denotes the variable domains defined in (6)–(9). Constraints (15) and (16) replace the hard fixing $u_{i}=\hat{u}_{i}$ with a release-controlled relation. If $\rho_{i}=0$, the fixing is enforced; if $\rho_{i}=1$, it is released and $u_{i}$ may take either value in its original binary domain. These constraints are used only in the auxiliary repair MILP. Because its objective contains no operational cost terms, the release variables neither alter the rTPP objective nor require calibration against its existing cost components. Only constraints associated with ML-induced fixings are eligible for release; no original rTPP constraint is relaxed.

After solving ($\mathrm{Repair}_{\mathrm{CG}}^{k}$), let $\rho^{k,*}$ denote the optimal release vector. The active fixing set is updated as $\mathcal{F}^{k+1}=\mathcal{F}^{k}\setminus\{i\in\mathcal{Q}^{k}:\rho_{i}^{k,*}=1\}$. Thus, only fixings selected from $\mathcal{Q}^{k}$ are removed; all remaining fixings are enforced in the subsequent model $\mathrm{rTPP}{\mathrm{red}}^{k+1}$. The resulting reduced model $\mathrm{rTPP}_{\mathrm{red}}^{k+1}$ is then re-examined for feasibility. Conflict identification and repair are repeated until feasibility is restored or the prescribed iteration limit is reached. Each successful repair iteration releases at least one fixing, so the active fixing set strictly decreases. Provided that every remaining infeasibility yields a nonempty candidate set $\mathcal{Q}^{k}$, the procedure requires at most $|\mathcal{F}^{\mathrm{ML}}|$ repair iterations. Upon successful termination, the remaining active fixing set is denoted by $\mathcal{F}^{\mathrm{R}}$.

#### 4.2.2 Global repair model

The conflict-guided repair restricts the release candidate to the current conflict and may require several iterations when infeasibility involves multiple interacting fixings. In contrast, the global repair considers all ML-induced route fixings in $\mathcal{F}^{\mathrm{ML}}$ simultaneously and identifies the minimum number that must be released to recover feasibility. This is measured by the Hamming distance between the routing vector $u$ and the prescribed values $\hat{u}$ over $\mathcal{F}^{\mathrm{ML}}$:

$$D_{\mathrm{H}}(u,\hat{u})=\sum_{\begin{subarray}{c}i\in\mathcal{F}^{\mathrm{ML}}\\ \hat{u}_{i}=0\end{subarray}}u_{i}+\sum_{\begin{subarray}{c}i\in\mathcal{F}^{\mathrm{ML}}\\ \hat{u}_{i}=1\end{subarray}}(1-u_{i}).$$

Because $u_{i},\hat{u}_{i}\in\{0,1\}$, each term equals one when $u_{i}$ differs from its prescribed value and zero otherwise. The global repair model is formulated as:

$$\displaystyle(\mathrm{Repair}_{\mathrm{G}})\quad\min_{u,v} \displaystyle D_{\mathrm{H}}(u,\hat{u})$$

$$\displaystyle\text{s.t.} \displaystyle\eqref{eq:trp_time}\text{--}\eqref{eq:trp_cont}$$

Model ($\mathrm{Repair}_{\mathrm{G}}$) minimizes the number of deviations from the prescribed values while enforcing all operational constraints and variable domains of the original rTPP. Since $u_{i}$ and $\hat{u}_{i}$ are binary, the Hamming-distance expression in (19) is linear and requires no auxiliary release variables; it corresponds to the distance function used in the feasibility pump (Fischetti et al., 2005). Because the rTPP contains big-$M$ coefficients in its disjunctive sequencing and headway constraints (see Appendix), we solve $\mathrm{Repair}{\mathrm{G}}$ as an integral MILP rather than apply a feasibility-pump scheme, whose alternation between LP optimization and rounding can exhibit pathological behavior in such formulations (Fischetti et al., 2005). For an optimal repair solution $(u^{\mathrm{R}},v^{\mathrm{R}})$, the retained fixing set is $\mathcal{F}^{\mathrm{R}}=\{i\in\mathcal{F}^{\mathrm{ML}}:u_{i}^{\mathrm{R}}=\hat{u}_{i}\}$, while fixings satisfying $u_{i}^{\mathrm{R}}\neq\hat{u}_{i}$ are released. Thus, all original rTPP constraints remain enforced, and only the ML-induced routing fixings may be released. Because feasibility is expected to require only a small number of releases, we solve the global repair through an increasing sequence of cardinality-restricted problems:

$$\displaystyle(\mathrm{Repair}_{\mathrm{G}}^{K})\qquad\min_{u,v}\quad \displaystyle D_{\mathrm{H}}(u,\hat{u})$$

$$\displaystyle\mathrm{s.t.}\quad \displaystyle\eqref{eq:trp_time}\text{--}\eqref{eq:trp_cont},$$

$$\displaystyle D_{\mathrm{H}}(u,\hat{u})\leq K.$$

The bound $K$ limits the number of fixings that may be released, while all fixings in $\mathcal{F}^{\mathrm{ML}}$ remain eligible for release. Constraint (22) has the form of a local branching constraint around $\hat{u}$, restricted here to the ML-induced fixings (Fischetti and Lodi, 2003). Starting from a small value, $K$ is increased until $\mathrm{Repair}_{\mathrm{G}}^{K}$ admits a feasible solution, indicating that feasibility can be restored by releasing at most $K$ fixings. Solving the first feasible model in this sequence to optimality yields the same minimum Hamming distance as $\mathrm{Repair}{\mathrm{G}}$. The $K$-values therefore need not be consecutive; they only control the successive sizes of the restricted repair region.

The global repair is a feasibility-restoration model rather than a rescheduling model. Its solution determines the repaired fixing set $\mathcal{F}^{\mathrm{R}}$ and provides a feasible starting solution for the subsequent refinement and optimization stages, in which the original rTPP objective is reinstated.

### 4.3 Interaction-guided refinement

The refinement stage recovers routing alternatives that may support high-quality feasible solutions but remain excluded after reduction and, when required, repair. Rather than releasing route fixings uniformly, refinement selectively relaxes the restricted MILP by releasing fixings associated with trains whose cancellations or positive waiting- or dwell-time extensions contribute to the incumbent rTPP objective value. The release set is extended to their interaction neighbors, since reducing these deviations may require coordinated routing changes among trains with shared infrastructure and operate in temporal proximity. Train interactions are represented by an interaction graph $\mathcal{G}^{\mathrm{int}}=(\mathcal{T},E^{\mathrm{int}})$, where each node represents a train and an edge $(t,\dot{t})\in E^{\mathrm{int}}$ indicates a potential interaction arising from spatial overlap between the trains’ feasible routes in $\mathcal{G}^{\mathcal{I}}$ and temporal proximity in the nominal timetable. The graph thus provides a compact representation of train pairs whose routing decisions are likely to be coupled.

Let $(u^{\mathrm{R}},v^{\mathrm{R}})$ denote the feasible incumbent available when refinement begins, obtained directly from the reduced model or after feasibility repair. Let $\mathcal{F}^{\mathrm{R}}\subseteq\mathcal{F}^{\mathrm{ML}}$ denote the route fixings that remain active, with $\mathcal{F}^{\mathrm{R}}=\mathcal{F}^{\mathrm{ML}}$ when no repair is required. The mapping $\tau:\mathcal{F}^{\mathrm{R}}\rightarrow\mathcal{T}$ assigns each fixing $i\in\mathcal{F}^{\mathrm{R}}$ to its associated train. Let $\mathcal{T}^{\mathrm{aff}}$ denote the trains that are canceled or have a positive waiting- or dwell-time extension relative to the nominal timetable in $(u^{\mathrm{R}},v^{\mathrm{R}})$. Their interaction neighborhood is $N(\mathcal{T}^{\mathrm{aff}})=\{\dot{t}\in\mathcal{T}:(t,\dot{t})\in E^{\mathrm{int}}\text{ for some }t\in\mathcal{T}^{\mathrm{aff}}\}$. The set of fixings selected for release is, $\mathcal{H}=\{i\in\mathcal{F}^{\mathrm{R}}:\tau(i)\in\mathcal{T}^{\mathrm{aff}}\cup N(\mathcal{T}^{\mathrm{aff}})\}$. The refined model retains all remaining fixings:

$$\displaystyle(\mathrm{rTPP}_{\mathrm{ref}}):\quad \text{(1)–(9)}$$

$$\displaystyle u_{i}=\hat{u}_{i} \displaystyle\forall i\in\mathcal{F}^{\mathrm{R}}\setminus\mathcal{H}.$$

Routing binaries indexed by $\mathcal{H}$ recover their original binary domains and are re-optimized, while all other active fixings remain enforced. Consequently, $\mathrm{rTPP}_{\mathrm{ref}}$ is a relaxation of the restricted model defined by $\mathcal{F}^{\mathrm{R}}$ and remains a restriction of the original rTPP. Because refinement removes only route-fixing constraints, the incumbent $(u^{\mathrm{R}},v^{\mathrm{R}})$ remains feasible for $\mathrm{rTPP}_{\mathrm{ref}}$, and its objective value provides an upper bound on the optimal value of the refined model.

### 4.4 Optimization

The optimization stage solves the current restricted rTPP under the original rTPP objective. The solver jointly optimizes all unfixed routing binaries and the remaining decision variables, while enforcing the retained route fixings. These fixings restrict the admissible routing assignments and concentrate the branch-and-bound search on the region retained by the preceding stages. Because the restricted model differs from the original rTPP only through additional route-fixing constraints, every feasible solution of the restricted model is also feasible for the original rTPP.

### 4.5 Online execution of 3RO

Let $\mathrm{rTPP}(\mathcal{F})$ denote the original rTPP augmented with the fixing constraints $u_{i}=\hat{u}_{i}$ for all $i\in\mathcal{F}$, where $\mathcal{F}$ is the current set of active route fixings. Algorithm 1 summarizes the online execution of 3RO under a common wall-clock budget $B$. Applying the trained Scoper to the disrupted instance produces the ML-induced route fixings $\mathcal{F}^{\mathrm{ML}}$. If $\mathrm{rTPP}(\mathcal{F}^{\mathrm{ML}})$ is feasible, we set $\mathcal{F}^{\mathrm{R}}=\mathcal{F}^{\mathrm{ML}}$; otherwise, the selected repair strategy seeks a retained set $\mathcal{F}^{\mathrm{R}}\subseteq\mathcal{F}^{\mathrm{ML}}$ for which $\mathrm{rTPP}(\mathcal{F}^{\mathrm{R}})$ is feasible. Let $(u^{\mathrm{inc}},v^{\mathrm{inc}})$ denote the best feasible incumbent maintained during online execution. Once feasibility of $\mathrm{rTPP}(\mathcal{F}^{\mathrm{R}})$ has been established, the model is solved under the original rTPP objective to obtain the initial incumbent used by refinement.

Starting from $\mathcal{F}\leftarrow\mathcal{F}^{\mathrm{R}}$, refinement alternates selective fixing release and optimization. At each iteration, the interaction-neighborhood rule uses the current incumbent to determine a release set $\mathcal{H}\subseteq\mathcal{F}$. If $\mathcal{H}\neq\emptyset$, the active set is updated as $\mathcal{F}\leftarrow\mathcal{F}\setminus\mathcal{H}$ and the resulting restricted model is optimized; the updated incumbent then guides the next refinement iteration. If $\mathcal{H}=\emptyset$, no additional fixings are released. Consequently, each refined model is a relaxation of its predecessor, and the corresponding feasible regions expand monotonically. Because each continuing iteration releases at least one active fixing, at most $|\mathcal{F}^{\mathrm{R}}|$ fixing-release iterations are possible. This common active-set representation links repair, which determines a retained fixing set, with refinement, which selectively releases additional fixings to recover routing alternatives.

The nested relaxations also permit incumbent transfer: removing fixing constraints preserves the feasibility of the current incumbent, which can therefore be supplied as a warm start to the subsequent model. For this minimization problem, retaining the best incumbent across successive optimization calls yields a nonincreasing sequence of incumbent objective values, although an individual time-limited solve need not produce an improvement.

Let $\ell$ denote the elapsed wall-clock time from the start of online execution, and let $b_{\mathrm{init}}$ and $b_{\mathrm{ref}}$ denote the solve-time limits for the initial restricted model and each refined model, respectively. All online stages contribute to $\ell$, and every solver call is capped by the remaining time $B-\ell$, ensuring that the total online computation does not exceed $B$. The initial restricted model is solved for at most $\min\{b_{\mathrm{init}},B-\ell\}$, and each refined model for at most $\min\{b_{\mathrm{ref}},B-\ell\}$. If $\mathcal{H}=\emptyset$, the current restricted model is solved for up to the remaining time $B-\ell$.

If repair fails to restore feasibility, all active route fixings are released and the unrestricted rTPP is solved using the remaining budget. If no feasible incumbent is obtained within the initial solve-time limit, the same restricted model continues to be solved using the remaining time. Once a feasible incumbent is available, the procedure operates as an anytime method and returns the best incumbent available at termination.

Algorithm 1 Online execution of 3RO under a fixed wall-clock budget

0:  Disrupted instance $j^{\prime}$; trained Scoper; time-budget parameters: $B$, $b_{\mathrm{init}}$, and $b_{\mathrm{ref}}$

0:  Best feasible incumbent $(u^{\mathrm{inc}},v^{\mathrm{inc}})$ found within $B$

1:  Start the timer; let $\ell$ denote the elapsed time and initialize with no feasible incumbent

2:  Apply the trained Scoper to $j^{\prime}$, construct $\mathcal{F}^{\mathrm{ML}}$ and set $\mathcal{F}\leftarrow\mathcal{F}^{\mathrm{ML}}$ {Reduction; Section 4.1}

3:  if $\mathrm{rTPP}(\mathcal{F})$ is infeasible then

4:   Apply the selected repair strategy within $B-\ell$ {Repair; Section 4.2}

5:   if repair fails to restore feasibility then

6:    Set $\mathcal{F}\leftarrow\emptyset$ and solve $\mathrm{rTPP}(\mathcal{F})$ for $B-\ell$; update and return the incumbent

7:   end if

8:   Set $\mathcal{F}\leftarrow\mathcal{F}^{\mathrm{R}}$

9:  end if

10:  Solve $\mathrm{rTPP}(\mathcal{F})$ for $\min\{b_{\mathrm{init}},B-\ell\}$; update the incumbent {Optimize; Section 4.4}

11:  if no feasible incumbent is available then

12:   Continue solving $\mathrm{rTPP}(\mathcal{F})$ for $B-\ell$; update return the incumbent

13:  end if

14:  while $\ell<B$ do

15:   Determine $\mathcal{H}\subseteq\mathcal{F}$ from the current incumbent {Refinement; Section 4.3}

16:   if $\mathcal{H}=\emptyset$ then

17:    Continue solving $\mathrm{rTPP}(\mathcal{F})$ for $B-\ell$; update and return the incumbent

18:   end if

19:   Set $\mathcal{F}\leftarrow\mathcal{F}\setminus\mathcal{H}$

20:   Solve $\mathrm{rTPP}(\mathcal{F})$, warm-started with the incumbent, for $\min{b_{\mathrm{ref}},B-\ell}$; update the incumbent

21:  end while

22:  return $(u^{\mathrm{inc}},v^{\mathrm{inc}})$

## 5 Computational setup

This section describes the computational setup used to evaluate the proposed 3RO framework. We first introduce the case-study setting, including station infrastructure, nominal timetable, and disruption scenarios, followed by generation of the learning dataset and its partitioning into training, validation, and evaluation sets. The evaluation set is further stratified according to the computational effort required by the unrestricted MILP, distinguishing instances that are tractable within the real-time horizon from those requiring substantially longer solution times. The experimental protocol specifies the comparison of 3RO with the full CPLEX MILP under common real-time and extended computation limits. Finally, we summarize the implementation environment and solver settings used throughout the experiments.

### 5.1 Case-study and disruption scenarios

##### Infrastructure and timetable.

The computational study considers a medium-sized railway station in the German rail network with eight platform tracks and $|\mathcal{R}|=125$ predefined routes, of which $|\mathcal{R}^{\mathrm{nom}}|=72$ are used in the nominal timetable and remaining $53$ serve as rerouting alternatives. The timetable spans a six-hour operating period (05:00–11:00) with more than $250$ train movements and peak traffic of approximately $45$ trains per hour. Each train $t\in\mathcal{T}$ is characterized by its scheduled arrival and departure times, planned platform track, nominal inbound–outbound route pair, and its feasible route alternative $\mathcal{R}^{+}_{t}$ and $\mathcal{R}^{-}_{t}$, which contain $12$–$15$ alternatives per direction on average.

##### Disruption scenarios.

We consider two classes of capacity-reducing disruptions in the station area: switch failures and platform closures. A switch failure renders all routes traversing the affected switch unavailable for the duration of the disruption, whereas a platform closure removes a platform track together with its associated inbound and outbound routes. Both disruption types reduce the available routing and platforming capacity and intensify interactions between trains arising from route incompatibility, platform occupancy, and minimum headway requirements. However, as they differ in how the resulting capacity loss is distributed over the station topology, they are therefore retained as separate classes.

A disruption instance is characterized by its class, location, onset time, and duration. Candidate locations cover approximately 20% of the station infrastructure, with switch failures sampled three times as frequently as platform closures. Disruption durations range from $15$ to $120$ minutes in $5$-minute increments, following a right-skewed distribution that favors longer disruptions, which impose higher computational burden (Zhan et al., 2015). Onset times are sampled across the operating period with greater representation of peak traffic. The resulting scenario set therefore captures variation in disruption location, timing, and severity.

### 5.2 Learning and evaluation data

##### Reference solutions and learning data.

Each generated disruption instance is solved with the original rTPP MILP under a $4\%$ relative optimality-gap tolerance and a one-hour time limit, using fixed solver settings and a single thread to ensure reproducible reference solutions. Each instance-solution pair forms one learning sample. The input features follow the construction described in Section 4.1 and are derived exclusively from the disruption declaration and nominal timetable. The target vector contains one route-stability label for each of the $|\mathcal{R}^{\mathrm{nom}}|=72$ nominal routes, yielding a fixed-dimensional multi-label target. Since only reference solutions obtained within the one-hour time limit and satisfying the $4\%$ relative optimality-gap tolerance are retained, the route-stability labels are derived from near-optimal routing plans that are not necessarily proven optimal. Moreover, as discussed in Section 4.1, route-stability labels are defined relative to the selected reference solution and may therefore differ when alternative optimal routing plans exist.

The dataset comprises $2,412$ instances, partitioned into $1,586$ training, $600$ validation, and $226$ evaluation instances. The evaluation set is excluded from all model fitting and selection and contains previously unobserved combinations of disruption location, onset time, and duration. This provides an out-of-sample assessment of generalization to unseen disruption scenarios under spatial and temporal variation within the studied station.

##### Difficulty stratification.

The $226$ evaluation instances are stratified by the computational effort the original rTPP MILP requires to reach a $4\%$ relative optimality gap: at most $180$ s (easy), more than $180$ s but at most $360$ s (medium), and more than $360$ s or not reaching the target within the one-hour run (hard). This yields $74$ easy, $24$ medium, and $128$ hard instances. The stratification distinguishes instances solved within the real-time horizon from those requiring progressively greater computational effort, enabling the performance of 3RO to be examined as instance difficulty increases.

### 5.3 Experimental design

##### Solution approaches and time limits.

The computational study evaluates the proposed 3RO framework against three complementary reference approaches: the unrestricted MILP, a variant without refinement (2RO), and the greedy rTPP heuristic. The *unrestricted MILP* solves the original rTPP without ML-induced route fixings and serves as the full-model benchmark. The proposed *3RO* framework follows the reduce–repair–refine–optimize procedure described in Section 4. The *2RO* variant omits interaction-guided refinement and directly optimizes the restricted model obtained after reduction and, when required, repair. The initially reduced model represents the learned restriction induced by the Scoper; accordingly, 2RO follows reduce-optimize when this model is feasible and reduce-repair-optimize otherwise. Comparing 3RO with 2RO therefore isolates the specific contribution of refinement.

As an external rTPP benchmark, we implement the greedy heuristic of García-Ródenas et al. (2024) and adapt it to the infrastructure representation and operational requirements of the present problem. The underlying sequential solution procedure is retained, while the implementation is extended where necessary to ensure compatibility with the feasible routing alternatives, operational constraints, and objective function used in our experiments. This allows the heuristic and 3RO solutions to be evaluated under the same feasibility and solution-quality criteria.

The MILP-based approaches are evaluated under a common wall-clock budget of $B=180$ s (Samà et al., 2016; Pascariu et al., 2024). This budget represents the operational computation time available for obtaining a revised plan after the disruption is observed and covers the complete online phase defined in Section 4. For 2RO, the restricted model is optimized using the budget remaining after reduction and repair. Within 3RO, the initial restricted solve and each refined solve are limited to $b_{\mathrm{init}}=b_{\mathrm{ref}}=60$ s, subject to the remaining global budget. Extended full-MILP runs of up to 3,600 s provide a long-horizon solution-quality reference.

##### Scoper specifications.

The candidate model set is $\mathcal{M}={\mathrm{LR},\mathrm{RF},\mathrm{MLP}}$, comprising logistic regression, random forest, and multilayer perceptron classifiers. For each route–model pair, the candidate thresholds are the default value $\phi^{\mathrm{def}}=0.5$ and the ROC-based threshold $\phi^{\mathrm{ROC}}_{r,m}$. Residual ties in the route-specific model–threshold selection are resolved using the fixed priority RF$\rightarrow$MLP$\rightarrow$LR. For comparison, homogeneous Scoper baselines apply a single model class across all route labels, using either the default threshold or ROC-derived route-specific thresholds.

##### Repair strategies and settings.

For the global repair, the cardinality-restricted formulation is solved sequentially with $K=2,5$ and thereafter $K\leftarrow\min\{2K,|\mathcal{F}^{\mathrm{ML}}|\}$ until feasibility is restored. Because the Hamming-distance objective is integer-valued, an absolute MIP-gap tolerance strictly below one certifies optimality: once the incumbent–bound gap is below one, no better integer objective value can exist. The repair comparison includes the proposed conflict-guided and global strategies together with CPLEX FeasOpt as a solver-native benchmark. FeasOpt restores feasibility by minimizing a penalty associated with permitted relaxations of variable bounds or constraints. We allow only the bounds imposing ML-induced route fixings to be relaxed, assign them equal penalties, and retain all original rTPP constraints. Under minimum-sum mode, changing a fixed binary value requires a unit bound relaxation; hence, the FeasOpt objective corresponds to the number of released fixings.

##### Evaluation criteria.

The analysis addresses five aspects of the framework. First, the *learning performance* is evaluated through the route-level model–threshold pairs selected during validation and their out-of-sample macro-$F_{1}$ and macro-AP values relative to the homogeneous Scoper baselines. Macro-$F_{1}$ and macro-AP denote the unweighted mean across route labels of the per-route $F_{1}$ and average precision values, respectively, as introduced in Section 4.1. Second, the *learning-based reduction* is assessed through the fixing rate $|\mathcal{F}^{\mathrm{ML}}|/|B^{r}|$, false-positive fixings, and the frequency of feasibility repair. Together, these measures characterize the trade-off between reducing the routing search space and preserving feasible routing alternatives. Third, the *repair strategies* are compared in terms of repair time and the number of released fixings.

Fourth, the contribution of *refinement* is assessed by comparing 3RO with 2RO in terms of terminal solution quality and the timing of primal improvements. This comparison is further stratified according to whether the initially reduced model is feasible or requires repair, allowing the effect of refinement to be examined both after direct learned scope restriction and after feasibility restoration. Finally, the overall performance of 3RO is evaluated against the greedy rTPP heuristic and the unrestricted MILP. The comparison with the heuristic examines the evolution of feasibility and solution quality over the 180 s horizon, while the unrestricted-MILP comparison considers both the common 180 s horizon and the extended 3,600 s reference. Relative solution improvement is computed as $100\times(z^{\mathrm{ref}}-z)/max\{|z^{\mathrm{ref}}|,\epsilon\}$, where $z$ is the objective value of the evaluated solution approach, $z^{\mathrm{ref}}$ is the corresponding benchmark value, and $\epsilon>0$ prevents division by zero. Positive values indicate improvement over the reference.

##### Implementation

The framework is implemented in Python 3.9, and all MILP models are solved using IBM ILOG CPLEX 22.1.1. Logistic regression and random forest models are implemented using scikit-learn (Pedregosa et al., 2011), while the multilayer perceptron is implemented in TensorFlow/Keras (Abadi et al., 2016; Chollet and others, 2015). All experiments are conducted on a PC equipped with an AMD EPYC 7513 processor at 2.60 GHz and 256 GB of memory.

## 6 Results

This section presents the computational results for the proposed 3RO framework on a realistic rail station area. It evaluates how the learning-based reduction and the subsequent repair and refinement stages affect the computational performance and solution quality of 3RO. The analysis proceeds from the predictive behavior of the Scoper (Section 6.1) to its effects on the restricted MILP (Sections 6.2, 6.3 and 6.4) and, finally, to the performance of the complete framework under real-time budget (Section 6.5).

### 6.1 Route-level heterogeneity in prediction.

This section examines route-level heterogeneity in the Scoper from two complementary perspectives. We first characterize the model–threshold pairs selected across route labels and then assess the predictive gains of route-specific selection relative to the homogeneous Scoper baselines defined in Section 5.3.

Route-level configuration heterogeneity. We first examine whether the offline validation results support selecting the model class and threshold separately for each route label. Table 1 reports the composition of the selected model–threshold pairs across the $72$ nominal routes. All three model classes are represented, although RF is dominant, being selected for 63.9% of the labels, compared with 22.2% for LR and 13.9% for MLP. Threshold selection is more concentrated, with the default threshold $\phi^{\mathrm{def}}=0.5$ selected for 80.6% of the labels and the ROC-based threshold for the remaining 19.4%. The most frequent pair, RF with $\phi^{\mathrm{def}}=0.5$, accounts for only 48.6% of the labels. Thus, no single model–threshold pairs is selected for a majority of route labels, supporting the route-specific construction of the Scoper.

Table 1: Composition of the selected model–threshold pairs across the $|\mathcal{R}^{\mathrm{nom}}|=72$ route labels

|  | Threshold |  |  |
|---|---|---|---|
| Model class | $\phi^{\mathrm{def}}=0.5$ | $\phi^{\mathrm{ROC}}_{r,m}$ | Labels |
| RF | 48.6 | 15.3 | 46 |
| LR | 19.4 | 2.8 | 16 |
| MLP | 12.5 | 1.4 | 10 |
| Labels | 58 | 14 | 72 |

Predictive value of heterogeneous selection. We compare the heterogeneous Scoper with six homogeneous Scoper variants, obtained by applying one model class and one threshold rule across all route labels. Table 2 reports the difference $\Delta=\mathrm{HET}-\mathrm{HOM}$; where HET and HOM denote the metric values obtained by the heterogeneous Scoper and the corresponding homogeneous variant, respectively. Positive values therefore favor the heterogeneous Scoper. The differences are positive for both Macro-$F_{1}$ and macro-AP against every homogeneous variant and within every evaluation subset, indicating that the advantage of route-specific selection persists across difficulty levels.

RF provides the closest homogeneous alternative, with the smallest overall differences of $0.0047$ in Macro-$F_{1}$ and $0.0038$ in macro-AP, consistent with RF being selected for most route labels. The differences are substantially larger when LR or MLP is applied across all labels, reaching $0.1167$ in Macro-$F_{1}$ relative to LR with ROC-derived thresholds. Importantly, because macro-AP is threshold-independent, its consistently positive differences indicate that the advantage does not arise solely from route-specific threshold selection; selecting the model class by route label also improves probability ranking. Although the magnitude of the gain varies across homogeneous variants and difficulty levels, its direction remains consistent. Because the Scoper predictions determine the set of fixings $\mathcal{F}^{\mathrm{ML}}$, even small predictive differences can change which routing variables are fixed and, consequently, the feasible region of the reduced rTPP. The following analysis examines these downstream effects.

Table 2: Difference in prediction performance between the heterogeneous Scoper and homogeneous baselines (HET $-$ HOM) on the evaluation set.

|  |  |  | Homogeneous baseline |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|
| Metric | Evaluation set | $n$ | RF | LR | MLP |  |  |  |
|  |  |  | $\phi^{\mathrm{def}}=0.5$ | $\phi^{\mathrm{ROC}}_{r,m}$ | $\phi^{\mathrm{def}}=0.5$ | $\phi^{\mathrm{ROC}}_{r,m}$ | $\phi^{\mathrm{def}}=0.5$ | $\phi^{\mathrm{ROC}}_{r,m}$ |
| Macro-$F_{1}$-score | All | 226 | 0.0047 | 0.0052 | 0.0301 | 0.1167 | 0.0207 | 0.0566 |
| Easy | 74 | 0.0047 | 0.0179 | 0.0339 | 0.1181 | 0.0156 | 0.0394 |  |
| Medium | 24 | 0.0031 | 0.0128 | 0.0187 | 0.0670 | 0.0091 | 0.0649 |  |
| Hard | 128 | 0.0052 | 0.0052 | 0.0249 | 0.1144 | 0.0208 | 0.0736 |  |
| Macro-AP | All | 226 | 0.0038 | 0.0279 | 0.0209 |  |  |  |
| Easy | 74 | 0.0126 | 0.0123 | 0.0204 |  |  |  |  |
| Medium | 24 | 0.0114 | 0.0129 | 0.0318 |  |  |  |  |
| Hard | 128 | 0.0017 | 0.0377 | 0.0202 |  |  |  |  |

### 6.2 Downstream effects of learning-based reduction

This section examines the effect of FP predictions on the restricted rTPP, as the resulting route fixings may exclude routing alternatives needed to satisfy the operational constraints. We refer to an ML-induced route fixing arising from an FP prediction as an *FP fixing*. Table 3 shows that all $30$ instances without FP fixings remain feasible, whereas every instance requiring repair contains at least one FP fixing. However, repair incidence does not increase with the number of FPs: the repair share decreases from 57.45% among instances with a single FP to 27.08% among those with seven or more. The median fixing rate likewise exhibits no monotonic relationship with repair incidence. Hence, neither the number of FP fixings nor the overall fixing rate provides a reliable indication of whether repair is required.

Next, we examine the $77$ instances requiring fixing releases to quantify the extent to which FP fixings must be released to restore feasibility. Table 4 shows that, within this subset, instances with a single FP fixing require its release, whereas only a subset of FP fixings is generally released when multiple FPs are present. Across the $77$ instances, fewer than two FP fixings are released on average, accounting for 48.1% of all FP fixings in this subset. Thus, restoring feasibility generally requires releasing only a limited subset of FP fixings, while the remaining ML-induced route fixings can be retained.

The selective nature of these releases motivates examining their distribution across nominal route labels to determine whether they are broadly distributed or concentrated on particular routes. Figure 4 shows that the three route labels most frequently associated with releases account for 80.4% of all observed releases, while only 16 of the 72 nominal routes are associated with any release. Together, these results indicate that the feasibility impact of FP fixings depends more on which routing decisions are incorrectly fixed than on their number or overall fixing rate, with the required release concentrated on a small subset of nominal routes.

Table 3: Relationship among FP fixings, fixing rate, and repair indices across the 226 instances.

| FP | Instances | Median fixing | Instances requiring | Repair |
|---|---|---|---|---|
| fixings |  | rate (%) | repair | share (%) |
| 0 | 30 | 62.74 | 0 | 0.00 |
| 1 | 47 | 51.06 | 27 | 57.45 |
| 2–3 | 53 | 59.75 | 20 | 37.74 |
| 4–6 | 48 | 57.83 | 17 | 35.42 |
| $\geq 7$ | 48 | 69.55 | 13 | 27.08 |
| All | 226 | — | 77 | 34.07 |

Table 4: Extent of FP-fixing release by initial FP count across the instances requiring repair.

| FP | Instances | Mean released | FP release |
|---|---|---|---|
| fixings |  | FP fixings | share (%) |
| $1$ | 27 | 1.00 | 100.0 |
| $2$–$4$ | 23 | 2.13 | 81.6 |
| $5$–$8$ | 19 | 1.95 | 33.0 |
| $\geq 9$ | 8 | 3.12 | 28.4 |
| All | 77 | 1.79 | 48.1 |

Figure 4: Cumulative concentration of released FP fixings across nominal route labels

### 6.3 Comparison of repair strategies

This section compares the conflict-guided repair, global repair, and CPLEX FeasOpt in terms of computational effort and preservation of the ML-induced reduction. We first examine repair time across disruption-duration groups and then assess pairwise repair-time performance across matched instances. Disruption duration provides a relevant stratification because longer capacity reductions affect a larger portion of the timetable and may increase the number of interacting train movements and conflicting routing decisions. Repair times are evaluated relative to the common $180$ s real-time budget.

Figure 5: Computational effort of the different repair strategies across disruption-duration groups

Figure 5 shows that the differences in computational effort among the three repair strategies become more pronounced as disruption duration increases. For the 46–90 min and $>90$ min groups, conflict-guided repair exhibits substantially longer repair times and greater dispersion across instances, whereas global repair and FeasOpt remain comparatively stable. Further, timing decomposition shows that approximately 90% of the conflict-guided repair time is spent in CPLEX conflict refinement, indicating that conflict identification, rather than solving the auxiliary repair MILP, is its main computational bottleneck. Global repair avoids repeated conflict identification by treating the ML-induced fixing set jointly under the cardinality restriction and exhibits only a moderate increase in repair time with disruption duration. The pairwise results in Table 5 confirm that these differences are systematic: global repair and FeasOpt are faster than conflict-guided repair in all matched instances, while global repair is faster than FeasOpt in 81.9% of cases. Overall, global repair provides the most consistently low repair times, particularly for longer disruptions.

Table 5: Pairwise comparison of repair-time performance across matched instances.

| Comparison | Faster strategy | Share of instances (%) |
|---|---|---|
| Global repair vs. conflict-guided repair | Global repair | 100.0 |
| FeasOpt vs. conflict-guided repair | FeasOpt | 100.0 |
| Global repair vs. FeasOpt | Global repair | 81.9 |
|  | FeasOpt | 18.1 |

We next compare the number of released fixings to assess how much of the ML-induced reduction is preserved after feasibility restoration. Table 6 shows that global repair and FeasOpt preserve the ML-induced reduction to essentially the same extent, consistent with both minimizing the number of fixing changes required to restore feasibility. Conflict-guided repair releases substantially more fixings because its minimum-release decisions are made sequentially within conflict-local subsets; releases selected in earlier iterations remain removed even if they would not be required in a globally coordinated repair. These local decisions can therefore accumulate across iterations, leading to a considerably larger relaxation. Together with the repair-time results, this shows that global repair reduces computational effort while preserving the ML-induced reduction. Accordingly, global repair is used in all subsequent 2RO and 3RO experiments.

Table 6: Number of released ML-induced route fixings across repair strategies.

| Repair strategy | Mean releases | Median releases |
|---|---|---|
| Conflict-guided repair | 20.34 | 10 |
| Global repair | 2.86 | 2 |
| FeasOpt | 2.86 | 2 |

### 6.4 Effect of refinement on solution quality and primal progress

This section isolates the contribution of interaction-guided refinement by comparing 3RO with 2RO. Specifically, it examines whether selectively releasing additional route fixings improves primal solution quality sufficiently to offset the resulting expansion of the reduced routing search space within the fixed real-time budget. Results are reported both overall and conditional on the feasibility of the initially restricted rTPP, distinguishing refinement applied directly after reduction from refinement applied after feasibility restoration through repair.

This section isolates the contribution of interaction-guided refinement by comparing 3RO with 2RO. Specifically, it examines whether selectively releasing additional route fixings improves primal solution quality sufficiently to offset the resulting expansion of the restricted search space within the fixed real-time budget. Results are reported both overall and conditional on the feasibility of the initially restricted rTPP, distinguishing refinement applied directly after reduction from refinement applied after feasibility restoration through repair.

Performance is assessed along two complementary dimensions: terminal solution-quality improvement at $B=180$ s and primal progress, measured by the time required for 3RO to surpass the terminal 2RO incumbent. Let $z_{j^{\prime}}^{\mathrm{2RO}}(\ell)$ and $z_{j^{\prime}}^{\mathrm{3RO}}(\ell)$ denote the best incumbent objective values available at elapsed time, $\ell$ for instance $j^{\prime}$. Terminal performance is evaluated at $\ell=B$, with 2RO as the reference; positive values indicate that 3RO attains a better terminal incumbent, whereas negative values indicate that refinement does not recover sufficient improvement within the available budget. To measure primal progress, let $\pi_{j^{\prime}}^{\mathrm{2RO}}=\min\{\ell:z_{j^{\prime}}^{\mathrm{2RO}}(\ell)\leq z_{j^{\prime}}^{\mathrm{2RO}}(B)\}$ denote the first time at which 2RO attains its terminal incumbent, and let $\ell_{j^{\prime}}^{\mathrm{ref}}$ denote the start time of refinement. We define $\pi_{j^{\prime}}^{\mathrm{3RO},+}=\min\{\ell\in[\ell_{j^{\prime}}^{\mathrm{ref}},B]:z_{j^{\prime}}^{\mathrm{3RO}}(\ell)<z_{j^{\prime}}^{\mathrm{2RO}}(B)\}$ as the first post-refinement time at which 3RO strictly improves upon the terminal 2RO incumbent. The attainment-time difference is defined as $\Delta L_{j^{\prime}}=\pi_{j^{\prime}}^{\mathrm{3RO},+}-\pi_{j^{\prime}}^{\mathrm{2RO}}$. A negative value indicates that 3RO surpasses the benchmark before 2RO attains it, whereas a positive value indicates the additional time required by 3RO. If 3RO does not surpass the benchmark within $B$, $\Delta L_{j^{\prime}}$ is right-censored at $B-\pi_{j^{\prime}}^{\mathrm{2RO}}$; that is, $\Delta L_{j^{\prime}}>B-\pi_{j^{\prime}}^{\mathrm{2RO}}$.

Table 7 shows that refinement contributes to both feasibility groups. When the learned restriction is initially feasible, it improves the terminal incumbent in 75.6% of instances, with a median improvement of 38.69%, indicating that feasibility alone does not ensure that the restricted MILP retains sufficient routing alternatives for high-quality solutions. After repair, refinement still improves 66.0% of instances, with only one deterioration. These results separate the two adaptive roles of 3RO: repair restores feasibility, whereas refinement recovers additional routing alternatives for solution-quality improvement.

Table 7: Terminal effect of refinement by initial reduced-model feasibility

|  |  | 3RO relative to 2RO |  |  |  |
|---|---|---|---|---|---|
| Initial reduced model | $n$ | Better | Equal | Worse | Median improvement (%) |
| Feasible | 78 | 59 | 9 | 10 | 38.69 |
| Requires repair | 50 | 33 | 16 | 1 | 31.11 |
| All | 128 | 92 | 25 | 11 | 34.00 |

Figure 6: Terminal solution-quality improvement and attainment-time difference of 3RO relative to 2RO

Having established the terminal effect of refinement across the two feasibility groups, Figure 6 examines how the magnitude of these improvements relates to the time required to attain them across the 128 hard instances. Among instances for which 3RO surpasses the terminal 2RO incumbent, 55% attain this improvement with an attainment-time difference between 0 and 50 s. Six instances exhibit $\Delta L_{j^{\prime}}<0$, indicating that 3RO surpasses the terminal 2RO incumbent before 2RO itself first attains that value. Some improvements nevertheless require substantially longer computation. Instances with zero or negative terminal improvement are right-censored with respect to the attainment-time measure because 3RO does not surpass the terminal 2RO benchmark within $B$. These results illustrate the trade-off introduced by refinement: releasing additional route fixings can improve the attainable solution quality, but the expansion of the reduced routing search space must be exploited within the remaining real-time budget.

To assess whether the refinement gains observed within the 180 s real-time horizon persist with additional computation, we extend the comparison diagnostically to 60 min. Figure 7 reports the evolution of the primal advantage of 3RO over 2RO over this extended horizon. For each improvement threshold $\theta$, the curve gives the share of instances for which 3RO attains an advantage of at least $\theta$ percentage points and maintains this advantage thereafter. The resulting curves are therefore monotone and capture sustained rather than transient improvements. Within the 180 s real-time budget, refinement already provides a sustained advantage over 2RO for a large share of the instances: approximately 71% achieve at least 1 pp improvement, 59% at least 25 pp, and 36% at least 50 pp. Over the extended 60-min horizon, these shares increase to approximately 81%, 74%, and 48%, respectively. Thus, the gains from refinement are frequently substantial and persist beyond the real-time horizon.

Figure 7: Cumulative sustained solution-quality advantage of 3RO over 2RO

Most of the increase in sustained advantage occurs within the first several minutes. By approximately 10 min, the 1, 5, 10, and 25 pp curves are already close to their 60-min levels, while the remaining curves show only modest additional growth thereafter. This indicates diminishing returns from extending the computation horizon, although some instances still realize larger gains beyond the real-time budget. The 1 pp curve stabilizes at approximately 81% because, for the remaining 19% of instances, 2RO already attains the unrestricted-MILP optimum. This indicates that the ML-induced fixings preserve the routing decisions required for an optimal solution in these cases, leaving no further objective improvement available to refinement.

### 6.5 Comparison with heuristic and unrestricted optimization benchmarks

To position the computational performance of 3RO, we compare it with two complementary benchmarks: the recent rTPP heuristic of García-Ródenas et al. (2024) and the unrestricted MILP. The following comparisons examine the time-to-quality performance of 3RO relative to these two alternatives.

Comparison with a recent rTPP heuristic. The greedy heuristic emphasizes rapid feasibility attainment, requiring on average 0.7 s to obtain a feasible solution and less than 2 s to reach its final solution. This speed, however, does not translate into complete feasibility coverage: the heuristic returns a feasible solution for 216 of the 226 evaluation instances, whereas 3RO obtains feasible solutions for all instances within the real-time budget. Although 3RO does not match this immediate response, it closes the feasibility gap rapidly, with a median time to first feasible incumbent of 4.6 s. As shown in Table 8, about 90% of comparable instances have a feasible 3RO incumbent within 15 s, and all do so within one minute. Solution-quality gains emerge over the same early period: by 15 s, 3RO matches or improves upon the heuristic in more than half of the instances, with about one quarter achieving improvements of at least 25%.

Table 8: Evolution of 3RO feasibility and solution-quality relative to the greedy heuristic.

| Time | Feasible 3RO | Better | Equal | Improvement | Loss |  |  |  |
|---|---|---|---|---|---|---|---|---|
| (s) | (%) | (%) | (%) | $\geq 25\%$ | $\geq 50\%$ | $\geq 75\%$ | $\geq 25\%$ | $\geq 50\%$ |
| 5 | 52.3 | 11.7 | 20.6 | 11.7 | 7.5 | 4.7 | — | — |
| 15 | 91.1 | 29.0 | 26.6 | 25.7 | 17.8 | 10.3 | — | — |
| 30 | 96.3 | 45.3 | 27.6 | 40.2 | 30.8 | 21.0 | — | — |
| 60 | 100.0 | 53.7 | 27.1 | 46.7 | 36.0 | 28.0 | 15.5 | 13.2 |
| 120 | 100.0 | 59.3 | 26.2 | 56.1 | 43.5 | 31.3 | 11.5 | 9.3 |
| 180 | 100.0 | 63.1 | 25.7 | 58.9 | 46.3 | 33.6 | 8.4 | 6.2 |

The solution-quality profile shifts increasingly in favor of 3RO within the first minute. By 60 s, 3RO matches or improves on the heuristic in more than 80% of instances. More importantly, the gains are not concentrated around marginal improvements: among the instances in which 3RO outperforms the heuristic, approximately two-thirds achieve an improvement of at least 50%, and more than half improve by at least 75%. Thus, when 3RO improves upon the heuristic, the gain is frequently substantial rather than marginal. The inferior tail contracts as additional computation becomes available, indicating that some early quality disadvantages are resolved as the search progresses. Loss magnitudes are reported from 60 s onward because, before this point, some instances do not yet have a feasible 3RO incumbent and therefore do not admit a relative solution-quality comparison. Overall, the two approaches exhibit distinct computational profiles: the heuristic prioritizes near-immediate feasibility when successful, whereas 3RO requires more computation but achieves complete feasibility coverage and increasingly favors higher-quality incumbents within the real-time budget.

Comparison with the unrestricted MILP. We next compare 3RO with the unrestricted MILP to assess the computational effect of restricting the search space. The comparison is conducted across all 226 instances and, separately, the 128 hard instances, considering two computation horizons. The common 180 s horizon compares both approaches under equal wall-clock effort, while the 3,600 s benchmark quantifies the solution-quality trade-off relative to unrestricted optimization when substantially more computation time is available.

As shown in Figures 8 and 9, at the common 180 s horizon, 3RO obtains a strictly better incumbent than the unrestricted MILP in 56.7% of all instances and 77.4% of the hard instances. The gains are substantial in many cases: improvements of at least 40% occur in 36.1% of all instances and 43.8% of the hard instances. Including ties, 3RO is no worse than the unrestricted MILP in approximately 83% of both groups. The larger share of improvements among the hard instances indicates that, within the real-time computation horizon, the benefit of search-space restriction becomes more pronounced as instance difficulty increases.

Figure 8: Relative solution-quality improvement of 3RO over full-MILP benchmarks: All instances

Figure 9: Relative solution-quality improvement of 3RO over full-MILP benchmarks: Hard instances

The same comparison shows that the frequency of inferior 3RO solutions, indicated by negative relative-gap, remains nearly unchanged, at 16.9% across all instances and 16.5% among hard instances. The severity of these losses, however, increases with instance difficulty: losses exceeding 20% occur in 7.8% of all instances and 11.0% of the hard instances. Thus, the restricted search is not uniformly beneficial; when relevant routing alternatives remain excluded, the resulting solution-quality loss can be more pronounced for computationally difficult instances. Overall, instance difficulty amplifies the effect of search-space restriction: the frequency of deterioration remains stable, while both the observed gains and the magnitude of occasional losses increase.

Next, when the unrestricted MILP is allowed the extended 3,600 s horizon, the advantage of 3RO narrows, particularly for the hard instances, as shown in Figures 8 and 9. Nevertheless, the 180 s 3RO incumbent already matches the 3,600 s full-MILP incumbent in 28.1% of the hard instances, with a further 19.5% remaining within 5%. The stronger negative tail under the extended benchmark indicates that unrestricted optimization can recover additional solution quality when given substantially more computation time. Taken together, the two horizons characterize the intended trade-off of 3RO: restricting the search improves access to high-quality incumbents within the real-time budget, while potentially foregoing solutions that become attainable through prolonged unrestricted search.

### 6.6 Conclusion and future directions

This study develops 3RO, a reduce–repair–refine–optimize framework for real-time train platforming under disruptions. The framework uses offline learning to identify route fixings that reduce the routing search space while retaining the original rTPP objective and operational constraints for determining the rescheduling decisions. When the initial reduction renders the restricted rTPP infeasible, repair selectively releases route fixings to restore feasibility. Subsequently, interaction-guided refinement releases additional route fixings associated with operationally relevant trains to recover routing alternatives that may improve solution quality. Thus, 3RO adapts the reduced routing search space during the online solution process rather than relying solely on the initial learning-based reduction.

The computational results confirm that predictive performance alone does not fully characterize the effectiveness of learning-based reduction. Although the heterogeneous Scoper consistently outperforms the homogeneous variants, the downstream impact of FP fixings is strongly route-dependent: only 1.79 FP fixings are released on average to restore feasibility, and three route labels account for 80.4% of all observed releases. Interaction-guided refinement further improves the terminal incumbent in 71.9% of the hard instances, indicating that selectively recovering routing alternatives generally outweighs the additional computational effort associated with expanding the reduced routing search space. Relative to the recent greedy rTPP heuristic, 3RO requires more time to establish feasibility but closes this gap rapidly and, within the first minute, matches or improves upon the heuristic in more than 80% of the instances, with substantial improvements in many cases. Finally, against the unrestricted MILP under the real-time budget, the asymmetric distribution of incumbent improvement reveals a generally favorable but non-uniform time-to-quality trade-off: reducing the routing search space frequently directs computational effort toward high-quality incumbents, while the relatively small negative tail reflects the residual risk of excluding improving routing alternatives. Although this advantage narrows against the 3,600 s unrestricted MILP benchmark, the 180 s 3RO incumbent remains within $\pm 5\%$ in 47.6% of the hard instances. Thus, nearly half of hard instances attain comparable solution quality using one-twentieth of the computation time, while the remaining negative tail reflects the solution-quality cost of search-space reduction over longer horizons.

The findings also highlight a few limitations. First, route-stability labels are derived from a single reference solution and may therefore classify routes used in alternative optimal or near-optimal solutions as unstable. Second, the observed release patterns are conditional on the selected repair strategy: alternative minimum-cardinality release sets may retain different route fixings and consequently produce different post-repair feasible regions and downstream solution quality. Finally, the 3,600 s unrestricted MILP solution remains a finite-time incumbent; the extended comparison therefore assesses time-to-quality rather than proximity to global optimality.

These limitations suggest several directions for further research. Route stability could be derived from multiple reference solutions or solution pools to better represent alternative high-quality routings and support probabilistic or confidence-based labels. Extending the Scoper toward structured or graph-based models could capture dependencies among trains, routes, and infrastructure, while calibration and decision-aware training objectives could account for the asymmetric downstream impact of FP fixings. During the online phase, lexicographic repair could use the rTPP objective to break ties among minimum-cardinality release sets, thereby favoring repairs with greater downstream solution potential without increasing the number of releases. Similarly, refinement could incorporate adaptive release budgets and optimization- or learning-based candidate selection to target route fixings with high improvement potential. Finally, finite-time incumbent comparisons could be complemented by solver bounds, optimality gaps, and proven-optimal benchmarks for tractable instances.

## Appendix A MILP formulation of the rTPP

This appendix presents the complete MILP formulation of the rTPP underlying the 3RO framework and is used as the benchmark in the computational experiments. The sets, parameters, and decision variables are summarized in Tables 9 and 10.

Table 9: Notation of sets and parameters used in the MILP.

| Notation | Description |
|---|---|
| Sets |  |
| $\mathcal{T}$ | Scheduled trains |
| $\mathcal{T}_{o},\mathcal{T}_{s}$ | Originating and terminating trains |
| $\widetilde{\mathcal{T}},\mathcal{\bar{T}}$ | Train pairs running in the same / opposing direction that may generate conflicts |
| $\mathcal{Q}$ | Running directions of trains |
| $\mathcal{R}_{t}^{+},\mathcal{R}_{t}^{-}$ | Feasible inbound and outbound routes for train $t$ |
| $\mathcal{R}^{x}$ | Dummy routes used for cancellation |
| $\mathcal{P},\mathcal{P}_{t}$ | Platforms in the station area, feasible platforms for train $t$ |
| Parameters |  |
| $\lambda_{X},\lambda_{D},\lambda_{P},\lambda_{R}\in\mathbb{R}_{\geq 0}$ | Weights of the cost components in the objective function |
| $q_{t}$ | Running direction of train $t$ |
| $\tau^{+}_{t},\tau^{-}_{t}$ | Inbound and outbound running time of train $t$ |
| $p(r)$ | Platform associated with route $r$ |
| $\mu_{r\dot{r}}$ | 1 if inbound routes $r$ and $\dot{r}$ share the same entry vertex $e_{h}$; 0 otherwise |
| $\nu_{r\dot{r}}$ | 1 if $\mathcal{V}(r)\cap\mathcal{V}(\dot{r})\setminus\mathcal{V}^{\mathrm{b}}\neq\emptyset$ for inbound routes $r$ and $\dot{r}$; 0 otherwise |
| $\pi_{r\dot{r}}$ | 1 if inbound routes $r$ and $\dot{r}$ terminate at the same platform track; 0 otherwise |
| $\omega_{r\dot{r}}$ | 1 if $\mathcal{V}(r)\cap\mathcal{V}(\dot{r})\neq\emptyset$ for outbound routes $r$ and $\dot{r}$; 0 otherwise |
| $\zeta_{r\dot{r}}$ | 1 if $\mathcal{V}(r)\cap\mathcal{V}(\dot{r})\neq\emptyset$ for opposing routes $r$ and $\dot{r}$; 0 otherwise |
| $\eta_{r\dot{r}}$ | 1 if opposing routes $r$ and $\dot{r}$ intersect only at a platform track; 0 otherwise |
| $\hat{\alpha}^{r}_{t}$ | 1 if train $t$ is nominally assigned to inbound route $r$; 0 otherwise |
| $\hat{\beta}^{r}_{t}$ | 1 if train $t$ is nominally assigned to outbound route $r$; 0 otherwise |
| $\hat{p}_{t}$ | Nominally assigned platform of train $t$ |
| $\hat{a}^{e}_{t}$, $\hat{d}^{e}_{t}$ | Nominal arrival and departure times at the boundary vertex ($\mathcal{V}^{\mathrm{b}}$) |
| $\hat{a}^{p}_{t}$, $\hat{d}^{p}_{t}$ | Nominal arrival and departure times at the platform track |
| $\hat{w}^{e}_{t},\hat{w}^{p}_{t}$ | Nominal waiting time at the entry vertex and dwell time at the platform track |
| $\bar{w}^{e},\bar{w}^{p}$ | Maximum allowed waiting time at the entry vertex and dwell time at the platform track |
| $M$ | Sufficiently large constant |

Table 10: Notation of decision variables in the MILP.

| Notation | Description |
|---|---|
| Binary decision variables |  |
| $\alpha^{r}_{t}$ | 1 if train $t$ is assigned to inbound route $r$; 0 otherwise |
| $\beta^{r}_{t}$ | 1 if train $t$ is assigned to outbound route $r$; 0 otherwise |
| $\gamma^{r}_{t}$ | 1 if train $t$ is canceled i.e. assigned dummy route $r\in\mathcal{R}^{x}$; 0 otherwise |
| $\delta^{+}_{t},\delta^{-}_{t}$ | Indicator for inbound / outbound route change of train $t$ |
| $y_{t\dot{t}}$ | 1 if train $t$ enters the station area before train $\dot{t}$ at a shared entry vertex; 0 otherwise |
| $z_{t\dot{t}}$ | 1 if train $t$ departs before train $\dot{t}$ from a shared platform track; 0 otherwise |
| Continuous decision variables |  |
| $a^{e}_{t},d^{e}_{t}$ | Revised arrival and departure time of train $t$ at the boundary vertex |
| $a^{p}_{t},d^{p}_{t}$ | Revised arrival and departure time of train $t$ at the platform track |
| $\Delta p_{t}$ | Platform deviation of train $t$ from its nominal assignment |
| $\Delta w^{e}_{t},\Delta w^{p}_{t}$ | Deviation in waiting time at the entry vertex and in dwell time at the platform track |

Objective function.

$$\displaystyle\min \displaystyle\lambda_{X}\sum_{t\in\mathcal{T}}\sum_{r\in\mathcal{R}^{x}}\gamma^{r}_{t}+\lambda_{D}\sum_{t\in\mathcal{T}}\left(\Delta w^{e}_{t}+\Delta w^{p}_{t}\right)$$

$$\displaystyle+\lambda_{P}\sum_{t\in\mathcal{T}}\Delta p_{t}+\lambda_{\mathcal{R}}\sum_{t\in\mathcal{T}}\left(\delta^{+}_{t}+\delta^{-}_{t}\right),$$

The objective function minimizes the total weighted operational deviation from the nominal timetable. Here, $\gamma^{r}_{t}$ indicates cancellation of train $t$ via assignment to dummy route $r\in\mathcal{R}^{x}$; $\Delta w_{t}^{e}$ and $\Delta w_{t}^{p}$ represent additional waiting time at the entry vertex and additional dwell time at the platform track, respectively; $\Delta p_{t}$ measures the deviation from the nominal platform-track assignment; and $\delta_{t}^{+}$ and $\delta_{t}^{-}$ indicate changes from the nominal inbound and outbound routes, respectively. The weights represent the relative importance of cancellations ($\lambda_{X}$), delay-related deviations ($\lambda_{D}$), platform deviations ($\lambda_{P}$), and route changes ($\lambda_{\mathcal{R}}$), with $\lambda_{X}\gg\lambda_{D}>\lambda_{P}>\lambda_{\mathcal{R}}$. Timing constraints (25)–(29) enforce consistency among arrival, departure, dwell, and waiting times. Flow conservation constraints (30)–(32) ensure that each train is either cancelled or assigned a compatible pair of inbound and outbound routes. Headway constraints (33)–(43) enforce the required temporal separation between conflicting train movements over shared infrastructure. Operational deviation constraints (44)–(49) quantify changes from the nominal timetable in routing, platforming, and timing decisions. Finally, domain definitions (50)–(53) specify the integrality and feasible bounds of the binary and continuous decision variables.

Arrival and departure time constraints.

$$\displaystyle a^{e}_{t}\geq\hat{a}^{e}_{t}-M\sum_{r\in\mathcal{R}^{0}}\gamma^{r}_{t} \displaystyle\forall t\in\mathcal{T}$$

$$\displaystyle a^{p}_{t}\geq\hat{ap}_{t}-M\sum_{r\in\mathcal{R}^{0}}\gamma^{r}_{t} \displaystyle\forall t\in\mathcal{T}$$

$$\displaystyle d^{e}_{t}=a^{e}_{t}+\hat{w}^{e}_{t}+\Delta w^{e}_{t} \displaystyle\forall t\in\mathcal{T}$$

$$\displaystyle a^{p}_{t}=d^{e}_{t}+\tau^{+}_{t} \displaystyle\forall t\in\mathcal{T}$$

$$\displaystyle d^{p}_{t}=a^{p}_{t}+\hat{w}^{p}_{t}+\Delta w^{p}_{t} \displaystyle\forall t\in\mathcal{T}$$

Flow conservation.

$$\displaystyle\sum_{r\in R^{+}_{t}|p(r)=p}\alpha^{r}_{t}-\sum_{r\in R^{-}_{t}|p(r)=p}\beta^{r}_{t}=0 \displaystyle\forall t\in\mathcal{T},p\in\mathcal{P}_{t}$$

$$\displaystyle\sum_{r\in\mathcal{R}^{+}_{t}}\alpha^{r}_{t}+\sum_{r\in\mathcal{R}^{0}}\gamma^{r}_{t}=1 \displaystyle\forall t\in\mathcal{T}_{o}$$

$$\displaystyle\sum_{r\in\mathcal{R}^{+}_{t}}\alpha^{r}_{t}=1 \displaystyle\forall t\in\mathcal{T}\setminus\mathcal{T}_{o}$$

Inbound headway constraints.

$$\displaystyle d^{e}_{\dot{t}}\geq d^{e}_{t}+\epsilon-M[2-\alpha^{r}_{t}-\alpha^{\dot{r}}_{t}]$$

$$\displaystyle\qquad\forall(t,\dot{t})\in\widetilde{T}_{h},\;r\in\mathcal{R}^{+}_{t},\;\dot{r}\in\mathcal{R}^{+}_{\dot{t}},\;\mu_{r\dot{r}}=1$$

$$\displaystyle d^{e}_{\dot{t}}\geq a^{p}_{t}+\epsilon-M[3-y_{t\dot{t}}-\alpha^{r}_{t}-\alpha^{\dot{r}}_{\dot{t}}]$$

$$\displaystyle\qquad\forall(t,\dot{t})\in\widetilde{T},\;r\in\mathcal{R}^{+}_{t},\;\dot{r}\in\mathcal{R}^{+}_{\dot{t}},\;\nu_{r\dot{r}}=1$$

$$\displaystyle d^{e}_{t}\geq a^{p}_{\dot{t}}+\epsilon-M[2+y_{t\dot{t}}-\alpha^{r}_{t}-\alpha^{\dot{r}}_{t}]$$

$$\displaystyle\qquad\forall(t,\dot{t})\in\widetilde{T},\;r\in\mathcal{R}^{+}_{t},\;\dot{r}\in\mathcal{R}^{+}_{\dot{t}},\;\nu_{r\dot{r}}=1$$

$$\displaystyle d^{e}_{\dot{t}}\geq d^{p}_{t}+\epsilon-M[3-y_{t\dot{t}}-\alpha^{r}_{t}-\alpha^{\dot{r}}_{\dot{t}}]$$

$$\displaystyle\qquad\forall(t,\dot{t})\in\widetilde{T},\;r\in\mathcal{R}^{+}_{t},\;\dot{r}\in\mathcal{R}^{+}_{\dot{t}},\;\pi_{r\dot{r}}=1$$

$$\displaystyle d^{e}_{t}\geq d^{p}_{\dot{t}}+\epsilon-M[2+y_{t\dot{t}}-\alpha^{r}_{t}-\alpha^{\dot{r}}_{\dot{t}}]$$

$$\displaystyle\qquad\forall(t,\dot{t})\in\widetilde{T},\;r\in\mathcal{R}^{+}_{t},\;\dot{r}\in\mathcal{R}^{+}_{\dot{t}},\;\pi_{r\dot{r}}=1$$

Outbound headway constraints.

$$\displaystyle d^{p}_{t}\geq d^{p}_{\dot{t}}+\tau^{-}_{\dot{t}}+\epsilon-M[3-z_{t\dot{t}}-\beta^{r}_{t}-\beta^{\dot{r}}_{\dot{t}}]$$

$$\displaystyle\qquad\forall(t,\dot{t})\in\widetilde{T},\;r\in\mathcal{R}^{-}_{t},\;\dot{r}\in\mathcal{R}^{-}_{\dot{t}},\;\omega_{r\dot{r}}=1$$

$$\displaystyle d^{p}_{\dot{t}}\geq d^{p}_{t}+\tau^{-}_{t}+\epsilon-M[2+z_{t\dot{t}}-\beta^{r}_{t}-\beta^{\dot{r}}_{\dot{t}}]$$

$$\displaystyle\qquad\forall(t,\dot{t})\in\widetilde{T},\;r\in\mathcal{R}^{-}_{t},\;\dot{r}\in\mathcal{R}^{-}_{\dot{t}},\;\omega_{r\dot{r}}=1$$

Crossover headway constraints.

$$\displaystyle d^{e}_{t}\geq d^{p}_{\dot{t}}+\tau^{-}_{\dot{t}}+\epsilon-M[3-z_{t\dot{t}}-\alpha^{\dot{r}}_{\dot{t}}-\beta^{r}_{t}]$$

$$\displaystyle\qquad\forall(t,\dot{t})\in\overline{T},\;\dot{r}\in\mathcal{R}^{+}_{\dot{t}},\;r\in\mathcal{R}^{-}_{t},\;\zeta_{r\dot{r}}=1$$

$$\displaystyle d^{e}_{\dot{t}}\geq d^{p}_{t}+\tau^{-}_{t}+\epsilon-M[2+z_{t\dot{t}}-\alpha^{r}_{t}-\beta^{\dot{r}}_{\dot{t}}]$$

$$\displaystyle\qquad\forall(t,\dot{t})\in\overline{T},\;r\in\mathcal{R}^{+}_{t},\;\dot{r}\in\mathcal{R}^{-}_{\dot{t}},\;\zeta_{r\dot{r}}=1$$

$$\displaystyle d^{e}_{t}\geq d^{p}_{\dot{t}}+\epsilon-M[3-z_{t\dot{t}}-\alpha^{r}_{t}-\beta^{\dot{r}}_{\dot{t}}]$$

$$\displaystyle\qquad\forall(t,\dot{t})\in\overline{T},\;r\in\mathcal{R}^{+}_{t},\;\dot{r}\in\mathcal{R}^{-}_{\dot{t}},\;\eta_{r\dot{r}}=1$$

$$\displaystyle d^{e}_{\dot{t}}\geq d^{p}_{t}+\epsilon-M[2+z_{t\dot{t}}-\alpha^{\dot{r}}_{\dot{t}}-\beta^{r}_{t}]$$

$$\displaystyle\qquad\forall(t,\dot{t})\in\overline{T},\;r\in\mathcal{R}^{-}_{t},\;\dot{r}\in\mathcal{R}^{+}_{\dot{t}},\;\eta_{r\dot{r}}=1$$

Operational deviation constraints.

$$\displaystyle\Delta{p}_{t}\geq\alpha^{t}_{r}\times|p(r)-p^{0}_{t}| \displaystyle\forall t\in\mathcal{T},r\in\mathcal{R}^{+}_{t}$$

$$\displaystyle|\alpha^{r}_{t}-\hat{\alpha}^{r}_{t}|\leq M\delta^{+}_{t} \displaystyle\forall t\in\mathcal{T},r\in\mathcal{R}^{+}_{t}$$

$$\displaystyle|\beta^{r}_{t}-\hat{\beta}^{r}_{t}|\leq M\delta^{-}_{t} \displaystyle\forall t\in\mathcal{T},r\in\mathcal{R}^{-}_{t}$$

Bounds on operational deviation.

$$\displaystyle\Delta w^{e}_{t}\leq\bar{w}^{e}-\hat{w}^{e}_{t} \displaystyle\forall t\in\mathcal{T}$$

$$\displaystyle\Delta w^{p}_{t}\leq\bar{w}^{p}-\hat{w}^{p}_{t} \displaystyle\forall t\in\mathcal{T}$$

$$\displaystyle\Delta{p}_{t}\leq|P|-1 \displaystyle\forall t\in\mathcal{T}$$

Variable definition.

$$\displaystyle a^{e}_{t},\Delta w^{e}_{t},\Delta w^{p}_{t},\Delta{p}_{t}\in Z^{+}_{0} \displaystyle\forall t\in\mathcal{T}$$

$$\displaystyle d^{e}_{t},a^{p}_{t},d^{p}_{t}\geq 0 \displaystyle\forall t\in T$$

$$\displaystyle\alpha^{r}_{t},\beta^{r}_{t},\gamma^{r}_{t}\in\{0,1\} \displaystyle\forall t\in\mathcal{T},r\in\mathcal{R}$$

$$\displaystyle\delta^{+}_{t},\delta^{-}_{t}\in\{0,1\} \displaystyle\forall t\in\mathcal{T}$$
