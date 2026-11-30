---
url: https://arxiv.org/abs/2611.10284v1
published: 2026-11-06T22:30:04+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# Memoryless BFGS on a nonsmooth convex function: two new results

We extend the analysis of Asl and Overton [2] for memoryless BFGS (also known as L-BFGS-1) using an Armijo-Wolfe line search and applied to the nonsmooth convex function $f(x)=a\lvert x^{(1)}\rvert+\sum_{i=2}^{n}x^{(i)}$, where $n\geq 2$ and $a\geq\sqrt{n-1}$. This function is unbounded below, so the method is successful if it generates function values diverging to $-\infty$, and fails otherwise. For scaled L-BFGS-1, we sharpen the sufficient condition for failure in [2] from $a\geq 2\sqrt{n-1}$ to $a\geq\sqrt{3(n-1)}$.

For the unscaled version, we prove success for every $a$: either the method generates a direction along which no Armijo-Wolfe step exists, certifying unboundedness below, or its function values diverge to $-\infty$.

Both results are consistent with the numerical experiments in [2]. Both proofs given here were derived with help from GPT 6 in discussions directed by the first author and corrected and rephrased afterward.

## 1 Introduction

Asl and Overton [2] studied the effect of scaling on memoryless BFGS, also called L-BFGS-1, using an Armijo-Wolfe line search, applied to the nonsmooth function

$$f(x)=a\lvert x^{(1)}\rvert+\sum_{i=2}^{n}x^{(i)},\qquad n\geq 2,\quad r:=n-1,\quad a\geq\sqrt{r}.$$

This function is convex and unbounded below. It is differentiable precisely when $x^{(1)}\neq 0$, with

$$g(x):=\nabla f(x)=\left[\begin{array}[]{c}a\,\sgn(x^{(1)})\\ \mathbbold{1}\end{array}\right],\qquad\mathbbold{1}\in\mathbb{R}^{r}.$$

Here $\mathbbold{1}$ denotes the all-ones vector. Note that although $f$ is unbounded below, it is bounded below along the line defined by the negative gradient direction from any point $x$ with $x^{(1)}\neq 0$, since $a\geq\sqrt{r}$. The case $a<\sqrt{r}$ is of no interest since $f$ is unbounded below along such negative gradient directions. Throughout the rest of this article we continue to use the same definitions and notation as in [2] and introduce a notation only if it is new. Since $f$ is unbounded below, we say that a method to minimize $f$ is successful if it generates function values diverging to $-\infty$ and fails otherwise.

Theorem 3.1 of [2] proves convergence of the absolute normalized search directions of the scaled method when $a\geq 2\sqrt{r}$. With some additional assumptions on the line search, this guarantees failure of L-BFGS-1. The experiments in Section 4 of that paper suggest that $a\geq\sqrt{3r}$ suffices. Section 2 of this article proves this stronger result and gives a geometric error estimation for $a\geq\sqrt{3r}$. These results also apply to the corresponding Theorem 3.2.1 in the first author’s dissertation [1].

Section 3 addresses the contrasting behavior of the unscaled method. Figure 5 of [2] reports no failures for unscaled memoryless BFGS in the experiments considered there, and Section 5 leaves open whether the unscaled method can converge to a nonoptimal point. We resolve the application of scaled L-BFGS-1 to (1.1) with an Armijo–Wolfe line search; a bounded-below infinite run is impossible. The result holds for all $a\geq\sqrt{r}$.

These results form an addendum to [2]; the original theorems remain valid. The new proof replaces the monotone-subsequence argument of Appendix B with a direct estimate of the error relative to a fixed point. This particular convergence argument was not familiar to the authors at the time. The two proofs arose through the first author’s directed discussions with GPT 6 agents. The proofs were later corrected, verified and rephrased by the authors.

### 1.1 Scaled and unscaled memoryless BFGS

Write $g_{k}=g(x_{k})$ as defined in (1.2) and start with $x_{0}^{(1)}\neq 0$ and $d_{0}=-g_{0}$. After accepting a step $t_{k-1}>0$, define

