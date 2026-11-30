---
url: https://arxiv.org/abs/2611.03203v1
published: 2026-11-02T14:28:09+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# Unique Hahn-Banach extensions in Bochner $L^p$ spaces

Let $Y$ be a closed subspace of a real Banach space $X$. Let $(\Omega,\Sigma,\mu)$ be a complete finite measure space and let $1<p<\infty$. We prove that $Y$ has property-$(U)$, property-$(SU)$, property-$(wU)$ in $X$ if and only if $L^{p}(\mu,Y)$ has the corresponding property in $L^{p}(\mu,X)$. No Radon-Nikodým assumption on $X^{*}$ is required. The proofs use $w^{*}$-measurable representations of dual functionals and a simultaneous scalar-lifting construction. A norm-minimal representation for an element in $L^{p}(\mu,X)^{*}$ is found suitable in this case. We also study the point of continuity of the identity map under different topologies on the unit sphere of $L^{p}(\mu,X)^{*}$. For Bochner-integrable functionals, the pointwise $w^{*}-w$-continuity yields the uniqueness of the extension to $L^{p}(\mu,X^{**})$. Examples show why arbitrary $w^{*}$-measurable representatives cannot replace the norm-minimal representatives in this context.

## 1. Introduction

### 1.1. Preliminaries

Uniqueness of Hahn–Banach extensions is closely related to the geometry of dual unit balls and the ideal structure of Banach spaces. This area is closely connected to the point of continuity of functionals on the dual unit sphere under different topologies, the asymptotic norming properties of the dual spaces, and the ideal structure of the underlying spaces (see [4, 5, 8, 11, 19]). In [10] and, more recently, in [4], the authors have taken the initiative to investigate how well these properties are preserved under various sums and products of Banach spaces. In this study, refinements of the results under weaker assumptions are presented. Throughout this paper, $X$ represents a real Banach space, and by a subspace we mean a closed subspace. By $NA(X)$ we mean the set of all functionals on $X$ which attain their norms on the unit ball of $X$. By $B_{X}$ and $S_{X}$, we denote the closed unit ball and the unit sphere of $X$, respectively.

###### Definition 1.1.

Let $Y$ be a subspace of a Banach space $X$. Then,

- [17] $Y$ is said to have property-$(U)$ in $X$ if for each $f\in Y^{*}$, there exists unique $\widetilde{f}\in X^{*}$ such that $\|f\|=\|\widetilde{f}\|$ and $\widetilde{f}|_{Y}=f$.

- [16] $Y$ is said to have property-$(wU)$ in $X$ if for each $f\in NA(Y)$, there exists unique $\widetilde{f}\in X^{*}$ such that $\|f\|=\|\widetilde{f}\|$ and $\widetilde{f}|_{Y}=f$.

- [18] $Y$ is said to be an ideal in $X$ if there exists a projection $P:X^{*}\to X^{*}$ such that $\ker(P)=Y^{\perp}$ and $\|P\|=1$.

- [16] $Y$ is said to have property-$(SU)$ in $X$ if $Y$ has property-$(U)$ in $X$ and $Y$ is an ideal in $X$.

