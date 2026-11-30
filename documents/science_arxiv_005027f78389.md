---
url: https://arxiv.org/abs/2611.06588v1
published: 2026-11-04T14:42:57+00:00
source: arxiv
domain: science
license: CC-BY-4.0
---

# FOSCo-Net: Ego-centric Voxel Completion for Forest LiDAR Occlusions

Ground robots operating in temperate forests suffer from systematic LiDAR occlusions caused by tree trunks, creating persistent blind regions that degrade traversability estimation. In this paper, we propose FOSCo-Net, a self-supervised voxel completion framework that learns to reconstruct occluded geometry from a single scan using temporally accumulated observations as automatic supervision, and we evaluate cylindrical and Cartesian ego-centric grids with multiple decoder designs. FOSCo-Net consistently improves reconstruction quality and traversal safety, with a gated skip decoder achieving the most reliable performance and significantly reducing false obstacle predictions compared to baselines.

## 1 Introduction

Autonomous robots operating in forests must maintain accurate traversability estimates to navigate safely around trees and undergrowth. Spinning LiDAR sensors are the primary exteroceptive sensor for this task, but they suffer from persistent *occlusion shadows*: every trunk blocks the sensor rays behind it, leaving wedge-shaped unobserved volumes that are recorded as unknown space in occupancy maps. Unlike random sensor noise, these shadows are *systematic*: the same trunk consistently blocks the same angular sector relative to the sensor heading.

Occlusion shadows have safety-critical consequences for motion planning. Planners typically treat unknown space as either free (risking collision with hidden obstacles) or occupied (blocking traversable corridors behind trunks) [9]. In dense forests, the conservative policy fragments the free-space map into disconnected islands, often preventing the planner from finding any path. By predicting occluded geometry *before* planning, the proposed FOSCo-Net converts unknown voxels into confident occupancy or free estimates, giving the planner a complete local map for safe routing through the corridor behind each trunk.

### 1.1 Related Work

Semantic scene completion (SSC) aims to infer full 3D geometry from partial observations, originally targeting camera-based inputs with large annotated datasets. LMSCNet [9] extends SSC to single-frame LiDAR using a coarse-to-fine voxel decoding strategy. More recent generative approaches such as DiffSSC [2] use denoising diffusion probabilistic models (DDPMs) to iteratively corrupt and reconstruct data, enabling high-quality scene completion from noise. In parallel, S3CNet [3] combines sparse 2D bird’s-eye-view (BEV) and 3D voxel representations with dedicated completion networks and BEV-guided voxel fusion.

Other methods [10, 1] improve sparse LiDAR depth using overlapping camera views to obtain denser reconstructions and better free-space estimates, but they rely on visible or multi-view cues and do not explicitly reconstruct regions occluded by foreground obstacles. Self-supervised alternatives reduce annotation requirements by exploiting temporal consistency: Vizzo et al. [11] use accumulated scans as pseudo-ground truth for TSDF-based completion, but their formulation is world-centric and less suited for pose-invariant online inference. More recently, implicit neural map representations reconstruct large-scale scenes from full posed scan sequences: SHINE-Mapping [14] fits a sparse hierarchical feature grid to a scan sequence offline, and 4dNDF [15] extends this formulation with a time-dependent TSDF that additionally separates dynamic objects. These approaches deliver accurate reconstructions of *observed* space, but they require the complete sequence and per-scene test-time optimization, and they cannot infer geometry in regions never covered by any sensor ray. Our task is complementary: predicting *unobserved*, occluded space from a single scan in one forward pass of a network trained once, which rules out such sequence-based mapping methods as direct baselines. In contrast, world-frame representations support large-scale mapping [13] but are computationally heavier, while ego-centric representations are more efficient for local control [5], including BEV fusion [8] and top-view prediction [4]. Finally, sparse convolutional networks [12] enable efficient processing by operating only on occupied voxels, while learned skip-gating mechanisms [16] reduce false positives by suppressing unreliable features. These ideas motivate our design, including a sparse encoder and $\sigma$-gated skip connections that explicitly handle unobserved regions.