$$x_{k}=x_{k-1}+t_{k-1}d_{k-1},\qquad s_{k-1}=x_{k}-x_{k-1},\qquad y_{k-1}=g_{k}-g_{k-1}.$$

For $k\geq 1$, memoryless BFGS computes

$$\displaystyle\rho_{k-1} \displaystyle=(s_{k-1}^{T}y_{k-1})^{-1},\qquad V_{k-1}=I-\rho_{k-1}y_{k-1}s_{k-1}^{T},$$

$$\displaystyle H_{k} \displaystyle=V_{k-1}^{T}H_{k}^{0}V_{k-1}+\rho_{k-1}s_{k-1}s_{k-1}^{T},\qquad d_{k}=-H_{k}g_{k}.$$

Thus only the latest correction pair is used. The two choices considered here are

$$H_{k}^{0}=\begin{cases}\gamma_{k}I,\quad\displaystyle\gamma_{k}=\frac{s_{k-1}^{T}y_{k-1}}{y_{k-1}^{T}y_{k-1}},&\text{scaled},\\[6.0pt] I,&\text{unscaled}.\end{cases}$$

These are the standard definitions; see Nocedal and Wright [3, Section 7.2, equations (7.20) and (7.22)]. In particular, unscaled L-BFGS resets the initial matrix to the identity at every iteration.

### 1.2 Line search conditions and basic facts

We use the convention of [2, Section 2], that a step $t_{k}>0$ satisfies the Armijo-Wolfe conditions if

$$\displaystyle f(x_{k}+t_{k}d_{k}) \displaystyle\leq f(x_{k})+c_{1}t_{k}g_{k}^{T}d_{k},$$

$$\displaystyle g(x_{k}+t_{k}d_{k}) \displaystyle\text{ exists, and }g(x_{k}+t_{k}d_{k})^{T}d_{k}\geq c_{2}g_{k}^{T}d_{k}.$$

with $0<c_{1}<c_{2}<1$.

As in [2, Section 2], we say that memoryless BFGS succeeds if it identifies the fact that $f$ is unbounded below either because it generates a direction $d$ for which no steplength $t$ satisfying the Armijo-Wolfe conditions exists (in which case the function must be unbounded below) or, alternatively, that it generates a sequence $\{x_{k}\}$ for which Armijo-Wolfe steps always exist, with $f(x_{k})\downarrow-\infty$. If neither event takes place, $\{f(x_{k})\}$ is bounded below, which is regarded as failure, since $f$ is unbounded below.

## 2 A sharpened convergence bound for scaled L-BFGS-1

For scaled L-BFGS-1, [2, Lemma 2.1] shows that if $a\geq\sqrt{3r}$, then

$$b_{k}:=\frac{d_{k}^{(i)}}{d_{k}^{(1)}}\quad(i=2,\ldots,n)$$

alternates in sign with $|b_{k}|\leq 1/a$ and that $\beta_{k}:=|b_{k}|$ satisfies

$$\beta_{0}=\frac{1}{a},\qquad\beta_{k+1}=T(\beta_{k}),\qquad T(\beta):=\frac{1+r\beta^{2}}{a-r\beta}-\beta=\frac{1-a\beta+2r\beta^{2}}{a-r\beta}.$$

Note that the recurrence in (2.1) is exactly equation (27) of [2]. Then [2, Theorem 2.3] guarantees that consequently, provided $a\geq\sqrt{3r}$, the L-BFGS-1 method generates a sequence of iterates and search directions for which Armijo–Wolfe steps always exist and hence the method is well-defined.

Theorem 3.1 of [2] proves that the sequence $\{\beta_{k}\}=\{|b_{k}|\}$ converges when $a\geq 2\sqrt{r}$. We now weaken this assumption to $a\geq\sqrt{3r}$ for any Armijo–Wolfe line search. At the end of this section we state and justify the resulting failure guarantees, distinguishing arbitrary Armijo–Wolfe line searches from the specific bracketing search in [2, Algorithm 2].

