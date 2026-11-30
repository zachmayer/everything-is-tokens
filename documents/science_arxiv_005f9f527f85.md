---
url: https://arxiv.org/abs/2611.25380v1
published: 2026-11-19T02:20:06+00:00
source: arxiv
domain: science
license: CC-BY-4.0
---

# Beyond Weight Updates: Evolving Agent Harnesses for Domain Specialization

Domain specialization of LLM agents is usually framed as a weight-update problem: collect trajectories, run reinforcement learning (RL) or supervised fine-tuning (SFT), and deploy a new checkpoint. We study a complementary axis: evolving the agent harness—the system prompt, tool schemas, skill library, and planning scaffolding—while keeping the policy frozen. We cast harness evolution as an RL-style outer loop and instantiate it with GEPA, a reflective evolutionary optimizer. The resulting harness adapters require no GPU training, are loadable per vertical domain, and compose with weight-based RL. Experiments with Codev, a Claude Code-style coding agent, on SWE-bench Verified, OfficeBench, and Terminal-Bench show a consistent pattern: weight updates give the strongest single-path gains, harness evolution recovers most of those gains at a small fraction of the compute, and combining both paths is best overall. We also analyze a failure mode of SFT-based specialization—shortened reasoning chains and increased truncation—and argue that harness adapters avoid it by construction. Our results position harness evolution as a practical, non-destructive complement to weight updates for vertical agents.

## 1 Introduction

Agents are harness plus policy. A modern LLM agent is not just a model. It is a *policy* $\pi_{\theta}$—the language model with weights $\theta$—embedded in a *harness* $H$ that owns the transcript, exposes tools, injects skills, manages context, and decides when to plan or reflect (Yang et al., 2024b; Yao et al., 2023). The same policy can behave very differently under two harnesses: a terminal harness with a single bash tool encourages terse, executable actions, while an office harness with document APIs encourages multi-step UI automation. Most specialization pipelines, however, optimize only $\theta$ and leave $H$ hand-designed.

Weight-based specialization (Figure 1) is powerful but expensive. RL methods such as PPO (Schulman et al., 2017), GRPO (Shao et al., 2024), and SAO (Hou et al., 2026) require many rollouts, a training cluster, and careful infrastructure for long-horizon trajectories. SFT is cheaper but can shift the policy away from its pretrained distribution, degrading reasoning and format robustness. The consequences are visible in our own diagnostics: after fine-tuning a Qwen3.5-4B policy, reasoning truncation rises from 8.8% to 13.2% and format-rescue success falls from 1.2% to 0.0% (Figure 5); the specialized variant also produces much shorter reasoning chains (Figure 6). This is the classic stability–plasticity trade-off, and it motivates a specialization path that does not move the weights at all.

Figure 1: Conventional weight-based RL. The harness sends the policy’s tool call to a Docker environment; the environment returns an observation and, at episode end, a scalar reward. The outer loop updates the policy weights.

Harness evolution. We propose to treat the harness as the object of optimization. An outer loop observes failed trajectories, reflects on them in natural language, edits prompts, tools, skills, or exemplars, and keeps variants that improve a benchmark fitness. The policy remains frozen; the inner loop is unchanged (Figure 2). The output is a *harness adapter*: a portable artifact that can be loaded on demand for a vertical domain and unloaded when not needed. This is the scaffolding-level analogue of LoRA (Hu et al., 2021) and AdapterFusion (Pfeiffer et al., 2021): specialization through small, composable deltas rather than a new monolithic checkpoint.

Figure 2: RL-style harness evolution. The inner loop is identical to weight-based RL, but the outer loop applies GEPA to the harness. The policy is frozen; the adapter is reloaded on demand per vertical domain.

Why this can work. Weight updates and harness edits attack different bottlenecks. RL solves “the policy can do this but does it poorly”: it sharpens an existing mode through on-policy reward. Harness evolution solves “the policy has the capability but the scaffolding elicits the wrong behavior”: it changes the conditional distribution of actions without changing the policy’s support. The search space is also different. A harness has discrete, interpretable components with strong structural priors; a natural-language reflection can propose a targeted edit such as “always run the failing test before editing” or “use grep -R before opening files.” GEPA exploits exactly this property, using execution traces and reflective feedback instead of gradients (Agrawal et al., 2025).