Denote $Y^{\#}=\{f\in X^{*}:\|f\|=\|f|_{Y}\|\}$ for a subspace $Y$ of $X$. $Y^{\#}$ is a subset of $X^{*}$ but not necessarily a subspace of $X^{*}$. The following characterizations of the notions mentioned above are useful in this study. Here we assume $Y$ and $X$ are as above.

###### Theorem 1.2.

[14, 17] The following are equivalent.

- $Y$ has property-$(U)$ in $X$.

- $Y^{\perp}$ is Chebyshev in $X^{*}$.

- For $y_{1}^{*},y_{2}^{*}\in Y^{\#}$ satisfying $y_{1}^{*}+y_{2}^{*}\in Y^{\perp}$, then $y_{1}^{*}+y_{2}^{*}=0$.

###### Theorem 1.3.

[14, 16] The following are equivalent.

- $Y$ has property-$(SU)$ in $X$.

- $Y^{\#}$ is a linear subspace of $X^{*}$.

- For $y_{1}^{*},y_{2}^{*},y_{3}^{*}\in Y^{\#}$ satisfying $y_{1}^{*}+y_{2}^{*}+y_{3}^{*}\in Y^{\perp}$, we have $y_{1}^{*}+y_{2}^{*}+y_{3}^{*}=0$.

###### Theorem 1.4.

[3, 17] The following are equivalent.

- $Y$ has property-$(wU)$ in $X$.

- For $x^{*}\in X^{*}$, $P_{Y^{\perp}}(x^{*})=\{0\}$ holds, whenever $x^{*}(y)=\|x^{*}\|$ for some $y\in S_{Y}$.

- For $x_{1}^{*},x_{2}^{*}\in NA(X)$, $x_{1}^{*}+x_{2}^{*}=0$ holds, whenever for $i=1,2$, $x_{i}^{*}(y_{i})=\|x_{i}^{*}\|$ for some $y_{i}\in S_{Y}$ and $x_{1}^{*}+x_{2}^{*}\in Y^{\perp}$.

###### Definition 1.5.

[9, 10] A Banach space $X$ is said to be Hahn-Banach smooth (weakly Hahn-Banach smooth) if $X$ has property-$(U)$ (property-$(wU)$) in $X^{**}$ under the canonical embedding.

The following is a well-known characterization of the phenomenon stated in Definition 1.5.

###### Theorem 1.6.

[9, 11] The following are equivalent.

- $X$ is Hahn-Banach smooth.

- Each $x^{*}\in S_{X^{*}}$ has a unique norm preserving extension to a functional on $X^{**}$.

- The identity mapping $I:(B_{X^{*}},w^{*})\to(B_{X^{*}},w)$ is continuous on $S_{X^{*}}$.

Moreover, an $x^{*}\in S_{X^{*}}$ has unique norm preserving extension to a functional on $X^{**}$ if and only if the identity mapping $I:(B_{X^{*}},w^{*})\to(B_{X^{*}},w)$ is continuous at $x^{*}$.

### 1.2. Aim and objectives for this study

Our first attempt is to answer the following in its full generalization.

###### Problem 1.7.

Let $1<p<\infty$ and $(\Omega,\Sigma,\mu)$ be a probability space. Furthermore, let $Y$ be a subspace of a Banach space $X$ such that $Y$ has property-$(U)$ in $X$. Does $L^{p}(\mu,Y)$ have property-$(U)$ in $L^{p}(\mu,X)$?

We recall the following from [4] in this context.

###### Theorem 1.8.

Let $(\Omega,\Sigma,\mu)$ be a probability space where $X^{*}$ has the RNP, then $Y$ has property-$(U)$ in $X$ if and only if $L^{p}(\mu,Y)$ has property-$(U)$ in $L^{p}(\mu,X)$ for $1<p<\infty$.

In the absence of RNP, one can conclude that for those $f\in L^{q}(\mu,Y^{*})(\subseteq L^{p}(\mu,Y)^{*})$ has a Hahn-Banach extension $g\in L^{q}(\mu,X^{*})(\subseteq L^{p}(\mu,X)^{*})$ must be unique if $Y$ has property-$(U)$ in $X$.

It is clear that $Y$ has property-$(U)$ in $X$ if $L^{p}(\mu,Y)$ has property-$(U)$ in $L^{p}(\mu,X)$; we do not need the assumption of RNP for this case. If $X^{*}$ does not have the RNP, then we answer Problem 1.7 in an affirmative sense.

A major concern of the spaces of type $L^{p}(\mu,X)$ is that we need to deal with the equivalence classes where two distinct representatives differ in a measure zero set. Different pointwise behaviour of the representatives concerning the properties stated above may cause difficulties in concluding about the equivalence class. A unified approach is adopted in this study to overcome such issues. This study may be useful in investigating other geometric properties of the spaces of Bochner-integrable functions.

Preliminaries and references on concepts related to Bochner integrable functions are included in the next section. A norm-preserving extension of a functional defined on its superspace is referred to as a Hahn-Banach extension. The limitations of this investigation are articulated in terms of the questions. Unless otherwise stated, when it comes $q$ for a given $p$ where, $1<p<\infty$ we mean $\frac{1}{p}+\frac{1}{q}=1$.

### 1.3. Summary of the manuscript’s architecture

A brief review of the dual description of elements in $L^{p}(\mu,X)^{*}$ is given in section 2. It is demonstrated that for $\psi\in L^{p}(\mu,X)^{*}$ there exists a suitable $w^{*}$-measurable $\Phi:\Omega\rightarrow X^{*}$ which satisfies $\psi(f)=\int_{\Omega}\langle f(\omega),\Phi(\omega)\rangle d\mu(\omega)$ for $f\in L^{p}(\mu,X)$. In section 3 we discuss the aforesaid notions for a subspace of type $L^{p}(\mu,Y)$ in $L^{p}(\mu,X)$ under suitable assumptions on $Y$ in $X$. The above mentioned representations corresponding to $\varphi\in L^{p}(\mu,Y)^{*}$ and corresponding to its Hahn-Banach extension over $L^{p}(\mu,X)^{*}$ are found pointwise Hahn-Banach extension. In section 4, we discuss two examples related to the above mentioned representations. A necessary and sufficient condition for the Hahn-Banach smoothness of $L^{p}(\mu,X)$ is the equivalence of the topologies of $w^{*}$ and $\sigma(L^{q}(\mu,X)^{*},L^{p}(\mu,X^{**}))$ on unit sphere of $L^{q}(\mu,X^{*})$, is obtained in section 5. This extends the familiar characterisation of Hahn-Banach smoothness as discussed in Theorem 1.6.

## 2. Applications of dual representations and scalar lifting maps

Let $X$ be a Banach space, and $(\Omega,\Sigma,\mu)$ be a measure space. We follow the standard notation $L^{p}(\mu,X)$ to denote the space of all $p$th-Bochner integrable functions. These are $X$-valued strongly measurable functions defined on $\Omega$ satisfying $\int_{\Omega}\|f(\omega)\|^{p}d\mu(\omega)<\infty$ for $1\leq p<\infty$ and $\mbox{ess sup }\{\|f(\omega)\|:\omega\in\Omega\}<\infty$ for $p=\infty$. We recall that for a measure space $(\Omega,\Sigma,\mu)$ and a Banach space $X$, $g:\Omega\rightarrow X$ is said to be strongly measurable if $g$ is a pointwise limit of a sequence of simple functions. Note that in this case the range of $g$ is necessarily separable. Recall from [1, 6] that if $1/p+1/q=1$, $1<p,q<\infty$, the space $L^{q}(\mu,X^{*})$ is isometrically isomorphic to a norming subspace of $L^{p}(\mu,X)^{*}$ and that they coincide if and only if $X^{*}$ has the Radon-Nikodým property. We use the abbreviation RNP to indicate the Radon-Nikodým property. We refer the reader to the monographs [2, 13] for the necessary background on Bochner-integrable functions. [6] is a standard reference for the notion of RNP in Banach spaces.

We first recall the following theorems from [2] related to the duals of $L^{p}(\mu,X)$, for $1<p<\infty$. In the following, we assume that $(\Omega,\Sigma,\mu)$ is a finite measure space.

###### Theorem 2.1.

[2, Theorem 1.5.4] Let $1\leq p<\infty$ and $q$ be the conjugate of $p$, then for each $\Gamma\in L^{p}(\mu,X)^{*}$ there exists a function $\Psi:\Omega\to X^{*}$ satisfying the following.

- $\Psi$ is $w^{*}$-measurable.

- The function $\omega\to\|\Psi(\omega)\|\;($which we simply denote $\|\Psi(.)\|)$ is measurable and belongs to $L^{q}(\mu)$.

- $\Gamma(f)=\int_{\Omega}\langle f(\omega),\Psi(\omega)\rangle d\mu(\omega)$ for all $f\in L^{p}(\mu,X)$ and

- $\|\Gamma\|=\|\|\Psi(.)\|\|_{q}$

For $1<p,q<\infty$, we introduce the space $\mathcal{L}_{w^{*}}^{q}(\mu,X^{*})$, consisting of all $w^{*}$ -measurable functions $\Psi$ defined on underlying measure space for which there exists $g$, a scalar valued measurable function which satisfies $\|\Psi(\omega)\|\leq|g(\omega)|$ where $\int_{\Omega}|g(\omega)|^{q}d\mu(\omega)<\infty$. Given two functions $\Psi_{1},\Psi_{2}\in\mathcal{L}_{w^{*}}^{q}(\mu,X^{*})$, we say $\Psi_{1}\sim\Psi_{2}\iff$ for every $x\in X$, $\Psi_{1}(\omega)(x)=\Psi_{2}(\omega)(x)$ $\mu$-a.e. This induces an equivalent relation on $\mathcal{L}_{w^{*}}^{q}(\mu,X^{*})$. The equivalence classes of the functions in $\mathcal{L}_{w^{*}}^{q}(\mu,X^{*})$ represent the space $L_{w^{*}}^{q}(\mu,X^{*})$. By $\mathcal{L}_{\infty}(\mu)$ we mean the vector space of all scalar-valued essentially bounded functions defined on $\Omega$. We refer the reader to [2, Subsection 1.5] for further details related to this notion.

The identification stated in Theorem 2.1 induces an isometric isomorphism $I:L_{w^{*}}^{q}(\mu,X^{*})\to L^{p}(\mu,X)^{*}$ given by,

$$I([\Psi])(f)=\int_{\Omega}\langle f(\omega),\Psi_{0}(\omega)\rangle d\mu(\omega)$$

for $f\in L^{p}(\mu,X)$, $\Psi_{0}$ is any function in $[\Psi]$. The quotient norm of an arbitrary $[\Psi]\in L^{q}_{w^{*}}(\mu,X^{*})$ is given here.

$$\|[\Psi]\|_{q,w^{*}}=\inf\{\|a\|_{q}:\Phi\sim\Psi,a\in L^{q}(\mu),a\geq 0,\|\Phi(\omega)\|\leq a(\omega),\mu-a.e.\}$$

Recall the following result, which we also need in our subsequent discussion.

###### Theorem 2.2.

Let $(\Omega,\Sigma,\mu)$ be a finite measure space, and let $1<p<\infty$, then the bounded linear operator $I$ defined in equation 1 is an isometric isomorphism onto $L^{p}(\mu,X)^{*}$, and for each class $[\Psi]\in L_{w^{*}}^{q}(\mu,X^{*})$ there exists $\Psi_{0}\in[\Psi]$ such that the function $\omega\mapsto\|\Psi_{0}(\omega)\|$ (which we simply denote by $\|\Psi_{0}(.)\|$) is measurable and belongs to $L^{q}(\mu)$, and $\|[\Psi]\|_{q,w^{*}}=\|\|\Psi_{0}(.)\|\|_{q}$.

We call such a representative stated in Theorem 2.2 a norm-minimal representative.

By lifting in $\mathcal{L}^{\infty}(\mu)$ we mean a linear map $\rho:\mathcal{L}^{\infty}(\mu)\to\mathcal{L}^{\infty}(\mu)$ that satisfies the conditions stated in Definition 1.5.1 in [2]. Following this definition, one can conclude that $|\rho(f)|\leq\rho(|f|)$ everywhere for $f\in\mathcal{L}^{\infty}(\mu)$. To see this, first observe that $-|f|\leq f\leq|f|$. This leads to $\rho(-|f|)\leq\rho(f)\leq\rho(|f|)$ and this with the linearity of $\rho$ follows that $|\rho(f)|\leq\rho(|f|)$.

If $[\Phi]\in L_{w^{*}}^{q}(\mu,X^{*})$ and $\Phi_{1},\Phi_{2}$ are two norm-minimal representatives of $[\Phi]$, then

$$\|\Phi_{1}(\omega)\|=\|\Phi_{2}(\omega)\|\quad\mu\text{-a.e.}$$

However, it need not follow that $\Phi_{1}(\omega)=\Phi_{2}(\omega)$ outside a single $\mu$-null set. Indeed, the equivalence relation only ensures that, for each fixed $x\in X$,

$$\Phi_{1}(\omega)(x)=\Phi_{2}(\omega)(x)\quad\mu\text{-a.e.},$$

where the null set may depend on $x$. By contrast, if $[g]\in L^{q}(\mu)$ and $f_{1},f_{2}\in[g]$, then $f_{1}(\omega)=f_{2}(\omega)$ $\mu$-a.e., and hence $|f_{1}(\omega)|=|f_{2}(\omega)|$, outside a single $\mu$-null set. In this work, our goal is to pass property-$(U)$ of $Y$ in $X$ to property-$(U)$ of $L^{p}(\mu,Y)$ in $L^{p}(\mu,X)$. The first natural difficulty that arises is as follows.

###### Problem 2.3.

Let $[\Psi]\in L_{w^{*}}^{q}(\mu,Y^{*})$ and $[\Phi]\in L_{w^{*}}^{q}(\mu,X^{*})$ be a norm-preserving extension of $[\Psi]$. Also let $\Psi_{0}$ and $\Phi_{0}$ are the corresponding norm-minimal representatives of $[\Psi]$ and $[\Phi]$ respectively. Can we say $\Phi_{0}(\omega)$ is a norm-preserving extension of $\Psi_{0}(\omega)$ $\mu$-a.e.?

###### Remark 2.4.

Initially, we know that $\|\Phi_{0}(\omega)\|=\|\Psi_{0}(\omega)\|$ $\mu$-a.e. and for each fixed $y\in Y$, $\Phi_{0}(\omega)(y)=\Psi_{0}(\omega)(y)$ $\mu$-a.e. However, this is not sufficient because the null set changes as $y$ varies. To address this, we use a scalar lifting $\rho:\mathcal{L}_{\infty}(\mu)\to\mathcal{L}_{\infty}(\mu)$ to find norm-minimal representatives $\widetilde{\Phi_{0}}$ and $\widetilde{\Psi_{0}}$ with $[\widetilde{\Phi_{0}}]=[\Phi_{0}]$ and $[\widetilde{\Psi_{0}}]=[\Psi_{0}]$ satisfying

$$\widetilde{\Phi_{0}}(\omega)|_{Y}=\widetilde{\Psi_{0}}(\omega)\quad\mu-a.e.$$

But for the new representatives, we do not know whether $\|\widetilde{\Phi_{0}}(w)\|=\|\widetilde{\Psi_{0}}(\omega)\|$ $\mu$-a.e. The proof is complete if we can ensure that $\|\widetilde{\Phi_{0}}(\omega)\|=\|\Phi_{0}(\omega)\|$ $\mu$-a.e and $\|\widetilde{\Psi_{0}}(\omega)\|=\|\Psi_{0}(\omega)\|$ $\mu$-a.e., since we already have $\|\Phi_{0}(\omega)\|=\|\Psi_{0}(\omega)\|$ $\mu$-a.e. The following lemma is introduced to overcome this. However, one can see the details of this remark later in Theorem 3.1.

For the following lemma, we fix $1<p<\infty$ and $q=\frac{p}{p-1}$.

###### Lemma 2.5.

Let $[\Phi]\in L_{w^{*}}^{q}(\mu,X^{*})$, and choose a norm-minimal representative $\Phi_{0}$ of $[\Phi]$. Then there exists another norm-minimal representative $\widetilde{\Phi}$ of $[\Phi]$ such that $[\Phi_{0}]=[\widetilde{\Phi}]$ satisfies the following.

- $\widetilde{\Phi}(\omega)\in X^{*}$, for all $\omega$

- $\|\Phi_{0}(\omega)\|=\|\widetilde{\Phi}(\omega)\|$, for $\mu$-a.e.

- For all $x\in X$, $\langle x,\widetilde{\Phi}(\omega)\rangle=\langle x,\Phi_{0}(\omega)\rangle$, for $\mu$-a.e.

###### Proof.

Define $r(\omega)=\|\Phi_{0}(\omega)\|$ and hence $r\in L^{q}(\mu)$. Also, we have $\|[\Phi_{0}]\|_{q,w^{*}}=\|r\|_{q}$. Now, let $h\in L^{q}(\mu)$ be positive and finite everywhere with $h\geq r$. For a scalar lifting $\rho:\mathcal{L}^{\infty}(\mu)\rightarrow\mathcal{L}^{\infty}(\mu)$ as stated above, define

$$\widetilde{\Phi}(\omega)(x)=h(\omega)\rho(\Phi_{x})(\omega),$$

where $\Phi_{x}(\omega)=\frac{\Phi_{0}(\omega)(x)}{h(\omega)}$. It is easy to check that $|\Phi_{x}|\leq\|x\|$ for all $x\in X$. This follows as a scalar function, $\Phi_{x}$ satisfies $0\leq|\Phi_{x}|\leq\chi_{\Omega}\|x\|$. Moreover,

$$\rho(|\Phi_{x}|)(\omega)\leq\rho(\chi_{\Omega}\|x\|)(\omega)=\|x\|\rho(\chi_{\Omega})(\omega)=\|x\|.$$

Claim : There exists a countable set $\{x_{1},...,x_{n},...\}\subseteq X$ such that

$$r(\omega)=\sup_{n}\{|\Phi_{0}(\omega)(x_{n})|\},\quad\mu-a.e.$$

Let $\phi=I([\Phi_{0}])$ and choose $f_{n}\in B_{L^{p}(\mu,X)}$ such that $|\phi(f_{n})|\to\|\phi\|$. Then the essential range of these functions $f_{n}$ lies in a common separable closed subspace $X_{0}\subseteq X$. Hence $\|\phi\|\geq\|\phi|_{L^{p}(\mu,X_{0})}\|\geq\lim\limits_{n\to\infty}|\phi(f_{n})|=\|\phi\|=\|r\|_{q}$. Choose $(x_{k})$ dense in $B_{X_{0}}$ and set

$$s(\omega)=\sup_{k}\{|\Phi_{0}(\omega)(x_{k})|\}.$$

Then $s$ is measurable and $s(\omega)=\|\Phi_{0}(\omega)|_{X_{0}}\|\leq r(\omega)$. Now for $f\in L^{p}(\mu,X_{0})$, the definition of $s$ gives

$$|\Phi_{0}(\omega)(f(\omega))|\leq s(\omega)\|f(\omega)\|\;\;\mu-a.e.$$

Now, we have

$$\displaystyle|\phi(f)| \displaystyle=\Big|\int_{\Omega}\Phi_{0}(\omega)(f(\omega))d\mu(\omega)\Big|$$

$$\displaystyle\leq\int_{\Omega}|\Phi_{0}(\omega)(f(\omega))|d\mu(\omega)$$

$$\displaystyle\leq\int_{\Omega}s(\omega)\|f(\omega)\|d\mu(\omega)$$

$$\displaystyle\leq\Big(\int_{\Omega}s(\omega)^{q}d\mu(\omega)\Big)^{\frac{1}{q}}\Big(\int_{\Omega}\|f(\omega)\|^{p}d\mu(\omega)\Big)^{\frac{1}{p}}$$

$$\displaystyle=\|s\|_{q}\|f\|_{p}.$$

Hence by taking the supremum over $f\in B_{L^{p}(\mu,X_{0})}$, we get

$$\|\phi\|=\|\phi|_{L^{p}(\mu,X_{0})}\|\leq\|s\|_{q}\leq\|r\|_{q}=\|\phi\|.$$

Since $0\leq s\leq r$ and $\|s\|_{q}=\|r\|_{q}$, the nonnegative function $r^{q}-s^{q}$ has integral zero, we have $s=r$ a.e. and consequently $r(\omega)=\sup\limits_{k}\{|\Phi_{0}(\omega)(x_{k})|\}\quad\mu-a.e.$

Now, from the linearity of lifting and the definition of $\widetilde{\Phi}$, one can observe that $x\mapsto\widetilde{\Phi}(\omega)(x)$ is linear for every $\omega$. Moreover, $|\widetilde{\Phi}(\omega)(x)|=h(\omega)|\rho(\Phi_{x})(\omega)|\leq h(\omega)\rho(|\Phi_{x}|)(\omega)\leq h(\omega)\|x\|$. Hence $\widetilde{\Phi}(\omega)\in X^{*}$. Also, $\widetilde{\Phi}$ is $w^{*}$-measurable, which follows from the way it is defined. So for each $x\in X$, the lifting property ([2, Definition 1.5.1.1]) gives

$$\widetilde{\Phi}(\omega)(x)=\Phi_{0}(\omega)(x)\quad\mu-a.e.$$

This follows that $[\widetilde{\Phi}]=[\Phi_{0}]$.

Now, we establish the norm equality. For each $x\in B_{X}$, we have

$$|\Phi_{x}|\leq\frac{r}{h}.$$

So by lifting, we get $|\widetilde{\Phi}(\omega)(x)|\leq h(\omega)\rho(\frac{r}{h})(\omega)$. Now taking the supremum over $B_{X}$ and using $\rho(r/h)=r/h$ almost everywhere, yields $\|\widetilde{\Phi}(\omega)\|\leq r(\omega)$ $\mu$-a.e.

For the reverse inequality, first recall that $[\widetilde{\Phi}]=[\Phi_{0}]$ and the countable many vectors $\{x_{1},...,x_{k},..\}\subseteq X$ associated to $r(\omega)$. Now,

$$\displaystyle\|\widetilde{\Phi}(\omega)\| \displaystyle\geq\sup_{k}|\widetilde{\Phi}(\omega)(x_{k})|$$

$$\displaystyle=\sup_{k}|\Phi_{0}(\omega)(x_{k})|,\;\;\mu-a.e.$$

$$\displaystyle=r(\omega),\;\;\mu-a.e.$$

Hence we get $\|\widetilde{\Phi}(\omega)\|=\|\Phi_{0}(\omega)\|$, $\mu$-a.e. and this completes the proof. ∎

The following lemma shows that the lifting construction in Lemma 2.5 preserves a prescribed strongly measurable representative outside a single null set. This is stronger than scalar equivalence and will be needed in Theorem 5.6.

## 3. Stability of unique Hahn-Banach extension properties

###### Theorem 3.1.

Let $(\Omega,\Sigma,\mu)$ be a finite measure space and $Y$ be a subspace of $X$. Then $Y$ has property-$(U)$ in $X$ if and only if $L^{p}(\mu,Y)$ has property-$(U)$ in $L^{p}(\mu,X)$ for $1<p<\infty$.

###### Proof.

Suppose that $Y$ has property-$(U)$ in $X$. Let $\psi(\neq 0)\in L^{p}(\mu,Y)^{*}$ and let $\phi_{1},\phi_{2}\in L^{p}(\mu,X)^{*}$ be norm-preserving extensions of $\psi$. Assume that $\psi\neq 0$. As discussed earlier, write

$$\psi=I([\Psi])\text{ and }\phi_{i}=I([\Phi_{i}]),\;i=1,2.$$

For simplicity of notation again choose norm-minimal representatives by $\Psi,\Phi_{1},\Phi_{2},$ and put

$$r_{0}(\omega)=\|\Psi(\omega)\|,\quad r_{i}(\omega)=\|\Phi_{i}(\omega)\|,i=1,2.$$

Then,

$$\|r_{0}\|_{q}=\|[\Psi]\|_{q,w^{*}}=\|\psi\|=\|\phi_{i}\|=\|[\Phi_{i}]\|_{q,w^{*}}=\|r_{i}\|_{q}.$$

Now fix $y\in Y$. Then for any $A\in\Sigma$,

$$\displaystyle\int_{A}\Phi_{i}(\omega)(y)d\mu(\omega) \displaystyle=\phi_{i}(y\chi_{A})$$

$$\displaystyle=\psi(y\chi_{A})$$

$$\displaystyle=\int_{A}\Psi(\omega)(y)d\mu(\omega)$$

This implies that

$$\Phi_{i}(\omega)(y)=\Psi(\omega)(y),\quad\mu-a.e.$$

Since $y$ is arbitrary, we get

$$[\Phi_{i}|_{Y}]=[\Psi]\quad\text{in }L_{w^{*}}^{q}(\mu,Y^{*}).$$

Now define $h=1+r_{0}+r_{1}+r_{2}$, then $h\in L^{q}(\mu)$ and positive everywhere. Now apply the Lemma 2.5 using the same $h$ and same lifting to $\Psi,\Phi_{1},\Phi_{2}$. Denote the corresponding elements by $\widetilde{\Psi},\widetilde{\Phi_{1}},\widetilde{\Phi_{2}}$. The above lemma gives

$$[\widetilde{\Psi}]=[\Psi],\quad[\widetilde{\Phi_{i}}]=[\Phi_{i}]$$

and

$$\|\widetilde{\Psi}(\omega)\|=r_{0}(\omega),\quad\|\widetilde{\Phi_{i}}(\omega)\|=r_{i}(\omega),\quad\mu-a.e.$$

For each $y\in Y$, equation(3) implies $\frac{\Phi_{i}(\omega)(y)}{h(\omega)}=\frac{\Psi(\omega)(y)}{h(\omega)}$, $\mu$-a.e. Then by lifting, we get

$$\widetilde{\Phi_{i}}(\omega)|_{Y}=\widetilde{\Psi}(\omega),\text{ for every }\omega.$$

Now, by (6), we have $\|\widetilde{\Psi}(\omega)\|\leq\|\widetilde{\Phi_{i}}(\omega)\|$. Using (5), we get $r_{0}(\omega)\leq r_{i}(\omega)$ $\mu$-a.e. Equation (2) now gives

$$\int_{\Omega}\big(r_{i}(\omega)^{q}-r_{0}(\omega)^{q}\big)d\mu=\|r_{i}\|_{q}^{q}-\|r_{0}\|_{q}^{q}=0.$$

This follows that $r_{i}=r_{0}$, $\mu$-a.e. Consequently, we get

$$\|\widetilde{\Psi}(\omega)\|=\|\widetilde{\Phi_{1}}(\omega)\|=\|\widetilde{\Phi_{2}}(\omega)\|,\;\mu-a.e.$$

Now, by (6) and (7), almost everywhere, $\widetilde{\Phi_{1}}(\omega)$ and $\widetilde{\Phi_{2}}(\omega)$ are norm-preserving extensions of $\widetilde{\Psi}(\omega)$. Since $Y$ has property-$(U)$ in $X$, we get

$$\widetilde{\Phi_{1}}(\omega)=\widetilde{\Phi_{2}}(\omega),\quad\mu-a.e.$$

Therefore $[\widetilde{\Phi_{1}}]=[\widetilde{\Phi_{2}}]$ and by (4), we get

$$[\Phi_{1}]=[\widetilde{\Phi_{1}}]=[\widetilde{\Phi_{2}}]=[\Phi_{2}].$$

Finally, applying $I$, we obtain $\phi_{1}=\phi_{2}$, and it follows that $L^{p}(\mu,Y)$ has property-$(U)$ in $L^{p}(\mu,X)$.

The converse follows from [4, Remark 3.5(a)]. This completes the proof. ∎

We now have the following corollary.

###### Corollary 3.2.

Let $(\Omega,\Sigma,\mu)$ be a finite measure space, $Y$ be a closed subspace of a Banach space $X$ and $1<p<\infty$ with $\frac{1}{p}+\frac{1}{q}=1$. Suppose $\psi\in L^{p}(\mu,Y)^{*}$ and $\phi\in L^{p}(\mu,X)^{*}$ be a norm-preserving extension of $\psi$. Then there exist $w^{*}$-measurable norm-minimal representatives $\widetilde{\Psi}\in\mathcal{L}_{w^{*}}^{q}(\mu,Y^{*})$ and $\widetilde{\Phi}\in\mathcal{L}_{w^{*}}^{q}(\mu,X^{*})$ associated to $\psi$ and $\phi$ respectively such that

$$\widetilde{\Phi}|_{Y}(\omega)=\widetilde{\Psi}(\omega)\text{ for every }\omega\text{ and }\|\widetilde{\Phi}(\omega)\|=\|\widetilde{\Psi}(\omega)\|,\quad\mu-a.e.$$

We now focus on the stability of property-$(SU)$. Recall that $Y$ has property-$(SU)$ in $X$ if and only if $Y$ has property-$(U)$ in $X$ and the Hahn-Banach extension map $T:Y^{*}\to X^{*}$ is linear. Here $T(y^{*})=\{x^{*}\in X^{*}:\|x^{*}\|=\|y^{*}\|\text{ and }x^{*}|_{Y}=y^{*}\}$ for $y^{*}\in Y^{*}$. In this case, we also keep in mind the use of scalar lifting to obtain suitable representatives, as discussed in the proofs of Theorem 3.1 and Lemma 2.5.

###### Theorem 3.3.

Let $(\Omega,\Sigma,\mu)$ be a finite measure space and $Y$ be a subspace of $X$. Then $Y$ has property-$(SU)$ in $X$ if and only if $L^{p}(\mu,Y)$ has property-$(SU)$ in $L^{p}(\mu,X)$ for $1<p<\infty$.

###### Proof.

Suppose $Y$ has property-$(SU)$ in $X$ and $T:Y^{*}\to X^{*}$ is the linear Hahn-Banach extension operator. Then from Theorem 3.1, we have $L^{p}(\mu,Y)$ has property-$(U)$ in $L^{p}(\mu,X)$. Now let $S:L^{p}(\mu,Y)^{*}\to L^{p}(\mu,X)^{*}$ be the Hahn-Banach extension operator.

Claim : $S$ is linear.

Now, let $\psi_{1},\psi_{2}\in L^{p}(\mu,Y)^{*}$ and $\psi_{3}=\psi_{1}+\psi_{2}$. Now put $\phi_{i}=S(\psi_{i})$, $1\leq i\leq 3$. Clearly, $\phi_{i}$ are unique norm-preserving extensions of $\psi_{i}$, respectively.

Now, choose the norm-minimal $w^{*}$-measurable representatives

$$\Psi_{i}:\Omega\to Y^{*},\quad\Phi_{i}:\Omega\to X^{*}$$

of $\psi_{i}$ and $\phi_{i}$ respectively. Here we also have for each $y\in Y$, $\Psi_{3}(\omega)(y)=\Psi_{1}(\omega)(y)+\Psi_{2}(\omega)(y)$ $\mu$-a.e. as $\psi_{3}=\psi_{1}+\psi_{2}$. Define $h(\omega)=1+\sum_{i=1}^{3}\big(\|\Psi_{i}(\omega)\|+\|\Phi_{i}(\omega)\|\big)$, then $h\in L^{q}(\mu)$ and positive everywhere. Now apply Lemma 2.5 using the same $h$ and the same lifting to all $\Psi_{i}$ and $\Phi_{i}$. Denote the corresponding elements by $\widetilde{\Psi_{i}},\widetilde{\Phi_{i}}$. Finally from the proof of Lemma 2.5 and Theorem 3.1, we have the followings:

- $\widetilde{\Phi_{i}}$ represents $\phi_{i}$ and $\widetilde{\Psi_{i}}$ represents $\psi_{i}$.

- $\widetilde{\Phi_{i}}(\omega)|_{Y}=\widetilde{\Psi_{i}}(\omega)$ for all $\omega\in\Omega$.

- $\widetilde{\Psi_{3}}(\omega)=\widetilde{\Psi_{1}}(\omega)+\widetilde{\Psi_{2}}(\omega)$ for all $\omega\in\Omega$.

- $\|\widetilde{\Phi_{i}}(\omega)\|=\|\widetilde{\Psi_{i}}(\omega)\|$ $\mu$-a.e. $i=1,2,3$.

From the above, it is clear that there exists $N\in\Sigma$ such that $\mu(N)=0$ and for $1\leq i\leq 3$, we have $\widetilde{\Phi_{i}}(\omega)$ is a norm-preserving extension of $\widetilde{\Psi_{i}}(\omega)$ for all $\omega\in\Omega\setminus N$. Now as $Y$ has property-$(U)$ in $X$, we have $\widetilde{\Phi_{i}}(\omega)=T(\widetilde{\Psi_{i}}(\omega))$. Observe that for $\omega\in\Omega\setminus N,$

$$\displaystyle\widetilde{\Phi_{3}}(\omega) \displaystyle=T(\widetilde{\Psi_{3}}(\omega))$$

$$\displaystyle=T(\widetilde{\Psi_{1}}(\omega)+\widetilde{\Psi_{2}}(\omega))$$

$$\displaystyle=\widetilde{\Phi_{1}}(\omega)+\widetilde{\Phi_{2}}(\omega)\text{ [ Since \(T\) is linear ]}$$

Finally, assume $f\in L^{p}(\mu,X)$, then

$$\displaystyle S(\psi_{1}+\psi_{2})(f) \displaystyle=\phi_{3}(f)$$

$$\displaystyle=\int_{\Omega}\widetilde{\Phi_{3}}(\omega)(f(\omega))d\mu(\omega)$$

$$\displaystyle=\int_{\Omega}\widetilde{\Phi_{1}}(\omega)(f(\omega))d\mu(\omega)+\int_{\Omega}\widetilde{\Phi_{2}}(\omega)(f(\omega))d\mu(\omega)$$

$$\displaystyle=S(\psi_{1})(f)+S(\psi_{2})(f).$$

As $f\in L^{p}(\mu,X)$ is arbitrary, we get $S(\psi_{1}+\psi_{2})=S(\psi_{1})+S(\psi_{2})$. Also it is easy to check that $S(\alpha\psi)=\alpha S(\psi)$ for all $\alpha\in\mathbb{R}$ and $\psi\in L^{p}(\mu,Y)^{*}$. Hence $S$ is linear, and this completes the proof.

The converse follows from [4, Remark 3.5(a)] ∎

Now, we focus on the stability of property-$(wU)$. First, we recall the following theorem in this context from [12, Theorem 5.2].

###### Theorem 3.4.

Let $(\Omega,\Sigma,\mu)$ be a probability space and $Y$ be a subspace of $X$. Suppose $X^{*}$ has the RNP, then $Y$ has property-$(wU)$ in $X$ if and only if $L^{p}(\mu,Y)$ has property-$(wU)$ in $L^{p}(\mu,X)$ for $1<p<\infty$.

In this article, the authors considered the question ([12, Problem 5.3]) of whether the RNP hypothesis can be weakened. We provide a positive answer without requiring the RNP. To begin, we note that the proof of the preceding theorem relies on [7, Lemma 5], which gives an equivalent characterization for a norm-attaining functional $\psi\in L^{p}(\mu,X^{*})$, with $1<p<\infty$. That lemma, however, also uses the RNP assumption. Here we revisit these statements and establish them without imposing the RNP.

###### Lemma 3.5.

Let $(\Omega,\Sigma,\mu)$ be a finite measure space, $X$ be a Banach space and $1<p<\infty$ with $\frac{1}{p}+\frac{1}{q}=1$. Also let $\phi\in L^{p}(\mu,X)^{*}$ and there exists $f\in S_{L^{p}(\mu,X)}$ such that $\phi(f)=\|\phi\|$. If $\Phi\in L_{w^{*}}^{q}(\mu,X^{*})$ be a norm-minimal representative of $\phi$, then for almost all $\omega\in\Omega$, either $\Phi(\omega)=0$ or $\Phi(\omega)$ attains its norm.

###### Proof.

Let us denote $D=\{\omega\in\Omega:\|f(\omega)\|>0\},\;r(\omega)=\|\Phi(\omega)\|$ and $s(\omega)=\|f(\omega)\|$. Then recall that $\|r\|_{q}=\|\phi\|$ and $\|s\|_{p}=1$. Now, we have

$$\displaystyle\phi(f) \displaystyle=\int_{D}\Phi(\omega)(f(\omega))d\mu(\omega)$$

$$\displaystyle\leq\int_{D}\|\Phi(\omega)\|\|f(\omega)\|d\mu(\omega)$$

$$\displaystyle=\int_{D}r(\omega)s(\omega)d\mu(\omega)$$

$$\displaystyle\leq\|r\chi_{D}\|_{q}\|s\|_{p}$$

$$\displaystyle\leq\|r\|_{q}$$

$$\displaystyle=\|\phi\|$$

$$\displaystyle=\phi(f).$$

This implies that $\Phi(\omega)(f(\omega))=r(\omega)s(\omega)$ $\mu$-a.e. on $D$ and that $\Phi(\omega)=0$ $\mu$-a.e. on $\Omega\setminus D$. It follows that there exists a null set $N\in\Sigma$ such that $\Phi(\omega)=0$ for all $\omega\in(\Omega\setminus D)\setminus N$. Now we see that for all $\omega\notin N$, $\Phi(\omega)\neq 0$ implies $s(\omega)>0$.

For this let $\omega\notin N$ and $\Phi(\omega)\neq 0$. If possible let $s(\omega)=0$. But this implies that $\omega\notin D$. Consequently $\omega\in(\Omega\setminus D)\setminus N$. This follows that $\Phi(\omega)=0$, a contradiction. Recall that $s(\omega)=\|f(\omega)\|$ and $\Phi(\omega)(f(\omega))=r(\omega)s(\omega)$ $\mu$-a.e. on $D$, we have

$$\Phi(\omega)\Big(\frac{f(\omega)}{\|f(\omega)\|}\Big)=\frac{r(\omega)s(\omega)}{s(\omega)}=r(\omega)=\|\Phi(\omega)\|.$$

This completes the proof. ∎

Now, we see the converse of the above lemma.

###### Lemma 3.6.

Let $(\Omega,\Sigma,\mu)$ be a finite measure space, $X$ be a Banach space and $1<p<\infty$ with $\frac{1}{p}+\frac{1}{q}=1$. Also, let $\phi\in L^{p}(\mu,X)^{*}$ and that $\Phi\in L_{w^{*}}^{q}(\mu,X^{*})$ be the norm-minimal representative of $\phi$. Suppose there exists $f\in L^{p}(\mu,X)$ such that $\Phi=0$ almost everywhere on $\{\omega:f(\omega)=0\}$ and for almost everywhere on $\{\omega:f(\omega)\neq 0\}$,

$$\Phi(\omega)\Big(\frac{f(\omega)}{\|f(\omega)\|}\Big)=\|\Phi(\omega)\|.$$

Then there exists $g\in S_{L^{p}(\mu,X)}$ such that $\phi(g)=\|\phi\|$.

###### Proof.

First let $r(\omega)=\|\Phi(\omega)\|$ and hence $r\in L^{q}(\mu)$. Moreover, we have, $\|\phi\|=\|r\|_{q}$ and this follows that

$$\int_{\Omega}r(\omega)^{q}d\mu(\omega)=\|\phi\|^{q}.$$

Now, define $u:\Omega\to X$ by

$$u(\omega)=\Bigg\{\begin{array}[]{ll}\frac{f(\omega)}{\|f(\omega)\|},&f(\omega)\neq 0\\ 0,&f(\omega)=0.\end{array}$$

It is easy to check that $u$ is measurable as $f$ is measurable.

Claim : $\Phi(\omega)(u(\omega))=r(\omega),\;\mu-a.e.$

By assumption, we have $\Phi(\omega)(u(\omega))=\|\Phi(\omega)\|=r(\omega)$ almost everywhere on $\{\omega:f(\omega)\neq 0\}$. Also, almost everywhere on $\{\omega:f(\omega)=0\}$, we have $\Phi(\omega)(u(\omega))=0=\|\Phi(\omega)\|$ ( Since $\Phi=0$ almost everywhere on $\{\omega:f(\omega)=0\}$ ). Hence, we have $\Phi(\omega)(u(\omega))=r(\omega),\;\mu-a.e.$

Now let $P=\{\omega:\|\Phi(\omega)\|>0\}$. Since $\Phi=0$ almost everywhere on $\{\omega:f(\omega)=0\}$, one can easily check that $f(\omega)\neq 0$ almost everywhere on $P$. Hence $\|u(\omega)\|=1$ $\mu$-a.e. on $P$. Now, define $g:\Omega\to X$ by

$$g(\omega)=\Big(\frac{r(\omega)}{\|\phi\|}\Big)^{q-1}u(\omega).$$

It is easy to check that $g$ is measurable and $\|g(\omega)\|=\Big(\frac{r(\omega)}{\|\phi\|}\Big)^{q-1}$ $\mu$-a.e. on $P$. On $P^{c}$, $r(\omega)=0$, and therefore $g(\omega)=0$. Consequently,

$$\|g(\omega)\|=\left(\frac{r(\omega)}{\|\varphi\|}\right)^{q-1}\quad\mu\text{-a.e. on }\Omega.$$

Also, we have

$$\|g\|_{p}^{p}=\int_{\Omega}\Big(\frac{r(\omega)}{\|\phi\|}\Big)^{p(q-1)}d\mu(\omega)=\frac{1}{\|\phi\|^{q}}\int_{\Omega}r(\omega)^{q}d\mu(\omega)=1.$$

Hence, $g\in S_{L^{p}(\mu,X)}$. Again, by linearity of $\Phi(\omega)$, we have

$$\displaystyle\Phi(\omega)(g(\omega)) \displaystyle=\Big(\frac{r(\omega)}{\|\phi\|}\Big)^{q-1}\Phi(\omega)(u(\omega))$$

$$\displaystyle=\Big(\frac{r(\omega)}{\|\phi\|}\Big)^{q-1}r(\omega)\quad\mu-a.e.$$

$$\displaystyle=\frac{r(\omega)^{q}}{\|\phi\|^{q-1}}.$$

To see that $\|\phi\|=\phi(g)$, observe that

$$\phi(g)=\int_{\Omega}\Phi(\omega)(g(\omega))d\mu(\omega)=\frac{1}{\|\phi\|^{q-1}}\int_{\Omega}r(\omega)^{q}d\mu(\omega)=\frac{\|\phi\|^{q}}{\|\phi\|^{q-1}}=\|\phi\|.$$

This completes the proof. ∎

Now, we have the main theorem concerning property-$(wU)$.

###### Theorem 3.7.

Let $(\Omega,\Sigma,\mu)$ be a probability space and $Y$ be a subspace of $X$. Then $Y$ has property-$(wU)$ in $X$ if and only if $L^{p}(\mu,Y)$ has property-$(wU)$ in $L^{p}(\mu,X)$ for $1<p<\infty$.

###### Proof.

Suppose $Y$ has property-$(wU)$ in $X$. Let $\psi\in L^{p}(\mu,Y)^{*}$ and attains its norm on $f\in S_{L^{p}(\mu,Y)}$. Let $\phi_{1},\phi_{2}\in L^{p}(\mu,X)^{*}$ be two norm-preserving extensions of $\psi$. Clearly, $\phi_{1},\phi_{2}$ also attain their norm on $f$. Let $\Psi,\Phi_{1}$ and $\Phi_{2}$ are the norm-minimal representations of $\psi,\phi_{1}$ and $\phi_{2}$ respectively. Applying the common lifting construction used in the proof of Theorem 3.1, with the same lifting and the same dominating function for $\Psi,\Phi_{1},\Phi_{2}$, we obtain norm-minimal representatives $\widetilde{\Psi},\widetilde{\Phi}_{1},\widetilde{\Phi}_{2}$ satisfying the following properties.

- $\widetilde{\Phi_{i}}$ and $\widetilde{\Psi}$ are norm-minimal representatives of $\phi_{i}$ and $\psi$ respectively.

- $\widetilde{\Phi_{i}}(\omega)|_{Y}=\widetilde{\Psi}(\omega)$, for all $\omega\in\Omega$.

- $\|\widetilde{\Phi_{i}}(\omega)\|=\|\widetilde{\Psi}(\omega)\|$, $\mu$-a.e. $i=1,2$.

Applying Lemma 3.5 to $\psi\in L^{p}(\mu,Y)^{*}$ and its norm-minimal representative $\widetilde{\Psi}$, we see that, almost everywhere non-zero $\widetilde{\Psi}(\omega)$ attains its norm on $Y$. For almost all $\omega$ such that $\widetilde{\Psi}(\omega)\neq 0$, properties (b) and (c), together with property-$(wU)$ of $Y$ in $X$, imply

$$\widetilde{\Phi}_{1}(\omega)=\widetilde{\Phi}_{2}(\omega).$$

If $\widetilde{\Psi}(\omega)=0$, condition (c) implies that both extensions are zero. Therefore $\widetilde{\Phi}_{1}=\widetilde{\Phi}_{2}$, $\mu$-a.e., and consequently $\phi_{1}=\phi_{2}$.

For the converse, we use the equivalent condition in Theorem 1.4(c) of property-$(wU)$. For this let $x_{1}^{*},x_{2}^{*}\in NA(X)$ with $x_{i}^{*}(y_{i})=\|x_{i}^{*}\|$ and $x_{1}^{*}+x_{2}^{*}\in Y^{\perp}$, where $y_{i}\in S_{Y}$. We need to prove $x_{1}^{*}+x_{2}^{*}=0$. Now, observe that $\chi_{\Omega}x_{i}^{*}\in L^{q}(\mu,X^{*})\subseteq L^{p}(\mu,X)^{*}$ and $\chi_{\Omega}x_{i}^{*}(\chi_{\Omega}y_{i})=\|\chi_{\Omega}x_{i}^{*}\|$. Since $(x_{1}^{*}+x_{2}^{*})(y)=0$ for all $y\in Y$, we have $\chi_{\Omega}x_{1}^{*}+\chi_{\Omega}x_{2}^{*}\in L^{q}(\mu,Y^{\perp})\subseteq L^{p}(\mu,Y)^{\perp}$. As $L^{p}(\mu,Y)$ has the property-$(wU)$ in $L^{p}(\mu,X)$, we have $\chi_{\Omega}x_{1}^{*}+\chi_{\Omega}x_{2}^{*}=0$ and it follows that $x_{1}^{*}+x_{2}^{*}=0$. This completes the proof. ∎

## 4. Examples on class representatives

The following example shows that the pointwise extension depends on the choice of representatives. For a nonempty set $\Omega$, we denote the space $c_{0}(\Omega)$ to represent those $\zeta:\Omega\rightarrow\mathbb{R}$ that satisfy $|\zeta(\omega)|\geq\varepsilon$ for only finitely many $\omega$, for an $\varepsilon>0$.

###### Example 4.1.

Let $\Omega=[0,1]$ be the space endowed with the discrete topology and consider the Lebesgue measure space $([0,1],\Sigma,\mu)$. Define $X=\mathbb{R}\oplus_{1}c_{0}(\Omega)\oplus_{1}\mathbb{R}$ and $Y=\mathbb{R}\oplus_{1}c_{0}(\Omega)\oplus_{1}\{0\}$. Thus $\|(a,z,b)\|_{X}=|a|+\|z\|_{\infty}+|b|$. Also any $z\in c_{0}(\Omega)$, one can observe that $z(\omega)=0$ $\mu$-a.e.

Now for $\omega\in\Omega$, define $\Psi(\omega)\in Y^{*}$ and $\Phi(\omega)\in X^{*}$ by

$$\Psi(\omega)(a,z,0)=a\text{ and }\Phi(\omega)(a,z,b)=a+z(\omega).$$

Then one can check that $\|\Psi(\omega)\|=\|\Phi(\omega)\|=1$ and that the functions $\omega\mapsto\Psi(\omega)$ and $\omega\mapsto\Phi(\omega)$ are $w^{*}$-measurable. As $\mu$ is Lebesgue measure, one can also check that the norm functions $\omega\mapsto\|\Psi(\omega)\|\text{ and }\omega\mapsto\|\Phi(\omega)\|$ are in $L^{q}(\mu)$. Which in other words $\|\|\Psi(.)\|\|_{q}=\|\|\Phi(.)\|\|_{q}=1$.

Now, for $f\in L^{p}(\mu,X)$, write $f(\omega)=(a_{f}(\omega),z_{f}(\omega),b_{f}(\omega))$ and define

$$\phi(f)=\int_{\Omega}a_{f}(\omega)d\mu(\omega).$$

Now let $\psi=\phi|_{L^{p}(\mu,Y)}$. Then $\|\phi\|=\|\psi\|=1$. Now it is obvious that $\Psi$ represents $\psi$ and $\Phi$ represents $\phi$ in the sense of Theorem 2.1. Also, we have $\phi$ is a norm-preserving extension of $\psi$.

Now fix $\omega\in\Omega$ and $e_{\omega}\in c_{0}(\Omega)$ be defined by

$$e_{\omega}(s)=\Big\{\begin{array}[]{cc}1,&s=\omega,\\ 0,&s\neq\omega.\end{array}$$

Now, for $y_{\omega}=(0,e_{\omega},0)$, equation (8), gives

$$\Psi(\omega)(y_{\omega})=0,\quad\Phi(\omega)(y_{\omega})=1.$$

Therefore,

$$\Phi(\omega)|_{Y}\neq\Psi(\omega)\text{ for each }\omega\in\Omega.$$

On the other hand, for fixed $y=(a,z,0)\in Y$, $\Phi(\omega)(y)-\Psi(\omega)(y)=z(\omega)=0$, for $\mu$-a.e. Thus we have

$$[\Phi|_{Y}]=[\Psi]\text{ but }\Phi(\omega)|_{Y}\neq\Psi(\omega)\text{ for all }\omega\in\Omega.$$

###### Example 4.2.

Let $\Omega=[0,1]$ be the space endowed with the discrete topology and consider the Lebesgue measure space $([0,1],\Sigma,\mu)$. Define $X=\mathbb{R}\oplus_{1}c_{0}(\Omega)$ and consider the space $L^{p}(\mu,X)$. Now, for $f\in L^{p}(\mu,X)$, write $f(\omega)=(a_{f}(\omega),z_{f}(\omega))$. Define $\psi\in L^{q}(\mu,X^{*})$ by

$$\psi(f)=\int_{\Omega}a_{f}(\omega)d\mu(\omega).$$

Then, $\psi$ has two norm-minimal representatives $\Psi$ and $\Phi$ with $[\Phi]=[\Psi]$ such that $\Psi$ is strongly measurable and $\Phi$ is $w^{*}$-measurable which is not strongly measurable.

###### Proof.

For $\omega\in\Omega$, define $\Psi(\omega)\in X^{*}$ and $\Phi(\omega)\in X^{*}$ by

$$\Psi(\omega)(a,z)=a\text{ and }\Phi(\omega)(a,z)=a+z(\omega).$$

From Example 4.1, it is clear that both $\Psi,\Phi$ are norm-minimal representative of $\psi$ with $[\Psi]=[\Phi]$. Also, it is easy to check that $\Psi$ is Bochner measurable and $\Phi$ is $w^{*}$-measurable. Moreover, note that

$$\|\Phi(\omega_{1})-\Phi(\omega_{2})\|=2\text{ for }\omega_{1}\neq\omega_{2}.$$

This implies that the range of $\Phi$ is not essentially norm-separable and hence $\Phi$ is not strongly measurable. ∎

## 5. $w^{*}-w$-PC of unit norm functionals in $L^{p}(\mu,X)^{*}$

In this section, we mainly study the sufficient condition on $\psi\in L^{q}(\mu,X^{*})$ to be a $w^{*}-\sigma(L^{p}(\mu,X)^{*},L^{p}(\mu,X^{**})$-PC of $B_{L^{p}(\mu,X)^{*}}$. However, we are unable to conclude the same for general $\psi\in L^{p}(\mu,X)^{*}$. Moreover, we see that this investigation is highly dependent on the choice of a representative of $\psi$. We now raise the following question, which we answer in an non-affirmative sense subsequently.

###### Problem 5.1.

Let $X$ be a Banach space with $X^{*}$ having RNP, $(\Omega,\Sigma,\mu)$ be a measure space and $1<p<\infty$, $\frac{1}{p}+\frac{1}{q}=1$. Let $\psi\in S_{L^{q}(\mu,X^{*})}$ and $\Psi$ be a norm-minimal representative of $\psi$. If $\frac{\Psi(\omega)}{\|\Psi(\omega)\|}$ is a $w^{*}$-$w$-PC of $B_{X^{*}}$ $\mu$-a.e. with $\Psi(\omega)\neq 0$, can one conclude that $\psi$ is a $w^{*}$-$\sigma(L^{q}(\mu,X^{*}),L^{p}(\mu,X^{**}))$-PC of $B_{L^{q}(\mu,X^{*})}$?

Below is an example that serves as a counter example of the problem.

###### Example 5.2.

Let $X,\psi,\Psi$ and $\Phi$ be as in Example 4.2. Then every $\Phi(\omega)$ is $w^{*}-w$-PC but no $\Psi(\omega)$ is $w^{*}-w$-PC of $B_{X^{*}}$. Moreover $\psi$ is not a $w^{*}-w$-PC of $B_{L^{q}(\mu,X^{*})}$.

###### Proof.

First, recall that $\Psi(\omega)=(1,0)$ and $\Phi(\omega)=(1,e_{\omega})$, where

$$\Psi(\omega)(a,z)=a\text{ and }\Phi(\omega)(a,z)=a+z(\omega)$$

and $e_{\omega}(z)=z(\omega)$ for all $z\in c_{0}(\Omega)$.

Claim 1: Every $\Phi(\omega)$ is $w^{*}-w$-PC of $B_{X^{*}}$.

Let $\omega\in\Omega$ and $(a_{\alpha},b_{\alpha})\in B_{X^{*}}$ be a net such that

$$(a_{\alpha},b_{\alpha})\stackrel{{\scriptstyle w^{*}}}{{\longrightarrow}}\Phi(\omega)=(1,e_{\omega}).$$

This follows that $a_{\alpha}\to 1$ and $b_{\alpha}(\omega)\to 1$. Since, $\|b_{\alpha}\|_{1}\leq 1$, we have

$$\displaystyle\|b_{\alpha}-e_{\omega}\|_{1} \displaystyle=|b_{\alpha}(\omega)-1|+\sum_{\gamma\neq\omega}|b_{\alpha}(\gamma)|$$

$$\displaystyle\leq|b_{\alpha}(\omega)-1|+1-|b_{\alpha}(\omega)|$$

$$\displaystyle\leq 2|b_{\alpha}(\omega)-1|.$$

Hence, we have $b_{\alpha}\to e_{\omega}$ and this follows that $(a_{\alpha},b_{\alpha})\stackrel{{\scriptstyle\|.\|}}{{\longrightarrow}}(1,e_{\omega})$. Therefore $\Phi(\omega)$ is a $w^{*}-\|.\|$-PC and this implies $\Phi(\omega)$ is $w^{*}-w$-PC. Hence the claim follows.

Claim 2: No $\Psi(\omega)$ is $w^{*}-w$-PC of $B_{X^{*}}$.

Choose distinct $\omega_{n}\in\Omega$ and hence $z(\omega_{n})\to 0$ for all $z\in c_{0}(\Omega)$. Consequently, we have

$$(1,e_{\omega_{n}})\stackrel{{\scriptstyle w^{*}}}{{\longrightarrow}}(1,0)=\Psi(\omega).$$

Note that for $\chi_{\Omega}:\Omega\rightarrow\mathbb{R}$, $x^{**}=(0,\chi_{\Omega})\in X^{**}$ satisfies

$$x^{**}(1,e_{\omega_{n}})=1\text{ but }x^{**}(1,0)=0.$$

This follows that $(1,e_{\omega_{n}})\stackrel{{\scriptstyle w}}{{\nrightarrow}}(1,0)$. Hence $\Psi(\omega)$ is not a $w^{*}-w$-PC of $B_{X^{*}}$ and the claim is proved.

Claim 3: $\psi$ is not a $w^{*}-w$-PC of $B_{L^{q}(\mu,X^{*})}$.

Choose distinct $\omega_{n}\in\Omega$ and define $\psi_{n}\in B_{L^{q}(\mu,X^{*})}$ by

$$\psi_{n}(f)=\int_{\Omega}\big(a(\omega)+z(\omega)(\omega_{n})\big)d\mu(\omega),$$

$\text{ where }f\in L^{p}(\mu,X)$ and $f(\omega)=\big(a(\omega),z(\omega)\big)$. It is clear that $\psi_{n}$ is represented by the strongly measurable function $\psi_{n}$, defined by $\psi_{n}(\omega)=(1,e_{\omega_{n}})$. Now observe that

$$|a(\omega)+z(\omega)(\omega_{n})|\leq|a(\omega)|+\|z(\omega)\|_{\infty}=\|f(\omega)\|_{X}.$$

Hence, from Hölder’s inequality, we have $\|\psi_{n}\|\leq 1$. By choosing $f=(1,0)$, one can see $\|\psi_{n}\|=1$. Let $f\in L^{p}(\mu,X)$, where

$$f(\omega)=\bigl(a_{f}(\omega),z_{f}(\omega)\bigr),$$

and define

$$v_{f}=\int_{\Omega}z_{f}(\omega)d\mu(\omega).$$

Since the canonical projection from $\mathbb{R}\oplus_{1}c_{0}(\Omega)$ onto $c_{0}(\Omega)$ is bounded and linear, the function $\omega\mapsto z_{f}(\omega)$ belongs to $L^{p}(\mu,c_{0}(\Omega))$. Moreover, since $\mu(\Omega)<\infty$, Hölder’s inequality implies that $\omega\mapsto z_{f}(\omega)$ also belongs to $L^{1}(\mu,c_{0}(\Omega))$. Therefore, its Bochner integral is well defined and belongs to $c_{0}(\Omega)$. It follows that

$$v_{f}=\int_{\Omega}z_{f}(\omega)d\mu(\omega)\in c_{0}(\Omega).$$

Writing $v_{f}=(v_{f}(\gamma))_{\gamma\in\Omega}$, fix $\gamma\in\Omega$ and consider the continuous coordinate functional

$$\delta_{\gamma}:c_{0}(\Omega)\longrightarrow\mathbb{R},\qquad\delta_{\gamma}(z)=z(\gamma).$$

Since bounded linear operators commute with the Bochner integral, we obtain

$$\displaystyle v_{f}(\gamma)=\delta_{\gamma}(v_{f}) \displaystyle= \displaystyle\delta_{\gamma}\left(\int_{\Omega}z_{f}(\omega)d\mu(\omega)\right)$$

$$\displaystyle= \displaystyle\int_{\Omega}\delta_{\gamma}\bigl(z_{f}(\omega)\bigr)d\mu(\omega)$$

$$\displaystyle= \displaystyle\int_{\Omega}z_{f}(\omega)(\gamma)d\mu(\omega).$$

$$\mbox{Now,}\penalty\ \penalty\ \psi_{n}(f)-\psi(f)=\int_{\Omega}z_{f}(\omega)(\omega_{n})d\mu(\omega)=v_{f}(\omega_{n})\rightarrow 0,$$

since $v_{f}\in c_{0}(\Omega)$ and $\omega_{n}$ are distinct. This follows that $\psi_{n}\stackrel{{\scriptstyle w^{*}}}{{\longrightarrow}}\psi$.

Now let $E:X\to L^{p}(\mu,X)$ be the canonical isometric embedding defined by $E(x)(\omega)=x$. So $E^{**}:X^{**}\to L^{p}(\mu,X)^{**}$. Let $x^{**}=(0,I)\in X^{**}$ and hence $G=E^{**}x^{**}\in L^{p}(\mu,X)^{**}$, where $I(\omega)=1$ for all $\omega\in\Omega$. By definition,

$$G(\phi)=x^{**}(E^{*}\phi),\quad\phi\in L^{q}(\mu,X^{*}).$$

Now, one can easily check that $E^{*}\psi_{n}=(1,e_{\omega_{n}})$ and $E^{*}\psi=(1,0)$. This follows that

$$G(\psi_{n})=1\text{ for every }n\text{ and }\quad G(\psi)=0.$$

Hence $\psi$ is not a $w^{*}-w$-PC of $B_{L^{q}(\mu,X^{*})}$ and the claim is proved. ∎

Now, we conclude about $w^{*}-w$-PC of elements in $L^{q}(\mu,X^{*})$ of unit norms. First, we recall the following in our context. In [18], the author introduces a stronger version of an ideal in Banach spaces, known as a strict ideal.

###### Definition 5.3.

A closed subspace $Y$ of a Banach space $X$ is called a strict ideal if there exists a norm one projection $P:X^{*}\rightarrow X^{*}$ with $\ker(P)=Y^{\perp}$ and $B_{P(X^{*})}$ is $w^{*}$-dense in $B_{X^{*}}$.

In [18, Lemma 1] it is established that a subspace $Y$ of $X$ is a strict ideal in $X$ if and only if $Y\subseteq X\subseteq Y^{**}$ under the canonical embedding of $Y$ in $Y^{**}$. An easy example of a strict ideal is a Banach space $X$ under its canonical embedding in $X^{**}.$ Following the natural inclusion $L^{p}(\mu,X)\subseteq L^{p}(\mu,X^{**})\subseteq L^{p}(\mu,X)^{**}$, it is now clear that $L^{p}(\mu,X)$ is a strict ideal in $L^{p}(\mu,X^{**})$, $1\leq p<\infty$.

###### Remark 5.4.

Suppose that $X$ is a strict ideal of a Banach space $Z$, fix its linear Hahn-Banach extension operator $H:X^{*}\to Z^{*}.$ Then it satisfies

$$H(x^{*})|_{X}=x^{*},\quad\|H(x^{*})\|=\|x^{*}\|\text{ and }\overline{H(B_{X^{*}})}^{\sigma(Z^{*},Z)}=B_{Z^{*}}.$$

Then it is evident that $x_{\alpha}^{*}\stackrel{{\scriptstyle\sigma(X^{*},Z)}}{{\longrightarrow}}x^{*}\iff H(x_{\alpha}^{*})\stackrel{{\scriptstyle\sigma(Z^{*},Z)}}{{\longrightarrow}}H(x^{*})$. This fact is useful in our next observation.

We need the following theorem from [15, Proposition 2.1] which generalizes [9, Lemma 2.14].

###### Theorem 5.5.

Let $X$ and $Z$ be Banach spaces where $X$ is a strict ideal of $Z$. Then the following are equivalent.

- $x^{*}\in S_{X^{*}}$ has a unique Hahn-Banach extension to a functional on $Z$.

- The function $I:(B_{X^{*}},w^{*})\to(B_{X^{*}},\sigma(X^{*},Z))$ is continuous at $x^{*}$.

Now, we have the following theorem. The $w^{*}$-topology on $L^{q}(\mu,X^{*})$ is simply $\sigma(L^{q}(\mu,X^{*}),L_{p}(\mu,X))$.

###### Theorem 5.6.

Let $X$ be a Banach space, $(\Omega,\Sigma,\mu)$ be a measure space and $1<p<\infty$, $\frac{1}{p}+\frac{1}{q}=1$. Let $\psi\in S_{L^{q}(\mu,X^{*})}$. If $\frac{\psi(\omega)}{\|\psi(\omega)\|}$ is $w^{*}$-$w$-PC of $B_{X^{*}}$ $\mu$-a.e. whenever $\psi(\omega)\neq 0$, then $\psi$ is a $w^{*}$-$\sigma(L^{p}(\mu,X)^{*},L^{p}(\mu,X^{**}))$-PC of $B_{L^{p}(\mu,X)^{*}}$.

###### Proof.

Put $E=L^{p}(\mu,X)$ and $Z=L^{p}(\mu,X^{**})$. Under the canonical embeddings,

$$E\subseteq Z\subseteq E^{**},$$

so $E$ is a strict ideal in $Z$. Therefore, by Theorem 5.5, it is enough to prove that $\psi$, regarded as an element of $E^{*}$, has a unique norm-preserving extension to $Z$. Define $\widehat{\psi}\in Z^{*}$ by

$$\widehat{\psi}(u)=\int_{\Omega}u(\omega)\bigl(\psi(\omega)\bigr)d\mu(\omega),\qquad u\in Z.$$

By Holder’s inequality, $\|\widehat{\psi}\|\leq\|\psi\|_{q}=1$. Moreover, for every $f\in E$,

$$\widehat{\psi}(f)=\int_{\Omega}\psi(\omega)\bigl(f(\omega)\bigr)d\mu(\omega)=\psi(f).$$

Thus $\widehat{\psi}$ extends $\psi$, and consequently

$$1=\|\psi\|\leq\|\widehat{\psi}\|\leq 1.$$

Hence $\widehat{\psi}$ is a norm-preserving extension of $\psi$ to $Z$. Since $\psi\in L^{q}(\mu,X^{*})$ is strongly measurable, its norm-minimal representative may be chosen to be $\psi$ itself. As $L^{p}(\mu,X)\subseteq L^{p}(\mu,X^{**})$, $\psi$ has a Hahn-Banach extension $\phi$ over $L^{p}(\mu,X^{**})$.

Applying Corollary 3.2 for the function $\Phi$, we obtain a norm-minimal $w^{*}$-measurable representative

$$\Phi:\Omega\longrightarrow X^{***}$$

of $\phi$ such that

$$\Phi(\omega)|_{X}=\psi(\omega)$$

and

$$\|\Phi(\omega)\|=\|\psi(\omega)\|$$

for $\mu$-a.e. Fix $\omega$ outside the corresponding null set. If $\psi(\omega)=0$, then the norm equality gives $\Phi(\omega)=0$. Suppose that $\psi(\omega)\neq 0$. By hypothesis,

$$\frac{\psi(\omega)}{\|\psi(\omega)\|}$$

is a $w^{*}$-$w$ point of continuity of $B_{X^{*}}$. Since $X$ is a strict ideal in $X^{**}$, Theorem 5.5 shows that $\psi(\omega)$ has a unique norm-preserving extension to $X^{**}$. Both $\Phi(\omega)$ and the canonical image $J_{X^{*}}\psi(\omega)$ are such extensions. Therefore,

$$\Phi(\omega)=J_{X^{*}}\psi(\omega)$$

for $\mu$-almost every $\omega\in\Omega$. Consequently, for every $u\in Z$,

$$\displaystyle\phi(u) \displaystyle=\int_{\Omega}\Phi(\omega)\bigl(u(\omega)\bigr)d\mu(\omega)$$

$$\displaystyle=\int_{\Omega}J_{X^{*}}\psi(\omega)\bigl(u(\omega)\bigr)d\mu(\omega)$$

$$\displaystyle=\int_{\Omega}u(\omega)\bigl(\psi(\omega)\bigr)d\mu(\omega)$$

$$\displaystyle=\widehat{\psi}(u).$$

Thus $\phi=\widehat{\psi}$, and hence $\psi$ has a unique norm-preserving extension to $Z$. Another application of Theorem 5.5 now shows that $\psi$ is a $w^{*}\text{-}\sigma\bigl(L^{p}(\mu,X)^{*},L^{p}(\mu,X^{**})\bigr)$ point of continuity of $B_{L^{p}(\mu,X)^{*}}$. ∎

However, we do not have a similar result for the converse of Theorem 5.6.

###### Problem 5.7.

Let $X$ be a Banach space where $X^{*}$ has RNP, $(\Omega,\Sigma,\mu)$ be a measure space and $1<p<\infty$, $\frac{1}{p}+\frac{1}{q}=1$. Let $\psi\in S_{L^{q}(\mu,X^{*})}$ is a $w^{*}-w$-PC of $B_{L^{q}(\mu,X^{*})}$ . Can we say $\frac{\psi(\omega)}{\|\psi(\omega)\|}$ is $w^{*}$-$w$-PC of $B_{X^{*}}$ $\mu$-a.e. with $\psi(\omega)\neq 0$?

###### Theorem 5.8.

Let $X$ be a Banach space, $(\Omega,\Sigma,\mu)$ a measure space and $1<p<\infty$, $\frac{1}{p}+\frac{1}{q}=1$. Let $(E_{i})\subseteq\Sigma$ be a countable or finite family of pairwise disjoint sets with $\mu(A_{i})>0$. Then $g=\sum\limits_{i=1}^{\infty}x_{i}^{*}\chi_{E_{i}}\in S_{L^{p}(\mu,X)^{*}}$ is a $w^{*}$-$\sigma(L^{p}(\mu,X)^{*},L^{p}(\mu,X^{**}))$-PC of $B_{L^{p}(\mu,X)^{*}}$ if and only if $\frac{x_{i}^{*}}{\|x_{i}^{*}\|}$ is a $w^{*}$-$w$-PC of $B_{X^{*}}$ for all $i$.

###### Proof.

Suppose that $g=\sum\limits_{i=1}^{\infty}x_{i}^{*}\chi_{E_{i}}\in S_{L^{p}(\mu,X)^{*}}$ is a $w^{*}$-$\sigma(L^{p}(\mu,X)^{*},L^{p}(\mu,X^{**}))$-PC of $B_{L^{p}(\mu,X)^{*}}$. Let $(y_{\alpha}^{*})$ be a net in $B_{X^{*}}$ such that $y_{\alpha}^{*}\xrightarrow{w^{*}}x_{k}^{*}/\|x_{k}^{*}\|$ for some $k$, then define $g_{\alpha}=\sum_{i\neq k}x_{i}^{*}\chi_{E_{i}}+\|x_{k}^{*}\|y_{\alpha}^{*}\chi_{E_{k}}\in B_{L^{p}(\mu,X)^{*}}.$ Then $g_{\alpha}\xrightarrow{w^{*}}g$.

By assumption, $g_{\alpha}\xrightarrow{\sigma(L^{p}(\mu,X)^{*},L^{p}(\mu,X^{**}))}g$.

Thus $\|x_{k}^{*}\|y_{\alpha}^{*}\chi_{E_{k}}\xrightarrow{\sigma(L^{p}(\mu,X)^{*},L^{p}(\mu,X^{**}))}x_{k}^{*}\chi_{E_{k}}.$

So, $y_{\alpha}^{*}\chi_{E_{k}}\xrightarrow{\sigma(L^{p}(\mu,X)^{*},L^{p}(\mu,X^{**}))}\frac{x_{k}^{*}}{\|x_{k}^{*}\|}\chi_{E_{k}}.$ Hence, $y_{\alpha}^{*}\xrightarrow{w}x_{k}^{*}/\|x_{k}^{*}\|.$ The converse follows from Theorem 5.6. ∎

###### Corollary 5.9.

Let $X$ be a Banach space, $(\Omega,\Sigma,\mu)$ a measure space and $1<p<\infty$, $\frac{1}{p}+\frac{1}{q}=1$. Let

$$\mathcal{A}=\{g\in S_{L^{q}(\mu,X^{*})}:g=\sum_{i=1}^{\infty}x_{i}^{*}\chi_{E_{i}},\ x_{i}^{*}\in X^{*},E_{i}\in\Sigma,\forall i\}.$$

Then the following are equivalent.

- Each element of $\mathcal{A}$ has a unique Hahn-Banach extension to a functional on $L^{p}(\mu,X^{**}).$

- $X$ is Hahn-Banach smooth.

- $L^{p}(\mu,X)$ is Hahn-Banach smooth.

- Each element of $\mathcal{A}$ has a unique Hahn-Banach extension to a functional on $L^{p}(\mu,X)^{**}.$

###### Proof.

$(a)\Rightarrow(b).$ Let $x^{*}\in S_{X^{*}}.$ Then $x^{*}\chi_{\Omega}\in\mathcal{A}.$ Since $x^{*}\chi_{\Omega}$ has unique Hahn-Banach extension to a functional on $L^{p}(\mu,X^{**})$, what follows from Theorem 5.5 and the discussion above,

$$I:\Big(B_{L^{p}(\mu,X)^{*}},\sigma\big(L^{p}(\mu,X)^{*},L^{p}(\mu,X)\big)\Big)\to\Big(B_{L^{p}(\mu,X)^{*}},\;\sigma\big(L^{p}(\mu,X)^{*},L^{p}(\mu,X^{**})\big)\Big)$$

is continuous at $x^{*}\chi_{\Omega}$. Then by Theorem 5.8, $x^{*}$ is $w^{*}-w$-PC. This follows that each $x^{*}\in S_{X^{*}}$ is $w^{*}-w$-PC and hence $X$ is Hahn-Banach smooth.

$(b)\Rightarrow(c)$ follows from Corollary 8 of [10].

$(c)\Rightarrow(d)\Rightarrow(a)$ is obvious. ∎
