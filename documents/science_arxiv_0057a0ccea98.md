---
url: https://arxiv.org/abs/2611.22551v1
published: 2026-11-17T10:42:24+00:00
source: arxiv
domain: science
license: CC-BY-4.0
---

# Fast Training-Free Low-Light Video Enhancement with a Frozen Image Diffusion Prior

Pretrained image diffusion models can enhance low-light video without low-light training data and without retraining for a new camera. ZVRD, the only published training-free method for low-light video, is too slow to use: our implementation needs over a minute per $256{\times}256$ frame. We present a causal, training-free pipeline that adds two temporal components to a frozen MR. Illuminate image prior. Temporal input fusion recursively averages motion-compensated low-light frames before diffusion inversion. Late-start offset propagation runs the full sampling trajectory only on key frames. Each non-key frame inverts the low-noise part of its own trajectory and adds an enhancement offset warped from the latest key frame. At ZVRD’s own resolution the pipeline is $261\times$ faster than ZVRD and scores better on all five metrics we report. On 13 held-out SDSD clips at $1280{\times}720$, it improves on framewise eight-step processing by 0.55 dB in PSNR and 0.034 in LPIPS and halves the warping error, in 10% less time. Measurements inside the model show why, and a linear-Gaussian model of inversion explains them. Fusion removes frame-to-frame noise before inversion amplifies it. A flow error perturbs the transported offset ten times less than it perturbs a transported state. The perceptual gain does not transfer to low resolution: at $346{\times}260$, LPIPS is worse by 0.028. At 0.65 frames per second, the pipeline is an offline method.

Figure 1: Training-free low-light video enhancement at a usable speed. Left: a low-light SDSD frame, shown without brightening, and our enhancement. Right, top: the boxed region from the input, ZVRD (our implementation), our pipeline, and the reference; ZVRD leaves visible noise and color blotches. Right, bottom: seconds per frame on one NVIDIA L40 (log scale). At $256{\times}256$ the times are those of Tab. 1, where our pipeline is $261\times$ faster than ZVRD. At $1280{\times}720$, ZVRD tiles each frame and was timed on this clip only; AGLLDiff and our pipeline are averages over SDSD clips, and the gap to ZVRD is about $1{,}600\times$. The clip is one of the design clips of Sec. 4.1.

## 1 Introduction

Low-light video enhancement must improve visibility, keep detail, and avoid distracting changes between frames. Learned video enhancers do this after training on low-light video [40, 9, 26]. Such data are expensive to capture, and supporting a new camera or condition can call for new data and retraining. Pretrained image diffusion models offer another route. MR. Illuminate [5], hereafter MR, enhances a low-light image with a frozen latent diffusion model through inversion, attention injection, and decoding, with no training or test-time optimization.

Extending such priors to video has been costly. To our knowledge, ZVRD [2] is the only published training-free method for low-light video enhancement. It adds temporal attention, temporal guidance, and noise sharing to a pretrained image diffusion model, samples with 950 steps, and optimizes enhancement parameters at test time. ZVRD has no public code. Our implementation takes 90.8 s per frame at the published $256{\times}256$ geometry on one NVIDIA L40 (Tab. 1), and about 2,450 s at $1280{\times}720$, where each frame is tiled into 50 patches (Fig. 1). Its temporal components also do not make it stable: at matched resolution its flicker is $2.7\times$ and its LPIPS almost twice that of framewise MR with eight steps, and it leaves visible noise and color blotches (Tabs. 1 and 1).

We ask what a practical training-free diffusion pipeline for low-light video requires. The starting point is simple: framewise MR with eight sampling steps is already $239\times$ faster than ZVRD at matched resolution and scores better on every metric (Sec. 5.1). Two observations then guide the temporal design.

First, sensor noise is the dominant per-frame degradation in low-light video. MR inverts each frame into its diffusion state, so each frame’s noise realization enters its inversion latent, its attention features, and its decoder skips. We therefore apply a classical remedy, motion-compensated recursive temporal filtering [6], to the input of the diffusion model.

Second, the enhancement that a full diffusion trajectory applies changes slowly between adjacent frames, while the trajectory is expensive. SDEdit [32] starts denoising from an intermediate noise level; we use this idea across frames. A key frame runs the full trajectory and records how far its denoised state at an intermediate time departs from its own inversion at that time. Each non-key frame inverts only to that time, adds the warped departure, and denoises from there with its own encoding, attention features, and decoder skips.

The two components are complementary: alone, late-start propagation raises warping error and input fusion adds time; together they are faster and better than framewise processing (Tab. 3). Our contributions are:

- A causal, training-free pipeline for low-light video that needs no training data, retraining, or test-time optimization. At ZVRD’s own $256{\times}256$ resolution it is $261\times$ faster than ZVRD and better on all five metrics we report (Sec. 5.1).

- Two temporal components for a frozen diffusion prior: *temporal input fusion*, which filters sensor noise before inversion, and *late-start offset propagation*, which starts non-key frames from an intermediate time with a transported offset. On held-out $1280{\times}720$ clips they improve peak signal-to-noise ratio (PSNR), learned perceptual image patch similarity (LPIPS), and warping error over framewise processing in 10% less time, and the gain holds over 300-frame sequences (Secs. 5.2 and 5.6).

- An analysis of why the components work together, with measurements inside the model and a linear-Gaussian model of inversion, and of where they fail: the perceptual gain is lost at low resolution (Secs. 5.4 and 5.6).

## 2 Related Work

#### Low-light enhancement and training data.

Low-light image enhancement ranges from Retinex-based estimation without learning [12] to models trained on paired images [42, 45, 1], on unpaired images [17], or without references but still on low-light data [11, 30]. Low-light video enhancement has mostly followed the learned route, with paired videos from dedicated rigs [16, 4, 40], synthesized from images [47], or collected in larger benchmarks [9, 26]. Zero-TIG [24] needs no paired references but trains its network on the BVI-RLV video dataset. ReDDiT [23] distills a diffusion enhancer into a few-step student trained on LOLv2 pairs. Among training-free image methods, MR [5] is our backbone, FourierDiff [29] embeds Fourier priors in a pretrained diffusion model, and AGLLDiff [27] guides sampling with attribute gradients at inference. Image enhancers applied frame by frame are unstable over time: on held-out SDSD clips the three ReDDiT models have $3.8$–$4.8\times$ our warping error (Tab. 2). Zero-TIG’s flow feedback helps, but its warping error is still twice ours and its LPIPS higher. AGLLDiff’s guidance gradients cost 67 s per $1280{\times}720$ frame, and it has the lowest PSNR and highest LPIPS of all methods we ran.

#### Training-free diffusion video restoration and editing.

Zero-shot restoration with diffusion priors solves inverse problems with known degradation operators [19, 35, 8]. ZVRD [2] extends it to video with temporal attention, temporal guidance, and noise sharing, and its follow-up adds video diffusion models [3]. Zero-shot video generation and editing methods share attention or features across frames [20, 43]. TokenFlow [10] propagates diffusion features along inter-frame correspondences, FRESCO [44] adds intra-frame correspondence and feature optimization, RAVE [18] shuffles frames between grids during denoising, and DiffIR2VR-Zero [46] adapts restoration diffusion models to video with latent warping and token merging. These methods carry attention features or latent states from frame to frame. For low-light enhancement, a baseline in this spirit, which warps the key frame’s inversion state and attention bank to the other frames, is slower than framewise MR and worse on every metric (Tab. 2): the transported state carries the key frame’s noise. Late-start propagation differs in what it transports: one latent offset at an intermediate time, added to the current frame’s own partial inversion, while attention features always come from the current frame.

#### Diffusion acceleration and feature reuse.

Denoising diffusion models [14] originally needed hundreds of sampling steps; DDIM [36] and higher-order solvers [28] trade steps against quality. Fewer steps alone leave each frame’s noise in place: with 8, 15, or 25 steps, framewise MR has $1.9$–$2.4\times$ our warping error (Tab. 2). Deterministic DDIM inversion maps an image to a noise latent; editing methods refine it [33] or inject features captured during it [39], as MR does. SDEdit [32] starts generation from an intermediate noise level. Late-start propagation is closest to it, but its starting state combines the frame’s own inversion with an offset from a key frame. DeepCache [31] and Clockwork Diffusion [13] reuse U-Net features across the steps of one image and are complementary to reuse across frames.

