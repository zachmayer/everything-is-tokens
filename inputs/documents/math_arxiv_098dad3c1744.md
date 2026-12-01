---
url: https://arxiv.org/abs/2611.25161v1
published: 2026-11-18T20:38:01+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# Small-Gain Analysis of Robust Event-Triggered Extremum Seeking for Scalar Maps

## Abstract

We study a sample-and-hold implementation of gradient extremum seeking for a scalar quadratic map in which the control signal is refreshed only when an event occurs. The event generator acts on the demodulated gradient signal as it is actually measured, rather than on its averaged version, and contains a strictly positive offset, following the small-gain philosophy for robust event-triggered control. Rather than invoking averaging theorems, we work directly with the exact dynamics of the parameter estimation error. In the scalar setting, the demodulated gradient has an explicit sinusoidal structure, which is exploited through a change of variables that absorbs the zero-mean oscillatory perturbation, together with a quadratic Lyapunov function and the persistence of excitation of the probing signal. For a sufficiently fast dither, the estimation error is shown to decay exponentially to a residual neighborhood of the origin whose size is quantified by the dither amplitude and frequency, and by the relative threshold and the offset of the event generator. All constants, including the input-to-state stability gain of the extremum seeking loop, the admissible dither frequency and the positive lower bound on the time between two consecutive events, are given in closed form, so that Zeno behavior is excluded. A simulation example illustrates the results.

## I INTRODUCTION

Extremum seeking (ES) is a non-model-based adaptive technique that drives the input of an uncertain map toward the point where the output is optimal, using nothing more than output measurements and a periodic probing signal [1, 2, 3]. After the stability proof in [2], the method has been extended in several directions, including multi-parameter and Newton-type schemes [4], maps with delays and distributed-parameter actuation [5, 6], and applications such as source seeking with autonomous vehicles [7].

When the optimizer runs on an embedded or networked platform, refreshing the control input continuously or at a fixed fast rate squanders bandwidth and processor time. Event-triggered control replaces time-driven updates by state-driven ones: the actuator value is recomputed only when a prescribed triggering condition fails [8, 9]. The idea has been developed, among many other settings, for nonlinear systems with dynamic triggers [10]. Bringing event-triggered updates into ES is more recent: the gradient scheme of [11] was followed by a Newton-type version [12], by a discrete-time multivariable formulation [13], and by game-theoretic settings in which several players seek a Nash equilibrium [14]. All of these works share one methodological choice: the trigger is designed on the *average* model, and the behavior of the true oscillating loop is inferred afterwards from averaging theorems.

Here we take a different path, motivated by the small-gain approach to robust event-triggered control of nonlinear systems [15, 16], which rests on input-to-state stability (ISS) and on the small-gain theory for interconnections [17]. We regard the event-triggered ES loop as the feedback interconnection of two blocks: the dynamics of the parameter estimation error, and the event generator. The sampling error and the oscillations produced by the dither enter this interconnection as disturbances. We focus on the scalar (single-input) case, for which the demodulated gradient admits a fully explicit sinusoidal decomposition and all the constants of the analysis can be written in closed form. The contributions are:

- a static triggering rule with a positive offset, evaluated on the measured gradient estimate itself (not on its average), which tolerates the persistent oscillatory perturbations that are intrinsic to ES;

- an ISS estimate of the ES dynamics with respect to the sampling error, derived on the exact error equation, without averaging, through the sign structure and the persistence of excitation of the demodulated gradient;

- a small-gain condition coupling the ISS gain of the ES dynamics with the gain of the event generator, which yields local exponential practical stability and an explicit residual set;

- a closed-form, uniform lower bound on the inter-event times, which rules out Zeno behavior.

The results are the scalar specialization of a multivariable theory developed by the authors; in the scalar case the extra assumptions on probing frequencies and gain structure disappear and every constant becomes transparent.

Notation: $|\cdot|$ is the absolute value, $\operatorname{sgn}(\cdot)$ the sign function and $\mathbb{N}=\{0,1,2,\ldots\}$. For a function $f$ and an interval $I$, $\sup_{I}|f|:=\sup_{\tau\in I}|f(\tau)|$.

## II PROBLEM STATEMENT

We consider the scalar static map

$$y(t)=Q(\theta(t))=Q^{\ast}+\frac{H^{\ast}}{2}\left(\theta(t)-\theta^{\ast}\right)^{2}\,,$$

where $\theta(t)\in\mathbb{R}$ is the input that can be manipulated in real time, $y(t)\in\mathbb{R}$ is the measured output, $\theta^{\ast}\in\mathbb{R}$ is the optimizer, $Q^{\ast}=Q(\theta^{\ast})$ is the optimal value and $H^{\ast}\in\mathbb{R}$ is the curvature (second derivative) of the map.

###### Assumption 1

The constants $\theta^{\ast}$, $Q^{\ast}$ and $H^{\ast}$ are unknown, but $H^{\ast}\neq 0$ and $\operatorname{sgn}(H^{\ast})$ is known.

Since any smooth map with a nondegenerate extremum agrees with (1) up to second order near $\theta^{\ast}$, the quadratic model captures the local behavior of general scalar ES problems while keeping the demodulated signal explicitly computable. When $H^{\ast}>0$ the task is to minimize $Q$, and when $H^{\ast}<0$ the task is to maximize it; in both cases $\theta(t)$ must be steered to a small vicinity of $\theta^{\ast}$. We write

$$h:=|H^{\ast}|>0\,.$$

## III EVENT-TRIGGERED EXTREMUM SEEKING

### III-A Probing, Demodulation and Error Variable

The scheme is depicted in Fig. 1. A single sinusoid is used both to perturb the input and to demodulate the output [3]:

