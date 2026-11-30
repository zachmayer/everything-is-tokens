---
url: https://arxiv.org/abs/2611.03106v1
published: 2026-11-02T13:23:39+00:00
source: arxiv
domain: science
license: CC-BY-4.0
---

# A Tightly Coupled Magnetic-Inertial SLAM System for Field Robots

Field robots operating in mines, tunnels, and disaster areas require reliable localization despite GNSS denial and degraded camera and LiDAR measurements caused by dust, smoke, or poor illumination. Missions involving both ground and aerial robots further motivate complementary sensing modalities that do not depend on visibility, preinstalled infrastructure, or wheel contact. This letter presents MISLAM, a tightly coupled magnetic-inertial simultaneous localization and mapping system using an IMU and a nine-magnetometer array, without relying on external odometry or platform-specific motion assumptions. The system combines the inertial navigation model with local polynomial magnetic-field models for short-term motion estimation and a global Gaussian process model for drift correction using an error-state Kalman filter. Offline evaluation on three indoor datasets collected with a handheld rig shows reductions in total endpoint closure error of 45.7%–78.0% relative to magnetic-inertial odometry. Under poor illumination, MISLAM maintains tracking after visual-inertial odometry fails, achieving a horizontal closure error of 0.332 m, although vertical drift remains a limitation. These results support magnetic-inertial SLAM as a complementary localization modality for robotic sensor suites operating under degraded visual conditions.

## 1 Introduction

Reliable localization is a prerequisite for field robots exploring mines, tunnels, and disaster areas. These environments often deny access to global navigation satellite systems (GNSS), while poor illumination, dust, and smoke can degrade camera- and LiDAR-based localization [1]. These challenges motivate complementary sensing modalities that provide motion information without relying on visibility, preinstalled infrastructure, or wheel contact. Such capabilities are relevant to both ground and aerial robots and can support localization when other sensors become unreliable.

Indoor magnetic fields have been recognized as a promising environmental feature for localization because of their spatial inhomogeneity and temporal stability. Ferromagnetic structures and objects create spatial variations that can remain sufficiently stable to serve as location-dependent signatures [10]. Furthermore, magnetic-field-based localization does not require capturing identifiable visual information, avoiding the associated image-privacy concerns. These properties have motivated sustained research over the past two decades, spanning magnetic-field fingerprinting and model-based localization methods [25, 23, 6, 27, 24, 13, 3, 26, 7, 16, 8, 4, 22, 15].

Magnetic fingerprinting typically matches measurements to locations within a pre-surveyed map. However, surveying an unknown environment in advance can be time-consuming and is often infeasible prior to a field robotics mission. Magnetic-field SLAM addresses this issue by estimating the trajectory and field map jointly. Representative methods [6, 24, 22] use Gaussian processes (GPs) to model the magnetic field along the trajectory and constrain the drift accumulated during pose propagation. Despite these advances, existing magnetic SLAM methods still rely on accurate external odometry—typically from visual-inertial odometry (VIO) or pedestrian dead reckoning—which limits their applicability when primary odometry sensors degrade or the platform’s motion pattern is incompatible with the assumptions of the odometry method. Achieving self-contained magnetic-field SLAM without external odometry or restrictive motion assumptions presents two main challenges: 1) High computational complexity: Extracting odometry directly from magnetic field measurements requires high-resolution field models capable of capturing sub-meter spatial variations. As reported in [19], 50 to 500 basis functions per square meter are needed to support accurate localization. 2) Degenerate spatial sampling: Spatially proximate measurements often yield overconfident predictions of the magnetic field at nearby locations, particularly when entering unexplored areas [23, 9]. Mitigating this issue requires enforcing a minimum guard distance or time interval between map updates, which further complicates high-resolution modeling.

Magnetometer arrays enable an alternative, local modeling of the magnetic fields across the array. Because the array covers a relatively small volume, accurate yet computationally efficient local field models can be constructed. Moreover, because the relative positions of the magnetometers are fixed and known, the local field model can be fitted and evaluated from a single multi-sensor snapshot with lower uncertainty than fitting single-magnetometer measurements along an estimated trajectory. This type of modeling enables magnetic odometry inspired by optical flow [18]. Magnetic-inertial odometry (MIO) systems, including MAINS [3] and other array-based methods [25, 28, 11, 12], fuse array measurements with inertial measurements to bound velocity and position drift. Although these methods are self-contained and require neither external odometry nor motion constraints, existing MIO systems do not maintain a persistent global field map. Consequently, they cannot exploit loop closures when revisiting mapped areas, leaving long-term navigation drift uncorrected.

