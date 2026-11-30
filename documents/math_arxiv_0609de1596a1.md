---
url: https://arxiv.org/abs/2611.01892v1
published: 2026-11-01T13:35:55+00:00
source: arxiv
domain: math
license: CC-BY-SA-4.0
---

# Reduction of the integro-differential equation to an ordinary differential equation in ruin models with investment in a risky asset

We study ruin models with the surplus invested in a risky asset and Erlang-distributed claims: non-life insurance, annuity payments and the mixed model. Assuming that the integro-differential equation for the survival probability has a classical twice continuously differentiable solution, we prove that this solution satisfies a linear ordinary differential equation. We construct explicit annihilating operators and write the coefficients of the reduced equation in closed form through binomial coefficients (for the mixed model with equal shape parameters). A converse criterion is obtained: a bounded solution of the reduced equation satisfies the integro-differential equation if and only if the residual vanishes at zero initial capital together with its derivatives of order below that of the annihilator. The exponent of the power branch at infinity is determined by the parameters of the risky asset alone and does not depend on the shape parameter. For the mixed model we classify the fundamental set of solutions: the exponentially growing modes are excluded by boundedness. The connection coefficient of the power branch is nonzero by a known power-law lower bound for the ruin probability, and in the annuity model by the reduced equation and the boundary condition at zero. Hence the ruin probability has power-law asymptotics with a positive constant for all shape parameters and all positive exponents, and a complete asymptotic expansion up to a multiplicative constant in all three models. For non-life insurance with Erlang claims of order two the expansion coefficients are computed by an explicit recurrence.

## 1 Introduction

The analytical study of the ruin probability $\Psi(u)$ of an insurance company that invests its surplus in a risky asset relies on the integro-differential equation (IDE) for the survival function $\Phi=1-\Psi$. The power of this approach depends on the possibility of eliminating the nonlocal term and obtaining an ordinary differential equation (ODE). For exponentially distributed jumps such a reduction is known: in one-sided models it yields a third-order equation for $\Phi$ (of second order for $\Phi^{\prime}$) [7, 13, 30], and in the two-sided model, one of fourth order [17]. In this paper we carry this reduction through for an arbitrary Erlang distribution $\Gamma(k,\theta)$ and three types of risk process. For an arbitrary $k$ the IDE implies the ODE. The criterion in terms of the residual of the IDE at zero covers the converse inclusion (Proposition 1). For bounded solutions of the ODE it reduces to at most $k$ conditions in the non-life insurance model, holds automatically in the annuity model, and requires at most $k_{2}$ conditions in the mixed model (Remark 3).

Interest in models with investments is due to the fact that they make the tail of the ruin probability heavier: in contrast to the light tail of the classical Cramér–Lundberg model, here $\Psi$ acquires a power tail $\Psi(u)\sim Cu^{-\beta}$ with exponent $\beta=2a/\sigma^{2}-1$, which is determined solely by the drift and the volatility of the asset and does not depend on the claim distribution, provided that it has a finite moment of order $\beta$ (for heavier claim tails the asymptotics are determined by the claims themselves, see (29, Theorem 1)). Discovered by Paulsen [24] and studied in detail in [7, 18], this effect is investigated within two complementary approaches. The probabilistic approach uses the Kesten–Goldie implicit renewal theory for the tails of solutions of affine stochastic recursions [4, 10, 19] and its applications to insurance with investments [6, 14, 15, 16, 25, 26]: it computes the exponent $\beta$ and, under the Cramér-type condition on the logarithm of the price of the risky asset and moment conditions on $P$ (both are satisfied for geometric Brownian motion and Erlang-distributed jumps), the exact asymptotics $\Psi(u)\sim Cu^{-\beta}$, $C>0$, for jumps of both signs [3, 22, 25], while for a general Lévy return process only two-sided estimates of order $u^{-\beta}$ are known [14]. The analytical approach, to which this paper belongs, treats $\Phi$ as a solution of the IDE [7, 11, 17, 30] and aims at exact and explicit results. For jump densities of both signs with a rational Laplace transform (an Erlang distribution is among them), Antipov [1] eliminated the integral term by a differential operator in the variable $u$ and obtained an ODE of order $2n+2$ with quadratic coefficients in $u$. Then, applying the Laplace transform and a Tauberian theorem, he derived the asymptotics $\Psi(u)\sim Cu^{-\beta}$, $C>0$, for $\beta\in(0,1)$.

The analytical approach requires smoothness of the survival function: without it, writing the integro-differential equation in the classical sense is unjustified. Existence of a classical $C^{2}$-smooth solution under proportional investment was established by Promyslov for the annuity model (life insurance) [27] under $\mathbb{E}[\xi]<\infty$, and for non-life insurance [29] under the minimal moment condition $\mathbb{E}[\xi^{\varepsilon}]<\infty$ and continuity of the distribution function. This strengthens the result of Grandits [11] on the Sobolev regularity $W^{2,1}_{\mathrm{loc}}$ of the solution and the result [2] on $C^{2}$-smoothness under $\mathbb{E}[\xi^{\beta}]<\infty$. Both papers [27, 29] also obtain the asymptotics $\Psi(u)\sim Cu^{-\beta}$, $C>0$ (for non-life insurance, under $\mathbb{E}[\xi^{\beta}]<\infty$). An alternative approach through viscosity solutions is developed in [28]. For exponentially distributed jumps the problem is carried through to an exact solution in terms of doubly confluent Heun functions in [30].

Kabanov and Pukhlyakov [17] proved $C^{2}$-smoothness and carried out such a reduction for a model with investments and two-sided exponentially distributed jumps combining life and non-life insurance, arriving at a linear fourth-order equation. The first reduction of the IDE to an ODE for Erlang-distributed jumps appeared in the diploma thesis of I. V. Krechin, for annuity payments (see [20]). In this paper, for the sake of completeness, we provide a revised version of Krechin’s reduction for this case. For one-sided models with exponentially distributed jumps, an analogous reduction is contained in [7] (non-life insurance) and [13] (annuity payments), and its detailed exposition with an exact solution through the doubly confluent Heun equation is given in [30]. The method rests on a differential operator with constant coefficients that annihilates the integral term: for exponentially distributed one-sided jumps it is of first order (of second order in the two-sided case), which leads to a third-order (respectively fourth-order) equation whose asymptotics recovers the exponent $\beta=2a/\sigma^{2}-1$. The possibility of such annihilation for all distributions with a rational Laplace transform (Erlang, mixtures of exponentials, phase-type distributions) dates back to the work of Gerber and Shiu [8, 9] and was noted in [30]. In full generality it was implemented by Antipov [1]: for $k_{1}=k_{2}$ his equation (6) coincides with the operator form (25) of model (C) (for arbitrary $\theta_{1},\theta_{2}$), and the reductions of one-sided models and the case $k_{1}\neq k_{2}$ follow from the same construction. The contribution of this paper with respect to [1] is as follows: closed binomial formulas for the coefficients for one-sided models with an arbitrary $k$ (for the mixed model with $k_{1}=k_{2}$ they are an explicit specialization of equation (6) of [1] to the Erlang family), the operator form for $k_{1}\neq k_{2}$, an asymptotic analysis by Thomé series for all $\beta>0$ (without the restriction $\beta<1$) with a complete expansion for non-life insurance, a converse criterion, and an analysis of the singular point $u=0$.

The passage to the Erlang distribution $\Gamma(k,\theta)$ with an arbitrary $k\geq 1$ does not reduce to replacing one density with another and creates two new difficulties. First, the annihilating operator is of order $k$, so the order of the resulting equation grows together with $k$. Second, because of the investments the coefficients of the equation depend on the capital and contain the terms $u^{2}\Phi^{\prime\prime}$ and $u\Phi^{\prime}$, so that an iterated application of an operator of order $k$ via the Leibniz rule produces a large number of cross terms, so a closed form of the coefficients requires exact recurrence identities for the derivatives of the integral operator.

The main results of the paper are as follows.

- (i) We construct annihilating differential operators $\mathcal{N}$ and $\widetilde{\mathcal{N}}$ of order $k$ with constant coefficients that reduce the integro-differential equation to a linear ordinary differential equation of order $k+2$ for one-sided models and $k_{1}+k_{2}+2$ for the mixed one.

- (ii) We write all coefficients of the reduced equations explicitly in closed form in terms of binomial coefficients and the parameters of the model (for the mixed model, in expanded form for $k_{1}=k_{2}$ and through the composition of operators in the general case), which makes the equations suitable for numerical and qualitative analysis for an arbitrary $k$.

- (iii) By the method of formal expansions near the irregular singular point $u=\infty$ (Thomé series) we prove that the exponent of the power branch does not depend on the shape parameter $k$ and coincides with the exponential case, $\beta=2a/\sigma^{2}-1$. The nonvanishing of the connection coefficient of this branch follows from the power-law lower bound for the ruin probability (17, Proposition 4.1) (in the annuity model, from the ODE and the condition $\Phi(0+)=0$), so that $\Psi(u)\sim C_{k}u^{-\beta}$ with $C_{k}>0$ for all $k$ and all $\beta>0$ (Proposition 4). For one-sided models this gives a different proof of the asymptotic part of the known results [14, 27, 29]. For the mixed model the asymptotics $\Psi(u)\sim Cu^{-\beta}$, $C>0$, are known from the probabilistic approach [3, 22, 25], while analytically it was obtained for $k_{1}=k_{2}=1$ [17] and for $\beta\in(0,1)$, $c\neq 0$ [1]. The new elements are an analytical proof for all $k_{1},k_{2}$, $\beta>0$, $c\in\mathbb{R}$ (apart from smoothness and the condition $\Phi(\infty)=1$, only the above lower bound is taken from probabilistic results) and a description of the solution space of the ODE. In all three models we obtain a complete asymptotic expansion up to a multiplicative constant $C_{k}$ (for non-life insurance it is known for $k=1$ from [30], and for $k=2$ we give its coefficients by an explicit recurrence). For $k=1$ this agrees with [7, 30] (in the annuity model, with [13]).

- (iv) We obtain a converse criterion: a bounded solution of the reduced ODE satisfies the original IDE if and only if the residual of the IDE vanishes as $u\to 0+$ together with derivatives up to order $K-1$, where $K$ is the order of the annihilator (Proposition 1). The number of effective conditions is at most $k$ in model (A), zero in model (B), and at most $k_{2}$ in model (C) (Remark 3). For $k=1$ in model (A) this is the known relation $c\Phi^{\prime}(0+)=\alpha\Phi(0+)$ [30].

We conclude that the tail exponent is stable under deformation of the jump-shape within the Erlang family: it is fixed by the parameters of the risky asset $(a,\sigma)$.

The paper is organized as follows. In Sect. 2 we describe the model and write out integro-differential equations for the survival function. In Sect. 3 we introduce annihilating operators and establish the combinatorial identities underlying them. In Sect. 4 we prove reduction theorems for all three models. In Sect. 5 we analyze formal solutions at the irregular singular point $u=\infty$ and prove the realization of the power tail. Section 6 contains the test cases $k=1$ and $k=2$, and Sect. 7 concludes with a discussion and open questions.

## 2 The model and assumptions

All random objects are defined on a stochastic basis $(\Omega,\mathcal{F},\mathbb{F},\mathbb{P})$ with a filtration $\mathbb{F}=(\mathcal{F}_{t})_{t\geq 0}$ satisfying the usual conditions. It carries the following mutually independent objects: a standard $\mathbb{F}$-adapted Wiener process $W=(W_{t})$, a Poisson process $N=(N_{t})$ with intensity $\alpha>0$ and jump times $0<T_{1}<T_{2}<\dots$, and an i.i.d. sequence $(\xi_{i})_{i\geq 1}$ of positive random variables. In the mixed model we also have two independent Poisson processes $N^{(1)}$, $N^{(2)}$ with intensities $\alpha_{1},\alpha_{2}>0$ (if $\alpha_{1}=0$ or $\alpha_{2}=0$ with the corresponding sign of $c$, the model degenerates into (A) or (B)) and two sequences of jumps $\xi^{(1)}$, $\xi^{(2)}$.

The price of the risky asset $S$ is a geometric Brownian motion

$$dS_{t}=S_{t}(a\,dt+\sigma\,dW_{t}),\qquad S_{0}>0,$$

with parameters $a\in\mathbb{R}$, $\sigma>0$. The return of the asset is described by the process $dR_{t}=dS_{t}/S_{t}=a\,dt+\sigma\,dW_{t}$ The surplus of a company investing the whole reserve in $S$ satisfies the stochastic equation

$$X_{t}=u+\int_{0}^{t}X_{s}\,dR_{s}+P_{t},\qquad X_{0}=u\geq 0,$$

where $P=(P_{t})$ is a risk process independent of $R$. The time of ruin is $\tau^{u}:=\inf\{t\geq 0\colon X_{t}^{u}\leq 0\}$, the survival function is $\Phi(u):=\mathbb{P}(\tau^{u}=\infty)$, and the ruin probability is $\Psi(u):=1-\Phi(u)$.

The risk process is one of the following three kinds.

(A) Non-life insurance:

$$P_{t}=ct-\sum_{i=1}^{N_{t}}\xi_{i},\qquad c>0.$$

(B) Annuity payments:

$$P_{t}=ct+\sum_{i=1}^{N_{t}}\xi_{i},\qquad c<0.$$

(C) The mixed model:

$$P_{t}=ct+\sum_{i=1}^{N_{t}^{(1)}}\xi_{i}^{(1)}-\sum_{i=1}^{N_{t}^{(2)}}\xi_{i}^{(2)},\qquad c\in\mathbb{R},$$

where $\xi_{i}^{(j)}\sim\Gamma(k_{j},\theta_{j})$, $j=1,2$, and the two sequences are mutually independent.

We impose the following assumptions.

- (*non-degeneracy*) $a-\frac{1}{2}\sigma^{2}>0$, equivalently $\beta:=2a/\sigma^{2}-1>0$.

- (*smoothness*) $\Phi\in C^{2}((0,\infty))$.

  Existence of a classical solution for models (A) and (B) follows from independent results on non-life and annuity models: (29, Theorem 1) (under $\mathbb{E}[\xi^{\varepsilon}]<\infty$ and continuity of the distribution function) and (27, Theorem 1) (under $\mathbb{E}[\xi]<\infty$). For the Erlang distribution both conditions hold.

  For the mixed model (C), the smoothness of the survival function follows from (17, Theorem 5.1), and the validity of the IDE in the classical sense from (17, Proposition 6.1). The conditions on the jump densities and their derivatives are satisfied for the Erlang distribution. Indeed, the density

  $$f_{k}(x)=\frac{x^{k-1}e^{-x/\theta}}{\theta^{k}(k-1)!},\qquad x\geq 0,$$

  and its derivatives $f_{k}^{\prime}$, $f_{k}^{\prime\prime}$ are of the form “a polynomial in $x$ multiplied by $e^{-x/\theta}$”, and therefore belong to $L^{1}(\mathbb{R}_{+})$ for any $k\in\mathbb{N}$. The regularity is then bootstrapped within the paper itself, without circularity. By Lemma 2, the highest derivative $J_{k}^{(k)}$ is expressed through the convolutions themselves $J_{0}=\Phi,\dots,J_{k}$ rather than through the derivatives of $\Phi$. Hence $\mathcal{J}_{k}\Phi,\mathcal{I}_{k}\Phi\in C^{k+r}$ whenever $\Phi\in C^{r}$, and in particular $\mathcal{J}_{k}\Phi,\mathcal{I}_{k}\Phi\in C^{k+2}$. On any compact subset of $(0,\infty)$, where $\frac{1}{2}\sigma^{2}u^{2}$ is bounded away from zero, the IDE of model (A) gives $\Phi^{\prime\prime}=\bigl(\alpha\Phi-\alpha\mathcal{J}_{k}\Phi-(au+c)\Phi^{\prime}\bigr)/(\frac{1}{2}\sigma^{2}u^{2})\in C^{1}$, whence $\Phi\in C^{3}$. Repeating, we obtain $\Phi\in C^{\infty}((0,\infty))$ (in model (B) similarly with $\mathcal{I}_{k}\Phi$ and in model (C) with $\mathcal{I}_{k_{1}}\Phi$ and $\mathcal{J}_{k_{2}}\Phi$, and the boundedness of $\Phi$ guarantees the convergence of the integrals). The argument is local (smoothness is a local property), and therefore does not depend on the growth of the coefficients at infinity. It justifies the $k$-fold differentiation of the equations in Sect. 4. Furthermore, the coefficients of the reduced ODEs of Sect. 4 are analytic and the leading coefficient does not vanish on $(0,\infty)$, and therefore $\Phi$ is real-analytic on $(0,\infty)$. Smoothness under more general conditions weakening $f^{\prime},f^{\prime\prime}\in L^{1}$ (for distributions with a less regular density, for example) is the subject of a separate study and is not used in this paper.

