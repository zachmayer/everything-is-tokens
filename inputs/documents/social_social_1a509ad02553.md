---
url: https://arxiv.org/abs/2611.39070v1
published: 2026-11-28T19:50:41+00:00
source: social
domain: social
license: CC-BY-4.0
---

# Ex-Post Clock Auction

## Abstract

We introduce an ex-post clock auction where the auctioneer gets to observe the value (or tail quantile in case of atomic distribution) of all but the highest bidder and use such information to price in an ex-postly optimal manner. The ex-post clock auction can guarantee approximately 0.682156 fraction of the revenue of the optimal auction, and it can have revenue to be unboundedly multiplicatively bigger than that of the vanilla ascending clock auction.

For a distribution $F\in\Delta([0,\infty))$, we can define the inverse of survival function

$$S_{F}^{-1}(u):=\sup\left(\left\{p\in[0,\infty):F(p)\leq 1-u.\right\}\right)$$

for any $u\in(0,1]$, and the revenue function, which is the posted price revenue as a function of tail quantile,

$$R_{F}(u):=uS_{F}^{-1}(u)$$

for any $u\in(0,1]$.

In a conventional ascending clock auction with $n$ bidders with symmetric independent private value, the tail quantile is $U_{i}\overset{\text{iid}}{\sim}\text{Unif}([0,1])$, we observe the tail quantile $U_{(2:n)},U_{(3:n)},\dots,U_{(n:n)}$ where $U_{(i:j)}$ is the $i^{\text{th}}$ lowest value among $U_{1},U_{2},\dots U_{j}$. The auctioneer places a price equivalent to the tail quantile of $U_{(2:n)}$ in such ascending clock auction. However, we can see that the auctioneer, given such information, can profitably deviate to choosing the price corresponding to the tail quantile of

$$U^{\prime}\in\argmax_{u\in\left(0,U_{(2:n)}\right]}\frac{1}{U_{(2:n)}}R_{F}(u)$$

instead. We will see that this will still satisfy the ex-post incentive compatibility of the bidders similar to the conventional ascending clock auction or second price auction, but will further enjoys ex-post incentive compatibility for the auctioneer (under regularity). We denote this auction as ‘‘ex-post clock auction" or ‘‘symmetric ex-post clock auction".

This suggests that we can increase the expected revenue from $\mathbb{E}\left[\frac{R_{F}(U_{(2:n)})}{U_{(2:n)}}\right]$ to $\mathbb{E}\left[\frac{\max_{u\in\left(0,U_{(2:n)}\right]}R_{F}(u)}{U_{(2:n)}}\right]$. We will show that this increase can be infinitely large in multiplicative sense, and the ex-post clock auction, unlike ascending clock auction, is competitive with an optimal auction.

## 1 Revenue Function

We first note that not every function $r:(0,1]\to[0,\infty)$ can be a revenue function $R_{F}$ for some distribution $F$.

###### Corollary 1 (Characterization of Revenue Function).

A function $R:(0,1]\to\mathbb{R}^{+}_{0}$ is a revenue function (according to the equation 2) $R_{F}$ for some distribution $F\in\Delta\left([0,\infty)\right)$ if and only if all of the following holds:

1.  $R$ is left-continuous;

2.  $\frac{R(u)}{u}$ is non-increasing in $u\in(0,1]$.

We denote the collection of every function $R$ satisfying the conditions above as $\mathcal{R}_{0}$.

Moreover, the mapping from $F\in\Delta([0,\infty))$ to $R_{F}\in\mathcal{R}_{0}$ is bijective.

###### Proof.

The only if part follows from that $S^{-1}$ is left-continuous by definition, and $\frac{R(u)}{u}=S^{-1}(u)$, which is non-increasing in $u>0$. The if part follows from that we can define $S^{-1}(u)=\frac{R(u)}{u}$ for $u\in(0,1]$, and finds a unique distribution $F$ with such $S_{F}^{-1}=S^{-1}$. ∎

As a simple result of this, we have the following corollary.

###### Corollary 2.

For any $F\in\Delta([0,\infty))$, the revenue $R_{F}:(0,1]\to[0,\infty)$ is upper semi-continuous.

###### Proof.

This follows from that $\frac{R_{F}(u)}{u}$ is non-increasing and that $R_{F}$ is left-continuous. ∎

