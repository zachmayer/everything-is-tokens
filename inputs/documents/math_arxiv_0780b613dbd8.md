---
url: https://arxiv.org/abs/2611.19766v1
published: 2026-11-15T03:47:39+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# Routing Information and Stationary Limits in Many-Server Load Balancing

We study how routing information determines stationary congestion in many-server systems with Poisson arrivals and homogeneous exponential servers. We consider policies that prioritize idle servers and select a queue stochastically no longer than a uniformly sampled queue. In nondegenerate slowdown, where spare capacity is fixed, we identify population laws from the fraction of queues with waiting jobs at each population level. We establish these laws for one-job priority, join-idle-queue, and idle-first sampling. One-job priority attains the join-the-shortest-queue population law and mean delays; further queue information can improve limiting delays in convex order without changing their means. In the super-Halfin–Whitt and Halfin–Whitt regimes, every such policy has the same stationary limits. Our estimates bound idleness-weighted occupancy tails in terms of ordinary tails, uniformly over queue-length thresholds and policies. They also yield process convergence and limit interchange for initial laws uniformly dominated by stationarity, with convergent scaled initial states.

## 1 Introduction

Routing arriving jobs among parallel queues requires deciding which queue-length information to use. A dispatcher may locate idle servers, additionally identify queues with one job, or compare longer queues. For homogeneous exponential servers, the optimality properties of join-the-shortest-queue (JSQ) make it a benchmark for dispatching policies [35]. The search for policies that retain its performance with less information has led to randomized sampling [28] and join-idle-queue (JIQ) [25], among many other schemes. We ask which of these distinctions determine stationary congestion as the number of servers grows, and when policies using different information have the same limit.

When aggregate spare capacity grows on the square-root scale of the number of servers, the Halfin–Whitt diffusion limits of JIQ and JSQ agree on finite time intervals [29]. A different picture emerges in nondegenerate slowdown (NDS), where spare capacity remains fixed as the number of servers grows. Gupta and Walton [15] proved a JSQ diffusion limit and proposed approximations for JIQ and idle-one-first (I1F). JIQ uses an idle server whenever possible and otherwise routes uniformly; I1F additionally gives priority to queues containing one job. These approximations predict greater congestion under JIQ, while I1F has the same population law and mean delay as JSQ. Their concluding discussion called for rigorous derivations of these proposed limits, steady-state limit interchange, and a systematic treatment of occupancy dynamics.

We study homogeneous parallel queues with Poisson arrivals, exponential service, and infinite buffers. Our basic routing conditions give priority to idle servers and require the chosen queue to be stochastically no longer than a uniformly selected queue, conditional on the queue state (Assumption 1). Which information matters depends on spare capacity. In the super-Halfin–Whitt and Halfin–Whitt regimes, where spare capacity grows below or on the square-root scale, idle-server information suffices: JIQ and every other policy in this class have the same scaled stationary limits as JSQ (Theorems 2 and 3). In the NDS regime, JIQ has a more congested limiting population law than JSQ, while one-job priority suffices to recover the JSQ population law and limiting mean waiting and sojourn times. We also identify the limiting stationary laws for idle-first sampling with a fixed number of samples. Once one-job priority is imposed, further information about longer queues can improve the delay distribution without changing these aggregate limits.

To compare delay distributions, we consider a policy that chooses a shortest queue whenever the minimum queue length is at most a specified threshold and uses a fixed routing rule otherwise. We call this remaining routing choice the *fallback rule*; uniform routing and choosing a shortest queue among a fixed number of independent uniform samples are two examples. For every fixed fallback rule in the family studied here, increasing the priority threshold beyond one job decreases limiting waiting and sojourn times in convex order while preserving their means. Thus, for every target, it reduces the expected amount by which delay exceeds that target. Every diverging priority threshold recovers the full JSQ stationary profile and delay laws when the remaining routing satisfies Assumption 1.

The mechanism behind the NDS results is the relation between queue occupancy and unused service capacity. Flow balance fixes the same mean number of idle servers for every stable policy at a given arrival rate. With service rates normalized to one, the population drift equals the number of idle servers minus spare capacity, so its average at a given population depends on the expected number of idle servers conditional on that population. In NDS, the number of idle servers remains on the scale of the fixed spare capacity even though the idle fraction vanishes. Service completions at one-job queues create idle servers, while arrivals remove idle servers whenever one is available. A larger limiting fraction of one-job queues at a given population therefore yields greater conditional mean idleness.

By filling one-job queues before extending longer queues, one-job priority produces the same limiting fraction of one-job queues, and hence the same conditional idleness, as JSQ. JIQ can instead send an arrival to a longer queue while a one-job queue remains, producing more conditional idleness at the same population level. With growing spare capacity, jobs beyond the second position become negligible on the relevant congestion scale. Routing among longer queues then disappears from the limiting population and idleness dynamics, yielding the common stationary limits.

The general NDS result formalizes this mechanism through an approximation linking the fraction of queues with waiting jobs to the total population. The approximation must remain accurate after its error is multiplied by the number of idle servers (Assumption 2). Together with the basic routing conditions, it determines the stationary population law and limiting mean delays (Theorem 1). Policies with the same limiting occupancy relation therefore have the same population law and mean delays. Under these two conditions, the limiting population is stochastically bounded below by the JSQ limit and above by the JIQ limit.

Theorem 5 controls idleness-weighted occupancy tails through ordinary tails, uniformly over queue-length thresholds and eligible policies. Proposition 3 combines these bounds with stationary idleness balance to derive the weighted approximation from ordinary occupancy convergence and ordinary queue-tail control. We verify the condition directly under one-job priority, uniformly over the eligible routing choices among longer queues. For the fixed fallback family in Example 2, which includes JIQ and idle-first sampling, we establish ordinary profile convergence and tail control and apply this criterion.

Theorem 4 gives process convergence to the corresponding diffusion in each regime on every finite time interval. The conclusion holds in stationarity and from initial laws on full queue configurations bounded by a common constant multiple of the corresponding stationary laws, provided the scaled initial observations converge in distribution. For these initial laws, taking the many-server and long-time limits in either order gives the same invariant law, including convergence of scaled population means.

#### Relation to earlier work.

Table 1 compares the available process and stationary limits. For this comparison, let $N$ be the number of rate-one servers, let $\Delta_{N}$ denote aggregate spare capacity, and fix $\beta>0$.

| Routing class | Process limit | Stationary convergence | Limit interchange |
|---|---|---|---|
| Nondegenerate slowdown $\Delta_{N}=\beta$ |  |  |  |
| JSQ | [15] | Theorem 1 | Theorem 4 |
| Assumptions 1 and 2, including I1F, JIQ, and idle-first sampling | Theorem 4 | Theorem 1 | Theorem 4 |
| Super-Halfin–Whitt $1\ll\Delta_{N}\ll\sqrt{N}$ |  |  |  |
| JSQ with power-law $\Delta_{N}$ | [38] | [38] | [38] |
| All policies under Assumption 1 | Theorem 4 | Theorem 2 | Theorem 4 |
| Halfin–Whitt $\Delta_{N}=\beta\sqrt{N}$ |  |  |  |
| JSQ | [12] | [8] | [8] |
| Idle-first sampling, including JIQ | [29] | Theorem 3 | Theorem 4 |
| All policies under Assumption 1 | Theorem 4 | Theorem 3 | Theorem 4 |

Table 1: Process limits, convergence of finite-system stationary distributions, and limit interchange, by regime and routing class.

Following Atar’s NDS framework for pooled systems [2], Gupta and Walton [15, Section 5] identified the role of one-job queues in capacity loss and explained how information about longer queues can improve higher delay moments while preserving the limiting mean. Our NDS results establish stationary convergence to their JSQ invariant law and to the laws underlying their JIQ and I1F approximations, together with a general occupancy criterion for population limits.

In the super-Halfin–Whitt window, Liu and Ying [24] obtained stationary scaling bounds for a class of policies with finite buffers. Zhao, Banerjee, and Mukherjee [38] established the JSQ diffusion and its stationary Gamma limit under power-law spare-capacity scaling. Our common estimates extend this stationary limit to every eligible policy sequence and to arbitrary spare-capacity sequences within the window.

In the Halfin–Whitt regime [16], Eschenfeldt and Gamarnik [12] obtained the two-dimensional JSQ diffusion, and Mukherjee, Borst, van Leeuwaarden, and Whiting [29] established the same transient limit for idle-first sampling, including JIQ. Braverman [8] proved the JSQ stationary approximation and diffusion ergodicity, and later obtained convergence rates for finite buffers [9]. Our Halfin–Whitt result establishes stationary convergence and limit interchange throughout the class in Assumption 1. For ordinary shortest-of-sample routing, the coupling analysis of Mukherjee et al. [30] also gives the JSQ diffusion when the sample size grows sufficiently quickly. This sampling rule can miss idle servers outside its sample and need not satisfy our exact idle-priority condition.

At fixed subcritical load, Stolyar [32] proved that the stationary probability of waiting vanishes under pull-based routing, while Foss and Stolyar [14] obtained the same conclusion for JIQ with general service times when the load is below one half. With finite buffers and sub-Halfin–Whitt power-law scaling, Liu and Ying [23] proved vanishing stationary waiting probabilities for a policy class including JSQ and JIQ. Liu, Gong, and Ying [22] obtained analogous guarantees for Coxian-2 service times; both analyses use Stein’s method and state-space collapse. The present paper studies the more congested NDS, super-Halfin–Whitt, and Halfin–Whitt regimes, with infinite buffers and nontrivial scaled congestion limits.

Beyond the regimes studied here, Jhunjhunwala, Hurtado-Lange, and Maguluri [18] obtain a stationary exponential limit for JSQ when spare capacity is $N^{1-\alpha}$ with $\alpha>1$. Banerjee, Budhiraja, and Estevez [3] obtain a rank-gap diffusion and stationary interchange for a fixed number of queues. For growing systems under extreme congestion, Banerjee, Budhiraja, and Loeser [4] obtain an infinite-dimensional rank-gap limit. These rank-gap models allow routing without exact idle priority.

The uniform estimates build on mixed workload–unused-service bounds in steady-state heavy traffic [11, 39, 17] and the idleness–congestion estimates of Liu and Ying [24]. Related moment estimates support stationary approximations for multiclass networks: Ye and Yao [37] justify interchange under moment conditions on interarrival and service times, while Braverman, Dai, and Miyazawa [7] use moment state-space collapse to control boundary-conditioned transforms under static buffer priority. The fixed-fallback profile analysis connects with Mitzenmacher’s closed-supermarket equations [28] and uses invariant-measure convergence in the spirit of Benaïm and Le Boudec [5]. Our cubic potential and product identity give tail bounds uniform over thresholds and policies, preserving the profile mean and its contribution to the population drift.

#### Organization.

Section 2 introduces the model and presents the main results on stationary congestion, limit interchange, and customer delay. Section 3 develops the uniform stationary estimates and the methods for identifying limiting stationary laws and averaging idleness in the population dynamics. Section 4 applies these tools to prove the main results, with supporting technical proofs collected in the appendices.

## 2 Routing information and stationary performance

There are $N$ homogeneous single-server queues with infinite buffers. Arrivals form a Poisson process of rate $\lambda_{N}=N-\Delta_{N}$, where $0<\Delta_{N}<N$. Service times are independent rate-one exponentials, independent of the arrival process. An arrival is routed immediately, remains at its chosen server, and receives first-come, first-served (FCFS) service. Routing probabilities depend only on the current queue-length vector and $N$ and are time-homogeneous. For $i=1,\ldots,N$, let $Q_{i}^{N}(t)$ be the number of jobs at server $i$ at time $t$, including any job in service, and write $Q^{N}(t)=(Q_{i}^{N}(t))_{i=1}^{N}$. We write $Q^{N}=(Q_{i}^{N})_{i=1}^{N}$ for a stationary queue-length vector and define

$$S_{N}=\sum_{i=1}^{N}Q_{i}^{N},\qquad I_{N}=\#\{i:Q_{i}^{N}=0\},\qquad Z_{m,N}=\#\{i:Q_{i}^{N}\geq m\},\qquad X_{N}=S_{N}/N.$$

Here $S_{N}$ is the total population, $I_{N}$ is the number of idle servers, $Z_{m,N}$ counts queues with at least $m$ jobs, and $X_{N}$ is the population per server. The index $m$ ranges over the nonnegative integers $\mathbb{N}_{0}=\{0,1,\ldots\}$, so $Z_{0,N}=N$ and $Z_{1,N}=N-I_{N}$. The total number of waiting jobs is $W_{N}=S_{N}-N+I_{N}$. We write $S_{N}(t)$ and $I_{N}(t)$ for the total population and number of idle servers at time $t$, with analogous notation for the other quantities. We use $\ell^{1}$ for the space of absolutely summable sequences, with norm $\|u\|_{1}=\sum_{k\geq 1}|u_{k}|$. The empirical tail profile of waiting jobs per queue is $u^{N}=(u_{k}^{N})_{k\geq 1}$, where $u_{k}^{N}=Z_{k+1,N}/N$ and $\|u^{N}\|_{1}=W_{N}/N$; set $u_{0}^{N}=1$.

For a real number $x$, write $x^{+}=\max\{x,0\}$, and for an event $B$, let $\mathbf{1}_{B}$ denote its indicator. We write $\Rightarrow$ for weak convergence and $W_{p}$ for Wasserstein distance of order $p\geq 1$, using the Euclidean metric unless another metric is stated. For a deterministic queue state $q=(q_{i})_{i=1}^{N}\in\mathbb{N}_{0}^{N}$, notation such as $I_{N}(q)$ and $Z_{m,N}(q)$ denotes the same statistics evaluated at $q$. Let $\iota$ denote the server selected by an arrival in that state. All routing rules satisfy the following condition.

###### Assumption 1 (Idle priority and comparison with uniform routing).

In every queue state $q$, an arrival joins an idle server whenever $I_{N}(q)>0$. For every $q\in\mathbb{N}_{0}^{N}$ and every integer $m\geq 0$,

$$\mathbb{P}(q_{\iota}\geq m\mid q)\leq Z_{m,N}(q)/N.$$

The inequality (1) means that, conditional on the queue state, the chosen queue is stochastically no longer than a uniformly selected queue. JSQ, I1F, JIQ, and idle-first shortest-of-$d$ sampling with any integer $d\geq 1$ satisfy Assumption 1. When all servers are busy, uniform routing satisfies (1) with equality. Choosing a shortest queue, or a one-job queue when one is available, selects a queue of minimum length and therefore satisfies the inequality. Choosing a shortest queue among $d\geq 1$ independent uniform samples gives conditional probability $(Z_{m,N}(q)/N)^{d}\leq Z_{m,N}(q)/N$ of selecting a queue with at least $m$ jobs, for every $m\geq 0$. All these policies require locating an idle server whenever one exists. The communication needed to implement this requirement depends on how the dispatcher obtains and updates queue information.

Under Assumption 1, the queue-length process has a unique stationary law $\Pi_{N}$ with finite population moments of every order for each fixed $N$ (Lemma 1).

### 2.1 Stationary limits across loading regimes

We compare stationary congestion as spare capacity increases from the NDS scale to the Halfin–Whitt scale.

#### The NDS regime.

The spare capacity is fixed: $\Delta_{N}=\beta>0$. Flow balance gives $\mathbb{E}I_{N}=\beta$ for every policy considered here. This common average utilization leaves room for different congestion distributions because unused capacity can occur at different population levels. Since the total-population drift is $I_{N}-\beta$, the relevant quantity is $\mathbb{E}[I_{N}\mid X_{N}]$, the mean number of idle servers conditional on the population per server.

The fraction of queues containing at least two jobs provides the routing information needed to identify the corresponding conditional mean in the many-server limit. Let $A:(1,\infty)\to(0,1]$ be a candidate approximation, fixed as $N$ varies. For each compact set $K\subset(1,\infty)$, the integrand below is defined to be zero when $X_{N}\notin K$.

###### Assumption 2 (Weighted occupancy approximation).

The function $A$ is locally Lipschitz and, for every compact $K\subset(1,\infty)$,

$$\mathbb{E}\left[(I_{N}+1)\left|\frac{Z_{2,N}}{N}-A(X_{N})\right|\mathbf{1}_{\{X_{N}\in K\}}\right]\longrightarrow 0.$$

Thus $A(x)$ approximates the fraction of queues with waiting jobs when the population per server is $x$. The factor $I_{N}+1$ requires ordinary and idleness-weighted mean errors to vanish on each compact population set, controlling the approximation in the population drift. Proposition 3 derives this weighted approximation from ordinary occupancy convergence and ordinary queue-tail control. For example, JSQ and I1F satisfy this condition with $A(x)=\min\{x-1,1\}$, while JIQ satisfies it with $A(x)=(x-1)/x$. Examples 1–4 give the resulting laws and the extension to fixed fallback rules.

Since $I_{N}/N\to 0$, the corresponding fraction of one-job queues is $1-A(x)$. A completion at one of these queues creates an idle server, while an arrival removes an idle server whenever one exists. The normalized birth and death rates of idleness are therefore $1-A(x)$ and one, giving a geometric equilibrium with conditional mean

$$g(x)=\frac{1-A(x)}{A(x)},\qquad x>1.$$

Although the idle fraction vanishes, the number of idle servers remains on the same scale as the spare capacity $\beta$. Its conditional mean contributes $g(x)-\beta$ to the population drift. On the time scale $Nt$, the normalized arrival and service fluctuations have total variance rate two. These drift and variance coefficients lead to the candidate stationary population density and probability law

$$p_{g,\beta}(x)=\frac{1}{C_{g,\beta}}\exp\left\{-\beta x+\int_{2}^{x}g(u)\,\mathrm{d}u\right\},\qquad x>1,\qquad\pi_{g,\beta}(\mathrm{d}x)=p_{g,\beta}(x)\,\mathrm{d}x,$$

where $C_{g,\beta}$ is the normalizing constant. The density $p_{g,\beta}$ solves the stationary balance equation $p_{g,\beta}^{\prime}(x)=\{g(x)-\beta\}p_{g,\beta}(x)$. Let $T_{N}^{\mathrm{w}}$ and $T_{N}^{\mathrm{s}}$ denote the waiting and sojourn times of a stationary arrival. For a random population $X>1$, define the idleness variable $I$ conditionally by

$$\mathbb{P}(I=i\mid X=x)=A(x)\{1-A(x)\}^{i},\qquad i\in\mathbb{N}_{0},$$

with $I=0$ when $A(X)=1$.

The next theorem uses the weighted occupancy approximation in Assumption 2 to identify the joint stationary limit of population and idleness. It also supplies the moment convergence needed to recover limiting mean waiting and sojourn times from the population law.

###### Theorem 1 (NDS stationary congestion and conditional capacity loss).

Under Assumptions 1 and 2,

$$\frac{x-1}{x}\leq A(x)\leq\min\{x-1,1\},\qquad x>1.$$

The density (3) is well defined, and $X_{N}$ converges to $X\sim\pi_{g,\beta}$ in Wasserstein distance of every order $1\leq p<2$. Moreover,

$$(X_{N},I_{N})\Rightarrow(X,I),$$

and $\mathbb{E}[I\mid X=x]=g(x)$, $\mathbb{E}I=\beta$, and $(I_{N})$ is uniformly integrable. The stationary customer means and immediate-service probability satisfy

$$\mathbb{E}T_{N}^{\mathrm{w}}\longrightarrow\mathbb{E}(X-1),\qquad\mathbb{E}T_{N}^{\mathrm{s}}\longrightarrow\mathbb{E}X,\qquad\mathbb{P}(T_{N}^{\mathrm{w}}=0)\longrightarrow\mathbb{E}[1-A(X)].$$

The corresponding conditional mean idleness satisfies

$$\frac{(2-x)^{+}}{x-1}\leq g(x)\leq\frac{1}{x-1},\qquad x>1,$$

and $\mathbb{E}g(X)=\beta$. The estimate (2) also justifies the drift averaging used to prove process convergence and interchange in Theorem 4. Consequently, policies with the same $A$ have the same limiting population law, population diffusion, and mean delays.

###### Example 1 (One-job priority: JSQ and I1F).

A one-job priority policy satisfies Assumption 1 and routes to a one-job queue whenever no server is idle and a one-job queue exists. This class includes JSQ and I1F, which uses uniform routing when every queue has at least two jobs. More generally, the routing used when every queue has at least two jobs may depend on the full state and on $N$, subject to (1). A state-dependent choice of rank $R$ among queues ordered from shortest to longest satisfies (1) whenever $\mathbb{P}(R\leq r\mid q)\geq r/N$ for every rank $r$. Such a rule belongs to this class when it also gives priority to idle and one-job queues. Every sequence of such policies verifies Assumption 2 with

$$A(x)=\min\{x-1,1\},\qquad g(x)=g_{*}(x):=\frac{(2-x)^{+}}{x-1}.$$

Proposition 8 proves the required approximation uniformly over the eligible fallback rules. Thus JSQ, I1F, and state- or system-size-dependent one-job priority policies share the population density

$$p_{g_{*},\beta}(x)=\frac{\beta(1+\beta)^{2}}{1+\beta e^{1+\beta}}\begin{cases}(x-1)e^{-(\beta+1)(x-2)},&1<x\leq 2,\\ e^{-\beta(x-2)},&x\geq 2.\end{cases}$$

###### Example 2 (Idle priority with a fixed fallback function).

This family uses an idle server whenever possible and a fixed rule for choosing among busy servers otherwise. We describe the latter rule through the tail probabilities of the selected queue length. Let $F:[0,1]\to[0,1]$ be a nondecreasing Lipschitz function satisfying

$$F(0)=0,\qquad F(1)=1,\qquad F(z)\leq z\quad(0\leq z\leq 1).$$

A policy has fallback rule $F$ if it gives exact priority to idle servers and, in every state $q$ with $I_{N}(q)=0$, satisfies

$$\mathbb{P}(q_{\iota}\geq m\mid q)=F(Z_{m,N}(q)/N),\qquad m\geq 1.$$

The function $F$ is fixed as $N$ varies.

At a fixed population level, let $a$ be the first coordinate of a candidate equilibrium profile. The geometric idleness balance above gives limiting probability $a$ that all servers are busy. Fallback is therefore active for a fraction $a$ of arrivals, and balance across queue-length thresholds yields the recurrence below. For $y=x-1>0$ waiting jobs per server, define $q^{F}(y)=(q_{k}^{F}(y))_{k\geq 1}$ using the unique parameter $a_{F}(y)\in(0,1)$ satisfying

$$q_{0}^{F}(y)=1,\qquad q_{1}^{F}(y)=a_{F}(y),\qquad q_{k+1}^{F}(y)=a_{F}(y)F(q_{k}^{F}(y))\quad(k\geq 1),\qquad\sum_{k\geq 1}q_{k}^{F}(y)=y.$$

At $y=0$, set $a_{F}(0)=0$, $q_{0}^{F}(0)=1$, and $q_{k}^{F}(0)=0$ for $k\geq 1$. Theorem 7 establishes existence, uniqueness, and attraction of this equilibrium profile. Proposition 7 verifies Assumption 2 with

$$A(x)=a_{F}(x-1),\qquad g(x)=g_{F}(x):=\frac{1-a_{F}(x-1)}{a_{F}(x-1)},$$

and also gives the full stationary profile limit

$$(X_{N},u^{N})\Rightarrow(X,q^{F}(X-1))\quad\text{in }\mathbb{R}\times\ell^{1},\qquad X\sim\pi_{g_{F},\beta}.$$

The profile coordinate $q_{1}^{F}(x-1)=a_{F}(x-1)$ determines population congestion through Theorem 1; the full profile identifies customer delay.

###### Example 3 (Join-idle-queue).

JIQ, also called idle-queue-first (IQF), gives priority to idle servers and uses uniform routing when every server is busy, so $F(z)=z$. It uses the idle-server information underlying the low-communication policy of Lu et al. [25]. Its equilibrium profile is geometric:

$$a_{F}(y)=\frac{y}{1+y},\qquad q_{k}^{F}(y)=\left(\frac{y}{1+y}\right)^{k}.$$

Hence $A(x)=(x-1)/x$, $g(x)=1/(x-1)$, and

$$X-1\sim\operatorname{Gamma}(2,\beta).$$

Here and below, the Gamma parameters specify shape and rate, in that order. The JIQ law (8) and the one-job priority density (6) validate the stationary population laws underlying the I1F and IQF approximations of Gupta and Walton [15], alongside their rigorous JSQ diffusion limit. For example, at $\beta=1$, the limiting mean waiting time is approximately $1.2384$ under one-job priority and $2$ under JIQ, an increase of about $61.5\%$.

###### Example 4 (Idle-first sampling).

Choosing an idle server whenever possible and otherwise the shortest of $d$ independent uniform samples with replacement gives $F(z)=z^{d}$ for a fixed integer $d\geq 1$. More generally, each arrival that finds all servers busy may draw an integer-valued sample size $D\geq 1$ from a fixed distribution independent of the queue state and then choose the shortest of $D$ independent uniform samples. If $\mathbb{E}D<\infty$, this gives $F(z)=\mathbb{E}z^{D}$. The bound $|z^{d}-w^{d}|\leq d|z-w|$ for $z,w\in[0,1]$ makes $F$ Lipschitz with constant at most $\mathbb{E}D$, and $D\geq 1$ gives $F(z)\leq z$. These functions, including fixed convex mixtures, satisfy the conditions on $F$ in Example 2, so its conclusions apply. The use of global idle-server information is the same as in the JIQ($d$) architecture of Mukherjee et al. [29]. The usual JSQ($d$) rule can miss an idle server outside its sample and need not satisfy Assumption 1.

