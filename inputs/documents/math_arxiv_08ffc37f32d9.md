---
url: https://arxiv.org/abs/2611.28069v1
published: 2026-11-13T11:13:00+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# On Tensor Invertibility and Spectral Localization under the M-Product

The growth of multidimensional data demands rigorous multilinear algebraic frameworks. While $M$-product tensor transformations mimic matrix operations over a commutative ring of tubal scalars, the presence of zero-divisors has historically limited theoretical analysis. To overcome these limitations, in this paper, we introduce a novel tubal determinant to rigorously define tensor invertibility and resolve the zero-divisor effect (McCoy defect). In addition to this, we prove a tubal rank-nullity theorem using projective submodules and formalize tubal spectral analysis, yielding a novel Gershgorin hypersphere theorem. In addition to this, we find the Frobenius perturbation bounds for the pseudoinverse. Supporting the theoretical algebraic results, some numerical examples and visual illustrations are also provided in this paper. Finally, the theoretical results are applied experimentally for numerical illustrations. These results are essential and form the backbone for the theoretical analysis of tensor-based algorithms.

## 1 Introduction

The excessive growth of multidimensional data in modern engineering, including machine learning [14], signal processing [27], and computer vision [25], has driven the need for rigorous multilinear algebraic frameworks. While traditional tensor decompositions, such as the canonical polyadic [20, 11], tensor-train [24, 8], and Tucker decompositions [4, 9], have proven highly effective for data compression and representation, they often suffer from a loss of the algebraic structures native to matrix theory. To bridge this gap, the $t$-product was introduced by Kilmer et al. [19, 18], allowing third-order tensors to be analyzed following the matrix structures. This framework was later generalized by Kernfeld et al. [17] to the $M$-product, and subsequently extended to arbitrary $d$th-order tensors [28], giving rise to a family of matrix-mimicking tensor-tensor products based on invertible linear transformations.

The $M$-product maps tensors into a module over a commutative ring of tubal scalars, $\mathbb{K}_{M}$. Under the $M$-product, classical matrix operations have been successfully generalized to tensors, leading to state-of-the-art computational results in robust tensor PCA [29, 21], tensor completion [32, 12], and optimization [6, 34]. However, while the computational aspects of the $M$-product have been extensively explored, a rigorous, purely algebraic analysis remains underdeveloped, with only a few studies present in the literature by Avron and Mor [3] and Dunbar and Newman [5]. The primary mathematical challenge in tubal tensor algebra is that $\mathbb{K}_{M}$ does not form a field and consequently consists of zero-divisors. Without formalizing concepts like ideals, idempotents, and annihilators within the tubal domain, the theoretical analysis of tensor algorithms remains incomplete.

The primary mathematical hurdle in tubal tensor algebra is that $\mathbb{K}_{M}$ does not form a field, but it is a commutative ring equipped with zero-divisors. In the absence of formalized concepts such as ideals, idempotents, and annihilators within the tubal domain, fundamental notions like linear independence, determinants, and invertibility break down. Without these, proving the exactness, stability, or convergence of tensor-based algorithms remains heuristically driven rather than mathematically guaranteed. To address these gaps, this paper presents a comprehensive algebraic formalization of matrix-mimicking tubal tensor algebra. By leveraging commutative algebra [22, 10, 2], we rigorously define the necessary elements to analyze tensors over $\mathbb{K}_{M}$. The main contributions of the paper are as follows,

1.  Developed some of the foundational results for tensor algebra.

2.  Introduced determinant for tensors with novel theorems including invertibility of tensors and resolution of McCoy defect.

3.  Established tubal rank-nullity theorem for tubal tensor algebra.

4.  Proposed spectral analysis for tensors with novel tubal spectral-divisor theorem and Gershgorin hypersphere theorem.

5.  Proved computational applicability of the tubal algebra through gradient descent, pseudoinverse bounds, and the Kaczmarz algorithm.

For consistent notation, we have represented tensors as calligraphic ‘$\mathcal{A}$’, tubal scalars as bold small alphabets ‘$\mathbf{a}$’, tubal vectors as vectorized calligraphic ‘$\vec{\mathcal{A}}$’, field scalars as small alphabets ‘$a$’, field matrices as capital alphabets ‘$A$’, fields as blackboard bold ‘$\mathbb{A}$’, and sets, spaces and submodules as script ‘$\mathscr{A}$’.

The rest of the paper is organized as follows. Section 2 reviews the necessary prerequisites and existing literature in tubal algebra. Section 3 develops the proposed tubal tensor algebra, including the tubal determinant and rank-nullity theorem. Section 4 formalizes tubal spectral analysis and establishes the Gershgorin hypersphere theorem. Section 5 demonstrates the utility of these foundations through practical applications in tensor optimization and pseudo-inversion. Finally, Section 6 concludes the paper with future directions.

## 2 Matrix-Mimicking Tensor Products

Before getting deep into the definitions and properties of tubal tensor algebra, some of the basic definitions required for understanding the subsequent paper are provided in this subsection. We assume the basic results, including definitions of group, ring, and field, as prerequisites. We provide the necessary definitions required for understanding the subsequent sections.

A left $\mathscr{R}$-module is an abelian group $(\mathscr{M},+)$ where, $(\mathscr{R},+,\times)$ is a ring with identity $\mathbf{1}_{\mathscr{R}}$, equipped with a scalar multiplication operation $\ast:\mathscr{R}\times\mathscr{M}\to\mathscr{M}$, satisfying the following properties for all $\alpha,\beta\in\mathscr{R}$ and $\mu,\nu\in\mathscr{M}$,

1.  Distributivity over module addition: $\alpha\ast(\mu+\nu)=\alpha\ast\mu+\alpha\ast\nu$,

2.  Distributivity over ring addition: $(\alpha+\beta)\ast\mu=\alpha\ast\mu+\beta\ast\mu$,

3.  Associativity of scalar multiplication: $(\alpha\times\beta)\ast\mu=\alpha\times(\beta\ast\mu)$,

4.  Unital identity: $\mathbf{1}_{\mathscr{R}}\ast\mu=\mu$.

A module is called a free module if there exists a finite set of basis elements that spans the whole module. Let $\mathscr{M}$ be a free module over a ring $(\mathscr{R},+,\times)$. A submodule $\mathscr{P}\subseteq\mathscr{M}$ is called a projective submodule if it is a direct summand of a free module.

Let $\mathbb{F}$ be a field. An associative $\mathbb{F}$-algebra is a set $\mathscr{A}$ equipped with addition, scalar multiplication, and vector multiplication operations such that

1.  $(\mathscr{A},+,\ast)$ forms a vector space over the field $\mathbb{F}$,

2.  $(\mathscr{A},+,\times)$ forms a ring,

3.  For any $a\in\mathbb{F}$ and $\alpha,\beta\in\mathscr{A}$, we have, $a\ast(\alpha\times\beta)=(a\ast\alpha)\times\beta=\alpha\times(a\ast\beta)$.

Now, we are equipped with the required definitions and properties. The next sections will emphasize an explanation of existing discussion and research regarding tubal tensor algebra, followed by proposed definitions, properties, and theorems to understand the tubal algebra better.

### 2.1 $d$th-order Matrix-Mimicking Tensor Products

The definition and some of the properties for tensors of order three already exist in the literature [3, 5], but it still lacks for higher-dimensional tensors. Hence, in this subsection we extend the definitions required to high-dimensional tensors.

###### Definition 2.1 (Tubal scalars).

For tubal scalars $\mathbf{a},\mathbf{b}\in\mathbb{F}^{1\times 1\times n_{3}\times n_{4}\times\dots\times n_{d}}$ there exists matrix $M\in\mathrm{GL}_{N}(\mathbb{F})$ where, $\mathrm{GL}_{N}(\mathbb{F})=\{M\in\mathscr{M}_{N\times N}(\mathbb{F})~|~\mathrm{det}(M)\neq 0\}$ is general linear group over field $\mathbb{F}$, $N=n_{3}n_{4}\dots n_{d}$, $\mathbb{F}=\mathbb{R}$ or, $\mathbb{C}$ and $M=M_{n_{d}}\otimes\dots\otimes M_{n_{4}}\otimes M_{n_{3}}$ where, $M_{n_{i}}\in\mathrm{GL}_{n_{i}}(\mathbb{F})$ then, $\mathbb{K}_{M}\equiv(\mathbb{F}^{N},+,\circ_{M})$ forms a commutative ring with identity where, $\circ_{M}$ is defined as,

$$\mathbf{a}\circ_{M}\mathbf{b}=\texttt{devec}(M^{-1}(M\texttt{vec}(\mathbf{a})\odot M\texttt{vec}(\mathbf{b})))\in\mathbb{F}^{1\times 1\times n_{3}\times n_{4}\times\dots\times n_{d}},$$

where, vec and devec are linear operators assuming column-major vectorization, and $\odot$ is element-wise multiplication. The equation is equivalent to $\mathbf{a}\circ_{M}\mathbf{b}=\mathfrak{M}^{-1}(\mathfrak{M}(\mathbf{a})\odot\mathfrak{M}(\mathbf{b}))$ where, $\mathfrak{M}(\mathbf{a})=\mathbf{a}\times_{3}M_{n_{3}}\times_{4}M_{n_{4}}\dots\times_{d}M_{n_{d}}$ and $\mathfrak{M}^{-1}(\mathbf{a})=\mathbf{a}\times_{d}M_{n_{d}}^{-1}\dots\times_{4}M^{-1}_{n_{4}}\times_{3}M^{-1}_{n_{3}}$.

Here, we represent the additive identity of $\mathbb{K}_{M}$ as $\mathbint{0}$ and multiplicative identity as $\mathbint{1}$. It is clear from Definition 2.1 that $\mathbb{K}_{M}$ is not a division ring. However, the pseudoinverse for every element exists. Hence, it is defined as follows.

###### Definition 2.2 ([3, Lemma 6 and 7]).

The pseudoinverse for a tubal scalar $\mathbf{a}\in\mathbb{K}_{M}$, is defined as $\mathbf{a}^{\dagger}=\mathfrak{M}^{-1}((\mathfrak{M}(\mathbf{a}))^{\dagger})$ where, for each $x$ in $\mathfrak{M}(\mathbf{a})$, the corresponding $(\mathfrak{M}(\mathbf{a}))^{\dagger}$ is $x^{-1}$ if $x\neq 0$, and $0$ otherwise.

###### Remark 2.1 ([3, Definition 8]).

It is important to note that $\mathbb{K}_{M}$ is Von-Neumann regular that is, for every $\mathbf{a}\in\mathbb{K}_{M}$, there exists an element $\mathbf{x}\in\mathbb{K}_{M}$ such that $\mathbf{a}=\mathbf{a}\circ_{M}\mathbf{x}\circ_{M}\mathbf{a}$.

###### Remark 2.2.

It is clear that $\mathbb{K}_{M}$ is isomorphic to $(\mathbb{F}^{N},+,\odot)$, that is, the direct product of fields. Hence, using Wedderburn-Artin Theorem [33, 2] and Remark 2.1, $\mathbb{K}_{M}$ is semisimple Artinian ring.

While being mathematically consistent, it is difficult to interpret the results with direct elements of $\mathbb{K}_{M}$. Hence, we will define a mapping which aids in the visualisation of results in the following sections.

###### Definition 2.3 ([5, Proposition 2.1]).

According to Remark 2.2, there exists a linear mapping $\Phi:\mathbb{K}_{M}\to\mathbb{F}^{N}$ such that $\Phi(\mathbf{a})=M\texttt{vec}(\mathbf{a})$ for $\mathbf{a}\in\mathbb{K}_{M}$. Also, define the inverse linear mapping $\Phi^{-1}:\mathbb{F}^{N}\to\mathbb{K}_{M}$ as $\Phi^{-1}(b)=\texttt{devec}(M^{-1}(b))$ for $b\in\mathbb{F}^{N}$.

###### Lemma 2.1 ([17, Theorem 4.1]).

$\mathbb{K}_{M}^{k}$ is a free module over $\mathbb{K}_{M}$ of rank $k$.

As a result of Lemma 2.1, multiplication of tubal scalars with tubal vectors and tensors is defined. For example, for tubal scalar $\mathbf{a}\in\mathbb{K}_{M}$ and tubal vector $\vec{\mathcal{Q}}=[\mathbf{q}_{1},\mathbf{q}_{2},\dots,\mathbf{q}_{k}]^{\top}\in\mathbb{K}_{M}^{k}$, the product $\mathbf{a}\circ_{M}\vec{\mathcal{Q}}=[\mathbf{a}\circ_{M}\mathbf{q}_{1},\mathbf{a}\circ_{M}\mathbf{q}_{2},\dots,\mathbf{a}\circ_{M}\mathbf{q}_{k}]^{\top}$ is well defined. The same will follow for tensors (also called tubal matrices) as well.

###### Definition 2.4 (Matrix-mimicking tensor product of order $d$).

For tensors $\mathcal{A}\in\mathbb{F}^{n_{1}\times\ell\times n_{3}\times n_{4}\times\dots\times n_{d}}\equiv\mathbb{K}_{M}^{n_{1}\times\ell}$ and $\mathcal{B}\in\mathbb{F}^{\ell\times n_{2}\times n_{3}\times n_{4}\times\dots\times n_{d}}\equiv\mathbb{K}_{M}^{\ell\times n_{2}}$ there exists $M\in\mathrm{GL}_{N}(\mathbb{F})$ where, $N=n_{3}n_{4}\dots n_{d}$, $\mathbb{F}=\mathbb{R}$ or, $\mathbb{C}$ and $M=M_{n_{d}}\otimes\dots\otimes M_{n_{4}}\otimes M_{n_{3}}$ then, the tensor product $\mathcal{A}\star_{M}\mathcal{B}\in\mathbb{F}^{n_{1}\times n_{2}\times n_{3}\times n_{4}\times\dots\times n_{d}}$ is defined as,

$$(\mathcal{A}\star_{M}\mathcal{B})^{[i,j]}=\sum_{r=1}^{\ell}\mathcal{A}^{[i,r]}\circ_{M}\mathcal{B}^{[r,j]}\in\mathbb{F}^{1\times 1\times n_{3}\times n_{4}\times\dots\times n_{d}},$$

for $i\in[n_{1}]$ and $j\in[n_{2}]$ where, $\circ_{M}$ is defined in Definition 2.1.

###### Lemma 2.2.

For the field $(\mathbb{F},+,\ast)$, the structure $(\mathbb{K}_{M},+,\ast,\circ_{M})$ forms an associative $\mathbb{F}$-algebra.

###### Proof.

Using Definition 2.1 and the fact that $\mathfrak{M}$ and $\mathfrak{M}^{-1}$ are linear operators, we can easily prove that, $a\ast(\mathbf{a}\circ_{M}\mathbf{b})=(a\ast\mathbf{a})\circ_{M}\mathbf{b}=\mathbf{a}\circ_{M}(a\ast\mathbf{b})$ where, $a\in\mathbb{F}$ and $\mathbf{a},\mathbf{b}\in\mathbb{K}_{M}$. Hence, the structure $(\mathbb{K}_{M},+,\ast,\circ_{M})$ forms an associative $\mathbb{F}$-algebra. ∎

The correspondence of Lemma 2.2 with real-life applications can be seen in the literature, including gradient descent, principal component analysis, and many more, where scalars are multiplied with tensors elementwise directly.

From here onwards, we will consider only $\mathbb{F}=\mathbb{R}$ and leave the rest of the analysis, including complex and non-commutative quaternions, for future work.

### 2.2 Analysis of Existing Tensor-Tensor Products

In the current literature, there exist various types of tensor-tensor products, $t$-product [19, 18], $M$-product [17], $c$-product [17], $\phi$-product [31], $f$-product [15], $w$-product [26], and many more with their applications [30, 16, 23]. Despite having different analyses and usage, all of the tensor products follow the $M$-product with different transformation matrices $M$. For example, the $t$-product utilizes the DFT matrix, $c$-product utilizes the DCT matrix.

###### Definition 2.5 ($M$-product [17, Lemma 4.1]).

Let tensors $\mathcal{A}\in\mathbb{R}^{n_{1}\times\ell\times n_{3}\times\dots\times n_{d}}$ and $\mathcal{B}\in\mathbb{R}^{\ell\times n_{2}\times n_{3}\times\dots\times n_{d}}$, then $\mathbf{{M}}$-product is defined as,

$$\mathcal{A}\star_{M}\mathcal{B}=\mathfrak{M}^{-1}(\mathfrak{M}(\mathcal{A})\Delta\mathfrak{M}(\mathcal{B}))\in\mathbb{R}^{n_{1}\times n_{2}\times n_{3}\times\dots\times n_{d}},$$

where $\Delta$ is the face-wise matrix product, $\mathfrak{M}(\mathcal{A})=\mathcal{A}\times_{3}M_{n_{3}}\times_{4}M_{n_{4}}\dots\times_{d}M_{n_{d}}$, and $\mathfrak{M}^{-1}(\mathcal{A})=\mathcal{A}\times_{d}M_{n_{d}}^{-1}\dots\times_{4}M_{n_{4}}^{-1}\times_{3}M_{n_{3}}^{-1}$, where, $M_{n_{i}}\in\mathbb{R}^{n_{i}\times n_{i}}$ is an invertible matrix.

One of the reasons for the $M$-product to be so popular is due to the tubal algebra, which is matrix-mimicking. Now, some of the properties of $M$-products are well established and used in various applications. The crucial theorem in the literature for matrix-mimicking tensors is singular value decomposition (SVD), which is given by

###### Theorem 2.1 (Singular value decomposition [17, Theorem 5.1]).

Let $\mathcal{A}\in\mathbb{R}^{n_{1}\times n_{2}\times n_{3}\times\dots\times n_{d}}$ be a $d$th-order tensor. Then, there exist tensors $\mathcal{U}\in\mathbb{R}^{n_{1}\times\ell\times n_{3}\times\dots\times n_{d}}$, $\Sigma\in\mathbb{R}^{\ell\times\ell\times n_{3}\times\dots\times n_{d}}$, and $\mathcal{V}\in\mathbb{R}^{n_{2}\times\ell\times n_{3}\times\dots\times n_{d}}$ such that $\mathcal{A}$ admits a low-rank approximation,

$$\mathcal{A}^{(r)}\approx\mathcal{U}\star_{M}\Sigma\star_{M}\mathcal{V}^{\top}=\sum_{i=1}^{r}\vec{\mathcal{U}_{i}}\star_{M}\vec{\sigma_{i}}\star_{M}\vec{\mathcal{V}_{i}}^{\top},$$

where $\mathcal{U}$ and $\mathcal{V}$ are orthogonal tensors. The tensors $\vec{\mathcal{U}_{i}}\in\mathbb{R}^{n_{1}\times 1\times n_{3}\times\dots\times n_{d}},\vec{\sigma_{i}}\in\mathbb{R}^{1\times 1\times n_{3}\times\dots\times n_{d}},\vec{\mathcal{V}_{i}}\in\mathbb{R}^{n_{2}\times 1\times n_{3}\times\dots\times n_{d}}$ are the tubal vectors, for the decomposition to be represented as sum of single-rank tensors. Also, for any rank $r\leq\min\{n_{1},n_{2}\}$, $\mathcal{A}^{(r)}$ satisfies Eckart-Young theorem as follows,

$$\|\mathcal{A}-\mathcal{A}^{(r)}\|_{F}\leq\frac{1}{\sigma_{min}(M)}\sqrt{\sum_{i=r+1}^{\min\{n_{1},n_{2}\}}\|\vec{\sigma_{i}}\|_{F}^{2}}.$$

###### Definition 2.6 (Moore-Penrose Inverse).

The pseudoinverse for a tensor $\mathcal{A}\in\mathbb{K}_{M}^{m\times n}$, is defined as $\mathcal{A}^{\dagger}=\sum_{i=1}^{r}\vec{\mathcal{V}_{i}}\star_{M}\vec{\sigma_{i}}^{\dagger}\star_{M}\vec{\mathcal{U}_{i}}^{\top}$, where $\mathcal{U}$ and $\mathcal{V}$ are orthogonal tensors. The pseudoinverse of a tensor $\mathcal{A}$ satisfies the Moore-Penrose conditions given by,

$$\mathcal{A}\star_{M}\mathcal{A}^{\dagger}\star_{M}\mathcal{A}=\mathcal{A},~\mathcal{A}^{\dagger}\star_{M}\mathcal{A}\star_{M}\mathcal{A}^{\dagger}=\mathcal{A}^{\dagger},~(\mathcal{A}\star_{M}\mathcal{A}^{\dagger})^{\top}=\mathcal{A}\star_{M}\mathcal{A}^{\dagger},~(\mathcal{A}^{\dagger}\star_{M}\mathcal{A})^{\top}=\mathcal{A}^{\dagger}\star_{M}\mathcal{A}$$

Hence, it is also known as the Moore-Penrose inverse and is unique for a tensor $\mathcal{A}$.

Kilmer et al. [18] gave some of the important definitions required for matrix-mimicking algebra in $t$-product settings, which are applicable directly to $M$-product settings as well. Some of the definitions, including rank, range space, and nullity, are provided here.

###### Definition 2.7 (Multirank, multinullity and tubal rank [18, Definition 4.5]).

Let the tensor $\mathcal{A}\in\mathbb{R}^{n_{1}\times n_{2}\times p_{3}\times\dots\times p_{d}}$ decomposes into $\prod_{j=3}^{d}p_{j}$ matrices using $M$-transformation ($i$th matrix is denoted by $A_{i}\in\mathbb{R}^{n_{1}\times n_{2}}$). Then, multirank is defined as $\mathfrak{r}=\mathfrak{r}(\mathcal{A})\in\mathbb{N}^{\prod_{j}p_{j}}$, where, $\mathfrak{r}[i]\leq\min\{n_{1},n_{2}\}$ is the rank of $A_{i}$. On similar grounds, multinullity is defined as $\mathfrak{n}=\mathfrak{n}(\mathcal{A})\in\mathbb{N}^{\prod_{j}p_{j}}$, where, $\mathfrak{n}[i]=n_{2}-\mathfrak{r}[i]$ is the nullity of $A_{i}$. Now, tubal rank can be defined using multirank as $\mathfrak{r}_{\mathfrak{t}}=\max({\mathfrak{r}(\mathcal{A})})$, which is equivalent to the number of non-zero singular tubes in the SVD decomposition.

Assuming for any vectorized tensor $\vec{\mathcal{X}}\in\mathbb{R}^{n_{2}\times 1\times n_{3}\times\dots\times n_{d}}$ we have singular value decomposition decomposition of the form,

$$\mathcal{A}\star_{M}\vec{\mathcal{X}}=\sum_{i=1}^{\min\{n_{1},n_{2}\}}\vec{\mathcal{U}}_{i}\star_{M}\vec{\sigma}_{i}\star_{M}\underbrace{\vec{\mathcal{V}}_{i}^{\top}\star_{M}\vec{\mathcal{X}}}_{\vec{d}_{i}\in\mathbb{R}^{1\times 1\times n_{3}\times\dots\times n_{d}}}.$$

The range and null space for the tensor space under tubal algebra using SVD defined in Theorem 2.1 are given as follows,

###### Definition 2.8 (Range and null space [18, Theorem 4.6]).

Assuming the initial $k_{1}$ singular tubes are invertible, the next $k_{2}$ singular tubes are non-zero but not invertible, and the rest of the $\left(\min\{n_{1},n_{2}\}-(k_{1}+k_{2})\right)$ are zero tubes. Then, range space $\mathscr{R}(\mathcal{A})$ and null space $\mathscr{N}(\mathcal{A})$ are given by,

$$\mathscr{R}(\mathcal{A})=\left\{\vec{\mathcal{U}}_{1}\star_{M}\vec{c}_{1}+\dots+\vec{\mathcal{U}}_{k_{1}+k_{2}}\star_{M}\vec{c}_{k_{1}+k_{2}}~|~\vec{c}_{i}=\vec{\sigma}_{i}\star_{M}\vec{d}_{i},~k_{1}<i\leq k_{1}+k_{2}\right\},$$

$$\mathscr{N}(\mathcal{A})=\left\{\vec{\mathcal{V}}_{k_{1}+1}\star_{M}\vec{c}_{k_{1}+1}+\dots+\vec{\mathcal{V}}_{n_{2}}\star_{M}\vec{c}_{n_{2}}~|~\vec{\sigma}_{i}\star_{M}\vec{c}_{i}=\vec{0},~k_{1}<i\leq k_{1}+k_{2}\right\}.$$