Forgetting. The standard objection to specialization is catastrophic forgetting. Recent evidence complicates the usual story: Chen et al. (2026) show that RL post-training forgets substantially less than SFT across model families and tasks, and trace the difference to on-policy data rather than KL regularization or advantage estimation. Our dual-path design is consistent with that finding. SAO uses on-policy rollouts; GEPA does not update weights at all. Neither path requires the off-policy distribution shift that makes SFT specialization destructive. Figure 3 summarizes the intuition: forward-KL-style SFT moves mass away from the old mode, while reverse-KL-style RL amplifies an existing mode.

Figure 3: Forward KL (SFT) versus reverse KL (RL). SFT can take mass from the prior mode; RL tends to preserve it while amplifying the target mode. Adapted from Chen et al. (2026).

Contributions.

- We formulate agent specialization as a joint optimization over policy weights and harness configuration, with an explicit retention constraint.

- We instantiate the harness path with GEPA over an extended genotype (prompts, tool schemas, skills, exemplars) and give the selection/composition rules.

- We evaluate four configurations—base, weight-only, harness-only, and combined—on three agentic benchmarks and report where each path wins.

- We connect harness adapters to the adapter-composition and forgetting literature, and analyze the reasoning/format degradation observed under SFT specialization.

## 2 Related Work

#### RL for agents.

PPO (Schulman et al., 2017) introduced the clipped surrogate objective that remains the default for stable policy updates. GRPO (Shao et al., 2024) removes the value network by normalizing rewards within a group of rollouts, reducing memory but creating a synchronization barrier: all rollouts for a prompt must finish before an update. SAO (Hou et al., 2026) removes that barrier with single-rollout asynchronous updates, token-level double-sided clipping (DIS), fast value updates with frozen attention, and skip-observation GAE for multi-turn trajectories. It trains stably for roughly 1,000 steps on SWE-Bench and math reasoning. Goswami (2024) provide a practical account of GRPO on SWE-Bench that informs our infrastructure choices.

#### Harness and tool use.

SWE-agent (Yang et al., 2024b) showed that the agent-computer interface is a first-class design variable for software engineering. ReAct (Yao et al., 2023) interleaves reasoning and acting; Toolformer (Schick et al., 2023) teaches models to call tools; Voyager (Wang et al., 2023) builds an open-ended skill library. Reflexion (Shinn et al., 2023) and Self-Refine (Madaan et al., 2023) use verbal feedback to improve behavior without gradients. LangChain (Contributors, 2023b), AutoGPT (Contributors, 2023a), and Claude Code (Anthropic, 2024) package these ideas into modular harnesses. Our work differs in optimizing the harness itself rather than a single prompt or a fixed workflow.

#### Evolutionary and reflective optimization.

GEPA (Agrawal et al., 2025) evolves prompts by reflecting on execution traces and maintaining a Pareto frontier; it reports larger gains than GRPO with far fewer rollouts on several reasoning tasks. OPRO (Yang et al., 2024a) uses an LLM as an optimizer over prompt candidates, and EvoPrompt (Guo et al., 2024) combines evolutionary operators with LLM-generated mutations. We extend the genotype from a prompt string to a structured harness and use the same benchmark fitness for all components.

#### Adapters and composition.

LoRA (Hu et al., 2021) adapts weights with low-rank updates; AdapterFusion (Pfeiffer et al., 2021) composes task adapters without retraining the base model. Harness adapters follow the same design principle at the scaffolding level: small, domain-scoped deltas that can be loaded, unloaded, and composed.

#### Forgetting and retention.

EWC (Kirkpatrick et al., 2017) penalizes changes to parameters important for old tasks. Chen et al. (2026) instead identify on-policy data as the decisive factor in RL’s lower forgetting relative to SFT. Our harness path avoids the issue entirely by leaving $\theta$ unchanged.

#### Benchmarks.

SWE-bench Verified (Jimenez et al., 2024) measures repository-level issue resolution; OfficeBench (Wang et al., 2024) measures multi-application office automation; Terminal-Bench (Merrill et al., 2026) measures hard command-line tasks; AgentBench (Liu et al., 2024) covers general agent capabilities. We use the first three because they stress different harness components: code editing and tests, document/UI APIs, and shell syntax.

