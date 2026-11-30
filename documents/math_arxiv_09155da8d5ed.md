---
url: https://arxiv.org/abs/2611.06757v1
published: 2026-11-04T16:35:58+00:00
source: arxiv
domain: math
license: CC0-1.0
---

# Proof of two conjectures on the log-concavity of partition ranks and cranks

Let $M(m,n)$ and $N(m,n)$ denote the numbers of partitions of $n$ with crank $m$ and rank $m$, respectively. Ji and Zang proved that the crank sequence $(M(m,n))_{|m|\leq n-1}$ is unimodal for every $n\geq 44$. Bringmann, Man, and Rolen subsequently established the unimodality of the rank sequence $(N(m,n))_{|m|\leq n-2}$ for every $n\geq 39$. Ji and Zang also conjectured that $(M(m,n))_{|m|\leq n-71}$ is log-concave for every $n\geq 72$, and that $(N(m,n))_{|m|\leq n-72}$ is log-concave for every $n\geq 73$. In this paper, we prove both conjectures.

## 1 Introduction

The rank and crank are two fundamental statistics in the theory of partitions. A *partition* $\lambda=(\lambda_{1},\ldots,\lambda_{r})$ of $n$ is a finite sequence satisfying

$$\lambda_{1}\geq\lambda_{2}\geq\cdots\geq\lambda_{r}>0\qquad\textrm{and}\qquad\lambda_{1}+\lambda_{2}+\cdots+\lambda_{r}=n.$$

The *rank* of $\lambda$, introduced by Dyson [10], is defined by

$$\textrm{rank}(\lambda)=\lambda_{1}-r.$$

Let $\omega(\lambda)$ denote the number of ones in $\lambda$ and $\mu(\lambda)$ denote the number of parts of $\lambda$ larger than $\omega(\lambda)$. The *crank* of $\lambda$, defined by Andrews and Garvan [1], is

$$\textrm{crank}(\lambda)=\begin{cases}\lambda_{1},&\text{if }\omega(\lambda)=0,\\[2.0pt] \mu(\lambda)-\omega(\lambda),&\text{if }\omega(\lambda)>0.\end{cases}$$

Let $p(n)$ denote the number of partitions of $n$. It was conjectured by Dyson [10] and confirmed by Atkin and Swinnerton-Dyer [2] that the rank of a partition could explain two of Ramanujan’s famous partition congruences $p(5n+4)\equiv 0\pmod{5}$ and $p(7n+5)\equiv 0\pmod{7}$. However, the rank fails to explain Ramanujan’s congruence modulo 11. Therefore Dyson [10] conjectured the existence of another statistic which would explain the third Ramanujan congruence. Andrews and Garvan [1, 11] successfully found the crank, and proved that the crank simultaneously explains the above three Ramanujan congruences.

A sequence of nonnegative numbers $(c_{n})_{n\geq 0}$ is said to be *unimodal* if there exists a $p$ such that

$$c_{0}\leq c_{1}\leq\cdots\leq c_{p-1}\leq c_{p}\geq c_{p+1}\geq\cdots.$$

We say $(c_{k})_{k\geq 0}$ is *log-concave* if $c_{k}^{2}-c_{k-1}c_{k+1}\geq 0$ for $k\geq 1$. Clearly, log-concavity with no internal zeros implies unimodality (or monotonicity). It is well known that the partition function satisfies $p(n+1)\geq p(n)$ for $n\geq 0$. Nicolas [15] and DeSalvo and Pak [8] independently proved that $(p(n))_{n}$ is log-concave for $n\geq 26$.

Let $N(m,n)$ and $M(m,n)$ denote the numbers of partitions of $n$ with rank $m$ and crank $m$, respectively. The unimodality of rank and crank has been studied from both combinatorial and analytic perspectives. For the rank sequence, Chan and Mao [6] proved that $N(m,n)\geq N(m+2,n)$ for $m,n\geq 0$. Thus the even and odd rank subsequences are separately unimodal. They ask the question to find conditions on the unimodality of $(N(m,n))_{m}$. Bringmann, Man and Rolen [5, Theorem 1.6] answered the question and proved that the sequence $(N(m,n))_{m}$ is unimodal for every $n\geq 39$ and $0\leq m\leq n-3$. For the crank sequence, Kim, Kim, and Seo [13] proved that, for each fixed nonnegative integer $m$, $M(m,n)>M(m+1,n)$ holds for all sufficiently large $n$. Ji and Zang [12] subsequently proved that the sequence $(M(m,n))_{m}$ is unimodal for every $n\geq 44$ and $0\leq m\leq n-2$.

Ji and Zang posed the following conjectures on the log-concavity of $(M(m,n))_{m}$ and $(N(m,n))_{m}$. See also Bringmann, Jennings-Shaffer, and Mahlburg [4].

###### Conjecture 1.1 ([12], Conjecture 11.1).

For every integer $n\geq 72$ and every integer $m$ with $|m|\leq n-72$,

$$M(m,n)^{2}\geq M(m-1,n)M(m+1,n).$$

###### Conjecture 1.2 ([12], Conjecture 11.3).

For every integer $n\geq 73$ and every integer $m$ with $|m|\leq n-73$,

$$N(m,n)^{2}\geq N(m-1,n)N(m+1,n).$$

Bringmann and Dousse [3] proved Dyson’s logistic asymptotic for the crank; Dousse and Mertens [9] obtained its rank counterpart. On each fixed range $|m|\leq L\sqrt{n}$, these results give, uniformly as $n\to\infty$,

$$\displaystyle M(m,n),\ N(m,n) \displaystyle\sim\frac{\pi p(n)}{4\sqrt{6n}}\operatorname{sech}^{2}\!\left(\frac{\pi m}{2\sqrt{6n}}\right).$$

The density $f(z)=\frac{1}{4}\operatorname{sech}^{2}(z/2)$ satisfies $-(\log f)^{\prime\prime}(z)=2f(z)>0$.

Liu and Zhou [14] introduced Garvan’s $k$-rank functions $A_{k}(m,n)$, where

$$A_{1}(m,n)=M(m,n),\qquad A_{2}(m,n)=N(m,n).$$

Zhou [16] proved that, for $k\in\{1,2\}$ and integers $n\geq 142+2k$ and $m$ satisfying $\frac{n}{2}-2k+2\leq|m|\leq n-k-71$,

$$\displaystyle A_{k}(m,n)^{2}>A_{k}(m-1,n)A_{k}(m+1,n).$$

The following theorem establishes strict log-concavity in the two conjectures.

###### Theorem 1.3.

For $k\in\{1,2\}$ and integers $n\geq 72$ and $m$ with $|m|\leq n-k-71$, we have

$$\displaystyle A_{k}(m,n)^{2}>A_{k}(m-1,n)A_{k}(m+1,n).$$

The case $k=1$ and $k=2$ in Theorem 1.3 imply Conjectures 1.1 and 1.2 respectively.

Ji and Zang [12, Section 11] have checked Conjecture 1.1 for $72\leq n\leq 10000$. We check that the inequality (1.4) is strict for both $k=1,2$ and $n\leq 5000.$ It suffices to prove Theorem 1.3 for $n\geq 5000$. The paper is organized as follows. In Section 2, we establish explicit estimates for the partition function, its smooth approximation, and the first difference of this approximation. In Section 3, we prove Theorem 1.3 for $n\geq 5000$ and $0\leq m\leq 2\sqrt{n}$. Section 4 establishes the inequality in Theorem 1.3 for $n\geq 5000$ and $2\sqrt{n}\leq m\leq n/2+1$. Finally, we complete the proof of Theorem 1.3 in Section 5, by combining these estimates with Zhou’s result (1.3).

## 2 Preliminaries

By convention, $p(0)=1$ and $p(n)=0$ for $n<0$. For $|q|<1$,

$$\sum_{n\geq 0}p(n)q^{n}=\frac{1}{(q;q)_{\infty}}=\frac{1}{\prod_{j\geq 1}(1-q^{j})}$$

For $k\in\{1,2\}$, integers $n\geq 2$ and $m\geq 0$, $A_{k}(m,n)$ can be expressed as the following finite alternating sum of partition numbers:

$$\displaystyle A_{k}(m,n)=\sum_{j\geq 1}(-1)^{j-1} \displaystyle\Bigl\{p\left(n-(k-\tfrac{1}{2})j^{2}-|m|j+\tfrac{j}{2}\right){}-p\left(n-(k-\tfrac{1}{2})j^{2}-|m|j-\tfrac{j}{2}\right)\Bigr\}.$$

See, for example, Zhou [16, p. 267]. Clearly by (2.2), $A_{k}(-m,n)=A_{k}(m,n)$ for $k=1,2$. Hence, to prove Theorem 1.3, it suffices to consider $0\leq m\leq n-k-71$.

When $A_{k}(m-1,n)$, $A_{k}(m,n)$ and $A_{k}(m+1,n)$ are positive, define

$$\displaystyle\Lambda_{k}(m,n)=\log\frac{A_{k}(m,n)^{2}}{A_{k}(m-1,n)A_{k}(m+1,n)}.$$

Then strict log-concavity of the sequence $(A_{k}(m,n))_{m}$ is equivalent to $\Lambda_{k}(m,n)>0$. We first derive estimates for the partition function and present a smooth approximation of $A_{k}(m,n)$. Then we establish a criterion for the positivity of $\Lambda_{k}(m,n)$ in (2.3) based on a smooth approximation.

### 2.1 The smooth approximation

#### 2.1.1 A smooth approximation for $p(n)$

For real $s>\tfrac{1}{24}$, define $P(s)$ by

$$\displaystyle P(s)=\frac{1}{4\sqrt{3}(s-\tfrac{1}{24})}\left(1-\frac{\sqrt{6}}{2\pi\sqrt{s-\tfrac{1}{24}}}\right)\exp\!\left(\pi\sqrt{\tfrac{2}{3}}\sqrt{s-\tfrac{1}{24}}\right).$$

For every integer $s\geq 1$, Bringmann, Man and Rolen [5, Lemma 2.4] established the bound

$$\displaystyle|p(s)-P(s)|\leq\frac{1}{8(s-\tfrac{1}{24})}\exp\!\left(\frac{\pi}{\sqrt{6}}\sqrt{s-\tfrac{1}{24}}\right).$$

For $s\geq 1$, they [5, Eq. (2.5)] proved

$$\displaystyle p(s)\leq\frac{1}{4\sqrt{3}(s-\tfrac{1}{24})}\exp\!\left(\pi\sqrt{\tfrac{2}{3}}\sqrt{s-\tfrac{1}{24}}\right).$$

However, the arguments in (2.2) eventually become negative, whereas $P(s)$ is defined for real $s>\tfrac{1}{24}$. To overcome this difficulty, we introduce an entire function $B(s)$, as a smooth approximation to $p(s).$ For a complex variable $s$, define

$$\displaystyle B(s)=\frac{1}{\sqrt{3}}\sum_{j=0}^{\infty}\frac{(j+1)(2\pi^{2}/3)^{j+1}}{(2j+3)!}\left(s-\tfrac{1}{24}\right)^{j}.$$

This power series converges for every complex $s$. Thus $B(s)$ is entire, and $B(\tfrac{1}{24})=\pi^{2}/(9\sqrt{3})$. Using the power series for $\cosh$ and $\sinh$ to sum (2.7), we obtain, for every complex $s\neq\tfrac{1}{24}$,

$$\displaystyle B(s)=\frac{1}{2\sqrt{3}(s-\tfrac{1}{24})}\left(\cosh\!\left(\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}\right)-\frac{\sinh\!\left(\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}\right)}{\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}}\right).$$

For real $s>\tfrac{1}{24}$, let

$$z=\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}.$$

Changing the sign of the square root replaces $z$ by $-z$. Since $\cosh(-z)=\cosh z$ and $\sinh(-z)/(-z)=\sinh z/z$, the value of $B(s)$ in (2.8) remains unchanged.

We next compare $B(s)$ with $P(s)$. We obtain

$$\displaystyle B(s) \displaystyle=\frac{1}{2\sqrt{3}(s-\tfrac{1}{24})}\left(\frac{e^{z}+e^{-z}}{2}-\frac{e^{z}-e^{-z}}{2z}\right)$$

$$\displaystyle=\frac{1}{4\sqrt{3}(s-\tfrac{1}{24})}\left[\left(e^{z}-\frac{e^{z}}{z}\right)+\left(e^{-z}+\frac{e^{-z}}{z}\right)\right]$$

$$\displaystyle=\frac{1}{4\sqrt{3}(s-\tfrac{1}{24})}\left[e^{z}\left(1-\frac{1}{z}\right)+e^{-z}\left(1+\frac{1}{z}\right)\right]$$

$$\displaystyle=\frac{e^{z}}{4\sqrt{3}(s-\tfrac{1}{24})}\left(1-\frac{1}{z}\right)+\frac{e^{-z}}{4\sqrt{3}(s-\tfrac{1}{24})}\left(1+\frac{1}{z}\right).$$

Thus, we have

$$\displaystyle B(s)=\frac{e^{\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}}}{4\sqrt{3}(s-\tfrac{1}{24})}\left(1-\frac{1}{\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}}\right)+\frac{e^{-\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}}}{4\sqrt{3}(s-\tfrac{1}{24})}\left(1+\frac{1}{\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}}\right).$$

By (2.4), we have

$$\displaystyle B(s)=P(s)+W(s)\qquad\text{for real }s>\tfrac{1}{24},$$

where

$$\displaystyle W(s)=\frac{e^{-\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}}}{4\sqrt{3}(s-\tfrac{1}{24})}\left(1+\frac{1}{\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}}\right).$$

###### Lemma 2.1.

Let $B$ be defined by (2.7), and let $r$ be a nonnegative integer. For real $s>0$, we have

$$\displaystyle 0<B^{(r+1)}\!\left(\tfrac{1}{24}+s\right)\leq\frac{\pi}{\sqrt{6s}}B^{(r)}\!\left(\tfrac{1}{24}+s\right).$$

For complex $s$, we have

$$\displaystyle\left|B^{(r)}\!\left(\tfrac{1}{24}+s\right)\right|\leq B^{(r)}\!\left(\tfrac{1}{24}+|s|\right).$$

For real $s\leq\tfrac{1}{24}$, we have

$$\displaystyle|B(s)|<1.$$

###### Proof.

For real $s>0$, we first use induction on $r$ to establish the integral representation

$$\displaystyle B^{(r)}\!\left(\tfrac{1}{24}+s\right)=\frac{\pi^{2r+2}}{2\cdot 6^{r+1}\sqrt{3}(r+1)!}\int_{-1}^{1}(1-u^{2})^{r+1}e^{\pi\sqrt{2s/3}\,u}\,\mathrm{d}u$$

For $r=0$, integration by parts gives

$$\displaystyle\int_{-1}^{1}(1-u^{2})e^{\pi\sqrt{2s/3}\,u}\,\mathrm{d}u=\frac{2}{\pi\sqrt{2s/3}}\int_{-1}^{1}ue^{\pi\sqrt{2s/3}\,u}\,\mathrm{d}u.$$

Again integration by parts yields

$$\displaystyle\int_{-1}^{1}ue^{\pi\sqrt{2s/3}\,u}\,\mathrm{d}u \displaystyle=\frac{e^{\pi\sqrt{2s/3}}+e^{-\pi\sqrt{2s/3}}}{\pi\sqrt{2s/3}}-\frac{1}{\pi\sqrt{2s/3}}\int_{-1}^{1}e^{\pi\sqrt{2s/3}\,u}\,\mathrm{d}u$$

$$\displaystyle=\frac{e^{\pi\sqrt{2s/3}}+e^{-\pi\sqrt{2s/3}}}{\pi\sqrt{2s/3}}-\frac{e^{\pi\sqrt{2s/3}}-e^{-\pi\sqrt{2s/3}}}{\pi^{2}(2s/3)}$$

$$\displaystyle=\frac{2\cosh\!\left(\pi\sqrt{2s/3}\right)}{\pi\sqrt{2s/3}}-\frac{3\sinh\!\left(\pi\sqrt{2s/3}\right)}{\pi^{2}s}.$$

Substituting (2.16) into (2.15) gives

$$\displaystyle\int_{-1}^{1}(1-u^{2})e^{\pi\sqrt{2s/3}\,u}\,\mathrm{d}u=\frac{6}{\pi^{2}s}\left(\cosh\!\left(\pi\sqrt{2s/3}\right)-\frac{\sinh\!\left(\pi\sqrt{2s/3}\right)}{\pi\sqrt{2s/3}}\right).$$

By the definition (2.8) of $B(s),$ multiplying (2.17) by $\pi^{2}/(12\sqrt{3})$, we get

$$\displaystyle\frac{\pi^{2}}{12\sqrt{3}}\int_{-1}^{1}(1-u^{2})e^{\pi\sqrt{2s/3}\,u}\,\mathrm{d}u=B\!\left(\tfrac{1}{24}+s\right).$$

Thus (2.14) holds for $r=0$.

Now suppose that (2.14) holds for some integer $r\geq 0$. Since the integrand and its partial derivative with respect to $s$ are continuous for $s>0$ and $-1\leq u\leq 1$, we may differentiate under the integral sign for every $s>0$. We use

$$\displaystyle\frac{\mathrm{d}}{\mathrm{d}u}(1-u^{2})^{r+2}=-2(r+2)u(1-u^{2})^{r+1}.$$

Integration by parts therefore gives

$$\displaystyle\int_{-1}^{1}u(1-u^{2})^{r+1}e^{\pi\sqrt{2s/3}\,u}\,\mathrm{d}u=\frac{\pi\sqrt{2s/3}}{2(r+2)}\int_{-1}^{1}(1-u^{2})^{r+2}e^{\pi\sqrt{2s/3}\,u}\,\mathrm{d}u,$$

where the boundary terms vanish at $u=-1$ and $u=1$. Differentiating (2.14) and then applying (2.18), we obtain

$$\displaystyle B^{(r+1)}\!\left(\tfrac{1}{24}+s\right) \displaystyle=\frac{\pi^{2r+2}}{2\cdot 6^{r+1}\sqrt{3}(r+1)!}\frac{\pi}{\sqrt{6s}}\int_{-1}^{1}u(1-u^{2})^{r+1}e^{\pi\sqrt{2s/3}\,u}\,\mathrm{d}u$$

$$\displaystyle=\frac{\pi^{2r+2}}{2\cdot 6^{r+1}\sqrt{3}(r+1)!}\frac{\pi^{2}}{6(r+2)}\int_{-1}^{1}(1-u^{2})^{r+2}e^{\pi\sqrt{2s/3}\,u}\,\mathrm{d}u$$

$$\displaystyle=\frac{\pi^{2r+4}}{2\cdot 6^{r+2}\sqrt{3}(r+2)!}\int_{-1}^{1}(1-u^{2})^{r+2}e^{\pi\sqrt{2s/3}\,u}\,\mathrm{d}u.$$

By induction, (2.14) holds for all integers $r\geq 0$ and all real $s>0$.

We next show that (2.14) holds for all complex $s$. Expanding the exponential $e^{\pi\sqrt{2s/3}\,u}$ in (2.14) and integrating term by term gives

$$\displaystyle\int_{-1}^{1}(1-u^{2})^{r+1}e^{\pi\sqrt{2s/3}\,u}\,\mathrm{d}u=\sum_{\ell=0}^{\infty}\frac{(2\pi^{2}s/3)^{\ell}}{(2\ell)!}\int_{-1}^{1}u^{2\ell}(1-u^{2})^{r+1}\,\mathrm{d}u.$$

Indeed, the exponential series converges uniformly in $u$ on the integration interval, and every odd power of $u$ integrates to zero. Each integral on the right is at most $2$, so the resulting power series converges uniformly on bounded sets of complex $s$. Both sides of (2.14) are entire functions of $s$ and agree for every real $s>0$. Since the positive real axis has a limit point at $s=1$ inside their common domain, the identity theorem for analytic functions implies that (2.14) holds for every complex $s$.

We now prove (2.11). For real $s>0$, the integral in (2.14) is positive, so $B^{(r)}(\tfrac{1}{24}+s)>0$. Differentiating (2.14) with respect to $s$, we obtain

$$\displaystyle B^{(r+1)}\!\left(\tfrac{1}{24}+s\right) \displaystyle=\frac{\pi^{2r+2}}{2\cdot 6^{r+1}\sqrt{3}(r+1)!}\int_{-1}^{1}(1-u^{2})^{r+1}\frac{\partial}{\partial s}e^{\pi\sqrt{2s/3}\,u}\,\mathrm{d}u$$

$$\displaystyle=\frac{\pi^{2r+2}}{2\cdot 6^{r+1}\sqrt{3}(r+1)!}\frac{\pi}{\sqrt{6s}}\int_{-1}^{1}u(1-u^{2})^{r+1}e^{\pi\sqrt{2s/3}\,u}\,\mathrm{d}u.$$

Dividing by $B^{(r)}(\tfrac{1}{24}+s)>0$ and using (2.14) gives

$$\displaystyle\frac{B^{(r+1)}(\tfrac{1}{24}+s)}{B^{(r)}(\tfrac{1}{24}+s)} \displaystyle=\frac{\pi}{\sqrt{6s}}\frac{\displaystyle\int_{-1}^{1}u(1-u^{2})^{r+1}e^{\pi\sqrt{2s/3}\,u}\,\mathrm{d}u}{\displaystyle\int_{-1}^{1}(1-u^{2})^{r+1}e^{\pi\sqrt{2s/3}\,u}\,\mathrm{d}u}.$$

Note that the numerator in (2.20)

$$\displaystyle\int_{-1}^{1}u(1-u^{2})^{r+1}e^{\pi\sqrt{2s/3}\,u}\,\mathrm{d}u= \displaystyle\int_{0}^{1}u(1-u^{2})^{r+1}e^{au}\,du-\int_{0}^{1}u(1-u^{2})^{r+1}e^{-au}\,du$$

$$\displaystyle=\int_{0}^{1}u(1-u^{2})^{r+1}(e^{au}-e^{-au})\,du$$

$$\displaystyle=2\int_{0}^{1}u(1-u^{2})^{r+1}\sinh(au)\,du>0.$$

Moreover, since $u<1$, the numerator is strictly smaller than its denominator. Hence, we prove (2.11).

We next prove (2.12). Differentiating (2.7) $r$ times gives

$$\displaystyle B^{(r)}\!\left(\tfrac{1}{24}+s\right)=\frac{1}{\sqrt{3}}\sum_{j=0}^{\infty}\frac{(j+r+1)!(2\pi^{2}/3)^{j+r+1}}{j!(2j+2r+3)!}\,s^{j}.$$

All coefficients in this series are positive. Therefore,

$$\displaystyle\left|B^{(r)}\!\left(\tfrac{1}{24}+s\right)\right| \displaystyle\leq\frac{1}{\sqrt{3}}\sum_{j=0}^{\infty}\frac{(j+r+1)!(2\pi^{2}/3)^{j+r+1}}{j!(2j+2r+3)!}\,|s|^{j}=B^{(r)}\!\left(\tfrac{1}{24}+|s|\right),$$

which proves (2.12).

Finally, let $s\leq 1/24$. By (2.14) with $r=0$, we have

$$B(s)=\frac{\pi^{2}}{12\sqrt{3}}\int_{-1}^{1}(1-u^{2})e^{\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}\,u}\,\mathrm{d}u.$$

Since $s\leq 1/{24}$, the square root is purely imaginary or zero. Thus,

$$\displaystyle|B(s)|\leq\frac{\pi^{2}}{12\sqrt{3}}\int_{-1}^{1}(1-u^{2})\,\mathrm{d}u=\frac{\pi^{2}}{9\sqrt{3}}<1.$$

This proves (2.13). ∎

#### 2.1.2 A smooth approximation for $A_{k}(m,n)$

As in (2.2), for $k\in\{1,2\}$, $n\geq 2$ and $m\geq 0$, we define

$$\displaystyle\mathcal{A}_{k}(m,n)=\sum_{j\geq 1}(-1)^{j-1} \displaystyle\Bigl\{B\left(n-(k-\tfrac{1}{2})j^{2}-mj+\tfrac{j}{2}\right)-B\left(n-(k-\tfrac{1}{2})j^{2}-mj-\tfrac{j}{2}\right)\Bigr\}.$$

For real $s<\tfrac{1}{24}$, let

$$\widetilde{z}=\pi\sqrt{\tfrac{2}{3}(\tfrac{1}{24}-s)}>0.$$

Since $\cosh(iz)=\cos z$ and $\sinh(iz)=i\sin z$, by (2.8), we have

$$B(s)=\frac{1}{2\sqrt{3}(\tfrac{1}{24}-s)}\left(\frac{\sin\widetilde{z}}{\widetilde{z}}-\cos\widetilde{z}\right).$$

Using $|\sin\widetilde{z}|\leq 1$ and $|\cos\widetilde{z}|\leq 1$, we obtain

$$|B(s)|\leq\frac{1}{2\sqrt{3}(\tfrac{1}{24}-s)}\left(1+\frac{1}{\widetilde{z}}\right).$$

As real $s\to-\infty$, we have $\widetilde{z}\to\infty$ and $(\tfrac{1}{24}-s)/|s|\to 1$. Therefore,

$$B(s)=O(|s|^{-1})\qquad\text{as real }s\to-\infty.$$

Fix $k\in\{1,2\}$, $n>\tfrac{1}{24}$, and $m\in\mathbb{R}$,

$$\frac{n-\left(k-\tfrac{1}{2}\right)j^{2}-mj\pm\tfrac{j}{2}}{j^{2}}=-\left(k-\tfrac{1}{2}\right)+\frac{-m\pm\tfrac{1}{2}}{j}+\frac{n}{j^{2}}\longrightarrow-\left(k-\tfrac{1}{2}\right)<0\qquad\text{as }j\to\infty.$$

Consequently, for all sufficiently large $j$,

$$\left|n-\left(k-\tfrac{1}{2}\right)j^{2}-mj\pm\tfrac{j}{2}\right|\geq\frac{1}{2}\left(k-\tfrac{1}{2}\right)j^{2}.$$

By (2.24), we obtain the $j$-th summand in (2.23)

$$\displaystyle\left|(-1)^{j-1}\Bigl\{B\left(n-(k-\tfrac{1}{2})j^{2}-mj+\tfrac{j}{2}\right)-B\left(n-(k-\tfrac{1}{2})j^{2}-mj-\tfrac{j}{2}\right)\Bigr\}\right|=O(j^{-2}).$$

Since $\sum_{j\geq 1}j^{-2}$ converges, the series in (2.23) converges absolutely for every real $m$.

###### Lemma 2.2.

Let $k\in\{1,2\}$, and let $n>\tfrac{1}{24}$ be real. For every real $m$, the function $\mathcal{A}_{k}(m,n)$ defined by (2.23) satisfies

$$\displaystyle\mathcal{A}_{k}(m,n)=\int_{0}^{\infty}\frac{t}{\sinh(\pi t)}\int_{-1/2}^{1/2}\Re B^{\prime}\!\left(n+\left(k-\tfrac{1}{2}\right)t^{2}-i(m+u)t\right)\,\mathrm{d}u\,\mathrm{d}t.$$

###### Proof.

For complex $z$, define

$$\displaystyle g(z)={} \displaystyle B\!\left(n-\left(k-\tfrac{1}{2}\right)z^{2}-\left(m-\tfrac{1}{2}\right)z\right)-B\!\left(n-\left(k-\tfrac{1}{2}\right)z^{2}-\left(m+\tfrac{1}{2}\right)z\right).$$

We prove (2.25) by applying the residue theorem to $g(z).$

Since $B$ is entire by (2.7), $g$ is entire. The coefficients in (2.7) are real, and $k,n,m$ are real. Hence

$$\displaystyle g(\overline{z})=\overline{g(z)}.$$

Moreover, $g(0)=0$, so the singularity of $g(z)/\sin(\pi z)$ at zero is removable.

We first estimate $g(z)$ for large $|z|$. For either $b=m-\tfrac{1}{2}$ or $b=m+\tfrac{1}{2}$, choose the square root in the second factor below to tend to $1$ as $|z|\to\infty$. Then

$$\displaystyle\sqrt{n-\tfrac{1}{24}-\left(k-\tfrac{1}{2}\right)z^{2}-bz} \displaystyle=i\sqrt{k-\tfrac{1}{2}}\,z\sqrt{1+\frac{b}{(k-\tfrac{1}{2})z}-\frac{n-\tfrac{1}{24}}{(k-\tfrac{1}{2})z^{2}}}$$

$$\displaystyle=i\sqrt{k-\tfrac{1}{2}}\,z+O(1).$$

This choice is allowed because (2.8) is unchanged when the sign of its square root is reversed. It follows from (2.28) that

$$\displaystyle\left|\Re\sqrt{n-\tfrac{1}{24}-\left(k-\tfrac{1}{2}\right)z^{2}-bz}\right|\leq\sqrt{k-\tfrac{1}{2}}\,|\Im z|+O(1).$$

Also, the triangle inequality gives