Building on these developments, this letter presents MISLAM, a tightly coupled magnetic-inertial SLAM system that combines the complementary strengths of local polynomial field modeling and global GP mapping using a single error-state Kalman filter (ESKF). The main contributions of this letter are as follows:

- We develop a self-contained magnetic-inertial SLAM system using an IMU and a nine-magnetometer array that operates without external odometry or restrictive motion constraints.

- We develop an ESKF update strategy that validates local field references using chi-square tests, retires each reference after one update attempt, and selects global GP keyframes based on the number of accepted local updates.

- We evaluate MISLAM against a state-of-the-art MIO system (MAINS [3]) and a VIO system (OpenVINS [2]) across three indoor datasets collected with a handheld sensor rig under varying revisit topologies and lighting conditions.

## 2 Overview

The proposed MISLAM system fuses inertial and magnetic measurements to jointly estimate the trajectory and the magnetic-field map. The system uses a sensor rig that consists of an array of $N$ magnetometers and an IMU. The processing stages—sensor calibration, stationary initialization, inertial propagation, and local and global magnetic updates—are shown in Fig. 1 and detailed in Sections 3 and 4. Here, we present the main concepts and notation.

Figure 1: System overview of the tightly coupled magnetic-inertial SLAM architecture.

After proper sensor calibration and filter initialization, IMU measurements propagate the position, velocity, and attitude. Magnetic measurements from two disjoint groups—the local group $L$ and the global group $G$—reduce the propagation error through the local and global field representations, respectively. A local model captures the spatial field variation around a recent reference pose and provides short-term relative motion information. A global model retains magnetic information across the explored environment, allowing measurements in previously mapped regions to reduce accumulated navigation drift.

Throughout this letter, $W$ denotes the navigation world frame, $W_{\mathrm{cal}}$ denotes the calibration world frame, $b$ denotes the body frame coinciding with the IMU frame, and $\mathcal{M}_{i}$ denotes the coordinate frame of the $i$th magnetometer. The world-frame origin is placed at the initial IMU position. Its $z$-axis points upward, opposite to gravity, such that $g^{W}=[0,0,-g]^{\top}$. The frame $W_{\mathrm{cal}}$ has its $z$-axis pointing upward and its $y$-axis aligned with the horizontal component of the calibration magnetic field. A rotation matrix $R_{A}^{B}$ maps vectors from frame $A$ to frame $B$; in particular, $R_{k}=R_{b_{k}}^{W}$ denotes the body-to-world rotation at time $k$. The fixed displacement from the IMU origin to magnetometer $i$, expressed in the body frame, is denoted by $d_{i}$.

## 3 System Initialization

### 3.1 Magnetometer-IMU Joint Calibration

Accurate magnetic-inertial fusion requires consistent magnetic measurements expressed relative to the IMU frame. Magnetometer measurements are affected by hard-iron offsets, soft-iron distortions, scale-factor errors, and nonorthogonal sensing axes. Mounting errors also introduce misalignment between each magnetometer and the IMU. We account for these effects using the joint calibration method in [5].

Calibration data are collected by slowly rotating the assembled sensor rig through a wide range of orientations in an open outdoor area, where the magnetic field is approximately constant. Translational acceleration is kept small so that the accelerometer measurements are dominated by gravity. Within this subsection, let $R_{k}\triangleq R_{b_{k}}^{W_{\mathrm{cal}}}$ denote the rotation from the IMU frame to the calibration world frame. The orientation dynamics and measurements of the sensor rig are modeled as

$$\displaystyle R_{k+1} \displaystyle=R_{k}\operatorname{Exp}\!\left([(\tilde{\omega}_{k}-o^{\omega}-e_{k}^{\omega})\Delta t]_{\times}\right),$$

$$\displaystyle\tilde{a}_{k} \displaystyle=-R_{k}^{\top}g^{W_{\mathrm{cal}}}+o^{a}+e_{k}^{a},$$

$$\displaystyle\tilde{m}_{k}^{i} \displaystyle=C_{i}R_{k}^{\top}B_{\mathrm{cal}}^{W_{\mathrm{cal}}}(\iota)+o^{m_{i}}+e_{k}^{m_{i}},\;i=1,\ldots,N,$$