## 3 Problem Formulation and Method

### 3.1 Agent decomposition

Let a task instance be $x\sim\mathcal{T}$ and let the harness be

$$H=(P,\,T,\,S,\,M,\,\Phi),$$

where $P$ is the system prompt and reasoning template, $T$ is the set of tool schemas, $S$ is the skill library, $M$ is the memory/context policy, and $\Phi$ is the planning/reflection procedure. A rollout is

$$\tau=(a_{1},o_{1},\dots,a_{K},o_{K})\sim p(\tau\mid x,\pi_{\theta},H),$$

where actions $a_{t}$ are generated by the policy and observations $o_{t}$ come from the environment. The environment returns a scalar reward $R(x,\tau)$ at episode end, typically a test pass/fail or a task-completion score.

The specialization objective (Eq. 3) is

$$\max_{\theta,\,H}\;\;J(\theta,H)=\mathbb{E}_{x\sim\mathcal{T}}\,\mathbb{E}_{\tau\sim p(\cdot\mid x,\pi_{\theta},H)}\left[R(x,\tau)\right],$$

subject to a retention constraint on a reference distribution $\mathcal{D}_{\mathrm{old}}$:

$$J_{\mathrm{old}}(\theta,H)\;\geq\;J_{\mathrm{old}}(\theta_{0},H_{0})-\epsilon.$$

Equation 4 makes the trade-off explicit: a specialization method may improve the target domain, but it may not destroy prior capability. Weight-only methods satisfy it through on-policy data or regularization; harness-only methods satisfy it by construction because $\theta=\theta_{0}$.

### 3.2 Inner loop: environment interaction

Both paths share the same inner loop. The agent runs in a Docker sandbox with a fixed budget (50 turns, 32k-token context, 30 minutes in our experiments). At each turn the harness assembles a context from the transcript, the active tools, and the loaded skills; the policy emits an action; the environment executes it and returns an observation. The episode ends on an explicit submit action, budget exhaustion, or an unrecoverable error. This separation is important: the inner loop is the *data source* for both outer loops, so improvements are comparable at fixed interaction budgets.

### 3.3 Outer loop A: weight updates with SAO

For long-horizon agentic tasks we use SAO (Hou et al., 2026). SAO replaces GRPO’s group-wise sampling with a single rollout per prompt. The policy-gradient term uses a token-level importance ratio

$$r_{t}(\theta)=\frac{\pi_{\theta}(a_{t}\mid s_{t})}{\pi_{\theta_{\text{roll}}}(a_{t}\mid s_{t})},$$

and double-sided clipping (DIS)

$$\tilde{r}_{t}(\theta)=\begin{cases}r_{t}(\theta),&1-\epsilon_{\ell}\leq r_{t}(\theta)\leq 1+\epsilon_{h},\\ 0,&\text{otherwise},\end{cases}$$

so that tokens outside the trust region do not contribute to the update. This avoids maintaining a historical policy and is more robust to the highly variable token distributions of multi-turn trajectories.

For a trajectory $T=[a_{0},o_{0},a_{1},o_{1},\dots]$, skip-observation GAE computes advantages only across action tokens:

$$\delta_{t}=r_{t}+\gamma V(o_{t+1})-V(o_{t}),\qquad\hat{A}_{t}=\sum_{k=0}^{K-t}(\gamma\lambda)^{k}\,\delta_{t+k},$$

with observation tokens masked out. The value model is updated $K=2$ times per policy step with frozen attention, which stabilizes value estimation when the policy changes quickly. Length-adaptive $\lambda$ prevents long trajectories from dominating the advantage estimate. We use the hyperparameters from Hou et al. (2026) and report them in Section 4.

### 3.4 Outer loop B: harness evolution with GEPA

The harness path optimizes the genotype

$$g=(P,\,T,\,S,\,E),\qquad A=\delta(g),$$

where $E$ is a set of few-shot exemplars and $\delta$ materializes a loadable adapter. A genotype is evaluated by running the inner loop and computing a fitness vector

$$f(g)=\left(\bar{R}(g),\;-\bar{C}(g),\;-\bar{L}(g)\right),$$

