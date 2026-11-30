---
url: https://arxiv.org/abs/2611.34141v1
published: 2026-11-25T10:40:00+00:00
source: arxiv
domain: science
license: CC-BY-4.0
---

# Spe3DUp: Faithful Trajectory Distillation for Fast Image-to-3D Generation

Recent 3D generative models can produce high-quality meshes with complex structures and fine geometric details, with broad applications in games, film, and digital design. However, high-quality generation typically relies on long multi-step sampling processes that repeatedly evaluate large networks, leading to long inference times. At the same time, reference-driven tasks such as game-asset reconstruction and product digitization demand close correspondence to the input image: generated geometry must faithfully reconstruct the specific reference object. Acceleration must therefore reduce sampling computation while preserving the model’s ability to reconstruct that object. To enable fast and faithful 3D generation, we introduce Spe3DUp, a coarse-to-fine framework based on Faithful Trajectory Distillation (FTD). FTD directly supervises few-step students with the teacher’s input-conditioned denoising trajectories to preserve its generation behavior. We apply FTD separately to coarse geometry generation and geometric refinement, compressing both sampling processes while maintaining correspondence to the reference input. We further accelerate the complete mesh-generation pipeline with efficient geometry decoding and parallel remeshing. Experiments show that Spe3DUp maintains geometric quality and input correspondence close to those of the teacher, accelerates the coarse and refinement DiTs by $10.0\times$ and $19.9\times$, respectively, and achieves a $7.7\times$ end-to-end speedup over the original teacher pipeline.

Figure 1: Spe3DUp: Faithful Trajectory Distillation for Fast Image-to-3D Generation.

## 1 Introduction

Recent 3D generative models can produce meshes with complex structures and fine surface details [21, 28, 22, 19]. Progress in global shape modeling and local geometry recovery brings automated asset creation closer to practical use, making generation efficiency increasingly important [6].

However, applications such as recreating game characters and props, digitizing products, and reconstructing existing designs demand more than detailed surfaces. Generated meshes must faithfully reproduce the object specified by the input image, including its shape, proportions, and part layout. A visually plausible model with rich detail may still be unsuitable if it changes a character’s body proportions, the placement of mechanical parts, or a product’s overall silhouette.

High-quality 3D generation typically relies on multi-step diffusion sampling, repeatedly evaluating large networks at substantial computational cost. Guidance distillation, progressive distillation, and distribution matching offer different routes to reducing this cost [13, 15, 26, 25]. We aim to accelerate coarse-to-fine 3D generation while preserving the teacher’s geometric response to the input image.

We present Spe3DUp, centered on Faithful Trajectory Distillation (FTD) (Figure 3). FTD builds on guidance distillation and multi-step-to-one-step endpoint regression [13, 15]. FTD trains coarse and refinement students to preserve the teacher’s response to each reference input.

After sampling is compressed, latent decoding, surface extraction, and mesh processing account for a larger fraction of total latency and limit further acceleration. We use hierarchical field queries for coarse geometry and design cross-resolution scalar-field reuse with critical-region recomputation for high-resolution refinement decoding. This reduces repeated neural-field queries while concentrating additional evaluations in geometrically sensitive regions. Region-parallel mesh simplification further reduces geometry-processing overhead, translating sampling gains into faster mesh delivery.

We evaluate Spe3DUp on a generation pipeline combining Hunyuan3D-2.1 and UltraShape. We examine coarse generation, refinement under fixed coarse geometry, and complete cascade outputs. Experiments show that FTD maintains average geometric quality and input correspondence close to those of the teacher while accelerating diffusion sampling by $18.88\times$. With optimized decoding and postprocessing shared by teacher and student, end-to-end latency decreases from $437.7$ to $74.5$ seconds ($5.87\times$); relative to the original unoptimized teacher ($576.6$ seconds), the cumulative system gain is $7.74\times$.

Our contributions are twofold:

- We apply guidance and interval-endpoint distillation to coarse-to-fine 3D generation as Faithful Trajectory Distillation, using paired trajectory supervision to compress coarse generation and refinement while preserving the teacher’s input-conditioned geometric response.

- We design a high-resolution geometry-recovery acceleration strategy. Cross-resolution scalar-field reuse and critical-region recomputation reduce redundant decoding queries, while parallel mesh simplification enables end-to-end mesh-generation acceleration.

Figure 2: System acceleration. (a) End-to-end latency breakdown. (b) Mesh simplification time. (c) Coarse and refinement decoding time.

