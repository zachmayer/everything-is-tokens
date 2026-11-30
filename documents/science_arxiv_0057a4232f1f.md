---
url: https://arxiv.org/abs/2611.28809v1
published: 2026-11-21T13:51:15+00:00
source: arxiv
domain: science
license: CC-BY-4.0
---

# RadAG: Reward-Adversarial Attention Guidance for Efficient Inference-Time Alignment of Diffusion Models

Diffusion and flow-based models have achieved remarkable success in generation, yet their samples often remain suboptimal in fidelity and text alignment. Two lines of inference-time methods address this: extrapolation guidance, such as classifier-free guidance (CFG) and its variants, and reward guidance, which aligns samples with reward models of human preference. Extrapolation guidance needs only forward passes, but it builds its reference by heuristic rules unrelated to the reward and therefore cannot steer sampling toward a given reward. Gradient-based reward guidance steers sampling directly toward a higher reward, but backpropagates through the entire generator at every step. This trade-off raises the question of *whether extrapolation guidance can steer sampling toward a higher reward without a full backward pass*. To answer this, we introduce Reward-Adversarial Attention Guidance (RadAG), which constructs the reference by perturbing the attention logits of a single block against their reward gradient and extrapolates away from it. We prove that this update increases the reward of the clean estimate to first order, while its backward pass stops at the perturbed block instead of traversing the entire generator. On FLUX.2-klein-4B and 9B with PickScore and aesthetic rewards, RadAG achieves the highest target reward in every setting with 30–65% less time than gradient-based and candidate-based baselines.

Figure 1: RadAG aligns a diffusion model with a reward at low cost. (a) Samples of the base model (Vanilla) and RadAG from the same prompts and seeds. (b) Samples of DPS [12], NoiseTilt [30], and RadAG with their time per image; across our settings, RadAG takes 30–65% less time than gradient-based and candidate-based baselines (Sec. 5.2).

Figure 2: Comparison of RadAG with existing methods. (a) Gradient-based guidance backpropagates the reward through the entire generator, (b) candidate-based search selects among $K$ samples, and (c) perturbation-based attention guidance modifies attention by a heuristic rule. (d) RadAG stops the reward gradient at the attention logits of block $\ell$ and moves them against it.

## 1 Introduction

Diffusion and flow-based models have achieved remarkable success in image generation [26, 45, 20] and are rapidly extending to video [58, 41]. Without guidance, however, their samples are often suboptimal, losing detail or missing parts of the prompt.

Inference-time guidance addresses this by modifying the prediction during sampling, and classifier-free guidance (CFG) [25], which extrapolates the conditional prediction away from an unconditional one, is the dominant approach. CFG has inspired a family of extrapolation guidance methods that replace the unconditional reference with other degraded predictions, obtained from a less-trained version of the model [34] or from attention-based perturbations of the model [28, 1, 27, 36]. These methods improve samples using forward passes only, but their references follow heuristic rules unrelated to the reward, so they cannot steer sampling toward a given reward.

Reward guidance offers an alternative that steers sampling toward a higher reward directly, using reward models of human preference [40, 64, 53]. Unlike fine-tuning [7, 14, 17], which requires training for each reward, inference-time reward guidance keeps the generator frozen. Besides candidate-based search [43, 39, 32], whose cost grows with the number of candidates, the most direct approach is gradient-based guidance [12, 66, 30], which evaluates the reward on the estimated clean sample and differentiates it with respect to the noisy sample. Because the clean estimate is a function of the generator output, this gradient requires backpropagation through the reward model, the decoder, and the entire generator at every step (Fig. 2).

Table 1: Comparison of inference-time guidance methods.

| Method | No extra training | No candidate branching | Reward- guided | No full backward |
|---|---|---|---|---|
| CFG [25] | ✗ | ✓ | ✗ | ✓ |
| DPS [12], NoiseTilt [30] | ✓ | ✓ | ✓ | ✗ |
| SVDD-PM [43] | ✓ | ✗ | ✓ | ✓ |
| PAG [1], SEG [27] | ✓ | ✓ | ✗ | ✓ |
| RadAG (Ours) | ✓ | ✓ | ✓ | ✓ |

Extrapolation guidance is thus efficient but cannot steer toward a reward, whereas gradient-based guidance steers toward a reward at a high cost (Table 1). This trade-off raises the question: *Can extrapolation guidance steer sampling toward a higher reward without a full backward pass?*

To answer this question, we first examine what the reference of extrapolation guidance moves away from. Visualizing attention, we find that existing references perturb it by rules unrelated to the image content, whereas the reward is most sensitive to the attention logits on the objects of each sample, where the base attention also concentrates.

Building on this observation, we propose Reward-Adversarial Attention Guidance (RadAG), which perturbs these logits in the direction that lowers the reward and extrapolates away from the resulting prediction. We prove that this update increases the reward of the clean estimate to first order, and since it keeps the form of CFG, existing refinements of CFG can also be applied. To compute the reward gradient efficiently, we further introduce a partial backward pass that stops at the perturbed block instead of traversing the entire generator, together with forward reuse that computes the reference from the cached computation before this block. We summarize our contributions as follows:

- To steer extrapolation guidance toward a reward, we propose RadAG, which perturbs attention logits against their reward gradient to construct the reference, and prove its first-order reward ascent.

- RadAG stops the generator backward pass at the perturbed block and reuses the forward computation before it, which makes the generator backward pass more than 6$\times$ faster than that of DPS.

- Across model scales and rewards, RadAG achieves a better reward–time trade-off than existing inference-time guidance (Fig. 3). Combined with existing refinements of CFG, RadAG+ raises the target reward further at no additional backward cost.

Figure 3: Reward–time trade-off of reward-based methods. Target reward versus generation time for Table 2, with batch size 4 (4B) and 2 (9B) on one NVIDIA RTX A6000; upper left is better.

## 2 Background

### 2.1 Diffusion and Flow-Based Generative Models

Diffusion and flow-based generative models [26, 45, 46] generate a clean latent $\boldsymbol{z}_{0}$ from Gaussian noise $\boldsymbol{\epsilon}\sim\mathcal{N}(\mathbf{0},\mathbf{I})$ by reversing a noising process. With the linear interpolant $\boldsymbol{z}_{t}=(1-t)\boldsymbol{z}_{0}+t\boldsymbol{\epsilon}$ for $t\in[0,1]$, flow matching [45, 46] trains a velocity field $\boldsymbol{v}_{\theta}$ conditioned on $c$ by

$$\min_{\theta}\,\mathbb{E}_{t,\boldsymbol{z}_{0},\boldsymbol{\epsilon}}\big\|(\boldsymbol{\epsilon}-\boldsymbol{z}_{0})-\boldsymbol{v}_{\theta}(\boldsymbol{z}_{t},t,c)\big\|_{2}^{2}.$$

Since the regression target is $\boldsymbol{\epsilon}-\boldsymbol{z}_{0}$, the prediction also gives a clean estimate,

$$\hat{\boldsymbol{z}}_{0|t}=\boldsymbol{z}_{t}-t\,\boldsymbol{v}_{\theta}(\boldsymbol{z}_{t},t,c),$$

the flow counterpart of Tweedie’s formula for the posterior mean $\mathbb{E}[\boldsymbol{z}_{0}\mid\boldsymbol{z}_{t},c]$ [18, 38]. Sampling proceeds from $t=1$ to $t=0$, and for $t^{\prime}<t$ an Euler step reads

$$\boldsymbol{z}_{t^{\prime}}=\boldsymbol{z}_{t}+(t^{\prime}-t)\,\boldsymbol{v}_{\theta}(\boldsymbol{z}_{t},t,c).$$

Guidance replaces $\boldsymbol{v}_{\theta}$ in Eq. (3) with a modified prediction. A VAE decoder $\mathcal{D}$ [52] maps the clean estimate to the image $\hat{\boldsymbol{x}}_{0|t}=\mathcal{D}(\hat{\boldsymbol{z}}_{0|t})$ for reward evaluation.

### 2.2 Classifier-Free and Perturbation-Based Attention Guidance

Classifier-free guidance (CFG) [25] trains the generator with condition dropout so that it also predicts $\boldsymbol{v}_{\theta}(\boldsymbol{z}_{t},t,\varnothing)$ under the null condition $\varnothing$. Abbreviating $\boldsymbol{v}_{\theta}(\boldsymbol{z}_{t},t,c)$ as $\boldsymbol{v}_{\theta}$ and taking $\boldsymbol{v}_{\mathrm{ref}}=\boldsymbol{v}_{\theta}(\boldsymbol{z}_{t},t,\varnothing)$, CFG replaces the Euler step of Eq. (3) with

$$\boldsymbol{z}_{t^{\prime}}=\boldsymbol{z}_{t}+(t^{\prime}-t)\big[\boldsymbol{v}_{\theta}+w\big(\boldsymbol{v}_{\theta}-\boldsymbol{v}_{\mathrm{ref}}\big)\big],$$

where $w\geq 0$ is the guidance scale. Since $\boldsymbol{v}_{\theta}-\boldsymbol{v}_{\mathrm{ref}}$ is proportional to the score of $p(c\mid\boldsymbol{z}_{t})$, CFG tilts the conditional distribution toward a higher implicit reward $\log p(c\mid\boldsymbol{z}_{t})$ [25]. We refer to updates of the form of Eq. (4), with any reference prediction $\boldsymbol{v}_{\mathrm{ref}}$, as extrapolation guidance. Other methods change the reference. For example, autoguidance [34] takes $\boldsymbol{v}_{\mathrm{ref}}$ from a less-trained version of the generator, and perturbation-based attention guidance takes it from the pretrained generator with modified attention. At block $\ell$, attention computes

$$\mathrm{Attn}_{\ell}=\texttt{Softmax}(\mathbf{S}_{\ell})\,\mathbf{V}_{\ell},\qquad\mathbf{S}_{\ell}=\mathbf{Q}_{\ell}\mathbf{K}_{\ell}^{\top}/\sqrt{d},$$

where $\mathrm{Attn}_{\ell}$ is the attention output, $\mathbf{S}_{\ell}$ are the attention logits, $\mathbf{A}_{\ell}=\texttt{Softmax}(\mathbf{S}_{\ell})$ is the attention map over keys, and $d$ is the key dimension per head. SAG [28] blurs the input regions selected by $\mathbf{A}_{\ell}$, PAG [1] replaces $\mathbf{A}_{\ell}$ with the identity, SEG [27] smooths $\mathbf{A}_{\ell}$ by blurring the queries, and ASAG [36] recomputes $\mathbf{A}_{\ell}$ adversarially with Sinkhorn iterations. These heuristic rules do not depend on any reward, so they cannot steer sampling toward a given reward even when one is available.

### 2.3 Gradient-Based Guidance

Let $R(\boldsymbol{x},c)$ be a differentiable scalar reward, such as a model of human preference, with larger values indicating better alignment. Gradient-based guidance evaluates the reward on the decoded clean estimate and differentiates it with respect to the noisy sample,

$$\boldsymbol{g}_{z_{t}}=\nabla_{\boldsymbol{z}_{t}}R\big(\mathcal{D}(\hat{\boldsymbol{z}}_{0|t}),c\big),$$

and adds it to the Euler step of Eq. (3):

$$\boldsymbol{z}_{t^{\prime}}=\boldsymbol{z}_{t}+(t^{\prime}-t)\,\boldsymbol{v}_{\theta}+\lambda_{t}\boldsymbol{g}_{z_{t}},$$