$$\displaystyle\left|n-\tfrac{1}{24}-\left(k-\tfrac{1}{2}\right)z^{2}-bz\right|\geq\left(k-\tfrac{1}{2}\right)|z|^{2}-|b||z|-\left(n-\tfrac{1}{24}\right)\geq\frac{k-\tfrac{1}{2}}{2}|z|^{2}$$

for sufficiently large $|z|$. Using these estimates in (2.8), together with the exponential expressions for $\cosh$ and $\sinh$, we obtain

$$\displaystyle g(z)=O\!\left(|z|^{-2}e^{\pi\sqrt{(2k-1)/3}\,|\Im z|}\right)\qquad\text{as }|z|\to\infty.$$

Let $R=N+\tfrac{1}{2}$, where $N$ is a positive integer, and let $\Gamma_{R}$ be the positively oriented rectangle with vertices

$$\displaystyle-iR,\qquad R-iR,\qquad R+iR,\qquad iR.$$

Its interior contains the integers $1,\ldots,N$. At each such integer $j$, we have

$$\displaystyle\operatorname{Res}_{z=j}\frac{g(z)}{\sin(\pi z)}=\frac{g(j)}{\pi\cos(\pi j)}=\frac{(-1)^{j}g(j)}{\pi}.$$

Therefore, the residue theorem gives

$$\displaystyle\int_{\Gamma_{R}}\frac{g(z)}{\sin(\pi z)}\,\mathrm{d}z=2i\sum_{j=1}^{N}(-1)^{j}g(j).$$

We next show that the integrals over the right, upper, and lower sides tend to zero. On the right side, $z=R+iy$ and

$$\displaystyle|\sin(\pi z)|=\cosh(\pi y).$$

On the upper and lower sides, $z=x\pm iR$, and

$$\displaystyle|\sin(\pi z)|^{2}=\sin^{2}(\pi x)+\sinh^{2}(\pi R)\geq\sinh^{2}(\pi R).$$

Since $|z|\geq R$ on these three sides, (2.29) implies

$$\displaystyle\frac{g(z)}{\sin(\pi z)}=O\!\left(R^{-2}e^{-\pi(1-\sqrt{(2k-1)/3})|\Im z|}\right)=O(R^{-2}).$$

Here we used $\sqrt{(2k-1)/3}\leq 1$ for $k=1,2$. Their total length is $4R$, so their total contribution is $O(R^{-1})$. In particular, this contribution also tends to zero when $k=2$.

On the left side of $\Gamma_{R}$, the path runs from $iR$ to $-iR$. Substituting $z=it$ and using $\sin(\pi it)=i\sinh(\pi t)$, we obtain

$$\displaystyle\int_{iR}^{-iR}\frac{g(z)}{\sin(\pi z)}\,\mathrm{d}z=-\int_{-R}^{R}\frac{g(it)}{\sinh(\pi t)}\,\mathrm{d}t=-\int_{0}^{R}\frac{g(it)-g(-it)}{\sinh(\pi t)}\,\mathrm{d}t=-2i\int_{0}^{R}\frac{\Im g(it)}{\sinh(\pi t)}\,\mathrm{d}t,$$

where the last equality follows from (2.27).

The integral in (2.31) converges absolutely as $R\to\infty$. Indeed, $g(0)=0$ gives $g(it)=O(t)$ near zero. At infinity, (2.29) gives

$$\displaystyle\frac{|g(it)|}{\sinh(\pi t)}=O(t^{-2}),$$

because $\sqrt{(2k-1)/3}\leq 1$. Combining (2.30) and (2.31), and letting $N\to\infty$, we therefore obtain

$$\displaystyle\mathcal{A}_{k}(m,n)=\sum_{j=1}^{\infty}(-1)^{j-1}g(j)=\int_{0}^{\infty}\frac{\Im g(it)}{\sinh(\pi t)}\,\mathrm{d}t.$$

The first equality follows from (2.23) and (2.26).

Finally, the fundamental theorem of calculus gives

$$\displaystyle g(it) \displaystyle=-\int_{-1/2}^{1/2}\frac{\mathrm{d}}{\mathrm{d}u}B\!\left(n+\left(k-\tfrac{1}{2}\right)t^{2}-i(m+u)t\right)\,\mathrm{d}u$$

$$\displaystyle=it\int_{-1/2}^{1/2}B^{\prime}\!\left(n+\left(k-\tfrac{1}{2}\right)t^{2}-i(m+u)t\right)\,\mathrm{d}u.$$

Taking imaginary parts yields

$$\displaystyle\Im g(it)=t\int_{-1/2}^{1/2}\Re B^{\prime}\!\left(n+\left(k-\tfrac{1}{2}\right)t^{2}-i(m+u)t\right)\,\mathrm{d}u.$$

Substitution into (2.32) proves (2.25). ∎

The integral representation also shows that $\mathcal{A}_{k}(m,n)$ is even in $m$. Indeed, the real coefficients in (2.7) give $B^{\prime}(\overline{s})=\overline{B^{\prime}(s)}$. Replacing $m$ by $-m$ in (2.25) and then replacing $u$ by $-u$, the expression inside $B^{\prime}$ becomes the complex conjugate of the original expression. Its real part is unchanged, so

$$\displaystyle\mathcal{A}_{k}(-m,n)=\mathcal{A}_{k}(m,n)\qquad\text{for every real }m.$$

We next justify differentiation of (2.25) with respect to $m$. For $r=0,1,2$ and complex $s\neq\tfrac{1}{24}$, (2.12) and repeated applications of (2.11) give

$$\displaystyle|B^{(r+1)}(s)| \displaystyle\leq\left(\frac{\pi}{\sqrt{6|s-\tfrac{1}{24}|}}\right)^{r+1}B\!\left(\tfrac{1}{24}+|s-\tfrac{1}{24}|\right)$$

$$\displaystyle\leq\frac{\pi^{r+1}e^{\pi\sqrt{2/3}\sqrt{|s-\tfrac{1}{24}|}}}{2\sqrt{3}\,6^{(r+1)/2}|s-\tfrac{1}{24}|^{(r+3)/2}}.$$

For the second inequality, we used (2.8): for real $v>0$,

$$\displaystyle 0<B\!\left(\tfrac{1}{24}+v\right)\leq\frac{e^{\pi\sqrt{2v/3}}}{2\sqrt{3}\,v}.$$

For $m$ in any bounded real interval and $-\tfrac{1}{2}\leq u\leq\tfrac{1}{2}$, we have, uniformly as $t\to\infty$,

$$\displaystyle\left|n-\tfrac{1}{24}+\left(k-\tfrac{1}{2}\right)t^{2}-i(m+u)t\right|$$

$$\displaystyle\qquad=\sqrt{\left(n-\tfrac{1}{24}+\left(k-\tfrac{1}{2}\right)t^{2}\right)^{2}+(m+u)^{2}t^{2}}=\left(k-\tfrac{1}{2}\right)t^{2}+O(1).$$

Consequently, (2.35) implies

$$\displaystyle\frac{t^{r+1}}{\sinh(\pi t)}\left|B^{(r+1)}\!\left(n+\left(k-\tfrac{1}{2}\right)t^{2}-i(m+u)t\right)\right|=O\!\left(t^{-2}e^{-\pi(1-\sqrt{(2k-1)/3})t}\right)=O(t^{-2}).$$

Near $t=0$, the derivatives of $B$ remain bounded uniformly in these ranges of $m$ and $u$. Since $t^{r+1}/\sinh(\pi t)=O(t^{r})$, the expressions on the left of (2.36) are integrable near zero as well.

These bounds provide integrable upper bounds independent of $m$ on each bounded real interval. Thus the dominated convergence theorem justifies two differentiations of (2.25) under the integral sign and shows that both derivatives are continuous. By the chain rule, each differentiation contributes a factor $-it$. Using $\Re(-iz)=\Im z$ and $(-i)^{2}=-1$, we obtain

$$\displaystyle\frac{\partial}{\partial m}\mathcal{A}_{k}(m,n)=\int_{0}^{\infty}\frac{t^{2}}{\sinh(\pi t)}\int_{-1/2}^{1/2}\Im B^{\prime\prime}\!\left(n+\left(k-\tfrac{1}{2}\right)t^{2}-i(m+u)t\right)\,\mathrm{d}u\,\mathrm{d}t$$

and

$$\displaystyle\frac{\partial^{2}}{\partial m^{2}}\mathcal{A}_{k}(m,n)=-\int_{0}^{\infty}\frac{t^{3}}{\sinh(\pi t)}\int_{-1/2}^{1/2}\Re B^{\prime\prime\prime}\!\left(n+\left(k-\tfrac{1}{2}\right)t^{2}-i(m+u)t\right)\,\mathrm{d}u\,\mathrm{d}t.$$

All three integrals in (2.25), (2.37), and (2.38) converge absolutely.

###### Lemma 2.3.

Let $A_{k}(m,n)$ be defined by (1.2), and let $\mathcal{A}_{k}(m,n)$ be defined by (2.23). For $k\in\{1,2\}$ and integers $n\geq 5000$ and $m\geq 0$, we have

$$\displaystyle|A_{k}(m,n)-\mathcal{A}_{k}(m,n)|<\frac{2}{5\sqrt{n}}\exp\!\left(\pi\sqrt{\frac{n-\tfrac{1}{24}}{6}}\right).$$

###### Proof.

We first obtain a bound for $|p(s)-B(s)|$ at integer values of $s$. For real $s>\tfrac{1}{24}$, direct differentiation gives

$$\displaystyle\frac{\mathrm{d}}{\mathrm{d}s}\left(\frac{\exp\!\left(\pi\sqrt{(s-\tfrac{1}{24})/6}\right)}{8(s-\tfrac{1}{24})}\right)=\frac{\exp\!\left(\pi\sqrt{(s-\tfrac{1}{24})/6}\right)}{8(s-\tfrac{1}{24})^{2}}\left(\frac{\pi}{2}\sqrt{\frac{s-\tfrac{1}{24}}{6}}-1\right).$$

The factor outside the parentheses is positive. The expression inside the parentheses increases with $s$, so the derivative can change sign only from negative to positive. Hence the maximum of the expression being differentiated on $1\leq s\leq n$ occurs at one of the endpoints.

At $s=1$, its value satisfies

$$\displaystyle\frac{3}{23}\exp\!\left(\frac{\pi\sqrt{23}}{12}\right)<2.$$

Comparing the two endpoint values therefore gives

$$\displaystyle\frac{\exp\!\left(\pi\sqrt{(s-\tfrac{1}{24})/6}\right)}{8(s-\tfrac{1}{24})}<\frac{\exp\!\left(\pi\sqrt{(n-\tfrac{1}{24})/6}\right)}{8(n-\tfrac{1}{24})}+2$$

for $1\leq s\leq n$.

For real $s\geq 1$, (2.10) also gives

$$\displaystyle 0<W(s)<\frac{1}{2\sqrt{3}(s-\tfrac{1}{24})}<1.$$

Indeed, the exponential factor is less than $1$, and the expression inside its parentheses is less than $2$. By (2.9), we have $B(s)=P(s)+W(s)$. Combining (2.5) and (2.41), we obtain

$$\displaystyle|p(s)-B(s)|\leq|p(s)-P(s)|+W(s)<\frac{\exp\!\left(\pi\sqrt{(n-\tfrac{1}{24})/6}\right)}{8(n-\tfrac{1}{24})}+3$$

for every integer $1\leq s\leq n$.

At $s=0$, the convention $p(0)=1$ and (2.13) give $|p(0)-B(0)|<2$. For negative integers $s$, we have $p(s)=0$, so

$$\displaystyle|p(s)-B(s)|=|B(s)|<1.$$

Thus, for every integer $s\leq n$, we have

$$\displaystyle|p(s)-B(s)|<\frac{\exp\!\left(\pi\sqrt{(n-\tfrac{1}{24})/6}\right)}{8(n-\tfrac{1}{24})}+3.$$

We now apply these bounds to the sums defining $A_{k}(m,n)$ and $\mathcal{A}_{k}(m,n)$. For each positive integer $j$, write

$$\displaystyle s_{j}=n-\left(k-\tfrac{1}{2}\right)j^{2}-mj+\frac{j}{2}.$$

Both $s_{j}$ and $s_{j}-j$ are integers. Since $k\geq 1$ and $m\geq 0$, we have

$$\displaystyle s_{j}\leq n-\frac{j(j-1)}{2}\leq n.$$

Subtracting (2.23) from (2.2) gives

$$\displaystyle A_{k}(m,n)-\mathcal{A}_{k}(m,n)=\sum_{j=1}^{\infty}(-1)^{j-1}\Bigl(p(s_{j})-B(s_{j})-p(s_{j}-j)+B(s_{j}-j)\Bigr).$$

Applying the triangle inequality twice to (2.46), we obtain

$$\displaystyle|A_{k}(m,n)-\mathcal{A}_{k}(m,n)| \displaystyle\leq\sum_{j=1}^{\infty}\left|p(s_{j})-B(s_{j})-p(s_{j}-j)+B(s_{j}-j)\right|$$

$$\displaystyle\leq\sum_{j=1}^{\infty}\Bigl(|p(s_{j})-B(s_{j})|+|p(s_{j}-j)-B(s_{j}-j)|\Bigr).$$

We now estimate the right-hand side of (2.47) in three parts.

First, consider the indices for which $s_{j}\geq 0$. If $j\geq 3\sqrt{n}/2$, then (2.45) gives

$$\displaystyle s_{j}\leq n-\frac{1}{2}\frac{3\sqrt{n}}{2}\left(\frac{3\sqrt{n}}{2}-1\right)=-\frac{n}{8}+\frac{3\sqrt{n}}{4}<0,$$

since $n\geq 5000$. Therefore $s_{j}\geq 0$ implies $j<3\sqrt{n}/2$. There are fewer than $3\sqrt{n}/2$ such indices. For every positive integer $j$ with $s_{j}\geq 0$, we have $s_{j}\leq n$ and $s_{j}-j\leq n$ by (2.45). Applying (2.43) at $s=s_{j}$ and $s=s_{j}-j$, we obtain

$$\displaystyle|p(s_{j})-B(s_{j})|+|p(s_{j}-j)-B(s_{j}-j)|<2\left(\frac{\exp\!\left(\pi\sqrt{(n-\tfrac{1}{24})/6}\right)}{8(n-\tfrac{1}{24})}+3\right).$$

As shown above, $s_{j}\geq 0$ implies $j<3\sqrt{n}/2$, so there are fewer than $3\sqrt{n}/2$ such indices. Therefore, the terms in (2.47) with $s_{j}\geq 0$ satisfy

$$\displaystyle\sum_{\begin{subarray}{c}j\geq 1\\ s_{j}\geq 0\end{subarray}}\Bigl(|p(s_{j})-B(s_{j})|+|p(s_{j}-j)-B(s_{j}-j)|\Bigr)<3\sqrt{n}\left(\frac{\exp\!\left(\pi\sqrt{(n-\tfrac{1}{24})/6}\right)}{8(n-\tfrac{1}{24})}+3\right).$$

Next, consider the indices with $s_{j}<0$ and $j\leq 4\sqrt{n}$. Then $s_{j}-j<0$ as well. By (2.42), each summand in (2.47) is less than $2$. There are at most $4\sqrt{n}$ such indices, so their total contribution is less than $8\sqrt{n}$.

It remains to consider $j>4\sqrt{n}$. In this case $n<j^{2}/16$ and $j>4$, so (2.45) gives

$$\displaystyle s_{j}<-\frac{7j^{2}}{16}+\frac{j}{2}\leq-\frac{5j^{2}}{16}<-\frac{j^{2}}{4}.$$

The same upper bound holds for $s_{j}-j$.

For real $s<-j^{2}/4$, the hyperbolic functions in (2.8) become trigonometric functions. Using $|\cos x|\leq 1$ and $|\sin x|\leq 1$, we obtain

$$\displaystyle|B(s)|\leq\frac{1}{2\sqrt{3}(\tfrac{1}{24}-s)}\left(1+\frac{1}{\pi\sqrt{\tfrac{2}{3}(\tfrac{1}{24}-s)}}\right)<\frac{2}{\sqrt{3}j^{2}}\left(1+\frac{\sqrt{6}}{\pi j}\right)<\frac{3}{j^{2}}.$$

The last inequality follows from $j>4$ and $\pi>3$. Since $p(s_{j})=p(s_{j}-j)=0$ in this range, (2.50) shows that its contribution is less than

$$\displaystyle 6\sum_{j>4\sqrt{n}}\frac{1}{j^{2}}\leq 6\int_{4\sqrt{n}-1}^{\infty}\frac{\,\mathrm{d}x}{x^{2}}=\frac{6}{4\sqrt{n}-1}<\frac{2}{\sqrt{n}}.$$

Combining the three contributions, we obtain

$$\displaystyle|A_{k}(m,n)-\mathcal{A}_{k}(m,n)| \displaystyle<\frac{3\sqrt{n}}{8(n-\tfrac{1}{24})}\exp\!\left(\pi\sqrt{\frac{n-\tfrac{1}{24}}{6}}\right)+17\sqrt{n}+\frac{2}{\sqrt{n}}$$

$$\displaystyle<\frac{3\sqrt{n}}{8(n-\tfrac{1}{24})}\exp\!\left(\pi\sqrt{\frac{n-\tfrac{1}{24}}{6}}\right)+18\sqrt{n}.$$

Finally, we compare (2.52) with the right-hand side of (2.39). Since $n\geq 5000$, we have

$$\displaystyle\pi\sqrt{\frac{n-\tfrac{1}{24}}{6}}>\sqrt{n}.$$

The exponential series has positive terms, so

$$\displaystyle e^{\sqrt{n}}>\frac{(\sqrt{n})^{6}}{6!}=\frac{n^{3}}{720}.$$

Consequently,

$$\displaystyle 18n\exp\!\left(-\pi\sqrt{\frac{n-\tfrac{1}{24}}{6}}\right)<18ne^{-\sqrt{n}}<\frac{12960}{n^{2}}<\frac{1}{50}.$$

Also, direct rearrangement gives

$$\displaystyle\frac{3n}{8(n-\tfrac{1}{24})}<\frac{19}{50}\qquad\text{for }n\geq 5000.$$

Multiplying (2.52) by $\sqrt{n}\exp\!\left(-\pi\sqrt{(n-\tfrac{1}{24})/6}\right)$ and using (2.54), we obtain

$$\displaystyle\sqrt{n}\exp\!\left(-\pi\sqrt{\frac{n-\tfrac{1}{24}}{6}}\right)|A_{k}(m,n)-\mathcal{A}_{k}(m,n)| \displaystyle<\frac{3n}{8(n-\tfrac{1}{24})}+18n\exp\!\left(-\pi\sqrt{\frac{n-\tfrac{1}{24}}{6}}\right)$$

$$\displaystyle<\frac{19}{50}+\frac{1}{50}=\frac{2}{5}.$$

Rearranging proves (2.39). ∎

### 2.2 The relative error

###### Lemma 2.4.

For a fixed real number $m$, let $G(x)$ be a positive function defined for $m-1\leq x\leq m+1$. Assume that its first and second derivatives with respect to $x$ are continuous on this interval. Then

$$\displaystyle\log\frac{G(m)^{2}}{G(m-1)G(m+1)}=-\int_{-1}^{1}(1-|t|)(\log G)^{\prime\prime}(m+t)\,\mathrm{d}t.$$

###### Proof.

Since $G(x)>0$, the function $\log G(x)$ also has continuous first and second derivatives. By Taylor’s theorem with integral remainder,

$$\displaystyle\log G(m+1) \displaystyle=\log G(m)+(\log G)^{\prime}(m)+\int_{0}^{1}(1-t)(\log G)^{\prime\prime}(m+t)\,\mathrm{d}t,$$

$$\displaystyle\log G(m-1) \displaystyle=\log G(m)-(\log G)^{\prime}(m)+\int_{0}^{1}(1-t)(\log G)^{\prime\prime}(m-t)\,\mathrm{d}t.$$

Adding (2.56) and (2.57), we obtain

$$\displaystyle\log\frac{G(m)^{2}}{G(m-1)G(m+1)} \displaystyle=-\int_{0}^{1}(1-t)(\log G)^{\prime\prime}(m+t)\,\mathrm{d}t-\int_{0}^{1}(1-t)(\log G)^{\prime\prime}(m-t)\,\mathrm{d}t$$

$$\displaystyle=-\int_{-1}^{0}(1+t)(\log G)^{\prime\prime}(m+t)\,\mathrm{d}t-\int_{0}^{1}(1-t)(\log G)^{\prime\prime}(m+t)\,\mathrm{d}t$$

$$\displaystyle=-\int_{-1}^{1}(1-|t|)(\log G)^{\prime\prime}(m+t)\,\mathrm{d}t,$$

where the second equality follows by replacing $t$ with $-t$ in the integral involving $m-t$, and the last equality follows from $1-|t|=1+t$ on $[-1,0]$ and $1-|t|=1-t$ on $[0,1]$. This proves (2.55). ∎

###### Lemma 2.5.

Let $0\leq\eta<1$, and let $x_{j}>0$ and $b_{j}\in\mathbb{R}$ for $j=-1,0,1$. Suppose that $\left|\frac{b_{j}}{x_{j}}-1\right|\leq\eta.$ Then $b_{j}>0$ for $j=-1,0,1$, and

$$\displaystyle\left|\log\frac{b_{0}^{2}}{b_{-1}b_{1}}-\log\frac{x_{0}^{2}}{x_{-1}x_{1}}\right|\leq\frac{4\eta}{1-\eta}.$$

###### Proof.

By the assumption, we have $0<1-\eta\leq\frac{b_{j}}{x_{j}}\leq 1+\eta.$ Since $x_{j}>0$, it follows that $b_{j}>0$.

For each $j$ such that $b_{j}\neq x_{j}$, the mean value theorem gives a number $\xi_{j}$ between $1$ and $b_{j}/x_{j}$ such that $\log\frac{b_{j}}{x_{j}}-\log 1=\frac{b_{j}/x_{j}-1}{\xi_{j}}.$ Both $1$ and $b_{j}/x_{j}$ are at least $1-\eta$, so $\xi_{j}\geq 1-\eta>0$. Therefore,

$$\displaystyle\left|\log\frac{b_{j}}{x_{j}}\right|=\frac{|b_{j}/x_{j}-1|}{\xi_{j}}\leq\frac{|b_{j}/x_{j}-1|}{1-\eta}\leq\frac{\eta}{1-\eta}.$$

The same bound holds when $b_{j}=x_{j}$, since the left-hand side is zero.

Finally, applying the triangle inequality, we obtain

$$\displaystyle\left|\log\frac{b_{0}^{2}}{b_{-1}b_{1}}-\log\frac{x_{0}^{2}}{x_{-1}x_{1}}\right| \displaystyle=\left|2\log\frac{b_{0}}{x_{0}}-\log\frac{b_{-1}}{x_{-1}}-\log\frac{b_{1}}{x_{1}}\right|$$

$$\displaystyle\leq 2\left|\log\frac{b_{0}}{x_{0}}\right|+\left|\log\frac{b_{-1}}{x_{-1}}\right|+\left|\log\frac{b_{1}}{x_{1}}\right|$$

$$\displaystyle\leq\frac{4\eta}{1-\eta}.$$

This proves (2.58). ∎

## 3 The case $n\geq 5000$ and $0\leq m\leq 2\sqrt{n}$

We use (2.25) to estimate $\mathcal{A}_{k}(m,n)$ and its first two derivatives with respect to $m$.

###### Lemma 3.1.

Let $P(s)$ be defined by (2.4), and define the polynomial $H_{0}(v)=1-3v+3v^{2}.$ For every real $s>\tfrac{1}{24}$, we have

$$\displaystyle P^{\prime}(s)=\frac{\pi}{12\sqrt{2}(s-\tfrac{1}{24})^{3/2}}\exp\!\left(\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}\right)H_{0}\!\left(\frac{\sqrt{6}}{2\pi\sqrt{s-\tfrac{1}{24}}}\right)>0.$$

For every real $s$ satisfying $s-\tfrac{1}{24}\geq 120$, we also have

$$\displaystyle P^{\prime}(s)>\frac{1}{20s^{3/2}}\exp\!\left(\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}\right).$$

###### Proof.

We first prove the identity in (3.1). Rewriting (2.4), we have

$$\displaystyle P(s)=\frac{1}{4\sqrt{3}}\left(\frac{1}{s-\tfrac{1}{24}}-\frac{\sqrt{6}}{2\pi(s-\tfrac{1}{24})^{3/2}}\right)\exp\!\left(\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}\right).$$

By the chain rule, we get

$$\displaystyle\frac{\mathrm{d}}{\mathrm{d}s}\exp\!\left(\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}\right)=\frac{\pi}{\sqrt{6(s-\tfrac{1}{24})}}\exp\!\left(\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}\right).$$

Applying the product rule to (3.3) and using (3.4), we obtain

$$\displaystyle P^{\prime}(s)={} \displaystyle\frac{\exp\!\left(\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}\right)}{4\sqrt{3}}\left(-\frac{1}{(s-\tfrac{1}{24})^{2}}+\frac{3\sqrt{6}}{4\pi(s-\tfrac{1}{24})^{5/2}}\right)$$

$$\displaystyle+\frac{\pi\exp\!\left(\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}\right)}{4\sqrt{3}\sqrt{6(s-\tfrac{1}{24})}}\left(\frac{1}{s-\tfrac{1}{24}}-\frac{\sqrt{6}}{2\pi(s-\tfrac{1}{24})^{3/2}}\right)$$

$$\displaystyle={} \displaystyle\frac{\exp\!\left(\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}\right)}{4\sqrt{3}}\left(\frac{\pi}{\sqrt{6}(s-\tfrac{1}{24})^{3/2}}-\frac{3}{2(s-\tfrac{1}{24})^{2}}+\frac{3\sqrt{6}}{4\pi(s-\tfrac{1}{24})^{5/2}}\right).$$

Extracting the common positive factor from (3.5) gives

$$\displaystyle P^{\prime}(s) \displaystyle=\frac{\pi}{12\sqrt{2}(s-\tfrac{1}{24})^{3/2}}\exp\!\left(\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}\right)\left(1-\frac{3\sqrt{6}}{2\pi\sqrt{s-\tfrac{1}{24}}}+\frac{9}{2\pi^{2}(s-\tfrac{1}{24})}\right)$$

$$\displaystyle=\frac{\pi}{12\sqrt{2}(s-\tfrac{1}{24})^{3/2}}\exp\!\left(\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}\right)H_{0}\!\left(\frac{\sqrt{6}}{2\pi\sqrt{s-\tfrac{1}{24}}}\right).$$

This proves the identity in (3.1).

We next prove $P^{\prime}(s)>0$. For every real $v$, we have

$$\displaystyle H_{0}(v)=3\left(v-\frac{1}{2}\right)^{2}+\frac{1}{4}\geq\frac{1}{4}>0.$$

All other factors in (3.1) are positive for real $s>\tfrac{1}{24}$. Hence $P^{\prime}(s)>0$, completing the proof of (3.1).

We now prove (3.2). Suppose that $s-\tfrac{1}{24}\geq 120$. Then

$$\displaystyle 0<\frac{\sqrt{6}}{2\pi\sqrt{s-\tfrac{1}{24}}}\leq\frac{1}{\pi\sqrt{80}}<\frac{1}{25}.$$

For $0<v<1/25$, we have $H_{0}(v)=1-3v+3v^{2}>1-3v>\frac{22}{25}.$ Taking $v=\frac{\sqrt{6}}{2\pi\sqrt{s-\tfrac{1}{24}}}$, we obtain

$$\displaystyle H_{0}\!\left(\frac{\sqrt{6}}{2\pi\sqrt{s-\tfrac{1}{24}}}\right)>\frac{22}{25}.$$

By (3.8) and $\frac{\pi}{12\sqrt{2}}>\frac{1}{6}$, we get

$$\displaystyle P^{\prime}(s)>\frac{1}{6}\frac{22}{25}\frac{1}{(s-\tfrac{1}{24})^{3/2}}\exp\!\left(\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}\right)>\frac{1}{20s^{3/2}}\exp\!\left(\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}\right).$$

This proves (3.2). ∎

### 3.1 Uniform derivative bounds

We first write $P^{\prime},P^{\prime\prime},P^{\prime\prime\prime}$ in a common form. Recall that $H_{0}(v)=1-3v+3v^{2}.$ Define

$$\displaystyle H_{1}(v) \displaystyle=1-6v+15v^{2}-15v^{3},$$

$$\displaystyle H_{2}(v) \displaystyle=1-10v+45v^{2}-105v^{3}+105v^{4}.$$

###### Lemma 3.2.

Let $P$ be defined by (2.4). For every complex $s$ with $\Re s>\tfrac{1}{24}$ and every $r\in\{0,1,2\}$, we have