## 2 Related Work

#### Native 3D Generation.

Native 3D generators synthesize complete geometry by modeling shape distributions in learned 3D latent spaces. 3DShape2VecSet introduces VecSet, a compact latent-vector set suited to transformer-based shape generation [27]. Direct3D, CLAY, and Hunyuan3D build image-conditioned generative models in 3D latent spaces to synthesize complex objects [21, 28, 19]. Work on higher-resolution geometry synthesis explores both spatial organization and coarse-to-fine modeling. TRELLIS models structured latents on sparse spatial supports [22]. LATTICE anchors latent vectors to a coarse voxel grid to form VoxSet, generating geometric anchors before synthesizing detailed geometry [7]. Coarse-to-fine methods use an initial shape to guide subsequent detail recovery. CraftsMan3D combines generation with a geometry refiner [9], DetailGen3D learns coarse-to-fine transformations through data-dependent flows [2], and UltraShape conditions local detail synthesis on voxel queries derived from coarse geometry [6]. Seed3D 2.0 and AssetGen also adopt coarse-to-fine geometry generation within asset pipelines [4, 20]. Within this coarse-to-fine formulation, we distill pretrained generators to reduce the sampling cost of both geometry stages while preserving the teacher’s input-conditioned reconstruction behavior.

#### Distillation for Efficient Generation.

Progressive distillation reduces sampling steps by training one student update to match multiple teacher updates [15]. Meng et al. [13] combine guidance distillation with progressive distillation, first folding classifier-free guidance into a single conditional model and then compressing the sampling process. Consistency models and their latent-space extension LCM learn mappings from different states on the same trajectory to a common endpoint [18, 12]. InstaFlow uses reflow to straighten trajectories before distillation, facilitating few-step generation [11]. DMD combines distribution matching with paired teacher-output regression, whereas DMD2 removes that regression term and adds adversarial supervision [26, 25]. ADD and LADD likewise use adversarial learning to improve few-step generation quality [17, 16]. In 3D generation, FlashVDM and MDT-dist explore distillation to reduce geometry-generation sampling costs [8, 29]. Following this direction, we study trajectory compression for coarse-to-fine generation, focusing on whether accelerated models retain the teacher’s geometric response to specific inputs. FTD uses paired teacher-trajectory supervision to compress coarse geometry generation and geometric refinement separately.

## 3 Method

### 3.1 Overview

Spe3DUp accelerates a two-stage pipeline comprising coarse geometry generation and geometric refinement (Figure 3). Given an image $I$, the coarse generator produces a mesh $\mathcal{M}^{c}$ describing the object’s global structure. The refiner then combines the image and coarse geometry to recover local surface detail, producing $\mathcal{M}^{r}$. We index these stages by $k\in\{c,r\}$ and denote their conditions by

$$\mathbf{c}^{c}=I,\qquad\mathbf{c}^{r}=(I,\mathcal{M}^{c}).$$

Both generators perform conditional flow sampling in a learned geometry latent space [10]. For clean latent $\mathbf{z}^{k}$ and Gaussian noise $\bm{\epsilon}$, we use a noise-to-data time convention,

$$\mathbf{x}_{t}^{k}=(1-t)\bm{\epsilon}+t\mathbf{z}^{k},\qquad t\in[0,1].$$

The model predicts a conditional velocity field, which a numerical solver integrates to obtain the latent for geometry decoding. We use Faithful Trajectory Distillation (FTD) to compress this sampling process while retaining the teacher’s geometric response to the reference image and, for refinement, the coarse geometry. We first transfer classifier-free guidance into a single conditional branch, then train one student update to match multiple teacher updates. Efficient geometry decoding and parallel mesh simplification reduce the remaining cost of delivering the final mesh.

Figure 3: Overview of Spe3DUp. Top: the coarse-to-fine generation pipeline. Bottom: FTD and decoding acceleration.

### 3.2 Faithful Trajectory Distillation

#### Guidance distillation.

We follow guidance distillation [13] to replace the two prediction branches of CFG [5] with one conditional model. Let $\mathbf{c}_{\mathrm{null}}^{c}=\varnothing_{I}$ and $\mathbf{c}_{\mathrm{null}}^{r}=(\varnothing_{I},\mathcal{M}^{c})$, where $\varnothing_{I}$ denotes the stage’s null image embedding. The refinement null branch retains the same coarse-geometry conditioning, implemented as voxel anchors. Given noisy latent $\mathbf{x}_{t}^{k}$, the original teacher combines image-conditional and image-null velocities as