## 3 Matrix-Mimicking Algebra

Following the definitions of the tensor-tensor product of order $d$ provided in Section 2.1, in this section, we will define and prove some of the important properties required for the analysis of the matrix-mimicking tensor systems, including determinant, rank, dependence, and invertibility of tensors.

In a standard totally ordered field, strict inequality is often defined simply as $\mathbf{a}\geq\mathbf{b}$ and $\mathbf{a}\neq\mathbf{b}$. But in the case of $\mathbb{K}_{M}$, this definition is insufficient due to the presence of zero-divisors. Hence, a definition for tubal inequality is required.

###### Definition 3.1 (Strict tubal inequality).

Let $\mathbf{a},\mathbf{b}\in\mathbb{K}_{M}$. Then $\mathbf{a}$ is strictly greater than $\mathbf{b}$, denoted $\mathbf{a}\succ_{\mathbb{K}_{M}}\mathbf{b}$, if the following conditions hold,

1.  $\mathbf{a}\succeq_{\mathbb{K}_{M}}\mathbf{b}$, that is, there exists some $\mathbf{x}\in\mathbb{K}_{M}$ such that $\mathbf{a}-\mathbf{b}=\mathbf{x}\circ_{M}\mathbf{x}$.

2.  $(\mathbf{a}-\mathbf{b})$ is a unit in $\mathbb{K}_{M}$, that is, it is invertible, and its annihilator ideal is strictly trivial, $\mathrm{Ann}(\mathbf{a}-\mathbf{b})=\{\mathbint{0}\}$, where, $\mathrm{Ann}(\mathbf{x})=\{\kappa\in\mathbb{K}_{M}|\kappa\circ_{M}\mathbf{x}=\mathbint{0}\}$.

In the field $\mathbb{R}$, the fundamental elements are 1 and 0. Now, we define the same building blocks for a tensor, which we call fundamental idempotent tubal scalars.

###### Definition 3.2 (Fundamental idempotent tubal scalars).

$\mathbb{K}_{M}$ contains a set of $N$ fundamental idempotents $\{\mathbf{e}_{1},\dots,\mathbf{e}_{N}\}$, satisfying,

1.  $\mathbf{e}_{i}\circ_{M}\mathbf{e}_{i}=\mathbf{e}_{i}$,

2.  $\mathbf{e}_{i}\circ_{M}\mathbf{e}_{j}=\mathbint{0}$ for $i\neq j$,

3.  $\sum_{i=1}^{N}\mathbf{e}_{i}=\mathbint{1}$.

Using Definition 2.3, the natural fundamental idempotent scalar set is given by, $\{\mathfrak{e}_{1},\mathfrak{e}_{2},\dots,\mathfrak{e}_{N}\}=\{\Phi^{-1}([1,0,\dots,0]),\Phi^{-1}([0,1,\dots,0]),\dots,\Phi^{-1}([0,0,\dots,1])\}$.

###### Definition 3.3 (Natural basis).

Since $\mathbb{K}_{M}^{k}$ is a free module over $\mathbb{K}_{M}$, hence, tubal vectors $\{\vec{\mathcal{I}}_{1},\vec{\mathcal{I}}_{2},\dots,\vec{\mathcal{I}}_{k}\}=\{[\mathbint{1},\mathbint{0},\dots,\mathbint{0}]^{\top},[\mathbint{0},\mathbint{1},\dots,\mathbint{0}]^{\top},\dots,[\mathbint{0},\mathbint{0},\dots,\mathbint{1}]^{\top}\}$ forms the natural basis for $\mathbb{K}_{M}^{k}$ satisfying,

1.  $\vec{\mathcal{I}}_{i}^{\top}\star_{M}\vec{\mathcal{I}}_{i}=\mathbint{1}$,

2.  $\vec{\mathcal{I}}_{i}^{\top}\star_{M}\vec{\mathcal{I}}_{j}=\mathbint{0}$ for $i\neq j$,

3.  $\mathfrak{D}(\vec{\mathcal{I}}_{1},\vec{\mathcal{I}}_{2},\dots,\vec{\mathcal{I}}_{k})=\mathbint{1}$.

The fundamental idempotent tubal scalars and natural basis for tubal tensor algebra can be visualized through Figure 1.

Figure 1: Visualization of fundamental idempotent scalars (left, Definition 3.2) and natural basis (right, Definition 3.3) for tubal tensor algebra.

### 3.1 Determinant and Invertibility of Tensors

The determinant is one of the basic metrics used to define the invertibility of a matrix of field elements. However, there is no such metric available for tensors. Hence, we start with basic definitions required for finding the determinant of a tensor.

###### Definition 3.4 ($k$-tubal-linear function).

Let $k\in\mathbb{N}$, and let function $\mathfrak{D}$ maps tensor $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$ to a tubal scalar, $\mathfrak{D}(\mathcal{A})$ in $\mathbb{K}_{M}$. Then we say, $\mathfrak{D}$ is $k$-tubal-linear if for every $i$, $1\leq i\leq k$, $\mathfrak{D}$ is linear function of $i$th tubal row when other $(k-1)$ tubal rows are kept fixed.

###### Definition 3.5 (Alternating function).

Let $\mathfrak{D}$ be a $k$-tubal-linear function. Then we can say, $\mathfrak{D}$ is an alternating function if,

1.  $\mathfrak{D}(\mathcal{A})=\mathbint{0}$, whenever two tubal-rows are equal.

2.  If $\mathcal{A}^{\prime}$ is obtained by interchanging two tubal rows of $\mathcal{A}$, then $\mathfrak{D}(\mathcal{A}^{\prime})=-\mathfrak{D}(\mathcal{A})$.

where $\mathbint{0}$ is the additive identity in $\mathbb{K}_{M}$.

Now, with the basic setup, we can define the determinant of a tensor using a matrix-mimicking framework. It is important to note that the determinant of a tensor is a tubal scalar which belongs to the ring $\mathbb{K}_{M}$ and not a field.

###### Definition 3.6 (Determinant).

Let $k\in\mathbb{N}$, and let function $\mathfrak{D}$ maps tensor $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$ to a tubal scalar $\mathfrak{D}(\mathcal{A})$ in $\mathbb{K}_{M}$. Then $\mathfrak{D}$ is a determinant function if $\mathfrak{D}$ is $k$-tubal-linear, alternating, and $\mathfrak{D}(\mathcal{I})=\mathbint{1}$, where $\mathbint{1}$ is the multiplicative identity in $\mathbb{K}_{M}$.

According to Definition 2.3, computationally, determinant of an $d$th order tensor can be calculated as directly $\mathfrak{D}(\mathcal{A})=\mathfrak{M}^{-1}(\mathrm{det}_{\Delta}(\mathfrak{M}(\mathcal{A}))$ which is similar to slice-wise determinant. The illustration showing the same is provided in Example 3.1. It is important to note that the determinant can be a zero divisor of the ring $\mathbb{K}_{M}$ as well.

Now, we will define some properties and results for the determinant, including uniqueness, transpose, and others, showing its matrix-mimicking nature.

###### Lemma 3.1 (Determinant uniqueness).

For tensor $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$, determinant function $\mathfrak{D}:\mathbb{K}_{M}^{k\times k}\to\mathbb{K}_{M}$, and arbitrary alternating $k$-tubal-linear function $\mathfrak{F}:\mathbb{K}_{M}^{k\times k}\to\mathbb{K}_{M}$, we have,

$$\mathfrak{F}(\mathcal{A})=\mathfrak{D}(\mathcal{A})\circ_{M}\mathfrak{F}(\mathcal{I}).$$

###### Proof.

Assuming a determinant function $\mathfrak{D}:\mathbb{K}_{M}^{k\times k}\to\mathbb{K}_{M}$ and an arbitrary alternating $k$-tubal-linear function $\mathfrak{F}:\mathbb{K}_{M}^{k\times k}\to\mathbb{K}_{M}$. Let tensor $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$ with tubal rows $\vec{\mathfrak{a}}_{1},\vec{\mathfrak{a}}_{2},\dots,\vec{\mathfrak{a}}_{k}$ and tubal rows of identity tensor $\mathcal{I}\in\mathbb{K}_{M}^{k\times k}$ be $\vec{\mathfrak{e}}_{1},\vec{\mathfrak{e}}_{2},\dots,\vec{\mathfrak{e}}_{k}$. Then it is clear that, $\vec{\mathfrak{a}}_{i}=\sum_{j=1}^{k}\mathcal{A}^{[i,j]}\star_{M}\vec{\mathfrak{e}}_{j},1\leq i\leq k$. Hence, the function $\mathfrak{F}$ can be written as $\mathfrak{F}(\mathcal{A})=\sum_{j}\mathcal{A}^{[1,j]}\circ_{M}\mathfrak{F}(\vec{\mathfrak{e}}_{j},\vec{\mathfrak{a}}_{2},\dots,\vec{\mathfrak{a}}_{k})$. Similarly, after generalization, we get,

$$\displaystyle\mathfrak{F}(\mathcal{A}) \displaystyle=\sum_{j_{1},j_{2},\dots,j_{k}}\mathcal{A}^{[1,j_{1}]}\circ_{M}\mathcal{A}^{[2,j_{2}]}\circ_{M}\dots\circ_{M}\mathcal{A}^{[k,j_{k}]}\circ_{M}\mathfrak{F}(\vec{\mathfrak{e}}_{j_{1}},\vec{\mathfrak{e}}_{j_{2}},\dots,\vec{\mathfrak{e}}_{j_{k}})$$

$$\displaystyle=\sum_{\sigma}\mathcal{A}^{[1,\sigma 1]}\circ_{M}\mathcal{A}^{[2,\sigma 2]}\circ_{M}\dots\circ_{M}\mathcal{A}^{[k,\sigma k]}\circ_{M}\mathfrak{F}(\vec{\mathfrak{e}}_{\sigma 1},\vec{\mathfrak{e}}_{\sigma 2},\dots,\vec{\mathfrak{e}}_{\sigma k})$$

$$\displaystyle=\sum_{\sigma}\mathrm{sgn}(\sigma)\circ_{M}\mathcal{A}^{[1,\sigma 1]}\circ_{M}\mathcal{A}^{[2,\sigma 2]}\circ_{M}\dots\circ_{M}\mathcal{A}^{[k,\sigma k]}\circ_{M}\mathfrak{F}(\mathcal{I}),$$

where, $\mathrm{sgn}(\sigma)=+\mathbint{1}$ if $\sigma\in 2\mathbb{N}$, else $-\mathbint{1}$. Also, we have assumed $\sigma$ to be a permutation of degree $k$, and the sequence $(\sigma 1,\sigma 2,\dots,\sigma k)$ can be obtained through a finite permutation of the sequence $(1,2,\dots,k)$. As, function $\mathfrak{F}$ is an alternating $k$-tubal-linear function, hence, $\mathfrak{F}(\vec{\mathfrak{e}}_{\sigma 1},\vec{\mathfrak{e}}_{\sigma 2},\dots,\vec{\mathfrak{e}}_{\sigma k})=\mathrm{sgn}(\sigma)\circ_{M}\mathfrak{F}(\vec{\mathfrak{e}}_{1},\vec{\mathfrak{e}}_{2},\dots,\vec{\mathfrak{e}}_{k})=\mathrm{sgn}(\sigma)\circ_{M}\mathfrak{F}(\mathcal{I})$. Hence, we can write,

$$\mathfrak{F}(\mathcal{A})=\mathfrak{D}(\mathcal{A})\circ_{M}\mathfrak{F}(\mathcal{I}),$$

where, $\mathfrak{D}(\mathcal{A})=\sum_{\sigma}\mathrm{sgn}(\sigma)\circ_{M}\mathcal{A}^{[1,\sigma 1]}\circ_{M}\mathcal{A}^{[2,\sigma 2]}\circ_{M}\dots\circ_{M}\mathcal{A}^{[k,\sigma k]}$. Additionally, if we assume the property $\mathfrak{F}(\mathcal{I})=\mathbint{1}$, then $\mathfrak{F}(\mathcal{A})=\mathfrak{D}(\mathcal{A})$ for all tensors $\mathcal{A}$. Hence, a unique determinant function exists. ∎

###### Lemma 3.2.

For tensors $\mathcal{A},\mathcal{B}\in\mathbb{K}_{M}^{k\times k}$ and determinant function $\mathfrak{D}:\mathbb{K}_{M}^{k\times k}\to\mathbb{K}_{M}$, we have,

$$\mathfrak{D}(\mathcal{A}\star_{M}\mathcal{B})=\mathfrak{D}(\mathcal{A})\circ_{M}\mathfrak{D}(\mathcal{B}).$$

###### Proof.

For tensors $\mathcal{A},\mathcal{B}\in\mathbb{K}_{M}^{k\times k}$ and determinant function $\mathfrak{D}:\mathbb{K}_{M}^{k\times k}\to\mathbb{K}_{M}$, assume an arbitrary function $\mathfrak{F}:\mathbb{K}_{M}^{k\times k}\to\mathbb{K}_{M}$ such that, $\mathfrak{F}(\mathcal{A})=\mathfrak{D}(\mathcal{A}\star_{M}\mathcal{B})$. Let tensor $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$ have tubal rows $\vec{\mathfrak{a}}_{1},\vec{\mathfrak{a}}_{2},\dots,\vec{\mathfrak{a}}_{k}$, then $\mathfrak{F}(\mathcal{A})=\mathfrak{F}(\vec{\mathfrak{a}}_{1},\vec{\mathfrak{a}}_{2},\dots,\vec{\mathfrak{a}}_{k})=\mathfrak{D}(\vec{\mathfrak{a}}_{1}\star_{M}\mathcal{B},\vec{\mathfrak{a}}_{2}\star_{M}\mathcal{B},\dots,\vec{\mathfrak{a}}_{k}\star_{M}\mathcal{B})$. It is easy to show that $\mathfrak{F}$ is an alternating $k$-tubal-linear function because $\mathfrak{D}$ is a determinant function. Hence, applying Lemma 3.1, we get, $\mathfrak{D}(\mathcal{A}\star_{M}\mathcal{B})=\mathfrak{D}(\mathcal{A})\circ_{M}\mathfrak{D}(\mathcal{B})$. ∎

###### Lemma 3.3.

For tensor $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$ and determinant function $\mathfrak{D}:\mathbb{K}_{M}^{k\times k}\to\mathbb{K}_{M}$, we have, $\mathfrak{D}(\mathcal{A}^{\top})=\mathfrak{D}(\mathcal{A})$.

###### Proof.

For tensor $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$ and determinant function $\mathfrak{D}:\mathbb{K}_{M}^{k\times k}\to\mathbb{K}_{M}$, we have,

$$\displaystyle\mathfrak{D}(\mathcal{A})=\sum_{\sigma}\mathrm{sgn}(\sigma)\circ_{M}\mathcal{A}^{[1,\sigma 1]}\circ_{M}\mathcal{A}^{[2,\sigma 2]}\circ_{M}\dots\circ_{M}\mathcal{A}^{[k,\sigma k]},$$

$$\displaystyle\mathfrak{D}(\mathcal{A}^{\top})=\sum_{\sigma}\mathrm{sgn}(\sigma)\circ_{M}\mathcal{A}^{[\sigma 1,1]}\circ_{M}\mathcal{A}^{[\sigma 2,2]}\circ_{M}\dots\circ_{M}\mathcal{A}^{[\sigma k,k]}.$$

As $\sigma$ is a permutation of degree $k$, there exists a permutation $\sigma^{-1}$ such that $\sigma\sigma^{-1}$ is identity permutation. Hence, $\mathrm{sgn}(\sigma)~\mathrm{sgn}(\sigma^{-1})=1$, and,

$$\mathcal{A}^{[\sigma 1,1]}\circ_{M}\mathcal{A}^{[\sigma 2,2]}\circ_{M}\dots\circ_{M}\mathcal{A}^{[\sigma k,k]}=\mathcal{A}^{[1,\sigma^{-1}1]}\circ_{M}\mathcal{A}^{[2,\sigma^{-1}2]}\circ_{M}\dots\circ_{M}\mathcal{A}^{[k,\sigma^{-1}k]}.$$

As $\sigma^{-1}$ permutes over all combinations as well. Hence, we can write,

$$\mathfrak{D}(\mathcal{A}^{\top})=\sum_{\sigma}\mathrm{sgn}(\sigma^{-1})\mathcal{A}^{[1,\sigma^{-1}1]}\circ_{M}\mathcal{A}^{[2,\sigma^{-1}2]}\circ_{M}\dots\circ_{M}\mathcal{A}^{[k,\sigma^{-1}k]}=\mathfrak{D}(\mathcal{A}).$$

∎

###### Lemma 3.4.

For tensor $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$ and determinant function $\mathfrak{D}:\mathbb{K}_{M}^{k\times k}\to\mathbb{K}_{M}$, we have $\texttt{adj}(\mathcal{A})\star_{M}\mathcal{A}=\mathfrak{D}(\mathcal{A})\star_{M}\mathcal{I},$ and, $\mathcal{A}\star_{M}\texttt{adj}(\mathcal{A})=\mathfrak{D}(\mathcal{A})\star_{M}\mathcal{I}$.

###### Proof.

It is easy to show that for the tensor $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$ determinant function $\mathfrak{D}$, the following holds for any fixed column index $j$,

$$\mathfrak{D}(\mathcal{A})=\sum_{i=1}^{k}\mathrm{sgn}(i+j)\circ_{M}\mathcal{A}^{[i,j]}\circ_{M}\mathfrak{D}(\mathcal{A}^{[i|j]})=\sum_{i=1}^{k}\mathcal{A}^{[i,j]}\circ_{M}\mathcal{C}^{[i,j]},$$

where, $\mathcal{C}^{[i,j]}=\mathrm{sgn}(i+j)\circ_{M}\mathfrak{D}(\mathcal{A}^{[i|j]})$ can be called the $[i,j]$ tubal co-factor of $\mathcal{A}$. Also, it is clear that

$$\sum_{i=1}^{k}\mathcal{A}^{[i,\ell]}\circ_{M}\mathcal{C}^{[i,j]}=\delta_{j,\ell}(\mathbint{1},\mathbint{0})\circ_{M}\mathfrak{D}(\mathcal{A}),\quad\text{where, }\delta_{j,\ell}(\mathbint{1},\mathbint{0})=\begin{cases}\mathbint{1},\quad\text{if }j=\ell,\\ \mathbint{0},\quad\text{else.}\end{cases}$$

Now, we define the adjoint of $\mathcal{A}$ as, $\mathrm{adj}(\mathcal{A})^{[i,j]}=\mathcal{C}^{[i,j]}$. Hence, $\mathrm{adj}(\mathcal{A})\star_{M}\mathcal{A}=\mathfrak{D}(\mathcal{A})\star_{M}\mathcal{I}$. Now, applying transpose properties directly and using the above equation, we get $\mathcal{A}\star_{M}\mathrm{adj}(\mathcal{A})=\mathfrak{D}(\mathcal{A})\star_{M}\mathcal{I}$. ∎

As we have defined the determinant, now we recall some of the basic definitions in commutative ring algebra, which we extend to tubal algebra for further analysis.

###### Definition 3.7 (Tubal McCoy rank).

Tensor $\mathcal{A}\in\mathbb{K}_{M}^{m\times n}$ is said to be of tubal McCoy rank, $\mathbint{r}$ is the largest $r\in\mathbb{N}$ such that,

$$\mathrm{Ann}(I_{r}(\mathcal{A}))=\{\mathbint{0}\},$$

where, $\mathrm{Ann}(I_{\ell}(\mathcal{A}))=\{\kappa\in\mathbb{K}_{M}|\kappa\circ_{M}x=\mathbint{0},\forall x\in I_{\ell}(\mathcal{A})\}$ is the annihilator of the ideal, $I_{\ell}(\mathcal{A})$ of $\mathbb{K}_{M}$ generated using determinant of all $\ell\times\ell$ minors of tensor $\mathcal{A}$.

###### Definition 3.8 ($\ell$-tubal fitting ideal).

For a tensor $\mathcal{A}\in\mathbb{K}_{M}^{m\times n}$, the $\ell$-tubal fitting ideal is the ideal in $\mathbb{K}_{M}$ generated by the determinants of all $(m-\ell)\times(m-\ell)$ minors of $\mathcal{A}$. It is denoted by $\mathrm{Fitt}_{\ell}(\mathcal{A})$.

Now, the tubal McCoy rank gives a basis for the analysis of rank and determinant in tubal algebra, as it gives the number of non-zero non-invertible tubes in the tensor.

###### Theorem 3.1 (Invertibility of tensor).

If the tubal McCoy rank, $\mathbint{r}$, is equal to the tubal rank, $\mathfrak{r}_{t}$, of the tensor $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$, then the determinant of the tensor can’t be a zero divisor. Moreover, if $\mathbint{r}=\mathfrak{r}_{t}=k$, then the tensor is invertible. Furthermore, the algebraic gap $\mathfrak{r}_{t}-\mathbint{r}$ represents the exact number of successive fitting ideals of $\mathcal{A}$ that are entirely composed of zero-divisors.

###### Proof.

Assume a tensor $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$. By Definition 2.7, the tubal rank $\mathfrak{r}_{t}$ represents the total number of non-zero tubes which can be zero-divisors or invertible tubal scalars of $\mathbb{K}_{M}$, that is, the largest integer $\ell$ such that the ideal $I_{\ell}(\mathcal{A})\neq\{\mathbint{0}\}$, where $I_{\ell}(\mathcal{A})$ is generated using determinant of all $\ell\times\ell$ minors of tensor $\mathcal{A}$. From Definition 3.7, the tubal McCoy rank $\mathbint{r}$ is the largest integer $\ell$ such that the annihilator $\mathrm{Ann}(I_{\ell}(\mathcal{A}))=\{\mathbint{0}\}$.

Assume $\mathbint{r}=\mathfrak{r}_{t}$. If $\mathfrak{r}_{t}<k$, then $I_{k}(\mathcal{A})=\{\mathbint{0}\}$, that is, $\det(\mathcal{A})=\mathbint{0}$, which is obvious. Alternatively, if $\mathbint{r}=\mathfrak{r}_{t}=k$, then $I_{k}(\mathcal{A})$, which is generated by $\det(\mathcal{A})$, satisfies $\mathrm{Ann}(I_{k}(\mathcal{A}))=\{\mathbint{0}\}$. This implies $\det(\mathcal{A})$ is not a zero-divisor and is invertible. Finally, from Definition 3.8, we know that $\mathrm{Fitt}_{k-\ell}(\mathcal{A})=I_{\ell}(\mathcal{A})$. Hence, for any $\mathbint{r}<\ell\leq\mathfrak{r}_{t}$, the ideal satisfy, $I_{\ell}(\mathcal{A})\neq\{\mathbint{0}\}$ (since $\ell\leq\mathfrak{r}_{t}$) and $\mathrm{Ann}(I_{\ell}(\mathcal{A}))\neq\{\mathbint{0}\}$ (since $\ell>\mathbint{r}$). Hence, every ideal in this range is non-trivial but annihilated by some non-zero element, meaning it is composed entirely of zero-divisors. The number of indices satisfying this is exactly $\mathfrak{r}_{t}-\mathbint{r}$. ∎

Figure 2: Different cases of determinants and their representations for visualization (according to Definition 3.6 and Theorem 3.1).

To understand the working of the determinant and its properties, let’s take an example for the same. For simplicity of calculations, we have assumed the $M$ matrix to be symmetric and orthogonal.

###### Example 3.1.

Assuming the $M$ matrix is symmetric and orthogonal, such as

$$M^{-1}=M^{\top}=M=\begin{bmatrix}0.5&0.5&0.5&0.5\\ 0.5&-0.5&0.5&-0.5\\ 0.5&0.5&-0.5&-0.5\\ 0.5&-0.5&-0.5&0.5\end{bmatrix}.$$

Now, assuming $5$ different cases,

1.  Zero determinant case,

    $$\mathcal{A}[:,:,1]=\mathcal{A}[:,:,2]=\mathcal{A}[:,:,3]=\mathcal{A}[:,:,4]=\begin{bmatrix}0.5&0.5\\ 1&1\end{bmatrix}.$$

    Here, after transformation $\hat{\mathcal{A}}=\mathfrak{M}(\mathcal{A})$ is given by,

    $$\hat{\mathcal{A}}[:,:,1]=\begin{bmatrix}1&1\\ 2&2\end{bmatrix},\quad\hat{\mathcal{A}}[:,:,2]=\hat{\mathcal{A}}[:,:,3]=\hat{\mathcal{A}}[:,:,4]=\begin{bmatrix}0&0\\ 0&0\end{bmatrix}.$$

    Here, we have $\mathrm{det}_{\Delta}(\hat{\mathcal{A}})=[0,0,0,0]^{\top}$. Hence, $\mathfrak{D}(\mathcal{A})=\mathfrak{M}^{-1}(\mathrm{det}_{\Delta}(\hat{\mathcal{A}}))=[0,0,0,0]^{\top}$. In this case, $\mathbint{r}=0$ and $\mathfrak{r}_{t}=1$, and the tensor $\mathcal{A}$ is not invertible, which is also evident from the formulation of $\hat{\mathcal{A}}$.

2.  Non-zero determinant case,

    $$\mathcal{A}[:,:,1]=\begin{bmatrix}2.5&0\\ 0&2.5\end{bmatrix},\quad\mathcal{A}[:,:,2]=\mathcal{A}[:,:,3]=\mathcal{A}[:,:,4]=\begin{bmatrix}0.5&0\\ 0&0.5\end{bmatrix}.$$

    Here, after transformation $\hat{\mathcal{A}}=\mathfrak{M}(\mathcal{A})$ is given by,

    $$\hat{\mathcal{A}}[:,:,1]=\begin{bmatrix}2&0\\ 0&2\end{bmatrix},\quad\hat{\mathcal{A}}[:,:,2]=\hat{\mathcal{A}}[:,:,3]=\hat{\mathcal{A}}[:,:,4]=\begin{bmatrix}1&0\\ 0&1\end{bmatrix}.$$

    Here, we have $\mathrm{det}_{\Delta}(\hat{\mathcal{A}})=[4,1,1,1]^{\top}$. Hence, $\mathfrak{D}(\mathcal{A})=\mathfrak{M}^{-1}(\mathrm{det}_{\Delta}(\hat{\mathcal{A}}))=[3.5,1.5,1.5,1.5]^{\top}$. In this case, $\mathbint{r}=\mathfrak{r}_{t}=k=2$, hence, the tensor $\mathcal{A}$ is invertible, which is obvious as the slices of $\hat{\mathcal{A}}$ are diagonal.

3.  Zero divisor case,

    $$\mathcal{A}[:,:,1]=\mathcal{A}[:,:,3]=\begin{bmatrix}2&0\\ 0&1\end{bmatrix},\quad\mathcal{A}[:,:,2]=\mathcal{A}[:,:,4]=\begin{bmatrix}0&0\\ 0&0\end{bmatrix}.$$

    Here, after transformation $\hat{\mathcal{A}}=\mathfrak{M}(\mathcal{A})$ is given by,

    $$\hat{\mathcal{A}}[:,:,1]=\hat{\mathcal{A}}[:,:,2]=\begin{bmatrix}2&0\\ 0&1\end{bmatrix},\quad\hat{\mathcal{A}}[:,:,3]=\hat{\mathcal{A}}[:,:,4]=\begin{bmatrix}0&0\\ 0&0\end{bmatrix}.$$

    Here, we have $\mathrm{det}_{\Delta}(\hat{\mathcal{A}})=[2,2,0,0]^{\top}$. Hence, $\mathfrak{D}(\mathcal{A})=\mathfrak{M}^{-1}(\mathrm{det}_{\Delta}(\hat{\mathcal{A}}))=[2,0,2,0]^{\top}$. In this case, $\mathbint{r}=0$ and $\mathfrak{r}_{t}=2$, and the tensor $\mathcal{A}$ is not invertible, which is also evident from the formulation of $\hat{\mathcal{A}}$.

4.  Non-invertible $\mathbint{r}=\mathfrak{r}_{t}$ case,

    $$\mathcal{A}[:,:,1]=\begin{bmatrix}1&1\\ 1&1\end{bmatrix},\quad\mathcal{A}[:,:,2]=\mathcal{A}[:,:,3]=\mathcal{A}[:,:,4]=\begin{bmatrix}0&0\\ 0&0\end{bmatrix}.$$

    Here, after transformation $\hat{\mathcal{A}}=\mathfrak{M}(\mathcal{A})$ is given by,

    $$\hat{\mathcal{A}}[:,:,1]=\hat{\mathcal{A}}[:,:,2]=\hat{\mathcal{A}}[:,:,3]=\hat{\mathcal{A}}[:,:,4]=\begin{bmatrix}0.5&0.5\\ 0.5&0.5\end{bmatrix}.$$

    Here, we have $\mathrm{det}_{\Delta}(\hat{\mathcal{A}})=[0,0,0,0]^{\top}$. Hence, $\mathfrak{D}(\mathcal{A})=\mathfrak{M}^{-1}(\mathrm{det}_{\Delta}(\hat{\mathcal{A}}))=[0,0,0,0]^{\top}$. In this case, $\mathbint{r}=\mathfrak{r}_{t}=1<k$, hence, $\mathfrak{D}(\mathcal{A})$ is not a zero divisor. Also, the tensor $\mathcal{A}$ is not invertible.

As we have defined the determinant, tubal McCoy rank $\mathbint{r}$, and tubal rank $\mathfrak{r}_{t}$. Now we will map the McCoy defect ($\mathfrak{r}_{t}-\mathbint{r}$) formed due to the existence of zero divisors, which is required for a more precise understanding of the algebra.

###### Theorem 3.2 (Resolution of McCoy defect).

For any tensor $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$ with a McCoy defect, that is, $\mathbint{r}(\mathcal{A})<\mathfrak{r}_{t}(\mathcal{A})$, there exists a finite set of mutually orthogonal idempotent tubal scalars $\{\mathbf{e}_{1},\dots,\mathbf{e}_{p}\}\subset\mathbb{K}_{M}$ satisfying $\sum_{i}\mathbf{e}_{i}=\mathbint{1}$, and an associated set of integers $\{r_{1},\dots,r_{p}\}$ such that the projected tensors $\mathcal{A}_{i}=\mathbf{e}_{i}\star_{M}\mathcal{A}$ satisfy the following,

$$\mathrm{Ann}(I_{r_{i}}(\mathcal{A}_{i}))=\langle\mathbint{1}-\mathbf{e}_{i}\rangle\quad\text{and}\quad I_{r_{i}+1}(\mathcal{A}_{i})=\{\mathbint{0}\},$$

for all $1\leq i\leq p$, where $\langle\mathbint{1}-\mathbf{e}_{i}\rangle$ is the principal ideal generated by $(\mathbint{1}-\mathbf{e}_{i})$. Furthermore, the tubal rank satisfies $\mathfrak{r}_{t}(\mathcal{A})=\max_{1\leq i\leq p}\{r_{i}\}$.

###### Proof.

Let $I_{\ell}(\mathcal{A})$ denote the ideal in $\mathbb{K}_{M}$ is generated using determinant of all $\ell\times\ell$ minors of tensor $\mathcal{A}$. Let $I_{\ell}(\mathcal{A})=\langle\mathbf{u}_{\ell}\rangle$ where $\mathbf{u}_{\ell}$ is an idempotent. Now, as $I_{\ell+1}(\mathcal{A})\subseteq I_{\ell}(\mathcal{A})$, the idempotents follows, $\mathbf{u}_{\ell}\circ_{M}\mathbf{u}_{\ell+1}=\mathbf{u}_{\ell+1}$. Let $\{r_{1},r_{2},\dots,r_{p}\}$ with $r_{1}<r_{2}<\dots<r_{p}$ be the complete set of integer indices where the sequence of idempotents strictly decreases, that is, $\mathbf{u}_{r_{i}}-\mathbf{u}_{r_{i}+1}\neq\mathbint{0}$, and where $\mathbf{u}_{r_{p}+1}=\mathbint{0}$. We define the elements, $\mathbf{e}_{i}=\mathbf{u}_{r_{i}}-\mathbf{u}_{r_{i}+1}$ for $1\leq i\leq p$.

Since $\mathbf{u}_{\ell}$ is a descending chain of idempotents, it is trivial to verify that $\mathbf{e}_{i}\circ_{M}\mathbf{e}_{j}=\mathbint{0}$ for $i\neq j$. To ensure $\sum_{i}\mathbf{e}_{i}=\mathbint{1}$, if $\mathbf{u}_{r_{1}}\neq\mathbint{1}$, define an additional idempotent $\mathbf{e}_{0}=\mathbint{1}-\mathbf{u}_{r_{1}}$. Let the projected tensor be $\mathcal{A}_{i}=\mathbf{e}_{i}\star_{M}\mathcal{A}$, then,

$$I_{\ell}(\mathcal{A}_{i})=\mathbf{e}_{i}\circ_{M}I_{\ell}(\mathcal{A})=\mathbf{e}_{i}\circ_{M}\langle\mathbf{u}_{\ell}\rangle=\langle\mathbf{e}_{i}\circ_{M}\mathbf{u}_{\ell}\rangle.$$

First, evaluating the ideal at index $r_{i}+1$,

$$I_{r_{i}+1}(\mathcal{A}_{i})=\langle\mathbf{e}_{i}\circ_{M}\mathbf{u}_{r_{i}+1}\rangle=\langle(\mathbf{u}_{r_{i}}-\mathbf{u}_{r_{i}+1})\circ_{M}\mathbf{u}_{r_{i}+1}\rangle=\langle\mathbint{0}\rangle=\mathbint{0}.$$

Now, evaluating the ideal at index $r_{i}$,

$$I_{r_{i}}(\mathcal{A}_{i})=\langle\mathbf{e}_{i}\circ_{M}\mathbf{u}_{r_{i}}\rangle=\langle(\mathbf{u}_{r_{i}}-\mathbf{u}_{r_{i}+1})\circ_{M}\mathbf{u}_{r_{i}}\rangle=\langle\mathbf{u}_{r_{i}}-\mathbf{u}_{r_{i}+1}\rangle=\langle\mathbf{e}_{i}\rangle.$$

Hence, $\mathrm{Ann}(I_{r_{i}}(\mathcal{A}_{i}))=\langle\mathbint{1}-\mathbf{e}_{i}\rangle$. Now, by Definition 2.7, the tubal rank $\mathfrak{r}_{t}(\mathcal{A})$ is the largest integer $q$ such that $I_{q}(\mathcal{A})\neq\{\mathbint{0}\}$. Since $I_{q}(\mathcal{A})=\langle\mathbf{u}_{q}\rangle$, hence it is maximum $q$ where $\mathbf{u}_{q}\neq\mathbint{0}$. Because $\mathbf{u}_{r_{p}+1}=\mathbint{0}$, the maximum non-zero index is exactly $r_{p}$. Thus, $\mathfrak{r}_{t}(\mathcal{A})=r_{p}=\max_{i}\{r_{i}\}$. ∎

Assuming a signal perfectly exists in some channels, but is zero in others, giving rise to structural misalignment. Mathematically, this misalignment between the total active components (tubal rank) and the components that are active across all channels (tubal McCoy rank) is called the McCoy defect here. While for every $M\in\mathrm{GL}_{M}(\mathbb{F})$, the tensors form an algebra, for practical case analysis of the determinants, it plays a significant role. For e.g., if time-frequency analysis is required, then DFT or Lifting-matrices are better choices of $M$ to be taken into consideration. It is also important to note that the $M$-transformation works similarly to convolutions. Hence, direct analysis of determinants and other properties of tensors using arbitrary $M$ is not preferred.

### 3.2 Linear Dependence and Tubal Rank-Nullity Theorem

###### Definition 3.9 (Linear independence).

Let $\mathscr{S}_{\mathrm{LI}}=\{\vec{\mathcal{X}}_{1},\vec{\mathcal{X}}_{2},\dots,\vec{\mathcal{X}}_{m}\}$ be set of columns where, $\vec{\mathcal{X}}_{i}\in\mathbb{K}_{M}^{n\times 1}$. Let $\mathbf{c}_{1},\mathbf{c}_{2},\dots,\mathbf{c}_{m}\in\mathbb{K}_{M}$ be the tubal scalars. Then the set $\mathscr{S}_{\mathrm{LI}}$ is linearly independent if the solution of $\sum_{i=1}^{m}\vec{\mathcal{X}}_{i}\star_{M}\mathbf{c}_{i}=\vec{\mathcal{O}}$ is $\mathbf{c}_{1}=\mathbf{c}_{2}=\dots=\mathbf{c}_{n}=\mathbint{0}$, where, $\vec{\mathcal{O}}$ is the tubal vector of scalars $\mathbint{0}$.

###### Definition 3.10 (Linear dependence).

Let $\mathscr{S}_{\mathrm{LD}}=\{\vec{\mathcal{X}}_{1},\vec{\mathcal{X}}_{2},\dots,\vec{\mathcal{X}}_{m}\}$ be set of columns where, $\vec{\mathcal{X}}_{i}\in\mathbb{K}_{M}^{n\times 1}$. Let $\mathbf{c}_{1},\mathbf{c}_{2},\dots,\mathbf{c}_{m}\in\mathbb{K}_{M}$ be the tubal scalars. Then the set $\mathscr{S}_{\mathrm{LD}}$ is linearly dependent if there exists a solution of $\sum_{i=1}^{m}\vec{\mathcal{X}}_{i}\star_{M}\mathbf{c}_{i}=\vec{\mathcal{O}}$ with atleast one coefficient $\mathbf{c}_{i}\neq\mathbint{0}$.

As it is clear from Definition 3.10, the coefficients $\{\mathbf{c}_{1},\mathbf{c}_{2},\dots,\mathbf{c}_{m}\}$ can’t be all $\mathbint{0}$. So, the non-zero coefficient can be either invertible or a zero divisor. This gives rise to the sub-classification of linear dependence into two categories as follows,

###### Definition 3.11 (Linear absolute dependence).

Let $\mathscr{S}_{\mathrm{LAD}}=\{\vec{\mathcal{X}}_{1},\vec{\mathcal{X}}_{2},\dots,\vec{\mathcal{X}}_{m}\}$ be set of columns where, $\vec{\mathcal{X}}_{i}\in\mathbb{K}_{M}^{n\times 1}$. Let $\mathbf{c}_{1},\mathbf{c}_{2},\dots,\mathbf{c}_{m}\in\mathbb{K}_{M}$ be the tubal scalars. Then the set $\mathscr{S}_{\mathrm{LAD}}$ is absolutely dependent if there exists a solution of $\sum_{i=1}^{m}\vec{\mathcal{X}}_{i}\star_{M}\mathbf{c}_{i}=\vec{\mathcal{O}}$ with atleast one coefficient $\mathbf{c}_{i}$ is invertible and no zero-divisors.

###### Definition 3.12 (Linear tubal dependence).

Let $\mathscr{S}_{\mathrm{LTD}}=\{\vec{\mathcal{X}}_{1},\vec{\mathcal{X}}_{2},\dots,\vec{\mathcal{X}}_{m}\}$ be set of columns where, $\vec{\mathcal{X}}_{i}\in\mathbb{K}_{M}^{n\times 1}$. Let $\mathbf{c}_{1},\mathbf{c}_{2},\dots,\mathbf{c}_{m}\in\mathbb{K}_{M}$ be the tubal scalars. Then the set $\mathscr{S}_{\mathrm{LTD}}$ is tubal dependent if it is not linearly independent, and every non-trivial solution of $\sum_{i=1}^{m}\vec{\mathcal{X}}_{i}\star_{M}\mathbf{c}_{i}=\vec{\mathcal{O}}$ consists of at least one zero divisor.

Figure 3: Visualization of linear independence (Definition 3.9), absolute dependence (Definition 3.11), and tubal dependence (Definition 3.12) under tubal tensor algebra.

It is important to note that due to the existence of zero-divisors, the classical Rank-Nullity Theorem will not hold for tubal tensor algebra. Hence, a more rigorous dimension analysis is required for finding the tubal rank-nullity theorem.

###### Definition 3.13 (Tubal dimension).

Let $\mathscr{W}$ be a finitely generated projective submodule of tubal vectors in $\mathbb{K}_{M}^{n}$. The tubal dimension of $\mathscr{W}$, denoted $\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{W})$, is defined as the tubal trace of the unique orthogonal projector $\mathcal{P}_{\mathscr{W}}\in\mathbb{K}_{M}^{n\times n}$ onto $\mathscr{W}$, which is given by,