To the best of our knowledge, no prior work addresses the systematic trunk occlusions of forest environments with a completion network that is simultaneously (i) self-supervised, with supervision derived from robot motion alone and no manual labels, (ii) ego-centric, hence pose-invariant and applicable per scan without a persistent world map, and (iii) evaluated on traversability safety rather than reconstruction quality alone: camera-based SSC relies on annotated datasets, LMSCNet-style LiDAR completion is trained against world-frame ground truth, and the self-supervision of Vizzo et al. is world-centric and map-bound. FOSCo-Net closes this gap.

Our contribution can be summarized as follows:

- to our knowledge, the first self-supervised, ego-centric occlusion-completion framework for forest LiDAR, in which the supervision target (Eq. 1) is derived automatically from robot motion, with no annotations and no world map at inference,

- a new traversability-oriented evaluation metric, SFPR, which measures false obstacles in the occluded corridor behind each trunk, the region that determines whether a planner can route through the corridor at all,

- an asymmetric $\sigma$-gated skip decoder whose gates vanish exactly at unobserved positions, anchoring predictions to observed surfaces, validated by a controlled ablation of four decoders on two ego-centric grids (cylindrical and Cartesian) which shows that decoder design, not grid choice, drives performance.

## 2 Problem Formulation

### 2.1 Scene Occlusion in Forest Environment

As a robot traverses a forest, each LiDAR sweep captures only the geometry *visible* from the current sensor pose (Fig. 1). Tree trunks cast persistent occlusion shadows: angular sectors behind every trunk contain no measurements regardless of how many sweeps are accumulated at the same location. Considering the entire sequence of LiDAR motions, these shadows may already be visible from previous viewpoints. This property enables scan completion methods to learn the missing geometry from neighboring observations.

Figure 1: Single LiDAR scan in a temperate forest. The bright gap (blue arrow) behind a tree trunk is an occlusion shadow.

### 2.2 Self-Supervised Methodology

By registering and merging scans from a surrounding temporal window
$[T{-}\Delta,\,T{+}\Delta]$ into the coordinate frame at time $T$, we obtain a substantially more complete picture of the local scene (Fig. 2).

Figure 2: Self-supervised training and inference pipeline. Top: LiDAR frames from a temporal window $[T{-}\Delta,\,T{+}\Delta]$ are registered into the frame at $T$ to form the dense supervision target. Bottchaom: at inference only the single scan at $T$ is available.

Let $\mathcal{S}_{t}$ denote the occupied voxels in the single scan and $\mathcal{M}_{t}$ those in the accumulated map. The training target is the set difference

$$\mathcal{T}_{t}=\mathcal{M}_{t}\setminus\mathcal{S}_{t},$$

i.e. voxels present in the map but absent from the current scan, exactly the occluded voxels the network must predict. We use $N{=}20$ accumulated frames. This *requires no human annotation*: the supervision signal is derived automatically from robot motion.

## 3 Voxel Grid Representations

Both grid representations proposed in this paper are ego-centric: raw world-frame points are transformed to a sensor-centred, yaw-aligned frame so the network always sees the scene from the same canonical viewpoint regardless of the robot’s absolute pose. We compare two discretisations of this frame, keeping the cell size $\Delta{=}0.1$ m and the vertical extent $[-5,20]$ m identical in both cases, yielding the same total cell count of 3.6M.

### 3.1 Cylindrical Grid

Points in the ego frame are converted to cylindrical coordinates $(r,\theta,z)$ and discretised. Grid parameters are in Table 1. The radial range 2–6 m covers the trunk cross-section region while excluding the sensor blind-spot and distant points.

Table 1: Grid parameters for both representations (^(∗)cylindrical only). Both grids share the same vertical extent and 0.1 m resolution, yielding 3.6M total cells.

| Dimension | Cylindrical | Cartesian | Range | Resolution |
|---|---|---|---|---|
| Radial $r$ / $x$ | 40 | 120 | 2–6 m^(∗) / $\pm$6 m | 0.10 m |
| Angular $\theta$ / $y$ | 360 | 120 | 0°–360°^(∗) / $\pm$6 m | 1°^(∗) / 0.10 m |
| Vertical $z$ | 250 | 250 | $-$5–20 m | 0.10 m |
| Total cells | 3,600,000 |  |  |  |

Each occupied voxel carries a three-channel feature vector

