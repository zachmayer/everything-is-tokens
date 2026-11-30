---
url: https://arxiv.org/abs/2611.01632v1
published: 2026-11-01T06:36:26+00:00
source: arxiv
domain: science
license: CC-BY-4.0
---

# A Planar Switching Neuron Shares Logarithmic First-Spike Latency with Its Three-Dimensional Parent But Not Its Onset Mechanism

Can a reduced neuron model reproduce first-spike latency scaling while changing how a stimulus initiates sustained firing? We compare a piecewise-linear planar Neurosimilator with its three-dimensional parent. Both exhibit logarithmic latency dependence over the investigated input intervals, with different fitted coefficients. The mechanisms differ. In the parent, sustained spiking and a stable resting focus coexist in a spiking–rest bistability regime. An abrupt step accesses spiking, while slow stimulation can retain rest at the same final input. Its step-induced firing threshold is therefore an operational basin-access threshold below the saddle-node limit point, not a loss of equilibrium stability. In the planar model, the resting equilibrium instead reaches a switching boundary while its subthreshold eigenvalues remain negative. We derive the planar latency law from this boundary approach. The model generates repetitive excursions without an imposed reset and admits exact trajectories within six switching regions. Similar measured latency scaling thus coexists with different mechanisms of access to firing. Validating a reduced model’s mechanism of excitability requires examination of stimulus protocol and attractor access alongside equilibrium structure and spike timing.

## 1 Introduction

Low-dimensional neuron models help us understand how neurons cross a firing threshold, generate spikes, and recover. Their value depends on what they retain. Classical models such as the FitzHugh–Nagumo and McKean systems simplify neuronal dynamics while preserving selected features of excitability [2, 3]. Yet reproducing a voltage trace does not establish that a model preserves the mechanism behind it. This distinction matters when we use reduced models to explain neuronal responses as well as predict them [12]. First-spike latency provides a concrete example. Two models may show a similar dependence of latency on input even though different processes govern access to sustained firing. A firing threshold measured with abrupt steps need not mark a bifurcation. In a spiking–rest bistability regime, a stable resting equilibrium and a sustained-spiking attractor coexist at the same input. A change in stimulus protocol can therefore select a different attractor without destabilizing rest. Latency must therefore be interpreted together with the preparation protocol, attractor access, and equilibrium stability. Electronic neurons provide a useful setting for this comparison because their circuit elements implement identifiable feedback pathways. These pathways represent neuronal functions rather than individual ion channels. Piecewise-linear formulations also allow exact trajectory calculations between switching events, making the stages of spike generation accessible to analysis [4, 5]. Such models complement broader efforts to construct artificial neurons with diverse firing responses [6, 7, 8]. Here, we compare the three-dimensional Neurosimilator [9] with the two-variable switching model introduced in the companion study [10]. The parent combines smooth regenerative feedback with voltage-controlled switching. The planar model replaces its fast depolarizing state with an instantaneous threshold-activated term. This is a heuristic reformulation, not an asymptotic reduction of the parent equations or a reduction of Hodgkin–Huxley channel kinetics [11, 12]. We ask whether it retains the measured latency dependence while changing how the stimulus initiates firing. The distinction between two input thresholds is essential. In the parent, $I_{\mathrm{th},\mathrm{3D}}=0.20874~\mathrm{V\,s^{-1}}$ is the step-induced firing threshold for the preparation protocol used here. For inputs in the studied interval above this basin-access threshold, an abrupt step can initiate sustained spiking while a sufficiently slow ramp to the same final input leads to accommodation at a stable resting focus. The latency measurements concern a short input interval in this spiking–rest bistability regime, below the equilibrium limit point $I_{\mathrm{LP}}\simeq 0.296427~\mathrm{V\,s^{-1}}$. They do not probe firing onset at the fold. In the planar model, the reference threshold instead marks the loss of admissibility of the subthreshold equilibrium at a switching boundary. We compare voltage excursions, the full-range frequency–current response, and step-induced first-spike latency. Both models exhibit logarithmic latency dependence over the investigated intervals, with different fitted coefficients. We derive the planar law from the approach to the switching boundary; we do not infer a corresponding mechanism or an asymptotic law for the parent from its finite-range fit. The saddle-node-on-invariant-circle (SNIC) interpretation of the parent’s full-range frequency response is a separate issue from access to an existing spiking attractor in the latency experiment. The planar reformulation makes the relation between switching dynamics and spike timing analytically accessible. Comparison with the parent then exposes a limit to what similar latency scaling establishes: it need not preserve protocol-dependent access to firing or spiking–rest bistability. Validation of a reduced neuronal model must therefore address the stimulus history and attractors reached, as well as the measured timing response and local equilibrium structure.