$$\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{W})=\texttt{t-Tr}(\mathcal{P}_{\mathscr{W}})=\sum_{i=1}^{n}\mathcal{P}_{\mathscr{W}}^{[i,i]}\in\mathbb{K}_{M}.$$

where tubal trace os tensor $\mathcal{A}\in\mathbb{K}_{M}^{n\times n}$ is defined as, $\texttt{t-Tr}(\mathcal{A})=\sum_{i=1}^{n}\mathcal{A}^{[i,i]}$.

Note that here we consider the projective submodule, not the free module, which is very restrictive, because zero vectors can also lie in this submodule. Due to the existence of zero-divisors, directly counting the number of tubal vectors as dependent and independent will not work. Hence, a different approach for finding the dimension is utilized for generalizing the rank-nullity theorem to tensors.

###### Theorem 3.3 (Tubal rank-nullity theorem).

Let a tensor $\mathcal{A}\in\mathbb{K}_{M}^{m\times n}$ with $\mathscr{R}(\mathcal{A})$ denote its range space and $\mathscr{N}(\mathcal{A})$ denote its null space. Then,

$$\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{R}(\mathcal{A}))+\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{N}(\mathcal{A}))=n\ast\mathbint{1}.$$

###### Proof.

Because $\mathbb{K}_{M}$ is Von Neumann regular, every tensor $\mathcal{A}\in\mathbb{K}_{M}^{m\times n}$ has a unique tubal Moore-Penrose pseudoinverse. The orthogonal projector onto the row space of $\mathcal{A}$ is given by $\mathcal{P}_{\mathrm{row}}=\mathcal{A}^{\dagger}\star_{M}\mathcal{A}$ and the orthogonal projector onto the null space $\mathscr{N}(\mathcal{A})$ is given by, $\mathcal{P}_{\mathrm{null}}=\mathcal{I}_{n}-\mathcal{A}^{\dagger}\star_{M}\mathcal{A}$, where $\mathcal{I}_{n}\in\mathbb{K}_{M}^{n\times n}$ is the identity tensor. Now applying the tubal trace, we get, $\texttt{t-Tr}(\mathcal{P}_{\mathrm{null}})=\texttt{t-Tr}(\mathcal{I}_{n}-\mathcal{A}^{\dagger}\star_{M}\mathcal{A})=\texttt{t-Tr}(\mathcal{I}_{n})-\texttt{t-Tr}(\mathcal{A}^{\dagger}\star_{M}\mathcal{A})$. Now, according to the cyclic property of the tubal trace, $\texttt{t-Tr}(\mathcal{A}^{\dagger}\star_{M}\mathcal{A})=\texttt{t-Tr}(\mathcal{A}\star_{M}\mathcal{A}^{\dagger})$. As $\mathcal{A}\star_{M}\mathcal{A}^{\dagger}$ is the orthogonal projector onto range space $\mathscr{R}(\mathcal{A})$ and Definition 3.13, we have, $\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{N}(\mathcal{A}))=n\ast\mathbint{1}-\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{R}(\mathcal{A}))$. ∎

###### Definition 3.14 (Tubal span).

Let $\mathscr{S}=\{\vec{\mathcal{X}}_{1},\vec{\mathcal{X}}_{2},\dots,\vec{\mathcal{X}}_{m}\}$ be a finite set of tubal vectors in $\mathbb{K}_{M}^{n}$. The tubal span of $\mathscr{S}$, denoted as $\texttt{span}_{\mathbb{K}_{M}}(\mathscr{S})$, is defined as the set of all finite tubal linear combinations of the vectors in $\mathscr{S}$,

$$\texttt{span}_{\mathbb{K}_{M}}(\mathscr{S})=\left\{\sum_{i=1}^{m}\vec{\mathcal{X}}_{i}\star_{M}\mathbf{c}_{i}~|~\mathbf{c}_{i}\in\mathbb{K}_{M}\right\}.$$

The set $\texttt{span}_{\mathbb{K}_{M}}(\mathscr{S})$ forms a finitely generated submodule of $\mathbb{K}_{M}^{n}$. If $\texttt{span}_{\mathbb{K}_{M}}(\mathscr{S})=\mathscr{W}$, we say that $\mathscr{S}$ is a tubal generating set for the submodule $\mathscr{W}$.

Unlike vector spaces over a field, the ring of tubal scalars $\mathbb{K}_{M}$ contains zero divisors. Consequently, while $\texttt{span}_{\mathbb{K}_{M}}(\mathscr{S})$ is well-defined as a finitely generated submodule, it is not guaranteed to be a free submodule. The presence of zero divisors implies that $\mathscr{W}$ may contain zero divisors, and a minimal generating set for $\mathscr{W}$ cannot strictly be assumed to form a basis.

###### Definition 3.15 (Tubal range space).

If $\vec{\mathcal{A}}^{[:,1]},\vec{\mathcal{A}}^{[:,2]},\dots,\vec{\mathcal{A}}^{[:,n]}$ represent the tubal column vectors of tensor $\mathcal{A}\in\mathbb{K}_{M}^{m\times n}$, the range space is exactly their tubal span, which is given by

$$\mathscr{R}(\mathcal{A})=\texttt{span}_{\mathbb{K}_{M}}\{\{\vec{\mathcal{A}}^{[:,i]}\}_{i=1}^{n}\}.$$

###### Definition 3.16 (Tubal null space).

The null space of the tensor $\mathcal{A}\in\mathbb{K}_{M}^{m\times n}$ is set of all tubal vectors in $\mathbb{K}_{M}^{n\times 1}$ such that,

$$\mathscr{N}(\mathcal{A})=\left\{\vec{\mathcal{X}}\in\mathbb{K}_{M}^{n}~|~\mathcal{A}\star_{M}\vec{\mathcal{X}}=\vec{\mathcal{O}}\right\},$$

where $\vec{\mathcal{O}}\in\mathbb{K}_{M}^{m\times 1}$ is the zero tubal vector with element being $\mathbint{0}$.

The subspaces formed in Definition 3.15 and Definition 3.16 are equivalent to those formed in Definition 2.8. By Definition 3.15, $\vec{\mathcal{Y}}\in\mathscr{R}(\mathcal{A})$ implies $\vec{\mathcal{Y}}=\mathcal{A}\star_{M}\vec{\mathcal{X}}$ for some $\vec{\mathcal{X}}\in\mathbb{K}_{M}^{n}$. Substituting the SVD given in Equation 1 yields $\vec{\mathcal{Y}}=\sum_{i=1}^{\min\{m,n\}}\vec{\mathcal{U}}_{i}\star_{M}(\sigma_{i}\circ_{M}\mathbf{d}_{i})$, where $\mathbf{d}_{i}=\vec{\mathcal{V}}_{i}^{\top}\star_{M}\vec{\mathcal{X}}$. Since $\sigma_{i}=\mathbint{0}$ for $i>k_{1}+k_{2}$, those terms vanishes to $\vec{\mathcal{O}}$, leaving the SVD range space. Similarly, $\vec{\mathcal{X}}\in\mathscr{N}(\mathcal{A})$ requires $\mathcal{A}\star_{M}\vec{\mathcal{X}}=\vec{\mathcal{O}}$, which simplifies to $\sum_{i}\vec{\mathcal{U}}_{i}\star_{M}(\sigma_{i}\circ_{M}\mathbf{d}_{i})=\vec{\mathcal{O}}$. Due to the orthogonality of $\mathcal{U}$, this requires $\sigma_{i}\circ_{M}\mathbf{d}_{i}=\mathbint{0}$ for all $i$. For invertible tubes ($i\leq k_{1}$), $\mathbf{d}_{i}=\mathbint{0}$. For zero tubes ($i>k_{1}+k_{2}$), $\mathbf{d}_{i}$ can be invertible or non-invertible. For non-invertible non-zero tubes ($k_{1}<i\leq k_{1}+k_{2}$), $\mathbf{d}_{i}$ must belong to $\mathrm{Ann}(\sigma_{i})$. Multiplying by $\mathcal{V}$ reconstructs exactly the SVD null space.

###### Example 3.2.

Evaluating three cases for a tensor $\mathcal{A}\in\mathbb{R}^{3\times 3\times 4}$, whose tubal columns are denoted as $\vec{\mathcal{X}}_{1},\vec{\mathcal{X}}_{2},\vec{\mathcal{X}}_{3}$.