- (*non-degeneracy of the risk process*) the process $P$ is not an increasing process. In model (A) this holds automatically ($\alpha>0$, downward jumps), in model (B) because $c<0$, and in model (C) because $\alpha_{2}>0$ (downward jumps). With unbounded (Erlang-distributed) downward jumps we have $\Psi(u)>0$ for all $u$. The case $\Psi\equiv 0$ is possible only for an increasing $P$, cf. [17].

In what follows we use the following properties of the physical survival function.

- (i) $\Phi$ is nondecreasing: under a common noise $X^{u^{\prime}}_{t}-X^{u}_{t}=(u^{\prime}-u)\,\mathcal{E}_{t}>0$ for $u^{\prime}>u$, where $\mathcal{E}_{t}=\exp\bigl((a-\frac{1}{2}\sigma^{2})t+\sigma W_{t}\bigr)$. Hence $\tau^{u^{\prime}}\geq\tau^{u}$, and in particular $G:=\Phi^{\prime}\geq 0$.

- (ii) $\Phi(\infty)=1$ under (A1): in models (A), (B) this is part of Theorem 1 in [29] and [27], and in model (C) of Lemma 2.1 in [17] (in the printed statement of that lemma the condition on the moment of order $\beta^{\prime}\in(0,\beta\wedge 1)$ of the downward claim size reads “$<1$”, while only its finiteness is used in the proof). If the monetary unit is rescaled, $u,c,\xi\mapsto\lambda u,\lambda c,\lambda\xi$, the condition holds for a small $\lambda$, and the property $\Phi(\infty)=1$ is invariant: $\Phi_{\lambda}(\lambda u)=\Phi(u)$.

- (iii) $\Phi(0+)\in(0,1)$ in model (A) (29, Theorem 1), and $\Phi(0+)=0$ in model (B) (27, Theorem 1). In model (C), $\Phi(0+)=0$ for $c<0$: before the first jump, $X_{t}=\mathcal{E}_{t}\bigl(u+c\int_{0}^{t}\mathcal{E}_{s}^{-1}ds\bigr)$ reaches zero in time of order $u/|c|$, while the probability of an upward jump before that moment tends to zero as $u\to 0$ (the argument of (27, Lemma 3) carries over verbatim). For $c\geq 0$ we have $\Phi(0+)>0$ (Proposition 5, Remark 7).

- (iv) In model (C) with $c\neq 0$ the derivatives $\Phi^{\prime}$, $\Phi^{\prime\prime}$ are bounded on $(0,\infty)$ (17, Theorem 5.1) (the statement of that theorem contains no proviso about $c$, but the boundedness in the proof is obtained precisely for $c\neq 0$, and for $c=0$ it is in general false, see Remark 7). For $c\neq 0$ it also follows from the local structure of solutions: Proposition 5 with the asymptotic existence theorem at zero, and Lemma 6 at infinity. For $c=0$ they are only locally bounded on $(0,\infty)$, and as $u\to 0+$, $\Phi^{\prime}=O(1+u^{\nu_{+}-1}|\ln u|)$ and $\Phi^{\prime\prime}=O(1+u^{\nu_{+}-2}|\ln u|)$ with the exponent $\nu_{+}>0$ from Remark 7, which may be smaller than $1$ (the logarithmic factor is needed only for an integer $\nu_{+}$).

Under assumptions (A1)–(A3) the function $\Phi$ satisfies the following IDEs (the derivation is standard, based on the generator of the process, see [17, 29]).

Model (A): the boundary conditions $\Phi(z)=0$ for $z<0$ and $\Phi(\infty)=1$, and

$$\frac{1}{2}\sigma^{2}u^{2}\Phi^{\prime\prime}(u)+(au+c)\Phi^{\prime}(u)+\alpha\!\int_{0}^{u}\!\Phi(u-y)f_{k}(y)\,dy-\alpha\Phi(u)=0,\quad u>0.$$

Model (B): the boundary conditions $\Phi(0)=0$ and $\Phi(\infty)=1$, and

$$\frac{1}{2}\sigma^{2}u^{2}\Phi^{\prime\prime}(u)+(au+c)\Phi^{\prime}(u)+\alpha\!\int_{0}^{\infty}\!\bigl(\Phi(u+y)-\Phi(u)\bigr)f_{k}(y)\,dy=0.$$

Model (C): the boundary conditions $\Phi(z)=0$ for $z<0$ and $\Phi(\infty)=1$, the behavior at zero being determined by the sign of the drift (for $c>0$ survival from $u=0$ is possible, as in model (A), while for $c<0$ the drift takes the capital from zero into the negative region and $\Phi(0+)=0$, as in (B)), and

$$\frac{1}{2}\sigma^{2}u^{2}\Phi^{\prime\prime}(u)+(au+c)\Phi^{\prime}(u)+\alpha_{1}\!\int_{0}^{\infty}\!\bigl(\Phi(u+y)-\Phi(u)\bigr)f_{k_{1}}^{(1)}(y)\,dy\\ +\alpha_{2}\!\int_{0}^{u}\!\Phi(u-y)f_{k_{2}}^{(2)}(y)\,dy-\alpha_{2}\Phi(u)=0.$$

## 3 Annihilating operators and basic identities

We introduce the second-order differential operator

$$\mathcal{L}\Phi(u):=\frac{1}{2}\sigma^{2}u^{2}\Phi^{\prime\prime}(u)+(au+c)\Phi^{\prime}(u).$$

For the Erlang density (4) we define two integral operators:

$$\displaystyle\mathcal{J}_{k}\Phi(u) \displaystyle:=\frac{1}{\theta^{k}(k-1)!}\int_{0}^{u}\Phi(u-y)y^{k-1}e^{-y/\theta}\,dy$$

$$\displaystyle\phantom{:}=\frac{e^{-u/\theta}}{\theta^{k}(k-1)!}\int_{0}^{u}\Phi(z)(u-z)^{k-1}e^{z/\theta}\,dz,$$

$$\displaystyle\mathcal{I}_{k}\Phi(u) \displaystyle:=\frac{1}{\theta^{k}(k-1)!}\int_{0}^{\infty}\Phi(u+y)y^{k-1}e^{-y/\theta}\,dy$$

$$\displaystyle\phantom{:}=\frac{e^{u/\theta}}{\theta^{k}(k-1)!}\int_{u}^{\infty}\Phi(z)(z-u)^{k-1}e^{-z/\theta}\,dz.$$

Notation: $J_{k}(u):=\mathcal{J}_{k}\Phi(u)$ and $I_{k}(u):=\mathcal{I}_{k}\Phi(u)$, with the convention $J_{0}:=\Phi$, $I_{0}:=\Phi$.

The annihilating differential operators of order $k$ with constant coefficients are

$$\mathcal{N}(f):=\sum_{n=0}^{k}\binom{k}{n}\theta^{n}f^{(n)},\qquad\widetilde{\mathcal{N}}(f):=\sum_{n=0}^{k}(-1)^{n}\binom{k}{n}\theta^{n}f^{(n)}.$$

In symbolic form, $\mathcal{N}=(I+\theta D)^{k}$ and $\widetilde{\mathcal{N}}=(I-\theta D)^{k}$, where $D=d/du$. In this notation the IDEs (5)–(7) take the compact form

$$\text{(A):} \displaystyle\mathcal{L}\Phi+\alpha J_{k}-\alpha\Phi=0,$$

$$\text{(B):} \displaystyle\mathcal{L}\Phi+\alpha I_{k}-\alpha\Phi=0,$$

$$\text{(C):} \displaystyle\mathcal{L}\Phi+\alpha_{1}I_{k_{1}}+\alpha_{2}J_{k_{2}}-(\alpha_{1}+\alpha_{2})\Phi=0.$$

###### Lemma 1

For $u>0$ and $k\geq 1$:

$$J_{k}^{\prime}(u)=\frac{J_{k-1}(u)-J_{k}(u)}{\theta},\qquad I_{k}^{\prime}(u)=\frac{I_{k}(u)-I_{k-1}(u)}{\theta},$$

with the convention $J_{0}=I_{0}=\Phi$.

###### Proof

We write $J_{k}$ in the equivalent representation

$$J_{k}(u)=\frac{e^{-u/\theta}}{\theta^{k}(k-1)!}\Lambda_{k}(u),\quad\text{where}\quad\Lambda_{k}(u)=\int_{0}^{u}\Phi(z)(u-z)^{k-1}e^{z/\theta}\,dz.$$

Differentiating, we get

$$\Lambda_{k}^{\prime}(u)=\Phi(u)(u-u)^{k-1}e^{u/\theta}+(k-1)\!\int_{0}^{u}\Phi(z)(u-z)^{k-2}e^{z/\theta}\,dz.$$

For $k\geq 2$ the boundary term $\Phi(u)(u-u)^{k-1}e^{u/\theta}$ vanishes, and the remaining integral equals $(k-1)\theta^{k-1}(k-2)!\,e^{u/\theta}J_{k-1}(u)$. The case $k=1$ is treated separately (bypassing the ambiguity $0^{0}$): then $\Lambda_{1}(u)=\int_{0}^{u}\Phi(z)e^{z/\theta}\,dz$ and $\Lambda_{1}^{\prime}(u)=\Phi(u)e^{u/\theta}$ directly. In both cases

$$J_{k}^{\prime}(u)=-\frac{1}{\theta}J_{k}(u)+\frac{e^{-u/\theta}}{\theta^{k}(k-1)!}\Lambda_{k}^{\prime}(u)=\frac{1}{\theta}(J_{k-1}-J_{k}),$$

with the convention $J_{0}=\Phi$.

For $I_{k}$, by (10), we write

$$I_{k}(u)=\frac{e^{u/\theta}}{\theta^{k}(k-1)!}\mathcal{M}_{k}(u),$$

where

$$\mathcal{M}_{k}(u)=\int_{u}^{\infty}\Phi(z)(z-u)^{k-1}e^{-z/\theta}\,dz.$$

The integral converges because $\Phi$ is bounded, and the differentiation under the integral sign is legitimate. For $k\geq 2$ the boundary term vanishes and

$$\displaystyle\mathcal{M}_{k}^{\prime}(u) \displaystyle=-(k-1)\int_{u}^{\infty}\Phi(z)(z-u)^{k-2}e^{-z/\theta}\,dz$$

$$\displaystyle=-(k-1)\theta^{k-1}(k-2)!\,e^{-u/\theta}I_{k-1}(u),$$

while for $k=1$, $\mathcal{M}_{1}^{\prime}(u)=-\Phi(u)e^{-u/\theta}$. In both cases

$$I_{k}^{\prime}=\frac{1}{\theta}I_{k}+\frac{e^{u/\theta}}{\theta^{k}(k-1)!}\mathcal{M}_{k}^{\prime}=\frac{1}{\theta}(I_{k}-I_{k-1}).$$

∎

###### Lemma 2

For $0\leq n\leq k$:

$$J_{k}^{(n)}=\theta^{-n}\sum_{m=0}^{n}(-1)^{n+m}\binom{n}{m}J_{k-m},$$

$$I_{k}^{(n)}=\theta^{-n}\sum_{m=0}^{n}(-1)^{m}\binom{n}{m}I_{k-m}.$$

###### Proof

Induction on $n$. The base $n=1$ is the content of Lemma 1, rewritten as $J_{k}^{\prime}=\theta^{-1}\sum_{m=0}^{1}(-1)^{1+m}\binom{1}{m}J_{k-m}$ and similarly for $I_{k}$.

*Induction step for $J_{k}$.* Differentiating the assumed formula for $n-1$ and applying Lemma 1 to each $J_{k-m}$, we obtain

$$J_{k}^{(n)}=\theta^{-n}\sum_{m=0}^{n-1}(-1)^{n-1+m}\binom{n-1}{m}(J_{k-m-1}-J_{k-m}).$$

We split the sum into two:

$$J_{k}^{(n)}=\theta^{-n}\Bigl[\sum_{m=0}^{n-1}(-1)^{n-1+m}\binom{n-1}{m}J_{k-m-1}-\sum_{m=0}^{n-1}(-1)^{n-1+m}\binom{n-1}{m}J_{k-m}\Bigr].$$

In the first sum we change the index $m+1\mapsto m$. Both sums then contain $J_{k-m}$ with the factors $(-1)^{n+m}\binom{n-1}{m-1}$ and $(-1)^{n+m}\binom{n-1}{m}$, and the Pascal identity $\binom{n-1}{m-1}+\binom{n-1}{m}=\binom{n}{m}$ for $1\leq m\leq n-1$ (the extreme terms $m=0$ and $m=n$ enter once each, with $\binom{n}{0}=\binom{n}{n}=1$) yields (16). For $I_{k}$ the proof is analogous with the replacement of signs: $(-1)^{n+m}\mapsto(-1)^{m}$. ∎

###### Remark 1

Below, we apply the operator $\mathcal{N}=(I+\theta D)^{k}$ (and its mirror $(I-\theta D)^{k}$) to functions of class $C^{k}$ on the half-line. To formal series at the irregular singular point $u=\infty$ (Thomé series, Sect. 5) we apply it termwise, and nowhere below do we use the convergence of these series as an established fact.

###### Lemma 3

For all $k\geq 1$:

$$\mathcal{N}J_{k}=\Phi,\qquad\widetilde{\mathcal{N}}I_{k}=\Phi.$$

###### Proof

By Lemma 1 we have $\theta J_{k}^{\prime}+J_{k}=J_{k-1}$, that is, $(I+\theta D)J_{k}=J_{k-1}$ for all $k\geq 1$ (with the convention $J_{0}=\Phi$). Since $\mathcal{N}=(I+\theta D)^{k}$, telescoping gives

$$\mathcal{N}J_{k}=(I+\theta D)^{k}J_{k}=(I+\theta D)^{k-1}J_{k-1}=\dots=(I+\theta D)^{0}J_{0}=\Phi.$$

Similarly, from $I_{k}^{\prime}=(I_{k}-I_{k-1})/\theta$ we obtain $(I-\theta D)I_{k}=I_{k-1}$, whence $\widetilde{\mathcal{N}}I_{k}=(I-\theta D)^{k}I_{k}=I_{0}=\Phi$.

The same follows by substituting (16) directly into $\mathcal{N}J_{k}=\sum_{n=0}^{k}\binom{k}{n}\theta^{n}J_{k}^{(n)}$ (Lemma 2 applies up to $n=k$, and the term $m=k$ in (16) at $n=k$ is exactly $J_{0}=\Phi$, so that no $J_{-1}$ is required):

$$\displaystyle\mathcal{N}J_{k} \displaystyle=\sum_{m=0}^{k}J_{k-m}\sum_{n=m}^{k}(-1)^{n+m}\binom{k}{n}\binom{n}{m}$$

$$\displaystyle=\sum_{m=0}^{k}J_{k-m}\binom{k}{m}\sum_{j=0}^{k-m}(-1)^{j}\binom{k-m}{j}=\sum_{m=0}^{k}J_{k-m}\binom{k}{m}\delta_{m,k}=\Phi,$$

where we used the identity $\binom{k}{n}\binom{n}{m}=\binom{k}{m}\binom{k-m}{n-m}$ and $(1-1)^{k-m}=\delta_{m,k}$. For $\widetilde{\mathcal{N}}I_{k}$ the factor $(-1)^{n}$ of $\widetilde{\mathcal{N}}$ together with the factor $(-1)^{m}$ of (17) gives the same sign $(-1)^{n+m}$, and the computation repeats verbatim. ∎

###### Lemma 4

The operators $\mathcal{N}_{k,\theta}$ and $\widetilde{\mathcal{N}}_{k^{\prime},\theta^{\prime}}$ commute for arbitrary parameters, being polynomials in the operator $D=d/du$ with constant coefficients.