where $\lambda_{t}\geq 0$ is the correction strength, including any schedule-dependent scaling. This form follows diffusion posterior sampling (DPS) [12], which uses a measurement log-likelihood in place of the reward, and FreeDoM [66], which repeats the guided step within a range of noise levels; NoiseTilt [30] instead injects a whitened reward gradient through the stochastic noise term. Compared with Eq. (4), the correction $\lambda_{t}\boldsymbol{g}_{z_{t}}$ steers toward the reward directly, but because $\hat{\boldsymbol{z}}_{0|t}$ depends on the generator prediction, computing it requires backpropagation through the reward model, the decoder, and all generator blocks at every step (Fig. 2). LAGS [35] and QGF [69] avoid this backward pass by approximating the Jacobian of the clean estimate with a finite difference or the identity, whereas RadAG takes the exact gradient at the attention logits of a late block (App. A).

## 3 Motivation

Extrapolation guidance moves the prediction away from a reference, so what it improves depends on how the reference differs from the base prediction. For perturbation-based attention guidance, this difference lies in the attention of one block. We therefore examine what existing references change in the attention, and which attention a reference would have to change to raise a given reward.

#### Content-agnostic references.

Fig. 5 shows, for an image query (circle) in each example, its attention over the image keys in the base model and in the references of PAG and SEG, which act on this image-to-image part of the joint attention. In the base model, the query on the bird attends to the bird, and the query on the giraffe attends to the giraffe. PAG replaces this row with the identity, so the query attends only to itself, and SEG spreads it almost uniformly over the image. Both apply the same heuristic to every query, prompt, and reward, so the reference, and with it the direction of improvement, is unrelated to the target reward.

#### Reward sensitivity.

To find which attention a reference should change instead, we measure how strongly the reward depends on each attention logit and define the reward sensitivity as the gradient of the reward of the clean estimate in Eq. (2) with respect to the attention logits of block $\ell$,

$$\boldsymbol{g}_{S_{\ell}}=\nabla_{\mathbf{S}_{\ell}}R\big(\mathcal{D}(\hat{\boldsymbol{z}}_{0|t}),c\big).$$

The last column of Fig. 5 shows its magnitude for the same query: unlike the references of PAG and SEG, it concentrates on the queried object.

Figure 4: Attention of the references and reward sensitivity. Attention of an image query (circle) over the image keys in the base model, PAG, and SEG, and its reward sensitivity $|\boldsymbol{g}_{S_{\ell}}|$.

Figure 5: Concentration of the maps on the queried object. Rank and mass accuracy of the PAG and SEG attention maps and of the reward sensitivity of RadAG against the mask of the queried object over 100 COCO prompts; the dashed line is the object area.

#### Concentration on objects.

Fig. 5 checks this over 100 COCO prompts. For each prompt, we segment the object under the query with Mask2Former [11] and compare its mask with the map of the query by two standard measures for heatmaps [3]: rank accuracy, the share of the $K$ largest entries of the map that fall inside the mask, where $K$ is the mask size, and mass accuracy, the share of the sum of the map inside the mask (App. D.2). A map that does not prefer the object scores the object area in both, 15% on average. The reward sensitivity scores 55% and 45%, three to four times this area, whereas the PAG and SEG maps stay at or below it, so they change the attention on the object no more than a uniform map would.

Therefore, the reward of a sample depends mainly on the attention to its objects, which heuristic references do not target. If the reference instead changes exactly these logits in the direction that lowers the reward, extrapolating away from it moves the sample where the reward is decided and should raise the reward.

## 4 Method

Following Sec. 3, we construct a reference that lowers the reward through the attention logits and prove that extrapolating away from it raises the reward (Sec. 4.1), compute this reference with a partial backward pass and forward reuse (Sec. 4.2), and extend RadAG with refinements of extrapolation guidance (Sec. 4.3).

### 4.1 Reward-Adversarial Attention Guidance

#### Reward-adversarial reference.

Sec. 3 showed that the reward depends mainly on the attention logits with a large reward sensitivity $\boldsymbol{g}_{S_{\ell}}$ in Eq. (8), and RadAG constructs its reference by lowering the reward through exactly these logits. It first normalizes the sensitivity as

$$\tilde{\boldsymbol{g}}_{S_{\ell}}=\frac{\boldsymbol{g}_{S_{\ell}}-\operatorname{mean}_{\mathcal{K}}(\boldsymbol{g}_{S_{\ell}})}{\operatorname{RMS}(\boldsymbol{g}_{S_{\ell}})},$$

where $\operatorname{mean}_{\mathcal{K}}$ takes the mean of each row over the image keys $\mathcal{K}$ and $\operatorname{RMS}(\boldsymbol{x})=\|\boldsymbol{x}\|_{2}/\sqrt{\dim\boldsymbol{x}}$. The normalization serves two purposes. First, the centering removes the part of $\boldsymbol{g}_{S_{\ell}}$ that raises all image-key logits of a query equally; this part only shifts attention between image and text keys. Second, the division by the RMS makes the perturbation strength independent of the scale of the reward. The normalization is applied separately to image and text queries and leaves the logits to text keys unchanged (App. B).

RadAG then moves the logits against this direction and takes the resulting prediction as the reference,

$$\mathbf{S}_{\mathrm{adv}}=\mathbf{S}_{\ell}-\alpha\,\tilde{\boldsymbol{g}}_{S_{\ell}},\qquad\boldsymbol{v}_{\mathrm{adv}}=\boldsymbol{v}_{\theta}(\boldsymbol{z}_{t},t,c;\mathbf{S}_{\mathrm{adv}}),$$

where $\alpha>0$ is the perturbation strength and $\boldsymbol{v}_{\theta}(\boldsymbol{z}_{t},t,c;\mathbf{S})$ is the prediction with the logits of block $\ell$ replaced by $\mathbf{S}$, which is the base prediction $\boldsymbol{v}_{\theta}$ for $\mathbf{S}=\mathbf{S}_{\ell}$.

Moving the logits against $\tilde{\boldsymbol{g}}_{S_{\ell}}$ lowers the reward most rapidly to first order, so $\boldsymbol{v}_{\mathrm{adv}}$ is a prediction with a lower target reward. Unlike gradient-based guidance, which differentiates the reward with respect to the latent through the entire generator, RadAG differentiates it only with respect to the attention logits on which it depends (Sec. 3), so the backward pass stops at block $\ell$ (Sec. 4.2). $\boldsymbol{v}_{\mathrm{adv}}$ thus plays the role of the unconditional prediction in CFG, and extrapolating away from it raises the reward.

#### Update rule.

RadAG replaces the reference prediction $\boldsymbol{v}_{\mathrm{ref}}$ in Eq. (4) with $\boldsymbol{v}_{\mathrm{adv}}$:

$$\boldsymbol{z}_{t^{\prime}}=\boldsymbol{z}_{t}+(t^{\prime}-t)\underbrace{\big[\boldsymbol{v}_{\theta}+w\big(\boldsymbol{v}_{\theta}-\boldsymbol{v}_{\mathrm{adv}}\big)\big]}_{\boldsymbol{v}_{\mathrm{RadAG}}},$$

and repeats this step from $t=1$ to $t=0$ (Algorithm 1).

#### Reward ascent.

To verify that moving away from $\boldsymbol{v}_{\mathrm{adv}}$ raises the reward, we write the reward of the clean estimate computed from a velocity $\boldsymbol{v}$ by Eq. (2) as

$$R_{t}(\boldsymbol{v})=R\big(\mathcal{D}(\hat{\boldsymbol{z}}_{0|t}),c\big),\qquad\hat{\boldsymbol{z}}_{0|t}=\boldsymbol{z}_{t}-t\,\boldsymbol{v},$$

so that $\boldsymbol{g}_{S_{\ell}}=\nabla_{\mathbf{S}_{\ell}}R_{t}(\boldsymbol{v}_{\theta})$. To first order in $\alpha$, the reference then lowers the reward by $\Delta=\alpha\langle\boldsymbol{g}_{S_{\ell}},\tilde{\boldsymbol{g}}_{S_{\ell}}\rangle\geq 0$ (App. B.2), $R_{t}(\boldsymbol{v}_{\mathrm{adv}})=R_{t}(\boldsymbol{v}_{\theta})-\Delta$, and Proposition 1 shows that the update raises it.

###### Proposition 1 (Extrapolation from a reward-adversarial reference ascends the reward).

Assume that $\mathbf{S}\mapsto\boldsymbol{v}_{\theta}(\boldsymbol{z}_{t},t,c;\mathbf{S})$ is twice continuously differentiable near $\mathbf{S}_{\ell}$ and that $R_{t}$ is twice continuously differentiable near $\boldsymbol{v}_{\theta}$. For fixed $w>0$, as $\alpha\to 0$,

$$R_{t}(\boldsymbol{v}_{\mathrm{RadAG}})-R_{t}(\boldsymbol{v}_{\theta})=w\,\Delta+O(\alpha^{2}),$$

where $\Delta=\alpha\langle\boldsymbol{g}_{S_{\ell}},\tilde{\boldsymbol{g}}_{S_{\ell}}\rangle$.

Proposition 1 states that the update gains $w$ times the reward $\Delta$ that the reference loses, since by Eq. (11) it reverses the deviation $\boldsymbol{v}_{\mathrm{adv}}-\boldsymbol{v}_{\theta}$ of the reference and scales it by $w$. Here $\langle\boldsymbol{g}_{S_{\ell}},\tilde{\boldsymbol{g}}_{S_{\ell}}\rangle$ is the rate at which the reward falls as the logits move along $-\tilde{\boldsymbol{g}}_{S_{\ell}}$, that is, the strength of the reward sensitivity of block $\ell$, so the gain grows with this sensitivity, which Sec. 3 found to be large on the queried objects. Since $\Delta>0$ unless $\boldsymbol{g}_{S_{\ell}}$ is constant over the image keys of every query (App. B.2), RadAG raises the reward of the clean estimate for any differentiable target reward.

Figure 6: Efficient computation of RadAG. (a) Partial backward: the reward gradient stops at $\mathbf{S}_{\ell}$. (b) Forward reuse: the reference pass reruns only $f_{\ell},\dots,f_{L}$ from the cached $\boldsymbol{h}_{\ell}$ with $\mathbf{S}_{\mathrm{adv}}$.

Algorithm 1 Inference-Time Sampling with RadAG.

1: condition $c$, times $1=t_{0}>\dots>t_{K}=0$, block $\ell$, strengths $\alpha,w$

2: $\boldsymbol{z}_{t_{0}}\sim\mathcal{N}(\mathbf{0},\mathbf{I})$

3: for $k=0,\dots,K-1$ do

4:   $t\leftarrow t_{k}$, $t^{\prime}\leftarrow t_{k+1}$

5:   $\boldsymbol{h}_{\ell},\boldsymbol{v}_{\theta}\leftarrow$ Eq. (14) $\triangleright$ graph from $\mathbf{S}_{\ell}$ on

6:   $\boldsymbol{g}_{S_{\ell}}\leftarrow\nabla_{\mathbf{S}_{\ell}}R_{t}(\boldsymbol{v}_{\theta})$ $\triangleright$ partial backward

7:   $\mathbf{S}_{\mathrm{adv}}\leftarrow\mathbf{S}_{\ell}-\alpha\tilde{\boldsymbol{g}}_{S_{\ell}}$ $\triangleright$ Eq. (9)

8:   $\boldsymbol{v}_{\mathrm{adv}}\leftarrow$ Eq. (14) from cached $\boldsymbol{h}_{\ell}$ $\triangleright$ forward reuse

9:   $\boldsymbol{v}_{\mathrm{RadAG}}\leftarrow\boldsymbol{v}_{\theta}+w(\boldsymbol{v}_{\theta}-\boldsymbol{v}_{\mathrm{adv}})$

10:   $\boldsymbol{z}_{t^{\prime}}\leftarrow\boldsymbol{z}_{t}+(t^{\prime}-t)\boldsymbol{v}_{\mathrm{RadAG}}$

11: end for

12: return $\boldsymbol{z}_{0}$

### 4.2 Efficient Reward Gradient and Reference

