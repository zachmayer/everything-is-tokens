---
url: https://arxiv.org/abs/2611.15507v1
published: 2026-11-11T14:02:55+00:00
source: arxiv
domain: science
license: CC0-1.0
---

# ReShap: Interpretable Reinforcement Learning for High-Dimensional Multi-Action Settings

Deep Reinforcement Learning (RL) plays a crucial role in tackling complex tasks, yet its reliance on deep neural networks makes the learned policies opaque. To enhance the trustworthiness of RL policies, existing work (e.g., the SILVER framework Li et al. (2025)) has focused on Shapley-based interpretability, but is typically restricted to low-dimensional state spaces, binary-action settings, and a single class of linear surrogate. We propose ReShap, a policy-distillation framework that extends Shapley-based interpretability to high-dimensional, multi-action environments. ReShap extracts compact feature representations from raw image observations, performs SHAP-based feature attribution to characterize how each feature contributes to the policy’s decisions, and distills the deep RL policy into an interpretable surrogate trained on the full set of (state, policy-action) pairs along the policy’s visited distribution. We instantiate the surrogate with three interpretable model families (decision trees, linear regression, and logistic regression) and compare their fidelity and task return. We evaluate ReShap on Atari and Box2D environments using three deep RL algorithms and conduct a human-subject study to assess the clarity and trustworthiness of the resulting policies. Results show that ReShap preserves competitive task performance, that decision trees generally outperform linear and logistic regression, and that linear regression is weakest in most settings.

## 1 Introduction

Deep Reinforcement Learning (RL) has emerged as a powerful paradigm for solving diverse and challenging tasks, ranging from strategic gameplay, such as AlphaGo Zero Shaheen et al. (2025), and Atari games Jang and Choi (2024), to robotic control Tang et al. (2025) and fine-tuning of Large Language Models (LLMs) Zhai et al. (2024). These advances are largely attributable to the representational power of Deep Neural Networks (DNNs), which excel at feature extraction and processing high-dimensional data. However, the opaque nature of DNNs poses significant challenges for understanding and interpreting the decision-making processes of RL agents Murad et al. (2024). This lack of transparency is particularly concerning in high-stakes applications, such as autonomous driving or healthcare, where opaque decisions can directly lead to accidents or harm.

To address this issue, Explainable RL (XRL) has emerged to help humans understand RL agents’ decisions, improving transparency and trust in high-stakes applications. Within XRL, two related but distinct concepts are often distinguished: interpretability and explainability. Interpretability refers to the intrinsic transparency of a model’s structure and operation Li et al. (2025), often achieved through simpler models such as decision trees Costa et al. (2024) or logistic regression Tahirovic and Krivic (2023), which render the policy self-explanatory. Approaches based on this concept are typically categorized as model-level explanation methods Cheng et al. (2025). Explainability, by contrast, involves post-hoc techniques that provide insights into the behavior of trained models, aiming to clarify or justify their decisions Li et al. (2025). These approaches include dataset-level explanation methods, which identify influential data in RL Cheng et al. (2025). A representative approach is Shapley Additive Explanations (SHAP) Lundberg and Lee (2017), which assigns feature importance values based on Shapley theory to provide local explanations Song et al. (2024). Recent XRL studies Beechey et al. (2023); Beechey et al. (2025) have applied SHAP to quantify the contribution of individual state features to RL value function outputs, demonstrating its effectiveness in providing meaningful explanations. However, these studies focus on a single aspect, either interpretability or explainability.

To combine model-level transparency with post-hoc analysis for a more comprehensive understanding of deep RL policies, Li et al. Li et al. (2025) propose a Shapley value-based Interpretable poLicy Via Explanation Regression (SILVER) framework. Although SILVER performs well in relatively simple environments such as CartPole and MountainCar, it relies on two key assumptions: first, that the observation space consists of discrete, well-defined features, which simplifies the computation of Shapley values; and second, that the policy operates in a binary action space, where action labeling at boundary points relies solely on geometric proximity. In complex environments with high-dimensional state spaces and large action spaces, both assumptions no longer hold. The lack of explicitly defined features makes direct SHAP analysis difficult, while multi-action scenarios render action modeling using geometric proximity infeasible. Other XRL studies have attempted to address these challenges in high-dimensional settings through decision-relevance visualization techniques (e.g., saliency maps) Greydanus et al. (2018), causal modeling Madumal et al. (2020), or by employing modified SHAP methods adapted for continuous environments Beechey et al. (2023) or specific applications such as counter-UAV systems Çetin et al. (2024). However, these approaches either fail to produce globally interpretable policies or lack systematic evaluation of the quality of the explanations. Therefore, there remains a pressing need for an XRL method capable of providing both interpretability and explainability in high-dimensional, multi-action environments.

To address these limitations, we propose ReShap, a framework that extends Shapley-based interpretability to multi-action and high-dimensional environments. Rather than fitting a surrogate on a small set of geometrically selected points, ReShap distills the RL policy directly from the full set of state-action pairs the policy produces along its visited distribution, so that the interpretable surrogate reflects the agent’s actual behavior. This design yields interpretable policies that remain consistent with the RL policy, even in visually complex domains.

This paper makes three primary contributions:

- Scalable Interpretability in High-Dimensional Environments: We extend SILVER to operate on visually rich Atari domains, where both the state and action spaces are significantly more complex than in low-dimensional control tasks. This extension enables SHAP analysis on compact feature representations learned from raw RGB observations, enhancing the framework’s scalability and robustness.

- Interpretable Policy Distillation with Multiple Surrogate Families: We distill the deep RL policy into interpretable surrogates trained on the full set of (state, policy-action) pairs drawn from the policy’s visited distribution, and we systematically compare three surrogate families (decision trees, linear regression, and logistic regression) in terms of fidelity to the RL policy and task return.

- Human-Centered Evaluation of Comprehensibility and Trust: We conduct a human-subject study to evaluate how the derived interpretable policy supports user understanding and trust. Through structured feedback, we assess the extent to which these models enhance the perceived transparency and reliability of RL agents’ decision-making processes.

Our approach follows the indirect paradigm, using policy distillation to transform deep RL policies into compact surrogate models for high-dimensional, multi-action environments, ensuring transparency without sacrificing performance. Our code is available at https://anonymous.4open.science/r/ReShap-E14E/.

## 2 Related Work

This section reviews related work on XRL methods in interpretability and explainability.

##### Interpretability.

Interpretability-oriented XRL improves transparency by expressing policies in human-understandable forms Glanois et al. (2024). Direct methods design interpretable controllers such as decision trees Mahbooba et al. (2021) or analytical formulas Hein et al. (2018), with recent advances in differentiable trees via distillation Gokhale et al. (2024). Indirect methods first train RL policies and then convert them into interpretable surrogates, e.g., VIPER Bastani et al. (2018) and PIRL Verma et al. (2018). Despite progress in interpretable policy representations, existing interpretability-oriented XRL approaches often struggle to scale to high-dimensional state spaces and multi-action settings without sacrificing performance.

##### Explainability.

Explainability-focused XRL methods analyze how training data influence policy learning. The influence function Koh and Liang (2017) estimates the effect of reweighting a sample on model parameters and can be extended to RL for assessing replay transitions. Shapley values Shapley (1953) provide a principled foundation for attribution. Extensions such as Data Shapley Ghorbani and Zou (2019) and FreeShap Wang et al. (2024) improve scalability and quantify each sample’s contribution to policy formation. Recent studies move beyond static attribution toward behavioral and counterfactual reasoning: process-mining methods Qian et al. (2025) expose sequential decision logic; SVERL Beechey et al. (2025) unifies behavioral and predictive perspectives; and counterfactual explainers Dong et al. (2025) illustrate how alternative actions change outcomes. However, most explainability-oriented XRL methods focus on post-hoc attribution or behavioral analysis, with limited ability to translate explanations into compact and reusable policy representations.

## 3 Preliminaries

### 3.1 Foundation of Reinforcement Learning

Reinforcement learning (RL) focuses on learning sequential decision-making policies through interaction with an environment Sutton and Barto (2018). The environment is commonly modeled as a Markov Decision Process (MDP), defined by the tuple

$$\displaystyle\mathcal{M}=(S,A,P,R,\gamma),$$

where $S$ denotes the state space, $A$ the action space, $P(s^{\prime}\mid s,a)$ the state transition probability, $R(s,a)$ the reward function, and $\gamma\in(0,1)$ the discount factor.

At each time step $t$, the agent observes a state $s_{t}\in S$ and selects an action $a_{t}\in A$ according to a policy $\pi$. The policy is defined as a mapping from states to actions or action distributions:

$$\displaystyle\pi(a\mid s)\;\triangleq\;{\Pr}^{\pi}(a_{t}=a\mid s_{t}=s).$$

A policy is deterministic if it outputs a single action for each state, and stochastic if it produces a probability distribution over actions. The objective of reinforcement learning is to learn a policy $\pi$ that maximizes the expected cumulative discounted return,

$$\displaystyle J(\pi)=\mathbb{E}_{\pi}\!\left[\sum_{t=0}^{\infty}\gamma^{t}R(s_{t},a_{t})\right],$$

where the expectation is taken over trajectories induced by the policy $\pi$ and the environment dynamics $P$.

In practical implementations, a state $s\in S$ is typically represented as a feature vector $s=\{s_{1},s_{2},\dots,s_{n}\}$. The policy output therefore depends on the joint contribution of multiple state features rather than any individual feature in isolation. This feature-based formulation naturally motivates the use of attribution methods to quantify the contribution of each state feature to the policy’s decision, which forms the foundation of the analysis presented in this work.

### 3.2 Shapley Values in Reinforcement Learning

Shapley values Das (2022) originate from cooperative game theory and provide a principled framework for attributing the output of a system to its individual components. Given a set of players $N=\{1,\dots,n\}$ and a characteristic function $v:2^{N}\rightarrow\mathbb{R}$ that assigns a value to each coalition, the Shapley value of player $i\in N$ is defined as

$$\phi_{i}(v)=\sum_{C\subseteq N\setminus\{i\}}\frac{|C|!(n-|C|-1)!}{n!}\bigl[v(C\cup\{i\})-v(C)\bigr],$$

where $!$ denotes the factorial function used to account for the combinatorial permutations of players, and $\phi_{i}(v)$ represents the expected marginal contribution of player $i$ over all possible coalition orderings.