###### Proof

We write $\mathcal{N}_{k,\theta}=\sum_{n=0}^{k}a_{n}D^{n}$ and $\widetilde{\mathcal{N}}_{k^{\prime},\theta^{\prime}}=\sum_{m=0}^{k^{\prime}}b_{m}D^{m}$, where $a_{n}=\binom{k}{n}\theta^{n}$ and $b_{m}=(-1)^{m}\binom{k^{\prime}}{m}(\theta^{\prime})^{m}$. For any $f\in C^{k+k^{\prime}}$,

$$\mathcal{N}_{k,\theta}\widetilde{\mathcal{N}}_{k^{\prime},\theta^{\prime}}f=\sum_{n=0}^{k}\sum_{m=0}^{k^{\prime}}a_{n}b_{m}D^{n+m}f=\widetilde{\mathcal{N}}_{k^{\prime},\theta^{\prime}}\mathcal{N}_{k,\theta}f.$$

The required smoothness is provided by assumption (A2) and the subsequent bootstrap of regularity, so both orders of applying the operators are legitimate and coincide. ∎

## 4 Reduction to an ODE for all three models

In this section we establish the main reduction of the IDE to an ODE. Throughout we use the Leibniz rule

$$(u^{2}\Phi^{\prime\prime})^{(n)}=u^{2}\Phi^{(n+2)}+2nu\Phi^{(n+1)}+n(n-1)\Phi^{(n)},\quad(u\Phi^{\prime})^{(n)}=u\Phi^{(n+1)}+n\Phi^{(n)}.$$

We begin with the non-life insurance model (A).

###### Theorem 4.1

Under assumption (A2) the survival function $\Phi$ satisfies on $(0,\infty)$ a linear homogeneous ODE of order $k+2$:

$$g_{k+2}(u)\Phi^{(k+2)}+g_{k+1}(u)\Phi^{(k+1)}+\sum_{n=2}^{k}g_{n}(u)\Phi^{(n)}+g_{1}(u)\Phi^{\prime}=0,$$

with the coefficients

$$\displaystyle g_{k+2}(u) \displaystyle=\frac{1}{2}\sigma^{2}\theta^{k}u^{2},$$

$$\displaystyle g_{k+1}(u) \displaystyle=\frac{1}{2}\sigma^{2}k\theta^{k-1}u^{2}+\theta^{k}(\sigma^{2}ku+au+c),$$

$$\displaystyle g_{n}(u) \displaystyle=\frac{1}{2}\sigma^{2}\tbinom{k}{n-2}\theta^{\,n-2}u^{2}+\tbinom{k}{n-1}\theta^{\,n-1}\bigl(\sigma^{2}(n-1)u+au+c\bigr)$$

$$\displaystyle\quad+\tbinom{k}{n}\theta^{\,n}\bigl(\frac{1}{2}\sigma^{2}n(n-1)+an-\alpha\bigr),\qquad 2\leq n\leq k,$$

$$\displaystyle g_{1}(u) \displaystyle=au+c+k\theta(a-\alpha).$$

The term in $\Phi^{(0)}$ is absent, which ensures the reduction of the order to $k+1$ for $G:=\Phi^{\prime}$.

###### Proof

Applying $\mathcal{N}$ to (12) and using $\mathcal{N}J_{k}=\Phi$ (Lemma 3), we obtain

$$\mathcal{N}\mathcal{L}\Phi-\alpha\mathcal{N}\Phi+\alpha\Phi=0.$$

We expand $\mathcal{N}\mathcal{L}\Phi$ via (19):

$$\mathcal{N}\mathcal{L}\Phi=\sum_{n=0}^{k}\tbinom{k}{n}\theta^{n}\Bigl[\frac{1}{2}\sigma^{2}u^{2}\Phi^{(n+2)}+(\sigma^{2}nu+au+c)\Phi^{(n+1)}\\ +\bigl(\frac{1}{2}\sigma^{2}n(n-1)+an\bigr)\Phi^{(n)}\Bigr].$$

The term $-\alpha\mathcal{N}\Phi+\alpha\Phi$ is written as $-\alpha\sum_{n=1}^{k}\binom{k}{n}\theta^{n}\Phi^{(n)}$ (the constant terms cancel). We collect the coefficients of $\Phi^{(j)}$:

*Leading derivatives.* $j=k+2$: the contribution comes only from $\Phi^{(n+2)}$ at $n=k$, which gives $\frac{1}{2}\sigma^{2}\theta^{k}u^{2}=g_{k+2}$.

$j=k+1$: the contributions from $\Phi^{(n+2)}$ at $n=k-1$ ($\frac{1}{2}\sigma^{2}k\theta^{k-1}u^{2}$) and from $\Phi^{(n+1)}$ at $n=k$ ($\theta^{k}(\sigma^{2}ku+au+c)$). The sum is $g_{k+1}$.

*Intermediate derivatives.* For $2\leq j\leq k$ we collect the contributions from four sources:

- from $\Phi^{(j)}$ at $n=j$: $\binom{k}{j}\theta^{j}\bigl(\frac{1}{2}\sigma^{2}j(j-1)+aj\bigr)$,

- from $\Phi^{(j)}$ at $n=j-1$ (through $\Phi^{(n+1)}$): $\binom{k}{j-1}\theta^{\,j-1}(\sigma^{2}(j-1)u+au+c)$,

- from $\Phi^{(j)}$ at $n=j-2$ (through $\Phi^{(n+2)}$): $\binom{k}{j-2}\theta^{\,j-2}\cdot\frac{1}{2}\sigma^{2}u^{2}$,

- from $-\alpha\mathcal{N}\Phi$: $-\alpha\binom{k}{j}\theta^{j}$.

We put these together and obtain $g_{j}$ from the statement of the theorem.

*The first derivative.* $j=1$: $\Phi^{(1)}$ arises from $\Phi^{(n+1)}$ at $n=0$ (the contribution $\binom{k}{0}\theta^{0}(au+c)=au+c$), from $\Phi^{(n)}$ at $n=1$ (the contribution $\binom{k}{1}\theta^{1}\cdot a=k\theta a$), and from $-\alpha\mathcal{N}$ at $n=1$ (the contribution $-\alpha k\theta$). In total $g_{1}=au+c+k\theta(a-\alpha)$.

*The term in $\Phi^{(0)}$.* $j=0$: the coefficient of $\Phi$ is $-\alpha\binom{k}{0}\theta^{0}+\alpha=0$, so the term in $\Phi$ is absent, and the ODE reduces: $G=\Phi^{\prime}$ satisfies an equation of order $k+1$ obtained by the substitution $\Phi^{(j)}=G^{(j-1)}$. ∎

We now turn to the annuity model (B): the premium is negative there, $c<0$, and the jumps are directed upward.

###### Theorem 4.2

Under assumption (A2), for $c<0$ the function $\Phi$ satisfies on $(0,\infty)$ a linear homogeneous ODE of order $k+2$:

$$\widetilde{g}_{k+2}(u)\Phi^{(k+2)}+\widetilde{g}_{k+1}(u)\Phi^{(k+1)}+\sum_{m=2}^{k}\widetilde{g}_{m}(u)\Phi^{(m)}+\widetilde{g}_{1}(u)\Phi^{\prime}=0,$$

with the coefficients (after an overall multiplication by $(-1)^{k}$ to normalize the sign of the leading coefficient):

$$\displaystyle\widetilde{g}_{k+2}(u) \displaystyle=\frac{1}{2}\sigma^{2}\theta^{k}u^{2},$$

$$\displaystyle\widetilde{g}_{k+1}(u) \displaystyle=\theta^{k}(au+c)+\frac{1}{2}k\theta^{k-1}\sigma^{2}\,u\,(2\theta-u),$$

$$\displaystyle\widetilde{g}_{m}(u) \displaystyle=\frac{1}{2}\sigma^{2}\theta^{m-2}(-1)^{k-m}\Bigl(\tbinom{k}{m-2}u^{2}-2\tbinom{k}{m-1}\theta(m-1)u$$

$$\displaystyle\qquad\qquad\qquad\qquad\qquad+\tbinom{k}{m}\theta^{2}m(m-1)\Bigr)$$

$$\displaystyle\quad+(-1)^{k-m+1}\theta^{m-1}a\Bigl(\tbinom{k}{m-1}u-\tbinom{k}{m}\theta m\Bigr)$$

$$\displaystyle\quad+(-1)^{k-m+1}\theta^{m-1}\Bigl(\tbinom{k}{m-1}c+\tbinom{k}{m}\theta\alpha\Bigr),\qquad 2\leq m\leq k,$$

$$\displaystyle\widetilde{g}_{1}(u) \displaystyle=(-1)^{k}\bigl(au+c+k\theta(\alpha-a)\bigr).$$

###### Proof

Applying $\widetilde{\mathcal{N}}$ to (13) and using $\widetilde{\mathcal{N}}I_{k}=\Phi$, we obtain $\widetilde{\mathcal{N}}\mathcal{L}\Phi-\alpha\widetilde{\mathcal{N}}\Phi+\alpha\Phi=0$. The expansion differs from the proof of Theorem 4.1 only by the replacement $\binom{k}{n}\mapsto(-1)^{n}\binom{k}{n}$ in each term. The coefficient of $\Phi^{(j)}$ for $2\leq j\leq k$ takes the form

$$T_{j}=(-1)^{j-2}\tbinom{k}{j-2}\theta^{\,j-2}\frac{1}{2}\sigma^{2}u^{2}+(-1)^{j-1}\tbinom{k}{j-1}\theta^{\,j-1}\bigl(\sigma^{2}(j-1)u+au+c\bigr)\\ +(-1)^{j}\tbinom{k}{j}\theta^{\,j}\bigl(\frac{1}{2}\sigma^{2}j(j-1)+aj-\alpha\bigr).$$

Factoring out $(-1)^{j}$ and multiplying the whole equation by $(-1)^{k}$ (to normalize the sign of the leading coefficient), we arrive at the formula for $\widetilde{g}_{j}$ equivalent to the one above. For $j=k+1$ we similarly obtain

$$\widetilde{g}_{k+1}(u)=\theta^{k}(au+c)+\frac{1}{2}k\theta^{k-1}\sigma^{2}u(2\theta-u),$$

where the expression $k\theta^{k-1}\sigma^{2}u(2\theta-u)/2$ arises by combining two terms with opposite signs: $-k\theta^{k-1}\sigma^{2}u^{2}/2+\theta^{k}\sigma^{2}ku=k\theta^{k-1}\sigma^{2}u(2\theta-u)/2$. ∎

Finally, we consider the mixed model (C).

###### Theorem 4.3

Under assumption (A2) the function $\Phi$ satisfies on $(0,\infty)$ a linear homogeneous ODE of order $k_{1}+k_{2}+2$, obtained by applying the composition of the operators $\widetilde{\mathcal{N}}_{k_{1},\theta_{1}}\,\mathcal{N}_{k_{2},\theta_{2}}$ to the IDE (14). In operator form:

$$\widetilde{\mathcal{N}}_{k_{1},\theta_{1}}\mathcal{N}_{k_{2},\theta_{2}}\mathcal{L}\Phi+\alpha_{1}\,\mathcal{N}_{k_{2},\theta_{2}}\Phi+\alpha_{2}\,\widetilde{\mathcal{N}}_{k_{1},\theta_{1}}\Phi-(\alpha_{1}+\alpha_{2})\,\widetilde{\mathcal{N}}_{k_{1},\theta_{1}}\mathcal{N}_{k_{2},\theta_{2}}\Phi=0$$

(below we omit the indices of the operators). In the special case $k_{1}=k_{2}=k$, $\theta_{1}=\theta_{2}=\theta$ the expanded form reads

$$\sum_{n,m=0}^{k}(-1)^{n}\tbinom{k}{n}\tbinom{k}{m}\theta^{n+m}\Bigl[\frac{1}{2}\sigma^{2}u^{2}\Phi^{(\ell+2)}+\bigl(\sigma^{2}\ell u+au+c\bigr)\Phi^{(\ell+1)}\\ +\bigl(\frac{1}{2}\sigma^{2}\ell(\ell-1)+a\ell-(\alpha_{1}+\alpha_{2})\bigr)\Phi^{(\ell)}\Bigr]+\sum_{n=0}^{k}\tbinom{k}{n}\theta^{n}\bigl(\alpha_{1}+(-1)^{n}\alpha_{2}\bigr)\Phi^{(n)}=0,$$

where $\ell:=n+m$. For $k_{1}=k_{2}=k$, $\theta_{1}\neq\theta_{2}$ it suffices to replace $\theta^{n+m}$ by $\theta_{1}^{\,n}\theta_{2}^{\,m}$, and $\theta^{n}(\alpha_{1}+(-1)^{n}\alpha_{2})$ by $\alpha_{1}\theta_{2}^{\,n}+(-1)^{n}\alpha_{2}\theta_{1}^{\,n}$ (precisely this form is taken by the coefficients of equation (6) in [1]).

###### Proof

Applying $\widetilde{\mathcal{N}}\mathcal{N}$ to (14):

$$\widetilde{\mathcal{N}}\mathcal{N}\mathcal{L}\Phi+\alpha_{1}\widetilde{\mathcal{N}}\mathcal{N}I_{k_{1}}+\alpha_{2}\widetilde{\mathcal{N}}\mathcal{N}J_{k_{2}}-(\alpha_{1}+\alpha_{2})\widetilde{\mathcal{N}}\mathcal{N}\Phi=0.$$

By Lemmas 3 and 4,

$$\widetilde{\mathcal{N}}\mathcal{N}I_{k_{1}}=\mathcal{N}\widetilde{\mathcal{N}}I_{k_{1}}=\mathcal{N}\Phi,\qquad\widetilde{\mathcal{N}}\mathcal{N}J_{k_{2}}=\widetilde{\mathcal{N}}\Phi,$$

whence (25) follows. In the special case $k_{1}=k_{2}=k$, $\theta_{1}=\theta_{2}=\theta$ the composition expands explicitly: $\widetilde{\mathcal{N}}\mathcal{N}f=\sum_{n,m=0}^{k}(-1)^{n}\binom{k}{n}\binom{k}{m}\theta^{n+m}f^{(n+m)}$. Applying it to $\mathcal{L}\Phi$ with the use of (19) (with $\ell=n+m$ in place of $n$) gives the first double sum in (26), and the replacement $a\ell\mapsto a\ell-(\alpha_{1}+\alpha_{2})$ inside the bracket accounts for the term $-(\alpha_{1}+\alpha_{2})\widetilde{\mathcal{N}}\mathcal{N}\Phi$. Finally, $\alpha_{1}\mathcal{N}\Phi+\alpha_{2}\widetilde{\mathcal{N}}\Phi$ collapses into the single sum $\sum_{n}\binom{k}{n}\theta^{n}(\alpha_{1}+(-1)^{n}\alpha_{2})\Phi^{(n)}$. ∎

In the general case $k_{1}\neq k_{2}$ or $\theta_{1}\neq\theta_{2}$ the operators $\mathcal{N}_{k_{2},\theta_{2}}$ and $\widetilde{\mathcal{N}}_{k_{1},\theta_{1}}$ still commute as polynomials in $d/du$, and the order of the resulting ODE is $k_{1}+k_{2}+2$. Note the crossed arrangement of the intensities in (25): the intensity $\alpha_{1}$ (upward jumps, the annihilator $\widetilde{\mathcal{N}}_{k_{1},\theta_{1}}$) multiplies the operator $\mathcal{N}_{k_{2},\theta_{2}}$, and $\alpha_{2}$ multiplies the operator $\widetilde{\mathcal{N}}_{k_{1},\theta_{1}}$, since $\widetilde{\mathcal{N}}\mathcal{N}I_{k_{1}}=\mathcal{N}(\widetilde{\mathcal{N}}I_{k_{1}})=\mathcal{N}\Phi$. The part of the equation without $\mathcal{L}$, i.e., $-(\alpha_{1}+\alpha_{2})\widetilde{\mathcal{N}}\mathcal{N}\Phi+\alpha_{1}\mathcal{N}\Phi+\alpha_{2}\widetilde{\mathcal{N}}\Phi$, does not contain $\Phi^{(0)}$ (the constant terms of all three operators are equal to $1$). Hence, as in the one-sided models, equation (25) is an equation of order $k_{1}+k_{2}+1$ for $G=\Phi^{\prime}$.