$${\bm{v}}_{\phi}^{k,\mathrm{cfg}}(\mathbf{x}_{t}^{k},t,\mathbf{c}^{k})={\bm{v}}_{\phi}^{k}(\mathbf{x}_{t}^{k},t,\mathbf{c}_{\mathrm{null}}^{k})+w^{k}\bigl({\bm{v}}_{\phi}^{k}(\mathbf{x}_{t}^{k},t,\mathbf{c}^{k})-{\bm{v}}_{\phi}^{k}(\mathbf{x}_{t}^{k},t,\mathbf{c}_{\mathrm{null}}^{k})\bigr).$$

Each sampling step therefore evaluates both branches. We initialize a conditional student from the teacher and regress the guided prediction using mean squared error:

$$\mathcal{L}_{\mathrm{cfg}}^{k}=\mathbb{E}\left[\lambda^{k}(t)\left\|{\bm{v}}_{\psi}^{k}(\mathbf{x}_{t}^{k},t,\mathbf{c}^{k})-{\bm{v}}_{\phi}^{k,\mathrm{cfg}}(\mathbf{x}_{t}^{k},t,\mathbf{c}^{k})\right\|_{2}^{2}\right].$$

Here $\lambda^{c}(t)=1$ for velocity regression and $\lambda^{r}(t)=(1-t)^{2}$, corresponding to the refinement implementation’s regression of clean-latent predictions $\hat{\mathbf{z}}=\mathbf{x}_{t}+(1-t){\bm{v}}$. The teacher remains frozen during this optimization. Once trained, the conditional model approximates the original guided prediction with one forward evaluation per sampling step. We freeze its parameters, denoted $\bar{\psi}^{k}$, and use it as the teacher for interval distillation.

#### Interval compression.

Following the multi-step-to-one-step principle of progressive distillation [15], we train one student update to approximate the teacher’s cumulative update over the same interval. For a selected interval $[a,b]$, we construct $\mathbf{x}_{a}^{k}$ from a data latent and noise using Equation 2. The appendix provides details of interval selection, teacher substeps, and the stage-specific training and inference grids. Starting at $\mathbf{x}_{0}^{k,T}=\mathbf{x}_{a}^{k}$, the frozen teacher takes Euler substeps on $a=\tau_{0}<\cdots<\tau_{m}=b$:

$$\mathbf{x}_{\ell+1}^{k,T}=\mathbf{x}_{\ell}^{k,T}+(\tau_{\ell+1}-\tau_{\ell})\,{\bm{v}}_{\bar{\psi}}^{k}(\mathbf{x}_{\ell}^{k,T},\tau_{\ell},\mathbf{c}^{k}).$$

We initialize the student from the guidance-distilled model. With the same starting latent and condition, it crosses the entire interval in one forward evaluation:

$$\mathbf{x}_{b}^{k,S}=\mathbf{x}_{a}^{k}+(b-a){\bm{v}}_{\theta}^{k}(\mathbf{x}_{a}^{k},a,\mathbf{c}^{k}).$$

The teacher endpoint directly supervises this update through mean squared error:

$$\mathcal{L}_{\mathrm{traj}}^{k}=\mathbb{E}\left[\left\|\mathbf{x}_{b}^{k,S}-\operatorname{sg}\!\left(\mathbf{x}_{m}^{k,T}\right)\right\|_{2}^{2}\right],$$

where $\operatorname{sg}$ stops gradients through the teacher. The endpoint loss trains the student to reproduce the teacher’s accumulated conditional update over the interval, with both models sharing the same starting state and conditions. For refinement, both the image and coarse geometry are identical in each teacher–student pair. This directly supervises the student’s approximation of the teacher’s input-dependent sampling response. We distill the two generators separately and cascade them at inference, with refinement conditioned on both the image and the generated coarse geometry.

### 3.3 Efficient geometry decoding

After FTD compresses sampling, latent decoding accounts for a larger fraction of inference. The decoder encodes spatial positions as queries and geometry-latent features as keys and values. Cross-attention aggregates these features, and a prediction head produces the scalar field for zero-isosurface extraction. We use FlashVDM’s hierarchical queries for coarse geometry [8] and reduce high-resolution refinement queries through field reuse and critical-region recomputation.

#### Cross-resolution field reuse.

For a fixed latent, the preceding-resolution field estimates where the surface lies. We query the neural decoder near potential surface cells and interpolate elsewhere, concentrating high-resolution evaluations on regions that may affect geometry.