where $[\cdot]_{\times}$ denotes the operator that maps $\mathbb{R}^{3}$ to the Lie algebra $\mathfrak{so}(3)$. The variables $\tilde{\omega}_{k}$ and $\tilde{a}_{k}$ denote the gyroscope and accelerometer measurements, respectively, with corresponding biases $o^{\omega}$ and $o^{a}$. The sampling interval is denoted by $\Delta t$. For the $i$th magnetometer, $\tilde{m}_{k}^{i}$ and $o^{m_{i}}$ denote its measurement and bias, respectively. The vector $B_{\mathrm{cal}}^{W_{\mathrm{cal}}}(\iota)=\big[0\;\cos(\iota)\;-\sin(\iota)\big]^{\top}$ denotes the normalized magnetic field expressed in the calibration world frame, where $\iota$ is the dip angle. The fixed matrix $C_{i}=D^{i}R_{b}^{\mathcal{M}_{i}}$ combines the intrinsic distortion matrix $D^{i}$ and the rotation $R_{b}^{\mathcal{M}_{i}}$ from the IMU frame to the $i$th magnetometer frame. For all sensors, the terms $e_{k}^{(\cdot)}$ denote measurement noise, which is assumed to be white, zero-mean Gaussian with known covariance $\Sigma_{(\cdot)}$.

Let $\theta\triangleq(o^{a},o^{\omega},\{C_{i},o^{m_{i}}\}_{i},\iota)$ denote the calibration parameters and $R_{0:T}$ the orientation trajectory. The calibration parameters and orientation trajectory are jointly estimated by minimizing the following maximum-likelihood objective:

$$(\hat{\theta},\hat{R}_{0:T})^{\text{\tiny{ML}}}\triangleq\argmin_{\theta,R_{0:T}}L(\theta,R_{0:T})$$

$$\text{where}$$

$$\begin{split}L(\theta,&R_{0:T})=\sum_{k}\|\tilde{a}_{k}+R_{k}^{\top}g^{W_{\mathrm{cal}}}-o^{a}\|^{2}_{\Sigma_{a}}\\ &+\sum_{k}\|\tilde{\omega}_{k}-\frac{\operatorname{Log}(R_{k}^{\top}R_{k+1})}{\Delta t}-o^{\omega}\|^{2}_{\Sigma_{\omega}}\\ &+\sum_{i}\sum_{k}\|\tilde{m}_{k}^{i}-C_{i}R_{k}^{\top}B_{\mathrm{cal}}^{W_{\mathrm{cal}}}(\iota)-o^{m_{i}}\|^{2}_{\Sigma_{m^{i}}}.\end{split}$$

Here $\operatorname{Log}:SO(3)\to\mathbb{R}^{3}$ denotes the rotation-vector logarithm and $\|r\|_{\Sigma}^{2}\triangleq r^{\top}\Sigma^{-1}r$. The estimated calibration parameters $\hat{\theta}$ are then used in the subsequent pose initialization and state estimation stages.

### 3.2 Stationary Pose Initialization

After joint magnetometer-IMU calibration, the rig is held stationary for initialization. The position and velocity are set to zero. The initial attitude is derived from accelerometer measurements. Let $\bar{a}_{0}$ denote the mean bias-corrected accelerometer measurements during this phase. Under stationary conditions, $\bar{a}_{0}\approx-R_{0}^{\top}g^{W}$. We parameterize the initial attitude as $R_{0}=R_{z}(\psi_{0})R_{y}(\vartheta_{0})R_{x}(\phi_{0})$. The initial roll and pitch are therefore [14]

$$\displaystyle\phi_{0} \displaystyle=\operatorname{atan2}(\bar{a}_{0,y},\bar{a}_{0,z}),$$

$$\displaystyle\vartheta_{0} \displaystyle=\operatorname{atan2}\!\left(-\bar{a}_{0,x},\sqrt{\bar{a}_{0,y}^{2}+\bar{a}_{0,z}^{2}}\right).$$

By convention, we set $\psi_{0}=0$, so that the initial heading of the sensor rig defines the horizontal orientation of the world frame.

## 4 Magnetic-Inertial SLAM System

The proposed MISLAM system combines inertial propagation and observations of indoor magnetic fields, on both local and global scales, in a single state-space model and uses the error-state Kalman filter [20] for state estimation. After initialization, each incoming IMU sample propagates the navigation state and joint covariance of the navigation state, global magnetic field model coefficients, and the reference pose when available. When an eligible local magnetic reference is available, a local magnetic update is attempted. The estimator then evaluates the keyframe selection criteria. At selected keyframes, a global magnetic update is attempted. The online recursion is summarized as follows:

1.  Propagate the navigation state and joint covariance with the IMU.

2.  Create or validate a local field reference, or attempt an update using an eligible reference. Retire the reference after one update attempt, whether the update is accepted or rejected.

3.  Check the accepted local magnetic update count to determine whether a new keyframe is selected.

4.  At the selected keyframe, attempt the global magnetic update.

5.  Output the current navigation estimate and prepare the joint state for the next sample.

The following subsections describe the state estimation algorithm. Unless otherwise indicated, state variables denote nominal estimates. Superscripts minus and plus denote the prior and posterior for the current update.