###### Remark 2

Theorems 4.1–4.3 establish that the survival function $\Phi$ satisfies the corresponding ODE. The converse inclusion does not follow automatically: the solution space of a linear ODE of order $k+2$ is wider than the original probabilistic problem. The physical solution additionally satisfies conditions consistent with the nature of $\Phi$:

- (i) $\Phi(z)\equiv 0$ for $z<0$,

- (ii) $\lim_{u\to\infty}\Phi(u)=1$ (from the non-degeneracy condition (A1)),

- (iii) $\Phi(0+)\in(0,1)$ in model (A) and in model (C) for $c\geq 0$ (the positivity follows from Proposition 5 and Remark 7, and $\Phi(0+)<1$ because $\Psi(0+)>0$), and $\Phi(0+)=0$ in model (B) and in model (C) for $c<0$ (property (iii) of Sect. 2),

- (iv) $G=\Phi^{\prime}\geq 0$ (the monotonicity of $\Phi$),

- (v) $G\in L^{1}((0,\infty))$ (the integrability of the density, equivalent to $1-\Phi(0+)=\int_{0}^{\infty}G\,du<\infty$).

Conditions (iv)–(v) narrow the class of admissible solutions but do not by themselves prove uniqueness: in model (A) they do not separate the power branch from the exponentially small modes (all of them are integrable). The following proposition gives an exact criterion for an ODE solution to satisfy the original IDE. For $k=1$ it reduces to the condition $c\Phi^{\prime}(0+)=\alpha\Phi(0+)$ which closes the verification theorem in [30].

###### Proposition 1 (converse criterion)

Let $\Phi\in C^{K+2}((0,\infty))$ be bounded, where $K$ is the order of the annihilator ($K=k$ in models (A), (B), and $K=k_{1}+k_{2}$ in model (C)), and let $\mathcal{R}$ be the residual of the IDE:

$$\displaystyle\mathcal{R} \displaystyle:=\mathcal{L}\Phi+\alpha J_{k}-\alpha\Phi \displaystyle\text{in model~(A)},$$

$$\displaystyle\mathcal{R} \displaystyle:=\mathcal{L}\Phi+\alpha I_{k}-\alpha\Phi \displaystyle\text{in model~(B)},$$

$$\displaystyle\mathcal{R} \displaystyle:=\mathcal{L}\Phi+\alpha_{1}I_{k_{1}}+\alpha_{2}J_{k_{2}}-(\alpha_{1}+\alpha_{2})\Phi \displaystyle\text{in model~(C)}.$$

Then $\Phi$ satisfies the reduced ODE (Theorems 4.1–4.3) if and only if $\mathcal{R}$ lies in the kernel of the annihilator $\mathcal{A}$ ($\mathcal{A}=\mathcal{N}$, $\widetilde{\mathcal{N}}$, $\widetilde{\mathcal{N}}\mathcal{N}$ respectively), i.e., is a quasi-polynomial: in (A) $\mathcal{R}=e^{-u/\theta}Q(u)$ with $\deg Q\leq k-1$, in (B) $\mathcal{R}=e^{u/\theta}Q(u)$ with $\deg Q\leq k-1$, and in (C) $\mathcal{R}=e^{u/\theta_{1}}Q_{1}(u)+e^{-u/\theta_{2}}Q_{2}(u)$ with $\deg Q_{i}\leq k_{i}-1$. In particular, a solution of the reduced ODE satisfies the IDE if and only if

$$\lim_{u\to 0+}\mathcal{R}^{(j)}(u)=0,\qquad j=0,1,\dots,K-1,$$

and these limits exist for every bounded solution of class $C^{K+2}((0,\infty))$ of the ODE.

###### Proof

Lemmas 3 and 4 are identities valid for any bounded continuous $\Phi$, so $\mathcal{A}\mathcal{R}$ coincides with the left-hand side of the reduced ODE: for example, in model (A) $\mathcal{N}\mathcal{R}=\mathcal{N}\mathcal{L}\Phi+\alpha\Phi-\alpha\mathcal{N}\Phi$, and in model (C) $\widetilde{\mathcal{N}}\mathcal{N}\mathcal{R}=\widetilde{\mathcal{N}}\mathcal{N}\mathcal{L}\Phi+\alpha_{1}\mathcal{N}\Phi+\alpha_{2}\widetilde{\mathcal{N}}\Phi-(\alpha_{1}+\alpha_{2})\widetilde{\mathcal{N}}\mathcal{N}\Phi$. The ODE is therefore equivalent to $\mathcal{A}\mathcal{R}=0$, i.e., $\mathcal{R}\in\ker\mathcal{A}$, and the kernel of an operator of order $K$ with constant coefficients consists precisely of the indicated quasi-polynomials. Every element of the kernel is an entire function uniquely determined by the values $\mathcal{R}^{(j)}(0)$, $j<K$ (the uniqueness of the solution of the Cauchy problem for $\mathcal{A}\mathcal{R}=0$). Hence $\mathcal{R}\equiv 0$ if and only if (27) holds. The existence of the limits follows from the fact that on $(0,\infty)$ the function $\mathcal{R}$ coincides with an entire function. ∎

###### Remark 3

Conditions (27) are expressed through $\Phi$ and the convolutions. In model (A) we have $J_{k}(u)=O(u^{k})$ and, by Lemma 2, $J_{k}^{(j)}(0+)=0$ for $j<k$, so that (27) takes the form $\lim_{u\to 0+}[(\mathcal{L}-\alpha)\Phi]^{(j)}(u)=0$, $j<k$. For $k=1$ and $u^{2}\Phi^{\prime\prime}\to 0$ this is the relation $c\Phi^{\prime}(0+)=\alpha\Phi(0+)$, which coincides with the condition of equivalence of the ODE and the IDE in [30]. In models (B), (C) the conditions involve the values $I_{k}^{(j)}(0+)$, i.e., functionals of $\Phi$ on the whole half-line. The number of effective conditions, however, does not exceed $K$ and depends on the model. For a bounded solution of the ODE the residual $\mathcal{R}$ is bounded as $u\to\infty$: by Lemma 6 and the proof of Proposition 4 in Sect. 5 (the exclusion of the growing modes), such a solution is a combination of a constant, the power branch, and exponentially decaying modes with termwise differentiable asymptotics, so that $\mathcal{L}\Phi\to 0$ and the convolutions are bounded. The growing quasi-polynomials $e^{u/\theta}Q(u)$ in (B) and $e^{u/\theta_{1}}Q_{1}(u)$ in (C) cannot be bounded. In model (B), then, every bounded solution of the ODE satisfies the IDE (all $k$ conditions hold automatically). In model (C), conditions (27) reduce to at most $k_{2}$ conditions $Q_{2}\equiv 0$ (the coefficients of the polynomial $Q_{2}$), and in model (A) to at most $k$ conditions $Q\equiv 0$. The independence of these conditions is not used below. In model (A) all $k$ conditions are independent: solutions bounded at zero have asymptotic series $\sum_{n\geq 0}b_{n}u^{n}$ there with free $b_{0},\dots,b_{k}$, because the equation of Theorem 4.1 turns out to have at zero the same structure as equation (25) in Proposition 5 (the leading coefficient $\frac{1}{2}\sigma^{2}\theta^{k}u^{2}$, the coefficient of $\Phi^{(k+1)}$ equal to $c\theta^{k}\neq 0$ at zero, the indicial equation $\nu(\nu-1)\cdots(\nu-k)=0$, and the mode of the form (46) excluded for $c>0$ by boundedness), so that the proof together with the asymptotic existence theorem at zero carries over verbatim. Here $[(\mathcal{L}-\alpha)\Phi]^{(j)}(0+)=j!\,[c(j+1)b_{j+1}+(\frac{1}{2}\sigma^{2}j(j-1)+aj-\alpha)b_{j}]$, so that the conditions form a triangular system in $b_{1},\dots,b_{k}$ with a nonzero diagonal $c\,(j+1)!$. In model (C) the conditions are independent in the numerically tested examples. The dimension $K$ of the kernel of the annihilator agrees with the structure of the kernel in (17, Sect. 7): for $k_{1}=k_{2}=1$ it is shown there that the kernel of the ODE operator is four-dimensional, with a basis consisting of the constant, the function $\Phi$, and two solutions that do not satisfy the IDE, while the kernel of the annihilator (the operator $T$ in the notation of [17]) is two-dimensional, in agreement with $K=2$.

## 5 Asymptotic analysis

### 5.1 The case $k=2$: formal power branch

For $k=2$ the ODE for $G:=\Phi^{\prime}$ is of the third order:

$$\frac{1}{2}\sigma^{2}\theta^{2}u^{2}G^{\prime\prime\prime}+g_{3}(u)G^{\prime\prime}+g_{2}(u)G^{\prime}+g_{1}(u)G=0,$$

with

$$\displaystyle g_{3}(u) \displaystyle=\sigma^{2}\theta u^{2}+\theta^{2}(2\sigma^{2}u+au+c),$$

$$\displaystyle g_{2}(u) \displaystyle=\frac{1}{2}\sigma^{2}u^{2}+2\theta(\sigma^{2}u+au+c)+\theta^{2}(\sigma^{2}+2a-\alpha),$$

$$\displaystyle g_{1}(u) \displaystyle=2\theta a+au+c-2\theta\alpha.$$

In normalized form ($G^{\prime\prime\prime}+q_{3}G^{\prime\prime}+q_{2}G^{\prime}+q_{1}G=0$, where $g_{4}:=g_{k+2}|_{k=2}=\frac{1}{2}\sigma^{2}\theta^{2}u^{2}$), the expansions of the coefficients in powers of $1/u$ have the explicit form:

$$\displaystyle q_{3}(u) \displaystyle=\frac{g_{3}(u)}{g_{4}(u)}=\frac{2}{\theta}+\frac{2(a+2\sigma^{2})}{\sigma^{2}}\cdot\frac{1}{u}+\frac{2c}{\sigma^{2}}\cdot\frac{1}{u^{2}},$$

$$\displaystyle q_{2}(u) \displaystyle=\frac{g_{2}(u)}{g_{4}(u)}=\frac{1}{\theta^{2}}+\frac{4(\sigma^{2}+a)}{\sigma^{2}\theta}\cdot\frac{1}{u}+\frac{2\bigl(2c+\theta(\sigma^{2}+2a-\alpha)\bigr)}{\theta\sigma^{2}}\cdot\frac{1}{u^{2}},$$

$$\displaystyle q_{1}(u) \displaystyle=\frac{g_{1}(u)}{g_{4}(u)}=\frac{2a}{\sigma^{2}\theta^{2}}\cdot\frac{1}{u}+\frac{2(2\theta a+c-2\theta\alpha)}{\sigma^{2}\theta^{2}}\cdot\frac{1}{u^{2}}.$$

For brevity, we write

$$q_{3}(u)=\frac{2}{\theta}+c_{31}\frac{1}{u}+c_{32}\frac{1}{u^{2}},\quad q_{2}(u)=\frac{1}{\theta^{2}}+c_{21}\frac{1}{u}+c_{22}\frac{1}{u^{2}},\quad q_{1}(u)=c_{11}\frac{1}{u}+c_{12}\frac{1}{u^{2}}.$$

###### Theorem 5.1 (formal power branch, $k=2$)

Let $k=2$ (model (A)). Equation (28) admits a unique formal solution of power type (a Thomé series)

$$G_{\mathrm{f}}(u)=u^{-p}\sum_{j\geq 0}a_{j}u^{-j},\qquad a_{0}=1,\qquad p=\beta+1=\frac{2a}{\sigma^{2}}>1,$$

where the exponent $p$ is determined by the dominant balance, and the coefficients $(a_{j})_{j\geq 1}$ are uniquely determined by the recurrence

$$0=a_{j}\Bigl(c_{11}-\frac{p+j}{\theta^{2}}\Bigr)\\ +a_{j-1}\Bigl(c_{12}-c_{21}(p{+}j{-}1)+\frac{2}{\theta}(p{+}j{-}1)(p{+}j{-}2)+\frac{4}{\theta}(p{+}j{-}1)\Bigr)\\ +a_{j-2}\Bigl(-c_{22}(p{+}j{-}2)+2c_{31}(p{+}j{-}2)-6(p{+}j{-}2)-6(p{+}j{-}2)(p{+}j{-}3)\\ \hskip 30.00005pt+c_{31}(p{+}j{-}2)(p{+}j{-}3)-(p{+}j{-}2)(p{+}j{-}3)(p{+}j{-}4)\Bigr)\\ +a_{j-3}\Bigl(2c_{32}(p{+}j{-}3)+c_{32}(p{+}j{-}3)(p{+}j{-}4)\Bigr),$$

with the notation $c_{ij}$ from the expansions of $q_{i}(u)$. The convention $a_{n}=0$ for $n<0$ means that for $j=1,2$ some terms of (33) are absent. For clarity we display the first two steps separately:

$$\displaystyle 0 \displaystyle=a_{1}\Bigl(c_{11}-\frac{p+1}{\theta^{2}}\Bigr)+\Bigl(c_{12}-c_{21}p+\frac{2}{\theta}p(p-1)+\frac{4}{\theta}p\Bigr),$$

$$\displaystyle 0 \displaystyle=a_{2}\Bigl(c_{11}-\frac{p+2}{\theta^{2}}\Bigr)+a_{1}\Bigl(c_{12}-c_{21}(p+1)+\frac{2}{\theta}(p+1)p+\frac{4}{\theta}(p+1)\Bigr)$$

$$\displaystyle\quad+\Bigl(-c_{22}p+2c_{31}p-6p-6p(p-1)+c_{31}p(p-1)-p(p-1)(p-2)\Bigr),$$

while the general formula (33) applies for $j\geq 3$. The step $j=0$ of (33) is the indicial equality $c_{11}=p/\theta^{2}$. Hence the factor multiplying $a_{j}$ equals $c_{11}-(p+j)/\theta^{2}=-j/\theta^{2}\neq 0$ for all $j\geq 1$, and the recursion is solvable uniquely. The series (32) is, in general, divergent (a Gevrey class of order $1$), but it serves as the asymptotic expansion of the actual solution $G_{\mathrm{pow}}$ of equation (28) (Lemma 6), and the physical density $G=\Phi^{\prime}$ contains this branch with a coefficient $\varpi>0$ (Proposition 4), so that

$$\Psi(u)\sim Cu^{-\beta},\qquad u\to\infty,\qquad C=\frac{\varpi}{\beta}>0.$$

###### Proof

*Step 1. The nature of the singular point.* We substitute $z=1/u$, $w(z):=G(1/z)$, which converts (28) to the equation

$$-z^{6}w^{\prime\prime\prime}+(-6z^{5}+\widetilde{q}_{3}z^{4})w^{\prime\prime}+(-6z^{4}+2\widetilde{q}_{3}z^{3}-\widetilde{q}_{2}z^{2})w^{\prime}+\widetilde{q}_{1}w=0,$$

where $\widetilde{q}_{i}(z):=q_{i}(1/z)$. Since $\widetilde{q}_{3}(z)=2/\theta+O(z)$, $\widetilde{q}_{2}(z)=1/\theta^{2}+O(z)$, and $\widetilde{q}_{1}(z)=O(z)$ as $z\to 0$, the point $z=0$ (corresponding to $u=\infty$) is an irregular singular point of rank 1: the characteristic equation for the exponential solutions $e^{\mu u}$ of (28) has the form $\mu(\mu+1/\theta)^{2}=0$, and the root $\mu=0$, corresponding to the power branch, is simple (see (32, Sects. 12–15)).

*Step 2. The indicial equation.* We substitute the power expansion

$$G(u)=u^{-p}\sum_{j\geq 0}a_{j}u^{-j},\qquad a_{0}=1,$$

into the normalized form of (28). As $u\to\infty$ we obtain the following orders of the contributions:

$$\begin{array}[]{c|c}\text{Term of the equation}&\text{Leading contribution as }u\to\infty\\ \hline\cr G^{\prime\prime\prime}&-a_{0}\,p(p+1)(p+2)\,u^{-p-3}\\[2.0pt] q_{3}G^{\prime\prime}&\displaystyle\frac{2}{\theta}\cdot a_{0}\,p(p+1)\,u^{-p-2}\\[2.0pt] q_{2}G^{\prime}&\displaystyle\frac{1}{\theta^{2}}\cdot(-a_{0}p)\,u^{-p-1}\\[2.0pt] q_{1}G&\displaystyle c_{11}\cdot a_{0}\,u^{-p-1}\end{array}$$