#### Critical-region recomputation.

Interpolation can change local signs and connectivity. We recompute original query batches containing near-surface inconsistencies, reusing their previously selected attention keys and values. Remaining sign-changing edge endpoints and near-surface queries are then evaluated before mesh extraction. Algorithm 1 gives the field updates and stopping conditions; detection criteria are provided in the appendix.

Algorithm 1 Refinement field reuse and recomputation

1: Decoder $D$, field $P$, queries $Q$, batch map $\mathcal{B}$

2: $L_{c},L_{s}$: iteration budgets

3: $\mathit{seen}$: queried points; $\mathit{done}$: recomputed batches

4: High-resolution mesh

5: $F\leftarrow\textsc{Interpolate}(P,Q)$

6: $\mathit{seen}\leftarrow\textsc{Boundary}(P,Q)$; $\mathit{done}\leftarrow\varnothing$

7: $F[\mathit{seen}]\leftarrow D(\mathit{seen})$

8: for $k=1,\ldots,L_{c}$ do

9:   $B\leftarrow\mathcal{B}(\textsc{Critical}(F))\setminus\mathit{done}$

10:   if $B=\varnothing$ then break

11:   for all $b\in B$ do

12:    $F[b]\leftarrow D(b)$; $\mathit{seen}\leftarrow\mathit{seen}\cup b$

13:   $\mathit{done}\leftarrow\mathit{done}\cup B$

14: if $\mathcal{B}(\textsc{Critical}(F))\setminus\mathit{done}\neq\varnothing$ then

15:   for all $b\in\mathcal{B}(Q)\setminus\mathit{done}$ do

16:    $F[b]\leftarrow D(b)$; $\mathit{seen}\leftarrow\mathit{seen}\cup b$

17: for $k=1,\ldots,L_{s}$ do

18:   $S\leftarrow\textsc{Surface}(F)\setminus\mathit{seen}$

19:   if $S=\varnothing$ then break

20:   $F[S]\leftarrow D(S)$; $\mathit{seen}\leftarrow\mathit{seen}\cup S$

21: if $\textsc{Surface}(F)\setminus\mathit{seen}\neq\varnothing$ then

22:   $F[Q\setminus\mathit{seen}]\leftarrow D(Q\setminus\mathit{seen})$

23: return $\textsc{MarchingCubes}(F,0)$

### 3.4 Parallel mesh simplification

High-resolution surface extraction often produces far more triangles than the delivery budget. Serial quadric-error-metric (QEM) simplification [3] then requires many successive edge collapses. Following spatially parallel simplification [23, 1, 14], we distribute most of this work across independent regions.

We first partition the mesh into spatially contiguous regions and allocate face budgets in proportion to their input face counts. The combined regional face budget exceeds the final target, leaving a surplus for the subsequent global simplification pass. Each region then runs QEM independently with protected partition boundaries, allowing most edge collapses to proceed in parallel.

Finally, we stitch the regional outputs and perform one global QEM pass to reach the target face budget. The regional stage handles most face reduction, while the global stage resolves the remaining simplification and budget allocation on a smaller mesh.

## 4 Experiments

### 4.1 Experimental setup

We evaluate FTD on a pipeline combining Hunyuan3D-2.1 for coarse geometry generation and UltraShape for refinement [19, 6]. The main comparison includes the original Teacher pipeline, DMD, and Spe3DUp with FTD applied to both generators. Teacher uses 50 sampling steps with CFG at each stage; DMD and FTD use 10 coarse-generation steps and 5 refinement steps without runtime CFG.

We report Chamfer distance (CD), F-score at distance 0.01, and normal consistency for geometric reconstruction, together with silhouette IoU and ULIP-2 [24] for correspondence to the input image. We first compare coarse generation and complete cascades, then isolate refinement by supplying all refiners with the same teacher coarse geometry. Inference latency is measured on an NVIDIA L20 GPU. The appendix provides dataset and training details, additional metrics, and cross-cascade combinations.

### 4.2 Generation quality

Table 1: Geometry and input fidelity of coarse generation and complete cascades. G: geometry; I: input consistency. CD is multiplied by $10^{3}$; best few-step results are bold.