1.  Linear independence case,

    $$\mathcal{A}[:,:,1]=\begin{bmatrix}2&0&0\\ 0&2&0\\ 0&0&2\end{bmatrix},\quad\mathcal{A}[:,:,2]=\mathcal{A}[:,:,3]=\mathcal{A}[:,:,4]=\begin{bmatrix}0&0&0\\ 0&0&0\\ 0&0&0\end{bmatrix}.$$

    Here, after transformation $\hat{\mathcal{A}}=\mathfrak{M}(\mathcal{A})$ is given by,

    $$\hat{\mathcal{A}}[:,:,1]=\hat{\mathcal{A}}[:,:,2]=\hat{\mathcal{A}}[:,:,3]=\hat{\mathcal{A}}[:,:,4]=\begin{bmatrix}1&0&0\\ 0&1&0\\ 0&0&1\end{bmatrix}.$$

    Solving $\sum_{j=1}^{3}\vec{\mathcal{X}}_{j}\star_{M}\mathbf{c}_{j}=\vec{\mathcal{O}}$ requires $\mathbf{c}_{1}=\mathbf{c}_{2}=\mathbf{c}_{3}=\mathbint{0}$. The orthogonal projector onto the range space is $\mathcal{P}_{\mathscr{R}}=\mathcal{I}_{3}$. Applying the Definition 3.13, we get, $\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{R})=\mathbint{1}+\mathbint{1}+\mathbint{1}=[6,0,0,0]^{\top}$ and $\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{N})=\mathbint{0}=[0,0,0,0]^{\top}$. Hence, $\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{R})+\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{N})=[6,0,0,0]^{\top}=3\ast\mathbint{1}$, satisfying the Theorem 3.3.

2.  Linear absolute dependence case,

    $$\mathcal{A}[:,:,1]=\begin{bmatrix}2&0&2\\ 0&2&2\\ 0&0&0\end{bmatrix},\quad\mathcal{A}[:,:,2]=\mathcal{A}[:,:,3]=\mathcal{A}[:,:,4]=\begin{bmatrix}0&0&0\\ 0&0&0\\ 0&0&0\end{bmatrix}.$$

    Here, after transformation $\hat{\mathcal{A}}=\mathfrak{M}(\mathcal{A})$ is given by,

    $$\hat{\mathcal{A}}[:,:,1]=\hat{\mathcal{A}}[:,:,2]=\hat{\mathcal{A}}[:,:,3]=\hat{\mathcal{A}}[:,:,4]=\begin{bmatrix}1&0&1\\ 0&1&1\\ 0&0&0\end{bmatrix}.$$

    It is clear that, $\vec{\mathcal{X}}_{3}$ is the sum of $\vec{\mathcal{X}}_{1}$ and $\vec{\mathcal{X}}_{2}$. Hence, $\mathbf{c}_{1}=\mathbint{1}$, $\mathbf{c}_{2}=\mathbint{1}$, $\mathbf{c}_{3}=-\mathbint{1}$. As the coefficients are invertible, this is absolute dependence. Applying the Definition 3.13, we get, $\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{R})=2\ast\mathbint{1}=[4,0,0,0]^{\top}$ and $\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{N})=1\ast\mathbint{1}=[2,0,0,0]^{\top}$ Hence, $\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{R})+\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{N})=[6,0,0,0]^{\top}=3\ast\mathbint{1}$, satisfying the Theorem 3.3.

3.  Linear tubal dependence case,

    $$\mathcal{A}[:,:,1]=\begin{bmatrix}2&0&1.5\\ 0&2&1.5\\ 0&0&0.5\end{bmatrix},\quad\mathcal{A}[:,:,2]=\mathcal{A}[:,:,3]=\mathcal{A}[:,:,4]=\begin{bmatrix}0&0&-0.5\\ 0&0&-0.5\\ 0&0&0.5\end{bmatrix}.$$

    Here, after transformation $\hat{\mathcal{A}}=\mathfrak{M}(\mathcal{A})$ is given by,

    $$\hat{\mathcal{A}}[:,:,1]=\begin{bmatrix}1&0&0\\ 0&1&0\\ 0&0&1\end{bmatrix},\quad\hat{\mathcal{A}}[:,:,2]=\hat{\mathcal{A}}[:,:,3]=\hat{\mathcal{A}}[:,:,4]=\begin{bmatrix}1&0&1\\ 0&1&1\\ 0&0&0\end{bmatrix}.$$

    It is clear that, $\vec{\mathcal{X}}_{3}$ depends on $\vec{\mathcal{X}}_{1}$ and $\vec{\mathcal{X}}_{2}$ only on the sub-ideals $\mathbf{e}_{i}$ for $i\in\{2,3,4\}$. Hence, in the transform domain, the coefficients are $\hat{\mathbf{c}}_{1}=\hat{\mathbf{c}}_{2}=[0,1,1,1]^{\top}$ and $\hat{\mathbf{c}}_{3}=[0,-1,-1,-1]^{\top}$. Hence $\mathbf{c}_{1}=\mathbf{c}_{2}=[1.5,-0.5,-0.5,-0.5]^{\top}$ and $\mathbf{c}_{3}=[-1.5,0.5,0.5,0.5]^{\top}$. As the coefficients are non-invertible and $\neq\mathbint{0}$, this is tubal dependence. Applying the Definition 3.13, we get, $\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{R})=\mathbf{e}_{1}\ast 3+(\mathbf{e}_{2}+\mathbf{e}_{3}+\mathbf{e}_{4})\ast 2=[4.5,0.5,0.5,0.5]^{\top}$ and $\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{N})=\mathbf{e}_{1}\ast 0+(\mathbf{e}_{2}+\mathbf{e}_{3}+\mathbf{e}_{4})\ast 1=[1.5,-0.5,-0.5,-0.5]^{\top}$ Hence, $\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{R})+\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{N})=[6,0,0,0]^{\top}=3\ast\mathbint{1}$, satisfying the Theorem 3.3.

## 4 Spectral Analysis

For spectral analysis, we are assuming only real-valued tubal scalars, leaving the rest of the analysis ($\mathbb{C}$ and $\mathbb{H}$) for future work.

### 4.1 Tubal Eigenvalues and Eigenvectors

###### Definition 4.1 (Tubal eigenvalues and eigenvectors).

Let tensor $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$. A tubal scalar $\lambda\in\mathbb{K}_{M}$ is called a tubal eigenvalue of $\mathcal{A}$ if there exists a tubal vector $\vec{\mathcal{X}}\in\mathbb{K}_{M}^{k\times 1}$ such that,

$$\mathcal{A}\star_{M}\vec{\mathcal{X}}=\lambda\circ_{M}\vec{\mathcal{X}},$$

and the annihilator of the ideal generated by the components of $\vec{\mathcal{X}}$ is trivial, that is, $\mathrm{Ann}(\vec{\mathcal{X}}^{[1]},\vec{\mathcal{X}}^{[2]},\dots,\vec{\mathcal{X}}^{[k]})=\{\mathbint{0}\}$. The vector $\vec{\mathcal{X}}$ is called a regular tubal eigenvector.

###### Definition 4.2 (Tubal eigensubmodule).

Let $\lambda\in\mathbb{K}_{M}$ be a valid tubal eigenvalue of $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$. The tubal eigensubmodule associated with $\lambda$, denoted as $E(\lambda)$, is the set of all tubal vectors $\vec{\mathcal{X}}$ satisfying $\mathcal{A}\star_{M}\vec{\mathcal{X}}=\lambda\circ_{M}\vec{\mathcal{X}}$.

In linear algebra over a field, an eigenspace excludes the zero vector. However, because $E(\lambda)$ is a module over the ring $\mathbb{K}_{M}$, it contains non-trivial vectors that possess zero-divisor annihilators. If $\vec{\mathcal{X}}$ is a regular tubal eigenvector in $E(\lambda)$, any scalar multiplication $\vec{\mathcal{Y}}=\mathbf{c}\circ_{M}\vec{\mathcal{X}}$, where $\mathbf{c}$ is a zero-divisor, will result in a degenerate tubal vector. Hence, while degenerate tubal vectors exist in $E(\lambda)$, they can’t define the eigenvalue independently.

###### Definition 4.3 (Tubal characteristic polynomial).

For a tensor $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$, the tubal characteristic polynomial $p_{\mathcal{A}}(\lambda)$ is defined in polynomial ring $\mathbb{K}_{M}[\lambda]$ as,

$$p_{\mathcal{A}}(\lambda)=\mathfrak{D}(\lambda\star_{M}\mathcal{I}-\mathcal{A})=\lambda^{k}+\mathbf{c}_{k-1}\circ_{M}\lambda^{k-1}+\dots+\mathbf{c}_{1}\circ_{M}\lambda+\mathbf{c}_{0},$$

where $\lambda,\mathbf{c}_{i}\in\mathbb{K}_{M}$, $\mathcal{I}$ is the identity tensor, and $\mathfrak{D}$ is the determinant function.

It is important to note that the tubal characteristic polynomial $p_{\mathcal{A}}(\lambda)$ can exhibit “partial” roots due to the existence of zero-divisors. Specifically, if $p_{\mathcal{A}}(\lambda_{0})=\mathbf{z}$ where $\mathbf{z}\neq\mathbint{0}$ and $\mathrm{Ann}(\mathbf{z})\neq\{\mathbint{0}\}$ for a tubal eigenvalue $\lambda_{0}\in\mathbb{K}_{M}$. Then, the entire eigenspace associated with $\lambda_{0}$ strictly exhibits Linear Tubal Dependence. Also, in this case $\mathrm{Ann}(\vec{\mathcal{X}}^{[1]},\vec{\mathcal{X}}^{[2]},\dots,\vec{\mathcal{X}}^{[k]})\neq\{\mathbint{0}\}$, that is, corresponding tubal eigenvector is not regular.

###### Remark 4.1.

The polynomial equation $p_{\mathcal{A}}(\lambda)=\mathbint{0}$ may have up to $k^{N}$ distinct roots in $\mathbb{K}_{M}$ due to existing permutations under the decoupled nature of the transform domain rather than being bounded by $k$. This is due to the fact that an eigenvalue can be selected from $k$ possibilities across $N$ independent channels, yielding $k^{N}$ total combinations.

While there are $k^{N}$ total eigenvalues, they do not form a totally ordered set under the partial ordering $\succeq$ due to the existence of zero-divisors. Hence, $k$ principal tubal eigenvalues are required for further analysis.

###### Definition 4.4 (Principal tubal eigenvalues).

We define the $k$ principal tubal eigenvalues to be systematically sorted, such that $\lambda_{1}^{(j)}\geq\lambda_{2}^{(j)}\geq\dots\geq\lambda_{k}^{(j)}$ for all $1\leq j\leq N$. Then, the $i$th principal tubal eigenvalue is constructed as,

$$\lambda_{i}=\sum_{j=1}^{N}\lambda_{i}^{(j)}\circ_{M}\mathbf{e}_{j},$$

where, $\mathbf{e}_{j}$ is the $j$th orthogonal idempotent tubal scalar. Now, these $k$ principal eigenvalues form a totally ordered chain in $\mathbb{K}_{M}$ as follows, $\lambda_{1}\succeq\lambda_{2}\succeq\dots\succeq\lambda_{k}$.

###### Theorem 4.1 (Tubal Cayley-Hamilton theorem).

Every tensor $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$ satisfies its own tubal characteristic polynomial, that is,

$$p_{\mathcal{A}}(\mathcal{A})=\mathcal{A}^{k}+\mathbf{c}_{k-1}\star_{M}\mathcal{A}^{k-1}+\dots+\mathbf{c}_{1}\star_{M}\mathcal{A}+\mathbf{c}_{0}\star_{M}\mathcal{I}=\mathcal{O},$$

where $\mathcal{O}\in\mathbb{K}_{M}^{k\times k}$ is the zero tensor with each element being $\mathbint{0}$.

###### Proof.

As the tubal characteristic polynomial $p_{\mathcal{A}}(\lambda)$ is defined in polynomial ring $\mathbb{K}_{M}[\lambda]$. The adjoint tensor $\mathrm{adj}(\lambda\star_{M}\mathcal{I}-\mathcal{A})$ exists in $\mathbb{K}_{M}[\lambda]^{k\times k}$. Using Lemma 3.4 and evaluating at $\lambda=\mathcal{A}$ yields the zero tensor, that is, $p_{\mathcal{A}}(\mathcal{A})=\mathcal{O}$. ∎

Assuming a tubal eigenvalue $\lambda$ and corresponding regular tubal eigenvector $\vec{\mathcal{X}}$ of tensor $\mathcal{A}$. It is clear from Definition 4.1 that $\mathcal{A}\star_{M}\vec{\mathcal{X}}=\lambda\star_{M}\vec{\mathcal{X}}$ means $\lambda\star_{M}\vec{\mathcal{X}}-\mathcal{A}\star_{M}\vec{\mathcal{X}}=\vec{\mathcal{O}}$, which can be written as $(\lambda\star_{M}\mathcal{I}-\mathcal{A})\star_{M}\vec{\mathcal{X}}=\vec{\mathcal{O}}$. Now assume $\mathcal{B}=\lambda\star_{M}\mathcal{I}-\mathcal{A}$, multiply both sides by $\texttt{adj}(\mathcal{B})$, we get, $\texttt{adj}(\mathcal{B})\star_{M}\mathcal{B}\star_{M}\vec{\mathcal{X}}=\vec{\mathcal{O}}$. Now utilizing Lemma 3.4, we get, $\mathfrak{D}(\mathcal{B})\star_{M}\mathcal{I}\star_{M}\vec{\mathcal{X}}=\mathfrak{D}(\mathcal{B})\star_{M}\vec{\mathcal{X}}=\vec{\mathcal{O}}$. As $\vec{\mathcal{X}}$ is regular tubal eigenvector, hence, $\mathfrak{D}(\mathcal{B})=\mathfrak{D}(\lambda\star_{M}\mathcal{I}-\mathcal{A})=\mathbint{0}$. Hence from Definition 4.3 we can say that, $p_{\mathcal{A}}(\lambda)=\mathbint{0}$ for a tubal eigenvalue $\lambda$.

###### Lemma 4.1.

For any specific permutation of tubal eigenvalues of tensor $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$, the following holds,

$$\displaystyle\mathfrak{D}(\mathcal{A})={\prod}_{i=1}^{k}\lambda_{i}=\lambda_{1}\circ_{M}\lambda_{2}\circ_{M}\dots\circ_{M}\lambda_{k},$$

$$\displaystyle\texttt{t-Tr}(\mathcal{A})=\sum_{i=1}^{k}\lambda_{i}=\lambda_{1}+\lambda_{2}+\dots+\lambda_{k},$$

where, $\lambda_{i}$ is the $i$th principal tubal eigenvalue.

###### Proof.

As the principal tubal eigenvalues $(\lambda_{1},\lambda_{2},\dots,\lambda_{k})$ satisfies the tubal characteristic polynomial $p_{\mathcal{A}}(\lambda)$. Hence, we can write,

$$p_{\mathcal{A}}(\lambda)=\mathfrak{D}(\lambda\star_{M}\mathcal{I}-\mathcal{A})=(\lambda-\lambda_{1})\circ_{M}(\lambda-\lambda_{2})\circ_{M}\dots\circ_{M}(\lambda-\lambda_{k}).$$

Now here, substituting $\lambda=\mathbint{0}$, we get $\mathfrak{D}(-\mathcal{A})=\mathrm{sgn}(k)\circ_{M}\lambda_{1}\circ_{M}\lambda_{2}\circ_{M}\dots\circ_{M}\lambda_{k}$. As we know, $\mathfrak{D}(-\mathcal{A})=\mathrm{sgn}(k)\circ_{M}\mathfrak{D}(\mathcal{A})$, hence, we get, $\mathfrak{D}(\mathcal{A})=\lambda_{1}\circ_{M}\lambda_{2}\circ_{M}\dots\circ_{M}\lambda_{k}$. Now expanding $\mathfrak{D}(\lambda\star_{M}\mathcal{I}-\mathcal{A})$ we get,

$$\mathfrak{D}(\lambda\star_{M}\mathcal{I}-\mathcal{A})=(\lambda-\mathcal{A}^{[1,1]})\circ_{M}(\lambda-\mathcal{A}^{[2,2]})\circ_{M}\dots\circ_{M}(\lambda-\mathcal{A}^{[k,k]})+q_{\mathcal{A}}(\lambda),$$

where, $q_{\mathcal{A}}(\lambda)$ is polynomial of degree atmost $k-2$. Now evaluating coefficients of $\lambda^{k-1}$ in both Equation 2a and Equation 2b, we get, $\mathcal{A}^{[1,1]}+\mathcal{A}^{[2,2]}+\dots+\mathcal{A}^{[k,k]}=\texttt{t-Tr}(\mathcal{A})=\lambda_{1}+\lambda_{2}+\dots+\lambda_{k}$. ∎

###### Theorem 4.2 (Tubal spectral zero-divisor theorem).

Let $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$ have principal tubal eigenvalues, $\Lambda=\{\lambda_{1},\lambda_{2},\dots,\lambda_{k}\}\subset\mathbb{K}_{M}$. The determinant $\mathfrak{D}(\mathcal{A})$ is a zero-divisor in $\mathbb{K}_{M}$ if and only if at least one tubal eigenvalue $\lambda_{i}\in\Lambda$ is a zero-divisor.

Moreover, if $\mathbint{r}<\mathfrak{r}_{t}=k$, the annihilator ideal of the determinant is equal to the sum of the annihilator ideals of the zero-divisor eigenvalues,

$$\mathrm{Ann}(\mathfrak{D}(\mathcal{A}))=\sum_{\lambda_{i}\in\Lambda_{zd}}\mathrm{Ann}(\lambda_{i}),$$

where $\Lambda_{zd}$ is the subset of eigenvalues that are zero-divisors.

###### Proof.

For any element $\mathbf{x}\in\mathbb{K}_{M}$, let $\mathbf{u_{x}}$ be the unique idempotent such that the principal ideal $\langle\mathbf{x}\rangle=\langle\mathbf{u_{x}}\rangle$. It follows that the annihilator of $\mathbf{x}$ is, $\mathrm{Ann}(\mathbf{x})=\langle\mathbint{1}-\mathbf{u_{x}}\rangle$. Using Equation 2a, $\mathfrak{D}(\mathcal{A})=\prod_{i=1}^{k}\lambda_{i}$. Suppose all eigenvalues $\lambda_{i}$ are invertible. Then $\mathfrak{D}(\mathcal{A})$ is also an invertible, meaning $\mathrm{Ann}(\mathfrak{D}(\mathcal{A}))=\{\mathbint{0}\}$, so it is not a zero-divisor. Conversely, suppose at least one eigenvalue $\lambda_{j}$ is a zero-divisor. Then there exists some $\mathbf{z}\neq\mathbint{0}$ such that $\mathbf{z}\circ_{M}\lambda_{j}=\mathbint{0}$, we get,

$$\mathbf{z}\circ_{M}\mathfrak{D}(\mathcal{A})=\mathbf{z}\circ_{M}\lambda_{j}\circ_{M}\left(\prod_{i\neq j}\lambda_{i}\right)=\mathbint{0}\circ_{M}\left(\prod_{i\neq j}\lambda_{i}\right)=\mathbint{0}.$$

Since $\mathbf{z}\neq\mathbint{0}$, the determinant $\mathrm{Ann}(\mathfrak{D}(\mathcal{A}))=\{\mathbf{z},\mathbint{0}\}\neq\{\mathbint{0}\}$ is annihilated and thus is a zero-divisor. Let $\mathbf{f}_{i}$ be the idempotent generating $\langle\lambda_{i}\rangle$. The ideal generated by the product of the eigenvalues is given by $\langle\mathfrak{D}(\mathcal{A})\rangle=\langle\prod_{i=1}^{k}\mathbf{f}_{i}\rangle$. Hence, the annihilator of the determinant is

$$\mathrm{Ann}(\mathfrak{D}(\mathcal{A}))=\left\langle\mathbint{1}-\prod_{i=1}^{k}\mathbf{f}_{i}\right\rangle.$$

For any $j$, observe that $(\mathbint{1}-\mathbf{f}_{j})\circ_{M}(\prod_{i=1}^{k}\mathbf{f}_{i})=\mathbint{0}$. This implies $(\mathbint{1}-\mathbf{f}_{j})\in\mathrm{Ann}(\mathfrak{D}(\mathcal{A}))$, meaning $\sum_{i=1}^{k}\langle\mathbint{1}-\mathbf{f}_{i}\rangle\subseteq\mathrm{Ann}(\mathfrak{D}(\mathcal{A}))$. Conversely, we can express $(\mathbint{1}-\prod_{i=1}^{k}\mathbf{f}_{i})$ algebraically as a linear combination of the individual $(\mathbint{1}-\mathbf{f}_{i})$ terms. For $k=2$,

$$\mathbint{1}-\mathbf{f}_{1}\circ_{M}\mathbf{f}_{2}=(\mathbint{1}-\mathbf{f}_{1})+\mathbf{f}_{1}\circ_{M}(\mathbint{1}-\mathbf{f}_{2}).$$

By induction, $(\mathbint{1}-\prod_{i=1}^{k}\mathbf{f}_{i})\in\sum_{i=1}^{k}\langle\mathbint{1}-\mathbf{f}_{i}\rangle$. Thus, $\mathrm{Ann}(\mathfrak{D}(\mathcal{A}))=\sum_{i=1}^{k}\mathrm{Ann}(\lambda_{i})$. Since $\mathrm{Ann}(\lambda_{i})=\{\mathbint{0}\}$ for any invertible $\lambda_{i}$, the sum reduces strictly to the subset of zero-divisor eigenvalues, $\Lambda_{zd}$, as $\mathrm{Ann}(\mathfrak{D}(\mathcal{A}))=\sum_{\lambda_{i}\in\Lambda_{zd}}\mathrm{Ann}(\lambda_{i})$. ∎

###### Example 4.1.

To demonstrate Definition 4.1, we consider the same $4$ cases as Example 3.1.

1.  After transformation, the tubal eigenvalues of the tensor and corresponding tubal eigenvectors are $\hat{\lambda}_{1}=[3,0,0,0]^{\top}$ and $\hat{\lambda}_{2}=[0,0,0,0]^{\top}$, which implies $\lambda_{1}=[1.5,1.5,1.5,1.5]^{\top}$ and $\lambda_{2}=\mathbint{0}$.

    $$\vec{\mathcal{Q}}_{1}=\begin{bmatrix}[\frac{2}{\sqrt{5}},0,0,0]^{\top}\\ [\frac{2}{\sqrt{5}},0,0,0]^{\top}\end{bmatrix},\quad\vec{\mathcal{Q}}_{2}=\begin{bmatrix}[\frac{2}{\sqrt{2}},0,0,0]^{\top}\\ [-\frac{2}{\sqrt{2}},0,0,0]^{\top}\end{bmatrix}.$$

    Now here, it is clear that $\lambda_{1}\circ_{M}\lambda_{2}=\mathbint{0}=\mathfrak{D}(\mathcal{A})$, that is, zero determinant case and non-invertible.

2.  After transformation, the tubal eigenvalues of the tensor and corresponding tubal eigenvectors are $\hat{\lambda}_{1}=[2,1,1,1]^{\top}$ and $\hat{\lambda}_{2}=[2,1,1,1]^{\top}$, which implies $\lambda_{1}=[2.5,0.5,0.5,0.5]^{\top}$ and $\lambda_{2}=[2.5,0.5,0.5,0.5]^{\top}$. Here we have, $\vec{\mathcal{Q}}_{1}=\vec{\mathcal{I}}_{1}$ and $\vec{\mathcal{Q}}_{2}=\vec{\mathcal{I}}_{2}$. Now here, it is clear that $\lambda_{1}\circ_{M}\lambda_{2}=[3.5,1.5,1.5,1.5]^{\top}=\mathfrak{D}(\mathcal{A})$, that is, non-zero determinant case and invertible.

3.  After transformation, the tubal eigenvalues of the tensor and corresponding tubal eigenvectors are $\hat{\lambda}_{1}=[2,2,0,0]^{\top}$ and $\hat{\lambda}_{2}=[1,1,0,0]^{\top}$, which implies $\lambda_{1}=[2,0,2,0]^{\top}$ and $\lambda_{2}=[1,0,1,0]^{\top}$. Here we have, $\vec{\mathcal{Q}}_{1}=\vec{\mathcal{I}}_{1}$ and $\vec{\mathcal{Q}}_{2}=\vec{\mathcal{I}}_{2}$. Now here, it is clear that $\lambda_{1}\circ_{M}\lambda_{2}=[2,0,2,0]^{\top}=\mathfrak{D}(\mathcal{A})$, that is, non-zero determinant case and non-invertible.

