---
url: https://arxiv.org/abs/2611.02398v1
published: 2026-11-02T02:15:46+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# A Global Generic Locus for Elementary Abelian p-covers of P^1 with two Ramification Points

In this paper, we study elementary abelian $p$-covers of $\mathbb{P}^{1}$ totally ramified at exactly two points and unramified elsewhere. Such covers are isomorphic to the rank-$\ell$ Artin–Schreier curves

$$X_{f,\ell}:y^{p^{\ell}}-y=f(x),$$

where $f\in\overline{\mathbb{F}}_{p}[x^{\pm 1}]$ has a pole of order $d_{1}>0$ at $0$ and order $d_{2}>0$ at $\infty$. After fixing $d_{1}$ and $d_{2}$, the cover $X_{f,\ell}$ is generic if its Newton polygon is minimal as $f$ varies over all Laurent polynomials with pole orders $d_{1}$ and $d_{2}$. For $p$ sufficiently large relative to $d_{1}$ and $d_{2}$, we construct a combinatorial cost polygon $\GL(d_{1},d_{2},p)$ and prove that its attainment is characterized by the nonvanishing of a homogeneous polynomial in the coefficients of $f$. Moreover, we prove that these conditions stabilize: there exists a Zariski-open dense subset $\mathcal{U}$ in the coefficient space that is defined over $\mathbb{Q}$ and depends only on $d_{1}$ and $d_{2}$, whereby for any $f$ whose coefficients lie in $\mathcal{U}(\overline{\mathbb{Q}})$, the reduction is generic at every prime ideal above sufficiently large rational primes, and for every rank $\ell$ permitted by the residue field. This result extends Zhu’s result for one ramification point in [13].

## 1. Introduction