$$\displaystyle P^{(r+1)}(s)={} \displaystyle\frac{1}{4\sqrt{3}}\left(\frac{\pi}{\sqrt{6}}\right)^{r+1}\frac{\exp\!\left(\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}\right)}{(s-\tfrac{1}{24})^{(r+3)/2}}H_{r}\!\left(\frac{\sqrt{6}}{2\pi\sqrt{s-\tfrac{1}{24}}}\right).$$

All square roots are chosen to have positive real part.

###### Proof.

The case $r=0$ is (3.1). Put $v=\frac{\sqrt{6}}{2\pi\sqrt{s-\tfrac{1}{24}}}.$ Then

$$\displaystyle\frac{\mathrm{d}v}{\mathrm{d}s}=-\frac{v}{2(s-\tfrac{1}{24})},\qquad\frac{1}{2(s-\tfrac{1}{24})}=\frac{\pi v}{\sqrt{6(s-\tfrac{1}{24})}}.$$

We first prove (3.9) for $r=1$. Differentiating (3.1) with respect to $s$ and using (3.10), the product and chain rules give

$$\displaystyle P^{\prime\prime}(s)={} \displaystyle\frac{1}{4\sqrt{3}}\left(\frac{\pi}{\sqrt{6}}\right)^{2}\frac{\exp\!\left(\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}\right)}{(s-\tfrac{1}{24})^{2}}\Bigl((1-3v)H_{0}(v)-v^{2}H_{0}^{\prime}(v)\Bigr).$$

Since $H_{0}(v)=1-3v+3v^{2}$, we get

$$\displaystyle(1-3v)H_{0}(v)-v^{2}H_{0}^{\prime}(v) \displaystyle=(1-3v)(1-3v+3v^{2})-v^{2}(-3+6v)$$

$$\displaystyle=1-6v+15v^{2}-15v^{3}$$

$$\displaystyle=H_{1}(v).$$

Substitution of (3.12) into (3.11) proves (3.9) for $r=1$.

We next prove (3.9) for $r=2$. By (3.12) and (3.11), we obtain

$$\displaystyle P^{\prime\prime\prime}(s)={} \displaystyle\frac{1}{4\sqrt{3}}\left(\frac{\pi}{\sqrt{6}}\right)^{3}\frac{\exp\!\left(\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}\right)}{(s-\tfrac{1}{24})^{5/2}}\Bigl((1-4v)H_{1}(v)-v^{2}H_{1}^{\prime}(v)\Bigr).$$

Here we again used the product and chain rules, together with (3.10). By the definition of $H_{1}$, we have

$$\displaystyle(1-4v)H_{1}(v)-v^{2}H_{1}^{\prime}(v) \displaystyle=(1-4v)(1-6v+15v^{2}-15v^{3})-v^{2}(-6+30v-45v^{2})$$

$$\displaystyle=1-10v+45v^{2}-105v^{3}+105v^{4}$$

$$\displaystyle=H_{2}(v).$$

Substitution into (3.13) proves (3.9) for $r=2$. ∎

Fix $k\in\{1,2\}$. For real $n>\tfrac{1}{24}$ and real $m$, write

$$\displaystyle\varepsilon=\frac{1}{\sqrt{n-\tfrac{1}{24}}}.$$

Since $P^{\prime}(n)>0$ by (3.1), define, for $r=0,1,2$,

$$\displaystyle I_{r}(m,n)=\frac{\partial_{m}^{r}\mathcal{A}_{k}(m,n)}{(\pi/\sqrt{6(n-\tfrac{1}{24})})^{r}P^{\prime}(n)}.$$

The integral formulas (2.25), (2.37), and (2.38) express these functions using $B^{\prime},B^{\prime\prime},B^{\prime\prime\prime}$. We first study the corresponding expressions with $P$ in place of $B$. For $t\geq 0$ and $-\tfrac{1}{2}\leq u\leq\tfrac{1}{2}$, define

$$\displaystyle F_{r}(m,n;t,u)=\frac{P^{(r+1)}\!\left(n+\left(k-\tfrac{1}{2}\right)t^{2}-i(m+u)t\right)}{(\pi/\sqrt{6(n-\tfrac{1}{24})})^{r}P^{\prime}(n)}.$$

To write (3.16) explicitly, define

$$\displaystyle R=R(m,n;t,u)=\sqrt{1+\frac{\left(k-\tfrac{1}{2}\right)t^{2}-i(m+u)t}{n-\tfrac{1}{24}}}.$$

We choose the square root with positive real part, since

$$\displaystyle\Re(R^{2})=1+\frac{(k-\tfrac{1}{2})t^{2}}{n-\tfrac{1}{24}}\geq 1.$$

Thus

$$\displaystyle\sqrt{n+\left(k-\tfrac{1}{2}\right)t^{2}-i(m+u)t-\tfrac{1}{24}}=R\sqrt{n-\tfrac{1}{24}}.$$

Using (3.9) in (3.16) and simplifying, we obtain

$$\displaystyle F_{r}(m,n;t,u)={} \displaystyle\frac{H_{r}\!\left(\frac{\sqrt{6}\varepsilon}{2\pi R}\right)}{R^{r+3}H_{0}\!\left(\frac{\sqrt{6}\varepsilon}{2\pi}\right)}\exp\!\left(\frac{\pi\sqrt{\tfrac{2}{3}}\,\varepsilon t}{R+1}\Bigl(\left(k-\tfrac{1}{2}\right)t-i(m+u)\Bigr)\right).$$

By (3.17) and (3.14), we have

$$\displaystyle\sqrt{n-\tfrac{1}{24}}(R-1) \displaystyle=\frac{\sqrt{n-\tfrac{1}{24}}(R^{2}-1)}{R+1}=\frac{\varepsilon t}{R+1}\Bigl(\left(k-\tfrac{1}{2}\right)t-i(m+u)\Bigr).$$

We expand (3.19) in powers of $\varepsilon$, keeping $k,t,u$ and $m/\sqrt{n-\tfrac{1}{24}}$ fixed. Under this convention,

$$\displaystyle R^{2}=1-\frac{imt}{\sqrt{n-\tfrac{1}{24}}}\varepsilon+\left(\left(k-\tfrac{1}{2}\right)t^{2}-iut\right)\varepsilon^{2}.$$

Hence $R=1$ at $\varepsilon=0$. Since $H_{r}(0)=H_{0}(0)=1$, (3.19) extends smoothly to $\varepsilon=0$, with

$$\displaystyle\left.F_{r}(m,n;t,u)\right|_{\varepsilon=0}=\exp\!\left(-\frac{i\pi mt}{\sqrt{6(n-\tfrac{1}{24})}}\right).$$

By (2.25) and the chain rule, each differentiation with respect to $m$ contributes a factor $-it$. Hence, for $r=0,1,2$, (3.15) and (3.16) show that replacing $B$ by $P$ gives the normalized integrand

$$\displaystyle\frac{\Re\!\left((-i)^{r}t^{r+1}F_{r}(m,n;t,u)\right)}{\sinh(\pi t)}.$$

By (2.9), for $\Re s>\tfrac{1}{24}$, we have

$$\displaystyle B^{(r+1)}(s)-P^{(r+1)}(s)=W^{(r+1)}(s),\qquad r=0,1,2,$$

where the derivatives are taken with respect to $s$. In (2.25) and its derivatives with respect to $m$, these functions are evaluated at

$$\displaystyle s=n+\left(k-\tfrac{1}{2}\right)t^{2}-i(m+u)t.$$

Lemma 3.4 bounds the contribution of $W^{(r+1)}(s)$ for $0\leq t\leq 24$ and $-\tfrac{1}{2}\leq u\leq\tfrac{1}{2}$.

We next expand $F_{r}(m,n;t,u)$ in powers of $\varepsilon$ at zero. During this expansion, $k,t,u$ and $m/\sqrt{n-\tfrac{1}{24}}$ are fixed. Thus $n=\tfrac{1}{24}+\varepsilon^{-2}$ and $m$ vary with $\varepsilon$, while their ratio $m/\sqrt{n-\tfrac{1}{24}}$ remains constant. At $\varepsilon=0$, we use the continuous extension of $F_{r}$.

We establish the estimates for

$$\displaystyle 0\leq\varepsilon\leq\frac{1}{66},\qquad 0\leq\frac{m}{\sqrt{n-\tfrac{1}{24}}}\leq\frac{101}{50},\qquad k\in\{1,2\}.$$

For $\varepsilon>0$, this domain includes all real $n\geq 5000$ and $0\leq m\leq 2\sqrt{n}+1$.

The next lemma bounds the derivatives with respect to $\varepsilon$ that occur in the quadratic Taylor expansion of $F_{r}$.

Define

$$\displaystyle U(t)=30+100t+100t^{2}+50t^{3}+13t^{4},$$

and, for $r=0,1,2$, define $P_{r}(t)=\sum_{j=0}^{6}p_{r,j}t^{j}$ by

$$\displaystyle P_{0}(t) \displaystyle=35+128t+381t^{2}+553t^{3}+462t^{4}+199t^{5}+40t^{6},$$

$$\displaystyle P_{1}(t) \displaystyle=69+328t+824t^{2}+987t^{3}+670t^{4}+243t^{5}+41t^{6},$$

$$\displaystyle P_{2}(t) \displaystyle=158+784t+1631t^{2}+1636t^{3}+932t^{4}+290t^{5}+43t^{6}.$$

###### Lemma 3.3.

Let $F_{r}(m,n;t,u)$ be defined by (3.19), with parameters satisfying (3.22). For $r=0,1,2$, $t\geq 0$, and $-\tfrac{1}{2}\leq u\leq\tfrac{1}{2}$, we have

$$\displaystyle\left|\left.\partial_{\varepsilon}^{2}F_{r}(m,n;t,u)\right|_{\varepsilon=0}\right| \displaystyle\leq U(t),$$

$$0\leq t\leq 8$$

$$\displaystyle\left|\partial_{\varepsilon}^{3}F_{r}(m,n;t,u)\right| \displaystyle\leq\exp\!\left(\frac{t^{2}}{20}\right)P_{r}(t).$$

###### Proof.

All derivatives with respect to $\varepsilon$ are taken with $k,t,u$ and $m/\sqrt{n-\tfrac{1}{24}}$ fixed. We write $R^{\prime}=\mathrm{d}R/\mathrm{d}\varepsilon$. We first bound the factors in $F_{r}(m,n;t,u)$, then their derivatives, and finally combine the bounds by comparing Taylor coefficients.

Step 1: the size of the factors.

By (3.17), we have

$$\displaystyle R^{2}=1-\frac{imt}{\sqrt{n-\tfrac{1}{24}}}\varepsilon+\left(\left(k-\tfrac{1}{2}\right)t^{2}-iut\right)\varepsilon^{2}.$$

Since $\Re(R^{2})\geq 1$ and the square root has positive real part, it follows that $|R|\geq 1$ and $\Re R\geq 1$. Also, by (3.22), we get

$$\displaystyle\left|\frac{m}{\sqrt{n-\tfrac{1}{24}}}+u\varepsilon\right|\leq\frac{101}{50}+\frac{1}{132}<\frac{203}{100}.$$

By $\Re\sqrt{A+iB}\leq\sqrt{A+B^{2}/(4A)}$ for real $A>0$ and $B$, and $\sqrt{1+x}\leq 1+x/2$ for $x\geq 0$, we obtain

$$\displaystyle\Re R-1\leq\varepsilon^{2}t^{2}\left(\frac{2k-1}{4}+\frac{1}{8}\left(\frac{m}{\sqrt{n-\tfrac{1}{24}}}+u\varepsilon\right)^{2}\right).$$

Using (3.28), together with $k\leq 2$, $0<\varepsilon\leq 1/66$, and $\pi\sqrt{2/3}<257/100$, we obtain

$$\displaystyle\Re\!\left(\pi\sqrt{\frac{2}{3}}\frac{R-1}{\varepsilon}\right)\leq\frac{257}{6600}\left(\frac{3}{4}+\frac{1}{8}\left(\frac{203}{100}\right)^{2}\right)t^{2}\leq\frac{t^{2}}{20}.$$

At $\varepsilon=0$, the smooth extension of $\pi\sqrt{2/3}(R-1)/\varepsilon$ is purely imaginary, so its real part is zero.

We also need to bound the expression evaluated in $H_{r}$. By $|R|\geq 1$ and $\sqrt{6}/(2\pi)<25/64$, we have

$$\displaystyle\left|\frac{\sqrt{6}\varepsilon}{2\pi R}\right|\leq\frac{25}{64\cdot 66}<\frac{37}{6250}.$$

Step 2: derivatives of the factors.

To differentiate $R$, set

$$\displaystyle\xi=\left(k-\tfrac{1}{2}\right)t^{2}-iut+\frac{m^{2}t^{2}}{4(n-\tfrac{1}{24})}.$$

Since $m/\sqrt{n-\tfrac{1}{24}}$ is fixed, $\xi$ is independent of $\varepsilon$. By (3.22), we have

$$\displaystyle|\xi|\leq\frac{t}{2}+\left(\frac{3}{2}+\frac{10201}{10000}\right)t^{2}\leq\frac{t}{2}+\frac{2521}{1000}t^{2}.$$

Differentiating (3.27) once gives

$$\displaystyle R^{\prime}=\frac{-imt/\sqrt{n-\tfrac{1}{24}}+2\left((k-\tfrac{1}{2})t^{2}-iut\right)\varepsilon}{2R}.$$

By the formula for $R^{\prime}$ and the triangle inequality, we obtain

$$\displaystyle|R^{\prime}| \displaystyle\leq\frac{1}{2|R|}\left(\frac{mt}{\sqrt{n-\tfrac{1}{24}}}+2\varepsilon\left(\left(k-\tfrac{1}{2}\right)t^{2}+|u|t\right)\right)$$

$$\displaystyle\leq\frac{101}{100}t+\frac{1}{66}\left(\frac{3}{2}t^{2}+\frac{t}{2}\right)$$

$$\displaystyle\leq\frac{509}{500}t+\frac{2273}{100000}t^{2}.$$

Here the second inequality uses $|R|\geq 1$, $k\leq 2$, $|u|\leq 1/2$ and (3.22). Differentiating $RR^{\prime}$ and using (3.31), we get $R^{\prime\prime}=\xi/R^{3}$. Since $\xi$ is constant with respect to $\varepsilon$, two further differentiations give

$$\displaystyle R^{\prime\prime\prime}=-\frac{3\xi R^{\prime}}{R^{4}},\qquad R^{(4)}=-\frac{3\xi^{2}}{R^{7}}+\frac{12\xi(R^{\prime})^{2}}{R^{5}}.$$

Thus $|R^{\prime\prime}|\leq|\xi|$, $|R^{\prime\prime\prime}|\leq 3|\xi||R^{\prime}|$, and $|R^{(4)}|\leq 3|\xi|^{2}+12|\xi||R^{\prime}|^{2}$.

We next estimate the derivatives of the exponent in (3.19). Since $R(0)=1$, the fundamental theorem of calculus gives

$$\displaystyle\pi\sqrt{\frac{2}{3}}\frac{R(\varepsilon)-1}{\varepsilon}=\pi\sqrt{\frac{2}{3}}\int_{0}^{1}R^{\prime}(v\varepsilon)\,\mathrm{d}v.$$

For $j=1,2,3$, differentiating (3.35) and applying the triangle inequality, we obtain

$$\displaystyle\left|\partial_{\varepsilon}^{j}\left(\pi\sqrt{\frac{2}{3}}\frac{R-1}{\varepsilon}\right)\right| \displaystyle=\pi\sqrt{\frac{2}{3}}\left|\int_{0}^{1}v^{j}R^{(j+1)}(v\varepsilon)\,\mathrm{d}v\right|$$

$$\displaystyle\leq\pi\sqrt{\frac{2}{3}}\int_{0}^{1}v^{j}\left|R^{(j+1)}(v\varepsilon)\right|\,\mathrm{d}v\leq E_{j}(t).$$

For the last inequality, we use the derivative formulas in (3.34), together with (3.32) and (3.33). For the first derivative, one may take $E_{1}(t)=643t/1000+81t^{2}/25$. For the second derivative, integrating $v^{2}$ in (3.35) gives

$$\displaystyle E_{2}(t)=\frac{257t^{2}}{100}\left(\frac{1}{2}+\frac{2521}{1000}t\right)\left(\frac{509}{500}+\frac{2273}{100000}t\right).$$

Similarly, the bound for $R^{(4)}$ and $\int_{0}^{1}v^{3}\,\mathrm{d}v=1/4$ give

$$\displaystyle E_{3}(t)=\frac{257t^{2}}{100}\Biggl(\frac{3}{4}\left(\frac{1}{2}+\frac{2521}{1000}t\right)^{2}+3t\left(\frac{1}{2}+\frac{2521}{1000}t\right)\left(\frac{509}{500}+\frac{2273}{100000}t\right)^{2}\Biggr).$$

We now estimate the derivatives of $\sqrt{6}\varepsilon/(2\pi R)$ directly. By (3.27), we have

$$\displaystyle\partial_{\varepsilon}\left(\frac{\sqrt{6}\varepsilon}{2\pi R}\right)=\frac{\sqrt{6}}{2\pi R^{3}}\left(1-\frac{imt\varepsilon}{2\sqrt{n-\tfrac{1}{24}}}\right).$$

For $t\geq 0$, define

$$\displaystyle V_{1}(t)=\frac{25}{64}\left(1+\frac{1531}{100000}t\right).$$

For the second derivative, define

$$\displaystyle V_{2}(t)=\frac{25t}{64}\left(\frac{101}{100}+3\left(1+\frac{1531}{100000}t\right)\left(\frac{509}{500}+\frac{2273}{100000}t\right)\right).$$

For the third derivative, define

$$\displaystyle V_{3}(t)={} \displaystyle\frac{25t}{64}\Biggl(\frac{303t}{50}\left(\frac{509}{500}+\frac{2273}{100000}t\right)+3\left(1+\frac{1531}{100000}t\right)\left(\frac{1}{2}+\frac{2521}{1000}t\right)$$

$$\displaystyle\quad+12t\left(1+\frac{1531}{100000}t\right)\left(\frac{509}{500}+\frac{2273}{100000}t\right)^{2}\Biggr).$$

For $j=1,2,3$, we have

$$\displaystyle\left|\partial_{\varepsilon}^{j}\left(\frac{\sqrt{6}\varepsilon}{2\pi R}\right)\right|\leq V_{j}(t).$$

Indeed, by (3.22), we have

$$\displaystyle\left|1-\frac{imt\varepsilon}{2\sqrt{n-\tfrac{1}{24}}}\right|\leq 1+\frac{1531}{100000}t,{\text{ and }}\left|\partial_{\varepsilon}\left(1-\frac{imt\varepsilon}{2\sqrt{n-\tfrac{1}{24}}}\right)\right|\leq\frac{101}{100}t.$$

Thus (3.39), $|R|\geq 1$, and $\sqrt{6}/(2\pi)<25/64$ give the case $j=1$ by (3.40).

Differentiating (3.39) once more and using (3.33), we obtain the case $j=2$ with $V_{2}(t)$ defined in (3.41). Finally, differentiating again and using $|R^{\prime\prime}|\leq|\xi|$, we apply (3.32) and (3.33) to obtain the case $j=3$ with $V_{3}(t)$ defined in (3.42).

Since $H_{0}(v)=1-3v+3v^{2}$, we have

$$\displaystyle H_{0}\!\left(\frac{\sqrt{6}\varepsilon}{2\pi}\right)>\frac{491}{500}.$$

Direct differentiation of this quadratic also gives

$$\displaystyle\left|\partial_{\varepsilon}H_{0}\!\left(\frac{\sqrt{6}\varepsilon}{2\pi}\right)\right|<\frac{293}{250},\qquad\left|\partial_{\varepsilon}^{2}H_{0}\!\left(\frac{\sqrt{6}\varepsilon}{2\pi}\right)\right|<\frac{229}{250},\qquad\partial_{\varepsilon}^{3}H_{0}\!\left(\frac{\sqrt{6}\varepsilon}{2\pi}\right)=0.$$

Step 3: comparison of Taylor coefficients.

By (3.19), the factors to be combined are

$$\displaystyle F_{r}(m,n;t,u)=\frac{\exp\!\left(\pi\sqrt{\frac{2}{3}}\frac{R-1}{\varepsilon}\right)H_{r}\!\left(\frac{\sqrt{6}\varepsilon}{2\pi R}\right)}{R^{r+3}H_{0}\!\left(\frac{\sqrt{6}\varepsilon}{2\pi}\right)}.$$

For a real increment $x$ near zero, define

$$\displaystyle\mathcal{G}_{r}(x,t)= \displaystyle\frac{\exp\!\left(E_{1}(t)x+\frac{E_{2}(t)}{2}x^{2}+\frac{E_{3}(t)}{6}x^{3}\right)}{\frac{491}{500}-\frac{293}{250}x-\frac{229}{500}x^{2}}H_{r}\!\left(-\frac{37}{6250}-V_{1}(t)x-\frac{V_{2}(t)}{2}x^{2}-\frac{V_{3}(t)}{6}x^{3}\right)$$

$$\displaystyle\quad\times\Biggl(1-t\left(\frac{509}{500}+\frac{2273}{100000}t\right)x-\frac{t}{2}\left(\frac{1}{2}+\frac{2521}{1000}t\right)x^{2}$$

$$\displaystyle\hskip 54.06023pt-\frac{t^{2}}{2}\left(\frac{1}{2}+\frac{2521}{1000}t\right)\left(\frac{509}{500}+\frac{2273}{100000}t\right)x^{3}\Biggr)^{-r-3}.$$

We compare only the coefficients of $1,x,x^{2},x^{3}$, using the triangle inequality for products.

For the exponential factor in (3.46), divide its value at $\varepsilon+x$ by its value at $\varepsilon$. By (3.36) and the exponential series, the absolute values of the first four coefficients are bounded by the corresponding coefficients of

$$\displaystyle\exp\!\left(E_{1}(t)x+\frac{E_{2}(t)}{2}x^{2}+\frac{E_{3}(t)}{6}x^{3}\right).$$

This gives the exponential factor in (3.47).

For $R^{-r-3}$, factor out $R(\varepsilon)^{-r-3}$ and apply the binomial series. The bounds for $R^{\prime},R^{\prime\prime},R^{\prime\prime\prime}$ and $|R|\geq 1$ yield the factor with power $-r-3$ in (3.47).

For $H_{r}(\sqrt{6}\varepsilon/(2\pi R))$, use (3.30) and (3.43). Since $H_{r}(-v)$ has nonnegative coefficients, these estimates yield the $H_{r}$ factor in (3.47).

By (3.44) and (3.45), the geometric series bounds the Taylor coefficients of $H_{0}(\sqrt{6}\varepsilon/(2\pi))^{-1}$ by those of $(491/500-293x/250-229x^{2}/500)^{-1}$.

For $j=2,3$, the coefficient of $x^{j}$ equals the corresponding $j$th derivative divided by $j!$. Thus the four coefficient comparisons yield

$$\displaystyle|\partial_{\varepsilon}^{j}F_{r}(m,n;t,u)|\leq\exp\!\left(\Re\!\left(\pi\sqrt{\frac{2}{3}}\frac{R-1}{\varepsilon}\right)\right)\partial_{x}^{j}\mathcal{G}_{r}(0,t).$$

We now check the resulting polynomials in $t$. To compute the coefficients of $x^{2},x^{3}$, use

$$\displaystyle\exp\!\left(Ax+\frac{B}{2}x^{2}+\frac{C}{6}x^{3}\right)=1+Ax+\frac{A^{2}+B}{2}x^{2}+\frac{A^{3}+3AB+C}{6}x^{3}+O(x^{4}),$$

together with the geometric and binomial series. We differentiate $\mathcal{G}_{2}(x,t)$ in (3.47) twice with respect to $x$ and set $x=0$. Expanding the result in powers of $t$ and comparing its coefficients with those of $U(t)$, we obtain

$$\displaystyle 1000\left(U(t)-\partial_{x}^{2}\mathcal{G}_{2}(0,t)\right)\geq 1331+16777t+5854t^{2}+610t^{3}+686t^{4}.$$

For $r=0$, we differentiate $\mathcal{G}_{0}(x,t)$ three times with respect to $x$ and set $x=0$. Comparing the resulting coefficients with those of $P_{0}(t)$, we obtain

$$\displaystyle 1000\left(P_{0}(t)-\partial_{x}^{3}\mathcal{G}_{0}(0,t)\right)\geq 462+143t+919t^{2}+964t^{3}+576t^{4}+298t^{5}+925t^{6}.$$

For $r=1$, we obtain

$$\displaystyle 1000\left(P_{1}(t)-\partial_{x}^{3}\mathcal{G}_{1}(0,t)\right)\geq 836+591t+626t^{2}+174t^{3}+618t^{4}+918t^{5}+386t^{6}.$$

For $r=2$, we have

$$\displaystyle 1000\left(P_{2}(t)-\partial_{x}^{3}\mathcal{G}_{2}(0,t)\right)\geq 863+708t+936t^{2}+282t^{3}+693t^{4}+457t^{5}+607t^{6}.$$

All coefficients on the right are positive. Moreover, the coefficients of (3.47) are nonnegative and increase with $r=0,1,2$. It follows that

$$\displaystyle\partial_{x}^{2}\mathcal{G}_{r}(0,t)\leq\partial_{x}^{2}\mathcal{G}_{2}(0,t)\leq U(t),\qquad\partial_{x}^{3}\mathcal{G}_{r}(0,t)\leq P_{r}(t).$$

At $\varepsilon=0$, the exponential factor in (3.48) equals one. For $0<\varepsilon\leq 1/66$, it is bounded by $\exp(t^{2}/20)$ by (3.29). Substitution into (3.48) proves (3.25) and (3.26). ∎

### 3.2 Integral tails and Taylor remainder

For every nonnegative integer $j$, real $\alpha>0$, and real $b\geq 0$, repeated integration by parts gives

$$\displaystyle\int_{b}^{\infty}t^{j}e^{-\alpha t}\,\mathrm{d}t=e^{-\alpha b}\sum_{\ell=0}^{j}\frac{j!\,b^{\ell}}{\ell!\,\alpha^{j-\ell+1}}.$$

Indeed, for $j\geq 1$,

$$\displaystyle\int_{b}^{\infty}t^{j}e^{-\alpha t}\,\mathrm{d}t=\frac{b^{j}e^{-\alpha b}}{\alpha}+\frac{j}{\alpha}\int_{b}^{\infty}t^{j-1}e^{-\alpha t}\,\mathrm{d}t,$$

and the case $j=0$ is immediate. We also use

$$\displaystyle e^{3}>\sum_{j=0}^{8}\frac{3^{j}}{j!}>20,\qquad e^{3/5}>1+\frac{3}{5}+\frac{(3/5)^{2}}{2}+\frac{(3/5)^{3}}{6}>\frac{9}{5}.$$

###### Lemma 3.4.

Let $k\in\{1,2\}$, and let $n>\tfrac{1}{24}$ and $m\geq 0$ be real. Assume (3.22), with $\varepsilon$ defined by (3.14). For $r=0,1,2$, $t\geq 0$, and $-\tfrac{1}{2}\leq u\leq\tfrac{1}{2}$, define

$$\displaystyle T_{r}(m,n;t,u)={} \displaystyle\left.F_{r}(m,n;t,u)\right|_{\varepsilon=0}+\varepsilon\left.\partial_{\varepsilon}F_{r}(m,n;t,u)\right|_{\varepsilon=0}+\frac{\varepsilon^{2}}{2}\left.\partial_{\varepsilon}^{2}F_{r}(m,n;t,u)\right|_{\varepsilon=0}.$$

The derivatives are taken with $k,t,u$ and $m/\sqrt{n-\tfrac{1}{24}}$ fixed, using the smooth extension at $\varepsilon=0$. Then

$$\displaystyle\Biggl|I_{r}(m,n)-\int_{0}^{\infty}\frac{t^{r+1}}{\sinh(\pi t)}\int_{-1/2}^{1/2}\Re\!\left((-i)^{r}T_{r}(m,n;t,u)\right)\,\mathrm{d}u\,\mathrm{d}t\Biggr|$$

$$\displaystyle\qquad<\frac{\varepsilon^{3}}{6}\int_{0}^{8}\frac{t^{r+1}\exp(t^{2}/20)P_{r}(t)}{\sinh(\pi t)}\,\mathrm{d}t+\frac{1}{10^{5}},$$

where $P_{r}(t)$ is the polynomial in (3.24).

###### Proof.

We first estimate the Taylor remainder on $0\leq t\leq 8$. By (3.54) and Taylor’s theorem with integral remainder, we have

$$\displaystyle F_{r}(m,n;t,u)-T_{r}(m,n;t,u)=\frac{1}{2}\int_{0}^{\varepsilon}(\varepsilon-\theta)^{2}\left.\partial_{\varepsilon}^{3}F_{r}(m,n;t,u)\right|_{\varepsilon=\theta}\,\mathrm{d}\theta.$$