#### Temporal filtering of noisy video.

Motion-compensated recursive filtering averages each frame with the motion-compensated previous output and lowers the weight where compensation fails [6]. Learned video denoisers [37] require training. We apply the classical filter to the input of a training-free diffusion prior.

Figure 2: Pipeline overview on real SDSD frames (low-light images shown with a display gain). (a) Temporal input fusion averages the current frame $x_{i}$ with the flow-warped previous fused input, using a per-pixel weight $w_{i}$ (dark: flow unreliable or content changed). (b) A key frame (orange) runs the full trajectory and stores the latent offset $\Delta_{k}$ at time $t_{s}$; a non-key frame (purple) inverts only to $t_{s}$, adds the warped offset, and denoises from there. Trajectory thumbnails are illustrative, and $\Delta_{k}$ is drawn in image space for display. (c) A causal exposure gain gives the output. Key frames cost 30 U-Net evaluations and non-key frames 10.

## 3 Method

### 3.1 Setting and overview

Let $x_{i}$ be the $i$-th low-light RGB frame, $y_{i}$ its enhanced output, and $\tilde{y}_{i}$ the output after exposure calibration. Inference is causal: it uses $x_{0},\dots,x_{i}$ and never a future frame or a normal-light reference. By *training-free* we mean that no network weight is trained or fine-tuned for low-light enhancement, no low-light training data are collected, and no gradient-based optimization runs at test time. The pipeline has a small number of hand-set constants; Sec. 4.1 states which clips were used to choose them.

Figure 2 shows the four parts: a frozen MR backbone, temporal input fusion, late-start offset propagation, and a causal exposure gain.

### 3.2 Framewise MR backbone

Each frame is encoded by the variational autoencoder (VAE) of Stable Diffusion v1.5 [34]; its encoder skip features are kept for decoding. Deterministic inversion with denoising diffusion implicit models (DDIM) [36] maps the latent towards noise with the denoising U-Net and records, at each inversion time, the self-attention outputs of the nine up-block layers. We call this record the attention bank. The inversion endpoint is normalized to the channel statistics of a fixed Gaussian noise sample by adaptive instance normalization (AdaIN) [15]. Denoising then injects the attention bank, and the final latent is decoded with the frame’s own skips [5].

A schedule is a set of diffusion times used for inversion and, reversed, for denoising. MR’s default schedule, A25, has 25 times and costs 50 U-Net evaluations per frame. We use two shorter framewise schedules as controls: E15 with $\mathcal{T}_{15}=\{1,67,133,\dots,925\}$ (30 evaluations) and E8 with $\mathcal{T}_{8}=\{1,126,\dots,876\}$ (16 evaluations). We write NFE for the number of network evaluations per frame. Implementation constants are in Supp. Sec. 8.

### 3.3 Temporal input fusion

The model input $f_{i}$ is a causal recursive average of the low-light frames, with $f_{0}=x_{0}$ and

$$\displaystyle f_{i} \displaystyle=(1-w_{i})\odot x_{i}+w_{i}\odot\hat{f}_{i},$$

$$\displaystyle\hat{f}_{i} \displaystyle=W_{i-1\to i}(f_{i-1}).$$

Here $W_{i-1\to i}$ is a backward bilinear warp along Farnebäck flow [7] between $x_{i-1}$ and $x_{i}$, so $\hat{f}_{i}$ is the motion-compensated history. Let $R_{i}\in\{0,1\}$ mark pixels that pass a forward-backward consistency check. The per-pixel weight is

$$\displaystyle w_{i} \displaystyle=w_{\max}\,R_{i}\,\exp\!\Bigl(-\bigl(d_{i}/(2\hat{\sigma}_{i}+10^{-3})\bigr)^{2}\Bigr),$$

$$\displaystyle d_{i} \displaystyle=\bigl|\,G_{2}*\bigl(Y(x_{i})-Y(\hat{f}_{i})\bigr)\bigr|,$$

where $Y$ is the Rec. 709 luma of sRGB values in $[0,1]$, $G_{s}$ is a Gaussian blur with standard deviation $s$ pixels, and $\hat{\sigma}_{i}=1.4826\,\mathrm{median}\,|Y(x_{i})-G_{1.5}*Y(x_{i})|$ is a robust high-frequency scale of the frame. The exponential term lowers the weight where the warped history disagrees with the current frame; at a difference of twice this scale the weight has fallen to $w_{\max}/e$. We use $w_{\max}=0.8$, an effective memory of about five frames. Fusion changes only the input of the diffusion model; calibration and evaluation use the original $x_{i}$.

### 3.4 Late-start offset propagation

Frames with $i\equiv 0\pmod{K}$, $K=10$, are key frames. A key frame runs the full E15 trajectory on its fused input, up to the endpoint $T=925$, and records two latents at an intermediate time $t_{s}=265$: the inversion latent $z^{\mathrm{inv}}_{k}(t_{s})$ and the denoising latent $z^{\mathrm{den}}_{k}(t_{s})$. Their difference

$$\Delta_{k}=z^{\mathrm{den}}_{k}(t_{s})-z^{\mathrm{inv}}_{k}(t_{s})$$

is the enhancement that the full trajectory has applied by the time it returns to $t_{s}$. We store $\Delta_{k}$, its per-channel spatial mean $\bar{\Delta}_{k}$, and the key frame’s fused input.

A non-key frame $i$ encodes its fused input and inverts only over $\mathcal{T}_{s}=\{t\in\mathcal{T}_{15}:t\leq t_{s}\}=\{1,67,133,199,265\}$, recording its own attention bank. Flow from the key frame’s fused input to the current one is resized to the latent grid; $W_{k\to i}$ is bilinear sampling on this grid, and $M_{i}=1$ marks latent locations with reliable flow over at least 99.9% of their image footprint. The starting state is

$$\displaystyle z_{i}(t_{s})=z^{\mathrm{inv}}_{i}(t_{s}) \displaystyle+M_{i}\odot W_{k\to i}(\Delta_{k})$$

$$\displaystyle+(1-M_{i})\odot\bar{\Delta}_{k}.$$

Denoising runs over $\mathcal{T}_{s}$ in reverse with the frame’s own attention bank, without AdaIN, and the result is decoded with the frame’s own skips.

Only one latent offset is transported per key interval. Attention features and enhanced images are never transported, and the offset is replaced at the next key frame, so errors do not accumulate. A non-key frame costs 10 U-Net evaluations and a key frame 30. A sequence of $N$ frames therefore needs $10+20\lceil N/K\rceil/N$ evaluations per frame on average: 12 for $N=30$ or $300$, against 16 for E8 and 30 for E15.

### 3.5 Exposure calibration

A causal post-process corrects global brightness with one scalar gain $2^{e_{i}}$ applied to linear RGB. Let $\mu_{x}$ and $\mu_{y}$ be the mean luminances of $x_{i}$ and $y_{i}$, and $q_{c}$ the 0.995 luminance quantile of $x_{i}$. The requested correction is

$$r_{i}=\tfrac{1}{2}\log_{2}\frac{0.9\,\mu_{x}/q_{c}}{\mu_{y}},$$

clipped to $[-0.5,0.5]$ exposure values. A guard cancels a brightening request when the 0.999 quantile would no longer call for it, and the gain is smoothed over time as $e_{i}=0.8\,e_{i-1}+0.2\,\hat{e}_{i}$, where $\hat{e}_{i}$ is the guarded request (Supp. Sec. 9). The calibrator never sees a reference. It is applied identically to every MR configuration in this paper, and we do not claim it as a contribution.

## 4 Experimental Setup

### 4.1 Data and splits

#### SDSD.