We can further require the regularity on $R_{F}$ so that an ex-post clock auction (ECA) exists or that an optimal clock auction (OPT) exists.

###### Proposition 1 (Necessary & Sufficient Condition for the Existence of ECA).

For any number of bidders $n\in\mathbb{N}-\{1\}$ and any distribution $F\in\Delta([0,\infty))$, a symmetric ex-post clock auction exists if and only if there exists some $\epsilon>0$ such that $R_{F}(u)$ is non-decreasing in $u\in(0,\epsilon]$. For $n=1$, an ex-post clock auction exists if and only if $\argmax_{u\in(0,1]}R(u)\neq\emptyset$.

###### Proof.

If $n\geq 2$, then $U_{(2)}$ has full support, so the existence require $\argmax_{u\in(0,x]}R(u)\neq\emptyset$ for any $x\in(0,1]$. Since $R_{F}$ is upper semi-continuous, we then have that the necessary and sufficient condition is that $R_{F}$ is non-decreasing in the local neighborhood of $0$.

For $n=1$, this is equivalent to the existence of a monopoly price. ∎

Note that this also requires that $R_{F}$ is bounded.

The condition for the existence of the optimal auction is more involving.

###### Proposition 2 (Necessary & Sufficient Condition for the Existence of OPT).

For any number of bidders $n\in\mathbb{N}-\{1\}$ and any distribution $F\in\Delta([0,\infty))$, an optimal auction exists if and only if $\lim_{u\to 0^{+}}R_{F}(u)<\infty$ and, for any $q\in(0,1]$, there exists some $q^{\prime}\in(0,q)$ such that

$$\frac{R(q)-\lim_{x\to 0}R(x)}{q}\leq\frac{R(q^{\prime})-\lim_{x\to 0}R(x)}{q^{\prime}},$$

and $\argmax_{u\in(0,1]}R(u)\neq\emptyset$.

For $n=1$, a symmetric ex-post clock auction exists if and only if $\argmax_{u\in(0,1]}R(u)\neq\emptyset$

###### Proof.

This follows from that the pooling region in optimal auction Myerson (1981) ∎

We define $\mathcal{F}$ to be the collection of value distribution $F\in\Delta([0,\infty))$ where optimal auction exists for every $n\in\mathbb{N}$. Thus, for any $F\in\mathcal{F}$, both optimal auction and ex-post clock auction exist.

## 2 Ironings

For any $F\in\mathcal{F}$, $n\in\mathbb{N}$, we define

$$\text{OPT}(F,n)$$

to be the expected revenue for the optimal auction with $n\in\mathbb{N}$ bidders under symmetric independent private value distributed according to the distribution $F\in\mathcal{F}$,

$$\text{ECG}(F,n)$$

to be the expected revenue for the symmetric ex-post clock auction under the same setting, and

$$\text{SPA}(F,n)$$

to be the expected revenue for a second price auction without reserve with $n\in\mathbb{N}$ bidders under the same setting.

We can see that we can rewrite the revenue via two ironings.

### 2.1 Ironing via Monotone Majorant

Define $\bar{R}$ to be the least non-decreasing function $f:(0,1]\to[0,\infty]$ such that $f\geq R$ everywhere. This is well-defined, and we can do it in a position wise manner

$$\bar{R}(u)=\sup_{u^{\prime}\in(0,u]}R(u^{\prime})$$

for all $u^{\prime}\in(0,1]$.

### 2.2 Ironing via Monotone Concave Majorant

Define $\hat{R}$ to be the least concave function $f:(0,1]\to[0,\infty]$ such that $f\geq R$ everywhere. We have that the two operators, concave majorant and monotone majorant, are interchangeable. We further have that $\bar{\hat{R}}$ to be the least concave non-decreasing function $f:(0,1]\to[0,\infty]$ such that $f\geq R$ everywhere.

The expected revenue for different auction under $F\in\mathcal{F}$ can then be simpy rewritten in the form of $R_{F},\bar{R}_{F},$ and $\bar{\hat{R}}_{F}$.

We define an infinite collection of independent random variable

$$U_{i}\overset{\text{iid}}{\sim}\text{Unif}([0,1]),$$

and we define ordered statistics for each $i,j\in\mathbb{N}$,