In RL, a state $s\in S$ is typically represented as a feature vector $s=\{s_{1},s_{2},\dots,s_{n}\}$. These state features can be naturally interpreted as players in a cooperative game, while the policy output reflects the collective value generated by their joint contribution. Consequently, attributing a policy’s decision to individual state features can be formulated as computing their Shapley values. To apply Shapley values in this setting, it is necessary to define a characteristic function $v(C)$ that captures the policy output when only a subset of state features $s_{C}\subseteq s$ is observed. However, a trained policy $\pi(a\mid s)$ is generally undefined for partial inputs, and naive feature masking may result in out-of-distribution states and unreliable attributions.

To address this issue, we adapt an on-manifold characteristic function formulation Frye et al. (2021); Beechey et al. (2023); Beechey et al. (2025), which preserves the data distribution by marginalizing over the unobserved features conditioned on the observed subset. Specifically, for a deterministic policy $\pi:S\rightarrow A$, which outputs actions, the characteristic function is given by:

$$v^{\pi}(C):=\pi_{C}(s)=\sum_{s^{\prime}\in S}{\Pr}^{\pi}(s^{\prime}|s_{C})\pi(s^{\prime})$$

where $s^{\prime}=s_{C}\cup s_{C}^{\prime}$, and ${\Pr}^{\pi}(s^{\prime}|s_{C})$ is the probability of being in state $s^{\prime}$ given the partial state features $s_{C}$ observed under policy $\pi$. For a stochastic policy $\pi:S\times A\rightarrow[0,1]$, which outputs action probabilities, the characteristic function is:

$$v^{\pi}(C):=\pi_{C}(a\mid s)=\sum_{s^{\prime}\in S}{\Pr}^{\pi}(s^{\prime}\mid s_{C})\,\pi(a\mid s^{\prime}).$$

Figure 1: ReShap overview: the deep RL policy $\pi$ is rolled out to collect the states it visits together with the actions it takes; each state is encoded by a CNN feature extractor; SHAP attributes the contribution of every feature; and an interpretable surrogate (decision tree, linear regression, or logistic regression) is distilled on the full set of collected (state, action) pairs and evaluated by fidelity and episode return.

Algorithm 1 ReShap: Interpretable Policy Distillation

Input: Trained RL policy $\pi$, environment, number of rollout episodes $N$

Data: Interpretable model family $g$ (decision tree / linear / logistic regression)

Output: Interpretable surrogate policy $\hat{\pi}$

Step 1: Rollout Data Collection

Initialize dataset $D\leftarrow\{\}$

for *$e=1$ to $N$* do

   foreach *visited state $s_{t}$ in episode $e$* do

      $a_{t}\leftarrow\pi(s_{t})$ ; // Query RL policy for its action

      $x_{t}\leftarrow\text{CNN-Feature}(s_{t})$ ; // Compact feature vector

      $D\leftarrow D\cup\{(x_{t},a_{t})\}$ ; // Store the labeled state

Step 2: SHAP Feature Attribution

foreach *$(x_{t},a_{t})\in D$* do

   $\Phi_{s_{t}}\leftarrow\text{SHAP}(\pi,x_{t})$ ; // Per-feature contributions

Step 3: Interpretable Surrogate Distillation

$\hat{\pi}\leftarrow\text{Fit}(g,D)$ ; // Train surrogate on all (state, action) pairs

return *$\hat{\pi}$ as the interpretable surrogate policy*;

## 4 Methodology

Figure 1 illustrates the complete pipeline of ReShap. We train deep RL models using Stable-Baselines3 Raffin et al. (2021), a widely adopted RL framework, and employ a CNN-based feature extractor to obtain compact representations from raw RGB observations. Using the trained deep RL models, we roll out 1,000 episodes per environment to collect the states the policy visits together with the actions it takes, and we conduct SHAP analysis on these states to generate Shapley vectors that capture feature contributions to the agent’s decision-making. We then distill the policy into an interpretable surrogate trained on the collected state-action pairs, and subsequently conduct a human-subject study to evaluate the comprehensibility and trustworthiness of the derived policy. The overall workflow is summarized in Algorithm 1.

### 4.1 Feature Extraction

Figure 5 shows our CNN-based feature extractor, which converts stacked RGB Atari frames $(4,84,84)$ into a compact state vector of 16 features (visualized in Appendix C). Such low-dimensional representations are critical for achieving stable and efficient policy learning, as they distill high-dimensional visual inputs into task-relevant features while minimizing redundancy Echchahed and Castro (2025). This design is fully compatible with Stable-Baselines3, using the NatureCNN encoder within the CnnPolicy architecture.

### 4.2 SHAP Analysis

For each state $s\in S$, we compute the Shapley value of each feature $s_{i}$ under the policy $\pi$, denoted as $\phi_{i}(v^{\pi})$. This value represents the marginal contribution of feature $i$ to the policy’s output in state $s$, and is computed by substituting the characteristic function $v^{\pi}(C)$ from Eqs. (2) or (3) into the Shapley value definition in Eq. (1).

The resulting attributions $\phi_{i}(v^{\pi})$ quantify how each feature influences the policy’s action selection. For instance, in a two-action scenario ($A=\{a_{1}=-1,a_{2}=1\}$), a positive $\phi_{i}(v^{\pi})$ indicates that feature $s_{i}$ drives the policy toward action $a_{2}$, whereas a negative value favors action $a_{1}$. Features with identical marginal contributions receive the same Shapley value, revealing symmetries in the policy’s reasoning.

Finally, we aggregate the feature attributions into a per-state vector $\Phi_{s}=(\phi_{1}(v^{\pi}),\dots,\phi_{n}(v^{\pi}))$, which summarizes how each feature contributes to the policy’s action selection and provides the attribution basis used to explain the interpretable surrogates constructed next.

### 4.3 Interpretable Policy Construction

We construct the interpretable policy by distilling the deep RL policy $\pi$ into a compact surrogate. The complete procedure is presented in Algorithm 1. Rather than fitting the surrogate on a small set of specially selected states, we train it on the *full* set of state-action pairs that the policy produces along its visited distribution, which keeps the surrogate faithful to the behavior the agent actually exhibits. The construction proceeds in three stages:

- Rollout Data Collection: Roll out the trained policy and record every visited state together with the action the policy takes.

- SHAP Feature Attribution: Compute a Shapley vector for each collected state to explain how features drive the policy’s decisions.

- Interpretable Models Fitting: Fit decision trees, linear regression, and logistic regression on the full collected dataset to approximate the policy.

#### 4.3.1 Rollout Data Collection

We roll out the trained policy $\pi$ for $N$ episodes and record every visited state together with the action chosen by the policy, $(s_{t},\pi(s_{t}))$. Each state is passed through the CNN feature extractor to obtain its compact feature vector $x_{t}$, yielding a labeled dataset

$$D=\{(x_{t},a_{t})\},\qquad a_{t}=\pi(s_{t}).$$

Because the labels are taken directly from the RL policy on the states the policy itself visits, $D$ is behaviorally consistent with $\pi$ by construction and covers the state region the agent actually encounters.

#### 4.3.2 SHAP Feature Attribution

For each collected state we compute its Shapley vector $\Phi_{s}\in\mathbb{R}^{n}$, as described in the SHAP Analysis section, where each entry quantifies the marginal contribution of a feature to the policy’s decision. These attributions are used to analyze and explain the policy’s feature dependence and to make the resulting surrogates human-readable; they are not used to sub-select the training states.

#### 4.3.3 Interpretable Models Fitting

We fit an interpretable surrogate $\hat{\pi}$ on the full labeled dataset $D$. Unlike Li et al. Li et al. (2025), who employ linear regression exclusively, we explore three interpretable model families to capture different aspects of policy behavior: a decision tree exposes hierarchical if–then reasoning patterns, linear regression yields direct coefficient-based explanations, and logistic regression represents softmax probabilities among actions. Fitting on the full visited state-action distribution, rather than on a sparse set of selected points, allows the surrogate to approximate the policy across the states the agent actually encounters.

### 4.4 Human Study

To assess the interpretability and trustworthiness of our framework, we conduct a human-subject study, following recent XRL evaluation standards Kohler et al. (2025); Alabdulkarim et al. (2025). The study consists of two tasks designed to measure participants’ ability to comprehend and trust interpretable policy.

#### 4.4.1 Policy Comprehension Task

Participants are presented with selected states from Atari environments, together with the corresponding interpretable policy. They are asked to manually infer which action the agent would take based on interpretable policy, following the policy interpretability protocol proposed by Kohler et al. Kohler et al. (2025). This task evaluates how effectively humans can understand and predict the agent’s actions based on interpretable policy.

#### 4.4.2 Trust Calibration Task

Participants are presented with paired gameplay clips of agents acting under either the original policy or a fixed interpretable policy. They are asked to rate how much they trust each agent’s decisions using a 5-point Likert scale, adapted from the interpretability evaluation survey implemented by Sarch et al. Sarch et al. (2025). This task assesses how reliably and consistently humans perceive the surrogate policy compared to the original policy.

(a) MsPacman DQN – SHAP value

(b) MsPacman A2C – SHAP value

(c) MsPacman PPO – SHAP value

Figure 2: Mean absolute SHAP value of each feature for MsPacman under different algorithms (DQN, A2C, PPO). The A2C rollout is single-action, so its SHAP attributions are negligible (note the axis scale).

## 5 Experiments

To evaluate the effectiveness of ReShap, we perform experiments. Our experiments consist of four steps:

1.  Training deep RL agents and collecting trajectories in two Atari environments and one Box2D environment.

2.  Applying SHAP analysis to quantify feature contributions to agents’ decisions and to construct interpretable policies.

3.  Comparing the performance of the interpretable policies against their corresponding RL policies.

4.  Evaluating the clarity and trustworthiness of the interpretable policies through human-subject study.

All Atari environments are wrapped using the Atari Wrappers from Stable-Baselines3, which clip rewards to $[-1,0,1]$ by its sign for training stability.

### 5.1 Baseline

Baseline experiment is conducted by applying ReShap to the CartPole environment; detailed results are provided in Appendix D.

### 5.2 Visualization

For visualization purposes, we utilize a mutimodal LLM (e.g., Gemini 2.5 Pro) to generate natural language explanations for our interpretable policies. The corresponding prompts for decision tree, linear regression, and logistic regression are provided in Appendices K,  N,  Q.

(a) MsPacman

(b) RoadRunner

(c) LunarLander