SDSD [40] provides paired low- and normal-light videos of dynamic scenes. We use its 25 test scenes (12 indoor, 13 outdoor), the first 30 frames of each, resized from $1920{\times}1080$ to $1280{\times}720$. We split them into 12 *design* clips and 13 *held-out* clips (Supp. Tab. 5). The settings of the two temporal components were chosen on the design clips only: $w_{\max}$ and $t_{s}$ each from two candidate values, and $K$ from $\{5,10,20\}$ for the state-reuse baseline of Sec. 4.2. The gate constants of Eqs. 3 and 4 were set by hand and not varied. All SDSD results at $1280{\times}720$ are reported on the held-out clips. The E8 schedule and the calibration constants were also set on SDSD: the calibration used six of the held-out clips, and E8 was chosen from framewise measurements on the SDSD test scenes. We therefore also report the seven held-out clips that informed neither the temporal components nor the calibration.

#### SDE.

The independent dataset is the RGB part of SDE [25]: the first 30 frames of its 15 test scenes at the native $346{\times}260$, without events. No setting was chosen on SDE. Our full-frame RGB protocol is not comparable with published event-guided results.

#### Long sequences and stress tests.

The long-sequence set contains the first 300 frames of four outdoor SDSD scenes that are outside both splits. Two stress sets reuse these windows, subsampled with stride 2 and 4 (30 frames each), to simulate faster motion. A third joins the first five frames of one held-out clip to the first 25 frames of another, six times, so that a scene cut falls inside a key interval.

We did not evaluate on DID [9], which we could not obtain, or on BVI-RLV [26], Zero-TIG’s training set.

### 4.2 Compared methods

The only training-free method for low-light video is ZVRD, which we compare at its own resolution (Sec. 5.1). At $1280{\times}720$ the training-free baselines are AGLLDiff [27], run framewise, and MR with its default A25 schedule and with E15 and E8. We add a *state-reuse* baseline on the same backbone, in the spirit of feature propagation [10]: non-key frames warp the key frame’s inversion endpoint and attention bank and run all 15 denoising steps (16.5 NFE). Zero-TIG [24] and ReDDiT with 2, 4, and 8 steps [23] use low-light training data; we run their public checkpoints as references. DiffIR2VR-Zero, TokenFlow, and VISION-XL [46, 10, 21] have no low-light configuration, and adapting them to MR’s backbone would be a new method, so we do not include them. We did not run FourierDiff [29]; AGLLDiff represents guided training-free image diffusion.

### 4.3 Metrics and timing

We report peak signal-to-noise ratio (PSNR) on full RGB, the structural similarity index (SSIM) [41], and the learned perceptual image patch similarity (LPIPS) [48] with AlexNet. No reference-derived brightness correction enters any score. The two temporal metrics use Farnebäck flow estimated on the normal-light references, with one validity mask shared by all methods. *Warping error* [22] is the mean absolute RGB difference between the current output and the warped previous output. *Flicker* is the mean absolute frame-to-frame change, along the reference flow, of the log-luminance ratio between output and reference, so brightness changes that the reference also shows are not counted.

Clips are weighted equally. For a difference between two methods we give a 95% interval from a paired bootstrap over clips (10,000 draws); on sets of four or six sequences the intervals are indicative only. All tables share one format: bold marks the best value among training-free methods, and ^(∘) marks a value whose difference from our pipeline has an interval that includes zero.

Times are seconds per frame on one NVIDIA L40 with batch size one, from image decoding to the final output, including flow, fusion, and calibration. Where we state that a time is relative to E8 in the same process, E8 was re-timed in the process that timed the method; all other times are separate single runs.

## 5 Results

### 5.1 Comparison with ZVRD at its own resolution

| Method | PSNR$\uparrow$ | SSIM$\uparrow$ | LPIPS$\downarrow$ | Warp$\downarrow$ | Flicker$\downarrow$ | NFE | s/frame$\downarrow$ | Speedup |
|---|---|---|---|---|---|---|---|---|
| ZVRD [2] (our impl.) | 15.81^(∘) | 0.512 | 0.312 | 1.51 | 0.280 | 950 | 90.78 | 1$\times$ |
| MR E15 | 19.08^(∘) | 0.681^(∘) | 0.156 | 1.00 | 0.107 | 30 | 0.67 | 135$\times$ |
| MR E8 | 18.91^(∘) | 0.672 | 0.163 | 0.94 | 0.103 | 16 | 0.38 | 239$\times$ |
| Ours | 19.18 | 0.688 | 0.178 | 0.51 | 0.087 | 12 | 0.35 | 261$\times$ |

Table 1: Comparison with ZVRD at $256{\times}256$, six SDSD clips of 30 frames, all methods training-free. MR E15 and MR E8 are framewise MR with 15 and 8 sampling steps. Warp is warping error in units of $10^{-2}$; NFE is the number of network evaluations per frame; s/frame is measured on one NVIDIA L40. Speedup is the geometric mean over clips of the time ratio to ZVRD. Bold: best in column. ^(∘): the 95% paired-bootstrap interval of the difference from our pipeline includes zero. The six clips are design clips (Sec. 4.1); no setting was chosen at this resolution.

At $1280{\times}720$ ZVRD’s cost is dominated by tiling, so we compare at its published $256{\times}256$ geometry. Six SDSD clips are center-cropped and resized to $256{\times}256$. ZVRD runs with its 950-step configuration and RAFT flow [38] (Supp. Sec. 10).

Table 1 shows that framewise E8 already scores better than ZVRD on all five metrics, at $239\times$ lower cost. Our pipeline is $261\times$ faster than ZVRD and also better on all five metrics; it is better in PSNR and in LPIPS on five of the six clips, and the PSNR interval includes zero. Compared with E8, the pipeline lowers warping error by 46% and flicker by 16% at this resolution, but its LPIPS is worse by 0.015. Section 5.6 analyzes this loss.

### 5.2 Held-out SDSD clips at $1280{\times}720$

| Method | Low-light training data | PSNR$\uparrow$ | SSIM$\uparrow$ | LPIPS$\downarrow$ | Warp$\downarrow$ | Flicker$\downarrow$ | NFE | s/frame$\downarrow$ |
|---|---|---|---|---|---|---|---|---|
| ReDDiT-2 [23] | LOLv2 pairs | 17.25^(∘) | 0.617 | 0.286 | 1.99 | 0.166 | 2 | 0.47 |
| ReDDiT-4 [23] | LOLv2 pairs | 18.04^(∘) | 0.582 | 0.302 | 2.48 | 0.184 | 4 | 0.87 |
| ReDDiT-8 [23] | LOLv2 pairs | 18.51^(∘) | 0.609 | 0.295 | 2.33 | 0.187 | 8 | 1.67 |
| Zero-TIG [24] | BVI-RLV videos | 19.09^(∘) | 0.739 | 0.296 | 1.10 | 0.131 | n/a | 0.12 |
| AGLLDiff [27] | none | 13.35 | 0.589 | 0.378 | 1.39 | 0.134 | 49.9 | 67.45 |
| MR A25 [5] | none | 17.47 | 0.672 | 0.233^(∘) | 1.23 | 0.136 | 50 | 3.81 |
| MR E15 | none | 17.35 | 0.673 | 0.235^(∘) | 1.15 | 0.132 | 30 | 2.62 |
| MR E8 | none | 17.21 | 0.674 | 0.252 | 1.01 | 0.126 | 16 | 1.70 |
| MR state reuse | none | 16.99 | 0.665 | 0.281 | 1.21 | 0.137 | 16.5 | 1.87 |
| Ours | none | 17.76 | 0.710 | 0.218 | 0.52 | 0.109 | 12 | 1.52 |