### 4.1 Joint State and Error State

The persistent state $x_{k}^{\mathrm{p}}$ consists of the navigation state $x_{n,k}$ and the global magnetic-field model coefficients $u_{k}$:

$$\displaystyle x_{k}^{\mathrm{p}} \displaystyle\triangleq(x_{n,k},u_{k}),$$

$$\displaystyle x_{n,k} \displaystyle\triangleq(p_{k},v_{k},R_{k},o_{k}^{a},o_{k}^{\omega}).$$

Here $p_{k}$ and $v_{k}$ are the IMU position and velocity in the world frame. The vector $u_{k}$ contains the magnetic field model coefficients defined in (15).

The corresponding error state is

$$\displaystyle\delta x_{k}^{\mathrm{p}} \displaystyle\triangleq[\delta x_{n,k}^{\top},\delta u_{k}^{\top}]^{\top},$$

$$\displaystyle\delta x_{n,k} \displaystyle\triangleq[\delta p_{k}^{\top},\delta v_{k}^{\top},\delta\varphi_{k}^{\top},\delta o_{k}^{a\top},\delta o_{k}^{\omega\top}]^{\top}.$$

Vector errors are additive, while the three-dimensional attitude error is defined by the world-frame left perturbation $R_{k}^{\mathrm{true}}=\operatorname{Exp}([\delta\varphi_{k}]_{\times})R_{k}$.

To estimate relative motion from measurements at different epochs, the filter augments the persistent state with a temporary local-reference pose $\xi_{r}=(p_{r},R_{r})$, which is a clone of a past navigation pose and contributes six error coordinates, $\delta\xi_{r}=[\delta p_{r}^{\top},\delta\varphi_{r}^{\top}]^{\top}$, with the same attitude-error convention. When the temporary pose exists, the augmented state and its error state are

$$\displaystyle x_{k} \displaystyle=(x_{k}^{\mathrm{p}},\xi_{r}),$$

$$\displaystyle\delta x_{k} \displaystyle=[(\delta x_{k}^{\mathrm{p}})^{\top},\delta\xi_{r}^{\top}]^{\top}.$$

The local-reference block is omitted when no local reference is active. The joint covariance $P_{k}=\text{cov}(\delta x_{k})$ includes all cross-covariances between the navigation errors, coefficient errors, and local-reference pose errors. Pose augmentation and removal are described in Section 4.4.

The local magnetic field model coefficients are fitted separately and are not included in the joint state.

### 4.2 Inertial Propagation

Define the bias-corrected IMU measurements $f_{k}=\tilde{a}_{k}-o_{k}^{a}$ and $\omega_{k}=\tilde{\omega}_{k}-o_{k}^{\omega}$. Over a sampling interval $\Delta t$, the nominal navigation state is propagated as

$$\displaystyle p_{k+1}^{-} \displaystyle=p_{k}+v_{k}\Delta t+\tfrac{1}{2}(R_{k}f_{k}+g^{W})\Delta t^{2},$$

$$\displaystyle v_{k+1}^{-} \displaystyle=v_{k}+(R_{k}f_{k}+g^{W})\Delta t,$$

$$\displaystyle R_{k+1}^{-} \displaystyle=R_{k}\operatorname{Exp}([\omega_{k}\Delta t]_{\times}).$$

The IMU biases, $o_{k}^{a}$ and $o_{k}^{\omega}$, are modeled by two independent random walk processes. Linearizing the inertial error dynamics and applying Van Loan discretization yields the navigation transition $F_{n,k}$ and process covariance $Q_{n,k}$; for details see [20, Ch. 7]. Map coefficients and pose clones have identity dynamics and no process noise. Thus, with identity and zero blocks sized to the active static states,

$$\displaystyle F_{k} \displaystyle=\operatorname{blkdiag}(F_{n,k},I),$$

$$\displaystyle P_{k+1}^{-} \displaystyle=F_{k}P_{k}^{+}F_{k}^{\top}+\operatorname{blkdiag}(Q_{n,k},0).$$

### 4.3 Magnetic Models and Updates

#### 4.3.1 Local Magnetic Model and Update

Within a small region around a reference pose, the local magnetic field is represented by the polynomial model [17], which is derived from a polynomial scalar potential and constrained to satisfy the divergence-free condition. For a polynomial model of degree $n$, the resulting linear representation has $N_{p}=n^{2}+4n+3$ coefficients and is of the following form:

$$B(s)=\Phi(s)\eta_{r},\qquad\Phi(s)\in\mathbb{R}^{3\times N_{p}},\quad\eta_{r}\in\mathbb{R}^{N_{p}},$$