Figure 3: Episode return of the interpretable surrogates as a percentage of the original RL policy’s return, under full-distribution distillation, for MsPacman, RoadRunner, and LunarLander. Bars are grouped by RL algorithm (DQN, A2C, PPO), one bar per surrogate; the A2C logistic-regression bar is omitted where the rollout contains fewer than two distinct actions.

### 5.3 Atari & Box2D

#### 5.3.1 MsPacman

The MsPacman environment is a maze-based Atari game where the agent navigates to collect rewards and avoid ghosts. The observation space consists of high-dimensional RGB frames showing MsPacman, pellets, fruits, and ghosts. The action space includes 9 discrete movements with or without the fire button. The agent gains rewards for consuming pellets and fruits, and receives a penalty when caught by a ghost. The goal is to maximize the cumulative score through strategic navigation.

We sample state distributions from 1000 episodes collected by each deep RL algorithm. For every sampled state, we compute the Shapley values of its features using Eq. (1), thereby obtaining a Shapley vector that quantifies the contribution of individual features to the policy’s decision. Figure 2 presents the mean absolute Shapley value of each of the 16 features for Deep Q-Network (DQN), Proximal Policy Optimization (PPO), and Advantage Actor-Critic (A2C), respectively.

We then roll out each RL policy and record all visited states together with the policy’s chosen actions, forming a labeled dataset of $(\text{state},\pi(\text{state}))$ pairs. Finally, we fit decision trees, linear regression, and logistic regression on this full dataset to obtain interpretable policies for DQN, PPO, and A2C.

##### Decision Tree.

Figures 17, 17, and 19 illustrate decision trees for PPO, A2C, and DQN, respectively.

Taking PPO as an example, consider an example state $S_{1}$ in Figure 6a. Starting from the root node of Figure 17, the decision process proceeds as follows, with the traced path highlighted in red:

1.  At the root node, check $F_{13}\leq 0.81$.
    Since $6.81>0.81$, move to the right child.

2.  Next, check $F_{7}\leq 1.97$.
    Since $0.00\leq 1.97$, move to the left child.

3.  Then, check $F_{11}\leq 20.08$.
    Since $11.71\leq 20.08$, move to the left child and reach a leaf: $\boxed{\text{class}=a_{7}}$, which corresponds to $\boxed{\text{action}=7}$.

Appendix L shows decision tree’s natural language explanation in MsPacman PPO.

##### Linear Regression.

Table 4 illustrates the interpretable policy boundaries derived from linear regression for PPO, A2C, and DQN. Here, $x_{1}$ through $x_{16}$ represent the 16 state features used in the analysis.

Taking PPO as an example, consider an example state $S_{2}$ in Figure 6a whose nonzero features are $x_{6}=8.85$, $x_{9}=4.40$, $x_{11}=8.25$, and $x_{13}=12.54$. Substituting into the decision boundary in Table 4, we obtain:

$$\displaystyle f(x) \displaystyle=5.68-(4.19\times 10^{-1})\times 8.85$$

$$\displaystyle+(1.90\times 10^{-1})\times 4.40+(6.51\times 10^{-2})\times 8.25$$

$$\displaystyle+(2.72\times 10^{-1})\times 12.54\approx 6.76.$$

Rounding to the nearest integer and clipping to the valid action range yields $\boxed{f(x)=7}$, which corresponds to $\boxed{\text{action}=7}$.

Although actions are discrete, linear regression serves as a continuous decision boundary function. Its outputs are discretized (by rounding to the nearest valid action index) to recover action indices, yielding a concise and interpretable mapping from state features to actions.

For linear regression’s natural language explanation in MsPacman PPO, please refer to Appendix O.

##### Logistic Regression.

Table 7, Table 8, and Table 9 illustrate the interpretable policy boundaries derived from logistic regression for PPO, A2C, and DQN.

Taking PPO as an example, consider an example state $S_{3}$ in Figure 6a. Substituting its feature values into the corresponding decision boundaries in Table 7, we obtain the following logits:

$$\displaystyle f_{0}(x) \displaystyle\approx 3.84,\quad f_{6}(x)\approx 4.89,$$

$$\displaystyle f_{7}(x) \displaystyle\approx-12.02,\quad f_{8}(x)\approx 3.29.$$

Applying the softmax function to these logits converts them into normalized probabilities:

$$P(a=i\mid x)=\frac{e^{f_{i}(x)}}{\sum_{j}e^{f_{j}(x)}},$$

which here gives $P(a{=}0)\approx 0.23$, $P(a{=}6)\approx 0.65$, $P(a{=}7)\approx 0.00$, and $P(a{=}8)\approx 0.13$. The predicted action is the one with the highest probability:

$$\hat{a}=\arg\max_{i}P(a=i\mid x).$$

For this state, the highest probability corresponds to $\boxed{f_{6}(x)}$, indicating that the model predicts $\boxed{\text{action}=6}$.

For logistic regression’s natural language explanation in MsPacman PPO, please refer to Appendix R.

#### 5.3.2 RoadRunner

We also evaluated our framework on RoadRunner. Details of the experiment are provided in Appendix E.

#### 5.3.3 LunarLander

Beyond the Atari domains, we additionally evaluate ReShap on the Box2D LunarLander environment. Details of the experiment are provided are provided in Appendix F.

### 5.4 Fidelity Score

Fidelity measures how well the surrogate policy covers the original policy Altmann et al. (2026). The fidelity function proposed by Li et al. Li et al. (2025) further quantifies the behavioral difference between the interpretable policy and the original policy:

$$F(\pi_{\text{interp}},\pi_{\text{orig}})=\frac{1}{|S|}\sum_{s\in S}\mathds{1}\{\pi_{\text{interp}}(s)=\pi_{\text{orig}}(s)\},$$

where the original policy is treated as the ground truth.

Building on this notion, we define our fidelity score explicitly as the percentage of states where the interpretable and original policies output the same action.

A detailed breakdown of fidelity scores by surrogate model and RL algorithm across all three environments is provided in Appendix G.

### 5.5 Human Study

We conduct a human-subject study with 50 participants. To simplify evaluation and minimize cognitive burden, the study is restricted to the MsPacman environment and a single interpretable model. Since the decision tree outperforms the PPO policy and provides the clearest if–then style rules, we select it for evaluation.

##### Design.

Participants are presented with representative MsPacman states, together with the decision tree. Their task is to infer the action chosen by the decision tree. While doing so, we collect their action inferences, response times, and subjective trust ratings.

##### Metrics.

We measure three aspects:

- Response Time: The average time taken to make an action inference, reflecting the efficiency of interpretability.

- Accuracy: The proportion of participant-inferred actions that matches the actual decision-tree outputs, reflecting the correctness of human interpretation.

- Trust Ratings: After completing all 4 trials, participants rate their overall trust in the decision-tree surrogate on a 5-point Likert scale, where:

  - 1 = Very Low Trust (I would not rely on this model’s decisions at all)

  - 2 = Low Trust (I have limited confidence; decisions often appear unreliable)

  - 3 = Neutral (I am undecided; the model’s decisions sometimes make sense, sometimes not)

  - 4 = High Trust (I generally have confidence in the model’s decisions, though not absolute)

  - 5 = Very High Trust (I would fully rely on this model’s decisions with strong confidence)

Appendix H shows results of human-subject study.

## 6 Discussion

Figure 3 reports the episode return of each interpretable surrogate as a percentage of its RL policy’s return, grouped by algorithm. We go through the three environments in turn.

##### MsPacman.

The decision tree matches the PPO and DQN return almost exactly. Logistic regression retains $74.1\%$ under PPO and $87.1\%$ under DQN, while linear regression trails at $64.3\%$ and $41.9\%$. The A2C policy takes a single action throughout its rollout, so every surrogate matches it trivially and this group carries no information.

##### RoadRunner.

The pattern repeats. Decision trees keep $98.9\%$ of the DQN return and $102.7\%$ of the PPO return, logistic regression keeps $90.5\%$ and $107.0\%$, and linear regression collapses to essentially zero. With 18 discrete actions, mapping a single continuous output onto that many action indices simply does not work. The A2C group is again single-action and uninformative.

##### LunarLander.

Returns spread out more here. Under PPO the logistic regression retains $99.1\%$ and the decision tree retains $81.8\%$, while linear regression collapses to $-258.1\%$ once its per-step errors accumulate over an episode and the lander crashes. The weaker agents show the same failure: under A2C the tree retains $55.0\%$, logistic regression $44.9\%$, and linear regression $-598.8\%$; under DQN the tree retains $45.6\%$, logistic regression overshoots at $198.4\%$, and linear regression drops to $-1471.0\%$. On DQN, logistic regression clearly outperforms the tree, so we do not claim the tree is the stronger surrogate in this environment. Because LunarLander’s features are physical quantities such as velocity, angle, and leg contact rather than CNN embeddings, the surrogate equations can be read directly in those terms, which helps offset the semantic opacity of the Atari feature extractor.

##### Summary.

Across all three environments, decision trees and logistic regression both recover most of the RL return, while linear regression is consistently the weakest surrogate and breaks down as the action space grows. Neither the tree nor logistic regression dominates the other; logistic regression is strongest on LunarLander. Fidelity and return also do not always move together. On LunarLander DQN, the tree agrees with the policy on $78.0\%$ of states versus $73.0\%$ for logistic regression, yet its return is far lower ($45.6\%$ versus $198.4\%$ of the RL return). We therefore treat return as the primary task-level measure and fidelity as a secondary diagnostic.

## 7 Limitations

Our work has limitations that may need to be addressed in the future work. For details, please refer to Appendix I.

## 8 Conclusion

In this paper, we propose ReShap, a framework designed to generate interpretable policies for deep RL algorithms. Experimental results demonstrate that our method achieves performance comparable to deep RL algorithms in high-dimensional and multi-action environments, while preserving human comprehensibility and trust.

Potential future work includes: (1) refining the feature extraction process to assign semantic meaning to each state feature, (2) extending the framework to LLMs’ environments, particularly in the context of RL fine-tuning, and (3) conducting human-subject studies with diverse interpretable models to systematically compare their performance on comprehension and trust.

## Appendix A Comparison of Representative XRL Methods