###### Theorem 2.1 (Sharpening of [2, Theorem 3.1]).

Let $a\geq\sqrt{3r}$. The sequence $\beta_{k+1}=T(\beta_{k})$ converges to

$$b=\frac{a-\sqrt{a^{2}-3r}}{3r}=\frac{1}{a+\sqrt{a^{2}-3r}}.$$

###### Proof.

As is shown in [2, Lemma 2.1], $0<T(\beta_{k})\leq 1/a$ for $k=0,1,\ldots$, so all iterates lie in $J:=[0,~1/a]$. Clearly $b$ in (2.2) satisfies $0<b\leq 1/a$ and $T(b)=b$. That is, $b$ is a fixed-point of $T(\beta)$. It is easy to see that $1-ab=-3rb^{2}+ab$ with some rearrangement of (2.2). Substituting $1-ab$ by $-3rb^{2}+ab$ as well as $rb\beta$ by $3rb\beta-2rb\beta$ in the numerator of

$$\displaystyle T(\beta)-b=\frac{2r\beta^{2}+rb\beta-a\beta+1-ab}{a-r\beta}$$

we arrive at the following factorization

$$\displaystyle T(\beta)-b \displaystyle=(\beta-b)\,\frac{2r\beta+3rb-a}{a-r\beta}.$$

Now define the right factor in (2.3) as

$$R(\beta)=\dfrac{2r\beta+3rb-a}{a-r\beta}.$$

Hence, $T(\beta)-b=(\beta-b)R(\beta)$. For $\beta\in J$, it is easy to check that

$$1+R(\beta)=\frac{r(\beta+3b)}{a-r\beta}>0.$$

Suppose first that $a>\sqrt{3r}$. Since $\beta,b\leq 1/a$,

$$3r(\beta+b)\leq\frac{6r}{a}<2a,$$

and hence

$$1-R(\beta)=\frac{2a-3r(\beta+b)}{a-r\beta}>0.$$

Together with $1+R(\beta)>0$, this shows that $|R(\beta)|<1$ throughout $J$. Moreover, $a-r\beta\geq a-r/a>0$ on $J$, so $R$ is continuous on the compact interval $J$. Therefore its maximum absolute value is attained and satisfies

$$\kappa:=\max_{\beta\in J}|R(\beta)|<1.$$

Applying (2.3) repeatedly gives

$$\lvert\beta_{k}-b\rvert\leq\kappa^{k}\lvert\beta_{0}-b\rvert\longrightarrow 0,$$

which proves convergence for $a>\sqrt{3r}$.

If $a=\sqrt{3r}$, then $b=1/a$ and $R(b)=1$, so the preceding strict contraction bound does not apply. However, the prescribed initial value in (2.1) is $\beta_{0}=1/a=b$. Since $T(b)=b$, it follows that $\beta_{k}=b$ for every $k\geq 0$. Thus convergence also holds in this boundary case. ∎

Theorem 2.1 applies to *any* line search satisfying (1.6)–(1.7); it does not require the bracketing search of [2, Algorithm 2]. Convergence of $\beta_{k}$ alone does not establish failure of the method. The two distinct sufficient conditions for failure in [2, Theorems 3.8 and 3.11] extend to $a\geq\sqrt{3r}$ as follows.

For an arbitrary Armijo–Wolfe line search, add the additional condition

$$\frac{1}{c_{1}}-1<\frac{a}{rb},\qquad\text{equivalently}\qquad c_{1}>\frac{rb}{a+rb}.$$

To see why this suffices, set $u_{k}:=\lvert s_{k}^{(1)}\rvert$,

$$\varphi_{k}:=\frac{c_{1}(a+r\beta_{k})+a-r\beta_{k}}{2a}\quad\mathrm{and}\quad\varphi:=\frac{c_{1}(a+rb)+a-rb}{2a}.$$