where $s$ and $B(s)$ denote the position and magnetic field vector, both expressed in the body frame at reference epoch $r$, and $\eta_{r}$ denotes the local model coefficients.

Stacking the measurements of the local group $L$ into $y_{r}$ gives the linear model $y_{r}=A\eta_{r}+o^{m}+e_{r}$, with blocks $A_{i}=C_{i}\Phi(d_{i})$, $o^{m}_{i}=o^{m_{i}}$ for $i\in L$. The vector $e_{r}$ includes the sensor and modeling errors. A weighted least-squares fit yields

$$\hat{\eta}_{r}=P_{\eta_{r}}A^{\top}\Sigma_{\mathrm{fit}}^{-1}(y_{r}-o^{m}),$$

where $P_{\eta_{r}}\triangleq\text{cov}(\hat{\eta}_{r})=(A^{\top}\Sigma_{\mathrm{fit}}^{-1}A)^{-1}$ and $\Sigma_{\mathrm{fit}}\triangleq\text{cov}(e_{r})$.

A reference is accepted only if its normalized fit residual passes a chi-square test,

$$r_{\mathrm{fit}}^{\top}\Sigma_{\mathrm{fit}}^{-1}r_{\mathrm{fit}}\leq\chi^{2}_{3N_{L}-N_{p},\,1-\alpha_{\mathrm{fit}}}.$$

Here $r_{\mathrm{fit}}\triangleq y_{r}-A\hat{\eta}_{r}-o^{m}$ denotes the fit residuals and $N_{L}\triangleq|L|$ denotes the number of magnetometers in $L$. The accepted reference’s pose is then cloned into the joint state.

At a later epoch $k$, define the relative rotation and translation

$$R_{rk}\triangleq R_{b_{k}}^{b_{r}},\qquad t_{rk}=R_{r}^{\top}(p_{k}-p_{r}).$$

The position of the $i$th magnetometer in the reference frame and its measurement model are

$$\displaystyle s_{i,rk} \displaystyle=t_{rk}+R_{rk}d_{i},$$

$$\displaystyle y_{i,k} \displaystyle=h_{i,k}^{\mathrm{loc}}(x_{k};\eta_{r})+e_{i,k}^{\mathrm{loc}},$$

$$\displaystyle h_{i,k}^{\mathrm{loc}}(x_{k};\eta_{r}) \displaystyle\triangleq C_{i}R_{rk}^{\top}\Phi(s_{i,rk})\eta_{r}+o^{m_{i}}.$$

Here $e_{i,k}^{\mathrm{loc}}$ includes sensor noise and local model extrapolation errors. For the stacked measurements and an estimated $\hat{\eta}_{r}$, the effective noise covariance is

$$\Sigma_{\mathrm{loc},k}=\Sigma_{L,k}^{\mathrm{loc}}+J_{\eta,k}P_{\eta_{r}}J_{\eta,k}^{\top},$$

$$\text{where}$$

$$\displaystyle\Sigma_{L,k}^{\mathrm{loc}} \displaystyle=\operatorname{cov}(e_{L,k}^{\mathrm{loc}}),$$

$$\displaystyle e_{L,k}^{\mathrm{loc}} \displaystyle\triangleq[(e_{i_{1},k}^{\mathrm{loc}})^{\top},\ldots,(e_{i_{N_{L}},k}^{\mathrm{loc}})^{\top}]^{\top},$$

$$\text{and}$$

$$J_{\eta,k}=\begin{bmatrix}C_{i_{1}}R_{rk}^{\top}\Phi(s_{i_{1},rk})\\ \vdots\\ C_{i_{N_{L}}}R_{rk}^{\top}\Phi(s_{i_{N_{L}},rk})\\ \end{bmatrix}.$$

A reference is eligible for a local magnetic update after a minimum age, minRefAge. It is retired when its maximum age, maxRefAge, is exceeded. Eligible measurements undergo the innovation test in Section 4.4. After one update attempt, accepted or rejected, the reference is retired; a new reference can be formed at a later epoch.

#### 4.3.2 Global Magnetic Model and Update

The global magnetic field model represents the world-frame magnetic field. Following the reduced-rank scalar-potential Gaussian process representation used in magnetic SLAM [21], we write

$$B^{W}(s)=b_{0}+\sum_{j=1}^{M}a_{j}\nabla\phi_{j}(s)=W(s)u,$$