| Schemes | Target Environments | Action Space | Decision Boundary Modeling | Action Labeling | Policy-explanation Alignment |
|---|---|---|---|---|---|
| Causal Lens Madumal et al. [2020] | Low-dimensional control and box2d (e.g., Mountain Car, Lunar Lander) | Discrete (low-cardinality) | None (Structural causal model only) | Not applicable | Not applicable |
| SVERL Beechey et al. [2023] | Low-dimensional discrete states (e.g., Taxi, Minesweeper) | Discrete (low-cardinality) | None (Shapley attribution only) | Not applicable | Not applicable |
| DISTILL2EXPLAIN  Gokhale et al. [2024] | Low-dimensional control (e.g., Simulation of home energy management) | Discrete (low-cardinality) | None (Policy distillation only) | Not applicable | Behaviorally aligned |
| SILVER Li et al. [2025] | Low-dimensional control (e.g., CartPole, Mountain Car) | Discrete (binary) | Geometric distance in Shapley space | Implicit cluster-based | Potentially misaligned |
| ReShap (Ours) | High-dimensional visual (e.g., MsPacman, RoadRunner) | Discrete (high-cardinality) | Full-distribution policy distillation | Direct policy actions $\pi(s)$ | Behaviorally consistent |

Table 1: Comparison of representative XRL methods

Policy–explanation alignment. This column indicates whether the explanations or surrogate models produced by a given method faithfully reflect the action-selection behavior of RL policy. Specifically, alignment is assessed at the decision level, i.e., whether the actions prescribed by the explanation coincide with those taken by the RL policy in the same states.

Causal Lens offers causal-structural explanations of agent behavior without constructing an explicit interpretable policy; thus, policy–explanation alignment is not applicable.

For SILVER, action labels are inferred implicitly through geometric clustering in the Shapley space, which may not correspond exactly to the actions selected by the RL policy, leading to potential misalignment.

DISTILL2EXPLAIN constructs intrinsically interpretable policies (differentiable decision tree), where the policy itself serves as the explanation, resulting in behavioral alignment at the policy level.

SVERL focuses on post-hoc Shapley-based attribution of feature contributions and does not produce an executable policy or decision rule; therefore, policy–explanation alignment is not applicable.

In contrast, ReShap distills the surrogate from the full set of states the RL policy visits, with every action label taken directly from the RL policy, ensuring that the resulting interpretable surrogate remains behaviorally consistent with the RL policy.

Here, *behaviorally aligned* means that the policy is interpretable by design, so the explanation naturally matches the policy’s behavior. In contrast, *behaviorally consistent* means that the explanation is constructed to follow the RL policy, with action labels taken from the RL policy and consistency verified empirically.

## Appendix B Gameplay Clips and Feature Extractor

This appendix includes the gameplay clips used in the human study and the CNN feature extractor for Atari observations. Figure 4 shows representative PPO clips, and Figure 5 shows the CNN that maps stacked RGB frames to a $16$-dimensional ReShap feature vector.

(a) Gameplay clips of PPO in MsPacmanNoFrameskip-v4

(b) Gameplay clips of PPO in RoadRunnerNoFrameskip-v4

Figure 4: Gameplay clips of PPO agents in Atari environments

Figure 5: CNN-based feature extractor

## Appendix C Feature Maps ($F$ = $Feature$, $Act$ = $Action$)

This appendix visualizes the $16$-dimensional CNN features extracted by ReShap in both Atari environments. For each environment and RL algorithm, heatmaps report feature values for ten rollout states, annotated with the taken action ($s,a$). In the PPO panels, the first three columns are the worked-example states $S_{1}$ (decision tree), $S_{2}$ (linear regression), and $S_{3}$ (logistic regression) used in the corresponding walkthroughs, and the remaining seven columns are evenly spaced along the rollout; in the A2C and DQN panels all ten states are sampled along the rollout. These features (not raw pixels) are the inputs to the surrogate models.

(a) MsPacman PPO

(b) MsPacman A2C

(c) MsPacman DQN

Figure 6: MsPacman feature maps: the $16$ CNN features for ten states sampled along each RL policy’s rollout, annotated with the policy’s action.

(a) RoadRunner PPO

(b) RoadRunner A2C

(c) RoadRunner DQN

Figure 7: RoadRunner feature maps: the $16$ CNN features for ten states sampled along each RL policy’s rollout, annotated with the policy’s action.

## Appendix D Baseline Experiment

We train A2C, DQN, and PPO agents in the CartPole environment and collect 200 episodes per agent for SHAP analysis. Linear regression interpretable policies are then constructed using SILVER and ReShap. We evaluate each framework under 100 episodes. Figure 8 compares the performance of the two frameworks.

Figure 8: Performance comparison: SILVER vs ReShap

| Algorithm | Decision Boundary |
|---|---|
| DQN | $\begin{aligned} f(x,\dot{x},\theta,\dot{\theta})&=-0.5x-0.687\dot{x}-1.09\theta-\dot{\theta}-0.018\end{aligned}$ |
| PPO | $\begin{aligned} f(x,\dot{x},\theta,\dot{\theta})&=-0.193x-0.523\dot{x}-\theta-\dot{\theta}+0.0014\end{aligned}$ |
| A2C | $\begin{aligned} f(x,\dot{x},\theta,\dot{\theta})&=-0.4875x-0.9811\dot{x}-1.09\theta-\dot{\theta}\end{aligned}$ |

Table 2: CartPole: interpretable policy boundary for SILVER Li et al. [2025]

| Algorithm | Decision Boundary |
|---|---|
| DQN | $\begin{aligned} f(x,\dot{x},\theta,\dot{\theta})&=0.594+1.48x+1.26\dot{x}+3.97\theta+2.62\dot{\theta}\end{aligned}$ |
| PPO | $\begin{aligned} f(x,\dot{x},\theta,\dot{\theta})&=0.508+0.892x+5.57\dot{x}+38.7\theta+5.94\dot{\theta}\end{aligned}$ |
| A2C | $\begin{aligned} f(x,\dot{x},\theta,\dot{\theta})&=-0.498+0.841x+3.58\dot{x}+6.71\theta+4.48\dot{\theta}\end{aligned}$ |

Table 3: CartPole: interpretable policy boundary for ReShap

The results indicate that ReShap exhibits performance comparable to SILVER on both actor–critic algorithms (PPO, A2C) and value-based algorithms (DQN).

## Appendix E Experiment on RoadRunner

The RoadRunner environment is a fast-paced Atari game where the agent controls the roadrunner to evade the pursuing coyote across desert terrain. The observation space consists of high-dimensional RGB frames depicting the roadrunner, the coyote, bird seed, and obstacles. The action space includes 18 discrete controls for movement, jumping, ducking, and firing. The agent gains rewards for collecting bird seed and avoiding capture, and penalties for collisions or being caught. The objective is to maximize survival while efficiently collecting rewards.

The contributions of state features to RL policy’s decisions are visualized in Figure 9. We then roll out each RL policy, record all visited states together with the policy’s chosen actions, and distill the interpretable surrogates on the full set of these $(\text{state},\pi(\text{state}))$ pairs.

##### Decision Tree.

Figure 19, 21, and 21 present decision trees for PPO, A2C, and DQN, respectively.

Taking PPO as an example, consider an example state $S_{1}$ in Figure 7a. Starting from the root node of Figure 19, the decision process unfolds as follows, with the traced path highlighted in red:

1.  At the root node, check whether $F_{9}\leq 20.51$.
    Since $7.08\leq 20.51$, the process moves to the left child.

2.  Next, check whether $F_{14}\leq 3.78$.
    Since $4.07>3.78$, the process moves to the right child.

3.  Then, check whether $F_{13}\leq 31.23$.
    Since $0.00\leq 31.23$, the process moves to the left child, reaching a leaf: $\boxed{\text{class}=a_{15}}$, which corresponds to $\boxed{\text{action}=15}$.

##### Linear Regression.

Table 5 illustrates the interpretable policy boundaries derived from linear regression for PPO, A2C, and DQN. Here, $x_{1}$ through $x_{16}$ represent the 16 state features used in the analysis.

Taking PPO as an example, consider an example state $S_{2}$ in Figure 7a. Substituting its feature values into the PPO decision boundary in Table 5, we obtain:

$$\displaystyle f(x) \displaystyle=10.88-(5.08\times 10^{-1})\,7.28+(6.38\times 10^{-1})\,2.80$$

$$\displaystyle+(3.46\times 10^{-1})\,4.34+(1.39\times 10^{-1})\,0.74$$

$$\displaystyle-(6.66\times 10^{-2})\,7.91-(2.59\times 10^{-1})\,1.94$$

$$\displaystyle-(4.71\times 10^{-1})\,11.71-(4.14\times 10^{-1})\,1.82$$

$$\displaystyle+(2.61\times 10^{-1})\,5.19+(4.84\times 10^{-1})\,5.49$$

$$\displaystyle+(1.98\times 10^{-1})\,6.10-(5.87\times 10^{-1})\,0.72$$

$$\displaystyle+(4.15\times 10^{-1})\,1.09\approx 8.52.$$

Rounding to the nearest integer and clipping to the valid action range yields $\boxed{f(x)=9}$, which corresponds to $\boxed{\text{action}=9}$.

##### Logistic Regression.

Table 10 illustrates the interpretable policy boundaries derived from logistic regression for PPO. Taking an example state $S_{3}$ in Figure 7a and substituting its features into the per-action logit functions yields, for the dominant actions,

$$\displaystyle f_{4}(x) \displaystyle\approx 9.11,\quad f_{9}(x)\approx 8.38,$$

$$\displaystyle f_{12}(x) \displaystyle\approx 9.85,\quad f_{17}(x)\approx 8.47,$$

with the remaining logits smaller. Applying the softmax $P(a{=}i\mid x)=e^{f_{i}(x)}/\sum_{j}e^{f_{j}(x)}$ assigns the highest probability to action $12$ ($P\approx 0.51$, versus $0.24$ for action $4$), so the model predicts $\boxed{\text{action}=12}$. The procedure is identical to that demonstrated for the MsPacman environment.

(a) RoadRunner DQN - SHAP value

(b) RoadRunner A2C - SHAP value

(c) RoadRunner PPO - SHAP value

Figure 9: Mean absolute SHAP value of each feature for RoadRunner under different algorithms (DQN, A2C, PPO). The A2C rollout is single-action, so its SHAP attributions are negligible (note the axis scale).

## Appendix F Experiment on LunarLander