The bounds on conditional mean idleness also yield a comparison of limiting population laws for policies satisfying Assumptions 1 and 2. At a fixed $\beta$, let $X_{\mathrm{JSQ}}$, $X_{g}$, and $X_{\mathrm{JIQ}}$ have the corresponding limiting population laws. Equations (3) and (5) give

$$X_{\mathrm{JSQ}}\leq_{\mathrm{lr}}X_{g}\leq_{\mathrm{lr}}X_{\mathrm{JIQ}}.$$

Here $\leq_{\mathrm{lr}}$ denotes *likelihood ratio order*: the ratio of the larger law’s density to the smaller law’s density is nondecreasing. This order implies the usual stochastic order, denoted by $\leq_{\mathrm{st}}$. Indeed, the derivative of $\log(p_{g,\beta}/p_{g_{*},\beta})$ is $g-g_{*}\geq 0$, and the upper comparison follows in the same way. Thus JSQ and JIQ bound the limiting population and mean delay over this class, and every one-job priority policy attains the JSQ population law.

Within the fallback family, $F\leq G$ gives $g_{F}\leq g_{G}$ and the same likelihood ratio ordering of population laws; Proposition 4 proves this comparison. In particular, increasing the number $d$ of fallback samples decreases stationary congestion.

For growing spare capacity, Assumption 1 yields a common stationary limit in each of the two regimes below. We call a stationary limit *universal* over a routing class when every eligible sequence of policies has the same limiting law for the stated scaled observable.

#### The super-Halfin–Whitt regime.

Assume

$$\Delta_{N}\longrightarrow\infty,\qquad\Delta_{N}/\sqrt{N}\longrightarrow 0.$$

The waiting population is then of order $N/\Delta_{N}=o(N)$. When all servers are busy, the bound (1) limits the probability of joining a queue that already contains waiting jobs by $Z_{2,N}/N$. Lemma 4 shows that jobs beyond the second position are negligible on the waiting-population scale and under the idleness weight entering the population equation. The averaged capacity balance can therefore be written in terms of the waiting population alone, yielding a common population limit for all policies satisfying Assumption 1.

Set $Y_{N}=\Delta_{N}(S_{N}-N)/N$. Let $G$ have the $\operatorname{Gamma}(2,1)$ law, denoted by $\pi_{\mathrm{shw}}$.

###### Theorem 2 (Stationary universality in the super-Halfin–Whitt window).

Under (9), every sequence of policies satisfying Assumption 1 obeys

$$Y_{N}\Rightarrow G,\qquad\mathbb{E}Y_{N}\longrightarrow 2,$$

with convergence in Wasserstein distance of every order $1\leq p<2$. The same conclusions hold for $\Delta_{N}W_{N}/N$ and $\Delta_{N}Z_{2,N}/N$.

Theorem 2 extends the JSQ Gamma limit of Zhao, Banerjee, and Mukherjee [38, Theorem 2.7] to this routing and scaling scope.

The NDS laws recover this Gamma law as their spare-capacity parameter grows. For fixed $g$ satisfying (5), let $X^{(\beta)}\sim\pi_{g,\beta}$ and put $r(y)=\int_{2}^{1+y}g(u)\,\mathrm{d}u-\log y$. The bounds give $r(y)\leq 1$ for $y>0$ and $-1\leq r^{\prime}(y)\leq 0$ for $0<y\leq 1$, so $r(0+)$ is finite. The density of $\beta(X^{(\beta)}-1)$ is proportional to $ze^{-z}\exp\{r(z/\beta)\}$, and dominated convergence yields $\beta(X^{(\beta)}-1)\Rightarrow G$ as $\beta\to\infty$.

#### The Halfin–Whitt regime.

Set $\Delta_{N}=\beta\sqrt{N}$ for fixed $\beta>0$. Lemma 5 shows that jobs beyond the second position are negligible on the $\sqrt{N}$ scale, while idleness and the number of queues with waiting jobs both remain visible on that scale. Their reflected equations depend only on the two conditions in Assumption 1. Let $U_{N}=-I_{N}/\sqrt{N}$ and $V_{N}=Z_{2,N}/\sqrt{N}$. The limiting reflected diffusion on $(-\infty,0]\times[0,\infty)$ is driven by a standard Brownian motion $B$ and a nondecreasing regulator $R$ with $R(0)=0$:

$$\displaystyle U(t) \displaystyle=U(0)+\sqrt{2}B(t)-\beta t+\int_{0}^{t}\{-U(s)+V(s)\}\,\mathrm{d}s-R(t),$$

$$\displaystyle V(t) \displaystyle=V(0)-\int_{0}^{t}V(s)\,\mathrm{d}s+R(t).$$

The regulator increases only when $U(t)=0$, as expressed by

$$\int_{0}^{\infty}\mathbf{1}_{\{U(t)<0\}}\,\mathrm{d}R(t)=0.$$

The diffusion has a unique invariant law, denoted by $\Pi_{\beta}$. The solution map is well posed by Eschenfeldt and Gamarnik [12, Lemma 1], and existence, uniqueness, and exponential ergodicity of its invariant law follow from Braverman [8, Theorem 3 and Corollary 1]. Let $(U,V)$ have law $\Pi_{\beta}$.

###### Theorem 3 (Halfin–Whitt stationary universality).

For every sequence of policies satisfying Assumption 1,

$$(U_{N},V_{N})\Rightarrow(U,V),$$

in stationarity, with convergence in Wasserstein distance of every order $1\leq p<2$. Consequently,

$$\frac{S_{N}-N}{\sqrt{N}}\Rightarrow U+V,\qquad\frac{\mathbb{E}(S_{N}-N)}{\sqrt{N}}\longrightarrow\mathbb{E}_{\Pi_{\beta}}(U+V).$$

The stationary theorem covers every policy satisfying Assumption 1. It complements the transient universality for idle-first sampling established by Mukherjee et al. [29] and the JSQ stationary approximation of Braverman [8].

### 2.2 Process limits and interchange of limits

The invariant laws of the diffusion limits below coincide with the corresponding stationary limits in Section 2.1. Under the initialization conditions specified below, taking the many-server limit before the long-time limit yields the same invariant law as taking them in the reverse order. For NDS and super-Halfin–Whitt, respectively, define

$$\widehat{X}_{N}(t)=S_{N}(Nt)/N,\qquad\widehat{Y}_{N}(t)=\frac{\Delta_{N}}{N}\left\{S_{N}\left(\frac{N}{\Delta_{N}^{2}}t\right)-N\right\}.$$

Their limiting diffusions are

$$\displaystyle\mathrm{d}X(t) \displaystyle=\sqrt{2}\,\mathrm{d}B(t)+\{g(X(t))-\beta\}\,\mathrm{d}t,\qquad X(t)>1,$$

$$\displaystyle\mathrm{d}Y(t) \displaystyle=\sqrt{2}\,\mathrm{d}B(t)+\left\{\frac{1}{Y(t)}-1\right\}\,\mathrm{d}t,\qquad Y(t)>0,$$

with invariant laws $\pi_{g,\beta}$ and $\pi_{\mathrm{shw}}$, respectively. In the Halfin–Whitt regime, define $(U_{N}(t),V_{N}(t))=(-I_{N}(t),Z_{2,N}(t))/\sqrt{N}$ on the physical time scale; its limit is (11)–(12). Write $\mathcal{X}_{N}$ for the appropriate scaled process, $\mathcal{X}$ for its limiting diffusion, and $\pi$ for the corresponding invariant law. Process convergence is in $D([0,T],\mathbb{R})$ for the one-dimensional processes and $D([0,T],\mathbb{R}^{2})$ for the pair, with the Skorokhod $J_{1}$ topology.

Recall that $\Pi_{N}$ is the stationary law of the full queue vector. For nonstationary initial laws $\zeta_{N}$ on full queue vectors, assume independence from future arrival, service, and routing randomness and

$$\zeta_{N}(\mathcal{A})\leq C\Pi_{N}(\mathcal{A})\quad\text{for every set of queue vectors }\mathcal{A},\qquad\operatorname{Law}_{\zeta_{N}}(\mathcal{X}_{N}(0))\Rightarrow\nu,$$

where $C<\infty$ is independent of $N$. This condition bounds the initial probability of every full-configuration event by a constant times its stationary probability, including events that specify how jobs are distributed among servers. For example, in NDS, conditioning $\Pi_{N}$ on $X_{N}$ lying in a fixed interval with positive limiting probability satisfies this condition.

###### Theorem 4 (Stationary processes and interchange of limits).

Suppose Assumption 1 holds and, in NDS, Assumption 2 also holds. In each of the three regimes, the stationary processes $\mathcal{X}_{N}$ converge on every finite time interval to the stationary diffusion $\mathcal{X}$. Under (15), they converge instead to $\mathcal{X}$ with initial law $\nu$ and Brownian motion independent of its initial state, and

$$\lim_{N\to\infty}\lim_{t\to\infty}\operatorname{Law}_{\zeta_{N}}(\mathcal{X}_{N}(t))=\pi=\lim_{t\to\infty}\lim_{N\to\infty}\operatorname{Law}_{\zeta_{N}}(\mathcal{X}_{N}(t)).$$

For every $1\leq p<2$, the stationary marginal limits, the fixed-time limits just described, and the inner and iterated limits in (16) hold in $W_{p}$. These convergences preserve expectations of continuous functions bounded in absolute value by $C^{\prime}(1+\|x\|^{a})$ for some $C^{\prime}<\infty$ and $0<a<2$. In particular, both orders of limits of the scaled coordinate means equal their means under $\pi$.

### 2.3 Queue-length information and delay distributions in NDS

Fix $\Delta_{N}=\beta>0$. Under one-job priority, Example 1 and Theorem 1 give the same limiting population law and mean delays as JSQ. We compare JSQ with the fixed fallback family of Example 2 (including JIQ and idle-first sampling) and its threshold-priority extensions. For a fixed fallback, increasing priority beyond one job reduces expected delay in excess of every target while preserving the mean.

For a fixed integer $r\geq 1$ and a fixed $F$ as in Example 2, a threshold-priority rule chooses a shortest queue whenever the minimum queue length is at most $r$ and otherwise uses the fallback tail probabilities $F(Z_{m,N}(q)/N)$ in state $q$. Uniform fallback gives the idle-$r$-first rule $\mathrm{I}_{r}\mathrm{F}$ discussed by Gupta and Walton [15, Section 5.2].

#### From occupancy to delay.

For each policy, let $X$ have its limiting population law and write $q(x)=(q_{m}(x))_{m\geq 1}$ for its limiting occupancy profile at population level $x>1$. The coordinate $q_{m}(x)$ is the fraction of queues with at least $m$ waiting jobs, corresponding to $u_{m}^{N}=Z_{m+1,N}/N$, and $\sum_{m\geq 1}q_{m}(x)=x-1$. Let $D_{N}$ be the number of jobs already at the server selected by a stationary arrival, including any job in service. Stationary level balance matches the rate of arrivals joining queues with at least $m$ jobs to the rate of service completions from queues with at least $m+1$ jobs. For these policies, this balance holds conditional on the limiting population and identifies $q_{m}(x)$ as the limiting probability of at least $m$ jobs ahead. Let $E_{n}$ be the sum of the first $n$ variables in a sequence of independent rate-one exponential random variables, with $E_{0}=0$. By FCFS and memorylessness, the limiting number of jobs ahead $D$ and the waiting and sojourn times satisfy

$$\begin{gathered}\mathbb{P}(D\geq m\mid X=x)=q_{m}(x),\qquad m\geq 1,\\ \operatorname{Law}(T^{\mathrm{w}}\mid X,D=d)=\operatorname{Law}(E_{d}),\qquad\operatorname{Law}(T^{\mathrm{s}}\mid X,D=d)=\operatorname{Law}(E_{d+1}),\qquad d\geq 0.\end{gathered}$$

Lemma 6 proves convergence of the laws of $D_{N}$ and the two delays to these laws in Wasserstein distance of order one.

The policy-specific profiles make these delay laws explicit. Idle priority with fallback $F$ has $q_{m}(x)=q_{m}^{F}(x-1)$. For $x>1$, the JSQ profile is

$$q_{m}^{\mathrm{JSQ}}(x)=\min\{1,(x-m)^{+}\},\qquad m\geq 1,$$

and we extend it by zero for $x\leq 1$. For priority threshold $r$ and fallback $F$, the profile is

$$\displaystyle q_{m}^{r,F}(x) \displaystyle=\min\{1,(x-m)^{+}\}, \displaystyle 1\leq m\leq r,$$

$$\displaystyle q_{r+k}^{r,F}(x) \displaystyle=q_{k}^{F}((x-r-1)^{+}), \displaystyle k\geq 1.$$

The first $r$ coordinates coincide with JSQ; the remaining coordinates form the fallback profile for the excess population above level $r+1$. Proposition 6 proves the profile limits for JSQ and these threshold policies.

#### Comparing priority levels.

At population level $x=3$, the limiting JSQ waiting time is the sum of two independent rate-one exponentials, whereas the I1F waiting time is exponential with mean two. Both conditional means equal two. Write $T_{P}^{\mathrm{w}}$ and $T_{P}^{\mathrm{s}}$ for the limiting waiting and sojourn times under policy $P$. Use $T_{r,F}^{\mathrm{w}},T_{r,F}^{\mathrm{s}}$ for threshold $r$ with fallback $F$, and $T_{F}^{\mathrm{w}},T_{F}^{\mathrm{s}}$ for idle priority with fallback $F$. For integrable variables, *increasing convex order*, written $U\leq_{\mathrm{icx}}V$, means $\mathbb{E}(U-t)^{+}\leq\mathbb{E}(V-t)^{+}$ for every real $t$; *convex order*, written $U\leq_{\mathrm{cx}}V$, additionally requires equal means [31, Sections 3.A and 4.A]. These orders compare expected delay in excess of every target.

###### Proposition 1 (Delay comparison and information about longer queues).

For every $F$ as in Example 2,

$$T^{\mathrm{w}}_{1,F}\leq_{\mathrm{icx}}T^{\mathrm{w}}_{F},\qquad T^{\mathrm{s}}_{1,F}\leq_{\mathrm{icx}}T^{\mathrm{s}}_{F}.$$

For the same $F$ and every integer $r\geq 1$,

$$T^{\mathrm{w}}_{\mathrm{JSQ}}\leq_{\mathrm{cx}}T^{\mathrm{w}}_{r+1,F}\leq_{\mathrm{cx}}T^{\mathrm{w}}_{r,F},\qquad T^{\mathrm{s}}_{\mathrm{JSQ}}\leq_{\mathrm{cx}}T^{\mathrm{s}}_{r+1,F}\leq_{\mathrm{cx}}T^{\mathrm{s}}_{r,F}.$$

As $r\to\infty$, both threshold-priority delay laws converge in Wasserstein distance of order one to their JSQ counterparts.

The mean reaches its JSQ value at one-job priority; further priority levels reduce expected excess delay while preserving that mean.

#### Growing priority thresholds.

The preceding proposition first takes the many-server limit at fixed $r$ and then lets $r\to\infty$. For a threshold growing with the system, let $r_{N}\geq 1$ be integers with $r_{N}\to\infty$, and let $X_{*}$ have density (6). On $\mathbb{R}\times\ell^{1}$, use the metric $|x-x^{\prime}|+\|u-u^{\prime}\|_{1}$.

###### Corollary 1 (Growing shortest-queue priority thresholds).

Suppose a policy chooses a shortest queue whenever the minimum queue length is at most $r_{N}$ and otherwise uses any state- and $N$-dependent fallback satisfying (1). Then

$$(X_{N},u^{N})\Rightarrow(X_{*},q^{\mathrm{JSQ}}(X_{*}))\quad\text{in }\mathbb{R}\times\ell^{1},$$

with convergence also in Wasserstein distance of every order $1\leq p<2$. The stationary laws of the number of jobs ahead, waiting time, and sojourn time converge in Wasserstein distance of order one to their JSQ limiting laws.

## 3 Uniform estimates for stationary limits and interchange

The total-population drift $I_{N}-\Delta_{N}$ makes it necessary to control how unused service capacity varies with congestion. The balance equations relating idleness to occupancy contain products such as $I_{N}Z_{2,N}/N$. Replacing $Z_{2,N}/N$ by a population-dependent approximation therefore produces an error multiplied by $I_{N}$. The estimates below control queue tails and population moments in ordinary expectation and after multiplication by idleness. In NDS, the tail estimates combine with stationary idleness balance to turn ordinary occupancy convergence and ordinary queue-tail control into the weighted approximation in Assumption 2, as shown in Proposition 3.

### 3.1 Uniform stationary estimates

In fixed-system calculations throughout the proofs, we suppress the index $N$, writing $Q=(Q_{i})_{i=1}^{N}$ for $Q^{N}$, $\lambda=\lambda_{N}$, $\Delta=\Delta_{N}$, and similarly $S,I,Z_{m},X,W$ for the corresponding stationary quantities. For a queue vector $q$ and $j\geq 0$, let $M_{j}=\#\{i:q_{i}=j\}$, so $M_{0}=I$ and $M_{1}=N-I-Z_{2}$. For integers $k\geq 1$ and $r\geq 1$, write

$$H_{k}=\sum_{i=1}^{N}(q_{i}-k)^{+},\qquad P_{r,k}=\sum_{i=1}^{N}\bigl((q_{i}-k)^{+}\bigr)^{r},\qquad P_{r}=P_{r,1}.$$

The statistic $H_{k}$, written $H_{k,N}$ when the system size varies, counts jobs above queue-length level $k$; in particular, $H_{1}=W=S-N+I$. The potential $P_{2,k}$ is the sum of the squared excess queue lengths above level $k$. Write $\rho=\lambda/N$. The generator of the full queue-length chain is denoted by $\mathcal{L}$.

###### Lemma 1 (Fixed-system foundations).

Under Assumption 1, the queue-length chain is irreducible and positive recurrent for every $0<\lambda<N$. It has a unique stationary distribution with all polynomial moments of $S$ finite. All polynomial generator identities used below are valid in stationarity.

The Foster–Lyapunov argument and the justification of the stationary generator identities are given in Appendix A.

Applying the generator to population and idleness gives

$$\mathcal{L}S=I-\Delta,\qquad\mathcal{L}I=M_{1}-\lambda\mathbf{1}_{\{I>0\}}=\Delta-I-Z_{2}+\lambda\mathbf{1}_{\{I=0\}}.$$

In stationarity, the first identity gives $\mathbb{E}I=\Delta$. For the squared population, $\mathcal{L}S^{2}=2S(I-\Delta)+\lambda+N-I$. Taking expectations yields

$$\Delta\mathbb{E}S=N-\Delta+\mathbb{E}[SI].$$

This balance also underlies the many-server analysis of Hurtado-Lange and Maguluri [17]. Since $S=N-I+W$, it can be written in terms of the waiting population as

$$\Delta\mathbb{E}W=\mathbb{E}[IW]+N-\Delta+\Delta^{2}-\mathbb{E}I^{2}\leq\mathbb{E}[IW]+N+\Delta^{2}.$$

Thus a bound on mean waiting population requires control of $\mathbb{E}[IW]$, which measures the coexistence of waiting jobs and idle servers.

For a general threshold $k$, the corresponding quantity is $\mathbb{E}[IH_{k}]$: it weights jobs above level $k$ by the number of idle servers in the same configuration. We also control $\mathbb{E}[IH_{k}^{2}]$, the second moment of this excess population under the idleness weight. Together with $\mathbb{E}I=\Delta$, this stronger bound gives the first-moment bound by Cauchy–Schwarz; at $k=1$, it also supplies the mixed moment needed to bound the population second moment. The estimates keep their dependence on $N$ and $\Delta$ explicit and apply in NDS, super-Halfin–Whitt, and Halfin–Whitt.

###### Theorem 5 (Uniform stationary tail estimates).

Under Assumption 1, for every $0<\Delta<N$ and $k\geq 1$,

$$\displaystyle(\mathbb{E}[IH_{k}])^{2} \displaystyle\leq\Delta(2N+\Delta^{2})\mathbb{E}H_{k},$$

$$\displaystyle\mathbb{E}[IH_{k}^{2}] \displaystyle\leq(2N+\Delta^{2})\mathbb{E}H_{k}.$$

Moreover,

$$\displaystyle\frac{\Delta}{N}\mathbb{E}P_{2,k}+\rho\mathbb{E}[P_{2,k}\mathbf{1}_{\{I>0\}}] \displaystyle\leq 2\mathbb{E}H_{k},$$

$$\displaystyle\mathbb{E}[IZ_{2}P_{2,k}] \displaystyle\leq(2N+\Delta^{2})\mathbb{E}H_{k}.$$

The constants and coefficients are independent of the threshold $k$ and the routing policy.

To prove Theorem 5, we use the following generator identity. Let $\Phi$ be a nonnegative function of the queue state such that every transition changing $I$ leaves $\Phi$ unchanged. Assume that $\mathcal{L}\Phi=-C_{\Phi}$ on $\{I>0\}$, where $C_{\Phi}\geq 0$, and that the stationary generator identity for $I(I-1)\Phi$ is justified. These conditions hold for every nonnegative polynomial potential that depends only on the waiting-job counts $((Q_{i}-1)^{+})_{i=1}^{N}$ and is nondecreasing in each coordinate. Write $B_{\Phi}=\mathbb{E}[\Phi\mathbf{1}_{\{I>0\}}]$.

###### Lemma 2 (Generator identity for products).

In stationarity,

$$\mathbb{E}[IZ_{2}\Phi]=\lambda B_{\Phi}+\mathbb{E}[(\Delta I-I^{2})\Phi]-\frac{1}{2}\mathbb{E}[I(I-1)C_{\Phi}]\leq\left(\lambda+\frac{\Delta^{2}}{4}\right)B_{\Phi}.$$

###### Proof.

No transition changes both $I$ and $\Phi$, so the cross term in the generator product rule vanishes. For $G(i)=i(i-1)/2$, the upward increment is $i$ and the downward increment is $1-i$, giving

$$\mathcal{L}G(I)=\Delta I-I^{2}-IZ_{2}+\lambda\mathbf{1}_{\{I>0\}}.$$

Stationarity of $G(I)\Phi$ proves the identity in (24). Since $I$ is integer-valued, $I(I-1)C_{\Phi}\geq 0$, and $(\Delta I-I^{2})\Phi\leq(\Delta^{2}/4)\Phi\mathbf{1}_{\{I>0\}}$. These inequalities prove the bound. ∎

###### Proof of Theorem 5.

Fix $k\geq 1$ and write $m_{k}=\mathbb{E}H_{k}$ and $B_{k}=\mathbb{E}[P_{2,k}\mathbf{1}_{\{I>0\}}]$. Let $b_{k}(q)=\mathbb{P}(q_{\iota}\geq k\mid q)$ and $Z=Z_{k+1}$. The exact linear tail generator is $\mathcal{L}H_{k}=\lambda b_{k}-Z$. For $u=(q_{i}-k)^{+}$, the arrival increment of $u^{3}-u$ is $3u^{2}+3u$ and the service increment is $-3u^{2}+3u$. The subtraction of $u$ makes the increment from $u=0$ to $u=1$ vanish, so creating the first excess job adds no constant term. This keeps the bound proportional to the expected number of jobs above the threshold, with coefficients independent of that threshold. Applying (1) after the cancellation gives

$$\mathcal{L}(P_{3,k}-H_{k})\leq-3(1-\rho\mathbf{1}_{\{I=0\}})P_{2,k}+3(1+\rho\mathbf{1}_{\{I=0\}})H_{k}.$$

Taking stationary expectations gives

$$B_{k}+\frac{\Delta}{N}\mathbb{E}[P_{2,k}\mathbf{1}_{\{I=0\}}]\leq 2m_{k},$$

which is (23) and implies $B_{k}\leq 2m_{k}$.

Put $C_{k}=2H_{k}-Z\geq 0$. The coordinates $I$ and $P_{2,k}$ never change at the same jump, and $\mathcal{L}P_{2,k}=-C_{k}$ whenever $I>0$. Lemma 2 therefore gives

$$\mathbb{E}[IZ_{2}P_{2,k}]\leq(\lambda+\Delta^{2}/4)B_{k}\leq(2N+\Delta^{2})m_{k}.$$

Pointwise Cauchy–Schwarz gives $H_{k}^{2}\leq Z_{k+1}P_{2,k}\leq Z_{2}P_{2,k}$, proving (22). Weighted Cauchy–Schwarz and $\mathbb{E}I=\Delta$ then give

$$(\mathbb{E}[IH_{k}])^{2}\leq\mathbb{E}I\,\mathbb{E}[IH_{k}^{2}]\leq\Delta(2N+\Delta^{2})m_{k}.$$

This proves (21). ∎

For fixed $\Delta=\beta$, (21) gives

$$\frac{\mathbb{E}[IH_{k}]}{N}\leq\left\{\beta\left(2+\frac{\beta^{2}}{N}\right)\frac{\mathbb{E}H_{k}}{N}\right\}^{1/2}.$$

Uniformity over $k$ therefore yields the implication

$$\lim_{k\to\infty}\limsup_{N\to\infty}\mathbb{E}[H_{k}/N]=0\quad\Longrightarrow\quad\lim_{k\to\infty}\limsup_{N\to\infty}\mathbb{E}[IH_{k}/N]=0.$$