Table 2: Held-out SDSD clips, 13 clips of 30 frames at $1280{\times}720$. The first four rows use low-light training data and are references; they are not ranked. MR A25, E15, and E8 are framewise MR with 25, 15, and 8 sampling steps; MR state reuse warps the key frame’s inversion state to the other frames (Sec. 4.2). Warp is warping error in units of $10^{-2}$. NFE is the number of network evaluations per frame, averaged over frames (Zero-TIG is not a diffusion model). Bold: best among training-free methods. ^(∘): the 95% paired-bootstrap interval of the difference from our pipeline includes zero. All MR rows and ours include the exposure calibration of Sec. 3.5; the external methods run as released. Times are single runs on one NVIDIA L40 and indicate magnitude only, except that E8 was timed in the same process as our pipeline. The E15 run does not skip replaced attention layers; with the skip E15 takes 2.44 s (Supp. Tab. 6).

Figure 3: Qualitative comparison on frame 15, a non-key frame, of the held-out indoor and outdoor clips whose LPIPS change relative to E8 is the median of their group. Inputs are shown without brightening; insets enlarge the most textured window of the reference (yellow box). $\dagger$ marks methods that require training. Our pipeline shows less residual grain than framewise MR E8 on the shelves and walls; the trained references render brighter images with higher contrast.

#### Against framewise processing.

On the 13 held-out clips (Tab. 2), the pipeline improves on E8 by 0.55 dB in PSNR (95% interval 0.27–0.79) and by 0.034 in LPIPS (0.018–0.050). It lowers warping error by 49% and flicker by 14%, and takes $0.90\times$ the time of E8 run in the same process. PSNR is higher on 11 clips, LPIPS lower on 12, and both temporal metrics are lower on all 13. On the seven clips that informed neither the temporal components nor the calibration, the LPIPS gain (0.027, interval 0.016–0.039) and the temporal gains hold on every clip; the PSNR gain is 0.38 dB and its interval includes zero.

Longer schedules do not close the gap. Against E15 and against MR’s default A25, the pipeline gains 0.41 and 0.30 dB in PSNR and lowers warping error by 55% and 58%, in roughly 60% and 40% of their time. Its LPIPS is lower than theirs by 0.017 and 0.015, but these two differences are within the bootstrap interval.

#### Against other methods.

Among training-free methods the pipeline is best on all five metrics. The trained Zero-TIG has higher PSNR, by 1.33 dB, although this interval narrowly includes zero; it also has higher SSIM and is about $12\times$ faster. Our pipeline has lower LPIPS, warping error, and flicker than Zero-TIG on all 13 clips.

Calibration matters for these PSNR comparisons. It accounts for 1.52 dB of the pipeline’s PSNR (Tab. 3), and the external models have no comparable step. Without calibration the pipeline’s PSNR (16.24 dB) is below that of ReDDiT and Zero-TIG, while its LPIPS (0.228) remains lower than that of every external method and of calibrated E8. The perceptual and temporal gains thus do not depend on calibration; the PSNR ranking against external methods does. Figure 3 shows the lower residual grain on typical frames.

### 5.3 Ablation

| $w_{\max}$ | Trajectory | Calib. | PSNR$\uparrow$ | SSIM$\uparrow$ | LPIPS$\downarrow$ | Warp$\downarrow$ | Flicker$\downarrow$ | Time$\downarrow$ |
|---|---|---|---|---|---|---|---|---|
| – | E8 | yes | 17.21 | 0.674 | 0.252 | 1.01 | 0.126 | 1.00 |
| – | E15 | yes | 17.35 | 0.673 | 0.235^(∘) | 1.15 | 0.132 | 1.45^(‡) |
| 0.8 | E8 | yes | 17.49^(∘) | 0.707^(∘) | 0.228 | 0.50 | 0.109 | 1.03 |
| 0.8 | E15 | yes | 17.71^(∘) | 0.710^(∘) | 0.213 | 0.54 | 0.110 | 1.49^(∗) |
| – | late start, offset | yes | 17.34 | 0.673 | 0.235^(∘) | 1.12 | 0.131 | 0.87 |
| 0.8 | late start, key state | yes | 17.57 | 0.696 | 0.249 | 0.56 | 0.112 | 0.91^(∗) |
| 0.5 | late start, offset | yes | 17.56 | 0.698 | 0.206 | 0.69 | 0.114 | 0.90 |
| 0.8 | late start, offset | no | 16.24 | 0.674 | 0.228 | 0.57 | 0.109 | 0.89 |
| 0.8 | late start, offset (ours) | yes | 17.76 | 0.710 | 0.218 | 0.52 | 0.109 | 0.90 |

Table 3: Ablation on the 13 held-out clips at $1280{\times}720$. $w_{\max}$: fusion ceiling (– means no fusion). “Key state” starts non-key frames from the warped key-frame state instead of Eq. 6. E8 and E15 are framewise schedules with 8 and 15 steps; late start is Sec. 3.4. Calib.: with exposure calibration. Warp is in units of $10^{-2}$. Time is relative to E8 timed in the same process, except ^(∗), a ratio of separate single runs, and ^(‡), from the repeated timing of Supp. Tab. 6. Bold: best in column. ^(∘): the 95% paired-bootstrap interval of the difference from our pipeline (last row) includes zero.

Figure 4: Temporal behavior. (a) Temporal residual $|y_{i}-W(y_{i-1})|$ on a held-out clip, warped with the reference flow, at a non-key transition (top) and at the first key-frame refresh (bottom), for E8, late start without fusion, our pipeline, and the reference; numbers are mean residuals in units of $10^{-2}$. (b) Warping error per frame index, averaged over the 13 held-out clips, for E8, each component alone, and our pipeline; dotted lines mark key frames. (c) LPIPS of our pipeline minus E8 per frame index on the six scene-cut sequences (solid) and on the same frames without a cut (dashed); the red line marks the cut.

#### Each component alone fails one requirement.

Table 3 shows that fusion alone improves every quality metric but is slower than E8 ($1.03\times$). Late-start propagation alone is faster ($0.87\times$) but raises warping error by 11%, on 12 of the 13 clips. Combined, they are faster than E8 and better on every metric.

#### Late start is an accelerator.

Fusion on the full E15 trajectory is the quality reference for our pipeline. The pipeline matches its PSNR (the difference of 0.05 dB is within the interval) and loses 0.005 in LPIPS, in 61% of its time.

#### The transported quantity must be the offset.

If non-key frames start from the warped key-frame state $z^{\mathrm{den}}_{k}(t_{s})$, the LPIPS gain over E8 disappears (0.003, within the interval) at the same cost. Our pipeline has lower LPIPS than this variant on all 13 clips, by 0.031. Section 5.4 explains why.

#### Fusion weight.

A lower ceiling, $w_{\max}=0.5$, gives the best LPIPS in Tab. 3 but keeps less of the temporal gain: warping error falls by 31% relative to E8 instead of 49%, and PSNR rises by 0.35 dB instead of 0.55.

#### Where the temporal gain occurs.

Figure 4b shows warping error per frame. On non-key transitions it is about half that of E8 ($0.49$ against $1.01$, in units of $10^{-2}$). At key-frame refreshes it jumps. At the first refresh, frame 10, it exceeds E8 ($1.23$ against $0.99$, on 10 of the 13 clips); at the second it stays below ($0.70$ against $1.04$). We attribute this to start-up: the first key frame is unfused, $f_{0}=x_{0}$, so the fused key frame at frame 10 changes the appearance most (Fig. 4a).

### 5.4 Why the components work together

Two measurements inside the model, made on the six design clips of Tab. 1 at $1280{\times}720$, explain the ablation (Supp. Sec. 14).

#### Inversion amplifies frame-to-frame noise.

We define the relative temporal variation (RTV) of an internal state as the mean squared difference between the state and its flow-warped predecessor, divided by the state’s spatial variance. For raw inputs, RTV grows along inversion from 0.48 at the VAE latent to 1.09 at the endpoint. Fusion removes 52–81% of it in every latent, attention-bank, and VAE-skip state we measured, on all six clips (Supp. Tab. 9).

#### The offset tolerates flow errors.

A flow error of one latent pixel, eight image pixels, changes the transported offset by 0.10 in root mean square (RMS) and a transported state by 1.06. Where flow is reliable, starting from the state differs from Eq. 6 by exactly the content mismatch $c_{i}=W_{k\to i}(z^{\mathrm{inv}}_{k}(t_{s}))-z^{\mathrm{inv}}_{i}(t_{s})$. This mismatch grows with the distance to the key frame, as does the LPIPS gap between the two variants, from 0.023 to 0.060 (Supp. Tab. 10).