$$S(t)=M(t)=a\sin(\omega t)\,,\quad a>0\,,\quad\omega>0\,,$$

with period

$$T:=\frac{2\pi}{\omega}\,.$$

The dither is superimposed on the current estimate of the optimizer, $\theta(t)=\hat{\theta}(t)+S(t)$, where $\hat{\theta}(t)$ is the state of an integrator. With the estimation error

$$\tilde{\theta}(t):=\hat{\theta}(t)-\theta^{\ast}\,,$$

one has $\theta(t)-\theta^{\ast}=\tilde{\theta}(t)+S(t)$ and, from (1),

$$y(t)=Q^{\ast}+\frac{H^{\ast}}{2}\tilde{\theta}^{2}(t)+H^{\ast}S(t)\tilde{\theta}(t)+\frac{H^{\ast}}{2}S^{2}(t)\,.$$

Fig. 1: Robust event-triggered extremum seeking for a scalar map. The event generator monitors the measured gradient estimate $\hat{G}(t)$ and releases a new sample $\hat{G}(t_{k})$ to the zero-order hold (ZOH) only when the triggering condition is violated.

### III-B Structure of the Gradient Estimate

The gradient estimate is obtained by demodulation,

$$\hat{G}(t):=M(t)y(t)\,.$$

Multiplying (6) by $M(t)=S(t)=a\sin(\omega t)$ and using the identities $2\sin^{2}(\omega t)=1-\cos(2\omega t)$ and $4\sin^{3}(\omega t)=3\sin(\omega t)-\sin(3\omega t)$, we arrive at the exact decomposition

$$\hat{G}(t)=\frac{a^{2}}{2}H^{\ast}\beta(t)\,\tilde{\theta}(t)+d_{q}(t,\tilde{\theta}(t))+\Delta(t)\,,$$

where

$$\beta(t) :=1-\cos(2\omega t)=2\sin^{2}(\omega t)\in[0,2]\,,$$

$$d_{q}(t,\tilde{\theta}) :=\frac{a}{2}H^{\ast}\sin(\omega t)\,\tilde{\theta}^{2}\,,$$

$$\Delta(t) :=S(t)\left(Q^{\ast}+\frac{H^{\ast}}{2}S^{2}(t)\right)$$

$$\ =a\left(Q^{\ast}+\frac{3}{8}H^{\ast}a^{2}\right)\sin(\omega t)-\frac{H^{\ast}a^{3}}{8}\sin(3\omega t)\,.$$

The first term in (8) is the useful part of the estimate: it is linear in $\tilde{\theta}$ and its coefficient has the sign of $H^{\ast}$ and average value $\frac{a^{2}}{2}H^{\ast}$ over one period. The term $d_{q}$ is quadratic in the error and vanishes at $\tilde{\theta}=0$. The term $\Delta(t)$ does not depend on $\tilde{\theta}$ and does not vanish: it is a persistent oscillation generated by the dither and by the offset $Q^{\ast}$ of the map. From (11),

$$|\Delta(t)|\leq\bar{d}:=a\left(|Q^{\ast}|+\frac{a^{2}h}{2}\right)\,,\quad\forall t\geq 0\,.$$

Moreover, since $|\beta(t)|\leq 2$ and $|\sin(\omega t)|\leq 1$,

$$|\hat{G}(t)| \leq\ell\,|\tilde{\theta}(t)|+\frac{ah}{2}\tilde{\theta}^{2}(t)+\bar{d}\,,\quad\ell:=a^{2}h\,,$$

$$|d_{q}(t,\tilde{\theta})| \leq\frac{ah}{2}\tilde{\theta}^{2}\,.$$

The next lemma gathers the three properties of the probing signal on which the whole analysis rests.

###### Lemma 1

For all $t\geq 0$, the following statements hold.

- (i) (Sign structure) $\beta(t)\geq 0$ and $\beta(t)\leq 2$.

- (ii) (Persistence of excitation) $\int_{t}^{t+T}\beta(\tau)\,d\tau=T$.

- (iii) (Bounded primitive) The $T$-periodic zero-mean primitive of $\Delta$, namely

  $$\Psi_{\Delta}(t):= -\frac{a}{\omega}\left(Q^{\ast}+\frac{3}{8}H^{\ast}a^{2}\right)\cos(\omega t)$$

  $$+\frac{H^{\ast}a^{3}}{24\,\omega}\cos(3\omega t)\,,$$

  satisfies $\dot{\Psi}_{\Delta}(t)=\Delta(t)$ and

  $$|\Psi_{\Delta}(t)|\leq\frac{\kappa_{\Delta}}{\omega}\,,\quad\kappa_{\Delta}:=a|Q^{\ast}|+\frac{5}{12}ha^{3}\,.$$

Proof: Items (i) and (ii) follow from $\beta(t)=2\sin^{2}(\omega t)$ and from $\int_{t}^{t+T}\cos(2\omega\tau)d\tau=0$, since $2\omega T=4\pi$. Item (iii) is obtained by integrating each sinusoid in (11) termwise and bounding $|Q^{\ast}+\frac{3}{8}H^{\ast}a^{2}|\leq|Q^{\ast}|+\frac{3}{8}ha^{2}$, so that $|\Psi_{\Delta}|\leq\frac{a}{\omega}(|Q^{\ast}|+\frac{3}{8}ha^{2}+\frac{1}{24}ha^{2})$. $\blacksquare$

Items (i) and (ii) state that the instantaneous adaptation gain never has the wrong sign and has a strictly positive mean; together they replace the averaging step of the classical analysis.

### III-C Sample-and-Hold Emulation

The adaptation gain is a scalar $k\in\mathbb{R}$ with

$$\operatorname{sgn}(k)=-\operatorname{sgn}(H^{\ast})\,,\quad\bar{k}:=|k|\,,$$