$\mathbf{f}=[1,\;\mathbf{1}(\ell{=}\textsc{Ground}),\;\mathbf{1}(\ell{=}\textsc{Stem})]^{\top}$, encoding occupancy and semantic class. The $\theta$ dimension is angularly periodic: $\theta{=}0$ and $\theta{=}360^{\circ}$ are physical neighbours. We apply circular padding on $\theta$ before every dense Conv3d so that $3{\times}3{\times}3$ kernels see a contiguous neighbourhood across the wrap-around boundary.

### 3.2 Cartesian Grid

The Cartesian grid discretises the ego frame directly in $(x,y,z)$ with uniform 0.1 m cells covering $x,y\in[-6,+6]$ m and $z\in[-5,+20]$ m (Table 1). The $x$-axis points in the sensor’s forward direction (yaw-aligned), preserving the same pose-invariant property as the cylindrical grid. Feature encoding is identical ($\mathbf{f}$ as above). Unlike the cylindrical grid, all axes are spatially uniform: standard zero-padded convolutions apply without any circular wrapping, and $3{\times}3{\times}3$ kernels see symmetric Euclidean neighborhoods.

Figure 3: Comparison between Ego-centric grid pairs: cylindrical input (cyan = ground, yellow = stem, brown and green points are not used by both representation) (a) and target output (b),Cartesian input (c) and target output (d). The model predicts voxels in the target absent from the input.

The differences between the cylindrical and cartesian grid are presented in Fig. 3.

## 4 Model Architectures

Each design decision follows from a property of the problem. Occlusion shadows are systematic, so their geometry is predictable from the visible surfaces that cast them, LiDAR returns exist only on surfaces, so the encoder computes features only where observational evidence exists (sparse convolutions), and the characteristic failure of dense decoders is hallucination far from any observation, so the skip gates are constructed to vanish exactly at unobserved positions. We propose four FOSCo-Net decoder variants which share a common sparse encoder and produce a dense logit tensor for every cell in the active grid,
$(B,1,40,360,250)$ for cylindrical and $(B,1,120,120,250)$ for Cartesian.

### 4.1 Shared Sparse Encoder

The encoder uses submanifold sparse convolutions to process only the ${\approx}0.7\%$ occupied input voxels. Three SparseResBlocks (Enc0–2, $C$/$2C$/$4C$ channels) alternate with stride-2 SparseConv3d downsampling, followed by a bottleneck at $8C$ channels. With $C{=}16$, the bottleneck is $5{\times}45{\times}32$ (cylindrical) or $15{\times}15{\times}32$ (Cartesian), a $512{\times}$ reduction.

Figure 4: Proposed decoders based on the same sparse encoder (yellow/banded blocks): implicit, with a coordinate-conditioned $1{\times}1{\times}1$ MLP head (teal) (a), full Sparse, using SparseConvTranspose3d upsamplers (orange) (b), dense Decoder, with trilinear DenseUpBlocks after an early .dense() (c), Gated Skip, extending the Dense Decoder with $\sigma$-gated skip connections (purple arcs) from each encoder level (d).

### 4.2 Dense Decoder: Early Densification

A single .dense() call converts the bottleneck to a dense tensor (Fig. 4c). Three DenseUpBlocks upsample via trilinear interpolation followed by two $3{\times}3{\times}3$ Conv3d layers (circularly padded on $\theta$ for cylindrical, standard zero-padding for Cartesian) to the full output resolution. A $1{\times}1{\times}1$ head produces the occupancy logit.

### 4.3 Full Sparse Decoder

The Full Sparse decoder (Fig. 4b) stays sparse throughout, with
SparseConvTranspose3d($k{=}2$,$s{=}2$) expanding each active voxel into $2^{3}{=}8$ outputs and growing the active set into previously empty cells. A final .dense() and spatial crop after three upsampling steps yield the output logits. Predictions remain within kernel reach of observed voxels, giving a conservative spatial prior.

### 4.4 Implicit Coordinate-Conditioned Decoder

The Implicit decoder (Fig. 4a) densifies the bottleneck and trilinearly upsamples it to full output resolution. A normalised coordinate grid $\mathbf{c}\in[0,1]^{3}$ is appended channel-wise, a stack of $1{\times}1{\times}1$ convolutions decodes each position independently:

$$\hat{y}(\mathbf{x})=\mathrm{MLP}\!\bigl(f_{\mathrm{btn}}^{\mathbf{x}},\;\tfrac{x_{1}}{N_{1}},\;\tfrac{x_{2}}{N_{2}},\;\tfrac{x_{3}}{N_{3}}\bigr),\quad\text{MLP: }8C{+}3\to 64\to 32\to 1.$$