Compared with existing extrapolation guidance, RadAG requires two additional computations at each step: a backward pass for $\boldsymbol{g}_{S_{\ell}}$, and a reference pass for $\boldsymbol{v}_{\mathrm{adv}}$, which needs $\boldsymbol{g}_{S_{\ell}}$ and therefore cannot run in the same batch as the base pass, unlike the reference passes of CFG and PAG [1]. Omitting $t$ and $c$, we write the generator with $L$ blocks as $\boldsymbol{v}_{\theta}=f_{L}\circ\cdots\circ f_{1}(\boldsymbol{z}_{t})$, let $\boldsymbol{h}_{\ell}=f_{\ell-1}\circ\cdots\circ f_{1}(\boldsymbol{z}_{t})$ be the input of block $\ell$, and let $f_{\ell}(\boldsymbol{h}_{\ell};\mathbf{S})$ denote block $\ell$ with its attention logits set to $\mathbf{S}$. Then

$$\displaystyle\boldsymbol{v}_{\theta} \displaystyle=f_{L}\circ\cdots\circ f_{\ell}(\boldsymbol{h}_{\ell};\mathbf{S}_{\ell}),$$

$$\displaystyle\boldsymbol{v}_{\mathrm{adv}} \displaystyle=f_{L}\circ\cdots\circ f_{\ell}(\boldsymbol{h}_{\ell};\mathbf{S}_{\mathrm{adv}}),$$

where $\boldsymbol{h}_{\ell}$ depends on neither $\mathbf{S}_{\ell}$ nor $\mathbf{S}_{\mathrm{adv}}$. Fig. 6 shows how RadAG uses this split in two ways.

#### Partial backward.

Since $\boldsymbol{h}_{\ell}$ does not depend on $\mathbf{S}_{\ell}$, the reward sensitivity $\boldsymbol{g}_{S_{\ell}}=\nabla_{\mathbf{S}_{\ell}}R_{t}(\boldsymbol{v}_{\theta})$ depends only on the computation after $\mathbf{S}_{\ell}$. RadAG therefore computes $\boldsymbol{h}_{\ell}$ without storing its computation graph, so the backward pass stops at block $\ell$ instead of traversing the entire generator as for $\boldsymbol{g}_{z_{t}}$ (Fig. 6a). Block $\ell$ keeps the fused attention kernel [15] in the forward pass and recomputes $\mathbf{S}_{\ell}$ only for the backward pass (App. D.3).

#### Forward reuse.

The base and reference passes differ only from block $\ell$ on, so they share $\boldsymbol{h}_{\ell}$. RadAG therefore caches $\boldsymbol{h}_{\ell}$ in the base pass and reruns only $f_{\ell},\dots,f_{L}$ with $\mathbf{S}_{\mathrm{adv}}$ (Fig. 6b). Each step thus needs one full forward pass, one forward pass of $f_{\ell},\dots,f_{L}$, and one backward pass from the reward to block $\ell$, and a later block shortens both partial passes (Sec. 5.4); Algorithm 1 summarizes the procedure.