$$U_{(i:j)}:=\inf\left(\{u\in[0,1]:\sum_{k=1}^{j}\mathbf{1}_{U_{k}\leq u}\geq i\}\cup\{1\}\right).$$

Therefore, we have that, for any $F\in\mathcal{F}$, $n\in\mathbb{N}$,

$$\text{OPT}(F,n) =\mathbb{E}\left[\frac{\hat{\bar{R}}\left(U_{(2:n)}\right)}{U_{(2:n)}}\right]=\frac{1}{n}\mathbb{E}\left[\hat{\bar{R}}\left(U_{(1:n-1)}\right)\right],$$

$$\text{ECA}(F,n) =\mathbb{E}\left[\frac{\bar{R}\left(U_{(2:n)}\right)}{U_{(2:n)}}\right]=\frac{1}{n}\mathbb{E}\left[\bar{R}\left(U_{(1:n-1)}\right)\right],$$

and

$$\text{SPA}(F,n) =\mathbb{E}\left[\frac{R\left(U_{(2:n)}\right)}{U_{(2:n)}}\right]=\frac{1}{n}\mathbb{E}\left[R\left(U_{(1:n-1)}\right)\right].$$

A simple corollary is that

###### Corollary 3.

$\text{OPT}\geq\text{ECA}\geq\text{SPA}$ everywhere.

###### Proof.

This follows from that $\hat{\bar{R}}_{F}\geq\bar{R}_{F}\geq R_{F}$ everywhere and for every $F\in\mathcal{F}$. ∎

Moreover, we have that an equality case exists. This can be seen from the case where $F=\delta_{1}$.

## 3 Competitive Ratio

Next, we will show that we can get a bound on the competitive ratio between OPT and ECA.

We define, for each $n\in\mathbb{N}$,

$$\alpha_{n}:=\sup_{t\in[0,1)}\frac{1+(n-1)t}{nt+(1-t)^{n}}.$$

We get the following property.

###### Lemma 1.

$\alpha_{n}$ is non-decreasing in $n$, and

$$\lim_{n\to\infty}\alpha_{n}=\frac{1}{1-e^{-c}}$$

where $c$ is the unique positive solution of $e^{c}=c+2$.

###### Proof.

For each $n$, the mapping from $t\in[0,1)\mapsto\frac{nt}{1-t}\in[0,\infty)$ is bijective. Thus, by setting $x=\frac{nt}{1-t}$, we have that

$$\alpha_{n}=\sup_{x\in[0,\infty)}\frac{1+x}{x+\left(1+\frac{x}{n}\right)^{-(n-1)}}.$$

Note that $(n-1)\log\left(1+\frac{x}{n}\right)=\int_{s=0}^{x}\frac{n-1}{n+s}ds$, so $\left(1+\frac{x}{n}\right)^{n-1}$ is non-decreasing in $n$ and converges to $e^{x}$. Thus, for each $x\in[0,\infty)$, we have that

$$\frac{1+x}{x+\left(1+\frac{x}{n}\right)^{-(n-1)}}\uparrow\frac{1+x}{x+e^{-x}}.$$

Thus, $\alpha_{n}$ is non-decreasing.

We also have that $\lim_{n\to\infty}\alpha_{n}=\sup_{x\in[0,\infty)}\frac{1+x}{x+e^{-x}}$. We can then get that it is $\frac{1}{1-e^{-c}}$. ∎

Moreover, we can define sequence $(t^{*}_{n})_{n=2}^{\infty}$ such that

$$\left\{t^{*}_{n}\right\}:=\argmax_{t\in[0,1)}\frac{1+(n-1)t}{nt+(1-t)^{n}}.$$

Note that this is well-defined since the objective function $\frac{1+(n-1)t}{nt+(1-t)^{n}}$ is continuous, is strictly quasi-concave, and has its limit to $1$, which is the same as when $t=0$.

Next, we will have the following theorem on the competitive ratio.

###### Theorem 1.

For each $n\in\mathbb{N}$, we have that

$$\inf_{F\in\mathcal{F}-\{\delta_{0}\}}\frac{\text{ECA}(F,n)}{\text{OPT}(F,n)}=\frac{1}{\alpha_{n}},$$

and