#### A linear-Gaussian model.

Both effects follow from a simple model (Supp. Sec. 15). Assume the latent prior is Gaussian with variance $\lambda_{k}$ along direction $k$. The ordinary differential equation that DDIM discretizes then multiplies direction $k$ by

$$g_{k}(t)=\sqrt{\bar{\alpha}_{t}+\sigma_{t}^{2}/\lambda_{k}}\,,$$

where $\bar{\alpha}_{t}$ is the cumulative signal coefficient at time $t$ and $\sigma_{t}^{2}=1-\bar{\alpha}_{t}$. Coarse, high-variance content is scaled by about $\sqrt{\bar{\alpha}_{t}}$, whereas low-variance directions, where per-frame noise lives, are raised to the noise level. This is the amplification; fusion removes the noise before it happens. The enhancement enters as AdaIN at the endpoint $T$. Carried back to $t_{s}$, Eq. 8 amplifies a constant shift 7.7 times but the finest scales only 0.6 times. Indeed 97% of the offset’s energy lies in its channel means, which no flow error can move.

On the same clips, from the two ends of inversion alone, the model predicts the variance, temporal energy, and band power of all 14 interior inversion states with median errors of 2.3–2.4%. The offset’s channel means are 6.75 times AdaIN’s shift, below the predicted bound of 7.73.

### 5.5 Runtime

On the six design clips of Tab. 1 at $1280{\times}720$, timed in three processes with rotated method order, the pipeline takes 1.54 s per frame, against 1.69 s for E8 and 2.44 s for E15 (Supp. Tab. 6). Key frames take 2.47 s. A non-key frame needs only 10 U-Net evaluations but still 1.43 s, of which VAE encoding and decoding take about 0.68 s.

### 5.6 Transfer, long sequences, and stress tests

| Set | Method | PSNR$\uparrow$ | SSIM$\uparrow$ | LPIPS$\downarrow$ | Warp$\downarrow$ | Flicker$\downarrow$ |
|---|---|---|---|---|---|---|
| SDE | MR E15 | 16.44 | 0.530^(∘) | 0.353 | 2.52 | 0.202 |
|  | MR E8 | 15.98 | 0.537^(∘) | 0.344 | 2.27 | 0.185 |
|  | MR state reuse | 14.85 | 0.481 | 0.416 | 3.76 | 0.278 |
|  | Fusion only | 16.01 | 0.537^(∘) | 0.371^(∘) | 1.50 | 0.153 |
|  | Late start only | 16.55 | 0.536^(∘) | 0.351 | 2.46 | 0.199 |
|  | Ours, $w_{\max}{=}0.5$ | 16.61^(∘) | 0.541^(∘) | 0.353 | 2.14 | 0.188 |
|  | Ours | 16.61 | 0.537 | 0.372 | 1.61 | 0.160 |
| Long | MR E15 | 16.11 | 0.484 | 0.347^(∘) | 1.32 | 0.167 |
|  | MR E8 | 15.82 | 0.480 | 0.390 | 1.13 | 0.161 |
|  | MR state reuse | 15.82 | 0.480 | 0.398 | 1.25 | 0.169 |
|  | Ours | 16.53 | 0.530 | 0.348 | 0.58 | 0.145 |
| Stride 2 | MR E8 | 15.52 | 0.483 | 0.384 | 1.24 | 0.172 |
|  | Ours | 16.29 | 0.534 | 0.354 | 0.71 | 0.158 |
| Stride 4 | MR E8 | 15.59 | 0.479 | 0.385^(∘) | 1.40 | 0.192 |
|  | Ours | 16.36 | 0.528 | 0.369 | 0.91 | 0.180 |
| Scene cut | MR E8 | 17.33 | 0.693 | 0.254 | 1.56 | 0.143 |
|  | Ours | 17.83 | 0.726 | 0.223 | 1.13 | 0.130 |

Table 4: Transfer and stress tests. SDE: 15 scenes of 30 frames at $346{\times}260$. Long: 300 frames at $1280{\times}720$. Stride 2 and 4: the long windows subsampled, 30 frames each. Long: four SDSD scenes outside the design and held-out splits. Scene cut: six sequences built from held-out clips, with a cut between frames 4 and 5; temporal metrics include the cut transition. All rows include exposure calibration. Fusion only: $w_{\max}=0.8$ on E8. Late start only: Sec. 3.4 without fusion. MR state reuse: Sec. 4.2. Warp is in units of $10^{-2}$. Bold: best in column within each set. ^(∘): the 95% paired-bootstrap interval of the difference from our pipeline includes zero.

#### Low resolution.

The perceptual gain does not transfer to SDE (Tab. 4). The pipeline raises PSNR by 0.63 dB (interval 0.43–0.83; on 14 of 15 scenes) and lowers warping error by 29% and flicker by 13%. Its LPIPS, however, is worse than that of E8 by 0.028 (0.015–0.042), on 13 of 15 scenes. The single-component rows place most of the loss in fusion: fusion alone costs 0.027 and late start alone 0.007. The same holds at $256{\times}256$, where fusion alone costs 0.022 (Supp. Tab. 7). The fusion gate does not respond to resolution: the mean applied weight stays between 0.71 and 0.77 on every set (Supp. Tab. 8). Yet a $256{\times}256$ input carries about half as much frame-to-frame variation as a $1280{\times}720$ one (RTV 0.005 against 0.011), so the same averaging plausibly removes more detail relative to noise. Lowering the ceiling to $w_{\max}=0.5$ reduces the LPIPS loss on SDE to 0.010 but gives up most of the temporal gain.

#### Long sequences.

On the 300-frame windows the pipeline improves on E8 by 0.71 dB in PSNR and 0.042 in LPIPS, on all four scenes, and halves warping error. The gain does not decay with length: over ten consecutive 30-frame bins, the PSNR gain stays between 0.62 and 0.77 dB.

#### Faster motion and scene cuts.

At stride 2 and 4 the pipeline gains 0.77 dB in PSNR in both cases and lowers warping error by 43% and 35%. The LPIPS gain shrinks from 0.030 to 0.016, and at stride 4 it is within the interval. A scene cut costs the pipeline the rest of its key interval (Fig. 4c). It is briefly worse than E8 right after the cut, and the next key frame restores the full advantage. Over whole sequences it remains better than E8 (0.50 dB, 0.031 LPIPS).

## 6 Limitations

With $w_{\max}=0.8$ the perceptual gain does not transfer below $1280{\times}720$: LPIPS is worse than that of E8 by 0.028 on SDE and by 0.015 at $256{\times}256$. All constants were chosen on clips from the same dataset and capture rig as the held-out clips, and the ZVRD comparison uses six of the design clips. SDSD and SDE are robot-captured with slow motion, and fast motion and scene cuts are tested only with sets derived from SDSD. Each key-frame refresh changes the output more than a non-key transition, and a scene cut costs the rest of its key interval. ZVRD is compared only through our implementation, as it has no public code. The trained Zero-TIG has higher PSNR and SSIM and is about $12\times$ faster, and against the longer MR schedules the LPIPS gain is not statistically resolved on 13 clips; on SDE and at $256{\times}256$, E15 has lower LPIPS than our pipeline. PSNR and flow-based metrics can reward smoothing; LPIPS guards against this only in part, and we ran no user study.

## 7 Conclusion

Training-free diffusion enhancement of low-light video does not need hundreds of sampling steps or test-time optimization: eight-step framewise processing with a frozen image prior is already over two orders of magnitude faster than ZVRD and scores better. Input fusion and late-start offset propagation make it faster and better at $1280{\times}720$, on held-out clips and on 300-frame sequences.

Supplementary Material

## 8 Implementation details

#### Backbone.