The differentiation convention is the same as in the definition of $T_{r}(m,n;t,u)$. Lemma 3.3 applies for $0\leq\theta\leq\varepsilon$ and gives

$$\displaystyle|F_{r}(m,n;t,u)-T_{r}(m,n;t,u)|\leq\frac{1}{2}\exp\!\left(\frac{t^{2}}{20}\right)P_{r}(t)\int_{0}^{\varepsilon}(\varepsilon-\theta)^{2}\,\mathrm{d}\theta=\frac{\varepsilon^{3}}{6}\exp\!\left(\frac{t^{2}}{20}\right)P_{r}(t).$$

Using $|\Re((-i)^{r}z)|\leq|z|$ and $\int_{-1/2}^{1/2}\,\mathrm{d}u=1$, we therefore obtain

$$\displaystyle\left|\int_{0}^{8}\frac{t^{r+1}}{\sinh(\pi t)}\int_{-1/2}^{1/2}\Re\!\left((-i)^{r}\bigl(F_{r}(m,n;t,u)-T_{r}(m,n;t,u)\bigr)\right)\,\mathrm{d}u\,\mathrm{d}t\right|$$

$$\displaystyle\leq \displaystyle\frac{\varepsilon^{3}}{6}\int_{0}^{8}\frac{t^{r+1}\exp(t^{2}/20)P_{r}(t)}{\sinh(\pi t)}\,\mathrm{d}t.$$

By (2.25), (3.15), (3.16), and the identity

$$\displaystyle B^{(r+1)}(s)=P^{(r+1)}(s)+W^{(r+1)}(s),$$

the triangle inequality gives

$$\displaystyle\Biggl|I_{r}(m,n)-\int_{0}^{8}\frac{t^{r+1}}{\sinh(\pi t)}\int_{-1/2}^{1/2}\Re\!\left((-i)^{r}F_{r}(m,n;t,u)\right)\,\mathrm{d}u\,\mathrm{d}t$$

$$\displaystyle\qquad-\int_{8}^{\infty}\frac{t^{r+1}}{\sinh(\pi t)}\int_{-1/2}^{1/2}\Re\!\left((-i)^{r}T_{r}(m,n;t,u)\right)\,\mathrm{d}u\,\mathrm{d}t\Biggr|$$

$$\displaystyle\leq \displaystyle\mathcal{E}_{r,1}(m,n)+\mathcal{E}_{r,2}(m,n)+\mathcal{E}_{r,3}(m,n)+\mathcal{E}_{r,4}(m,n),$$

where

$$\displaystyle\mathcal{E}_{r,1}(m,n)={} \displaystyle\frac{1}{(\pi\varepsilon/\sqrt{6})^{r}P^{\prime}(n)}\int_{0}^{24}\frac{t^{r+1}}{\sinh(\pi t)}$$

$$\displaystyle\qquad\times\int_{-1/2}^{1/2}\left|W^{(r+1)}\!\left(n+\left(k-\tfrac{1}{2}\right)t^{2}-i(m+u)t\right)\right|\,\mathrm{d}u\,\mathrm{d}t,$$

$$\displaystyle\mathcal{E}_{r,2}(m,n)={} \displaystyle\frac{1}{(\pi\varepsilon/\sqrt{6})^{r}P^{\prime}(n)}\int_{24}^{\infty}\frac{t^{r+1}}{\sinh(\pi t)}$$

$$\displaystyle\qquad\times\int_{-1/2}^{1/2}\left|B^{(r+1)}\!\left(n+\left(k-\tfrac{1}{2}\right)t^{2}-i(m+u)t\right)\right|\,\mathrm{d}u\,\mathrm{d}t,$$

$$\displaystyle\mathcal{E}_{r,3}(m,n)=\int_{8}^{24}\frac{t^{r+1}}{\sinh(\pi t)}\int_{-1/2}^{1/2}|F_{r}(m,n;t,u)|\,\mathrm{d}u\,\mathrm{d}t,$$

$$\displaystyle\mathcal{E}_{r,4}(m,n)=\int_{8}^{\infty}\frac{t^{r+1}}{\sinh(\pi t)}\int_{-1/2}^{1/2}|T_{r}(m,n;t,u)|\,\mathrm{d}u\,\mathrm{d}t.$$

We prove

$$\displaystyle\mathcal{E}_{r,j}(m,n)<\frac{1}{10^{6}},\qquad j=1,2,3,4,$$

in Steps 1–4, respectively. Together with (3.56), these estimates imply (3.55), since $4/10^{6}<1/10^{5}$.

Step 1: estimating $\mathcal{E}_{r,1}(m,n)$.

Differentiating $W(s)$ in (2.10), as in Lemma 3.2, gives

$$\displaystyle W^{(r+1)}(s)={} \displaystyle\frac{1}{4\sqrt{3}}\left(-\frac{\pi}{\sqrt{6}}\right)^{r+1}\frac{\exp\!\left(-\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}\right)}{(s-\tfrac{1}{24})^{(r+3)/2}}H_{r}\!\left(-\frac{\sqrt{6}}{2\pi\sqrt{s-\tfrac{1}{24}}}\right),\qquad\Re s>\tfrac{1}{24}.$$

For every complex $s$ with $\Re s\geq n$, we have

$$\displaystyle|s-\tfrac{1}{24}|\geq\varepsilon^{-2},\qquad\Re\sqrt{s-\tfrac{1}{24}}\geq\varepsilon^{-1}.$$

For $r=0,1,2$ and complex $v$ with $|v|\leq 37/6250$, the formulas for $H_{0},H_{1},H_{2}$ and the triangle inequality give

$$\displaystyle|H_{r}(v)| \displaystyle\leq 1+10|v|+45|v|^{2}+105|v|^{3}+105|v|^{4}<\frac{1061}{1000}.$$

Also, since $0<\sqrt{6}\varepsilon/(2\pi)<37/6250$, we have

$$\displaystyle H_{0}\!\left(\frac{\sqrt{6}\varepsilon}{2\pi}\right) \displaystyle=1-\frac{3\sqrt{6}\varepsilon}{2\pi}+3\left(\frac{\sqrt{6}\varepsilon}{2\pi}\right)^{2}>1-\frac{111}{6250}>\frac{491}{500}.$$

We next apply these bounds to $W^{(r+1)}(s)$. Since $n-\tfrac{1}{24}=\varepsilon^{-2}$, (3.1) gives

$$\displaystyle P^{\prime}(n)=\frac{\pi\varepsilon^{3}}{12\sqrt{2}}\exp\!\left(\frac{\pi\sqrt{2/3}}{\varepsilon}\right)H_{0}\!\left(\frac{\sqrt{6}\varepsilon}{2\pi}\right).$$

For $\Re s\geq n$, the preceding bounds imply

$$\displaystyle|s-\tfrac{1}{24}|\geq\varepsilon^{-2},\qquad\Re\sqrt{s-\tfrac{1}{24}}\geq\varepsilon^{-1},$$

and hence

$$\displaystyle\left|\frac{\sqrt{6}}{2\pi\sqrt{s-\tfrac{1}{24}}}\right|\leq\frac{\sqrt{6}\varepsilon}{2\pi}<\frac{37}{6250}.$$

Substituting (3.62) and (3.65), and then using (3.63) and (3.64), we obtain

$$\displaystyle\frac{|W^{(r+1)}(s)|}{(\pi\varepsilon/\sqrt{6})^{r}P^{\prime}(n)} \displaystyle<\frac{1061}{982}\frac{\exp\!\left(-\pi\sqrt{\frac{2}{3}}\left(\Re\sqrt{s-\tfrac{1}{24}}+\frac{1}{\varepsilon}\right)\right)}{\varepsilon^{r+3}|s-\tfrac{1}{24}|^{(r+3)/2}}$$

$$\displaystyle\leq\frac{1061}{982}\exp\!\left(-\frac{2\pi\sqrt{2/3}}{\varepsilon}\right)$$

$$\displaystyle<\frac{109}{100}\exp\!\left(-\frac{2\pi\sqrt{2/3}}{\varepsilon}\right).$$

Here the second inequality uses $\varepsilon^{r+3}|s-\tfrac{1}{24}|^{(r+3)/2}\geq 1$ and $\Re\sqrt{s-\tfrac{1}{24}}\geq\varepsilon^{-1}$.

For every $t\geq 0$ and $-\tfrac{1}{2}\leq u\leq\tfrac{1}{2}$, we have

$$\displaystyle\Re\!\left(n+\left(k-\tfrac{1}{2}\right)t^{2}-i(m+u)t\right)=n+\left(k-\tfrac{1}{2}\right)t^{2}\geq n.$$

Thus (3.66) applies to the function evaluated in (3.58).

For $t>0$, the inequality $e^{2\pi t}-1\geq 2\pi t$ gives

$$\displaystyle\frac{1}{\sinh(\pi t)}=2e^{-\pi t}+\frac{2e^{-\pi t}}{e^{2\pi t}-1}\leq e^{-\pi t}\left(2+\frac{1}{\pi t}\right).$$

Consequently, by (3.53), for $r=0,1,2$, we have

$$\displaystyle\int_{0}^{\infty}\frac{t^{r+1}}{\sinh(\pi t)}\,\mathrm{d}t\leq 2\int_{0}^{\infty}t^{r+1}e^{-\pi t}\,\mathrm{d}t+\frac{1}{\pi}\int_{0}^{\infty}t^{r}e^{-\pi t}\,\mathrm{d}t=\frac{2(r+1)!+r!}{\pi^{r+2}}<1.$$

Since $2\pi\sqrt{2/3}/\varepsilon>18$ and $e^{3}>20$, we also have

$$\displaystyle\exp\!\left(-\frac{2\pi\sqrt{2/3}}{\varepsilon}\right)<e^{-18}=\frac{1}{(e^{3})^{6}}<\frac{1}{20^{6}}.$$

Substituting (3.66) into (3.58), and using the fact that the interval $-\tfrac{1}{2}\leq u\leq\tfrac{1}{2}$ has length one, we obtain

$$\displaystyle\mathcal{E}_{r,1}(m,n)<\frac{109}{100}\exp\!\left(-\frac{2\pi\sqrt{2/3}}{\varepsilon}\right)\int_{0}^{24}\frac{t^{r+1}}{\sinh(\pi t)}\,\mathrm{d}t<\frac{109}{100\cdot 20^{6}}<\frac{1}{10^{6}}.$$

Step 2: estimating $\mathcal{E}_{r,2}(m,n)$.

For $\varepsilon>0$ and $t\geq 0$, define

$$\displaystyle\mathcal{R}(\varepsilon,t)=\left(\left(1+\frac{3}{2}\varepsilon^{2}t^{2}\right)^{2}+\frac{41209}{10000}\varepsilon^{2}t^{2}\right)^{1/4}.$$

By (3.17) and (3.22), together with $|u|\leq\tfrac{1}{2}$, we have

$$\displaystyle 1\leq|R(m,n;t,u)|^{4} \displaystyle=\left(1+\left(k-\tfrac{1}{2}\right)\varepsilon^{2}t^{2}\right)^{2}+\varepsilon^{2}t^{2}\left(\frac{m}{\sqrt{n-\tfrac{1}{24}}}+u\varepsilon\right)^{2}$$

$$\displaystyle\leq\left(1+\frac{3}{2}\varepsilon^{2}t^{2}\right)^{2}+\frac{41209}{10000}\varepsilon^{2}t^{2}=\mathcal{R}(\varepsilon,t)^{4},$$

where we used

$$\displaystyle\left|\frac{m}{\sqrt{n-\tfrac{1}{24}}}+u\varepsilon\right|\leq\frac{101}{50}+\frac{1}{132}<\frac{203}{100}.$$

Taking nonnegative fourth roots gives

$$\displaystyle 1\leq|R(m,n;t,u)|\leq\mathcal{R}(\varepsilon,t).$$

For real $s\geq n$, we have

$$\displaystyle 0<\frac{\sqrt{6}}{2\pi\sqrt{s-\tfrac{1}{24}}}\leq\frac{\sqrt{6}\varepsilon}{2\pi}<\frac{37}{6250}<1.$$

Since

$$\displaystyle H_{0}(v)=1-3v(1-v)\leq 1\qquad 0\leq v\leq 1,$$

the polynomial factor in (3.1) is at most one. Moreover, (3.62) gives $W^{\prime}(s)<0$. Differentiating (2.9) and then applying (3.1), we obtain

$$\displaystyle B^{\prime}(s) \displaystyle=P^{\prime}(s)+W^{\prime}(s)$$

$$\displaystyle<\frac{\pi}{12\sqrt{2}}\frac{\exp\!\left(\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}\right)}{(s-\tfrac{1}{24})^{3/2}}H_{0}\!\left(\frac{\sqrt{6}}{2\pi\sqrt{s-\tfrac{1}{24}}}\right)$$

$$\displaystyle\leq\frac{\pi}{12\sqrt{2}}\frac{\exp\!\left(\pi\sqrt{\tfrac{2}{3}(s-\tfrac{1}{24})}\right)}{(s-\tfrac{1}{24})^{3/2}}.$$

Repeated application of Lemma 2.1 then bounds the higher derivatives. The function

$$\displaystyle\exp\!\left(\frac{\pi\sqrt{2/3}}{\varepsilon}(x-1)\right)x^{-r-3}$$

is increasing for $x\geq 1$, because its derivative has the sign of $\pi\sqrt{2/3}/\varepsilon-(r+3)/x>0$. We may therefore replace $|R(m,n;t,u)|$ by $\mathcal{R}(\varepsilon,t)$ in the resulting bound. By (3.1) and (3.64), we have

$$\displaystyle(\pi\varepsilon/\sqrt{6})^{r}P^{\prime}(n)>\frac{491}{500}\,\frac{1}{4\sqrt{3}}\left(\frac{\pi}{\sqrt{6}}\right)^{r+1}\varepsilon^{r+3}\exp\!\left(\frac{\pi\sqrt{2/3}}{\varepsilon}\right).$$

Combining this lower bound with Lemma 2.1 and (3.69), we obtain

$$\displaystyle\frac{\left|B^{(r+1)}\!\left(n+\left(k-\tfrac{1}{2}\right)t^{2}-i(m+u)t\right)\right|}{(\pi\varepsilon/\sqrt{6})^{r}P^{\prime}(n)} \displaystyle\leq\frac{500}{491}\frac{\exp\!\left(\frac{\pi\sqrt{2/3}}{\varepsilon}\bigl(|R(m,n;t,u)|-1\bigr)\right)}{|R(m,n;t,u)|^{r+3}}$$

$$\displaystyle\leq\frac{500}{491}\frac{\exp\!\left(\frac{\pi\sqrt{2/3}}{\varepsilon}\bigl(\mathcal{R}(\varepsilon,t)-1\bigr)\right)}{\mathcal{R}(\varepsilon,t)^{r+3}}.$$

The last inequality follows from $1\leq|R(m,n;t,u)|\leq\mathcal{R}(\varepsilon,t)$ and the monotonicity established above. For $t\geq 8$,

$$\displaystyle\frac{1}{\sinh(\pi t)}<\frac{201}{100}e^{-\pi t}.$$

Substituting (3.70) into (3.59), and using $\frac{500}{491}\frac{201}{100}<3$, we obtain

$$\displaystyle\mathcal{E}_{r,2}(m,n)\leq 3\int_{24}^{\infty}\frac{t^{r+1}}{\mathcal{R}(\varepsilon,t)^{r+3}}\exp\!\left(\frac{\pi\sqrt{2/3}}{\varepsilon}\bigl(\mathcal{R}(\varepsilon,t)-1\bigr)-\pi t\right)\,\mathrm{d}t.$$

We estimate the integral on the right of (3.71) separately over the regions $\varepsilon t\leq 3/10$ and $\varepsilon t\geq 3/10$. To treat the first region, the definition (3.68) gives

$$\displaystyle\mathcal{R}(\varepsilon,t)^{4}=1+\frac{71209}{10000}\varepsilon^{2}t^{2}+\frac{9}{4}\varepsilon^{4}t^{4}\leq\left(1+\frac{71209}{40000}\varepsilon^{2}t^{2}\right)^{4}.$$

The last inequality follows by comparing coefficients. Taking fourth roots gives

$$\displaystyle\mathcal{R}(\varepsilon,t)\leq 1+\frac{71209}{40000}\varepsilon^{2}t^{2}.$$

For $\varepsilon t\leq 3/10$, the preceding bound gives

$$\displaystyle\frac{\pi\sqrt{2/3}}{\varepsilon}\bigl(\mathcal{R}(\varepsilon,t)-1\bigr)-\pi t \displaystyle\leq\left(\frac{257}{100}\frac{71209}{40000}\frac{3}{10}-\frac{157}{50}\right)t\leq-\frac{7}{4}t.$$

Since $\mathcal{R}(\varepsilon,t)\geq 1$ and $t^{r+1}\leq t^{3}$ for $t\geq 24$, the contribution to (3.71) from this range is bounded by

$$\displaystyle 3\int_{24}^{\infty}t^{3}e^{-7t/4}\,\mathrm{d}t<27000e^{-42}<\frac{27000}{20^{14}},$$

where we used (3.53) and $e^{42}>20^{14}$.

For $\varepsilon t\geq 3/10$, the inequality $\sqrt{3/2}>6/5$ gives $\sqrt{3/2}\,\varepsilon t\geq 9/25$. Expanding the fourth power and using (3.68), we obtain

$$\displaystyle\left(\sqrt{\frac{3}{2}}\varepsilon t+\frac{4}{5}\right)^{4}-\mathcal{R}(\varepsilon,t)^{4} \displaystyle=\varepsilon^{2}t^{2}\left(\frac{24}{5}\sqrt{\frac{3}{2}}\varepsilon t-\frac{13609}{10000}\right)+\frac{256}{125}\sqrt{\frac{3}{2}}\varepsilon t-\frac{369}{625}$$

$$\displaystyle\geq\varepsilon^{2}t^{2}\left(\frac{24}{5}\frac{9}{25}-\frac{13609}{10000}\right)+\frac{256}{125}\frac{9}{25}-\frac{369}{625}$$

$$\displaystyle=\frac{3671}{10000}\varepsilon^{2}t^{2}+\frac{459}{3125}$$

$$\displaystyle>0.$$

Therefore, $\mathcal{R}(\varepsilon,t)\leq\sqrt{\frac{3}{2}}\varepsilon t+\frac{4}{5}$, and $\frac{\pi\sqrt{2/3}}{\varepsilon}\bigl(\mathcal{R}(\varepsilon,t)-1\bigr)-\pi t\leq-\frac{\pi\sqrt{2/3}}{5\varepsilon}.$

The definition of $\mathcal{R}(\varepsilon,t)$ and another comparison of fourth powers give

$$\displaystyle\max\left(1,\sqrt{\frac{3}{2}}\varepsilon t\right)\leq\mathcal{R}(\varepsilon,t)\leq 1+\frac{3}{2}\varepsilon t.$$

For $t\geq 24$, we have $\mathcal{R}(\varepsilon,t)\leq\left(\frac{1}{24}+\frac{1}{44}\right)t<t.$ Since $t/\mathcal{R}(\varepsilon,t)>1$, the bound in (3.71) is largest when $r=2$. Using $\mathcal{R}(\varepsilon,t)\geq 1$ and $\mathcal{R}(\varepsilon,t)\geq\sqrt{3/2}\,\varepsilon t$, we obtain

$$\displaystyle\int_{\begin{subarray}{c}t\geq 24\\ \varepsilon t\geq 3/10\end{subarray}}\frac{t^{3}}{\mathcal{R}(\varepsilon,t)^{5}}\,\mathrm{d}t \displaystyle\leq\int_{0}^{\infty}\frac{t^{3}}{\mathcal{R}(\varepsilon,t)^{5}}\,\mathrm{d}t$$

$$\displaystyle\leq\int_{0}^{1/\varepsilon}t^{3}\,\mathrm{d}t+\left(\frac{2}{3}\right)^{5/2}\varepsilon^{-5}\int_{1/\varepsilon}^{\infty}t^{-2}\,\mathrm{d}t$$

$$\displaystyle=\frac{1}{4\varepsilon^{4}}+\left(\frac{2}{3}\right)^{5/2}\varepsilon^{-4}$$

$$\displaystyle=\varepsilon^{-4}\left(\frac{1}{4}+\left(\frac{2}{3}\right)^{5/2}\right).$$

The first inequality enlarges the integration region. The second uses the first lower bound for $\mathcal{R}(\varepsilon,t)$ when $t\leq 1/\varepsilon$ and the second when $t\geq 1/\varepsilon$.

Moreover, the function $\varepsilon^{-4}\exp(-\pi\sqrt{2/3}/(5\varepsilon))$ is increasing for $0<\varepsilon\leq 1/66$, because its derivative has the sign of $\pi\sqrt{2/3}/5-4\varepsilon>0$. Hence the contribution to (3.71) from $\varepsilon t\geq 3/10$ is at most

$$\displaystyle 3\varepsilon^{-4}\left(\frac{1}{4}+\left(\frac{2}{3}\right)^{5/2}\right)\exp\!\left(-\frac{\pi\sqrt{2/3}}{5\varepsilon}\right)\leq 3\cdot 66^{4}\left(\frac{1}{4}+\left(\frac{2}{3}\right)^{5/2}\right)\exp\!\left(-\frac{66\pi\sqrt{2/3}}{5}\right)<\frac{25\cdot 66^{4}}{12\cdot 20^{11}}.$$

The last inequality uses $66\pi\sqrt{2/3}/5>33$, $e^{3}>20$, and $(2/3)^{5/2}<4/9$. Combining this bound with the estimate for $\varepsilon t\leq 3/10$ gives

$$\displaystyle\mathcal{E}_{r,2}(m,n)<\frac{27000}{20^{14}}+\frac{25\cdot 66^{4}}{12\cdot 20^{11}}<\frac{1}{10^{6}}.$$

Step 3: estimating $\mathcal{E}_{r,3}(m,n)$.

We first bound the polynomial factor in (3.19). Since $|R(m,n;t,u)|\geq 1$, we have

$$\displaystyle\left|\frac{\sqrt{6}\varepsilon}{2\pi R(m,n;t,u)}\right|\leq\frac{\sqrt{6}\varepsilon}{2\pi}<\frac{37}{6250}.$$

Thus (3.63) bounds the numerator by $1061/1000$, while (3.64) bounds the denominator factor $H_{0}$ from below by $491/500$. Consequently,

$$\displaystyle\frac{\left|H_{r}\!\left(\frac{\sqrt{6}\varepsilon}{2\pi R(m,n;t,u)}\right)\right|}{|R(m,n;t,u)|^{r+3}H_{0}\!\left(\frac{\sqrt{6}\varepsilon}{2\pi}\right)}\leq\frac{1061}{982}<\frac{109}{100}.$$

The exponential factor in (3.19) has modulus at most $\exp(t^{2}/20)$ by (3.29). Multiplying these bounds, we obtain

$$\displaystyle|F_{r}(m,n;t,u)|\leq\frac{109}{100}\exp\!\left(\frac{t^{2}}{20}\right).$$

For $8\leq t\leq 24$, we have

$$\displaystyle\frac{t^{2}}{20}=\frac{8}{5}t-\frac{48}{5}-\frac{(t-8)(24-t)}{20}\leq\frac{8}{5}t-\frac{48}{5}.$$

We now substitute (3.72) into the definition (3.60). Using the bound $1/\sinh(\pi t)<(201/100)e^{-\pi t}$ established in Step 2, and using $\int_{-1/2}^{1/2}\,\mathrm{d}u=1$, we obtain

$$\displaystyle\mathcal{E}_{r,3}(m,n) \displaystyle\leq\frac{109}{100}\frac{201}{100}\int_{8}^{24}t^{r+1}\exp\!\left(\frac{t^{2}}{20}-\pi t\right)\,\mathrm{d}t$$

$$\displaystyle\leq\frac{11}{5}e^{-48/5}\int_{8}^{24}t^{3}e^{-3t/2}\,\mathrm{d}t$$

$$\displaystyle\leq\frac{11}{5}e^{-48/5}\int_{8}^{\infty}t^{3}e^{-3t/2}\,\mathrm{d}t.$$

The second inequality uses (3.73), $\pi>31/10$, $t^{r+1}\leq t^{3}$, and $(109/100)(201/100)<11/5$.

Applying (3.53) with $j=3$, $b=8$, and $\alpha=3/2$, we have

$$\displaystyle\int_{8}^{\infty}t^{3}e^{-3t/2}\,\mathrm{d}t=\frac{11936}{27}e^{-12}.$$

Moreover, $e^{3}>20$ and $e^{3/5}>9/5$ give $e^{108/5}>20^{7}\frac{9}{5}.$ Therefore,

$$\displaystyle\mathcal{E}_{r,3}(m,n)\leq\frac{11}{5}\frac{11936}{27}e^{-108/5}<\frac{11\cdot 443}{9\cdot 20^{7}}<\frac{1}{10^{6}}.$$

Step 4: estimating $\mathcal{E}_{r,4}(m,n)$.

We first bound the coefficients of the Taylor polynomial $T_{r}(m,n;t,u)$. By (3.20), we have

$$\displaystyle\left|\left.F_{r}(m,n;t,u)\right|_{\varepsilon=0}\right|=1.$$

Applying the product and chain rules to (3.19), with the differentiation convention in Lemma 3.4, we obtain

$$\displaystyle\left.\frac{\partial_{\varepsilon}F_{r}(m,n;t,u)}{F_{r}(m,n;t,u)}\right|_{\varepsilon=0}=\frac{\pi}{\sqrt{6}}\left(\left(k-\tfrac{1}{2}\right)t^{2}-iut+\frac{m^{2}t^{2}}{4(n-\tfrac{1}{24})}\right)+\frac{i(r+3)mt}{2\sqrt{n-\tfrac{1}{24}}}+\frac{\sqrt{6}}{2\pi}\bigl(H_{r}^{\prime}(0)+3\bigr).$$

The formulas for $H_{0},H_{1},H_{2}$ give $H_{0}^{\prime}(0)=-3$, $H_{1}^{\prime}(0)=-6$, and $H_{2}^{\prime}(0)=-10$. Hence $|H_{r}^{\prime}(0)+3|\leq 7$. Using (3.22) and $|u|\leq\tfrac{1}{2}$ in (3.74), the triangle inequality gives

$$\displaystyle\left|\left.\partial_{\varepsilon}F_{r}(m,n;t,u)\right|_{\varepsilon=0}\right| \displaystyle\leq\frac{175}{64}+\left(\frac{257}{400}+\frac{101}{20}\right)t+\frac{257}{200}\left(\frac{3}{2}+\frac{10201}{10000}\right)t^{2}$$

$$\displaystyle\leq 3+6t+4t^{2}.$$

Here we used $\pi/\sqrt{6}<257/200$ and $\sqrt{6}/(2\pi)<25/64$.

Lemma 3.3 also gives

$$\displaystyle\left|\left.\partial_{\varepsilon}^{2}F_{r}(m,n;t,u)\right|_{\varepsilon=0}\right|\leq U(t).$$

Substituting (3.75) and (3.76) into (3.54), and using $\varepsilon\leq 1/66$, we get

$$\displaystyle|T_{r}(m,n;t,u)|\leq 1+\frac{3+6t+4t^{2}}{66}+\frac{U(t)}{2\cdot 66^{2}}.$$

We next simplify this bound for $t\geq 8$. For $0\leq j\leq 4$, we have $t^{j}\leq 8^{j-4}t^{4}$. Since all coefficients on the right of (3.77) are nonnegative, applying (3.77) to each monomial yields

$$\displaystyle|T_{r}(m,n;t,u)|\leq\frac{t^{4}}{8^{4}}\left(1+\frac{307}{66}+\frac{86078}{2\cdot 66^{2}}\right)<\frac{t^{4}}{250}.$$

Here $3+6\cdot 8+4\cdot 8^{2}=307$ and $U(8)=86078$.

We now substitute (3.78) into the definition (3.61). Since $\int_{-1/2}^{1/2}\,\mathrm{d}u=1$, we have

$$\displaystyle\mathcal{E}_{r,4}(m,n)\leq\frac{1}{250}\int_{8}^{\infty}\frac{t^{r+5}}{\sinh(\pi t)}\,\mathrm{d}t.$$

The bound from Step 2 implies $1/\sinh(\pi t)<3e^{-3t}$ for $t\geq 8$. Moreover, $r\leq 2$ gives $t^{r+5}\leq t^{7}$ on this interval. Therefore,

$$\displaystyle\mathcal{E}_{r,4}(m,n)\leq\frac{3}{250}\int_{8}^{\infty}t^{7}e^{-3t}\,\mathrm{d}t.$$

Applying (3.53) with $j=7$, $b=8$, and $\alpha=3$, we obtain

$$\displaystyle\int_{8}^{\infty}t^{7}e^{-3t}\,\mathrm{d}t=e^{-24}\sum_{\ell=0}^{7}\frac{7!\,8^{\ell}}{\ell!\,3^{8-\ell}}=\frac{704609456}{729}e^{-24}<10^{6}e^{-24}.$$