The following bounds give tightness of the scaled stationary populations in all three regimes and the uniform integrability needed to obtain limiting mean congestion and delay. The mixed moments provide the corresponding control for the idleness-weighted population measures used in NDS and the super-Halfin–Whitt regime. The idleness moments also bound the error terms in the stationary balance equations and process approximations. The proof is given in Appendix A.2.

###### Proposition 2 (Population and idleness moment bounds).

For every $0<B<\infty$, there is a constant $C_{B}$ such that, under Assumption 1, the following bounds hold for all $N\geq 1$ and $0<\Delta<N$ with $\Delta\leq B\sqrt{N}$:

$$\displaystyle\mathbb{E}I \displaystyle=\Delta, \displaystyle\mathbb{E}I^{2} \displaystyle\leq\Delta^{2}+\sqrt{2N}\,\Delta, \displaystyle\mathbb{E}I^{3} \displaystyle\leq C_{B}N\Delta,$$

$$\displaystyle\mathbb{E}W \displaystyle\leq C_{B}N/\Delta, \displaystyle\mathbb{E}[IW] \displaystyle\leq C_{B}N, \displaystyle\mathbb{E}[IW^{2}] \displaystyle\leq C_{B}N^{2}/\Delta,$$

and

$$\mathbb{E}W^{2}+\mathbb{E}(S-N)^{2}\leq C_{B}N^{2}/\Delta^{2}.$$

For fixed $\Delta=\beta>0$, one also has

$$\sup_{N}\mathbb{E}X_{N}^{2}<\infty,\qquad\sup_{N}\mathbb{E}[I_{N}X_{N}^{2}]<\infty,\qquad\mathbb{E}I_{N}^{2}=O(\sqrt{N}),$$

and

$$\mathbb{E}[(N-Z_{2})P_{2}]\leq C_{\beta}N^{2}.$$

In NDS, these estimates and stationary idleness balance allow us to verify the weighted occupancy approximation from ordinary occupancy convergence and queue-tail control. We fix $\Delta_{N}=\beta>0$, take a locally Lipschitz function $A:(1,\infty)\to(0,1]$, and write $a_{N}=Z_{2,N}/N$.

###### Proposition 3 (Criterion for the weighted occupancy approximation).

Under Assumption 1, Assumption 2 holds if

$$\displaystyle\mathbb{E}\bigl[|a_{N}-A(X_{N})|\mathbf{1}_{\{X_{N}\in K\}}\bigr]\longrightarrow 0\quad\text{for every compact }K\subset(1,\infty),$$

$$\displaystyle\lim_{k\to\infty}\limsup_{N\to\infty}\mathbb{E}[H_{k,N}/N]=0.$$

###### Proof.

For general spare capacity $\Delta_{N}$, the idleness birth and death rates are $M_{1}=N-I-Z_{2}$ and $\lambda_{N}\mathbf{1}_{\{I>0\}}$, so $G_{N}(I)=I(I+1)/(2N)$ satisfies

$$\mathcal{L}G_{N}=1-a_{N}-Ia_{N}+\frac{(\Delta_{N}-1)I-I^{2}}{N}.$$

For $\Delta_{N}=\beta$ and a bounded Lipschitz function $h$ on $\mathbb{R}\times[0,1]$, stationarity and the generator product rule give

$$\left|\mathbb{E}[h(X_{N},a_{N})(1-a_{N}-I_{N}a_{N})]\right|\leq\frac{C_{h}}{N}\mathbb{E}(I_{N}+1)^{2}=O_{h}(N^{-1/2}).$$

Each jump changes the arguments of $h$ by $O(N^{-1})$, so $G_{N}\mathcal{L}h$, the generator cross term, and the last term of (30) multiplied by $h$ are bounded by $C_{h}(I_{N}+1)^{2}/N$. The idleness moment bound in (28) gives the final order.

Let $\widetilde{\mu}_{N}=\operatorname{Law}(X_{N},a_{N})$ and $\widetilde{\eta}_{N}(B)=\mathbb{E}[I_{N}\mathbf{1}_{\{(X_{N},a_{N})\in B\}}]$. The moment bounds (28) make these families tight on $\mathbb{R}\times[0,1]$. For any joint subsequential limit, (31) gives $a\widetilde{\eta}=(1-a)\widetilde{\mu}$. Ordinary convergence places $\widetilde{\mu}$ on $a=A(x)$ for $x>1$, and this identity places $\widetilde{\eta}$ on the same graph wherever $a>0$. Fix $x_{0}>1$, $k\geq 2$, and $0<\varepsilon\leq(x_{0}-1)/(2(k-1))$, and let $G_{\varepsilon}=\{(x,a):x>x_{0},\ a<\varepsilon\}$. On $\{(X_{N},a_{N})\in G_{\varepsilon}\}$, one has $H_{k,N}\geq W_{N}-(k-1)Z_{2,N}\geq(x_{0}-1)N/2$. The bound (22) therefore gives

$$\widetilde{\eta}_{N}(G_{\varepsilon})\leq\frac{4\mathbb{E}[I_{N}H_{k,N}^{2}]}{(x_{0}-1)^{2}N^{2}}\leq\frac{4(2+\beta^{2}/N)}{(x_{0}-1)^{2}}\mathbb{E}[H_{k,N}/N].$$

Portmanteau for the open set $G_{\varepsilon}$ gives $\widetilde{\eta}\{a=0,\ x>x_{0}\}\leq\liminf_{N}\widetilde{\eta}_{N}(G_{\varepsilon})$ along this subsequence, and letting $k\to\infty$ excludes this remaining weighted mass. Testing both limiting measures against $\chi(x)|a-A(x)|$, extended by zero outside $(1,\infty)$, with $\chi\in C_{c}((1,\infty))$ nonnegative and equal to one on $K$, proves (2) along every convergent subsequence and hence for the full sequence. ∎

### 3.2 Identifying stationary population laws

We identify the stationary population laws in NDS and the super-Halfin–Whitt regime from two balance equations. Population balance relates the ordinary and idleness-weighted measures, while an occupancy relation from idleness balance expresses one in terms of the other. The Halfin–Whitt limit retains idleness and the number of queues with waiting jobs as separate coordinates. Its stationary law is the unique invariant law of the reflected diffusion (11)–(12); the proof of Theorem 3 identifies every stationary path limit with this diffusion.

#### Identification from balance equations.

The ordinary measure describes the distribution of population, while its idleness-weighted counterpart records where unused service capacity occurs. The limiting measures are supported on $[\ell,\infty)$, with $\ell=1$ for the NDS population per server and $\ell=0$ for the scaled excess population in the super-Halfin–Whitt regime. For $x>\ell$, combining the occupancy relation with population balance determines the population density. The population balance holds against smooth, compactly supported test functions on $\mathbb{R}$, including those that are nonzero at $x=\ell$, and therefore also constrains any mass assigned to that point by the idleness-weighted measure. The theorem uses the population density’s behavior as $x\downarrow\ell$ to show that this mass is zero. For a measure $\nu$, write $\nu(h)=\int h\,\mathrm{d}\nu$; its distributional derivative $D\nu$ is defined by $(D\nu)(h)=-\nu(h^{\prime})$ for smooth compactly supported test functions $h$.

Fix $\ell\in\mathbb{R}$, a continuous function $b$ on $[\ell,\infty)$, and continuous functions $\phi>0$ and $\psi\geq 0$ on $(\ell,\infty)$. Put $g=\psi/\phi$ and, for a fixed $x_{0}>\ell$, define

$$w(x)=\exp\left\{\int_{x_{0}}^{x}\{g(v)-b(v)\}\,\mathrm{d}v\right\},\qquad x>\ell,\qquad Z=\int_{\ell}^{\infty}w(x)\,\mathrm{d}x.$$

When $Z<\infty$, write $p=Z^{-1}w$ on $(\ell,\infty)$ and extend $p$ and $gp$ by zero to $(-\infty,\ell]$. Let $\mu$ be a probability measure and $\eta$ a finite nonnegative measure on $\mathbb{R}$, both supported on $[\ell,\infty)$, with $\int|b|\,\mathrm{d}\mu<\infty$.

###### Theorem 6 (Identification from stationary balance equations).

Suppose that

$$D\mu=\eta-b\mu\quad\text{on }\mathbb{R},\qquad\phi\eta=\psi\mu\quad\text{on }(\ell,\infty).$$

The first identity is distributional, and the second is an equality of locally finite measures. Then $Z<\infty$, and $\mu$ has density $p$, strictly positive and locally absolutely continuous on $(\ell,\infty)$, with no atom at $\ell$. If, for some $c>0$,

$$g(\ell+y)=\frac{c}{y}+O(1)\qquad\text{as }y\downarrow 0,$$

then

$$\mu(\mathrm{d}x)=p(x)\mathbf{1}_{\{x>\ell\}}\,\mathrm{d}x,\qquad\eta(\mathrm{d}x)=g(x)p(x)\mathbf{1}_{\{x>\ell\}}\,\mathrm{d}x.$$

In this case, neither measure has an atom at $\ell$, $p(\ell+y)\sim Cy^{c}$ for some $C\in(0,\infty)$, and

$$\eta(\mathbb{R})=\int_{\ell}^{\infty}g(x)p(x)\,\mathrm{d}x=\int_{\ell}^{\infty}b(x)p(x)\,\mathrm{d}x.$$

###### Proof.

The signed measure $\sigma=\eta-b\mu$ is finite and is supported on $[\ell,\infty)$. Let $P(x)=\sigma((\!-\infty,x])$. This function has bounded variation and distributional derivative $\sigma$. Hence $D(\mu-P(x)\,\mathrm{d}x)=0$ on $\mathbb{R}$, so $\mu-P(x)\,\mathrm{d}x$ is a constant multiple of Lebesgue measure. Both terms vanish on $(-\infty,\ell)$, forcing that constant to be zero. Thus $\mu$ has a density $p$ of bounded variation and has no atoms.

On every compact subinterval of $(\ell,\infty)$, the second identity in (32) gives $\eta=g\mu$ because $\phi$ is bounded away from zero there. The first identity therefore implies

$$p^{\prime}=(g-b)p\qquad\text{on }(\ell,\infty)$$

in the distributional sense. Its right-hand side is locally integrable, so $p$ has a locally absolutely continuous representative. An integrating factor then gives $p=C_{0}w$ throughout this interval. Since $\mu$ is a probability measure with no atom at $\ell$, $C_{0}>0$ and $Z=C_{0}^{-1}<\infty$.

Continuity of $b$ at $\ell$ and (33) give

$$g(\ell+y)-b(\ell+y)=\frac{c}{y}+r(y),\qquad|r(y)|\leq C_{1}$$

for sufficiently small $y>0$. Integrating this identity shows that $w(\ell+y)/y^{c}$ converges to a finite strictly positive constant. Consequently $p(\ell+)=0$.

The interior measure identity and the support assumptions leave only the possibility

$$\eta=g(x)p(x)\mathbf{1}_{\{x>\ell\}}\,\mathrm{d}x+\kappa\delta_{\ell},\qquad\kappa\geq 0.$$

The extension of $p$ by zero to $(-\infty,\ell)$ has a distributional derivative whose atom at $\ell$ is its jump $p(\ell+)-p(\ell-)=0$. Since $b\mu$ also has no atom at $\ell$, the identity $D\mu=\eta-b\mu$ on $\mathbb{R}$ forces $\kappa=0$. This proves (34).

Finally, a function of bounded variation on $\mathbb{R}$ that is integrable has limit zero at both infinities. The total mass of its distributional derivative is therefore zero. Taking total masses in $D\mu=\eta-b\mu$ proves (35). ∎

Sections 4.1 and 4.3 derive the NDS and super-Halfin–Whitt balance equations, respectively.

#### Application to NDS.

For fixed $\Delta_{N}=\beta>0$, let $\mu_{N}=\operatorname{Law}(X_{N})$ and $\eta_{N}(B)=\mathbb{E}[I_{N}\mathbf{1}_{\{X_{N}\in B\}}]$ for Borel sets $B\subset\mathbb{R}$. Under Assumptions 1 and 2, their joint subsequential limits satisfy

$$D\mu=\eta-\beta\mu\quad\text{on }\mathbb{R},\qquad A\eta=(1-A)\mu\quad\text{on }(1,\infty).$$

These identities have the form (32) with $\ell=1$, $b=\beta$, $\phi=A$, and $\psi=1-A$. Lemma 7 gives $g(1+y)=1/y+O(1)$ as $y\downarrow 0$, verifying (33). Theorem 6 therefore gives $\mu(\mathrm{d}x)=p_{g,\beta}(x)\,\mathrm{d}x$ and $\eta(\mathrm{d}x)=g(x)p_{g,\beta}(x)\,\mathrm{d}x$ on $(1,\infty)$, with no atom at one for either measure.

#### Application to the super-Halfin–Whitt regime.

For $Y_{N}=\Delta_{N}(S_{N}-N)/N$, let $\nu_{N}=\operatorname{Law}(Y_{N})$ and $\theta_{N}(B)=\mathbb{E}[(I_{N}/\Delta_{N})\mathbf{1}_{\{Y_{N}\in B\}}]$. Under Assumption 1 and (9), the weighted occupancy collapse and population balance give

$$D\nu=\theta-\nu\quad\text{on }\mathbb{R},\qquad y\,\theta(\mathrm{d}y)=\nu(\mathrm{d}y)\quad\text{on }(0,\infty)$$

for every joint subsequential limit. Here $\ell=0$, $b=1$, $\phi(y)=y$, and $\psi=1$, so $g(y)=1/y$. Theorem 6 gives the population density $ye^{-y}$ and the idleness-weighted density $e^{-y}$ on $(0,\infty)$, with no atom at zero for either measure.

### 3.3 Drift averaging and interchange of limits

To average idleness along the population path, we use the quadratic function $G_{N}(I)=I(I+1)/(2N)$. Its generator identity (30) supplies a corrector for stochastic averaging [20]: it controls the accumulated difference between instantaneous idleness and its limiting conditional mean. In NDS, we retain the coefficient $A$ from Assumption 2 and put $g=(1-A)/A$. Write $\widehat{X}_{N}(t)=S_{N}(Nt)/N$. For a compactly supported function $h$ in $(1,\infty)$, products involving $h$ are extended by zero outside this interval. For a fixed positive coefficient $a$, the leading term of the quadratic generator satisfies $1-a-Ia=-a\{I-(1-a)/a\}$. Multiplication by $-h(X_{N})/A(X_{N})$ therefore converts that generator into the centered drift error $h(X_{N})\{I_{N}-g(X_{N})\}$ after replacing $a_{N}$ by $A(X_{N})$. The factor $I_{N}+1$ in (2) is precisely the weight produced by this replacement. Consequently one occupancy estimate controls both stationary drift identification and averaging along the population path.

Lemma 9 in Appendix A makes this argument precise: for every $h\in C_{c}^{1}((1,\infty))$ and finite $T$,

$$\mathbb{E}\sup_{t\leq T}\left|\int_{0}^{t}h(\widehat{X}_{N}(s))\{I_{N}(Ns)-g(\widehat{X}_{N}(s))\}\,\mathrm{d}s\right|\longrightarrow 0$$

under stationarity and under initial laws uniformly dominated by stationarity. Lemma 8 bounds the expected maximum of the normalized corrector $G_{N}(I_{N}(c_{N}t))/c_{N}$ on bounded time intervals, where $c_{N}$ is the time acceleration. Under stationarity or uniformly dominated initial laws, Proposition 2 verifies its conditions (60) and (62) for $c_{N}=N$ in NDS and $c_{N}=N/\Delta_{N}^{2}$ under (9). In the Halfin–Whitt regime, idleness remains a diffusion coordinate, and the proof instead uses the reflected queueing equations.

#### Transfer to nonstationary initial laws.

A sequence of processes is *$C$-tight* if it is tight and every subsequential limit has continuous paths.

To pass from stationary estimates to process limits, we first transfer path tightness and averaging bounds to the prescribed initial laws, then identify the limit through its martingale problem or reflected queueing equations. The first step uses domination of the full initial queue configuration. Under $\zeta_{N}\leq C\Pi_{N}$, every nonnegative functional of the queueing path has expectation bounded by $C$ times its stationary expectation, because the transition kernels after time zero are unchanged. This transfers stationary $C$-tightness and averaging estimates with remainders that vanish in $L^{1}$ to the specified initial laws.

A martingale approximation relative to the full finite-system filtration identifies the process through a well-posed limiting martingale problem. For each test function, its change along the scaled process, less the time integral of its limiting generator, must equal a martingale plus a remainder whose expected supremum on every bounded time interval tends to zero under stationarity. Reweighting the initial law preserves these martingales and transfers the $L^{1}$ remainder bound, so well-posedness of the limiting martingale problem identifies the process from the limiting initial law. The quadratic corrector supplies this approximation in NDS and the super-Halfin–Whitt regime. Proposition 9 in Appendix E states and proves the general transfer result. In the Halfin–Whitt regime, domination transfers the vanishing errors in the reflected queueing equations, and continuity of their solution map identifies the process limit.

Once the stationary law and finite-time process limits have been identified, finite-system ergodicity and ergodicity of the limiting diffusion give the two orders of distributional limits. Uniform integrability of the scaled $p$th moments upgrades the fixed-time and iterated limits to Wasserstein convergence of order $p$. Full-state domination gives the same moment-tail bound at every time, and the stationary second-moment estimates in Proposition 2 ensure the required uniform integrability for $1\leq p<2$. In particular, the coordinate means have the same iterated limits.

## 4 Proofs of the main results

The stationary proofs combine the estimates of Section 3 with the weighted occupancy approximation in NDS and collapse above two jobs when spare capacity grows. We then verify the remaining process conditions for interchange and use the full NDS profiles to derive laws for the number of jobs ahead and for customer delay.

### 4.1 Stationary limits in NDS

We prove Theorem 1 by relating the ordinary and idleness-weighted population measures $\mu_{N}$ and $\eta_{N}$ from Section 3.2. For fixed $\Delta=\beta>0$, the population generator under Assumption 1 yields a basic adjoint relationship between these measures [6]; see also the invariant-measure characterization of Echeverría [10].

###### Lemma 3 (Population and idleness balance equations).

Suppose Assumption 1 holds. Both families are tight, and any joint subsequential limits $\mu,\eta$ have masses $1,\beta$, are supported on $[1,\infty)$, and satisfy

$$D\mu=\eta-\beta\mu\quad\text{in the sense of distributions on }\mathbb{R}.$$

Under Assumption 2, they also satisfy

$$A\eta=(1-A)\mu\quad\text{on }(1,\infty).$$

###### Proof.

Tightness and preservation of the measure masses follow from (28). The bound $X_{N}\geq 1-I_{N}/N$ and $\mathbb{E}I_{N}/N\to 0$ imply that $\mu$ is supported on $[1,\infty)$. For $X_{N}<1-\varepsilon$, necessarily $I_{N}>\varepsilon N$, so

$$\eta_{N}((\!-\infty,1-\varepsilon))\leq\frac{\mathbb{E}I_{N}^{2}}{\varepsilon N}\longrightarrow 0.$$

The weighted limit has the same support.

Let $f$ be bounded and smooth, with compactly supported derivative. Taylor expansion of the two population jumps gives

$$0=\mathbb{E}\!\left[(I_{N}-\beta)f^{\prime}(X_{N})+\left(1-\frac{\beta+I_{N}}{2N}\right)f^{\prime\prime}(X_{N})\right]+O_{f}(N^{-1}).$$

We pass to the limit and take $f^{\prime}=h\in C_{c}^{\infty}(\mathbb{R})$ to obtain

$$-\mu(h^{\prime})=\eta(h)-\beta\mu(h).$$

This is (36).

For $h\in C_{c}^{1}((1,\infty))$, we apply (31) with $h$ depending only on population. Under Assumption 2, replacing $a_{N}$ by $A(X_{N})$ produces an error at most

$$\|h\|_{\infty}\mathbb{E}\left[(I_{N}+1)|a_{N}-A(X_{N})|\mathbf{1}_{\{X_{N}\in\operatorname{supp}h\}}\right]\longrightarrow 0.$$

Passing to the limit proves (37). ∎

###### Proof of Theorem 1.

*Stationary population.* Lemma 3 gives tightness and the two balance equations for every joint subsequential limit of $\mu_{N},\eta_{N}$. Lemma 7 gives the occupancy bounds (4) and verifies the boundary condition of Theorem 6. That theorem identifies the limiting measures as $\mu(\mathrm{d}x)=p_{g,\beta}(x)\,\mathrm{d}x$ and $\eta(\mathrm{d}x)=g(x)p_{g,\beta}(x)\,\mathrm{d}x$ on $(1,\infty)$, with no atom at one for either measure. Uniqueness identifies the full sequence, and the uniform second population moment in Proposition 2 gives convergence in $W_{p}$ for every $1\leq p<2$.

*Conditional idleness.* The bound $\mathbb{E}I_{N}=\beta$ makes the integer-valued idleness sequence tight. Assumption 2, stationary population convergence, and $\mathbb{E}I_{N}/N\to 0$ give

$$\frac{M_{1,N}}{N}-\{1-A(X_{N})\}=A(X_{N})-\frac{Z_{2,N}}{N}-\frac{I_{N}}{N}\longrightarrow 0\quad\text{in probability}.$$

Here $A$ is extended continuously by zero on $(-\infty,1]$, and localization to compact subsets of $(1,\infty)$ is removed using $\mathbb{P}(X>1)=1$. Let $\psi$ be a finitely supported function on $\mathbb{N}_{0}$ and let $h\in C_{c}^{1}((1,\infty))$. The stationary generator of $\psi(I_{N})h(X_{N})$, divided by $N$, gives

$$\mathbb{E}\!\left[h(X_{N})\left\{\frac{M_{1,N}}{N}\bigl(\psi(I_{N}+1)-\psi(I_{N})\bigr)+\frac{\lambda_{N}}{N}\mathbf{1}_{\{I_{N}>0\}}\bigl(\psi(I_{N}-1)-\psi(I_{N})\bigr)\right\}\right]=O_{h,\psi}(N^{-1}).$$

All population-shift errors have this order because $\psi$ is bounded, the total event rate is at most $2N$, and each population increment is $1/N$. Passing to a subsequential joint limit and disintegrating over $X=x$ gives the invariant equation for a birth–death chain with birth rate $1-A(x)$ and death rate one away from zero. Since $A(x)>0$ for $x>1$, its invariant probabilities are $A(x)\{1-A(x)\}^{j}$, including the degenerate case $A(x)=1$. This identifies every subsequential joint limit. The total-mass identity in Theorem 6 gives $\mathbb{E}I=\int g(x)p_{g,\beta}(x)\,\mathrm{d}x=\beta=\mathbb{E}I_{N}$. Weak convergence of nonnegative random variables together with convergence of their first moments gives uniform integrability of $I_{N}$.

*Mean delay and immediate service.* Little’s law [21] gives $\mathbb{E}T_{N}^{\mathrm{w}}=\mathbb{E}W_{N}/(N-\beta)$ and $\mathbb{E}T_{N}^{\mathrm{s}}=\mathbb{E}S_{N}/(N-\beta)$. We use $W_{N}/N=X_{N}-1+I_{N}/N$, $\mathbb{E}I_{N}=\beta$, and the first-moment convergence established above. PASTA [36] gives $\mathbb{P}(T_{N}^{\mathrm{w}}=0)=\mathbb{P}(I_{N}>0)$. The joint convergence yields the last assertion because the idleness coordinate is discrete. ∎

###### Remark 1 (Idleness second moments).

Under the hypotheses of Theorem 1, the limiting idleness $I$ satisfies $\mathbb{E}I=\beta$ and $\mathbb{E}I^{2}=\infty$, and $\mathbb{E}I_{N}^{2}\to\infty$. The coefficient bounds in Lemma 7 and the boundary conclusion of Theorem 6 give $A(1+y)\sim y$ and $p_{g,\beta}(1+y)\sim cy$ as $y\downarrow 0$, for some $c>0$. The conditional geometric law gives

$$\mathbb{E}[I^{2}\mid X=x]=\frac{\{1-A(x)\}\{2-A(x)\}}{A(x)^{2}}.$$

Hence $\mathbb{E}[I^{2}\mid X=1+y]p_{g,\beta}(1+y)\sim 2c/y$, whose integral diverges at zero, proving $\mathbb{E}I^{2}=\infty$. Applying $I_{N}\Rightarrow I$ to the bounded continuous tests $i\mapsto i^{2}\wedge R$ and then letting $R\to\infty$ gives $\mathbb{E}I_{N}^{2}\to\infty$. The product estimate (21) controls the mixed idleness–tail moments directly, without requiring a uniform second moment of idleness.

### 4.2 Verifying the NDS occupancy approximation

We verify Assumption 2 directly for one-job priority and through ordinary profile convergence and Proposition 3 for fixed fallback routing. For $\Delta_{N}=\beta>0$, we compare missing and excess jobs at a queue-length threshold. For $k\geq 1$, define

$$V_{k}=\sum_{i=1}^{N}(k-Q_{i})^{+},\qquad b_{k}(q)=\mathbb{P}(q_{\iota}\geq k\mid q).$$

Then $S=kN-V_{k}+H_{k}$, and the exact generators are

$$\mathcal{L}H_{k}=\lambda b_{k}-Z_{k+1},\qquad\mathcal{L}V_{k}=N-I-Z_{k+1}-\lambda(1-b_{k}).$$

A service completion contributes to the first identity only above level $k$, and to the second only at a nonempty queue of length at most $k$. An arrival contributes according to whether its chosen queue has at least $k$ jobs.