| Method | Steps | CD${}^{\mathrm{G}}\downarrow$ | F@.01${}^{\mathrm{G}}\uparrow$ | Normal${}^{\mathrm{G}}\uparrow$ | IoU${}^{\mathrm{I}}\uparrow$ | ULIP-2${}^{\mathrm{I}}\uparrow$ |
|---|---|---|---|---|---|---|
| Coarse generation |  |  |  |  |  |  |
| Teacher | 50 | 15.3 | 0.596 | 0.751 | 0.844 | 0.237 |
| DMD | 10 | 28.7 | 0.419 | 0.718 | 0.729 | 0.210 |
| Spe3DUp | 10 | 15.4 | 0.589 | 0.752 | 0.840 | 0.232 |
| Complete cascade (coarse/refinement steps) |  |  |  |  |  |  |
| Teacher | 50/50 | 15.7 | 0.575 | 0.737 | 0.839 | 0.233 |
| DMD | 10/5 | 29.1 | 0.413 | 0.706 | 0.725 | 0.195 |
| Spe3DUp | 10/5 | 15.2 | 0.583 | 0.742 | 0.837 | 0.232 |

Figure 4: Qualitative mesh comparison. Normal renderings of final meshes and close-ups of the boxed regions.

Figure 5: Coarse geometry comparison. Normal renderings before refinement.

#### Coarse generation.

Table 1 shows that FTD preserves reconstruction quality close to the teacher in ten coarse-generation steps. Its surface distance and F-score remain close to the teacher’s, and its normal consistency is comparable, while DMD has larger reconstruction errors. The coarse outputs in Figure 5 help explain this difference: the samurai’s protruding facial features and the car’s wheel structure are already weakened or missing in DMD before refinement begins. FTD preserves these parts more completely, providing a more faithful starting geometry for subsequent detail recovery.

#### Cascaded generation.

The advantage persists when each refiner receives its own generator’s coarse output. FTD achieves geometric reconstruction quality close to the full Teacher pipeline and exceeds DMD on all five reported measures (Table 1). The final meshes in Figure 4 show that the difference is not simply the amount of surface detail. Broken weapon barrels, incomplete wheels, and fragmented lower limbs or garments change the identity-defining parts of the object, even when other regions remain detailed. FTD retains more continuous and recognizable geometry in these regions. Comparing the coarse and refined figures shows that some of the final discrepancies originate in coarse generation and remain after refinement; the shared-coarse experiment below examines the refiner separately.

#### Input fidelity.

FTD achieves higher silhouette IoU and ULIP-2 similarity than DMD for both coarse geometry and final meshes (Table 1). The silhouette comparison in Figure 6 further shows that FTD better preserves the input object’s overall proportions, main shape, and protruding parts, reducing the shape contraction and part displacement seen in DMD outputs. Together with the part completeness visible in the qualitative results, these observations show that FTD more accurately preserves the reference object’s specific structure, rather than merely generating a detailed mesh of the same category.

This advantage is consistent with FTD’s paired trajectory supervision: the student matches teacher update endpoints under the same input conditions and starting states, directly learning the teacher’s geometric response to each input. This helps preserve correspondence to the reference image while compressing the sampling process.

### 4.3 Distillation Analysis

We feed the same teacher-generated coarse geometry and reference image to the Teacher, DMD, and FTD refiners and compare their surface-reconstruction quality and input fidelity (Table 2).

Table 2: Refinement with fixed teacher coarse geometry. G: geometry; I: input consistency. CD is multiplied by $10^{3}$; best few-step results are bold.

| Refiner | Steps | CD${}^{\mathrm{G}}\downarrow$ | F@.01${}^{\mathrm{G}}\uparrow$ | ULIP-2${}^{\mathrm{I}}\uparrow$ |
|---|---|---|---|---|
| Teacher | 50 | 15.7 | 0.575 | 0.233 |
| DMD | 5 | 15.9 | 0.572 | 0.213 |
| Spe3DUp | 5 | 15.4 | 0.580 | 0.235 |

#### Effect of coarse geometry.

With teacher coarse geometry, DMD’s Chamfer distance ($\times 10^{3}$) decreases from 29.1 in the complete cascade to 15.9, bringing its reconstruction quality substantially closer to the teacher’s (Tables 1 and 2). This indicates that structural errors in coarse generation are an important source of the final quality gap. Coarse geometry provides the spatial support for UltraShape refinement, so omissions and deviations in the initial structure affect subsequent surface recovery, consistent with the missing parts in Figure 5.

#### Refinement quality.

With the same coarse geometry, FTD still achieves lower surface distance, a higher F-score, and higher ULIP-2 similarity than DMD, indicating more accurate surface recovery while preserving correspondence to the reference image. This result is consistent with FTD’s paired trajectory supervision: the student matches teacher update endpoints under the same image, coarse geometry, and starting latent, learning the refinement process conditioned on the given input. The appendix additionally reports cross-cascade results obtained by applying the DMD refiner to FTD coarse geometry.