## 2 Planar switching model

The reduced model tracks a voltage-like variable $v$ and a recovery variable $k$:

$$\displaystyle\!\!\dot{v}\!=\!I\!-\!Av\!+\!P\Theta(v\!-\!v_{\mathrm{th}})\!-\!Gk\!-\!E(k-v_{\mathrm{th}})\Theta(k\!-\!v_{\mathrm{th}})$$

$$\displaystyle\!\!\dot{k}\!=\!Fv_{s}\Theta(v\!-\!v_{\mathrm{ref}})\!-\!Fk\!+\!F(v_{\mathrm{th}}\!-\!k)\Theta(k\!-\!v_{\mathrm{th}})$$

Here, $\Theta$ denotes the Heaviside step function and $P=F(v_{s}-V_{0})$, where $V_{0}=1~\mathrm{V}$ serves as the circuit reference. The input $I$ represents the injected current normalized by membrane capacitance. Because of this scaling, its unit is voltage per unit time rather than current. Throughout this study, we fix the parameters as:

$$\begin{split}&v_{\mathrm{th}}=0.7~\mathrm{V},\quad v_{\mathrm{ref}}=3.3~\mathrm{V},\quad v_{s}=7.5~\mathrm{V},\\ &A=0.02~\mathrm{ms}^{-1},\ E=20~\mathrm{ms}^{-1},\ F=0.4~\mathrm{ms}^{-1},\\ &G=0.2~\mathrm{ms}^{-1}\end{split}$$

These mathematical terms map directly to circuit-level leakage, threshold-activated depolarization, recovery, and repolarization; they are not intended to represent specific physiological sodium or potassium currents. Crucially, Equations (1) and (2) do not rely on an imposed reset mechanism. Instead, the piecewise-defined dynamics route the trajectory through a large depolarizing excursion, followed by repolarization and subsequent recovery. The boundaries defined by $v=v_{\mathrm{th}}$, $v=v_{\mathrm{ref}}$, and $k=v_{\mathrm{th}}$ slice the phase plane into six distinct linear regions, where a standard firing cycle steps sequentially through:

$$R_{1}\to R_{2}\to R_{3}\to R_{4}\to R_{5}\to R_{6}\to R_{1}$$

## 3 What the reduction preserves

A direct comparison between the parent 3D model [9] and the planar model introduced in the companion letter [10] is illustrated in Figure 1. Because the individual voltage traces in panel (A) are normalized separately, this panel evaluates waveform morphology and timing rather than physical amplitude. While both traces display a pronounced excursion followed by a recovery phase, the similarities end there; the 2D event is visibly sharper, and their recovery trajectories operate on distinct timescales. To establish a dimensionless metric for the applied drive, we define the relative distance-from-threshold as:

$$\mu_{j}=\frac{I_{j}-I_{c,j}}{I_{c,j}},\qquad j\in\{\mathrm{3D},\mathrm{2D}\}$$

where $I_{c,\mathrm{3D}}=I_{\mathrm{th},\mathrm{3D}}=0.20874~\mathrm{V\,s^{-1}}$ is the step-induced basin-access threshold, and $I_{c,\mathrm{2D}}=I_{\mathrm{th},\mathrm{2D}}=Av_{\mathrm{th}}=0.014~\mathrm{V\,ms^{-1}}$ is the planar switching threshold. In particular, $I_{c,\mathrm{3D}}\neq I_{\mathrm{LP}}$. Equation (5) expresses distance from each model’s stated reference threshold; it does not identify these thresholds with the same dynamical event. The native input units differ between the models. Panel (B) plots the event rate under constant input over the full input range displayed, rather than only the narrow spiking–rest bistability interval used for latency. Discussion of the parent’s SNIC and limit-point structure belongs to this broader frequency–current response; it must not be transferred to the step-induced threshold used in the latency experiment. Although both rates scale upward with $\mu$, their gains diverge by more than an order of magnitude across the illustrated ranges. Specifically, the 2D model approaches $80~\mathrm{Hz}$ while the 3D model stays below roughly $7~\mathrm{Hz}$. Ultimately, the reduction captures the directional trend of the input-output response, rather than its exact quantitative gain.