We use the released MR implementation [5] with Stable Diffusion v1.5, a float16 U-Net, a float32 VAE, and empty text conditioning. The latent is the posterior mean times 0.18215. AdaIN normalizes the inversion endpoint to style noise drawn once with a fixed seed. The two framewise schedules are

$$\displaystyle\mathcal{T}_{15} \displaystyle=\{1,67,133,199,265,331,397,463,$$

$$\displaystyle\qquad 529,595,661,727,793,859,925\},$$

$$\displaystyle\mathcal{T}_{8} \displaystyle=\{1,126,251,376,501,626,751,876\}.$$

When every token of a self-attention layer is replaced by the injected bank, we skip the layer’s own attention computation; this leaves the output unchanged. SDE frames ($346{\times}260$) are encoded at $352{\times}264$ and decoded back to the original size.

#### Flow for fusion.

Farnebäck flow [7] is estimated on grayscale frames downsampled so that the long side is at most 320 pixels (pyramid scale 0.5, three levels, window 21, three iterations). A location is reliable if its warp coordinate is in bounds and its forward-backward error is at most $1.5+0.05\lVert b\rVert$ pixels, where $b$ is the backward displacement. The flow is resized bilinearly to the working resolution, with vectors rescaled per axis; the mask is resized by nearest neighbor.

#### Latent transport.

Flow from the key frame’s fused input to the current fused input is estimated in the same way and resized to the latent grid ($160{\times}90$ for $1280{\times}720$). A latent location is reliable, $M_{i}=1$, only if at least 99.9% of its image footprint is reliable and its warp coordinate is in bounds.

#### State-reuse baseline.

At non-key frames this baseline warps the key frame’s inversion endpoint and attention bank, falls back to current-frame noise and attention where flow is unreliable, and runs all 15 denoising steps. With $K=10$ it needs $(3\cdot 30+27\cdot 15)/30=16.5$ U-Net evaluations per frame on a 30-frame clip.

#### Algorithm.

For each frame $i=0,1,\dots$:

1.  Compute the fused input $f_{i}$ with Eqs. 1, 2, 3 and 4 and encode it, keeping the VAE skips.

2.  If $i\equiv 0\pmod{K}$: invert over $\mathcal{T}_{15}$ and record the attention bank, apply AdaIN, denoise over $\mathcal{T}_{15}$, and store $f_{i}$, $\Delta_{k}$ of Eq. 5, and $\bar{\Delta}_{k}$.

3.  Otherwise: invert over $\mathcal{T}_{s}$ and record the attention bank, estimate flow from the stored key input to $f_{i}$, form the starting state with Eq. 6, and denoise over $\mathcal{T}_{s}$.

4.  Decode with the current skips to obtain $y_{i}$, and calibrate $y_{i}$ against $x_{i}$ to obtain $\tilde{y}_{i}$.

## 9 Exposure calibration

The calibration applies one scalar gain to the three linear RGB channels. Luminance statistics are computed on linear Rec. 709 luminance at a long side of at most 320 pixels. Let $\mu_{x}$ and $\mu_{y}$ be the input and output means and $q_{c}$, $q_{h}$ the 0.995 and 0.999 quantiles of the input. With $\varepsilon=10^{-6}$,

$$\displaystyle m_{i} \displaystyle=0.9\,\mu_{x}/q_{c},$$

$$\displaystyle r_{i} \displaystyle=\tfrac{1}{2}\log_{2}\frac{\max(m_{i},\varepsilon)}{\max(\mu_{y},\varepsilon)},$$

$$\displaystyle b_{i} \displaystyle=\operatorname{clip}(r_{i},-0.5,0.5),$$

$$\displaystyle L_{i} \displaystyle=0.9\,\mu_{x}/\max(q_{h},\varepsilon).$$

The guard holds when $L_{i}\leq\mu_{y}\leq m_{i}$: the output is darker than the white point $q_{c}$ asks for, but a brighter white point $q_{h}$ would no longer ask for brightening. The guarded request is $\hat{e}_{i}=0$ if the guard holds and $\hat{e}_{i}=b_{i}$ otherwise. The state starts at $e_{0}=\hat{e}_{0}$, and for $i>0$

$$e_{i}=0.8\,e^{\prime}_{i-1}+0.2\,\hat{e}_{i},$$

where $e^{\prime}_{i-1}=0$ if the guard holds and $e_{i-1}>0$, or if the guard does not hold and $e_{i-1}r_{i}<0$; otherwise $e^{\prime}_{i-1}=e_{i-1}$. We apply $2^{e_{i}}$ in linear RGB, clip to $[0,1]$, and convert to sRGB. The state is reset only at the start of a sequence. The heuristic can fail, for example by darkening an output that is already dark.

## 10 ZVRD implementation

ZVRD [2] has no official implementation; at the time of writing the repository linked by its authors contains only a README. We implemented it from the paper, on the Generative Diffusion Prior code [8] that its low-light experiments use, with its 950-step sampling configuration and RAFT flow [38]. Settings that the paper leaves open were fixed without access to ground truth. At $256{\times}256$ each frame is one full-frame patch, which we verified to give the same output as the tiled code path at this size. At $1280{\times}720$ the patch strategy tiles each frame into 50 overlapping $256{\times}256$ patches at every step. Because of the cost, the $1280{\times}720$ run covers one clip of 30 frames, the one in Fig. 1, and is used only for the time shown there. All ZVRD and MR runs use the same NVIDIA L40.

## 11 Data splits

| Split | SDSD scenes | Used to choose |
|---|---|---|
| Design (12) | indoor 13, 15, 21, 23, 31, 33; outdoor 1, 5, 14, 36, 46, 48 | $w_{\max}$, $t_{s}$, $K$; calibration |
| Held-out (6) | indoor 50, 52, 58; outdoor 49, 60, 62 | calibration |
| Held-out (7) | indoor 60, 68, 70; outdoor 63, 66, 75, 76 | neither |

Table 5: Roles of the 25 SDSD clips: which clips were used to choose the settings of the temporal components and of the exposure calibration. The temporal components never ran on a held-out clip before their settings were fixed. The E8 schedule was chosen from framewise measurements on the SDSD test scenes.

Table 5 lists the clips. On the design clips we compared $w_{\max}\in\{0.5,0.8\}$ and $t_{s}\in\{265,397\}$ and chose $w_{\max}=0.8$ and $t_{s}=265$. The key interval $K=10$ is that of the state-reuse baseline, for which $K\in\{5,10,20\}$ were compared on six design clips. The gate constants of Eqs. 3 and 4 were set by hand and not varied. The long windows are outdoor scenes 2, 19, 22, and 37, which are not in the SDSD test configuration and were used for no setting. Each scene-cut sequence joins two held-out clips of the same indoor or outdoor group. SDE was used for no setting.

## 12 Evaluation and timing details

SSIM uses an $11{\times}11$ Gaussian window with standard deviation 1.5 and is averaged over RGB channels. Evaluation flow is bidirectional Farnebäck flow on the grayscale references at a long side of at most 640 pixels. A pixel is valid if its warp coordinate is in bounds and its forward-backward error is at most $1.5+0.01(\lVert b\rVert+\lVert f\rVert)$ pixels, with $b$ and $f$ the backward and forward flows. The same mask is used for every method. For flicker, let $p_{i}$ be the output and $g_{i}$ the reference, $Y$ linear Rec. 709 luminance, and $a_{i}=\ln\max(Y(p_{i}),10^{-4})-\ln\max(Y(g_{i}),10^{-4})$. Flicker is the mean of $|a_{i}-W_{i-1\to i}(a_{i-1})|$ over valid pixels. The reference flow is an estimate, not ground-truth motion, and is never an input to inference.

Timing starts when the low-light image is decoded and ends when the calibrated output is on the CPU. Model loading, warm-up, and file writing are excluded. The timings of E8, E15, and our pipeline ran on a GPU with no other process. Bootstrap intervals are descriptive and are not adjusted for multiple comparisons.