Let $q=p^{b}$ for a rational prime number $p$ and a positive integer $b$. If $C$ is a smooth projective curve over the finite field $\mathbb{F}_{q}$ with $q$ elements, then the zeta function $Z(C/\mathbb{F}_{q},s)$ is classically defined as the generating function $\exp\left(\sum_{m=1}^{\infty}\#C(\mathbb{F}_{q^{m}})\frac{s^{m}}{m}\right)$. By the theorems of Weil (see [11]), the zeta function is a rational function of the form

$$\frac{P_{C}(s)}{(1-s)(1-qs)},\quad P_{C}(s)=\prod_{i=1}^{2g}(1-\alpha_{i}s)\in 1+s\mathbb{Z}[s],$$

where $g$ is the genus of $C$, and the reciprocal roots $\alpha_{i}$ have complex absolute value $\sqrt{q}$.

The $q$-adic absolute value of the reciprocal roots $\alpha_{i}$ admits a well-known symmetry. Let $P_{C}(s)=1+c_{1}s+\dots+c_{2g}s^{2g}$. The ($q$-adic) Newton polygon of this polynomial is the lower convex hull of the set $\{(i,v_{q}(c_{i}))\mid i=0,\dots,2g\}$, where we set $c_{0}=1$, and $v_{q}$ denotes the $q$-adic valuation on $\overline{\mathbb{Q}}_{p}$, normalized so that $v_{q}(q)=1$. It is a piecewise linear function, with endpoints at $(0,0)$ and $(2g,g)$, and it is symmetric in the sense that for every segment with horizontal length $h$ and slope $\lambda$, there is a corresponding segment with horizontal length $h$ and slope $1-\lambda$. We denote by $\NP(C/\mathbb{F}_{q})$ the $q$-adic Newton polygon of the numerator of the zeta function of $C$, and simply refer to it as the Newton polygon of $C$. The Newton polygon for $C$ is moreover invariant under choice of the base field $\mathbb{F}_{q}$, provided the $q$-adic valuation is adjusted accordingly. Thus we may simply write $\NP(C)$ for the Newton polygon of $C$, with the base field being any finite field compatible with $C$.

Let $f\in\overline{\mathbb{F}}_{p}(x)$ be a rational function, and let $\ell\geq 1$. We define the rank-$\ell$ Artin–Schreier curve $X_{f,\ell}$ to be the smooth projective curve defined by the affine equation

$$X_{f,\ell}:y^{p^{\ell}}-y=f.$$

All elementary abelian $p$-covers of $\mathbb{P}^{1}$ are represented by equations of this form (see [5]), making them a subject of geometric interest.

This paper is concerned with elementary abelian $p$-covers of $\mathbb{P}^{1}$ with two ramification points and unramified elsewhere — which, after applying a suitable isomorphism sending the ramification points to $0$ and $\infty$, can be characterized by $X_{f,\ell}$ with $f\in\overline{\mathbb{F}}_{p}[x^{\pm 1}]$. Let $f(x)=\sum_{i=-d_{1}}^{d_{2}}a_{i}x^{i}$, for $d_{1},d_{2}\geq 1$ and $a_{-d_{1}}a_{d_{2}}\neq 0$. We also assume that $p\nmid d_{1}d_{2}$. Then there is a pole of order $d_{1}$ at $0$ and a pole of order $d_{2}$ at $\infty$. Its genus equal $g=\frac{(p^{\ell}-1)(d_{1}+d_{2})}{2}$. Let $\mathscr{X}_{\overline{\mathbb{F}}_{p},\ell}(d_{1},d_{2})$ denote the set of all such rank-$\ell$ Artin–Schreier curves over $\overline{\mathbb{F}}_{p}$. Then we define the generic Newton polygon

$$\mathrm{GNP}_{\overline{\mathbb{F}}_{p},\ell}(d_{1},d_{2})\coloneqq\inf_{X\in\mathscr{X}_{\overline{\mathbb{F}}_{p},\ell}(d_{1},d_{2})}\NP(X).$$

Here, the infimum is taken with respect to the standard pointwise partial ordering on the set $(\mathbb{R}_{\geq 0})^{[0,2g]}$ of functions $h:[0,2g]\to\mathbb{R}_{\geq 0}$. Grothendieck’s specialization theorem implies that there exists a curve $X$ that achieves this infimum. If $\NP(X)=\mathrm{GNP}_{\overline{\mathbb{F}}_{p},\ell}(d_{1},d_{2})$, then we say that $X$ is generic.

The subject of determining the shape of $\GNP_{\overline{\mathbb{F}}_{p},\ell}(d_{1},d_{2})$, as well as the set of generic curves in $\mathscr{X}_{\overline{\mathbb{F}}_{p},\ell}(d_{1},d_{2})$, has been studied extensively for the past several decades. The cohomological methods of Adolphson and Sperber in [2] yield a universal lower bound known as the Hodge polygon. However, this lower bound is only sharp for very specific cases.

As $d_{1}$, $d_{2}$, and $p$ vary, $\mathrm{GNP}_{\overline{\mathbb{F}}_{p},\ell}(d_{1},d_{2})$ varies in ways that have proven difficult to generalize. However, when $d_{1}$ and $d_{2}$ are fixed, the asymptotic behavior of $\mathrm{GNP}_{\overline{\mathbb{F}}_{p},\ell}(d_{1},d_{2})$ stabilizes as $p\to\infty$. For the rank $1$ case (i.e. $\ell=1$) for polynomials, Zhu constructed the generic Newton polygon in [12] for all $p$ sufficiently large, and defined a global open condition that characterizes the locus of generic Artin–Schreier curves. Blache and Férard refined this result in [3].

Most recently, Zhu discovered the locus of generic elementary abelian $p$-covers with one ramification point in [13]. Consider a polynomial $f\in\overline{\mathbb{Q}}[x]$. Let $\mathfrak{p}$ be a prime ideal in some number field $K$ containing the coefficients of $f$. If the coefficients of $f$ are $\mathfrak{p}$-integral, then one can consider the image $\overline{f}$ of $f$ in the residue field $k_{\mathfrak{p}}=\mathcal{O}_{K}/\mathfrak{p}$, and determine whether the curve $X_{\overline{f},\ell}$ is generic. Zhu proved in [13, Theorem 1.2] that an open condition on polynomials in $\overline{\mathbb{Q}}[x]$ defines a locus of polynomials whose reductions yield generic curves for every $\mathfrak{p}$ above a sufficiently large $p$.

Our first main theorem extends Zhu’s global result on elementary abelian $p$-covers with one ramification point to those with two ramification points.

###### Theorem 1.1.

Let $d_{1},d_{2}\geq 1$. Let $I=\{-d_{1},\dots,d_{2}\}$, and let $\mathbb{A}^{I}_{\mathbb{Q}}$ denote affine $\mathbb{Q}$-space indexed by $I$. For any $a\in\mathbb{A}^{I}_{\mathbb{Q}}(\overline{\mathbb{Q}})$, let $f_{a}=\sum_{i\in I}a_{i}x^{i}$. Then there exists a homogeneous Zariski-open and dense subset $\mathcal{U}\subseteq\mathbb{A}_{\mathbb{Q}}^{I}$ defined over $\mathbb{Q}$ for which the following are equivalent for every $a\in\mathbb{A}_{\mathbb{Q}}^{I}(\overline{\mathbb{Q}})$ with $a_{-d_{1}}a_{d_{2}}\neq 0$:

- (1) $a\in\mathcal{U}(\overline{\mathbb{Q}})$,

- (2) There is a constant $N_{a}$ such that, for every prime number $p>N_{a}$, every number field $K/\mathbb{Q}(a_{i}\mid i\in I)$, and every prime ideal $\mathfrak{p}$ in $K$ above $p$, the reduction $\overline{f}_{a}=f_{a}\pmod{\mathfrak{p}}$ is defined, and the curve $X_{\overline{f}_{a},\ell}$ is generic for every $\ell$ that divides $[k_{\mathfrak{p}}:\mathbb{F}_{p}]$.

This extension cannot be obtained merely by treating positive and negative terms of $f$ independently and reducing to the one-pole case on each sign. In fact, the open set $\mathcal{U}$ generally does not factor into open sets independently defined on the positive and negative indices, because the positive and negative terms interact with one another in relevant ways that generally cannot be separated. This is illustrated in Remark 4.6.

We construct a combinatorial cost polygon $\GL(d_{1},d_{2},p)$ in Definition 2.5, so that for $p$ large enough

$$\GNP_{\bar{F}_{p},\ell}(d_{1},d_{2})(x)=(p^{\ell}-1)\GL(d_{1},d_{2},p)\left(\frac{x}{p^{\ell}-1}\right).$$

The same global open condition also controls $T$-adic exponential sums. Combining our construction of $\mathcal{U}$ with the interpolation argument of [6] extended in Proposition 6.4 to the range $p\geq 2D$, gives the following consequence, proved as Theorem 6.5. We use the $C$- and $L$-functions defined in Section 3.3 and write $\pi_{m}=\zeta_{p^{m}}-1$, where $\zeta_{p^{m}}$ is a primitive $p^{m}$-th root of unity.

###### Corollary 1.2 (Simultaneous $T$-adic genericity).

Let $I$, $f_{a}$, and $\mathcal{U}$ be as in Theorem 1.1, and let $a\in\mathbb{A}^{I}_{\mathbb{Q}}(\overline{\mathbb{Q}})$ with $a_{-d_{1}}a_{d_{2}}\neq 0$. Then $a\in\mathcal{U}(\overline{\mathbb{Q}})$ if and only if there is a constant $N_{a}$ such that, for every prime $p>N_{a}$, every number field $K$ containing the coefficients of $f_{a}$, and every prime ideal $\mathfrak{p}$ of $K$ above $p$, the reduction $\bar{f}_{a}$ is defined, and the functions

$$C^{*}(\bar{f}_{a};T,s),\qquad\left.C^{*}(\bar{f}_{a};T,s)\right|_{T=\pi_{m}},\qquad\left.L^{*}(\bar{f}_{a};T,s)\right|_{T=\pi_{m}}$$

attain their respective generic Newton polygons for every $m\geq 1$. Here the first polygon is taken with respect to the $T$-adic valuation, and the specialized polygons with respect to the $\pi_{m}$-adic valuation, with the pole orders $d_{1}$ and $d_{2}$ fixed. The polygon of the specialized $L$-function is considered on $[0,p^{m-1}(d_{1}+d_{2})]$.

In particular, the bound $N_{a}$ is independent of the conductor level $m$ and of the number field $K$. Geometrically, the specialized $L$-function is the factor associated with a character of order $p^{m}$ in the cyclic Artin–Schreier–Witt tower determined by the coefficientwise Teichmüller lift of $\bar{f}_{a}$. This connects our result with the study of slopes in Artin–Schreier–Witt towers. Ren, Wan, Xiao, and Yu [8] study Newton slopes and spectral halos for higher-rank Artin–Schreier–Witt towers. Tang [10] proves slope uniformity for strongly genus-stable higher-rank towers and slope stability under an additional coefficient-growth condition. These works study character variation in fixed characteristic for towers ramified only at infinity. Our $T$-adic result complements this theory by giving a single open locus over $\mathbb{Q}$ for two-pole Laurent polynomials whose reductions are generic at every finite conductor level for all sufficiently large primes.

Our proof is based on valuation estimates for Dwork Fredholm determinants. Section 2 establishes the combinatorial results that identify the minimal terms and prevent their cancellation. Section 3 reviews the relevant Dwork theory and $T$-adic interpolation. Section 4 constructs the polynomials controlling genericity and extracts factors independent of $p$, while Section 5 proves the compatibility of the genericity criterion with finite extensions of the base field. Section 6 combines these results to prove Theorem 1.1. After establishing in Proposition 6.4 simultaneous genericity for the $T$-adic $C$-function and all the specialized $C$- and $L$-functions using the method of [6], we prove Corollary 1.2 in Theorem 6.5.

## 2. Combinatorics of minimal terms in Fredholm determinants

In this section, we prove the combinatorial facts needed for analyzing the Fredholm determinants in the sections that follow. We first describe integer representations and minimal representations in Section 2.1. All of the key results are in Section 2.2 and Section 2.3. Section 2.2 will determine which index sets and permutations contribute to the valuations in the Fredholm determinant. It will also determine which points are vertices on the generic Newton polygon. Finally, we will choose a monomial order in Section 2.3 that singles out a noncancelling term in the relevant part of the Fredholm determinant’s coefficients.

For any integer $N$ and any positive integer $d$, we let $[N]_{d}$ denote the remainder of $N$ modulo $d$ — that is, $[N]_{d}$ is the unique element in $\{0,\dots,d-1\}$ that is congruent to $N$ modulo $d$. For the duration of this paper, we will fix positive integers $d_{1}$ and $d_{2}$, and set

$$D=\lcm(d_{1},d_{2}),\quad I=\{-d_{1},\dots,d_{2}\},\quad\mbox{and}\quad I_{0}=I\setminus\{0\}.$$

### 2.1. Minimal integer representations

The Dwork operator used in Sections 3 and 4 is built out of a $p$-adic Laurent power series $F(s)=\sum_{N\in\mathbb{Z}}G_{N}s^{N}$, and the coefficients $G_{N}$ are obtained by collecting the ways to represent $N$ as a nonnegative integer linear combination of the support elements. We will be interested in minimizing that linear combination, which amounts to a change-making problem. We will describe that problem, and its solution, in this subsection.

In computational mathematics, a change-making problem concerns the minimization of a summation $\sum_{i}t_{i}$ subject to the constraint that $t_{i}$ are nonnegative integers, and $\sum_{i}t_{i}c_{i}=N$ for some coin set $\{c_{i}\}$ of positive integers, and some fixed nonnegative integer $N$. In this section, we will consider an “extended” change-making problem, where the coins $c_{i}$ are both positive and negative, and $N$ is any integer.

###### Definition 2.1.

For $N\in\mathbb{Z}$, define

$$\mathcal{T}(N)=\left\{\mathbf{t}=(t_{i})\in\mathbb{Z}_{\geq 0}^{I_{0}}\mid\sum_{i\in I_{0}}it_{i}=N\right\},\quad|\mathbf{t}|=\sum_{i\in I_{0}}t_{i},\quad M(N)=\min_{\mathbf{t}\in\mathcal{T}(N)}|\mathbf{t}|,$$

and $\Sol(N)=\left\{\mathbf{t}\in\mathcal{T}(N)\mid|\mathbf{t}|=M(N)\right\}$. An element $\mathbf{t}\in\mathcal{T}(N)$ is called a representation of $N$. If $\mathbf{t}\in\Sol(N)$, then $\mathbf{t}$ is a solution for $N$, or a minimal representation of $N$.

We first prove two lemmas about $M(N)$ and $\Sol(N)$.

###### Lemma 2.2.

For any $N\in\mathbb{Z}$, set $d=d_{1}$ if $N<0$ and $d=d_{2}$ if $N\geq 0$. Then $M(N)=\left\lceil|N|/d\right\rceil$. Moreover, for nonzero $N$, every $\mathbf{t}\in\Sol(N)$ has $t_{i}=0$ for all $i$ for which $\sgn(i)\neq\sgn(N)$.

There is a distinguished solution $\mathbf{t}^{+}=(t^{+}_{i})_{i\in I_{0}}$ of $N$, given as follows:

- If $N\geq 0$, then $t^{+}_{d_{2}}=\lfloor N/d_{2}\rfloor$, and $t^{+}_{[N]_{d_{2}}}=1$ if $[N]_{d_{2}}\neq 0$. $t^{+}_{j}=0$ for all other $j$.

- If $N<0$, then $t^{+}_{-d_{1}}=\lfloor-N/d_{1}\rfloor$, and $t^{+}_{-[-N]_{d_{1}}}=1$ if $[-N]_{d_{1}}\neq 0$. $t^{+}_{j}=0$ for all other $j$.

###### Proof.

Suppose $N\geq 0$, and let $\mathbf{t}\in\Sol(N)$. Write $T_{+}=\sum_{i>0}t_{i}$ and $T_{-}=\sum_{i<0}t_{i}$. Since $N\leq d_{2}T_{+}$, we have that

$$|\mathbf{t}|=T_{+}+T_{-}\geq T_{+}\geq\left\lceil N/d_{2}\right\rceil.$$

The division algorithm gives the representation $\mathbf{t}^{+}$ for $N$ with this cardinality, so indeed $|\mathbf{t}|=\left\lceil N/d_{2}\right\rceil$. Moreover, we must have $T_{-}=0$ since otherwise $|\mathbf{t}|=T_{+}+T_{-}>T_{+}\geq\left\lceil N/d_{2}\right\rceil$. The proof for $N<0$ is symmetric. ∎

###### Lemma 2.3.

For nonnegative integers $d$ and $n$, let $\mathcal{T}_{d}(n)$ denote the set of nonnegative integer tuples $(t_{1},\dots,t_{d})\in\mathbb{Z}_{\geq 0}^{d}$ for which $\sum_{i=1}^{d}t_{i}i=n$, with $\mathcal{T}_{0}(0)=\{()\}$ and $\mathcal{T}_{0}(n)=\varnothing$ for positive $n$.

Let $N\in\mathbb{Z}\setminus\{0\}$ and set $d=d_{1}$ or $d=d_{2}$, depending on whether $N$ is negative or positive, respectively. Let $\Delta=dM(N)-|N|$, and suppose $M(N)\geq d-1$. Then $\Sol(N)$ and $\mathcal{T}_{d-1}(\Delta)$ are in bijection. $\Sol(N)\to\mathcal{T}_{d-1}(\Delta)$ is given by $(t_{i})_{i\in I_{0}}\mapsto(t_{\sgn(N)(d-i)})_{i=1}^{d-1}$, the inverse map from $\mathbf{u}=(u_{j})\in\mathcal{T}_{d-1}(\Delta)$ is given by $t_{\sgn(N)j}=u_{d-j}$ for $j=1,\dots,d-1$, $t_{\sgn(N)d}=M(N)-|\mathbf{u}|$.

###### Proof.

Every minimal representation of $N$ has size $M(N)$ and uses indices of sign $\sgn(N)$ by Lemma 2.2. Therefore

$$\Delta=dM(N)-|N|=\sum_{i=1}^{d-1}(t_{\sgn(N)(d-i)})i.$$

The stated formulas give the inverse map. ∎

### 2.2. Permutation costs and minimizing index sets

Evaluating the valuation of the Fredholm determinant’s coefficients concerns the determinants of finite principal minors of the infinite matrix $(G_{pi-j})_{i,j\in\mathbb{Z}}$, where the $p$-adic valuation of $G_{N}$ is generally proportional to the solution value $M(N)$ described in the previous subsection. Approximating the $p$-adic valuation of these determinants, therefore, amounts to minimizing summations of the form $\sum_{\ell\in\mathcal{I}}M(p\ell-\sigma(\ell))$, where $\mathcal{I}$ is a subset of $\mathbb{Z}$ with fixed finite size and $\sigma$ is a permutation on $\mathcal{I}$. This subsection analyzes that problem. Proposition 2.6 provides a concrete solution when $\mathcal{I}$ is an interval, and Proposition 2.11 demonstrates that for sufficiently large $p$, an interval will be the minimizing index set $\mathcal{I}$. Then Corollary 2.13 establishes the convexity of the generic construction, while Proposition 2.14 will ultimately validate a reduction we employ in Section 5.

We inherit the notation of Definition 2.1 from the previous subsection.

###### Definition 2.4.

Let $p$ be a prime number. For a finite subset $\mathcal{I}$ of $\mathbb{Z}$, and a permutation $\sigma$ on $\mathcal{I}$, we define

$$S^{p}(\mathcal{I})\coloneqq\min_{\sigma\in\mathrm{Sym}(\mathcal{I})}\sum_{\ell\in\mathcal{I}}M(p\ell-\sigma(\ell)).$$

For a nonnegative integer $k$, we set

$$S^{p}(k)\coloneqq\min_{\mathcal{I}\in\binom{\mathbb{Z}}{k}}S^{p}(\mathcal{I}),$$

and

$$\mathbf{\Sigma}^{p}(\mathcal{I})=\left\{\sigma\in\mathrm{Sym}(\mathcal{I})\mid\sum_{\ell\in\mathcal{I}}M(p\ell-\sigma(\ell))=S^{p}(\mathcal{I})\right\},$$

where $\binom{\mathbb{Z}}{k}$ denotes the set of all subsets of $\mathbb{Z}$ with cardinality $k$. We will often write $\sigma\ell$ instead of $\sigma(\ell)$ for ease of reading.

The function $S^{p}(k)$ defines, up to scale, the $y$-coordinates of the combinatorial cost polygon, which we also define now.

###### Definition 2.5 (Combinatorial cost polygon).

For a prime number $p$ and integers $d_{1},d_{2}\geq 1$, we define $\GL(d_{1},d_{2},p)$ to be the lower convex hull of the set

$$\left\{\left(k,\frac{S^{p}(k)}{p-1}\right)\mid k\in\{1,\dots,d_{1}+d_{2}\}\right\}\cup\{(0,0)\}.$$

We call this the combinatorial cost polygon of $(d_{1},d_{2})$ on $p$.

When $d_{1}$ and $d_{2}$ are understood, we define $V_{p}\subseteq\{1,\dots,d_{1}+d_{2}-1\}$ to be the set of abscissae of internal vertices of the combinatorial cost polygon $\GL(d_{1},d_{2},p)$.

One of the goals of this subsection is to prove the convexity of the function $S^{p}(k)$, and to describe an equivalent condition for an element $k$ to be in $V_{p}$. Both tasks are accomplished in Corollary 2.13.

We begin our exploration by deriving a more computable expression for $S^{p}(\mathcal{I})$ when $\mathcal{I}$ is a sufficiently narrow interval.

###### Proposition 2.6.

Suppose $p$ is coprime to both $d_{1}$ and $d_{2}$, and let $k_{1}$ and $k_{2}$ be nonnegative integers such that $-d_{1}\leq-k_{1}\leq 0\leq k_{2}\leq d_{2}$. If $\mathcal{I}=[-k_{1},k_{2}]\cap\mathbb{Z}$, then

$$S^{p}(\mathcal{I})=\sum_{\ell=1}^{k_{1}}\left\lceil\frac{p\ell-k_{1}}{d_{1}}\right\rceil+\sum_{\ell=1}^{k_{2}}\left\lceil\frac{p\ell-k_{2}}{d_{2}}\right\rceil.$$

Moreover, if $\sigma\in\mathbf{\Sigma}^{p}(\mathcal{I})$, then $\sigma(0)=0$, and $\left\lceil\frac{p\ell-\sigma\ell}{d_{2}}\right\rceil=\left\lceil\frac{p\ell-k_{2}}{d_{2}}\right\rceil$ for all positive $\ell$, and $\left\lceil\frac{p(-\ell)+\sigma\ell}{d_{1}}\right\rceil=\left\lceil\frac{p(-\ell)-k_{1}}{d_{1}}\right\rceil$ for all negative $\ell$.

###### Proof.

Note that the righthand side is certainly a lower bound for $S^{p}(\mathcal{I})$, since for every positive $\ell$, $p\ell-\sigma\ell\geq p\ell-k_{2}$, and so $M(p\ell-\sigma\ell)\geq\left\lceil\frac{p\ell-k_{2}}{d_{2}}\right\rceil$. Similarly, for every negative $\ell$, $M(p\ell-\sigma\ell)\geq\left\lceil\frac{p(-\ell)-k_{1}}{d_{1}}\right\rceil$. And for $\ell=0$, $M(p\ell-\sigma\ell)\geq 0$. It remains to show that this lower bound is achieved for some permutation $\sigma$.

We construct the permutation directly and refer to it as $\tau$. Starting with $\ell=k_{2}$ and working downward inductively to $\ell=1$, we let $I_{\ell}=\{1,\dots,k_{2}\}\setminus\{\tau^{-1}(j)\mid j\geq\ell+1\}$. Then we set $\tau^{-1}(\ell)$ equal to the $i\in I_{\ell}$ that minimizes the value of $[pi-\ell]_{d_{2}}$. Since $p$ and $d_{2}$ are coprime, the set $\{pi-\ell\mid 1\leq i\leq d_{2}\}$ forms a complete residue system modulo $d_{2}$; and since $|I_{\ell}|\leq k_{2}\leq d_{2}$, $[pi-\ell]_{d_{2}}$ will be minimized for a unique choice of $i$. Thus $\tau^{-1}$ is well-defined and injective.

Suppose that for some $i$, $\left\lceil\frac{pi-\tau(i)}{d_{2}}\right\rceil>\left\lceil\frac{pi-k_{2}}{d_{2}}\right\rceil$. Then for some $\tau(i)+1\leq\ell\leq k_{2}$, $pi-\ell\equiv 0\pmod{d_{2}}$, and so $[pi-\ell]_{d_{2}}=0$. Since $\ell\neq\tau(i)$, we must have that $i\not\in I_{\ell}$, hence $i\in\{\tau^{-1}(j)\mid j\geq\ell+1\}$, hence $i=\tau^{-1}(j)$ for some $j\geq\ell+1$, hence $\tau(i)\geq\ell+1$. But then $\ell+1\leq\tau(i)<\tau(i)+1\leq\ell$, a contradiction.

After performing a similar inductive construction for $\tau$ for negative $\ell$, and setting $\tau(0)=0$, we obtain the desired result. ∎

###### Remark 2.7.

The necessary and sufficient conditions on $\sigma$ for it to be in $\mathbf{\Sigma}^{p}(\mathcal{I})$ in Proposition 2.6 are modular conditions to $d_{1}$ and $d_{2}$. Consequently, if $p^{\prime}\equiv p$ modulo $D$, then the same interval $\mathcal{I}$ will satisfy $\mathbf{\Sigma}^{p}(\mathcal{I})=\mathbf{\Sigma}^{p^{\prime}}(\mathcal{I})$, assuming $p,p^{\prime}>\max(k_{1},k_{2})$.

Next we introduce a weight function, which will aid in determining the minimizing index sets $\mathcal{I}$.

###### Definition 2.8.

We define a weight function $w:\mathbb{Z}\to\mathbb{Q}_{\geq 0}$ by

$$w(i)=\begin{cases}\frac{-i}{d_{1}}&if \(i\leq 0\)\\ \frac{i}{d_{2}}&if \(i>0\)\end{cases}$$

and extend it to finite subsets $\mathcal{I}\subseteq\mathbb{Z}$ by $w(\mathcal{I})\coloneqq\sum_{\ell\in\mathcal{I}}w(\ell)$. For every $k\geq 1$, we define $W_{k}\coloneqq\min_{\mathcal{I}\in\binom{\mathbb{Z}}{k}}w(\mathcal{I})$. If a subset $\mathcal{I}\in\binom{\mathbb{Z}}{k}$ satisfies $w(\mathcal{I})=W_{k}$, then we say that $\mathcal{I}$ is weight-minimizing.

We provide some basic properties of our weight function.

###### Lemma 2.9.

Let $k\geq 1$.

- (1) For any $N\in\mathbb{Z}$, $M(N)=\lceil w(N)\rceil$.

- (2) If $\mathcal{I}\in\binom{\mathbb{Z}}{k}$ is weight-minimizing, then $\mathcal{I}$ is an interval of the form

  $$\mathcal{I}=\{-k_{1},\dots,k_{2}\}$$

  for nonnegative integers $k_{1}$ and $k_{2}$ that sum to $k-1$. The multiset $\{w(\ell)\mid\ell\in\mathcal{I}\setminus\{0\}\}$ consists of the $k-1$ smallest elements of the multiset $\{1/d_{1},2/d_{1},\dots\}\sqcup\{1/d_{2},2/d_{2},\dots\}$.

- (3) There are either one or two distinct weight-minimizing sets in $\binom{\mathbb{Z}}{k}$.

- (4) There are two distinct weight-minimizing sets $\mathcal{I},\mathcal{J}\in\binom{\mathbb{Z}}{k}$ if and only if there exist nonnegative integers $k_{1}$ and $k_{2}$ for which $k_{1}/d_{1}=(k_{2}+1)/d_{2}$ and $k_{1}+k_{2}=k-1$. In this case, one of the subsets will be of the form $\mathcal{I}=\{-k_{1},\dots,k_{2}\}$ and the other will be of the form $\mathcal{J}=\{-k_{1}+1,\dots,k_{2}+1\}$.

- (5) $(p-1)w(\mathcal{I})\leq S^{p}(\mathcal{I})$. In particular, $(p-1)W_{k}\leq S^{p}(k)$.

- (6) $S^{p}(k)<(p-1)W_{k}+k$.

###### Proof.

(1) - (3) are obvious.

(4) Both of the “if-and-only-if” conditions are equivalent to $\{1/d_{1},2/d_{1},\dots\}$ and $\{1/d_{2},2/d_{2},\dots\}$ sharing a common element $r=k_{1}/d_{1}=(k_{2}+1)/d_{2}$ for which $k_{1}+k_{2}=k-1$.

(5) Choose a minimizing permutation $\sigma$. Note that

$$M(p\ell-\sigma\ell)=\left\lceil w(p\ell-\sigma\ell)\right\rceil\geq w(p\ell-\sigma\ell)\geq pw(\ell)-w(\sigma\ell),$$

so

$$S^{p}(\mathcal{I})=\sum_{\ell\in\mathcal{I}}M(p\ell-\sigma\ell)\geq(p-1)\sum_{\ell\in\mathcal{I}}w(\ell)=(p-1)w(\mathcal{I}).$$

If the choice of $\mathcal{I}$ yields $S^{p}(\mathcal{I})=S^{p}(k)$, then we obtain $S^{p}(k)=S^{p}(\mathcal{I})\geq(p-1)w(\mathcal{I})\geq(p-1)W_{k}$.

(6) Let $\mathcal{I}^{\prime}=\{-k_{1},\dots,k_{2}\}$ be a weight-minimizing set, and take $\sigma^{\prime}$ to be the identity. Then since $M(p\ell-\ell)=\lceil w(p\ell-\ell)\rceil<(p-1)w(\ell)+1$, we have

$$S^{p}(k)\leq\sum_{\ell\in\mathcal{I}^{\prime}}M(p\ell-\ell)<(p-1)W_{k}+k.$$

∎

Next we introduce a key permutation lemma.

###### Lemma 2.10 (Permutation lemma).

Let $1\leq k\leq d_{1}+d_{2}+1$ and $p>2D$. Let $b\geq 1$ be an integer, and for every $m\in\mathbb{Z}/b\mathbb{Z}$, let $\mathcal{I}_{m}\in\binom{\mathbb{Z}}{k}$. Construct the disjoint union of the $\mathcal{I}_{m}$ as follows:

$$\mathcal{A}=\bigsqcup_{m\in\mathbb{Z}/b\mathbb{Z}}\mathcal{I}_{m}\times\{m\}.$$

For any $a=(\ell,m)\in\mathcal{A}$, let $\pi_{1}(a)=\ell$.

Then for any permutation $\tau:\mathcal{A}\to\mathcal{A}$, we have

$$\sum_{a\in\mathcal{A}}M(p\pi_{1}(a)-\pi_{1}(\tau a))\geq bS^{p}(k),$$

with equality holding only if $\mathcal{I}_{m}$ is weight-minimizing for all $m\in\mathbb{Z}/b\mathbb{Z}$. In this case, we also have

$$\sum_{a\in\mathcal{A}}M(p\pi_{1}(a)-\pi_{1}(\tau a))\geq\sum_{m\in\mathbb{Z}/b\mathbb{Z}}S^{p}(\mathcal{I}_{m}).$$

###### Proof.

Write

$$C(\mathcal{A},\tau)=\sum_{a\in\mathcal{A}}M\bigl(p\pi_{1}(a)-\pi_{1}(\tau a)\bigr),\qquad F_{d}(t)=\sum_{j=1}^{t}\left\lceil\frac{pj-t}{d}\right\rceil,$$

with $F_{d}(0)=0$.

*Weight-minimizing fibers.* First suppose that every $\mathcal{I}_{m}$ is weight-minimizing. Since $k\leq d_{1}+d_{2}+1$, each such set is contained in $\{-d_{1},\ldots,d_{2}\}$.

If all the fibers are equal to $\mathcal{I}=\{-k_{1},\ldots,k_{2}\}$, then every target has first coordinate in $\mathcal{I}$. The row bounds in the proof of Proposition 2.6 therefore give

$$C(\mathcal{A},\tau)\geq b\bigl(F_{d_{1}}(k_{1})+F_{d_{2}}(k_{2})\bigr)=bS^{p}(\mathcal{I})=\sum_{m}S^{p}(\mathcal{I}_{m})\geq bS^{p}(k).$$

This includes the case $k=d_{1}+d_{2}+1$.

Otherwise, Lemma 2.9 shows that the fibers take the two values

$$\mathcal{I}=\{-k_{1},\ldots,k_{2}\},\qquad\mathcal{J}=\{-k_{1}+1,\ldots,k_{2}+1\}.$$

Both values occur, so there are $r$ fibers equal to $\mathcal{I}$ and $b-r$ equal to $\mathcal{J}$, where $0<r<b$. Moreover, $1\leq k_{1}\leq d_{1}$ and $0\leq k_{2}<d_{2}$.

Let $C_{-}$ and $C_{+}$ denote the contributions to $C(\mathcal{A},\tau)$ from negative and positive first coordinates, respectively. For each $1\leq j<k_{1}$, there are $b$ sources with first coordinate $-j$, and at most $r$ of them can map to a target with first coordinate $-k_{1}$. All other targets have first coordinate at least $-k_{1}+1$. Thus their total contribution is at least

$$r\left\lceil\frac{pj-k_{1}}{d_{1}}\right\rceil+(b-r)\left\lceil\frac{pj-(k_{1}-1)}{d_{1}}\right\rceil.$$

Adding the contribution of the $r$ sources with first coordinate $-k_{1}$ gives

$$C_{-}\geq rF_{d_{1}}(k_{1})+(b-r)F_{d_{1}}(k_{1}-1).$$

Similarly, there are only $b-r$ targets with first coordinate $k_{2}+1$. For each $1\leq j\leq k_{2}$, at least $r$ of the $b$ sources with first coordinate $j$ therefore map to targets with first coordinate at most $k_{2}$. Including the $b-r$ sources with first coordinate $k_{2}+1$, we obtain

$$C_{+}\geq rF_{d_{2}}(k_{2})+(b-r)F_{d_{2}}(k_{2}+1).$$

The zero-source contributions are nonnegative. Both $\mathcal{I}$ and $\mathcal{J}$ satisfy the hypotheses of Proposition 2.6, so

$$\displaystyle C(\mathcal{A},\tau) \displaystyle\geq r\bigl(F_{d_{1}}(k_{1})+F_{d_{2}}(k_{2})\bigr)+(b-r)\bigl(F_{d_{1}}(k_{1}-1)+F_{d_{2}}(k_{2}+1)\bigr)$$

$$\displaystyle=rS^{p}(\mathcal{I})+(b-r)S^{p}(\mathcal{J})=\sum_{m}S^{p}(\mathcal{I}_{m})\geq bS^{p}(k).$$

*A strict reduction for a non-weight-minimizing fiber.* Suppose now that some fiber is not weight-minimizing. Every weight-minimizing $k$-set has the same maximal weight, which is a lower bound for the maximal weight of any $k$-set. Consequently, we can choose a non-weight-minimizing fiber $\mathcal{I}_{m}$ containing an element $x$ whose weight is maximal among all first coordinates in $\mathcal{A}$. Since $\mathcal{I}_{m}$ is not weight-minimizing, there is a $z\notin\mathcal{I}_{m}$ with $w(z)<w(x)$.

Replace $(x,m)$ by $(z,m)$ to obtain $\mathcal{A}^{\prime}$. If $(x,m)$ is fixed by $\tau$, replace it by the fixed point $(z,m)$. Otherwise, remove $(x,m)$ from its cycle, join its predecessor directly to its successor, and add $(z,m)$ as a fixed point. Denote the resulting permutation by $\tau^{\prime}$. We show that $C(\mathcal{A}^{\prime},\tau^{\prime})<C(\mathcal{A},\tau)$.

The values of $w$ lie in $D^{-1}\mathbb{Z}_{\geq 0}$, and $p>2D$ implies $p-1\geq 2D$. Hence

$$\lfloor(p-1)w(x)\rfloor-\lceil(p-1)w(z)\rceil>(p-1)\bigl(w(x)-w(z)\bigr)-2\geq 0.$$

If $(x,m)$ was fixed, then

$$\displaystyle C(\mathcal{A},\tau)-C(\mathcal{A}^{\prime},\tau^{\prime}) \displaystyle=M((p-1)x)-M((p-1)z)$$

$$\displaystyle=\lceil(p-1)w(x)\rceil-\lceil(p-1)w(z)\rceil>0.$$

Otherwise, put $u=\pi_{1}(\tau^{-1}(x,m))$ and $v=\pi_{1}(\tau(x,m))$. Subadditivity of $M$, which follows by concatenating representations, gives

$$M(pu-v)\leq M(pu-x)+M(x-v).$$

Therefore

$$\displaystyle C(\mathcal{A},\tau)-C(\mathcal{A}^{\prime},\tau^{\prime}) \displaystyle=M(px-v)+M(pu-x)-M(pu-v)-M((p-1)z)$$

$$\displaystyle\geq M(px-v)-M(x-v)-M((p-1)z).$$

Since $w(v)\leq w(x)$ and $x\neq 0$, both $px-v$ and $x-v$ have the sign of $x$, allowing $x-v=0$. Set $d=d_{1}$ if $x<0$ and $d=d_{2}$ if $x>0$. Then

$$\displaystyle M(px-v)-M(x-v) \displaystyle=\left\lceil\frac{|px-v|}{d}\right\rceil-\left\lceil\frac{|x-v|}{d}\right\rceil$$

$$\displaystyle\geq\left\lfloor\frac{|px-v|-|x-v|}{d}\right\rfloor=\lfloor(p-1)w(x)\rfloor.$$

Together with (2), this proves the strict decrease in the remaining case as well.

Repeat this operation while a non-weight-minimizing fiber remains. The process terminates because the cost is a nonnegative integer and strictly decreases at each step. The resulting pair $(\mathcal{A}^{\circ},\tau^{\circ})$ has only weight-minimizing fibers, so the first part of the proof gives

$$C(\mathcal{A},\tau)>C(\mathcal{A}^{\circ},\tau^{\circ})\geq bS^{p}(k).$$

Thus equality in the asserted lower bound is possible only when every fiber is weight-minimizing; in that case the first part also gives the stronger bound by $\sum_{m}S^{p}(\mathcal{I}_{m})$. ∎

We follow up with some important consequences of this lemma.

###### Proposition 2.11.

If $1\leq k\leq d_{1}+d_{2}+1$ and $p>2D$, then

$$S^{p}(k)=S^{p}(\mathcal{I})=\sum_{\ell=1}^{k_{1}}\left\lceil\frac{p\ell-k_{1}}{d_{1}}\right\rceil+\sum_{\ell=1}^{k_{2}}\left\lceil\frac{p\ell-k_{2}}{d_{2}}\right\rceil,$$

where $\mathcal{I}=\{-k_{1},\dots,k_{2}\}$ is some weight-minimizing set.

###### Proof.

Let $\mathcal{I}\in\binom{\mathbb{Z}}{k}$, and let $b=1$. Setting $\mathcal{A}=\mathcal{I}\times\{0\}$ and letting $\sigma$ denote any permutation on $\mathcal{I}$, $\sigma$ lifts to an obvious permutation $\tau:\mathcal{A}\to\mathcal{A}$ by setting $\tau((\ell,0))=(\sigma\ell,0)$. Lemma 2.10 now implies

$$\sum_{a\in\mathcal{A}}M(p\pi_{1}(a)-\pi_{1}(\tau a))=\sum_{\ell\in\mathcal{I}}M(p\ell-\sigma\ell)=S^{p}(k)$$

only if $\mathcal{I}$ is weight-minimizing, otherwise it is greater. Therefore if $S^{p}(k)=S^{p}(\mathcal{I})$, then $\mathcal{I}$ is weight-minimizing. In this case, $\mathcal{I}$ is an interval by Lemma 2.9 (2), so the formula for $S^{p}(k)=S^{p}(\mathcal{I})$ is given by Proposition 2.6. ∎

###### Corollary 2.12.

Let $p,p^{\prime}>2D$, and let $k\leq d_{1}+d_{2}+1$. If $p\equiv p^{\prime}\pmod{d_{1}}$ and $p\equiv p^{\prime}\pmod{d_{2}}$, then $S^{p}(k)$ and $S^{p^{\prime}}(k)$ are achieved for the same intervals $\mathcal{I}$.

###### Proof.

By Proposition 2.11, every subset achieving $S^{p}(k)$ is a weight-minimizing interval $\mathcal{I}=\{-k_{1},\dots,k_{2}\}$. Choose one such subset. Because $d_{1}\mid p^{\prime}-p$, we have $\left\lceil\frac{p^{\prime}\ell-k_{1}}{d_{1}}\right\rceil=\left\lceil\frac{p\ell-k_{1}}{d_{1}}\right\rceil+\frac{(p^{\prime}-p)\ell}{d_{1}}$, and similarly for $d_{2}$. Therefore,

$$S^{p^{\prime}}(\mathcal{I})=S^{p}(\mathcal{I})+(p^{\prime}-p)W_{k}.$$

Each candidate minimizing interval has weight $W_{k}$. Its cost therefore changes by the same quantity $(p^{\prime}-p)W_{k}$, so the minimizing interval or intervals remain unchanged. ∎

We now establish two results needed for characterizing the generic polygon defined in Section 5 and comparing it with the Newton polygon of the Dwork operator. Corollary 2.13 establishes the convexity of the sequence $(S^{p}(k))_{k=1,\dots,d_{1}+d_{2}}$, and identifies strict convexity with the existence of a unique minimizing index set. Proposition 2.14 extends the minimization problem from permutations of a single set to chains of bijections between different sets. Its lower bound controls the terms in the Cauchy-Binet–type expansion encountered in Proposition 5.1.

###### Corollary 2.13 (Convexity of $S^{p}(k)$).

Assume $1<k\leq d_{1}+d_{2}$ and $p>2D$. Then

$$2S^{p}(k)\leq S^{p}(k-1)+S^{p}(k+1)$$

with equality if and only if there exist two distinct subsets $\mathcal{I}_{1},\mathcal{I}_{2}\in\binom{\mathbb{Z}}{k}$ for which $S^{p}(\mathcal{I}_{1})=S^{p}(\mathcal{I}_{2})=S^{p}(k)$.

Consequently, for every $k\in\{1,\dots,d_{1}+d_{2}-1\}$, the point $\left(k,\frac{S^{p}(k)}{p-1}\right)$ lies on $\GL(d_{1},d_{2},p)$, and $k\in V_{p}$ (that is, there is an internal vertex for $\GL(d_{1},d_{2},p)$ at $k$) if and only if there is a unique $\mathcal{I}\in\binom{\mathbb{Z}}{k}$ for which $S^{p}(k)=S^{p}(\mathcal{I})$.

###### Proof.

For a positive integer $d<p/2$, let $F_{d}(n)=\sum_{\ell=1}^{n}\left\lceil\frac{p\ell-n}{d}\right\rceil$, and define $\Delta_{d}(j)=F_{d}(j)-F_{d}(j-1)$ for $j\geq 1$ and $\Delta_{d}(0)=0$. For $j\leq d$, we have

$$\Delta_{d}(j)=\left\lceil\frac{(p-1)j}{d}\right\rceil-\#\left\{1\leq i<j\mid pi\equiv j\pmod{d}\right\},$$

and the last term is always either $0$ or $1$ since $p$ and $d$ are coprime. Therefore $\Delta_{d}(j)$ is positive. It also follows that for $j<d$,

$$\Delta_{d}(j+1)-\Delta_{d}(j)\geq\left\lfloor\frac{p-1}{d}\right\rfloor-1\geq 1.$$

Consider the multiset

$$\mathbf{U}\coloneqq\left\{\Delta_{d_{1}}(j)\mid j=1,2,\dots,d_{1}\right\}\sqcup\left\{\Delta_{d_{2}}(j)\mid j=1,2,\dots,d_{2}\right\}.$$

Sort the finite elements as $u_{1}\leq u_{2}\leq\dots\leq u_{d_{1}+d_{2}}$. Then we have by Proposition 2.11 that $S^{p}(k)=u_{1}+\dots+u_{k-1}$, since this finite series telescopes. Therefore

$$S^{p}(k+1)-S^{p}(k)=u_{k}\geq u_{k-1}=S^{p}(k)-S^{p}(k-1),$$

with equality if and only if $u_{k}=u_{k-1}$. Since $p>2D$, the sequences $(\Delta_{d_{1}}(j))_{j=1}^{d_{1}}$ and $(\Delta_{d_{2}}(j))_{j=1}^{d_{2}}$ are both strictly increasing by (3). Therefore $u_{k-1}=u_{k}$ if and only if for some nonnegative integers $k_{1}$ and $k_{2}$ that sum to $k$, $\Delta_{d_{1}}(k_{1})=\Delta_{d_{2}}(k_{2})=u_{k-1}=u_{k}$. This equality is equivalent to the equality

$$\sum_{\ell=1}^{k_{1}}\left\lceil\frac{p\ell-k_{1}}{d_{1}}\right\rceil+\sum_{\ell=1}^{k_{2}-1}\left\lceil\frac{p\ell-(k_{2}-1)}{d_{2}}\right\rceil=\sum_{\ell=1}^{k_{1}-1}\left\lceil\frac{p\ell-(k_{1}-1)}{d_{1}}\right\rceil+\sum_{\ell=1}^{k_{2}}\left\lceil\frac{p\ell-k_{2}}{d_{2}}\right\rceil.$$

By Proposition 2.6, the lefthand side is equal to $S^{p}(\mathcal{I}_{1})$, where $\mathcal{I}_{1}=\{-k_{1},\dots,k_{2}-1\}$, and the righthand side is equal to $S^{p}(\mathcal{I}_{2})$, where $\mathcal{I}_{2}=\{-k_{1}+1,\dots,k_{2}\}$, and both are equal to $S^{p}(k)=u_{1}+\dots+u_{k-1}=u_{1}+\dots+u_{k-2}+u_{k}$.

The rest of the corollary is immediate for all $k>1$, and for $k=1$, it’s straightforward to observe that $S^{p}(1)$ is always a vertex, and its unique minimizing subset is $\{0\}$. ∎

###### Proposition 2.14 (Cyclic cost bound).

Let $1\leq k\leq d_{1}+d_{2}+1$ and $p>2D$. For two subsets $\mathcal{I},\mathcal{J}\in\binom{\mathbb{Z}}{k}$, we define

$$S^{p}(\mathcal{I},\mathcal{J})\coloneqq\min_{\sigma}\sum_{\ell\in\mathcal{I}}M(p\ell-\sigma\ell),$$

where $\min_{\sigma}$ ranges over all bijections $\sigma:\mathcal{I}\to\mathcal{J}$.

Let $b\in\mathbb{Z}_{\geq 1}$. Then for any $(\mathcal{I}_{0},\dots,\mathcal{I}_{b-1})\in\binom{\mathbb{Z}}{k}^{\mathbb{Z}/b\mathbb{Z}}$,

$$\sum_{m\in\mathbb{Z}/b\mathbb{Z}}S^{p}(\mathcal{I}_{m+1},\mathcal{I}_{m})\geq bS^{p}(k).$$

Moreover, if $\mathcal{I}$ is the unique subset in $\binom{\mathbb{Z}}{k}$ for which $S^{p}(\mathcal{I})=S^{p}(k)$, then

$$(\mathcal{I}_{0},\dots,\mathcal{I}_{b-1})=(\mathcal{I},\dots,\mathcal{I})$$

is the unique $b$-tuple for which the above inequality is an equality.

###### Proof.

Form the disjoint union

$$\mathcal{A}=\bigsqcup_{m\in\mathbb{Z}/b\mathbb{Z}}\mathcal{I}_{m}\times\{m\}.$$

For each $m$, let $\sigma_{m}:\mathcal{I}_{m}\to\mathcal{I}_{m-1}$ be a minimizing bijection. Then we construct a permutation $\tau:\mathcal{A}\to\mathcal{A}$ given by $\tau(\ell,m)=(\sigma_{m}(\ell),m-1)$. We then have

$$\sum_{m\in\mathbb{Z}/b\mathbb{Z}}S^{p}(\mathcal{I}_{m+1},\mathcal{I}_{m})=\sum_{a\in\mathcal{A}}M(p\pi_{1}(a)-\pi_{1}(\tau a))\geq bS^{p}(k)$$

by Lemma 2.10, with equality only if $\mathcal{I}_{m}$ is weight-minimizing for all $m$. In this case, we also have

$$\sum_{m\in\mathbb{Z}/b\mathbb{Z}}S^{p}(\mathcal{I}_{m+1},\mathcal{I}_{m})\geq\sum_{m\in\mathbb{Z}/b\mathbb{Z}}S^{p}(\mathcal{I}_{m}).$$

If there is only one $\mathcal{I}\in\binom{\mathbb{Z}}{k}$ that minimizes $S^{p}(\mathcal{I})$, then of course equality only holds if $\mathcal{I}_{m}=\mathcal{I}$ for all $m$. Then setting $\mathcal{I}_{m}=\mathcal{I}$ for all $m$ implies $S^{p}(\mathcal{I}_{m+1},\mathcal{I}_{m})=S^{p}(\mathcal{I})=S^{p}(k)$ by Proposition 2.11, so the desired equality holds. ∎

### 2.3. A total ordering on solution vectors

The minimum costs computed above identify the terms that will ultimately contribute to the minimum valuation in the coefficients of the Fredholm determinant in Section 4. However, there is the potential for term cancellation in the determinant expansion. In order to address this, we must identify a term in the expansion that cannot cancel. We will do this by developing a lexicographic-type ordering on the monomial vectors, and showing that there is a unique term that is minimal under this ordering.

Recall that the representations in Definition 2.1 are nonnegative integer vectors in $\mathbb{Z}_{\geq 0}^{I_{0}}$.

###### Definition 2.15.

Denote by $\mathcal{O}$ the following total order on the vectors in $\mathbb{Z}_{\geq 0}^{I_{0}}$: first, for each $i\in I_{0}$, let $e_{i}$ denote the standard basis vector $e_{i}=(\delta_{ij})_{j\in I_{0}}$, where $\delta$ is the usual Kronecker delta function. We order these basis elements as follows:

$$e_{1}<_{\mathcal{O}}e_{2}<_{\mathcal{O}}\cdots<_{\mathcal{O}}e_{d_{2}}<_{\mathcal{O}}e_{-1}<_{\mathcal{O}}e_{-2}<_{\mathcal{O}}\cdots<_{\mathcal{O}}e_{-d_{1}}.$$

Then, given two vectors $\mathbf{s}=(s_{i})_{i\in I_{0}}$ and $\mathbf{t}=(t_{i})_{i\in I_{0}}$, $\mathbf{s}<_{\mathcal{O}}\mathbf{t}$ if either

- (1) $|\mathbf{s}|<|\mathbf{t}|$, or

- (2) $|\mathbf{s}|=|\mathbf{t}|$ and $s_{i}>t_{i}$ for the smallest $e_{i}$ for which $s_{i}\neq t_{i}$.

We first identify the minimal solution for a particular $N$, and then minimize the sum of the resulting distinguished vectors over permutations of an interval.

###### Lemma 2.16 (Minimal solution under $\mathcal{O}$).

For any integer $N$, the unique solution in $\Sol(N)$ of minimal order under $\mathcal{O}$ is the solution $\mathbf{t}^{+}$, as defined in Lemma 2.2.

###### Proof.

Let $\mathbf{t}\in\Sol(N)$, and let $|N|=qd+r$, where $d=d_{1}$ if $N<0$ and $d=d_{2}$ if $N\geq 0$, and where $r\in\{0,\dots,d-1\}$. If $N=0$ or $r=0$, then the solution $\mathbf{t}^{+}$ is unique, which trivializes the lemma, so suppose $N\neq 0$ and $r>0$, and let $\varepsilon=\sgn(N)$. Then $|\mathbf{t}|=q+1$. Now let $j\in I_{0}$. If $\sgn(j)\neq\varepsilon$, then $t_{j}=0$ by Lemma 2.2, so suppose $\sgn(j)=\varepsilon$. If $|j|<r$, then $t_{j}=0$, because otherwise we would have the contradiction $|N|=\sum_{i\in I_{0}}|i|t_{i}<qd+r=|N|$. If $|j|=r$, then $t_{j}\leq 1$ because $2r+(q-1)d<qd+r=|N|$. And if $t_{j}=1$ then all other coins must have denomination $\pm d$, implying that $\mathbf{t}=\mathbf{t}^{+}$.

The greedy solution $\mathbf{t}^{+}$ has $t^{+}_{\varepsilon r}=1$. Thus at the earliest possible coordinate $e_{\varepsilon r}$, it has a coefficient of $1$, while every competing minimal representation has a coefficient of $0$. Therefore, $\mathbf{t}^{+}$ is uniquely minimal under $\mathcal{O}$. ∎

###### Lemma 2.17 (Minimal permutation under $\mathcal{O}$).

Suppose $-d_{1}\leq-k_{1}\leq 0\leq k_{2}\leq d_{2}$, and let $\mathcal{I}=\{-k_{1},\dots,k_{2}\}$. Furthermore, let $\mathbf{t}^{+}(N)$ denote the solution in $\Sol(N)$ as defined in Lemma 2.2. If $p$ is coprime to both $d_{1}$ and $d_{2}$, then there is a unique permutation $\tau$ for which the summation

$$\sum_{\ell\in\mathcal{I}}\mathbf{t}^{+}(p\ell-\tau\ell)$$

is minimal under $\mathcal{O}$.

###### Proof.

We define $\tau$ the same way as in the proof of Proposition 2.6. Starting with $\ell=k_{2}$ and working downward inductively, we let $I_{\ell}=\{1,\dots,k_{2}\}\setminus\{\tau^{-1}(j)\mid j\geq\ell+1\}$. Then we set $\tau^{-1}(\ell)=i$, where $i$ denotes the element in $I_{\ell}$ that minimizes $[pi-\ell]_{d_{2}}$. For negative $\ell$, the same construction is done with $(k_{1},d_{1})$ instead of $(k_{2},d_{2})$, and with flipped signs. Specifically, let $\tau^{\prime}$ be a permutation of $\{1,\dots,k_{1}\}$, determined iteratively by setting $\tau^{\prime-1}(-\ell)=i$, where $i$ denotes the element in $\{1,\dots,k_{1}\}\setminus\{\tau^{\prime-1}(j)\mid j\geq-\ell+1\}$ that minimizes $[pi+\ell]_{d_{1}}$. Then set $\tau(\ell)=-\tau^{\prime}(-\ell)$, and fix $\tau(0)=0$.

Note that in the proof of Proposition 2.6, we already established that $\tau^{-1}$ is well-defined and injective, and that $\tau\in\mathbf{\Sigma}^{p}(\mathcal{I})$.

Let $\sigma$ be another permutation, and suppose

$$\sum_{\ell\in\mathcal{I}}\mathbf{t}^{+}(p\ell-\sigma\ell)\leq_{\mathcal{O}}\sum_{\ell\in\mathcal{I}}\mathbf{t}^{+}(p\ell-\tau\ell).$$

We will show that $\sigma=\tau$ on the positive elements by a reverse induction argument on $\sigma^{-1}$ and $\tau^{-1}$. Let $\ell\in\{1,\dots,k_{2}\}$, and assume $\sigma^{-1}(j)=\tau^{-1}(j)$ for all $j>\ell$.

Let $z=\tau^{-1}(\ell)$, and let $r=[pz-\ell]_{d_{2}}$. If $r=0$, then we must have $\sigma^{-1}(\ell)=z$, as otherwise, we will have $\sigma z<\ell$, implying $\left\lceil\frac{pz-\sigma z}{d_{2}}\right\rceil>\left\lceil\frac{pz-k_{2}}{d_{2}}\right\rceil$, and this will contradict Proposition 2.6. So assume $r>0$.

Let $y\geq 1$, and suppose $\sigma y\leq\ell$. If $[py-\sigma y]_{d_{2}}=0$, then let $r^{\prime}=d_{2}$; otherwise let $r^{\prime}=[py-\sigma y]_{d_{2}}$. We claim that either $r^{\prime}>r$ or $\sigma^{-1}(\ell)=\tau^{-1}(\ell)$.

Note that if $y=\tau^{-1}(j)$ for some $j\geq\ell+1$, then our inductive hypothesis establishes $y=\sigma^{-1}(j)$, which runs contrary to our assumption that $\sigma y\leq\ell$. Thus $y\in I_{\ell}$, and by the minimality of $z=\tau^{-1}(\ell)$, we must have that

$$[py-\ell]_{d_{2}}\geq[pz-\ell]_{d_{2}}=r$$

with equality if and only if $y=z$. On the other hand, since $\mathcal{O}$ first compares total degree and $\tau\in\mathbf{\Sigma}^{p}(\mathcal{I})$, it follows from (4) that $\sigma\in\mathbf{\Sigma}^{p}(\mathcal{I})$, thus by Proposition 2.6, $\left\lceil\frac{py-\sigma y}{d_{2}}\right\rceil=\left\lceil\frac{py-k_{2}}{d_{2}}\right\rceil$. Thus $[py-j]_{d_{2}}\neq 0$ for any $j\in\{\sigma y+1,\dots,k_{2}\}$, and is therefore decreasing on this interval. Thus either $[py-\sigma y]_{d_{2}}=0$, or $[py-\sigma y]_{d_{2}}\geq[py-\ell]_{d_{2}}$, with equality if and only if $\sigma y=\ell$. Combining this with (5), we obtain $r^{\prime}\geq r$, with equality if and only if $y=z$ and $\sigma y=\ell$. Since $y=z$ and $\sigma y=\ell$ is equivalent to $\sigma^{-1}(\ell)=\tau^{-1}(\ell)$, our claim is proven.

If $r^{\prime}\neq d_{2}$, then the coefficient of $e_{r^{\prime}}$ in $\mathbf{t}^{+}(py-\sigma y)$ is equal to $1$. All other coefficients, aside from the coefficient of $e_{d_{2}}$, are zero. If $r^{\prime}=d_{2}$, then all coefficients of $\mathbf{t}^{+}(py-\sigma y)$ except possibly that of $e_{d_{2}}$ vanish. Therefore, for any $1\leq s\leq r$, the coefficient of $e_{s}$ in $\sum_{\{y>0\mid\sigma y\leq\ell\}}\mathbf{t}^{+}(py-\sigma y)$ is equal to $0$, unless $s=r$ and $\sigma^{-1}(\ell)=\tau^{-1}(\ell)$. By (4), this must be the case.

A symmetric argument shows that $\sigma=\tau$ on the negative elements of $\mathcal{I}$ as well, and we conclude $\tau$ to be minimal under $\mathcal{O}$. ∎

## 3. Dwork theory and exponential-sum $L$-functions

In this section, we lay the groundwork for future sections by defining the Dwork operator with respect to a Laurent polynomial $f$. The Dwork operator is a completely continuous endomorphism whose Fredholm determinant possesses a Newton polygon that matches the normalized Newton polygon of the $L$-function of $f$ on the interval $[0,d_{1}+d_{2}]$. We will express the Dwork operator as a matrix indexed by the monomial formal basis $\{s^{i}\mid i\in\mathbb{Z}\}$, and prove some properties about its entries with the language of change-making problems.

### 3.1. The Dwork operator

The power series

$$E_{p}(s)\coloneqq\exp\left(\sum_{m=0}^{\infty}\frac{s^{p^{m}}}{p^{m}}\right)=\sum_{i=0}^{\infty}\beta_{i}s^{i}$$

is the $p$-adic Artin-Hasse exponential function. It lies in $(\mathbb{Q}\cap\mathbb{Z}_{p})[[s]]$. Fix a root $\gamma$ of $\log(E_{p}(s))$ with $p$-adic valuation $v_{p}(\gamma)=\frac{1}{p-1}$. $E_{p}(\gamma)$ is a primitive $p$-th root of unity, which we shall denote as $\zeta_{p}$. We have that $\mathbb{Z}_{p}[\zeta_{p}]=\mathbb{Z}_{p}[\gamma]$.

Let $f=f(x)=\sum_{i=-d_{1}}^{d_{2}}a_{i}x^{i}\in\mathbb{F}_{q}[x^{\pm 1}]$. Assume $a_{-d_{1}}a_{d_{2}}\neq 0$, so that $f$ has fixed positive degree $d_{2}$ and negative degree $d_{1}$. Also assume that $p\nmid d_{1}d_{2}$. For each $m\geq 1$, the $m$-th exponential sum $S_{m}^{*}(f)$ is given by

$$S_{m}^{*}(f)\coloneqq\sum_{z\in\mathbb{F}_{q^{m}}^{\times}}\zeta_{p}^{\Tr_{\mathbb{F}_{q^{m}}/\mathbb{F}_{p}}(f(z))},$$

and the $L$-function of the exponential sum of $f$ is given by

$$L^{*}(f;s)=\exp\left(\sum_{m=1}^{\infty}S^{*}_{m}(f)\frac{s^{m}}{m}\right).$$

It is a well known corollary of the Weil Conjecture for curves that the $L$-function is a polynomial in $1+s\mathbb{Z}_{p}[\zeta_{p}][s]$, of degree $d_{1}+d_{2}$; see [1, Theorem 1.14]. Moreover, the valuations of the reciprocal roots of $L^{*}(f;s)$ are symmetric, so that for every line segment $S$ with length $\ell$ and slope $\lambda$ in the $q$-adic Newton polygon of $L^{*}(f;s)$, there is a corresponding line segment $S^{\prime}$ with length $\ell$ and slope $1-\lambda$. Since $L^{*}\in 1+s\mathbb{Z}_{p}[\zeta_{p}][s]$, it follows that every such $\lambda$ must lie between $0$ and $1$.

###### Remark 3.1.

Let $f^{*}=f-a_{0}$. If we set $z_{0}=-\Tr_{\mathbb{F}_{q}/\mathbb{F}_{p}}(a_{0})$, then $S_{m}^{*}(f^{*})=\zeta_{p}^{mz_{0}}S_{m}^{*}(f)$, and $L^{*}(f^{*};s)=L^{*}(f;\zeta_{p}^{z_{0}}s)$. Thus the Newton polygon of $L^{*}(f^{*};s)$ agrees with the Newton polygon of $L^{*}(f;s)$, and we can therefore assume that $a_{0}=0$ for our purposes.

To the Laurent polynomial $f$ we attach the power series

$$F(s)=\prod_{i\in I_{0}}E_{p}(\widehat{a}_{i}\gamma s^{i})=\sum_{n=-\infty}^{\infty}G_{n}s^{n},$$

where $\widehat{a}$ denotes the Teichmüller representative of $a\in\mathbb{F}_{q}$ in $\mathbb{Q}_{q}$, the unique degree $b$ unramified extension of $\mathbb{Q}_{p}$.

Let $w:\mathbb{Z}\to\mathbb{Q}_{\geq 0}$ be given by

$$w(i)=\begin{cases}\frac{-i}{d_{1}}&if \(i\leq 0\)\\ \frac{i}{d_{2}}&if \(i>0\).\end{cases}$$

Then $F(s)$ lies in the space

$$\mathcal{H}\coloneqq\left\{\sum_{j=-\infty}^{\infty}B_{j}s^{j}\in\mathbb{Q}_{q}(\zeta_{p})[[s^{\pm 1}]]\>\Big|\>v_{p}(B_{j})\geq\frac{w(j)}{p-1}+O(1)\right\}.$$

When equipped with the norm

$$\left|\sum_{j}B_{j}s^{j}\right|=\sup_{j\in\mathbb{Z}}\left(|B_{j}|_{p}p^{w(j)/(p-1)}\right),$$

$\mathcal{H}$ is the $\mathbb{Q}_{q}(\zeta_{p})$-Banach algebra consisting of power series $\xi\in\mathbb{Q}_{q}(\zeta_{p})[[s^{\pm 1}]]$ for which $|\xi|<\infty$.

Let $\tau$ denote the lifting of the Frobenius automorphism on $\mathbb{F}_{q}$ to $\mathbb{Q}_{q}$. The canonical Dwork operator, as in [4], is given first by setting $\alpha_{0}=\tau^{-1}\circ\psi_{p}\circ F,$ where $\psi_{p}\left(\sum_{i}B_{i}s^{i}\right)=\sum_{i}B_{pi}s^{i}$ and $F(H)=F\cdot H$, and then by setting

$$\alpha=\alpha_{0}^{b}.$$

Following the theory of Serre in [9], the operator $\alpha$ is completely continuous on the Banach space $\mathcal{H}$.

We omit the proof of the following proposition as it is well known, see [4].

###### Proposition 3.2.

Let $f$ be a Laurent polynomial defined over $\mathbb{F}_{q}$, with positive degree $d_{2}$ and negative degree $d_{1}$, and $p\nmid d_{1}d_{2}$. Let $L^{*}(f;s)$ and $\alpha$ be as in (8) and (10), respectively. Then

$$\NP_{q}(L^{*}(f;s))=\NP_{q}(\det(1-\alpha s))\big|_{[0,d_{1}+d_{2}]}.$$

There exists a matrix expression for $\alpha$ under the formal basis $\mathcal{B}=s^{\mathbb{Z}}=\{s^{i}\mid i\in\mathbb{Z}\}$. Let $\mathcal{G}=\Mat_{\mathcal{B}}(\psi_{p}\circ F)$ denote the matrix for $\psi_{p}\circ F$ indexed by $\mathcal{B}$. Then one easily verifies that

$$\mathcal{G}=(G_{pi-j})_{i,j\in\mathbb{Z}}.$$

Write

$$[\mathcal{G},\tau,b]=\mathcal{G}^{\tau^{b-1}}\mathcal{G}^{\tau^{b-2}}\cdots\mathcal{G}^{\tau}\mathcal{G}.$$

Let $\Mat_{\mathcal{B}}(\alpha_{0})$ denote the matrix obtained by setting the $i$-th column equal to $\alpha_{0}(s^{i})$. Then $\mathcal{G}^{\tau^{-1}}=\Mat_{\mathcal{B}}(\alpha_{0})$, and since $\tau^{b}=1$, it follows that

$$\Mat_{\mathcal{B}}(\alpha)=\Mat_{\mathcal{B}}(\alpha_{0}^{b})=\mathcal{G}^{\tau^{-1}}\mathcal{G}^{\tau^{-2}}\cdots\mathcal{G}^{\tau^{-b}}=[\mathcal{G},\tau,b].$$

With (13), it follows from Proposition 3.2 that

$$\NP_{q}(L^{*}(f;s))=\NP_{q}(\det(1-[\mathcal{G},\tau,b]s))|_{[0,d_{1}+d_{2}]}.$$

In a later section (see Section 5), we will prove that the valuations of the interior vertices of $\det(1-\mathcal{G}s)$ will characterize when $\det(1-[\mathcal{G},\tau,b]s)$ attains the generic Newton polygon. Thus we finish with a statement about the former Fredholm determinant.

###### Proposition 3.3.

Then $\det(1-\mathcal{G}s)=1+C_{1}s+C_{2}s^{2}+\dots$, where

$$C_{k}=(-1)^{k}\sum_{(\mathcal{I},\sigma)}\sgn(\sigma)\prod_{\ell\in\mathcal{I}}G_{p\ell-\sigma\ell},$$

where the sum $\sum_{(\mathcal{I},\sigma)}$ ranges over all pairs $(\mathcal{I},\sigma)$ of subsets $\mathcal{I}\in\binom{\mathbb{Z}}{k}$ and permutations $\sigma$ of $\mathcal{I}$.

### 3.2. Rank-$\ell$ extensions

We introduce the $L$-functions associated with additive characters of $\mathbb{F}_{p^{\ell}}$ and reduce them to the rank-one case.

The function $\chi_{1}:\mathbb{F}_{p}\to\overline{\mathbb{Q}}_{p}^{\times}$ given by $\chi_{1}(z)=\zeta_{p}^{z}$ is an additive character of $\mathbb{F}_{p}$. Equations (7) and (8) correspond to the exponential sums and $L$-functions associated with this particular nontrivial additive character. If $\ell\in\mathbb{Z}_{\geq 1}$ is a factor of $b$, then we may choose a nontrivial additive character $\chi_{\ell}:\mathbb{F}_{p^{\ell}}\to\overline{\mathbb{Q}}_{p}^{\times}$. For this character, we have analogues of (7) and (8) by defining the $m$-th exponential sum for $f$ over $\mathbb{F}_{q}$ corresponding to $\chi_{\ell}$:

$$S_{m}^{*}(f,\chi_{\ell})=\sum_{z\in\mathbb{F}_{q^{m}}^{\times}}\chi_{\ell}(\Tr_{\mathbb{F}_{q^{m}}/\mathbb{F}_{p^{\ell}}}(f(z)))$$

and its $L$-function

$$L^{*}(f,\chi_{\ell};s)=\exp\left(\sum_{m=1}^{\infty}S_{m}^{*}(f,\chi_{\ell})\frac{s^{m}}{m}\right).$$

This is the rank-$\ell$ $L$-function of $f$, and it can be reduced to a rank-$1$ $L$-function, as in the following proposition.

###### Proposition 3.4.

Let $\ell\mid b$. For every nontrivial additive character $\chi_{\ell}:\mathbb{F}_{p^{\ell}}\to\overline{\mathbb{Q}}_{p}^{\times}$, there exists a constant $\alpha\in\mathbb{F}_{p^{\ell}}^{\times}$ for which, for all Laurent polynomials $f\in\mathbb{F}_{q}[x^{\pm 1}]$, we have

$$L^{*}(f,\chi_{\ell};s)=L^{*}(\alpha f;s).$$

See the discussion above [13, Proposition 2.3] for a proof of the statement for $f\in\mathbb{F}_{q}[x]$ using the trace-dual basis; the same argument can be applied for this case.

On the other hand, the rank-$\ell$ $L$-function relates to the zeta function of $X_{f,\ell}:y^{p^{\ell}}-y=f$ in the following well-known manner,

###### Proposition 3.5.

Let $\ell\mid b$. Let $f\in\mathbb{F}_{q}[x^{\pm 1}]$ be a Laurent polynomial with poles at $0$ and $\infty$, each with order coprime to $p$. If $X_{f,\ell}:y^{p^{\ell}}-y=f(x)$ denotes the rank-$\ell$ Artin–Schreier curve associated to $f$, then

$$Z(X_{f,\ell}/\mathbb{F}_{q};s)=\frac{\prod_{\lambda\in\mathbb{F}_{p^{\ell}}^{\times}}L^{*}(\lambda f;s)}{(1-s)(1-qs)}.$$

### 3.3. $T$-adic exponential sums and $C$-functions

Liu and Wan developed $T$-adic exponential sums to interpolate exponential sums associated with characters of $p$-power order. Here we recall the definitions needed below. For $g\in\mathbb{F}_{q}[x^{\pm 1}]$, write

$$S_{m}^{*}(g;T)\coloneqq\sum_{x\in\mathbb{F}_{q^{m}}^{\times}}(1+T)^{\Tr_{\mathbb{Q}_{q^{m}}/\mathbb{Q}_{p}}(\widehat{g}(\widehat{x}))}$$

and

$$C^{*}(g;T,s)\coloneqq\exp\left(-\sum_{m=1}^{\infty}\frac{S_{m}^{*}(g;T)}{q^{m}-1}\frac{s^{m}}{m}\right).$$

Here, $\mathbb{Q}_{q^{m}}/\mathbb{Q}_{p}$ is the unramified extension with residue field $\mathbb{F}_{q^{m}}$, and $\widehat{g}$ and $\widehat{x}$ denote Teichmüller lifts, with lifts in $\widehat{g}$ occurring coefficientwise. We also define

$$L^{*}(g;T,s)\coloneqq\frac{C^{*}(g;T,s)}{C^{*}(g;T,qs)}.$$

For each $k\geq 1$, let $\zeta_{p^{k}}$ denote a fixed primitive $p^{k}$-th root of unity, selecting $\zeta_{p^{1}}$ so that it agrees with the primitive root $\zeta_{p}=E_{p}(\gamma)$ at the start of this section, and set $\pi_{k}=\zeta_{p^{k}}-1$. Define orders normalized at $T$, $\pi_{k}$, and $q$:

$$\ord_{T}(T)=1,\quad\ord_{\pi_{k}}(\pi_{k})=1,\quad\ord_{q}(q)=1,\quad\ord_{\pi_{m}}(q)=bp^{m-1}(p-1).$$

The $T$-adic and $\pi_{k}$-adic Newton polygons are defined analogously to the $p$-adic and $q$-adic Newton polygons, with respect to the above valuations. The $T$-adic valuation is taken in characteristic zero, so that $\ord_{T}(p)=0$. Note that when $k=1$, we have

$$L^{*}(g;T,s)|_{T=\pi_{1}}=L^{*}(g;s).$$

## 4. A formula for the Fredholm coefficients and their valuation

In Section 3.1, we introduced the splitting function $F(s)$, the matrix $\mathcal{G}$ associated with the Dwork operator, and the Fredholm determinant $\det(1-\mathcal{G}s)$, with defined expressions

$$F(s)=\sum_{n\in\mathbb{Z}}G_{n}s^{n},\quad\mathcal{G}=(G_{pi-j})_{i,j\in\mathbb{Z}},\mbox{ and }\det(1-\mathcal{G}s)=1+\sum_{k=1}^{\infty}C_{k}s^{k}.$$

(See equation (9), (11), and Proposition 3.3, respectively.) These coefficients $G_{n}$ and $C_{k}$ lie in the ring of integers of $\mathbb{Q}_{q}(\zeta_{p})$.

In this section, we replace the specific choice of coefficients $a_{i}\in\mathbb{F}_{q}$ with free variables $A_{i}$. The analogue of the coefficients $G_{n}$ of $F(s)$ will be denoted by $\mathbf{G}_{n}$, while the analogue of $C_{k}$ will be $\mathbf{C}_{k}$. Both $\mathbf{G}_{n}$ and $\mathbf{C}_{k}$ will then be power series in a Tate algebra with coefficients in $(\mathbb{Z}_{p}\cap\mathbb{Q})[\gamma]$, where $\gamma$ denotes a root of the logarithm of the $p$-adic Artin-Hasse exponential function $E_{p}(s)$ with valuation $(p-1)^{-1}$. We can then assign the Gauss norm to this algebra, inherited from the $p$-adic valuation on the base field. We will develop the structure of these coefficients in this section, and express a formula for their valuations in the language developed in Section 2.

### 4.1. Expressions in the coefficient space

Inherit all notation from Section 3.1. In this first subsection, we develop the domain space by replacing the coefficients of $f$ with variables. We fix the bounds $d_{1}$ and $d_{2}$ on the negative and positive exponents of $f$, respectively. Assume both $d_{1}$ and $d_{2}$ are positive integers coprime to $p$.

Define free variables $A_{i}$ for $i\in I_{0}$, and let $A=(A_{i})_{i\in I_{0}}$. We define the power series

$$F_{A}(s)=\prod_{i\in I_{0}}E_{p}(A_{i}\gamma s^{i})=\sum_{n=-\infty}^{\infty}\mathbf{G}_{n}s^{n}.$$

It follows from Proposition 4.1 below that each $\mathbf{G}_{n}=\mathbf{G}_{n}(A)$ is a power series in the Tate algebra $\mathbb{Z}_{p}[\gamma]\left<A\right>$ equipped with the standard Gauss norm, and that all coefficients are in $\mathbb{Q}[\gamma]$. For any particular $f=\sum_{i\in I_{0}}a_{i}x^{i}$ with coefficients in $\mathbb{F}_{q}$, we have

$$\mathbf{G}_{n}(\widehat{a})=G_{n}$$

from Section 3.1, where $\widehat{a}=(\widehat{a}_{i})_{i\in I_{0}}$.

To describe $\mathbf{G}_{n}$ structurally, we recall Definition 2.1 from Section 2.1. A representation of an integer $n$ in our context is a tuple $\mathbf{t}=(t_{i})_{i\in I_{0}}\in\mathbb{Z}_{\geq 0}^{I_{0}}$ for which $n=\sum_{i\in I_{0}}t_{i}i$. The value $M(n)$ denotes the smallest possible value of $|\mathbf{t}|=\sum_{i}t_{i}$ among all representations of $n$, and a representation of $n$ that achieves the minimum value is called a solution for $n$.

Let $\mathcal{T}(n)$ denote the set of all representations of $n$, and let $\Sol(n)$ denote the set of all solutions for $n$.

###### Proposition 4.1.

Let $E_{p}(s)=\sum_{m=0}^{\infty}\beta_{m}s^{m}$. For every $n\in\mathbb{Z}$, we have

$$\mathbf{G}_{n}=\sum_{\mathbf{t}\in\mathcal{T}(n)}\left(\prod_{i\in I_{0}}\beta_{t_{i}}\right)\gamma^{|\mathbf{t}|}A^{\mathbf{t}},$$

where $A^{\mathbf{t}}$ denotes the monomial $\prod_{i\in I_{0}}A_{i}^{t_{i}}$. Moreover, we have $v_{p}(\mathbf{G}_{n})\geq\frac{M(n)}{p-1}$, and if $-pd_{1}<n<pd_{2}$, then $v_{p}(\mathbf{G}_{n})=\frac{M(n)}{p-1}$.

###### Proof.

The expression for $\mathbf{G}_{n}$ is obtained by collecting the coefficients in (16). The inequality $v_{p}(\mathbf{G}_{n})\geq\frac{M(n)}{p-1}$ is an immediate corollary to this expression, since $\prod_{i\in I_{0}}\beta_{t_{i}}$ is a $p$-adic integer.

Suppose $-pd_{1}<n<pd_{2}$. Assume first that $n>0$. Consider the solution $\mathbf{t}^{+}\in\Sol(n)$, as given in Lemma 2.2. Since $n<pd_{2}$, $t^{+}_{d_{2}}=\left\lfloor n/d_{2}\right\rfloor<p$, and thus $t^{+}_{j}<p$ for all $j\in I_{0}$. It follows that $\prod_{i\in I_{0}}\beta_{t^{+}_{i}}$ is a $p$-adic unit, as $\beta_{j}=\frac{1}{j!}\in\mathbb{Z}_{p}^{\times}$ for all $j<p$. Therefore the coefficient of $A^{\mathbf{t}^{+}}$ in $\mathbf{G}_{n}$ has valuation $\frac{M(n)}{p-1}$, and so $v_{p}(\mathbf{G}_{n})=\frac{M(n)}{p-1}$.

If $n<0$, the proof is similar. The components of the solution $\mathbf{t}^{+}$ will all be less than $p$, and thus the coefficient of $A^{\mathbf{t}^{+}}$ divided by $\gamma^{M(n)}$ will be a $p$-adic unit, and so $v_{p}(\mathbf{G}_{n})=\frac{M(n)}{p-1}$. Finally, if $n=0$, then the constant coefficient of $\mathbf{G}_{0}$ is equal to $1$, so the equality is immediate. ∎

Next we extend the coefficients $C_{k}$ in Proposition 3.3 into our coefficient space. For every integer $k\geq 1$, we define

$$\mathbf{C}_{k}(A)\coloneqq(-1)^{k}\sum_{(\mathcal{I},\sigma)}\sgn(\sigma)\prod_{\ell\in\mathcal{I}}\mathbf{G}_{p\ell-\sigma\ell}(A),$$

where $\sum_{(\mathcal{I},\sigma)}$ ranges over all pairs $(\mathcal{I},\sigma)$ of sets $\mathcal{I}\in\binom{\mathbb{Z}}{k}$ and permutations $\sigma$ of $\mathcal{I}$. We once again have that $\mathbf{C}_{k}$ lies in the Tate algebra $\mathbb{Z}_{p}[\gamma]\left<A\right>$, and its coefficients lie in $\mathbb{Q}[\gamma]$. Moreover, for a particular $f=\sum_{i\in I_{0}}a_{i}x^{i}$,

$$\mathbf{C}_{k}(\widehat{a})=C_{k},$$

where $C_{k}$ is the coefficient in Proposition 3.3, and $\widehat{a}=(\widehat{a}_{i})_{i\in I_{0}}$.

Our goal is to establish a precise value for $v_{p}(\mathbf{C}_{k})$, which we will do in Corollary 4.4.

### 4.2. Isolating terms of minimal valuation

We next isolate the terms in $\mathbf{C}_{k}$ with lowest valuation. Note that for every $n\in\mathbb{Z}$, by Proposition 4.1 we may express $\mathbf{G}_{n}$ as a formal power series over $\gamma$. Namely,

$$\mathbf{G}_{n}=\sum_{v=0}^{\infty}\mathbf{G}_{n,v}\gamma^{v},$$

where

$$\mathbf{G}_{n,v}=\sum_{\begin{subarray}{c}\mathbf{t}\in\mathcal{T}(n)\\ |\mathbf{t}|=v\end{subarray}}\left(\prod_{i\in I_{0}}\beta_{t_{i}}\right)A^{\mathbf{t}}.$$

Note that $\mathbf{G}_{n,v}=0$ for all $v<M(n)$. Let

$$\mathbf{G}_{n}^{\circ}\coloneqq\mathbf{G}_{n,M(n)}=\sum_{\mathbf{t}\in\Sol(n)}\left(\prod_{i\in I_{0}}\beta_{t_{i}}\right)A^{\mathbf{t}}.$$

Note that $\Sol(n)$ is a finite set, since there are only finitely many tuples $(t_{i})_{i\in I_{0}}$ of nonnegative integers that sum to a fixed integer. Therefore, $\mathbf{G}_{n}^{\circ}$ is a homogeneous polynomial of total degree $M(n)$ in $(\mathbb{Z}_{p}\cap\mathbb{Q})[A]$. It is also nonzero, since every $\beta_{t_{i}}$ is nonzero.

For each $k\geq 1$, we may similarly express $\mathbf{C}_{k}$ as a power series over $\gamma$:

$$\mathbf{C}_{k}=\sum_{v=0}^{\infty}\mathbf{C}_{k,v}\gamma^{v},$$

where $\mathbf{C}_{k,v}$ denotes the collection of monomials in $\mathbf{C}_{k}$ with total degree $v$, after factoring out the common term $\gamma^{v}$.

Here we recall the notation from Definition 2.4 — namely $S^{p}(k)$. This is equal to the minimum possible value of $\sum_{\ell\in\mathcal{I}}M(p\ell-\sigma\ell)$, as $\mathcal{I}$ and $\sigma$ vary over the same parameter space as in (17). Let $\mathbf{\Sigma}_{k}^{p}=\left\{(\mathcal{I},\sigma)\mid\sum_{\ell\in\mathcal{I}}M(p\ell-\sigma\ell)=S^{p}(k)\right\}$. Then we may define, analogous to $\mathbf{G}_{n}^{\circ}$, the term

$$\mathbf{C}_{k}^{\circ}\coloneqq(-1)^{k}\sum_{(\mathcal{I},\sigma)\in\mathbf{\Sigma}_{k}^{p}}\sgn(\sigma)\prod_{\ell\in\mathcal{I}}\mathbf{G}_{p\ell-\sigma\ell}^{\circ}.$$

By unraveling the expressions of $\mathbf{C}_{k,v}$ and $\mathbf{G}_{n}$, one finds that $\mathbf{C}_{k,v}=0$ for all $v<S^{p}(k)$, that $\mathbf{C}_{k,S^{p}(k)}=\mathbf{C}_{k}^{\circ}$, and that $\mathbf{C}_{k}^{\circ}$ is a homogeneous polynomial of total degree $S^{p}(k)$ in $(\mathbb{Z}_{p}\cap\mathbb{Q})[A]$.

We summarize this observation with a proposition.

###### Proposition 4.2.

Suppose $k\geq 1$ and $p>2D$. Then $v_{p}(\mathbf{C}_{k})\geq(p-1)^{-1}S^{p}(k)$. If $\mathbf{C}_{k}^{\circ}$ is a nonzero polynomial modulo $p$, then $v_{p}(\mathbf{C}_{k})=(p-1)^{-1}S^{p}(k)$. ∎

We can therefore establish a formula for $v_{p}(\mathbf{C}_{k})$ by establishing that $\mathbf{C}_{k}^{\circ}$ is nonzero modulo $p$. In order to accomplish this, we will rely heavily on many results from Section 2 to isolate a nonzero term.

### 4.3. A nonzero term in $\mathbf{C}_{k}^{\circ}$

Assume $p>2D$ throughout this subsection. Recall the combinatorial cost polygon $\GL(d_{1},d_{2},p)$ from Definition 2.5, along with the set $V_{p}$ of abscissae of internal vertices of the polygon. By Corollary 2.13, an internal point $k$ lies in $V_{p}$ if and only if there is a unique $\mathcal{I}\in\binom{\mathbb{Z}}{k}$ for which $S^{p}(k)=S^{p}(\mathcal{I})$.

When $k\in V_{p}$, therefore, the formula for $\mathbf{C}_{k}^{\circ}$ loses one layer of complexity. Because only one minimizing set exists, (20) can be expressed as

$$\mathbf{C}_{k}^{\circ}=(-1)^{k}\sum_{\sigma\in\mathbf{\Sigma}^{p}(\mathcal{I})}\sgn(\sigma)\prod_{\ell\in\mathcal{I}}\mathbf{G}_{p\ell-\sigma\ell}^{\circ},$$

where $\mathbf{\Sigma}^{p}(\mathcal{I})=\{\sigma\in\Sym(\mathcal{I})\mid\sum_{\ell}M(p\ell-\sigma\ell)=S^{p}(\mathcal{I})=S^{p}(k)\}$.

Recall the total ordering $\mathcal{O}$ on the set $\mathbb{Z}_{\geq 0}^{I_{0}}$ from Section 2.3. This ordering compares the sum of the coordinates first, then follows a reverse lexicographic order with coordinates ordered (from smallest to largest) $1,\dots,d_{2}$, then $-1,\dots,-d_{1}$. See Definition 2.15 for the complete formal definition. Extend $\mathcal{O}$ to the set of monomials in $\mathbb{Z}_{p}\left<A\right>$ in the natural way.

###### Proposition 4.3.

If $p>2D$ and $k\in V_{p}$, then $\mathbf{C}_{k}^{\circ}\not\equiv 0\pmod{p}$.

###### Proof.

Since $k\in V_{p}$, there is a unique minimizing set $\mathcal{I}\in\binom{\mathbb{Z}}{k}$, and thus we can express $\mathbf{C}_{k}^{\circ}$ as in (21). Let $\Sol(\mathcal{I},\sigma)=\prod_{\ell\in\mathcal{I}}\Sol(p\ell-\sigma\ell)$. Then by Lemma 2.16,

$$\min_{(\mathbf{t}_{\ell})\in\Sol(\mathcal{I},\sigma)}\sum_{\ell\in\mathcal{I}}\mathbf{t}_{\ell}=\sum_{\ell\in\mathcal{I}}\mathbf{t}_{\ell}^{+},$$

where $\mathbf{t}_{\ell}^{+}$ denotes the solution to $p\ell-\sigma\ell$ given by Lemma 2.2, and the minimum is under the ordering $\mathcal{O}$. Moreover, the minimum is uniquely achieved at the tuple $(\mathbf{t}_{\ell}^{+})_{\ell\in\mathcal{I}}$.

By Proposition 2.11, $\mathcal{I}$ is of the form $\{-k_{1},\dots,k_{2}\}$ for some $-d_{1}\leq-k_{1}\leq 0\leq k_{2}\leq d_{2}$, and by Lemma 2.17, there is a unique permutation $\tau$ for which

$$\mathbf{T}_{\mathcal{O}}\coloneqq\sum_{\ell\in\mathcal{I}}\mathbf{t}^{+}(p\ell-\tau\ell)$$

is minimal under $\mathcal{O}$. Its minimality implies $\tau\in\mathbf{\Sigma}^{p}(\mathcal{I})$, and its uniqueness implies that the coefficient of $A^{\mathbf{T}_{\mathcal{O}}}$ in $\mathbf{C}_{k}^{\circ}$ is given by

$$D_{\mathcal{O}}\coloneqq(-1)^{k}\sgn(\tau)\prod_{\ell\in\mathcal{I}}\prod_{i\in I_{0}}\beta_{(\mathbf{t}^{+}(p\ell-\tau\ell))_{i}}.$$

For ease of notation, fix $\ell\in\mathcal{I}$, and let $\mathbf{t}^{+}(p\ell-\tau\ell)=(t_{i})_{i}$. If $i=-d_{1}$ and $\ell<0$, then $t_{i}=\left\lfloor\frac{p\ell-\tau\ell}{-d_{1}}\right\rfloor\leq\left\lfloor\frac{(p-1)d_{1}}{d_{1}}\right\rfloor=p-1$, so $\beta_{t_{i}}$ is a $p$-adic unit. (Recall that $\beta_{m}$ denotes the coefficient of $x^{m}$ in the Artin-Hasse exponential $E_{p}(x)$). Similarly, we find that $t_{i}\leq p-1$ if $i=d_{2}$ and $\ell>0$. In all other cases, $t_{i}=0$ or $t_{i}=1$, and $\beta_{0}=\beta_{1}=1$. Thus, $D_{\mathcal{O}}$ is a $p$-adic unit, and our proof is complete. ∎

###### Corollary 4.4.

Suppose $p>2D$ and $k\in V_{p}$. Then for any tuple $z=(z_{i})_{i\in I_{0}}$ of integral elements in $\overline{\mathbb{Q}}_{p}$, we have

$$v_{p}(\mathbf{C}_{k}(z))=\frac{S^{p}(k)}{p-1}\iff\mathbf{C}_{k}^{\circ}(z)\not\equiv 0\pmod{\mathfrak{m}_{\overline{\mathbb{Q}}_{p}}},$$

where $\mathfrak{m}_{\overline{\mathbb{Q}}_{p}}$ denotes the unique maximal ideal in ${\mathcal{O}}_{\overline{\mathbb{Q}}_{p}}$.

###### Proof.

By Proposition 4.3, $\mathbf{C}_{k}^{\circ}\not\equiv 0\pmod{p}$. This establishes $\mathbf{C}_{k}^{\circ}\neq 0$ . By Proposition 4.2, it now follows that $v_{p}(\mathbf{C}_{k})=(p-1)^{-1}S^{p}(k)$, The equivalence follows immediately from the definition of $\mathbf{C}_{k}^{\circ}$. ∎

### 4.4. A $p$-independent factorization lemma

When a particular Laurent polynomial $f=\sum_{i\in I_{0}}a_{i}x^{i}\in\mathbb{F}_{q}[x^{\pm 1}]$ is chosen, and the Teichmüller lifts $\widehat{a}=(\widehat{a}_{i})_{i\in I_{0}}$ of the coefficients are substituted for $A$, the expression $\mathbf{C}_{k}(\widehat{a})$ gives the coefficient $C_{k}$ of $s^{k}$ in the Fredholm determinant $\det(1-\mathcal{G}s)$ associated with $f$, where

$$\mathcal{G}=(G_{pi-j})_{i,j\in\mathbb{Z}}=(\mathbf{G}_{pi-j}(\widehat{a}))_{i,j\in\mathbb{Z}}.$$

Therefore, by Corollary 4.4, $v_{p}(C_{k})\geq\frac{S^{p}(k)}{p-1}$, with equality if and only if $\overline{\mathbf{C}_{k}^{\circ}}(a)\neq 0$.

Recall the polygon $\GL(d_{1},d_{2},p)$ from Definition 2.5. Consider the product

$$\mathbf{C}^{p}(A)=\prod_{k\in V_{p}}\mathbf{C}_{k}^{\circ}(A).$$

Since $\mathbf{C}_{k}^{\circ}$ has nonzero reduction modulo $p$ for every $k\in V_{p}$, $\mathbf{C}^{p}(A)$ is a nonzero homogeneous polynomial as well, and with coefficients in $\mathbb{Q}\cap\mathbb{Z}_{p}$. Moreover, $\overline{\mathbf{C}^{p}}(a)\neq 0$ if and only if $v_{p}(C_{k})=\frac{S^{p}(k)}{p-1}$ for all $k\in V_{p}$. In Section 5, we will show that these are precisely the conditions needed to achieve the generic Newton polygon for $L^{*}(f;s)$.

In fact, we can already prove more about $\mathbf{C}^{p}$. At the cost of asking $p$ to be slightly larger if necessary, we can actually assert that the polynomial $\mathbf{C}^{p}$ decomposes into a simple monomial component that depends on $p$, and an elaborate homogeneous component that doesn’t, in the sense illustrated by the following lemma:

###### Lemma 4.5.

Let $r\in(\mathbb{Z}/D\mathbb{Z})^{\times}$. Then there exists a nonzero homogeneous polynomial $H^{(r)}(A)\in\mathbb{Q}[A]$ such that, for any prime $p>\max\{2D,d_{1}^{2},d_{2}^{2}\}$ with $p\equiv r\pmod{D}$, $H^{(r)}\in(\mathbb{Z}_{p}\cap\mathbb{Q})[A]$ and

$$\mathbf{C}^{p}(A)\equiv U_{p}(A)\cdot H^{(r)}(A)\pmod{p},$$

where

$$U_{p}(A)=u_{p}A_{-d_{1}}^{e_{p,-}}A_{d_{2}}^{e_{p,+}},\qquad u_{p}\in\mathbb{Z}_{p}^{\times}\cap\mathbb{Q},\quad e_{p,\pm}\in\mathbb{Z}_{\geq 0}.$$

###### Proof.

We first record a uniform form of the minimal-representation expansion. Let $(z)_{v}=z(z-1)\cdots(z-v+1)$ denote the falling factorial of $z$ over $v$ iterations, with $(z)_{0}=1$.

Let $\Delta$, $d$ be integers satisfying $0\leq\Delta<d$. For nonnegative integers $v$ and $n$, let $\mathcal{T}_{v}(n)$ denote the set of nonnegative integer tuples $\mathbf{u}=(u_{1},\dots,u_{v})\in\mathbb{Z}_{\geq 0}^{v}$ for which $\sum_{i=1}^{v}u_{i}i=n$, with the convention $\mathcal{T}_{0}(0)=\{()\}$ and $\mathcal{T}_{0}(n)=\varnothing$ for positive $n$. We define

$$P_{d,\Delta}(z;B_{1},\dots,B_{d})\coloneqq\sum_{\mathbf{u}\in\mathcal{T}_{d-1}(\Delta)}\frac{(z)_{|\mathbf{u}|}}{\prod_{i=1}^{d-1}u_{d-i}!}B_{d}^{d-1-|\mathbf{u}|}\prod_{i=1}^{d-1}B_{i}^{u_{d-i}}.$$

Because $0\leq\Delta<d$, $P_{d,\Delta}$ is a homogeneous degree $d-1$ polynomial in the variables $B_{1},\dots,B_{d}$.

Choose $N$ to be a nonzero integer for which $d-1\leq M(N)<p$, where we set $d=d_{1}$ if $N<0$ and $d=d_{2}$ if $N>0$. Then for any $\mathbf{t}=(t_{i})\in\Sol(N)$, the coefficient $\beta_{t_{i}}$ of $s^{t_{i}}$ in the Artin-Hasse exponential function $E_{p}(s)$ is equal to $(t_{i})!^{-1}$. Thus, combining Lemma 2.3 with (18), we obtain

$$\mathbf{G}_{N}^{\circ}(A)=\frac{A_{\varepsilon d}^{M(N)-d+1}}{M(N)!}P_{d,\Delta_{N}}(M(N);A_{\varepsilon 1},\dots,A_{\varepsilon d}),$$

where $\Delta_{N}=dM(N)-|N|$ and $\varepsilon=\sgn(N)$.

Let $r\in(\mathbb{Z}/D\mathbb{Z})^{\times}$, and for $i\in\{1,2\}$, let $r_{i}$ denote the image of $r$ in $(\mathbb{Z}/d_{i}\mathbb{Z})^{\times}$. Let $p>\max\{2D,d_{1}^{2},d_{2}^{2}\}$ be a prime congruent to $r$ modulo $D$. By Corollary 2.12, the set $V_{p}$ depends only on $r$, as do the unique minimizing intervals $\mathcal{I}=\{-k_{1},\dots,k_{2}\}$ for each $k\in V_{p}$. Thus we notate $V_{p}$ as $V_{r}$ for the remainder of this proof, and fix such a $k$ and $\mathcal{I}=\{-k_{1},\dots,k_{2}\}$. For every nonzero $\ell\in\mathcal{I}$, we set

$$(\varepsilon_{\ell},\delta_{\ell},\kappa_{\ell},\rho_{\ell})=\begin{cases}(\phantom{-}1,d_{2},k_{2},r_{2})&if \(\ell>0\)\\ (-1,d_{1},k_{1},r_{1})&if \(\ell<0\).\end{cases}$$

Now set

$$e_{\ell}=[\kappa_{\ell}-\rho_{\ell}\cdot|\ell|]_{\delta_{\ell}},\quad m_{\ell}=\frac{e_{\ell}+p|\ell|-\kappa_{\ell}}{\delta_{\ell}},\quad c_{\ell}=\frac{e_{\ell}-\kappa_{\ell}}{\delta_{\ell}}.$$

Note that $e_{\ell}$ and $m_{\ell}$ are integers, $c_{\ell}\in\mathbb{Z}_{p}\cap\mathbb{Q}$, and $m_{\ell}\equiv c_{\ell}\pmod{p}$. Moreover, the bound on $p$, along with the inequality $|\ell|\leq\kappa_{\ell}\leq\delta_{\ell}$, gives $\delta_{\ell}-1\leq m_{\ell}<p$.

Note that, as argued in Remark 2.7, the set $\mathbf{\Sigma}^{p}(\mathcal{I})$ only depends on $r$. We emphasize this by writing $\mathbf{\Sigma}^{r}(\mathcal{I})$ in place of $\mathbf{\Sigma}^{p}(\mathcal{I})$. If $\sigma\in\mathbf{\Sigma}^{r}(\mathcal{I})$, then by Proposition 2.6, $M(p\ell-\sigma\ell)=\left\lceil\frac{p|\ell|-\kappa_{\ell}}{\delta_{\ell}}\right\rceil=m_{\ell}$. Now set

$$\Delta_{\ell,\sigma}=\delta_{\ell}m_{\ell}-|p\ell-\sigma\ell|=e_{\ell}-\kappa_{\ell}+\varepsilon_{\ell}\sigma\ell\in\{0,\dots,\delta_{\ell}-1\}.$$

Notice that $\Delta_{\ell,\sigma}$ does not depend on $p$, even though $\Delta_{p\ell-\sigma\ell}=\Delta_{\ell,\sigma}$.

Since $\delta_{\ell}-1\leq m_{\ell}<p$, we can apply (24) to (20) and reduce modulo $p$ to obtain

$$\mathbf{C}_{k}^{\circ}(A)\equiv U_{p,k}(A)H_{k}^{(r)}(A)\pmod{p},$$

where

$$U_{p,k}(A)=\prod_{\ell\in\mathcal{I}\setminus\{0\}}\frac{A_{\varepsilon_{\ell}\delta_{\ell}}^{m_{\ell}-\delta_{\ell}+1}}{m_{\ell}!}$$

and

$$H_{k}^{(r)}(A)=(-1)^{k}\sum_{\sigma\in\mathbf{\Sigma}^{r}(\mathcal{I})}\sgn(\sigma)\prod_{\ell\in\mathcal{I}\setminus\{0\}}P_{\delta_{\ell},\Delta_{\ell,\sigma}}(c_{\ell},A_{\varepsilon_{\ell}1},\dots,A_{\varepsilon_{\ell}\delta_{\ell}}).$$

We see that $H_{k}^{(r)}(A)$ does not depend on $p$, and it is homogeneous of degree $k_{1}(d_{1}-1)+k_{2}(d_{2}-1)$, and has rational coefficients that are $p$-integral. The factor $U_{p,k}(A)$ is a monomial exclusively in $A_{-d_{1}}$ and $A_{d_{2}}$ and the coefficient is a $p$-adic unit. Setting $U_{p}(A)=\prod_{k\in V_{r}}U_{p,k}(A)$ and $H^{(r)}(A)=\prod_{k\in V_{r}}H_{k}^{(r)}(A)$ implies the factorization congruence

$$\mathbf{C}^{p}(A)\equiv U_{p}(A)\cdot H^{(r)}(A)\pmod{p}.$$

Note that this congruence itself implies that $H^{(r)}$ is nonzero, since $\mathbf{C}^{p}$ is nonzero modulo $p$ by Corollary 4.4. Therefore the lemma is proven. ∎

###### Remark 4.6 (Cross-sign minimizing permutations).

The positive and negative components of a Laurent polynomial do not, in general, contribute independently to the minimal terms of the Fredholm determinant. For example, let $d_{1}=d_{2}=3$ and $p=11$. For $k=3$, the unique minimizing index set is $\mathcal{I}=\{-1,0,1\}$, with $S^{11}(3)=8$. Both the identity permutation and the transposition $\sigma=(-1\;\;1)$, fixing $0$, attain this minimum:

$$M(-10)+M(10)=M(-12)+M(12)=8.$$

In particular, the latter minimizing permutation does not preserve signs.

The two permutations contribute with opposite signs to the minimal homogeneous component, giving

$$\mathbf{C}_{3}^{\circ}=-\mathbf{G}_{-10}^{\circ}\mathbf{G}_{10}^{\circ}+\mathbf{G}_{-12}^{\circ}\mathbf{G}_{12}^{\circ}=-P_{-}P_{+}+\frac{A_{-3}^{4}A_{3}^{4}}{(4!)^{2}},$$

where

$$P_{\pm}=\frac{A_{\pm 3}^{3}A_{\pm 1}}{3!}+\frac{A_{\pm 3}^{2}A_{\pm 2}^{2}}{(2!)^{2}}.$$

Thus $\mathbf{C}_{3}^{\circ}$ cannot be expressed as the product of a polynomial in the negative-indexed variables and a polynomial in the positive-indexed variables.

In this example, $V_{11}=\{1,3,5\}$, with

$$\mathbf{C}_{1}^{\circ}=-1,\qquad\mathbf{C}_{5}^{\circ}=-\frac{A_{-3}^{10}A_{3}^{10}}{(3!7!)^{2}}.$$

Hence the genericity polynomial $\mathbf{C}^{11}$ likewise does not separate into independent positive and negative factors. This demonstrates why the two-pole case we are studying in this paper does not follow simply by combining the corresponding one-pole constructions.

###### Example 4.7.

We shall compute $H^{(r)}=H^{(r)}_{1}H^{(r)}_{3}H^{(r)}_{5}$ for the example given in Remark 4.6. For $k=1$, we have $\mathcal{I}=\{0\}$, so $H_{1}^{(r)}=-1$.

For $k=3$, $\mathcal{I}=\{-1,0,1\}$, we have $c_{-1}=c_{1}=\frac{1}{3}$. There are two minimizing permutations $\sigma_{1}=\id$ and $\sigma_{2}=(-1\;\;1)$. They give $\Delta_{-1,\sigma_{1}}=\Delta_{1,\sigma_{1}}=2$ and $\Delta_{-1,\sigma_{2}}=\Delta_{1,\sigma_{2}}=0$. Thus,

$$\displaystyle H_{3}^{(r)} \displaystyle=-P_{3,2}(\frac{1}{3},A_{-1},A_{-2},A_{-3})P_{3,2}(\frac{1}{3},A_{1},A_{2},A_{3})$$

$$\displaystyle\quad+P_{3,0}(\frac{1}{3},A_{-1},A_{-2},A_{-3})P_{3,0}(\frac{1}{3},A_{1},A_{2},A_{3})$$

$$\displaystyle=-\left(-\frac{1}{9}A_{-2}^{2}+\frac{1}{3}A_{-1}A_{-3}\right)\left(-\frac{1}{9}A_{2}^{2}+\frac{1}{3}A_{1}A_{3}\right)$$

$$\displaystyle\quad+A_{-3}^{2}A_{3}^{2}.$$

For $k=5$, the permutation $\sigma=(1\;\;2)(-1\;\;-2)$ is the only minimizing permutation. We have $\Delta_{\ell,\sigma}=0$ for all $\ell\in\mathcal{I}\setminus\{0\}$, and for any $c$, $P_{3,0}(c,B_{1},B_{2},B_{3})=B_{3}^{2}$. Thus

$$H_{5}^{(r)}=-A_{-3}^{4}A_{3}^{4}.$$

This yields

$$H^{(r)}=\frac{1}{81}A_{-3}^{4}A_{3}^{4}\left(81A_{-3}^{2}A_{3}^{2}-\left(3A_{-1}A_{-3}-A_{-2}^{2}\right)(3A_{1}A_{3}-A_{2}^{2})\right).$$

## 5. Genericity of the Fredholm determinant for field extensions

In this brief section, we prove a proposition that effectively reduces the generic condition to the base field case.

Recall the value $S^{p}(k)$ from Section 2.2. Also recall the combinatorial cost polygon $\GL(d_{1},d_{2},p)$ from Definition 2.5. When $p>2D$, we have by Corollary 2.13 that $k\in V_{p}$ if and only if $S^{p}(\mathcal{I})=S^{p}(k)$ for a unique $\mathcal{I}\in\binom{\mathbb{Z}}{k}$.

We argued in Section 4.4 that for sufficiently large $p$, $\GL(d_{1},d_{2},p)$ is the generic polygon for the Fredholm determinant $\det(1-\mathcal{G}s)$ defined in Section 3.1. We wish to establish $\GL(d_{1},d_{2},p)$ to be the generic Newton polygon for the $L$-function $L^{*}(f;s)$ as well. But (14) connects the Newton polygon of $L^{*}(f;s)$ with the product matrix $[\mathcal{G},\tau,b]=\mathcal{G}^{\tau^{b-1}}\cdots\mathcal{G}^{\tau}\mathcal{G}$ given in (12), where $\tau$ is the lift of the Frobenius. Therefore we must connect the Newton polygon of the Fredholm determinant of $[\mathcal{G},\tau,b]$ with that of $\mathcal{G}$, and then with $\GL(d_{1},d_{2},p)$. We establish this connection in the proposition below.

###### Proposition 5.1.

Assume $p>2D$. Let $q=p^{b}$, and let $\tau$ denote the lift of the Frobenius automorphism on $\mathbb{F}_{q}$ to $\mathbb{Q}_{q}(\zeta_{p})$, extended to fix $\zeta_{p}$. Let $a=(a_{i})_{i\in I_{0}}\in\mathbb{F}_{q}^{I_{0}}$, where $I_{0}=\{-d_{1},\dots,d_{2}\}\setminus\{0\}$, and suppose $a_{-d_{1}}a_{d_{2}}\neq 0$. For every $N\in\mathbb{Z}$, set $G_{N}={\mathbf{G}}_{N}(\widehat{a})$, and define $\mathcal{G}=(G_{pi-j})_{i,j\in\mathbb{Z}}$ and $[\mathcal{G},\tau,b]=\mathcal{G}^{\tau^{b-1}}\cdots\mathcal{G}^{\tau}\mathcal{G}$.

Then

$$\NP_{q}(\det(1-[\mathcal{G},\tau,b]s))\big|_{[0,d_{1}+d_{2}]}\geq\GL(d_{1},d_{2},p).$$

Moreover, equality holds if and only if $v_{p}(C_{k})=\frac{S^{p}(k)}{p-1}$ for all $k\in V_{p}$.

###### Proof.

A Cauchy-Binet–type argument produces the following result.

###### Lemma 5.2 (Cauchy-Binet).

For every $m\in\mathbb{Z}/b\mathbb{Z}$, let $A_{m}$ be a nuclear matrix expressed with a formal basis $\{e_{i}\}_{i\in\mathbb{Z}}$, and let $P=A_{b-1}A_{b-2}\cdots A_{0}$, and let

$$\det(1-Ps)=1+P_{1}s+P_{2}s^{2}+\dots.$$

Then for every $k\geq 1$,

$$P_{k}=(-1)^{k}\sum_{\mathcal{I}_{0},\dots,\mathcal{I}_{b-1}\in\binom{\mathbb{Z}}{k}}\prod_{m\in\mathbb{Z}/b\mathbb{Z}}\det((A_{m})_{\mathcal{I}_{m},\mathcal{I}_{m-1}}),$$

where $(A_{m})_{\mathcal{I}_{m},\mathcal{I}_{m-1}}$ denotes the submatrix of $A_{m}$ with rows indexed by $\mathcal{I}_{m}$ and columns indexed by $\mathcal{I}_{m-1}$.

The proof involves a routine argument using finite truncations, leveraging the convergence of the Fredholm expansion of the product $P$. We omit the details here.

Assume $1\leq k\leq d_{1}+d_{2}$, and let $D_{k}$ denote the coefficient of $s^{k}$ in $\det(1-[\mathcal{G},\tau,b]s)$. By Lemma 5.2, we have that

$$v_{p}(D_{k})\geq\min_{\mathcal{I}_{0},\dots,\mathcal{I}_{b-1}}\sum_{m\in\mathbb{Z}/b\mathbb{Z}}v_{p}(\det(\mathcal{G}^{\tau^{m}}_{\mathcal{I}_{m},\mathcal{I}_{m-1}})),$$

with equality if there is a unique tuple $(\mathcal{I}_{m})_{m\in\mathbb{Z}/b\mathbb{Z}}$ that achieves the minimum. Note that in general, $v_{p}(\det(N))=v_{p}(\det(N^{\tau^{i}}))$ for any finite square matrix $N$, since $v_{p}$ is preserved under automorphism, so we restrict our attention to $k\times k$ minors of $\mathcal{G}$ in the argument that follows. For $\mathcal{I},\mathcal{J}\in\binom{\mathbb{Z}}{k}$, let $\Delta[\mathcal{I},\mathcal{J}]=v_{p}(\det(\mathcal{G}_{\mathcal{I},\mathcal{J}}))$.

Choose any tuple $(\mathcal{I}_{m})\in\binom{\mathbb{Z}}{k}^{\mathbb{Z}/b\mathbb{Z}}$. Then

$$\det(\mathcal{G}_{\mathcal{I}_{m},\mathcal{I}_{m-1}})=\sum_{\sigma}\sgn(\sigma)\prod_{\ell\in\mathcal{I}_{m}}G_{p\ell-\sigma\ell},$$

where $\sum_{\sigma}$ ranges over all bijections $\sigma:\mathcal{I}_{m}\to\mathcal{I}_{m-1}$. Thus, we have by an application of Proposition 4.1 that

$$\Delta[\mathcal{I}_{m},\mathcal{I}_{m-1}]\geq\min_{\sigma}\sum_{\ell\in\mathcal{I}_{m}}\frac{M(p\ell-\sigma\ell)}{p-1}=\frac{S^{p}(\mathcal{I}_{m},\mathcal{I}_{m-1})}{p-1},$$

where $S^{p}(\mathcal{I}_{m},\mathcal{I}_{m-1})$ is equal to the minimum value of $\sum_{\ell\in\mathcal{I}_{m}}M(p\ell-\sigma\ell)$ as $\sigma$ varies over all bijections $\mathcal{I}_{m}\to\mathcal{I}_{m-1}$. After combining the above inequalities, we have by Proposition 2.14 that $v_{p}(D_{k})\geq(bS^{p}(k))/(p-1)$, or, after normalization,

$$v_{q}(D_{k})\geq\frac{S^{p}(k)}{p-1}.$$

These coefficient bounds suffice to establish the claimed inequality for the full Newton polygon — that is, $\NP_{q}(\det(1-[\mathcal{G},\tau,b]s))|_{[0,d_{1}+d_{2}]}\geq\GL(d_{1},d_{2},p)$. Indeed, by Proposition 3.2 and (14), the Newton polygon of $\det(1-[\mathcal{G},\tau,b]s)$ agrees on $[0,d_{1}+d_{2}]$ with that of $L^{*}(f;s)$, which has slopes in $[0,1]$ and endpoint $(d_{1}+d_{2},(d_{1}+d_{2})/2)$. As we verify below, $\GL(d_{1},d_{2},p)$ has the same endpoint, and its slopes are at most $1$ by Corollary 2.13. Thus, coefficients of degree greater than $d_{1}+d_{2}$ cannot lower the Newton polygon beneath $\GL(d_{1},d_{2},p)$ on the specified interval, and the preceding inequalities establish the claim.

Let $k\in V_{p}$. By Corollary 2.13, there must be a unique $\mathcal{I}\in\binom{\mathbb{Z}}{k}$ for which $S^{p}(\mathcal{I})=S^{p}(k)$. Then by (25) and Proposition 2.14,

$$\sum_{m\in\mathbb{Z}/b\mathbb{Z}}\Delta[\mathcal{I}_{m},\mathcal{I}_{m-1}]>\frac{bS^{p}(k)}{p-1}$$

if $\mathcal{I}_{m}\neq\mathcal{I}$ for some $m\in\mathbb{Z}/b\mathbb{Z}$, and in particular,

$$\Delta[\mathcal{I}^{\prime},\mathcal{I}^{\prime}]>\frac{S^{p}(k)}{p-1}$$

if $\mathcal{I}^{\prime}\neq\mathcal{I}$. Since

$$v_{p}(D_{k})\geq\min_{\mathcal{I}_{0},\dots,\mathcal{I}_{b-1}}\sum_{m}\Delta[\mathcal{I}_{m},\mathcal{I}_{m-1}]\quad\mbox{and}\quad v_{p}(C_{k})\geq\min_{\mathcal{I}^{\prime}}\Delta[\mathcal{I}^{\prime},\mathcal{I}^{\prime}]$$

with equalities if the minima are achieved uniquely, we have

$$v_{q}(D_{k})=\frac{S^{p}(k)}{p-1}\iff\Delta[\mathcal{I},\mathcal{I}]=\frac{S^{p}(k)}{p-1}\iff v_{p}(C_{k})=\frac{S^{p}(k)}{p-1}.$$

If

$$\NP_{q}(\det(1-[\mathcal{G},\tau,b]s))|_{[0,d_{1}+d_{2}]}=\GL(d_{1},d_{2},p),$$

then $v_{q}(D_{k})=\frac{S^{p}(k)}{p-1}$, thus $v_{p}(C_{k})=\frac{S^{p}(k)}{p-1}$, for all $k\in V_{p}$. Conversely, if $v_{p}(C_{k})=\frac{S^{p}(k)}{p-1}$ for all interior vertices $k\in V_{p}$, we also have that $\NP_{q}(\det(1-[\mathcal{G},\tau,b]s))$ and $\GL(d_{1},d_{2},p)$ agree on all interior vertices $k\in V_{p}$. It remains to show that these two polygons agree on the endpoints as well. For $k=0$, this corresponds to the origin $(0,0)$ on both polygons. For $k=d_{1}+d_{2}$, we have $S^{p}(d_{1}+d_{2})=\frac{(p-1)(d_{1}+d_{2})}{2}$. Indeed, choose the minimizing set $\mathcal{I}=\{-d_{1},\dots,d_{2}-1\}$. Choose a sign-preserving permutation $\sigma$ on $\mathcal{I}$ that satisfies $p\ell\equiv\sigma\ell\pmod{d_{1}}$ for all $\ell<0$ and $p\ell\equiv\sigma\ell\pmod{d_{2}}$ for all $\ell>0$, and $\sigma 0=0$. Such a permutation exists because $p$ is coprime to $d_{1}d_{2}$. Choosing such a $\sigma$ makes all relevant quotients integral, and we have

$$S^{p}(k)\leq S^{p}(\mathcal{I})\leq\frac{p-1}{d_{1}}(1+\dots+d_{1})+\frac{p-1}{d_{2}}(1+\dots+d_{2}-1)=\frac{(p-1)(d_{1}+d_{2})}{2}.$$

This is also a lower bound for $S^{p}(k)$, since $W_{d_{1}+d_{2}}=w(\mathcal{I})=\frac{d_{1}+d_{2}}{2}$, and $S^{p}(k)\geq(p-1)W_{d_{1}+d_{2}}$ by Lemma 2.9 (5). Thus $\GL(d_{1},d_{2},p)(d_{1}+d_{2})=\frac{d_{1}+d_{2}}{2}$.

On the other hand, by geometry, the $L$-function $L^{*}(f;s)$ always has an endpoint of $\left(d_{1}+d_{2},\frac{d_{1}+d_{2}}{2}\right)$ on its $q$-adic Newton polygon. Indeed, it is a degree $d_{1}+d_{2}$ polynomial with slopes coming in pairs of $\lambda$ and $1-\lambda$. By (14), the same endpoint lies on $\NP_{q}(\det(1-[\mathcal{G},\tau,b]s))|_{[0,d_{1}+d_{2}]}$. ∎

## 6. Main results

Here, we combine the results of Sections 4 and 5 to establish the generic condition for the $L$-function. Our main result will then follow.

Section 5 established the condition for genericity for the Newton polygon of the Fredholm determinant $\det(1-[\mathcal{G},\tau,b]s)$ on the interval $[0,d_{1}+d_{2}]$. The matrix $[\mathcal{G},\tau,b]$ is the matrix form of the Dwork operator associated with a Laurent polynomial $f$, and so by (14), Proposition 5.1 also establishes the generic condition for $L^{*}(f;s)$. Namely, this proposition reduces the genericity of $L^{*}(f;s)$ to showing that the coefficients $C_{k}$ of the Fredholm determinant $\det(1-\mathcal{G}s)=1+C_{1}s+\dots$ align with the combinatorial cost polygon $\GL(d_{1},d_{2},p)$ on its internal vertices.

### 6.1. Proof of Theorem 1.1

Recall the expression $\mathbf{C}^{p}$ given by (23). This was proven to be a nonzero homogeneous polynomial in $(\mathbb{Z}_{p}\cap\mathbb{Q})[A]$. We are ready now to prove that $\mathbf{C}^{p}$ describes the generic condition for $L^{*}(f;s)$.

###### Proposition 6.1.

Let $f=\sum_{i\in I_{0}}a_{i}x^{i}\in\mathbb{F}_{q}[x^{\pm 1}]$, where $a_{-d_{1}}a_{d_{2}}\neq 0.$ Suppose $p>2D$, and let $\overline{\mathbf{C}^{p}}$ denote the reduction of $\mathbf{C}^{p}$ in $\overline{\mathbb{F}}_{p}$. Then

$$\NP_{q}(L^{*}(f;s))\geq\GL(d_{1},d_{2},p),$$

with equality if and only if $\overline{\mathbf{C}^{p}}(a)\neq 0$.

###### Proof.

By combining (14), and Proposition 5.1, we immediately obtain

$$\NP_{q}(L^{*}(f;s))\geq\GL(d_{1},d_{2},p),$$

with equality if and only if $v_{p}(C_{k})=\frac{S^{p}(k)}{p-1}$ for every $k\in V_{p}$. Thus it remains to show that this is equivalent to $\overline{\mathbf{C}^{p}}(a)\neq 0$. Choose $k\in V_{p}$. The coefficient $C_{k}$ of $s^{k}$ in $\det(1-\mathcal{G}s)$ is given by the evaluation of $\mathbf{C}_{k}(\widehat{a})$, where $\widehat{a}$ denotes the Teichmüller lift of the $a_{i}$. It now follows by Corollary 4.4 that

$$v_{p}(C_{k})=\frac{S^{p}(k)}{p-1}\iff\mathbf{C}_{k}^{\circ}(\widehat{a})\not\equiv 0\pmod{\mathfrak{m}_{\overline{\mathbb{Q}}_{p}}}\iff\overline{\mathbf{C}_{k}^{\circ}}(a)\neq 0.$$

Thus $v_{p}(C_{k})=\frac{S^{p}(k)}{p-1}$ for every $k\in V_{p}$ if and only if $\overline{\mathbf{C}^{p}}(a)=\prod_{k\in V_{p}}\overline{\mathbf{C}_{k}^{\circ}}(a)\neq 0$. ∎

We now proceed to proving our main results.

###### Theorem 6.2.

For any $a\in\mathbb{A}^{I}_{\mathbb{Q}}(\overline{\mathbb{Q}})$, let $f_{a}$ denote the Laurent polynomial $\sum_{i\in I}a_{i}x^{i}$ associated with $a$. Then there is a homogeneous Zariski-open and dense subset $\mathcal{U}\subseteq\mathbb{A}^{I}_{\mathbb{Q}}$ defined over $\mathbb{Q}$ for which the following are equivalent for all $a\in\mathbb{A}^{I}_{\mathbb{Q}}(\overline{\mathbb{Q}})$ with $a_{-d_{1}}a_{d_{2}}\neq 0$:

- (1) $a\in\mathcal{U}(\overline{\mathbb{Q}})$,

- (2) There is a constant $N_{a}$ such that, for every prime number $p>N_{a}$, every number field $K/\mathbb{Q}(a_{i}\mid i\in I)$, and every prime ideal $\mathfrak{p}$ in $K$ above $p$, the reduction $\overline{f}_{a}=f_{a}\pmod{\mathfrak{p}}$ is defined, and for every $\ell$ that divides $[k_{\mathfrak{p}}:\mathbb{F}_{p}]$ and every nontrivial additive character $\chi_{\ell}:\mathbb{F}_{p^{\ell}}\to\overline{\mathbb{Q}}_{p}^{\times}$, the $L$-function $L^{*}(\overline{f}_{a},\chi_{\ell};s)$ has generic Newton polygon.

###### Proof.

Let

$$H(A)=A_{-d_{1}}A_{d_{2}}\prod_{r\in(\mathbb{Z}/D\mathbb{Z})^{\times}}H^{(r)}(A)\quad\mbox{ and }\quad\mathcal{U}=D(H).$$

As defined, this is a polynomial in the variables indexed by $I_{0}$. Extend it to a polynomial with variables indexed by $I$ in the obvious way, so that the constant $A_{0}$ is free. Since $H$ is nonzero and homogeneous, and defined over $\mathbb{Q}$, $\mathcal{U}$ is a dense homogeneous open set defined over $\mathbb{Q}$.

Let $a\in\mathcal{U}(\overline{\mathbb{Q}})$. Then $H^{(r)}(a)\neq 0$ for every $r$. Let $E=\mathbb{Q}(a_{i}\mid i\in I)$, and note that the following sets are finite:

- (1) The set of rational primes below places of $E$ for which $a_{i}$ is non-integral for some $i\in I$,

- (2) The set of rational primes below places of $E$ for which $a_{-d_{1}}$ or $a_{d_{2}}$ is not a unit,

- (3) The set of rational primes below places of $E$ for which $H^{(r)}(a)$ is not a unit for some $r\in(\mathbb{Z}/D\mathbb{Z})^{\times}$,

- (4) The set of rational primes $p$ for which $p\leq\max\{2D,d_{1}^{2},d_{2}^{2}\}$.

Let $N_{a}$ denote the largest prime contained in the union of these sets, and let $p>N_{a}$. Let $K/E$ be a number field, and let $\mathfrak{p}$ be a prime ideal above $p$. By first applying the shift $\overline{f}_{a}\mapsto\overline{f}_{a}-\overline{a}_{0}$ as described in Remark 3.1, we may assume that $\overline{a}_{0}=0$. Then $\overline{H^{(r)}}(\overline{a})$ in $k_{\mathfrak{p}}$ is defined and nonzero for all $r\in(\mathbb{Z}/D\mathbb{Z})^{\times}$. Take $r$ to be the the residue class of $p\bmod D$, Lemma 4.5 gives that

$$\overline{\mathbf{C}^{p}}(\overline{a})=\overline{U_{p}}(\overline{a})\overline{H^{(r)}}(\overline{a})\neq 0.$$

We thus have by Proposition 6.1 that $L^{*}(\overline{f}_{a};s)$ has generic Newton polygon.

Now, if $\chi_{\ell}:\mathbb{F}_{p^{\ell}}\to\overline{\mathbb{Q}}_{p}^{\times}$ is a nontrivial additive character, then by Proposition 3.4, there is an $\alpha\in\mathbb{F}_{p^{\ell}}^{\times}$ for which $L^{*}(\overline{f}_{a},\chi_{\ell};s)=L^{*}(\alpha\overline{f}_{a},s)$. Since $\overline{\mathbf{C}^{p}}(\bar{a})\neq 0$ and $\mathbf{C}^{p}$ is homogeneous, it follows that $\overline{\mathbf{C}^{p}}(\alpha\overline{a})\neq 0$ in $k_{\mathfrak{p}}$, and by Proposition 6.1 we conclude that $L^{*}(\alpha\overline{f}_{a},s)$ has generic Newton polygon.

Conversely, suppose $a\not\in\mathcal{U}(\overline{\mathbb{Q}})$. Then since $a_{-d_{1}}a_{d_{2}}\neq 0$, we will have $a_{-d_{1}}a_{d_{2}}\not\equiv 0\pmod{p}$ for sufficiently large $p$. Therefore $H^{(r)}(a)=0$ for some $r\in(\mathbb{Z}/D\mathbb{Z})^{\times}$. By Dirichlet’s theorem, there are infinitely many primes $p$ in this residue class. The sets i., ii., and iv. above are still finite sets; thus there are also infinitely many primes $p^{\prime}$ outside of these sets with the same congruence class. For each such $p^{\prime}$, choose a prime ideal $\mathfrak{p}^{\prime}$ above $p^{\prime}$. Then since $H^{(r)}(a)=0$, we have by Lemma 4.5 that $\overline{\mathbf{C}^{p^{\prime}}}(\overline{a})=0$. By Proposition 6.1, the $L$-function $L^{*}(\overline{f}_{a};s)$ will not be generic. Therefore there is no such constant $N_{a}$. ∎

###### Theorem 6.3 (Theorem 1.1).

With $I$, $f_{a}$, and $\mathcal{U}$ as above, suppose $a_{-d_{1}}a_{d_{2}}\neq 0$. Then the following are equivalent:

- (1) $a\in\mathcal{U}(\overline{\mathbb{Q}})$

- (2) There is a constant $N_{a}$ such that, for every prime number $p>N_{a}$, every number field $K/\mathbb{Q}(a_{i}\mid i\in I)$, every prime ideal $\mathfrak{p}$ in $K$ above $p$, and every $\ell$ that divides $[k_{\mathfrak{p}}:\mathbb{F}_{p}]$, the reduction $\overline{f}_{a}=f_{a}\pmod{\mathfrak{p}}$ is defined, and the curve $X_{\overline{f}_{a},\ell}$ is generic.

###### Proof.

Let $a\in\mathcal{U}(\overline{\mathbb{Q}})$. Let $N_{a}$ be a constant for which condition (2) of Theorem 6.2 holds. Choose $p>N_{a}$, $K/\mathbb{Q}(a_{i}\mid i\in I)$, $\mathfrak{p}$ above $p$, and $\ell$ dividing $[k_{\mathfrak{p}}:\mathbb{F}_{p}]$. Note that Theorem 6.2 implies that $L^{*}(\overline{f}_{a};s)$ has generic Newton polygon. By the homogeneity of the reduction $\mathbf{C}^{p}$ mod $\mathfrak{p}$, $L^{*}(\lambda\overline{f}_{a};s)$ is generic for every $\lambda\in\mathbb{F}_{p^{\ell}}^{\times}$. By Proposition 3.5, the numerator of the zeta function for $X_{\overline{f}_{a},\ell}$ will be

$$\prod_{\lambda\in\mathbb{F}_{p^{\ell}}^{\times}}L^{*}(\lambda\overline{f}_{a};s).$$

The Newton slopes of this numerator are equal to the multiset union of the slopes of each factor $L^{*}(\lambda\overline{f}_{a};s)$. Since every factor is bounded below by the same generic Newton polygon, and all generic conditions are simultaneously obtained, it follows that $X_{\overline{f}_{a},\ell}$ is generic if and only if $L^{*}(\lambda\overline{f}_{a};s)$ has generic Newton polygon for every $\lambda\in\mathbb{F}_{p^{\ell}}^{\times}$. This proves the forward direction.

Conversely, If $a\notin\mathcal{U}(\overline{\mathbb{Q}})$, the converse argument in Theorem 6.2 produces arbitrarily large primes and reductions for which $L^{*}(\overline{f}_{a};s)$ is nongeneric. For $\ell=1$, this is one of the factors in the zeta numerator of $X_{\overline{f}_{a},1}$. Since every factor is bounded below by the generic polygon, the curve is nongeneric. Thus no constant $N_{a}$ can satisfy condition (2). ∎

### 6.2. Proof of Corollary 1.2

Recall notations from Section 3.3. In Proposition 6.4 below, we establish an interpolation criterion under the hypothesis $p\geq 2D$, using the method of [6]; its global consequence is Theorem 6.5. For $\Delta=[-d_{1},d_{2}]$, let $p_{\Delta}$ denote the infinite arithmetic polygon of [6, Definition 1.6].

###### Proposition 6.4 (Interpolation criterion).

Suppose $p\geq 2D$, and let $q=p^{b}$, $h=d_{1}+d_{2}$. Then there is a nonzero polynomial $H(y)\in\mathbb{F}_{p}[y_{u}\mid u\in I]$ such that, for every $f=\sum_{i\in I}a_{i}x^{i}\in\mathbb{F}_{q}[x^{\pm 1}]$ with $a_{-d_{1}}a_{d_{2}}\neq 0$, the following are equivalent:

- (1) $H(a)\neq 0$, where $a=(a_{i})_{i\in I}$,

- (2) $L^{*}(f;T,s)|_{T=\pi_{1}}$ has generic Newton polygon,

- (3) $C^{*}(f;T,s)|_{T=\pi_{1}}$ has generic Newton polygon,

- (4) $C^{*}(f;T,s)|_{T=\pi_{m}}$ has generic Newton polygon for every $m\geq 1$,

- (5) $L^{*}(f;T,s)|_{T=\pi_{m}}$ has generic Newton polygon for every $m\geq 1$.

Here the specialized polygons are taken with respect to the $\pi_{m}$-adic valuation. Their generic polygons are $b\,p_{\Delta}$ for the $C$-functions and $b\,p_{\Delta}|_{[0,p^{m-1}h]}$ for the $L$-functions.

Each of these equivalent conditions also implies

$$\NP_{T}(C^{*}(f;T,s))=b\,p_{\Delta},$$

so that the $T$-adic $C$-function has generic Newton polygon.

###### Proof.

First suppose $p>2D$. We sharpen the arithmetic estimate underlying the interpolation argument of [6]. For a positive integer $d$ dividing $D$, put

$$r_{d}(n)=1+\frac{n}{d}-\left\lceil\frac{n}{d}\right\rceil,\qquad s_{d}(n)=r_{d}(pn),\qquad g_{d}(n)=\left\lceil\frac{pn}{d}\right\rceil-\left\lceil\frac{n}{d}\right\rceil.$$

Thus $r_{d}(n),s_{d}(n)\in(0,1]$, and

$$\left\lceil\frac{pi-j}{d}\right\rceil=\left\lceil\frac{pi}{d}\right\rceil-\left\lceil\frac{j}{d}\right\rceil+\mathbf{1}_{\{r_{d}(j)<s_{d}(i)\}}.$$

If $A\subseteq\mathbb{Z}_{\geq 0}\times\{1,\ldots,b\}$ is finite, $n(a)$ denotes the first coordinate of $a$, and $\tau$ is a permutation of $A$, define

$$\Phi_{d}(A,\tau)=\sum_{a\in A}\left(g_{d}(n(a))+\mathbf{1}_{\{r_{d}(n(\tau a))<s_{d}(n(a))\}}\right).$$

Suppose $A$ contains a labeled copy of $n$ and omits a labeled copy of $m<n$. Replace this copy of $n$ by the missing copy of $m$, and transport $\tau$ along the replacement bijection to obtain $(A^{\prime},\tau^{\prime})$. We claim that

$$\Phi_{d}(A,\tau)\geq\Phi_{d}(A^{\prime},\tau^{\prime})+1.$$

Every adjacent increment of $g_{d}$ is at least $2$: if $d\nmid k$, the increment is at least $\lfloor p/d\rfloor\geq 2$, whereas if $d\mid k$, it is $\lceil p/d\rceil-1\geq 2$. The replacement changes at most two indicators, one for the outgoing arrow and one for the incoming arrow. If the replaced element is fixed, there is only one indicator, and the claim follows. If $g_{d}(n)-g_{d}(m)\geq 3$, the possible increase of the indicator sum is at most $2$, which also proves the claim. In the remaining case $g_{d}(n)-g_{d}(m)=2$, we have $n=m+1$. If $d\mid m$, then $r_{d}(m)=1\geq r_{d}(n)$, so the incoming indicator cannot increase. If $d\nmid m$, then $\lceil pn/d\rceil-\lceil pm/d\rceil=2$, whence $s_{d}(n)-s_{d}(m)=p/d-2>0$; the outgoing indicator cannot increase. Thus in either case the indicator sum increases by at most $1$, while the $g_{d}$-sum decreases by $2$. This proves the claim.

Repeated replacements reduce $A$ to an initial labeled set. On such a set, the residue-count argument of [6, Lemma 3.3] uses only $(p,d)=1$. Consequently their one-sided arithmetic estimate, including strictness for noninitial sets, holds for $p>2d$. The same statement for positive indices follows by adjoining all $b$ copies of zero and fixing them. For clarity, the arithmetic slopes on this side are

$$\omega_{d}(n)=\left\lceil\frac{(p-1)n}{d}\right\rceil-\epsilon_{d}(n),\qquad n\geq 1,$$

where $\epsilon_{d}(n)=1$ if there is an integer $1\leq u<[n]_{d}$ with $pu\equiv n\pmod{d}$, and $\epsilon_{d}(n)=0$ otherwise. The slopes of $p_{\Delta}$ are the multiset consisting of $0$ and the $\omega_{d_{1}}(n),\omega_{d_{2}}(n)$ for $n\geq 1$.

To pass to two signs, let $A\subseteq\mathbb{Z}\times\{1,\ldots,b\}$ have cardinality $bk$. Repair $\tau$ to a permutation $\tau_{0}$ which fixes the zero elements, preserves each nonzero sign, and retains every original arrow whose endpoints have the same nonzero sign. Complete the remaining arrows within each sign. For a nonzero source with first coordinate $i$, the original cost is at least

$$\left\lceil\frac{p|i|-|n(\tau_{0}a)|}{d(i)}\right\rceil,\qquad d(i)=\begin{cases}d_{1},&i<0,\\ d_{2},&i>0.\end{cases}$$

Indeed, this follows from the corresponding signed ceiling when the original arrow preserves sign; otherwise the original cost is at least $\lceil p|i|/d(i)\rceil$. The zero-source costs are nonnegative. Applying the one-sided estimate to each sign, and then selecting the $bk$ smallest slopes from $b$ copies of the arithmetic slope multiset, gives

$$\sum_{a\in A}M\bigl(pn(a)-n(\tau a)\bigr)\geq b\,p_{\Delta}(k).$$

This holds for every $k\geq 1$. The $T$-adic Dwork trace formula, the semilinear-to-linear determinant comparison, and the Fredholm expansion, as in [6, Theorems 2.1–2.2 and the proof of Theorem 4.1], therefore give

$$\NP_{T}(C^{*}(f;T,s))\geq b\,p_{\Delta}.$$

The slope calculation in the proof of Corollary 2.13 identifies the first $h=d_{1}+d_{2}$ slopes and gives

$$p_{\Delta}|_{[0,h]}=(p-1)\GL(d_{1},d_{2},p).$$

Moreover, $\omega_{d}(n+d)=\omega_{d}(n)+(p-1)$. Thus the full slope multiset of $p_{\Delta}$ is obtained by repeating its first $h$ slopes with shifts $j(p-1)$, $j\geq 0$.

A constant term does not affect any of the polygons in the statement. More precisely, for $f_{0}=f-a_{0}$ and $c=\Tr_{\mathbb{Q}_{q}/\mathbb{Q}_{p}}(\widehat{a}_{0})$, the change from $f_{0}$ to $f$ replaces $s$ by $(1+T)^{c}s$ in both $C^{*}$ and $L^{*}$. This multiplier, and each of its specializations, is a unit. We may therefore assume $a_{0}=0$. By Proposition 6.1, we may take $H=\overline{\mathbf{C}^{p}}$, extended to be independent of $a_{0}$. It is nonzero, and

$$H(a)\neq 0\iff\NP_{\pi_{1}}\bigl(L^{*}(f;T,s)|_{T=\pi_{1}}\bigr)=b\,p_{\Delta}|_{[0,h]}.$$

The product identity

$$C^{*}(f;\pi_{1},s)=\prod_{j\geq 0}L^{*}(f;\pi_{1},q^{j}s),$$

where specialization is indicated by writing $\pi_{1}$ in place of $T$, and the slope periodicity show that this is equivalent to $\NP_{\pi_{1}}(C^{*}(f;\pi_{1},s))=b\,p_{\Delta}$.

Write $C^{*}(f;T,s)=\sum_{i\geq 0}c_{i}(T)s^{i}$. Its coefficients belong to $\mathbb{Z}_{p}[[T]]$, so specialization gives

$$\NP_{\pi_{m}}(C^{*}(f;\pi_{m},s))\geq\NP_{T}(C^{*}(f;T,s))\geq b\,p_{\Delta}.$$

Equality at $\pi_{1}$ forces equality throughout this chain. At every vertex $(i,e)$, it also forces $c_{i}(T)=T^{e}u_{i}(T)$ with $u_{i}(T)\in\mathbb{Z}_{p}[[T]]^{\times}$. Such a unit remains a unit after every specialization $T=\pi_{m}$. Hence equality holds for every specialized $C$-function, and for the $T$-adic $C$-function. Conversely, equality at any specialization forces the same unit condition, and hence equality at $\pi_{1}$.

Finally,

$$C^{*}(f;\pi_{m},s)=\prod_{j\geq 0}L^{*}(f;\pi_{m},q^{j}s),\qquad\ord_{\pi_{m}}(q)=bp^{m-1}(p-1).$$

The specialized $L$-function has degree $p^{m-1}h$. Comparing slopes in this product, as in [6, Lemma 6.3], shows that the $C$-function attains $b\,p_{\Delta}$ if and only if the $L$-function attains its restriction to $[0,p^{m-1}h]$. Since the slope multiset of the $C$-function contains that of its $L$-function, the specialized $C$-function lower bound also bounds the $L$-function polygon below by $b\,p_{\Delta}$ on this interval. These are their generic polygons, since the preceding lower bounds are attained when $H(a)\neq 0$. This proves the five equivalences and the $T$-adic consequence for $p>2D$.

If $p=2D$, then $p=2$ and $d_{1}=d_{2}=D=1$. In this case take $H=1$. The classical $L$-function is the degree-two zeta numerator of the associated genus-one Artin–Schreier curve. Its linear coefficient is a sum of $q-1$ numbers in $\{1,-1\}$ and is therefore odd, while its leading coefficient is $q$. Its $q$-adic slopes are consequently $0,1$. When $D=1$, the general $T$-adic Hodge bound of [7] is exactly $b\,p_{\Delta}$. The same product and unit-coefficient arguments now give all the assertions in this remaining case. ∎

###### Theorem 6.5 (Corollary 1.2).

Let $I$, $f_{a}$, and $\mathcal{U}$ be as in Theorem 6.2, and suppose $a_{-d_{1}}a_{d_{2}}\neq 0$. Then the following are equivalent:

- (1) $a\in\mathcal{U}(\overline{\mathbb{Q}})$,

- (2) There is a constant $N_{a}$ such that, for every prime number $p>N_{a}$, every number field $K/\mathbb{Q}(a_{i}\mid i\in I)$, every prime ideal $\mathfrak{p}$ in $K$ above $p$, and every $m\geq 1$, $C^{*}(\overline{f}_{a};T,s)$, $C^{*}(\overline{f}_{a};T,s)|_{T=\pi_{m}}$, and $L^{*}(\overline{f}_{a};T,s)|_{T=\pi_{m}}$ all have generic Newton polygon.

###### Proof.

Suppose $a\in\mathcal{U}(\overline{\mathbb{Q}})$. By Theorem 6.2, after enlarging $N_{a}$ so that $N_{a}\geq 2D$, the classical $L$-function $L^{*}(\overline{f}_{a};s)$ is generic for every prime and reduction in the statement. Equation (15) and Proposition 6.4 then give genericity of all the specialized $C$- and $L$-functions, together with genericity of the $T$-adic $C$-function.

Conversely, condition (2), with $m=1$, includes genericity of $L^{*}(\overline{f}_{a};s)$ for all sufficiently large primes, by (15). The converse argument in the proof of Theorem 6.2 therefore gives $a\in\mathcal{U}(\overline{\mathbb{Q}})$. ∎