Figure 1: Comparison of the 3D and 2D models. (A) Normalized voltage amplitude versus time. The inset resolves the sharp 2D excursion over $0$–$15~\mathrm{ms}$. The 3D trace reaches its maximum later and follows a different recovery path. (B) Event rate over the full input range shown, plotted against $\mu=(I-I_{c})/I_{c}$ as defined in Eq. (5). The reference inputs are $I_{c,\mathrm{3D}}=0.20874~\mathrm{V\,s^{-1}}$ and $I_{c,\mathrm{2D}}=0.014~\mathrm{V\,ms^{-1}}$, not the parent’s fold input. The 2D response has a much larger gain over the plotted range. (C) Step-induced first-spike latency versus $-\ln\mu$. The parent data concern a short interval above its basin-access threshold and below $I_{\mathrm{LP}}$, within the spiking–rest bistability regime. They are not a near-fold latency measurement. The straight lines are $T_{\mathrm{FSL}}^{\mathrm{3D}}\simeq(-527-99.2\ln\mu)~\mathrm{ms}$ and $T_{\mathrm{FSL}}^{\mathrm{2D}}\simeq(42.1-49.7\ln\mu)~\mathrm{ms}$ over the intervals shown. Black and red denote the 3D and 2D models, respectively.

Panel (C) shows the first-spike latency, which is distinct from the mean interspike interval during repetitive firing. Assuming a constant input step initiates at $t=t_{\mathrm{step}}$ and the initial upward threshold crossing happens at $t=t_{1}$, the latency is given by:

$$T_{\mathrm{FSL}}=t_{1}-t_{\mathrm{step}}$$

Isolating the first spike is important in the parent. The initial step accesses the spiking attractor from the prepared resting state, whereas subsequent spikes follow the established oscillatory trajectory. Their transit times need not agree. Averaging the first latency with subsequent interspike intervals would mix distinct observables. For the parent, the measured latency is referenced to the operational threshold $I_{\mathrm{th},\mathrm{3D}}=0.20874~\mathrm{V\,s^{-1}}$, not the equilibrium limit point. At inputs in the studied spiking–rest bistability interval, an abrupt step initiates sustained firing, whereas a slow ramp to the same final input allows accommodation towards a stable focus. We use *basin-access threshold* to describe the lowest step amplitude that accesses sustained spiking for this preparation protocol. Its value is specific to the baseline state and step protocol used in the latency experiment. It is not a universal boundary for the existence of the oscillatory attractor and need not coincide with a saddle-node or Hopf bifurcation. Across the resolved interval, the parent latency data vary approximately linearly with $-\ln\mu_{\mathrm{3D}}$. The fitted coefficients are approximately $99.2~\mathrm{ms}$ in the parent and $49.7~\mathrm{ms}$ in the planar model. Similar functional form does not imply equal latency or a common mechanism. In particular, we do not interpret the parent fit as passage through a saddle-node bottleneck at $I_{\mathrm{LP}}$, since the latency experiment concerns a different operational regime.

## 4 Similar latency scaling with different access to firing

In the planar subthreshold region, the switching terms vanish, and the resting equilibrium is

$$(v^{*},k^{*})=(I/A,0)$$

Its eigenvalues remain $-A$ and $-F$ as input increases. At

$$I=I_{\mathrm{th}}=Av_{\mathrm{th}}=0.014~\mathrm{V\,ms^{-1}}$$

the stable node reaches $v=v_{\mathrm{th}}$ and ceases to be admissible. The continuation $v^{*}=I/A$ then lies outside the subthreshold region: no equilibrium pair collides and neither eigenvalue vanishes. Figure 2 shows the resulting switching cycle.

Figure 2: Planar firing cycle through the six switching regions. At $I=2I_{c,\mathrm{2D}}$, the orbit follows Eq. (4); arrows indicate motion. Dashed lines mark $v=v_{\mathrm{th}}$, $v=v_{\mathrm{ref}}$, and $k=v_{\mathrm{th}}$. Boundary crossings were located with event-resolved DOP853 integration; plotting uses a separate sampling grid.