The dominant balance (the highest power of $u$) occurs at $u^{-p-1}$: comparing $u^{-p-1}$ with $u^{-p-2}$ and $u^{-p-3}$ as $u\to\infty$, we find that the leading terms are $q_{2}G^{\prime}$ (the constant part $1/\theta^{2}$) and $q_{1}G$ (the term $c_{11}/u$). All other contributions ($G^{\prime\prime\prime}$, the subdominant parts of $q_{3}G^{\prime\prime}$ and $q_{2}G^{\prime}$) belong to higher powers of $1/u$ and play no role in determining $p$.

We equate to zero the coefficient $C_{p+1}$ at $u^{-p-1}$ (with $a_{0}=1$) and obtain

$$C_{p+1}=c_{11}-\frac{p}{\theta^{2}}=0\quad\Longrightarrow\quad p=c_{11}\theta^{2}=\frac{2a}{\sigma^{2}}=\beta+1.$$

*Step 3. The recurrence.* We systematically count all contributions to the coefficient of $u^{-p-j-1}$ from each of the four terms of (28) in normalized form, which gives (33). With $P:=p+j$ the contributions of the four terms are

$$\displaystyle G^{\prime\prime\prime} \displaystyle:\ -a_{j-2}(P-2)(P-1)P,$$

$$\displaystyle q_{3}G^{\prime\prime} \displaystyle:\ \frac{2}{\theta}a_{j-1}(P-1)P+c_{31}a_{j-2}(P-2)(P-1)+c_{32}a_{j-3}(P-3)(P-2),$$

$$\displaystyle q_{2}G^{\prime} \displaystyle:\ -\theta^{-2}a_{j}P-c_{21}a_{j-1}(P-1)-c_{22}a_{j-2}(P-2),$$

$$\displaystyle q_{1}G \displaystyle:\ c_{11}a_{j}+c_{12}a_{j-1}.$$

Expanding the products, we arrive at the form (33).

*Step 4. The asymptotics of $\Psi$.* By Lemma 6, to the formal series (32) there corresponds an actual solution $G_{\mathrm{pow}}$, and the physical density has the form $G=\varpi\,G_{\mathrm{pow}}+O(e^{-\delta u})$ for some $\delta>0$ (the remaining solutions are exponentially small). By Proposition 4, $\varpi\neq 0$, and from $G\geq 0$ (the monotonicity of $\Phi$) we get $\varpi>0$. From $\Psi(\infty)=0$, by integration,

$$\Psi(u)=\int_{u}^{\infty}G(v)\,dv\sim\frac{\varpi}{p-1}u^{1-p}=\frac{\varpi}{\beta}u^{-\beta}.$$

We fix the normalization $a_{0}=1$ only for the formal series: the amplitude $\varpi$ (the connection coefficient) is determined by the original problem, not by the reduced equation. ∎

###### Remark 4

The exponent $p$ should not be extracted from the coefficient of the lowest power $u^{-p-3}$, which is occupied by the term $G^{\prime\prime\prime}$: at this power the coefficients $a_{1},a_{2}$ of the series appear along with $a_{0}$, so the corresponding relation enters the recurrence and does not constrain $p$. For an irregular singular point, the equation for the exponent of the power branch is given by the dominant balance: since $-p-1>-p-2>-p-3$, it is formed by the terms $q_{2}G^{\prime}$ and $q_{1}G$, while the highest derivative $G^{\prime\prime\prime}$ is subdominant. The form (33) is equivalent to the compact one: with $P:=p+j$ the factors multiplying $a_{j-1}$, $a_{j-2}$, $a_{j-3}$ equal $c_{12}-c_{21}(P-1)+\frac{2}{\theta}(P-1)P$, $-c_{22}(P-2)+c_{31}(P-2)(P-1)-(P-2)(P-1)P$ and $c_{32}(P-3)(P-2)$ respectively. For example, with $a_{0}=1$ we get $a_{1}=2(c-2\alpha\theta)/\sigma^{2}$ and $a_{2}=-2(3a\alpha\theta^{2}-4\alpha^{2}\theta^{2}+4\alpha c\theta-c^{2})/\sigma^{4}$.

### 5.2 The exponent of the power branch for a general $k$

In normalized form the ODE for $G=\Phi^{\prime}$ for general $k$ reads

$$G^{(k+1)}+q_{k+1}(u)G^{(k)}+\dots+q_{2}(u)G^{\prime}+q_{1}(u)G=0.$$

The coefficients $q_{1}$, $q_{2}$ have the expansions

$$\displaystyle q_{1}(u) \displaystyle=\frac{2a}{\sigma^{2}\theta^{k}}\cdot\frac{1}{u}+\frac{2(\theta ka+c-\theta k\alpha)}{\sigma^{2}\theta^{k}}\cdot\frac{1}{u^{2}},$$

$$\displaystyle q_{2}(u) \displaystyle=\frac{1}{\theta^{k}}+\frac{2k(\sigma^{2}+a)}{\sigma^{2}\theta^{k-1}}\cdot\frac{1}{u}+\frac{k(k-1)\theta(\sigma^{2}+2a-\alpha)+2kc}{\sigma^{2}\theta^{k-1}}\cdot\frac{1}{u^{2}},$$

obtained by the direct division $g_{n}/g_{k+2}$ (taking into account $g_{k+2}=\frac{1}{2}\sigma^{2}\theta^{k}u^{2}$). Here and below $c_{11}:=2a/(\sigma^{2}\theta^{k})$ is the coefficient of $1/u$ in $q_{1}$ (for $k=2$ this is the previous $c_{11}$). The formal power expansion (a Thomé series) $G(u)=u^{-p}\sum_{j\geq 0}a_{j}u^{-j}$ with $a_{0}=1$ gives $G^{(i)}(u)\sim(-1)^{i}\,p(p+1)\cdots(p+i-1)\,u^{-p-i}$ as $u\to\infty$. The dominant balance now reads as follows:

| Term | Leading term as $u\to\infty$ | Order |
|---|---|---|
| $G^{(k+1)}$ | $a_{0}\,(-1)^{k+1}p(p+1)\cdots(p+k)\,u^{-p-(k+1)}$ | $u^{-p-(k+1)}$ |
| $q_{m}G^{(m-1)}$, $3\leq m\leq k+1$ | $\displaystyle q_{m0}\cdot a_{0}\,(-1)^{m-1}p\cdots(p+m-2)\,u^{-p-(m-1)}$ | $u^{-p-(m-1)}$ |
| $q_{2}G^{\prime}$ | $\displaystyle\frac{1}{\theta^{k}}\cdot(-a_{0}p)\,u^{-p-1}$ | $\boldsymbol{u^{-p-1}}$ |
| $q_{1}G$ | $\displaystyle c_{11}\cdot a_{0}\,u^{-p-1}$ | $\boldsymbol{u^{-p-1}}$ |

Here $q_{m0}$ are the leading constant values of $q_{m}(u)=g_{m}/g_{k+2}$ as $u\to\infty$. For $2\leq m\leq k+1$ they are finite, because the $g_{m}$ are polynomials of degree at most $2$, while $g_{k+2}\propto u^{2}$.

The highest power of $u$ among all terms is $u^{-p-1}$ (since $-p-1>-p-m+1$ for $m\geq 3$). The dominant balance is therefore determined exclusively by $q_{2}G^{\prime}$ and $q_{1}G$:

$$\frac{1}{\theta^{k}}\cdot(-p)+c_{11}=0\quad\Longrightarrow\quad p=c_{11}\theta^{k}=\frac{2a}{\sigma^{2}}=\beta+1.$$

All the remaining terms ($G^{(k+1)}$ and $q_{m}G^{(m-1)}$ for $m\geq 3$) contribute $O(u^{-p-2})$ and do not enter the determining equation. The exponent $p$ thus does not depend on $k$, $c$, $\alpha$, $\theta$: it is determined solely by the parameters of the risky asset $(a,\sigma)$. For the same reason the term $a_{j}$ enters the coefficient of $u^{-p-j-1}$ only through $q_{2}G^{\prime}$ and $q_{1}G$, so the factor multiplying $a_{j}$ in the recurrence equals $c_{11}-(p+j)/\theta^{k}=-j/\theta^{k}\neq 0$, and the formal series is determined uniquely for any $k$. The step $j=1$ of the same recurrence (the coefficient of $u^{-p-2}$ is assembled from $q_{3}G^{\prime\prime}$, $q_{2}G^{\prime}$ and $q_{1}G$) gives $a_{1}=\theta^{k}\bigl[q_{30}\,p(p+1)-q_{21}\,p+c_{12}\bigr]$, where $q_{30}=k/\theta^{k-1}$ is the limit of $q_{3}=g_{3}/g_{k+2}$ as $u\to\infty$ (for $k=1$ the role of $q_{3}$ is played by the unit coefficient of $G^{\prime\prime}$), while $q_{21}=2k(\sigma^{2}+a)/(\sigma^{2}\theta^{k-1})$ and $c_{12}=2(\theta ka+c-\theta k\alpha)/(\sigma^{2}\theta^{k})$ are the coefficients of $1/u$ in $q_{2}$ and of $1/u^{2}$ in $q_{1}$. Substituting $p=2a/\sigma^{2}$, we get $a_{1}=2(c-k\alpha\theta)/\sigma^{2}$. We have thus proved the following proposition.

###### Proposition 2 (formal power branch for a general $k$)

For model (A) with an arbitrary $k\geq 1$ the reduced ODE for $G=\Phi^{\prime}$ admits a unique formal solution of the form $u^{-p}\sum_{j\geq 0}a_{j}u^{-j}$ with $a_{0}=1$ and the exponent $p=\beta+1=2a/\sigma^{2}$, which does not depend on $k$, $c$, $\alpha$ or $\theta$. The factor multiplying $a_{j}$ in the recurrence is $-j/\theta^{k}\neq 0$, and the first coefficient is $a_{1}=2(c-k\alpha\theta)/\sigma^{2}$. Proposition 4 establishes the realization of this branch in the physical solution and the asymptotics $\Psi(u)\sim C_{k}u^{-\beta}$, $C_{k}>0$.

The irregular singular point $u=\infty$ of rank 1 generates a fundamental set of solutions consisting of the power solution and exponentially small solutions (formal Thomé series, see [32], and for second-order equations (23, Chapter 7), (31, Sect. 3.1)): the characteristic polynomial of the equation for $G$ is $\mu(1+\theta\mu)^{k}$, the root $\mu=0$ is simple for all $k$, and the root $\mu=-1/\theta$ has multiplicity $k$. For example, for $k=1$ (model (A)) the ODE (48) has two fundamental solutions near $u=\infty$: the power one $\sim u^{-p}$ and the exponentially small one $\sim e^{-u/\theta}u^{-2}$. Substituting $G=e^{\mu u}u^{\rho}$ directly into (48), we confirm this: the order $u^{2}$ gives $\frac{1}{2}\sigma^{2}\mu(\theta\mu+1)=0$, i.e., $\mu=-1/\theta$, and the order $u$ gives $-\frac{1}{2}\sigma^{2}(\rho+2)=0$, i.e., $\rho=-2$. For $k=1$, the connection coefficient of the power branch in [30] is identified with the connection coefficient of the doubly confluent Heun equation. Its positivity is proved there from a first integral, and for an integer $2a/\sigma^{2}$ it is written explicitly in closed form.

###### Remark 5

The statement $\Psi(u)\sim Cu^{-\beta}$ with $C>0$ is equivalent to a nonzero coefficient of the power branch in the expansion of the physical density $G=\Phi^{\prime}$ in the actual fundamental set (Lemma 6). For $k=1$ this is established in [7] and, from a first integral of the ODE, in [30]. For general claim distributions with $\mathbb{E}[\xi^{\beta}]<\infty$ the asymptotics with $C>0$ were obtained by the integral-equation method in (29, Theorem 1). Here, for all $k$, the nonvanishing follows from the power-law lower bound for $\Psi$ (Proposition 4). Conditions (iv)–(v) of Remark 2 (the monotonicity and integrability of $G$) narrow the solution space but do not separate the power branch $u^{-p}$ from the exponentially small modes (both are integrable). This is exactly why a separation requires an external argument (the lower bound). The criterion of Proposition 1 selects solutions of the IDE among solutions of the ODE, but by itself it does not imply the nonvanishing of the coefficient $c_{\beta}$ at the power branch (Proposition 4). Borel summability of the series (32) is not needed for the asymptotics. For $k=2$, in addition, the coefficients for generic parameters (with nonzero Stokes multipliers relating $G_{\mathrm{pow}}$ to the exponentially small modes) grow factorially, $\limsup_{j\to\infty}(|a_{j}|/j!)^{1/j}=\theta$ (for $8\alpha\leq\sigma^{2}$ also $a_{j}/(j\,a_{j-1})\to\theta$, whereas for $8\alpha>\sigma^{2}$ the exponents $s$ of the exponentially small modes $e^{-u/\theta}u^{s}$, $\sigma^{2}(s+1)(s+2)+2\alpha=0$, are complex, and $a_{j}$ changes sign infinitely often — log-periodically, i.e., more and more rarely — and all this is confirmed numerically), so that the Borel transform of the series has a singularity at the point $1/\theta$ of the positive half-axis, the direction $u\to+\infty$ is a Stokes line, and the formal series determines the actual solution only up to exponentially small terms $e^{-u/\theta+o(u)}$.

### 5.3 All three models: the exponent, the fundamental set, the tail realization

The detailed asymptotic analysis above was carried out for model (A), for which the most complete basis for comparison is available [7, 17, 30]. The exponent of the power asymptotics, however, is the same for all three models.

###### Proposition 3

In each of the three models the equation for the exponent $s$ of the algebraic (power) branch $\Phi\sim u^{s}$ of the reduced ODE at the irregular singular point $u=\infty$ is one and the same:

$$s\Bigl(\frac{1}{2}\sigma^{2}(s-1)+a\Bigr)=0,$$

with roots $s=0$ and $s=1-2a/\sigma^{2}=-\beta$. The exponent $\beta=2a/\sigma^{2}-1$ depends neither on the shape parameter $k$ nor on the parameters of the risk process $c$, $\alpha$, $\theta$.

###### Proof

Substitute $\Phi\sim u^{s}$ into the reduced equation. The annihilating operators take $u^{s}$ again into $u^{s}$ with leading coefficient $1$, so the coefficient of the highest power $u^{s}$ is provided by the operator $\mathcal{L}$ alone and equals $\frac{1}{2}\sigma^{2}s(s-1)+as$. The integral terms contribute to no such power: the differences $-\alpha\mathcal{N}\Phi+\alpha\Phi$ in model (A), $-\alpha\widetilde{\mathcal{N}}\Phi+\alpha\Phi$ in model (B), and $-(\alpha_{1}+\alpha_{2})\widetilde{\mathcal{N}}\mathcal{N}\Phi+\alpha_{1}\mathcal{N}\Phi+\alpha_{2}\widetilde{\mathcal{N}}\Phi$ in model (C) start at order $u^{s-1}$. We equate to zero the coefficient of $u^{s}$ and obtain (40). The argument does not depend on $k$: all three operators $\mathcal{N}$, $\widetilde{\mathcal{N}}$, $\widetilde{\mathcal{N}}\mathcal{N}$ are polynomials in $D=d/du$ with constant term $1$, so for $\Phi\sim u^{s}$ we have $\mathcal{N}\Phi=\Phi+O(u^{s-1})$ and so on, and the integral part at order $u^{s}$ cancels exactly ($-\alpha\mathcal{N}\Phi+\alpha\Phi=O(u^{s-1})$ in (A), (B), and $-(\alpha_{1}+\alpha_{2})\widetilde{\mathcal{N}}\mathcal{N}\Phi+\alpha_{1}\mathcal{N}\Phi+\alpha_{2}\widetilde{\mathcal{N}}\Phi=(-(\alpha_{1}+\alpha_{2})+\alpha_{1}+\alpha_{2})\Phi+O(u^{s-1})=O(u^{s-1})$ in (C)). ∎