Finally, $e^{24}=(e^{3})^{8}>20^{8}$. Using (3.79), we conclude that

$$\displaystyle\mathcal{E}_{r,4}(m,n)<\frac{3\cdot 10^{6}}{250}e^{-24}<\frac{3\cdot 10^{6}}{250\cdot 20^{8}}<\frac{1}{10^{6}}.$$

Combining (3.57) with the four estimates $\mathcal{E}_{r,j}(m,n)<1/10^{6}$ for $j=1,2,3,4$, and then applying (3.56), proves (3.55), since $4/10^{6}<1/10^{5}$. ∎

Fix $k\in\{1,2\}$ and $\varepsilon\geq 0$. For real $z$, define

$$\displaystyle f(z) \displaystyle=\frac{1}{4}\operatorname{sech}^{2}(z/2),$$

$$\displaystyle a_{k}(z) \displaystyle=\frac{\pi(2k-1)}{2\sqrt{6}}+\frac{\sqrt{6}z^{2}}{4\pi}.$$

Using $f(z)$ and $a_{k}(z)$, define

$$\displaystyle g(z)= \displaystyle-a_{k}(z)f^{\prime\prime}(z)-\frac{3\sqrt{6}z}{2\pi}f^{\prime}(z),$$

$$\displaystyle\ell(z)=\frac{a_{k}(z)^{2}}{2}f^{(4)}(z)+\frac{2\sqrt{6}z\,a_{k}(z)}{\pi}f^{\prime\prime\prime}(z) \displaystyle+\left(\frac{3(2k-1)}{4}+\frac{45z^{2}}{4\pi^{2}}+\frac{\pi^{2}}{144}\right)f^{\prime\prime}(z)+\frac{9z}{2\pi^{2}}f^{\prime}(z).$$

We then combine the three terms by setting

$$\displaystyle\Phi(z)=f(z)+\varepsilon g(z)+\varepsilon^{2}\ell(z).$$

###### Proposition 3.5.

Let $k\in\{1,2\}$, and let real $n>\tfrac{1}{24}$ and $m\geq 0$ satisfy (3.22), with $\varepsilon$ defined by (3.14). Set

$$\displaystyle z=\frac{\pi m}{\sqrt{6(n-\tfrac{1}{24})}}.$$

Then

$$\displaystyle|I_{0}(m,n)-\Phi(z)|<\frac{7}{20000},\quad|I_{1}(m,n)-\Phi^{\prime}(z)|<\frac{1}{1020},\quad|I_{2}(m,n)-\Phi^{\prime\prime}(z)|<\frac{1}{305}.$$

###### Proof.

The proof proceeds in four steps. First, we establish an integral representation of $f(z)$. Second, we integrate the Taylor polynomial $T_{0}(m,n;t,u)$ to obtain $\Phi(z)$. Third, differentiation with respect to $z$ gives the corresponding integral formulas for $\Phi^{\prime}(z)$ and $\Phi^{\prime\prime}(z)$. Finally, we estimate the integrated remainders to prove the three inequalities in (3.86).

Step 1: an integral representation of $f(z)$. We first establish (3.100) using a Fourier cosine series. Throughout the initial calculation, $z>0$ is fixed.

For every positive integer $j$, integration by parts gives

$$\displaystyle\int_{0}^{1}\cosh(zx)\cos(j\pi x)\,\mathrm{d}x=\frac{(-1)^{j}\sinh z}{z}+\frac{j\pi}{z}\int_{0}^{1}\sinh(zx)\sin(j\pi x)\,\mathrm{d}x.$$

A second integration by parts yields

$$\displaystyle\int_{0}^{1}\sinh(zx)\sin(j\pi x)\,\mathrm{d}x=-\frac{j\pi}{z}\int_{0}^{1}\cosh(zx)\cos(j\pi x)\,\mathrm{d}x,$$

because $\sin(j\pi x)=0$ at $x=0,1$. Substituting (3.88) into (3.87), we obtain

$$\displaystyle\int_{0}^{1}\cosh(zx)\cos(j\pi x)\,\mathrm{d}x=\frac{z(-1)^{j}\sinh z}{z^{2}+j^{2}\pi^{2}}.$$

The constant coefficient follows directly from $\int_{0}^{1}\cosh(zx)\,\mathrm{d}x=\frac{\sinh z}{z}.$

For fixed $z>0$, the function $\cosh(zx)$ is continuously differentiable with respect to $x$ for $0\leq x\leq 1$. The convergence theorem for Fourier cosine series therefore gives convergence to $\cosh(zx)$ for every $0\leq x\leq 1$, including both endpoints. Substituting the coefficients from (3.89), we obtain

$$\displaystyle\cosh(zx)=\frac{\sinh z}{z}+2z\sinh z\sum_{j=1}^{\infty}\frac{(-1)^{j}\cos(j\pi x)}{z^{2}+j^{2}\pi^{2}},\qquad 0\leq x\leq 1.$$

Moreover, the coefficients are $O(j^{-2})$, so the series converges absolutely and uniformly in $x$.

Setting $x=1$ in (3.90), we have

$$\displaystyle\cosh z=\frac{\sinh z}{z}+2z\sinh z\sum_{j=1}^{\infty}\frac{1}{z^{2}+j^{2}\pi^{2}}.$$

Setting $x=0$ gives

$$\displaystyle 1=\frac{\sinh z}{z}+2z\sinh z\sum_{j=1}^{\infty}\frac{(-1)^{j}}{z^{2}+j^{2}\pi^{2}}.$$

Subtracting (3.92) from (3.91), we obtain

$$\displaystyle\cosh z-1=2z\sinh z\sum_{j=1}^{\infty}\frac{1-(-1)^{j}}{z^{2}+j^{2}\pi^{2}}=4z\sinh z\sum_{j=0}^{\infty}\frac{1}{z^{2}+(2j+1)^{2}\pi^{2}}.$$

Since $\frac{\cosh(z)-1}{\sinh z}=\frac{2\sinh^{2}(z/2)}{2\sinh(z/2)\cosh(z/2)}=\tanh(z/2),$ division by $\sinh z$ gives

$$\displaystyle\tanh(z/2)=4\sum_{j=0}^{\infty}\frac{z}{z^{2}+(2j+1)^{2}\pi^{2}}.$$

We next differentiate (3.93). The series converges uniformly on bounded $z$-intervals, and

$$\displaystyle\left|\frac{\mathrm{d}}{\mathrm{d}z}\frac{z}{z^{2}+(2j+1)^{2}\pi^{2}}\right|=\frac{\left|(2j+1)^{2}\pi^{2}-z^{2}\right|}{\bigl(z^{2}+(2j+1)^{2}\pi^{2}\bigr)^{2}}\leq\frac{1}{(2j+1)^{2}\pi^{2}}.$$

The bounds form a convergent series. Thus termwise differentiation is valid. Since $f(z)=\tfrac{1}{4}\operatorname{sech}^{2}(z/2)=\tfrac{1}{2}\frac{\mathrm{d}}{\mathrm{d}z}\tanh(z/2)$, we obtain

$$\displaystyle f(z)=\tfrac{1}{4}\operatorname{sech}^{2}(z/2)=2\sum_{j=0}^{\infty}\frac{(2j+1)^{2}\pi^{2}-z^{2}}{\bigl((2j+1)^{2}\pi^{2}+z^{2}\bigr)^{2}}.$$

We now obtain the same series from the required integral. For $t>0$, the geometric series gives

$$\displaystyle\frac{1}{\sinh(\pi t)}=\frac{2e^{-\pi t}}{1-e^{-2\pi t}}=2\sum_{j=0}^{\infty}e^{-(2j+1)\pi t}.$$

By $|\cos(zt)|\leq 1$ and (3.53), we have

$$\displaystyle 2\sum_{j=0}^{\infty}\int_{0}^{\infty}te^{-(2j+1)\pi t}|\cos(zt)|\,\mathrm{d}t\leq 2\sum_{j=0}^{\infty}\int_{0}^{\infty}te^{-(2j+1)\pi t}\,\mathrm{d}t=\frac{2}{\pi^{2}}\sum_{j=0}^{\infty}\frac{1}{(2j+1)^{2}}<\infty.$$

Consequently, the absolute convergence in (3.96) allows us to interchange the series and integral after using (3.95).

For $\alpha>0$, direct integration gives

$$\displaystyle\int_{0}^{\infty}e^{-\alpha t}\cos(zt)\,\mathrm{d}t=\frac{\alpha}{\alpha^{2}+z^{2}}.$$

By integration by parts and (3.97), we have

$$\displaystyle\int_{0}^{\infty}e^{-\alpha t}\sin(zt)\,\mathrm{d}t \displaystyle=\frac{z}{\alpha}\int_{0}^{\infty}e^{-\alpha t}\cos(zt)\,\mathrm{d}t=\frac{z}{\alpha^{2}+z^{2}}.$$

Integrating by parts using (3.97) and (3.98), we obtain

$$\displaystyle\int_{0}^{\infty}te^{-\alpha t}\cos(zt)\,\mathrm{d}t \displaystyle=\frac{1}{\alpha^{2}+z^{2}}\Biggl(\alpha\int_{0}^{\infty}e^{-\alpha t}\cos(zt)\,\mathrm{d}t-z\int_{0}^{\infty}e^{-\alpha t}\sin(zt)\,\mathrm{d}t\Biggr)$$

$$\displaystyle=\frac{1}{\alpha^{2}+z^{2}}\left(\frac{\alpha^{2}}{\alpha^{2}+z^{2}}-\frac{z^{2}}{\alpha^{2}+z^{2}}\right)$$

$$\displaystyle=\frac{\alpha^{2}-z^{2}}{(\alpha^{2}+z^{2})^{2}}.$$

Applying (3.99) with $\alpha=(2j+1)\pi$, and then using (3.94), we conclude that

$$\displaystyle\int_{0}^{\infty}\frac{t\cos(zt)}{\sinh(\pi t)}\,\mathrm{d}t=2\sum_{j=0}^{\infty}\int_{0}^{\infty}te^{-(2j+1)\pi t}\cos(zt)\,\mathrm{d}t=2\sum_{j=0}^{\infty}\frac{(2j+1)^{2}\pi^{2}-z^{2}}{\bigl((2j+1)^{2}\pi^{2}+z^{2}\bigr)^{2}}=f(z).$$

So far, (3.100) has been proved for $z>0$. The bound $\left|\frac{t\cos(zt)}{\sinh(\pi t)}\right|\leq\frac{t}{\sinh(\pi t)}$ is integrable and independent of $z$. Dominated convergence therefore shows that the integral is continuous in $z$. Since both sides of (3.100) are even, the identity holds for every real $z$.

Finally, for every nonnegative integer $j$, every real $z$, and every $t>0$, we have

$$\displaystyle\left|\frac{\partial^{j}}{\partial z^{j}}\frac{t\cos(zt)}{\sinh(\pi t)}\right|\leq\frac{t^{j+1}}{\sinh(\pi t)}.$$

Since $t^{j+1}/\sinh(\pi t)$ in (3.101) is $O(t^{j})$ as $t\to 0^{+}$ and decays exponentially as $t\to\infty$, it is integrable on $0<t<\infty$. Repeated differentiation under the integral sign in (3.100) consequently gives

$$\displaystyle f^{(j)}(z)=\int_{0}^{\infty}\frac{t^{j+1}}{\sinh(\pi t)}\Re\!\left((-i)^{j}e^{-izt}\right)\,\mathrm{d}t.$$

Step 2: integrating the Taylor polynomial $T_{0}(m,n;t,u)$. We first compute the Taylor coefficients of $F_{0}(m,n;t,u)$, then integrate with respect to $u$ and $t$. All expansions are at $\varepsilon=0$, with $k,z,t,u$ fixed. By (3.85), fixing $z$ is equivalent to fixing $m/\sqrt{n-\tfrac{1}{24}}$, as required in (3.54).

Since $z=\pi m/\sqrt{6(n-\tfrac{1}{24})}$ and $\varepsilon=1/\sqrt{n-\tfrac{1}{24}}$, we have $m=\sqrt{6}z/(\pi\varepsilon)$. Substituting $m=\sqrt{6}z/(\pi\varepsilon)$ and $n-\tfrac{1}{24}=\varepsilon^{-2}$ into (3.17), we obtain

$$\displaystyle R(m,n;t,u)^{2}=1-\frac{i\sqrt{6}zt}{\pi}\varepsilon+\left(\left(k-\tfrac{1}{2}\right)t^{2}-iut\right)\varepsilon^{2}.$$

Applying $\sqrt{1+x}=1+\frac{x}{2}-\frac{x^{2}}{8}+\frac{x^{3}}{16}+O(x^{4})$ to (3.103), and using $a_{k}(z)$ from (3.81), we obtain

$$\displaystyle R(m,n;t,u)= \displaystyle 1-\frac{i\sqrt{6}zt}{2\pi}\varepsilon+\left(\frac{\sqrt{6}a_{k}(z)t^{2}}{2\pi}-\frac{iut}{2}\right)\varepsilon^{2}+\left(\frac{3iz\,a_{k}(z)t^{3}}{2\pi^{2}}+\frac{\sqrt{6}zut^{2}}{4\pi}\right)\varepsilon^{3}+O(\varepsilon^{4}).$$

We consider the exponential factor in (3.19) with $r=0$. By (3.17) and (3.14), we have

$$\displaystyle R(m,n;t,u)^{2}-1=\varepsilon^{2}t\left(\left(k-\tfrac{1}{2}\right)t-i(m+u)\right).$$

Using (3.105) and $R^{2}-1=(R-1)(R+1)$, we rewrite the exponent in (3.19) as

$$\displaystyle\frac{\pi\sqrt{2/3}\,\varepsilon t}{R(m,n;t,u)+1}\left(\left(k-\tfrac{1}{2}\right)t-i(m+u)\right) \displaystyle=\frac{\pi\sqrt{2/3}}{\varepsilon}\frac{R(m,n;t,u)^{2}-1}{R(m,n;t,u)+1}$$

$$\displaystyle=\frac{\pi\sqrt{2/3}}{\varepsilon}\bigl(R(m,n;t,u)-1\bigr).$$

Division by $\varepsilon$ lowers each power of $\varepsilon$ by one. Thus the cubic term in (3.104) is needed to determine the quadratic term of the exponent. Substituting (3.104) into (3.106), we obtain

$$\displaystyle\frac{\pi\sqrt{2/3}}{\varepsilon}\bigl(R(m,n;t,u)-1\bigr)={} \displaystyle-izt+\left(a_{k}(z)t^{2}-\frac{i\pi ut}{\sqrt{6}}\right)\varepsilon$$

$$\displaystyle+\left(\frac{i\sqrt{6}z\,a_{k}(z)t^{3}}{2\pi}+\frac{zut^{2}}{2}\right)\varepsilon^{2}+O(\varepsilon^{3}).$$

For the factor $R(m,n;t,u)^{-3}$, we apply $(1+x)^{-3/2}=1-3x/2+15x^{2}/8+O(x^{3})$ to (3.103). This gives

$$\displaystyle R(m,n;t,u)^{-3}=1+\frac{3i\sqrt{6}zt}{2\pi}\varepsilon+\left\{\frac{3iut}{2}-\left(\frac{3(2k-1)}{4}+\frac{45z^{2}}{4\pi^{2}}\right)t^{2}\right\}\varepsilon^{2}+O(\varepsilon^{3}).$$

To expand $F_{0}(m,n;t,u)$ in (3.19), we next consider the factor

$$\displaystyle\frac{H_{0}\!\left(\frac{\sqrt{6}\varepsilon}{2\pi R(m,n;t,u)}\right)}{H_{0}\!\left(\frac{\sqrt{6}\varepsilon}{2\pi}\right)}.$$

By (3.104), we have

$$\displaystyle\frac{\sqrt{6}\varepsilon}{2\pi R(m,n;t,u)}=\frac{\sqrt{6}\varepsilon}{2\pi}+\frac{3izt}{2\pi^{2}}\varepsilon^{2}+O(\varepsilon^{3}).$$

Since $H_{0}(v)=1-3v+3v^{2}$, we have

$$\displaystyle H_{0}\!\left(\frac{\sqrt{6}\varepsilon}{2\pi R(m,n;t,u)}\right)=H_{0}\!\left(\frac{\sqrt{6}\varepsilon}{2\pi}\right)-\frac{9izt}{2\pi^{2}}\varepsilon^{2}+O(\varepsilon^{3}).$$

Dividing by $H_{0}(\sqrt{6}\varepsilon/(2\pi))=1+O(\varepsilon)$, we obtain

$$\displaystyle\frac{H_{0}\!\left(\frac{\sqrt{6}\varepsilon}{2\pi R(m,n;t,u)}\right)}{H_{0}\!\left(\frac{\sqrt{6}\varepsilon}{2\pi}\right)}=1-\frac{9izt}{2\pi^{2}}\varepsilon^{2}+O(\varepsilon^{3}).$$

We now combine the exponent expansion (3.107) with the factor expansions (3.108) and (3.110). Using (3.107), we first factor out $e^{-izt}$ from the exponential factor in (3.19) with $r=0$. We expand the remaining exponential using $e^{x}=1+x+x^{2}/2+O(x^{3})$. Multiplying by the expansions in (3.108) and (3.110), and retaining powers through $\varepsilon^{2}$, gives $T_{0}(m,n;t,u)$ by (3.54).

For integration with respect to $u$, we use

$$\displaystyle\int_{-1/2}^{1/2}\,\mathrm{d}u=1,\qquad\int_{-1/2}^{1/2}u\,\mathrm{d}u=0,\qquad\int_{-1/2}^{1/2}u^{2}\,\mathrm{d}u=\frac{1}{12}.$$

All terms linear in $u$ vanish after integration. After factoring out $e^{-izt}$, the only $u^{2}$ term at degree two in $\varepsilon$ comes from the squared linear term of the exponential. Its integral is

$$\displaystyle\frac{1}{2}\int_{-1/2}^{1/2}\left(-\frac{i\pi ut}{\sqrt{6}}\right)^{2}\,\mathrm{d}u=-\frac{\pi^{2}t^{2}}{144}.$$

After integration with respect to $u$, the coefficient of $t^{3}$ at degree two in $\varepsilon$ is

$$\displaystyle\frac{i\sqrt{6}z\,a_{k}(z)}{2\pi}+\frac{3i\sqrt{6}z\,a_{k}(z)}{2\pi}=\frac{2i\sqrt{6}z\,a_{k}(z)}{\pi}.$$

The first summand comes from the quadratic term in (3.107). The second comes from multiplying the linear terms of the exponential and (3.108). The $t^{4}$ term comes from squaring $a_{k}(z)t^{2}$ in the exponential expansion. The $t^{2}$ term combines (3.108) with the contribution $-\pi^{2}t^{2}/144$. The term linear in $t$ comes from (3.110).

By (3.54), we therefore obtain the exact identity

$$\displaystyle\int_{-1/2}^{1/2}T_{0}(m,n;t,u)\,\mathrm{d}u \displaystyle=e^{-izt}\Biggl\{1+\varepsilon\left(a_{k}(z)t^{2}+\frac{3i\sqrt{6}z}{2\pi}t\right)+\varepsilon^{2}\Biggl(\frac{a_{k}(z)^{2}}{2}t^{4}+\frac{2i\sqrt{6}z\,a_{k}(z)}{\pi}t^{3}$$

$$\displaystyle\hskip 51.21495pt-\left(\frac{3(2k-1)}{4}+\frac{45z^{2}}{4\pi^{2}}+\frac{\pi^{2}}{144}\right)t^{2}-\frac{9iz}{2\pi^{2}}t\Biggr)\Biggr\}.$$

It remains to integrate (3.112) with respect to $t$. Since $\Re(e^{-izt})=\cos(zt)$ and $\Re(ie^{-izt})=\sin(zt)$, (3.102) gives

$$\displaystyle\int_{0}^{\infty}\frac{t^{2}\sin(zt)}{\sinh(\pi t)}\,\mathrm{d}t \displaystyle=-f^{\prime}(z), \displaystyle\int_{0}^{\infty}\frac{t^{3}\cos(zt)}{\sinh(\pi t)}\,\mathrm{d}t \displaystyle=-f^{\prime\prime}(z),$$

$$\displaystyle\int_{0}^{\infty}\frac{t^{4}\sin(zt)}{\sinh(\pi t)}\,\mathrm{d}t \displaystyle=f^{\prime\prime\prime}(z), \displaystyle\int_{0}^{\infty}\frac{t^{5}\cos(zt)}{\sinh(\pi t)}\,\mathrm{d}t \displaystyle=f^{(4)}(z).$$

Applying (3.113) to the linear and quadratic coefficients in (3.112) yields $g(z)$ and $\ell(z)$ as defined in (3.82) and (3.83). The constant coefficient integrates to $f(z)$ by (3.102) with $j=0$. Therefore

$$\displaystyle\int_{0}^{\infty}\frac{t}{\sinh(\pi t)}\int_{-1/2}^{1/2}\Re T_{0}(m,n;t,u)\,\mathrm{d}u\,\mathrm{d}t=f(z)+\varepsilon g(z)+\varepsilon^{2}\ell(z)=\Phi(z).$$

Step 3: integrating $T_{1}(m,n;t,u)$ and $T_{2}(m,n;t,u)$. We obtain the required integrals by differentiating (3.114) with respect to $z$. We first establish the derivative relations for $F_{r}(m,n;t,u)$ and $T_{r}(m,n;t,u)$.

Fix $\varepsilon>0$ and keep $k,t,u$ fixed. By (3.14) and (3.85), we have

$$\displaystyle n=\tfrac{1}{24}+\varepsilon^{-2},\qquad m=\frac{\sqrt{6}z}{\pi\varepsilon},\qquad\frac{\partial m}{\partial z}=\frac{\sqrt{6}}{\pi\varepsilon}.$$

Thus $n$ is independent of $z$, while $m$ varies with $z$. Before differentiating $F_{r}(m,n;t,u)$ or $T_{r}(m,n;t,u)$ with respect to $z$, we substitute $m=\sqrt{6}z/(\pi\varepsilon)$.

The expression $n+(k-\tfrac{1}{2})t^{2}-i(m+u)t$ is linear in $z$, with derivative $-i\sqrt{6}t/(\pi\varepsilon)$. Hence the chain rule and (3.16) give

$$\displaystyle\frac{\partial^{r}}{\partial z^{r}}F_{0}(m,n;t,u) \displaystyle=\left(-\frac{i\sqrt{6}t}{\pi\varepsilon}\right)^{r}\frac{P^{(r+1)}\!\left(n+\left(k-\tfrac{1}{2}\right)t^{2}-i(m+u)t\right)}{P^{\prime}(n)}$$

$$\displaystyle=(-it)^{r}F_{r}(m,n;t,u),\qquad r=0,1,2.$$

We next justify differentiation of the Taylor coefficients at $\varepsilon=0$. Equation (3.103) shows that $R(m,n;t,u)$ is smooth in $(\varepsilon,z)$ near $\varepsilon=0$, where its value is $1$. Moreover, rationalizing $R(m,n;t,u)-1$ gives

$$\displaystyle\frac{\pi\sqrt{2/3}}{\varepsilon}\bigl(R(m,n;t,u)-1\bigr)=\frac{-2izt+\pi\sqrt{2/3}\,\varepsilon\left(\left(k-\tfrac{1}{2}\right)t^{2}-iut\right)}{R(m,n;t,u)+1}.$$

The right side of (3.116) is smooth at $\varepsilon=0$, since its denominator then equals $2$. The remaining denominators in (3.19) have values $R=1$ and $H_{0}(0)=1$ there. Consequently, (3.19) extends $F_{r}(m,n;t,u)$ smoothly in $(\varepsilon,z)$ near $\varepsilon=0$.

By (3.85), differentiation with respect to $\varepsilon$ in (3.54) is performed with $z$ fixed. The mixed derivatives therefore commute. For $j,r\in\{0,1,2\}$, (3.115) yields

$$\displaystyle\frac{\partial^{r}}{\partial z^{r}}\left(\left.\partial_{\varepsilon}^{j}F_{0}(m,n;t,u)\right|_{\varepsilon=0}\right)=\left.\partial_{\varepsilon}^{j}\partial_{z}^{r}F_{0}(m,n;t,u)\right|_{\varepsilon=0}=(-it)^{r}\left.\partial_{\varepsilon}^{j}F_{r}(m,n;t,u)\right|_{\varepsilon=0}.$$

Multiplying (3.117) by $\varepsilon^{j}/j!$ and summing over $j=0,1,2$, we obtain

$$\displaystyle\frac{\partial^{r}}{\partial z^{r}}T_{0}(m,n;t,u)=(-it)^{r}T_{r}(m,n;t,u),\qquad r=0,1,2,$$

by the definition (3.54).

It remains to justify differentiating (3.114) under the integral sign. Differentiation commutes with integration over $-\tfrac{1}{2}\leq u\leq\tfrac{1}{2}$, because $T_{0}(m,n;t,u)$ and its first two derivatives with respect to $z$ are jointly continuous in $(z,u)$.

By (3.112), the integral with respect to $u$ is $e^{-izt}$ times a polynomial of degree at most four in $t$. After differentiating twice with respect to $z$, the expression is $e^{-izt}$ times a polynomial of degree at most six in $t$. The coefficients are bounded when $z$ varies over a bounded interval. Also, $|e^{-izt}|=1$ for real $z$. Thus, for every $M>0$, there is a constant $C_{M}>0$ such that

$$\displaystyle\frac{t}{\sinh(\pi t)}\left|\frac{\partial^{r}}{\partial z^{r}}\int_{-1/2}^{1/2}T_{0}(m,n;t,u)\,\mathrm{d}u\right|\leq C_{M}\frac{t(1+t^{6})}{\sinh(\pi t)},$$

for $r=0,1,2$, $t>0$, and $|z|\leq M$. Here $C_{M}$ may depend on the fixed $k$ and $\varepsilon$. The right side of (3.119) is bounded near zero and is $O(t^{7}e^{-\pi t})$ as $t\to\infty$. It is therefore integrable.

By dominated convergence, we may differentiate (3.114) twice with respect to $z$ under the integral sign. Using (3.118), we obtain

$$\displaystyle\Phi^{(r)}(z) \displaystyle=\int_{0}^{\infty}\frac{t}{\sinh(\pi t)}\int_{-1/2}^{1/2}\Re\!\left(\partial_{z}^{r}T_{0}(m,n;t,u)\right)\,\mathrm{d}u\,\mathrm{d}t$$

$$\displaystyle=\int_{0}^{\infty}\frac{t^{r+1}}{\sinh(\pi t)}\int_{-1/2}^{1/2}\Re\!\left((-i)^{r}T_{r}(m,n;t,u)\right)\,\mathrm{d}u\,\mathrm{d}t,$$

for $r=0,1,2$, where $\Phi^{(0)}=\Phi$.

Step 4: estimating the integrated remainder. By (3.120) and Lemma 3.4, we have

$$\displaystyle|I_{r}(m,n)-\Phi^{(r)}(z)|<\frac{\varepsilon^{3}}{6}\int_{0}^{8}\frac{t^{r+1}\exp(t^{2}/20)P_{r}(t)}{\sinh(\pi t)}\,\mathrm{d}t+\frac{1}{10^{5}}.$$

We first replace the exponential in (3.121) by a polynomial. For $0\leq t\leq 8$ and $j\geq 4$, the ratio of consecutive terms in its series satisfies $\frac{t^{2}}{20(j+1)}\leq\frac{16}{25}.$ Thus

$$\displaystyle\sum_{j=4}^{\infty}\frac{(t^{2}/20)^{j}}{j!}\leq\frac{t^{8}}{24\cdot 20^{4}}\sum_{\ell=0}^{\infty}\left(\frac{16}{25}\right)^{\ell}=\frac{t^{8}}{1382400}.$$

Adding $1+t^{2}/20+t^{4}/800+t^{6}/48000$, we obtain

$$\displaystyle\exp(t^{2}/20)\leq\Psi(t):=1+\frac{t^{2}}{20}+\frac{t^{4}}{800}+\frac{t^{6}}{48000}+\frac{t^{8}}{1382400}.$$

For every nonnegative integer $j$, applying (3.67) and then (3.53) with $b=0$, we obtain

$$\displaystyle\int_{0}^{\infty}\frac{t^{j+r+1}}{\sinh(\pi t)}\,\mathrm{d}t \displaystyle\leq 2\int_{0}^{\infty}t^{j+r+1}e^{-\pi t}\,\mathrm{d}t+\frac{1}{\pi}\int_{0}^{\infty}t^{j+r}e^{-\pi t}\,\mathrm{d}t$$

$$\displaystyle=\frac{2(j+r+1)!+(j+r)!}{\pi^{j+r+2}}$$

$$\displaystyle<\frac{2(j+r+1)!+(j+r)!}{(157/50)^{j+r+2}},$$

where the last inequality uses $\pi>157/50$.