During the long subthreshold transit in $R_{1}$, $k$ relaxes towards zero, reducing the voltage equation to

$$\dot{v}=I-Av$$

Starting from $v_{0}$, this approximation gives the threshold-crossing time

$$t_{1}=\frac{1}{A}\ln\!\left(\frac{I-Av_{0}}{I-Av_{\mathrm{th}}}\right)$$

For $v_{0}$ a fixed distance below $v_{\mathrm{th}}$, as $I\to I_{\mathrm{th}}^{+}$,

$$t_{1}=-\frac{1}{A}\ln\mu_{\mathrm{2D}}+O(1)$$

The predicted coefficient, $1/A=50~\mathrm{ms}$, agrees closely with the fitted value of $49.7~\mathrm{ms}$ in Figure 1(C). The parent’s similar empirical latency dependence concerns a different mechanism. Its step-induced basin-access threshold, $I_{\mathrm{th},\mathrm{3D}}=0.20874~\mathrm{V\,s^{-1}}$, lies in a spiking–rest bistability regime: an abrupt step accesses sustained spiking, whereas a slow ramp to the same input allows accommodation at a stable focus. Figure 3 places this regime below the equilibrium fold at $I_{\mathrm{LP}}\simeq 0.296427~\mathrm{V\,s^{-1}}$. The zero eigenvalue at that fold does not explain the latency experiment near the lower basin-access threshold. The relevant contrast is therefore protocol-dependent attractor selection in the parent versus loss of equilibrium admissibility in the planar model. The equilibrium plots provide structural context, not a basin map; the shared logarithmic fits alone do not identify a common mechanism.

Figure 3: Equilibrium structure and the distinction between basin access and the fold. (A) Parent equilibrium coordinates $v^{*}$ (black) and $w^{*}$ (red): solid curves denote the stable branch and dotted curves the saddle branch. The dashed line marks $I_{\mathrm{LP}}=0.296427~\mathrm{V\,s^{-1}}$; the inset enlarges its neighbourhood. This fold is distinct from the step-induced threshold $I_{\mathrm{th},\mathrm{3D}}=0.20874~\mathrm{V\,s^{-1}}$ used in Figure 1(C). (B) The planar equilibrium $v^{*}=I/A$, $k^{*}=0$, reaches its admissibility boundary at $I_{\mathrm{th}}=Av_{\mathrm{th}}=0.014~\mathrm{V\,ms^{-1}}$. The red dotted segment is a virtual continuation, not an equilibrium of the full switched system. (C) Largest real part of the parent equilibrium eigenvalues. The inset resolves the approach to zero near the fold; the open circle marks the limit point, not the basin-access threshold. (D) Planar subthreshold eigenvalues $-A=-0.02~\mathrm{ms^{-1}}$ and $-F=-0.4~\mathrm{ms^{-1}}$. Open endpoints indicate limits from below, not Jacobians on the switching surface. Input and eigenvalue units are $\mathrm{V\,s^{-1}}$ and $\mathrm{s^{-1}}$ in (A,C), and $\mathrm{V\,ms^{-1}}$ and $\mathrm{ms^{-1}}$ in (B,D).

## 5 Circuit realization, limits, and interpretation

The planar dynamical equations map directly onto the compact hardware platform, illustrated in Supplementary Figure S1. Threshold tracking and recovery mechanisms are handled by discrete switching and comparator stages, with the entire printed circuit board powered via a standard USB-C interface. While this physical implementation demonstrates that the two-variable switching framework is readily realizable using off-the-shelf electronic components, it serves as a functional analog; it does not map the underlying mathematical terms onto literal biophysical ion currents. The circuit schematic of the 2D model can be found in the companion manuscript [10] and in [14]. The signal provided by the electronic circuit has been compared with the numerical and stepwise closed-form solutions of the ordinary differential equations (ODEs) (see Figure 4).

Figure 4: Piecewise-linear neuron model with analytical and hardware realisation. This figure compares the numerical solution of the ODEs (in blue), the stepwise closed-form solution (in red), and the measured signal from the electronic implementation documented in Supplementary Figure S1. This comparison concerns agreement between the planar model and its implementation; it does not establish equivalence with the three-dimensional parent or biological neurons. These results were obtained at much higher input levels, which accounts for the difference in spike shape compared with Fig. 1A