so that $kH^{\ast}=-\bar{k}h$: a negative gain is used for minimization and a positive one for maximization. The estimator is the integrator $\dot{\hat{\theta}}(t)=u(t)$ and, since $\theta^{\ast}$ is constant, $\dot{\tilde{\theta}}(t)=u(t)$. The continuous-time law $u=k\hat{G}$ is emulated with a zero-order hold: the control value is recomputed only at the instants $(t_{k})_{k\in\mathbb{N}}$, $t_{0}=0$, delivered by the event generator,

$$u(t)=k\,\hat{G}(t_{k})\,,\quad t\in[t_{k},t_{k+1})\,,\quad k\in\mathbb{N}\,.$$

The mismatch between the held and the current estimates is the sampling error

$$e(t):=\hat{G}(t_{k})-\hat{G}(t)\,,\quad t\in[t_{k},t_{k+1})\,,\quad k\in\mathbb{N}\,.$$

Collecting (8), (18) and (19), the estimation error obeys, on each interval $[t_{k},t_{k+1})$,

$$\dot{\tilde{\theta}}(t)=-\frac{\bar{k}ha^{2}}{2}\beta(t)\,\tilde{\theta}(t)+k\,\Delta(t)+k\,\chi(t)\,,$$

where the lumped input

$$\chi(t):=e(t)+d_{q}(t,\tilde{\theta}(t))$$

collects the sampling error, which is shaped by the event generator, and the quadratic term, which vanishes at the origin. Equation (20) is exact. Observe that $d_{q}$ appears twice: inside $\chi$, where it drives the error, and inside $\hat{G}$, which is the signal the event generator watches.

### III-D Triggering Rule with Offset

Because $\Delta(t)$ does not vanish at $\tilde{\theta}=0$, neither does $\hat{G}(t)$; in fact $\hat{G}(t)$ crosses zero at every half period. A purely relative rule of the form $|e|\leq\sigma|\hat{G}|$ would therefore force events to accumulate near those zero crossings. This is avoided by adding a positive offset, in the spirit of [16, Sec. 3.4.1].

###### Definition 1 (Static event generator with offset)

Given $\sigma>0$ and $\varepsilon>0$, the sequence of event times $\{t_{k}\}_{k\in\mathbb{N}}$ is defined by $t_{0}=0$ and

$$t_{k+1}:=\inf\left\{t>t_{k}:\ |e(t)|>\sigma|\hat{G}(t)|+\varepsilon\right\}\,,$$

with the convention $t_{k+1}=+\infty$ when the set is empty. At each $t_{k}$ the control value (18) is refreshed.

Implementing (22) requires only $\hat{G}(t)$ and its last transmitted value $\hat{G}(t_{k})$; $\theta^{\ast}$, $Q^{\ast}$ and $H^{\ast}$ play no role in it. By construction, along the solutions,

$$|e(t)|\leq\sigma|\hat{G}(t)|+\varepsilon\,,\quad\forall t\geq 0\,.$$

The event generator as a gain. Combining (23) with (13) and (14), the input (21) satisfies

$$|\chi(t)|\leq\sigma\ell\,|\tilde{\theta}(t)|+\frac{(1+\sigma)ah}{2}\tilde{\theta}^{2}(t)+\delta\,,\quad\delta:=\sigma\bar{d}+\varepsilon\,,$$

the factor $1+\sigma$ being the price of the twofold appearance of $d_{q}$ noted above. Consequently, for any $R>0$, as long as $|\tilde{\theta}(t)|\leq R$,

$$|\chi(t)|\leq\rho_{R}\,|\tilde{\theta}(t)|+\delta\,,\quad\rho_{R}:=\sigma a^{2}h+\frac{(1+\sigma)ah}{2}R\,.$$

Following [15, 16], the event generator together with the quadratic term is viewed as an operator from $\tilde{\theta}$ to $\chi$ with linear gain $\rho_{R}$ and offset $\delta$ on the ball of radius $R$. Feeding $\chi$ into (20), which returns $\tilde{\theta}$, closes the loop of Fig. 2. Section IV quantifies the gain of each block and shows that, when their product is small enough, the interconnection is stable.

Fig. 2: Interconnection view of the closed loop. Stability holds under the small-gain condition $\gamma_{e}\rho_{R}<1$.

## IV MAIN RESULTS

Throughout, we use the excitation level

$$\lambda:=a^{2}h>0\,,$$

which is the mean value over one period of $a^{2}h\beta(t)$; equivalently, $\bar{k}\lambda/2$ is the average damping coefficient of (20).

### IV-A ISS of the Extremum Seeking Dynamics

We first treat $\chi$ in (20) as an arbitrary exogenous signal, disregarding how it is produced. In the framework of [15, 16], the resulting estimate is the property that the plant is assumed to possess; here it is derived rather than assumed. Item (a) below is an ISS-Lyapunov inequality for the discrete-time system obtained by sampling the Lyapunov function once per dither period, in the sense of [18].

###### Lemma 2 (ISS with respect to $\chi$)

Let Assumption 1 hold and let the gain satisfy (17). Consider (20) driven by an arbitrary piecewise continuous input $\chi$, and define

$$z(t) :=\tilde{\theta}(t)-k\,\Psi_{\Delta}(t)\,,\quad W(t):=z^{2}(t)\,,$$

$$m_{0} :=\frac{\bar{k}\lambda}{8}\,,\quad\gamma_{e}:=\frac{48}{\lambda}\,,\quad\delta_{\omega}:=\frac{\bar{k}\kappa_{\Delta}}{\omega}\,,\quad\bar{\nu}:=\bar{k}^{2}\lambda\frac{\kappa_{\Delta}}{\omega}\,.$$