|  |  |  | FLUX.2-klein-4B | FLUX.2-klein-9B |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|---|
| (a) Text alignment: PickScore guidance |  |  |  |  |  |  |  |  |  |  |
|  |  | Method | Pick$\uparrow$ ${}^{\text{{\color[rgb]{0.1758,0.4688,0.3242}✓}}}$ | CLIP$\uparrow$ | IR$\uparrow$ | HPSv2$\uparrow$ | Pick$\uparrow$ ${}^{\text{{\color[rgb]{0.1758,0.4688,0.3242}✓}}}$ | CLIP$\uparrow$ | IR$\uparrow$ | HPSv2$\uparrow$ |
| Reward-free | $\left.\vbox{\vrule height=0.0pt,width=0.0pt}\textnormal{\hbox{}}\right\{$ | Vanilla | 22.893 | 26.462 | 1.071 | 0.296 | 23.072 | 26.737 | 1.207 | 0.301 |
| SAG [28] | 22.836 | 26.422 | 1.079 | 0.297 | 22.976 | 26.699 | 1.206 | 0.302 |  |  |
| PAG [1] | 22.374 | 26.961 | 1.093 | 0.297 | 22.871 | 26.973 | 1.206 | 0.296 |  |  |
| SEG [27] | 21.741 | 26.941 | 0.993 | 0.282 | 22.794 | 26.578 | 1.209 | 0.299 |  |  |
| Reward-based | $\left.\vbox{\vrule height=0.0pt,width=0.0pt}\textnormal{\hbox{}}\right\{$ | DPS [12] | 23.034 | 26.506 | 1.087 | 0.297 | 23.208 | 26.750 | 1.223 | 0.303 |
| FreeDoM [66] | 24.205 | 26.659 | 1.107 | 0.309 | 23.997 | 26.809 | 1.207 | 0.310 |  |  |
| SVDD-PM [43] | 23.390 | 26.713 | 1.138 | 0.302 | 23.598 | 26.921 | 1.261 | 0.309 |  |  |
| NoiseTilt [30] | 24.946 | 26.601 | 1.159 | 0.316 | 24.649 | 26.787 | 1.261 | 0.318 |  |  |
| RadAG (Ours) | 25.293 | 26.765 | 1.195 | 0.321 | 25.477 | 26.857 | 1.300 | 0.325 |  |  |
| RadAG+ (Ours) | 25.831 | 26.693 | 1.216 | 0.326 | 25.932 | 26.871 | 1.314 | 0.330 |  |  |
| (b) Aesthetic quality: Aesthetic guidance |  |  |  |  |  |  |  |  |  |  |
|  |  | Method | AES v2$\uparrow$ ${}^{\text{{\color[rgb]{0.1758,0.4688,0.3242}✓}}}$ | Q-Align$\uparrow$ | NIMA$\uparrow$ | IR$\uparrow$ | AES v2$\uparrow$ ${}^{\text{{\color[rgb]{0.1758,0.4688,0.3242}✓}}}$ | Q-Align$\uparrow$ | NIMA$\uparrow$ | IR$\uparrow$ |
| Reward-free | $\left.\vbox{\vrule height=0.0pt,width=0.0pt}\textnormal{\hbox{}}\right\{$ | Vanilla | 5.292 | 2.871 | 5.125 | 1.071 | 5.396 | 3.070 | 5.205 | 1.207 |
| SAG [28] | 5.299 | 2.920 | 5.215 | 1.078 | 5.402 | 3.084 | 5.221 | 1.210 |  |  |
| PAG [1] | 5.426 | 3.009 | 5.265 | 1.114 | 5.427 | 3.266 | 5.279 | 1.217 |  |  |
| SEG [27] | 5.464 | 3.101 | 5.323 | 1.145 | 5.450 | 3.470 | 5.340 | 1.209 |  |  |
| Reward-based | $\left.\vbox{\vrule height=0.0pt,width=0.0pt}\textnormal{\hbox{}}\right\{$ | DPS [12] | 5.335 | 2.881 | 5.132 | 1.073 | 5.432 | 3.082 | 5.212 | 1.208 |
| FreeDoM [66] | 6.149 | 3.132 | 5.408 | 1.026 | 6.085 | 3.238 | 5.392 | 1.149 |  |  |
| SVDD-PM [43] | 5.570 | 3.040 | 5.241 | 1.079 | 5.666 | 3.226 | 5.300 | 1.210 |  |  |
| NoiseTilt [30] | 6.376 | 3.061 | 5.312 | 1.095 | 6.255 | 3.203 | 5.327 | 1.215 |  |  |
| RadAG (Ours) | 6.521 | 3.110 | 5.328 | 1.107 | 6.621 | 3.362 | 5.422 | 1.223 |  |  |
| RadAG+ (Ours) | 6.726 | 3.211 | 5.420 | 1.099 | 6.799 | 3.397 | 5.484 | 1.227 |  |  |

Table 2: Reward alignment across model scales. Mean scores over 5,000 COCO prompts; ✓marks the target reward. Bold and underline mark the best and second-best guided results, ranked on unrounded scores.

### 4.3 Extrapolation Refinements: RadAG+

Our update rule in Eq. (11) keeps the form of Eq. (4) with $\boldsymbol{v}_{\mathrm{adv}}$ as the negative branch, so techniques developed to refine extrapolation guidance also apply to RadAG, and RadAG+ adopts two of them.

First, attention-level guidance such as NAG [10] and PLADIS [37] extrapolates between the attention outputs of a positive and a negative branch rather than between final predictions. Gradient-based and candidate-based reward guidance has no negative attention branch, but the reference pass of RadAG already computes one, the attention output of the reward-adversarial logits, $\mathrm{Attn}_{\mathrm{adv}}=\texttt{Softmax}(\mathbf{S}_{\mathrm{adv}})\mathbf{V}_{\ell}$. RadAG+ therefore extrapolates

$$\displaystyle\widetilde{\mathrm{Attn}} \displaystyle=\mathrm{Attn}_{\ell}+\gamma\big(\mathrm{Attn}_{\ell}-\mathrm{Attn}_{\mathrm{adv}}\big),$$

$$\displaystyle\boldsymbol{v}_{\mathrm{attn}} \displaystyle=f_{L}\circ\cdots\circ f_{\ell}(\boldsymbol{h}_{\ell};\mathrm{Attn}_{+}),$$

where $\gamma>0$, $\mathrm{Attn}_{+}$ is $\widetilde{\mathrm{Attn}}$ after the norm bound and blend of NAG (App. D.4), and block $\ell$ uses $\mathrm{Attn}_{+}$ as its attention output. $\mathrm{Attn}_{\mathrm{adv}}$ comes from the reference pass at no cost, and computing $\boldsymbol{v}_{\mathrm{attn}}$ takes one more forward pass of $f_{\ell},\dots,f_{L}$ from the cached $\boldsymbol{h}_{\ell}$.

Second, as CFG++ [13] does for CFG, RadAG+ uses the guided velocity only to predict the clean sample and keeps $\boldsymbol{v}_{\theta}$ to predict the noise that the update adds back to the latent. The guidance thus changes the predicted clean sample without altering the predicted noise, which keeps the latent close to those the generator was trained on; this needs a guided prediction in the form of Eq. (4), which gradient-based and candidate-based reward guidance do not form. With both refinements, Eq. (11) becomes

$$\boldsymbol{z}_{t^{\prime}}=\boldsymbol{z}_{t}+(t^{\prime}-t)\underbrace{\Big[\boldsymbol{v}_{\theta}+\kappa_{t}\Big(w\big(\boldsymbol{v}_{\theta}-\boldsymbol{v}_{\mathrm{adv}}\big)+\boldsymbol{v}_{\mathrm{attn}}-\boldsymbol{v}_{\theta}\Big)\Big]}_{\boldsymbol{v}_{\mathrm{RadAG+}}},$$

where $\kappa_{t}=t(1-t^{\prime})/(t-t^{\prime})$ results from the noise estimate (App. D.4). With $\kappa_{t}=1$ and without $\boldsymbol{v}_{\mathrm{attn}}-\boldsymbol{v}_{\theta}$, Eq. (16) reduces to Eq. (11).

## 5 Experiments

### 5.1 Setup

#### Models and data.

We evaluate FLUX.2-klein-4B and FLUX.2-klein-9B [8] at $512^{2}$ with four sampling steps and without CFG on COCO val2014 captions [44]. For $\boldsymbol{\epsilon}$-prediction models such as SDXL, RadAG uses the corresponding clean estimate in place of Eq. (2) (Sec. E.1). Table 2 and Fig. 3 use 5,000 prompts; all other quantitative evaluations use 1,000 prompts. All methods share the evaluation captions and initial noise seeds, and hyperparameters are tuned on 100 separate captions (Sec. D.1).

#### Target and held-out rewards.

We guide each model with PickScore [40] or the LAION aesthetic predictor [53]. We call the reward used for guidance the target reward and the evaluation rewards not used for guidance the held-out rewards. The held-out rewards are CLIP score [24], ImageReward [64], and HPSv2 [63] for PickScore guidance, and Q-Align [62], NIMA [56], and ImageReward for guidance with the aesthetic predictor.

#### Baselines.

We compare RadAG and RadAG+ against the unguided model (Vanilla), perturbation-based attention guidance (SAG [28], PAG [1], SEG [27]), gradient-based guidance (DPS [12], FreeDoM [66], NoiseTilt [30]), and candidate-based search (SVDD-PM [43]). SAG, PAG, and SEG use the block of RadAG, and all baselines keep their original settings (Sec. D.5).

### 5.2 Main Results

#### Quantitative results.

To test whether RadAG raises the target reward at a lower cost than existing inference-time guidance, Table 2 reports the target and held-out rewards. RadAG attains the highest target reward among the baselines in all four settings. This gain does not come at the expense of other rewards: RadAG ranks among the top three on all twelve held-out rewards, and it scores higher than the baseline in 75 of the 84 combinations of the seven baselines and the twelve held-out rewards. Perturbation-based attention guidance barely moves the target reward with its heuristic references, and PAG and SEG even lower PickScore below Vanilla. RadAG+ raises the target reward further in all four settings and improves ten of the twelve held-out rewards over RadAG.

#### Qualitative results.

Fig. 1 compares samples of Vanilla, DPS, NoiseTilt, and RadAG, and App. E.4 shows more samples on both scales and on SD3 Medium. On SD3 Medium with CFG, RadAG attains the second-highest PickScore after FreeDoM and the highest CLIP score in 2.3 times less time than FreeDoM (Sec. E.1).

#### Performance–time trade-off.

Fig. 3 places these rewards against the time per image. RadAG takes 30 to 65% less time than the gradient-based and candidate-based baselines and lies at the upper left in every setting; Sec. 5.3 analyzes where this saving comes from.

### 5.3 Inference Cost

Figure 7: Time per image of reward-based methods by stage. PickScore guidance, 1,000 prompts, one NVIDIA RTX A6000, summed over four steps. Forward includes the generator, decoder, and reward model.

To see where the saving in Fig. 3 comes from, Fig. 7 breaks the time per image into stages. RadAG and DPS both take one reward gradient per step and share every other stage, so they differ mainly in the backward pass through the generator. Since this pass stops at block $\ell$, RadAG makes it 6.1 and 6.5 times faster on the 4B and 9B models, while its reference forward pass adds only 5 to 7% of the total time, so RadAG takes 30 to 40% less time than DPS. NoiseTilt and SVDD-PM are slower than DPS owing to gradient whitening and candidate passes (Sec. E.3).

### 5.4 Ablation Study

We ablate where RadAG modifies the generator, from coarse to fine: the block (Table 3), the variable within the block (Table 4), and the region of the logits (Table 5). Tables 3–5 use PickScore guidance on FLUX.2-klein-4B.

#### Block depth and forward reuse.

Table 3 moves block $\ell$ from early to late, with and without forward reuse. The later the block, the fewer blocks the backward pass traverses, so the time decreases in both groups. With forward reuse, the reference pass also reruns fewer blocks, so the time decreases faster and the gap between the two groups widens. Later blocks also give higher PickScore and ImageReward, so the latest block is the cheapest and the most effective.

Table 3: Block depth and forward reuse. Blocks counts block $\ell$ and the later ones out of 25; time is seconds per image.

|  |  | Blocks | Pick$\uparrow$ | CLIP$\uparrow$ | IR$\uparrow$ | HPSv2$\uparrow$ | Time$\downarrow$ |
|---|---|---|---|---|---|---|---|
|  |  | Vanilla | 22.891 | 26.416 | 1.059 | 0.296 | 0.611 |
| Without reuse | $\left.\vbox{\vrule height=0.0pt,width=0.0pt}\textnormal{\hbox{}}\right\{$ | 13 (early) | 24.508 | 26.692 | 1.146 | 0.315 | 2.690 |
| 7 (middle) | 24.996 | 26.857 | 1.179 | 0.320 | 2.410 |  |  |
| 4 (late) | 25.280 | 26.759 | 1.182 | 0.321 | 2.256 |  |  |
| With reuse | $\left.\vbox{\vrule height=0.0pt,width=0.0pt}\textnormal{\hbox{}}\right\{$ | 13 (early) | 24.508 | 26.723 | 1.136 | 0.315 | 2.445 |
| 7 (middle) | 24.998 | 26.849 | 1.183 | 0.320 | 2.045 |  |  |
| 4 (late) | 25.290 | 26.797 | 1.186 | 0.321 | 1.864 |  |  |

Table 4: Modification location. Each location uses its own tuned strength and guidance scale; time is seconds per image.

| Location | Pick$\uparrow$ | CLIP$\uparrow$ | IR$\uparrow$ | HPSv2$\uparrow$ | Time$\downarrow$ |
|---|---|---|---|---|---|
| Vanilla | 22.891 | 26.420 | 1.059 | 0.296 | 0.611 |
| Value $\mathbf{V}_{\ell}$ | 25.066 | 26.902 | 1.194 | 0.315 | 1.768 |
| Map $\mathbf{A}_{\ell}$ | 25.356 | 26.840 | 1.175 | 0.323 | 1.848 |
| Output $\mathrm{Attn}_{\ell}$ | 25.425 | 26.862 | 1.161 | 0.321 | 1.761 |
| Block output | 24.490 | 26.632 | 1.118 | 0.308 | 1.736 |
| Logits $\mathbf{S}_{\ell}$ | 25.290 | 26.770 | 1.186 | 0.321 | 1.864 |

#### Modification location.

To test whether the gain is specific to the logits, Table 4 applies the same construction to other variables of block $\ell$ (Sec. D.3). Every variable inside the attention raises the target reward well above Vanilla, while the block output raises it less, so the gain comes from the reward-adversarial reference within the attention rather than a particular variable. We use the logits, on which Sec. 3 and Eq. (9) are defined.

Table 5: Attention region. Letters give the query and key modalities, image (I) or text (T).

| Region | Pick$\uparrow$ | CLIP$\uparrow$ | IR$\uparrow$ | HPSv2$\uparrow$ |
|---|---|---|---|---|
| Vanilla | 22.891 | 26.420 | 1.059 | 0.296 |
| II | 25.167 | 26.760 | 1.180 | 0.321 |
| TI | 23.361 | 26.490 | 1.076 | 0.300 |
| IT | 22.673 | 27.020 | 1.055 | 0.293 |
| TT | 23.143 | 26.550 | 1.063 | 0.297 |
| II+TI | 25.290 | 26.770 | 1.186 | 0.321 |

#### Attention region.

To find which logits carry the gain, Table 5 modifies each query–key region of the joint attention separately, where II denotes the logits from image queries to image keys, TI from text to image, IT from image to text, and TT from text to text. The logits to image keys (II and TI) carry most of the gain, and modifying both gives the highest PickScore and ImageReward, while the logits to text keys barely help and IT even falls below Vanilla, so RadAG modifies only the logits to image keys.

Table 6: Components of RadAG+. Attention-output extrapolation (Attn.) and separate noise estimate (Noise). $\Delta$Time is relative to RadAG; all four settings are in Table 8.

| (a) FLUX.2-klein-4B, PickScore guidance |  |  |  |  |  |  |
|---|---|---|---|---|---|---|
| Attn. | Noise | Pick$\uparrow$ | CLIP$\uparrow$ | IR$\uparrow$ | HPSv2$\uparrow$ | $\Delta$Time |
|  |  | 25.282 | 26.772 | 1.184 | 0.321 | – |
|  | ✓ | 25.420 | 26.773 | 1.186 | 0.321 | $-$1% |
| ✓ |  | 25.547 | 26.690 | 1.175 | 0.322 | +6% |
| ✓ | ✓ | 25.746 | 26.641 | 1.188 | 0.324 | +5% |
| (b) FLUX.2-klein-9B, aesthetic guidance |  |  |  |  |  |  |
| Attn. | Noise | AES$\uparrow$ | Q-Align$\uparrow$ | NIMA$\uparrow$ | IR$\uparrow$ | $\Delta$Time |
|  |  | 6.621 | 3.346 | 5.411 | 1.236 | – |
|  | ✓ | 6.712 | 3.390 | 5.453 | 1.240 | 0% |
| ✓ |  | 6.701 | 3.347 | 5.436 | 1.243 | +8% |
| ✓ | ✓ | 6.782 | 3.378 | 5.479 | 1.240 | +8% |

#### Components of RadAG+.

RadAG alone already attains the highest target reward among the baselines (Table 2), and RadAG+ raises it further at almost no cost. Table 6 adds each refinement of Sec. 4.3 to RadAG separately: each raises the target reward in all four settings (Table 8), and together they give the highest, close to the sum of the separate gains, while only the attention-output extrapolation adds time (5 to 8%).

Figure 8: Looped video generation on Wan2.1-T2V-1.3B. $|\mathrm{Last}-\mathrm{First}|$ is the per-pixel difference of the last and first frames; darker means a more seamless loop. FG: Frame Guidance [33].

### 5.5 Extension to Video Generation

To test whether RadAG extends to video generation, we align Wan2.1-T2V-1.3B [58] to a loop reward that compares the first and last frames and compare RadAG with Frame Guidance [33], which backpropagates this reward through the entire generator up to seven times per step, whereas RadAG takes one gradient per step at the 21st of 30 blocks (App. D.6). RadAG closes the loop 3.4 times faster, and Fig. 8 shows that it keeps the scene in motion while matching the first and last frames.

## 6 Conclusion

Extrapolation guidance is cheap but cannot steer sampling toward a reward, whereas reward guidance steers toward a reward but backpropagates through the entire generator. RadAG bridges the two: it builds the reference of extrapolation guidance from the reward sensitivity of attention, so that moving away from it provably raises the reward, and computes it with a backward pass that stops at one block. Across two FLUX.2-klein scales and two rewards, RadAG attains the highest target reward with 30–65% less time than gradient-based and candidate-based baselines, and it extends to video generation. Needing only the attention logits of one block, RadAG turns any differentiable reward into guidance for attention-based image and video generators at nearly the cost of extrapolation guidance.

Supplementary Material

Contents

## Appendix A Related Work

#### Reward fine-tuning.

Fine-tuning adapts the generator to a reward by reinforcement learning [7], reward backpropagation [14, 64], preference optimization [60], or stochastic optimal control [17]. RadAG keeps the generator frozen and acts only at inference.

#### Gradient-based guidance.

DPS [12] differentiates a measurement likelihood evaluated at the clean estimate with respect to the noisy sample, and reward alignment replaces this likelihood with a reward. Universal guidance [4] adds an optimization of the clean estimate and per-step self-recurrence, LGD [55] reduces the bias of the point-estimate guidance with Monte Carlo samples, FreeDoM [66] repeats guided steps within a range of noise levels, and Training-Free Guidance (TFG) [65] unifies such methods in one hyperparameter space. NoiseTilt [30] injects the whitened gradient through the noise of each step, and REG [22] rescales the guidance gradient element-wise with a diagonal approximation of the denoiser Jacobian, at the cost of an additional backward pass. These methods backpropagate through the entire generator at every step, whereas RadAG stops the backward pass at the attention logits of one block.

#### Noise optimization.

DOODL [59] and D-Flow [5] optimize the initial noise by backpropagating the reward through the whole sampler, and ReNO [21] and Direct Noise Optimization (DNO) [57] optimize the initial or injected noises against preference rewards. Each optimization step costs a full sampling pass and its backward pass, while RadAG modifies the prediction at each step of a single sampling pass.

#### Approximate backward passes.

Some methods keep the gradient with respect to the noisy sample but avoid the backward pass through the generator, at the cost of approximating the Jacobian of the clean estimate. QGF [69], for flow policies in reinforcement learning, and FlowChef [48], for rectified flow models, evaluate the gradient at the clean estimate and replace this Jacobian with the identity, so neither backpropagates through the generator. LAGS [35] instead approximates the product of this Jacobian with the gradient, which involves the Hessian of the log density, by a finite difference of two score evaluations, at the cost of an extra forward pass per step. These approximations discard or estimate how the clean estimate depends on the sample through the generator, whereas RadAG takes the exact gradient at the attention logits of one block with a short backward pass, and uses it to construct the reference rather than to update the sample.

#### Learned value models.

Classifier guidance [16] trains a classifier on noisy images, and StitchVM [23] stitches the early blocks of a frozen diffusion backbone to a truncated reward model, giving a value model on noisy samples that makes gradient guidance cheaper. These methods train a model for each objective, while RadAG uses the reward model as it is.

#### Candidate-based search.

Candidate-based search methods sample several candidates and favor those with high reward, by resampling with soft values at each step [43], sequential Monte Carlo [39], Feynman–Kac particle resampling [54], tree search [32], or search over initial noises [47]. Each candidate adds a sampling pass, while RadAG guides a single sample.

#### Extrapolation guidance.

Extrapolation guidance moves the prediction away from a reference prediction: CFG [25] takes the reference from an unconditional prediction, and autoguidance [34] from a separately trained weaker model. Perturbation-based guidance builds this reference from the generator itself, by replacing self-attention maps with the identity [1], blurring the queries [27], blurring the regions that self-attention selects [28], skipping layers [31], or shuffling tokens [51]; PLADIS [37] instead extrapolates between dense and sparse cross-attention within a single pass. HeadHunter [2] greedily selects the attention heads to perturb by scoring samples generated with each candidate head under a given objective, and other techniques refine the extrapolation itself [10, 13]. These references follow heuristic rules or are selected before sampling, while RadAG constructs a reward-adversarial reference from the reward gradient at every step.

#### Attention-based guidance and activation steering.

Attend-and-Excite [9] and self-guidance [19] define losses on attention maps and internal representations, and update the latent with their gradient through the generator. Activation steering adds fixed directions, computed from contrasting prompts, to intermediate activations, as SHIFT [42] does for concept removal in diffusion transformers. RadAG also acts on attention, but uses the reward gradient at the attention logits to construct a reference instead of updating the latent or adding a fixed direction.

## Appendix B Proofs

Throughout, $\boldsymbol{z}_{t}$, $t$, $c$, and the block $\ell$ are fixed, and $\langle\cdot,\cdot\rangle$ and $\|\cdot\|$ are the inner product and norm summed over all heads, queries, and keys. Restated results keep their numbers from the main text.

#### Normalization.

Let $\mathcal{K}$ be the set of image keys. For a logit tensor $\mathbf{X}$, let $\mathbf{X}_{r}$ be its restriction to region $r\in\{\mathrm{img},\mathrm{txt}\}$, the logits from the image or text queries to $\mathcal{K}$ over all heads (App. D.3). Let $P$ remove the mean over $\mathcal{K}$ in each row,

$$(P\mathbf{X}_{r})_{h,i,j}=(\mathbf{X}_{r})_{h,i,j}-\frac{1}{|\mathcal{K}|}\sum_{j^{\prime}\in\mathcal{K}}(\mathbf{X}_{r})_{h,i,j^{\prime}},\qquad j\in\mathcal{K}.$$

Then

$$(\tilde{\boldsymbol{g}}_{S_{\ell}})_{r}=\frac{P\,(\boldsymbol{g}_{S_{\ell}})_{r}}{\rho_{r}},\qquad\rho_{r}=\mathrm{RMS}\big((\boldsymbol{g}_{S_{\ell}})_{r}\big)+\zeta,$$

with a small constant $\zeta>0$ for numerical stability, which Eq. (9) omits, and $\tilde{\boldsymbol{g}}_{S_{\ell}}$ is zero on the logits to text keys. Since $P$ only removes a component, the RMS of the logit change $\alpha(\tilde{\boldsymbol{g}}_{S_{\ell}})_{r}$ is at most $\alpha$; dividing by $\rho_{r}$ makes this bound invariant to the scale of the reward, and normalizing the two regions separately applies the same bound to image and text queries. RadAG computes $\tilde{\boldsymbol{g}}_{S_{\ell}}$ once from the base pass and holds it fixed, so $\mathbf{S}_{\mathrm{adv}}$ moves the logits along a fixed direction scaled by $\alpha$.

### B.1 Proof of Proposition 1

Proposition 1 (restated). Assume that $\mathbf{S}\mapsto\boldsymbol{v}_{\theta}(\boldsymbol{z}_{t},t,c;\mathbf{S})$ is twice continuously differentiable near $\mathbf{S}_{\ell}$ and that $R_{t}$ is twice continuously differentiable near $\boldsymbol{v}_{\theta}$. For fixed $w>0$, as $\alpha\to 0$,

$$R_{t}(\boldsymbol{v}_{\mathrm{RadAG}})-R_{t}(\boldsymbol{v}_{\theta})=w\,\Delta+O(\alpha^{2}),$$

where $\Delta=\alpha\,\langle\boldsymbol{g}_{S_{\ell}},\tilde{\boldsymbol{g}}_{S_{\ell}}\rangle$.

###### Proof.

Let $\boldsymbol{u}=\tilde{\boldsymbol{g}}_{S_{\ell}}$, let $\boldsymbol{q}=\nabla_{\boldsymbol{v}}R_{t}(\boldsymbol{v}_{\theta})$, and let $\mathbf{J}$ be the Jacobian of $\mathbf{S}\mapsto\boldsymbol{v}_{\theta}(\boldsymbol{z}_{t},t,c;\mathbf{S})$ at $\mathbf{S}=\mathbf{S}_{\ell}$. By the chain rule applied to Eq. (8), $\boldsymbol{g}_{S_{\ell}}=\mathbf{J}^{\top}\boldsymbol{q}$. A Taylor expansion of $\boldsymbol{v}_{\theta}$ at $\mathbf{S}=\mathbf{S}_{\ell}$ in the direction $-\alpha\boldsymbol{u}$ gives

$$\boldsymbol{v}_{\mathrm{adv}}=\boldsymbol{v}_{\theta}-\alpha\mathbf{J}\boldsymbol{u}+O(\alpha^{2}),$$

and substituting it into Eq. (11) gives

$$\boldsymbol{v}_{\mathrm{RadAG}}=\boldsymbol{v}_{\theta}+w\alpha\mathbf{J}\boldsymbol{u}+O(\alpha^{2}).$$

A Taylor expansion of $R_{t}$ at $\boldsymbol{v}_{\theta}$ then gives

$$R_{t}(\boldsymbol{v}_{\mathrm{RadAG}})-R_{t}(\boldsymbol{v}_{\theta})=w\alpha\,\langle\boldsymbol{q},\mathbf{J}\boldsymbol{u}\rangle+O(\alpha^{2})=w\alpha\,\langle\mathbf{J}^{\top}\boldsymbol{q},\boldsymbol{u}\rangle+O(\alpha^{2})=w\alpha\,\langle\boldsymbol{g}_{S_{\ell}},\tilde{\boldsymbol{g}}_{S_{\ell}}\rangle+O(\alpha^{2})=w\,\Delta+O(\alpha^{2}).$$

In the same way, $R_{t}(\boldsymbol{v}_{\mathrm{adv}})-R_{t}(\boldsymbol{v}_{\theta})=-\Delta+O(\alpha^{2})$, so the update gains $w$ times the reward that the reference loses. ∎

### B.2 Sign of the First-Order Term

###### Lemma B.1.

$\langle\boldsymbol{g}_{S_{\ell}},\tilde{\boldsymbol{g}}_{S_{\ell}}\rangle\geq 0$, with equality if and only if $\tilde{\boldsymbol{g}}_{S_{\ell}}=\mathbf{0}$.

###### Proof.

$\tilde{\boldsymbol{g}}_{S_{\ell}}$ is zero outside the two regions, so

$$\langle\boldsymbol{g}_{S_{\ell}},\tilde{\boldsymbol{g}}_{S_{\ell}}\rangle=\sum_{r}\frac{\langle(\boldsymbol{g}_{S_{\ell}})_{r},P(\boldsymbol{g}_{S_{\ell}})_{r}\rangle}{\rho_{r}}=\sum_{r}\frac{\|P(\boldsymbol{g}_{S_{\ell}})_{r}\|^{2}}{\rho_{r}},$$

where the second equality holds since $P$ is an orthogonal projection, $P^{\top}=P$ and $P^{2}=P$. Each term is nonnegative since $\rho_{r}>0$, and the sum is zero if and only if $P(\boldsymbol{g}_{S_{\ell}})_{r}=0$ for both regions, that is, $\tilde{\boldsymbol{g}}_{S_{\ell}}=\mathbf{0}$. ∎

With Proposition 1, the first-order change of the reward is therefore positive whenever $\tilde{\boldsymbol{g}}_{S_{\ell}}\neq\mathbf{0}$. If $\tilde{\boldsymbol{g}}_{S_{\ell}}=\mathbf{0}$, then $\mathbf{S}_{\mathrm{adv}}=\mathbf{S}_{\ell}$, $\boldsymbol{v}_{\mathrm{adv}}=\boldsymbol{v}_{\theta}$, and RadAG leaves the prediction unchanged. The centering $P$ removes the component of $\boldsymbol{g}_{S_{\ell}}$ that shifts all image-key logits of a query equally. Since Softmax runs over text and image keys, such a shift only moves attention between the two groups of keys.

## Appendix C Scope and Limitations

#### First-order guarantee.

Proposition 1 holds as $\alpha\to 0$, whereas RadAG uses a finite $\alpha$ chosen on tuning captions. For a finite $\alpha$, the reward change can deviate from its first-order term, as with the step size of gradient guidance.

#### Choice of block.

RadAG fixes one block per generator, chosen on tuning captions: a late block for the transformers and the middle block for SDXL (Apps. D.3 and E.1). Another block may suit other generators, rewards, or step counts better.

#### Differentiable rewards.

RadAG requires the gradient of the reward and therefore applies only to differentiable rewards, whereas candidate-based search also accepts black-box rewards.

#### Other generators.

The main experiments use FLUX.2-klein at $512^{2}$ with four steps. On SD3 Medium with 25 steps, FreeDoM attains a higher PickScore than RadAG but takes more than twice as long (App. E.1). On SDXL, a UNet, the backward pass from the reward to the middle block still traverses the upsampling path, so RadAG takes about as long as DPS and attains a lower PickScore than FreeDoM, NoiseTilt, and DPS (App. E.1).

## Appendix D Experimental Details

### D.1 Protocol

#### Prompts and seeds.

We evaluate on the COCO val2014 captions [44] with indices 100 to 5099 for Table 2 and Fig. 3, and use the index of each caption as its seed, so all methods share the prompts and initial noises. Unless stated otherwise, the other quantitative evaluations use the first 1,000 of these captions. Hyperparameters are chosen on the captions with indices 0 to 99, which do not overlap with the evaluation captions.

#### Sampling.

Both FLUX.2-klein generators are distilled for four-step sampling without CFG [8], so they sample at $512^{2}$ with four Euler steps and no CFG; SD3 Medium and SDXL use CFG (App. E.1), and Wan2.1 is described in App. D.6. The generators run in bfloat16 except SDXL, whose UNet and text encoders run in float16 with the official fp16 weights, and the decoder runs in float32 for all generators. On the image generators, every method that takes a reward gradient uses gradient checkpointing. The reward is computed on the decoded image at the generation resolution.

#### Target and held-out rewards.

PickScore [40] uses the PickScore_v1 checkpoint (revision a4e4367) with the processor of CLIP ViT-H-14 trained on LAION-2B (revision 1c2b849) in float16, and the aesthetic reward is the LAION aesthetic predictor [53] on CLIP ViT-L/14. For the held-out rewards, we compute CLIP score as 100 times the cosine similarity between the image and prompt embeddings, rather than the rescaled CLIPScore [24], with prompts truncated to 77 tokens. ImageReward [64] applies an MLP to the output of its BLIP text encoder and normalizes it by the official mean and standard deviation, with prompts truncated to 35 tokens. HPSv2 [63] uses the HPS v2.1 checkpoint on ViT-H-14. Q-Align [62] uses the aesthetic task of the one-align checkpoint, on a scale of 1 to 5, and NIMA [56] uses the model trained on AVA, on a scale of 1 to 10. Generation uses PyTorch 2.5.1, Transformers 4.46.2, and Diffusers 0.35.2, and PickScore, CLIP score, ImageReward, and HPSv2 are evaluated with PyTorch 2.5.1, Transformers 4.46.2, OpenCLIP 3.3.0, and timm 1.0.29. NIMA runs on pyiqa with PyTorch 2.7.1 and Transformers 5.20.2, and Q-Align runs on the official one-align implementation with PyTorch 2.5.1 and Transformers 4.36.1.

#### Time and memory.

All experiments run on NVIDIA RTX A6000 GPUs, and every time is per image on one GPU. The main results use the 5,000 evaluation captions, and Fig. 3 reports the time per image of these runs. Fig. 7 and App. E.3 measure each stage on the first 1,000 evaluation captions, with a batch of 4 on FLUX.2-klein-4B and 2 on FLUX.2-klein-9B, as in the 5,000-caption runs. Each stage is timed with CUDA events, and the first two batches on each GPU are excluded as warm-up. The time includes the final decoding but excludes model loading, text encoding, and saving. Peak memory is the maximum memory allocated by PyTorch.

### D.2 Concentration Measurement

Fig. 5 uses FLUX.2-klein-4B, PickScore, and block $\ell$ of Table 7 on the 100 tuning captions (indices 0 to 99), and measures the maps at each of the four steps. We segment the final Vanilla image with Mask2Former [11] (Swin-L, COCO panoptic) and keep the instances of the 80 COCO thing classes. Each instance mask is average-pooled over the $16\times 16$-pixel patches of the $32\times 32$ token grid, a token lies on the object if at least half of its patch does, and instances with fewer than four tokens are dropped. Every image token of an instance serves as a query, so each query lies on an object.

For each query, the map is a row over the 1,024 image keys. For RadAG, it is the normalized reward sensitivity $|\tilde{\boldsymbol{g}}_{S_{\ell}}|$ of Eq. (9), averaged over heads. For the base model and SEG, it is the attention renormalized over the image keys and averaged over heads; SEG replaces every image query by their mean, so all queries share one row. For PAG, it is the identity row. The key of the query itself is removed from the map and the mask, and ties are broken by a negligible random perturbation. Mass accuracy skips queries whose map sums to zero, which leaves PAG without a value. The object area is the share of the remaining keys that lie inside the object. Each measure, including the object area, is averaged over the queries of an instance, the instances of a prompt, the four steps, and the prompts, so large objects do not dominate. Fig. 5 shows the token nearest the center of the largest instance as the query.

### D.3 Implementation of RadAG

#### Generator split.

Table 7 lists the structure of both FLUX.2-klein generators and the settings of RadAG. FLUX.2-klein [8] consists of double-stream blocks followed by single-stream blocks, and we index blocks from 0. At $512^{2}$, joint attention runs over 512 text tokens and 1,024 image tokens, and the logits are computed after the normalization and rotary embedding of the queries and keys. RadAG replaces the attention processor of block $\ell$ only. We select a late block, leaving only the last 4 of 25 blocks of FLUX.2-klein-4B or the last 5 of 32 blocks of FLUX.2-klein-9B for recomputation.

#### Logit regions.

In joint attention [20], the queries and keys include both text and image tokens. We modify the logits from every query to the image keys and treat the rows of image queries and of text queries as two regions for the normalization of Eq. (9). The logits to text keys are unchanged, and Softmax still runs over all keys.

Table 7: Generator structure and settings of RadAG. Block indices start at 0.

|  | FLUX.2-klein-4B | FLUX.2-klein-9B |
|---|---|---|
| Double-stream + single-stream blocks | 5 + 20 | 8 + 24 |
| Heads $\times$ head dimension | $24\times 128$ | $32\times 128$ |
| Block $\ell$ (single-stream index / overall index) | 16 / 21 | 19 / 27 |
| Blocks recomputed for $\boldsymbol{v}_{\mathrm{adv}}$ | 4 of 25 | 5 of 32 |
| Logit regions | image and text queries to image keys | image and text queries to image keys |
| Perturbation strength $\alpha$ | 5 | 10 |
| Guidance scale $w$ | 1 | 1 |

#### Straight-through attention.

Fused attention kernels [15] do not materialize the logits that the partial backward pass needs. At block $\ell$, RadAG combines the fused output $\widehat{\mathrm{Attn}}_{\ell}$, computed without gradients, with the explicit output $\widetilde{\mathrm{Attn}}_{\ell}$ from the logit leaf in a straight-through manner [6]:

$$\widetilde{\mathrm{Attn}}_{\ell}=\texttt{Softmax}(\mathbf{S}_{\ell})\mathbf{V}_{\ell},\qquad\mathrm{Attn}_{\ell}=\widehat{\mathrm{Attn}}_{\ell}+\widetilde{\mathrm{Attn}}_{\ell}-\operatorname{sg}(\widetilde{\mathrm{Attn}}_{\ell}),$$

where $\operatorname{sg}$ stops the gradient, so $\mathrm{Attn}_{\ell}$ takes the value of $\widehat{\mathrm{Attn}}_{\ell}$ in the forward pass and the gradient of $\widetilde{\mathrm{Attn}}_{\ell}$ in the backward pass. The reference pass uses $\texttt{Softmax}(\mathbf{S}_{\mathrm{adv}})\mathbf{V}_{\ell}$ at this block, and all other blocks keep fused attention.

#### Logit memory.

The logit leaf used in Eq. (23) occupies 0.56 GiB on FLUX.2-klein-4B with a batch of 4 and 0.38 GiB on FLUX.2-klein-9B with a batch of 2.

#### Cached inputs.

The base pass caches the input of block $\ell$: hidden states, modulation parameters, rotary embedding, and timestep embedding. Rerunning block $\ell$ from this input recomputes the same $\mathbf{S}_{\ell}$, so replacing it with $\mathbf{S}_{\mathrm{adv}}$ gives the reference $\boldsymbol{v}_{\mathrm{adv}}$ of Eq. (10). With $\mathbf{S}_{\mathrm{adv}}=\mathbf{S}_{\ell}$, reuse produces an output bitwise identical to that of a full forward pass.

#### Other modification locations.

For the values, the attention map, the attention output, and the block output in Table 4, a variable $\boldsymbol{y}$ with reward gradient $\boldsymbol{g}$ is modified per sample and region by

$$\boldsymbol{\Delta}=-\alpha_{\mathrm{rel}}\,\mathrm{RMS}(\boldsymbol{y})\,\frac{\boldsymbol{g}}{\max\big(\mathrm{RMS}(\boldsymbol{g}),10^{-12}\big)},$$

without centering, so its size follows the scale of $\boldsymbol{y}$ at each sample, step, and region. The modified attention map is clipped at zero and renormalized over each row of all keys. Each location uses its own $\alpha_{\mathrm{rel}}$ and $w$, tuned on the tuning captions.

#### Hyperparameter selection.

We search the block $\ell$ among the single-stream blocks $\{7,10,13,16\}$ of FLUX.2-klein-4B and $\{8,12,16,19\}$ of FLUX.2-klein-9B, with $\alpha\in\{0.5,1,5,10\}$ and $w\in\{0.5,1,5,10\}$. On the tuning captions, we choose the setting with the highest target reward separately for PickScore and the aesthetic reward, and both give the values in Table 7.

### D.4 RadAG+

RadAG+ adapts attention-level extrapolation and the separate noise estimate of CFG++ to the base pass and the reward-adversarial reference of RadAG (Sec. 4.3).

#### Attention-output extrapolation.

For CFG, NAG [10] extrapolates between the attention outputs of a positive and a negative branch rather than between final predictions, normalizes the result, and blends it with the positive output. RadAG+ uses the base pass in place of the positive branch and the reward-adversarial reference in place of the negative branch, so the attention output moves away from the reward-decreasing modification. Let $\mathrm{Attn}_{\ell}$ and $\mathrm{Attn}_{\mathrm{adv}}$ be the attention outputs at block $\ell$ before the output projection, from the base and reference passes. RadAG+ extrapolates them and blends the normalized result with $\mathrm{Attn}_{\ell}$:

$$\displaystyle\widetilde{\mathrm{Attn}} \displaystyle=\mathrm{Attn}_{\ell}+\gamma\big(\mathrm{Attn}_{\ell}-\mathrm{Attn}_{\mathrm{adv}}\big),$$

$$\displaystyle\nu \displaystyle=\frac{\|\widetilde{\mathrm{Attn}}\|_{1}}{\max(\|\mathrm{Attn}_{\ell}\|_{1},\delta)},$$

$$\displaystyle\mathrm{Attn}_{+} \displaystyle=(1-\beta)\mathrm{Attn}_{\ell}+\beta\min(1,\tau/\nu)\widetilde{\mathrm{Attn}},$$

where $\gamma>0$ controls extrapolation, $\tau>0$ bounds the norm ratio, $\beta\in[0,1]$ controls blending, and $\delta>0$ stabilizes the denominator. Passing $\mathrm{Attn}_{+}$ through the remaining generator computation gives $\boldsymbol{v}_{\mathrm{attn}}$ in Eq. (15), and we write $\boldsymbol{v}_{\mathrm{g}}=\boldsymbol{v}_{\mathrm{RadAG}}+(\boldsymbol{v}_{\mathrm{attn}}-\boldsymbol{v}_{\theta})$ for the guided velocity.

The norms in Eq. (25) sum over heads and channels for each token, and the rescaling factor is 1 when $\nu=0$. Before blending, the rescaled extrapolation in Eq. (25) has tokenwise $\ell_{1}$ norm at most $\tau\max(\|\mathrm{Attn}_{\ell}\|_{1},\delta)$. The final attention output therefore has norm at most $(1-\beta)\|\mathrm{Attn}_{\ell}\|_{1}+\beta\tau\max(\|\mathrm{Attn}_{\ell}\|_{1},\delta)$.

#### Separate clean and noise estimates.

For CFG, CFG++ [13] uses the guided prediction only to predict the clean sample and the unconditional prediction to predict the noise that the update adds back to the latent. RadAG+ applies this separation to flow matching with the base prediction in place of the unconditional one. RadAG+ uses $\boldsymbol{v}_{\mathrm{g}}$ for the clean estimate and $\boldsymbol{v}_{\theta}$ for the noise estimate:

$$\displaystyle\hat{\boldsymbol{z}}_{0|t} \displaystyle=\boldsymbol{z}_{t}-t\,\boldsymbol{v}_{\mathrm{g}},\qquad\hat{\boldsymbol{\epsilon}}=\boldsymbol{z}_{t}+(1-t)\,\boldsymbol{v}_{\theta},$$

$$\displaystyle\boldsymbol{z}_{t^{\prime}} \displaystyle=(1-t^{\prime})\,\hat{\boldsymbol{z}}_{0|t}+t^{\prime}\,\hat{\boldsymbol{\epsilon}}.$$

Substituting the two estimates into the update gives

$$\displaystyle\boldsymbol{z}_{t^{\prime}} \displaystyle=(1-t^{\prime})\big(\boldsymbol{z}_{t}-t\,\boldsymbol{v}_{\mathrm{g}}\big)+t^{\prime}\big(\boldsymbol{z}_{t}+(1-t)\boldsymbol{v}_{\theta}\big)$$

$$\displaystyle=\boldsymbol{z}_{t}-t(1-t^{\prime})\boldsymbol{v}_{\mathrm{g}}+t^{\prime}(1-t)\boldsymbol{v}_{\theta}$$

$$\displaystyle=\boldsymbol{z}_{t}+(t^{\prime}-t)\Big[\boldsymbol{v}_{\theta}+\kappa_{t}\big(\boldsymbol{v}_{\mathrm{g}}-\boldsymbol{v}_{\theta}\big)\Big],$$

where $\kappa_{t}=t(1-t^{\prime})/(t-t^{\prime})$ for $t^{\prime}<t$. Since $\boldsymbol{v}_{\mathrm{g}}-\boldsymbol{v}_{\theta}=w(\boldsymbol{v}_{\theta}-\boldsymbol{v}_{\mathrm{adv}})+\boldsymbol{v}_{\mathrm{attn}}-\boldsymbol{v}_{\theta}$, the bracket equals $\boldsymbol{v}_{\mathrm{RadAG+}}$ in Eq. (16), and the update needs no additional model evaluation.

#### Settings.

RadAG+ uses Eqs. (15) and (16) together with the block, regions, and $\alpha$ of Table 7. It uses $\tau=2.5$ and $\beta=0.25$, the default values of NAG [10] for FLUX, and $w=0.5$; in Table 6, the variants without attention-output extrapolation keep $w=1$ of RadAG. We choose $\gamma$ on the tuning captions, giving $\gamma=4$ for PickScore and $\gamma=6$ for the aesthetic reward. On FLUX.2-klein-9B, RadAG+ adds about 7% to the time per image of RadAG.

Table 8: Components of RadAG+. Mean scores over 1,000 COCO prompts. Attn. and Noise denote the two refinements of Sec. 4.3. Time in s/image; bold marks the best per block.

|  |  | FLUX.2-klein-4B | FLUX.2-klein-9B |  |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|---|---|
| (a) PickScore guidance |  |  |  |  |  |  |  |  |  |  |  |
| Attn. | Noise | Pick$\uparrow$ | CLIP$\uparrow$ | IR$\uparrow$ | HPSv2$\uparrow$ | Time$\downarrow$ | Pick$\uparrow$ | CLIP$\uparrow$ | IR$\uparrow$ | HPSv2$\uparrow$ | Time$\downarrow$ |
|  |  | 25.282 | 26.772 | 1.184 | 0.321 | 1.93 | 25.456 | 26.794 | 1.311 | 0.324 | 2.78 |
|  | ✓ | 25.420 | 26.773 | 1.186 | 0.321 | 1.92 | 25.635 | 26.778 | 1.319 | 0.325 | 2.77 |
| ✓ |  | 25.547 | 26.690 | 1.175 | 0.322 | 2.04 | 25.725 | 26.811 | 1.321 | 0.327 | 2.97 |
| ✓ | ✓ | 25.746 | 26.641 | 1.188 | 0.324 | 2.03 | 25.919 | 26.870 | 1.327 | 0.329 | 2.98 |
| (b) Aesthetic guidance |  |  |  |  |  |  |  |  |  |  |  |
| Attn. | Noise | AES v2$\uparrow$ | Q-Align$\uparrow$ | NIMA$\uparrow$ | IR$\uparrow$ | Time$\downarrow$ | AES v2$\uparrow$ | Q-Align$\uparrow$ | NIMA$\uparrow$ | IR$\uparrow$ | Time$\downarrow$ |
|  |  | 6.501 | 3.097 | 5.316 | 1.091 | 1.86 | 6.621 | 3.346 | 5.411 | 1.236 | 2.78 |
|  | ✓ | 6.596 | 3.143 | 5.370 | 1.100 | 1.89 | 6.712 | 3.390 | 5.453 | 1.240 | 2.78 |
| ✓ |  | 6.608 | 3.155 | 5.371 | 1.068 | 2.00 | 6.701 | 3.347 | 5.436 | 1.243 | 2.99 |
| ✓ | ✓ | 6.701 | 3.192 | 5.407 | 1.079 | 2.00 | 6.782 | 3.378 | 5.479 | 1.240 | 2.99 |

### D.5 Baselines

All baselines share the evaluation prompts, initial noise seeds, and numerical precision of RadAG; method-specific sampling choices are listed below.

#### Hyperparameters.

Unless noted below, we start from the settings of the original paper or official implementation of each baseline and tune its hyperparameters on the same tuning captions as RadAG. PAG, SEG, and SAG act on block $\ell$ of RadAG, since transformer generators have no middle block (Sec. 5.1). On FLUX.2-klein, FreeDoM applies time travel at the third of the four steps. NoiseTilt requires injected noise, so it runs on an Euler–Maruyama discretization of the reverse SDE on the timestep grid of each model’s default scheduler. SVDD-PM draws five candidates per step with a stochastic transition and keeps the one with the highest clean-estimate reward, the greedy limit of soft-value resampling. Without CFG, each perturbation-based attention guidance method extrapolates by Eq. (4) with its own perturbed prediction.

#### PAG.

At block $\ell$, the logits from image queries to image keys are reduced to their diagonal, so each image query attends to itself and to all text keys. The rows of text queries are unchanged. This adapts the identity map of PAG to joint attention, in which the text keys remain.

#### SEG.

At block $\ell$, each image query is replaced by the mean of the image queries over the $32\times 32$ token grid, which is the limit of an infinitely wide Gaussian blur in SEG. Keys, values, and the rows of text queries are unchanged.

#### SAG.

The mask comes from the attention map of block $\ell$ in the base pass. We renormalize its rows from image queries to image keys, sum the attention each image key receives over the image queries, average this sum over heads, and mark the keys whose sum exceeds 1, its mean over keys. The mask is upsampled to the latent by nearest neighbors and blurs the clean estimate inside it with a Gaussian kernel of size 9 and standard deviation 1. The blurred estimate is renoised with the noise of the base prediction, and a full forward pass of the unmodified generator gives the perturbed prediction.

### D.6 Video Generation

We generate $480\times 832$ videos of 81 frames with Wan2.1-T2V-1.3B [58], 50 UniPC steps [68], and CFG scale 5, with the same prompts and initial noise for all methods. The reward is the negative mean squared error between the first and last frames of the clean estimate, decoded from the corresponding latents only, as in the official implementation of Frame Guidance [33]. Frame Guidance uses the loop setting of its official implementation, which takes up to seven gradient iterations per step, except that we lower its step size from the default 3 to 1, since the default darkened the videos in our setting. RadAG guides the same steps with one reward gradient per step and modifies the self-attention logits of the 21st of 30 blocks. As in App. E.1, only the conditional branch is differentiated and modified, and the null prediction is held fixed. Times exclude model loading and are averaged over eight prompts on one NVIDIA RTX A6000: 374 s for Vanilla, 1,911 s for Frame Guidance, and 561 s for RadAG.

#### Quantitative results.

Table 9 evaluates this setting on 100 VBench prompts [29] with seed 42. Loop MSE and Loop LPIPS [67] compare the first and last frames of each video. CLIP-T averages the cosine similarity between the prompt and 16 uniformly spaced frames under CLIP ViT-L/14 [50], and ViCLIP-T is the cosine similarity between the prompt and the video embedding of ViCLIP-L/14 [61] computed from 8 uniformly spaced frames. Motion is the mean absolute difference between adjacent frames in $[0,1]$ RGB, averaged over pixels, channels, and the 80 adjacent pairs; it is a simple proxy that also responds to camera motion and lighting changes. RadAG attains the lowest loop error on both measures, below that of Frame Guidance, with 3.4 times less time than Frame Guidance. Since the loop reward pulls the last frame toward the first, both guided methods reduce Motion relative to Vanilla by a similar amount, to about 42% of its value. Both also slightly lower CLIP-T and ViCLIP-T, with RadAG slightly below Frame Guidance on both.

Table 9: Looped video generation on Wan2.1-T2V-1.3B (100 VBench prompts, seed 42). Time in seconds per video, averaged over the eight prompts above. ✓ marks the metric that the reward optimizes, and bold marks the best value for each metric except Motion.

|  | Loop consistency | Text alignment |  |  |  |  |
|---|---|---|---|---|---|---|
| Method | MSE$\downarrow$ ${}^{\text{{\color[rgb]{0.1758,0.4688,0.3242}✓}}}$ | LPIPS$\downarrow$ | CLIP-T$\uparrow$ | ViCLIP-T$\uparrow$ | Motion | Time$\downarrow$ |
| Vanilla | 0.0393 | 0.3874 | 0.2433 | 0.2254 | 0.0422 | 374 |
| Frame Guidance [33] | 0.0049 | 0.1925 | 0.2403 | 0.2168 | 0.0181 | 1,911 |
| RadAG (Ours) | 0.0033 | 0.1295 | 0.2388 | 0.2129 | 0.0175 | 561 |

#### Time breakdown.

Table 10 splits the time per video into stages, measured in a separate run on eight prompts. Frame Guidance spends 60% of its time on backward passes through the generator, whereas RadAG, whose backward pass stops at the 21st block, spends 12%. With about 32,760 video tokens, the self-attention logits of Wan2.1 do not fit in memory, so RadAG recovers $\boldsymbol{g}_{S_{\ell}}$ from the gradient of the attention output in chunks of 512 queries. Since the RMS in Eq. (9) is taken over all logits, this takes one chunked pass to compute the RMS, counted in Other (7% of the time), and a second one within the reference pass.

Table 10: Share of the time per video by stage (%, Wan2.1-T2V-1.3B), measured in a separate run on eight prompts. Ref.: reference pass; D+R: decoder and reward. Other includes the chunked pass that computes the RMS for RadAG.

|  |  |  | Backward |  |  |
|---|---|---|---|---|---|
| Method | Forward | Ref. | D+R | Generator | Other |
| Vanilla | 94 | – | – | – | 6 |
| Frame Guidance [33] | 38 | – | 0.4 | 60 | 2 |
| RadAG (Ours) | 61 | 15 | 0.4 | 12 | 11 |

#### Qualitative results.

Fig. 9 shows the first and last frames of selected samples.

Figure 9: Endpoints of looped videos on Wan2.1-T2V-1.3B. Selected samples from the 100 VBench prompts; $|\mathrm{Last}-\mathrm{First}|$ uses the same color scale as Fig. 8, and darker means a more seamless loop. FG: Frame Guidance [33].

## Appendix E Additional Results

### E.1 Other Generators

To show that RadAG applies beyond FLUX.2-klein, we evaluate it on SD3 Medium [20], a flow-matching transformer, and SDXL [49], an $\boldsymbol{\epsilon}$-prediction UNet, under PickScore guidance on 5,000 prompts. Both use CFG with a scale of 7.5 for Vanilla and 5 for guided methods. RadAG modifies only the conditional branch, evaluates the reward on the clean estimate of the CFG prediction, and backpropagates the reward only through the conditional branch, with the null prediction held fixed. The argument of App. B carries over to both generators, since it only uses the differentiability of the reward of the clean estimate in the prediction.

#### SD3 Medium.

SD3 Medium has the same joint attention as FLUX.2-klein, so RadAG follows Sec. 4 directly: it modifies the logits from image and text queries to image keys at block 20 of 24 and obtains $\boldsymbol{v}_{\mathrm{adv}}$ by Eq. (10). With the CFG scale $w_{\mathrm{cfg}}$ and the null prediction $\boldsymbol{v}_{\varnothing}$, the reward is evaluated on the clean estimate of Eq. (2) with $\boldsymbol{v}_{\varnothing}+w_{\mathrm{cfg}}(\boldsymbol{v}_{\theta}-\boldsymbol{v}_{\varnothing})$ in place of $\boldsymbol{v}_{\theta}$, and the guided prediction is

$$\boldsymbol{v}_{\varnothing}+w_{\mathrm{cfg}}(\boldsymbol{v}_{\theta}-\boldsymbol{v}_{\varnothing})+w(\boldsymbol{v}_{\theta}-\boldsymbol{v}_{\mathrm{adv}}).$$

Table 12 uses 25 steps at $512^{2}$ and an empty null prompt. RadAG attains the highest CLIP score and takes about 27% less time than DPS; FreeDoM attains the highest PickScore.

#### SDXL.

SDXL writes the noisy latent as $\boldsymbol{z}_{t}=\sqrt{\bar{\alpha}_{t}}\,\boldsymbol{z}_{0}+\sqrt{1-\bar{\alpha}_{t}}\,\boldsymbol{\epsilon}$ and predicts the noise $\boldsymbol{\epsilon}_{\theta}$ instead of the velocity. RadAG modifies the logits from image queries to image keys in the self-attention of all ten transformer layers of the middle block, which gave the highest reward in the block search, and normalizes each layer as a separate region in Eq. (9). Running the conditional branch with these logits gives the reference $\boldsymbol{\epsilon}_{\mathrm{adv}}$. The reward is evaluated on the clean estimate

$$\hat{\boldsymbol{z}}_{0|t}=\frac{\boldsymbol{z}_{t}-\sqrt{1-\bar{\alpha}_{t}}\,\boldsymbol{\epsilon}_{\mathrm{cfg}}}{\sqrt{\bar{\alpha}_{t}}},\qquad\boldsymbol{\epsilon}_{\mathrm{cfg}}=\boldsymbol{\epsilon}_{\varnothing}+w_{\mathrm{cfg}}(\boldsymbol{\epsilon}_{\theta}-\boldsymbol{\epsilon}_{\varnothing}),$$

which replaces Eq. (2), and the guided noise prediction combines the predictions in the same way as Eq. (28),

$$\boldsymbol{\epsilon}_{\varnothing}+w_{\mathrm{cfg}}(\boldsymbol{\epsilon}_{\theta}-\boldsymbol{\epsilon}_{\varnothing})+w(\boldsymbol{\epsilon}_{\theta}-\boldsymbol{\epsilon}_{\mathrm{adv}}).$$

Table 12 uses 25 steps at $1024^{2}$. RadAG attains the highest HPSv2, while FreeDoM, NoiseTilt, and DPS attain a higher PickScore. Its time is close to that of DPS: the backward pass from the reward to the middle block still traverses the entire upsampling path of the UNet, so stopping at the logits saves little. On both generators, the reward-based methods share the same batch size, whereas the reward-free methods run with different batch sizes, so the tables report times only for the reward-based methods.

#### Baselines.

PAG, SEG, and SAG combine the predictions as in Eq. (28) with their own perturbed predictions in place of $\boldsymbol{v}_{\mathrm{adv}}$ or $\boldsymbol{\epsilon}_{\mathrm{adv}}$, and SAG uses the conditional attention map and clean estimate. They act on block 20 of SD3 Medium and the middle block of SDXL, as RadAG does. DPS, FreeDoM, and NoiseTilt backpropagate through both branches.

Table 11: SD3 Medium. PickScore guidance, 5,000 prompts, $512^{2}$, 25 steps.

|  |  | Method | Pick$\uparrow$ ${}^{\text{{\color[rgb]{0.1758,0.4688,0.3242}✓}}}$ | CLIP$\uparrow$ | IR$\uparrow$ | HPSv2$\uparrow$ | Time$\downarrow$ |
|---|---|---|---|---|---|---|---|
| Reward-free | $\left.\vbox{\vrule height=0.0pt,width=0.0pt}\textnormal{\hbox{}}\right\{$ | Vanilla | 22.051 | 26.298 | 0.863 | 0.278 | – |
| SAG [28] | 21.911 | 26.327 | 0.820 | 0.278 | – |  |  |
| PAG [1] | 21.826 | 26.513 | 0.766 | 0.272 | – |  |  |
| SEG [27] | 19.910 | 24.949 | $-$0.428 | 0.209 | – |  |  |
| Reward-based | $\left.\vbox{\vrule height=0.0pt,width=0.0pt}\textnormal{\hbox{}}\right\{$ | DPS [12] | 23.307 | 26.407 | 0.873 | 0.290 | 10.300 |
| FreeDoM [66] | 25.591 | 26.531 | 1.058 | 0.320 | 17.100 |  |  |
| SVDD-PM [43] | 22.786 | 26.248 | 0.967 | 0.292 | 21.260 |  |  |
| NoiseTilt [30] | 24.912 | 26.554 | 0.991 | 0.311 | 12.800 |  |  |
| RadAG (Ours) | 25.266 | 26.875 | 0.934 | 0.309 | 7.470 |  |  |

Table 12: SDXL. PickScore guidance, 5,000 prompts, $1024^{2}$, 25 steps.

|  |  | Method | Pick$\uparrow$ ${}^{\text{{\color[rgb]{0.1758,0.4688,0.3242}✓}}}$ | CLIP$\uparrow$ | IR$\uparrow$ | HPSv2$\uparrow$ | Time$\downarrow$ |
|---|---|---|---|---|---|---|---|
| Reward-free | $\left.\vbox{\vrule height=0.0pt,width=0.0pt}\textnormal{\hbox{}}\right\{$ | Vanilla | 22.432 | 26.875 | 0.763 | 0.278 | – |
| SAG [28] | 22.251 | 26.478 | 0.659 | 0.278 | – |  |  |
| PAG [1] | 22.443 | 26.303 | 0.638 | 0.277 | – |  |  |
| SEG [27] | 22.264 | 26.053 | 0.616 | 0.282 | – |  |  |
| Reward-based | $\left.\vbox{\vrule height=0.0pt,width=0.0pt}\textnormal{\hbox{}}\right\{$ | DPS [12] | 24.687 | 26.687 | 0.784 | 0.297 | 39.971 |
| FreeDoM [66] | 25.188 | 26.900 | 0.886 | 0.309 | 71.646 |  |  |
| SVDD-PM [43] | 23.102 | 27.134 | 0.828 | 0.283 | 78.675 |  |  |
| NoiseTilt [30] | 24.984 | 26.810 | 0.838 | 0.300 | 43.406 |  |  |
| RadAG (Ours) | 24.557 | 26.332 | 0.801 | 0.310 | 39.446 |  |  |

✓marks the target reward; the other scores are held-out rewards. Bold marks the best guided result. Time is seconds per image for the reward-based methods.

### E.2 Direction of the Modification

RadAG modifies the logits against the reward gradient to construct a reward-adversarial reference and extrapolates away from it. One can instead modify them along the gradient, $\mathbf{S}_{\ell}+\alpha\tilde{\boldsymbol{g}}_{S_{\ell}}$, to construct a reward-cooperative reference $\boldsymbol{v}_{\mathrm{coop}}$ and extrapolate toward it as $\boldsymbol{v}_{\theta}+w\,(\boldsymbol{v}_{\mathrm{coop}}-\boldsymbol{v}_{\theta})$. By the expansion in the proof of Proposition 1, both choices change the reward by the same first-order term and differ only in higher-order terms. Table 13 compares them with the same hyperparameters under PickScore guidance on a transformer, FLUX.2-klein-4B, and on a UNet, SDXL [49]. On FLUX.2-klein-4B, the reward-cooperative direction attains a slightly higher PickScore and CLIP score, and the reward-adversarial direction attains a higher ImageReward and HPSv2. On SDXL, the reward-cooperative direction attains lower values than the reward-adversarial direction on all four metrics. RadAG therefore uses the reward-adversarial direction, which performs comparably to the reward-cooperative direction on FLUX.2-klein-4B and substantially better on SDXL, and keeps the extrapolation form of Eq. (4).

Table 13: Direction of the modification (PickScore guidance, 1,000 prompts, same hyperparameters for both directions). Bold marks the better direction for each model. ✓marks the target reward; the other scores are held-out rewards.

| Model | Direction | Pick$\uparrow$ ${}^{\text{{\color[rgb]{0.1758,0.4688,0.3242}✓}}}$ | CLIP$\uparrow$ | IR$\uparrow$ | HPSv2$\uparrow$ |
|---|---|---|---|---|---|
|  | Reward-cooperative | 25.334 | 26.811 | 1.143 | 0.316 |
| FLUX.2-klein-4B, $512^{2}$, 4 steps | Reward-adversarial | 25.282 | 26.772 | 1.184 | 0.321 |
|  | Reward-cooperative | 22.939 | 24.998 | $-$0.052 | 0.258 |
| SDXL, $1024^{2}$, 25 steps | Reward-adversarial | 24.567 | 26.255 | 0.820 | 0.309 |

### E.3 Cost Breakdown

For the reward-based methods in Fig. 7, Table 14 lists the stage times and the peak memory under PickScore guidance.

Table 14: Time per image by stage (seconds, PickScore guidance, 1,000 prompts, RTX A6000). D+R: decoder and reward model, Ref.: reference pass of block $\ell$ and the later blocks. Other includes the initial setup, the construction of $\mathbf{S}_{\mathrm{adv}}$, the update, and the final decoding. Memory is the peak memory allocated (GiB), with batch size 4 (4B) and 2 (9B). Bold marks the lowest time.

|  |  | Forward | Backward |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|---|
| Model | Method | Generator | Ref. | D+R | Generator | D+R | Whitening | Other | Total | Memory |
| FLUX.2-klein-4B | DPS [12] | 0.520 | – | 0.500 | 1.133 | 0.480 | – | 0.120 | 2.753 | 35.140 |
| NoiseTilt [30] | 0.509 | – | 0.472 | 1.129 | 0.452 | 0.609 | 0.120 | 3.291 | 35.130 |  |
| SVDD-PM [43] | 2.394 | – | 2.413 | – | – | – | 0.125 | 4.932 | 13.210 |  |
| RadAG (Ours) | 0.528 | 0.102 | 0.496 | 0.186 | 0.466 | – | 0.135 | 1.913 | 35.810 |  |
| FLUX.2-klein-9B | DPS [12] | 1.107 | – | 0.598 | 2.357 | 0.464 | – | 0.132 | 4.658 | 32.290 |
| NoiseTilt [30] | 1.097 | – | 0.567 | 2.352 | 0.471 | 0.715 | 0.131 | 5.332 | 32.280 |  |
| SVDD-PM [43] | 5.135 | – | 2.555 | – | – | – | 0.128 | 7.817 | 21.010 |  |
| RadAG (Ours) | 1.125 | 0.197 | 0.500 | 0.365 | 0.465 | – | 0.149 | 2.801 | 32.600 |  |

#### Whitening overhead.

NoiseTilt adds gradient whitening to its backward computation, accounting for 18.5% and 13.4% of its total time on FLUX.2-klein-4B and 9B, respectively.

#### Candidate-based search.

SVDD-PM needs no backward pass but evaluates five candidates at each step, which takes 19 forward passes of the generator, 21 of the decoder, and 20 of the reward model per image. The forward passes of the generator, decoder, and reward model take 98% of its time on both models.

#### Memory.

SVDD-PM has the lowest peak memory of these methods, as it needs no backward pass.

### E.4 Qualitative Results

Figs. 10, 11, 12, and 13 compare Vanilla, DPS, NoiseTilt, and RadAG on FLUX.2-klein-4B, FLUX.2-klein-9B, SD3 Medium, and SDXL. Each row uses the same prompt and seed for all methods, and the prompts are selected to show visible differences between the methods.

Figure 10: Qualitative comparison on FLUX.2-klein-4B ($512^{2}$, four steps, PickScore guidance). Each row shares the prompt and the seed, and RadAG is outlined in green.

Figure 11: Qualitative comparison on FLUX.2-klein-9B ($512^{2}$, four steps, PickScore guidance). Each row shares the prompt and the seed, and RadAG is outlined in green.

Figure 12: Qualitative comparison on SD3 Medium ($512^{2}$, 25 steps, PickScore guidance). Each row shares the prompt and the seed, and RadAG is outlined in green.

Figure 13: Qualitative comparison on SDXL ($1024^{2}$, 25 steps, PickScore guidance). Each row shares the prompt and the seed, and RadAG is outlined in green.