4.  After transformation, the tubal eigenvalues of the tensor and corresponding tubal eigenvectors are $\hat{\lambda}_{1}=[1,1,1,1]^{\top}$ and $\hat{\lambda}_{2}=[0,0,0,0]^{\top}$, which implies $\lambda_{1}=[2,0,0,0]^{\top}=\mathbint{1}$ and $\lambda_{2}=\mathbint{0}$.

    $$\vec{\mathcal{Q}}_{1}=\begin{bmatrix}[\sqrt{2},0,0,0]^{\top}\\ [\sqrt{2},0,0,0]^{\top}\end{bmatrix},\quad\vec{\mathcal{Q}}_{2}=\begin{bmatrix}[\sqrt{2},0,0,0]^{\top}\\ [-\sqrt{2},0,0,0]^{\top}\end{bmatrix}.$$

    Now here, it is clear that $\lambda_{1}\circ_{M}\lambda_{2}=\mathbint{0}=\mathfrak{D}(\mathcal{A})$, that is, zero determinant case and non-invertible.

###### Lemma 4.2 (Existence of regular orthonormal basis).

Let $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$ be a symmetric tensor. There exists a set of $k$ regular, mutually orthogonal unit tubal vectors $\{\vec{\mathcal{Q}}_{1},\dots,\vec{\mathcal{Q}}_{k}\}$ in $\mathbb{K}_{M}^{k\times 1}$ such that they form a free basis for the module $\mathbb{K}_{M}^{k}$, and each $\vec{\mathcal{Q}}_{i}$ is a regular tubal eigenvector of $\mathcal{A}$.

###### Proof.

From Definition 3.2, we know that $\mathbb{K}_{M}$ contains a complete set of $N$ fundamental orthogonal idempotents $\{\mathbf{e}_{1},\dots,\mathbf{e}_{N}\}$ satisfying $\mathbf{e}_{i}\circ_{M}\mathbf{e}_{j}=\mathbint{0}$ for $i\neq j$ and $\sum_{i=1}^{N}\mathbf{e}_{i}=\mathbint{1}$. For any idempotent $\mathbf{e}_{i}$, the principal ideal $\langle\mathbf{e}_{i}\rangle$ behaves as a field $\mathbb{F}_{m}$ and hence, the projected tensor $\mathcal{A}_{m}=\mathbf{e}_{m}\star_{M}\mathcal{A}$ acts as a standard symmetric tensor over $\mathbb{F}_{m}^{k}$. Hence, by the classical Spectral Theorem over fields, $\mathcal{A}_{m}$ admits a complete orthonormal basis of eigenvectors $\{\vec{\mathcal{Q}}_{1}^{(m)},\dots,\vec{\mathcal{Q}}_{k}^{(m)}\}$ in $\mathbb{F}_{m}^{k}$. The orthonormality over the local ideal is given by $(\vec{\mathcal{Q}}_{i}^{(m)})^{\top}\star_{M}\vec{\mathcal{Q}}_{j}^{(m)}=\delta_{i,j}\circ_{M}\mathbf{e}_{m}$. Constructing the global eigenvectors for the tensor $\mathcal{A}$, that is, $\vec{\mathcal{Q}}_{i}=\sum_{m=1}^{N}\vec{\mathcal{Q}}_{i}^{(m)}$, and verifying global orthonormality by cancelling cross-terms, we get,

$$\vec{\mathcal{Q}}_{i}^{\top}\star_{M}\vec{\mathcal{Q}}_{j}=\sum_{m=1}^{N}(\vec{\mathcal{Q}}_{i}^{(m)})^{\top}\star_{M}\vec{\mathcal{Q}}_{j}^{(m)}=\sum_{m=1}^{N}\delta_{i,j}\circ_{M}\mathbf{e}_{m}=\delta_{i,j}\circ_{M}\mathbint{1}.$$

Hence, $\vec{\mathcal{Q}}_{i}^{\top}\star_{M}\vec{\mathcal{Q}}_{i}=\mathbint{1}$ and $\vec{\mathcal{Q}}_{i}^{\top}\star_{M}\vec{\mathcal{Q}}_{j}=\mathbint{0}$ for $i\neq j$. Suppose there exists some tubal scalar $\mathbf{c}\in\mathbb{K}_{M}$ such that $\mathbf{c}\circ_{M}\vec{\mathcal{Q}}_{i}=\vec{\mathcal{O}}$. Multiplying both sides by the idempotent $\mathbf{e}_{m}$ gives, $\mathbf{c}\circ_{M}\vec{\mathcal{Q}}_{i}^{(m)}=\vec{\mathcal{O}}$. Since $\vec{\mathcal{Q}}_{i}^{(m)}$ is a unit vector in $\mathbb{F}_{m}^{k}$, its components cannot all be zero-divisors with respect to $\mathbf{e}_{m}$, which follows that $\mathbf{c}\circ_{M}\mathbf{e}_{m}=\mathbint{0}$ for every $m\in\{1,\dots,N\}$. Summing over all idempotents,

$$\sum_{m=1}^{N}(\mathbf{c}\circ_{M}\mathbf{e}_{m})=\mathbf{c}\circ_{M}\left(\sum_{m=1}^{N}\mathbf{e}_{m}\right)=\mathbf{c}\circ_{M}\mathbint{1}=\mathbf{c}=\mathbint{0}.$$

Since $\mathrm{Ann}(\vec{\mathcal{Q}}_{i})=\{\mathbint{0}\}$, the tubal vector $\vec{\mathcal{Q}}_{i}$ is regular. Hence, $\{\vec{\mathcal{Q}}_{1},\dots,\vec{\mathcal{Q}}_{k}\}$ constitutes a set of $k$ regular, mutually orthogonal tubal vectors in $\mathbb{K}_{M}^{k\times 1}$, spanning a free submodule of rank $k$. As this submodule contains $k$ linearly independent regular vectors, it strictly spans $\mathbb{K}_{M}^{k}$ entirely, forming a free orthonormal basis. ∎

###### Theorem 4.3 (Tubal Gram-Schmidt orthogonalization).

Let $\mathscr{W}$ be a finitely generated projective submodule of $\mathbb{K}_{M}^{k\times 1}$ spanned by a finite set of tubal vectors $\mathscr{S}=\{\vec{\mathcal{X}}_{1},\vec{\mathcal{X}}_{2},\dots,\vec{\mathcal{X}}_{m}\}$. There exists a set of mutually orthogonal tubal vectors $\mathscr{Q}=\{\vec{\mathcal{Q}}_{1},\vec{\mathcal{Q}}_{2},\dots,\vec{\mathcal{Q}}_{m}\}$ that generates the same submodule $\mathscr{W}$, satisfying $\vec{\mathcal{Q}}_{i}^{\top}\star_{M}\vec{\mathcal{Q}}_{j}=\mathbint{0}$ for all $i\neq j$.

###### Proof.

For the base case, define $\vec{\mathcal{Q}}_{1}=\vec{\mathcal{X}}_{1}$. For the inductive step, assume we have constructed a set of mutually orthogonal tubal vectors $\{\vec{\mathcal{Q}}_{1},\dots,\vec{\mathcal{Q}}_{p}\}$ that spans the same submodule as $\{\vec{\mathcal{X}}_{1},\dots,\vec{\mathcal{X}}_{p}\}$. Define the orthogonal projection of a tubal vector $\vec{\mathcal{X}}$ onto a tubal vector $\vec{\mathcal{Q}}$ using the tubal Moore-Penrose pseudoinverse as,

$$\texttt{proj}_{\vec{\mathcal{Q}}}(\vec{\mathcal{X}})=\vec{\mathcal{Q}}\circ_{M}(\vec{\mathcal{Q}}^{\top}\star_{M}\vec{\mathcal{Q}})^{\dagger}\circ_{M}(\vec{\mathcal{Q}}^{\top}\star_{M}\vec{\mathcal{X}}).$$

Now, constructing the $(p+1)$th tubal vector as,

$$\vec{\mathcal{Q}}_{p+1}=\vec{\mathcal{X}}_{p+1}-\sum_{i=1}^{p}\texttt{proj}_{\vec{\mathcal{Q}}_{i}}(\vec{\mathcal{X}}_{p+1}).$$

Taking the tubal inner product of $\vec{\mathcal{Q}}_{p+1}$ with any previous tubal vector $\vec{\mathcal{Q}}_{j}$ where $1\leq j\leq p$ and utlizing inductive hypothesis $\vec{\mathcal{Q}}_{j}^{\top}\star_{M}\vec{\mathcal{Q}}_{i}=\mathbint{0}$ for $i\neq j$, we get,

$$\vec{\mathcal{Q}}_{j}^{\top}\star_{M}\vec{\mathcal{Q}}_{p+1}=\vec{\mathcal{Q}}_{j}^{\top}\star_{M}\vec{\mathcal{X}}_{p+1}-(\vec{\mathcal{Q}}_{j}^{\top}\star_{M}\vec{\mathcal{Q}}_{j})\circ_{M}(\vec{\mathcal{Q}}_{j}^{\top}\star_{M}\vec{\mathcal{Q}}_{j})^{\dagger}\circ_{M}(\vec{\mathcal{Q}}_{j}^{\top}\star_{M}\vec{\mathcal{X}}_{p+1}).$$

Assume the idempotent tubal scalar $\mathbf{e}_{j}=(\vec{\mathcal{Q}}_{j}^{\top}\star_{M}\vec{\mathcal{Q}}_{j})\circ_{M}(\vec{\mathcal{Q}}_{j}^{\top}\star_{M}\vec{\mathcal{Q}}_{j})^{\dagger}$. Hence, we get, $\mathbf{e}_{j}\circ_{M}(\vec{\mathcal{Q}}_{j}^{\top}\star_{M}\vec{\mathcal{X}}_{p+1})=\vec{\mathcal{Q}}_{j}^{\top}\star_{M}\vec{\mathcal{X}}_{p+1}$ as $\mathbf{e}_{j}$ supports $\vec{\mathcal{Q}}$. Now, after substitution, we get,

$$\vec{\mathcal{Q}}_{j}^{\top}\star_{M}\vec{\mathcal{Q}}_{p+1}=\vec{\mathcal{Q}}_{j}^{\top}\star_{M}\vec{\mathcal{X}}_{p+1}-\vec{\mathcal{Q}}_{j}^{\top}\star_{M}\vec{\mathcal{X}}_{p+1}=\mathbint{0}.$$

By mathematical induction, the set $\mathscr{Q}$ is mutually orthogonal. Furthermore, because each $\vec{\mathcal{Q}}_{i}$ is formed entirely by finite linear combinations of $\mathscr{S}$, the tubal span is preserved, that is, $\texttt{span}_{\mathbb{K}_{M}}(\mathscr{Q})=\texttt{span}_{\mathbb{K}_{M}}(\mathscr{S})=\mathscr{W}$. Also, normalizing each resulting tubal vector in $\mathscr{Q}$ results in orthonormal basis generated by,

$$\vec{\mathcal{U}}_{i}=\vec{\mathcal{Q}}_{i}\circ_{M}\Phi^{-1}\left(\left(\sqrt{\Phi(\vec{\mathcal{Q}}_{i}^{\top}\star_{M}\vec{\mathcal{Q}}_{i})}\right)^{\dagger}\right).$$

∎

###### Theorem 4.4 (Tensor-extended spectral theorem).

Let $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$ be a symmetric tensor, such that $\mathcal{A}^{\top}=\mathcal{A}$. There exists an orthogonal tensor $\mathcal{Q}\in\mathbb{K}_{M}^{k\times k}$ (satisfying $\mathcal{Q}^{\top}\star_{M}\mathcal{Q}=\mathcal{Q}\star_{M}\mathcal{Q}^{\top}=\mathcal{I}$) and a $f$-diagonal tensor $\mathcal{D}\in\mathbb{K}_{M}^{k\times k}$ such that,

$$\mathcal{A}=\mathcal{Q}\star_{M}\mathcal{D}\star_{M}\mathcal{Q}^{\top},$$

where, $\mathcal{D}^{[i,i]}$ is the $i$th principal tubal eigenvalue of $\mathcal{A}$, and the columns of $\mathcal{Q}$ form a free orthonormal basis of regular tubal eigenvectors.

###### Proof.

Let $p_{\mathcal{A}}(\lambda)=\mathfrak{D}(\lambda\star_{M}\mathcal{I}-\mathcal{A})$ be the tubal characteristic polynomial. Because $\mathcal{A}$ is symmetric, eigenvectors corresponding to distinct principal tubal eigenvalues $\lambda_{i}\neq\lambda_{j}$ satisfy $(\lambda_{i}-\lambda_{j})\circ_{M}(\vec{\mathcal{X}}_{i}^{\top}\star_{M}\vec{\mathcal{X}}_{j})=\mathbint{0}$ [17, Proposition 4.3]. Because $\mathbb{K}_{M}$ is a Von Neumann regular, assume the principal ideal generated by the difference of the eigenvalues can be represented by a unique idempotent $\mathbf{u}\in\mathbb{K}_{M}$, such that $\langle\lambda_{i}-\lambda_{j}\rangle=\langle\mathbf{u}\rangle$ due to which, $\mathrm{Ann}(\lambda_{i}-\lambda_{j})=\langle\mathbint{1}-\mathbf{u}\rangle$, and hence, $\vec{\mathcal{X}}_{i}^{\top}\star_{M}\vec{\mathcal{X}}_{j}\in\langle\mathbint{1}-\mathbf{u}\rangle$. Now, on the ideal $\langle\mathbf{u}\rangle$, the eigenvalues are strictly distinct, and the inner product is perfectly $\mathbint{0}$. On the ideal $\langle\mathbint{1}-\mathbf{u}\rangle$, the inner product may be non-zero, but on this specific ideal, the difference $(\lambda_{i}-\lambda_{j})$ is annihilated, meaning $\lambda_{i}=\lambda_{j}$. Consequently, if the inner product is non-zero, it only occurs in the sub-ideal where $\vec{\mathcal{X}}_{i}$ and $\vec{\mathcal{X}}_{j}$ share the exact same eigenvalue, meaning they belong to the same tubal eigensubmodule. Applying Theorem 4.3 to the basis tubal vectors spanning this shared eigensubmodule, which orthogonalizes the vectors on $\langle\mathbint{1}-\mathbf{u}\rangle$ without altering the orthogonality on $\langle\mathbf{u}\rangle$. Normalizing these orthogonalized eigenvectors such that $\vec{\mathcal{Q}}_{i}^{\top}\star_{M}\vec{\mathcal{Q}}_{i}=\mathbint{1}$ yields the columns of the orthogonal tensor $\mathcal{Q}$. The equivalence is given as, $\mathcal{A}\star_{M}\mathcal{Q}=\mathcal{Q}\star_{M}\mathcal{D}$. Now, because $\mathcal{Q}\star_{M}\mathcal{Q}^{\top}=\mathcal{I}$, right-multiplying by $\mathcal{Q}^{\top}$ yields, $\mathcal{A}=\mathcal{Q}\star_{M}\mathcal{D}\star_{M}\mathcal{Q}^{\top}$.

This means regular tubal eigenvectors corresponding to distinct principal tubal eigenvalues are orthogonal. Normalizing these orthogonal eigenvectors, $\vec{\mathcal{X}}^{\top}\star_{M}\vec{\mathcal{X}}=\mathbint{1}$, yields the columns of the orthogonal tensor $\mathcal{Q}$. The equivalence $\mathcal{A}\star_{M}\mathcal{Q}=\mathcal{Q}\star_{M}\Lambda$. Because $\mathcal{Q}\star_{M}\mathcal{Q}^{\top}=\mathcal{I}$, right-multiplying by $\mathcal{Q}^{\top}$ yields $\mathcal{A}=\mathcal{Q}\star_{M}\mathcal{D}\star_{M}\mathcal{Q}^{\top}$. ∎

###### Theorem 4.5 (Tensor-extended singular value decomposition).

For any tensor $\mathcal{A}\in\mathbb{K}_{M}^{m\times n}$, there exist orthogonal tensors $\mathcal{U}\in\mathbb{K}_{M}^{m\times m}$ and $\mathcal{V}\in\mathbb{K}_{M}^{n\times n}$, and an $f$-diagonal tensor $\mathcal{S}\in\mathbb{K}_{M}^{m\times n}$ such that,

$$\mathcal{A}=\mathcal{U}\star_{M}\mathcal{S}\star_{M}\mathcal{V}^{\top}=\sum_{i=1}^{\min\{m,n\}}\mathcal{U}^{[:,i]}\star_{M}\mathcal{S}^{[i,i]}\star_{M}\left(\mathcal{V}_{i}^{\top}\right)^{[i,:]},$$

where, $\mathcal{S}^{[i,i]}$ is the $i$th tubal singular values of $\mathcal{A}$, satisfying $\mathcal{S}^{[i,i]}\succeq\mathbint{0}$.

###### Proof.

Construct the symmetric tensor $\mathcal{A}^{\top}\star_{M}\mathcal{A}\in\mathbb{K}_{M}^{n\times n}$. By Theorem 4.4, there exists an orthogonal tensor $\mathcal{V}=[\vec{\mathcal{V}}_{1},\dots,\vec{\mathcal{V}}_{n}]\in\mathbb{K}_{M}^{n\times n}$ such that $\mathcal{V}^{\top}\star_{M}(\mathcal{A}^{\top}\star_{M}\mathcal{A})\star_{M}\mathcal{V}=\Lambda$, where $\Lambda$ is an $f$-diagonal tensor of principal tubal eigenvalues $\lambda_{i}\succeq\mathbint{0}$ such that, $\lambda_{1}\succeq\lambda_{2}\succeq\dots\succeq\lambda_{n}$. Now, define the $f$-diagonal singular value tensor $\mathcal{S}\in\mathbb{K}_{M}^{m\times n}$ where the diagonal elements are the tubal square roots, that is, $\sigma_{i}=\mathcal{S}^{[i,i]}=\Phi^{-1}(\Phi(\sqrt{\lambda_{i}}))$. Assume a tubal vector $\vec{\mathcal{X}}_{i}=\mathcal{A}\star_{M}\vec{\mathcal{V}}_{i}\in\mathbb{K}_{M}^{m\times 1}$, then we have,

$$\vec{\mathcal{X}}_{i}^{\top}\star_{M}\vec{\mathcal{X}}_{j}=\vec{\mathcal{V}}_{i}^{\top}\star_{M}(\mathcal{A}^{\top}\star_{M}\mathcal{A})\star_{M}\vec{\mathcal{V}}_{j}=\delta_{i,j}\circ_{M}\sigma_{i}^{2}.$$

Assume a unique idempotent for each singular value as $\mathbf{e}_{i}=\sigma_{i}\circ_{M}\sigma_{i}^{\dagger}$ and tubal vector $\vec{\mathcal{W}}_{i}=\sigma_{i}^{\dagger}\circ_{M}\vec{\mathcal{X}}_{i}$. As, $\vec{\mathcal{W}}_{i}^{\top}\star_{M}\vec{\mathcal{W}}_{j}=\delta_{i,j}\circ_{M}\mathbf{e}_{i}$ implies the tubal vectors are orthonormal on $\langle\mathbf{e}_{i}\rangle$. Because these vectors may contain zero-divisors, they do not strictly span the free module $\mathbb{K}_{M}^{m}$. To construct a complete globally regular orthonormal basis, form an augmented set $\mathscr{S}_{\mathrm{full}}$ using Definition 3.3, such that $\mathscr{S}_{\mathrm{full}}=\{\vec{\mathcal{W}}_{1},\dots,\vec{\mathcal{W}}_{n},\vec{\mathcal{I}}_{1},\dots,\vec{\mathcal{I}}_{m}\}$. Applying Theorem 4.3 to $\mathscr{S}_{\mathrm{full}}$ will sequentially accept the $\vec{\mathcal{W}}_{i}$ vectors on the local ideals, which guarantees the generation of a complete set of $m$ globally regular, mutually orthogonal unit tubal vectors $\{\vec{\mathcal{U}}_{1},\dots,\vec{\mathcal{U}}_{m}\}$. Using properties of Theorem 4.3, $\mathbf{e}_{i}\circ_{M}\vec{\mathcal{U}}_{i}=\vec{\mathcal{W}}_{i}$ which implies $\mathbf{e}_{i}\circ_{M}\vec{\mathcal{U}}_{i}=\sigma_{i}^{\dagger}\circ_{M}(\mathcal{A}\star_{M}\vec{\mathcal{V}}_{i})$. Hence, we get, $\sigma_{i}\circ_{M}\vec{\mathcal{U}}_{i}=\mathbf{e}_{i}\circ_{M}(\mathcal{A}\star_{M}\vec{\mathcal{V}}_{i})$. Crucially, on the complementary ideal $\langle\mathbint{1}-\mathbf{e}_{i}\rangle$, the singular value strictly evaluates to $\mathbint{0}$. Therefore, the relationship $\sigma_{i}\circ_{M}\vec{\mathcal{U}}_{i}=\mathcal{A}\star_{M}\vec{\mathcal{V}}_{i}$ holds as on that ideal. Thus, the relation holds unconditionally across all ideals of $\mathbb{K}_{M}$, that yeilds, $\mathcal{A}\star_{M}\vec{\mathcal{V}}_{i}=\sigma_{i}\circ_{M}\vec{\mathcal{U}}_{i}$. As $\mathcal{V}$ is a globally orthogonal tensor ($\mathcal{V}\star_{M}\mathcal{V}^{\top}=\mathcal{I}$), we get $\mathcal{A}=\mathcal{U}\star_{M}\mathcal{S}\star_{M}\mathcal{V}^{\top}$. ∎

Figure 4: Visualization of Tensor-extended SVD of tensor $\mathcal{A}$ according to Theorem 4.5.

###### Example 4.2.

To explicitly demonstrate Theorem 4.5 and Theorem 4.3, we compute the tubal SVD for the three tensor cases defined in Example 3.2.

1.  For the invertible singular values case, the singular values are $\hat{\sigma}_{1}=\hat{\sigma}_{2}=\hat{\sigma}_{3}=[1,1,1,1]^{\top}$, which implies $\sigma_{j}=\mathbint{1}$ for $j=1,2,3$. It is clear that here, $\mathcal{U}=\mathcal{S}=\mathcal{V}=\mathcal{I}$.

2.  For the zero singular value case, the singular values are $\hat{\sigma}_{1}=[\sqrt{3},\sqrt{3},\sqrt{3},\sqrt{3}]^{\top}$, $\hat{\sigma}_{2}=[1,1,1,1]^{\top}$ and $\hat{\sigma}_{3}=[0,0,0,0]^{\top}$, which implies $\sigma_{1}=[2\sqrt{3},0,0,0]^{\top}$, $\sigma_{2}=[2,0,0,0]^{\top}=\mathbint{1}$ and $\sigma_{3}=\mathbint{0}$. The right singular vectors map to $\hat{\mathcal{V}}[:,1,i]=[\frac{1}{\sqrt{6}},\frac{1}{\sqrt{6}},\frac{2}{\sqrt{6}}]^{\top}$, $\hat{\mathcal{V}}[:,2,i]=[\frac{-1}{\sqrt{2}},\frac{1}{\sqrt{2}},0]^{\top}$, $\hat{\mathcal{V}}[:,3,i]=[\frac{1}{\sqrt{3}},\frac{1}{\sqrt{3}},\frac{-1}{\sqrt{3}}]^{\top}$ for $i=1,2,3,4$. Constructing $\vec{\mathcal{W}}_{j}=\sigma_{j}^{\dagger}\circ_{M}(\mathcal{A}\star_{M}\vec{\mathcal{V}}_{j})$, we get, $\hat{\mathcal{W}}[:,1,i]=[\frac{1}{\sqrt{2}},\frac{1}{\sqrt{2}},0]^{\top},$ $\hat{\mathcal{W}}[:,2,i]=[\frac{-1}{\sqrt{2}},\frac{1}{\sqrt{2}},0]^{\top}$ for $i=1,2,3,4$. As $\sigma_{3}=\mathbint{0}$, $\vec{\mathcal{W}}_{3}$ collapses to $\vec{\mathcal{O}}$. Applying the Theorem 4.3 to project $\vec{\mathcal{I}}_{3}$ orthogonal to $\vec{\mathcal{W}}_{1}$ and $\vec{\mathcal{W}}_{2}$, we get $\hat{\mathcal{U}}[:,3,i]=[0,0,1]^{\top}$. Finally,

    $$\mathcal{U}[:,:,1]=\begin{bmatrix}\sqrt{2}&-\sqrt{2}&0\\ \sqrt{2}&\sqrt{2}&0\\ 0&0&2\end{bmatrix},~~\mathcal{S}[:,:,1]=\begin{bmatrix}2\sqrt{3}&0&0\\ 0&2&0\\ 0&0&0\end{bmatrix},~~\mathcal{V}[:,:,1]=\begin{bmatrix}\frac{2}{\sqrt{6}}&-\sqrt{2}&\frac{2}{\sqrt{3}}\\ \frac{2}{\sqrt{6}}&\sqrt{2}&\frac{2}{\sqrt{3}}\\ \frac{4}{\sqrt{6}}&0&\frac{-2}{\sqrt{3}}\end{bmatrix},$$

    $$\mathcal{U}^{[:,:,i]}=\mathcal{S}^{[:,:,i]}=\mathcal{V}^{[:,:,i]}=\begin{bmatrix}0&0&0\\ 0&0&0\\ 0&0&0\end{bmatrix},\quad\text{where, }i=2,3,4.$$