Recall from Lemma 3.3 that $P_{r}(t)=\sum_{j=0}^{6}p_{r,j}t^{j}$. All coefficients of $\Psi(t)P_{r}(t)$ are nonnegative. Using $\Psi(t)$ from (3.122), we apply (3.123) to each monomial in $\Psi(t)P_{r}(t)$ and obtain

$$\displaystyle\int_{0}^{8}\frac{t^{r+1}\exp(t^{2}/20)P_{r}(t)}{\sinh(\pi t)}\,\mathrm{d}t<J_{r},$$

where

$$\displaystyle J_{r}={} \displaystyle\sum_{j=0}^{6}p_{r,j}\Biggl(\frac{2(j+r+1)!+(j+r)!}{(157/50)^{j+r+2}}+\frac{2(j+r+3)!+(j+r+2)!}{20(157/50)^{j+r+4}}$$

$$\displaystyle\qquad+\frac{2(j+r+5)!+(j+r+4)!}{800(157/50)^{j+r+6}}+\frac{2(j+r+7)!+(j+r+6)!}{48000(157/50)^{j+r+8}}$$

$$\displaystyle\qquad+\frac{2(j+r+9)!+(j+r+8)!}{1382400(157/50)^{j+r+10}}\Biggr).$$

Substituting the coefficients of $P_{0},P_{1},P_{2}$ from Lemma 3.3 into (3.125), we obtain

$$\displaystyle J_{0} \displaystyle<\frac{46014+9254+1841+388+244}{100}<578,$$

$$\displaystyle J_{1} \displaystyle<\frac{121940+33291+8078+1986+1421}{100}<1668,$$

$$\displaystyle J_{2} \displaystyle<\frac{371474+130805+38109+10853+8797}{100}<5601.$$

The five numerators in each line correspond, in order, to the five sums in (3.125). Each comparison is a finite rational inequality, verified by multiplication by its positive common denominator.

Finally, $\varepsilon\leq 1/66$. Combining (3.121), (3.124), and (3.126), we conclude that

$$\displaystyle|I_{0}(m,n)-\Phi(z)| \displaystyle<\frac{578}{6\cdot 66^{3}}+\frac{1}{10^{5}}<\frac{7}{20000},$$

$$\displaystyle|I_{1}(m,n)-\Phi^{\prime}(z)| \displaystyle<\frac{1668}{6\cdot 66^{3}}+\frac{1}{10^{5}}<\frac{1}{1020},$$

$$\displaystyle|I_{2}(m,n)-\Phi^{\prime\prime}(z)| \displaystyle<\frac{5601}{6\cdot 66^{3}}+\frac{1}{10^{5}}<\frac{1}{305}.$$

This proves (3.86). ∎

### 3.3 Positive curvature of the approximation

We first prove $\Phi(z)>0$ and obtain a positive lower bound for $(\Phi^{\prime}(z))^{2}-\Phi(z)\Phi^{\prime\prime}(z)$. We then use the three inequalities in (3.86) to compare $I_{0}(m,n),I_{1}(m,n),I_{2}(m,n)$ with $\Phi(z),\Phi^{\prime}(z),\Phi^{\prime\prime}(z)$, respectively, and prove $I_{1}(m,n)^{2}-I_{0}(m,n)I_{2}(m,n)>0$.

###### Lemma 3.6.

Suppose that $k\in\{1,2\}$, $0\leq\varepsilon\leq 1/66$, and $0\leq z\leq 101\pi/(50\sqrt{6})$. For $r=1,2$, the functions $f(z)$ and $\Phi(z)$ defined in (3.84) satisfy the following four inequalities

$$\displaystyle\Phi(z)>\frac{993}{1000}f(z),\;|\Phi(z)|<\frac{111}{100}f(z),\;|\Phi^{(r)}(z)|<\frac{31}{25}f(z),\;-(\log\Phi)^{\prime\prime}(z)>\frac{83}{50}f(z).$$

###### Proof.

We first estimate the derivatives of $f(z)$, then bound $g(z)$ and $\ell(z)$, and finally apply the identity $\Phi(z)/f(z)=1+\varepsilon g(z)/f(z)+\varepsilon^{2}\ell(z)/f(z)$. All derivatives are taken with respect to $z$. In the calculations, functions with suppressed variables are evaluated at the same real number $z$.

Step 1: estimates for $f(z)$. Differentiating $f(z)=\tfrac{1}{4}\operatorname{sech}^{2}(z/2)$, we have

$$\displaystyle f^{\prime}(z) \displaystyle=-f(z)\tanh(z/2), \displaystyle\frac{\mathrm{d}}{\mathrm{d}z}\tanh(z/2) \displaystyle=2f(z), \displaystyle\tanh^{2}(z/2) \displaystyle=1-4f(z).$$

Thus $f(z)$ is positive and decreasing for $z\geq 0$, with $f(z)\leq f(0)=1/4$. The assumed range of $z$ and $25/8<\pi<22/7$ also give $0\leq z<649/250$ and $5/2<\pi\sqrt{2/3}<13/5$. We use the elementary bounds

$$\displaystyle 12<e^{649/250}<\frac{671}{50}.$$

Since $f(z)=e^{z}/(1+e^{z})^{2}$ and $x/(1+x)^{2}$ decreases for $x\geq 1$, we obtain

$$\displaystyle\frac{2}{31}< \displaystyle f(z)\leq\frac{1}{4},$$

$$\displaystyle 0\leq\tanh^{2}(z/2) \displaystyle=1-4f(z)<\frac{3}{4}.$$

We next compare $z$ with $\tanh(z/2)$. For $z>0$, by (3.128) and the monotonicity of $f(z)$, we have

$$\displaystyle\tanh(z/2) \displaystyle=2\int_{0}^{z}f(s)\,\mathrm{d}s\leq\frac{z}{2},$$

$$\displaystyle\frac{\mathrm{d}}{\mathrm{d}z}\frac{z}{\tanh(z/2)} \displaystyle=\frac{2\int_{0}^{z}\bigl(f(s)-f(z)\bigr)\,\mathrm{d}s}{\tanh^{2}(z/2)}\geq 0.$$

Moreover, (3.129) gives $\tanh(649/500)>11/13$. By the monotonicity just proved, we get $z/\tanh(z/2)<(649/250)(13/11)<31/10$ for $z>0$. Consequently,

$$\displaystyle 2\tanh(z/2)\leq z\leq\frac{31}{10}\tanh(z/2).$$

Both inequalities also hold at $z=0$.

We now estimate the derivatives of $f(z)$. Differentiating (3.128), we obtain $f^{\prime\prime}(z)=f(z)(1-6f(z))$, and then $f^{\prime\prime\prime}(z)=f^{\prime}(z)(1-12f(z))$. We therefore obtain

$$\displaystyle\frac{f^{\prime\prime}(z)}{f(z)}=1-6f(z).$$

Differentiating $f^{\prime\prime}(z)=f(z)(1-6f(z))$ gives

$$\displaystyle\frac{f^{\prime\prime\prime}(z)}{f(z)}=\frac{f^{\prime}(z)}{f(z)}\bigl(1-12f(z)\bigr)=\tanh(z/2)\bigl(12f(z)-1\bigr).$$

Using (3.128) and (3.133), we obtain

$$\displaystyle\frac{f^{(4)}(z)}{f(z)}=\frac{f^{\prime\prime}(z)}{f(z)}\bigl(1-12f(z)\bigr)-12\frac{f^{\prime}(z)^{2}}{f(z)}=1-30f(z)+120f(z)^{2}.$$

We first estimate the derivatives of $f(z)$ relative to $f(z)$. By (3.130), we have $1/16<f(z)\leq 1/4$.

For the first two derivatives, (3.128) and (3.133) give

$$\displaystyle\frac{|f^{\prime}(z)|}{f(z)}=\tanh(z/2)\leq 1,\qquad\frac{|f^{\prime\prime}(z)|}{f(z)}=|1-6f(z)|\leq\frac{5}{8}.$$

For the third derivative, (3.134) and (3.128) give $f^{\prime\prime\prime}(z)/f(z)=2\tanh(z/2)-3\tanh^{3}(z/2)$. The derivative of this expression is $2f(z)(2-9\tanh^{2}(z/2))$. Since $f(z)>0$, the derivative of $f^{\prime\prime\prime}(z)/f(z)$ is positive when $\tanh(z/2)<\sqrt{2}/3$ and negative when $\tanh(z/2)>\sqrt{2}/3$. Thus $f^{\prime\prime\prime}(z)/f(z)$ increases until $\tanh(z/2)=\sqrt{2}/3$ and then decreases.

For $0\leq\tanh(z/2)\leq\sqrt{3}/2$, the maximum is $4\sqrt{2}/9$, attained when $\tanh(z/2)=\sqrt{2}/3$. The values when $\tanh(z/2)=0$ and $\tanh(z/2)=\sqrt{3}/2$ are $0$ and $-\sqrt{3}/8$, respectively. Hence $-\sqrt{3}/8\leq f^{\prime\prime\prime}(z)/f(z)\leq 4\sqrt{2}/9$. Since $\sqrt{3}/8<2/3$ and $4\sqrt{2}/9<2/3$, we obtain

$$\displaystyle\frac{|f^{\prime\prime\prime}(z)|}{f(z)}\leq\frac{2}{3}.$$

For the fourth derivative, completing the square in (3.135) gives $f^{(4)}(z)/f(z)=120(f(z)-1/8)^{2}-7/8$. Since $0<f(z)\leq 1/4$, this expression lies between $-7/8$ and $1$. Hence

$$\displaystyle\frac{|f^{(4)}(z)|}{f(z)}\leq 1.$$

We next estimate the first derivatives of $f^{(j)}(z)/f(z)$ for $1\leq j\leq 4$. For $j=1,2$, by (3.128) and (3.133), we have

$$\displaystyle\left|\left(\frac{f^{\prime}(z)}{f(z)}\right)^{\prime}\right|=2f(z),\qquad\left|\left(\frac{f^{\prime\prime}(z)}{f(z)}\right)^{\prime}\right|=6f(z)\tanh(z/2)\leq 6f(z).$$

Differentiating (3.134) and using $|72f(z)-14|\leq 10$, we obtain

$$\displaystyle\left|\left(\frac{f^{\prime\prime\prime}(z)}{f(z)}\right)^{\prime}\right|=f(z)|72f(z)-14|\leq 10f(z).$$

Similarly, differentiating (3.135) and using $|1-8f(z)|\leq 1$, we get

$$\displaystyle\left|\left(\frac{f^{(4)}(z)}{f(z)}\right)^{\prime}\right|=30f(z)\tanh(z/2)|1-8f(z)|\leq 30f(z)\tanh(z/2).$$

Using (3.128) and (3.133), we obtain

$$\displaystyle\left|\left(\frac{f^{\prime}(z)}{f(z)}\right)^{\prime\prime}\right| \displaystyle=2f(z)\tanh(z/2)\leq 2f(z),$$

$$\displaystyle\left|\left(\frac{f^{\prime\prime}(z)}{f(z)}\right)^{\prime\prime}\right| \displaystyle=6f(z)|6f(z)-1|\leq 6f(z).$$

For $j=3$, differentiating $f(z)(72f(z)-14)$ and using (3.128), we obtain

$$\displaystyle\left|\left(\frac{f^{\prime\prime\prime}(z)}{f(z)}\right)^{\prime\prime}\right|=f(z)\tanh(z/2)|14-144f(z)|\leq 22f(z).$$

For $j=4$, differentiating (3.135) twice gives $f(z)(-30+660f(z)-2400f(z)^{2})$. For $1/16\leq f(z)\leq 1/4$, the quadratic has minimum $-15$ at $f(z)=1/4$ and maximum $123/8<16$ at $f(z)=11/80$. We therefore obtain

$$\displaystyle\left|\left(\frac{f^{(4)}(z)}{f(z)}\right)^{\prime\prime}\right|=f(z)|-30+660f(z)-2400f(z)^{2}|\leq 16f(z).$$

Finally, we estimate the fifth and sixth derivatives of $f(z)$. Since $f(z)-4f(z)^{2}\leq 1/16$, (3.128) gives

$$\displaystyle f(z)\tanh^{2}(z/2)\leq\frac{1}{16},\qquad f(z)\tanh(z/2)\leq\sqrt{\frac{f(z)}{16}}\leq\frac{1}{8}.$$

Differentiating $f^{(4)}(z)=f(z)(f^{(4)}(z)/f(z))$ once and dividing by $f(z)>0$, we get

$$\displaystyle\frac{f^{(5)}(z)}{f(z)}=\left(\frac{f^{(4)}(z)}{f(z)}\right)^{\prime}-\tanh(z/2)\frac{f^{(4)}(z)}{f(z)}.$$

Differentiating the same product twice and using $f^{\prime}(z)/f(z)=-\tanh(z/2)$, we obtain

$$\displaystyle\frac{f^{(6)}(z)}{f(z)} \displaystyle=\left(\frac{f^{(4)}(z)}{f(z)}\right)^{\prime\prime}-2\tanh(z/2)\left(\frac{f^{(4)}(z)}{f(z)}\right)^{\prime}+\frac{f^{\prime\prime}(z)}{f(z)}\frac{f^{(4)}(z)}{f(z)}.$$

Taking absolute values in (3.146), we apply (3.141), (3.138), and (3.145) to get

$$\displaystyle\frac{|f^{(5)}(z)|}{f(z)}\leq 30f(z)\tanh(z/2)+1\leq\frac{30}{8}+1<5.$$

Taking absolute values in (3.147) and using (3.144) and (3.141), we obtain

$$\displaystyle\frac{|f^{(6)}(z)|}{f(z)}\leq 16f(z)+60f(z)\tanh^{2}(z/2)+\frac{5}{8}\leq 4+\frac{60}{16}+\frac{5}{8}<9,$$

where the first inequality also uses (3.136) and (3.138) to bound the product by $5/8$. The second inequality follows from $f(z)\leq 1/4$ and (3.145).

Step 2: estimates for $g(z)$ and $\ell(z)$. By (3.81), we have $a_{k}(z)=\pi(2k-1)/(2\sqrt{6})+\sqrt{6}z^{2}/(4\pi)$. For $k\in\{1,2\}$ and $0\leq z\leq 101\pi/(50\sqrt{6})$, we use the elementary bounds

$$\displaystyle 0<a_{k}(z)<\frac{10}{3},\quad 0\leq a_{k}^{\prime}(z)<\frac{51}{50},\quad 0<a_{k}^{\prime\prime}(z)<\frac{2}{5},\quad a_{k}^{\prime\prime\prime}(z)=0.$$

We now establish the estimates needed for $g(z)$ and $\ell(z)$.

###### Claim 3.1.

For $r=1,2$, we have

$$\displaystyle|g(z)| \displaystyle<\frac{13}{2}f(z),$$

$$\displaystyle|g^{(r)}(z)| \displaystyle<12f(z).$$

Moreover,

$$\displaystyle\frac{g(z)}{f(z)} \displaystyle>-\frac{1}{32},$$

$$\displaystyle\left(\frac{g(z)}{f(z)}\right)^{\prime\prime} \displaystyle<6f(z).$$

###### Proof of Claim 3.1.

Since $a_{k}^{\prime}(z)=\sqrt{6}z/(2\pi)$, (3.82) gives

$$\displaystyle g(z)=-a_{k}(z)f^{\prime\prime}(z)-3a_{k}^{\prime}(z)f^{\prime}(z).$$

Differentiating once and twice, and using $a_{k}^{\prime\prime\prime}(z)=0$, we obtain

$$\displaystyle g^{\prime}(z) \displaystyle=-a_{k}(z)f^{\prime\prime\prime}(z)-4a_{k}^{\prime}(z)f^{\prime\prime}(z)-3a_{k}^{\prime\prime}(z)f^{\prime}(z),$$

$$\displaystyle g^{\prime\prime}(z) \displaystyle=-a_{k}(z)f^{(4)}(z)-5a_{k}^{\prime}(z)f^{\prime\prime\prime}(z)-7a_{k}^{\prime\prime}(z)f^{\prime\prime}(z).$$

By (3.136)–(3.138), $|f^{(j)}(z)|\leq f(z)$ for $1\leq j\leq 4$. Together with (3.150), this gives

$$\displaystyle\frac{|g(z)|}{f(z)} \displaystyle\leq a_{k}(z)+3a_{k}^{\prime}(z)<\frac{13}{2},$$

$$\displaystyle\frac{|g^{(r)}(z)|}{f(z)} \displaystyle\leq a_{k}(z)+5a_{k}^{\prime}(z)+7a_{k}^{\prime\prime}(z)<12\qquad\text{for }r=1,2.$$

This proves (3.151) and (3.152).

We next prove (3.153). By (3.128) and (3.133), we have

$$\displaystyle\frac{g(z)}{f(z)}=-a_{k}(z)\bigl(1-6f(z)\bigr)+3a_{k}^{\prime}(z)\tanh(z/2).$$

If $\tanh^{2}(z/2)\leq 1/3$, then $1-6f(z)=(3\tanh^{2}(z/2)-1)/2\leq 0$, so $g(z)/f(z)\geq 0$.

Suppose that $\tanh^{2}(z/2)>1/3$. We use $(2k-1)\pi^{2}/3<10$ and $z^{2}\leq(31/10)z\tanh(z/2)$ from (3.132). The resulting coefficient of $z\tanh(z/2)$ is $12-(31/10)(3\tanh^{2}(z/2)-1)>0$, since $\tanh^{2}(z/2)<3/4$. Hence we may also use $z\tanh(z/2)\geq 2\tanh^{2}(z/2)$ to obtain

$$\displaystyle 4\pi\sqrt{\frac{2}{3}}\frac{g(z)}{f(z)} \displaystyle=12z\tanh(z/2)-\left(\frac{(2k-1)\pi^{2}}{3}+z^{2}\right)\bigl(3\tanh^{2}(z/2)-1\bigr)$$

$$\displaystyle\geq 10+\frac{1}{5}\tanh^{2}(z/2)-\frac{93}{5}\tanh^{4}(z/2)>-\frac{5}{16}.$$

The last polynomial decreases as $\tanh^{2}(z/2)$ increases from $1/3$ to $3/4$, and equals $-5/16$ at $3/4$. Dividing by $4\pi\sqrt{2/3}$ and using $\pi\sqrt{2/3}>5/2$ proves (3.153).

It remains to prove (3.154). Differentiating (3.156) twice and using (3.128), we get

$$\displaystyle\frac{\pi\sqrt{2/3}}{f(z)}\left(\frac{g(z)}{f(z)}\right)^{\prime\prime}=-\frac{1}{f(z)}+18-18z\tanh(z/2)+\bigl((2k-1)\pi^{2}+3z^{2}\bigr)\bigl(1-6f(z)\bigr).$$

By (3.132), $3z^{2}\leq(93/10)z\tanh(z/2)$ and $z\tanh(z/2)\geq 2-8f(z)$. Since $1-6f(z)\leq 1$, substitution into (3.157) gives

$$\displaystyle\frac{\pi\sqrt{2/3}}{f(z)}\left(\frac{g(z)}{f(z)}\right)^{\prime\prime}\leq\frac{3}{5}+\frac{348}{5}f(z)-\frac{1}{f(z)}+(2k-1)\pi^{2}\bigl(1-6f(z)\bigr).$$

If $f(z)\leq 1/6$, the right-hand side is at most

$$\displaystyle\frac{153}{5}-\frac{552}{5}f(z)-\frac{1}{f(z)}\leq\frac{153}{5}-2\sqrt{\frac{552}{5}}<10,$$

where we use $(2k-1)\pi^{2}<30$ and the arithmetic–geometric mean inequality.

If $f(z)\geq 1/6$, the last term in (3.158) is nonpositive, and the remaining terms satisfy

$$\displaystyle\frac{3}{5}+\frac{348}{5}f(z)-\frac{1}{f(z)}\leq 14,$$

because $f(z)\leq 1/4$. Thus (3.154) follows from $14/(\pi\sqrt{2/3})<6$. ∎

###### Claim 3.2.

For $r=1,2$, we have

$$\displaystyle|\ell(z)| \displaystyle<23f(z),$$

$$\displaystyle|\ell^{(r)}(z)| \displaystyle<210f(z).$$

In addition,

$$\displaystyle\left|\left(\frac{\ell(z)}{f(z)}\right)^{\prime\prime}\right|<1050f(z).$$

###### Proof of Claim 3.2.

Substituting $a_{k}^{\prime}(z)=\sqrt{6}z/(2\pi)$ and $a_{k}^{\prime\prime}(z)=\sqrt{6}/(2\pi)$ into (3.83), we obtain

$$\displaystyle\frac{\ell(z)}{f(z)} \displaystyle=\left(3a_{k}(z)a_{k}^{\prime\prime}(z)+6a_{k}^{\prime}(z)^{2}+\frac{\pi^{2}}{144}\right)\frac{f^{\prime\prime}(z)}{f(z)}+3a_{k}^{\prime}(z)a_{k}^{\prime\prime}(z)\frac{f^{\prime}(z)}{f(z)}$$

$$\displaystyle\quad+\frac{a_{k}(z)^{2}}{2}\frac{f^{(4)}(z)}{f(z)}+4a_{k}(z)a_{k}^{\prime}(z)\frac{f^{\prime\prime\prime}(z)}{f(z)}.$$

Using (3.136), (3.137) and (3.138), we have

$$\displaystyle\frac{|\ell(z)|}{f(z)} \displaystyle\leq\frac{a_{k}(z)^{2}}{2}+\frac{8}{3}a_{k}(z)a_{k}^{\prime}(z)+\frac{5}{8}\left(3a_{k}(z)a_{k}^{\prime\prime}(z)+6a_{k}^{\prime}(z)^{2}+\frac{\pi^{2}}{144}\right)+3a_{k}^{\prime}(z)a_{k}^{\prime\prime}(z)<23,$$

where the last inequality uses (3.150) and $\pi^{2}<10$. This proves (3.159).

We next estimate $\ell^{\prime}(z)$ and $\ell^{\prime\prime}(z)$. Multiplying (3.162) by $f(z)$ and differentiating, we get

$$\displaystyle\ell^{\prime}(z) \displaystyle=\frac{a_{k}(z)^{2}}{2}f^{(5)}(z)+5a_{k}(z)a_{k}^{\prime}(z)f^{(4)}(z)+\left(7a_{k}(z)a_{k}^{\prime\prime}(z)+10a_{k}^{\prime}(z)^{2}+\frac{\pi^{2}}{144}\right)f^{\prime\prime\prime}(z)$$

$$\displaystyle\qquad+18a_{k}^{\prime}(z)a_{k}^{\prime\prime}(z)f^{\prime\prime}(z)+3a_{k}^{\prime\prime}(z)^{2}f^{\prime}(z).$$

Differentiating once more and using $a_{k}^{\prime\prime\prime}(z)=0$, we obtain

$$\displaystyle\ell^{\prime\prime}(z) \displaystyle=\frac{a_{k}(z)^{2}}{2}f^{(6)}(z)+6a_{k}(z)a_{k}^{\prime}(z)f^{(5)}(z)+\left(12a_{k}(z)a_{k}^{\prime\prime}(z)+15a_{k}^{\prime}(z)^{2}+\frac{\pi^{2}}{144}\right)f^{(4)}(z)$$

$$\displaystyle\qquad+45a_{k}^{\prime}(z)a_{k}^{\prime\prime}(z)f^{\prime\prime\prime}(z)+21a_{k}^{\prime\prime}(z)^{2}f^{\prime\prime}(z).$$

By Step 1, $|f^{(j)}(z)|\leq f(z)$ for $1\leq j\leq 4$. Applying (3.148) and (3.149) to the remaining terms gives, for $r=1,2$,

$$\displaystyle\frac{|\ell^{(r)}(z)|}{f(z)} \displaystyle\leq\frac{9}{2}a_{k}(z)^{2}+30a_{k}(z)a_{k}^{\prime}(z)+12a_{k}(z)a_{k}^{\prime\prime}(z)+15a_{k}^{\prime}(z)^{2}$$

$$\displaystyle\quad+\frac{\pi^{2}}{144}+45a_{k}^{\prime}(z)a_{k}^{\prime\prime}(z)+21a_{k}^{\prime\prime}(z)^{2}<210.$$

For $r=1$, the estimate is no larger term by term than the bound for $r=2$. The numerical bound follows from (3.150) and $\pi^{2}<10$, proving (3.160).

We finally prove (3.161). We differentiate each term in (3.162) twice by the product rule. For the first derivatives of $f^{(j)}(z)/f(z)$, we use (3.139), (3.140), and (3.141). For the second derivatives, we use (3.142), (3.143), and (3.144). Using also $0\leq\tanh(z/2)\leq 1$, we obtain

$$\displaystyle\left|\left(\frac{\ell(z)}{f(z)}\right)^{\prime\prime}\right| \displaystyle\leq a_{k}^{\prime}(z)^{2}+a_{k}(z)a_{k}^{\prime\prime}(z)+8a_{k}^{\prime}(z)a_{k}^{\prime\prime}(z)+\frac{75}{8}a_{k}^{\prime\prime}(z)^{2}$$

$$\displaystyle\quad+f(z)\left(8a_{k}(z)^{2}+148a_{k}(z)a_{k}^{\prime}(z)+116a_{k}^{\prime}(z)^{2}\right.$$

$$\displaystyle\quad\left.+98a_{k}(z)a_{k}^{\prime\prime}(z)+186a_{k}^{\prime}(z)a_{k}^{\prime\prime}(z)+12a_{k}^{\prime\prime}(z)^{2}+\frac{\pi^{2}}{24}\right).$$

The terms without an explicit factor $f(z)$ are bounded using (3.136), (3.137), and (3.138). For example, the coefficient $148=2\cdot 30+4\cdot 22$ comes from the last two terms in (3.162). The remaining coefficients follow by the same product rule.

Substituting (3.150) and using $\pi^{2}<10$, we obtain

$$\displaystyle\left|\left(\frac{\ell(z)}{f(z)}\right)^{\prime\prime}\right| \displaystyle<8+925f(z)$$

$$\displaystyle<1049f(z)<1050f(z),$$

where the second inequality uses $f(z)>2/31$ from (3.130), which gives $8<124f(z)$. This proves (3.161). ∎

Step 3: estimates for $\Phi(z)$. We first prove the lower bound for $\Phi(z)$. Substituting (3.153) and (3.159) into (3.84), we obtain

$$\displaystyle\frac{\Phi(z)}{f(z)} \displaystyle=1+\varepsilon\frac{g(z)}{f(z)}+\varepsilon^{2}\frac{\ell(z)}{f(z)}\geq 1-\frac{\varepsilon}{32}-23\varepsilon^{2}\geq 1-\frac{1}{32\cdot 66}-\frac{23}{66^{2}}>\frac{993}{1000},$$

where we use $0\leq\varepsilon\leq 1/66$. In particular, $\Phi(z)>0$.

Next, applying the triangle inequality to (3.84), we obtain

$$\displaystyle\frac{|\Phi(z)|}{f(z)} \displaystyle\leq 1+\varepsilon\frac{|g(z)|}{f(z)}+\varepsilon^{2}\frac{|\ell(z)|}{f(z)}\leq 1+\frac{13}{2\cdot 66}+\frac{23}{66^{2}}<\frac{111}{100},$$

where the second inequality follows from (3.151), (3.159), and $0\leq\varepsilon\leq 1/66$.

For $r=1,2$, (3.136) gives $|f^{(r)}(z)|\leq f(z)$. Applying (3.152) and (3.160) to the derivatives of (3.84), we obtain

$$\displaystyle\frac{|\Phi^{(r)}(z)|}{f(z)}\leq\frac{|f^{(r)}(z)|}{f(z)}+\varepsilon\frac{|g^{(r)}(z)|}{f(z)}+\varepsilon^{2}\frac{|\ell^{(r)}(z)|}{f(z)}\leq 1+\frac{12}{66}+\frac{210}{66^{2}}<\frac{31}{25}.$$

Finally, (3.128) gives $-(\log f)^{\prime\prime}(z)=2f(z)$. Since $\Phi(z)>0$, we may differentiate $\log\Phi(z)=\log f(z)+\log(\Phi(z)/f(z))$ twice to get

$$\displaystyle-(\log\Phi)^{\prime\prime}(z)=2f(z)-\frac{\varepsilon\left(g(z)/f(z)\right)^{\prime\prime}+\varepsilon^{2}\left(\ell(z)/f(z)\right)^{\prime\prime}}{\Phi(z)/f(z)}+\left(\frac{\mathrm{d}}{\mathrm{d}z}\log\frac{\Phi(z)}{f(z)}\right)^{2}.$$

Using (3.154) and (3.161), we therefore have

$$\displaystyle-(\log\Phi)^{\prime\prime}(z)\geq f(z)\left(2-\frac{6\varepsilon+1050\varepsilon^{2}}{\Phi(z)/f(z)}\right)\geq f(z)\left(2-\frac{6/66+1050/66^{2}}{993/1000}\right)>\frac{83}{50}f(z),$$