$$\inf_{F\in\mathcal{F}-\{\delta_{0}\}}\frac{\text{SPA}(F,n)}{\text{ECA}(F,n)}=0.$$

###### Proof.

Since $F\in\mathcal{F}$, we have that $\lim_{u\to 0^{+}}R_{F}(u)=\lim_{u\to 0^{+}}\bar{R}_{F}(u)=\hat{\bar{R}}_{F}(u)<\infty$. We can then extend the definition of $R_{F}:(0,1]\to[0,\infty)$ to $R_{F}:[0,1]\to[0,\infty)$ where $R_{F}(0):=\lim_{u\to 0^{+}}R_{F}(u)$, and can do the same for $\bar{R}_{F}$ and $\hat{\bar{F}}_{F}$.

We denote $R_{0}$ to agree with $R$ everywhere except for that $R_{0}(0)=\lim_{q\to 0}R(q)<\infty$ since we restrict our attention to $F\in\mathcal{F}$.

From continuity, that $\bar{R}_{F}(0)=\hat{\bar{R}}_{F}(0)$, and that $\bar{R}_{F}(1)=\hat{\bar{R}}_{F}(1)$, we will have that there exists countably many non-overlapping non-empty open intervals $\left\{(a_{i},b_{i})\right\}_{i=1}^{I}$ with $I\in\mathbb{N}\cup\{\infty\}$ such that

$$\bigcup_{i=1}^{I}(a_{i},b_{i})=\left\{u\in[0,1]:\hat{\bar{R}}_{F}(u)>\bar{R}_{F}(u)\right\},$$

and, for any $i\in\mathbb{N}\cap[0,I]$,

$$\hat{\bar{R}}_{0}(a_{i})=\bar{R}_{0}(a_{i}),$$

and

$$\hat{\bar{R}}_{0}(b_{i})=\bar{R}_{0}(b_{i}).$$

Thus, we have that

$$\frac{\text{OPT}(F,n)}{\text{LA}(F,n)} =\frac{n(n-1)\int_{q=0}^{1}(1-q)^{n-2}\hat{\bar{R}}_{0}(q)}{n(n-1)\int_{q=0}^{1}(1-q)^{n-2}\bar{R}_{0}(q)}$$

$$=\frac{\int_{q=0}^{1}(1-q)^{n-2}\hat{\bar{R}}_{0}(q)}{\int_{q=0}^{1}(1-q)^{n-2}\bar{R}_{0}(q)}$$

$$\leq\sup_{i=1}^{I}\frac{\int_{q=a_{i}}^{b_{i}}(1-q)^{n-2}\hat{\bar{R}}_{0}(q)}{\int_{q=a_{i}}^{b_{i}}(1-q)^{n-2}\bar{R}_{0}(q)}$$

Next, we will bound $\frac{\int_{q=a_{i}}^{b_{i}}(1-q)^{n-2}\hat{\bar{R}}_{0}(q)}{\int_{q=a_{i}}^{b_{i}}(1-q)^{n-2}\bar{R}_{0}(q)}$ for any $i\in\mathbb{N}\cap[0,I]$.

Consider an arbitrary $(a_{i},b_{i})$ for $i\in\mathbb{N}\cap[0,I]$. We recall that $\hat{\bar{R}}_{0}(a_{i})=\bar{R}_{0}(a_{i})$ and $\hat{\bar{R}}_{0}(b_{i})=\bar{R}_{0}(b_{i})$. For any $q\in(a_{i},b_{i})$, from monotonicity of $\bar{R}_{0}$, we have that

$$\bar{R}_{0}(q)\geq\bar{R}_{0}(a_{i}),$$

and, from reverse monotonicity of $\frac{\bar{R}_{0}(x)}{x}$, we have that

$$\frac{\bar{R}_{0}(q)}{q}\geq\frac{\bar{R}_{0}(b_{i})}{b_{i}}.$$

Therefore, for any $q\in(a_{i},b_{i})$,

$$\bar{R}_{0}(q)\geq\max\left(\bar{R}_{0}(a_{i}),\frac{\bar{R}_{0}(b_{i})}{b_{i}}q\right),$$

while

$$\hat{\bar{R}}_{0}(q)=\frac{q-a_{i}}{b_{i}-a_{i}}\left[\bar{R}_{0}(b_{i})-\bar{R}_{0}(a_{i})\right]+\bar{R}_{0}(a_{i}).$$