where $b_{0}$ denotes the background magnetic field, $u=[b_{0}^{\top},a_{1},\ldots,a_{M}]^{\top}$, and $W(s)=[I_{3},\nabla\phi_{1}(s),\ldots,\nabla\phi_{M}(s)]$. The functions $\phi_{j}$ are normalized Laplacian eigenfunctions on a fixed rectangular domain $\Omega$, ordered by increasing eigenvalue $\lambda_{j}$. A squared-exponential potential kernel gives the prior

$$\displaystyle u \displaystyle\sim\mathcal{N}(0,P_{u}^{0}),\quad P_{u}^{0}=\operatorname{blkdiag}(\sigma_{b}^{2}I_{3},\Lambda),$$

$$\displaystyle\Lambda_{jj} \displaystyle=\sigma_{p}^{2}(2\pi\ell^{2})^{3/2}\exp(-\ell^{2}\lambda_{j}/2),$$

where $\sigma_{b}$ is the prior standard deviation of each background field component, and $\ell$ and $\sigma_{p}$ are the potential length scale and standard deviation. The domain is specified before processing and remains fixed during navigation. Its extent and the number of basis functions determine the spatial detail represented by the map.

For magnetometer $i\in G$, the sensor position and its measurement model are

$$\displaystyle s_{i,k}^{W} \displaystyle=p_{k}+R_{k}d_{i},$$

$$\displaystyle y_{i,k} \displaystyle=h_{i,k}^{\mathrm{GP}}(x_{k})+e_{i,k}^{\mathrm{GP}},$$

$$\displaystyle h_{i,k}^{\mathrm{GP}}(x_{k}) \displaystyle\triangleq C_{i}R_{k}^{\top}W(s_{i,k}^{W})u_{k}+o^{m_{i}},$$

where $e_{i,k}^{\mathrm{GP}}$ includes sensor noise and an allowance for GP approximation error. For the stacked measurements, the effective noise covariance is

$$\displaystyle\Sigma_{k}^{\mathrm{GP}} \displaystyle=\operatorname{cov}(e_{k}^{\mathrm{GP}}),$$

$$\displaystyle e_{k}^{\mathrm{GP}} \displaystyle\triangleq[(e_{i_{1},k}^{\mathrm{GP}})^{\top},\ldots,(e_{i_{N_{G}},k}^{\mathrm{GP}})^{\top}]^{\top}.$$

Here $N_{G}\triangleq|G|$ denotes the number of magnetometers in $G$.

The global magnetic update is attempted at selected keyframes. The initial epoch is a keyframe. Subsequently, a new keyframe is selected after a prescribed number $N_{\text{\tiny{acc}}}$ of local updates have been accepted since the previous keyframe.

### 4.4 Filter Update and Cloned-Pose Management

For innovation $\nu=y-h(\hat{x})$, measurement model Jacobian $H$, and effective noise covariance $\Sigma$,

$$\displaystyle S \displaystyle=HP^{-}H^{\top}+\Sigma,\qquad K=P^{-}H^{\top}S^{-1},$$

$$\displaystyle\delta\hat{x} \displaystyle=K\nu,$$

$$\displaystyle\widetilde{P}^{+} \displaystyle=(I-KH)P^{-}(I-KH)^{\top}+K\Sigma K^{\top}.$$

The update is accepted only when $\nu^{\top}S^{-1}\nu\leq\chi^{2}_{d,1-\alpha}$, where $d$ is the innovation dimension and $\alpha$ is the chosen rejection probability. Vector corrections are additive; the current and cloned attitudes are corrected by left multiplication with $\operatorname{Exp}([\delta\hat{\varphi}]_{\times})$. The covariance is then reset as $P^{+}=J_{\mathrm{reset}}\widetilde{P}^{+}J_{\mathrm{reset}}^{\top}$, using the $SO(3)$ left Jacobian in each corrected attitude block.

When a pose is cloned, let $E$ select its position and attitude errors. The covariance augmentation is

$$P_{\mathrm{aug}}=\begin{bmatrix}P&PE^{\top}\\ EP&EPE^{\top}\end{bmatrix}.$$

Retiring a reference removes only the corresponding six coordinates, retaining the marginal covariance of all remaining states.

## 5 Experiments

### 5.1 Experimental Setup and Evaluation

We collected data using the handheld sensor rig shown in Fig. 2, which integrates a nine-magnetometer array and a stereo-inertial module. The rig uses a Bosch BMI160 IMU and nine PNI RM3100 magnetometers arranged over a $181\times 160\times 87$ mm array. The stereo camera records $640\times 480$-pixel images at 25 Hz with a 60-mm baseline. Both the magnetometer array and stereo-inertial module share a common system clock; during acquisition, IMU readings sampled at 200 Hz were interpolated to match the 100-Hz magnetometer timestamps. In total, three datasets were recorded on two floors of a building and in an underground parking lot, as summarized in Table 1. Each recording starts and ends at the same location. The trajectories and evaluation objectives are described below.