where the second inequality uses (3.163) and $0\leq\varepsilon\leq 1/66$. This proves (3.127). ∎

Recall from (3.15) that

$$\displaystyle I_{r}(m,n)=\frac{\partial_{m}^{r}\mathcal{A}_{k}(m,n)}{\left(\dfrac{\pi}{\sqrt{6(n-\tfrac{1}{24})}}\right)^{r}P^{\prime}(n)},\qquad r=0,1,2.$$

Combining (3.86) with the bounds in (3.127), we obtain the following result.

###### Proposition 3.7.

For $k\in\{1,2\}$, let $n>\tfrac{1}{24}$ and $m\geq 0$ be real numbers satisfying

$$\displaystyle 0<\varepsilon=\frac{1}{\sqrt{n-\tfrac{1}{24}}}\leq\frac{1}{66},\qquad 0\leq\frac{m}{\sqrt{n-\tfrac{1}{24}}}\leq\frac{101}{50}.$$

Then

$$\displaystyle\frac{1}{20}<I_{0}(m,n)<\frac{2}{5},\qquad I_{1}(m,n)^{2}-I_{0}(m,n)I_{2}(m,n)>\frac{1}{100000}.$$

###### Proof.

Recall from (3.85) that $z=\pi m/\sqrt{6(n-\tfrac{1}{24})}$.

We first bound $I_{0}(m,n)$. By (3.86), we have $I_{0}(m,n)>\Phi(z)-7/20000$. Using (3.127) and (3.130), we obtain

$$\displaystyle I_{0}(m,n)>\frac{993}{1000}f(z)-\frac{7}{20000}>\frac{993}{1000}\frac{2}{31}-\frac{7}{20000}>\frac{1}{20}.$$

Similarly, (3.86) and (3.127) give

$$\displaystyle I_{0}(m,n)<\frac{111}{100}f(z)+\frac{7}{20000}\leq\frac{111}{400}+\frac{7}{20000}<\frac{2}{5},$$

where we use $f(z)\leq 1/4$ from (3.130).

We next estimate $I_{1}(m,n)^{2}-I_{0}(m,n)I_{2}(m,n)$. Since $\Phi(z)>0$, (3.127) implies

$$\displaystyle\Phi^{\prime}(z)^{2}-\Phi(z)\Phi^{\prime\prime}(z)=\Phi(z)^{2}\bigl(-(\log\Phi)^{\prime\prime}(z)\bigr)>\frac{83}{50}\left(\frac{993}{1000}\right)^{2}f(z)^{3}>\frac{163}{100}f(z)^{3}.$$

We compare $I_{1}(m,n)^{2}-I_{0}(m,n)I_{2}(m,n)$ with $\Phi^{\prime}(z)^{2}-\Phi(z)\Phi^{\prime\prime}(z)$ in (3.164). For $j=0,1,2$, define

$$\displaystyle\omega_{j}(m,n)=I_{j}(m,n)-\Phi^{(j)}(z),$$

where $\Phi^{(0)}(z)=\Phi(z)$. By (3.86), we have

$$\displaystyle|\omega_{0}(m,n)|<\frac{7}{20000},\qquad|\omega_{1}(m,n)|<\frac{1}{1020},\qquad|\omega_{2}(m,n)|<\frac{1}{305}.$$

Substituting $I_{j}(m,n)=\Phi^{(j)}(z)+\omega_{j}(m,n)$, we get

$$\displaystyle I_{1}(m,n)^{2}-I_{0}(m,n)I_{2}(m,n)-\bigl(\Phi^{\prime}(z)^{2}-\Phi(z)\Phi^{\prime\prime}(z)\bigr)$$

$$\displaystyle=2\Phi^{\prime}(z)\omega_{1}(m,n)-\Phi(z)\omega_{2}(m,n)-\Phi^{\prime\prime}(z)\omega_{0}(m,n)+\omega_{1}(m,n)^{2}-\omega_{0}(m,n)\omega_{2}(m,n).$$

Applying the triangle inequality to (3.167), we have

$$\displaystyle\left|I_{1}(m,n)^{2}-I_{0}(m,n)I_{2}(m,n)-\bigl(\Phi^{\prime}(z)^{2}-\Phi(z)\Phi^{\prime\prime}(z)\bigr)\right|$$

$$\displaystyle\quad\leq 2|\Phi^{\prime}(z)|\,|\omega_{1}(m,n)|+|\Phi(z)|\,|\omega_{2}(m,n)|+|\Phi^{\prime\prime}(z)|\,|\omega_{0}(m,n)|$$

$$\displaystyle\qquad+|\omega_{1}(m,n)|^{2}+|\omega_{0}(m,n)|\,|\omega_{2}(m,n)|$$

$$\displaystyle\quad<f(z)\left(\frac{62}{25\cdot 1020}+\frac{111}{100\cdot 305}+\frac{31\cdot 7}{25\cdot 20000}\right)+\frac{1}{1020^{2}}+\frac{7}{20000\cdot 305},$$

where the last inequality uses (3.127) and (3.166).

Combining (3.164) and (3.169), and factoring out $f(z)>0$, we obtain

$$\displaystyle I_{1}(m,n)^{2}-I_{0}(m,n)I_{2}(m,n) \displaystyle>f(z)\left(\frac{163}{100}f(z)^{2}-\frac{62}{25\cdot 1020}-\frac{111}{100\cdot 305}\right.$$

$$\displaystyle\quad\left.-\frac{31\cdot 7}{25\cdot 20000}-\frac{1}{f(z)}\left(\frac{1}{1020^{2}}+\frac{7}{20000\cdot 305}\right)\right)$$

$$\displaystyle>\frac{31}{200000}f(z)>\frac{31}{200000}\frac{2}{31}=\frac{1}{100000},$$

where the second inequality uses $f(z)^{2}>(2/31)^{2}$ and $1/f(z)<31/2$ from (3.130), together with a direct comparison of the rational constants. The last inequality uses $f(z)>2/31$. This completes the proof. ∎

### 3.4 Proof of Theorem 1.3 for $n\geq 5000$ and $0\leq m\leq 2\sqrt{n}$

###### Theorem 3.8.

Fix $k\in\{1,2\}$ and an integer $n\geq 5000$. For every integer $m$ with $0\leq m\leq 2\sqrt{n}$, we have $A_{k}(m+j,n)>0$ for $j=-1,0,1$, and

$$\displaystyle\Lambda_{k}(m,n)=\log\frac{A_{k}(m,n)^{2}}{A_{k}(m-1,n)A_{k}(m+1,n)}>\frac{1}{20000n}.$$

###### Proof.

Recall from (2.23) that, for real $y$,

$$\displaystyle\mathcal{A}_{k}(y,n)={} \displaystyle\sum_{j=1}^{\infty}(-1)^{j-1}\Bigl\{B\!\left(n-\left(k-\tfrac{1}{2}\right)j^{2}-yj+\tfrac{j}{2}\right)-B\!\left(n-\left(k-\tfrac{1}{2}\right)j^{2}-yj-\tfrac{j}{2}\right)\Bigr\}.$$

The proof consists of three steps. We first bound $\mathcal{A}_{k}(y,n)$ and $-\partial_{y}^{2}\log\mathcal{A}_{k}(y,n)$. We then compare $\mathcal{A}_{k}(m+j,n)$ with $A_{k}(m+j,n)$ for $j=-1,0,1$. Finally, we apply (2.55) and (2.58) to prove (3.171).

Step 1: estimates for $\mathcal{A}_{k}(y,n)$. Since $n\geq 5000$, we have $0<\varepsilon=1/\sqrt{n-\tfrac{1}{24}}<1/66$ and $\sqrt{n}>70$. For every real $y$ with $|y|\leq 2\sqrt{n}+1$, we obtain

$$\displaystyle\frac{|y|}{\sqrt{n-\tfrac{1}{24}}}\leq\frac{2+1/\sqrt{n}}{\sqrt{1-1/(24n)}}\leq\frac{2+1/70}{\sqrt{1-1/(24\cdot 5000)}}<\frac{101}{50}.$$

Hence the assumptions of Proposition 3.7 hold with $m=|y|$.

For $0\leq y\leq 2\sqrt{n}+1$, (3.15) gives $\mathcal{A}_{k}(y,n)=P^{\prime}(n)I_{0}(y,n)$. Since $P^{\prime}(n)>0$ by (3.1), Proposition 3.7 implies

$$\displaystyle\mathcal{A}_{k}(y,n)>\frac{P^{\prime}(n)}{20}>0.$$

Using (3.15) for the first two derivatives, we also have

$$\displaystyle-\frac{\partial^{2}}{\partial y^{2}}\log\mathcal{A}_{k}(y,n) \displaystyle=\left(\frac{\partial_{y}\mathcal{A}_{k}(y,n)}{\mathcal{A}_{k}(y,n)}\right)^{2}-\frac{\partial_{y}^{2}\mathcal{A}_{k}(y,n)}{\mathcal{A}_{k}(y,n)}$$

$$\displaystyle=\frac{\pi^{2}}{6(n-\tfrac{1}{24})}\frac{I_{1}(y,n)^{2}-I_{0}(y,n)I_{2}(y,n)}{I_{0}(y,n)^{2}}$$

$$\displaystyle>\frac{\pi^{2}}{6(n-\tfrac{1}{24})}\frac{1/100000}{(2/5)^{2}}$$

$$\displaystyle>\frac{1}{10000n}.$$

The first inequality follows from Proposition 3.7.

By the evenness in (2.34), (3.173) and (3.174) also hold for negative $y$ satisfying $|y|\leq 2\sqrt{n}+1$. In particular, both estimates hold throughout $[m-1,m+1]$.

Step 2: comparison with $A_{k}(m+j,n)$. Since $n-\tfrac{1}{24}\geq 120$, (3.2) gives

$$\displaystyle P^{\prime}(n)>\frac{1}{20n^{3/2}}\exp\!\left(\pi\sqrt{\frac{2}{3}(n-\tfrac{1}{24})}\right).$$

For $j=-1,0,1$, we apply (2.39) at $m+j$. If $m+j<0$, the same estimate follows from the symmetry $A_{k}(-m,n)=A_{k}(m,n)$ and (2.34). Dividing (2.39) by the lower bound in (3.173), we obtain

$$\displaystyle\left|\frac{A_{k}(m+j,n)}{\mathcal{A}_{k}(m+j,n)}-1\right| \displaystyle=\frac{|A_{k}(m+j,n)-\mathcal{A}_{k}(m+j,n)|}{\mathcal{A}_{k}(m+j,n)}$$

$$\displaystyle<\frac{8}{\sqrt{n}\,P^{\prime}(n)}\exp\!\left(\pi\sqrt{\frac{n-\tfrac{1}{24}}{6}}\right)$$

$$\displaystyle<160n\exp\!\left(-\pi\sqrt{\frac{n-\tfrac{1}{24}}{6}}\right)$$

$$\displaystyle<160ne^{-\sqrt{n}},$$

where the second inequality uses (3.175). The last inequality follows from $\pi\sqrt{(n-\tfrac{1}{24})/6}>\sqrt{n}$ for $n\geq 5000$.

We next bound $160ne^{-\sqrt{n}}$ for $n\geq 5000$. For $x>0$, $\beta\geq 0$, and $\alpha>0$, we have

$$\displaystyle\frac{\mathrm{d}}{\mathrm{d}x}\log\bigl(x^{\beta}e^{-\alpha\sqrt{x}}\bigr)=\frac{2\beta-\alpha\sqrt{x}}{2x}<0\qquad\text{if }\sqrt{x}>\frac{2\beta}{\alpha}.$$

Taking $\beta=2$ and $\alpha=1$ shows that $x^{2}e^{-\sqrt{x}}$ decreases for $x\geq 5000$. Since $e^{\sqrt{5000}}>160\cdot 10^{10}\cdot 5000^{2}$, we obtain

$$\displaystyle 160n^{2}e^{-\sqrt{n}}\leq 160\cdot 5000^{2}e^{-\sqrt{5000}}<\frac{1}{10^{10}}.$$

Dividing by $n$ gives $160ne^{-\sqrt{n}}<1/(10^{10}n)$. By (3.176), we get

$$\displaystyle\left|\frac{A_{k}(m+j,n)}{\mathcal{A}_{k}(m+j,n)}-1\right|<\frac{1}{10^{10}n},\qquad j=-1,0,1.$$

Since $\mathcal{A}_{k}(m+j,n)>0$, it follows that

$$\displaystyle A_{k}(m+j,n)>\left(1-\frac{1}{10^{10}n}\right)\mathcal{A}_{k}(m+j,n)>0.$$

Step 3: the bound for $\Lambda_{k}(m,n)$. Apply (2.55) to $G(y)=\mathcal{A}_{k}(y,n)$ on $[m-1,m+1]$. By (3.174), we obtain

$$\displaystyle\log\frac{\mathcal{A}_{k}(m,n)^{2}}{\mathcal{A}_{k}(m-1,n)\mathcal{A}_{k}(m+1,n)} \displaystyle=-\int_{-1}^{1}(1-|t|)\left.\frac{\partial^{2}}{\partial y^{2}}\log\mathcal{A}_{k}(y,n)\right|_{y=m+t}\,\mathrm{d}t$$

$$\displaystyle>\frac{1}{10000n}\int_{-1}^{1}(1-|t|)\,\mathrm{d}t$$

$$\displaystyle=\frac{1}{10000n}.$$

Finally, apply (2.58) with $x_{j}=\mathcal{A}_{k}(m+j,n)$, $b_{j}=A_{k}(m+j,n)$, and $\eta=1/(10^{10}n)$. By (3.179), the relative bound required in Lemma 2.5 holds with $\eta=1/(10^{10}n)$. Together with (3.180), we get

$$\displaystyle\Lambda_{k}(m,n) \displaystyle\geq\log\frac{\mathcal{A}_{k}(m,n)^{2}}{\mathcal{A}_{k}(m-1,n)\mathcal{A}_{k}(m+1,n)}-\frac{4}{10^{10}n\left(1-\frac{1}{10^{10}n}\right)}$$

$$\displaystyle>\frac{1}{10000n}-\frac{8}{10^{10}n}$$

$$\displaystyle>\frac{1}{20000n},$$

where the second inequality uses $1/(10^{10}n)<1/2$. This completes the proof. ∎

## 4 The case $n\geq 5000$ and $2\sqrt{n}\leq m\leq n/2+1$

We retain a finite part of (2.2) and replace $p(s)$ by $P(s)$. We prove positivity and strict log-concavity of the resulting sum, control its difference from $A_{k}(m,n)$, and apply (2.55) and (2.58) to prove Theorem 1.3 for $n\geq 5000$ and $2\sqrt{n}\leq m\leq n/2+1$.

### 4.1 Bounds for partition sums

###### Lemma 4.1.

For $k\in\{1,2\}$ and nonnegative integers $n,y$, define $s_{j}=n-(k-\tfrac{1}{2})j^{2}-yj+j/2$ for $j\geq 1$. For every positive integer $\ell$, we have

$$\displaystyle\left|\sum_{j=\ell}^{\infty}(-1)^{j-1}\bigl(p(s_{j})-p(s_{j}-j)\bigr)\right|\leq\sum_{j=\ell}^{\infty}\bigl(p(s_{j})-p(s_{j}-j)\bigr)\leq p(s_{\ell}).$$

###### Proof.

Since $s_{j}-s_{j+1}=(2k-1)j+k-1+y\geq j$, monotonicity of $p(s)$ gives

$$\displaystyle 0\leq p(s_{j})-p(s_{j}-j)\leq p(s_{j})-p(s_{j+1}).$$

There is an integer $L\geq\ell$ such that $s_{j}<0$ for every $j>L$. Thus all terms with $j>L$ vanish, and summing (4.2) gives

$$\displaystyle\sum_{j=\ell}^{\infty}\bigl(p(s_{j})-p(s_{j}-j)\bigr)\leq\sum_{j=\ell}^{L}\bigl(p(s_{j})-p(s_{j+1})\bigr)=p(s_{\ell})-p(s_{L+1})=p(s_{\ell}).$$

The triangle inequality and the nonnegativity in (4.2) prove the remaining inequality. ∎

For $n\geq 5000$ and every integer $t\geq 0$, we also use

$$\displaystyle p(t)\leq\frac{6}{5n}\exp\!\left(\pi\sqrt{\frac{2}{3}\max(t,n/8)}\right).$$

Indeed, direct differentiation gives

$$\displaystyle\frac{\mathrm{d}}{\mathrm{d}u}\log\frac{\exp(\pi\sqrt{2u/3})}{u}=\frac{\pi\sqrt{2u/3}-2}{2u}>0\qquad\text{for }u\geq 23/24.$$

For $t\geq 1$, this monotonicity and (2.6) imply

$$\displaystyle p(t) \displaystyle\leq\frac{\exp\!\left(\pi\sqrt{\frac{2}{3}(\max(t,n/8)-\tfrac{1}{24})}\right)}{4\sqrt{3}(\max(t,n/8)-\tfrac{1}{24})}$$

$$\displaystyle\leq\frac{\exp\!\left(\pi\sqrt{\frac{2}{3}\max(t,n/8)}\right)}{4\sqrt{3}(n/8-\tfrac{1}{24})}$$

$$\displaystyle<\frac{6}{5n}\exp\!\left(\pi\sqrt{\frac{2}{3}\max(t,n/8)}\right),$$

where the last inequality follows from $\sqrt{3}>17/10$ and $n\geq 5000$. For $t=0$, the bound follows from $p(0)=p(1)=1$ and $n/8>1$.

### 4.2 Estimates for the first difference

###### Lemma 4.2.

Let $P(s)$ be defined by (2.4). For every real $s$ satisfying $s-\tfrac{1}{24}\geq 1250$, we have

$$\displaystyle\frac{\pi}{\sqrt{6(s-\tfrac{1}{24})}}-\frac{3}{2(s-\tfrac{1}{24})}\leq\frac{P^{\prime\prime}(s)}{P^{\prime}(s)}<\frac{257}{200\sqrt{s-\tfrac{1}{24}}}$$

and

$$\displaystyle-\frac{257}{400(s-\tfrac{1}{24})^{3/2}}<\frac{P^{\prime\prime\prime}(s)}{P^{\prime}(s)}-\frac{P^{\prime\prime}(s)^{2}}{P^{\prime}(s)^{2}}<-\frac{1}{2(s-\tfrac{1}{24})^{3/2}}.$$

###### Proof.

We first prove (4.4). For $s-\tfrac{1}{24}\geq 1250$, write $v=\sqrt{6}/(2\pi\sqrt{s-\tfrac{1}{24}})$. Then $0<v<1/90$, and (3.9) gives

$$\displaystyle\frac{P^{\prime\prime}(s)}{P^{\prime}(s)}=\frac{\pi}{\sqrt{6(s-\tfrac{1}{24})}}\frac{H_{1}(v)}{H_{0}(v)}.$$

For $0<v<1/90$, we have $H_{0}(v)>0$ and $H_{0}^{\prime}(v)<0$. Since

$$\displaystyle H_{1}(v) \displaystyle=(1-3v)H_{0}(v)-v^{2}H_{0}^{\prime}(v),$$

$$\displaystyle H_{1}(v)-H_{0}(v) \displaystyle=-3v(1-4v+5v^{2})<0,$$

it follows that $1-3v<H_{1}(v)/H_{0}(v)<1$. Substituting these bounds into (4.6), we obtain

$$\displaystyle\frac{P^{\prime\prime}(s)}{P^{\prime}(s)} \displaystyle\geq\frac{\pi}{\sqrt{6(s-\tfrac{1}{24})}}(1-3v)=\frac{\pi}{\sqrt{6(s-\tfrac{1}{24})}}-\frac{3}{2(s-\tfrac{1}{24})},$$

$$\displaystyle\frac{P^{\prime\prime}(s)}{P^{\prime}(s)} \displaystyle<\frac{\pi}{\sqrt{6(s-\tfrac{1}{24})}}<\frac{257}{200\sqrt{s-\tfrac{1}{24}}}.$$

This proves (4.4).

We now prove (4.5). By (3.9), we have

$$\displaystyle\frac{\mathrm{d}}{\mathrm{d}s}\frac{P^{\prime\prime}(s)}{P^{\prime}(s)}=\frac{P^{\prime\prime\prime}(s)}{P^{\prime}(s)}-\left(\frac{P^{\prime\prime}(s)}{P^{\prime}(s)}\right)^{2}=\frac{\pi^{2}}{6(s-\tfrac{1}{24})}\frac{H_{2}(v)H_{0}(v)-H_{1}(v)^{2}}{H_{0}(v)^{2}}.$$

A direct calculation gives

$$\displaystyle H_{2}(v)H_{0}(v)-H_{1}(v)^{2}=-v\bigl(1-12v+60v^{2}-150v^{3}+180v^{4}-90v^{5}\bigr).$$

For $0<v<1/90$, we have

$$\displaystyle 1-12v+60v^{2}-150v^{3}+180v^{4}-90v^{5}\geq 1-\frac{12}{90}-\frac{150}{90^{3}}-\frac{90}{90^{5}}>\frac{4}{5}.$$

Since $0<H_{0}(v)^{2}<1$, dividing the left side of (4.9) by $H_{0}(v)^{2}$ gives a value greater than $4/5$.

For the upper bound, subtracting $H_{0}(v)^{2}$ from the left side of (4.9), we obtain

$$\displaystyle v(-6+45v-132v^{2}+171v^{3}-90v^{4})<v\left(-6+\frac{45}{90}+\frac{171}{90^{3}}\right)<0.$$

Therefore,

$$\displaystyle\frac{4}{5}<\frac{1-12v+60v^{2}-150v^{3}+180v^{4}-90v^{5}}{H_{0}(v)^{2}}<1.$$

Combining (4.7), (4.8), and (4.10), we get

$$\displaystyle-\frac{\pi}{2\sqrt{6}(s-\tfrac{1}{24})^{3/2}}<\frac{\mathrm{d}}{\mathrm{d}s}\frac{P^{\prime\prime}(s)}{P^{\prime}(s)}<-\frac{4}{5}\frac{\pi}{2\sqrt{6}(s-\tfrac{1}{24})^{3/2}}.$$

Finally, $5/8<\pi/(2\sqrt{6})<257/400$ gives (4.5). This completes the proof. ∎

###### Lemma 4.3.

Define $\Delta(d)=P(d)-P(d-1)$ for real $d>25/24$. For $d\geq 1252$, we have

$$\displaystyle\Delta(d)>\frac{4}{25d^{3/2}}\exp\!\left(\pi\sqrt{\frac{2}{3}(d-\tfrac{25}{24})}\right),\qquad(\log\Delta)^{\prime\prime}(d)<-\frac{1}{3d^{3/2}}.$$

###### Proof.

By the fundamental theorem of calculus, we have

$$\displaystyle\Delta(d)=\int_{0}^{1}P^{\prime}(d-u)\,\mathrm{d}u.$$

For $0\leq u\leq 1$, we have

$$\displaystyle d-\tfrac{25}{24}\leq d-u-\tfrac{1}{24}<d,\qquad 0<\frac{\sqrt{6}}{2\pi\sqrt{d-u-\tfrac{1}{24}}}<\frac{1}{90}.$$

Since $H_{0}(v)$ decreases for $0\leq v\leq 1/90$ and $\pi H_{0}(1/90)/(12\sqrt{2})>4/25$, we obtain

$$\displaystyle P^{\prime}(d-u)>\frac{4}{25d^{3/2}}\exp\!\left(\pi\sqrt{\frac{2}{3}(d-\tfrac{25}{24})}\right).$$

Integration proves the first inequality in (4.11).

Differentiating the integral twice gives

$$\displaystyle\Delta^{\prime}(d) \displaystyle=\int_{0}^{1}P^{\prime\prime}(d-u)\,\mathrm{d}u,\qquad\Delta^{\prime\prime}(d)=\int_{0}^{1}P^{\prime\prime\prime}(d-u)\,\mathrm{d}u.$$

By (4.7) and (4.13), we obtain

$$\displaystyle(\log\Delta)^{\prime\prime}(d) \displaystyle=\frac{1}{\Delta(d)}\int_{0}^{1}P^{\prime}(d-u)\left(\frac{P^{\prime\prime\prime}(d-u)}{P^{\prime}(d-u)}-\frac{P^{\prime\prime}(d-u)^{2}}{P^{\prime}(d-u)^{2}}\right)\,\mathrm{d}u$$

$$\displaystyle\quad+\frac{1}{\Delta(d)}\int_{0}^{1}P^{\prime}(d-u)\left(\frac{P^{\prime\prime}(d-u)}{P^{\prime}(d-u)}-\frac{\Delta^{\prime}(d)}{\Delta(d)}\right)^{2}\,\mathrm{d}u.$$

We first estimate the first integral in (4.14). For $0\leq u\leq 1$, (4.5) gives

$$\displaystyle\frac{P^{\prime\prime\prime}(d-u)}{P^{\prime}(d-u)}-\left(\frac{P^{\prime\prime}(d-u)}{P^{\prime}(d-u)}\right)^{2}<-\frac{1}{2(d-u-\tfrac{1}{24})^{3/2}}<-\frac{1}{2d^{3/2}}.$$

Since $P^{\prime}(d-u)>0$ and $\int_{0}^{1}P^{\prime}(d-u)\,\mathrm{d}u=\Delta(d)$, the first integral is less than $-1/(2d^{3/2})$.

We now estimate the second integral in (4.14). By (4.13), we have

$$\displaystyle\frac{\Delta^{\prime}(d)}{\Delta(d)}=\frac{1}{\Delta(d)}\int_{0}^{1}P^{\prime}(d-u)\frac{P^{\prime\prime}(d-u)}{P^{\prime}(d-u)}\,\mathrm{d}u.$$

For $0\leq u\leq 1$, we have $P^{\prime}(d-u)/\Delta(d)>0$, and $\int_{0}^{1}\frac{P^{\prime}(d-u)}{\Delta(d)}\,\mathrm{d}u=1.$ Also, (4.5) shows that $P^{\prime\prime}(s)/P^{\prime}(s)$ decreases with $s$. Consequently, both $P^{\prime\prime}(d-u)/P^{\prime}(d-u)$ and $\Delta^{\prime}(d)/\Delta(d)$ lie between $P^{\prime\prime}(d)/P^{\prime}(d)$ and $P^{\prime\prime}(d-1)/P^{\prime}(d-1)$.

By (4.5), the difference between these two bounds satisfies

$$\displaystyle 0<\frac{P^{\prime\prime}(d-1)}{P^{\prime}(d-1)}-\frac{P^{\prime\prime}(d)}{P^{\prime}(d)} \displaystyle=-\int_{d-1}^{d}\frac{\mathrm{d}}{\mathrm{d}s}\frac{P^{\prime\prime}(s)}{P^{\prime}(s)}\,\mathrm{d}s<\frac{257}{400(d-\tfrac{25}{24})^{3/2}}<\frac{1}{(d-2)^{3/2}}.$$

Thus, for $0\leq u\leq 1$, we obtain

$$\displaystyle\left|\frac{P^{\prime\prime}(d-u)}{P^{\prime}(d-u)}-\frac{\Delta^{\prime}(d)}{\Delta(d)}\right|<\frac{1}{(d-2)^{3/2}}.$$

It follows that

$$\displaystyle\frac{1}{\Delta(d)}\int_{0}^{1}P^{\prime}(d-u)\left(\frac{P^{\prime\prime}(d-u)}{P^{\prime}(d-u)}-\frac{\Delta^{\prime}(d)}{\Delta(d)}\right)^{2}\mathrm{d}u<\frac{1}{(d-2)^{3}}.$$

Combining the bounds for the two integrals in (4.14), we obtain

$$\displaystyle(\log\Delta)^{\prime\prime}(d)<-\frac{1}{2d^{3/2}}+\frac{1}{(d-2)^{3}}\leq-\frac{1}{2d^{3/2}}+\frac{8}{d^{3}}<-\frac{1}{3d^{3/2}},$$

where the last two inequalities use $d-2\geq d/2$ and $d^{3/2}>48$, respectively. Both follow from $d\geq 1252$. This proves the second inequality in (4.11). ∎

###### Lemma 4.4.

For $n\geq 5000$ and real $s$ satisfying $n/4\leq s-\tfrac{1}{24}\leq n$, we have

$$\displaystyle\frac{\mathrm{d}}{\mathrm{d}s}\log\frac{P^{\prime}(s)}{s-\tfrac{1}{24}}=\frac{P^{\prime\prime}(s)}{P^{\prime}(s)}-\frac{1}{s-\tfrac{1}{24}}>\frac{31}{25\sqrt{n}}.$$

###### Proof.

By (4.4), we have

$$\displaystyle\frac{P^{\prime\prime}(s)}{P^{\prime}(s)}-\frac{1}{s-\tfrac{1}{24}}\geq\frac{\pi}{\sqrt{6(s-\tfrac{1}{24})}}-\frac{5}{2(s-\tfrac{1}{24})}.$$