In the annuity model (B) all $k$ exponential modes grow (the symbol of the annihilator $(1-\theta\mu)^{k}$ has the unique root $\mu=1/\theta>0$). Hence the bounded solutions of the reduced ODE form a two-dimensional space spanned by $1$ and the power branch, and we obtain the asymptotics $\Psi(u)\sim Cu^{-\beta}$ from the ODE alone (Proposition 4), the coefficients of the power series being given by a recurrence analogous to (33). In the mixed model (C) the solution space of the reduced ODE (25) of order $k_{1}+k_{2}+2$ at the irregular point $u=\infty$ is wider than in the one-sided models. We introduce the symbol of the annihilator

$$A(\mu):=(1-\theta_{1}\mu)^{k_{1}}(1+\theta_{2}\mu)^{k_{2}},\qquad\text{so that}\quad\widetilde{\mathcal{N}}_{k_{1}}\mathcal{N}_{k_{2}}\,e^{\mu u}=A(\mu)\,e^{\mu u}.$$

###### Lemma 5 (fundamental set of model (C))

The $(k_{1}+k_{2}+2)$-dimensional space of formal solutions (Thomé series, generalized at repeated roots by fractional powers of $u$ in the exponent and logarithmic terms) of equation (25) at the irregular singular point $u=\infty$ splits into three groups:

- (a) two algebraic branches $u^{s}$, $s\in\{0,-\beta\}$, generated by the diffusion part $\mathcal{L}$ (Proposition 3),

- (b) $k_{1}$ solutions with leading exponential factor $e^{u/\theta_{1}}$ (exponentially growing), corresponding to the root $\mu=1/\theta_{1}$ of the symbol (41) of multiplicity $k_{1}$ (upward jumps),

- (c) $k_{2}$ solutions with leading exponential factor $e^{-u/\theta_{2}}$ (exponentially decaying), corresponding to the root $\mu=-1/\theta_{2}$ of multiplicity $k_{2}$ (downward jumps).

###### Proof

Here $k_{1},k_{2}\in\mathbb{N}$, so that $\widetilde{\mathcal{N}}_{k_{1}}\mathcal{N}_{k_{2}}$ is a differential operator of order $k_{1}+k_{2}$ with constant coefficients. We substitute $\Phi=e^{\mu u}v$ with $v\sim u^{\rho}$. By the Leibniz formula,

$$\widetilde{\mathcal{N}}_{k_{1}}\mathcal{N}_{k_{2}}[e^{\mu u}v]=e^{\mu u}A(\mu+D)v=e^{\mu u}\bigl(A(\mu)v+A^{\prime}(\mu)v^{\prime}+\cdots\bigr),$$

while

$$\mathcal{L}\Phi=e^{\mu u}\left[\frac{1}{2}\sigma^{2}\mu^{2}u^{\rho+2}+\mu(\sigma^{2}\rho+a)u^{\rho+1}+O(u^{\rho})\right].$$

The leading term is

$$\widetilde{\mathcal{N}}_{k_{1}}\mathcal{N}_{k_{2}}\mathcal{L}\Phi=\frac{1}{2}\sigma^{2}\mu^{2}A(\mu)u^{\rho+2}e^{\mu u}(1+O(u^{-1})),$$

whereas the remaining terms of (25) are of order $u^{\rho}e^{\mu u}$. For $\mu\neq 0$ the condition that the leading term vanish is equivalent to $A(\mu)=0$, i.e., $\mu=1/\theta_{1}$ or $\mu=-1/\theta_{2}$ with multiplicities $k_{1}$ and $k_{2}$. The first family of modes grows, and the second one decays. To the sector $\mu=0$ there correspond the two algebraic branches with the equation $s(\frac{1}{2}\sigma^{2}(s-1)+a)=0$ of Proposition 3.

The algebraic prefactor only refines the subdominant structure. For a simple root ($k_{i}=1$: then $A(\mu)=0$ but $A^{\prime}(\mu)\neq 0$ — for example, $A^{\prime}(1/\theta_{1})=-\theta_{1}(1+\theta_{2}/\theta_{1})^{k_{2}}\neq 0$), the next order $u^{\rho+1}$ gives $\frac{1}{2}\sigma^{2}\mu^{2}(\rho+2)A^{\prime}(\mu)=0$, whence $\rho=-2$. This agrees with the branch $e^{-u/\theta}u^{-2}$ of (48) (the case $k=1$, cf. [30]), and for $k_{1}=k_{2}=1$ we obtain the whole fundamental set $\{u^{0},\,u^{-\beta},\,e^{u/\theta_{1}}u^{-2},\,e^{-u/\theta_{2}}u^{-2}\}$ by a direct substitution. For a multiplicity $k_{i}\geq 2$ the root of the symbol becomes multiple, and the exact subexponential structure of the modes (the exponent $\rho$, possible logarithmic factors and fractional-exponential rank-lowering corrections) depends on the parameters. It is given by the standard theory of normal solutions (Thomé series) at an irregular singular point [32] (for second-order equations, see (23, Chapter 7), (31, Sect. 3.1)) and is inessential for our purposes: any such correction is $o(u)$ in the exponent, so the leading exponential factor $e^{\mu u}$ is preserved, and the sign of $\mathrm{Re}\,\mu$ — growth at $\mu=1/\theta_{1}$ and decay at $\mu=-1/\theta_{2}$, the only fact used in the selection — remains valid under any multiplicity. ∎

###### Remark 6

The exponent $\beta=2a/\sigma^{2}-1$ here and the exponent $\gamma=2a_{\kappa}/\sigma_{\kappa}^{2}$ in [30] (with $\kappa\in(0,1]$ the fraction of the reserve invested in the risky asset, so that $\gamma=2a/\sigma^{2}$ for $\kappa=1$) are one and the same object in different parametrizations: $\beta=\gamma-1$, and the power of $u$ in the tail is the same, $u^{-\beta}=u^{1-\gamma}$, and $\Phi^{\prime}(u)\sim D_{0}u^{-\gamma}$.

###### Lemma 6 (actual fundamental set)

Let $u=\infty$ be an irregular singular point of rank $1$ of a linear ODE of order $n$ with polynomial coefficients (such are all reduced equations of Sects. 4–5), and let $\mu_{1},\dots,\mu_{r}$ be the roots of its characteristic polynomial with multiplicities $n_{1},\dots,n_{r}$. Then, in any closed sector with vertex $u=\infty$ of sufficiently small opening containing the ray $[u_{0},\infty)$, there exists a fundamental set of solutions that splits into groups of $n_{i}$ solutions of the form $e^{\mu_{i}u+o(u)}$. To a simple root $\mu_{i}$ there corresponds a solution $y_{i}=e^{\mu_{i}u}u^{\rho_{i}}(1+o(1))$ whose formal Thomé series is its Poincaré asymptotic expansion, which can be differentiated termwise. A solution carrying a given asymptotic expansion is fixed up to terms subdominant on the ray (on the positive half-axis, exponentially small). In particular:

- (a) To the root $\mu=0$ of the equation for $G=\Phi^{\prime}$ of models (A) and (B) (the characteristic polynomials are $\mu(1+\theta\mu)^{k}$ and $\mu(1-\theta\mu)^{k}$), simple for all $k$, there corresponds the solution $G_{\mathrm{pow}}(u)=u^{-p}\bigl(\sum_{j<L}a_{j}u^{-j}+O(u^{-L})\bigr)$ for each $L\geq 1$, where the $a_{j}$ are the coefficients of the formal series of the corresponding model.

- (b) In model (C), equation (25), which contains no term with $\Phi^{(0)}$, is an equation of order $k_{1}+k_{2}+1$ for $G=\Phi^{\prime}$ with the characteristic polynomial $\mu A(\mu)$ and the simple root $\mu=0$. To it there corresponds the solution $G_{\mathrm{pow}}(u)=u^{-\beta-1}(1+o(1))$, and the algebraic branches of Lemma 5 correspond to the exact solution $\Phi\equiv 1$ and

  $$\Phi_{\beta}(u):=\beta\int_{u}^{\infty}G_{\mathrm{pow}}(v)\,dv=u^{-\beta}\bigl(1+o(1)\bigr),\qquad\Phi_{\beta}^{\prime}=-\beta\,G_{\mathrm{pow}}.$$

Since on $(0,\infty)$ the reduced equations have no singular points, we may extend the fundamental set to the whole half-line.

###### Proof

These are the classical asymptotic existence theorems for solutions at an irregular singular point. For pairwise distinct roots ($k=1$ or $k_{1}=k_{2}=1$), see (5, Chapter V, Sect. 4, Theorem 4.1), (12, Theorem VII-5-3), (32, Sects. 12–15). Theorem VII-5-3 of [12] (a Levinson-type theorem for systems with asymptotically constant coefficients and distinct eigenvalues) is used for the same purpose in (17, Sect. 8) and in [30].

We now verify the conditions of these theorems for the reduced equations. Their coefficients are polynomials in $u$ of degree at most $2$, the leading coefficient is proportional to $u^{2}$ and does not vanish on $(0,\infty)$. After division by the leading coefficient, we write an equation of order $n$ as the system $Y^{\prime}=\mathfrak{A}(u)Y$ for $Y=(y,y^{\prime},\dots,y^{(n-1)})$ with the matrix $\mathfrak{A}(u)=\mathfrak{A}_{0}+\mathfrak{A}_{1}u^{-1}+\mathfrak{A}_{2}u^{-2}$. Thus the point $u=\infty$ has Poincaré rank $1$, and $\mathfrak{A}_{0}$ is the companion matrix of the normalized characteristic polynomial (for the equation for $\Phi$ it is $\mathfrak{p}_{2}(\mu)$, see below), its eigenvalues being the roots $\mu_{i}$ with multiplicities $n_{i}$. All roots are real: $0$ and $-1/\theta$ in (A), $0$ and $1/\theta$ in (B), $0$, $1/\theta_{1}$, $-1/\theta_{2}$ in (C). The directions in which two exponentials $e^{\mu_{i}u}$, $e^{\mu_{j}u}$ with $\mu_{i}\neq\mu_{j}$ are comparable in modulus ($\operatorname{Re}((\mu_{i}-\mu_{j})u)=0$) are the rays $\arg u=\pm\pi/2$, and the positive half-axis lies strictly inside the sector $|\arg u|<\pi/2$, which contains no such rays. In the case of multiple roots, the formal system is first split into blocks corresponding to the distinct roots (the Hukuhara–Turrittin theorem, (32, Sect. 19)), and the splitting is realized analytically in a closed sector containing the ray by a transformation $Y=\Pi(u)Z$ with $\Pi(u)\sim\Pi_{0}+\Pi_{1}u^{-1}+\dots$, $\det\Pi_{0}\neq 0$ (32, Sects. 12–15, 18–19). The block of the simple root $\mu=0$ is one-dimensional: $z^{\prime}=b(u)z$ with $b(u)\sim\sum_{j\geq 1}b_{j}u^{-j}$, and its solution $z=u^{b_{1}}\exp\bigl(\int_{\infty}^{u}(b(v)-b_{1}v^{-1})\,dv\bigr)$ has a complete asymptotic expansion, termwise differentiable by virtue of the equation itself. The block of a multiple root $\mu_{i}$ has the form $z^{\prime}=(\mu_{i}I+B(u))z$, where after a rescaling of the Jordan blocks $\|B(u)\|\leq\varepsilon$ for $u\geq u_{0}(\varepsilon)$, so that all its solutions satisfy $|z(u)|=e^{\mu_{i}u+o(u)}$ (cf. the proof of Proposition 4). This suffices for all assertions of the lemma and their applications below: the fine structure of the modes of multiple roots (ramified modes with fractional powers of $u$ in the exponent, whose exponents do not exceed $1-1/n_{i}$, and logarithmic factors) is not used below, and the fact that inside the block of a multiple root the positive half-axis may be a ray of equal moduli for a pair of conjugate ramified modes does not affect the estimate $e^{\mu_{i}u+o(u)}$. For the equations of this paper the branching exponents are $1-2/n_{i}$ for $n_{i}\geq 3$, while for $n_{i}=2$ there is no branching (modes $e^{\mu_{i}u}u^{s}$ with exponents $s$ from a quadratic equation, and with a logarithmic factor if it has a multiple root). Indeed, the symbol of the equation for $\Phi$ has the form $u^{2}\mathfrak{p}_{2}(\mu)+u\mathfrak{p}_{1}(\mu)+\mathfrak{p}_{0}(\mu)$, where $A(\mu)$ is the symbol of the annihilator ($(1+\theta\mu)^{k}$ in (A), $(1-\theta\mu)^{k}$ in (B), (41) in (C)). By the Leibniz rule $\mathfrak{p}_{2}=\frac{1}{2}\sigma^{2}\mu^{2}A(\mu)$ and $\mathfrak{p}_{1}=\mu\bigl(aA(\mu)+\sigma^{2}\mu A^{\prime}(\mu)\bigr)$, so that at a root $\mu_{i}$ of the symbol $A$ of multiplicity $n_{i}$ the polynomial $\mathfrak{p}_{1}$ has a zero of order $n_{i}-1$, whereas $\mathfrak{p}_{0}(\mu_{i})\neq 0$ (for $n_{i}\geq 3$ this is $\alpha$ in the one-sided models and $\alpha_{1}(1+\theta_{2}\mu_{i})^{k_{2}}$ or $\alpha_{2}(1-\theta_{1}\mu_{i})^{k_{1}}$ in model (C), where $\alpha_{1},\alpha_{2}>0$ is essential). The balance $u^{2}(\mu-\mu_{i})^{n_{i}}\sim\mathfrak{p}_{0}(\mu_{i})$ gives $\mu-\mu_{i}\sim u^{-2/n_{i}}$, and the term $u\mathfrak{p}_{1}$ is subdominant for $n_{i}\geq 3$. On the positive half-axis, the term with a smaller $\mu_{j}$ is maximally subdominant relative to the one with a larger $\mu_{i}$, that is, the half-axis is a Stokes line in the sense of Borel summation (Remark 5). On a ray, a solution with a given asymptotic expansion is determined only up to terms subdominant on it: the difference of two solutions with the same expansion has zero power expansion and is therefore subdominant. The continuation to $(0,\infty)$ is possible since the leading coefficient does not vanish there.

For the equations of models (A) and (B) the characteristic polynomials are $\mu(1\pm\theta\mu)^{k}$, the root $\mu=0$ is simple, and the next order of the dominant balance gives $\rho=-p$ (Sect. 5.2, and in model (B) the same computation goes through with the replacement $\theta\mapsto-\theta$ in the coefficients of the annihilator). In model (C), the absence of the term with $\Phi^{(0)}$ was noted after Theorem 4.3. The characteristic polynomial $\mu^{2}A(\mu)$ of the equation for $\Phi$ (Lemma 5), after passing to $G=\Phi^{\prime}$, becomes $\mu A(\mu)$ with the simple root $\mu=0$, and the exponent $-\beta-1$ of the branch $G_{\mathrm{pow}}$ corresponds to the branch $s=-\beta$ for $\Phi$ (Proposition 3). We integrate the asymptotic expansion of $G_{\mathrm{pow}}$ over $(u,\infty)$ (legitimate for $\beta>0$) and obtain (42). The function $\Phi_{\beta}$ satisfies the equation for $\Phi$, because its derivative satisfies the equation for $G$. ∎

###### Proposition 4 (realization of the power branch)

Let (A1)–(A2) hold, and, in model (C), also (A3). Then in each of the three models the coefficient $c_{\beta}$ of the power branch $\Phi_{\beta}$ in the expansion of the physical solution in the actual fundamental set of Lemma 6 is nonzero, and

$$\Psi(u)\sim C_{k}\,u^{-\beta},\qquad u\to\infty,\qquad C_{k}=-c_{\beta}>0,\qquad\beta=\frac{2a}{\sigma^{2}}-1.$$

In model (A) we also have, for each $L$, $\Psi(u)=C_{k}u^{-\beta}\bigl(\sum_{j<L}\frac{\beta}{\beta+j}\,a_{j}u^{-j}+O(u^{-L})\bigr)$, where the $a_{j}$ are the coefficients of the formal series (for $k=2$, from (33)).

###### Proof