Beyond the Atari domains, we further evaluate ReShap on LunarLander, a Box2D continuous-control environment. Unlike the CNN-extracted Atari features, LunarLander exposes an $8$-dimensional *physically meaningful* state vector: the lander’s horizontal and vertical position $(x,y)$, its linear velocities $(v_{x},v_{y})$, its orientation $\theta$ (angle) and angular velocity $\omega$ (angular_vel), and two Boolean leg-contact indicators $(c_{L},c_{R})$ for the left and right landing legs. The action space contains four discrete engine commands: $0$ = do nothing, $1$ = fire left engine, $2$ = fire main engine, and $3$ = fire right engine. The goal is to land the module softly between the two flags on the pad.

(a) LunarLander DQN – SHAP value

(b) LunarLander A2C – SHAP value

(c) LunarLander PPO – SHAP value

Figure 10: SHAP value comparison of LunarLander under different algorithms (DQN, A2C, PPO)

We sample states from episodes collected by each deep RL algorithm and compute the Shapley value of every physical feature, yielding an $8$-dimensional Shapley vector per state. Figure 10 presents these attributions for DQN, A2C, and PPO. A key advantage of this domain is that the state features carry explicit physical meaning, so the resulting surrogate formulas are directly human-readable, in contrast to the opaque $16$-dimensional CNN features of the Atari environments. Across all three algorithms, the vertical velocity $v_{y}$ is the single most influential feature, consistent with the intuition that regulating descent speed dominates the landing decision; the next most important features are the altitude $y$ (PPO, DQN) and the horizontal position $x$ (A2C).

We then roll out each RL policy, record the visited physical states together with the policy’s chosen actions, and distill the interpretable surrogates on the full set of these $(\text{state},\pi(\text{state}))$ pairs. Because the state features are physical, the resulting surrogates are directly human-readable. In the worked examples below we walk through a few representative example states $S_{1}$, $S_{2}$, and $S_{3}$ to illustrate how each surrogate maps features to actions.

##### Decision Tree.

Figures 23, 23, and 24 present the decision trees for PPO, A2C, and DQN, respectively. Because the split variables are physical quantities such as $v_{y}$ and $\omega$, each internal node reads as an intuitive threshold on the lander’s motion. For legibility the trees are shown pruned to depth three; the surrogate evaluated for the reported results is the full tree.

Taking PPO as an example, consider an example state $S_{1}$ with $x=0.017$, $y=1.374$, $v_{x}=0.557$, $v_{y}=-0.580$, $\theta=-0.014$, $\omega=-0.050$, and $c_{L}=c_{R}=0$. Starting from the root node of Figure 23, the decision process unfolds as follows, with the traced path highlighted in red:

1.  At the root node, check whether $v_{y}\leq-0.05$.
    Since $-0.580<-0.05$, the process moves to the left child.

2.  Next, check whether $\omega\leq 0.02$.
    Since $-0.050<0.02$, the process moves to the left child.

3.  Then, check whether $v_{y}\leq-0.1$.
    Since $-0.580<-0.1$, the process moves to the left child, reaching a leaf: $\boxed{\text{class}=2}$, which corresponds to $\boxed{\text{action}=2}$ (fire main engine).

The descent speed $v_{y}$ dominates the path, reflecting the intuition that regulating vertical velocity governs the landing decision.

##### Linear Regression.

Table 6 reports the interpretable policy boundaries derived from linear regression for PPO, A2C, and DQN; here the regressors are the named physical features rather than anonymous indices. Taking PPO as an example, consider an example state $S_{2}$ with $x=-0.155$, $y=0.455$, $v_{x}=0.021$, $v_{y}=-0.170$, $\theta=-0.032$, $\omega=0.013$, and $c_{L}=c_{R}=0$.

Substituting into the PPO boundary yields:

$$\displaystyle f(x) \displaystyle=1.81-0.0252\times(-0.155)-0.575\times 0.455$$

$$\displaystyle-0.676\times 0.021-2.69\times(-0.170)$$

$$\displaystyle+1.12\times(-0.032)+4.57\times 0.013$$

$$\displaystyle\approx 2.02.$$

Rounding to the nearest integer yields $\boxed{f(x)=2}$, i.e., $\boxed{\text{action}=2}$. The dominant positive term comes from $v_{y}$ ($+0.46$), confirming that the descent speed drives the choice to fire the main engine. We caution, however, that regressing discrete action *indices* with a single continuous output is ill-posed: although it recovers individual example states, its episode-level return collapses (see Discussion).

##### Logistic Regression.

Table 13, Table 14, and Table 15 report the per-action logit functions $f_{0},\dots,f_{3}$ for PPO, A2C, and DQN. Taking PPO as an example, consider an example state $S_{3}$ with $x=0.160$, $y=0.630$, $v_{x}=-0.184$, $v_{y}=-0.205$, $\theta=-0.005$, $\omega=-0.042$, and $c_{L}=c_{R}=0$. Substituting into Table 13 gives the logits

$$\displaystyle f_{0}(x) \displaystyle\approx-1.93,\quad f_{1}(x)\approx 0.82,$$

$$\displaystyle f_{2}(x) \displaystyle\approx 0.50,\quad f_{3}(x)\approx 0.62.$$

Applying the softmax $P(a=i\mid x)=e^{f_{i}(x)}/\sum_{j}e^{f_{j}(x)}$ yields probabilities $(0.03,\,0.38,\,0.28,\,0.31)$, so the predicted action is $\hat{a}=\arg\max_{i}P(a=i\mid x)=\boxed{1}$ (fire left engine).

## Appendix G Full Fidelity Results

This appendix reports the action-agreement fidelity of the three interpretable surrogates for every environment and RL algorithm, complementing the return comparison of Figure 3 in the main text.

(a) LunarLander

(b) MsPacman

(c) RoadRunner

Figure 11: Fidelity (action agreement with the RL policy) of the three interpretable surrogates (decision tree, linear regression, logistic regression) under full-distribution distillation, for each RL algorithm (DQN, A2C, PPO) and environment. Bars are grouped by algorithm; within each group one bar per surrogate. The A2C logistic-regression bar is omitted in MsPacman and RoadRunner because the collected rollouts contain fewer than two distinct actions.

## Appendix H Results of Human Study

Based on the decision tree shown in Figure 17, we designed four questions. The corresponding feature values for each question are listed below:

- Question 1: Feature 2 = 6909.615, Feature 4 = 2007.798, Feature 12 = 15111.683.

- Question 2: Feature 2 = 6187.522, Feature 4 = 765.015, Feature 12 = 6892.513.

- Question 3: Feature 2 = 4254.228, Feature 4 = 1093.875, Feature 12 = 24553.357.

- Question 4: Feature 2 = 8804.404, Feature 4 = 0.000, Feature 12 = 21856.025.

(a) Education level

(b) Experience in RL

Figure 12: Participants’ education level and experience in RL

(a) Distribution of Q1 responses

(b) Distribution of Q2 responses

(c) Distribution of Q3 responses

(d) Distribution of Q4 responses

Figure 13: Distribution of responses from Q1 to Q4

Figure 14: Participants’ trust ratings

(a) Distribution of Q1 time cost

(b) Distribution of Q2 time cost

(c) Distribution of Q3 time cost

(d) Distribution of Q4 time cost

Figure 15: Distribution of time cost from Q1 to Q4

## Appendix I Details of Limitations

##### Loss of Semantic Meaning in Feature Extraction.

The extracted state features lack explicit semantic meanings. Unlike classic control environments (e.g., CartPole, MountainCar) with well-defined variables, our state vectors lack such semantic clarity. We plan to integrate Vision Language Models (VLMs) Chen et al. [2025] to derive semantically grounded state features from complex, high-dimensional observations.

##### Limited to Virtual Environments.

Although the framework has been evaluated in complex virtual domains, these environments do not fully represent real-world decision-making scenarios. With the growing interest in explainable RL fine-tuning for LLMs, extending the framework to transformer-based deep RL algorithms (e.g., GRPO, DAPO, GSPO) represents a promising future direction. In such contexts, user prompts could be modeled as observations, while the LLMs’ output tokens serve as actions.

##### Restricted Scope of Human-subject Study.

The human-subject experiment is conducted on a single environment with one interpretable policy. Future work could involve broader evaluations across multiple environments and diverse interpretable policy forms to better assess generalizability and human comprehension.

## Appendix J Decision Trees

The trees are grouped two to a page for legibility. In every tree an internal node reports its split condition, the number of training samples routed to it ($n$), and the majority class ($\rightarrow a_{i}$); a leaf reports its sample count, its majority class, and the percentage of those samples belonging to that class (its purity). Classes are written $a_{i}$, where $i$ is the discrete action index. Node colour encodes the majority class and its saturation the node purity, following the default scikit-learn palette. The split features are the $16$ CNN-extracted features $F_{1},\dots,F_{16}$ for the Atari environments and the eight physical state variables for LunarLander, so the LunarLander splits read directly as thresholds on position, velocity, angle, and leg contact. For the MsPacman PPO, RoadRunner PPO, and LunarLander PPO trees, the decision path of the corresponding worked-example state is highlighted in red. For readability the trees are pruned to depth three; the surrogate evaluated for the reported fidelity and return is the full, unpruned tree. When a deterministic rollout is single-action (as for A2C in both Atari environments) the distilled tree collapses to a single leaf, shown with an explanatory note.

Figure 16: MsPacman PPO decision tree

Figure 17: MsPacman A2C decision tree

Figure 18: MsPacman DQN decision tree

Figure 19: RoadRunner PPO decision tree

Figure 20: RoadRunner A2C decision tree

Figure 21: RoadRunner DQN decision tree

Figure 22: LunarLander PPO decision tree

Figure 23: LunarLander A2C decision tree

Figure 24: LunarLander DQN decision tree

## Appendix K Decision Tree’ Prompt

## Appendix L Natural Language Explanation Synthesis for Decision Tree Policy in MsPacMan PPO

- [Logic Path]:

  1.  Root Node: $F_{13}(6.81)\leq 0.81$ is False, so the trace moves to the right child.

  2.  Internal Node: $F_{7}(0.00)\leq 1.97$ is True.

  3.  Leaf Decision: $F_{11}(11.71)\leq 20.08$ is True.

- [Decision]: The agent selected Class $a_{7}$. This leaf node represents $76{,}141$ samples with a value distribution of $[0,71,75899,171]$ over classes $(a_{0},a_{6},a_{7},a_{8})$, indicating $\approx 99.7\%$ classification confidence.

- [Human-Readable Explanation]: The agent executed Action 7 because feature $F_{13}$ exceeded its root threshold while $F_{7}$ and $F_{11}$ fell below theirs. Given the high purity of the final leaf node, the agent identifies this specific state configuration as a high-certainty scenario for this action within the MsPacman domain.