The last expression decreases as $s-\tfrac{1}{24}$ increases for $s-\tfrac{1}{24}\geq 1250$. Since $s-\tfrac{1}{24}\leq n$, we obtain

$$\displaystyle\frac{P^{\prime\prime}(s)}{P^{\prime}(s)}-\frac{1}{s-\tfrac{1}{24}}\geq\frac{1}{\sqrt{n}}\left(\frac{\pi}{\sqrt{6}}-\frac{5}{2\sqrt{n}}\right)>\frac{1}{\sqrt{n}}\left(\frac{314}{245}-\frac{1}{28}\right)=\frac{1221}{980\sqrt{n}}>\frac{31}{25\sqrt{n}}.$$

This completes the proof. ∎

### 4.3 Proof of Theorem 1.3 for $2\sqrt{n}\leq m\leq n/2+1$

###### Theorem 4.5.

Fix $k\in\{1,2\}$ and an integer $n\geq 5000$. For every integer $m$ with $2\sqrt{n}\leq m\leq n/2+1$, we have $A_{k}(m+j,n)>0$ for $j=-1,0,1$, and

$$\displaystyle\Lambda_{k}(m,n)=\log\frac{A_{k}(m,n)^{2}}{A_{k}(m-1,n)A_{k}(m+1,n)}>\frac{1}{48n^{3/2}}.$$

###### Proof.

We construct a positive, strictly log-concave finite sum on $[m-1,m+1]$, compare its values at $m+j$ with $A_{k}(m+j,n)$ for $j=-1,0,1$, and apply (2.55) and (2.58) to prove (4.18).

Step 1: a fixed finite sum. For real $y$, define

$$\displaystyle s_{j}(y)=n-\left(k-\tfrac{1}{2}\right)j^{2}-yj+\frac{j}{2},\qquad j\geq 1.$$

Let $L$ be the largest positive integer satisfying

$$\displaystyle s_{L}(m)\geq\frac{n}{4}+\sqrt{n}.$$

Such an integer exists because $s_{1}(m)\geq n/2-2>n/4+\sqrt{n}$, whereas $s_{j}(m)$ is negative for all sufficiently large $j$. Moreover, $s_{L}(m)\leq n-L^{2}/2-(2\sqrt{n}-\tfrac{1}{2})L$. If $L\geq 3\sqrt{n}/8$, this would give

$$\displaystyle s_{L}(m)\leq\frac{23n}{128}+\frac{3\sqrt{n}}{16}<\frac{n}{4}+\sqrt{n},$$

contrary to (4.20). Since $\sqrt{n}>8$, we therefore have

$$\displaystyle 1\leq L<\frac{3\sqrt{n}}{8},\qquad L+1<\frac{\sqrt{n}}{2}.$$

For $y\in[m-1,m+1]$, define

$$\displaystyle S(y)=\sum_{j=1}^{L}(-1)^{j-1}\bigl(P(s_{j}(y))-P(s_{j}(y)-j)\bigr).$$

For $1\leq j\leq L$ and $0\leq u\leq j$, we have

$$\displaystyle s_{j}(y)-u-\frac{1}{24}\geq s_{L}(m)-2L-\frac{1}{24}>\frac{n}{4}+\frac{\sqrt{n}}{4}-\frac{1}{24}>\frac{n}{4}\geq 1250.$$

Thus $S(y)$ and the retained terms have continuous derivatives of every order on $[m-1,m+1]$.

Step 2: proving $T^{\prime\prime}(y)\leq 0$ by pairing consecutive terms. Throughout this step, $m-1\leq y\leq m+1$. By (4.19), we have $s_{1}(y)=n-y-k+1$ and $n/2-3\leq s_{1}(y)<n$. For $1\leq j\leq L$ and $0\leq u\leq j$, (4.23) and $s_{j}(y)\leq s_{1}(y)<n$ give

$$\displaystyle\frac{n}{4}<s_{j}(y)-u-\tfrac{1}{24}<n.$$

For $2\leq j\leq L$, define

$$\displaystyle r_{j}(y) \displaystyle=\frac{P(s_{j}(y))-P(s_{j}(y)-j)}{\Delta(s_{1}(y))}=\frac{1}{\Delta(s_{1}(y))}\int_{0}^{j}P^{\prime}(s_{j}(y)-u)\,\mathrm{d}u,$$

and

$$\displaystyle T(y) \displaystyle=\sum_{j=2}^{L}(-1)^{j-1}r_{j}(y).$$

Then $S(y)=\Delta(s_{1}(y))(1+T(y))$. We prove that $r_{j}^{\prime\prime}(y)$ is positive and decreases with $j$; pairing consecutive terms will then give $T^{\prime\prime}(y)\leq 0$.

###### Claim 4.1.

For $2\leq j\leq L$, we have

$$\displaystyle\frac{29(j-1)^{2}}{20}<\frac{\Delta(s_{1}(y))r_{j}^{\prime\prime}(y)}{\displaystyle\int_{0}^{j}\frac{P^{\prime}(s_{j}(y)-u)}{s_{j}(y)-u-\tfrac{1}{24}}\,\mathrm{d}u}<\frac{(257j-123)^{2}+520}{40000}.$$

In particular, $r_{j}^{\prime\prime}(y)>0$.

###### Proof.

For $s-\tfrac{1}{24}\geq 1250$, (4.4) implies

$$\displaystyle\frac{247}{200\sqrt{s-\tfrac{1}{24}}}<\frac{P^{\prime\prime}(s)}{P^{\prime}(s)}<\frac{257}{200\sqrt{s-\tfrac{1}{24}}},$$

since $\pi/\sqrt{6}-3/(2\sqrt{1250})>247/200$. For $2\leq j\leq L$ and $0\leq u\leq j$, (4.19) gives $s_{1}(y)-s_{j}(y)\geq y+1>2$. Thus, for $0\leq v\leq 1$, we have $s_{j}(y)-u<s_{1}(y)-2<s_{1}(y)-v$. Since $P^{\prime\prime}(s)/P^{\prime}(s)$ decreases by (4.5),

$$\displaystyle\frac{P^{\prime\prime}(s_{1}(y)-v)}{P^{\prime}(s_{1}(y)-v)}\leq\frac{P^{\prime\prime}(s_{j}(y)-u)}{P^{\prime}(s_{j}(y)-u)}.$$

Also, (4.28) and $s_{1}(y)-v-\tfrac{1}{24}<n$ give

$$\displaystyle\frac{P^{\prime\prime}(s_{1}(y)-v)}{P^{\prime}(s_{1}(y)-v)}>\frac{247}{200\sqrt{s_{1}(y)-v-\tfrac{1}{24}}}>\frac{247}{200\sqrt{n}}.$$

Multiplying these inequalities by $P^{\prime}(s_{1}(y)-v)>0$ and integrating from $v=0$ to $v=1$, using $\Delta(s_{1}(y))=P(s_{1}(y))-P(s_{1}(y)-1)$ and (4.13), we obtain

$$\displaystyle\frac{247}{200\sqrt{n}}\Delta(s_{1}(y)) \displaystyle=\frac{247}{200\sqrt{n}}\int_{0}^{1}P^{\prime}(s_{1}(y)-v)\,\mathrm{d}v$$

$$\displaystyle<\int_{0}^{1}P^{\prime\prime}(s_{1}(y)-v)\,\mathrm{d}v$$

$$\displaystyle\leq\frac{P^{\prime\prime}(s_{j}(y)-u)}{P^{\prime}(s_{j}(y)-u)}\int_{0}^{1}P^{\prime}(s_{1}(y)-v)\,\mathrm{d}v$$

$$\displaystyle=\frac{P^{\prime\prime}(s_{j}(y)-u)}{P^{\prime}(s_{j}(y)-u)}\Delta(s_{1}(y)).$$

Dividing by $\Delta(s_{1}(y))>0$ and using $\int_{0}^{1}P^{\prime\prime}(s_{1}(y)-v)\,\mathrm{d}v=\Delta^{\prime}(s_{1}(y))$, we obtain

$$\displaystyle\frac{247}{200\sqrt{n}}<\frac{\Delta^{\prime}(s_{1}(y))}{\Delta(s_{1}(y))}\leq\frac{P^{\prime\prime}(s_{j}(y)-u)}{P^{\prime}(s_{j}(y)-u)}.$$

By (4.24), we have $\sqrt{s_{j}(y)-u-\tfrac{1}{24}}>\sqrt{n}/2$. Then

$$\displaystyle\frac{\Delta^{\prime}(s_{1}(y))}{\Delta(s_{1}(y))}\sqrt{s_{j}(y)-u-\tfrac{1}{24}}>\frac{247}{200\sqrt{n}}\frac{\sqrt{n}}{2}=\frac{247}{400}>\frac{123}{200}.$$

By (4.11), we have $-(\log\Delta)^{\prime\prime}(s_{1}(y))>0$. Since the second integral in (4.14) is nonnegative, (4.5) implies that $-(\log\Delta)^{\prime\prime}(s_{1}(y))<257/(400(s_{1}(y)-2)^{3/2})$. Since $s_{j}(y)-u<s_{1}(y)-2$ and $s_{1}(y)\geq 2497$, we obtain

$$\displaystyle 0<-(\log\Delta)^{\prime\prime}(s_{1}(y))\bigl(s_{j}(y)-u-\tfrac{1}{24}\bigr)<\frac{257}{400\sqrt{2495}}<\frac{13}{1000}.$$

Since $s_{j}^{\prime}(y)=-j$ and $s_{1}^{\prime}(y)=-1$, the product and chain rules give

$$\displaystyle r_{j}^{\prime}(y) \displaystyle=-\frac{j}{\Delta(s_{1}(y))}\int_{0}^{j}P^{\prime\prime}(s_{j}(y)-u)\,\mathrm{d}u+\frac{\Delta^{\prime}(s_{1}(y))}{\Delta(s_{1}(y))^{2}}\int_{0}^{j}P^{\prime}(s_{j}(y)-u)\,\mathrm{d}u$$

$$\displaystyle=\frac{1}{\Delta(s_{1}(y))}\int_{0}^{j}P^{\prime}(s_{j}(y)-u)\left(\frac{\Delta^{\prime}(s_{1}(y))}{\Delta(s_{1}(y))}-j\frac{P^{\prime\prime}(s_{j}(y)-u)}{P^{\prime}(s_{j}(y)-u)}\right)\,\mathrm{d}u.$$

By (4.32), we get

$$\displaystyle r_{j}^{\prime\prime}(y)={} \displaystyle\frac{1}{\Delta(s_{1}(y))}\int_{0}^{j}P^{\prime}(s_{j}(y)-u)\Biggl(\left(j\frac{P^{\prime\prime}(s_{j}(y)-u)}{P^{\prime}(s_{j}(y)-u)}-\frac{\Delta^{\prime}(s_{1}(y))}{\Delta(s_{1}(y))}\right)^{2}$$

$$\displaystyle\quad+j^{2}\left(\frac{P^{\prime\prime\prime}(s_{j}(y)-u)}{P^{\prime}(s_{j}(y)-u)}-\frac{P^{\prime\prime}(s_{j}(y)-u)^{2}}{P^{\prime}(s_{j}(y)-u)^{2}}\right)-(\log\Delta)^{\prime\prime}(s_{1}(y))\Biggr)\,\mathrm{d}u.$$

Here we used $\frac{\mathrm{d}}{\mathrm{d}y}(\Delta^{\prime}(s_{1}(y))/\Delta(s_{1}(y)))=-(\log\Delta)^{\prime\prime}(s_{1}(y))$, which follows from $s_{1}^{\prime}(y)=-1$.

By (4.29), we have

$$\displaystyle j\frac{P^{\prime\prime}(s_{j}(y)-u)}{P^{\prime}(s_{j}(y)-u)}-\frac{\Delta^{\prime}(s_{1}(y))}{\Delta(s_{1}(y))}\geq(j-1)\frac{P^{\prime\prime}(s_{j}(y)-u)}{P^{\prime}(s_{j}(y)-u)}>0.$$

Thus (4.28) and (4.30) give

$$\displaystyle\frac{(247/200)^{2}(j-1)^{2}}{s_{j}(y)-u-\tfrac{1}{24}} \displaystyle<\left(j\frac{P^{\prime\prime}(s_{j}(y)-u)}{P^{\prime}(s_{j}(y)-u)}-\frac{\Delta^{\prime}(s_{1}(y))}{\Delta(s_{1}(y))}\right)^{2}<\frac{(257j-123)^{2}}{40000(s_{j}(y)-u-\tfrac{1}{24})}.$$

Moreover, by (4.5), we obtain

$$\displaystyle j^{2}\left(\frac{P^{\prime\prime\prime}(s_{j}(y)-u)}{P^{\prime}(s_{j}(y)-u)}-\frac{P^{\prime\prime}(s_{j}(y)-u)^{2}}{P^{\prime}(s_{j}(y)-u)^{2}}\right)<0.$$

By (4.5), it is greater than $-257(j-1)^{2}/(3500(s_{j}(y)-u-\tfrac{1}{24}))$, because $j^{2}\leq 4(j-1)^{2}$ and $\sqrt{s_{j}(y)-u-\tfrac{1}{24}}>35$. Finally, (4.31) bounds the last term. Using

$$\displaystyle\left(\frac{247}{200}\right)^{2}-\frac{257}{3500}>\frac{29}{20},\qquad\frac{13}{1000}=\frac{520}{40000},$$

we integrate the resulting bounds in (4.33) to obtain (4.27). Its denominator is positive by (3.1), so $r_{j}^{\prime\prime}(y)>0$. ∎

###### Claim 4.2.

For $2\leq j<L$, we have $r_{j+1}^{\prime\prime}(y)<r_{j}^{\prime\prime}(y)$.

###### Proof.

By (4.19), we get

$$\displaystyle s_{j}(y)-j-s_{j+1}(y)=y+(k-1)(2j+1)\geq y.$$

By (4.17), we have $P^{\prime}(s)/(s-\tfrac{1}{24})$ increases. For $2\leq j<L$, the monotonicity in (4.17) gives

$$\displaystyle\int_{0}^{j}\frac{P^{\prime}(s_{j}(y)-u)}{s_{j}(y)-u-\tfrac{1}{24}}\,\mathrm{d}u \displaystyle\geq j\frac{P^{\prime}(s_{j}(y)-j)}{s_{j}(y)-j-\tfrac{1}{24}},$$

$$\displaystyle\int_{0}^{j+1}\frac{P^{\prime}(s_{j+1}(y)-u)}{s_{j+1}(y)-u-\tfrac{1}{24}}\,\mathrm{d}u \displaystyle\leq(j+1)\frac{P^{\prime}(s_{j+1}(y))}{s_{j+1}(y)-\tfrac{1}{24}}.$$

Integrating both sides of (4.17) from $s_{j+1}(y)$ to $s_{j}(y)-j$ and using (4.34), we obtain

$$\displaystyle\log\frac{P^{\prime}(s_{j}(y)-j)/(s_{j}(y)-j-\tfrac{1}{24})}{P^{\prime}(s_{j+1}(y))/(s_{j+1}(y)-\tfrac{1}{24})}>\frac{31(s_{j}(y)-j-s_{j+1}(y))}{25\sqrt{n}}\geq\frac{31y}{25\sqrt{n}}.$$

Therefore,

$$\displaystyle\frac{P^{\prime}(s_{j+1}(y))/(s_{j+1}(y)-\tfrac{1}{24})}{P^{\prime}(s_{j}(y)-j)/(s_{j}(y)-j-\tfrac{1}{24})}<\exp\!\left(-\frac{31y}{25\sqrt{n}}\right).$$

Dividing the upper bound for $r_{j+1}^{\prime\prime}(y)$ by the lower bound for $r_{j}^{\prime\prime}(y)$ in (4.27) therefore gives

$$\displaystyle\frac{r_{j+1}^{\prime\prime}(y)}{r_{j}^{\prime\prime}(y)}<\frac{(j+1)((257j+134)^{2}+520)}{58000j(j-1)^{2}}\exp\!\left(-\frac{31y}{25\sqrt{n}}\right).$$

For $j\geq 2$, we have $(j+1)/j\leq 3/2$ and $(257j+134)/(j-1)=257+391/(j-1)\leq 648$. Thus the fraction on the right of (4.35) is at most $3(648^{2}+520)/116000$. Also, $y\geq 2\sqrt{n}-1$ and $\sqrt{n}>70$ give

$$\displaystyle\frac{31y}{25\sqrt{n}}>\frac{4309}{1750}>\frac{49}{20},\qquad e^{49/20}>\frac{80}{7}.$$

Substituting into (4.35), we get

$$\displaystyle\frac{r_{j+1}^{\prime\prime}(y)}{r_{j}^{\prime\prime}(y)}<\frac{3(648^{2}+520)}{116000}\frac{7}{80}<1.$$

This proves the claim. ∎

For $m-1\leq y\leq m+1$, we have $T^{\prime\prime}(y)=0$ if $L=1$. For $L\geq 2$, Claim 4.2 gives $-r_{2\ell}^{\prime\prime}(y)+r_{2\ell+1}^{\prime\prime}(y)<0$ for every positive integer $\ell$ with $2\ell+1\leq L$. If $L$ is even, the additional term $-r_{L}^{\prime\prime}(y)$ is negative by Claim 4.1. Therefore,

$$\displaystyle T^{\prime\prime}(y)\leq 0.$$

Step 3: positivity and strict log-concavity of $S(y)$. For $2\leq j\leq L$ and $s_{j}(y)-j\leq s\leq s_{1}(y)$, (4.24) and (4.17) give $P^{\prime\prime}(s)/P^{\prime}(s)>31/(25\sqrt{n})>0$. Thus $P^{\prime}(s)$ increases with $s$ on this interval.

By (4.25) and (4.12), we obtain

$$\displaystyle 0<r_{j}(y)=\frac{\int_{0}^{j}P^{\prime}(s_{j}(y)-u)\,\mathrm{d}u}{\int_{0}^{1}P^{\prime}(s_{1}(y)-v)\,\mathrm{d}v}\leq\frac{jP^{\prime}(s_{j}(y))}{P^{\prime}(s_{1}(y)-1)}\leq j\exp\!\left(-\frac{31((j-1)y-1)}{25\sqrt{n}}\right).$$

The last inequality in (4.38) follows by integrating $P^{\prime\prime}(s)/P^{\prime}(s)>31/(25\sqrt{n})$ from $s_{j}(y)$ to $s_{1}(y)-1$, since $s_{1}(y)-1-s_{j}(y)\geq(j-1)y-1$. Using (4.38), (4.36), and $\exp(31/(25\sqrt{n}))<25/24$, we obtain

$$\displaystyle|T(y)| \displaystyle=\left|\sum_{j=2}^{L}(-1)^{j-1}r_{j}(y)\right|\leq\sum_{j=2}^{L}r_{j}(y)<\frac{25}{24}\sum_{j=2}^{\infty}j\left(\frac{7}{80}\right)^{j-1}=\frac{8925}{42632}<\frac{1}{4}.$$

Since $31/(25\sqrt{n})<1/25$ and $e^{x}\leq(1-x)^{-1}$ for $0\leq x<1$, we have

$$\displaystyle\exp\!\left(\frac{31}{25\sqrt{n}}\right)\leq\frac{1}{1-31/(25\sqrt{n})}<\frac{25}{24}.$$

The estimate $|T(y)|<1/4$ and the positivity of $\Delta(s_{1}(y))$ give

$$\displaystyle S(y)=\Delta(s_{1}(y))(1+T(y))>\frac{3}{4}\Delta(s_{1}(y))>0.$$

Next, since $s_{1}^{\prime}(y)=-1$ and $s_{1}^{\prime\prime}(y)=0$, differentiating $\log S(y)$ twice gives

$$\displaystyle(\log S)^{\prime\prime}(y) \displaystyle=(\log\Delta)^{\prime\prime}(s_{1}(y))+\frac{T^{\prime\prime}(y)}{1+T(y)}-\frac{T^{\prime}(y)^{2}}{(1+T(y))^{2}}<-\frac{1}{3s_{1}(y)^{3/2}}\leq-\frac{1}{3n^{3/2}}.$$

Here the first inequality follows from (4.11), (4.37), and $1+T(y)>0$; the second uses $s_{1}(y)<n$.

Finally, substitute the first bound in (4.11) into (4.40). Since $s_{1}(y)-25/24>s_{1}(y)-2$, we obtain

$$\displaystyle S(y)>\frac{3}{25s_{1}(y)^{3/2}}\exp\!\left(\pi\sqrt{\frac{2}{3}(s_{1}(y)-2)}\right).$$

Step 4: comparison with the integer coefficients.

Now let $y\in\{m-1,m,m+1\}$. By (2.2) and (4.22), we estimate $A_{k}(y,n)-S(y)$ by bounding the terms with $j\geq L+1$ and the differences $p(s)-P(s)$ at $s=s_{j}(y)$ and $s=s_{j}(y)-j$ for $1\leq j\leq L$.

If $s_{L+1}(y)<0$, all terms with $j\geq L+1$ vanish. Otherwise, Lemma 4.1 gives

$$\displaystyle\left|\sum_{j=L+1}^{\infty}(-1)^{j-1}\bigl(p(s_{j}(y))-p(s_{j}(y)-j)\bigr)\right|\leq p(s_{L+1}(y)).$$

By maximality of $L$ in (4.20), $s_{L+1}(m)<n/4+\sqrt{n}$. Since $|y-m|\leq 1$, (4.21) gives

$$\displaystyle s_{L+1}(y)=s_{L+1}(m)-(L+1)(y-m)\leq s_{L+1}(m)+L+1<\frac{n}{4}+\frac{3}{2}\sqrt{n}<\frac{3n}{10}.$$

Since $s_{1}(y)-2\geq n/2-5>49n/100$, we have

$$\displaystyle\sqrt{s_{1}(y)-2}>\frac{7}{10}\sqrt{n}.$$

Also, (4.44) gives $\max(s_{L+1}(y),n/8)<3n/10$. Consequently,

$$\displaystyle\sqrt{\max(s_{L+1}(y),n/8)}<\sqrt{\frac{3n}{10}}<\frac{11}{20}\sqrt{n}.$$

We now divide the upper bound for $p(s_{L+1}(y))$ in (4.3) by the lower bound for $S(y)$ in (4.42), obtaining

$$\displaystyle\frac{p(s_{L+1}(y))}{S(y)} \displaystyle<\frac{10s_{1}(y)^{3/2}}{n}\exp\!\left(-\pi\sqrt{\frac{2}{3}}\left(\sqrt{s_{1}(y)-2}-\sqrt{\max(s_{L+1}(y),n/8)}\right)\right)$$

$$\displaystyle<10\sqrt{n}\,e^{-3\sqrt{n}/8}.$$

For the last inequality, (4.45) and (4.46) give a difference greater than $(7/10-11/20)\sqrt{n}=3\sqrt{n}/20$. We also used $s_{1}(y)<n$ and $\pi\sqrt{2/3}>5/2$.

For $1\leq j\leq L$ and $s\in\{s_{j}(y),s_{j}(y)-j\}$, (4.23) gives $s-\tfrac{1}{24}>n/4$ and $s\leq s_{1}(y)$. By (2.5), we have

$$\displaystyle|p(s)-P(s)|\leq\frac{\exp\!\left(\pi\sqrt{(s-\tfrac{1}{24})/6}\right)}{8(s-\tfrac{1}{24})}<\frac{1}{2n}\exp\!\left(\pi\sqrt{s_{1}(y)/6}\right).$$

Since each index $j$ gives two differences, there are $2L<3\sqrt{n}/4$ differences in total. By (4.48) and the lower bound for $S(y)$ in (4.42), we obtain

$$\displaystyle\frac{1}{S(y)}\sum_{j=1}^{L}\Bigl(|p(s_{j}(y))-P(s_{j}(y))|+|p(s_{j}(y)-j)-P(s_{j}(y)-j)|\Bigr)$$

$$\displaystyle\quad<\frac{25s_{1}(y)^{3/2}}{8\sqrt{n}}\exp\!\left(-\pi\sqrt{\frac{2}{3}}\left(\sqrt{s_{1}(y)-2}-\frac{\sqrt{s_{1}(y)}}{2}\right)\right)$$

$$\displaystyle\quad<4ne^{-\sqrt{n}/2}.$$

For the last inequality, (4.45) and $s_{1}(y)<n$ give $\sqrt{s_{1}(y)-2}-\sqrt{s_{1}(y)}/2>\sqrt{n}/5$. Since $\pi\sqrt{2/3}>5/2$ and $25/8<4$, the stated bound follows.

By (3.178), we get $\sqrt{n}\,e^{-\sqrt{n}/8}$ decreases for $n\geq 5000$. Since $e^{3}>20$, we have

$$\displaystyle 4\sqrt{n}\,e^{-\sqrt{n}/8}\leq 4\sqrt{5000}\,e^{-\sqrt{5000}/8}<1.$$

Also, by (3.178), $n^{2}e^{-3\sqrt{n}/8}$ decreases for $n\geq 5000$. It follows that

$$\displaystyle 176n^{2}e^{-3\sqrt{n}/8} \displaystyle\leq 176\cdot 5000^{2}e^{-3\sqrt{5000}/8}<1.$$

By (4.47) and (4.49), the triangle inequality gives

$$\displaystyle\left|\frac{A_{k}(y,n)}{S(y)}-1\right|<10\sqrt{n}\,e^{-3\sqrt{n}/8}+4ne^{-\sqrt{n}/2}<11\sqrt{n}\,e^{-3\sqrt{n}/8}<\frac{1}{16n^{3/2}}.$$

The second inequality uses (4.50), and the last uses (4.51).

Step 5: strict log-concavity of $A_{k}(m,n)$. By (4.40), we have $S(y)>0$ for $m-1\leq y\leq m+1$. The finite sum in (4.22) has continuous first and second derivatives on this interval. Since $\int_{-1}^{1}(1-|t|)\,\mathrm{d}t=1$, (2.55) and (4.41) give

$$\displaystyle\log\frac{S(m)^{2}}{S(m-1)S(m+1)} \displaystyle=-\int_{-1}^{1}(1-|t|)(\log S)^{\prime\prime}(m+t)\,\mathrm{d}t>\frac{1}{3n^{3/2}}.$$

For $j=-1,0,1$, take $x_{j}=S(m+j)$, $b_{j}=A_{k}(m+j,n)$, and $\eta=1/(16n^{3/2})$ in Lemma 2.5. By (4.40) and (4.52), we have

$$\displaystyle x_{j}>0,\qquad\left|\frac{b_{j}}{x_{j}}-1\right|<\eta,\qquad 0<\eta<\frac{1}{5}.$$

Therefore Lemma 2.5 applies and gives $A_{k}(m+j,n)>0$ for $j=-1,0,1$.

Since $\eta<1/5$, we have $4\eta/(1-\eta)<5\eta$. By (2.58) and (4.53), we obtain

$$\displaystyle\Lambda_{k}(m,n)\geq\log\frac{S(m)^{2}}{S(m-1)S(m+1)}-\frac{4\eta}{1-\eta}>\frac{1}{3n^{3/2}}-\frac{5}{16n^{3/2}}=\frac{1}{48n^{3/2}}.$$

This completes the proof. ∎

## 5 Proof of the main theorem

We combine the estimates in Sections 3 and 4, and Zhou’s inequality (1.3) to prove Theorem 1.3.

###### Proof of Theorem 1.3.

Fix $k\in\{1,2\}$ and integers $n\geq 72$ and $m$ satisfying $|m|\leq n-k-71$. By (1.2) and (2.2), we have $A_{k}(-m,n)=A_{k}(m,n)$. Hence it suffices to consider $0\leq m\leq n-k-71$.

For $72\leq n<5000$, direct computation with Mathematica verifies (1.4) for $k=1,2$ and every integer $0\leq m\leq n-k-71$. We now assume $n\geq 5000$.

For $0\leq m\leq 2\sqrt{n}$, by Theorem 3.8, we have $A_{k}(m-1,n),A_{k}(m,n),A_{k}(m+1,n)>0$ and

$$\displaystyle\Lambda_{k}(m,n)=\log\frac{A_{k}(m,n)^{2}}{A_{k}(m-1,n)A_{k}(m+1,n)}>\frac{1}{20000n}>0.$$

For $2\sqrt{n}<m\leq n/2+1$, by Theorem 4.5, we also have $A_{k}(m-1,n),A_{k}(m,n),A_{k}(m+1,n)>0$ and

$$\displaystyle\Lambda_{k}(m,n)=\log\frac{A_{k}(m,n)^{2}}{A_{k}(m-1,n)A_{k}(m+1,n)}>\frac{1}{48n^{3/2}}>0.$$

Thus for every $n\geq 5000,$ we have established strict log-concavity of $A_{k}(m,n)$ for $k=1,2$ and $0\leq m\leq n/2+1.$ Zhou [16, Proposition 1.6] proved that strict log-concavity of $A_{k}(m,n)$ for $k=1,2$ and $n/2+1\leq m\leq n-k-71.$ This completes the proof. ∎