If

$$\omega\geq\omega_{0}:=16\pi\,\bar{k}\lambda\,,$$

then, for all $t\geq 0$:

- (a) (One-period ISS-Lyapunov inequality)

  $$W(t+T)\leq\left(1-m_{0}T\right)W(t)+T\,\frac{64}{\bar{k}\lambda}\,\eta_{t}^{2}\,,$$

  with $\eta_{t}:=\bar{k}\sup_{[t,t+T]}|\chi|+\bar{\nu}$;

- (b) (ISS estimate)

  $$|\tilde{\theta}(t)|\leq 4\exp\left(-\frac{m_{0}}{2}t\right)|\tilde{\theta}(0)|+\gamma_{e}\sup_{[0,t]}|\chi|+53\,\delta_{\omega}\,.$$

  Moreover, the right-hand side of (30) involves $\chi$ only through its restriction to $[0,t]$.

Proof: Step 1 (Removing the oscillatory forcing). Although $k\Delta(t)$ never dies out, it integrates to zero over each period. Since $\dot{\Psi}_{\Delta}=\Delta$, the variable $z$ in (26) satisfies

$$\dot{z}(t)=-\frac{\bar{k}\lambda}{2}\beta(t)\,z(t)+k\chi(t)+\nu(t)\,,$$

$$\nu(t):=-\frac{k\bar{k}\lambda}{2}\beta(t)\Psi_{\Delta}(t)\,,$$

where we used $-\frac{\bar{k}ha^{2}}{2}\beta\,\tilde{\theta}=-\frac{\bar{k}\lambda}{2}\beta(z+k\Psi_{\Delta})$. From Lemma 1(i) and (16),

$$|\nu(t)|\leq\bar{\nu}\,,\quad|\tilde{\theta}(t)-z(t)|\leq\delta_{\omega}\,.$$

Step 2 (Derivative of $W$). Along (31), for $\tau\in[t,t+T]$,

$$\dot{W}(\tau) =-\bar{k}\,q(\tau)+2z(\tau)\left(k\chi(\tau)+\nu(\tau)\right)$$

$$\leq-\bar{k}\,q(\tau)+2\eta_{t}|z(\tau)|\,,$$

with $q(\tau):=\lambda\beta(\tau)z^{2}(\tau)\geq 0$. Since $\beta$ touches zero twice per period, the first term cannot provide a pointwise decrease of $W$; the decrease emerges only after integration over a period, where Lemma 1(ii) can be exploited.

Step 3 (Decrease over one period). Let $L_{0}:=\bar{k}\lambda$. By (4) and (28), $L_{0}T=2\pi\bar{k}\lambda/\omega\leq 1/8$. From (31) and Lemma 1(i), $|\dot{z}(\tau)|\leq L_{0}|z(\tau)|+\eta_{t}$ on $[t,t+T]$, so Grönwall’s inequality [19] and $e^{1/8}<2$ give

$$|z(\tau)| \leq 2\left(|z(t)|+\eta_{t}T\right)\,,$$

$$|z(\tau)-z(t)| \leq 2L_{0}T|z(t)|+2\eta_{t}T\,.$$

For fixed $\tau$, $x\mapsto\sqrt{\lambda\beta(\tau)}\,|x|$ is a seminorm, hence $q(\tau)\geq\frac{1}{2}\lambda\beta(\tau)z^{2}(t)-\lambda\beta(\tau)\left(z(\tau)-z(t)\right)^{2}$. Integrating over $[t,t+T]$, using $\beta\leq 2$, Lemma 1(ii), (35) and $L_{0}T\leq 1/8$,

$$\int_{t}^{t+T}q(\tau)d\tau \geq\frac{T\lambda}{2}z^{2}(t)-16\lambda T^{3}\left(L_{0}^{2}z^{2}(t)+\eta_{t}^{2}\right)$$

$$\geq\frac{T\lambda}{4}z^{2}(t)-16\lambda T^{3}\eta_{t}^{2}\,.$$

Also, from (34), $\int_{t}^{t+T}|z|d\tau\leq 2T(|z(t)|+\eta_{t}T)$. Integrating (33) and using $16\bar{k}\lambda T=16L_{0}T\leq 2$,

$$W(t+T)-W(t)\leq-\frac{\bar{k}\lambda T}{4}z^{2}(t)+4\eta_{t}T|z(t)|+6\eta_{t}^{2}T^{2}\,.$$

By Young’s inequality $xy\leq\frac{x^{2}}{2\varpi}+\frac{\varpi y^{2}}{2}$ with $x=4\eta_{t}$, $y=|z(t)|$ and $\varpi=\bar{k}\lambda/4$,

$$W(t+T)\leq\left(1-\frac{\bar{k}\lambda T}{8}\right)W(t)+T\frac{32}{\bar{k}\lambda}\eta_{t}^{2}+6T^{2}\eta_{t}^{2}\,,$$

and since $6T\leq 32/(\bar{k}\lambda)$ (because $L_{0}T\leq 1/8<16/3$), inequality (29) follows.

Step 4 (ISS estimate). Fix $t>0$ and set $\bar{\chi}:=\sup_{[0,t]}|\chi|$, $\bar{\eta}:=\bar{k}\bar{\chi}+\bar{\nu}$ and $\mu_{0}:=64\bar{\eta}^{2}/(\bar{k}\lambda)$. Whenever $[iT,(i+1)T]\subset[0,t]$, the window constant obeys $\eta_{iT}\leq\bar{\eta}$, and (29) becomes the linear recursion $W((i+1)T)\leq cW(iT)+T\mu_{0}$, whose coefficient $c:=1-m_{0}T$ lies in $(0,1)$ because $m_{0}T=L_{0}T/8\leq 1/64$. Iterating, for all $j\in\mathbb{N}$ with $jT\leq t$,