## Appendix M Linear Regression

| Algorithm | Decision Boundary |
|---|---|
| PPO | $\begin{aligned} f(x)&=5.68+7.64\times 10^{-1}\,x_{1}+5.57\times 10^{-1}\,x_{2}-1.70\times 10^{-1}\,x_{4}-4.19\times 10^{-1}\,x_{6}\\ &\quad+1.05\times 10^{-1}\,x_{7}+1.90\times 10^{-1}\,x_{9}+5.91\times 10^{-2}\,x_{10}+6.51\times 10^{-2}\,x_{11}\\ &\quad-8.92\times 10^{-1}\,x_{12}+2.72\times 10^{-1}\,x_{13}-6.18\times 10^{-1}\,x_{15}+2.66\times 10^{-1}\,x_{16}\end{aligned}$ |
| A2C | $f(x)=8.00$  (constant; the A2C rollout is single-action) |
| DQN | $\begin{aligned} f(x)&=4.79-4.36\times 10^{-1}\,x_{1}-3.29\times 10^{-1}\,x_{2}-1.43\times 10^{-1}\,x_{3}-8.48\times 10^{-1}\,x_{4}\\ &\quad+1.31\times 10^{0}\,x_{6}-6.67\times 10^{-1}\,x_{7}-6.73\times 10^{-1}\,x_{8}+1.47\times 10^{0}\,x_{9}\\ &\quad-3.73\times 10^{-1}\,x_{11}+1.88\times 10^{0}\,x_{12}-4.43\times 10^{-1}\,x_{13}+2.19\times 10^{0}\,x_{14}\\ &\quad+2.85\times 10^{-1}\,x_{15}-1.05\times 10^{0}\,x_{16}\end{aligned}$ |

Table 4: MsPacman: interpretable policy boundary for linear regression

| Algorithm | Decision Boundary |
|---|---|
| PPO | $\begin{aligned} f(x)&=10.88-5.08\times 10^{-1}\,x_{1}+6.38\times 10^{-1}\,x_{2}+3.46\times 10^{-1}\,x_{3}+1.39\times 10^{-1}\,x_{4}\\ &\quad+6.90\times 10^{-3}\,x_{5}+4.73\times 10^{-1}\,x_{6}-6.66\times 10^{-2}\,x_{7}-2.59\times 10^{-1}\,x_{8}\\ &\quad-4.71\times 10^{-1}\,x_{9}-4.14\times 10^{-1}\,x_{10}+2.61\times 10^{-1}\,x_{11}+4.84\times 10^{-1}\,x_{12}\\ &\quad+1.98\times 10^{-1}\,x_{13}-5.87\times 10^{-1}\,x_{14}-6.19\times 10^{-2}\,x_{15}+4.15\times 10^{-1}\,x_{16}\end{aligned}$ |
| A2C | $f(x)=4.00$  (constant; the A2C rollout is single-action) |
| DQN | $\begin{aligned} f(x)&=6.81+4.05\times 10^{-1}\,x_{1}-2.50\times 10^{-1}\,x_{2}+1.26\times 10^{1}\,x_{3}-7.79\times 10^{-1}\,x_{4}\\ &\quad-7.55\times 10^{-1}\,x_{7}+9.87\times 10^{-1}\,x_{8}-1.12\times 10^{1}\,x_{9}+3.53\times 10^{-1}\,x_{13}\\ &\quad-1.20\times 10^{-1}\,x_{15}\end{aligned}$ |

Table 5: RoadRunner: interpretable policy boundary for linear regression

| Algorithm | Decision Boundary |
|---|---|
| PPO | $\begin{aligned} f(x)&=1.81-0.0252\,x-0.575\,y-0.676\,v_{x}-2.69\,v_{y}\\ &\quad+1.12\,\theta+4.57\,\omega-0.536\,c_{L}-1.12\,c_{R}\end{aligned}$ |
| A2C | $\begin{aligned} f(x)&=1.28+0.0504\,x+0.0434\,y-0.912\,v_{x}-3.29\,v_{y}\\ &\quad+1.57\,\theta+1.27\,\omega+0.163\,c_{L}-0.671\,c_{R}\end{aligned}$ |
| DQN | $\begin{aligned} f(x)&=2.18-0.0538\,x-1.19\,y-0.938\,v_{x}-0.0293\,v_{y}\\ &\quad-0.0808\,\theta-0.178\,\omega-0.957\,c_{L}-0.247\,c_{R}\end{aligned}$ |

Table 6: LunarLander: interpretable policy boundary for linear regression. Regressors are the physical state variables: position $(x,y)$, velocity $(v_{x},v_{y})$, angle $\theta$, angular velocity $\omega$, and leg-contact flags $(c_{L},c_{R})$.

## Appendix N Linear Regression’ Prompt

## Appendix O Natural Language Explanation Synthesis for Linear Regression Policy in MsPacMan PPO

- [Mathematical Trace]: The continuous decision value $f(x)$ is calculated by substituting the current state features into the regression equation:

  $$\displaystyle f(x) \displaystyle=5.68-(4.19\times 10^{-1}\cdot 8.85)$$

  $$\displaystyle\quad+(1.90\times 10^{-1}\cdot 4.40)+(6.51\times 10^{-2}\cdot 8.25)$$

  $$\displaystyle\quad+(2.72\times 10^{-1}\cdot 12.54)$$

  $$\displaystyle f(x) \displaystyle\approx 5.68-3.705+0.835+0.537+3.415$$

  $$\displaystyle f(x) \displaystyle\approx 6.76$$

- [Action Recovery]: The continuous result is discretized by rounding to the nearest integer (and clipping to the valid action range) to determine the specific action index:

  $$\text{Action Index}=\mathrm{round}(6.76)=\mathbf{7}$$

- [Human-Readable Explanation]: The agent selected Action 7 due to a specific balance between the state variables. Starting from the intercept ($5.68$), the dominant positive contributions came from $F_{13}$ ($+3.42$) and $F_{9}$ ($+0.84$), while $F_{6}$ exerted the strongest negative pressure ($-3.71$); together these push the continuous value to $\approx 6.76$, which rounds to Action 7.

## Appendix P Logistic Regression

| Action $i$ | $f_{i}(x)$ |
|---|---|
| 0 | $3.34-1.75\times 10^{-4}x_{1}-3.20\times 10^{0}x_{2}-2.14\times 10^{0}x_{4}+6.40\times 10^{-1}x_{6}+4.59\times 10^{-1}x_{7}+2.47\times 10^{-1}x_{9}-8.89\times 10^{-2}x_{10}+5.90\times 10^{-1}x_{11}-5.92\times 10^{-4}x_{12}-4.26\times 10^{0}x_{13}-3.47\times 10^{-3}x_{15}-1.69\times 10^{-3}x_{16}$ |
| 6 | $0.96-1.35\times 10^{0}x_{1}+3.52\times 10^{0}x_{2}+3.65\times 10^{0}x_{4}-2.73\times 10^{0}x_{6}+3.09\times 10^{0}x_{7}+2.57\times 10^{0}x_{9}-2.38\times 10^{0}x_{10}+8.93\times 10^{-1}x_{11}-3.32\times 10^{0}x_{12}-5.43\times 10^{0}x_{13}-6.44\times 10^{-1}x_{15}+6.89\times 10^{0}x_{16}$ |
| 7 | $-4.72+3.74\times 10^{0}x_{1}-4.79\times 10^{0}x_{2}-3.93\times 10^{0}x_{4}+5.13\times 10^{0}x_{6}-8.32\times 10^{0}x_{7}-2.25\times 10^{0}x_{9}+4.57\times 10^{0}x_{10}-2.54\times 10^{0}x_{11}+3.81\times 10^{0}x_{12}+1.36\times 10^{1}x_{13}+2.55\times 10^{0}x_{15}-1.46\times 10^{1}x_{16}$ |
| 8 | $0.42-2.38\times 10^{0}x_{1}+4.47\times 10^{0}x_{2}+2.42\times 10^{0}x_{4}-3.04\times 10^{0}x_{6}+4.77\times 10^{0}x_{7}-5.63\times 10^{-1}x_{9}-2.10\times 10^{0}x_{10}+1.06\times 10^{0}x_{11}-4.90\times 10^{-1}x_{12}-3.89\times 10^{0}x_{13}-1.90\times 10^{0}x_{15}+7.70\times 10^{0}x_{16}$ |

Table 7: MsPacman PPO: interpretable policy boundary for logistic regression

| The MsPacman A2C policy is single-action in the held-out rollout (it always selects action $8$), so only one class is present. Logistic regression requires at least two distinct classes and is therefore undefined for this configuration. |
|---|

Table 8: MsPacman A2C: logistic regression is undefined; the rollout is single-action (always action $8$).