#### Training budget and quality.

Figure 6: Input-silhouette comparison after pose and scale alignment. Red outlines indicate the input silhouette; teal regions show the mesh projection.

The main comparisons use the primary DMD coarse and refinement checkpoints, with a combined training cost of approximately 570 A800 GPU-hours. Across both stages, FTD uses approximately 1,300 A800 GPU-hours, including guidance distillation and interval compression. For the budget study, we resume the primary DMD runs and continue training to a cumulative 1,400 GPU-hours across both stages, slightly exceeding FTD’s recorded budget. On the same test set, the extended checkpoints increase DMD’s complete-cascade Chamfer distance ($\times 10^{3}$) from 29.1 to 46.9, whereas its fixed-teacher-coarse refinement distance changes only from 15.9 to 15.8. The coarse generator also deteriorates, indicating different responses to continued training across the two stages. For this training recipe, increasing the budget does not close the complete-cascade quality gap. Detailed training costs and checkpoint quality curves are provided in the appendix.

### 4.4 End-to-end efficiency

Figure 2 shows how the computational bottleneck shifts after sampling compression. Coarse and refinement sampling become $10.0\times$ and $19.9\times$ faster, respectively, but retaining the original decoding and serial mesh processing yields only a $2.7\times$ end-to-end speedup, with geometry recovery and processing now accounting for most of the latency. Accelerating decoding and mesh simplification raises the complete-pipeline speedup to $7.7\times$ relative to the original teacher. With accelerated geometry recovery applied to both teacher and student, FTD provides a $5.9\times$ end-to-end speedup from sampling distillation.

### 4.5 Geometry-recovery acceleration

#### Decoding efficiency and geometric quality.

Accelerated decoding reduces geometry-recovery cost while keeping reconstruction error, F-scores, and normal consistency close to those of the original decoder (Figures 2 and 3).

Table 3: Geometric quality of original and accelerated decoding.

| Decoder | CD $\downarrow$ | F@.01 $\uparrow$ | F@.02 $\uparrow$ | NC $\uparrow$ | HD95 $\downarrow$ |
|---|---|---|---|---|---|
| Original | 0.0356 | 0.2621 | 0.4510 | 0.5835 | 0.1140 |
| Accelerated | 0.0356 | 0.2620 | 0.4510 | 0.5835 | 0.1140 |

Table 4: Refinement decoder configurations. Field-evaluation time is measured on A800; surface distance is the mean symmetric deviation from the reference mesh.

| Configuration | Field (s) $\downarrow$ | Surface dist. ($\times 10^{-4}$) $\downarrow$ |
|---|---|---|
| Reference | 25.6 | 0.00 |
| Operator-only | 14.1 | 0.55 |
| Field reuse | 11.1 | 6.59 |
| Recomputation | 12.3 | 1.52 |

Table 4 separates the effects of the decoding optimizations: operator optimization reduces field-evaluation time from 25.6 to 14.1 seconds, and field reuse further reduces it to 11.1 seconds while increasing surface deviation from the reference mesh. Critical-region recomputation takes 12.3 seconds, adding only 1.2 seconds over field reuse while reducing mean surface deviation by approximately 77%. These results show that field reuse provides most of the query savings, while additional evaluations in critical regions effectively correct the geometric errors it introduces. Further quality and topology analyses are provided in the appendix.

#### Parallel mesh processing.

Figure 2(b) shows that using 16 workers reduces mean mesh-simplification time from 53.2 to 7.8 seconds, a $6.8\times$ speedup. The parallel and serial outputs have a mean normal consistency of 0.973 and small surface distances, indicating that regional parallelism substantially reduces simplification time while retaining geometry close to the serial output. Further latency and geometric-deviation results are provided in the appendix.

## 5 Conclusion

Spe3DUp accelerates coarse-to-fine 3D generation by folding guidance and matching teacher interval endpoints. Combined with efficient decoding and parallel QEM simplification, it achieves $18.88\times$ DiT and $5.87\times$ end-to-end acceleration with matched decoding and postprocessing. Coarse, fixed-coarse refinement, and complete-cascade evaluations show that FTD retains geometric quality and input correspondence close to the teacher. Cross-resolution field reuse and critical-region recomputation reduce reconstruction cost, while parallel simplification accelerates delivery of the final mesh.