3.  For the zero-divisor singular value case, the singular values are $\hat{\sigma}_{1}=[1,\sqrt{3},\sqrt{3},\sqrt{3}]^{\top}$, $\hat{\sigma}_{2}=[1,1,1,1]^{\top}$ and $\hat{\sigma}_{3}=[1,0,0,0]^{\top}$, which implies $\sigma_{1}=[0.5(1+3\sqrt{3}),0.5(1-\sqrt{3}),0.5(1-\sqrt{3}),0.5(1-\sqrt{3})]^{\top}$, $\sigma_{2}=\mathbint{1}$ and $\sigma_{3}=[0.5,0.5,0.5,0.5]^{\top}$. The right singular vectors map to

    $$\hat{\mathcal{V}}[:,:,1]=\begin{bmatrix}1&0&0\\ 0&1&0\\ 0&0&1\end{bmatrix},~~\hat{\mathcal{V}}[:,:,2]=\hat{\mathcal{V}}[:,:,3]=\hat{\mathcal{V}}[:,:,4]=\begin{bmatrix}\frac{1}{\sqrt{6}}&\frac{-1}{\sqrt{2}}&\frac{1}{\sqrt{3}}\\ \frac{1}{\sqrt{6}}&\frac{1}{\sqrt{2}}&\frac{1}{\sqrt{3}}\\ \frac{2}{\sqrt{6}}&0&\frac{-1}{\sqrt{3}}\end{bmatrix}.$$

    Constructing $\vec{\mathcal{W}}_{j}=\sigma_{j}^{\dagger}\circ_{M}(\mathcal{A}\star_{M}\vec{\mathcal{V}}_{j})$, we get,

    $$\displaystyle\hat{\mathcal{W}}[:,1,i]=\begin{cases}[1,0,0]^{\top}&i=1,\\ [\frac{1}{\sqrt{2}},\frac{1}{\sqrt{2}},0]^{\top}&i=2,3,4.\end{cases}\quad\hat{\mathcal{W}}[:,2,i]=\begin{cases}[0,1,0]^{\top}&i=1,\\ [\frac{-1}{\sqrt{2}},\frac{1}{\sqrt{2}},0]^{\top}&i=2,3,4.\end{cases}$$

    As $\sigma_{3}$ is zero-divisor, $\vec{\mathcal{W}}_{3}$ collapses to $\vec{\mathcal{O}}$ on sub-ideals. Applying the Theorem 4.3 to project $\vec{\mathcal{I}}_{3}$ orthogonal to $\vec{\mathcal{W}}_{1}$ and $\vec{\mathcal{W}}_{2}$, we get $\hat{\mathcal{U}}[:,3,i]=[0,0,1]^{\top}$. Finally,

    $$\mathcal{U}[:,:,1]=\begin{bmatrix}\frac{1}{2}+\frac{3}{2\sqrt{2}}&-\frac{3}{2\sqrt{2}}&0\\ \frac{3}{2\sqrt{2}}&\frac{1}{2}+\frac{3}{2\sqrt{2}}&0\\ 0&0&2\end{bmatrix},~~\mathcal{U}^{[:,:,i]}=\begin{bmatrix}\frac{1}{2}-\frac{1}{2\sqrt{2}}&\frac{1}{2\sqrt{2}}&0\\ -\frac{1}{2\sqrt{2}}&\frac{1}{2}-\frac{1}{2\sqrt{2}}&0\\ 0&0&0\end{bmatrix},$$

    $$\mathcal{S}[:,:,1]=\begin{bmatrix}\frac{1}{2}+\frac{3\sqrt{3}}{2}&0&0\\ 0&2&0\\ 0&0&\frac{1}{2}\end{bmatrix},~~\mathcal{S}^{[:,:,i]}=\begin{bmatrix}\frac{1}{2}-\frac{\sqrt{3}}{2}&0&0\\ 0&0&0\\ 0&0&\frac{1}{2}\end{bmatrix},$$

    $$\mathcal{V}[:,:,1]=\begin{bmatrix}\frac{1}{2}+\frac{3}{2\sqrt{6}}&-\frac{3}{2\sqrt{2}}&\frac{3}{2\sqrt{3}}\\ \frac{3}{2\sqrt{6}}&\frac{1}{2}+\frac{3}{2\sqrt{2}}&\frac{3}{2\sqrt{3}}\\ \frac{3}{\sqrt{6}}&0&\frac{1}{2}-\frac{3}{2\sqrt{3}}\end{bmatrix},~~\mathcal{V}^{[:,:,i]}=\begin{bmatrix}\frac{1}{2}-\frac{1}{2\sqrt{6}}&\frac{1}{2\sqrt{2}}&-\frac{1}{2\sqrt{3}}\\ -\frac{1}{2\sqrt{6}}&\frac{1}{2}-\frac{1}{2\sqrt{2}}&-\frac{1}{2\sqrt{3}}\\ -\frac{1}{\sqrt{6}}&0&\frac{1}{2}+\frac{1}{2\sqrt{3}}\end{bmatrix},$$

    for $i=2,3,4$.

###### Theorem 4.6 (Tubal Rayleigh Quotient).

Let $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$ be a symmetric tensor. The $i$th principal tubal eigenvalue $\lambda_{i}$, such that $\lambda_{1}\succeq\lambda_{2}\succeq\dots\succeq\lambda_{k}$, can be characterized by the tubal Rayleigh quotient,

$$\lambda_{i}(\mathcal{A})=\max_{\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{W})=i\ast\mathbint{1}}\min_{\begin{subarray}{c}\vec{\mathcal{X}}\in\mathscr{W}\\ \mathrm{Ann}(\vec{\mathcal{X}})=\{\mathbint{0}\}\\ \|\vec{\mathcal{X}}\|_{2}=\mathbint{1}\end{subarray}}(\vec{\mathcal{X}}^{\top}\star_{M}\vec{\mathcal{X}})^{\dagger}\circ_{M}(\vec{\mathcal{X}}^{\top}\star_{M}\mathcal{A}\star_{M}\vec{\mathcal{X}})$$

where $\mathscr{W}$ is a finitely generated projective submodule of $\mathbb{K}_{M}^{k\times 1}$.

###### Proof.

By Theorem 4.4 and Lemma 4.2, there exists an orthogonal tensor $\mathcal{Q}=[\vec{\mathcal{Q}}_{1},\dots,\vec{\mathcal{Q}}_{k}]$ spanning $\mathbb{K}_{M}^{k}$ such that $\mathcal{A}\star_{M}\vec{\mathcal{Q}}_{j}=\lambda_{j}\circ_{M}\vec{\mathcal{Q}}_{j}$. Any regular tubal vector $\vec{\mathcal{X}}\in\mathbb{K}_{M}^{k\times 1}$ can be expressed as, $\vec{\mathcal{X}}=\sum_{j=1}^{k}\mathbf{c}_{j}\circ_{M}\vec{\mathcal{Q}}_{j}$, where $\mathbf{c}_{j}\in\mathbb{K}_{M}$. Because $\vec{\mathcal{X}}$ is a regular vector, that is, $\mathrm{Ann}(\vec{\mathcal{X}})=\{\mathbint{0}\}$, its squared tubal norm $\mathbf{n_{x}}=\vec{\mathcal{X}}^{\top}\star_{M}\vec{\mathcal{X}}=\sum_{j=1}^{k}\mathbf{c}_{j}^{2}$ is strictly invertible in $\mathbb{K}_{M}$. Also note that its tubal Moore-Penrose pseudoinverse coincides with its exact inverse, $\mathbf{n_{x}}^{\dagger}=\mathbf{n_{x}}^{-1}$. Hence, the tubal Rayleigh quotient $R(\vec{\mathcal{X}})$ evaluates to,

$$R(\vec{\mathcal{X}})=\mathbf{n_{x}}^{-1}\circ_{M}\left(\sum_{j=1}^{k}\lambda_{j}\circ_{M}\mathbf{c}_{j}^{2}\right)$$

Let $\mathscr{W}_{i}=\texttt{span}_{\mathbb{K}_{M}}\{\vec{\mathcal{Q}}_{1},\dots,\vec{\mathcal{Q}}_{i}\}$ be an $i$-dimensional submodule. For any regular vector $\vec{\mathcal{X}}\in\mathscr{W}_{i}$, the coefficients $\mathbf{c}_{j}=\mathbint{0}$ for $j>i$. As $\lambda_{j}\succeq\lambda_{i}$ for all $j\leq i$, it follows that, $\sum_{j=1}^{i}\lambda_{j}\circ_{M}\mathbf{c}_{j}^{2}\succeq\lambda_{i}\circ_{M}\sum_{j=1}^{i}\mathbf{c}_{j}^{2}$. Now, multiplying both sides by $\mathbf{n_{x}}^{-1}$, we get,

$$R(\vec{\mathcal{X}})\succeq\lambda_{i}\circ_{M}\mathbf{n_{x}}\circ_{M}\mathbf{n_{x}}^{-1}=\lambda_{i}$$

Now, let $\mathscr{V}$ be any arbitrary $i$-dimensional submodule, and let $\mathscr{U}=\texttt{span}_{\mathbb{K}_{M}}\{\vec{\mathcal{Q}}_{i},\dots,\vec{\mathcal{Q}}_{k}\}$ be a submodule. Using Theorem 3.3, we get, $\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{V}\cap\mathscr{U})\succeq i+(k-i+1)-k=\mathbint{1}$. Now, because the tubal dimension of the intersection is at least $\mathbint{1}$, there exists at least one globally regular tubal vector $\vec{\mathcal{Y}}\in\mathscr{V}\cap\mathscr{U}$ such that $\mathrm{Ann}(\vec{\mathcal{Y}})=\{\mathbint{0}\}$. As $\vec{\mathcal{Y}}\in\mathscr{U}$, its coefficients $\mathbf{c}_{j}=\mathbint{0}$ for $j<i$. Hence, evaluating the Rayleigh quotient, we get,

$$R(\vec{\mathcal{Y}})=\mathbf{n_{x}}^{-1}\circ_{M}\left(\sum_{j=i}^{k}\lambda_{j}\circ_{M}\mathbf{c}_{j}^{2}\right)\preceq\lambda_{i}\circ_{M}\mathbf{n_{x}}^{-1}\circ_{M}\left(\sum_{j=i}^{k}\mathbf{c}_{j}^{2}\right)=\lambda_{i}$$

Now, using Equation 4 and Equation 5, we get,

$$\lambda_{i}(\mathcal{A})=\max_{\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{W})=i\ast\mathbint{1}}\min_{\begin{subarray}{c}\vec{\mathcal{X}}\in\mathscr{W}\\ \mathrm{Ann}(\vec{\mathcal{X}})=\{\mathbint{0}\}\\ \|\vec{\mathcal{X}}\|_{2}=\mathbint{1}\end{subarray}}(\vec{\mathcal{X}}^{\top}\star_{M}\vec{\mathcal{X}})^{\dagger}\circ_{M}(\vec{\mathcal{X}}^{\top}\star_{M}\mathcal{A}\star_{M}\vec{\mathcal{X}})$$

∎

###### Lemma 4.3 (Tubal Min-Max Theorem).

Let $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$. The $i$th tubal singular value $\sigma_{i}(\mathcal{A})$ admits,

$$\sigma_{i}(\mathcal{A})=\max_{\begin{subarray}{c}\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{W})=i\ast\mathbint{1}\end{subarray}}\min_{\begin{subarray}{c}\vec{\mathcal{X}}\in\mathscr{W}\\ \|\vec{\mathcal{X}}\|_{2}=\mathbint{1}\\ \mathrm{Ann}(\vec{\mathcal{X}})=\{\mathbint{0}\}\end{subarray}}\|\mathcal{A}\star_{M}\vec{\mathcal{X}}\|_{2},$$

and similarly,

$$\sigma_{i}(\mathcal{A})=\min_{\begin{subarray}{c}\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{Y})=(k-i+1)\ast\mathbint{1}\end{subarray}}\max_{\begin{subarray}{c}\vec{\mathcal{X}}\in\mathscr{Y}\\ \|\vec{\mathcal{X}}\|_{2}=\mathbint{1}\\ \mathrm{Ann}(\vec{\mathcal{X}})=\{\mathbint{0}\}\end{subarray}}\|\mathcal{A}\star_{M}\vec{\mathcal{X}}\|_{2},$$

where $\mathscr{W}$ and $\mathscr{Y}$ are finitely generated projective submodules of $\mathbb{K}_{M}^{k}$.

###### Proof.

Constructing the self-adjoint positive semidefinite tensor $\mathcal{H}=\mathcal{A}^{\top}\star_{M}\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$. By Theorem 4.4, $\mathcal{H}$ possesses eigenvalues $\lambda_{i}(\mathcal{H})=\sigma_{i}^{2}(\mathcal{A})$ and an orthonormal basis of regular tubal eigenvectors $\{\vec{\mathcal{V}}_{1},\dots,\vec{\mathcal{V}}_{k}\}$. For any regular unit vector $\vec{\mathcal{X}}\in\mathbb{K}_{M}^{k}$ satisfying $\|\vec{\mathcal{X}}\|_{2}=\mathbint{1}$ and $\mathrm{Ann}(\vec{\mathcal{X}})=\{\mathbint{0}\}$, the tubal Rayleigh quotient evaluates to $R_{\mathcal{H}}(\vec{\mathcal{X}})=\vec{\mathcal{X}}^{\top}\star_{M}\mathcal{H}\star_{M}\vec{\mathcal{X}}=(\mathcal{A}\star_{M}\vec{\mathcal{X}})^{\top}\star_{M}(\mathcal{A}\star_{M}\vec{\mathcal{X}})=\|\mathcal{A}\star_{M}\vec{\mathcal{X}}\|_{2}^{2}$. Applying Theorem 4.6 to $\mathcal{H}$, we get,

$$\lambda_{i}(\mathcal{H})=\max_{\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{W})=i\ast\mathbint{1}}\min_{\begin{subarray}{c}\vec{\mathcal{X}}\in\mathscr{W}\\ \|\vec{\mathcal{X}}\|_{2}=\mathbint{1}\\ \mathrm{Ann}(\vec{\mathcal{X}})=\{\mathbint{0}\}\end{subarray}}R_{\mathcal{H}}(\vec{\mathcal{X}}).$$

As $\mathbb{K}_{M}$ is Von Neumann regular and $\sigma_{i}(\mathcal{A})\succeq\mathbint{0}$, taking the unique positive tubal square root across both sides yields Equation 7.

Now, define the submodule $\mathscr{W}_{i}^{\perp}=\mathrm{span}_{\mathbb{K}_{M}}\{\vec{\mathcal{V}}_{i},\dots,\vec{\mathcal{V}}_{k}\}$ with $\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{W}_{i}^{\perp})=(k-i+1)\ast\mathbint{1}$. Any regular unit vector $\vec{\mathcal{Y}}\in\mathscr{W}_{i}^{\perp}$ satisfies $\vec{\mathcal{Y}}=\sum_{j=i}^{k}\mathbf{c}_{j}\circ_{M}\vec{\mathcal{V}}_{j}$ with $\sum_{j=i}^{k}\mathbf{c}_{j}^{2}=\mathbint{1}$. Since $\sigma_{i}\succeq\sigma_{j}$ for all $j\geq i$, we get,

$$\|\mathcal{A}\star_{M}\vec{\mathcal{Y}}\|_{2}^{2}=\sum_{j=i}^{k}\sigma_{j}^{2}\circ_{M}\mathbf{c}_{j}^{2}\preceq\sigma_{i}^{2}\circ_{M}\sum_{j=i}^{k}\mathbf{c}_{j}^{2}=\sigma_{i}^{2},$$

implying $\max_{\vec{\mathcal{Y}}\in\mathscr{W}_{i}^{\perp}}\|\mathcal{A}\star_{M}\vec{\mathcal{Y}}\|_{2}=\sigma_{i}(\mathcal{A})$. Now let $\mathscr{Y}\subseteq\mathbb{K}_{M}^{k}$ be an arbitrary projective submodule of dimension $(k-i+1)\ast\mathbint{1}$, and define $\mathscr{U}_{i}=\mathrm{span}_{\mathbb{K}_{M}}\{\vec{\mathcal{V}}_{1},\dots,\vec{\mathcal{V}}_{i}\}$. Now, using Theorem 3.3, we get $\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{Y}\cap\mathscr{U}_{i})\succeq\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{Y})+\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{U}_{i})-k\ast\mathbint{1}=\mathbint{1}$. That is, there exists at least one regular unit vector $\vec{\mathcal{Z}}\in\mathscr{Y}\cap\mathscr{U}_{i}$. Since $\vec{\mathcal{Z}}\in\mathscr{U}_{i}$, $\|\mathcal{A}\star_{M}\vec{\mathcal{Z}}\|_{2}\succeq\sigma_{i}(\mathcal{A})$. Because $\vec{\mathcal{Z}}\in\mathscr{Y}$, $\max_{\vec{\mathcal{X}}\in\mathscr{Y}}\|\mathcal{A}\star_{M}\vec{\mathcal{X}}\|_{2}\succeq\|\mathcal{A}\star_{M}\vec{\mathcal{Z}}\|_{2}\succeq\sigma_{i}(\mathcal{A})$. Taking the minimum over all such submodules $\mathscr{Y}$ establishes Equation 8. ∎

###### Theorem 4.7 (Tubal Weyl’s Inequality).

For any tensors $\mathcal{A},\mathcal{B}\in\mathbb{K}_{M}^{k\times k}$ and any index $i\in\{1,\dots,k\}$, we have,

$$|\sigma_{i}(\mathcal{A}+\mathcal{B})-\sigma_{i}(\mathcal{A})|\preceq\|\mathcal{B}\|_{2}.$$

###### Proof.

Let $\mathscr{W}_{i}=\mathrm{span}_{\mathbb{K}_{M}}\{\vec{\mathcal{V}}_{1},\dots,\vec{\mathcal{V}}_{i}\}$ denote an $i$-dimensional submodule of right singular vectors of $\mathcal{A}$. For any projective submodule $\mathscr{Y}$ of dimension $(k-i+1)\ast\mathbint{1}$, Lemma 4.3 ensures that $\mathrm{Dim}_{\mathbb{K}_{M}}(\mathscr{W}_{i}\cap\mathscr{Y})\succeq\mathbint{1}$. Let $\vec{\mathcal{X}}_{0}\in\mathscr{W}_{i}\cap\mathscr{Y}$ be a regular unit tubal vector. Applying the tubal triangle inequality, we get,

$$\|(\mathcal{A}+\mathcal{B})\star_{M}\vec{\mathcal{X}}_{0}\|_{2}\preceq\|\mathcal{A}\star_{M}\vec{\mathcal{X}}_{0}\|_{2}+\|\mathcal{B}\star_{M}\vec{\mathcal{X}}_{0}\|_{2}\preceq\sigma_{i}(\mathcal{A})+\|\mathcal{B}\|_{2}.$$

Taking the maximum over $\vec{\mathcal{X}}\in\mathscr{Y}$ followed by the minimum over all projective submodules $\mathscr{Y}$ of dimension $(k-i+1)\ast\mathbint{1}$, Lemma 4.3 yields,

$$\sigma_{i}(\mathcal{A}+\mathcal{B})\preceq\sigma_{i}(\mathcal{A})+\|\mathcal{B}\|_{2}.$$

Replacing $\mathcal{A}+\mathcal{B}$ by $\mathcal{A}$ and $\mathcal{A}$ by $(\mathcal{A}+\mathcal{B})-\mathcal{B}$ gives,

$$\sigma_{i}(\mathcal{A})\preceq\sigma_{i}(\mathcal{A}+\mathcal{B})+\|-\mathcal{B}\|_{2}=\sigma_{i}(\mathcal{A}+\mathcal{B})+\|\mathcal{B}\|_{2}.$$

Combining Equation 11 and Equation 12, we get, $-\|\mathcal{B}\|_{2}\preceq\sigma_{i}(\mathcal{A}+\mathcal{B})-\sigma_{i}(\mathcal{A})\preceq\|\mathcal{B}\|_{2}$, which implies $|\sigma_{i}(\mathcal{A}+\mathcal{B})-\sigma_{i}(\mathcal{A})|\preceq\|\mathcal{B}\|_{2}$. ∎

###### Definition 4.5 (Tubal Inner Product).

Let $\mathcal{A},\mathcal{B}\in\mathbb{K}_{M}^{m\times n}$. The tubal inner product, denoted $\langle\mathcal{A},\mathcal{B}\rangle_{\mathbb{K}_{M}}\in\mathbb{K}_{M}$, is defined as,

$$\langle\mathcal{A},\mathcal{B}\rangle_{\mathbb{K}_{M}}=\texttt{t-Tr}(\mathcal{A}^{\top}\star_{M}\mathcal{B})=\sum_{i=1}^{n}(\mathcal{A}^{\top}\star_{M}\mathcal{B})^{[i,i]}.$$

###### Definition 4.6 (Tubal Norms).

For a tensor $\mathcal{A}\in\mathbb{K}_{M}^{m\times n}$, the tubal norms are tubal scalars in $\mathbb{K}_{M}$ satisfying positive semi-definiteness ($\|\mathcal{A}\|\succeq\mathbint{0}$),

1.  Tubal Frobenius Norm: $\|\mathcal{A}\|_{F}=\sqrt{\langle\mathcal{A},\mathcal{A}\rangle_{\mathbb{K}_{M}}}$, where the square root is the unique positive tubal square root.

2.  Tubal Spectral Norm: $\|\mathcal{A}\|_{2}=\sigma_{1}(\mathcal{A})$, where $\sigma_{1}$ is the largest principal tubal singular value defined in Theorem 4.5.

###### Remark 4.2 (Real-Valued Global Norms).

For practical uses, we map the tubal norms to standard real-valued norms using the supremum over the transformed ideals via the linear mapping $\Phi:\mathbb{K}_{M}\to\mathbb{R}^{N}$,

$$\|\mathcal{A}\|_{\mathbb{R},2}=\max(\Phi(\|\mathcal{A}\|_{2})),\quad\text{and}\quad\|\mathcal{A}\|_{\mathbb{R},F}=\sqrt{\Phi(\|\mathcal{A}\|_{F})_{j}^{2}}.$$

These definitions and inequalities are required for further perturbation analysis of the tubal tensor algebra, including perturbation bounds for the Moore-Penrose inverse computations, done in Section 5.

### 4.2 Gershgorin Hypersphere Theorem

One of the important results in matrix theory with field elements is the Gershgorin theorem [7], which bounds the eigenvalues and hence the energy of the system. However, there is no such result present in tubal tensor algebra. Hence, we propose the Gershgorin hypersphere theorem for tubal tensor algebra for bounding the tubal eigenvalues.

###### Definition 4.7 (Strict tubal diagonal dominance).

A tensor $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$ is strictly tubally diagonally dominant if, for every row $i$,

$$|\mathcal{A}^{[i,i]}|\succ\sum_{j\neq i}|\mathcal{A}^{[i,j]}|,$$

where $|\cdot|$ is the tubal absolute value mapping satisfying positive definiteness, multiplicativity, and the triangle inequality.

###### Theorem 4.8 (Gershgorin hypersphere theorem).

Every valid tubal eigenvalue $\lambda\in\mathbb{K}_{M}$ of the tensor $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$ resides within a composite Gershgorin hypersphere. Specifically, there exists a complete set of mutually orthogonal idempotents $\{\mathbf{u}_{1},\dots,\mathbf{u}_{k}\}\subset\mathbb{K}_{M}$ such that,