Coordinate channels supply a spatial prior, but the lack of decoder convolutions removes circular-padding and local-context effects, making this a useful comparison point.

### 4.5 Gated Skip Connections

The Gated Skip architecture (Fig. 4d) adds learned skip connections from each encoder level to the matching decoder level in a U-Net style:

$$d_{i}\leftarrow d_{i}+\sigma\!\bigl(\mathrm{Conv}_{1\times 1}(d_{i})\bigr)\cdot e_{i}^{\mathrm{dense}}.$$

At unobserved positions, $e_{i}^{\mathrm{dense}}{=}\mathbf{0}$ causes the gating term to vanish, allowing the decoder to operate without encoder guidance. This asymmetric formulation directly resolves the inherent ambiguity of the Dense Decoder: the gating mechanism explicitly indicates the location of the observed surface, thereby facilitating inference of the occluded geometry immediately adjacent to it. Notably, the proposed gating mechanism generalises without modification across both grid representations.

## 5 Training Protocol

All eight models (four architectures $\times$ two grids) are trained identically in terms of loss, optimiser, and schedule, so any difference in evaluation metrics reflects only the combination of grid representation and decoder design.

The task is binary classification on each of the 3.6M cells. With ${\approx}0.7\%$ positive rate, focal binary cross-entropy [6] with additional per-voxel weighting compensates for class imbalance:

$$\mathcal{L}=\frac{1}{|V|}\sum_{v\in V}w_{v}\,(1-p_{t}^{v})^{\gamma}\,\mathrm{BCE}(\hat{y}_{v},\,Y_{v}),$$

where $\gamma{=}2$, the base positive weight $w^{+}{=}20$, and the additional stem weight $w_{\text{stem}}{=}8$. Here $\mathrm{BCE}(\hat{y}_{v},Y_{v})=-\bigl[\,Y_{v}\log\hat{y}_{v}+(1{-}Y_{v})\log(1{-}\hat{y}_{v})\,\bigr]$ is the binary cross-entropy between the predicted occupancy probability $\hat{y}_{v}\in(0,1)$ and the binary target $Y_{v}\in\{0,1\}$ from Eq. (1), and $p_{t}^{v}=Y_{v}\hat{y}_{v}+(1{-}Y_{v})(1{-}\hat{y}_{v})$ is the probability the model assigns to the true class of voxel $v$. Trunk voxels thus receive $160{\times}$ the loss weight of a negative voxel, concentrating learning on the safety-critical class. We extract 50 ego-centric sample pairs from a single sequence (40 training, 10 Testing) of the DigiForests dataset [7] to train our network. Only Ground and Stem voxels are retained. Identical samples are used for both grid variants, guaranteeing a fair comparison. Small number of training samples requires strong data augmentation to provide generalization capabilities of the obtained neural network. Augmentations are applied jointly to scan and target so that the set difference $\mathcal{T}_{t}$ is preserved.

Cylindrical: (i) $\theta$-shift: uniform random rotation of all $\theta$ indices by $\delta{\in}[0,359]$, exploiting circular periodicity; (ii) $\theta$-flip: mirroring $\theta_{i}{\leftarrow}N_{\theta}{-}1{-}\theta_{i}$ with probability 0.5; (iii) feature dropout ($p{=}0.05$). Cartesian: $\theta$-shift and flip are not applicable (Cartesian rotation would misalign the grid); instead, (i) $x$-flip: mirroring $x_{i}{\leftarrow}N_{x}{-}1{-}x_{i}$ with probability 0.5; (ii) $y$-flip: mirroring $y_{i}{\leftarrow}N_{y}{-}1{-}y_{i}$ with probability 0.5; (iii) feature dropout ($p{=}0.05$).

All models are trained for 50 epochs with AdamW ($\eta{=}10^{-3}$, weight decay $10^{-4}$) and a one-cycle learning-rate schedule. Batch size is 2 for Dense Decoder, Gated Skip, and Full Sparse on both grids, 1 for Implicit on both grids . Training takes approximately 25–30 minutes per model on an NVIDIA RTX 4090 (24 GB).

## 6 Experiments