Exact priority below level $k$ is the condition $V_{k}>0\Rightarrow b_{k}=0$. Idle priority is its $k=1$ instance, and one-job priority adds its $k=2$ instance. JSQ satisfies the condition at every threshold. Under exact priority, arrivals cannot increase $H_{k}$ while $V_{k}>0$. Under fallback $F$, the routing probability is $b_{k}=F(Z_{k}/N)$ whenever $I=0$.

#### One-job priority.

The occupancy error measures the coexistence of missing jobs below level two and excess jobs above it. The threshold identities give

$$M_{1}-N(2-X)^{+}=\min(V_{2},H_{2})-2I.$$

Exact priority prevents arrivals from increasing $H_{2}$ while $V_{2}>0$. When many queues have at least three jobs, the positive deficit has negative drift; when few such queues exist, the quadratic excess potential controls their contribution to $H_{2}$. Lemma 15 combines these bounds to give $\mathbb{E}[(I+1)\min(V_{2},H_{2})]=O_{\beta}(N^{5/6})$. Proposition 8 uses (39) to convert this overlap bound into the weighted one-job approximation. The identity $M_{1}=N-I-Z_{2}$ then gives (2) with $A(x)=\min\{x-1,1\}$, proving Example 1.

###### Remark 2 (The role of exact routing information).

If arrivals can bypass a queue below level $k$, the positive-deficit drift in (38) contains the additional term $\lambda b_{k}\mathbf{1}_{\{V_{k}>0\}}$. Such arrivals can also create a long queue during a positive deficit excursion. Extending this threshold argument requires control of both this drift error and those entries, with the weights used in the averaging estimates.

#### Fallback routing and profile attraction.

For a fixed fallback function $F$ as in Example 2, we obtain the occupancy coefficient from the mean-preserving profile flow. The routing probabilities in (7) determine the occupancy transition rates. Define the space of finite-mean tail profiles by

$$\mathcal{Q}=\left\{q=(q_{k})_{k\geq 1}:1\geq q_{1}\geq q_{2}\geq\cdots\geq 0,\quad\sum_{k\geq 1}q_{k}<\infty\right\}.$$

We set $q_{0}=1$ and write $m(q)=\sum_{k\geq 1}q_{k}$. The associated probability distribution on $\mathbb{N}_{0}$ has masses $p_{0}=1-q_{1}$ and $p_{k}=q_{k}-q_{k+1}$ for $k\geq 1$. The distance $\lVert q-r\rVert_{1}$ is the Wasserstein distance of order one between the associated probability distributions. Under stationarity, the population per server changes by an amount that vanishes in probability on each fixed interval of physical time, while the occupancy profile evolves on that time scale. Writing $\rho=\lambda_{N}/N$, the linear idleness balance replaces the factor $\rho\mathbf{1}_{\{I_{N}=0\}}$ indicating fallback routing by $u_{1}^{N}$ in the integrated profile equations. Thus the limiting profile evolves at a frozen population level, with arrival coefficient $q_{1}$. Arrivals under fallback and service completions give the profile equation

$$\dot{q}_{k}=q_{1}\{F(q_{k-1})-F(q_{k})\}-q_{k}+q_{k+1},\qquad k\geq 1.$$

Its conserved mean is the excess population per server. Appendix C justifies this averaging for stationary finite systems.

Recall the profile $q^{F}(y)$ introduced in Example 2. For $y>0$, its defining equations are

$$q^{F}_{1}(y)=a_{F}(y)\in(0,1),\qquad q^{F}_{k+1}(y)=a_{F}(y)F(q^{F}_{k}(y)),\qquad\sum_{k\geq 1}q^{F}_{k}(y)=y.$$

At $y=0$, $q^{F}(0)=0$.

###### Theorem 7 (Attraction of the mean-preserving profile flow).

Equation (40) defines a unique global continuous semiflow $S_{t}$ on $\mathcal{Q}$ that preserves $m(q)$ and is nonexpansive in $\ell^{1}$. For each $y\geq 0$, there is a unique equilibrium with mean $y$, namely $q^{F}(y)$. Every $q\in\mathcal{Q}$ satisfies

$$\lim_{t\to\infty}\lVert S_{t}q-q^{F}(m(q))\rVert_{1}=0.$$

The convergence is uniform over compact subsets of $\mathcal{Q}$ in $\ell^{1}$. Moreover, $\lVert q^{F}(y)-q^{F}(v)\rVert_{1}=|y-v|$ for all $y,v\geq 0$.

The proof uses conservation of the mean and contraction to prove convergence to equilibrium, together with a moment bound that prevents the conserved mean from escaping to high queue lengths. The difference of two profile trajectories evolves under a conservative Markov operator, which gives strict contraction when their means agree. A uniform lower bound on $p_{0}=1-q_{1}$, the profile probability of zero waiting jobs, gives the moment bound needed for compactness of the profile orbit. Appendix B develops these arguments and proves Theorem 7.

For stationary finite systems, the ordinary tail bound in Lemma 14 preserves the mean $x-1$ in each joint population–profile limit, while Lemma 13 makes that limit invariant under the profile flow. Attraction then places every ordinary limit on the equilibrium graph $u=q^{F}(x-1)$. Since $q_{1}^{F}(x-1)=a_{F}(x-1)$, Proposition 3 converts this ordinary occupancy convergence and the tail bound into (2) with $A(x)=a_{F}(x-1)$. Theorem 1 then identifies the population law and conditional idleness and gives uniform integrability of $I_{N}$. Proposition 7 uses these conclusions to obtain the ordinary and idleness-weighted joint profile limits.

#### Comparisons of fallback policies.

Let $\pi_{F,\beta}$ denote the probability law with density $p_{g_{F},\beta}$ in (3). Theorem 1 identifies this law as the limiting stationary population under the fallback rule $F$. The equilibrium recursion therefore orders stationary congestion directly through the routing function. For $a\in[0,1)$, write $v_{0}^{F}(a)=1$, $v_{k+1}^{F}(a)=aF(v_{k}^{F}(a))$, and $M_{F}(a)=\sum_{k\geq 1}v_{k}^{F}(a)$ for the resulting profile mean.

###### Proposition 4 (Fallback information and stationary population order).

For fallback functions $F$ and $G$ as in Example 2, if $F\leq G$, then $g_{F}\leq g_{G}$, and $\pi_{F,\beta}$ is smaller than $\pi_{G,\beta}$ in the monotone likelihood ratio order, hence in the usual stochastic order $\leq_{\mathrm{st}}$.

###### Proof.

If $F\leq G$, induction in the equilibrium recursion gives $v_{k}^{F}(a)\leq v_{k}^{G}(a)$, hence $M_{F}(a)\leq M_{G}(a)$ and $a_{F}(y)\geq a_{G}(y)$. Thus $g_{F}\leq g_{G}$. Finally,

$$\frac{\mathrm{d}}{\mathrm{d}x}\log\frac{p_{g_{G},\beta}(x)}{p_{g_{F},\beta}(x)}=g_{G}(x)-g_{F}(x)\geq 0,$$

which proves the stated likelihood ratio order. Its implication for usual stochastic order is standard; see Shaked and Shanthikumar [31, Section 1.C]. ∎

### 4.3 Stationary limits in the super-Halfin–Whitt regime

We now let spare capacity grow according to (9) and recall $Y_{N}=\Delta_{N}(S_{N}-N)/N$. We prove Theorem 2 using the occupancy collapse supplied by Assumption 1 on this scale.

#### Collapse above two jobs.

Proposition 2 and (23) give $\mathbb{E}[P_{2}\mathbf{1}_{\{I>0\}}]\leq 2\mathbb{E}W=O(N/\Delta_{N})$. This estimate first yields ordinary collapse above two jobs, and Theorem 5 then gives the idleness-weighted collapse needed in the population balance.

###### Lemma 4 (Ordinary and weighted collapse above two jobs).

Under Assumption 1 and (9),

$$\mathbb{E}H_{2}=o(N/\Delta_{N}),\qquad\mathbb{E}[IH_{2}]=o(N).$$

###### Proof.

Suppress the subscript on $\Delta_{N}$ and put $B=\mathbb{E}[P_{2}\mathbf{1}_{\{I>0\}}]$ and $T=\mathbb{E}[IW]$. Stationarity of $IP_{2}$, followed by $I\leq N$, gives

$$\mathbb{E}[(N-Z_{2})P_{2}]\leq(\lambda+N)B+2T=O(N^{2}/\Delta).$$

There are no simultaneous jumps of $I$ and $Z_{2}$. When $I>0$, the only changes of $Z_{2}$ are service completions at queues of length exactly two. Writing $M_{2}$ for the number of such queues, stationarity of $IZ_{2}$ gives the exact identity

$$\lambda\mathbb{E}[Z_{2}\mathbf{1}_{\{I=0\}}]=\mathbb{E}Z_{2}^{2}+\mathbb{E}[IZ_{2}]+\mathbb{E}[IM_{2}]-\Delta\,\mathbb{E}Z_{2}\leq\mathbb{E}W^{2}+2T.$$

The stationary $H_{2}$ balance and Assumption 1 imply

$$\mathbb{E}Z_{3}\leq\frac{\lambda}{N}\mathbb{E}[Z_{2}\mathbf{1}_{\{I=0\}}]\leq\frac{\mathbb{E}W^{2}+2T}{N}=O(N/\Delta^{2}+1).$$

On the event $W\leq N/2$, one has $N-Z_{2}\geq N-W\geq N/2$ deterministically. Thus (44) gives

$$\mathbb{E}[P_{2}\mathbf{1}_{\{W\leq N/2\}}]=O(N/\Delta).$$

Since $H_{2}^{2}\leq Z_{3}P_{2}$, Cauchy–Schwarz and (46)–(47) yield

$$\mathbb{E}[H_{2}\mathbf{1}_{\{W\leq N/2\}}]=O\left(\frac{N}{\Delta^{3/2}}+\sqrt{\frac{N}{\Delta}}\right).$$

On the complementary event, $H_{2}\leq W\leq 2W^{2}/N$, so

$$\mathbb{E}[H_{2}\mathbf{1}_{\{W>N/2\}}]=O(N/\Delta^{2}).$$

Both bounds are $o(N/\Delta)$ under (9).

Applying (21) with $k=2$ gives

$$(\mathbb{E}[IH_{2}])^{2}\leq\Delta(2N+\Delta^{2})\mathbb{E}H_{2}.$$

The right side is $o(N^{2})$, so taking square roots gives $\mathbb{E}[IH_{2}]=o(N)$. ∎

#### Population and idleness-weighted limits.

The idleness-weighted limit describes the congestion levels at which unused capacity contributes to the stationary balance. It also prevents the time-integrated idleness drift from concentrating at zero in the process limit. The population law and its weighted counterpart are identified together.

###### Proposition 5 (The stationary law weighted by idleness).

Under Assumption 1 and (9), for every bounded continuous $h:\mathbb{R}\to\mathbb{R}$,

$$\mathbb{E}\left[\frac{I_{N}}{\Delta_{N}}h(Y_{N})\right]\longrightarrow\int_{0}^{\infty}h(y)e^{-y}\,\mathrm{d}y.$$

###### Proof.

Recall the population law $\nu_{N}=\operatorname{Law}(Y_{N})$ and the normalized idleness-weighted measure $\theta_{N}$ from Section 3.2. The identity $\mathbb{E}I_{N}=\Delta_{N}$ gives $\theta_{N}(\mathbb{R})=1$. Proposition 2 implies

$$\mathbb{E}Y_{N}^{2}=O(1),\qquad\mathbb{E}[(I_{N}/\Delta_{N})Y_{N}^{2}]\leq\frac{\Delta_{N}}{N^{2}}\{\mathbb{E}[I_{N}W_{N}^{2}]+\mathbb{E}I_{N}^{3}\}=O(1).$$

Hence both sequences of measures are tight. Their limits are supported on $[0,\infty)$, because $S-N=W-I\geq-I$ gives

$$\mathbb{E}(Y_{N})^{-}\leq\Delta_{N}^{2}/N\longrightarrow 0,\qquad\mathbb{E}[(I_{N}/\Delta_{N})(Y_{N})^{-}]\leq\mathbb{E}I_{N}^{2}/N\longrightarrow 0.$$

We show that every joint subsequential limit $(\nu,\theta)$ satisfies $y\,\theta(\mathrm{d}y)=\nu(\mathrm{d}y)$ and $D\nu=\theta-\nu$ on $\mathbb{R}$. The first identity comes from the quadratic idleness balance after substituting the weighted occupancy collapse; the second comes from the population generator. Together they give the two measure identities required by Theorem 6.

The identity $W=Z_{2}+H_{2}$ yields

$$\frac{IZ_{2}}{N}=\frac{I}{\Delta}Y_{N}+\frac{I^{2}}{N}-\frac{IH_{2}}{N}.$$

The last two terms vanish in $L^{1}$ by Proposition 2 and Lemma 4. Fix a bounded twice continuously differentiable $h$ with bounded derivatives. For the first measure identity, it suffices to show that

$$\mathbb{E}[h(Y_{N})IZ_{2}/N]-\mathbb{E}h(Y_{N})\longrightarrow 0.$$

We use the quadratic idleness corrector $G_{N}(I)=I(I+1)/(2N)$ and its generator identity (30). Taylor’s formula gives

$$|\mathcal{L}h(Y_{N})|\leq C_{h}\left\{\frac{\Delta I}{N}+\frac{\Delta^{2}}{N}\right\}.$$

Consequently,

$$\left|\mathbb{E}[G_{N}\mathcal{L}h(Y_{N})]\right|\leq C_{h}\left\{\frac{\Delta(\mathbb{E}I^{3}+\mathbb{E}I^{2})}{N^{2}}+\frac{\Delta^{2}(\mathbb{E}I^{2}+\mathbb{E}I)}{N^{2}}\right\}=o(1).$$

By Proposition 2, the leading terms have orders $\Delta^{2}/N$ and $(\Delta/\sqrt{N})^{3}$, both of which vanish under (9). The absolute cross term in the generator product rule is at most

$$C_{h}\frac{\Delta(\mathbb{E}I+1)}{N}=O_{h}(\Delta^{2}/N+\Delta/N)=o(1),$$

because an idleness-changing jump changes $G_{N}$ by at most $(I+1)/N$ and $Y_{N}$ by $\Delta/N$. The remaining terms in (30) satisfy

$$\frac{\mathbb{E}Z_{2}}{N}=O(\Delta^{-1}),\qquad\frac{(\Delta+1)\mathbb{E}I+\mathbb{E}I^{2}}{N}=O(\Delta^{2}/N+\Delta/\sqrt{N})=o(1).$$

Stationarity of $G_{N}h(Y_{N})$ therefore gives this limit.

It follows that any subsequential pair $(\nu,\theta)$ satisfies

$$y\,\theta(\mathrm{d}y)=\nu(\mathrm{d}y).$$

The uniform weighted second moment in (49) justifies passage of the factor $y$ to the limit.

For $f\in C_{c}^{3}(\mathbb{R})$, we multiply the stationary generator of $f(Y_{N})$ by $N/\Delta_{N}^{2}$. Taylor’s formula gives

$$0=\mathbb{E}\left[\left(\frac{I}{\Delta}-1\right)f^{\prime}(Y_{N})+\frac{2N-\Delta-I}{2N}f^{\prime\prime}(Y_{N})\right]+O_{f}(\Delta/N).$$

The expected difference of the second-order coefficient from one is $\Delta/N$. Thus

$$\int f^{\prime\prime}\,\mathrm{d}\nu+\int f^{\prime}\,\mathrm{d}(\theta-\nu)=0.$$

Equation (52) gives $D(D\nu-\theta+\nu)=0$, so $D\nu-\theta+\nu$ is a constant distribution. It vanishes on $(-\infty,0)$ and therefore equals zero. Thus $D\nu=\theta-\nu$ on $\mathbb{R}$.

The preceding tightness and the two limiting measure identities verify the super-Halfin–Whitt application of Theorem 6 in Section 3.2. The identified density is $p(y)=ye^{-y}$, and the weighted measure is $\theta(\mathrm{d}y)=e^{-y}\,\mathrm{d}y$ on $(0,\infty)$, with no atom at $y=0$. These limits are unique, proving (48). ∎

###### Proof of Theorem 2.

The measure identity (51) and Proposition 5 identify every subsequential population limit as the law of $G$, so $Y_{N}\Rightarrow G$. The uniform second moment in (49) gives convergence in $W_{p}$ for every $1\leq p<2$, and hence $\mathbb{E}Y_{N}\to 2$. Finally,

$$\mathbb{E}\left|\frac{\Delta W}{N}-Y_{N}\right|=\frac{\Delta^{2}}{N}\to 0,\qquad\mathbb{E}\left|\frac{\Delta Z_{2}}{N}-Y_{N}\right|\leq\frac{\Delta^{2}}{N}+\frac{\Delta\mathbb{E}H_{2}}{N}\to 0.$$

These give the remaining weak limits, which strengthen to $W_{p}$ convergence for $1\leq p<2$ by Proposition 2 and $Z_{2}\leq W$. ∎

### 4.4 Stationary limits in the Halfin–Whitt regime

We prove Theorem 3 by identifying the stationary path limits of $(U_{N},V_{N})=(-I_{N},Z_{2,N})/\sqrt{N}$ when $\Delta_{N}=\beta\sqrt{N}$. Idleness remains visible on this scale, so the limit is governed by the reflected equations (11)–(12). The following lemma removes jobs beyond the second position.

###### Lemma 5 (Higher queues in the Halfin–Whitt regime).

Under Assumption 1 and $\Delta_{N}=\beta\sqrt{N}$ with fixed $\beta>0$,

$$\mathbb{E}Z_{3,N}=O(1),\qquad\mathbb{E}H_{2,N}=O(N^{1/4}).$$

###### Proof.

Proposition 2 and Theorem 5, with $\Delta=\beta\sqrt{N}$, give

$$\mathbb{E}I^{2}+\mathbb{E}W^{2}=O_{\beta}(N),\qquad\mathbb{E}[IW]=O_{\beta}(N),\qquad\mathbb{E}[P_{2}\mathbf{1}_{\{I>0\}}]=O_{\beta}(\sqrt{N}).$$

The argument for ordinary collapse in Lemma 4 remains valid with $\Delta=\beta\sqrt{N}$. In detail, (45) gives

$$\lambda\mathbb{E}[Z_{2}\mathbf{1}_{\{I=0\}}]\leq\mathbb{E}W^{2}+2\mathbb{E}[IW]=O(N),\qquad\mathbb{E}Z_{3}=O(1).$$

Also, $\mathbb{E}[(N-Z_{2})P_{2}]=O(N^{3/2})$, so $\mathbb{E}[P_{2}\mathbf{1}_{\{W\leq N/2\}}]=O(\sqrt{N})$. It follows that

$$\mathbb{E}[H_{2}\mathbf{1}_{\{W\leq N/2\}}]\leq\sqrt{\mathbb{E}Z_{3}\,\mathbb{E}[P_{2}\mathbf{1}_{\{W\leq N/2\}}]}=O(N^{1/4}),$$

whereas $\mathbb{E}[H_{2}\mathbf{1}_{\{W>N/2\}}]\leq 2\mathbb{E}W^{2}/N=O(1)$. ∎

###### Proof of Theorem 3.

We use Lemma 5 and (53) to identify each stationary path limit. Its one-time law is invariant for the reflected diffusion, whose unique invariant law $\Pi_{\beta}$ then determines the stationary limit. Let $A$ count all arrivals, let $A_{0}$ count arrivals that see $I=0$, and let $A_{\geq 2}$ count arrivals routed to queues with at least two jobs. Let $D_{j}$ count service completions from queues containing exactly $j$ jobs immediately before completion. The routing assumptions imply

$$\mathbb{E}A_{\geq 2}(T)\leq\frac{\lambda}{N}\,T\mathbb{E}[Z_{2}\mathbf{1}_{\{I=0\}}]=O_{T}(1).$$

Put $R_{N}=A_{0}/\sqrt{N}$. The exact queueing equations are

$$\displaystyle U_{N}(t) \displaystyle=U_{N}(0)+M_{N}(t)-\beta t+\int_{0}^{t}\{-U_{N}(s)+V_{N}(s)\}\,\mathrm{d}s-R_{N}(t),$$

$$\displaystyle V_{N}(t) \displaystyle=V_{N}(0)-\int_{0}^{t}V_{N}(s)\,\mathrm{d}s+R_{N}(t)+\varepsilon_{N}(t),$$

where

$$M_{N}(t)=\frac{A(t)-\lambda t}{\sqrt{N}}-\frac{D_{1}(t)-\int_{0}^{t}M_{1}(s)\,\mathrm{d}s}{\sqrt{N}}$$

and

$$\varepsilon_{N}(t)=-\frac{A_{\geq 2}(t)}{\sqrt{N}}-\frac{D_{2}(t)-\int_{0}^{t}M_{2}(s)\,\mathrm{d}s}{\sqrt{N}}+\int_{0}^{t}\frac{Z_{3}(s)}{\sqrt{N}}\,\mathrm{d}s.$$

Stationarity, (53), and Doob’s inequality give

$$\mathbb{E}\sup_{t\leq T}|\varepsilon_{N}(t)|\longrightarrow 0.$$

The martingale $M_{N}$ has jumps of size $1/\sqrt{N}$ and predictable quadratic variation

$$\langle M_{N}\rangle(t)=\int_{0}^{t}\frac{\lambda+M_{1}(s)}{N}\,\mathrm{d}s\longrightarrow 2t$$

uniformly in probability on bounded intervals, since $M_{1}=N-I-Z_{2}$ and $\mathbb{E}(I+Z_{2})=O(\sqrt{N})$. The martingale functional central limit theorem therefore gives $M_{N}\Rightarrow\sqrt{2}B$, jointly with any convergent subsequence of initial states; the Brownian motion is independent of the limiting initial state [34, Theorem 2.1].

The process $R_{N}$ is exactly the upper Skorokhod regulator for the first equation. Indeed, it increases by $1/\sqrt{N}$ only when an arrival sees $U_{N}=0$, cancelling that arrival’s positive increment in the unconstrained first coordinate. The equations fit Lemma 1 of Eschenfeldt and Gamarnik [12] with upper second-coordinate boundary $B=\infty$, initial vector $(U_{N}(0),V_{N}(0))$, and input paths $(M_{N}(t)-\beta t,\varepsilon_{N}(t))$. Its continuity conclusion applies because the inputs converge to continuous paths; the second regulator is identically zero. Consequently every subsequential stationary path limit solves (11)–(12). Its one-time law is invariant, and uniqueness of $\Pi_{\beta}$ identifies the limit. The uniform second moments in (53) give convergence in $W_{p}$ for every $1\leq p<2$. Finally, $S-N=-I+Z_{2}+H_{2}$ and $\mathbb{E}H_{2}/\sqrt{N}\to 0$ give the population conclusion. ∎

### 4.5 Process limits and interchange of limits

For the NDS and super-Halfin–Whitt limits in Theorem 4, we apply Proposition 9 using stationary $C$-tightness, full-filtration martingale approximations, and well-posedness of the limiting diffusions. The quadratic corrector controls their accumulated idleness, while the Halfin–Whitt argument transfers the reflected queueing equations through their continuous solution map.

###### Proof of Theorem 4.

For NDS, Appendix E.2 uses Lemma 9 and localization away from $x=1$ to establish stationary path convergence and the full-filtration martingale approximation with an $L^{1}$ remainder. The coefficient bounds in Lemma 7 and the local Lipschitz continuity of $A$ verify the hypotheses of Lemma 16, which gives a well-posed martingale problem on $(1,\infty)$ and convergence in total variation to $\pi_{g,\beta}$.

For the super-Halfin–Whitt window, Appendix E.3 proves stationary path convergence and the martingale approximation with clock $c_{N}=N/\Delta_{N}^{2}$. The moment substitutions in Appendix A.4 verify the conditions of Lemma 8 on this clock. The quadratic corrector identifies $\int_{0}^{t}\widehat{Y}_{N}(s)\,\mathrm{d}A_{N}(s)\to t$, where $A_{N}(t)=\int_{0}^{t}I_{N}(Ns/\Delta_{N}^{2})/\Delta_{N}\,\mathrm{d}s$. On $[0,T]$, Proposition 5 makes the expected accumulated idleness drift below population level $\varepsilon$ asymptotically at most $T(1-e^{-\varepsilon})$, which tends to zero as $\varepsilon\downarrow 0$. This excludes concentration of the limiting drift at zero, while $Y\,\mathrm{d}A=\mathrm{d}t$ gives the reciprocal term $\mathrm{d}A=\mathrm{d}t/Y$ in the positive interior. Lemma 16, applied with $g(x)=1/(x-1)$, $\beta=1$, and the translation $X=1+Y$, gives a well-posed martingale problem on $(0,\infty)$ and convergence in total variation to $\pi_{\mathrm{shw}}$.

In the Halfin–Whitt regime, we use the reflected queueing equations from the proof of Theorem 3, driven by $M_{N}$ with error $\varepsilon_{N}$. Under (15), full-path domination transfers $\mathbb{E}\sup_{t\leq T}|\varepsilon_{N}(t)|\to 0$ and the uniform convergence in probability of $\langle M_{N}\rangle(t)$ to $2t$ on bounded intervals. The time-zero change of measure preserves the martingale property and predictable quadratic variation of $M_{N}$, whose jumps have size $N^{-1/2}$. The joint martingale functional central limit theorem therefore gives $M_{N}\Rightarrow\sqrt{2}B$, with $B$ independent of the limiting initial state. The regulator constraints hold pathwise, so continuity of the reflected solution map [12, Lemma 1] identifies the limit with initial law $\nu$. Exponential ergodicity is Corollary 1 of Braverman [8].