By Theorems 4.1–4.3 the function $G=\Phi^{\prime}$ satisfies the reduced equation for $G$ on $(0,\infty)$ and is therefore a linear combination of the actual fundamental set of Lemma 6. Integrating, we find that $\Phi$ is a linear combination of a constant, the branch $\Phi_{\beta}$ (in models (A), (B) we define it by the same formula (42) from the corresponding $G_{\mathrm{pow}}$), and the exponential modes. The growing modes ($e^{u/\theta+o(u)}$ in (B), $e^{u/\theta_{1}+o(u)}$ in (C)) are excluded by the boundedness of $\Phi$. To see this, we write the equation for $\Phi$ (of order $K+2$, with the same growing group as that of the equation for $G$) as the system $Y^{\prime}=\mathfrak{A}(u)Y$ for $Y=(\Phi,\Phi^{\prime},\dots,\Phi^{(K+1)})$. The analytic block diagonalization in a sector containing the ray (32, Sects. 12–15, 18–19), $Y=\Pi(u)Z$ with $\Pi(u)=\Pi_{0}+O(u^{-1})$, $\det\Pi_{0}\neq 0$, separates the growing block $z^{\prime}=(\mu I+B(u))z$ with $\mu=1/\theta$ (respectively $1/\theta_{1}$), where after a suitable rescaling of the Jordan blocks $\|B(u)\|\leq\varepsilon$ for $u\geq u_{0}(\varepsilon)$. Then $\frac{d}{du}|z|^{2}=2\langle z,(\mu I+B(u))z\rangle\geq 2(\mu-\varepsilon)|z|^{2}$, whence $|z(u)|\geq e^{(\mu-\varepsilon)(u-u_{0})}|z(u_{0})|$ for every nonzero solution of the block, and hence $|Y(u)|\geq c\,e^{(\mu-\varepsilon)u}$ for every solution $\Phi_{\mathrm{g}}$ with a nonzero growing component. On the other hand, if such $\Phi_{\mathrm{g}}$ were bounded on $[u_{0},\infty)$, then so would its derivatives: the normalized coefficients of the equation are bounded for $u\geq u_{0}$, and by the interpolation inequality on the intervals $[x,x+1]$ (here $\|\cdot\|$ is the uniform norm on such an interval, and the constants do not depend on $x$), $\|\Phi_{\mathrm{g}}^{(j)}\|\leq\eta\|\Phi_{\mathrm{g}}^{(K+2)}\|+C_{\eta}\|\Phi_{\mathrm{g}}\|$, $0<j<K+2$, so that, together with the equation (all the interval norms are finite), $\|\Phi_{\mathrm{g}}^{(K+2)}\|\leq C\|\Phi_{\mathrm{g}}\|$ with a constant independent of $x$ — in contradiction with the growth of $|Y|$. Thus the growing component of a bounded solution vanishes, whatever the logarithmic factors and the complex exponents inside the block may be, and the bounded solutions are exactly the linear combinations of a constant, the branch $\Phi_{\beta}$, and the decaying modes. The decaying modes have the form $e^{-u/\theta+o(u)}$ (in (C): $e^{-u/\theta_{2}+o(u)}$) and are therefore $O(e^{-\delta u})$ for some $\delta>0$. In all three models this yields

$$\Phi=c_{0}+c_{\beta}\Phi_{\beta}+O(e^{-\delta u}),$$

and in model (B) there are no decaying modes and the remainder is absent. From $\Phi(\infty)=1$ it follows that $c_{0}=1$, i.e., $\Psi=-c_{\beta}\Phi_{\beta}+O(e^{-\delta u})$. We still need to prove that $c_{\beta}\neq 0$.

*Model (B).* The solutions bounded as $u\to\infty$ form $\mathrm{span}\{1,\Phi_{\beta}\}$, and $\Phi=1+c_{\beta}\Phi_{\beta}$. If $c_{\beta}=0$, then $\Phi\equiv 1$, which contradicts $\Phi(0+)=0$ (and $\Psi>0$). Thus $c_{\beta}\neq 0$.

*Models (A), (C).* If $c_{\beta}=0$, then $\Psi=O(e^{-\delta u})$. This contradicts the power-law lower bound (17, Proposition 4.1): if $c<0$ or the downward jumps are unbounded, then there exists a $\beta_{*}>0$ such that $\liminf_{u\to\infty}u^{\beta_{*}}\Psi(u)>0$. In model (C) the conditions of that proposition are satisfied for any $c$, including $c=0$: the risk process is a compound Poisson process with drift and jumps of both signs, as in [17], and the downward jumps $\xi^{(2)}\sim\Gamma(k_{2},\theta_{2})$ are unbounded. Model (A) does not satisfy the standard assumption of [17] about jumps of both signs, but the proof of Proposition 4.1 of [17] does not use upward jumps: it relies only on the fact that a jump together with the drift contribution before it is not bounded from below (in model (A) this is provided by the unbounded claims $\xi\sim\Gamma(k,\theta)$), and on the Brownian factor between the jumps. Therefore it carries over verbatim to model (A). For jumps with a finite moment of order $\beta$ we also obtain, from (14, Theorem 1.1), $0<\liminf_{u\to\infty}u^{\beta}\Psi(u)\leq\limsup_{u\to\infty}u^{\beta}\Psi(u)<\infty$. Power-law lower bounds were also obtained in [18] (general models with investments) and, for model (A), in [7] (exponential jumps) and [26].

*The sign and the expansion.* From $\Psi\geq 0$ and $\Phi_{\beta}>0$ for large $u$ it follows that $-c_{\beta}\geq 0$, hence $C_{k}:=-c_{\beta}>0$ in all three models, which gives (43). In model (A), the termwise integration of the asymptotic expansion of $G_{\mathrm{pow}}$ over $(u,\infty)$, legitimate for power-law asymptotics with exponents $p+j>1$, gives $\Phi_{\beta}=\beta\sum_{j<L}\frac{a_{j}}{\beta+j}u^{-\beta-j}+O(u^{-\beta-L})$, whence the complete expansion follows, and the amplitude $\varpi$ of Theorem 5.1 equals $\beta C_{k}$. ∎

For one-sided models the asymptotics $\Psi(u)\sim Cu^{-\beta}$, $C>0$, is known for general claim distributions: in model (A) under $\mathbb{E}[\xi^{\beta}]<\infty$ (29, Theorem 1), in model (B) under $\mathbb{E}[\xi]<\infty$ (27, Theorem 1), and, under $\mathbb{E}[\xi^{\beta}]<\infty$, (14, Theorem 1.1). Proposition 4 gives for them (for Erlang-distributed claims) a different proof of the asymptotic part. The smoothness, the value of $\Phi(0+)$, and the lower bound are taken from [17, 27, 29]. For the mixed model the asymptotics with $C>0$ are also known: they follow from (3, Theorem 2.1) (the Cramér-type condition on the logarithm of the price of the risky asset with root $\beta$, the moment conditions, and the absolute continuity of its law are satisfied, see also [22] and, for independent Lévy processes, (25, Theorem 3.2)), whereas for a general Lévy return process with jumps of both signs, only two-sided estimates of order $u^{-\beta}$ were established in (14, Theorem 1.1). Analytically it was obtained for $k_{1}=k_{2}=1$ [17] and, for rational Laplace transforms, for $\beta\in(0,1)$, $c\neq 0$ [1]. Proposition 4 gives an analytical proof for all $k_{1},k_{2}$, $\beta>0$, $c\in\mathbb{R}$, in which, apart from smoothness and the boundary condition $\Phi(\infty)=1$ (Sect. 2), only the power-law lower bound (17, Proposition 4.1) is taken from probabilistic results (the nonvanishing of $c_{\beta}$). The new element is the complete expansion up to a constant factor $C$ in all three models (in model (A) with $k=1$ it was obtained in [30]).

###### Theorem 5.2 (the physical solution and its tail, model (C))

Under assumptions (A1)–(A3) the physical survival function $\Phi$ of model (C) is singled out in terms of the actual fundamental set (Lemmas 5, 6) as follows: the coefficients of all $k_{1}$ growing branches $e^{u/\theta_{1}+o(u)}$ vanish (the boundedness of $\Phi$), the coefficient of the constant branch is $1$ (the condition $\Phi(\infty)=1$), and the coefficient $c_{\beta}$ of the power branch is nonzero (Proposition 4), so that

$$\Psi(u)\sim C\,u^{-\beta},\qquad u\to\infty,\quad C=-c_{\beta}>0,\quad\beta=\frac{2a}{\sigma^{2}}-1,$$

with the same exponent as in the one-sided models, while the contribution of the $k_{2}$ decaying branches is $O(e^{-(1/\theta_{2}-\varepsilon)u})$ for any $\varepsilon>0$.

###### Proof

The growing branches $e^{u/\theta_{1}+o(u)}$ are excluded by the boundedness of $\Phi\in[0,1]$ — this is the feature distinguishing models (B) and (C) from model (A): the upward-jump operator $\mathcal{I}_{k_{1}}$ generates $k_{1}$ growing modes, and all of them are cut off. After their exclusion, $\Phi=c_{0}+c_{\beta}\Phi_{\beta}+O(e^{-(1/\theta_{2}-\varepsilon)u})$ (for a multiplicity $k_{2}\geq 2$ the decaying modes contain ramified corrections $e^{o(u)}$, hence the $\varepsilon$ in the remainder). The condition $\Phi(\infty)=1$ gives $c_{0}=1$, and then $\Psi=1-\Phi=-c_{\beta}u^{-\beta}(1+o(1))+O(e^{-(1/\theta_{2}-\varepsilon)u})$. From $\Psi\geq 0$ and $\Phi_{\beta}>0$ for large $u$ it follows that $c_{\beta}\leq 0$, while $c_{\beta}\neq 0$ is given by Proposition 4, which yields (44). The reduced ODE expresses only a necessary condition (Remark 2): its $(k_{1}+k_{2}+2)$-dimensional solution space is wider than that of the original IDE, and the data at infinity (the boundedness, $\Phi(\infty)=1$) fix only $k_{1}+1$ degrees of freedom. The IDE itself determines which of the $k_{2}$ subdominant modes enter the physical $\Phi$ and what the amplitude $c_{\beta}$ is: this is fixed by at most $k_{2}$ effective conditions (27) of Proposition 1 (Remark 3) and by the behavior at $u=0$: for $c<0$ by the condition $\Phi(0+)=0$, for $c>0$ by boundedness, which excludes the mode (46) (Proposition 5), and for $c=0$ by boundedness at zero (Remark 7). ∎

As in model (A), we obtain a complete asymptotic expansion up to a constant factor $C$. The root $\mu=0$ is simple, so the formal Thomé series $G_{\mathrm{pow}}=u^{-\beta-1}\sum_{j\geq 0}a_{j}u^{-j}$ with $a_{0}=1$ and coefficients uniquely computed by the recurrence of the equation for $G=\Phi^{\prime}$ (in normalized form the factor multiplying $a_{j}$ in it equals $-j/\bigl((-\theta_{1})^{k_{1}}\theta_{2}^{k_{2}}\bigr)\neq 0$ for $j\geq 1$, as in Proposition 2) is its asymptotic expansion (Lemma 6), and the termwise integration, as in the proof of Proposition 4, gives $\Psi(u)=Cu^{-\beta}\bigl(1+\sum_{1\leq j<L}\frac{\beta a_{j}}{\beta+j}u^{-j}\bigr)+O(u^{-\beta-L})$ for any $L\geq 1$. The same is true in model (B), where $\Psi=-c_{\beta}\Phi_{\beta}$ exactly.

### 5.4 The singular point $u=0$ in the mixed model

###### Proposition 5 (behavior at the singular point $u=0$, model (C))

Let $c\neq 0$. The point $u=0$ is an irregular singular point of rank 1 of the reduced ODE (25): the leading coefficient is proportional to $u^{2}$, while the coefficient of $\Phi^{(M-1)}$, $M:=k_{1}+k_{2}+2$, is nonzero at zero. Formal power solutions $u^{\nu}\sum_{n\geq 0}b_{n}u^{n}$ exist for $\nu=0,1,\dots,k_{1}+k_{2}$ — the lowest-order condition is the indicial equation

$$\nu(\nu-1)\cdots\bigl(\nu-(k_{1}+k_{2})\bigr)=0,$$

and they form a $(k_{1}+k_{2}+1)$-parameter family. The convergent series form a subspace of it whose dimension is at least $K=k_{1}+k_{2}$ and which contains the constant. The dimension equals $K$ exactly when at least one formal series diverges. In that case (the factorially growing solution of the recurrence gives $|b_{n+1}/b_{n}|\sim n\sigma^{2}/(2|c|)$, a Gevrey class of order $1$) the divergent tails of all formal solutions are proportional. In either case, since $K=k_{1}+k_{2}\geq 2$, there exist nonconstant solutions analytic at zero (and entire, because the equation has no other finite singular points). The solution corresponding to the formal solution of exponential type has an essential singularity at zero,

$$\Phi_{\mathrm{irr}}(u)=u^{1-\beta}\exp\Bigl(\frac{2c}{\sigma^{2}u}\Bigr)\bigl(1+o(1)\bigr),\qquad u\to 0+.$$

For $c>0$ it grows without bound and is excluded by the boundedness of $\Phi$, while for $c<0$ it is exponentially small together with all its derivatives and is not ruled out by any regularity condition. The limit $u\to 0+$ in the IDE (7) gives the boundary relation

$$c\,\Phi^{\prime}(0+)=(\alpha_{1}+\alpha_{2})\Phi(0+)-\alpha_{1}\,\mathcal{I}_{k_{1}}\Phi(0).$$

For $c<0$ we have $\Phi(0+)=0$ (property (iii) of Sect. 2), and then (47) determines $\Phi^{\prime}(0+)=\alpha_{1}\mathcal{I}_{k_{1}}\Phi(0)/|c|>0$. For $c>0$, from (47), $\Phi^{\prime}\geq 0$ and $\alpha_{1}>0$ it follows that $\Phi(0+)\geq\alpha_{1}\mathcal{I}_{k_{1}}\Phi(0)/(\alpha_{1}+\alpha_{2})>0$.

###### Proof

The leading coefficient of the ODE (25) is $(-1)^{k_{1}}\frac{1}{2}\sigma^{2}\theta_{1}^{k_{1}}\theta_{2}^{k_{2}}u^{2}$, and the coefficient of $\Phi^{(M-1)}$ at zero is $(-1)^{k_{1}}c\,\theta_{1}^{k_{1}}\theta_{2}^{k_{2}}$ (the contribution of the drift $(au+c)\Phi^{\prime}$ through the leading term of the annihilator). They share the sign factor. The normalized coefficient of $\Phi^{(M-1)}$ has a second-order pole at zero. Hence, by the Fuchs criterion, the point is irregular, and after the substitution $t=1/u$ the exponential factor is linear in $t$, i.e., the rank is $1$. Substituting $\Phi\sim u^{\nu}$, we find the lowest order $u^{\nu-(M-1)}$ given by a single term $c\Phi^{(M-1)}$, which yields (45). For $\nu\in\{0,\dots,k_{1}+k_{2}\}$ the coefficients $b_{0},\dots,b_{k_{1}+k_{2}}$ are free, while for $n>k_{1}+k_{2}$ the principal part of the recurrence has the form $c\,n^{\underline{M-1}}\,b_{n}=-\frac{1}{2}\sigma^{2}(n-1)^{\underline{M}}\,b_{n-1}+\dots$ ($x^{\underline{m}}$ is the falling factorial), whence $b_{n}/b_{n-1}\sim-n\sigma^{2}/(2c)$ for solutions of the recurrence that contain the factorially growing component. The constant $\Phi\equiv 1$ is an exact solution, because the term in $\Phi^{(0)}$ is absent. The dimension of the subspace of convergent series is given by the Malgrange index theorem [21]: if $\mathcal{T}=\sum_{i=0}^{M}t_{i}(u)D^{i}$ is an operator with coefficients holomorphic at zero, $t_{M}\not\equiv 0$, and $\operatorname{ord}t_{i}$ is the order of the zero of $t_{i}$ at $u=0$ ($\operatorname{ord}0=+\infty$), then $\mathcal{T}$ is Fredholm both on $\mathbb{C}[[u]]$ and on the convergent power series $\mathbb{C}\{u\}$, with the indices