We evaluate all ten models on held-out testing data, with emphasis on stem recall and traversability safety. All ten models are evaluated using six metrics: Loss, IoU, F₁, stem recall (Rec), global precision (Prec), and shadow false positive rate SFPR, a metric we introduce to quantify traversability safety in the occluded corridor behind each trunk. Stem recall is the primary completeness target, SFPR is the primary traversability target. SFPR measures false occupancy predictions in the radial corridor behind each observed stem: letting $C_{s}$ denote the free-space voxels from the stem’s range to $r_{\max}$ in the same angular sector, $\mathrm{SFPR}=|\{v{\in}C_{s}:\hat{y}_{v}{=}1,Y_{v}{=}0\}|\,/\,|C_{s}|$; a high value means the planner is blocked from routing behind trunks.

### 6.1 Results and Comparison

We compare our approach against two dense-input baselines (no sparse encoder), each on its native grid. Both baselines share our problem setting, single-scan input and dense per-voxel occupancy output, enabling a like-for-like comparison under identical training data, loss, and metrics, sequence-based implicit mapping methods [14, 15] require the full posed sequence at inference and are therefore not applicable as single-scan predictors (cf. Sec. 1.1). MIDUNet2D [11]: treats the cylindrical grid as a 2-D image ($N_{r}$ range channels, $(\theta,z)$ spatial) and uses a 3-level circular-padded UNet (1.96M params). LMSCNet [9] (Cartesian grid): max-over-$z$ top-down BEV $\to$ stride-2 2-D encoder $\to$ 3-D decoder at $\tfrac{1}{4}$ scale $\to$ trilinear upsample (0.44M params, multi-scale auxiliary loss).

Table 2: FOSCo-Net (Gated Skip) vs. dense baselines (worst to best, $\tau{=}0.5$). ^(‡)Dense-input, no sparse encoder. Column defs and colour scale as Table 3. SFPR, the safety-critical traversability metric, is reduced by a factor of 2.1 compared with MIDUNet2D.

| Model | Grid | SFPR$\downarrow$ | IoU$\uparrow$ | F${}_{1}\uparrow$ | Rec$\uparrow$ | Prec$\uparrow$ |
|---|---|---|---|---|---|---|
| MIDUNet2D^(‡) [11] | Cyl. | 0.741 | 0.157 | 0.268 | 0.710 | 0.159 |
| LMSCNet^(‡) [9] | Cart. | $-$ | 0.119 | 0.210 | 0.692 | 0.141 |
| Ours (FOSCo-Net) | Cyl. | 0.346 | 0.172 | 0.290 | 0.696 | 0.187 |
| Cart. | $-$ | 0.181 | 0.303 | 0.683 | 0.193 |  |

The results on the completion of the environment model are presented in Tab. 2. FOSCo-Net (Gated Skip) consistently outperforms both baselines. Compared to MIDUNet2D [11], FOSCo-Net [9] improves precision by $+17.6\%$ ($0.187$ vs. $0.159$), all-voxel IoU by $+9.6\%$ ($0.172$ vs. $0.157$), and F₁ by $+8.2\%$ ($0.290$ vs. $0.268$), while sacrificing only $-2\%$ in stem recall ($0.696$ vs. $0.710$). The SFPR gap is substantially larger: FOSCo-Net blocks only $35\%$ of the traversable corridor versus $74\%$ for MIDUNet2D, a $2.1{\times}$ improvement that directly translates to safer path planning. While MIDUNet2D leads on recall ($\mathrm{Rec}{=}0.710$) yet SFPR $0.741$ blocks 74% of the traversable corridor, rendering it unsafe for path planning. LMSCNet achieves competitive recall ($0.692$) but the lowest precision ($0.141$): its BEV-then-3D decoder recovers trunks by broad over-prediction.

Table 3: FOSCo-Net ablation on 10 held-out testing samples ($\tau{=}0.5$). All eight variants (four decoders $\times$ two grids); ordered worst to best by all-voxel accuracy. Colour scale: best worst per column. Rec = stem recall; Prec = global precision; SFPR = cylindrical-only shadow FPR (lower is better). Bold: best per column (SFPR: recall-competitive models, $\mathrm{Rec}_{\text{stm}}{>}0.65$). ^(†)Implicit: batch size 1.