$$W(jT)\leq c^{j}W(0)+\frac{\mu_{0}}{m_{0}}\left(1-c^{j}\right)\leq e^{-m_{0}jT}W(0)+\frac{\mu_{0}}{m_{0}}\,,$$

where $1-x\leq e^{-x}$ was used. Now take $\tau\in[jT,\min\{(j+1)T,t\}]$. By (34) on $[jT,\tau]$, (38), $\sqrt{x+y}\leq\sqrt{x}+\sqrt{y}$ and $e^{m_{0}T/2}\leq 2$,

$$|z(\tau)|\leq 4e^{-\frac{m_{0}}{2}\tau}|z(0)|+2\sqrt{\frac{\mu_{0}}{m_{0}}}+2\bar{\eta}T\,.$$

Here $2\sqrt{\mu_{0}/m_{0}}=2\sqrt{512}\,\bar{\eta}/(\bar{k}\lambda)\leq 46\,\bar{\eta}/(\bar{k}\lambda)$ and, from $L_{0}T\leq 1$, $2\bar{k}T\leq 2/\lambda$. Substituting $\bar{\eta}=\bar{k}\bar{\chi}+\bar{\nu}$, the coefficient of $\bar{\chi}$ in (39) is at most $48/\lambda=\gamma_{e}$, while the terms in $\bar{\nu}$ add up to at most $46\bar{\nu}/(\bar{k}\lambda)+2\bar{\nu}T\leq 48\,\delta_{\omega}$, by the definition of $\bar{\nu}$ in (27) and $\bar{k}\lambda T\leq 1$. Finally, (32) gives $|\tilde{\theta}(\tau)|\leq|z(\tau)|+\delta_{\omega}$ and $|z(0)|\leq|\tilde{\theta}(0)|+\delta_{\omega}$, which contributes $5\delta_{\omega}$ and yields (30). Only the values of $\chi$ on $[0,t]$ were used. $\blacksquare$

### IV-B Small-Gain Theorem

###### Theorem 1

Let Assumption 1 hold and consider the map (1) in feedback with the held gradient law (18), (17) and the event generator of Definition 1. Suppose that the parameters $R>0$, $\sigma>0$ and $\varepsilon>0$ fulfill the small-gain condition

$$\kappa:=\gamma_{e}\,\rho_{R}<1\,,\quad\text{i.e.,}\quad\sigma a^{2}h+\frac{(1+\sigma)ah}{2}R<\frac{a^{2}h}{48}\,,$$

and the offset condition

$$\gamma_{e}\,\delta\leq\frac{(1-\kappa)R}{4}\,,\quad\text{i.e.,}\quad\sigma\bar{d}+\varepsilon\leq\frac{(1-\kappa)a^{2}hR}{192}\,,$$

with $\gamma_{e}$, $\rho_{R}$, $\delta$ and $\bar{d}$ in (27), (24) and (12). Let the dither frequency satisfy

$$\omega>\omega^{\ast}:=\max\left\{16\pi\bar{k}\left(\lambda+\rho_{R}\right),\ \frac{212\,\bar{k}\kappa_{\Delta}}{(1-\kappa)R}\right\}\,.$$

Then, for every initial condition with $|\theta(0)-\theta^{\ast}|\leq(1-\kappa)R/8$, the solution exists for all $t\geq 0$, satisfies $|\tilde{\theta}(t)|<R$, and

$$|\theta(t)-\theta^{\ast}| \leq M_{\theta}\,e^{-\frac{m}{2}t}+a+\bar{r}\,,$$

$$|y(t)-Q^{\ast}| \leq M_{y}\,e^{-mt}+2h\left(a^{2}+\bar{r}^{2}\right)\,,$$

where $m:=(1-\kappa^{2})\bar{k}\lambda/8$, $M_{\theta}:=4|\theta(0)-\theta^{\ast}|$, $M_{y}:=hM_{\theta}^{2}$ and

$$\bar{r}\leq\frac{3\gamma_{e}\delta}{\sqrt{1-\kappa^{2}}}+\mathcal{O}\left(\frac{1}{\omega}\right)\,.$$

In addition, the inter-event times satisfy $t_{k+1}-t_{k}\geq\tau^{\ast}>0$ for all $k\in\mathbb{N}$, with $\tau^{\ast}$ given in (51) below, so that Zeno behavior does not occur.

Proof: Let $t_{\infty}:=\lim_{k\to\infty}t_{k}\leq+\infty$. Between events the control is constant, so $\tilde{\theta}$ is continuous and piecewise affine on $[0,t_{\infty})$ and cannot escape in finite time. Part A shows that $|\tilde{\theta}(t)|<R$ on $[0,t_{\infty})$ and establishes the convergence estimates; Part B uses only the bound $|\tilde{\theta}|<R$ to prove that $t_{\infty}=+\infty$.

A. Stability analysis.

Step 1 (The ball $|\tilde{\theta}|<R$ is invariant). Since $S(0)=0$, $\tilde{\theta}(0)=\theta(0)-\theta^{\ast}$ and thus $4|\tilde{\theta}(0)|\leq(1-\kappa)R/2$. By (42), $\omega\geq\omega_{0}$ and $53\delta_{\omega}=53\bar{k}\kappa_{\Delta}/\omega<(1-\kappa)R/4$. If the claim were false, continuity of $\tilde{\theta}$ would provide a first time$t_{e}\in(0,t_{\infty})$ at which $|\tilde{\theta}(t_{e})|=R$. Up to that time the bound (24) is in force, giving $|\chi|\leq\rho_{R}R+\delta$ on $[0,t_{e}]$. Because (30) only sees $\chi$ on $[0,t_{e}]$ and $\chi$ is piecewise continuous, we may evaluate Lemma 2(b) at $t=t_{e}$ (continuing $\chi$ by zero beyond $t_{e}$, for definiteness). With (40) and (41),