Proposition 9 therefore gives process convergence in NDS and the super-Halfin–Whitt regime, and the reflected solution map gives it in the Halfin–Whitt regime. Finite-system ergodicity follows from Lemma 1 and the aperiodic continuous-time chain; its integer-time skeleton has a positive holding probability [26, Theorem 13.0.1]. For the moment conclusions, the stationary second-moment bounds are Proposition 2, (49), and (53). For the stationary initial observation $\mathcal{X}_{N}(0)$ in each regime and $1\leq p<2$,

$$\mathbb{E}\!\left[\|\mathcal{X}_{N}(0)\|^{p}\mathbf{1}_{\{\|\mathcal{X}_{N}(0)\|>R\}}\right]\leq R^{p-2}\mathbb{E}\|\mathcal{X}_{N}(0)\|^{2}.$$

This proves uniform integrability of the $p$th moments and hence stationary $W_{p}$ convergence [33, Definition 6.8 and Theorem 6.9]. Full-state domination gives the same bound uniformly over time under the specified initial laws. The uniform-integrability and ergodicity argument in the proof of Proposition 9 therefore gives fixed-time and iterated $W_{p}$ limits and convergence of the corresponding coordinate means in all three regimes. Convergence for continuous functions bounded in absolute value by $C^{\prime}(1+\|x\|^{a})$, for some $C^{\prime}<\infty$ and $0<a<2$, follows from the same uniform-integrability argument. ∎

### 4.6 From occupancy profiles to customer delay in NDS

We return to NDS, with $\lambda_{N}=N-\beta$ and fixed $\beta>0$. Proposition 7 already identifies the full stationary profile under fallback $F$. For one-job priority, Theorem 1 identifies population congestion through the occupancy condition (2). Customer-delay distributions require the ordinary occupancy profile at all population levels. We obtain these profiles for JSQ and fixed-threshold policies with a specified fallback function, then use conditional level balance to derive laws for the number of jobs ahead and for delay in all three policy families.

#### JSQ and threshold-priority profiles.

Fix the threshold-priority rule from Section 2.3, with integer $r\geq 1$ and fallback function $F$ as in Example 2, both fixed across $N$. Retain the JSQ and threshold-priority profiles $q^{\mathrm{JSQ}}(x)$ and $q^{r,F}(x)$ defined in (17) and (18). Both profiles have mean $x-1$. The JSQ profiles are coordinatewise ordered by $x$, so their $\ell^{1}$ distance equals the difference between their population parameters. The threshold profiles are continuous in $\ell^{1}$ by their finite lower coordinates and the Lipschitz identity in Theorem 7. Their first $r$ coordinates record the queues directly controlled by shortest-queue priority; the remaining coordinates follow the profile associated with $F$ for the excess population above level $r+1$.

Recall $u_{m}^{N}=Z_{m+1}/N$, and let $X_{*}$ have density (6).

###### Proposition 6 (Full profiles under threshold priority).

Fix $\beta>0$ and let $\lambda_{N}=N-\beta$. For JSQ,

$$(X_{N},u^{N})\Rightarrow(X_{*},q^{\mathrm{JSQ}}(X_{*}))\quad\text{in }\mathbb{R}\times\ell^{1}.$$

For threshold priority with fixed $r\geq 1$ and fixed fallback function $F$ as in Example 2,

$$(X_{N},u^{N})\Rightarrow(X_{*},q^{r,F}(X_{*}))\quad\text{in }\mathbb{R}\times\ell^{1}.$$

The proof in Appendix F applies Lemma 15 at every exact-priority threshold $j\geq 2$, while the bound at $j=1$ follows from $\min(V_{1},H_{1})\leq I$ and $\mathbb{E}I=\beta$. It gives $\mathbb{E}\min(V_{j},H_{j})/N=O(N^{-1/3})$ whenever routing gives exact priority below $j$. This determines the lower profile coordinates, while Lemmas 12 and 13, applied with cutoff $\ell=r+1$, identify the upper profile through the attraction in Theorem 7. The distinction between the two parts reflects which queue lengths the dispatcher compares exactly.

#### Jobs ahead and Erlang mixtures.

Routing determines the queue an arrival joins, so we derive the law of the number of jobs ahead through conditional level balance. FCFS and memorylessness then give the Erlang mixtures. Let $D_{N}$ be the number of jobs already at the server selected by a stationary arrival, including any job in service. Let $T_{N}^{\mathrm{w}}$ and $T_{N}^{\mathrm{s}}$ be its waiting and sojourn times. Use the service-time sums $E_{n}$, $n\in\mathbb{N}_{0}$, introduced in Section 2.3.

Let $q(x)=(q_{m}(x))_{m\geq 1}$, $x\geq 1$, be a tail profile that is continuous as an $\ell^{1}$-valued function and satisfies $\sum_{m\geq 1}q_{m}(x)=x-1$. Given a population variable $X\geq 1$, define $D$, $T^{\mathrm{w}}$, and $T^{\mathrm{s}}$ through

$$\mathbb{P}(D\geq m\mid X=x)=q_{m}(x),\quad m\geq 1,$$

and

$$\operatorname{Law}(T^{\mathrm{w}}\mid X,D=d)=\operatorname{Law}(E_{d}),\qquad\operatorname{Law}(T^{\mathrm{s}}\mid X,D=d)=\operatorname{Law}(E_{d+1}),\qquad d\in\mathbb{N}_{0}.$$

###### Lemma 6 (Arrival-level balance).

Suppose that Assumption 1 holds and that

$$(X_{N},u^{N})\Rightarrow(X,q(X))\quad\text{in }\mathbb{R}\times\ell^{1},\qquad\mathbb{E}X_{N}\to\mathbb{E}X.$$

Then $(X_{N},D_{N})\Rightarrow(X,D)$. The laws of $D_{N}$, $T_{N}^{\mathrm{w}}$, and $T_{N}^{\mathrm{s}}$ also converge in Wasserstein distance of order one to those of $D$, $T^{\mathrm{w}}$, and $T^{\mathrm{s}}$, respectively.

###### Proof.

PASTA identifies the arrival’s pre-routing state with the stationary state; its nonanticipation condition holds because routing uses the current queue lengths and independent arrival marks [36]. Put $b_{m}(Q)=\mathbb{P}(Q_{\iota}\geq m\mid Q)$. The exact level balance is $\mathcal{L}H_{m}=\lambda b_{m}-Z_{m+1}$. Multiplying this balance by a smooth function of population retains the information needed to identify the conditional tails of $D_{N}$. For $h\in C_{c}^{2}(\mathbb{R})$, the prelimit calculation in (58) uses only Assumption 1 and Proposition 2. Since $\rho=1-\beta/N$, that calculation gives

$$\left|\mathbb{E}[h(X_{N})b_{m}(Q)]-\mathbb{E}[h(X_{N})u_{m}^{N}]\right|=O_{h}(N^{-1}).$$

The routing bound (1) implies $\mathbb{E}D_{N}\leq\mathbb{E}X_{N}$, so $(X_{N},D_{N})$ is tight. Passing to a subsequential limit in (54) identifies every conditional tail and hence the joint law.

Under FCFS, the jobs ahead of the arrival require $D_{N}$ successive rate-one exponential completions; memorylessness applies to the job already in service. Later arrivals do not affect this waiting time. Conditional on $X_{N}$ and $D_{N}=d$, the waiting and sojourn times therefore have laws $\operatorname{Law}(E_{d})$ and $\operatorname{Law}(E_{d+1})$ in every finite system. Little’s law [21] and $\mathbb{E}I_{N}=\beta$ give

$$\mathbb{E}D_{N}=\mathbb{E}T_{N}^{\mathrm{w}}=\frac{\mathbb{E}S_{N}-N+\mathbb{E}I_{N}}{N-\beta}=\frac{\mathbb{E}S_{N}}{N-\beta}-1\longrightarrow\mathbb{E}(X-1)=\mathbb{E}D.$$

Convergence of the mixing laws gives weak convergence of the Erlang mixtures, whose means are $\mathbb{E}D_{N}$ and $\mathbb{E}D_{N}+1$. The first-moment criterion for Wasserstein convergence gives all three conclusions. ∎

Proposition 7 verifies the lemma’s hypotheses for fallback $F$ with $q_{m}(x)=q_{m}^{F}(x-1)$; Proposition 6 supplies the two priority profiles. For each of these classes, $\mathbb{E}[D\mid X=x]=\mathbb{E}[T^{\mathrm{w}}\mid X=x]=x-1$.

#### Delay comparisons.

Let $X_{F}$ denote the limiting population under the policy with fallback $F$ in Example 2, identified in Theorem 1.

###### Proof of Proposition 1.

Fix the stop-loss function $\phi_{t}(w)=(w-t)^{+}$ and put $f_{t}(n)=\mathbb{E}\phi_{t}(E_{n})$ for $n\in\mathbb{N}_{0}$. The sequence $f_{t}$ is nondecreasing and convex, the random-sum convexity used in Shaked and Shanthikumar [31, Theorem 3.A.13]. For an independent rate-one exponential $E$, convexity makes $w\mapsto\mathbb{E}[\phi_{t}(w+E)-\phi_{t}(w)]$ nondecreasing, and the natural coupling gives $E_{n+1}\geq E_{n}$. Thus $f_{t}(n+1)-f_{t}(n)$ is nondecreasing in $n$. Let $\bar{f}_{t}$ be its piecewise-linear interpolation. For every nonnegative integer-valued $D$ with mean $y$,

$$\mathbb{E}f_{t}(D)=\mathbb{E}\bar{f}_{t}(D)\geq\bar{f}_{t}(y).$$

Under JSQ, the conditional law of $D$ given $X=x$ is supported on at most two adjacent integers and attains equality for $y=x-1$. All the priority policies have $\mathbb{E}[D\mid X=x]=x-1$ and share the population law of JSQ. Conditioning on that population proves JSQ’s convex-order minimality for waiting time.

Let $G_{y}$ have tails $\mathbb{P}(G_{y}\geq k)=q_{k}^{F}(y)$, so $\mathbb{E}G_{y}=y$, with $G_{0}=0$ and $a_{F}(0)=0$. For $x>r+2$, put $y=x-r-1$. Conditional on $X=x$, the numbers of jobs ahead under thresholds $r$ and $r+1$ are distributed as $r+G_{y}$ and $r+1+G_{y-1}$, respectively. It therefore suffices in this case to prove $1+G_{y-1}\leq_{\mathrm{cx}}G_{y}$ for $y\geq 1$, where both variables have mean $y$. For $y\geq 1$, put $a=a_{F}(y)$, $b=a_{F}(y-1)$, and

$$d_{i}=q_{i+1}^{F}(y)-q_{i}^{F}(y-1),\qquad i\geq 1.$$

Since $a_{F}$ is increasing, $a\geq b$. The profile recursion implies that $d_{i}\geq 0$ entails $d_{i+1}\geq 0$. Moreover, the differences are absolutely summable and

$$\sum_{i\geq 1}d_{i}=(y-a)-(y-1)=1-a>0.$$

Hence the sequence has at most one change from negative to nonnegative terms, and every tail sum is nonnegative. For each integer $k\geq 1$, this gives

$$\mathbb{E}(G_{y}-k)^{+}-\mathbb{E}(1+G_{y-1}-k)^{+}=\sum_{i\geq k}d_{i}\geq 0.$$

Their means agree, and stop-loss expectations interpolate linearly between integer thresholds, so $1+G_{y-1}\leq_{\mathrm{cx}}G_{y}$.

This establishes the comparison for $x>r+2$. If $x\leq r+2$, the conditional law of $D$ under threshold $r+1$ is supported on at most two adjacent integers and is again minimal among integer-valued distributions with that mean. Applying the convex function $f_{t}$ to these conditional comparisons and then integrating over $X_{*}$ proves the waiting-time order between consecutive thresholds. The equal means convert the stop-loss inequalities into convex order. Replacing $f_{t}(n)$ by $\mathbb{E}\phi_{t}(E_{n+1})$ proves all the sojourn-time comparisons in the same way.

For the limit as $r\to\infty$, we couple the numbers of jobs ahead under threshold priority and JSQ to agree whenever $X_{*}\leq r+1$, where the profiles already coincide. On the complementary event, their conditional expected sum is $2(X_{*}-1)$. Using the same sequence of service exponentials and writing $T$ for either waiting or sojourn time gives

$$W_{1}\bigl(\operatorname{Law}(T_{r,F}),\operatorname{Law}(T_{\mathrm{JSQ}})\bigr)\leq 2\mathbb{E}[(X_{*}-1)\mathbf{1}_{\{X_{*}>r+1\}}]\longrightarrow 0.$$

Finally, (5) gives

$$\frac{\mathrm{d}}{\mathrm{d}x}\log\frac{p_{g_{F},\beta}(x)}{p_{g_{*},\beta}(x)}=g_{F}(x)-g_{*}(x)\geq 0.$$

Thus $X_{*}\leq_{\mathrm{lr}}X_{F}$, and hence $X_{*}\leq_{\mathrm{st}}X_{F}$. For $1<x\leq 2$, the conditional law of $D$ under one-job priority is supported on at most two adjacent integers with mean $x-1$ and is therefore smaller than $G_{x-1}$ in convex order. For $x>2$, its law is that of $1+G_{x-2}$, which is smaller than $G_{x-1}$ in convex order by the comparison proved above. Set $\psi_{t}(x)=\mathbb{E}f_{t}(G_{x-1})$ for $x>1$. The equilibrium profiles are coordinatewise nondecreasing in their mean by Lemma 11, so $G_{y}$ is stochastically nondecreasing in $y$ and $\psi_{t}$ is nondecreasing. The bound $f_{t}(n)\leq n+(-t)^{+}$ and the finite population means make the following expectations finite:

$$\mathbb{E}\phi_{t}(T_{1,F}^{\mathrm{w}})\leq\mathbb{E}\psi_{t}(X_{*})\leq\mathbb{E}\psi_{t}(X_{F})=\mathbb{E}\phi_{t}(T_{F}^{\mathrm{w}}).$$

This proves increasing convex order for waiting time. Replacing $f_{t}(n)$ by $\mathbb{E}\phi_{t}(E_{n+1})$ gives the sojourn-time comparison. ∎

#### Growing priority thresholds.

The preceding limit sends $r\to\infty$ after the stationary many-server limit. Corollary 1 allows the threshold to grow with $N$. The estimate in Lemma 15, whose constant is independent of the threshold, controls the accumulated error in the first profile coordinates, while the population moment bound controls the remaining tail.

###### Proof of Corollary 1.

Every policy in the sequence gives one-job priority, so Proposition 8 and Theorem 1 give convergence of $X_{N}$ to $X_{*}$ in Wasserstein distance of order one, while (28) bounds the second moments uniformly. For every $2\leq j\leq r_{N}+1$, exact priority below level $j$ holds, so Lemma 15 gives $\mathbb{E}\min(V_{j},H_{j})\leq C_{\beta}N^{2/3}$ uniformly in the threshold and fallback. For $j=1$, the same normalized bound follows from $\min(V_{1},H_{1})\leq I$ and $\mathbb{E}I=\beta$. Write $\varepsilon_{j}=\min(V_{j},H_{j})/N$. Then

$$\mathbb{E}\varepsilon_{j}\leq C_{\beta}N^{-1/3},\qquad\frac{H_{j}}{N}=(X_{N}-j)^{+}+\varepsilon_{j},\qquad j\leq r_{N}+1.$$

Since $u_{m}^{N}=(H_{m}-H_{m+1})/N$, for every integer $1\leq J\leq r_{N}$,

$$\displaystyle\mathbb{E}\|u^{N}-q^{\mathrm{JSQ}}(X_{N})\|_{1} \displaystyle\leq 2\sum_{j=1}^{J+1}\mathbb{E}\varepsilon_{j}+\mathbb{E}\varepsilon_{J+1}+2\mathbb{E}(X_{N}-J-1)^{+}$$

$$\displaystyle\leq C_{\beta}\left\{(J+1)N^{-1/3}+\frac{1}{J+1}\right\}.$$

The last step uses the uniform second population moment. For all sufficiently large $N$, choosing $J=\min\{r_{N},\lfloor N^{1/6}\rfloor\}$ gives the bound

$$\mathbb{E}\|u^{N}-q^{\mathrm{JSQ}}(X_{N})\|_{1}\leq C_{\beta}\left(N^{-1/6}+\frac{1}{r_{N}}\right).$$

The constant $C_{\beta}$ in (55) is independent of the thresholds, fallbacks, and system size. The comparison evaluates the JSQ profile at the same finite-system population $X_{N}$; convergence of the population law follows separately from Theorem 1. The map $x\mapsto q^{\mathrm{JSQ}}(x)$ is one-Lipschitz in $\ell^{1}$ on the extended domain. Coupling the populations therefore proves joint $W_{1}$ convergence; the bound $|X_{N}|+\|u^{N}\|_{1}\leq 2X_{N}$ and (28) strengthen it to $W_{p}$ convergence for every $1\leq p<2$. Lemma 6 then gives convergence of $D_{N}$ and both customer-delay laws. ∎

## 5 Conclusion

Which queue-length information matters for stationary performance depends on spare capacity and on the performance measure. In the super-Halfin–Whitt and Halfin–Whitt regimes, idle-server information suffices: JIQ and every other policy in the basic routing class have the JSQ scaled stationary limits. With fixed spare capacity, JIQ has a more congested population limit, while one-job priority recovers the JSQ population law and mean delays. For a fixed fallback rule in the family studied here, each additional shortest-queue priority level beyond one job reduces expected delay in excess of any target in the limit, while preserving the limiting population law and mean delays.

In NDS, stationary idleness balance and the uniform tail estimates turn ordinary occupancy convergence and ordinary queue-tail control into the weighted approximation required by the population drift. The same approximation identifies the stationary population law and justifies dynamic averaging.

Extending the process limits from the uniformly dominated initial laws treated in Theorem 4 to deterministic initial configurations requires direct control of the initial occupancy evolution. For the NDS delay laws identified here, stronger tail estimates would extend convergence of means and expected excess delays to variances and higher moments.

Two further extensions concern NDS sampling: ordinary shortest-of-sample routing, which can miss idle servers, and idle-first shortest-of-sample routing with a growing number of independent uniform samples. The former requires estimates that account for the configurations in which shorter queues are bypassed; the latter calls for ordinary profile convergence and tail control uniform over the changing sampling rule.

General service distributions and heterogeneous servers require additional state variables describing available capacity; the vacation models of Atar, Karmakar, and Lipshutz [1] illustrate how availability and congestion can remain coupled when their time scales match. When availability equilibrates faster, the averaging problem is to identify its conditional mean given congestion and control the weighted error in its contribution to the population drift.

## Appendix A Stationary bounds and idleness averaging

Finite-system stability and integrability justify the stationary generator identities used in Section 3. The moment and occupancy bounds support stationary identification, while the idleness corrector estimates control the accumulated drift errors in Section 3.3.

### A.1 Stability and stationary generator identities

###### Proof of Lemma 1.

The total transition rate is at most $2N$, so the chain is nonexplosive. A service-only path reaches the empty state from every finite state with positive probability. The routing bound (1) gives positive probability of choosing some shortest queue at every arrival. An arrival-only path choosing shortest queues reaches a prescribed common height at all servers, after which a service-only path reaches any prescribed state. Thus the chain is irreducible.

For $1<z<N/\lambda$, put $\Phi_{z}(q)=\sum_{i}z^{q_{i}}$. The routing bound (1) and the service transitions give

$$\mathcal{L}\Phi_{z}\leq(z-1)\left(\frac{\lambda}{N}-\frac{1}{z}\right)\Phi_{z}+N(1-z^{-1}).$$

The coefficient of $\Phi_{z}$ is negative and its sublevel sets are finite. The Foster–Lyapunov criterion gives positive recurrence and a finite stationary $\Phi_{z}$ moment [27, Theorem 4.2]. Consequently all polynomial moments of $S$ are finite for fixed $N$. For a polynomially growing nonnegative test $f$, the increment of $f\wedge R$ is bounded in absolute value by the increment of $f$. The stationary absolute jump rate of that increment is integrable, so dominated convergence gives $\mathbb{E}\mathcal{L}f=0$. Differences of nonnegative polynomial tests are treated separately. ∎

### A.2 Population and idleness moment bounds

###### Proof of Proposition 2.

The bounded test $I^{3}-I$ has upward increment $3I(I+1)$ and downward increment $-3I(I-1)$. Using $M_{1}\leq N-I$ gives

$$\mathbb{E}I^{3}\leq\Delta\mathbb{E}I^{2}+2N\Delta.$$

Since $(\mathbb{E}I^{2})^{2}\leq\mathbb{E}I\,\mathbb{E}I^{3}$, solving the resulting quadratic proves the second-moment bound. The third-moment bound follows from $\Delta^{2}\leq B^{2}N$.

Put $M=\mathbb{E}W$ and $T=\mathbb{E}[IW]$. Equation (20) gives $\Delta M\leq T+N+\Delta^{2}$. Applying Theorem 5 with $k=1$ gives

$$T^{2}\leq\Delta(2N+\Delta^{2})M.$$

Because $\Delta^{2}\leq B^{2}N$, substitution of (20) yields

$$T^{2}\leq(2N+\Delta^{2})(T+N+\Delta^{2})\leq(2+B^{2})N\{T+(1+B^{2})N\}.$$

The positive root is bounded by a constant depending on $B$ times $N$. This proves $T=O_{B}(N)$ and $M=O_{B}(N/\Delta)$. Equation (22) then proves $\mathbb{E}[IW^{2}]=O_{B}(N^{2}/\Delta)$.

Let $U=S-N=W-I$. The stationary generator identity for $U^{3}$ and $\mathbb{E}(I-\Delta)=0$ give

$$\Delta\mathbb{E}U^{2}=\mathbb{E}[IU^{2}]+(2N-\Delta)\mathbb{E}U-\mathbb{E}[IU].$$

Since $(W-I)^{2}\leq W^{2}+I^{2}$, $\mathbb{E}U\leq\mathbb{E}W$, and $-\mathbb{E}[IU]\leq\mathbb{E}I^{2}$,

$$\Delta\mathbb{E}U^{2}\leq\mathbb{E}[IW^{2}]+\mathbb{E}I^{3}+2N\mathbb{E}W+\mathbb{E}I^{2}\leq C_{B}N^{2}/\Delta.$$

Finally, $W^{2}\leq 2U^{2}+2I^{2}$ and $\Delta^{2}\leq B^{2}N$ prove (27). The bounds in (28) follow from $X\leq 1+W/N$ and $IX^{2}\leq 2I+2IW^{2}/N^{2}$.

For the NDS profile bound (29), we use the product $IP_{2}$. There are no simultaneous jumps of $I$ and $P_{2}$, and $\mathcal{L}P_{2}=-2W+Z_{2}$ whenever $I>0$. Its stationary generator identity, justified by Lemma 1, therefore gives

$$\mathbb{E}[M_{1}P_{2}]=\lambda\mathbb{E}[P_{2}\mathbf{1}_{\{I>0\}}]+\mathbb{E}[I(2W-Z_{2})].$$

Since $N-Z_{2}=M_{1}+I$ and $I\leq N$,

$$\mathbb{E}[(N-Z_{2})P_{2}]\leq(\lambda+N)\mathbb{E}[P_{2}\mathbf{1}_{\{I>0\}}]+2\mathbb{E}[IW].$$

For fixed $\beta$, (23) gives $\mathbb{E}[P_{2}\mathbf{1}_{\{I>0\}}]\leq 2\mathbb{E}W=O_{\beta}(N)$, and (26) gives $\mathbb{E}[IW]=O_{\beta}(N)$. These estimates prove (29). ∎

### A.3 Bounds on the NDS occupancy fraction

###### Lemma 7 (Bounds on the occupancy fraction).

Suppose that Assumptions 1 and 2 hold and $\lambda_{N}=N-\beta$ with fixed $\beta>0$. Then, for every $x>1$,

$$\frac{x-1}{x}\leq A(x)\leq\min\{x-1,1\}.$$

The corresponding bounds on $g=(1-A)/A$ are given by (5).

###### Proof.

*Upper bound.* Write $a_{N}=Z_{2,N}/N$ and $g=(1-A)/A$. Take any joint subsequential limit $(\mu,\eta)$ of the ordinary and idleness-weighted population measures in Lemma 3. The two balance equations in that lemma and the interior conclusion of Theorem 6 give a strictly positive continuous density $p$ on $(1,\infty)$. The pointwise bound $a_{N}\leq W_{N}/N=X_{N}-1+I_{N}/N$ and the ordinary part of (2) imply $A(x)\leq x-1$ for $\mu$-almost every $x>1$. Continuity of $A$ and positivity of $p$ extend this inequality to every $x>1$. Together with $A\leq 1$, this proves the upper bound.

*Local tail control.* To prove the lower bound, we compare the limiting occupancy tails with a geometric sequence of ratio $A(x)$. We first preserve the occupancy mean locally wherever $A<1$, so that the tail comparison can be summed. Proposition 2 gives the bound (29). For a compact set $K\subset\{x>1:A(x)<1\}$, choose $\delta>0$ and $R<\infty$ such that $A\leq 1-\delta$ on $K$ and $K\subset(1,R]$. On $\{X_{N}\in K,\ |a_{N}-A(X_{N})|\leq\delta/2\}$, one has $N-Z_{2,N}\geq\delta N/2$. On its complement within $\{X_{N}\in K\}$, we use $H_{m}/N\leq X_{N}\leq R$. Since $H_{m}\leq P_{2}/(m-1)$ for $m\geq 2$, (29) gives