Thus, we can get the bound of

$$\frac{\text{OPT}(F,n)}{\text{LA}(F,n)}\leq\sup_{\begin{subarray}{c}0\leq A<B<\infty\\ 0\leq a<b\leq 1\end{subarray}}\frac{\int_{q=a}^{b}(1-q)^{n-2}\left[\frac{q-a}{b-a}\left[B-A\right]+A\right]dq}{\int_{q=a}^{b}(1-q)^{n-2}\max\left(A,\frac{B}{b}q\right)dq}.$$

For any $0\leq A<B<\infty$ and $0\leq a<b\leq 1$, we can define $c\in[0,1]$ such that $A=\frac{B}{b}c$. Thus,

$$c=\frac{Ab}{B}\in[a,b).$$

We further define $t:=\frac{c-a}{b-a}\in[0,1)$, $\delta:=\frac{a}{b-a}\in[0,\infty)$, $\lambda:=\frac{b-a}{1-a}\in(0,1]$, so

$$\frac{\int_{q=a}^{b}(1-q)^{n-2}\left[\frac{q-a}{b-a}\left[B-A\right]+A\right]dq}{\int_{q=a}^{b}(1-q)^{n-2}\max\left(A,\frac{B}{b}q\right)dq} =\frac{\frac{Bb}{b-a}\int_{x=0}^{1}\left[\delta+t+(1-t)x\right](1-a)^{n-2}(1-\lambda x)^{n-2}dx}{\frac{Bb}{b-a}\int_{x=0}^{1}\left[\delta+\max(t,x)\right](1-a)^{n-2}(1-\lambda x)^{n-2}dx}$$

$$=\frac{\int_{x=0}^{1}\left[\delta+t+(1-t)x\right](1-\lambda x)^{n-2}dx}{\int_{x=0}^{1}\left[\delta+\max(t,x)\right](1-\lambda x)^{n-2}dx}$$

$$\leq\frac{\int_{x=0}^{1}\left[t+(1-t)x\right](1-\lambda x)^{n-2}dx}{\int_{x=0}^{1}\max(t,x)(1-\lambda x)^{n-2}dx}.$$

Therefore, we can get the bound of

$$\frac{\text{OPT}(F,n)}{\text{LA}(F,n)} \leq\sup_{\begin{subarray}{c}t\in[0,1)\\ \lambda\in(0,1]\end{subarray}}\frac{\int_{x=0}^{1}\left[t+(1-t)x\right](1-\lambda x)^{n-2}dx}{\int_{x=0}^{1}\max(t,x)(1-\lambda x)^{n-2}dx}$$

$$=\sup_{\begin{subarray}{c}t\in[0,1)\\ \lambda\in(0,1]\end{subarray}}\frac{\int_{x=0}^{1}\left[t+(1-t)x\right]\left[(1-\lambda)+\lambda(1-x)\right]^{n-2}dx}{\int_{x=0}^{1}\max(t,x)\left[(1-\lambda)+\lambda(1-x)\right]^{n-2}dx}$$

$$=\sup_{\begin{subarray}{c}t\in[0,1)\\ \lambda\in(0,1]\end{subarray}}\frac{\int_{x=0}^{1}\left[t+(1-t)x\right]\left[\sum_{k=0}^{n-2}{n-2\choose k}(1-\lambda)^{n-2-k}\lambda^{k}(1-x)^{k}\right]dx}{\int_{x=0}^{1}\max(t,x)\left[\sum_{k=0}^{n-2}{n-2\choose k}(1-\lambda)^{n-2-k}\lambda^{k}(1-x)^{k}\right]dx}$$

$$=\sup_{\begin{subarray}{c}t\in[0,1)\\ \lambda\in(0,1]\end{subarray}}\max_{k=0}^{n-2}\frac{\int_{x=0}^{1}\left[t+(1-t)x\right]{n-2\choose k}(1-\lambda)^{n-2-k}\lambda^{k}(1-x)^{k}dx}{\int_{x=0}^{1}\max(t,x){n-2\choose k}(1-\lambda)^{n-2-k}\lambda^{k}(1-x)^{k}dx}$$