| Method | s/frame$\downarrow$ | P95 (s) | NFE | Memory (GiB) |
|---|---|---|---|---|
| MR E8 | 1.69 | 1.70 | 16 | 6.1 |
| MR E15 | 2.44 | 2.46 | 30 | 6.4 |
| Ours | 1.54 | 2.49 | 12 | 6.4 |

Table 6: Repeated timing at $1280{\times}720$: the six design clips of Tab. 1, 30 frames each, three processes with rotated method order on one NVIDIA L40. NFE is the number of network evaluations per frame. P95 is the 95th-percentile frame time. Memory is the peak allocated GPU memory. The three process means differ by at most 0.013 s for each method. Bold: best in column.

## 13 Additional results

| Method | PSNR$\uparrow$ | SSIM$\uparrow$ | LPIPS$\downarrow$ | Warp$\downarrow$ | Flicker$\downarrow$ | NFE | s/frame$\downarrow$ |
|---|---|---|---|---|---|---|---|
| MR E8 | 18.91^(∘) | 0.672 | 0.163 | 0.94 | 0.103 | 16 | 0.38 |
| Fusion only | 19.10^(∘) | 0.683^(∘) | 0.186 | 0.50 | 0.086 | 16 | 0.41 |
| Late start only | 18.97 | 0.678 | 0.156 | 0.96 | 0.105 | 12 | 0.32 |
| Ours, $w_{\max}{=}0.5$ | 19.08 | 0.688^(∘) | 0.156 | 0.65 | 0.091 | 12 | 0.35 |
| Ours | 19.18 | 0.688 | 0.178 | 0.51 | 0.087 | 12 | 0.35 |

Table 7: Single components at $256{\times}256$, the six design clips of Tab. 1. Fusion only: $w_{\max}=0.8$ on E8; late start only: no fusion. Warp is in units of $10^{-2}$; NFE is the number of network evaluations per frame. Bold: best in column. ^(∘): the 95% paired-bootstrap interval of the difference from our pipeline includes zero.

| Set | Clips | $\hat{\sigma}_{i}$ | Mean $w_{i}$ | Reliable |
|---|---|---|---|---|
| SDSD, $1280{\times}720$, 30 frames | 25 | 0.0055 | 0.755 | 0.992 |
| SDSD, $1280{\times}720$, 300 frames^(∗) | 6 | 0.0057 | 0.760 | 0.992 |
| SDSD, $256{\times}256$ | 6 | 0.0059 | 0.770 | 0.989 |
| SDE, $346{\times}260$ | 15 | 0.0022 | 0.708 | 0.990 |

Table 8: Fusion statistics of our pipeline, averaged over non-initial frames and then clips: the scale $\hat{\sigma}_{i}$ of Eq. 3, the applied weight, and the fraction of pixels with reliable flow. The SDSD rows include design clips. ^(∗)The four long scenes and two design scenes.

Table 7 gives the single-component rows at $256{\times}256$. Fusion alone raises LPIPS relative to E8 by 0.022, on all six clips, and late start alone lowers it by 0.007. Table 8 shows that the fusion gate rarely closes on these slow-motion data, so fusion acts almost as plain motion-compensated recursive averaging, and that the applied weight is nearly the same at every resolution.

## 14 Measurements inside the model

|  | $1280{\times}720$ | $256{\times}256$ |  |  |  |  |
|---|---|---|---|---|---|---|
| State | Raw | Fused | Reduction | Raw | Fused | Reduction |
| Input luminance | 0.011 | 0.002 | 78% | 0.005 | 0.001 | 74% |
| VAE latent $z_{0}$ | 0.477 | 0.171 | 65% | 0.168 | 0.066 | 59% |
| Inversion latent, $t=67$ | 0.607 | 0.234 | 62% | 0.222 | 0.084 | 62% |
| Inversion latent, $t_{s}=265$ | 0.852 | 0.364 | 58% | 0.355 | 0.134 | 64% |
| Inversion endpoint, $t=925$ | 1.092 | 0.506 | 55% | 0.491 | 0.192 | 63% |
| VAE skip, level 0 | 0.016 | 0.003 | 81% | 0.009 | 0.002 | 78% |
| VAE skip, level 1 | 0.589 | 0.125 | 79% | 0.171 | 0.036 | 78% |
| VAE skip, level 2 | 0.669 | 0.172 | 74% | 0.221 | 0.045 | 79% |
| VAE skip, level 3 | 0.642 | 0.190 | 71% | 0.201 | 0.047 | 77% |
| Attention bank (range) | 0.08–0.29 | 0.03–0.11 | 52–62% | 0.19–0.39 | 0.09–0.17 | 46–64% |

Table 9: Relative temporal variation (RTV) of internal states for raw and fused input, six design clips of 30 frames. The attention row gives the range over three latent resolutions and three times, $t\in\{1,265,925\}$. Reduction is $1-\mathrm{RTV}_{\text{fused}}/\mathrm{RTV}_{\text{raw}}$ per clip, averaged; it is positive on every clip in every row.

| Key age | Mismatch / offset | Mismatch / content | LPIPS gap |
|---|---|---|---|
| 1 | 0.69 | 0.59 | 0.023 |
| 2 | 0.85 | 0.72 | 0.037 |
| 3 | 0.94 | 0.80 | 0.043 |
| 4 | 1.00 | 0.84 | 0.049 |
| 5 | 1.03 | 0.87 | 0.050 |
| 6 | 1.06 | 0.89 | 0.051 |
| 7 | 1.08 | 0.92 | 0.056 |
| 8 | 1.10 | 0.93 | 0.059 |
| 9 | 1.12 | 0.94 | 0.060 |

Table 10: Content mismatch of state transport by key age (frames since the key frame), six design clips, 18 frames per age. Columns: RMS of $c_{i}$ relative to the RMS of the transported offset; RMS of $c_{i}$ relative to the spatial RMS of the current inversion latent; mean LPIPS of the key-state variant minus that of the offset variant.

#### RTV.

For a state $s$, RTV at frame $i$ is the masked mean of $|s_{i}-W(s_{i-1})|^{2}$ divided by the masked spatial variance of $s_{i}$, where $W$ warps with the reference flow of Sec. 12 resized to the state’s grid. Each frame of the six design clips was inverted over $\mathcal{T}_{15}$ twice, from the raw frame and from the fused input. Table 9 reports the result.

#### Transport.

On the 18 key frames of the same clips we recorded $z^{\mathrm{inv}}_{k}(t_{s})$ and $\Delta_{k}$. After removing channel means, the spatial RMS of the offset is 0.108, against 0.871 for the state $z^{\mathrm{den}}_{k}(t_{s})$. A displacement of one latent pixel changes the offset by 0.097 RMS and the state by 1.059. Table 10 reports the content mismatch $c_{i}$ by key age.

## 15 A linear-Gaussian model of inversion

#### Assumptions.

(A1) Near the data, the latent prior is Gaussian with mean $\mu$ and covariance $U\Lambda U^{\top}$, $\Lambda=\mathrm{diag}(\lambda_{k})$. (A2) A low-light frame is $x_{i}=s_{i}+n_{i}$, where $s_{i}$ follows the flow and $n_{i}$ is noise of variance $\nu$ per pixel, independent across frames and of $s_{i}$. (A3) The prior is stationary, so $U$ is the Fourier basis, and warps are translations, which preserve variance and commute with the gain of inversion.

#### Gain of inversion.

Let $u_{t}$ be the coordinate of $z_{t}-\sqrt{\bar{\alpha}_{t}}\,\mu$ along direction $k$, and write $\lambda$ for $\lambda_{k}$. The forward process gives $u_{t}=\sqrt{\bar{\alpha}_{t}}\,u_{0}+\sigma_{t}\epsilon$ with $\sigma_{t}^{2}=1-\bar{\alpha}_{t}$. Then

$$\displaystyle\mathrm{Var}(u_{t}) \displaystyle=\bar{\alpha}_{t}\lambda+\sigma_{t}^{2} \text{(A1)}$$

$$\displaystyle\nabla\log p_{t}(u_{t}) \displaystyle=-\frac{u_{t}}{\bar{\alpha}_{t}\lambda+\sigma_{t}^{2}} \text{Gaussian score}$$