$$\sum_{i=1}^{k}\mathbf{u}_{i}\circ_{M}|\lambda-\mathcal{A}^{[i,i]}|\preceq\sum_{i=1}^{k}\mathbf{u}_{i}\circ_{M}\mathbf{r}_{i},$$

where $\mathbf{r}_{i}=\sum_{j\neq i}|\mathcal{A}^{[i,j]}|$ is the tubal radius of the $i$th row. Consequently, every tubal eigenvalue $\lambda$ satisfies the global absolute bound, $|\lambda|\preceq\mathbf{r}_{max}$, where $\mathbf{r}_{max}=\sum_{i=1}^{k}\mathbf{v}_{i}\circ_{M}(\mathbf{r}_{i}+|\mathcal{A}^{[i,i]}|)$, constructed using a set of complete mutually orthogonal idempotents $\{\mathbf{v}_{1},\dots,\mathbf{v}_{k}\}\subset\mathbb{K}_{M}$ such that $\mathbf{v}_{m}\circ_{M}(\mathbf{r}_{m}+|\mathcal{A}^{[m,m]}|)\succeq\mathbf{v}_{m}\circ_{M}(\mathbf{r}_{j}+|\mathcal{A}^{[j,j]}|)$ for all $j=1,2,\dots,k$.

###### Proof.

Let $\lambda\in\mathbb{K}_{M}$ be a valid tubal eigenvalue of $\mathcal{A}$, meaning there exists a regular tubal eigenvector $\vec{\mathcal{X}}\in\mathbb{K}_{M}^{k\times 1}$, such that $\sum_{j=1}^{k}\mathcal{A}^{[i,j]}\circ_{M}\vec{\mathcal{X}}^{[j]}=\lambda\circ_{M}\vec{\mathcal{X}}^{[i]}$, for all $i\in\{1,\dots,k\}$. Now, rearranging the terms, taking the tubal absolute value, and applying the tubal triangle inequality gives

$$|\lambda-\mathcal{A}^{[i,i]}|\circ_{M}|\vec{\mathcal{X}}^{[i]}|\preceq\sum_{j\neq i}|\mathcal{A}^{[i,j]}|\circ_{M}|\vec{\mathcal{X}}^{[j]}|.$$

Now, define the local infinity norm $\mathbf{n}_{\infty}=\max_{j}|\vec{\mathcal{X}}^{[j]}|\in\mathbb{K}_{M}$. $\mathbf{n}_{\infty}$ may or may not occur at a $j$, instead, there exists a set of mutually orthogonal idempotents $\{\mathbf{u}_{1},\dots,\mathbf{u}_{k}\}$ partitioning the ring ($\sum_{i=1}^{k}\mathbf{u}_{i}=\mathbint{1}$) such that the maximum is realized locally on each ideal, that is, $\mathbf{u}_{i}\circ_{M}\mathbf{n}_{\infty}=\mathbf{u}_{i}\circ_{M}|\vec{\mathcal{X}}^{[i]}|$. As $\vec{\mathcal{X}}$ is a regular tubal vector, $\mathrm{Ann}(\mathbf{n}_{\infty})=\{\mathbint{0}\}$, that is, $\mathbf{n}_{\infty}$ is strictly invertible. Multiplying Equation 13 by the idempotent $\mathbf{u}_{i}$, we have, $\mathbf{u}_{i}\circ_{M}|\lambda-\mathcal{A}^{[i,i]}|\circ_{M}\mathbf{n}_{\infty}\preceq\mathbf{u}_{i}\circ_{M}\sum_{j\neq i}|\mathcal{A}^{[i,j]}|\circ_{M}\mathbf{n}_{\infty}$. Substituting the $\mathbf{r}_{i}$ and multiplying both sides by $\mathbf{n}_{\infty}^{-1}$, we get,

$$\mathbf{u}_{i}\circ_{M}|\lambda-\mathcal{A}^{[i,i]}|\preceq\mathbf{u}_{i}\circ_{M}\mathbf{r}_{i}.$$

Summing Equation 14 over all indices $i$ from $1$ to $k$ proves the composite hypersphere bound,

$$\sum_{i=1}^{k}\mathbf{u}_{i}\circ_{M}|\lambda-\mathcal{A}^{[i,i]}|\preceq\sum_{i=1}^{k}\mathbf{u}_{i}\circ_{M}\mathbf{r}_{i}.$$

Now, by adding and subtracting $\mathcal{A}^{[i,i]}$ to $|\lambda|$ and applying the triangle inequality, we have $|\lambda|\preceq|\lambda-\mathcal{A}^{[i,i]}|+|\mathcal{A}^{[i,i]}|$. Multiplying by $\mathbf{u}_{i}$ and substituting Equation 14, we get, $\mathbf{u}_{i}\circ_{M}|\lambda|\preceq\mathbf{u}_{i}\circ_{M}(\mathbf{r}_{i}+|\mathcal{A}^{[i,i]}|)$. By the definition, $\mathbf{r}_{i}+|\mathcal{A}^{[i,i]}|\preceq\mathbf{r}_{max}$, holds for all $i$ across all ideals. Hence, we have, $\mathbf{u}_{i}\circ_{M}|\lambda|\preceq\mathbf{u}_{i}\circ_{M}\mathbf{r}_{max}$. Now, summing across all $k$ idempotents gives $(\sum_{i=1}^{k}\mathbf{u}_{i})\circ_{M}|\lambda|\preceq(\sum_{i=1}^{k}\mathbf{u}_{i})\circ_{M}\mathbf{r}_{max}$, which simplifies to $|\lambda|\preceq\mathbf{r}_{max}$. ∎

###### Example 4.3.

To demonstrate Theorem 4.8, we calculate the hypersphere bounds for three different tensor cases.

1.  Assuming tensor $\mathcal{A}_{2}\in\mathbb{R}^{3\times 3\times 2}$, that is, $N=2$ with the real transformation matrix $M=\frac{1}{\sqrt{2}}\left[\begin{smallmatrix}1&1\\ 1&-1\end{smallmatrix}\right]$,

    $$\mathcal{A}_{2}[:,:,1]=\frac{1}{\sqrt{2}}\begin{bmatrix}7&1&0\\ 1&12&1\\ 0&1&2\end{bmatrix},\quad\mathcal{A}_{2}[:,:,2]=\frac{1}{\sqrt{2}}\begin{bmatrix}3&1&0\\ 1&-4&1\\ 0&1&4\end{bmatrix}.$$

    Applying the transformation $\hat{\mathcal{A}}=\mathfrak{M}(\mathcal{A}_{2})$,

    $$\hat{\mathcal{A}}_{2}[:,:,1]=\begin{bmatrix}5&1&0\\ 1&4&1\\ 0&1&3\end{bmatrix},\quad\hat{\mathcal{A}}_{2}[:,:,2]=\begin{bmatrix}2&0&0\\ 0&8&0\\ 0&0&-1\end{bmatrix}.$$

    In the transform domain, we have $|\hat{\mathcal{A}}_{2}^{[1,1]}|+\hat{\mathbf{r}}_{1}=[6,2]^{\top}$, $|\hat{\mathcal{A}}_{2}^{[2,2]}|+\hat{\mathbf{r}}_{2}=[6,8]^{\top}$ and $|\hat{\mathcal{A}}_{2}^{[3,3]}|+\hat{\mathbf{r}}_{3}=[4,1]^{\top}$. Now, computing $\hat{\mathbf{r}}_{max}$, across the natural fundamental independent ideals, $\hat{\mathbf{r}}_{max}=[\max(6,6,4),\max(2,8,1)]^{\top}=[6,8]^{\top}$. Hence, $\mathbf{r}_{max}=M[6,8]^{\top}$, which effectively encloses the tubal eigenvalues. Now, here we have $3^{2}=9$ possible eigenvalues. However, all of them follow, $|\lambda|\preceq\mathbf{r}_{max}$. The eigenvalues evaluated in the transform domain are $\hat{\Lambda}_{1}=\{4,4+\sqrt{3},4-\sqrt{3}\}$ and $\hat{\Lambda}_{2}=\{2,8,-1\}$. And the $\lambda$ is formed as, $\lambda=M[\hat{\Lambda}_{1},\hat{\Lambda}_{2}]^{T}$. The same is represented in Figure 5(a).

2.  Assuming tensor $\mathcal{A}_{3}\in\mathbb{R}^{3\times 3\times 3}$, that is, $N=3$ with the real transformation matrix $M=I_{3}$,

    $$\hat{\mathcal{A}}_{3}[:,:,1]=\begin{bmatrix}10&2&1\\ 1&8&1\\ 1&1&6\end{bmatrix},\quad\hat{\mathcal{A}}_{3}[:,:,2]=\begin{bmatrix}1&0.5&0\\ 0.5&1&0\\ 0&0&1\end{bmatrix},\quad\hat{\mathcal{A}}_{3}[:,:,3]=I_{3}.$$

    In the transform domain, we have $|\hat{\mathcal{A}}_{3}^{[1,1]}|+\hat{\mathbf{r}}_{1}=[13,1.5,1]^{\top}$, $|\hat{\mathcal{A}}_{3}^{[2,2]}|+\hat{\mathbf{r}}_{2}=[10,1.5,1]^{\top}$ and $|\hat{\mathcal{A}}_{3}^{[3,3]}|+\hat{\mathbf{r}}_{3}=[8,1,1]^{\top}$. Now, computing $\hat{\mathbf{r}}_{max}$, across the natural fundamental independent ideals, $\hat{\mathbf{r}}_{max}=[13,1.5,1]^{\top}$. Hence, $\mathbf{r}_{max}=[13,1.5,1]^{\top}$, which effectively encloses the tubal eigenvalues. Now, here we have $3^{3}=27$ possible eigenvalues. However, all of them follow, $|\lambda|\preceq\mathbf{r}_{max}$. The eigenvalues evaluated in the transform domain are $\hat{\Lambda}_{1}=\{11.454,7.551,4.995\}$, $\hat{\Lambda}_{2}=\{1.5,1,0.5\}$, and $\hat{\Lambda}_{3}=\{1,1,1\}$. And the $\lambda$ is formed as, $\lambda=[\hat{\Lambda}_{1},\hat{\Lambda}_{2},\hat{\Lambda}_{3}]^{T}$. The same is represented in Figure 5(b).

3.  Assuming tensor $\mathcal{A}_{4}\in\mathbb{R}^{3\times 3\times 4}$, that is, $N=4$ with the real transformation matrix $M$ same as Example 3.1,

    $$\mathcal{A}_{4}[:,:,1]=\begin{bmatrix}6&1.5&0\\ 0.5&0&0\\ 0&1&5.5\end{bmatrix},~\mathcal{A}_{4}[:,:,2]=\begin{bmatrix}4&0.5&0\\ 0.5&-5&0\\ 0&0&-3.5\end{bmatrix},~$$

    $$\mathcal{A}_{4}[:,:,3]=\begin{bmatrix}8&0.5&0\\ 0.5&-1&0\\ 0&0&0.5\end{bmatrix},~\mathcal{A}_{4}[:,:,4]=\begin{bmatrix}2&1.5&0\\ 0.5&-4&0\\ 0&1&1.5\end{bmatrix}.$$

    Applying the transformation $\hat{\mathcal{A}}=\mathfrak{M}(\mathcal{A}_{4})$,

    $$\hat{\mathcal{A}}_{4}[:,:,1]=\begin{bmatrix}10&2&0\\ 1&-5&0\\ 0&1&2\end{bmatrix},~\hat{\mathcal{A}}_{4}[:,:,2]=\begin{bmatrix}4&0&0\\ 0&4&0\\ 0&0&4\end{bmatrix},~$$

    $$\hat{\mathcal{A}}_{4}[:,:,3]=\begin{bmatrix}0&0&0\\ 0&0&0\\ 0&0&0\end{bmatrix},~\hat{\mathcal{A}}_{4}[:,:,4]=\begin{bmatrix}-2&1&0\\ 0&1&0\\ 0&1&5\end{bmatrix}.$$

    In the transform domain, we have $|\hat{\mathcal{A}}_{4}^{[1,1]}|+\hat{\mathbf{r}}_{1}=[12,4,0,3]^{\top}$, $|\hat{\mathcal{A}}_{4}^{[2,2]}|+\hat{\mathbf{r}}_{2}=[6,4,0,1]^{\top}$ and $|\hat{\mathcal{A}}_{4}^{[3,3]}|+\hat{\mathbf{r}}_{3}=[3,4,0,6]^{\top}$. Now, computing $\hat{\mathbf{r}}_{max}$, across the natural fundamental independent ideals, $\hat{\mathbf{r}}_{max}=[12,4,0,6]^{\top}$. Hence, $\mathbf{r}_{max}=M[12,4,0,6]^{\top}$, which effectively encloses the tubal eigenvalues. Now, here we have $3^{4}=81$ possible eigenvalues. However, all of them follow, $|\lambda|\preceq\mathbf{r}_{max}$. The eigenvalues evaluated in the transform domain are $\hat{\Lambda}_{1}=\{10.13,-5.13,2\}$, $\hat{\Lambda}_{2}=\{4,4,4\}$, $\hat{\Lambda}_{3}=\{0,0,0\}$, and $\hat{\Lambda}_{4}=\{-2,1,5\}$. And the $\lambda$ is formed as, $\lambda=[\hat{\Lambda}_{1},\hat{\Lambda}_{2},\hat{\Lambda}_{3},\hat{\Lambda}_{4}]^{T}$. The same is represented in Figure 5(c).

(a)

(b)

(c)

Figure 5: Visual Analysis of Theorem 4.8 on $\Phi$-space using Example 4.3.

## 5 Numerical Illustrations in Tensor Computations

To demonstrate the empirical utility of the proposed tubal algebra, we apply our theoretical results to two fundamental computational scenarios. To ensure statistical robustness, all numerical experiments are averaged over $10$ seeds from $42$ to $51$. We utilize the discrete cosine transform (DCT) matrix for all the experiments, which is generally known as the $c$-product [17], a variant of the $M$-product. Experiments are performed using an Intel Core $i9$-$12900$K CPU, $32$GB RAM, and $16$ cores with an NVIDIA GeForce GTX $1660$ SUPER GPU with $6$GB of GDDR$6$ memory. The code is written and executed in Python $3.11.0$. The plots are generated using MATLAB R2025a.

### 5.1 Numerical Illustrations in Tensor Optimization

Gradient descent is one of the classical and most important algorithms in computational mathematics. However, even with so many advancements, choosing an optimal learning rate $\eta$ is an open area in tensor computations due to the existence of tubal tensor algebra. Considering the unconstrained tensor least-squares optimization problem as follows,

$$\min_{\mathcal{X}}f(\mathcal{X})=\frac{1}{2}\|\mathcal{A}\star_{M}\mathcal{X}-\mathcal{B}\|_{F}^{2},$$

where $\mathcal{A}\in\mathbb{K}_{M}^{m\times k}$, $\mathcal{X}\in\mathbb{K}_{M}^{k\times\ell}$, and $\mathcal{B}\in\mathbb{K}_{M}^{m\times\ell}$. A standard tensor gradient descent update takes the form $\mathcal{X}_{t+1}=\mathcal{X}_{t}-\eta\ast\nabla f(\mathcal{X}_{t})$, where the step size is $\eta\in\mathbb{R}$ and the tubal gradient is derived algebraically as $\nabla f(\mathcal{X})=\mathcal{A}^{\top}\star_{M}(\mathcal{A}\star_{M}\mathcal{X}-\mathcal{B})$.

The strict stability condition for gradient descent requires the step size to satisfy $\eta<2/\max(\Phi(\lambda_{max}(\mathcal{H})))$, where $\mathcal{H}=\mathcal{A}^{\top}\star_{M}\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$ is the symmetric tubal Hessian, and $\Phi:\mathbb{K}_{M}\to\mathbb{R}^{N}$ is the linear isomorphism mapping defined in Definition 2.3. Computing the exact maximal eigenvalue $\lambda_{max}(\mathcal{H})$ via Theorem 4.5 provides the exact stability limit, but incurs a severe initialization cost of $\mathbf{O}((mk+k^{2})N^{2}+mk^{2}N+k^{3}N)$. We formulate the exact step size dynamically near the absolute edge of stability as $\eta_{exact}=1.99/\max(\Phi(\lambda_{max}))$, alongside a theoretically divergent step $\eta_{div}=2.05/\max(\Phi(\lambda_{max}))$. Alternatively, applying the Theorem 4.8 allows us to compute a rigorously safe upper bound on $\lambda_{max}$ without entering the spectral domain. We compute the tubal radius algebraically as $\mathbf{r}_{max}=\sum_{i=1}^{k}\mathbf{v}_{i}\circ_{M}(\sum_{j\neq i}|\mathcal{H}^{[i,j]}|+|\mathcal{H}^{[i,i]}|)$, which scales strictly at $\mathbf{O}((mk+k^{2})N^{2}+mk^{2}N+k^{2}N)$. The Gershgorin-derived step size is defined as $\eta_{g}=1.99/\max(\Phi(\mathbf{r}_{max}))$.

#### 5.1.1 Gershgorin and Tubal-SVD Computation Time

Assuming tensors of size $\mathcal{A}\in\mathbb{R}^{k\times k\times 16}$ with various values of $k$ as $\{2^{1},2^{2},\dots,2^{10}\}$. We have compared the timings using the numpy library against np.linalg.eigvalsh. Table 1 and Figure 6 details the execution time divergence as the spatial dimension $k$ scales, confirming that the proposed hypersphere bound, $\mathbf{O}(272k^{2})$ works faster than classic eigenvalue decomposition, $\mathbf{O}(256k^{2}+16k^{3})$ for large-scale tensors.

| Tensor Size $k$ | Gershgorin Time (s) | SVD Time (s) |
|---|---|---|
| 2 | $1.15\times 10^{-4}\pm 5.56\times 10^{-6}$ | $6.05\times 10^{-5}\pm 5.58\times 10^{-6}$ |
| 4 | $6.44\times 10^{-5}\pm 3.28\times 10^{-6}$ | $4.79\times 10^{-5}\pm 8.80\times 10^{-7}$ |
| 8 | $6.19\times 10^{-5}\pm 1.86\times 10^{-6}$ | $7.35\times 10^{-5}\pm 5.86\times 10^{-7}$ |
| 16 | $6.55\times 10^{-5}\pm 8.96\times 10^{-7}$ | $1.58\times 10^{-4}\pm 1.98\times 10^{-6}$ |
| 32 | $8.12\times 10^{-5}\pm 1.10\times 10^{-6}$ | $4.58\times 10^{-4}\pm 1.04\times 10^{-5}$ |
| 64 | $1.34\times 10^{-4}\pm 2.02\times 10^{-5}$ | $1.56\times 10^{-3}\pm 4.00\times 10^{-5}$ |
| 128 | $6.57\times 10^{-4}\pm 9.24\times 10^{-5}$ | $7.81\times 10^{-3}\pm 2.80\times 10^{-4}$ |
| 256 | $2.13\times 10^{-3}\pm 8.25\times 10^{-5}$ | $1.02\times 10^{-1}\pm 4.72\times 10^{-3}$ |
| 512 | $1.94\times 10^{-2}\pm 8.19\times 10^{-4}$ | $8.48\times 10^{-1}\pm 2.22\times 10^{-2}$ |
| 1024 | $9.97\times 10^{-2}\pm 5.03\times 10^{-3}$ | $3.75\times 10^{0}\pm 4.38\times 10^{-2}$ |

Table 1: Execution Time Comparison for experiment given in Section 5.1.1.

Figure 6: Visual Analysis for experiment given in Section 5.1.1.

#### 5.1.2 Gradient Descent Algorithm and Stability

To guarantee monotonic convergence, we require $\eta<\frac{2}{\lambda_{\max}(\mathcal{H})}$ where, $\lambda_{\max}(\mathcal{H})=\max_{j,i}\lambda_{i}(\widehat{\mathcal{H}}^{(j)})$ where $\widehat{\mathcal{H}}^{(j)}$ is the $j$th slice in transformed domain. For testing, we assumed $3$ different learning rates as follows,

1.  $\eta_{svd}=\frac{1.99}{\lambda_{\max}(\mathcal{H})}$. The decay rate of the principal eigenvector becomes $|1-1.99|=0.99$, making the steepest direction structurally the slowest to converge.

2.  $\eta_{div}=\frac{2.05}{\lambda_{\max}(\mathcal{H})}$. The spectral radius exceeds $1$. The error along the principal eigenvector amplifies by a factor of $|1-2.05|=1.05$ per iteration, causing signed oscillatory divergence.

3.  $\eta_{g}=\frac{1.99}{\mathbf{r}_{max}}$. This intrinsic overestimation strictly bounds the step size away from the stability edge, instantaneously annihilating high-frequency errors.

Assuming tensor $\mathcal{A}\in\mathbb{R}^{100\times 50\times 16}$ with target tensor $\vec{\mathcal{X}}_{\mathrm{true}}\in\mathbb{R}^{50\times 1\times 16}$ in Equation 15 with maximum $1000$ iterations. For observation and analysis, we take only the $1$st slice of the tensor. To empirically observe the active subspace dominating the optimizer, we track the Rayleigh quotient of the gradient. As the optimizer solves the flat subspaces given by $\lambda_{\min}$, $R(\nabla f(\vec{\mathcal{X}}))\to\lambda_{\max}$ if the step size oscillates, but smoothly transitions to $R(\nabla f(\vec{\mathcal{X}}))\to\lambda_{\min}$ under the Gershgorin regime as shown in Figure 7(c). The exact oscillatory state is tracked via the signed projection, which is given by, $\text{Proj}(t)=\mathbf{v}_{\max}^{T}\hat{\mathcal{E}}_{t}^{(0)}$, where $\mathbf{v}_{\max}$ is the principal eigenvector of $\hat{\mathcal{H}}^{(0)}$.

(a)

(b)

(c)

Figure 7: Visual Analysis of the experiment given in Section 5.1.2.

In Figure 7(b), it can be seen for learning rates $\eta_{g}$, $\eta_{svd}$ and $\eta_{div}$ have total oscillatory variations as $1.22\times 10^{-1}$, $4.35\times 10^{1}$ and $1.10\times 10^{22}$ respectively. In Figure 7(a), the final losses for $\eta_{g}$, $\eta_{svd}$ and $\eta_{div}$ are $1.40\times 10^{-9}\pm 1.70\times 10^{-9}$, $5.98\times 10^{-4}\pm 3.60\times 10^{-4}$ and $2.14\times 10^{22}\pm 1.29\times 10^{22}$ respectively. From Figure 7(a), it is clear that $\eta_{div}$ strictly diverges. However, the Gershgorin step size converges faster and more smoothly than the mathematically maximal SVD step size. Also, Figure 7(b) shows high oscillations for $\eta_{div}$ but very minimal oscillations for $\eta_{g}$ for $\text{Proj}(t)=\mathbf{v}_{\max}^{T}\hat{\mathcal{E}}_{t}^{(0)}$.

### 5.2 Numerical Illustrations in Tensor Pseudo-Inversion

Computing the Moore-Penrose pseudoinverse $\mathcal{A}^{\dagger}$ of a noise-corrupted tensor $\mathcal{A}_{noisy}=\mathcal{A}_{clean}+\Delta\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$ is required in many application fields of mathematics. When the underlying tensor suffers from a McCoy defect ($\mathbint{r}(\mathcal{A}_{clean})<\mathfrak{r}_{t}(\mathcal{A}_{clean})$), specific tubal singular values exist purely as zero-divisors on a defective ideal $\mathbf{u}_{defect}$. Under naive multidimensional unfolding, injected measurement noise ($\|\Delta\mathcal{A}\|_{F}=\epsilon$) causes these exact zero-divisors to be infinitely small, inducing a huge numerical explosion.

By leveraging Theorem 3.3, we define an exact perturbation bound by algebraically isolating the regular submodules from the defective ones. We extract the true effective singular values by formulating idempotents $\mathbf{e}_{i}\in\mathbb{K}_{M}$ that strictly map to ideals where $\Phi(\sigma_{i})>\tau$, where $\tau$ is an algebraic noise threshold. The algebraic tubal pseudoinverse is rigorously constructed as follows,

$$\mathcal{A}_{alg}^{\dagger}=\sum_{i=1}^{k}\left(\mathbf{e}_{i}\circ_{M}\sigma_{i}^{\dagger}\right)\star_{M}\vec{\mathcal{V}}_{i}\star_{M}\vec{\mathcal{U}}_{i}^{\top}.$$