The Armijo inequality gives $\varphi_{k}u_{k}\leq\lvert x_{k}^{(1)}\rvert$, see [2, Lemma 3.3]. Adding this inequality at two consecutive iterations and using the sign change $u_{k-1}=\lvert x_{k-1}^{(1)}\rvert+\lvert x_{k}^{(1)}\rvert$ yields, as in [2, Corollary 3.5],

$$u_{k}\leq\frac{1-\varphi_{k-1}}{\varphi_{k}}\,u_{k-1},\qquad\frac{1-\varphi_{k-1}}{\varphi_{k}}\longrightarrow\frac{1-\varphi}{\varphi}<1,$$

where the final inequality follows from (2.4), since $\varphi-1/2=(c_{1}(a+rb)-rb)/(2a)>0$. Thus there are $q\in(0,1)$ and $K$ such that $u_{k}\leq qu_{k-1}$ for every $k\geq K$, and hence $\sum_{k=0}^{\infty}u_{k}<\infty$. This proves the extension of [2, Theorem 3.8] to $a\geq\sqrt{3r}$, including $a=\sqrt{3r}$, when (2.4) reduces to $c_{1}>1/4$.

For an Armijo–Wolfe search satisfying $t_{k}\leq 2$ for $k\geq 1$, no additional restriction on $c_{1}$ is needed. Indeed, the scaled update gives

$$\displaystyle u_{k+1} \displaystyle=t_{k+1}|d_{k=1}^{(1)}|=\frac{t_{k+1}}{2}\left(1-\frac{r\beta_{k}}{a}\right)u_{k}\leq\left(1-\frac{r\beta_{k}}{a}\right)u_{k},$$

$$\displaystyle 1-\frac{r\beta_{k}}{a} \displaystyle\longrightarrow 1-\frac{rb}{a}<1,$$

where the second equality is the same as in [2, equation (55)]. Again we conclude $\sum_{k=0}^{\infty}u_{k}<\infty$. The specific bracketing search in [2, Algorithm 2] has this steplength bound when $a\geq\sqrt{3r}$: $\beta_{k}\leq 1/a$ implies $3r\beta_{k}\leq a$, so the proofs of [2, Lemmas 3.4, 3.9 and 3.10] remain valid. This proves the extension of [2, Theorem 3.11] to the sharpened range, independently of the Armijo parameter.

Under either sufficient condition, $\lvert s_{k}^{(i)}\rvert=\beta_{k}u_{k}\leq u_{k}/a$ for $i=2,\ldots,n$, so

$$\sum_{k=0}^{\infty}\lVert s_{k}\rVert\leq\sqrt{1+\frac{r}{a^{2}}}\sum_{k=0}^{\infty}u_{k}<\infty.$$

Consequently $x_{k}$ converges to a finite point $\bar{x}$. The sign changes give $\lvert x_{k}^{(1)}\rvert\leq u_{k}\to 0$, so $\bar{x}^{(1)}=0$. By continuity, $f(x_{k})\downarrow f(\bar{x})>-\infty$, establishing failure since $f$ is unbounded below. The iterate-convergence conclusion of [2, Corollary 3.12] also holds under either set of assumptions.

## 3 Success of unscaled L-BFGS-1

###### Theorem 3.1.

If we apply unscaled L-BFGS-1 to (1.1), defined by (1.3)–(1.4) with $H_{k}^{0}=I$ using any Armijo–Wolfe line search, and starting from any point $x_{0}$ with $x_{0}^{(1)}\neq 0$, the method always succeeds.

###### Proof.

As in [2, Section 2], for this problem memoryless BFGS succeeds if it identifies the fact that $f$ is unbounded below either because it generates a direction $d$ for which no steplength $t$ satisfying the Armijo-Wolfe conditions exists (in which case the function must be unbounded below) or, alternatively, that it generates a sequence $\{x_{k}\}$ for which Armijo-Wolfe steps always exist and $f(x_{k})\downarrow-\infty$.