$$\displaystyle\epsilon^{\star}(u_{t}) \displaystyle=\frac{\sigma_{t}\,u_{t}}{\bar{\alpha}_{t}\lambda+\sigma_{t}^{2}} \displaystyle\epsilon^{\star}=-\sigma_{t}\nabla\log p_{t}$$

Deterministic DDIM discretizes $d\bar{u}/d\tau=\epsilon^{\star}$ in the variables $\bar{u}=u_{t}/\sqrt{\bar{\alpha}_{t}}$ and $\tau=\sigma_{t}/\sqrt{\bar{\alpha}_{t}}$ [36]. Substituting $u_{t}=\sqrt{\bar{\alpha}_{t}}\,\bar{u}$, with $\bar{u}(0)=u_{0}$,

$$\displaystyle\frac{d\bar{u}}{d\tau} \displaystyle=\frac{\sigma_{t}\sqrt{\bar{\alpha}_{t}}\,\bar{u}}{\bar{\alpha}_{t}\lambda+\sigma_{t}^{2}} \text{(16)}$$

$$\displaystyle=\frac{\tau\,\bar{u}}{\lambda+\tau^{2}} \displaystyle\div\,\bar{\alpha}_{t}$$

$$\displaystyle\ln\frac{\bar{u}(\tau)}{\bar{u}(0)} \displaystyle=\tfrac{1}{2}\ln\frac{\lambda+\tau^{2}}{\lambda} \text{integrate}$$

$$\displaystyle\bar{u}(\tau) \displaystyle=\bar{u}(0)\sqrt{1+\tau^{2}/\lambda} \text{exponentiate}$$

$$\displaystyle u_{t} \displaystyle=u_{0}\sqrt{\bar{\alpha}_{t}+\sigma_{t}^{2}/\lambda} \displaystyle\times\sqrt{\bar{\alpha}_{t}},\ \bar{\alpha}_{t}\tau^{2}=\sigma_{t}^{2}$$

Equation 21 is Eq. 8 of the main paper.

#### Affine law.

Let $Q_{t}$ be a quadratic statistic that is diagonal in $U$, with per-direction value $q_{k}$ at $t=0$, and let $Q_{\infty}=\sum_{k}q_{k}/\lambda_{k}$.

$$\displaystyle Q_{t} \displaystyle=\textstyle\sum_{k}g_{k}(t)^{2}\,q_{k} \text{(21)}$$

$$\displaystyle=\bar{\alpha}_{t}\textstyle\sum_{k}q_{k}+\sigma_{t}^{2}\sum_{k}q_{k}/\lambda_{k} \text{(8)}$$

$$\displaystyle=\bar{\alpha}_{t}\,Q_{0}+\sigma_{t}^{2}\,Q_{\infty} \text{collect}$$

Under (A3), spatial variance, temporal-difference energy, lag-one autocovariance, and band power are such statistics and obey Eq. 24. RTV is a ratio of two such statistics. As $t$ grows, the weight $\sigma_{t}^{2}/\lambda_{k}$ favors low-variance directions, so RTV rises whenever frame-to-frame change is relatively larger there, as it is for noise. This is the amplification in Tab. 9.

#### Fusion as exponential smoothing.

With a constant weight $w$ in Eq. 1, (A2), and (A3), the residual noise $\eta_{i}$ of the fused input obeys the following along a motion trajectory, where $v$ is its stationary variance and $\delta_{i}=\eta_{i}-\eta_{i-1}$.

$$\displaystyle\eta_{i} \displaystyle=(1-w)\,n_{i}+w\,\eta_{i-1} \text{(1), (A3)}$$

$$\displaystyle v \displaystyle=(1-w)^{2}\nu+w^{2}v \displaystyle n_{i}\perp\eta_{i-1}$$

$$\displaystyle v \displaystyle=\nu\,\frac{1-w}{1+w} \text{solve}$$

$$\displaystyle\mathrm{E}\,\delta_{i}^{2} \displaystyle=2v(1-w) \displaystyle\text{lag-one corr.\ }w$$

$$\displaystyle=2\nu\,\frac{(1-w)^{2}}{1+w} \text{(27)}$$

Raw input has frame-difference noise energy $2\nu$. At the mean weight measured on the six design clips, $w=0.754$, Eq. 29 leaves about 3.5% of it; this is approximate, because the weight varies over pixels.

#### The offset is mostly a constant.

The enhancement enters as AdaIN at $T=925$, whose shift is constant in space. Carried back to $t_{s}$, a perturbation along direction $k$ is multiplied by $G_{k}=g_{k}(t_{s})/g_{k}(T)$. For the constant direction ($\lambda_{k}\to\infty$), $G_{k}\to\sqrt{\bar{\alpha}_{t_{s}}/\bar{\alpha}_{T}}=7.73$; for the finest scales ($\lambda_{k}\to 0$), $G_{k}\to\sigma_{t_{s}}/\sigma_{T}=0.60$. Denoising thus acts on the enhancement as a low-pass filter. On the 18 key frames, 97.4% of the offset’s energy is in its channel means.

#### Testing the model.

Table 11 tests Eq. 24: from the VAE latent and the endpoint $t=925$ alone, we predict four statistics at the 14 interior times of $\mathcal{T}_{15}$. The largest errors are an underestimate of temporal energy by 12–15% at $t=67$–$199$ at $1280{\times}720$: the first inversion steps amplify frame-to-frame variation somewhat more than the model does. Regressing the offset’s channel means on AdaIN’s channel shifts through the origin gives a slope of 6.75 (correlation 0.997, 72 values), below the bound of 7.73.

The model treats noise propagation as linear. Table 12 shows that this fails: doubling injected noise multiplies the response energy by 4.00 only in the first VAE convolution, and by 1.75–2.77 in every later state. The model therefore explains where noise is amplified and why the offset transports well, but not how much noise each state receives.

| Resolution | Input | $V$ and $N$ (median / max) | Band power (median / max) | $\rho_{1}$ (median / max) |
|---|---|---|---|---|
| $1280{\times}720$ | Raw | 4.2% / 14.0% | 3.5% / 11.5% | 0.001 / 0.027 |
| $1280{\times}720$ | Fused | 3.5% / 14.6% | 3.3% / 11.5% | 0.002 / 0.027 |
| $256{\times}256$ | Raw | 1.6% / 8.3% | 1.7% / 4.1% | 0.001 / 0.008 |
| $256{\times}256$ | Fused | 2.1% / 5.4% | 2.1% / 4.8% | 0.001 / 0.006 |

Table 11: Errors of the affine law (Eq. 24) at the 14 interior times of $\mathcal{T}_{15}$, predicted from the two ends of inversion, six design clips. $V$: spatial variance; $N$: temporal-difference energy; band power: eight radial frequency bands; $\rho_{1}$: lag-one spatial autocorrelation. Errors are relative for $V$, $N$, and band power and absolute for $\rho_{1}$. Over all cells the median error is 2.4% for $V$ and $N$ and 2.3% for band power.

| State | Energy ratio | Relative response |
|---|---|---|
| VAE skip, level 0 (first convolution) | 4.00 | 0.005 |
| VAE skip, levels 1–3 | 2.20–2.49 | 0.14–0.18 |
| VAE latent $z_{0}$ | 2.21 | 0.10 |
| Inversion latent, $t=67$ | 2.11 | 0.13 |
| Inversion latent, $t_{s}=265$ | 1.88 | 0.21 |
| Inversion endpoint, $t=925$ | 1.75 | 0.42 |
| Attention bank (range) | 2.19–2.77 | 0.06–0.14 |

Table 12: Response to injected noise, 60 fused frames of the six design clips at $1280{\times}720$. White noise $\xi$ with standard deviation 0.01 is added to the input. The attention row gives the range over three latent resolutions and three times. Energy ratio: median over frames of the response energy for $2\xi$ over that for $\xi$; a linear map gives 4. Relative response: median response energy for $\xi$ divided by the state’s variance.