$$|\tilde{\theta}(t_{e})| \leq 4|\tilde{\theta}(0)|+\kappa R+\gamma_{e}\delta+53\delta_{\omega}$$

$$<\frac{(1-\kappa)R}{2}+\kappa R+\frac{(1-\kappa)R}{4}+\frac{(1-\kappa)R}{4}=R\,,$$

a contradiction. Thus (24) can be used freely on $[0,t_{\infty})$.

Step 2 (Closing the loop). From (24) and (32), $|\chi(\tau)|\leq\rho_{R}|z(\tau)|+\rho_{R}\delta_{\omega}+\delta$. Then (31) gives $|\dot{z}(\tau)|\leq L|z(\tau)|+\hat{\eta}$ with

$$L:=\bar{k}(\lambda+\rho_{R})\,,\quad\hat{\eta}:=\bar{k}\left(\delta+\rho_{R}\delta_{\omega}\right)+\bar{\nu}\,.$$

By (42), $LT\leq 1/8$, so Grönwall’s inequality yields $|z(\tau)|\leq 2(|z(t)|+\hat{\eta}T)$ on $[t,t+T]$ and the input of (29) obeys

$$\eta_{t}\leq 2\bar{k}\rho_{R}|z(t)|+\eta^{\prime}\,,\quad\eta^{\prime}:=\bar{k}\delta+\bar{k}\rho_{R}\left(2\hat{\eta}T+\delta_{\omega}\right)+\bar{\nu}\,.$$

Step 3 (Small gain). Inserting (46) into (29) and using the weighted Young inequality $(x+y)^{2}\leq\frac{9}{8}x^{2}+9y^{2}$,

$$W(t+T)\leq\left(1-m_{0}T+T\frac{288\,\bar{k}\rho_{R}^{2}}{\lambda}\right)W(t)+T\frac{576\,\eta^{\prime 2}}{\bar{k}\lambda}\,.$$

The quantity $288\bar{k}\rho_{R}^{2}/\lambda$ is the loop gain of the interconnection in Fig. 2 as seen by the Lyapunov function. Since $\rho_{R}=\kappa\lambda/48$ by (40), this loop gain equals $\kappa^{2}\bar{k}\lambda/8=\kappa^{2}m_{0}$, and $\kappa<1$ is exactly what is needed to retain a positive decrease rate. Therefore, with

$$m:=(1-\kappa^{2})\,m_{0}=\frac{(1-\kappa^{2})\bar{k}\lambda}{8}\,,\quad\mu:=\frac{576\,\eta^{\prime 2}}{\bar{k}\lambda}\,,$$

we obtain $W(t+T)\leq(1-mT)W(t)+T\mu$, with $mT\leq m_{0}T\leq 1/64$.

Step 4 (Convergence). The recursion $W(t+T)\leq(1-mT)W(t)+T\mu$ has the same form as in Step 4 of Lemma 2; running that argument again with $(m,\mu,\hat{\eta})$ instead of $(m_{0},\mu_{0},\bar{\eta})$ gives

$$|\tilde{\theta}(t)| \leq 4e^{-\frac{m}{2}t}|\tilde{\theta}(0)|+\bar{r}\,,$$

$$\bar{r} :=\frac{136\,\eta^{\prime}}{\bar{k}\lambda\sqrt{1-\kappa^{2}}}+2\hat{\eta}T+5\delta_{\omega}\,,$$

where $2\sqrt{\mu/m}\!=\!2\sqrt{4608}\,\eta^{\prime}/(\bar{k}\lambda\sqrt{1-\kappa^{2}})\!\leq\!136\,\eta^{\prime}/(\bar{k}\lambda\sqrt{1-\kappa^{2}})$ was used. All three ingredients of $\bar{r}$ are explicit: $\eta^{\prime}=\bar{k}\delta+\mathcal{O}(1/\omega)$, $\hat{\eta}T=\mathcal{O}(1/\omega)$ and $\delta_{\omega}=\mathcal{O}(1/\omega)$; since $136/\lambda\leq 3\gamma_{e}$, this is (45).

Step 5 (Bounds on $\theta$ and $y$). From $\theta-\theta^{\ast}=\tilde{\theta}+S$, $|S|\leq a$ and (49), estimate (43) holds with $M_{\theta}=4|\theta(0)-\theta^{\ast}|$. Moreover, $|y-Q^{\ast}|=\frac{h}{2}(\theta-\theta^{\ast})^{2}\leq\frac{h}{2}\left(M_{\theta}e^{-\frac{m}{2}t}+\bar{r}+a\right)^{2}$, and two applications of $(x+y)^{2}\leq 2x^{2}+2y^{2}$ give (44) with $M_{y}=hM_{\theta}^{2}$.

B. Exclusion of Zeno behavior.

We now use only the invariance established in Step 1. With $\phi(t):=\tilde{\theta}(t)+S(t)=\theta(t)-\theta^{\ast}$ one has $|\phi|\leq R+a$ and $y=Q^{\ast}+\frac{H^{\ast}}{2}\phi^{2}$, whence

$$|y(t)|\leq\bar{y}:=|Q^{\ast}|+\frac{h}{2}(R+a)^{2}\,,\quad|\hat{G}(t)|\leq a\bar{y}\,.$$

Writing $S_{k}:=S(t_{k})$, $y_{k}:=y(t_{k})$, $\phi_{k}:=\phi(t_{k})$, the sampling error (19) splits as