Several scope boundaries constrain the claims made in this work. Foremost, the dimensional reduction is fundamentally heuristic: it is engineered to capture specific input-output response characteristics, but it sacrifices the true 3D bifurcation topology, the quantitative frequency-current gain profile, and the broader spectrum of complex periodic, quasiperiodic, or chaotic behaviors. Furthermore, because the model relies heavily on multiple Heaviside step functions, precise numerical event localization becomes paramount. Utilizing a coarse, fixed integration step introduces localized boundary-crossing shifts that can rapidly degrade the integrity of simulated spike timings. An additional limitation stems from the fact that the piecewise analytical calculations remain exact only within the interior of each linear domain. Approximations made when solving for crossing times inevitably inject phase errors that accumulate over time, an issue that becomes particularly pronounced under high-drive conditions. The parent latency fit is empirical and concerns protocol-dependent access to firing in the spiking–rest bistability regime. It neither locates a bifurcation nor characterizes asymptotic dynamics at the higher-input equilibrium fold. Dropping the third state introduces a puzzle that this comparison leaves open: which specific responses rely on that state’s dynamics, and to what extent can a basic history-dependent term win back that influence? Because the remaining recovery variable still holds temporal information, it would be wrong to call the planar model memoryless. Instead, it simply bypasses a specific internal dynamical loop. The preliminary role of $w$ in step-versus-ramp selection motivates studying this omitted history dependence. To illustrate how eliminating a relaxing state can introduce memory, consider a local linear representation, $\dot{\widetilde{w}}=a\widetilde{v}-b\widetilde{w}$ (where $b>0$). Integrating this yields:

$$\widetilde{w}(t)=e^{-bt}\widetilde{w}(0)+a\int_{0}^{t}e^{-b(t-s)}\widetilde{v}(s)ds$$

This expression retains both the initial internal state and the voltage history. It illustrates the memory introduced by elimination under the stated local linear approximation; it is not an exact closure of the nonlinear parent or a proof of the mechanism of basin selection. Using delayed representations for recovery dynamics is not entirely new; Paraskevov explored a delayed representation in a Morris–Lecar reduction [15]. This brings up the next obvious question: how well can a basic memory term restore a response that the instantaneous model wipes out? A follow-up study will evaluate accommodation and the sustained firing range across three setups: the parent model, the planar version, and the planar model equipped with linear delayed feedback. This comparison will test whether recovering sensitivity to stimulus history changes the input range supporting sustained firing. For now, this Letter maps out the structural differences that any future functional recovery must be measured against. A two-variable delay model requires a history state and therefore no longer has a strictly two-dimensional phase space.

## 6 Conclusion

The planar Neurosimilator retains large spike-like excursions and an event rate that increases with input, but its waveform timing and frequency–current gain differ substantially from those of its three-dimensional parent. Both models exhibit logarithmic first-spike latency dependence over the investigated intervals, with different fitted coefficients. The shared functional form does not establish a common mechanism of access to firing. In the parent latency experiment, $I_{\mathrm{th},\mathrm{3D}}=0.20874~\mathrm{V\,s^{-1}}$ is a step-induced basin-access threshold in a spiking–rest bistability regime, where sustained spiking and a stable resting focus coexist. An abrupt step initiates firing, while slow stimulation permits accommodation. This threshold is distinct from the higher-input saddle-node limit point and is not a loss of equilibrium stability. In the planar model, the resting equilibrium instead becomes inadmissible at a switching boundary. We derive its logarithmic latency law from the approach to that boundary. The gain from the reformulation is analytical access to the switching stages and a concrete account of what similar timing responses fail to preserve. Validation of a reduced neuronal model must address stimulus preparation and attractor selection alongside spike timing and equilibrium structure. The parent’s full-range frequency response and its SNIC interpretation remain distinct from the finite-range basin-access latency experiment. Preliminary observations implicate the eliminated variable $w$ in protocol-dependent selection, but do not yet establish the controlling basin geometry. A subsequent study will test which history-dependent responses a simple memory representation can recover and at what cost to sustained firing.