$$\mathbb{E}[(H_{m,N}/N)\mathbf{1}_{\{X_{N}\in K\}}]\leq\frac{2C_{\beta}}{\delta(m-1)}+R\mathbb{P}\{X_{N}\in K,\ |a_{N}-A(X_{N})|>\delta/2\}.$$

The final probability tends to zero by (2). Consequently,

$$\lim_{m\to\infty}\limsup_{N\to\infty}\mathbb{E}[(H_{m,N}/N)\mathbf{1}_{\{X_{N}\in K\}}]=0.$$

*Lower bound.* Set $u_{m}^{N}=Z_{m+1,N}/N$ for $m\geq 1$ and $u_{0}^{N}=1$. After a further diagonal subsequence, the finite measures

$$\nu_{m,N}(B)=\mathbb{E}[u_{m}^{N}\mathbf{1}_{\{X_{N}\in B\}}],\qquad m\geq 0,$$

converge weakly to measures $\nu_{m}\leq\mu$, with $\nu_{0}=\mu$. We next show that

$$\nu_{m}\leq A\nu_{m-1}\quad\text{on }(1,\infty),\qquad m\geq 1.$$

Recall $b_{m}(Q)=\mathbb{P}(Q_{\iota}\geq m\mid Q)$, the conditional probability that the selected queue contains at least $m$ jobs. Under Assumption 1, for $h\in C_{c}^{2}(\mathbb{R})$, the population generator satisfies $|\mathcal{L}h(X)|\leq C_{h}(I+1)/N$. The product rule for $h(X)H_{m}$, together with $\mathbb{E}[(I+1)H_{m}]=O_{\beta}(N)$ from Proposition 2, gives

$$\mathbb{E}[h(X_{N})u_{m}^{N}]=\rho\mathbb{E}[h(X_{N})b_{m}(Q)]+O_{h}(N^{-1}),\qquad\rho=\lambda/N.$$

The product of the jump increments of $h(X)$ and $H_{m}$ has magnitude at most $C_{h}/N$, so its contribution to this identity is also $O_{h}(N^{-1})$ after division by $N$. For the remaining coefficient argument, take $h$ nonnegative and supported in $(1,\infty)$. The linear idleness identity is

$$\mathcal{L}I=N\{\rho\mathbf{1}_{\{I=0\}}-a_{N}\}+\beta-I.$$

For $f_{N}=h(X_{N})u_{m-1}^{N}$, its generator and the sum of products of its jump increments with those of $I$ are uniformly bounded. Stationarity of $If_{N}$ and $\mathbb{E}I_{N}=\beta$ therefore yield

$$\mathbb{E}\!\left[h(X_{N})u_{m-1}^{N}\{\rho\mathbf{1}_{\{I_{N}=0\}}-a_{N}\}\right]=O_{h}(N^{-1}).$$

Idle priority and (1) give $b_{m}\leq\mathbf{1}_{\{I=0\}}u_{m-1}^{N}$. Combining (58) and (59) for nonnegative $h$, replacing $a_{N}$ by $A(X_{N})$, and passing to the limit proves (57). Thus $\nu_{m}\leq A^{m}\mu$ in the interior.

The identity $\sum_{m\geq 1}u_{m}^{N}=W_{N}/N=X_{N}-1+I_{N}/N$ and the local tail bound (56) imply

$$(x-1)\mu(\mathrm{d}x)=\sum_{m\geq 1}\nu_{m}(\mathrm{d}x)\leq\frac{A(x)}{1-A(x)}\mu(\mathrm{d}x)\quad\text{on }\{x>1:A(x)<1\}.$$

For the equality, one first sums finitely many coordinates and then lets the truncation level tend to infinity; the omitted sum is $H_{m+1,N}/N$ and vanishes locally by (56). Positivity of $p$ and continuity extend the resulting inequality to every point where $A<1$. The lower bound $A(x)\geq(x-1)/x$ follows there and holds directly where $A=1$. Transforming both bounds by $g=(1-A)/A$ proves (5). ∎

### A.4 Maximal bounds for the idleness corrector

Recall the occupancy fraction $a_{N}(t)=Z_{2,N}(t)/N$, the quadratic idleness function $G_{N}(I)=I(I+1)/(2N)$, and its generator in (30). The next estimates make the quadratic corrector negligible on the rescaled clock and control the integrated idleness balance. For a time acceleration $c_{N}>0$ and any initial law of the queueing system, write

$$m_{1,N}(T)=\sup_{s\leq T}\mathbb{E}I_{N}(c_{N}s),\qquad m_{2,N}(T)=\sup_{s\leq T}\mathbb{E}(I_{N}(c_{N}s)+1)^{2}.$$

For a locally square-integrable martingale $M$, $\langle M\rangle$ denotes its predictable quadratic variation.

###### Lemma 8 (Quadratic corrector maximum and averaging).

Under Assumption 1, suppose that, for every finite $T$,

$$\frac{m_{2,N}(T)}{Nc_{N}}\longrightarrow 0,\qquad\frac{\Delta_{N}m_{1,N}(T)}{N}\longrightarrow 0.$$

Then

$$\mathbb{E}\sup_{t\leq T}\frac{I_{N}(c_{N}t)(I_{N}(c_{N}t)+1)}{2Nc_{N}}\longrightarrow 0.$$

If, in addition,

$$\frac{m_{2,N}(T)+(\Delta_{N}+1)m_{1,N}(T)}{N}\longrightarrow 0,$$

then

$$\mathbb{E}\sup_{t\leq T}\left|\int_{0}^{t}a_{N}(c_{N}s)I_{N}(c_{N}s)\,\mathrm{d}s-\int_{0}^{t}\{1-a_{N}(c_{N}s)\}\,\mathrm{d}s\right|\longrightarrow 0.$$

###### Proof.

Set $J_{N}(t)=G_{N}(I_{N}(c_{N}t))/c_{N}$, and let $K_{N}$ be its compensated martingale. The idleness jump rates sum to at most $2N$, and each jump of $G_{N}$ has magnitude at most $(I+1)/N$. Consequently,

$$\mathbb{E}\langle K_{N}\rangle(T)\leq\frac{2T}{Nc_{N}}m_{2,N}(T)\longrightarrow 0.$$

Equation (30) also gives the one-sided drift bound $\mathcal{L}G_{N}\leq 1+\Delta_{N}I/N$. For a deterministic grid of mesh $h$, we integrate this bound from the grid point immediately preceding each $t\leq T$ to obtain

$$J_{N}(t)\leq\max_{j\leq\lceil T/h\rceil}J_{N}(jh\wedge T)+h+\frac{\Delta_{N}}{N}\int_{0}^{T}I_{N}(c_{N}s)\,\mathrm{d}s+2\sup_{s\leq T}|K_{N}(s)|.$$

For fixed $h$, the expected maximum over the grid is at most the sum of its expected values, each bounded by $m_{2,N}(T)/(2Nc_{N})$. Doob’s inequality and (60) make the other terms vanish except for $h$. We first let $N\to\infty$ and then $h\downarrow 0$ to prove (61). Finally, integrating (30) expresses the difference of the two integrals in (63) as $J_{N}(0)-J_{N}(t)+K_{N}(t)$ plus the integrated last term of that generator. The bounds on the maxima of $J_{N}$ and $|K_{N}|$ over $[0,T]$, together with (62), prove the second conclusion. ∎

Under stationarity, Proposition 2 gives $m_{1,N}(T)=\Delta_{N}$ and $m_{2,N}(T)\leq\Delta_{N}^{2}+\sqrt{2N}\Delta_{N}+2\Delta_{N}+1$. In NDS, where $\Delta_{N}=\beta$, these bounds verify (60) and (62) both on the original time scale, $c_{N}=1$, and on the diffusion time scale, $c_{N}=N$.

In the super-Halfin–Whitt regime, put $\varepsilon_{N}=\Delta_{N}/\sqrt{N}$ and $c_{N}=N/\Delta_{N}^{2}$. The two quantities in (60) are then $O(\varepsilon_{N}^{3})$ and $\varepsilon_{N}^{2}$, while the quantity in (62) is $O(\varepsilon_{N})$, so all three vanish.

The corresponding upper bounds, multiplied by the domination constant, hold under initial laws uniformly dominated by stationarity, because the moment bounds transfer at every time.

### A.5 Idleness averaging in NDS

Fix $\beta>0$ and let $\lambda_{N}=N-\beta$. Retain the coefficient $A$ from Assumption 2 and put $g=(1-A)/A$. For compactly supported $h$, all products are extended by zero outside $(1,\infty)$ as in Section 3.3.

###### Lemma 9 (Interior NDS averaging).

Under Assumptions 1 and 2, every $h\in C_{c}^{1}((1,\infty))$ satisfies

$$\mathbb{E}[h(X_{N})\{I_{N}-g(X_{N})\}]\longrightarrow 0.$$

For stationary initialization and every finite $T$,

$$\mathbb{E}\sup_{t\leq T}\left|\int_{0}^{t}h(\widehat{X}_{N}(s))\{I_{N}(Ns)-g(\widehat{X}_{N}(s))\}\,\mathrm{d}s\right|\longrightarrow 0.$$

The latter conclusion also holds under any sequence of full-state initial laws uniformly dominated by the stationary laws.

###### Proof.

The function $h/A$ has a bounded globally Lipschitz extension that vanishes near and below one. With this extension, define

$$\Psi_{N}(Q)=-\frac{h(X_{N})}{A(X_{N})}\frac{I_{N}(I_{N}+1)}{2N}.$$

For each fixed $N$, the corrector is bounded because $I_{N}\leq N$, and the bounded total jump rate justifies Dynkin’s formula and the stationary identity $\mathbb{E}\mathcal{L}\Psi_{N}=0$. Applying the generator product rule to (66) and using (30) gives

$$\mathcal{L}\Psi_{N}=h(X_{N})\{I_{N}-g(X_{N})\}+\frac{h(X_{N})}{A(X_{N})}(I_{N}+1)\{a_{N}-A(X_{N})\}+R_{N},\qquad|R_{N}|\leq C_{h,A,\beta}\frac{(I_{N}+1)^{2}}{N}.$$

To obtain the remainder bound in (67), each population jump changes the Lipschitz coefficient by at most $C_{h,A}/N$, the total jump rate is at most $2N$, and the quadratic factor is at most $(I_{N}+1)^{2}/(2N)$. The cross terms in the generator product rule satisfy the same bound. The expectation of the coefficient-replacement term tends to zero by (2), and Proposition 2 gives $\mathbb{E}|R_{N}|\to 0$. Stationarity of $\Psi_{N}$ therefore proves (64).

Each jump of $\Psi_{N}$ has magnitude at most $C_{h,A}(I_{N}+1)/N$. Its Dynkin martingale consequently satisfies

$$\mathbb{E}\left\langle N^{-1}M_{N}^{\Psi}(N\cdot)\right\rangle(T)\leq C_{h,A}T\frac{\mathbb{E}(I_{N}+1)^{2}}{N^{2}}\longrightarrow 0.$$

Doob’s inequality controls its maximum in $L^{2}$. Lemma 8, with $c_{N}=N$, makes the expected maximum of $|\Psi_{N}|/N$ along the queueing path up to time $NT$ tend to zero. This controls the corrector values at times $0$ and $Nt$ in Dynkin’s formula. Dynkin’s formula at time $Nt$, divided by $N$, and stationarity of the integrated errors prove (65). Full-state domination bounds every nonnegative path functional by a fixed multiple of its stationary expectation, giving the final assertion. ∎

## Appendix B Attraction of the mean-preserving profile flow

To prove Theorem 7, we combine strict contraction at a fixed mean with compactness of profile trajectories. Fix $F$ as in Example 2, and let $L$ be a Lipschitz constant for $F$. For a profile $q\in\mathcal{Q}$, we use $q_{0}=1$ and recall the associated probability masses $p_{0}=1-q_{1}$ and $p_{k}=q_{k}-q_{k+1}$ for $k\geq 1$.

###### Lemma 10 (Well-posedness, mean preservation, and contraction).

Equation (40) defines a unique global continuous semiflow $S_{t}$ on $\mathcal{Q}$ that preserves $m(q)$. The semiflow preserves coordinatewise order and is nonexpansive in $\ell^{1}$. If $q\neq r$ and $m(q)=m(r)$, then

$$\lVert S_{t}q-S_{t}r\rVert_{1}<\lVert q-r\rVert_{1},\qquad t>0.$$

###### Proof.

*Existence and mean preservation.* Let $b$ denote the right side of (40). For $q,r\in\mathcal{Q}$, splitting the difference of the arrival terms gives

$$\lVert b(q)-b(r)\rVert_{1}\leq(2L+3)\lVert q-r\rVert_{1}.$$

The term involving $q_{1}-r_{1}$ has norm at most $|q_{1}-r_{1}|$, because the nonnegative increments $F(r_{k-1})-F(r_{k})$ sum to one. Euler steps preserve $\mathcal{Q}$ for step size $h\leq 1/(L+1)$. Indeed, their probability-mass updates satisfy

$$p_{0}^{\mathrm{new}}\geq(1-hL)p_{0}+hp_{1},\qquad p_{k}^{\mathrm{new}}\geq[1-h(L+1)]p_{k},\quad k\geq 1,$$

and preserve total probability. The tail drift is absolutely summable and satisfies

$$\sum_{k\geq 1}b_{k}(q)=q_{1}\sum_{k\geq 1}\{F(q_{k-1})-F(q_{k})\}-q_{1}=0.$$

Thus the Euler construction and the Lipschitz bound give a unique global semiflow on $\mathcal{Q}$, with exact preservation of the mean.

*Order and contraction.* For two trajectories $q(t)$ and $r(t)$, put $z=q-r$, $a=q_{1}$, and

$$c_{k}=\begin{cases}\dfrac{F(q_{k})-F(r_{k})}{q_{k}-r_{k}},&q_{k}\neq r_{k},\\ 0,&q_{k}=r_{k},\end{cases}\qquad h_{k}=F(r_{k-1})-F(r_{k}).$$

Then $0\leq c_{k}\leq L$, $h_{k}\geq 0$, and $\sum_{k\geq 1}h_{k}=1$. With $c_{0}=z_{0}=0$, the exact difference equation is

$$\dot{z}_{k}=a(c_{k-1}z_{k-1}-c_{k}z_{k})+h_{k}z_{1}-z_{k}+z_{k+1}.$$

Its coefficient matrix, in column-vector convention, has nonnegative off-diagonal entries and zero column sums. For a column $j\geq 2$, its downward and upward rates are respectively $1$ and $ac_{j}$. Column $1$ has rates $ac_{1}+h_{2}$ to index $2$ and $h_{k}$ to index $k\geq 3$, with total rate $ac_{1}+F(r_{1})$. Every exit rate is therefore at most $L+1$. The bounded time-dependent Markov evolution $U(t,s)$ associated with (68) is positive and preserves the sum of nonnegative $\ell^{1}$ vectors, so it is nonexpansive in $\ell^{1}$. This proves order preservation and nonexpansion for the nonlinear flow.

For every $j\geq 1$ and $t>s$, the path consisting of $j-1$ consecutive downward jumps gives

$$U_{1j}(t,s)\geq e^{-(L+1)(t-s)}\frac{(t-s)^{j-1}}{(j-1)!}>0.$$

If $z(s)$ is nonzero and has zero sum, its positive and negative parts both have positive mass. Their images under $U(t,s)$ consequently overlap at index $1$, which gives strict contraction of their difference in $\ell^{1}$. ∎

For $a\in[0,1)$, recall the sequence $v_{0}^{F}(a)=1$, $v_{k+1}^{F}(a)=aF(v_{k}^{F}(a))$ and its mean $M_{F}(a)=\sum_{k\geq 1}v_{k}^{F}(a)$.

###### Lemma 11 (Equilibrium parametrization).

The equilibria are given by (41), and their parametrization by the mean satisfies

$$\lVert q^{F}(y)-q^{F}(v)\rVert_{1}=|y-v|.$$

###### Proof.

The bound $F(z)\leq z$ gives $0\leq v_{k}^{F}(a)\leq a^{k}$. The profile mean $M_{F}(a)$ is continuous and strictly increasing on $[0,1)$, with $M_{F}(0)=0$. Continuity follows from geometric domination on every compact subinterval of $[0,1)$, and strict increase follows from monotonicity of the recursion and $v_{1}^{F}(a)=a$. For each fixed $k$, continuity of $F$ and $F(1)=1$ imply $v_{k}^{F}(a)\to 1$ as $a\uparrow 1$, so $M_{F}(a)\to\infty$. Thus $a_{F}(y)=M_{F}^{-1}(y)$ is well defined.

At any finite-mean equilibrium, $q_{k+1}-q_{1}F(q_{k})$ is constant in $k$. This constant is zero because $q_{k}\to 0$ and $F(q_{k})\to 0$. The value $q_{1}=1$ would force every coordinate to equal one, whereas $q_{1}=0$ gives the zero profile. This proves uniqueness and (41). Finally, the equilibrium profiles are coordinatewise ordered as their means increase, so their $\ell^{1}$ distance is the difference of their means. ∎

###### Proof of Theorem 7.

We first prove attraction for finite-support initial laws using an exponential-moment bound to obtain relative compactness, then extend the result by truncation and nonexpansion.

*Compactness for finite-support profiles.* We represent the probability masses of a single profile by a birth-and-death chain. Fix a trajectory whose initial profile has finite support and positive mean $y$, and let $p(t)$ be its associated probability law. For $p_{j}(t)>0$, define

$$\lambda_{j}(t)=q_{1}(t)\frac{F(q_{j}(t))-F(q_{j+1}(t))}{p_{j}(t)},\qquad j\geq 0,$$

and set $\lambda_{j}(t)=0$ when $p_{j}(t)=0$. These rates belong to $[0,L]$. The forward equations of the time-inhomogeneous birth-and-death chain $J(t)$ with upward rates $\lambda_{j}(t)$ and unit downward rate away from zero are precisely the equations for $p(t)$. In particular, $\mathbb{E}J(t)=y$. We obtain a lower bound on $p_{0}(t)$ to keep the arrival coefficient $q_{1}(t)=1-p_{0}(t)$ uniformly below one. Put $K=\lceil 2y\rceil$. At every time $s$, at least half the mass lies on $\{0,\ldots,K\}$. Using independent potential-birth and potential-service clocks of rates $L$ and one, respectively, yields

$$p_{0}(t)\geq\delta:=\tfrac{1}{2}e^{-L}\mathbb{P}\{\operatorname{Poisson}(1)\geq K\}>0,\qquad t\geq 1.$$

Indeed, no potential birth and at least $K$ potential services during the next unit interval bring the auxiliary chain to zero from every state in this set.

All finite-time exponential moments of $J(t)$ are finite, since $J(t)$ is bounded above by $J(0)$ plus a rate-$L$ Poisson process. Define $R_{t}$ through its tails $\mathbb{P}(R_{t}\geq k)=F(q_{k}(t))$. The condition $F\leq\mathrm{id}$ gives stochastic domination of $R_{t}$ by $J(t)$. Writing $a(t)=q_{1}(t)$ and $M_{\theta}(t)=\mathbb{E}e^{\theta J(t)}$, the birth-and-death generator therefore gives

$$\displaystyle M_{\theta}^{\prime}(t) \displaystyle=a(t)(e^{\theta}-1)\mathbb{E}e^{\theta R_{t}}+(e^{-\theta}-1)\{M_{\theta}(t)-p_{0}(t)\}$$

$$\displaystyle\leq\{a(t)(e^{\theta}-1)+e^{-\theta}-1\}M_{\theta}(t)+(1-e^{-\theta}).$$

By (69), $a(t)\leq c:=1-\delta<1$ for $t\geq 1$. Choose $0<\theta<-\log c$ and put $\kappa=(e^{\theta}-1)(e^{-\theta}-c)>0$. Then $M_{\theta}^{\prime}\leq-\kappa M_{\theta}+(1-e^{-\theta})$ on $[1,\infty)$, so $\sup_{t\geq 1}M_{\theta}(t)<\infty$. Consequently the orbit is relatively compact in $\ell^{1}$, because

$$\sup_{t\geq 1}\sum_{k>m}q_{k}(t)\leq\frac{e^{-\theta(m+1)}}{1-e^{-\theta}}\sup_{t\geq 1}M_{\theta}(t)\longrightarrow 0\qquad(m\to\infty).$$

*Attraction at a fixed mean.* The distance $\lVert S_{t}q-q^{F}(y)\rVert_{1}$ is nonincreasing, hence has a limit $\ell$. Choose $t_{n}\to\infty$ along which $S_{t_{n}}q$ converges in $\ell^{1}$ to $v$. Preservation of the mean gives $m(v)=y$, and continuity of the flow gives

$$\lVert v-q^{F}(y)\rVert_{1}=\ell=\lVert S_{h}v-q^{F}(y)\rVert_{1},\qquad h>0.$$

Strict contraction from Lemma 10 forces $v=q^{F}(y)$ and $\ell=0$.

*Extension and uniformity.* For a general initial law of finite mean $y$, let $q^{[M]}$ be the tail profile of $J(0)\wedge M$, and write $y_{M}$ for its mean. Then $\lVert q-q^{[M]}\rVert_{1}=y-y_{M}\to 0$. Nonexpansion and Lemma 11 give

$$\lVert S_{t}q-q^{F}(y)\rVert_{1}\leq 2(y-y_{M})+\lVert S_{t}q^{[M]}-q^{F}(y_{M})\rVert_{1}.$$

We first let $t\to\infty$, using attraction for the finite-support initial law, and then let $M\to\infty$ to prove (42). The zero-mean case is immediate. Finally, Lemma 11 gives, for any $q,r\in\mathcal{Q}$,

$$\lVert S_{t}q-q^{F}(m(q))\rVert_{1}\leq 2\lVert q-r\rVert_{1}+\lVert S_{t}r-q^{F}(m(r))\rVert_{1}.$$

A finite covering of a compact subset of $\mathcal{Q}$ proves compact-uniform convergence. ∎

## Appendix C Stationary profiles under fixed fallback routing

Throughout this appendix, $\lambda_{N}=N-\beta$ with fixed $\beta>0$, and $F$ is a fixed fallback function satisfying the conditions in Example 2. For idle priority with fallback $F$, we verify Assumption 2 and identify the ordinary and idleness-weighted stationary profile limits. Let $L$ be a Lipschitz constant for $F$. Write $\rho=\lambda_{N}/N$, $u_{k}^{N}=Z_{k+1,N}/N$ for $k\geq 1$, $u_{0}^{N}=1$, and $a_{N}=u_{1}^{N}$. The population and the excess-tail profile satisfy

$$\|u^{N}\|_{1}=\frac{W_{N}}{N}=X_{N}-1+\frac{I_{N}}{N}.$$

Let $X_{F}$ have density $p_{g_{F},\beta}$ in (3).

###### Proposition 7 (Stationary occupancy under fallback $F$).

Assumption 2 holds with $A(x)=a_{F}(x-1)$, and

$$(X_{N},u^{N})\Rightarrow\bigl(X_{F},q^{F}(X_{F}-1)\bigr)\qquad\text{in }\mathbb{R}\times\ell^{1}.$$

For every continuous $h:\mathbb{R}\times\ell^{1}\to\mathbb{R}$ satisfying $|h(x,u)|\leq C(1+|x|)$,

$$\mathbb{E}[I_{N}h(X_{N},u^{N})]\longrightarrow\mathbb{E}\left[g_{F}(X_{F})h\bigl(X_{F},q^{F}(X_{F}-1)\bigr)\right].$$

### C.1 Short queues under fixed-threshold priority

Fix an integer cutoff $\ell\geq 1$. An arrival joins a shortest queue whenever the minimum queue length is below $\ell$ and otherwise uses the fallback tail probabilities $F(Z_{m}/N)$. These policies satisfy Assumption 1, and $\ell=1$ gives idle priority with fallback $F$. The cutoff and the fallback function are fixed as $N$ varies; constants in these arguments may depend on $\ell$, $F$, and $\beta$. The following estimate combines with quadratic moment bounds to control the tails of the upper profiles, both for idle priority and for the threshold-priority profiles in Appendix F.

###### Lemma 12 (Short queues on bounded population sets).

For every fixed $R<\infty$, there are positive constants $d_{R},c_{R},C_{R}$ such that, for all sufficiently large $N$,

$$\mathbb{P}\{X\leq R,\ Z_{\ell+1}>(1-d_{R})N\}\leq C_{R}e^{-c_{R}N}.$$

###### Proof.

Fix $R\geq 0$. We use uniform tie breaking within each queue-length class, which preserves the occupancy generator. While fallback is active, a queue of length $m$ receives arrivals at rate at most

$$\frac{\lambda}{M_{m}}\left\{F(Z_{m}/N)-F(Z_{m+1}/N)\right\}\leq\frac{\lambda L}{N}\leq L$$

whenever $M_{m}>0$. We represent fallback arrivals to each queue by thinning an independent rate-$L$ proposal clock and use independent rate-one potential-service clocks. Priority arrivals can raise a queue’s length only from below $\ell$ to at most $\ell$.