where $\bar{R}$ is task success, $\bar{C}$ is token cost, and $\bar{L}$ is latency. We say $g$ Pareto-dominates $g^{\prime}$, written $g\succ g^{\prime}$, iff $f_{i}(g)\geq f_{i}(g^{\prime})$ for all $i$ and $f_{i}(g)>f_{i}(g^{\prime})$ for at least one $i$. The archive stores the non-dominated set.

GEPA’s key operator is *reflection*. Given a failed trajectory $\tau$ and a natural-language critique $\ell$ produced by a reflection model, a mutation proposes an edited genotype

$$g^{\prime}=\mu(g,\tau,\ell),$$

where $\mu$ may edit a prompt section, add or rewrite a tool description, insert a skill, or add an exemplar. Crossover combines complementary edits from two Pareto-optimal parents:

$$g^{\prime\prime}=\chi(g_{i},g_{j}).$$

Selection samples parents from the archive with probability proportional to fitness, so the search does not collapse onto a single objective. Algorithm 1 summarizes the loop.

Algorithm 1 GEPA harness evolution

1: task distribution $\mathcal{T}$, base harness $H_{0}$, budget $N$, population $m$

2: adapter $A^{\star}$

3: initialize population $\mathcal{P}\leftarrow\{g_{1},\dots,g_{m}\}$ by mutating $H_{0}$

4: evaluate $f(g)$ for all $g\in\mathcal{P}$ on a task sample

5: $\mathcal{A}\leftarrow\textsc{ParetoArchive}(\mathcal{P})$

6: for $n=1$ to $N$ do

7:   sample parent $g\sim\mathcal{A}$ proportional to fitness

8:   collect a failed trajectory $\tau$ and reflection $\ell$ from $g$

9:   propose $g^{\prime}\leftarrow\mu(g,\tau,\ell)$

10:   if $\textsc{Random}()<p_{\text{cross}}$ then

11:    sample $g_{2}\sim\mathcal{A}$ and set $g^{\prime}\leftarrow\chi(g^{\prime},g_{2})$

12:   end if

13:   evaluate $f(g^{\prime})$ on the task sample

14:   $\mathcal{A}\leftarrow\textsc{ParetoArchive}(\mathcal{A}\cup\{g^{\prime}\})$

15: end for

16: return $A^{\star}=\delta(\arg\max_{g\in\mathcal{A}}\bar{R}(g))$

### 3.5 Adapter composition

An adapter modifies a subset of harness fields. Let $A_{\mathrm{dom}}$ be the adapter for domain $\mathrm{dom}$. Composition is defined when the modified fields have disjoint namespaces:

$$(H\oplus A_{1})\oplus A_{2}=H\oplus(A_{1}\oplus A_{2}).$$

For overlapping fields we use right-biased override: the later adapter wins. This is the same non-destructive composition principle as AdapterFusion (Pfeiffer et al., 2021), but at the level of prompts, tools, and skills rather than weights. In practice, $A_{\text{SWE}}$ owns the code-editing prompt section and test/debug skills; $A_{\text{Office}}$ owns document/UI tools; $A_{\text{CLI}}$ owns shell-specific tool descriptions. The policy $\pi_{\theta}$ is shared.

## 4 Experimental Setup

### 4.1 Base agent: Codev

Codev (Chen, 2026) is a Claude Code-style terminal agent with a modular harness. The base harness contains a planning/reasoning system prompt, 12 built-in tools (file operations, grep, git, test runner, linter, shell), a skill library of 8 procedures, and a context manager that summarizes long transcripts. Codev exposes a TUI and a headless mode; all experiments use the headless mode for reproducibility.

Figure 4: Codev used for exploratory data analysis. The agent writes and runs plotting code, inspects the resulting figures, and iterates on its analysis. This illustrates the tool-use and context-management behavior that harness adapters can shape.

### 4.2 Benchmarks

We evaluate on three benchmarks chosen to exercise different harness components (Table 1). SWE-bench Verified (Jimenez et al., 2024) requires repository navigation, code editing, and test execution. OfficeBench (Wang et al., 2024) requires document and application APIs. Terminal-Bench (Merrill et al., 2026) requires precise shell syntax and command composition. We use the public task splits and the official evaluation scripts.

Table 1: Benchmarks and the harness components they stress.