$$\chi(\mathcal{T},\mathbb{C}[[u]])=\max_{0\leq i\leq M}\bigl(i-\operatorname{ord}t_{i}\bigr),\qquad\chi(\mathcal{T},\mathbb{C}\{u\})=M-\operatorname{ord}t_{M},$$

and their difference equals the irregularity of the point $u=0$. For the operator of equation (25) we have $\operatorname{ord}t_{M}=2$, $\operatorname{ord}t_{M-1}=0$ (the coefficient $(-1)^{k_{1}}c\,\theta_{1}^{k_{1}}\theta_{2}^{k_{2}}\neq 0$ for $c\neq 0$) and $\operatorname{ord}t_{i}\geq 0$ for $i<M-1$, so that $\chi(\mathbb{C}[[u]])=M-1=k_{1}+k_{2}+1$, $\chi(\mathbb{C}\{u\})=M-2=k_{1}+k_{2}$, and the irregularity equals $1$ (the unique exponential mode (46) of rank $1$, and the Newton polygon has one sloping edge of length $1$ and slope $1$). This agrees with a direct count: on $\mathbb{C}[[u]]$ we find the operator surjective (the coefficient $c\,n^{\underline{M-1}}$ of the leading unknown $b_{n}$ is nonzero for $n\geq M-1$), and its kernel has dimension $k_{1}+k_{2}+1$. The dimension of the kernel on $\mathbb{C}\{u\}$ is therefore at least the index $k_{1}+k_{2}$. It equals $k_{1}+k_{2}$ exactly when the kernel on $\mathbb{C}\{u\}$ is strictly smaller than the kernel on $\mathbb{C}[[u]]$, that is, when at least one formal series diverges. In this case the divergent tails of all formal solutions are proportional to a single factorially growing tail, and the divergence is governed by one linear functional of the free parameters $b_{0},\dots,b_{k_{1}+k_{2}}$ (the Stokes multiplier). An index count alone cannot rule out the vanishing of the Stokes multiplier: when the irregularity equals $1$ all formal series may converge (as for the operator $(u^{2}D+1)D$). For (25) this would mean the convergence of all $k_{1}+k_{2}+1$ formal series. At none of the tested parameter values is this observed (for $k=1$ in model (A) the divergence for generic parameters was noted in [30]). However, we do not have a proof for all parameter values (for fixed $k_{1},k_{2}$ and the sign of $c$, the set of parameters at which all the series converge is the zero set of the Stokes multiplier, apparently analytic in the parameters, and the fact that it is a proper subset of this component would follow from a single rigorously established example of divergence in it).

For the solution with an essential singularity we substitute $\Phi=e^{S}$ with $S=\lambda/u+m\ln u$. The two leading terms $\frac{1}{2}\sigma^{2}u^{2}\Phi^{(M)}+c\Phi^{(M-1)}$ give, in the most singular order $u^{2-2M}$, a factor proportional to $\lambda^{M-1}(2c-\lambda\sigma^{2})$, whence $\lambda=2c/\sigma^{2}$. Equivalently, for $y=\Phi^{(M-1)}$ the balance $\frac{1}{2}\sigma^{2}u^{2}y^{\prime}+cy=0$ integrates exactly: $y=\exp(2c/(\sigma^{2}u))$. The next order $u^{3-2M}$ receives contributions from the term $m\,u^{-1}$ of $S^{\prime}$, the terms $\binom{M}{2}S^{\prime M-2}S^{\prime\prime}$ and $\binom{M-1}{2}S^{\prime M-3}S^{\prime\prime}$ of the expansions of $\Phi^{(M)}/\Phi$ and $\Phi^{(M-1)}/\Phi$, the term $(M-2)\sigma^{2}u\,\Phi^{(M-1)}$ from the Leibniz rule, and the drift $au\,\Phi^{(M-1)}$. Their sum vanishes at $m=2-2a/\sigma^{2}=1-\beta$, independently of $k_{1}$, $k_{2}$, which gives (46). The relation (47) is the limit of (7) as $u\to 0+$: by property (iv) of Sect. 2, the derivatives $\Phi^{\prime}$, $\Phi^{\prime\prime}$ are bounded, so that $\frac{1}{2}\sigma^{2}u^{2}\Phi^{\prime\prime}\to 0$ and $au\Phi^{\prime}\to 0$, while $\mathcal{J}_{k_{2}}\Phi(u)\to 0$. The limit $\Phi^{\prime}(0+)$ exists because $\Phi^{\prime\prime}$ is bounded (property (iv), $c\neq 0$), so $\Phi^{\prime}$ is Lipschitz on $(0,1)$. For $c>0$ the growing mode (46) is excluded by boundedness. The assertions about $\Phi(0+)$ follow from (47) immediately: for $c>0$ and $\Phi(0+)=0$ we would have $c\Phi^{\prime}(0+)=-\alpha_{1}\mathcal{I}_{k_{1}}\Phi(0)<0$ contrary to $\Phi^{\prime}\geq 0$. ∎

###### Remark 7

For $c=0$ the coefficient of $\Phi^{(M-1)}$ vanishes at $u=0$, the Fuchs condition holds, and the point $u=0$ becomes a regular singular one: all solutions are convergent Frobenius series (possibly with logarithms), and the mode (46) is absent. The indicial equation has the roots $0,1,\dots,k_{1}+k_{2}-1$ and two roots $\nu_{-}<0<\nu_{+}$ of the quadratic trinomial $\sigma^{2}\nu^{2}+(2a-\sigma^{2})\nu-2(\alpha_{1}+\alpha_{2})$. The root $\nu_{-}$ corresponds to the branch $u^{\nu_{-}}$, unbounded at the origin and therefore excluded. The physical solution is bounded and is therefore a combination of the Frobenius branches with exponents $0,1,\dots,k_{1}+k_{2}-1$ and $\nu_{+}$: $\Phi(u)=\Phi(0+)+O(u^{\min(1,\nu_{+})}|\ln u|)$. After termwise differentiation of the Frobenius expansions, $u\Phi^{\prime}(u)\to 0$ and $u^{2}\Phi^{\prime\prime}(u)\to 0$ as $u\to 0+$. The limit in (7) gives $(\alpha_{1}+\alpha_{2})\Phi(0+)=\alpha_{1}\mathcal{I}_{k_{1}}\Phi(0)$, i.e., $\Phi(0+)=\alpha_{1}\mathcal{I}_{k_{1}}\Phi(0)/(\alpha_{1}+\alpha_{2})>0$: survival from zero initial capital is possible only if the first jump is directed upward. The first part of property (iv), the boundedness of the derivatives, does not apply here: for $\nu_{+}<1$, i.e., for $a>\alpha_{1}+\alpha_{2}$, the derivatives $\Phi^{\prime}$, $\Phi^{\prime\prime}$ are unbounded near zero. For $c=0$ the IDE (7) is then an Euler-type equation $\frac{1}{2}\sigma^{2}u^{2}\Phi^{\prime\prime}+au\Phi^{\prime}-\bar{\alpha}\Phi=-h$ with $\bar{\alpha}:=\alpha_{1}+\alpha_{2}$ and $h:=\alpha_{1}\mathcal{I}_{k_{1}}\Phi+\alpha_{2}\mathcal{J}_{k_{2}}\Phi$. Here $h$ is bounded and nondecreasing, as a sum of convolutions of a nondecreasing function $\Phi$. For $u>0$ the inequality $h(u)-h(0)\geq\alpha_{2}\mathcal{J}_{k_{2}}\Phi(u)>0$ holds and, by Lemma 1, $h^{\prime}=\alpha_{1}(I_{k_{1}}-I_{k_{1}-1})/\theta_{1}+\alpha_{2}(J_{k_{2}-1}-J_{k_{2}})/\theta_{2}$, so that $|h^{\prime}|\leq\alpha_{1}/\theta_{1}+\alpha_{2}/\theta_{2}$ since $0\leq\Phi\leq 1$, and $h$ is Lipschitz (the boundedness of $\Phi^{\prime}$ is not needed for this). The unique bounded solution of this Euler-type equation is given by

$$\Phi(u)=\frac{2}{\sigma^{2}(\nu_{+}-\nu_{-})}\Bigl[u^{\nu_{-}}\!\int_{0}^{u}x^{-\nu_{-}-1}h(x)\,dx+u^{\nu_{+}}\!\int_{u}^{\infty}x^{-\nu_{+}-1}h(x)\,dx\Bigr],$$

whence, taking into account $-\nu_{-}\nu_{+}=2\bar{\alpha}/\sigma^{2}$, $\Phi(u)=h(0)/\bar{\alpha}+\frac{2H}{\sigma^{2}(\nu_{+}-\nu_{-})}\,u^{\nu_{+}}+O(u)$, where $H=\int_{0}^{\infty}x^{-\nu_{+}-1}\bigl(h(x)-h(0)\bigr)\,dx>0$ for $\nu_{+}<1$. This expansion also gives the value $\Phi(0+)=h(0)/\bar{\alpha}$. For $\nu_{+}=1$ the growth of $\Phi^{\prime}$ is logarithmic, and for $1<\nu_{+}<2$, $\Phi^{\prime}$ stays bounded, while $\Phi^{\prime\prime}$, in general, does not.

###### Remark 8

In Theorem 5.2, after excluding the growing modes and normalizing $c_{0}=1$, there remain $k_{2}+1$ unknowns: the amplitude $c_{\beta}$ and the coefficients of the $k_{2}$ decaying modes, and they are not determined by the reduced ODE. They are fixed by at most $k_{2}$ effective conditions (27) (Proposition 1, Remark 3), i.e., by a return to the IDE, and by one condition at zero: $\Phi(0+)=0$ for $c<0$, boundedness for $c>0$ (the exclusion of the mode (46)) and for $c=0$ (the exclusion of the branch $u^{\nu_{-}}$, Remark 7). For $k_{1}=k_{2}=1$ (exponential jumps of both signs) a complete description of the solution space and the asymptotics with $C>0$ are given in (17, Sects. 7–8). The exact solution through Heun functions [30] refers to the one-sided model (A) with exponentially distributed claims. For general $k_{1},k_{2}$, an explicit solution of the connection problem between $u=0$ and $u=\infty$ — the computation of the coefficients $c_{\beta}$ and $C_{k}$ themselves — remains open. This affects neither the exponent $\beta$ nor the positivity of $C_{k}$ (Proposition 4).

## 6 Test cases

For $k=1$: $\mathcal{N}(f)=f+\theta f^{\prime}$ and $J_{1}(u)=\theta^{-1}\int_{0}^{u}\Phi(u-y)e^{-y/\theta}\,dy$. The formula of Theorem 4.1 for $k=1$ gives an ODE of order $3$ for $\Phi$ or, equivalently, of order $2$ for $G=\Phi^{\prime}$:

$$\frac{1}{2}\sigma^{2}\theta u^{2}G^{\prime\prime}+\Bigl(\frac{1}{2}\sigma^{2}u^{2}+\theta(\sigma^{2}u+au+c)\Bigr)G^{\prime}+\bigl(\theta a+au+c-\theta\alpha\bigr)G=0,$$

which coincides with equation (13) of [7] and admits an exact solution through Heun functions, as shown in [30]. We use this as a consistency check of the formulas of Theorem 4.1 in the simplest case.

For $k=2$ the operator is $\mathcal{N}(f)=f+2\theta f^{\prime}+\theta^{2}f^{\prime\prime}$. By Theorem 4.1:

$$\displaystyle g_{4}(u) \displaystyle=\frac{1}{2}\sigma^{2}\theta^{2}u^{2},$$

$$\displaystyle g_{3}(u) \displaystyle=\sigma^{2}\theta u^{2}+\theta^{2}(2\sigma^{2}u+au+c),$$

$$\displaystyle g_{2}(u) \displaystyle=\frac{1}{2}\sigma^{2}u^{2}+2\theta(\sigma^{2}u+au+c)+\theta^{2}(\sigma^{2}+2a-\alpha),$$

$$\displaystyle g_{1}(u) \displaystyle=2\theta a+au+c-2\theta\alpha,$$

which agrees with the coefficients of (28). By Theorem 5.1 and Proposition 4, $\Psi(u)\sim C_{2}u^{-\beta}$ with $C_{2}>0$, and we compute the coefficients of the complete expansion from the recurrence (33): $a_{1}=2(c-2\alpha\theta)/\sigma^{2}$, $a_{2}=-2(3a\alpha\theta^{2}-4\alpha^{2}\theta^{2}+4\alpha c\theta-c^{2})/\sigma^{4}$ (Remark 4).

For $k_{1}=k_{2}=1$ the operator form (25) gives an ODE of order $4$ for $\Phi$ (of order $3$ for $G$), which for $\theta_{1}=\theta_{2}$ coincides with the expanded form (26). This case agrees with equation (7.2) for $G=\Phi^{\prime}$ of the mixed model in [17] for exponential jumps with arbitrary $\theta_{1}$, $\theta_{2}$ (up to an overall sign and a renumbering of the indices: there, index 1 corresponds to downward jumps), which provides a consistency check for Theorem 4.3.

## 7 Discussion

In this paper we carried out the reduction of the IDE to a linear ODE as a necessary consequence for all three variants of the risk model with investments and Erlang-distributed jumps. The main results:

- (i) We constructed annihilating operators $\mathcal{N}$ and $\widetilde{\mathcal{N}}$ of order $k$ that explicitly eliminate the nonlocal integral in the IDE.

- (ii) The coefficients of the resulting ODEs are given in closed form in terms of binomial coefficients for the one-sided models and for the mixed model with $k_{1}=k_{2}$ (in the general case, through the composition of operators). For $k_{1}=k_{2}$ the equation of the mixed model coincides with equation (6) of Antipov [1] for densities with rational Laplace transform. The remaining equations follow from the same construction.

- (iii) We established the exponent of the power branch $\beta=2a/\sigma^{2}-1$, independent of $k$, and proved the realization of the tail $\Psi(u)\sim C_{k}u^{-\beta}$, $C_{k}>0$, for all $k$ and all $\beta>0$ (Proposition 4). For the one-sided models this gives a different proof of the asymptotic part of the results [14, 27, 29] (in the annuity model, without any external tail bound, from the ODE and the condition $\Phi(0+)=0$, and in non-life insurance with the power-law lower bound (17, Proposition 4.1)). For the mixed model it gives an analytical proof, with the same lower bound, of a result known from the probabilistic approach [3, 22, 25], extending [17] to Erlang-distributed jumps and [1] to $\beta\geq 1$ and $c=0$. In all three models we obtained a complete asymptotic expansion up to a multiplicative constant $C_{k}$ (for non-life insurance it was known for $k=1$ from [30], and for $k=2$ we give its coefficients by an explicit recurrence).

- (iv) For the mixed model (C) we classified the fundamental set at $u=\infty$. The boundedness of the physical solution excludes the $k_{1}$ growing modes, and the remaining connection coefficients are fixed by at most $k_{2}$ effective conditions of Proposition 1 (Remark 3) and one condition at zero: $\Phi(0+)=0$ for $c<0$, boundedness for $c>0$ (the exclusion of the mode (46)) and for $c=0$ (the exclusion of the unbounded Frobenius branch).

- (v) We obtained a converse criterion for bounded solutions: IDE $\Leftrightarrow$ ODE together with the vanishing of the residual of the IDE and its derivatives up to order $K-1$ at zero (here $K$ is the order of the annihilator, and the number of effective conditions is at most $k$, zero, and at most $k_{2}$ in models (A), (B), (C) respectively, Remark 3), generalizing the relation $c\Phi^{\prime}(0+)=\alpha\Phi(0+)$ of [30].

Natural directions for further work are: (a) explicit solutions (analogues of the Heun functions) and the computation of the constants $C_{k}$ for $k\geq 2$, (b) the asymptotics as $u\to 0+$ and the summation of divergent series at zero (a Gevrey class of order $1$, cf. [30]), (c) weakening the smoothness conditions (A2) in the spirit of [29] for distributions with a less regular density, and (d) for the mixed model (C), an explicit solution of the connection problem between $u=0$ and $u=\infty$ (Remark 8) and the structure of ramified modes at multiple roots of the symbol.

## Declarations

#### Conflict of interest.

The author declares no conflict of interest.

#### Availability of data and materials.

No datasets were generated or analyzed during the current study.