## CRediT authorship contribution statement

The authors contributed equally to the work.

## Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have influenced the work reported in this paper.

## Data and code availability

The code used to generate and analyse the results is available at https://gitlab.ulb.be/vshlyons/2d-neurosimilator. PCB photos of the 3D model circuit can be seen in [9] and [14].

## Supplementary material

### Stagewise solution expressions

Stage 1

$$k=k_{0}e^{-Ft},\quad v=\left[v_{0}-\frac{I}{A}+\frac{Gv_{\mathrm{th}}}{A-F}\right]e^{-At}+\frac{I}{A}-\frac{Gv_{\mathrm{th}}}{A-F}e^{-Ft}$$

Stage 2

$$\displaystyle k \displaystyle=k_{t_{1}}e^{-Ft},$$

$$\displaystyle v \displaystyle=\frac{k_{t_{1}}G}{F-A}\left(e^{-Ft}-e^{-At}\right)+\left(v_{\mathrm{th}}-\frac{I+F(v_{s}-1)}{A}\right)e^{-At}+\frac{I+F(v_{s}-1)}{A}.$$

Stage 3

$$\displaystyle k \displaystyle=v_{s}+(k_{t_{2}}-v_{s})e^{-Ft},$$

$$\displaystyle v \displaystyle=\left(v_{\mathrm{ref}}-\frac{I+F(v_{s}-1)}{A}+\frac{G(k_{t_{2}}-v_{s})}{A-F}+\frac{Gv_{s}}{A}\right)e^{-At}$$

$$\displaystyle\quad-\frac{G(k_{t_{2}}-v_{s})}{A-F}e^{-Ft}+\frac{I+F(v_{s}-1)}{A}-\frac{Gv_{s}}{A}$$

Stage 4

$$\displaystyle k=\ \displaystyle\frac{v_{\mathrm{th}}+v_{s}}{2}+\frac{v_{\mathrm{th}}-v_{s}}{2}e^{-2Ft},$$

$$\displaystyle v=\ \displaystyle\frac{(v_{s}-v_{\mathrm{th}})(G+E)}{2(2F-A)}\left(e^{-At}-e^{-2Ft}\right)$$

$$\displaystyle+\left(v_{t_{3}}-\frac{I+F(v_{s}-1)}{A}-\frac{v_{s}(G+E)+v_{\mathrm{th}}(G-E)}{2A}\right)e^{-At}+\frac{I+F(v_{s}-1)}{A}$$

$$\displaystyle-\frac{v_{s}(G+E)+v_{\mathrm{th}}(G-E)}{2A}$$

Stage 5

$$\displaystyle k \displaystyle=\left(k_{t_{4}}-\frac{v_{\mathrm{th}}}{2}\right)e^{-2Ft}+\frac{v_{\mathrm{th}}}{2},$$

$$\displaystyle v \displaystyle=\left(k_{t_{4}}-\frac{v_{\mathrm{th}}}{2}\right)\frac{G+E}{2F-A}\left(e^{-2Ft}-e^{-At}\right)+\left(v_{\mathrm{ref}}-\frac{I+F(v_{s}-1)}{A}+\frac{v_{\mathrm{th}}(E-G)}{2A}\right)e^{-At}$$

$$\displaystyle\quad+\frac{I+F(v_{s}-1)}{A}+\frac{v_{\mathrm{th}}(E-G)}{2A}$$

Stage 6

$$\displaystyle k \displaystyle=\left(k_{t_{5}}-\frac{v_{\mathrm{th}}}{2}\right)e^{-2Ft}+\frac{v_{\mathrm{th}}}{2},$$

$$\displaystyle v \displaystyle=\left(k_{t_{5}}-\frac{v_{\mathrm{th}}}{2}\right)\frac{G+E}{2F-A}\left(e^{-2Ft}-e^{-At}\right)+v_{\mathrm{th}}e^{-At}+\left(\frac{I}{A}+\frac{v_{\mathrm{th}}(E-G)}{2A}\right)\left(1-e^{-At}\right)$$

Figure S1: Electronic implementation of the planar model. Photograph of the printed circuit board containing the switching and recovery stages. The board uses USB-C power. The photograph documents the hardware implementation; comparison of its measured voltage signal with the model is presented in Figure 4.