$$=\sup_{\begin{subarray}{c}t\in[0,1)\\ \lambda\in(0,1]\end{subarray}}\max_{k=0}^{n-2}\frac{\int_{x=0}^{1}\left[t+(1-t)x\right](1-x)^{k}dx}{\int_{x=0}^{1}\max(t,x)(1-x)^{k}dx}.$$

Computing the integral yields

$$\frac{\text{OPT}(F,n)}{\text{LA}(F,n)} \leq\sup_{\begin{subarray}{c}t\in[0,1)\\ \lambda\in(0,1]\end{subarray}}\max_{k=0}^{n-2}\frac{\frac{1+(k+1)t}{(k+1)(k+2)}}{\frac{(k+2)t+(1-t)^{k+2}}{(k+1)(k+2)}}$$

$$=\max_{k=2}^{n}\sup_{t\in[0,1)}\frac{1+(k-1)t}{kt+(1-t)^{k}}$$

$$=\max_{k=2}^{n}\alpha_{k}$$

$$=\alpha_{n}.$$

Thus, we have shown that $\inf_{F\in\mathcal{F}-\{\delta_{0}\}}\frac{\text{ECA}(F,n)}{\text{OPT}(F,n)}\leq\frac{1}{\alpha_{n}}$. Next, for $n\geq 2$, we will show that this is tight by providing a construction of a sequence of distribution $F_{i}$ such that

$$F_{i}=\left(1-\frac{t^{*}_{n}}{i}\right)\delta_{1}+\frac{t^{*}_{n}}{i}\delta_{i}.$$

This will lead to $R_{F_{i}}$ converging pointwise to $R(u):=t^{*}_{n}\mathbf{1}_{u=0}+u$, $\bar{R}_{F_{i}}$ converging pointwise to $\bar{R}(u):=\max(t^{*}_{n},u)$, and $\hat{\bar{R}}_{F_{i}}$ converging pointwise to $\hat{\bar{R}}(u):=t^{*}_{n}+(1-t^{*}_{n})u$.

The comparison between SPA and ECG can be done by considering a sequence of distribution $F_{i}$ such that $F_{i}=\left(1-\frac{1}{\sqrt{i}}\right)\delta_{1}+\frac{1}{\sqrt{i}}\delta_{i}$.

∎

Thus, we have that the competitive ratio

$$\frac{\text{ECA}(F;n)}{\text{OPT}(F;n)}$$

is uniformly bounded across $F\in\mathcal{F}-\{\delta_{0}\}$ and $n\in\mathbb{N}$ by

$$1-e^{-c}\approx 0.682156$$

where $c$ is the unique positive solution of $e^{c}=c+2$.

## Notes

1.  This is done by adding the sequential agency back to the auctioneer similar to the framework in Sornwanee (2026).
2.  We can see that in continuous distribution case, this will be equivalent to running a vanilla ascending clock to observe the valuation of every bidder except for the highest bidder. The auctioneer then gets to price such information. However, if $F$ has some atom, a vanilla ascending clock will give rise to the event where everyone drops from the auction at the same time at the value of the atom $a\in\mathbb{R}^{+}_{0}$ with non-zero probability. If we use arbitrary tie-breaking, then ex-post incentive rationality will force the posted price to the winner to be at the price $P=a$. If the monopoly price for $F|_{>a}$ is strictly greater than $a$, this means that a bidder with value $V_{i}$ greater than but sufficiently close to $a$ will then want to deviate to report the value as $a$. Therefore, a more careful tie-breaking, and pricing is needed in order to ensure the strategyproofness of the auction. For example, the lookahead auction Ronen (2001) is a specific case of this where the tie-breaking is done arbitrarily to get a single winner among bidders of highest bids, and the posterior uses the identities and bids of all but the winner. However, since it is not a fully Bayesian framework, it remains unclear whether the additional information of tie-breaking can be utilized by the auctioneer. However, it is not clear which information is available to the auctioneer at the time of pricing.
3.  However, we can consider a bigger class of distribution to the one where $R$ is bounded and define $\text{OPT}(F,n)$ to be a supremum of expected revenue under any auction in the same setting satisfying Bayesian incentive compatibility and individual rationality.
4.  Similarly, we can also define it as a limit case where the auctioneer choose a sequence of price that does not have to be an aposteriori monopoly price.