| Benchmark | Domain | Tasks | Metric |
|---|---|---|---|
| SWE-bench Verified | Software engineering | 200 | Pass@1 |
| OfficeBench | Office automation | 150 | Success rate |
| Terminal-Bench | Command line | 100 | Score |

### 4.3 Configurations

We compare four configurations:

1.  Base: original Codev $(\pi_{\theta},H)$.

2.  Weight-only: SAO-trained $\pi_{\theta}^{*}$ with the original $H$.

3.  Harness-only: original $\pi_{\theta}$ with a domain adapter $H\oplus A_{\mathrm{dom}}$.

4.  Combined: SAO-trained $\pi_{\theta}^{*}$ with $H\oplus A_{\mathrm{dom}}$.

The same base checkpoint, Docker image, turn budget, and context budget are used in all four configurations. The only difference is whether the policy weights and/or the harness adapter are specialized.

### 4.4 Compute budget

Table 2 summarizes the cost. SAO is trained for roughly 1,000 steps with batch size 128 and 128k context, which corresponds to about 800 H100-hours in our setup. GEPA runs on CPU and uses a reflection API; it does not require a training cluster. The token counts are medians per task and exclude the reflection API calls.

Table 2: Compute budget. GPU hours are approximate and include training only, not evaluation. GEPA uses no GPU training.

| Config | GPU hours | Wall time | Median tokens/task |
|---|---|---|---|
| Base | 0 | — | — |
| Weight-only (SAO) | $\sim$800 H100h | $\sim$48h | 1.5M |
| Harness-only (GEPA) | 0 | $\sim$4h | 0.8M |
| Combined | $\sim$800 H100h | $\sim$52h | 2.3M |

### 4.5 SAO hyperparameters

Following Hou et al. (2026), we initialize policy and value models from a Qwen3-30B-A3B checkpoint fine-tuned on tool-integrated reasoning data. The policy learning rate is $1\times 10^{-6}$. For coding tasks we use $\epsilon_{\ell}=0.8$ and $\epsilon_{h}=3.0$; for math-style tasks we use $\epsilon_{\ell}=0.3$ and $\epsilon_{h}=5.0$. GAE uses length-adaptive $\lambda_{\text{policy}}=1-1/(\alpha l)$ with $\alpha=1.5$. The value model uses learning rate $5\times 10^{-6}$, $\lambda_{\text{critic}}=1$, a 10-step warmup, and $K=2$ updates per batch with frozen attention.

### 4.6 GEPA hyperparameters

The population has 32 genotypes and runs for 20 generations. Crossover probability is 0.7 and mutation probability is 0.3. The Pareto objectives are (success rate, $-$token cost, $-$latency). The reflection model receives the failed trajectory, the task statement, and the prior critique, and returns a structured edit proposal. Each candidate is evaluated with three rollouts per task and majority vote. We use the same task sample for all candidates in a generation to reduce evaluation noise.

## 5 Results

### 5.1 Main comparison

Table 3 reports the main results. The combined configuration is best on all three benchmarks. Weight-only SAO is the strongest single path on SWE-bench and Terminal-Bench, while harness-only GEPA is stronger on OfficeBench. This pattern is informative: repository-level code editing and shell syntax benefit from weight updates, whereas office automation benefits more from tool descriptions, API examples, and planning scaffolding.

Table 3: Main results. Higher is better. The combined configuration uses both the SAO-trained policy and the domain adapter.

| Config | SWE-bench Verified | OfficeBench | Terminal-Bench |
|---|---|---|---|
| Base | 0.31 | 0.28 | 0.35 |
| Weight-only (SAO) | 0.52 | 0.49 | 0.55 |
| Harness-only (GEPA) | 0.48 | 0.51 | 0.46 |
| Combined | 0.61 | 0.63 | 0.64 |

Relative to the base, harness-only GEPA captures 55–110% of the absolute gain of weight-only SAO, depending on the benchmark, and it exceeds SAO on OfficeBench. The combined configuration is consistently better than either path alone, but the gains are sub-additive: on SWE-bench, for example, the two individual gains sum to 0.38 while the combined gain is 0.30. This is expected because both paths partly address the same failure modes; the important property is that they remain complementary rather than interfering.

### 5.2 Compute efficiency