$$e(t)=\left(S_{k}-S(t)\right)y_{k}+S(t)\left(y_{k}-y(t)\right)\,,\quad t\in[t_{k},t_{k+1})\,.$$

Since $|S_{k}-S(t)|\leq a\omega(t-t_{k})$, $|y_{k}-y(t)|=\frac{h}{2}|\phi_{k}-\phi(t)||\phi_{k}+\phi(t)|\leq h(R+a)|\phi_{k}-\phi(t)|$ and, because $\dot{\tilde{\theta}}=k\hat{G}(t_{k})$ is constant between events, $|\phi_{k}-\phi(t)|\leq(\bar{k}a\bar{y}+a\omega)(t-t_{k})$, we conclude that

$$|e(t)| \leq L_{e}\,(t-t_{k})\,,\quad t\in[t_{k},t_{k+1})\,,$$

$$L_{e} :=a\omega\bar{y}+ah(R+a)\left(\bar{k}a\bar{y}+a\omega\right)\,.$$

At an event, by (22) and continuity of $e$ on $[t_{k},t_{k+1})$, $|e(t_{k+1}^{-})|\geq\sigma|\hat{G}(t_{k+1})|+\varepsilon\geq\varepsilon$, while $e(t_{k})=0$. Hence (50) gives

$$t_{k+1}-t_{k}\geq\tau^{\ast}:=\frac{\varepsilon}{L_{e}}>0\,,\quad\forall k\in\mathbb{N}\,.$$

As $\tau^{\ast}$ does not depend on $k$, either finitely many events occur or $t_{k}\to\infty$; in both cases $t_{\infty}=+\infty$, the solution is defined for all $t\geq 0$ and Steps 2–5 of Part A hold globally in time. $\blacksquare$

### IV-C Discussion

###### Remark 1 (Small-gain reading)

In (40) two gains are multiplied: $\gamma_{e}$, which measures how strongly the ES dynamics amplify $\chi$ into $\tilde{\theta}$ (Lemma 2), and $\rho_{R}$, which measures how strongly the event generator and the quadratic term send $\tilde{\theta}$ back into $\chi$ (see (24)). This is the one-dimensional, linear-gain version of the composition condition $\underline{\alpha}^{-1}\circ\gamma\circ\rho<\mathrm{Id}$ of [15, 16]. Two parameters feed $\rho_{R}$: the relative tolerance $\sigma$, and the size $R$ of the region where the result is claimed, which enters because the quadratic part of the map is treated as an input. It is worth observing that $\bar{k}$ drops out of $\gamma_{e}=48/(a^{2}h)$, whereas a larger excitation level $\lambda$ lowers it. Condition (40) is in the standard form $\kappa<1$, and the strict inequality is used only to keep the decrease rate $m=(1-\kappa^{2})m_{0}$ positive; accordingly, the decay rate, the admissible offset, the admissible initial error and the residual radius in (45) all degrade as $\kappa\to 1$, the factor $(1-\kappa^{2})^{-1/2}$ in (45) being the counterpart of the familiar $(1-\kappa)^{-1}$ of the classical small-gain estimate $\gamma_{e}\delta/(1-\kappa)$. Had the cross term in Step 3 of the proof been split with the symmetric inequality $(x+y)^{2}\leq 2x^{2}+2y^{2}$, the loop gain would have read $512\bar{k}\rho_{R}^{2}/\lambda$ and only $\kappa<3/4$ could have been certified; the weighted splitting removes this artificial restriction at the cost of a larger constant multiplying $\eta^{\prime 2}$.

###### Remark 2 (Design procedure)

Dividing (40) by $ah$, the small-gain condition becomes $\sigma a+\frac{1+\sigma}{2}R<\frac{a}{48}$, which suggests the following order of choices:

1.  the gain $k$ and the amplitude $a$, which fix $\lambda$, $\ell$, $\bar{d}$ and $\gamma_{e}$;

2.  a provisional threshold $\sigma_{0}<1/48$;

3.  a radius

    $$0<R<\frac{2a\left(1-48\sigma_{0}\right)}{48\left(1+\sigma_{0}\right)}\,,$$

    which reserves an explicit share of the small-gain margin for the quadratic term, and the corresponding $\kappa_{0}:=\gamma_{e}\rho_{R}|_{\sigma=\sigma_{0}}<1$;

4.  the threshold $\sigma\leq\min\{\sigma_{0},\,(1-\kappa_{0})a^{2}hR/(384\,\bar{d})\}$ and the offset $\varepsilon\leq(1-\kappa_{0})a^{2}hR/384$, so that (41) holds;

5.  the frequency $\omega>\omega^{\ast}$ in (42).

Since $\rho_{R}$, and hence $\kappa$, grows with $\sigma$, lowering $\sigma$ in step 4) preserves (40) and gives $\kappa\leq\kappa_{0}$. Inequality (52) forces $R<a/24$, i.e., the region in which convergence is certified is comparable to the probing amplitude. This is inherent to a statement proved on the exact, non-averaged loop. Being sufficient conditions obtained through worst-case bounds, (40)–(42) are conservative, and Section V shows satisfactory behavior for parameters well beyond them.

###### Remark 3 (Trade-offs)

Three mechanisms determine the size of the final neighborhood in (43): the probing amplitude $a$, which is unavoidable in ES; the oscillation $\Delta(t)$, whose effect scales as $1/\omega$; and the event generator, which contributes a term proportional to $\gamma_{e}\delta$. Without a strictly positive $\varepsilon$ no uniform bound of the type (51) could hold, because $\hat{G}$ keeps oscillating through zero even when $\tilde{\theta}=0$; what is obtained is practical stability in the presence of a non-vanishing matched disturbance, a situation also addressed in [20]. Since $L_{e}$ in (50) grows linearly with $\omega$, one has $\tau^{\ast}=\mathcal{O}(\varepsilon/\omega)$: a faster dither shrinks the residual set but demands faster updates, in agreement with the intuition that the held control must track the probing oscillation.