As in [2], we assume without loss of generality that the initial point has a positive first component, $x_{0}^{(1)}>0$. Furthermore we assume the method generates a sequence ${x_{k}}$ for which Armijo-Wolfe steps $t_{k}$ always exist. We then proceed to prove that the resulting function values diverge to $-\infty$.

For the function (1.1), the Wolfe condition (1.7) forces every accepted step to change the sign of the first component of the update $x_{k}$,

$$\sgn(x_{k}^{(1)})=-\sgn(x_{k-1}^{(1)}),$$

see [2, equations (13) and (14)], whose derivation does not depend on the choice of $H_{k}^{0}$. Hence, as long as the steps are accepted, $x_{k}^{(1)}$ has the sign $(-1)^{k}$, and $x_{k}=x_{k-1}+s_{k-1}$ implies $(-1)^{k}s_{k-1}^{(1)}=\lvert s_{k-1}^{(1)}\rvert>0$. Additionally

$$g_{k}=\left[\begin{array}[]{c}(-1)^{k}a\\ \mathbbold{1}\end{array}\right],\qquad y_{k-1}=\left[\begin{array}[]{c}2(-1)^{k}a\\ 0\end{array}\right],\qquad s_{k-1}=t_{k-1}d_{k-1},$$

so

$$s_{k-1}^{T}y_{k-1}=2a\lvert s_{k-1}^{(1)}\rvert.$$

All tail components of each direction, and hence of each step, are equal: this holds for $d_{0}=-g_{0}$ and is preserved by (1.4). Moreover, $d_{k-1}^{(1)}\neq 0$ for an accepted step. Hence, as in Section 2 and [2, equation (19)], we can write

$$b_{k-1}=\frac{d_{k-1}^{(i)}}{d_{k-1}^{(1)}}=\frac{s_{k-1}^{(i)}}{s_{k-1}^{(1)}},\quad i=2,\ldots,n,\qquad\text{so that}\qquad s_{k-1}=s_{k-1}^{(1)}\left[\begin{array}[]{c}1\\ b_{k-1}\mathbbold{1}\end{array}\right].$$

For $k\geq 1$, let $\gamma_{k}$ be the scaling parameter of (1.5), which by (3.2) is

$$\gamma_{k}=\frac{s_{k-1}^{T}y_{k-1}}{y_{k-1}^{T}y_{k-1}}=\frac{\lvert s_{k-1}^{(1)}\rvert}{2a}.$$

Substituting this and (3.3) into (1.4) yields

$$H_{k}=\left[\begin{array}[]{c|c}\gamma_{k}&\gamma_{k}b_{k-1}\mathbbold{1}^{T}\\ \hline\cr\gamma_{k}b_{k-1}\mathbbold{1}&(1+\gamma_{k})b_{k-1}^{2}\mathbbold{1}\mathbbold{1}^{T}+I_{r}\end{array}\right],$$

where $I_{r}$ is the $r\times r$ identity matrix. Although the unscaled method does not use $\gamma_{k}$ to scale $H_{k}^{0}$, the same quantity appears as a coefficient in the updated matrix. From $d_{k}=-H_{k}g_{k}$, using  (3.1) we get

$$d_{k}=-\left[\begin{array}[]{c}\gamma_{k}\bigl((-1)^{k}a+rb_{k-1}\bigr)\\[4.0pt] \Bigl((-1)^{k}a\gamma_{k}b_{k-1}+(1+\gamma_{k})rb_{k-1}^{2}+1\Bigr)\mathbbold{1}\end{array}\right]=-d_{k}^{(1)}\left[\begin{array}[]{c}1\\ b_{k}\mathbbold{1}\end{array}\right].$$

In particular, note that the sign change implies that $d_{k}^{(1)}$ must have the same sign as $(-1)^{k+1}$, i.e.

$$a+(-1)^{k}rb_{k-1}>0.$$

If $t_{k+1}$ is accepted, using the same argument for iteration $k+1$ as we did for iteration $k$ we also get

$$a-(-1)^{k}rb_{k}>0.$$