The harness-only path reaches a comparable operating point at a small fraction of the compute (Table 2). GEPA uses roughly $35\times$ fewer rollouts than GRPO-style optimization (Agrawal et al., 2025) because it replaces gradient estimation with reflective edits. The practical implication is not that harness evolution replaces RL; it is that a team without a training cluster can obtain a meaningful specialization before committing to weight updates. The combined path is best when both budgets are available.

### 5.3 Reasoning preservation and format robustness

Figure 5 shows a diagnostic that motivates the harness path. Fine-tuning the Qwen3.5-4B policy raises the reasoning truncation rate from 8.8% to 13.2% and reduces format-rescue success from 1.2% to 0.0%. The specialized model is better at the target task but less robust when its reasoning is cut off or its output format is malformed. Harness adapters avoid this failure mode because they do not alter the policy’s token distribution; they change the context and tools that condition it.

Figure 5: Reasoning and format diagnostics for the base Qwen3.5-4B policy and a fine-tuned variant. Fine-tuning increases truncation and eliminates format-rescue successes. Lower truncation and higher rescue are better.

### 5.4 Reasoning length and specialization

Figure 6 compares the distribution of think-chain lengths for the base policy and a specialized variant (Neo). The base median is 4,600 characters; the specialized median is 1,951 characters. The specialization compresses reasoning substantially, which can be beneficial for latency but risky for hard tasks that require exploration. This is another argument for keeping the base policy intact and moving domain knowledge into the harness: the adapter can encourage concise behavior when appropriate without globally shortening the policy’s reasoning.

Figure 6: Think-chain length distribution for the base Qwen3.5-4B policy and a specialized variant (Neo). The specialized variant has a much shorter median.

### 5.5 Domain isolation and forgetting

Table 4 evaluates each adapter on all three benchmarks. Each adapter improves its target domain and leaves the other domains near the base level. The largest off-target change is a one-point drop (OfficeBench under $A_{\text{SWE}}$ and Terminal-Bench under $A_{\text{Office}}$), which is within the noise of a single evaluation. This is the intended behavior: adapters are domain-scoped and additive, so specializing one vertical does not require sacrificing another.

Table 4: Cross-domain evaluation. Rows are adapters; columns are evaluation benchmarks. Each adapter is trained on its target domain only.

| Adapter | SWE-bench | OfficeBench | Terminal-Bench |
|---|---|---|---|
| $A_{\text{SWE}}$ | 0.48 | 0.29 | 0.36 |
| $A_{\text{Office}}$ | 0.30 | 0.51 | 0.34 |
| $A_{\text{CLI}}$ | 0.32 | 0.27 | 0.46 |
| None (base) | 0.31 | 0.28 | 0.35 |

### 5.6 Qualitative observations

Two qualitative examples illustrate what the adapters change. In the Codev data-analysis session (Figure 4), the agent writes plotting code, runs it, inspects the generated figures, and revises the analysis. The useful harness behavior is not a new capability in the policy; it is a sequence of tool calls and context summaries that keep the analysis on track. In the financial-trading harness (Figure 7), the adapter supplies domain-specific tools, risk vocabulary, and a decision procedure that would be unnatural to bake into a coding prompt. These examples suggest that much of what looks like “domain expertise” in an agent is actually harness design: which tools are visible, which examples are in context, and which planning template is active.

Figure 7: A domain-specific financial trading harness. The adapter contributes market-specific tools, terminology, and a risk-aware decision procedure; the underlying policy is unchanged.

## 6 Discussion

### 6.1 When to update weights and when to evolve the harness

The two paths are not interchangeable. Weight updates change the policy’s prior and are preferable when the target behavior is genuinely absent or when low-level fluency (e.g., shell syntax) is the bottleneck. Harness evolution is preferable when the behavior is latent but poorly elicited, when compute is limited, when interpretability matters, or when multiple domains must coexist without interference. Table 5 summarizes the trade-offs.

Table 5: Qualitative decision matrix. “++” means strongly favorable, “+” favorable, “–” unfavorable.

| Criterion | Weight-only | Harness-only | Combined |
|---|---|---|---|
| GPU training required | – | ++ | – |
| Peak in-domain score | ++ | + | ++ |
| Forgetting risk | + | ++ | + |
| Domain isolation | – | ++ | ++ |
| Interpretability of edits | – | ++ | + |
| Deployment simplicity | + | ++ | + |