## V NUMERICAL EXAMPLE

The scalar map (1) is simulated with

$$H^{\ast}=4\,,\quad Q^{\ast}=1\,,\quad\theta^{\ast}=1\,,$$

so that $Q$ has a minimum and, by (17), a negative gain must be used. The probing signal (3) has amplitude $a=0.2$ and frequency $\omega=3$ rad/s, the adaptation gain is $k=-1$, and the integrator starts at $\hat{\theta}(0)=2$, i.e., one unit away from the optimizer. The event generator of Definition 1 is run with $\sigma=0.1$ and $\varepsilon=0.01$, and the triggering condition (22) is evaluated at every step of a fixed-step integration with step size $10^{-3}$ s over a horizon of $200$ s. For these values the excitation level is $\lambda=a^{2}h=0.16$, so the mean time constant of (20) is $2/(\bar{k}\lambda)=12.5$ s; moreover, $\bar{d}=0.216$ and $\delta=\sigma\bar{d}+\varepsilon\approx 0.032$. The relative threshold $\sigma=0.1$ lies well above the value $1/48$ allowed by Remark 2, so the example also serves to show how conservative the sufficient conditions are.

Fig. 3: Input $\theta(t)$ of the map and optimizer $\theta^{\ast}$.

Fig. 4: Output $y(t)$ of the map and minimum value $Q^{\ast}$.

Figs. 3 and 4 show the input and the output of the map. Starting from $y(0)=3$, the input $\theta(t)$ descends toward $\theta^{\ast}$ within roughly $25$ s, a duration compatible with the time constant dictated by $\lambda$, and the output is brought from its initial excursions, which reach almost $4$ because of the dither, to the vicinity of $Q^{\ast}=1$. After the transient, $\theta(t)$ carries the fast oscillation of amplitude $a=0.2$ imposed by the probing signal, which is the irreducible term $a$ in (43), superimposed on a slow, low-amplitude excursion about $\theta^{\ast}$: the mean value of $\theta$ undershoots to about $0.75$ near $t=45$ s, then drifts to about $1.2$ near $t=90$ s and oscillates with decreasing amplitude afterwards. This slow component is the signature of the sample-and-hold implementation: between two events the integrator is driven by a constant $u=k\hat{G}(t_{k})$ which, owing to the persistent term $\Delta(t_{k})$ in (8), is not exactly zero even when $\tilde{\theta}(t_{k})$ is small, so that $\hat{\theta}$ moves linearly until the triggering rule detects the discrepancy and refreshes the control. The excursion stays within approximately $0.25$ of $\theta^{\ast}$, and the corresponding output remains below $1.3$ for all $t>25$ s, in agreement with the practical-stability nature of Theorem 1, whose residual set is shaped not only by $a$ but also by the event-generator term in (45).

Fig. 5: Control signal $u(t)=k\hat{G}(t_{k})$ delivered by the zero-order hold.

Fig. 6: Instants of control update: fixed-step implementation (circles, $200\,001$ updates) and event-triggered implementation (stars, $13$ updates).

The control signal $u(t)=k\hat{G}(t_{k})$ is displayed in Fig. 5. As imposed by (18), it is piecewise constant, with only $13$ distinct levels over the whole run. Its magnitude peaks at about $0.053$ around $t=15$ s, when the estimation error and hence the useful component $\frac{a^{2}}{2}H^{\ast}\beta(t)\tilde{\theta}$ of (8) are largest, and then decays: after $t\approx 45$ s the held values do not exceed $0.008$ in absolute value. The distribution of the events, shown in Fig. 6, follows the same pattern. Ten of the thirteen updates occur during the transient, within the first $45$ s, while $|\hat{G}|$ is still appreciable and the relative term $\sigma|\hat{G}|$ in (22) is easily exceeded; the remaining three occur near $t=92$, $155$ and $190$ s, separated by intervals of about one minute, during which the offset $\varepsilon$ dominates the threshold and keeps the hold active even though $\hat{G}(t)$ keeps oscillating through zero. No accumulation of events is observed anywhere, and the shortest interval between consecutive events is of the order of one second, orders of magnitude larger than the guaranteed bound (51), which for $R=1.2$ (a ball that contains the whole trajectory, since $|\tilde{\theta}(0)|=1$) gives $\bar{y}=4.92$, $L_{e}\approx 4.7$ and $\tau^{\ast}=\varepsilon/L_{e}\approx 2$ ms.

Against the $200\,001$ updates of the time-triggered implementation, the event-triggered law converges to a neighborhood of the optimizer with $13$ updates, a reduction above $99.99\%$ in control transmissions. The price is the slow excursion of $\theta$ discussed above, which decreasing $\varepsilon$ and $\sigma$, or increasing $\omega$, would reduce at the expense of more updates (Remark 3).

## VI CONCLUSIONS

We have analyzed an event-triggered implementation of gradient extremum seeking for scalar quadratic maps in which the triggering rule acts on the measured gradient estimate and includes a positive offset. The scalar structure of the demodulated signal, namely a nonnegative and persistently exciting adaptation coefficient plus an explicit zero-mean sinusoidal perturbation, allowed us to bypass averaging theory altogether: the ISS gain of the extremum seeking dynamics with respect to the sampling error was computed on the exact error equation, and closed-loop stability was obtained from a small-gain condition with the gain of the event generator, in which the quadratic term of the map is handled as part of the input. All design constants, the minimum dither frequency and the lower bound on the inter-event times are explicit. Dynamic triggers and Newton-based schemes are natural next steps.