| Action $i$ | $f_{i}(x)$ |
|---|---|
| 1 | $-6.24-2.84\times 10^{-3}x_{1}-5.12\times 10^{-1}x_{2}-4.79\times 10^{0}x_{3}+1.45\times 10^{1}x_{4}-2.30\times 10^{1}x_{6}+8.50\times 10^{0}x_{7}-1.32\times 10^{0}x_{8}-7.43\times 10^{0}x_{9}-6.60\times 10^{0}x_{11}-9.37\times 10^{0}x_{12}+9.69\times 10^{-1}x_{13}-1.69\times 10^{-2}x_{14}+7.85\times 10^{0}x_{15}-8.84\times 10^{-2}x_{16}$ |
| 3 | $-0.37+1.71\times 10^{0}x_{1}+2.67\times 10^{0}x_{2}+7.97\times 10^{0}x_{3}-7.02\times 10^{0}x_{4}+7.05\times 10^{0}x_{6}+1.07\times 10^{1}x_{7}-1.53\times 10^{1}x_{8}+1.34\times 10^{1}x_{9}+1.33\times 10^{1}x_{11}-1.76\times 10^{1}x_{12}+2.22\times 10^{0}x_{13}-7.86\times 10^{0}x_{14}-3.79\times 10^{0}x_{15}+6.95\times 10^{0}x_{16}$ |
| 4 | $-5.71-1.10\times 10^{0}x_{1}+1.99\times 10^{0}x_{2}+7.48\times 10^{0}x_{3}-1.30\times 10^{0}x_{4}+9.24\times 10^{0}x_{6}+2.64\times 10^{0}x_{7}-1.72\times 10^{0}x_{8}-4.19\times 10^{0}x_{9}-6.59\times 10^{0}x_{11}+2.93\times 10^{0}x_{12}+2.58\times 10^{0}x_{13}+5.67\times 10^{0}x_{14}+4.58\times 10^{-1}x_{15}-7.37\times 10^{0}x_{16}$ |
| 5 | $5.71-3.10\times 10^{0}x_{1}-1.19\times 10^{0}x_{2}-3.58\times 10^{0}x_{3}-9.69\times 10^{-1}x_{4}+1.45\times 10^{0}x_{6}+2.17\times 10^{0}x_{7}+1.43\times 10^{0}x_{8}-9.01\times 10^{0}x_{9}+9.06\times 10^{0}x_{11}+2.10\times 10^{1}x_{12}+1.53\times 10^{0}x_{13}+3.87\times 10^{0}x_{14}+1.23\times 10^{-1}x_{15}-1.55\times 10^{0}x_{16}$ |
| 6 | $6.98-2.80\times 10^{0}x_{1}-2.53\times 10^{0}x_{2}+1.05\times 10^{1}x_{3}-1.63\times 10^{1}x_{4}-4.93\times 10^{0}x_{6}-2.00\times 10^{0}x_{7}-3.42\times 10^{0}x_{8}+4.68\times 10^{0}x_{9}-1.00\times 10^{1}x_{11}-9.11\times 10^{0}x_{12}-7.74\times 10^{0}x_{13}-1.47\times 10^{0}x_{14}-5.48\times 10^{0}x_{15}-2.26\times 10^{0}x_{16}$ |
| 7 | $-0.37+5.29\times 10^{0}x_{1}-4.24\times 10^{-1}x_{2}-1.76\times 10^{1}x_{3}+1.11\times 10^{1}x_{4}+1.01\times 10^{1}x_{6}-2.20\times 10^{1}x_{7}+2.04\times 10^{1}x_{8}+2.55\times 10^{0}x_{9}+8.42\times 10^{-1}x_{11}+1.21\times 10^{1}x_{12}+4.45\times 10^{-1}x_{13}-1.85\times 10^{-1}x_{14}+8.36\times 10^{-1}x_{15}+4.33\times 10^{0}x_{16}$ |

Table 9: MsPacman DQN: interpretable policy boundary for logistic regression

| Action $i$ | $f_{i}(x)$ |
|---|---|
| 2 | $1.46+3.21\times 10^{-1}x_{1}-2.23\times 10^{0}x_{2}-3.64\times 10^{0}x_{3}-1.39\times 10^{0}x_{4}+3.23\times 10^{-1}x_{5}+1.29\times 10^{0}x_{6}+4.60\times 10^{-1}x_{7}+7.28\times 10^{-1}x_{8}-1.82\times 10^{0}x_{9}+1.41\times 10^{0}x_{10}-1.37\times 10^{-1}x_{11}-6.14\times 10^{-1}x_{12}-3.62\times 10^{-2}x_{13}+7.33\times 10^{0}x_{14}+3.36\times 10^{-1}x_{15}+5.36\times 10^{-1}x_{16}$ |
| 4 | $-1.11+4.25\times 10^{-1}x_{1}-6.47\times 10^{-1}x_{2}-8.72\times 10^{-1}x_{3}+1.77\times 10^{-1}x_{4}-6.32\times 10^{-1}x_{5}-5.72\times 10^{-1}x_{6}-2.04\times 10^{-1}x_{7}+1.22\times 10^{0}x_{8}+3.71\times 10^{0}x_{9}-9.32\times 10^{-1}x_{10}+3.12\times 10^{-1}x_{11}-4.23\times 10^{-1}x_{12}+2.56\times 10^{-3}x_{13}-1.19\times 10^{0}x_{14}+2.47\times 10^{-1}x_{15}-8.40\times 10^{-1}x_{16}$ |
| 5 | $0.34+6.35\times 10^{-1}x_{1}+1.90\times 10^{0}x_{2}+4.35\times 10^{0}x_{3}+5.28\times 10^{-2}x_{4}-6.20\times 10^{-1}x_{5}-8.39\times 10^{-1}x_{6}+5.40\times 10^{-1}x_{7}-2.29\times 10^{-1}x_{8}+5.34\times 10^{-1}x_{9}+5.31\times 10^{-1}x_{10}+1.01\times 10^{0}x_{11}-1.07\times 10^{0}x_{12}+7.69\times 10^{-1}x_{13}-5.88\times 10^{0}x_{14}-2.04\times 10^{0}x_{15}+7.79\times 10^{-1}x_{16}$ |
| 6 | $-0.07-1.06\times 10^{0}x_{1}-1.09\times 10^{-1}x_{2}+7.66\times 10^{-1}x_{3}+2.15\times 10^{0}x_{4}-3.32\times 10^{-2}x_{5}-8.83\times 10^{-3}x_{6}-4.67\times 10^{-1}x_{7}-2.28\times 10^{0}x_{8}-2.71\times 10^{0}x_{9}-8.40\times 10^{-2}x_{10}-6.64\times 10^{-2}x_{11}-1.42\times 10^{0}x_{12}-1.21\times 10^{-1}x_{13}-1.74\times 10^{0}x_{14}-1.37\times 10^{-3}x_{15}-5.16\times 10^{-3}x_{16}$ |
| 7 | $-0.74+6.55\times 10^{-1}x_{1}-2.39\times 10^{0}x_{2}-3.94\times 10^{0}x_{3}-2.90\times 10^{-1}x_{4}+4.26\times 10^{-1}x_{5}+2.18\times 10^{-1}x_{6}+2.12\times 10^{-2}x_{7}+7.59\times 10^{-1}x_{8}+2.92\times 10^{0}x_{9}+1.41\times 10^{-1}x_{10}+4.77\times 10^{-1}x_{11}-2.30\times 10^{0}x_{12}-2.68\times 10^{-2}x_{13}+4.88\times 10^{0}x_{14}+5.42\times 10^{-3}x_{15}+5.90\times 10^{-1}x_{16}$ |
| 8 | $-0.29-1.36\times 10^{-1}x_{1}-8.04\times 10^{-2}x_{2}-7.25\times 10^{-1}x_{3}-1.91\times 10^{-1}x_{4}+1.53\times 10^{0}x_{5}-8.89\times 10^{-3}x_{6}-2.63\times 10^{-1}x_{7}-1.84\times 10^{0}x_{8}-5.94\times 10^{-1}x_{9}-1.08\times 10^{-1}x_{10}-6.78\times 10^{-2}x_{11}-4.03\times 10^{-1}x_{12}+4.90\times 10^{-1}x_{13}-3.36\times 10^{-1}x_{14}-1.32\times 10^{-1}x_{15}-4.92\times 10^{-3}x_{16}$ |
| 9 | $0.96+4.04\times 10^{-1}x_{1}+7.69\times 10^{-1}x_{2}+1.56\times 10^{0}x_{3}+6.04\times 10^{-1}x_{4}-5.09\times 10^{-1}x_{5}-1.21\times 10^{0}x_{6}+3.04\times 10^{-1}x_{7}+7.66\times 10^{-1}x_{8}+3.56\times 10^{0}x_{9}-2.42\times 10^{-1}x_{10}+1.07\times 10^{0}x_{11}-1.65\times 10^{0}x_{12}+3.16\times 10^{-1}x_{13}-3.75\times 10^{0}x_{14}-7.01\times 10^{-1}x_{15}+7.40\times 10^{-1}x_{16}$ |
| 12 | $0.39-9.98\times 10^{-1}x_{1}+8.61\times 10^{-1}x_{2}-2.75\times 10^{-3}x_{3}-1.74\times 10^{-1}x_{4}-6.20\times 10^{-2}x_{5}+3.66\times 10^{-1}x_{6}-1.54\times 10^{-1}x_{7}+7.18\times 10^{-1}x_{8}-1.48\times 10^{0}x_{9}+4.50\times 10^{-1}x_{10}-7.87\times 10^{-1}x_{11}+2.89\times 10^{0}x_{12}-3.48\times 10^{-1}x_{13}+3.41\times 10^{-1}x_{14}+9.82\times 10^{-1}x_{15}-1.67\times 10^{0}x_{16}$ |
| 14 | $-1.23+1.12\times 10^{0}x_{1}-5.37\times 10^{-1}x_{2}+1.75\times 10^{0}x_{3}+1.86\times 10^{-2}x_{4}-1.99\times 10^{-1}x_{5}-2.87\times 10^{-1}x_{6}-8.80\times 10^{-2}x_{7}-7.84\times 10^{-1}x_{8}-4.17\times 10^{-1}x_{9}-1.25\times 10^{0}x_{10}-9.16\times 10^{-1}x_{11}+1.05\times 10^{-1}x_{12}-1.12\times 10^{0}x_{13}+1.30\times 10^{-1}x_{14}-4.25\times 10^{-3}x_{15}-6.06\times 10^{-2}x_{16}$ |
| 15 | $-0.54-6.91\times 10^{-1}x_{1}+6.65\times 10^{-2}x_{2}-2.58\times 10^{0}x_{3}-6.76\times 10^{-1}x_{4}-3.67\times 10^{-1}x_{5}+7.71\times 10^{-1}x_{6}-1.05\times 10^{-1}x_{7}+7.40\times 10^{-1}x_{8}-2.43\times 10^{0}x_{9}-1.54\times 10^{-1}x_{10}-9.79\times 10^{-1}x_{11}+2.76\times 10^{0}x_{12}-2.97\times 10^{-1}x_{13}+4.25\times 10^{0}x_{14}+1.85\times 10^{0}x_{15}-1.25\times 10^{0}x_{16}$ |
| 17 | $0.84-6.76\times 10^{-1}x_{1}+2.39\times 10^{0}x_{2}+3.34\times 10^{0}x_{3}-2.74\times 10^{-1}x_{4}+1.43\times 10^{-1}x_{5}+2.82\times 10^{-1}x_{6}-4.51\times 10^{-2}x_{7}+1.89\times 10^{-1}x_{8}-1.28\times 10^{0}x_{9}+2.36\times 10^{-1}x_{10}+9.13\times 10^{-2}x_{11}+2.12\times 10^{0}x_{12}+3.67\times 10^{-1}x_{13}-4.03\times 10^{0}x_{14}-5.49\times 10^{-1}x_{15}+1.19\times 10^{0}x_{16}$ |