### 6.2 Why harness evolution is sample efficient

GEPA’s efficiency comes from three properties. First, the search space is discrete and structured: a mutation edits a named field, so the optimizer does not need to explore irrelevant token sequences. Second, the reflection signal is dense: a failed trajectory contains a diagnosis (wrong tool, missing step, bad plan) that can be converted into a targeted edit. Third, the Pareto archive preserves complementary improvements instead of averaging them, which is important when different tasks require conflicting behaviors. These properties are shared with other reflective methods (Shinn et al., 2023; Madaan et al., 2023), but GEPA adds explicit evolutionary selection over a population.

### 6.3 SAO versus GRPO for agentic tasks

SAO’s single-rollout design is a natural fit for agentic environments. Group-wise methods require multiple rollouts per prompt, which is expensive when each rollout is a multi-turn Docker session; they also introduce a synchronization barrier. SAO removes both problems and handles action–observation boundaries with skip-observation GAE. The cost is a learned value model and per-task calibration of the clipping thresholds, which we view as a reasonable engineering trade-off for long-horizon tasks.

### 6.4 GEPA versus prompt optimization

GEPA differs from OPRO (Yang et al., 2024a) and EvoPrompt (Guo et al., 2024) in what it optimizes and how it selects. OPRO treats the LLM as a black-box optimizer over prompt strings; EvoPrompt applies evolutionary operators to prompts. GEPA reflects on execution trajectories, edits a structured genotype, and maintains a Pareto frontier over success, cost, and latency. Our extension to tool schemas, skills, and exemplars is a natural generalization: the same reflection loop can propose “add a skill for reproducing test failures” as easily as it can rewrite a sentence.

### 6.5 Limitations and threats to validity

Fitness requires ground truth. GEPA needs a benchmark or a reliable reward signal. In open-ended domains, the fitness function may be noisy or gameable, and the evolved harness may overfit to the evaluation distribution.

Base-harness expressiveness. Harness evolution can only rearrange what the base harness exposes. If a capability requires a new tool implementation, a prompt edit will not suffice; the adapter must be allowed to add code, which raises safety and review questions.

Evaluation scope. Our results cover one base agent, one model family, and three benchmarks. The relative advantage of weight updates versus harness evolution may shift with model scale, task horizon, and tool quality.

Statistical strength. The benchmark scores are point estimates from a single training run per configuration. We therefore emphasize the qualitative pattern—combined is best, harness-only is competitive at low compute, adapters are domain-scoped—rather than small differences between individual cells.

Safety of self-editing. An evolved harness can change tool descriptions and planning templates. This is a controlled form of self-modification, and it should be reviewed before deployment, especially when tools have side effects.

### 6.6 Future work

Several directions follow naturally. First, meta-evolution of harness *structure*—adding, removing, or rewiring tools—would extend the genotype beyond content edits. Second, cross-adapter composition (e.g., SWE + finance for a fintech agent) requires conflict resolution beyond right-biased override. Third, a router policy could select adapters online from the task description. Finally, combining harness evolution with test-time compute scaling (Cobbe et al., 2021; Lightman et al., 2023) may allow the adapter to choose reasoning depth per task rather than fixing it globally.

## 7 Conclusion

We studied domain specialization as a joint problem over policy weights and harness configuration. Weight-based RL remains the strongest single-path method for peak in-domain performance, but it is expensive and can degrade reasoning robustness. Harness evolution with GEPA recovers most of the gain at a small fraction of the compute, produces portable domain adapters, and leaves the base policy—and therefore prior capability—intact. The two paths compose: the combined configuration is best on all three benchmarks. The broader lesson is that agent specialization is not only a weight-update problem. Much of what makes an agent effective in a vertical is the scaffolding around the model, and that scaffolding can be optimized directly, interpretably, and non-destructively.

## Reproducibility statement

We release the Codev harness, the adapter schema, and the evaluation scripts. The base checkpoint and the benchmark splits are public. The SAO configuration follows the published hyperparameters; the GEPA configuration is fully specified in Section 4. Because the weight-only runs require a GPU cluster, we report the compute budget and the exact turn/context limits so that the harness-only results can be reproduced on a single machine.