Set $K_{R}=\lceil 2(R+1)\rceil$. On $X(0)\leq R+1$, at least $N/2$ queues initially have length at most $K_{R}$. For each such queue, consider the event that its fallback proposal clock has no event during $[0,1]$ and its potential-service clock has at least $K_{R}$ events. Conditional on the initial state, these events are independent and each has probability

$$p_{R}=e^{-L}\mathbb{P}\{\operatorname{Poisson}(1)\geq K_{R}\}>0.$$

Every successful queue has length at most $\ell$ at time one. Above $\ell$ it receives no priority arrival, and after its length reaches $\ell$, priority arrivals cannot raise it above that level. A Chernoff bound therefore gives

$$\sup_{q:\,\sum_{j}q_{j}\leq(R+1)N}\mathbb{P}_{q}\{Z_{\ell+1}(1)>(1-p_{R}/4)N\}\leq e^{-p_{R}N/16}.$$

To impose the population restriction at time one, we use the standard construction with independent external arrivals $A$ and aggregate potential services $D$. Their rates are $N-\beta$ and $N$, and

$$S(1)\geq S(0)+A(1)-D(1).$$

Consequently,

$$\mathbb{P}\{X(1)\leq R,\ X(0)>R+1\}\leq\mathbb{P}\{A(1)-D(1)<-N\}\leq C_{\beta}e^{-c_{\beta}N}.$$

The localization estimate transfers the bound from an initially bounded population to the terminal population event used in stationarity. Combining (73) and (74), and then using stationarity, proves (72) with $d_{R}=p_{R}/4$. ∎

### C.2 Concentration on equilibrium profiles

For every stationary system satisfying Assumption 1 at fixed $\beta$, the population per server varies negligibly on each fixed physical-time interval $[0,T]$. The total population has drift $I-\beta$, and its martingale has predictable quadratic variation at most $2Nt$. Stationarity and $\mathbb{E}I=\beta$ therefore give

$$\mathbb{E}\sup_{0\leq t\leq T}|X_{N}(t)-X_{N}(0)|\leq\sqrt{8T/N}+2\beta T/N\longrightarrow 0.$$

For the same fixed cutoff $\ell$, write

$$v_{k}^{N}(t)=\frac{Z_{\ell+k,N}(t)}{N},\qquad k\geq 1,\qquad v_{0}^{N}(t)=1,$$

so $\|v^{N}(t)\|_{1}=H_{\ell,N}(t)/N$. Suppose that the stationary profiles satisfy

$$\lim_{m\to\infty}\limsup_{N\to\infty}\mathbb{E}[H_{m,N}/N]=0,\qquad\mathbb{E}\left|\frac{H_{\ell,N}}{N}-(X_{N}-\ell)^{+}\right|\longrightarrow 0,$$

and that, for every finite $T$,

$$\sup_{0\leq t\leq T}\frac{|V_{\ell,N}(t)-V_{\ell,N}(0)|}{N}\xrightarrow{\mathbb{P}}0.$$

The tail condition yields tightness in $\ell^{1}$, and the mean approximation fixes the mass of the limiting profile. The deficit estimate allows us to replace the fallback arrival coefficient $\rho\mathbf{1}_{\{V_{\ell}=0\}}$ by $v_{1}^{N}$ in the limiting profile equations.

###### Lemma 13 (Concentration on the equilibrium profile).

The laws of $(X_{N},v^{N})$ are tight in $\mathbb{R}\times\ell^{1}$. Every subsequential limit $\mu$ satisfies

$$x\geq 1,\qquad v=q^{F}((x-\ell)^{+})\quad\text{for }\mu\text{-almost every }(x,v).$$

###### Proof.

The tail bound in (76), the bound $0\leq v_{k}^{N}\leq 1$, and the population second-moment bound in (28) give joint tightness. The mean approximation in (76) implies $\|v\|_{1}=(x-\ell)^{+}$ under every joint limit. Moreover, $\mathbb{E}(1-X_{N})^{+}\leq\mathbb{E}I_{N}/N=\beta/N$, so every limit has $x\geq 1$.

*Averaging the fallback arrival rate.* We identify the evolution of a stationary profile on a fixed physical-time interval $[0,T]$. The exact deficit identities are

$$\mathcal{L}V_{\ell}=\beta-I-Z_{\ell+1}+\lambda\mathbf{1}_{\{V_{\ell}=0\}},\qquad\lambda\mathbf{1}_{\{V_{\ell}=0\}}-Z_{\ell+1}=I-\beta+\mathcal{L}V_{\ell}.$$

Let $\mathcal{M}_{V,\ell}$ be the compensated martingale for $V_{\ell}$; its predictable quadratic variation is at most $2Nt$. Integrating (79) gives

$$B_{N}(t):=\int_{0}^{t}\{\rho\mathbf{1}_{\{V_{\ell}(s)=0\}}-v_{1}^{N}(s)\}\,\mathrm{d}s=\frac{V_{\ell}(t)-V_{\ell}(0)-\mathcal{M}_{V,\ell}(t)}{N}+\frac{1}{N}\int_{0}^{t}(I(s)-\beta)\,\mathrm{d}s.$$

The first difference vanishes uniformly in probability by (77). The normalized martingale has expected squared maximum at most $8T/N$, and the expected absolute value of the integrated drift is at most $2\beta T/N$. Consequently $\sup_{t\leq T}|B_{N}(t)|\to 0$ in probability.

For each fixed $k\geq 1$, the occupancy equation is

$$v_{k}^{N}(t)=v_{k}^{N}(0)+\int_{0}^{t}\Bigl[\rho\mathbf{1}_{\{V_{\ell}(s)=0\}}\{F(v_{k-1}^{N}(s))-F(v_{k}^{N}(s))\}-v_{k}^{N}(s)+v_{k+1}^{N}(s)\Bigr]\,\mathrm{d}s+\mathcal{M}_{k}^{N}(t).$$

Here $\mathcal{M}_{k}^{N}$ is the compensated martingale for $v_{k}^{N}$, and $\mathbb{E}\langle\mathcal{M}_{k}^{N}\rangle(T)\leq 2T/N$. The convention $v_{0}^{N}=1$ makes the equation exact at $k=1$, because the arrival term is active only when every queue has at least $\ell$ jobs. Let $b_{k}^{N}(t)=F(v_{k-1}^{N}(t))-F(v_{k}^{N}(t))$. Its total variation on $[0,T]$ has expectation at most $4LT$, since a coordinate jumps by $1/N$ and the total event rate is at most $2N$. Integration by parts yields

$$\sup_{t\leq T}\left|\int_{0}^{t}b_{k}^{N}(s)\{\rho\mathbf{1}_{\{V_{\ell}(s)=0\}}-v_{1}^{N}(s)\}\,\mathrm{d}s\right|\leq\sup_{t\leq T}|B_{N}(t)|\{1+\operatorname{TV}_{[0,T]}(b_{k}^{N})\}\xrightarrow{\mathbb{P}}0.$$

We may therefore replace $\rho\mathbf{1}_{\{V_{\ell}=0\}}$ by $v_{1}^{N}$ in each integrated profile equation, with an error that vanishes uniformly in probability on $[0,T]$.

*Convergence to the profile flow.* The tail control also holds uniformly on $[0,T]$. Only arrivals can increase $H_{m}$, and their expected rate is at most $\lambda\mathbb{E}[Z_{m}/N]$ by (1). Consequently,

$$\mathbb{E}\sup_{0\leq t\leq T}\frac{H_{m}(t)}{N}\leq\mathbb{E}\frac{H_{m}}{N}+\rho T\mathbb{E}\frac{Z_{m}}{N}\leq\mathbb{E}\frac{H_{m}}{N}+\frac{CT}{m}.$$

Here $mZ_{m}\leq S$ and the uniform first population moment justify the last inequality. The bounded drifts and vanishing martingale maxima give tightness of every finite coordinate projection, with continuous limits. Equation (80) makes $\sup_{t\leq T}\sum_{k>m}v_{k}^{N}(t)$ uniformly small in probability as $m\to\infty$. Approximation by these finite projections therefore gives tightness in $D([0,T],\ell^{1})$, with continuous limit paths. Every limiting profile follows (40), while (75) makes the limiting population constant. The initial mean is $(x-\ell)^{+}$ by (76), and Theorem 7 preserves this mean.

*Stationary concentration.* Stationarity of the finite systems makes the limiting joint law invariant under $(x,v)\mapsto(x,S_{t}v)$, as in Benaïm and Le Boudec [5, Theorem 1]. We apply invariance to the bounded continuous function

$$(x,v)\longmapsto\min\{1,\|v-q^{F}((x-\ell)^{+})\|_{1}\}.$$

Theorem 7 makes its value along the limiting flow tend to zero, because $\|v\|_{1}=(x-\ell)^{+}$. Dominated convergence therefore proves (78). ∎

### C.3 Stationary laws under idle priority

We now take $\ell=1$, so $v^{N}=u^{N}$ and $V_{1}=I$.

###### Lemma 14 (Ordinary occupancy tails).

For each fixed $R<\infty$,

$$\sup_{N}\mathbb{E}[(P_{2}/N)\mathbf{1}_{\{X\leq R\}}]<\infty.$$

Moreover,

$$\lim_{m\to\infty}\limsup_{N\to\infty}\mathbb{E}[H_{m}/N]=0.$$

###### Proof.

Proposition 2 gives (29) under Assumption 1. On $Z_{2}\leq(1-d_{R})N$, the factor $N-Z_{2}$ is at least $d_{R}N$. On the complementary event with $X\leq R$, one has $P_{2}\leq W^{2}\leq S^{2}\leq R^{2}N^{2}$. Thus (81) follows from (29) and Lemma 12 with $\ell=1$.

For $m\geq 2$, the pointwise bounds $H_{m}\leq P_{2}/(m-1)$ and $H_{m}\leq S$ imply

$$\mathbb{E}[H_{m}/N]\leq\frac{C_{R}}{m-1}+\mathbb{E}[X\mathbf{1}_{\{X>R\}}]\leq\frac{C_{R}}{m-1}+\frac{C}{R},$$

where the final inequality uses the uniform second population moment in Proposition 2. We take the limit superior as $N\to\infty$, then let $m\to\infty$ and finally $R\to\infty$ to obtain (82). ∎

###### Proof of Proposition 7.

Lemma 14 gives the tail bound in (76). Since $H_{1}=W$, (70) gives

$$\mathbb{E}\left|\frac{H_{1}}{N}-(X_{N}-1)^{+}\right|\leq\frac{\mathbb{E}I}{N}=\frac{\beta}{N}\longrightarrow 0,$$

which verifies its mean approximation. Lemma 8, with physical-time clock $c_{N}=1$, and the common NDS moments give

$$\mathbb{E}\sup_{0\leq t\leq T}\frac{I_{N}(t)(I_{N}(t)+1)}{2N}\longrightarrow 0.$$

In particular, $\sup_{t\leq T}I_{N}(t)/N\to 0$ in probability, so (77) holds. Lemma 13 therefore places every ordinary joint limit on $u=q^{F}(x-1)$.

Since $a_{F}(y)=q_{1}^{F}(y)$, Lemma 11 gives

$$|a_{F}(y)-a_{F}(v)|\leq\|q^{F}(y)-q^{F}(v)\|_{1}=|y-v|,\qquad y,v\geq 0.$$

Thus $A(x)=a_{F}(x-1)$ is positive and one-Lipschitz on $(1,\infty)$, as required by Assumption 2. Ordinary profile concentration, tested against continuous cutoffs equal to one on a compact $K\subset(1,\infty)$, gives

$$\mathbb{E}\bigl[|a_{N}-A(X_{N})|\mathbf{1}_{\{X_{N}\in K\}}\bigr]\longrightarrow 0.$$

Together with (82), Proposition 3 proves Assumption 2. Theorem 1 now gives $(X_{N},I_{N})\Rightarrow(X_{F},I)$, where $\mathbb{E}[I\mid X_{F}]=g_{F}(X_{F})$, and uniform integrability of $(I_{N})$.

The ordinary profile laws are tight in $\mathbb{R}\times\ell^{1}$, and every subsequential limit of $(X_{N},u^{N},I_{N})$ has $u=q^{F}(x-1)$ and the joint population–idleness law just identified. Thus

$$(X_{N},u^{N},I_{N})\Rightarrow\bigl(X_{F},q^{F}(X_{F}-1),I\bigr),$$

which also proves the ordinary joint convergence. Uniform integrability of $I_{N}$ yields (71) first for bounded continuous $h$. The bound $\sup_{N}\mathbb{E}[I_{N}X_{N}^{2}]<\infty$ in Proposition 2 then allows a population cutoff to be removed and gives the stated convergence for continuous $h$ of at most linear growth in $x$. ∎

## Appendix D Occupancy estimates uniform over priority thresholds

Throughout this appendix, $\lambda_{N}=N-\beta$ with fixed $\beta>0$ and the routing rule satisfies Assumption 1. We first establish estimates at any threshold where arrivals have exact priority for shorter queues. Their constants are independent of the threshold, so the same argument applies to one-job priority, fixed higher thresholds, and growing thresholds.

For an integer $j\geq 2$ at which exact priority holds, write

$$V=V_{j},\qquad H=H_{j},\qquad P=P_{2,j},\qquad Z=Z_{j+1},\qquad\Omega=\min(V,H).$$

Thus $V>0$ implies that every arrival joins a queue shorter than $j$. Here $\Omega$ measures the coexistence of missing jobs below $j$ and excess jobs above it. Since $S=jN-V+H$, we have $H=(S-jN)^{+}+\Omega$, so bounding $\Omega$ controls the error in recovering $H$ from $S$.

###### Lemma 15 (Uniform estimates at exact-priority thresholds).

For all sufficiently large $N$, the following bounds hold simultaneously at every exact-priority threshold $j\geq 2$, with a constant $C_{\beta}$ independent of $j$, $N$, and the routing policy:

$$\mathbb{E}[P\mathbf{1}_{\{V>0\}}]\leq 2\mathbb{E}H\leq C_{\beta}N,\qquad\mathbb{E}\Omega\leq C_{\beta}N^{2/3},\qquad\mathbb{E}[(I+1)\Omega]\leq C_{\beta}N^{5/6}.$$

###### Proof.

While $V>0$, arrivals do not change $H$ or $P$. Applying the generator to $P_{3,j}-H_{j}$, as in the proof of Theorem 5, and using exact priority below $j$ gives

$$B+(1-\lambda/N)\mathbb{E}[P\mathbf{1}_{\{V=0\}}]\leq\mathbb{E}H+(\lambda/N)\mathbb{E}[H\mathbf{1}_{\{V=0\}}]\leq 2\mathbb{E}H,\qquad B=\mathbb{E}[P\mathbf{1}_{\{V>0\}}].$$

Since $H\leq W$, Proposition 2 gives $B\leq C_{\beta}N$ uniformly in $j$.

*Ordinary overlap.* We control the deficit when many queues extend above the priority threshold. Choose an integer $K<N$ with $d_{K}=K-\beta\geq 1$, and put

$$\mathcal{A}_{K}=\{Z\geq K\},\qquad\rho_{K}=\frac{N-K}{N-\beta}.$$

The upward rate of $V$ is $N-I-Z$, and its downward rate while positive is $\lambda$. Moreover, $Z$ can increase only at $V=0$, and such an increase leaves $V$ equal to zero. Applying stationarity to $\mathbf{1}_{\{V\geq v,Z\geq K\}}$ for $v\geq 1$ therefore gives

$$\lambda\mathbb{P}(V=v,\mathcal{A}_{K})\leq(N-K)\mathbb{P}(V=v-1,\mathcal{A}_{K}).$$

Entries into $\mathcal{A}_{K}$ occur at $V=0$ and contribute zero, whereas exits contribute nonpositively. Summing over higher levels and iterating yields

$$\mathbb{P}(V\geq v,\mathcal{A}_{K})\leq\rho_{K}^{v}\mathbb{P}(\mathcal{A}_{K}),\qquad v\geq 0.$$

Summation of the tails then gives

$$\mathbb{E}[V\mathbf{1}_{\mathcal{A}_{K}}]\leq\frac{\rho_{K}}{1-\rho_{K}}\mathbb{P}(\mathcal{A}_{K}),\qquad\mathbb{E}[V^{2}\mathbf{1}_{\mathcal{A}_{K}}]\leq\frac{\rho_{K}(1+\rho_{K})}{(1-\rho_{K})^{2}}\mathbb{P}(\mathcal{A}_{K}).$$

On $Z<K$, we use $H^{2}\leq KP$ and $\Omega=0$ on $V=0$. On $\mathcal{A}_{K}$, we use $\Omega\leq V$. Then

$$\frac{\mathbb{E}\Omega}{N}\leq\frac{\sqrt{KB}}{N}+\frac{1}{K-\beta}\leq C_{\beta}\sqrt{K/N}+\frac{1}{K-\beta}.$$

Taking $K=\lceil N^{1/3}\rceil$ proves the ordinary overlap estimate.

*Idleness-weighted overlap.* For the weighted bound, we again take an arbitrary integer $K<N$ with $K-\beta\geq 1$. Let $D=\{V>\lambda/2\}$, $m=\lfloor\lambda/2\rfloor+1$, and $e_{K}=e^{-d_{K}/2}$. Because $1-\rho_{K}=d_{K}/\lambda$, the same geometric tail gives

$$\mathbb{E}[V\mathbf{1}_{D\cap\mathcal{A}_{K}}]\leq\left(m-1+\frac{1}{1-\rho_{K}}\right)\rho_{K}^{m}\mathbb{P}(\mathcal{A}_{K})\leq 2Ne_{K}\mathbb{P}(\mathcal{A}_{K}).$$

The geometric tail makes this bound uniform in $j$. For $j\geq 2$, $M_{1}\leq V$. Applying the stationary generator identity to $I(I+1)\mathbf{1}_{\mathcal{A}_{K}}$ and $I(I+1)(I+2)\mathbf{1}_{\mathcal{A}_{K}}$ gives

$$\lambda\mathbb{E}[I\mathbf{1}_{\mathcal{A}_{K}}]\leq\mathbb{E}[V(I+1)\mathbf{1}_{\mathcal{A}_{K}}],\qquad\lambda\mathbb{E}[I(I+1)\mathbf{1}_{\mathcal{A}_{K}}]\leq\mathbb{E}[VI(I+1)\mathbf{1}_{\mathcal{A}_{K}}]+2\mathbb{E}[V(I+1)\mathbf{1}_{\mathcal{A}_{K}}].$$

There are no positive entry terms because $I=0$ whenever $Z$ increases. Splitting the first inequality over $D$ and its complement, and using $I\leq N$, gives

$$\frac{\lambda}{2}\mathbb{E}[I\mathbf{1}_{\mathcal{A}_{K}}]\leq\mathbb{E}[V\mathbf{1}_{\mathcal{A}_{K}}]+N\mathbb{E}[V\mathbf{1}_{D\cap\mathcal{A}_{K}}].$$

Equations (83) and (84), with $\lambda\geq N/2$, then give

$$\mathbb{E}[I\mathbf{1}_{\mathcal{A}_{K}}]\leq(2/d_{K}+8Ne_{K})\mathbb{P}(\mathcal{A}_{K}).$$

For $J_{K}=\mathbb{E}[I(I+1)\mathbf{1}_{\mathcal{A}_{K}}]$, the second inequality gives

$$J_{K}\leq 2\mathbb{E}[I\mathbf{1}_{\mathcal{A}_{K}}]+\frac{4}{\lambda}\mathbb{E}[V\mathbf{1}_{\mathcal{A}_{K}}]+\frac{8N^{3}+8N^{2}}{\lambda}e_{K}\mathbb{P}(\mathcal{A}_{K}).$$

Combining (85) with the deficit bound (83) gives

$$\mathbb{E}[I^{2}\mathbf{1}_{\mathcal{A}_{K}}]\leq(8/d_{K}+48N^{2}e_{K})\mathbb{P}(\mathcal{A}_{K}).$$

On $Z<K$, the weighted contribution, divided by $N$, is bounded by

$$\frac{1}{N}\sqrt{\mathbb{E}(I+1)^{2}}\sqrt{KB}\leq C_{\beta}N^{-1/4}\sqrt{K}.$$

When $K$ grows as any fixed positive power of $N$, (83) and (86) give

$$\frac{1}{N}\mathbb{E}[(I+1)V\mathbf{1}_{\mathcal{A}_{K}}]\leq\frac{1}{N}\left\{\mathbb{E}[V\mathbf{1}_{\mathcal{A}_{K}}]+\sqrt{\mathbb{E}[I^{2}\mathbf{1}_{\mathcal{A}_{K}}]\mathbb{E}[V^{2}\mathbf{1}_{\mathcal{A}_{K}}]}\right\}\leq C_{\beta}/K.$$

Taking $K=\lceil N^{1/6}\rceil$ proves the weighted overlap estimate. ∎

At threshold $j=2$, identity (39) converts the overlap bound into the weighted one-job approximation used to verify Assumption 2 in Section 4.2.

###### Proposition 8 (Weighted one-job approximation).

Uniformly over the one-job priority class,

$$\mathbb{E}\left[(I+1)\left|\frac{M_{1}}{N}-(2-X)^{+}\right|\right]=O_{\beta}(N^{-1/6}).$$

###### Proof.

We multiply the absolute-value bound from (39) by $(I+1)/N$. Lemma 15 bounds the overlap term by $C_{\beta}N^{-1/6}$, and Proposition 2 bounds the remaining term by $2\mathbb{E}[I(I+1)]/N=O_{\beta}(N^{-1/2})$. ∎

## Appendix E Process limits and interchange of limits

For NDS and the super-Halfin–Whitt regime, we prove stationary process convergence and martingale approximations whose errors remain small under the initial laws in (15). Proposition 9 gives the general transfer argument and the resulting interchange of limits. For an observation map $\phi_{N}$ and time scale $c_{N}>0$, put $Y_{N}(t)=\phi_{N}(Q^{N}(c_{N}t))$ and write

$$\mathcal{L}_{N}f(q)=c_{N}\mathcal{L}(f\circ\phi_{N})(q).$$

This operator applies the full queueing generator to a test function of the observation and is evaluated at the full state $q$. With limiting generator $\mathcal{A}$ and test class $\mathcal{D}$, the common martingale approximation is

$$f(Y_{N}(t))-f(Y_{N}(0))-\int_{0}^{t}\mathcal{A}f(Y_{N}(s))\,\mathrm{d}s=M_{N}^{f}(t)+R_{N}^{f}(t),\qquad\mathbb{E}_{\Pi_{N}}\sup_{t\leq T}|R_{N}^{f}(t)|\longrightarrow 0,$$

where $M_{N}^{f}$ is an integrable martingale relative to the full finite-system filtration under the stationary initial law $\Pi_{N}$, and the bound on the expected supremum is required for every $f\in\mathcal{D}$ and every finite $T$. For the queueing verifications, the tests are smooth and compactly supported in the limiting state space, with smooth extensions to the ambient Euclidean space.

### E.1 Well-posedness and ergodicity of the NDS diffusion

Let $A:(1,\infty)\to(0,1]$ be locally Lipschitz and satisfy (4), put $g=(1-A)/A$, and let $P_{t}^{g}$ denote the transition semigroup of

$$\mathrm{d}X(t)=\sqrt{2}\,\mathrm{d}B(t)+\{g(X(t))-\beta\}\,\mathrm{d}t,\qquad X(t)>1.$$

Write $\pi_{g,\beta}(\mathrm{d}x)=p_{g,\beta}(x)\,\mathrm{d}x$. The diffusion has generator $\mathcal{A}f=f^{\prime\prime}+(g-\beta)f^{\prime}$ on $\mathcal{D}=C_{c}^{\infty}((1,\infty))$.

###### Lemma 16 (Well-posedness and ergodicity).

For every initial probability law $\nu$ on $(1,\infty)$, this SDE has a unique nonexplosive solution, its $(\mathcal{A},\mathcal{D})$ martingale problem is well posed, and

$$\|\nu P_{t}^{g}-\pi_{g,\beta}\|_{\mathrm{TV}}\longrightarrow 0\qquad\text{as }t\to\infty.$$

If $\nu\leq C\pi_{g,\beta}$ for a finite constant $C$, the convergence also holds in Wasserstein distance of every finite order $p\geq 1$.

###### Proof.

The positivity and local Lipschitz continuity of $A$ make $g=(1-A)/A$ locally Lipschitz on $(1,\infty)$. Local strong existence and pathwise uniqueness follow.

The scale density is proportional to

$$s^{\prime}(x)=\exp\left\{\beta x-\int_{2}^{x}g(u)\,\mathrm{d}u\right\}.$$

The bounds in (5) show that $s^{\prime}(1+y)$ is of order $1/y$ as $y\downarrow 0$. At infinity, $s^{\prime}(x)$ is bounded below by a positive constant times $e^{\beta x}/(x-1)$. Thus the scale integrals diverge at $x=1$ and at infinity. The speed density, proportional to $1/s^{\prime}$, is integrable, is of order $x-1$ near one, and has an exponential upper tail. The scale function maps $(1,\infty)$ onto $\mathbb{R}$, and the speed measure has finite mass. The boundary classification and recurrence theorems therefore show that the diffusion does not reach $x=1$ in finite time and is nonexplosive and positive recurrent, with invariant probability $\pi_{g,\beta}$ [19, Theorems 23.12 and 23.15]. Local Lipschitz continuity also gives uniqueness for the stopped martingale problem on every compact subinterval, by its equivalence with the stopped SDE [13, Chapters 4 and 5]. The boundary and nonexplosion conclusions allow these stopped problems to exhaust the full time interval, proving well-posedness. Regular positive recurrent diffusions converge in total variation to their invariant probability from every initial law [19, Lemma 23.17]. If $\nu\leq C\pi_{g,\beta}$, invariance gives $\nu P_{t}^{g}\leq C\pi_{g,\beta}$ for every $t$. The invariant density has moments of every order, so the $p$th moments of this dominated family are uniformly integrable for every finite $p\geq 1$, and total-variation convergence implies Wasserstein-$p$ convergence. ∎