#### 5.1.1 Multi-loop

The three-lap square trajectory was collected on the fifth floor of a building, enabling assessment of position tracking along straight segments and heading estimation through 90° turns. Successive laps provide repeated visits to the same region, allowing us to assess the effect of loop closure in MISLAM.

#### 5.1.2 Single-loop

The single-loop trajectory, recorded over nearly two minutes in a large hall on the sixth floor of the same building, allows us to evaluate the magnitude of the accumulated errors in exploring unknown environments.

#### 5.1.3 Visually degraded

This dataset was collected in an underground parking lot with insufficient lighting. The experiment evaluates the ability of MISLAM to maintain tracking under poor illumination.

Table 1: Characteristics of the datasets

| Dataset | Duration (s) | Length (m) | Field magnitude std. (snapshot)^(a) ($\mu$T) | Field magnitude std.^(b) ($\mu$T) | Visual condition |
|---|---|---|---|---|---|
| Multi-loop | 94 | 90 | 1.23 | 5.38 | Good |
| Single-loop | 117 | 90 | 1.52 | 11.46 | Fair |
| Visually degraded | 153 | 120 | 2.55 | 15.57 | Poor |

- At each snapshot, we compute the standard deviation of the magnetic-field magnitudes measured by the nine magnetometers; the column reports the median of these values.

- We first average the nine calibrated magnetic-field vectors at each snapshot, then compute the standard deviation of the magnitude of this mean vector over the dataset.

Table 2: MISLAM settings for the three datasets

| Setting | Multi-loop | Single-loop | Visually degraded |
|---|---|---|---|
| Polynomial model degree $n$ | 2 |  |  |
| $\Sigma_{\text{fit}}$ ($\mu$T²) | $0.01^{2}\cdot I_{3N_{L}}$ |  |  |
| minRefAge | 40 ms |  |  |
| maxRefAge | 250 ms |  |  |
| Chi-square test rejection prob. $\alpha_{\mathrm{fit}}$ | 0.01 |  |  |
| Length scale $\ell$ | 1 m |  |  |
| $N_{\text{\tiny{acc}}}$ | 20 |  |  |
| Innovation rejection prob. $\alpha$ | 0.01 |  |  |
| *Dataset-specific* |  |  |  |
| $\Sigma_{L,k}^{\text{\tiny{loc}}}$ ($\mu$T²) | $0.03^{2}\cdot I_{3N_{L}}$ | $0.03^{2}\cdot I_{3N_{L}}$ | $0.07^{2}\cdot I_{3N_{L}}$ |
| Number of basis functions $M$ | 50 | 100 | 300 |
| $\sigma_{b}$ | 1 | 1 | 0.8 |
| $\sigma_{p}$ | 50 | 50 | 25 |
| $\Sigma_{k}^{\text{\tiny{GP}}}$ ($\mu$T²) | $0.1^{2}\cdot I_{3N_{G}}$ | $0.8^{2}\cdot I_{3N_{G}}$ | $0.4^{2}\cdot I_{3N_{G}}$ |

We use these datasets to compare MISLAM with MAINS, a state-of-the-art magnetic-inertial odometry [3], and OpenVINS, a visual-inertial odometry system [2]. Table 2 reports the MISLAM parameters used for each dataset. These parameters were manually tuned based on the estimated trajectories. The local group contains all magnetometers except the central one, which is reserved for the global group. We evaluate all methods offline and use endpoint closure error as the evaluation metric.

Figure 2: Handheld IMU–magnetometer-camera sensor rig with enlarged views of the three-dimensional nine-magnetometer array and the stereo-inertial module. The magnetometer array spans $181\times 160\times 87$ mm.

### 5.2 Experimental Results

Table 3 summarizes the endpoint closure errors for the three datasets, while Figs. 3 and 4 show the estimated trajectories and height profiles. MISLAM achieves a lower total closure error than MAINS in all three experiments, with reductions of 78.0%, 58.9%, and 45.7% for the multi-loop, single-loop, and visually degraded datasets, respectively. Its performance relative to OpenVINS depends on the trajectory and visual conditions, as discussed below.

In the multi-loop experiment, MISLAM achieves the smallest total and horizontal closure errors, at 0.274 m and 0.161 m, respectively. The corresponding errors are 1.248 m and 0.628 m for MAINS, and 0.989 m and 0.989 m for OpenVINS. As shown in Fig. 3(a), the MISLAM trajectories from successive laps exhibit less lateral separation than those of MAINS. MISLAM also reduces the vertical closure error from 1.079 m to 0.223 m, although OpenVINS provides the smallest vertical error, at 0.025 m. These observations are consistent with the benefit of retaining a global magnetic map to constrain accumulated drift when revisiting previously explored regions.