|  |  | Trav. | All-voxel | Stem | Pred. qual. |  |
|---|---|---|---|---|---|---|
| Architecture | Grid | SFPR$\downarrow$ | IoU$\uparrow$ | F${}_{1}\uparrow$ | Rec$\uparrow$ | Prec$\uparrow$ |
| Implicit^(†) | Cyl. | 0.344 | 0.161 | 0.276 | 0.508 | 0.164 |
| Cart. | $-$ | 0.149 | 0.257 | 0.453 | 0.182 |  |
| Full Sparse | Cyl. | 0.336 | 0.165 | 0.282 | 0.405 | 0.226 |
| Cart. | $-$ | 0.169 | 0.288 | 0.397 | 0.222 |  |
| Dense Dec. | Cyl. | 0.359 | 0.170 | 0.287 | 0.668 | 0.184 |
| Cart. | $-$ | 0.171 | 0.290 | 0.664 | 0.184 |  |
| Gated Skip | Cyl. | 0.346 | 0.172 | 0.290 | 0.696 | 0.187 |
| Cart. | $-$ | 0.181 | 0.303 | 0.683 | 0.193 |  |

### 6.2 Ablation Study

The results of ablation study is presented in Tab. 3 where we compare four presented architectures and two proposed grid models (cylindrical and cartesian). Full Sparse under-predicts stems ($\mathrm{Rec}{\approx}0.40$): transposed convolutions reach only cells within kernel distance of observed voxels, missing far-field shadows. Implicit over-predicts globally: without spatial convolutions it floods the grid, giving the lowest precision ($0.164$–$0.182$) and Cartesian IoU ($0.149$) of all architectures. FOSCo-Net (Gated Skip) achieves the best all-voxel IoU/F₁
(Cartesian: $0.181$/$0.303$), stem recall ($0.696$, Cyl.), and SFPR among recall-competitive architectures ($0.346$, Cyl.), outperforming the FOSCo-Net Dense Decoder by $+2$–$3\%$ in stem recall on both grids. Grid choice has a smaller effect than decoder design: cylindrical and Cartesian variants differ by at most 2% on most metrics, with Cartesian leading accuracy and cylindrical leading recall and traversability. A key structural difference between FOSCo-Net and both baselines is the shared sparse encoder: by restricting convolutions to the ${\approx}0.7\%$ occupied voxels, it computes features exclusively where LiDAR returns exist, producing encoder activations that are spatially anchored to real surface observations. FOSCo-Net (1.90M params) achieves better accuracy with a comparable parameter budget.

### 6.3 Qualitative Results

Figure 5: FOSCo-Net (Gated Skip) predictions overlaid on the input scan (a,c) (magenta = predicted ground, orange = predicted stem): cylindrical grid (a,b) and Cartesian grid (c,d).

Fig. 5 shows FOSCo-Net (Gated Skip) predictions on both grids for the same scene. Both recover elongated occlusion shadows aligned with visible trunks, confirming FOSCo-Net has learned to associate a stem at a given spatial sector with a shadow extending behind it.

Figure 6: Dense baseline predictions, same scene as Fig. 5 (magenta = predicted ground, orange = predicted stem):Make-it-Dense (MIDUNet2D) [11] (a,b) and LMSCNet[9] (c,d). For both methods trunk locations are recovered but predictions smear across neighbouring voxels, consistent with the low precision ($0.141$) in Tab. 2.

Fig. 6 shows the two failure modes from Table 2: MIDUNet2D floods wide angular sectors (SFPR = 0.741) while LMSCNet smears voxels (precision $0.141$), both contrasting sharply with the tight occlusion-shadow geometry of FOSCo-Net (Gated Skip).

## 7 Conclusion

In this paper, we present FOSCo-Net, a self-supervised framework for predicting occluded forest geometry, ablated across two ego-centric grids and four decoder architectures. FOSCo-Net Cylindrical Gated-Skip ($\mathrm{SFPR}{=}0.346$) is the recommended model. In the future, we plan to extend the dataset to multiple sequences and forest types for a larger-scale evaluation, to apply the proposed map enhancement method to motion planning for an agricultural robot, and to extend the Gated Skip decoder with angular attention and uncertainty-aware predictions.

#### Acknowledgements.

Research conducted under the Applied Doctorate Programme of the Polish Ministry of Science and Higher Education, 2024–2028 (grant No. DWD/8/0080/2024).