Now, we prove the importance of taking algebraic properties into consideration for the calculation of the Moore-Penrose inverse.

###### Theorem 5.1.

Assume $\mathcal{A},\tilde{\mathcal{A}}\in\mathbb{K}_{M}^{k\times k}$ satisfying $\mathscr{R}(\tilde{\mathcal{A}})=\mathscr{R}(\mathcal{A})$ and $\mathscr{N}(\tilde{\mathcal{A}})=\mathscr{N}(\mathcal{A})$. Then we have,

$$\tilde{\mathcal{A}}^{\dagger}-\mathcal{A}^{\dagger}=-\tilde{\mathcal{A}}^{\dagger}\star_{M}(\tilde{\mathcal{A}}-\mathcal{A})\star_{M}\mathcal{A}^{\dagger}.$$

###### Proof.

As $\mathscr{R}(\tilde{\mathcal{A}})=\mathscr{R}(\mathcal{A})$ and $\mathscr{N}(\tilde{\mathcal{A}})=\mathscr{N}(\mathcal{A})$, the orthogonal projectors onto the range and row submodules are identical, which means

$$\tilde{\mathcal{A}}\star_{M}\tilde{\mathcal{A}}^{\dagger}=\mathcal{A}\star_{M}\mathcal{A}^{\dagger}=\mathcal{P}_{\mathscr{R}},\quad\tilde{\mathcal{A}}^{\dagger}\star_{M}\tilde{\mathcal{A}}=\mathcal{A}^{\dagger}\star_{M}\mathcal{A}=\mathcal{I}-\mathcal{P}_{\mathscr{N}}.$$

Using these and Moore-Penrose condition $\mathcal{X}\star_{M}\mathcal{Y}\star_{M}\mathcal{X}=\mathcal{X}$, we get the required results. ∎

###### Lemma 5.1.

Assuming $\Delta\mathcal{A}=\tilde{\mathcal{A}}-\mathcal{A}$ with $\mathscr{R}(\tilde{\mathcal{A}})=\mathscr{R}(\mathcal{A})$, $\mathscr{N}(\tilde{\mathcal{A}})=\mathscr{N}(\mathcal{A})$, and $\|\mathcal{A}^{\dagger}\|_{2}\|\Delta\mathcal{A}\|_{2}\prec\mathbint{1}$. Then we have,

$$\|\tilde{\mathcal{A}}^{\dagger}-\mathcal{A}^{\dagger}\|_{F}\preceq\frac{\|\mathcal{A}^{\dagger}\|_{2}^{2}\circ_{M}\|\Delta\mathcal{A}\|_{F}}{\mathbint{1}-\|\mathcal{A}^{\dagger}\|_{2}\circ_{M}\|\Delta\mathcal{A}\|_{2}}.$$

###### Proof.

Using Theorem 5.1, $\tilde{\mathcal{A}}^{\dagger}\star_{M}\left(\mathcal{I}+\Delta\mathcal{A}\star_{M}\mathcal{A}^{\dagger}\right)=\mathcal{A}^{\dagger}$. Now, as $\|\Delta\mathcal{A}\star_{M}\mathcal{A}^{\dagger}\|_{2}\preceq\|\Delta\mathcal{A}\|_{2}\circ_{M}\|\mathcal{A}^{\dagger}\|_{2}\prec\mathbint{1}$, the tensor $(\mathcal{I}+\Delta\mathcal{A}\star_{M}\mathcal{A}^{\dagger})$ is invertible via the tubal Neumann series $\sum_{p=0}^{\infty}(-\Delta\mathcal{A}\star_{M}\mathcal{A}^{\dagger})^{p}$. Hence, we can write,

$$\tilde{\mathcal{A}}^{\dagger}-\mathcal{A}^{\dagger}=-\mathcal{A}^{\dagger}\star_{M}\Delta\mathcal{A}\star_{M}\mathcal{A}^{\dagger}\star_{M}\left(\mathcal{I}+\Delta\mathcal{A}\star_{M}\mathcal{A}^{\dagger}\right)^{-1}.$$

Taking the Frobenius norm on both sides, we get,

$$\|\tilde{\mathcal{A}}^{\dagger}-\mathcal{A}^{\dagger}\|_{F}\preceq\|\mathcal{A}^{\dagger}\|_{2}^{2}\circ_{M}\|\Delta\mathcal{A}\|_{F}\circ_{M}\left\|\sum_{p=0}^{\infty}(-\Delta\mathcal{A}\star_{M}\mathcal{A}^{\dagger})^{p}\right\|_{2}\preceq\frac{\|\mathcal{A}^{\dagger}\|_{2}^{2}\circ_{M}\|\Delta\mathcal{A}\|_{F}}{\mathbint{1}-\|\mathcal{A}^{\dagger}\|_{2}\circ_{M}\|\Delta\mathcal{A}\|_{2}}.$$

∎

###### Theorem 5.2 (Perturbation Bounds).

Let $\mathcal{A}\in\mathbb{K}_{M}^{k\times k}$ possess a McCoy defect such that $\sigma_{j}=\mathbint{0}$ on ideal $\mathbf{u}_{\mathrm{defect}}$. Let $\mathcal{A}_{\mathrm{noisy}}=\mathcal{A}+\Delta\mathcal{A}$ with noise bounded by $\|\Delta\mathcal{A}\|_{\mathbb{R},F}=\epsilon$.

1.  Under naive unfolding, the local error for a perturbed zero-divisor $\tilde{\sigma}_{j}\sim\mathbf{O}(\epsilon\ast\mathbint{1})$ diverges unboundedly as noise approaches zero,

    $$\lim_{\epsilon\to 0}\|\mathcal{A}^{\dagger}-\mathcal{A}_{\mathrm{naive}}^{\dagger}\|_{F}\succeq\left\|\mathbint{0}-\frac{1}{\mathbf{O}(\epsilon\ast\mathbint{1})}\right\|_{F}=\mathbf{O}(\epsilon^{-1}\ast\mathbint{1})\approx\mathbf{O}(\epsilon^{-1}).$$

2.  Using Theorem 3.3, the algebraic projector explicitly annihilates the null-space submodule $\mathscr{N}(\mathcal{A})$, perfectly nullifying the degenerate noise ($\|\mathbint{0}-\mathbint{0}\|_{\mathbb{R},F}=0$). On the regular submodule $\mathscr{R}(\mathcal{A})$, the perturbation limits applies as,

    $$\lim_{\epsilon\to 0}\|\mathcal{A}^{\dagger}-\mathcal{A}_{\mathrm{alg}}^{\dagger}\|_{F}\preceq\frac{\|\Delta\mathcal{A}\|_{F}}{\sigma_{\min}^{2}-\mathbf{O}(\epsilon^{2}\ast\mathbint{1})}=\mathbf{O}(\epsilon\ast\mathbint{1})\approx\mathbf{O}(\epsilon).$$

###### Proof.

By hypothesis, $\mathbf{u}_{\mathrm{defect}}\circ_{M}\sigma_{j}(\mathcal{A})=\mathbint{0}$. Under pseudoinverse $\mathcal{A}^{\dagger}$, $\mathbf{u}_{\mathrm{defect}}\circ_{M}\sigma_{j}^{\dagger}(\mathcal{A})=\mathbint{0}$. Applying Theorem 4.7 to the perturbed tensor $\mathcal{A}_{\mathrm{noisy}}=\mathcal{A}+\Delta\mathcal{A}$, we get,

$$|\tilde{\sigma}_{j}-\sigma_{j}|\preceq\|\Delta\mathcal{A}\|_{2}\ast\mathbint{1}\preceq\epsilon\ast\mathbint{1}.$$

Multiplying by the idempotent $\mathbf{u}_{\mathrm{defect}}$, we get,

$$\mathbf{u}_{\mathrm{defect}}\circ_{M}\tilde{\sigma}_{j}=\mathbf{u}_{\mathrm{defect}}\circ_{M}|\tilde{\sigma}_{j}-\mathbint{0}|\preceq\epsilon\ast\mathbf{u}_{\mathrm{defect}}.$$

For a simple perturbation, $\mathbf{u}_{\mathrm{defect}}\circ_{M}\tilde{\sigma}_{j}=\mathbf{O}(\epsilon)\ast\mathbf{u}_{\mathrm{defect}}\succ\mathbint{0}$. Naive inversion attempts a direct tubal inversion of the perturbed component as follows,

$$\mathbf{u}_{\mathrm{defect}}\circ_{M}\tilde{\sigma}_{j}^{\dagger}=\frac{1}{\mathbf{O}(\epsilon)}\ast\mathbf{u}_{\mathrm{defect}}=\mathbf{O}(\epsilon^{-1})\ast\mathbf{u}_{\mathrm{defect}}.$$

Projecting the difference tensor onto $\vec{\mathcal{V}}_{j}$ and $\vec{\mathcal{U}}_{j}^{\top}$, we get,

$$\displaystyle\|\mathcal{A}^{\dagger}-\mathcal{A}_{\mathrm{naive}}^{\dagger}\|_{F} \displaystyle\succeq\|\vec{\mathcal{V}}_{j}^{\top}\star_{M}(\mathcal{A}^{\dagger}-\mathcal{A}_{\mathrm{naive}}^{\dagger})\star_{M}\vec{\mathcal{U}}_{j}\|_{F}\succeq\|\mathbf{u}_{\mathrm{defect}}\circ_{M}(\sigma_{j}^{\dagger}-\tilde{\sigma}_{j}^{\dagger})\|_{F}$$

$$\displaystyle=\left\|\mathbint{0}-\frac{1}{\mathbf{O}(\epsilon)}\ast\mathbf{u}_{\mathrm{defect}}\right\|_{F}=\mathbf{O}(\epsilon^{-1}).$$

which completes the required proof for the pseudoinverse bound under naive unfolding.

Now, by Theorem 3.3, $\mathbb{K}_{M}^{k}=\mathscr{R}(\mathcal{A})\oplus\mathscr{N}(\mathcal{A})$, with orthogonal projectors $\mathcal{P}_{\mathscr{R}}=\mathcal{A}\star_{M}\mathcal{A}^{\dagger}$ and $\mathcal{P}_{\mathscr{N}}=\mathcal{I}-\mathcal{A}^{\dagger}\star_{M}\mathcal{A}$. Due to the orthogonality of the submodules,

$$\|\mathcal{A}^{\dagger}-\mathcal{A}_{\mathrm{alg}}^{\dagger}\|_{F}^{2}=\|\mathcal{P}_{\mathscr{R}}\star_{M}(\mathcal{A}^{\dagger}-\mathcal{A}_{\mathrm{alg}}^{\dagger})\|_{F}^{2}+\|\mathcal{P}_{\mathscr{N}}\star_{M}(\mathcal{A}^{\dagger}-\mathcal{A}_{\mathrm{alg}}^{\dagger})\|_{F}^{2}.$$

The proposed algebraic pseudoinverse uses idempotents $\mathbf{e}_{i}$ defined by the noise threshold $\epsilon<\tau<\sigma_{\min}$ as follows,

$$\mathcal{A}_{\mathrm{alg}}^{\dagger}=\sum_{i=1}^{k}(\mathbf{e}_{i}\circ_{M}\tilde{\sigma}_{i}^{\dagger})\star_{M}\vec{\mathcal{V}}_{i}\star_{M}\vec{\mathcal{U}}_{i}^{\top},$$

where $\mathbf{e}_{i}\circ_{M}\mathbf{u}=\mathbf{u}$ when $\tilde{\sigma}_{i}\succeq\tau\ast\mathbint{1}$, and $\mathbint{0}$ otherwise. For any component belonging to $\mathscr{N}(\mathcal{A})$, the true singular value satisfies $\sigma=\mathbint{0}$. Applying Theorem 4.7,

$$\tilde{\sigma}\preceq\sigma+\|\Delta\mathcal{A}\|_{2}\ast\mathbint{1}\preceq\epsilon\ast\mathbint{1}\prec\tau\ast\mathbint{1}.$$

Hence, $\mathbf{e}_{i}\circ_{M}\mathcal{P}_{\mathscr{N}}=\mathcal{O}$, which enforces $\mathcal{P}_{\mathscr{N}}\star_{M}\mathcal{A}_{\mathrm{alg}}^{\dagger}=\mathcal{O}$. Because $\mathcal{P}_{\mathscr{N}}\star_{M}\mathcal{A}^{\dagger}=\mathcal{O}$ by Definition 3.16, the error on $\mathscr{N}(\mathcal{A})$ vanishes as follows,

$$\|\mathcal{P}_{\mathscr{N}}\star_{M}(\mathcal{A}^{\dagger}-\mathcal{A}_{\mathrm{alg}}^{\dagger})\|_{F}=\|\mathcal{O}-\mathcal{O}\|_{F}=\mathbint{0}.$$

For any component in the regular submodule $\mathscr{R}(\mathcal{A})$, $\sigma_{i}\succeq\sigma_{\min}\ast\mathbint{1}$. Applying Theorem 4.7, we get,

$$\tilde{\sigma}_{i}\succeq\sigma_{i}-\|\Delta\mathcal{A}\|_{2}\ast\mathbint{1}\succeq(\sigma_{\min}-\epsilon)\ast\mathbint{1}\succ\tau\ast\mathbint{1}.$$

Therefore, $\mathbf{e}_{i}\circ_{M}\mathcal{P}_{\mathscr{R}}=\mathcal{P}_{\mathscr{R}}$, leaving all components on $\mathscr{R}(\mathcal{A})$ unperturbed by the truncation. Restricting $\mathcal{A}$ to $\mathscr{R}(\mathcal{A})$, let $\mathcal{A}_{\mathscr{R}}=\mathcal{A}\star_{M}\mathcal{P}_{\mathscr{R}}$. Then $\|\mathcal{A}_{\mathscr{R}}^{\dagger}\|_{2}=\sigma_{\min}^{-1}$. Applying Lemma 5.1 on $\mathscr{R}(\mathcal{A})$, we get,

$$\|\mathcal{P}_{\mathscr{R}}\star_{M}(\mathcal{A}^{\dagger}-\mathcal{A}_{\mathrm{alg}}^{\dagger})\|_{F}\preceq\frac{\|\mathcal{A}_{\mathscr{R}}^{\dagger}\|_{2}^{2}\circ_{M}\|\Delta\mathcal{A}\|_{F}}{\mathbint{1}-\|\mathcal{A}_{\mathscr{R}}^{\dagger}\|_{2}\circ_{M}\|\Delta\mathcal{A}\|_{2}}=\frac{\sigma_{\min}^{-2}\circ_{M}\|\Delta\mathcal{A}\|_{F}}{\mathbint{1}-\epsilon\ast\sigma_{\min}^{-1}}=\frac{\|\Delta\mathcal{A}\|_{F}}{\sigma_{\min}^{2}-\epsilon\ast\sigma_{\min}}.$$

Substituting Equation 18 and Equation 19 in Equation 17, we get,

$$\|\mathcal{A}^{\dagger}-\mathcal{A}_{\mathrm{alg}}^{\dagger}\|_{F}\preceq\frac{\|\Delta\mathcal{A}\|_{F}}{\sigma_{\min}^{2}-\mathbf{O}(\epsilon^{2})}=\mathbf{O}(\epsilon),$$

which completes the required proof for the tubal algebraic pseudoinverse bound. ∎

#### 5.2.1 Algebraic Tubal Moore-Penrose Inverse

Assuming a tensor of dimension $\mathcal{A}\in\mathbb{R}^{5\times 5\times 16}$ along with different noise variance levels $\epsilon\in\{10^{-8},10^{-6},10^{-4},$ $10^{-2},10^{-1},1\}$. We have intentionally injected a McCoy defect by replacing some of the lowest singular values by $0$ differently in slices. Also, we set slices $\geq 3$ as zero slices. We have assumed the algebraic truncation threshold to be $\tau\leq 10\epsilon$. The analytical bound given by Theorem 5.2 is confirmed experimentally and given in Table 2. The algebraic tubal projection tracks actual perturbation in $\mathbf{O}(\epsilon)$, staying safely below the noise floor, whereas the naive approach suffers a catastrophic error of $\mathbf{O}(\epsilon^{-1})$ at small noise scales, failing to preserve the foundational topology of the system. The same can be visualized through Figure 8, and the computational framework is given by Algorithm 1.

Algorithm 1 Computational Algebraic Tubal Pseudoinverse

1: Require: $\mathcal{A}\in\mathbb{R}^{n_{1}\times n_{2}\times\dots\times n_{d}}$, Threshold $\tau$

2: Compute $N=n_{3}n_{4}\dots n_{d}$

3: Compute $\hat{\mathcal{A}}=\Phi(\mathcal{A})$

4: for $j=1,2,\dots,N$ do

5:   $[\mathbf{U},\mathbf{S},\mathbf{V}]=\texttt{svd}(\hat{\mathcal{A}}^{[j]})$

6:   Initialize $\mathbf{S}^{\dagger}=O\in\mathbb{R}^{n_{2}\times n_{1}}$

7:   for $i=1,2,\dots,\min(n_{1},n_{2})$ do

8:    if $\mathbf{S}_{ii}>\tau$ then

9:      $\mathbf{S}^{\dagger}_{ii}=\frac{1}{\mathbf{S}_{ii}}$

10:    end if

11:   end for

12:   $\hat{\mathcal{A}}^{\dagger[j]}=\mathbf{V}\mathbf{S}^{\dagger}\mathbf{U}^{T}$

13: end for

14: Compute $\mathcal{A}^{\dagger}=\Phi^{-1}(\hat{\mathcal{A}}^{\dagger})$

(a)

(b)

Figure 8: Visual Analysis of the Pseudoinverse Stability along varying variances and condition numbers given in Section 5.2.1.

| Noise Var | Naive Inversion Error | Algebraic Tubal Error |
|---|---|---|
| $10^{-8}$ | $1.73\times 10^{10}\pm 1.72\times 10^{10}$ | $6.62\times 10^{-9}\pm 8.77\times 10^{-10}$ |
| $10^{-6}$ | $1.27\times 10^{8}\pm 2.41\times 10^{8}$ | $6.83\times 10^{-7}\pm 9.11\times 10^{-8}$ |
| $10^{-4}$ | $2.52\times 10^{8}\pm 7.55\times 10^{8}$ | $6.71\times 10^{-5}\pm 7.24\times 10^{-6}$ |
| $10^{-2}$ | $2.28\times 10^{4}\pm 4.59\times 10^{4}$ | $6.75\times 10^{-3}\pm 8.39\times 10^{-4}$ |
| $10^{-1}$ | $8.93\times 10^{2}\pm 8.05\times 10^{2}$ | $6.73\times 10^{-2}\pm 1.65\times 10^{-2}$ |
| $10^{0}$ | $1.30\times 10^{2}\pm 7.98\times 10^{1}$ | $8.23\times 10^{-1}\pm 1.11\times 10^{-16}$ |

Table 2: Pseudoinverse Stability Analysis in the presence of noise through experiment given in Section 5.2.1.

#### 5.2.2 Tensor Randomized Block Kaczmarz Algorithm

Tensor systems play an important role in various applications across science and engineering. Kaczmarz algorithms [13, 1] are one of the prominent iterative solvers for linear systems of equations that project the solution iteratively onto the range space. Assuming an overdetermined and noisy linear tensor system is partitioned into contiguous row blocks $\tau\in\{1,\dots,N\}$ as follows,

$$\mathcal{A}_{\tau}\star_{M}\vec{\mathcal{X}}=\vec{\mathcal{B}}_{\tau,\text{clean}}+\vec{\mathcal{E}}_{\tau,\text{noise}}$$

The randomized tensor block kaczmarz algorithm [1] iteratively projects the solution onto the affine subspace of block $\tau$ as follows,

$$\vec{\mathcal{X}}_{k+1}=\vec{\mathcal{X}}_{k}-\mathcal{A}_{\tau}^{\dagger}\star_{M}(\mathcal{A}_{\tau}\star_{M}\vec{\mathcal{X}}_{k}-\vec{\mathcal{B}}_{\tau})$$

The naive tubal pseudoinverse computes the Moore-Penrose inverse for all slices independently. The solution update incorporates the noise term regardless of whether it is a McCoy defect, $\Delta\vec{\mathcal{X}}_{\mathrm{noise}}=\mathcal{A}_{\tau}^{\dagger}\star_{M}\vec{\mathcal{E}}_{\tau,\mathrm{noise}}$. If slice $j$ contains the McCoy defect $\epsilon$, the naive pseudoinverse operator yields $\|\hat{\mathcal{A}}_{\tau}^{\dagger[j]}\|_{2}=\mathbf{O}(\epsilon^{-1})$.

Algorithm 2 Tensor Randomized Block Kaczmarz Algorithm

1: Require: $\mathcal{A}\in\mathbb{R}^{m\times k\times n_{3}\times\dots\times n_{d}}$, $\vec{\mathcal{B}}\in\mathbb{R}^{m\times 1\times n_{3}\times\dots\times n_{d}}$, Block size $b$, iters, $\tau$

2: Initialize $\vec{\mathcal{X}}=\vec{\mathcal{O}}\in\mathbb{R}^{k\times 1\times n_{3}\times\dots\times n_{d}}$

3: Partition rows of $\mathcal{A}$ and $\vec{\mathcal{B}}$ into $N=\lceil m/b\rceil$ blocks

4: for it $=1,2,\dots,\texttt{iters}$ do

5:   Permute block ordering $P=\text{randperm}(N)$

6:   for each index $i\in P$ do

7:    $\vec{\mathcal{R}}=\mathcal{A}_{i}\star_{M}\vec{\mathcal{X}}-\vec{\mathcal{B}}_{i}$

8:    $\mathcal{A}_{i}^{\dagger}=\texttt{pinv}(\mathcal{A}_{i},\mathbf{M},\tau)$

9:    $\vec{\mathcal{X}}\leftarrow\vec{\mathcal{X}}-\mathcal{A}_{i}^{\dagger}\star_{M}\vec{\mathcal{R}}$

10:   end for

11: end for

(a)

(b)

Figure 9: Kaczmarz convergence and stability analysis of the iterations for the experiment given in Section 5.2.2.

Assuming tensor $\mathcal{A}\in\mathbb{R}^{100\times 50\times 16}$ with block size, $b=10$ and maximum number of iterations as $1000$. We have introduced $\vec{\mathcal{E}}_{\tau,\text{noise}}=\mathbf{O}(10^{-6})$ and McCoy defect is injected similar to Section 5.2.1 with noise $\epsilon=\mathbf{O}(10^{-7})$. If we are using naive inversion in Algorithm 2, we get the final loss as $3.57\times 10^{1}\pm 4.69\times 10^{1}$. However, if we utilize Algorithm 1 for finding pinv in Algorithm 2, we get the final loss as $4.30\times 10^{-5}\pm 9.85\times 10^{-7}$. It is also clear from Figure 9 that the naive inversion leads to very high loss and large variance across runs. However, utilizing Algorithm 1 leads to convergence and much less variance across multiple runs.

## 6 Conclusion

In this paper, we have formalized a rigorous algebra for $d$th-order matrix-mimicking tensors. We introduced a unique tubal determinant function and utilized the tubal McCoy rank to provide exact algebraic conditions for tensor invertibility, completely characterizing the defects caused by zero-divisor tubes as well. Furthermore, we resolved the ambiguities of linear dependence over rings by distinguishing between absolute and tubal dependence, which enabled the proof of a tubal rank-nullity theorem using orthogonal projectors onto projective submodules. In the spectral domain, we formalized regular tubal eigenvectors and proved the Gershgorin hypersphere theorem, offering a crucial analytical tool for bounding tensor eigenvalues. We have proved the algebraic applicability of the Gershgorin theorem for finding the learning rate of the gradient descent algorithm and the tubal rank-nullity theorem for finding the pseudoinverse in the Kazmarz algorithm.

The algebraic properties established in this work provide the necessary theoretical foundations to analyze the stability, convergence, and exactness of tensor-based algorithms in various applications. Future work will extend this framework to complex settings ($\mathbb{C}$) as well as non-commutative algebraic structures, such as quaternions ($\mathbb{H}$), to handle highly multidimensional and correlated data. Additionally, we plan to explore tubal tensor calculus, generalizing derivatives and manifolds over $\mathbb{K}_{M}$ for tensor optimization techniques.

## Declarations

### Ethical approval

Not applicable.

### Availability of supporting data

Not applicable.

### Competing interests

The authors declare that they have no conflicts of interest.

### Funding

No research funding was received.