Also from $s_{k}=t_{k}d_{k}$ we obtain

$$\lvert s_{k}^{(1)}\rvert=t_{k}\gamma_{k}\bigl(a+(-1)^{k}rb_{k-1}\bigr).$$

Recall

$$\displaystyle b_{k} \displaystyle=\frac{(-1)^{k}a\gamma_{k}b_{k-1}+(1+\gamma_{k})rb_{k-1}^{2}+1}{\gamma_{k}\bigl((-1)^{k}a+rb_{k-1}\bigr)}$$

$$\displaystyle=b_{k-1}+(-1)^{k}\,\frac{1+rb_{k-1}^{2}}{\gamma_{k}\bigl(a+(-1)^{k}rb_{k-1}\bigr)}.$$

Plugging $b_{k}$ into (3.8) we obtain

$$a-(-1)^{k}rb_{k-1}>\frac{r(1+{r}b_{k-1}^{2})}{\gamma_{k}\bigl(a+(-1)^{k}rb_{k-1}\bigr)},$$

The right term is positive by (3.7), so this inequality shows

$$a+(-1)^{k}rb_{k-1}<2a,$$

so

$$1>\frac{r(1+{r}b_{k-1}^{2})}{\gamma_{k}\bigl(a-(-1)^{k}rb_{k-1}\bigr)\bigl(a+(-1)^{k}rb_{k-1}\bigr)}.$$

Moving $\gamma_{k}$ to the left side and using (3.4) we get

$$\lvert s_{k-1}^{(1)}\rvert>\dfrac{2ar(1+rb_{k-1}^{2})}{\Bigl(a+(-1)^{k}rb_{k-1}\Bigr)\Bigl(a-(-1)^{k}rb_{k-1}\Bigr)}.$$

Since $s_{k-1}$ is in the direction of descent, $-t_{k-1}g_{k-1}^{T}d_{k-1}=-g_{k-1}^{T}s_{k-1}=\lvert g_{k-1}^{T}s_{k-1}\rvert$ and

$$\displaystyle\lvert g_{k-1}^{T}s_{k-1}\rvert \displaystyle=(-1)^{{k}}s_{k-1}^{(1)}(a+(-1)^{k-1}rb_{k-1})$$

$$\displaystyle=\lvert s_{k-1}^{(1)}\rvert(a+(-1)^{k-1}rb_{k-1})$$

$$\displaystyle>\dfrac{2ar(1+rb_{k-1}^{2})\Bigl(a+(-1)^{k-1}rb_{k-1}\Bigr)}{\Bigl(a-(-1)^{k-1}rb_{k-1}\Bigr)\Bigl(a+(-1)^{k-1}rb_{k-1}\Bigr)}$$

$$\displaystyle=\dfrac{2ar(1+rb_{k-1}^{2})}{\Bigl(a+(-1)^{k}rb_{k-1}\Bigr)}$$

$$\displaystyle>\dfrac{2ar(1+rb_{k-1}^{2})}{2a}\geq r.$$

The second equality comes from recalling $\lvert s_{k-1}^{(1)}\rvert=(-1)^{k}s_{k-1}^{(1)}$. The last strict inequality is from (3.11).

By the Armijo condition (1.6),

$$f(x_{k+1})\leq f(x_{k})+c_{1}t_{k}g_{k}^{T}d_{k}\leq f(x_{k})-c_{1}r,$$

where the second inequality uses $-t_{k}g_{k}^{T}d_{k}\geq r$. Summing over $k=1,\ldots,N-1$ gives

$$f(x_{N})\leq f(x_{1})-Nc_{1}r\longrightarrow-\infty,$$

since $c_{1}>0$ and $r=n-1\geq 1$.

Thus, if Armijo–Wolfe steps exist at every iteration, the function values diverge to $-\infty$. If instead no Armijo–Wolfe step exists at some iteration, the method succeeds by identifying a direction along which $f$ is unbounded below, as discussed in Section 1.2. These two alternatives establish that the unscaled method always succeeds.

∎