In the single-loop experiment, MISLAM reduces the total closure error from 3.831 m for MAINS to 1.576 m. Most of this improvement occurs in the horizontal plane, where the error decreases from 3.813 m to 1.568 m. The trajectory in Fig. 3(b) also follows the overall shape of the OpenVINS estimate more closely than the MAINS trajectory. OpenVINS nevertheless achieves the lowest total closure error, at 0.891 m. The larger MISLAM closure error relative to the multi-loop experiment is consistent with the more limited opportunities to revisit mapped regions during exploration, although the two datasets also differ in their trajectories and magnetic-field characteristics.

The visually degraded experiment illustrates the ability to continue tracking when visual measurements become unreliable. OpenVINS loses tracking in the poorly lit corridor and terminates at approximately 80 s, whereas both magnetic-inertial methods complete the recording. MISLAM achieves a horizontal closure error of 0.332 m, compared with 6.318 m for MAINS, a reduction of 94.7%. However, the height plot in Fig. 4(a) shows substantial drift in MISLAM: its vertical closure error is 3.486 m, exceeding the 1.315 m error of MAINS and dominating its total error of 3.502 m. Thus, the improvement in this experiment is primarily horizontal, and vertical drift remains a limitation.

Finally, Fig. 5 visualizes the estimated magnetic-field magnitude relative to that of the calibration field along the trajectories. These plots provide a qualitative view of the field representation in MISLAM. The multi-loop dataset repeatedly covers approximately the same region, allowing MISLAM to reuse previously acquired field information to correct accumulated drift. The resulting pose corrections are visible as discontinuities in the estimated trajectory at global magnetic updates.

(a) Multi-loop

(b) Single-loop

Figure 3: Trajectory overlays (top) and height estimates (bottom) for the multi-loop and single-loop experiments. Ellipses and error bars indicate $95\%$ uncertainty regions for the final horizontal position estimates and $95\%$ uncertainty intervals for the final height estimates, respectively. The magenta cross marks the starting point.

(a)

(b) Location 1

(c) Location 2

(d) Location 3

(e) Location 4

(f) Location 5

(g) Location 6

Figure 4: Visually degraded experiment. (a) Trajectory overlay (top) and height estimates (bottom). Scene images (b)–(g) correspond to numbered locations 1–6 in (a), respectively. OpenVINS lost tracking in the poorly lit corridor and terminated around 80 s.

Table 3: Endpoint closure errors across three experiments

| Experiment | Algorithm | Total | Horizontal | Vertical |
|---|---|---|---|---|
|  |  | (m) | (m) | (m) |
| Multi-loop | MAINS | 1.248 | 0.628 | 1.079 |
|  | MISLAM | 0.274 | 0.161 | 0.223 |
|  | OpenVINS | 0.989 | 0.989 | 0.025 |
| Single-loop | MAINS | 3.831 | 3.813 | 0.364 |
|  | MISLAM | 1.576 | 1.568 | 0.163 |
|  | OpenVINS | 0.891 | 0.883 | 0.119 |
| Visually degraded | MAINS | 6.453 | 6.318 | 1.315 |
|  | MISLAM | 3.502 | 0.332 | 3.486 |
|  | OpenVINS^(†) | – | – | – |

^(†)OpenVINS terminates early in the visually degraded environment.

Figure 5: Estimated GP magnetic-field magnitude evaluated along the estimated trajectories and displayed in the horizontal plane. Colors indicate the magnitude of the final posterior mean relative to that of the calibration field. Each panel uses its own color scale.

## 6 CONCLUSIONS

This letter presents MISLAM, a tightly coupled magnetic–inertial SLAM system that uses an IMU and a nine-magnetometer array, without relying on external odometry or platform-specific motion assumptions. Offline evaluation on three datasets collected with a handheld sensor rig shows that MISLAM reduces total endpoint closure error by $45.7\%$–$78.0\%$ relative to MAINS, achieving a total closure error of 0.274 m in the multi-loop experiment. In the visually degraded experiment, MISLAM continued tracking throughout the recording after OpenVINS lost tracking and achieved a horizontal closure error of 0.332 m. These results support the potential of magnetic-inertial SLAM for indoor localization under poor illumination. However, the vertical closure error of 3.486 m in this experiment shows that accurate horizontal closure does not necessarily imply accurate three-dimensional localization. Future work will investigate the causes of vertical drift, improve height estimation, explore alternative magnetic-field models, and integrate the system into existing multisensor-fusion frameworks for field robots.