Table 10: RoadRunner PPO: interpretable policy boundary for logistic regression

| The RoadRunner A2C policy is single-action in the held-out rollout (it always selects action $4$), so only one class is present. Logistic regression requires at least two distinct classes and is therefore undefined for this configuration. |
|---|

Table 11: RoadRunner A2C: logistic regression is undefined; the rollout is single-action (always action $4$)

| Action $i$ | $f_{i}(x)$ |
|---|---|
| 0 | $8.30-1.00\times 10^{0}x_{1}-5.01\times 10^{-2}x_{2}-6.39\times 10^{0}x_{3}-5.02\times 10^{-2}x_{4}-6.78\times 10^{-1}x_{7}-2.71\times 10^{0}x_{8}-2.67\times 10^{0}x_{13}+5.60\times 10^{0}x_{15}$ |
| 2 | $3.41-1.29\times 10^{0}x_{1}-5.54\times 10^{-1}x_{2}+4.16\times 10^{-2}x_{4}+2.10\times 10^{0}x_{7}-4.70\times 10^{-1}x_{8}-1.32\times 10^{-2}x_{13}-1.24\times 10^{-3}x_{15}$ |
| 3 | $-21.15-4.34\times 10^{0}x_{1}-1.56\times 10^{1}x_{2}+4.43\times 10^{-1}x_{4}-2.51\times 10^{0}x_{7}+1.05\times 10^{1}x_{8}-1.52\times 10^{-2}x_{13}-2.31\times 10^{-3}x_{15}$ |
| 4 | $18.63-2.16\times 10^{0}x_{1}+1.41\times 10^{1}x_{2}-5.48\times 10^{0}x_{3}-1.64\times 10^{-1}x_{4}-4.28\times 10^{-1}x_{7}-4.00\times 10^{0}x_{8}+1.51\times 10^{0}x_{13}+3.73\times 10^{0}x_{15}$ |
| 5 | $-46.56-2.02\times 10^{1}x_{1}-2.14\times 10^{1}x_{2}+3.84\times 10^{0}x_{4}-4.35\times 10^{-1}x_{7}+1.78\times 10^{1}x_{8}-1.11\times 10^{-2}x_{13}-2.38\times 10^{-3}x_{15}$ |
| 7 | $27.66-3.71\times 10^{0}x_{1}+1.90\times 10^{1}x_{2}+2.82\times 10^{0}x_{3}+8.55\times 10^{-1}x_{4}-6.67\times 10^{0}x_{7}-7.80\times 10^{0}x_{8}+6.62\times 10^{-1}x_{13}+3.64\times 10^{0}x_{15}$ |
| 8 | $-24.34+1.04\times 10^{1}x_{1}-7.13\times 10^{-2}x_{2}-8.97\times 10^{-3}x_{3}-4.48\times 10^{-1}x_{4}+1.79\times 10^{1}x_{7}-2.18\times 10^{-1}x_{8}+1.57\times 10^{0}x_{13}-3.22\times 10^{0}x_{15}$ |
| 9 | $-4.29-1.37\times 10^{1}x_{1}+1.01\times 10^{1}x_{2}+1.86\times 10^{0}x_{3}-7.28\times 10^{-1}x_{4}-2.44\times 10^{0}x_{7}+5.98\times 10^{0}x_{8}+1.28\times 10^{1}x_{13}+8.91\times 10^{0}x_{15}$ |
| 10 | $5.94-4.41\times 10^{-3}x_{1}-4.05\times 10^{0}x_{2}-3.67\times 10^{0}x_{3}+8.58\times 10^{0}x_{4}-1.19\times 10^{1}x_{7}-7.06\times 10^{0}x_{8}-1.21\times 10^{-2}x_{9}-1.28\times 10^{-2}x_{13}-5.96\times 10^{0}x_{15}$ |
| 11 | $6.46+1.34\times 10^{1}x_{1}-1.11\times 10^{1}x_{2}-1.41\times 10^{0}x_{3}+1.58\times 10^{0}x_{4}-6.26\times 10^{0}x_{7}-3.00\times 10^{0}x_{8}-1.92\times 10^{-3}x_{9}-4.88\times 10^{-1}x_{13}-1.05\times 10^{1}x_{15}$ |
| 14 | $-30.22+8.89\times 10^{0}x_{1}-1.99\times 10^{0}x_{2}-1.20\times 10^{1}x_{4}-3.59\times 10^{0}x_{7}+8.83\times 10^{0}x_{8}+1.15\times 10^{1}x_{13}-3.24\times 10^{0}x_{15}$ |
| 15 | $24.43+4.67\times 10^{-1}x_{1}-5.95\times 10^{-1}x_{2}-2.39\times 10^{-2}x_{3}+2.56\times 10^{0}x_{4}-7.16\times 10^{0}x_{7}-9.78\times 10^{0}x_{8}-1.50\times 10^{0}x_{13}+6.54\times 10^{-1}x_{15}$ |
| 16 | $11.32+8.23\times 10^{0}x_{1}+3.60\times 10^{0}x_{2}+6.12\times 10^{0}x_{3}-1.41\times 10^{0}x_{4}+1.31\times 10^{1}x_{7}-4.34\times 10^{0}x_{8}+2.74\times 10^{-2}x_{9}-1.15\times 10^{1}x_{13}-8.99\times 10^{-1}x_{15}$ |
| 17 | $20.39+4.95\times 10^{0}x_{1}+8.64\times 10^{0}x_{2}+6.18\times 10^{0}x_{3}-3.12\times 10^{0}x_{4}+8.99\times 10^{0}x_{7}-3.70\times 10^{0}x_{8}-1.33\times 10^{-2}x_{9}-1.19\times 10^{1}x_{13}+1.33\times 10^{0}x_{15}$ |

Table 12: RoadRunner DQN: interpretable policy boundary for logistic regression

| Action $i$ | $f_{i}(x)$ |
|---|---|
| 0 | $0.137+3.54\,x+6.66\,y-3.27\,v_{x}+37.1\,v_{y}-4.07\,\theta-3.52\,\omega+6.20\,c_{L}+4.52\,c_{R}$ |
| 1 | $0.318+11.5\,x+5.51\,y+18.3\,v_{x}+14.7\,v_{y}-41.9\,\theta-32.9\,\omega-0.354\,c_{L}-2.54\,c_{R}$ |
| 2 | $-3.41-4.62\,x-11.5\,y+5.91\,v_{x}-61.9\,v_{y}+3.86\,\theta-7.75\,\omega-1.32\,c_{L}-0.984\,c_{R}$ |
| 3 | $2.95-10.4\,x-0.643\,y-20.9\,v_{x}+10.1\,v_{y}+42.1\,\theta+44.2\,\omega-4.53\,c_{L}-0.994\,c_{R}$ |

Table 13: LunarLander PPO: interpretable policy boundary for logistic regression

| Action $i$ | $f_{i}(x)$ |
|---|---|
| 0 | $4.95-4.23\,x-1.31\,y+9.25\,v_{x}+47.5\,v_{y}+14.8\,\theta+2.87\,\omega+0.432\,c_{L}+3.11\,c_{R}$ |
| 1 | $0.0420-5.63\,x+4.25\,y+16.5\,v_{x}+11.6\,v_{y}-66.7\,\theta-27.9\,\omega-0.334\,c_{L}-0.985\,c_{R}$ |
| 2 | $-4.74+11.1\,x-3.73\,y-8.10\,v_{x}-66.1\,v_{y}-6.90\,\theta+4.13\,\omega-2.42\,c_{L}-2.39\,c_{R}$ |
| 3 | $-0.245-1.24\,x+0.796\,y-17.6\,v_{x}+7.03\,v_{y}+58.8\,\theta+20.9\,\omega+2.32\,c_{L}+0.262\,c_{R}$ |

Table 14: LunarLander A2C: interpretable policy boundary for logistic regression

| Action $i$ | $f_{i}(x)$ |
|---|---|
| 0 | $-0.774+0.798\,x+2.71\,y+1.28\,v_{x}+0.263\,v_{y}+1.63\,\theta+1.35\,\omega+0.990\,c_{L}+1.25\,c_{R}$ |
| 1 | $-0.178+3.15\,x+0.443\,y+1.70\,v_{x}+0.924\,v_{y}-5.19\,\theta-1.67\,\omega-0.338\,c_{L}+0.00963\,c_{R}$ |
| 2 | $-0.00264-3.30\,x-3.55\,y-0.417\,v_{x}-5.08\,v_{y}-1.36\,\theta-2.79\,\omega+0.439\,c_{L}-1.81\,c_{R}$ |
| 3 | $0.954-0.649\,x+0.395\,y-2.57\,v_{x}+3.89\,v_{y}+4.92\,\theta+3.10\,\omega-1.09\,c_{L}+0.549\,c_{R}$ |

Table 15: LunarLander DQN: interpretable policy boundary for logistic regression

## Appendix Q Logistic Regression’ Prompt

## Appendix R Natural Language Explanation Synthesis for Logistic Regression Policy in MsPacMan PPO

- [Logit Scores]

  - $f_{0}(x)\approx 3.84$

  - $f_{6}(x)\approx 4.89$

  - $f_{7}(x)\approx-12.02$

  - $f_{8}(x)\approx 3.29$

- [Probability Distribution]

  - The Softmax function $P(a=i\mid x)=\frac{e^{f_{i}(x)}}{\sum_{j}e^{f_{j}(x)}}$ converts logits to the following probabilities:

  - | Action ($i$) | Logit ($f_{i}$) | Probability      |
    |---------------------------|--------------------------|------------------|
    | Action 0                  | $3.84$         | $\approx 23\%$ |
    | Action 6                  | $\mathbf{4.89}$         | $\mathbf{\approx 65\%}$ |
    | Action 7                  | $-12.02$         | $\approx 0\%$ |
    | Action 8                  | $3.29$         | $\approx 13\%$ |

- [Human-Readable Explanation]

  - The agent selects Action 6 because its logit ($4.89$) is the highest, modestly ahead of Action 0 ($3.84$) and Action 8 ($3.29$), while Action 7 is strongly suppressed ($-12.02$).

  - The softmax turns this lead into a probability of $\approx 0.65$ for Action 6, versus $\approx 0.23$ and $\approx 0.13$ for Actions 0 and 8.

  - The choice is therefore confident but not deterministic: the neighbouring actions retain a non-trivial share of probability, reflecting a genuinely competitive state.