### E.2 Stationary process convergence in NDS

We work under stationary initialization and Assumptions 1 and 2, with $\Delta_{N}=\beta>0$. We establish convergence of $\widehat{X}_{N}$ to the diffusion (13) and verify the martingale approximation (87).

#### Localization and path convergence.

The exact population decomposition is

$$\widehat{X}_{N}(t)=\widehat{X}_{N}(0)+\widehat{M}_{N}(t)+\int_{0}^{t}(I_{N}(Ns)-\beta)\,\mathrm{d}s,\qquad\langle\widehat{M}_{N}\rangle(t)=\int_{0}^{t}\left(2-\frac{\beta+I_{N}(Ns)}{N}\right)\,\mathrm{d}s.$$

The jumps of $\widehat{M}_{N}$ have size $1/N$. Stationarity and $\mathbb{E}I=\beta$ give convergence of its predictable quadratic variation to $2t$, uniformly in probability on bounded intervals.

Assumption 2 permits the use of Lemma 9 with the same coefficient $A$ and conditional mean idleness $g=(1-A)/A$ that identify the stationary population law. We first identify the paths on compact population intervals and then use boundary inaccessibility to remove the localization.

For $m\geq 3$, put $D_{m}=(1+1/m,m)$ and $E_{m}=(1+1/(2m),2m)$, so $\overline{D}_{m}\subset E_{m}$. We localize the drift on the larger interval $E_{m}$ and test departures from the inner interval $D_{m}$. Let $\tau_{N}^{(m)}$ be the first exit of $\widehat{X}_{N}$ from $E_{m}$, and choose $h\in C_{c}^{1}((1,\infty))$ equal to one on $\overline{E}_{m}$. Stopping the common averaging estimate gives

$$R_{N}^{(m)}(t)=\int_{0}^{t\wedge\tau_{N}^{(m)}}\{I_{N}(Ns)-g(\widehat{X}_{N}(s))\}\,\mathrm{d}s,\qquad\mathbb{E}\sup_{t\leq T}|R_{N}^{(m)}(t)|\longrightarrow 0.$$

Write $b=g-\beta$, and extend its restriction to $\overline{E}_{m}$ to a bounded globally Lipschitz function $b^{(m)}$ by composing $b$ with projection onto $\overline{E}_{m}$. Let $\widetilde{X}_{N}^{(m)}$ be the unique solution of

$$\widetilde{X}_{N}^{(m)}(t)=\widehat{X}_{N}(0)+\widehat{M}_{N}(t)+\int_{0}^{t}b^{(m)}(\widetilde{X}_{N}^{(m)}(s))\,\mathrm{d}s+R_{N}^{(m)}(t).$$

Equation (88) and Gronwall’s inequality give $\widetilde{X}_{N}^{(m)}=\widehat{X}_{N}$ through $\tau_{N}^{(m)}$, including the exit jump. Applying the martingale functional central limit theorem jointly with the time-zero variable in the full queueing filtration [34, Theorem 2.1], and using Theorem 1, gives $(\widehat{X}_{N}(0),\widehat{M}_{N})\Rightarrow(X(0),\sqrt{2}B)$, where $X(0)$ has law $\pi_{g,\beta}$ and $B$ is independent of $X(0)$. Continuous dependence of the integral equation on its forcing path, together with (89), therefore gives $\widetilde{X}_{N}^{(m)}\Rightarrow\widetilde{X}^{(m)}$, where $\mathrm{d}\widetilde{X}^{(m)}=\sqrt{2}\,\mathrm{d}B+b^{(m)}(\widetilde{X}^{(m)})\,\mathrm{d}t$ and $\widetilde{X}^{(m)}(0)=X(0)$.

We couple $\widetilde{X}^{(m)}$ with the diffusion $X$ in (13) using this same initial state and Brownian motion. Pathwise uniqueness makes them agree until leaving $E_{m}$. The path event

$$\mathcal{H}_{m}=\left\{z:\inf_{t\leq T}z(t)\leq 1+1/m\text{ or }\sup_{t\leq T}z(t)\geq m\right\}$$

is closed in the Skorokhod topology and occurs for an original path if and only if it occurs for its auxiliary path, because $\overline{D}_{m}\subset E_{m}$. Portmanteau’s theorem consequently gives

$$\limsup_{N\to\infty}\mathbb{P}\{\widehat{X}_{N}\in\mathcal{H}_{m}\}\leq\mathbb{P}\{X\in\mathcal{H}_{m}\}.$$

The right-hand side tends to zero as $m\to\infty$, because Lemma 16 gives continuous paths that remain in $(1,\infty)$ throughout $[0,T]$. The probability that either original path differs from its auxiliary path on $[0,T]$ is bounded by its probability of $\mathcal{H}_{m}$, so convergence together proves the asserted global path convergence. Finally, every prelimit process is stationary, so its limiting diffusion is stationary as well.

#### Martingale approximation.

Here $\phi_{N}(q)=S(q)/N$ and $c_{N}=N$. For $f\in C_{c}^{3}((1,\infty))$, the limiting generator is

$$\mathcal{A}f(x)=f^{\prime\prime}(x)+\{g(x)-\beta\}f^{\prime}(x).$$

Both $f$ and $\mathcal{A}f$ extend by zero to bounded continuous functions on $\mathbb{R}$. Taylor expansion of the exact population generator leaves the averaging term

$$\int_{0}^{t}f^{\prime}(\widehat{X}_{N}(s))\{I_{N}(Ns)-g(\widehat{X}_{N}(s))\}\,\mathrm{d}s.$$

Lemma 9, with $h=f^{\prime}$, makes its maximum converge to zero in $L^{1}$. The error in the diffusion coefficient and the third-order Taylor remainder have vanishing $L^{1}$ integrals by Proposition 2. The Dynkin martingale of $f(S_{N}/N)$ is a martingale for the full queueing filtration, so (87) follows.

### E.3 Stationary process convergence in the super-Halfin–Whitt regime

Under Assumption 1 and (9), we establish convergence of the stationary processes $\widehat{Y}_{N}$ to the diffusion (14) and verify the martingale approximation (87). Write $\Delta=\Delta_{N}$ and $c_{N}=N/\Delta^{2}$. In the calculations below, $I(t)$, $Z_{k}(t)$, and $H_{2}(t)$ denote queue statistics at physical time $c_{N}t$.

#### Accumulated idleness and path tightness.

We define the accumulated idleness drift by

$$A_{N}(t)=\int_{0}^{t}\frac{I(s)}{\Delta_{N}}\,\mathrm{d}s.$$

The exact population equation is

$$\widehat{Y}_{N}(t)=\widehat{Y}_{N}(0)+M_{N}(t)+A_{N}(t)-t,$$

where $M_{N}$ has jumps of size $\Delta/N$ and predictable quadratic variation

$$\langle M_{N}\rangle(t)=\int_{0}^{t}\left\{2-\frac{\Delta}{N}-\frac{I(s)}{N}\right\}\,\mathrm{d}s.$$

Its predictable quadratic variation converges uniformly in probability on bounded intervals to $2t$. The martingale functional central limit theorem gives $M_{N}\Rightarrow\sqrt{2}B$, jointly with the initial state; the limiting Brownian motion is independent of that state [34, Theorem 2.1].

We use the quadratic idleness estimate to identify the limiting accumulated idleness. By the moment bounds in Appendix A.4, Lemma 8 applies to

$$J_{N}(t)=\frac{\Delta_{N}^{2}}{2N^{2}}I(t)(I(t)+1)$$

and yields

$$\mathbb{E}\sup_{t\leq T}J_{N}(t)\longrightarrow 0,\qquad\mathbb{E}\sup_{t\leq T}\left|\int_{0}^{t}\frac{I(s)Z_{2}(s)}{N}\,\mathrm{d}s-t\right|\longrightarrow 0.$$

For the second assertion we also used $\mathbb{E}Z_{2}/N=O(\Delta_{N}^{-1})$. Equation (50), Proposition 2, and (43) show that the integrated difference between $IZ_{2}/N$ and $I\widehat{Y}_{N}/\Delta_{N}$ vanishes in $L^{1}$. Consequently

$$\mathbb{E}\sup_{t\leq T}\left|\int_{0}^{t}\widehat{Y}_{N}(s)\,\mathrm{d}A_{N}(s)-t\right|\longrightarrow 0.$$

We also control idleness accumulated near zero, where the population factor in (92) is small. Recall the stationary idleness-weighted probability measure $\theta_{N}$ from Section 3.2. For every fixed $\eta>0$, (48) and stationarity give

$$\limsup_{N\to\infty}\mathbb{E}\int_{0}^{T}\mathbf{1}_{\{\widehat{Y}_{N}(s)\leq\eta\}}\,\mathrm{d}A_{N}(s)\leq T(1-e^{-\eta}).$$

Also, $\widehat{Y}_{N}\geq-\Delta I/N$ implies

$$\mathbb{E}\int_{0}^{T}(\widehat{Y}_{N}(s))^{-}\,\mathrm{d}A_{N}(s)\leq\frac{T}{N}\mathbb{E}I_{N}^{2}\longrightarrow 0.$$

Put $C_{N}(t)=\int_{0}^{t}\widehat{Y}_{N}(s)\,\mathrm{d}A_{N}(s)$ and $e_{N}=\sup_{t\leq T}|C_{N}(t)-t|$. For $0\leq s\leq t\leq T$, positivity of $\mathrm{d}A_{N}$ gives

$$A_{N}(t)-A_{N}(s)\leq\int_{0}^{T}\mathbf{1}_{\{\widehat{Y}_{N}(u)\leq\eta\}}\,\mathrm{d}A_{N}(u)+\frac{1}{\eta}\left\{t-s+2e_{N}+\int_{0}^{T}(\widehat{Y}_{N}(u))^{-}\,\mathrm{d}A_{N}(u)\right\}.$$

Equations (92) and (93) prove the uniform modulus-of-continuity criterion by first letting $N\to\infty$, then $t-s\downarrow 0$, and finally $\eta\downarrow 0$. Since $\mathbb{E}A_{N}(T)=T$, the processes $A_{N}$ are $C$-tight. Equation (90) then makes $\widehat{Y}_{N}$ $C$-tight as well.

#### Identification of the limiting diffusion.

Consider a joint subsequential limit $(Y,A,M)$. The martingale identities pass to the joint limiting filtration, so $M=\sqrt{2}B$ remains Brownian in that filtration. Since $A_{N}$ is nondecreasing and all limiting paths are continuous, convergence of the Stieltjes integrals in (92) gives

$$Y(t)=Y(0)+\sqrt{2}B(t)+A(t)-t,\qquad\int_{0}^{t}Y(s)\,\mathrm{d}A(s)=t.$$

Moreover, $\widehat{Y}_{N}\geq-\sqrt{2J_{N}}$ and (91) imply $Y\geq 0$. Stationary convergence gives $\operatorname{Law}(Y(0))=\pi_{\mathrm{shw}}$, so $Y(0)>0$ almost surely. On each compact subinterval of $(0,\infty)$, the measure identity $Y\,\mathrm{d}A=\mathrm{d}t$ implies $\mathrm{d}A=\mathrm{d}t/Y$, and the stopped process solves (14). This is the diffusion of Lemma 16 with $g(x)=1/(x-1)$, $\beta=1$, and the translation $X=1+Y$. Local uniqueness and the fact that this diffusion stays in $(0,\infty)$ for all finite times identify the full process as the compact intervals expand. This proves stationary process convergence.

#### Martingale approximation.

Put $\phi_{N}(q)=\Delta_{N}(S(q)-N)/N$ and $\delta_{N}=\Delta_{N}/N$. The joint $C$-tightness just proved and (92) give

$$\sup_{t\leq T}|C_{N}(t)-t|\longrightarrow 0\quad\text{in probability}.$$

Also,

$$\operatorname{TV}_{[0,T]}(C_{N})\leq\sup_{t\leq T}|\widehat{Y}_{N}(t)|A_{N}(T)$$

is tight. For $f\in C_{c}^{3}((0,\infty))$, extend $f$ by zero and put $k(y)=f^{\prime}(y)/y$, again extended by zero near and below zero. This is a bounded continuous function, and $yk(y)=f^{\prime}(y)$ for all $y\in\mathbb{R}$. Consequently

$$\sup_{t\leq T}\left|\int_{0}^{t}f^{\prime}(\widehat{Y}_{N}(s))\,\mathrm{d}A_{N}(s)-\int_{0}^{t}\frac{f^{\prime}(\widehat{Y}_{N}(s))}{\widehat{Y}_{N}(s)}\,\mathrm{d}s\right|=\sup_{t\leq T}\left|\int_{0}^{t}k(\widehat{Y}_{N}(s))\,\mathrm{d}\{C_{N}(s)-s\}\right|\longrightarrow 0$$

in probability. Here the quotient is zero off the support of $f^{\prime}$. We approximate $k(\widehat{Y}_{N})$ by its values on a deterministic mesh. For a fixed mesh, the step-function integrals vanish uniformly because $C_{N}$ converges uniformly to the identity. The approximation error is bounded by the modulus of continuity of $k(\widehat{Y}_{N})$ on that mesh times $\operatorname{TV}(C_{N})+T$. $C$-tightness and the preceding variation bound make this error vanish as the mesh decreases.

Applying the full queueing generator to the population test gives

$$\mathcal{L}_{N}f(q)=f^{\prime\prime}(y)+\left(\frac{I(q)}{\Delta}-1\right)f^{\prime}(y)+e_{N}^{f}(q),\qquad y=\phi_{N}(q),$$

where

$$\mathbb{E}_{\Pi_{N}}\int_{0}^{T}|e_{N}^{f}(Q^{N}(c_{N}s))|\,\mathrm{d}s\leq C_{f}T\frac{\Delta+\mathbb{E}_{\Pi_{N}}I}{N}\longrightarrow 0.$$

The third-order Taylor error is absorbed in this bound. Thus (94) makes the remainder against

$$\mathcal{A}f(y)=f^{\prime\prime}(y)+(1/y-1)f^{\prime}(y)$$

converge uniformly to zero in probability. To obtain the bound on the expected supremum in (87), we establish uniform integrability of the remainder maxima. Because $f$ is compactly supported in $(0,\infty)$, both $f$ and $\mathcal{A}f$ are bounded. The Dynkin decomposition therefore reduces this to an $L^{2}$ bound for the test-function martingale maxima. Let $M_{N}^{f}$ be the corresponding full-filtration Dynkin martingale. Each population jump has size $\delta_{N}$, and the original total jump rate affecting population is at most $2N$. On the accelerated clock $N/\Delta^{2}$,

$$\langle M_{N}^{f}\rangle(T)\leq 2T\|f^{\prime}\|_{\infty}^{2}.$$

Doob’s inequality bounds its maximum uniformly in $L^{2}$. Uniform integrability then strengthens the remainder convergence to (87).

### E.4 Transfer to initial laws dominated by stationarity

The following proposition formulates the transfer argument for observations of a general Markov process. Let $Z_{N}$ be a Markov process with invariant law $\Pi_{N}$, let $c_{N}>0$, and define the scaled observation $Y_{N}(t)=\phi_{N}(Z_{N}(c_{N}t))\in\mathbb{R}^{d}$. Write $\mu_{N}=\Pi_{N}\circ\phi_{N}^{-1}$. All initial laws below use the same transition kernels after time zero. Let $(\mathcal{A},\mathcal{D})$ be a well-posed martingale problem on a state space $E\subseteq\mathbb{R}^{d}$ whose solutions have continuous paths. For every $f\in\mathcal{D}$, assume that $f$ and $\mathcal{A}f$ have bounded continuous extensions to $\mathbb{R}^{d}$, used in the prelimit expressions.

We use (87) with integrable martingales for the full filtration of $Z_{N}$ on the scaled clock under $\Pi_{N}$ and require its remainder bound for every finite $T$. Consider any sequence of initial laws satisfying

$$\zeta_{N}\leq C\Pi_{N},\qquad\zeta_{N}\circ\phi_{N}^{-1}\Rightarrow\nu,$$

with a constant $C$ independent of $N$. For Wasserstein convergence of order $p\geq 1$, we also use the moment condition

$$\lim_{R\to\infty}\sup_{N}\int_{\{\|y\|>R\}}\|y\|^{p}\,\mu_{N}(\mathrm{d}y)=0.$$

###### Proposition 9 (Transfer of process limits and interchange).

Suppose $\mu_{N}\Rightarrow\mu$, (87) holds for every $f\in\mathcal{D}$, and, under $\Pi_{N}$, the processes $Y_{N}$ are tight on every finite time interval, with all subsequential limits continuous and $E$-valued. Then $\mu$ is invariant, and under $\zeta_{N}$ the processes $Y_{N}$ converge to the solution of $(\mathcal{A},\mathcal{D})$ started from $\nu$.

If additionally each finite system converges in total variation to $\Pi_{N}$, the limiting process converges in total variation to $\mu$ from every initial law dominated by a finite multiple of $\mu$, and (95) holds for some $p\geq 1$, then fixed-time convergence and both iterated limits hold in Wasserstein distance of order $p$:

$$\lim_{N\to\infty}\lim_{t\to\infty}\operatorname{Law}_{\zeta_{N}}(Y_{N}(t))=\mu=\lim_{t\to\infty}\lim_{N\to\infty}\operatorname{Law}_{\zeta_{N}}(Y_{N}(t)).$$

In particular, for $p=1$, the corresponding coordinate means have the same iterated limits.

###### Proof.

Let $P_{s}^{N}$ be the transition semigroup of the full prelimit process $Z_{N}$ in its original time, and let $P_{t}$ be the transition semigroup of the limiting process. On every finite time interval, the full path law under $\zeta_{N}$ is bounded by $C$ times the full path law under $\Pi_{N}$. Indeed, its Radon–Nikodym derivative is the initial-state density $\mathrm{d}\zeta_{N}/\mathrm{d}\Pi_{N}$ evaluated at $Z_{N}(0)$. Consequently tightness transfers, and every subsequential observation-path limit under $\zeta_{N}$ is dominated by $C$ times a corresponding stationary path limit. It therefore has continuous paths in $E$. The same inequality transfers the remainder estimate in (87). Because the change of measure is measurable at time zero, $M_{N}^{f}$ remains an integrable martingale under $\zeta_{N}$.

Fix $0\leq t_{1}<\cdots<t_{k}\leq s<t$ and a bounded continuous $H:\mathbb{R}^{dk}\to\mathbb{R}$. We multiply the increment of (87) from $s$ to $t$ by $H(Y_{N}(t_{1}),\ldots,Y_{N}(t_{k}))$ and take expectations under $\zeta_{N}$. The martingale term has expectation zero, and the absolute remainder is at most

$$2C\|H\|_{\infty}\,\mathbb{E}_{\Pi_{N}}\sup_{u\leq t}|R_{N}^{f}(u)|\longrightarrow 0.$$

Along a convergent subsequence, continuity of the limiting paths and bounded continuity of $f$ and $\mathcal{A}f$ permit passage to the limit in the remaining terms. The limiting process solves the $(\mathcal{A},\mathcal{D})$-martingale problem with initial law $\nu$. Well-posedness identifies its law and proves process convergence; this is the usual martingale-problem identification argument [13, Chapter 4]. We apply the same reasoning with $\zeta_{N}=\Pi_{N}$. Stationarity passes to the process limit, so $\mu$ is invariant.

Invariance of $\Pi_{N}$ gives $\zeta_{N}P_{s}^{N}\leq C\Pi_{N}$ for every original time $s$. Thus (95) makes the $p$th powers of the scaled norms uniformly integrable over both $N$ and time under $\zeta_{N}$. Weak convergence at each fixed time consequently strengthens to Wasserstein-$p$ convergence. For fixed $N$, total-variation convergence to $\Pi_{N}$ and domination give Wasserstein-$p$ convergence of the observed laws to $\mu_{N}$. The same uniform-integrability condition also gives $\mu_{N}\to\mu$ in Wasserstein distance of order $p$.

Passing the initial domination inequality to the limit gives $\nu\leq C\mu$. Invariance of $\mu$ then gives $\nu P_{t}\leq C\mu$ for every limiting-process time $t$. The probability $\mu$ has a finite $p$th moment by (95). Therefore the limiting process’s total-variation convergence, together with this domination, gives Wasserstein-$p$ convergence to $\mu$. These four convergences prove (96). ∎

## Appendix F Stationary profiles under JSQ and threshold priority

The threshold estimates in Appendix D determine the coordinates controlled by exact priority. For a fixed threshold and fallback function $F$, attraction of the profile flow in Theorem 7 identifies the remaining coordinates. These profiles complete the customer-delay arguments in Section 4.6.

###### Proof of Proposition 6.

Write $\Omega_{j}=\min(V_{j},H_{j})$, so $S=jN-V_{j}+H_{j}$ gives $H_{j}=N(X-j)^{+}+\Omega_{j}$. At every threshold $j\geq 2$ where exact priority holds, Lemma 15 gives

$$\frac{\mathbb{E}\Omega_{j}}{N}\leq C_{\beta}N^{-1/3}.$$

The same bound holds at $j=1$ because $\Omega_{1}\leq I$ and $\mathbb{E}I=\beta$. The constant $C_{\beta}$ in (97) is independent of the threshold and the fallback rule.

*JSQ.* JSQ has the required priority at every fixed $j$. Equation (97) gives $H_{j}/N-(X_{N}-j)^{+}\to 0$ in $L^{1}$. Since $Z_{m+1}=H_{m}-H_{m+1}$, this identifies each coordinate in (17). It also gives

$$\limsup_{N\to\infty}\mathbb{E}[H_{j}/N]=\mathbb{E}(X_{*}-j)^{+}\longrightarrow 0\quad(j\to\infty),$$

using the first-moment convergence of $X_{N}$. Thus the contribution of high levels to the profile mean vanishes, proving the JSQ conclusion in $\ell^{1}$.

*Fixed-threshold priority.* Put $\ell=r+1$, $V=V_{\ell}$, $H=H_{\ell}$, and $P=P_{2,\ell}$. Equation (97) applies at every $j\leq\ell$. It identifies the first $r$ profile coordinates and gives

$$\frac{\min(V,H)}{N}\longrightarrow 0,\qquad\frac{V}{N}-(\ell-X_{N})^{+}\longrightarrow 0,\qquad\frac{H}{N}-(X_{N}-\ell)^{+}\longrightarrow 0\quad\text{in }L^{1}.$$

We next control the tails of the upper profile so that its total mass is preserved in the limit. Lemma 15 gives $B=\mathbb{E}[P\mathbf{1}_{\{V>0\}}]=O(N)$. The variables $V$ and $P$ never change at the same jump, and while $V>0$ the drift of $P$ is $-2H+Z_{\ell+1}$. Stationarity of $VP$ gives

$$\mathbb{E}[(N-I-Z_{\ell+1})P]=\lambda B+\mathbb{E}[V(2H-Z_{\ell+1})].$$

Using $I\leq N\mathbf{1}_{\{V>0\}}$, $V\leq\ell N$, and $\mathbb{E}H=O(N)$ yields

$$\mathbb{E}[(N-Z_{\ell+1})P]\leq(\lambda+N)B+2\ell N\mathbb{E}H=O(N^{2}).$$

The threshold rule satisfies the cutoff conditions of Lemma 12 with $\ell=r+1$. Using (99) and $P\leq S^{2}$, the localization argument in the proof of Lemma 14 applies at this cutoff and gives

$$\mathbb{E}[(P/N)\mathbf{1}_{\{X_{N}\leq R\}}]\leq C_{R}.$$

Here $C_{R}$ may depend on the fixed threshold $r$ and fallback function $F$. For $m>\ell$, the bounds $H_{m}\leq P/(m-\ell)$ and $H_{m}\leq S$, together with the common second population moment, give

$$\mathbb{E}[H_{m}/N]\leq\frac{C_{R}}{m-\ell}+\frac{C}{R}.$$

We take the limit superior as $N\to\infty$, then let $m\to\infty$ and finally $R\to\infty$ to obtain ordinary profile-tail tightness.

Let $v_{k}^{N}=Z_{\ell+k,N}/N$ for $k\geq 1$ and set $v_{0}^{N}=1$. To apply Lemma 13, we also verify that the normalized deficit $V/N$ changes negligibly on fixed physical-time intervals. The process $V/N$ is $C$-tight on fixed physical-time intervals: $0\leq V/N\leq\ell$, its jumps are $1/N$, its drift is bounded, and its martingale has predictable quadratic variation at most $2t/N$. By stationarity, (98), and the frozen-population estimate (75), every subsequential limit is the constant path $(\ell-X_{*})^{+}$, jointly with the limiting population $X_{*}$. Consequently,

$$\sup_{t\leq T}\frac{|V(t)-V(0)|}{N}\longrightarrow 0\quad\text{in probability},$$

which verifies (77). The ordinary tail bound above and the mean relation (98) verify (76). Lemma 13 now identifies every limiting upper profile as $q^{F}((X_{*}-\ell)^{+})$. Together with the first $r$ coordinates and the population limit under one-job priority from Example 1, this proves (18) and the joint $\ell^{1}$ convergence. ∎
