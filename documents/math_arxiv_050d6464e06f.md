---
url: https://arxiv.org/abs/2611.36089v1
published: 2026-11-26T13:36:38+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# An $H^{2}$ extension for the flow of the cubic matrix Szegő equation via unbounded Hankel operators

We construct a global flow for the cubic matrix Szegő equation on the whole Hardy space $H^{2}(\mathbb{T};\mathbb{C}^{m\times n})$, at the regularity of the conserved mass. The flow agrees with the regular evolution, depends continuously on the initial datum, and has continuous $H^{2}$ trajectories. It preserves the $H^{2}$ norm and conserves the quartic Hamiltonian whenever initially finite. In the scalar case, it recovers the flow of Gérard and Pushnitski.

## 1 Introduction

Let $n\in\mathbb{N}_{+}$ be arbitrary fixed positive integers, $\mathbb{C}^{n\times n}$ denotes the space of all $n\times n$ complex matrices. We write

$$L^{2}_{n\times n}:=L^{2}(\mathbb{T};\mathbb{C}^{n\times n}),\qquad H^{2}_{n\times n}:=H^{2}(\mathbb{T};\mathbb{C}^{n\times n}),$$

where $H^{2}_{n\times n}$ consists of the functions in $L^{2}_{n\times n}$ with vanishing negative Fourier coefficients. We study the cubic matrix Szegő equation on the unit circle $\mathbb{T},$

$$\displaystyle i\partial_{t}U=\mathbb{P}(UU^{\ast}U),\quad U\in\mathbb{C}^{n\times n},\quad(t,z)\in\mathbb{R}\times\mathbb{T},$$

where $\mathbb{P}$ denotes the matrix Szegő projection from $L^{2}_{n\times n}$ onto $H^{2}_{n\times n}.$ We present the operator-theoretic construction for square matrices; the rectangular case follows by zero padding, as explained in Remark 1.3.

Our aim is to extend the regular evolution to the whole matrix-valued Hardy space $H^{2}_{n\times n}$, with continuous dependence on the initial datum, preservation of the $H^{2}_{n\times n}$ norm, and conservation of the Hamiltonian whenever the latter is initially finite.

We use the Hilbert–Schmidt matrix norm in $L^{2}$ and write $d\lambda(z)=|dz|/(2\pi)$ for the normalized Lebesgue measure on $\mathbb{T}$. For sufficiently regular data, (1) is Hamiltonian with respect to

$$\omega(U,V)=\operatorname{Im}\int_{\mathbb{T}}\operatorname{tr}(UV^{\ast})\,d\lambda,$$

with quartic Hamiltonian

$$E(U)=\frac{1}{4}\int_{\mathbb{T}}\operatorname{tr}\bigl((UU^{\ast})^{2}\bigr)\,d\lambda=\frac{1}{4}\|UU^{\ast}\|_{L^{2}_{n\times n}}^{2},$$

defined whenever $UU^{\ast}\in L^{2}_{n\times n}$.

For $m=n=1$, equation (1) reduces to

$$i\partial_{t}u=\mathbb{P}(|u|^{2}u).$$

Gérard and Grellier introduced (2) as a model for completely non-dispersive Hamiltonian dynamics on Hardy space [2, 4]. They discovered its Hankel Lax pair structure and subsequently derived an explicit formula expressing the solution in terms of the initial datum [5, 6, 7, 8, 9] . These results demonstrate that Hankel operators are not merely a convenient analytic tool, but are intrinsic to the integrable structure of the equation, playing a central role in its conservation laws and explicit evolution formulas. This operator representation provides a way to study the evolution beyond the regularity at which the equation can be treated directly.

Gérard and Pushnitski [10] established a continuous extension of the scalar Szegő flow to the whole Hardy space $H^{2}(\mathbb{T})$, preserving the $H^{2}$ norm and conserving the Hamiltonian on the finite-energy class. Their proof combines the domain theory of unbounded Hankel operators with the operator-theoretic structure of the explicit flow formula.

For $s\geq 0$, let

$$\mathcal{H}_{+}^{s}(\mathbb{T},\mathbb{C}^{n\times n}):=\mathcal{H}^{s}(\mathbb{T},\mathbb{C}^{n\times n})\cap H^{2}(\mathbb{T},\mathbb{C}^{n\times n})$$

denote the matrix-valued analytic Sobolev space. In particular, $H^{2}(\mathbb{T};\mathbb{C}^{n\times n})=\mathcal{H}_{+}^{0}(\mathbb{T};\mathbb{C}^{n\times n})$. For the matrix equation, Sun [27] established global well-posedness and two equivalent explicit flow formulas on $\mathcal{H}_{+}^{1/2}(\mathbb{T};\mathbb{C}^{n\times n})$. The formulas involve the generally distinct left and right matrix Hankel operators and their shifted counterparts. Their products satisfy Lax equations for solutions in $\mathcal{H}_{+}^{s}$, $s>1/2$. Related developments on the real line include traveling waves, explicit solutions, and low-regularity flows [11, 12, 20, 21, 28]; multiphase and multisoliton solutions were constructed in [17].

The matrix product in (1) couples the entries of $U$, so the evolution cannot in general be obtained by applying the scalar flow entrywise. For general $U\in H^{2}_{n\times n}$, the associated Hankel operators may also be unbounded. This leads to the following question :

Main question. *Does the cubic matrix Szegő flow admit a continuous extension to $H^{2}_{n\times n}$, with conservation laws preserved?*

From an operator-theoretic viewpoint, this raises the question of whether the approach of Gérard and Pushnitski can be adapted to the noncommutative matrix setting. From a broader viewpoint, this question fits naturally into the program emphasized in Gérard’s recent ICM lecture [3], where Hardy-space operator models, Lax pair structures, and explicit formulas are presented as a general framework for the analysis of integrable nonlinear equations. Our main theorem gives an affirmative answer to the question above.

Let $\mathcal{W}(t)$, $t\in\mathbb{R}$, denote the (nonlinear) flow map associated with (1), initially defined for $U_{0}\in\mathcal{H}^{s}_{+}(\mathbb{T},\mathbb{C}^{n\times n})$, $s>1/2$. Thus, if $U(t,\cdot)$ is the corresponding solution with initial datum $U(0,z)=U_{0}(z)$, one has

$$\mathcal{W}(t)U_{0}=U(t,\cdot).$$

For $U\in H^{2}_{n\times n}$, we use the same notation $\mathcal{W}(t)U$ for the value at time $t$ of the extended flow with initial datum $U$.

###### Theorem 1.1 (Main Result)

The flow map $\mathcal{W}(t)$ admits an extension to $H^{2}_{n\times n}$ with the following properties:
(i) $\|\mathcal{W}(t)U\|_{H^{2}_{n\times n}}=\|U\|_{H^{2}_{n\times n}}$ for all $U\in H^{2}_{n\times n}$;
(ii) if $\|U_{k}-U\|_{H^{2}_{n\times n}}\to 0$, then $\|\mathcal{W}(t)U_{k}-\mathcal{W}(t)U\|_{H^{2}_{n\times n}}\to 0$ as $k\to\infty$;
(iii) the map $t\mapsto\mathcal{W}(t)U$ is continuous in $H^{2}_{n\times n}$ for all $U\in H^{2}_{n\times n}$;
(iv) if $UU^{\ast}\in L^{2}_{n\times n}$, then

$$\displaystyle(\mathcal{W}(t)U)(\mathcal{W}(t)U)^{\ast}\in L^{2}_{n\times n}$$

and

$$\displaystyle\|(\mathcal{W}(t)U)(\mathcal{W}(t)U)^{\ast}\|_{L^{2}_{n\times n}}=\|UU^{\ast}\|_{L^{2}_{n\times n}},$$

that is

$$\displaystyle E(\mathcal{W}(t)U)=E(U).$$

###### Remark 1.2

For $n=1$, the condition $UU^{\ast}\in L^{2}$ is equivalent to $u\in H^{4}(\mathbb{T})$, and part (iv) reduces to the scalar Hamiltonian conservation law of Gérard and Pushnitski [10]. Thus, Theorem 1.1 provides a natural matrix-valued extension of their result.

###### Remark 1.3

For any positive integers $m,n$, embed $\mathbb{C}^{m\times n}$ into $\mathbb{C}^{N\times N}$, $N=\max\{m,n\}$, by appending zero rows or columns as needed. The nonlinear term $UU^{\ast}U$ preserves the resulting zero pattern, so the embedded subspace is invariant under the regular flow by uniqueness. Since this subspace is closed in $H^{2}(\mathbb{T},\mathbb{C}^{N\times N})$, regular approximation and Theorem 1.1(ii) imply that it is also invariant under the extended flow. Consequently, the conclusions of Theorem 1.1 extend to arbitrary rectangular matrix-valued initial data.

We next describe the main ideas of the proof. The first step is to establish the basic operator-theoretic properties of unbounded matrix Hankel operators. For $U\in H^{2}_{n\times n}$, we consider the maximal realizations of the right and left Hankel operators and prove that they are closed. The commutation relation for the right Hankel operator implies that its graph is invariant under the direct sum of the forward and backward shift operators. After vectorization, this leads to a vector-valued invariant subspace problem, to which the invariant subspace theorem of Gu and Luo [13] applies. Their result plays a key role in our proof, particularly in establishing the graph-norm density of polynomials. The adjoint relations for the Hankel operators then allow us to establish the positivity and self-adjointness of the products

$$H_{U}^{(r)}H_{U}^{(l)}\quad\text{and}\quad H_{U}^{(l)}H_{U}^{(r)},$$

and to prove strong resolvent convergence of these products when the symbols converge in $H^{2}$. This strong resolvent convergence is a key ingredient in proving the continuity of the extended flow.

The $H^{2}$-norm conservation requires a different operator-theoretic argument. From the unitary groups generated by the Hankel products, we construct isometries $\Omega^{(r)}$ and $\Omega^{(l)}$ and analyze their Wold decompositions. The key step is to show that $U$ belongs to the pure part of the isometry $\Omega^{(l)}$. Once this is established, the Wold decomposition provides an orthonormal basis for the pure subspace, and Parseval’s identity applied to the explicit formula gives

$$\|\mathcal{W}(t)U\|_{H^{2}_{n\times n}}=\|U\|_{H^{2}_{n\times n}}.$$

For the Hamiltonian conservation law, we introduce a resolvent functional $J(x,U)$ associated with $H_{U}^{(r)}H_{U}^{(l)}$. Its second derivative at $x=0_{+}$ determines $\|UU^{\ast}\|_{L^{2}_{n\times n}}^{2}$ through an identity involving the zeroth Fourier coefficient $\int_{\mathbb{T}}UU^{\ast}\,d\lambda$. The Lax pair yields conservation of $J(x,U)$ and of this zeroth Fourier coefficient for $U\in\mathcal{H}_{+}^{s}(\mathbb{T},\mathbb{C}^{n\times n})$ with $s>1/2$. Strong resolvent convergence then extends the conservation of $J(x,U)$ to general $H^{2}$ data, which yields the conservation of $\|UU^{\ast}\|_{L^{2}_{n\times n}}^{2}$ and proves part (iv) of the main theorem.

The paper is organized as follows.

In Section 2, we present several auxiliary theorems that provide the operator-theoretic foundation for the proof of Theorem 1.1.

In Section 3, we prove Theorem 1.1(i)-(iv). The proof of part (i) forms the core of the paper. Its main ingredients are the domain theory of unbounded anti-linear Hankel operators (Theorem 2.4), the explicit formula for the flow map (Theorem 2.13), and the fact that $U$ belongs to the pure part of the isometry $\Omega^{(l)}$ in its Wold decomposition (Theorem 2.15). Parts (ii) and (iii) rely on the strong resolvent convergence of the products $H_{U}^{(r)}H_{U}^{(l)}$ (Theorem 2.9). Part (iv) is established by combining the conservation laws in Lemmas 3.2 and 3.3, yielding the conservation of the Hamiltonian energy.

In Section 4, we establish Theorem 2.2. The key ingredient is the characterization of invariant subspaces of $S_{E}\oplus S_{F}^{\ast}$ on the vector-valued Hardy space $H_{E}^{2}\oplus H_{F}^{2}$ due to Gu and Luo [13], which replaces Timotin’s scalar result and constitutes one of the principal new ingredients of the matrix-valued theory.

Section 5 is devoted to the proof of Theorem 2.15. The central step is to show that $U$ belongs to the pure part of the isometry $\Omega^{(l)}$. The argument is based on two structural results: Theorem 5.1 shows that $\mathcal{H}^{(l)}$ maps the pure part of the Wold decomposition of $\Omega^{(r)}$ into that of $\Omega^{(l)}$, and Lemma 5.4 which establishes that the unitary parts of the particular isometries $\Omega^{(r)}$ and $\Omega^{(l)}$ have no absolutely continuous spectral components.

Finally, in Section 6, we establish the strong resolvent convergence for the operators $H^{(r)}_{U}H^{(l)}_{U}$ (Theorem 2.9) which is used in Section 3. The appendix records the operator conventions needed for [13] and provides, in the present notation, the details of the proofs of the Lax pair identities and Sun’s explicit formula.

Several operator-theoretic results used in Section 3 are stated in Section 2 and proved in Sections 4–6. Figure 1 groups the main ingredients according to the conclusions of Theorem 1.1 that they establish. The norm identity proved in part (i) is used again in parts (ii) and (iii), where it upgrades weak convergence to strong convergence in $H^{2}$.

Figure 1: Main ingredients in the proof of Theorem 1.1.

## 2 Operator-theoretic framework for the proof of main result

Since the proof of Theorem 1.1(i) is rather involved, we first present four auxiliary theorems. The first theorem (Theorem 2.4) establishes the basic properties of the left and right anti-linear Hankel operators, including closedness, density of polynomials in their graph norms, and their adjoint relations. The second theorem (Theorem 2.9) proves the strong resolvent convergence of the operators $H_{U}^{(r)}H_{U}^{(l)}$. The third theorem (Theorem 2.13) extends the explicit formula of Theorem 2.12 to define the flow map on the whole space $H^{2}_{n\times n}$. The fourth theorem (Theorem 2.15) shows that $U$ belongs to the pure part of the isometry $\Omega^{(l)}$.

### 2.1 Matrix-valued Hardy spaces

Let $L^{2}=L^{2}(\mathbb{T})$ be the space of square-integrable functions on the unit circle $\mathbb{T}$ with respect to the normalized Lebesgue measure. Let $H^{2}$ be the Hardy space on the open unit disk $\mathbb{D}$. $L^{\infty}$ and $H^{\infty}$ are the algebras of bounded functions in $L^{2}$ and $H^{2}$ respectively. Suppose that $E$ and $F$ are separable complex Hilbert spaces. Let $B(E,F)$ denote the bounded linear operators from $E$ to $F$, and write $B(E)=B(E,E)$. $L_{E}^{2}$ and $H_{E}^{2}$ denote $E$-valued $L^{2}$ and $H^{2}$ spaces. $L_{B(E)}^{\infty}$ and $H_{B(E)}^{\infty}$ are operator-valued $L^{\infty}$ and $H^{\infty}$ algebras.

For $1\leq p\leq\infty$, we write

$$L^{p}_{n\times n}:=L^{p}(\mathbb{T},\mathbb{C}^{n\times n}),\qquad H^{p}_{n\times n}:=H^{p}(\mathbb{T},\mathbb{C}^{n\times n}).$$

The matrix-valued $L^{p}$-space $L^{p}_{n\times n}$ consists of all (equivalence classes of) measurable functions $U:\mathbb{T}\rightarrow\mathbb{C}^{n\times n}$. It is well known that $L^{p}_{n\times n}$ is a Banach space with respect to the $L^{p}$-norm:

$$\|U\|_{L^{p}_{n\times n}}:=\begin{cases}\left(\int_{\mathbb{T}}\|U(z)\|_{\mathbb{C}^{n\times n}}^{p}d\lambda(z)\right)^{1/p},&1\leq p<\infty,\\ \text{ess sup}_{z\in\mathbb{T}}\|U(z)\|_{\mathbb{C}^{n\times n}},&p=\infty,\end{cases}$$

where $d\lambda(z)$ is the normalized Lebesgue measure on $\mathbb{T}$ and the norm $\|\cdot\|_{\mathbb{C}^{n\times n}}$ denotes the Hilbert–Schmidt norm on $\mathbb{C}^{n\times n}$, defined by $\|A\|_{\mathbb{C}^{n\times n}}^{2}=\operatorname{tr}(AA^{\ast})$.

The Hilbert–Schmidt inner product on $\mathbb{C}^{n\times n}$ is defined by

$$\langle A,B\rangle_{\mathbb{C}^{n\times n}}:=\operatorname{tr}(AB^{\ast}).$$

The corresponding inner product on $L^{2}_{n\times n}$ is

$$\langle U,V\rangle_{L^{2}_{n\times n}}:=\int_{\mathbb{T}}\operatorname{tr}(U(z)V(z)^{\ast})d\lambda(z).$$

For any $U\in L^{p}_{n\times n}$, its Fourier coefficients are $n\times n$ complex matrices defined as:

$$\hat{U}(k):=\int_{\mathbb{T}}U(z)z^{-k}d\lambda(z)\in\mathbb{C}^{n\times n}\quad\text{for each }k\in\mathbb{Z}.$$

The matrix-valued Hardy space $H^{p}(\mathbb{T},\mathbb{C}^{n\times n})$ ($1\leq p\leq\infty$) is then defined as:

$$H^{p}_{n\times n}:=\left\{U\in L^{p}_{n\times n}\mid\hat{U}(k)=0\text{ for all }k<0\right\}.$$

As a closed subspace of $L^{p}_{n\times n}$, $H^{p}_{n\times n}$ inherits the Banach space structure from $L^{p}_{n\times n}$. Its norm is the restriction of the $L^{p}$-norm:

$$\|U\|_{H^{p}_{n\times n}}:=\|U\|_{L^{p}_{n\times n}}.$$

We next recall the realization of Hardy spaces in terms of holomorphic functions on the unit disk $\mathbb{D}$.

Let $Hol(\mathbb{D},\mathbb{C}^{n\times n})$ denote the space of all $\mathbb{C}^{n\times n}$-valued analytic functions, that is, $f\in Hol(\mathbb{D},\mathbb{C}^{n\times n})$ can be written as

$$f(z)=\sum_{l\geq 0}f_{l}z^{l},z\in\mathbb{D}\text{ and }f_{l}\in\mathbb{C}^{n\times n},$$

and the above infinite series is convergent in the Hilbert–Schmidt norm on $\mathbb{C}^{n\times n}$.

The Hardy space on the disk $\mathbb{D}$ is defined by

$$\displaystyle H^{2}(\mathbb{D},\mathbb{C}^{n\times n})=\left\{f\in Hol(\mathbb{D},\mathbb{C}^{n\times n}):\left\|f\right\|_{H^{2}(\mathbb{D},\mathbb{C}^{n\times n})}<\infty\right\},$$

where

$$\displaystyle\|f\|_{H^{2}(\mathbb{D},\mathbb{C}^{n\times n})} \displaystyle=\sup_{0<r<1}\left(\int_{\mathbb{T}}\|f(r\zeta)\|_{\mathbb{C}^{n\times n}}^{2}\,d\lambda(\zeta)\right)^{1/2}$$

$$\displaystyle=\sup_{0<r<1}\left(\int_{\mathbb{T}}\operatorname{tr}\left(f(r\zeta)f(r\zeta)^{\ast}\right)\,d\lambda(\zeta)\right)^{1/2}.$$

By the radial limit theorem, the Hardy spaces $H^{2}(\mathbb{D},\mathbb{C}^{n\times n})$ and $H^{2}(\mathbb{T},\mathbb{C}^{n\times n})$ are isometrically isomorphic. More precisely, every $f\in H^{2}(\mathbb{D},\mathbb{C}^{n\times n})$ admits almost everywhere non-tangential (in particular radial) boundary limits on $\mathbb{T}$, which define an element of $H^{2}(\mathbb{T},\mathbb{C}^{n\times n})$.

Conversely, every $g\in H^{2}(\mathbb{T},\mathbb{C}^{n\times n})$ admits a holomorphic extension to $\mathbb{D}$ given by the Poisson integral, which belongs to $H^{2}(\mathbb{D},\mathbb{C}^{n\times n})$.

Under this isometric identification, we do not distinguish between $H^{2}(\mathbb{D},\mathbb{C}^{n\times n})$ and $H^{2}(\mathbb{T},\mathbb{C}^{n\times n})$, and use the notation $H^{2}_{n\times n}$ for either realization.

The case $p=2$ is of particular importance in this paper. Indeed, the Hilbert–Schmidt norm equips $L^{2}_{n\times n}$ with a natural Hilbert space structure. In particular, the $L^{2}$-norm admits an entrywise decomposition. Such a Hilbert space structure is specific to the case $p=2$. It is easy to see that a matrix function

$$\displaystyle U=(U_{kj})_{1\leq k,j\leq n}$$

belongs to $L^{2}_{n\times n}$ if and only if each entry $U_{kj}$ belongs to $L^{2}(\mathbb{T})$. We set

$$\displaystyle\|U\|^{2}_{L^{2}_{n\times n}}:=\sum_{k,j=1}^{n}\|U_{kj}\|^{2}_{L^{2}(\mathbb{T})}=\int_{\mathbb{T}}\operatorname{tr}(U(z)U(z)^{\ast})d\lambda(z).$$

Similarly,

$$\|U\|^{2}_{H^{2}_{n\times n}}:=\sum_{k,j=1}^{n}\|U_{kj}\|^{2}_{H^{2}(\mathbb{T})}.$$

More explicitly, the intersection of the Sobolev space with $H^{2}(\mathbb{T},\mathbb{C}^{n\times n})$ can be characterized as

$$\displaystyle\mathcal{H}^{s}_{+}(\mathbb{T},\mathbb{C}^{n\times n}) \displaystyle=\{U\in H^{2}(\mathbb{T},\mathbb{C}^{n\times n}):\sum_{l=0}^{\infty}\operatorname{tr}\left(\hat{U}(l)\left(\hat{U}(l)\right)^{\ast}\right)(1+l^{2})^{s}<\infty\}.$$

Then equation (1) defines a smooth flow on $\mathcal{H}^{s}_{+}(\mathbb{T},\mathbb{C}^{n\times n})$ for $s>1/2$, and a continuous flow on $\mathcal{H}^{1/2}_{+}(\mathbb{T},\mathbb{C}^{n\times n})$.

### 2.2 Matrix-valued Hankel and Toeplitz operators

Before discussing the flow on $H^{2}_{n\times n}$, we briefly recall the motivation for introducing the $\mathrm{BMOA}(\mathbb{T},\allowbreak\mathbb{C}^{n\times n})$ space. Recall that $U\in\mathrm{BMOA}(\mathbb{T},\mathbb{C}^{n\times n})$ if and only if each entry $U_{kj}$ lies in the scalar space $\mathrm{BMOA}(\mathbb{T})$.

Let $\mathcal{P}_{n\times n}$ denote the subspace of $H^{2}_{n\times n}$ consisting of matrix-valued analytic polynomials, i.e.

$$\mathcal{P}_{n\times n}=\{p\in H^{2}_{n\times n}:p(z)=\sum_{i=0}^{m}C_{i}z^{i},C_{i}\in\mathbb{C}^{n\times n},m\geq 0\}.$$

Let $U\in H^{2}_{n\times n}$. The (possibly unbounded) right Hankel operator $\Gamma_{U}^{(r)}$ with the symbol $U$ is initially defined on $\mathcal{P}_{n\times n}$ by

$$\Gamma_{U}^{(r)}(f)=\mathbb{P}(UJf),\quad f\in\mathcal{P}_{n\times n},$$

where $Jf(z)=f(\overline{z})$.

Similarly, the (possibly unbounded) left Hankel operator $\Gamma_{U}^{(l)}$ with the symbol $U$ is initially defined on $\mathcal{P}_{n\times n}$ by

$$\Gamma_{U}^{(l)}(g)=\mathbb{P}((Jg)U),g\in\mathcal{P}_{n\times n}.$$

In the scalar case where $u\in H^{2}(\mathbb{T}).$ Then $\Gamma_{u}:=\Gamma_{u}^{(r)}=\Gamma_{u}^{(l)}.$ By the Nehari-Fefferman Theorem [19, Theorem 1.1.2], the operator $\Gamma_{u}$, initially defined on $\mathcal{P}$, extends to a bounded operator on $H^{2}$ if and only if $u\in\mathrm{BMOA}(\mathbb{T}).$ Thus we immediately have the following result in the matrix-valued case.

###### Theorem 2.1

Let $U\in H^{2}_{n\times n}$. Then $\Gamma_{U}^{(r)},$ initially defined on $\mathcal{P}_{n\times n},$ extends to be a bounded linear operator from $H^{2}_{n\times n}$ to $H^{2}_{n\times n}$ if and only if $U\in\mathrm{BMOA}(\mathbb{T},\mathbb{C}^{n\times n})$.

This connection between $\mathrm{BMOA}(\mathbb{T},\mathbb{C}^{n\times n})$ and (possibly unbounded) Hankel operators motivates the study of flows on $\mathrm{BMOA}(\mathbb{T},\mathbb{C}^{n\times n})$, which will later be extended to the larger space $H^{2}_{n\times n}$.

We now focus on the case where $U$ does not belong to $\mathrm{BMOA}(\mathbb{T},\mathbb{C}^{n\times n})$, i.e. at least one entry $U_{kj}$ is not in the scalar $\mathrm{BMOA}(\mathbb{T})$ space. Since the right Hankel operator may be unbounded in this case, it is necessary to specify carefully how $\Gamma^{(r)}_{U}$ is defined. We define it by its maximal domain:

$$\displaystyle\operatorname{Dom}\Gamma^{(r)}_{U}=\{f\in H^{2}_{n\times n}:\mathbb{P}(UJf)\in H^{2}_{n\times n}\}.$$

Here, the product $UJf$ is understood as the pointwise matrix multiplication on $\mathbb{T}$. The condition $\mathbb{P}(UJf)\in H^{2}_{n\times n}$ is understood in the distributional sense, namely, that $UJf\in L^{1}_{n\times n}$ and the nonnegative Fourier coefficients of each matrix entry are square summable. In this case, we define $\Gamma^{(r)}_{U}(f)=\mathbb{P}(UJf)$.

Throughout this paper, $\Gamma_{U}^{(r)}$ always refers to the maximal realization. We will show that the polynomials $\mathcal{P}_{n\times n}$ are dense in $\operatorname{Dom}\Gamma_{U}^{(r)}$ with respect to the graph norm in Theorem 2.2.

Similarly, we can define $\operatorname{Dom}\Gamma^{(l)}_{U}$ by (4),

$$\displaystyle\operatorname{Dom}\Gamma^{(l)}_{U}=\{g\in H^{2}_{n\times n}:\mathbb{P}((Jg)U)\in H^{2}_{n\times n}\}.$$

Next, we will introduce the anti-linear version of the Hankel operator.

Now let $U\in H^{2}_{n\times n}$, so that $H_{U}^{(r)}$ and $H_{U}^{(l)}$ may be unbounded. Define the conjugation operator $\mathcal{C}$ from $H^{2}_{n\times n}$ to $H^{2}_{n\times n}$ by

$$(\mathcal{C}f)(z):=f(\overline{z})^{\ast},f\in H^{2}_{n\times n}.$$

For convenience, write $f^{\#}:=\mathcal{C}f$.

Set

$$\text{Dom }H^{(r)}_{U}=\{f\in H^{2}_{n\times n}:\mathbb{P}(Uf^{\ast})\in H^{2}_{n\times n}\}$$

and define

$$H^{(r)}_{U}(f):=\Gamma^{(r)}_{U}(\mathcal{C}f)=\mathbb{P}(Uf^{\ast}),\quad f\in\text{Dom }H^{(r)}_{U}.$$

The graph norm of $H^{(r)}_{U}$ is defined as

$$\|f\|_{H^{(r)}_{U}}:=\left(\|f\|^{2}_{H^{2}_{n\times n}}+\|H^{(r)}_{U}(f)\|^{2}_{H^{2}_{n\times n}}\right)^{1/2},\quad f\in\text{Dom }H^{(r)}_{U}.$$

In addition, set

$$\text{Dom }H^{(l)}_{U}=\{g\in H^{2}_{n\times n}:\mathbb{P}(g^{\ast}U)\in H^{2}_{n\times n}\}$$

and define

$$H^{(l)}_{U}(g):=\Gamma^{(l)}_{U}(\mathcal{C}g)=\mathbb{P}(g^{\ast}U),\quad g\in\text{Dom }H^{(l)}_{U}.$$

Unlike the Hankel operators considered above, all Toeplitz operators appearing in this paper are bounded.

Let $V\in L^{\infty}(\mathbb{T},\mathbb{C}^{n\times n})$. The right Toeplitz operator $T_{V}^{(r)}$ with symbol $V$ is defined by

$$T_{V}^{(r)}f=\mathbb{P}(Vf),\quad f\in H^{2}_{n\times n}.$$

The left Toeplitz operator $T_{V}^{(l)}$ with symbol $V$ is defined by

$$T_{V}^{(l)}g=\mathbb{P}(gV),\quad g\in H^{2}_{n\times n}.$$

Let $\mathbb{E}_{kj}\in\mathbb{C}^{n\times n}$ denote the $n\times n$ matrix whose $kj$-entry is $1$ and the other entries are all $0$, then $\{\mathbb{E}_{kj}z^{m}:1\leq k,j\leq n,m\geq 0\}$ forms an orthonormal basis of the Hilbert space $H^{2}_{n\times n}$. Set

$$\Delta_{n\times n}:=\sum_{k,j=1}^{n}(\mathbb{E}_{kj}\otimes\mathbb{E}_{kj}),$$

where $(\mathbb{E}_{kj}\otimes\mathbb{E}_{kj})$ denotes the rank-one operator. Here we identify $\mathbb{E}_{kj}$ with the constant function $\mathbb{E}_{kj}z^{0}\in H^{2}_{n\times n}$. Then for all $f\in H^{2}_{n\times n}$,

$$\Delta_{n\times n}(f)=\sum_{k,j=1}^{n}\langle f,\mathbb{E}_{kj}\rangle_{H^{2}_{n\times n}}\mathbb{E}_{kj}.$$

Let $S_{n\times n}$ denote the shift operator on $H^{2}_{n\times n}.$ That is,

$$S_{n\times n}f(z)=zf(z),f\in H^{2}_{n\times n}.$$

The adjoint operator $S_{n\times n}^{\ast}$ is given by

$$S_{n\times n}^{\ast}f(z)=\mathbb{P}(\bar{z}f(z))=\sum_{l=0}^{\infty}f_{l+1}z^{l},f(z)=\sum_{l=0}^{\infty}f_{l}z^{l}\in H^{2}_{n\times n}.$$

Thus it is easy to see that shift operator $S_{n\times n}$, its adjoint $S_{n\times n}^{\ast}$ and $\Delta_{n\times n}$ satisfy the identities

$$S_{n\times n}^{\ast}S_{n\times n}=I,\quad\Delta_{n\times n}=I-S_{n\times n}S_{n\times n}^{\ast}.$$

where $(\mathbb{E}_{kj}\otimes\mathbb{E}_{kj})$ denotes the rank-one operator. For simplicity, we will also use the shorthand notation

$$S=S_{n\times n},\qquad\Delta=\Delta_{n\times n}.$$

The corresponding shift operators on other vector- or matrix-valued Hardy spaces are defined in the same manner; in particular, we use $S_{N\times 1}$ for the shift on the $N$-dimensional vector-valued Hardy space.

For later use, we introduce the right and left shifted Hankel operators

$$K^{(r)}_{U}:=H^{(r)}_{S^{\ast}U},\quad K^{(l)}_{U}:=H^{(l)}_{S^{\ast}U}$$

with domains

$$\operatorname{Dom}K_{U}^{(r)}=\operatorname{Dom}H_{S^{\ast}U}^{(r)},\qquad\operatorname{Dom}K_{U}^{(l)}=\operatorname{Dom}H_{S^{\ast}U}^{(l)}.$$

### 2.3 Unbounded Hankel operators and self-adjoint products

It is well known that, for bounded Hankel operators, the adjoint of a right Hankel operator is again a right Hankel operator, and similarly for left Hankel operators. However, for unbounded operators, this fact is nontrivial. The following theorem establishes this property together with the closedness of the operators and the density of polynomials in their domains.

Define

$$\displaystyle\operatorname{Graph}\,(\Gamma^{(r)}_{U}):=\{(f,\Gamma^{(r)}_{U}(f)):f\in\operatorname{Dom}\Gamma^{(r)}_{U}\}.$$

The graph norm

$$\|f\|_{\Gamma^{(r)}_{U}}:=\left(\|f\|^{2}_{H^{2}_{n\times n}}+\|\Gamma^{(r)}_{U}(f)\|^{2}_{H^{2}_{n\times n}}\right)^{1/2}.$$

###### Theorem 2.2 (Proof deferred to Section 4.3)

Let $U\in H^{2}_{n\times n}$, and consider the right Hankel operator $\Gamma^{(r)}_{U}$ defined by (3) on the domain (5). Then:
(i) $\Gamma^{(r)}_{U}$ is closed (i.e. $\operatorname{Dom}\Gamma^{(r)}_{U}$ is closed with respect to the graph norm of $\Gamma^{(r)}_{U}$);
(ii) the set of all polynomials is dense in $\operatorname{Dom}\Gamma^{(r)}_{U}$ with respect to the graph norm;
(iii) the adjoint of $\Gamma^{(r)}_{U}$ is given by $(\Gamma^{(r)}_{U})^{\ast}=\Gamma^{(r)}_{U^{\#}}$, where $\Gamma^{(r)}_{U^{\#}}$ is defined as above with $U$ replaced by $U^{\#}$. That is, $(\Gamma^{(r)}_{U})^{\ast}\subset\Gamma^{(r)}_{U^{\#}}$ and $\Gamma^{(r)}_{U^{\#}}\subset(\Gamma^{(r)}_{U})^{\ast}$. More precisely, $(\Gamma^{(r)}_{U})^{\ast}\subset\Gamma^{(r)}_{U^{\#}}$ means that $\operatorname{Dom}(\Gamma^{(r)}_{U})^{\ast}\subset\text{Dom}\,\Gamma^{(r)}_{U^{\#}}$ and $(\Gamma^{(r)}_{U})^{\ast}h=\Gamma^{(r)}_{U^{\#}}h$ for all $h\in\text{Dom}\,(\Gamma^{(r)}_{U})^{\ast}$.

Analogous results hold for the left Hankel operator.

###### Theorem 2.3

Let $U\in H^{2}_{n\times n}$, and consider the left Hankel operator $\Gamma^{(l)}_{U}$ defined by (4) on the domain (6). Then:
(i) $\Gamma^{(l)}_{U}$ is closed (i.e. $\operatorname{Dom}\Gamma^{(l)}_{U}$ is closed with respect to the graph norm of $\Gamma^{(l)}_{U}$);
(ii) the set of all polynomials is dense in $\operatorname{Dom}\Gamma^{(l)}_{U}$ with respect to the graph norm;
(iii) the adjoint of $\Gamma^{(l)}_{U}$ is given by $(\Gamma^{(l)}_{U})^{\ast}=\Gamma^{(l)}_{U^{\#}}$, where $\Gamma^{(l)}_{U^{\#}}$ is defined as above with $U$ replaced by $U^{\#}$.

Theorems 2.2 and 2.3 can be reformulated in terms of anti-linear Hankel operators as follows.

###### Theorem 2.4

Let $U\in H^{2}_{n\times n}$, and let $H^{(r)}_{U}$ be the right Hankel operator, defined by (8) on the domain (7); $H^{(l)}_{U}$ be the left Hankel operator, defined by (11) on the domain (10). Then:
(i) $H^{(r)}_{U}$ and $H^{(l)}_{U}$ are closed (i.e. $\operatorname{Dom}H^{(r)}_{U}$ and $\operatorname{Dom}H^{(l)}_{U}$ are closed with respect to their graph norms, respectively);
(ii) the set of all polynomials is dense in $\operatorname{Dom}H^{(r)}_{U}$ and in $\operatorname{Dom}H^{(l)}_{U}$ with respect to their graph norms, respectively;
(iii) assume that there exist $f\in H^{2}_{n\times n}$ and $h\in H^{2}_{n\times n}$ such that

$$\displaystyle\langle H^{(l)}_{U}g,f\rangle_{H^{2}_{n\times n}}=\langle h,g\rangle_{H^{2}_{n\times n}},\quad\forall g\in\operatorname{Dom}H^{(l)}_{U}.$$

Then $f\in\operatorname{Dom}H^{(r)}_{U}$ and $H^{(r)}_{U}f=h$;
(iv) assume that there exist $g\in H^{2}_{n\times n}$ and $h_{0}\in H^{2}_{n\times n}$ such that

$$\langle H_{U}^{(r)}f,g\rangle_{H^{2}_{n\times n}}=\langle h_{0},f\rangle_{H^{2}_{n\times n}},\quad\forall f\in\operatorname{Dom}H_{U}^{(r)}.$$

Then $g\in\operatorname{Dom}H_{U}^{(l)}$ and $H_{U}^{(l)}g=h_{0}$.

Proof. Parts (i) and (ii) follow immediately from Theorems 2.2 and 2.3. The proof of part (iv) is omitted, as it is similar to that of part (iii). Therefore, only part (iii) requires proof.

Rewriting the hypothesis of (iii) in terms of the linear Hankel operators, we have

$$\displaystyle\langle\Gamma^{(l)}_{U}g^{\#},f\rangle_{H^{2}_{n\times n}}=\langle h,g\rangle_{H^{2}_{n\times n}},\quad\forall g^{\#}\in\operatorname{Dom}\Gamma^{(l)}_{U}.$$

Moreover,

$$\displaystyle\langle h,g\rangle_{H^{2}_{n\times n}} \displaystyle=\int_{\mathbb{T}}\operatorname{tr}(h(z)g(z)^{\ast})d\lambda(z)$$

$$\displaystyle=\int_{\mathbb{T}}\operatorname{tr}(g(z)^{\ast}h(z))d\lambda(z)$$

$$\displaystyle=\int_{\mathbb{T}}\operatorname{tr}(g(\overline{z})^{\ast}h(\overline{z}))d\lambda(z)$$

$$\displaystyle=\langle g^{\#},h^{\#}\rangle_{H^{2}_{n\times n}},$$

so that (13) becomes

$$\displaystyle\langle\Gamma^{(l)}_{U}g^{\#},f\rangle_{H^{2}_{n\times n}}=\langle g^{\#},h^{\#}\rangle_{H^{2}_{n\times n}},\quad\forall g^{\#}\in\operatorname{Dom}\Gamma^{(l)}_{U}.$$

This means that $f\in\operatorname{Dom}(\Gamma^{(l)}_{U})^{\ast}$ and $(\Gamma^{(l)}_{U})^{\ast}f=h^{\#}$. By Theorem 2.3(iii), it follows that $f\in\operatorname{Dom}\Gamma^{(l)}_{U^{\#}}$ and $\Gamma^{(l)}_{U^{\#}}f=h^{\#}$. Applying the conjugation operator $\#$ to this identity yields

$$f^{\#}\in\operatorname{Dom}\Gamma^{(r)}_{U},\quad\Gamma^{(r)}_{U}f^{\#}=h.$$

Equivalently,

$$f\in\operatorname{Dom}H^{(r)}_{U},\quad H^{(r)}_{U}f=h,$$

which proves the claim.

The proof of Theorem 2.4 is complete.

To prove Lemma 2.6, we recall the following classical result of von Neumann.

###### Lemma 2.5 (von Neumann)

[23, Theorem X.25] Let $T:\text{Dom }(T)\subseteq G\rightarrow H$ be a closed densely defined operator between Hilbert spaces $G,H$. Then the operator $T^{\ast}T$ is self-adjoint on its domain

$$\text{Dom }(T^{\ast}T)=\{x\in\text{Dom }(T):Tx\in\text{Dom }(T^{\ast})\},$$

and is also densely defined in $G$.

We can now establish the self-adjointness of the product of the anti-linear Hankel operators $H_{U}^{(r)}H_{U}^{(l)}$.

###### Lemma 2.6

For $U\in H^{2}_{n\times n}$, the operator

$$H_{U}^{(r)}H_{U}^{(l)}$$

is a densely defined self-adjoint operator with domain

$$\operatorname{Dom}(H_{U}^{(r)}H_{U}^{(l)})=\{g\in\operatorname{Dom}H_{U}^{(l)}:H_{U}^{(l)}g\in\operatorname{Dom}H_{U}^{(r)}\}.$$

Proof. By Theorem 2.2(i)-(iii), the linear right Hankel operator $\Gamma_{U}^{(r)}$ is densely defined and closed, and the adjoint of $\Gamma^{(r)}_{U}$ is the Hankel operator $\Gamma^{(r)}_{U^{\#}}$, that is,

$$(\Gamma^{(r)}_{U})^{\ast}=\Gamma^{(r)}_{U^{\#}}$$

as operators with the same domain. Moreover, by the definitions of $\mathcal{C}$ and $U^{\#}=JU^{\ast}$, we have

$$\mathcal{C}\Gamma_{U}^{(l)}\mathcal{C}=\Gamma_{U^{\#}}^{(r)}.$$

Consequently,

$$H^{(r)}_{U}H^{(l)}_{U}=\Gamma^{(r)}_{U}\mathcal{C}\Gamma^{(l)}_{U}\mathcal{C}=\Gamma^{(r)}_{U}\Gamma^{(r)}_{U^{\#}}=\Gamma^{(r)}_{U}(\Gamma^{(r)}_{U})^{\ast}.$$

Therefore, it suffices to study the operator $\Gamma_{U}^{(r)}(\Gamma_{U}^{(r)})^{\ast}$.

By von Neumann’s theorem (Lemma 2.5), $\Gamma_{U}^{(r)}(\Gamma_{U}^{(r)})^{\ast}$ is a densely defined self-adjoint operator with

$$\operatorname{Dom}\Gamma_{U}^{(r)}(\Gamma_{U}^{(r)})^{\ast}=\left\{g\in\operatorname{Dom}(\Gamma_{U}^{(r)})^{\ast}:(\Gamma_{U}^{(r)})^{\ast}g\in\operatorname{Dom}\Gamma_{U}^{(r)}\right\}.$$

By the operator identity above,

$$\operatorname{Dom}(H_{U}^{(r)}H_{U}^{(l)})=\left\{g\in\operatorname{Dom}H_{U}^{(l)}:H_{U}^{(l)}g\in\operatorname{Dom}H_{U}^{(r)}\right\}.$$

Therefore, $H_{U}^{(r)}H_{U}^{(l)}$ is also a densely defined self-adjoint operator.

To establish the strong resolvent convergence of $H^{(r)}_{U}H^{(l)}_{U}$, which will be given in Theorem 2.9, we first recall the notion of strong resolvent convergence.

###### Definition 2.7

[22, Theorem VIII.19] Let $\{A_{k}\}_{k\in\mathbb{N}}$ be a sequence of self-adjoint operators on the Hilbert space $X$, and let $A$ be a self-adjoint operator on $X$. The sequence $\{A_{k}\}$ is said to converge to $A$ in the strong resolvent sense if for all $\lambda\in\mathbb{C}$ with $\operatorname{Im}\lambda\neq 0$, the resolvent sequence $\{(A_{k}-\lambda\,I)^{-1}\}$ converges to $(A-\lambda\,I)^{-1}$ in the strong operator topology on $B(X)$; that is, for every $f\in X$,

$$\left\|(A_{k}-\lambda\,I)^{-1}f-(A-\lambda\,I)^{-1}f\right\|_{X}\rightarrow 0\quad\text{as }k\rightarrow\infty.$$

The following standard consequence of strong resolvent convergence will be used below.

###### Lemma 2.8

[22, Theorem VIII.20] Let $\{A_{k}\}_{k\in\mathbb{N}}$ and $A$ be self-adjoint operators on the Hilbert space $X$. If $A_{k}\rightarrow A$ in the strong resolvent sense and $\varphi$ is a bounded continuous function, then

$$\varphi(A_{k})f\rightarrow\varphi(A)f$$

for all $f\in X$.

We now apply this framework to anti-linear Hankel operators and establish the following strong resolvent convergence result.

###### Theorem 2.9 (Proof deferred to Section 6)

Let $\{U_{k}\}_{k=1}^{\infty}$ be a sequence of elements of $H^{2}_{n\times n}$ with $\|U_{k}-U\|_{H^{2}_{n\times n}}\rightarrow 0$ as $k\rightarrow\infty$. Then

$$H_{U_{k}}^{(r)}H_{U_{k}}^{(l)}\rightarrow H_{U}^{(r)}H_{U}^{(l)}$$

in the strong resolvent sense.

### 2.4 Solutions of cubic matrix Szegő equation

In this subsection, we recall two fundamental results on the cubic matrix Szegő equation (1) from [27]: the Lax pair formulation (Theorem 2.11) and the explicit formula for the flow map (Theorem 2.12). The latter is stated for initial data in $\mathcal{H}_{+}^{s}(\mathbb{T},\mathbb{C}^{n\times n}),\;s>1/2$. In Section 2, this explicit formula will be extended to the larger space $H^{2}_{n\times n}$, where it will play a central role in the proof of our main result.

For the reader’s convenience, we provide detailed proofs of these two theorems in Appendix A.2. Although these results are covered by the more general framework of [27], our more specialized setting involves simpler notation, allowing for a more direct proof. The proof of the Lax pair identities is obtained by adapting the arguments used for the cubic scalar Szegő equation (2) in [8] to the matrix-valued setting, while the proof of Sun’s explicit formula follows the argument in [27], rewritten in our notation and setting.

###### Remark 2.10

The results in [27] are established for arbitrary dimensions $M,N,d\in\mathbb{N}_{+}$. Throughout this paper, we work with the square case $M=d=N=n$, which is sufficient for our purposes.

In the following theorem, let $U=U(t,z)\in C^{\infty}(\mathbb{R}\times\mathbb{T},\mathcal{H}_{+}^{s}(\mathbb{T},\mathbb{C}^{n\times n}))$ with $s>1/2$. The anti-linear Hankel operators introduced in [27] are bounded on $H^{2}_{n\times n}$, and hence have no domain issues. Moreover, they coincide with the anti-linear Hankel operators defined above.

###### Theorem 2.11

[27, Theorem 1.3] Let $U=U(t,z)\in C^{\infty}(\mathbb{R}\times\mathbb{T},\mathcal{H}^{s}_{+}(\mathbb{T},\mathbb{C}^{n\times n}))$, $s>1/2$, be a solution of (1). Then

$$\displaystyle\frac{d}{dt}(H^{(r)}_{U}H^{(l)}_{U})=i[H^{(r)}_{U}H^{(l)}_{U},T^{(r)}_{UU^{\ast}}];$$

$$\displaystyle\frac{d}{dt}(H^{(l)}_{U}H^{(r)}_{U})=i[H^{(l)}_{U}H^{(r)}_{U},T^{(l)}_{U^{\ast}U}];$$

$$\displaystyle\frac{d}{dt}(K^{(r)}_{U}K^{(l)}_{U})=i[K^{(r)}_{U}K^{(l)}_{U},T^{(r)}_{UU^{\ast}}];$$

$$\displaystyle\frac{d}{dt}(K^{(l)}_{U}K^{(r)}_{U})=i[K^{(l)}_{U}K^{(r)}_{U},T^{(l)}_{U^{\ast}U}].$$

###### Theorem 2.12

[27, Theorem 1.6] Let $U=U(0,z)\in\mathcal{H}^{s}_{+}(\mathbb{T},\mathbb{C}^{n\times n}),\,s>1/2$, and let $U(t,z)\in C(\mathbb{R},\allowbreak\mathcal{H}^{s}_{+}(\mathbb{T},\mathbb{C}^{n\times n}))$ be the solution of equation (1) with initial data $U$. For $|z|<1,$ we have

$$\displaystyle\underline{U}(t,z) \displaystyle=\Delta\left((I-ze^{-itH^{(r)}_{U}H^{(l)}_{U}}e^{itK^{(r)}_{U}K^{(l)}_{U}}S^{\ast})^{-1}e^{-itH^{(r)}_{U}H^{(l)}_{U}}(U)\right)$$

$$\displaystyle=\Delta\left((I-ze^{-itH^{(l)}_{U}H^{(r)}_{U}}e^{itK^{(l)}_{U}K^{(r)}_{U}}S^{\ast})^{-1}e^{-itH^{(l)}_{U}H^{(r)}_{U}}(U)\right),$$

where $\underline{U}(t,z)$ denotes the Poisson integral of $U(t,\cdot)$, which is holomorphic on the unit disk $\mathbb{D}$.

### 2.5 Extension of the flow map to $H^{2}_{n\times n}$

By Lemma 2.6, applied to $U$ and $S^{\ast}U$, the operators

$$H_{U}^{(r)}H_{U}^{(l)}\quad\text{and}\quad K_{U}^{(r)}K_{U}^{(l)}$$

are densely defined self-adjoint operators. Hence, by Stone’s theorem [1, Theorem X.5.6],

$$\{e^{-itH_{U}^{(r)}H_{U}^{(l)}}\}_{t\in\mathbb{R}}\quad\text{and}\quad\{e^{itK_{U}^{(r)}K_{U}^{(l)}}\}_{t\in\mathbb{R}}$$

are unitary groups on $H^{2}_{n\times n}$ . Similarly, by the same argument, together with Theorem 2.3, the operators

$$H_{U}^{(l)}H_{U}^{(r)}\quad\text{and}\quad K_{U}^{(l)}K_{U}^{(r)}$$

are also densely defined self-adjoint operators. Moreover, since $S^{\ast}$ is a contraction and the exponential operators are unitary, both

$$e^{-itH_{U}^{(r)}H_{U}^{(l)}}e^{itK_{U}^{(r)}K_{U}^{(l)}}S^{\ast}\quad\text{and}\quad e^{-itH_{U}^{(l)}H_{U}^{(r)}}e^{itK_{U}^{(l)}K_{U}^{(r)}}S^{\ast}$$

are contractions. Therefore, $(\mathcal{W}(t)U)(z)$ is well-defined and holomorphic for $|z|<1$.

This enables us to extend the formula in Theorem 2.13, initially defined for $U\in\mathcal{H}_{+}^{s}(\mathbb{T},\mathbb{C}^{n\times n}),\quad s>1/2$ to all $U\in H^{2}_{n\times n}.$ This extension constitutes one of the key parts in the proof of our main result.

For the cubic matrix Szegő equation (1) with initial data $U(0,z)=U\in H^{2}(\mathbb{T},\mathbb{C}^{n\times n})$, we denote the corresponding extended solution at time $t$ by $\mathcal{W}(t)U$. We state this formally as the following theorem.

Furthermore, we can regard $(W(t)U)(z)$ as an element of $H^{2}(\mathbb{D},C^{n\times n})$, i.e. as a matrix-valued analytic function on the unit disk rather than merely a boundary function on the unit circle.

###### Theorem 2.13

The flow map $\mathcal{W}(t)$ of the cubic matrix Szegő equation (1) can be extended to the whole $H_{n\times n}^{2}.$ More precisely, for initial data $U\in H_{n\times n}^{2}$,

$$\displaystyle(\mathcal{W}(t)U)(z) \displaystyle=\Delta\left((I-ze^{-itH_{U}^{(l)}H_{U}^{(r)}}e^{itK_{U}^{(l)}K_{U}^{(r)}}S^{\ast})^{-1}e^{-itH_{U}^{(l)}H_{U}^{(r)}}(U)\right)$$

$$\displaystyle=\Delta\left((I-ze^{-itH_{U}^{(r)}H_{U}^{(l)}}e^{itK_{U}^{(r)}K_{U}^{(l)}}S^{\ast})^{-1}e^{-itH_{U}^{(r)}H_{U}^{(l)}}(U)\right)$$

where $z\in\mathbb{D}$.

We remark that formula (15) in Theorem 2.13 serves as the starting point for the proof of Theorem 1.1. We next introduce a pair of isometries that play a central role in the proof.

### 2.6 Wold decomposition and the pure part of the isometry $\Omega^{(l)}$

An isometry $\Omega$ on a Hilbert space is said to be pure if $\Omega$ is not unitary on any of its invariant subspaces. The dimension of $\mathrm{Ran}(I-\Omega\Omega^{\ast})$ is called the multiplicity of $\Omega.$ The following result is the Wold decomposition of an isometry (see, e.g., [14], [18, Theorem I.1.1]) in the case the pure part is of finite multiplicity.

###### Theorem 2.14 (Wold decomposition)

Let $\Omega$ be an arbitrary isometry on a Hilbert space $X$ with $\dim\mathrm{Ran}\allowbreak(I-\Omega\Omega^{\ast})=j.$ Then $X$ can be represented as an orthogonal sum $X=X_{\mathrm{u}}\oplus X_{\mathrm{pure}}$, s.t.

$$\Omega=\begin{pmatrix}\Omega_{\mathrm{u}}&0\\ 0&\Omega_{\mathrm{pure}}\end{pmatrix}\quad\text{on}\quad X_{\mathrm{u}}\oplus X_{\mathrm{pure}},$$

where $\Omega_{\mathrm{u}}$ is unitary and $\Omega_{\mathrm{pure}}$ is a pure isometry. Moreover, let $\{q_{k}:1\leq k\leq j\}$ be an orthonormal basis of $\mathrm{Ran}(I-\Omega\Omega^{\ast})$. Then $X_{\mathrm{pure}}$ coincides with the closed linear span of $\{\Omega^{l}q_{k}:1\leq k\leq j,l\geq 0\}$ and $\Omega_{\mathrm{pure}}$ is unitarily equivalent to the shift operator $S_{j\times 1}$ on $H^{2}(\mathbb{T},\mathbb{C}^{j\times 1})$. In particular, $\{\Omega^{m}q_{k}:1\leq k\leq j,m\geq 0\}$ forms an orthonormal basis of $X_{\mathrm{pure}}$.

From now on, for $U\in H^{2}_{n\times n}$ and $t\in\mathbb{R}$. Set

$$\displaystyle\Omega^{(r)} \displaystyle:=e^{itH_{U}^{(r)}H_{U}^{(l)}}Se^{-itK_{U}^{(r)}K_{U}^{(l)}}:H^{2}_{n\times n}\to H^{2}_{n\times n},$$

$$\displaystyle Q^{(r)} \displaystyle:=\{q^{(r)}_{kj}:1\leq k,j\leq n\},\text{ where}\quad q^{(r)}_{kj}=e^{itH_{U}^{(r)}H_{U}^{(l)}}\mathbb{E}_{kj}.$$

Similarly, let

$$\displaystyle\Omega^{(l)} \displaystyle:=e^{itH^{(l)}_{U}H^{(r)}_{U}}Se^{-itK^{(l)}_{U}K^{(r)}_{U}}:H^{2}_{n\times n}\to H^{2}_{n\times n},$$

$$\displaystyle Q^{(l)} \displaystyle:=\{q^{(l)}_{kj}:1\leq k,j\leq n\},\text{ where}\quad q^{(l)}_{kj}=e^{itH_{U}^{(l)}H_{U}^{(r)}}\mathbb{E}_{kj}.$$

It is clear that $\Omega^{(r)}$ and $\Omega^{(l)}$ are isometries on $H^{2}_{n\times n}$, since they are the product of unitary operators and the shift isometry $S$.

Directly computing, thus,

$$\displaystyle I-\Omega^{(l)}\left(\Omega^{(l)}\right)^{\ast} \displaystyle=I-e^{itH_{U}^{(l)}H_{U}^{(r)}}SS^{\ast}e^{-itH_{U}^{(l)}H_{U}^{(r)}}=I-e^{itH_{U}^{(l)}H_{U}^{(r)}}\left(I-\Delta\right)e^{-itH_{U}^{(l)}H_{U}^{(r)}}$$

$$\displaystyle=e^{itH_{U}^{(l)}H_{U}^{(r)}}\Delta e^{-itH_{U}^{(l)}H_{U}^{(r)}}$$

$$\displaystyle=\sum_{k,j=1}^{n}(e^{itH_{U}^{(l)}H_{U}^{(r)}}\mathbb{E}_{kj}\otimes e^{itH_{U}^{(l)}H_{U}^{(r)}}\mathbb{E}_{kj})$$

$$\displaystyle=\sum_{k,j}q^{(l)}_{kj}\otimes q^{(l)}_{kj}$$

and $\|q^{(l)}_{kj}\|_{H^{2}_{n\times n}}=1$ (compare with (12)).

We apply the Wold decomposition to the isometry $\Omega^{(l)}$ and write $H^{2}_{n\times n}=X^{(l)}_{\mathrm{u}}\oplus X^{(l)}_{\mathrm{pure}}$, where $\Omega^{(l)}=\Omega^{(l)}_{\mathrm{u}}\oplus\Omega^{(l)}_{\mathrm{pure}}.$ It follows from (17) that

$$\displaystyle\mathrm{Ran}\left(I-\Omega^{(l)}\left(\Omega^{(l)}\right)^{\ast}\right) \displaystyle=\operatorname{span}Q^{(l)},$$

$$\displaystyle X^{(l)}_{\mathrm{pure}} \displaystyle={\textstyle\bigoplus_{n=0}^{\infty}}\left(\Omega^{(l)}\right)^{m}\mathrm{Ran}\left(I-\Omega^{(l)}\left(\Omega^{(l)}\right)^{\ast}\right)=\overline{\left\{\left(\Omega^{(l)}\right)^{m}Q^{(l)}:m\geq 0\right\}}.$$

Hence $\Omega^{(l)}_{\mathrm{pure}}$ is unitarily equivalent to $S$ on $H^{2}_{n\times n}.$

Similarly, for $\Omega^{(r)}$, we also have

$$\displaystyle X^{(r)}_{\mathrm{pure}} \displaystyle={\textstyle\bigoplus_{n=0}^{\infty}}\left(\Omega^{(r)}\right)^{m}\mathrm{Ran}\left(I-\Omega^{(r)}\left(\Omega^{(r)}\right)^{\ast}\right)=\overline{\left\{\left(\Omega^{(r)}\right)^{m}Q^{(r)}:m\geq 0\right\}}.$$

The following theorem, which shows that $U$ belongs to the pure part of the isometry $\Omega^{(l)}$, will be used in the proof of Theorem 1.1.

###### Theorem 2.15 (Proof deferred to Section 5.1)

Assume that $U\in H^{2}_{n\times n}$, then $\Omega^{(l)}$ is an isometry and

$$U\in{\textstyle\bigoplus_{n=0}^{\infty}}\left(\Omega^{(l)}\right)^{m}\mathrm{Ran}\left(I-\Omega^{(l)}\left(\Omega^{(l)}\right)^{\ast}\right)=\overline{\left\{\left(\Omega^{(l)}\right)^{m}Q^{(l)}:m\geq 0\right\}},$$

where $\overline{\left\{\left(\Omega^{(l)}\right)^{m}Q^{(l)}:m\geq 0\right\}}$ denotes the closed linear span of $\left\{\left(\Omega^{(l)}\right)^{m}Q^{(l)}:m\geq 0\right\}$.

## 3 Proof of Theorem 1.1

This section proves Theorem 1.1. Part (i) contains the core argument, while parts (ii)-(iv) build on the auxiliary results stated below. However, the proof of Theorem 1.1 (i) presents the main line of argument, which relies on four auxiliary theorems in Subsection 2.

### 3.1 Proof of Theorem 1.1(i)

Before proving Theorem 1.1(i), we first establish one lemma on contractions $\Omega^{(l)}$ and $\left(\Omega^{(l)}\right)^{\ast}$.

###### Lemma 3.1

Recall the definition of $\Omega^{(l)}$. Then, for any $|z|<1$, we have

$$\displaystyle\left(I-ze^{-itH_{U}^{(l)}H_{U}^{(r)}}e^{itK_{U}^{(l)}K_{U}^{(r)}}S^{\ast}\right)^{-1}e^{-itH_{U}^{(l)}H_{U}^{(r)}}$$

$$\displaystyle=\, \displaystyle e^{-itH_{U}^{(l)}H_{U}^{(r)}}\left(I-z\left(\Omega^{(l)}\right)^{\ast}\right)^{-1}.$$

Proof. Set $\mathcal{U}:=e^{-itH_{U}^{(l)}H_{U}^{(r)}}$, which is unitary. For convenience, define

$$A:=e^{itK_{U}^{(l)}K_{U}^{(r)}}S^{\ast}e^{-itH_{U}^{(l)}H_{U}^{(r)}},\qquad B:=e^{-itH_{U}^{(l)}H_{U}^{(r)}}e^{itK_{U}^{(l)}K_{U}^{(r)}}S^{\ast}=\mathcal{U}A\mathcal{U}^{\ast}.$$

Note that

$$\displaystyle A \displaystyle=\left(\Omega^{(l)}\right)^{\ast}=\left(e^{itH^{(l)}_{U}H^{(r)}_{U}}Se^{-itK^{(l)}_{U}K^{(r)}_{U}}\right)^{\ast}$$

$$\displaystyle=e^{itK_{U}^{(l)}K_{U}^{(r)}}S^{\ast}e^{-itH_{U}^{(l)}H_{U}^{(r)}}.$$

The lemma then follows immediately from the standard identity for unitary equivalence of resolvents:

$$(I-zB)^{-1}\mathcal{U}=\mathcal{U}(I-zA)^{-1}.$$

We are now in position to prove Theorem 1.1(i).

Proof of Theorem 1.1(i): By (15) and Lemma 3.1, for a fixed $z\in\mathbb{D}$, we have

$$\displaystyle(\mathcal{W}(t)U)(z)=\Delta\left(I-ze^{-itH_{U}^{(l)}H_{U}^{(r)}}e^{itK_{U}^{(l)}K_{U}^{(r)}}S^{\ast})^{-1}e^{-itH_{U}^{(l)}H_{U}^{(r)}}(U)\right)$$

$$\displaystyle=\Delta\left(e^{-itH_{U}^{(l)}H_{U}^{(r)}}\left(I-z\left(\Omega^{(l)}\right)^{\ast}\right)^{-1}U\right)$$

$$\displaystyle=\sum_{k,j=1}^{n}\left\langle e^{-itH_{U}^{(l)}H_{U}^{(r)}}\left(I-z\left(\Omega^{(l)}\right)^{\ast}\right)^{-1}U,\mathbb{E}_{kj}\right\rangle\mathbb{E}_{kj}$$

$$\displaystyle=\sum_{k,j}\left\langle\left(I-z\left(\Omega^{(l)}\right)^{\ast}\right)^{-1}U,q^{(l)}_{kj}\right\rangle\mathbb{E}_{kj}$$

$$\displaystyle=\sum_{k,j}\left\langle\left(\sum_{m=0}^{\infty}z^{m}\left(\left(\Omega^{(l)}\right)^{\ast}\right)^{m}\right)U,q^{(l)}_{kj}\right\rangle\mathbb{E}_{kj}$$

$$\displaystyle=\sum_{m=0}^{\infty}z^{m}\sum_{k,j}\left\langle U,\left(\Omega^{(l)}\right)^{m}q^{(l)}_{kj}\right\rangle_{H^{2}_{n\times n}}\mathbb{E}_{kj}.$$

By Theorem 2.15, $U$ belongs to the closed subspace $\overline{\left\{\left(\Omega^{(l)}\right)^{m}Q^{(l)}:m\geq 0\right\}}$. Furthermore, according to the Wold decomposition (Theorem 2.14),

$$\left\{\left(\Omega^{(l)}\right)^{m}Q^{(l)}:m\geq 0\right\}$$

is an orthonormal basis of this closed subspace. Consequently, by Parseval’s identity,

$$\|U\|_{H^{2}_{n\times n}}^{2}=\sum_{m=0}^{\infty}\sum_{k,j}\left|\left\langle U,\left(\Omega^{(l)}\right)^{m}q^{(l)}_{kj}\right\rangle_{H^{2}_{n\times n}}\right|^{2}.$$

On the other hand, since $\{\mathbb{E}_{kj}z^{m}:1\leq k,j\leq n,m\geq 0\}$ forms an orthonormal basis for $H^{2}_{n\times n}$, we have

$$\displaystyle\|\mathcal{W}(t)U\|^{2}_{H^{2}_{n\times n}} \displaystyle=\left\|\sum_{m=0}^{\infty}\sum_{k,j}\left\langle U,\left(\Omega^{(l)}\right)^{m}q^{(l)}_{kj}\right\rangle_{H^{2}_{n\times n}}\mathbb{E}_{kj}z^{m}\right\|^{2}_{H^{2}_{n\times n}}$$

$$\displaystyle=\sum_{m=0}^{\infty}\sum_{k,j}\left|\left\langle U,\left(\Omega^{(l)}\right)^{m}q^{(l)}_{kj}\right\rangle_{H^{2}_{n\times n}}\right|^{2}\|\mathbb{E}_{kj}z^{m}\|^{2}_{H^{2}_{n\times n}}$$

$$\displaystyle=\|U\|_{H^{2}_{n\times n}}^{2}.$$

### 3.2 Proof of Theorem 1.1 (ii) and (iii)

Proof of Theorem 1.1(ii): Let $\|U_{k}-U\|_{H^{2}_{n\times n}}\rightarrow 0$ in $H^{2}_{n\times n}$. By Theorem 2.9 we have the strong resolvent convergence

$$H_{U_{k}}^{(r)}H_{U_{k}}^{(l)}\rightarrow H_{U}^{(r)}H_{U}^{(l)}.$$

It then follows from Lemma 2.8 that, for every bounded continuous function $\varphi$ on $\mathbb{R}$,

$$\varphi(H_{U_{k}}^{(r)}H_{U_{k}}^{(l)})\rightarrow\varphi(H_{U}^{(r)}H_{U}^{(l)})$$

in the strong operator topology. In particular, taking

$$\varphi_{t}(x)=\exp(-itx),\quad x\in\mathbb{R},$$

we obtain

$$\exp(-itH_{U_{k}}^{(r)}H_{U_{k}}^{(l)})\rightarrow\exp(-itH_{U}^{(r)}H_{U}^{(l)})$$

in the strong operator topology as $k\rightarrow\infty$.

Similarly, we have

$$\exp(-itK_{U_{k}}^{(r)}K_{U_{k}}^{(l)})\rightarrow\exp(-itK_{U}^{(r)}K_{U}^{(l)})$$

in the strong operator topology as $k\rightarrow\infty$. This yields pointwise convergence $(\mathcal{W}(t)U_{k})(z)\rightarrow(\mathcal{W}(t)U)(z)$ for all $|z|<1$, which further implies that

$$\mathcal{W}(t)U_{k}\rightarrow\mathcal{W}(t)U$$

weakly in $H^{2}_{n\times n}$. Moreover, Theorem 1.1(i) yields the conservation of the $H^{2}_{n\times n}$-norm:

$$\|\mathcal{W}(t)U_{k}\|_{H^{2}_{n\times n}}=\|U_{k}\|_{H^{2}_{n\times n}}\rightarrow\|U\|_{H^{2}_{n\times n}}=\|\mathcal{W}(t)U\|_{H^{2}_{n\times n}},$$

and so we conclude that

$$\|\mathcal{W}(t)U_{k}-\mathcal{W}(t)U\|_{H^{2}_{n\times n}}\rightarrow 0$$

as $k\rightarrow\infty$.

Next, we will prove Theorem 1.1(iii) as follows.

Proof of Theorem 1.1(iii): Let $t_{k}\rightarrow t$ as $k\rightarrow\infty$. Following the argument from the proof of part (ii), the strong convergence of the associated operators implies that $(\mathcal{W}(t_{k})U)(z)\rightarrow(\mathcal{W}(t)U)(z)$ for any $|z|<1.$ Hence, $\mathcal{W}(t_{k})U\rightarrow\mathcal{W}(t)U$ weakly in $H^{2}_{n\times n}$. Moreover, by Theorem 1.1(i),

$$\|\mathcal{W}(t_{k})U\|_{H^{2}_{n\times n}}=\|\mathcal{W}(t)U\|_{H^{2}_{n\times n}},$$

we conclude that

$$\|\mathcal{W}(t_{k})U-\mathcal{W}(t)U\|_{H^{2}_{n\times n}}\rightarrow 0$$

as $k\rightarrow\infty$.

### 3.3 Proof of Theorem 1.1(iv)

In the study of the matrix Szegő equation (1), conservation laws play an important role. In particular, the following lemmas provide the conserved quantities that will be used in the proof of Theorem 1.1(iv). These results extend the conservation laws established in the scalar case [5] to the matrix-valued setting.

###### Lemma 3.2

Assume that $U_{0}\in\mathcal{H}_{+}^{s}(\mathbb{T},\mathbb{C}^{n\times n})$ for $s>1/2$, and let $U(t)=\mathcal{W}(t)U_{0}\in C(\mathbb{R},\mathcal{H}_{+}^{s}(\mathbb{T},\mathbb{C}^{n\times n}))$ be the corresponding solution of (1). For every $\alpha\in\mathbb{N}^{+}$, set

$$J_{\alpha}(U(t))=\sum_{k,j=1}^{n}\left\langle\left(H_{U(t)}^{(r)}H_{U(t)}^{(l)}\right)^{\alpha}\mathbb{E}_{kj},\mathbb{E}_{kj}\right\rangle_{H^{2}_{n\times n}}.$$

Then

$$\frac{d}{dt}J_{\alpha}(U(t))=0,\qquad\forall\alpha\in\mathbb{N}^{+}.$$

Proof. For simplicity, we write $U$ for $U(t)$ throughout the proof. Let $\mathcal{L}:=H^{(r)}_{U}H^{(l)}_{U}$, by (14),

$$\displaystyle\frac{d}{dt}\mathcal{L}=i\left[\mathcal{L},T^{(r)}_{UU^{\ast}}\right].$$

By induction on $\alpha$, we have

$$\frac{d}{dt}\mathcal{L}^{\alpha}=i[\mathcal{L}^{\alpha},T^{(r)}_{UU^{\ast}}].$$

Using the definition of $J_{\alpha}(U)$, we have:

$$\displaystyle\frac{d}{dt}J_{\alpha}(U) \displaystyle=\sum_{k,j=1}^{n}\left\langle\frac{d}{dt}\mathcal{L}^{\alpha}\mathbb{E}_{kj},\mathbb{E}_{kj}\right\rangle$$

$$\displaystyle=i\sum_{k,j}\left\langle\left(\mathcal{L}^{\alpha}T^{(r)}_{UU^{\ast}}-T^{(r)}_{UU^{\ast}}\mathcal{L}^{\alpha}\right)\mathbb{E}_{kj},\mathbb{E}_{kj}\right\rangle$$

$$\displaystyle=i\sum_{k,j}\left(\left\langle\mathcal{L}^{\alpha}T^{(r)}_{UU^{\ast}}\mathbb{E}_{kj},\mathbb{E}_{kj}\right\rangle-\left\langle T^{(r)}_{UU^{\ast}}\mathcal{L}^{\alpha}\mathbb{E}_{kj},\mathbb{E}_{kj}\right\rangle\right).$$

We next identify the action of $T^{(r)}_{UU^{\ast}}$ on the constant matrix $\mathbb{E}_{kj}$. Indeed, $\mathcal{L}\mathbb{E}_{kj}=H^{(r)}_{U}H^{(l)}_{U}\mathbb{E}_{kj}=\mathbb{P}\left(U\left(\left(\mathbb{E}_{kj}\right)^{\ast}U\right)^{\ast}\right)=\mathbb{P}\left(UU^{\ast}\mathbb{E}_{kj}\right)=T^{(r)}_{UU^{\ast}}\mathbb{E}_{kj}$. Consequently,

$$\left\langle\mathcal{L}^{\alpha}T^{(r)}_{UU^{\ast}}\mathbb{E}_{kj},\mathbb{E}_{kj}\right\rangle=\left\langle\mathcal{L}^{\alpha+1}\mathbb{E}_{kj},\mathbb{E}_{kj}\right\rangle.$$

On the other hand, since $\mathcal{L}$ and $T^{(r)}_{UU^{\ast}}$ are self-adjoint operators on $H^{2}_{n\times n}$,

$$\displaystyle\left\langle T^{(r)}_{UU^{\ast}}\mathcal{L}^{\alpha}\mathbb{E}_{kj},\mathbb{E}_{kj}\right\rangle \displaystyle=\left\langle\mathcal{L}^{\alpha}\mathbb{E}_{kj},T^{(r)}_{UU^{\ast}}\mathbb{E}_{kj}\right\rangle$$

$$\displaystyle=\left\langle\mathcal{L}^{\alpha}\mathbb{E}_{kj},\mathcal{L}\mathbb{E}_{kj}\right\rangle$$

$$\displaystyle=\left\langle\mathcal{L}^{\alpha+1}\mathbb{E}_{kj},\mathbb{E}_{kj}\right\rangle.$$

Therefore

$$\frac{d}{dt}J_{\alpha}(U)=0.$$

The following lemma provides another conserved quantity of the flow, needed for Theorem 1.1(iv).

###### Lemma 3.3

Let $U_{0}\in\mathcal{H}_{+}^{s}(\mathbb{T},\mathbb{C}^{n\times n})$ for $s>1/2$, and let $U(t)=\mathcal{W}(t)U_{0}\in C(\mathbb{R},\mathcal{H}_{+}^{s}(\mathbb{T},\mathbb{C}^{n\times n}))$ be the corresponding solution of (1). Set

$$\mathcal{Q}(U(t))=\int_{\mathbb{T}}U(t,z)U(t,z)^{\ast}d\lambda(z).$$

Then $\mathcal{Q}(U(t))$ is conserved along the flow of (1), that is,

$$\frac{d}{dt}\mathcal{Q}(U(t))=0.$$

Proof. For simplicity, we write $U$ for $U(t)$. If we write $\Phi\in L^{2}_{n\times n}$ as $\Phi=\Phi_{+}+\Phi_{-}$, where $\Phi_{+}=\mathbb{P}(\Phi)\in H^{2}_{n\times n},$ $\Phi_{-}=(I-\mathbb{P})(\Phi)\in\overline{zH^{2}_{n\times n}},$ and since $U^{\ast}\in\overline{H^{2}_{n\times n}}$ then

$$\Phi_{-}U^{\ast}\in\overline{zH^{1}_{n\times n}},$$

has no 0-th Fourier coefficient. Hence its integral over $\mathbb{T}$ vanishes:

$$\int_{\mathbb{T}}\Phi_{-}U^{\ast}\,d\lambda(z)=0.$$

This yields

$$\displaystyle\int_{\mathbb{T}}\mathbb{P}(\Phi)U^{\ast}\,d\lambda(z)=\int_{\mathbb{T}}\Phi\,U^{\ast}\,d\lambda(z).$$

Similarly, $U(\Phi_{-})^{\ast}\in zH^{1}_{n\times n}$ has no 0-th Fourier coefficient, so

$$\int_{\mathbb{T}}U(\Phi_{-})^{\ast}d\lambda(z)=0.$$

Then

$$\displaystyle\int_{\mathbb{T}}U(\mathbb{P}(\Phi))^{\ast}\,d\lambda(z)=\int_{\mathbb{T}}U\Phi^{\ast}\,d\lambda(z).$$

Now set $\Phi=UU^{\ast}U$. By the cubic matrix Szegő equation (1), we have

$$\displaystyle\frac{d\mathcal{Q}}{dt} \displaystyle=\int_{\mathbb{T}}\left(\partial_{t}U\right)U^{\ast}d\lambda(z)+\int_{\mathbb{T}}U\left(\partial_{t}U^{\ast}\right)d\lambda(z)$$

$$\displaystyle=-i\int_{\mathbb{T}}\mathbb{P}(UU^{\ast}U)U^{\ast}d\lambda(z)+i\int_{\mathbb{T}}U(\mathbb{P}(UU^{\ast}U))^{\ast}d\lambda(z)$$

$$\displaystyle=-i\int_{\mathbb{T}}(UU^{\ast}U)U^{\ast}d\lambda(z)+i\int_{\mathbb{T}}U(UU^{\ast}U)^{\ast}d\lambda(z)\quad\text{by (\ref{pro1}), (\ref{pro2})}$$

$$\displaystyle=-i\int_{\mathbb{T}}UU^{\ast}UU^{\ast}d\lambda(z)+i\int_{\mathbb{T}}UU^{\ast}UU^{\ast}d\lambda(z)$$

$$\displaystyle=0.$$

We therefore conclude that $\frac{d}{dt}\mathcal{Q}(U(t))=0$, which means $\mathcal{Q}(U(t))$ is a conservation law of (1).

###### Remark 3.4

The conserved quantity $\mathcal{Q}(U(t))$ is a matrix-valued analogue of the $L^{2}$-mass conservation law for the cubic scalar Szegő equation (2) (see [5]). Indeed, when $n=1$, it reduces to the standard mass:

$$\mathcal{Q}(u(t))=\int_{\mathbb{T}}|u(t,z)|^{2}\,d\lambda(z)=\|u(t)\|_{L^{2}}^{2}.$$

Furthermore, in the general matrix-valued setting, taking the trace of $\mathcal{Q}(U(t))$ directly implies the conservation of the $L_{n\times n}^{2}$-norm of the solution:

$$\operatorname{tr}(\mathcal{Q}(U(t)))=\int_{\mathbb{T}}\operatorname{tr}\left(U(t,z)U(t,z)^{\ast}\right)\,d\lambda(z)=\|U(t)\|_{L_{n\times n}^{2}}^{2}.$$

Similarly, the quantity

$$\widehat{\mathcal{Q}}(U(t))=\int_{\mathbb{T}}U(t,z)^{\ast}U(t,z)d\lambda(z)$$

is also conserved along the flow of (1).

The following lemma provides an identity for self-adjoint matrix-valued functions that will be used later.

###### Lemma 3.5

Let $A\in L^{2}(\mathbb{T},\mathbb{C}^{n\times n})$ be self-adjoint, that is, $A(z)^{\ast}=A(z)$ for almost every $z\in\mathbb{T}$. Then

$$\displaystyle 2\sum_{k,j=1}^{n}\|\mathbb{P}(A\mathbb{E}_{kj})\|_{H^{2}_{n\times n}}^{2}=n\left\|A\right\|_{L^{2}_{n\times n}}^{2}+n\left\|\int_{\mathbb{T}}Ad\lambda(z)\right\|_{\mathbb{C}^{n\times n}}^{2}.$$

Proof. By the Fourier representation of the $H^{2}_{n\times n}$-norm,

$$\displaystyle\sum_{k,j}\|\mathbb{P}(A\mathbb{E}_{kj})\|_{H^{2}_{n\times n}}^{2} \displaystyle=\sum_{k,j}\sum_{m=0}^{\infty}\left\|\widehat{A\mathbb{E}_{kj}}(m)\right\|_{\mathbb{C}^{n\times n}}^{2}$$

$$\displaystyle=\sum_{k,j}\sum_{m=0}^{\infty}\left\|\widehat{A}(m)\mathbb{E}_{kj}\right\|_{\mathbb{C}^{n\times n}}^{2}$$

$$\displaystyle=\sum_{m=0}^{\infty}\operatorname{tr}\left(\widehat{A}(m)\left(\sum_{k,j}\mathbb{E}_{kj}(\mathbb{E}_{kj})^{\ast}\right)\left(\widehat{A}(m)\right)^{\ast}\right)$$

$$\displaystyle=\sum_{m=0}^{\infty}n\left\|\widehat{A}(m)\right\|_{\mathbb{C}^{n\times n}}^{2}.$$

Here, the above equality follows from the identity

$$\sum_{k,j}\mathbb{E}_{kj}(\mathbb{E}_{kj})^{\ast}=nI_{n},$$

where $I_{n}$ denotes the $n\times n$ identity matrix.

Since $A$ is self-adjoint, its Fourier coefficients satisfy

$$\widehat{A}(-m)=\widehat{A}(m)^{\ast},\qquad m\in\mathbb{Z}.$$

Moreover,

$$\|\widehat{A}(-m)\|_{\mathbb{C}^{n\times n}}=\|\widehat{A}(m)\|_{\mathbb{C}^{n\times n}},$$

and hence

$$\displaystyle 2\sum_{m=0}^{\infty}\left\|\widehat{A}(m)\right\|_{\mathbb{C}^{n\times n}}^{2} \displaystyle=\sum_{m=-\infty}^{\infty}\left\|\widehat{A}(m)\right\|_{\mathbb{C}^{n\times n}}^{2}+\left\|\widehat{A}(0)\right\|_{\mathbb{C}^{n\times n}}^{2}$$

$$\displaystyle=\left\|A\right\|_{L^{2}_{n\times n}}^{2}+\left\|\int_{\mathbb{T}}Ad\lambda(z)\right\|_{\mathbb{C}^{n\times n}}^{2}.$$

Combining the above identities gives the desired result.

Having established the above conservation laws and the auxiliary identity, we now turn to the proof of part (iv) of Theorem 1.1. Compared with the scalar case in [10], the main new ingredient is the identity (21) below.

Proof of Theorem 1.1(iv): Assume first that $UU^{\ast}\in L^{2}_{n\times n}$. We will show that the $L^{2}$-norm of $UU^{\ast}$ is preserved by the flow. The first step is to recover this quantity from the second derivative of the resolvent functional $J(x,U)$ at $x=0_{+}$.

For every $U\in H^{2}_{n\times n}$ and $x\geq 0$, define

$$\displaystyle J(x,U):=\sum_{k,j=1}^{n}\langle(I+xH^{(r)}_{U}H^{(l)}_{U})^{-1}\mathbb{E}_{kj},\mathbb{E}_{kj}\rangle_{H^{2}_{n\times n}}.$$

For each fixed $U$, the function $x\mapsto J(x,U)$ is of class $C^{\infty}$ on $(0,\infty)$ with

$$\displaystyle\partial_{x}J(x,U)$$

$$\displaystyle=-\sum_{k,j}\langle(I+xH^{(r)}_{U}H^{(l)}_{U})^{-1}H^{(r)}_{U}H^{(l)}_{U}(I+xH^{(r)}_{U}H^{(l)}_{U})^{-1}\mathbb{E}_{kj},\mathbb{E}_{kj}\rangle$$

$$\displaystyle=-\sum_{k,j}\langle H^{(l)}_{U}(I+xH^{(r)}_{U}H^{(l)}_{U})^{-1}\mathbb{E}_{kj},H^{(l)}_{U}(I+xH^{(r)}_{U}H^{(l)}_{U})^{-1}\mathbb{E}_{kj}\rangle$$

$$\displaystyle=-\sum_{k,j}\|H^{(l)}_{U}(I+xH^{(r)}_{U}H^{(l)}_{U})^{-1}\mathbb{E}_{kj}\|^{2}.$$

Furthermore, for $x>0$, we have

$$\displaystyle\partial^{2}_{x}J(x,U)$$

$$\displaystyle=2\sum_{k,j}\langle(H^{(r)}_{U}H^{(l)}_{U})^{2}(I+xH^{(r)}_{U}H^{(l)}_{U})^{-3}\mathbb{E}_{kj},\mathbb{E}_{kj}\rangle$$

$$\displaystyle=2\sum_{k,j}\|H^{(r)}_{U}H^{(l)}_{U}(I+xH^{(r)}_{U}H^{(l)}_{U})^{-3/2}\mathbb{E}_{kj}\|^{2}$$

$$\displaystyle=2\sum_{k,j}\|H^{(r)}_{U}(I+xH^{(l)}_{U}H^{(r)}_{U})^{-3/2}H^{(l)}_{U}\mathbb{E}_{kj}\|^{2}$$

$$\displaystyle=2\sum_{k,j}\|H^{(r)}_{U}(I+xH^{(l)}_{U}H^{(r)}_{U})^{-3/2}\left((\mathbb{E}_{kj})^{\ast}U\right)\|^{2}.$$

Observe that $(\mathbb{E}_{kj})^{\ast}U\in\operatorname{Dom}H^{(r)}_{U}$ for all $k,j$ if and only if

$$\displaystyle\sup_{\begin{subarray}{c}x>0\end{subarray}}\sum_{k,j}\|H^{(r)}_{U}(I+xH^{(l)}_{U}H^{(r)}_{U})^{-3/2}\left((\mathbb{E}_{kj})^{\ast}U\right)\|^{2}_{H^{2}_{n\times n}}<\infty,$$

Equivalently, this condition holds if and only if the second derivative $\partial^{2}_{x}J(x,U)$ remains bounded as $x\to 0_{+}$, and in this case the identity

$$\displaystyle\partial^{2}_{x}J(0_{+},U)=2\sum_{k,j}\|H^{(r)}_{U}\left((\mathbb{E}_{kj})^{\ast}U\right)\|^{2}$$

holds.

Next step, we will show that the identity (21) holds.

By the definition of $\operatorname{Dom}H^{(r)}_{U}$,

$$(\mathbb{E}_{kj})^{\ast}U\in\operatorname{Dom}H^{(r)}_{U}\quad\text{if and only if}\quad\mathbb{P}\left(U\cdot\left((\mathbb{E}_{kj})^{\ast}U\right)^{\ast}\right)\in H^{2}_{n\times n}.$$

Consequently, by Lemma 3.5,

$$\displaystyle 2\sum_{k,j}\left\|H^{(r)}_{U}\left((\mathbb{E}_{kj})^{\ast}U\right)\right\|_{H^{2}_{n\times n}}^{2} \displaystyle=2\sum_{k,j}\left\|\mathbb{P}\left(U\left((\mathbb{E}_{kj})^{\ast}U\right)^{\ast}\right)\right\|_{H^{2}_{n\times n}}^{2}$$

$$\displaystyle=2\sum_{k,j}\|\mathbb{P}(UU^{\ast}\mathbb{E}_{kj})\|_{H^{2}_{n\times n}}^{2}$$

$$\displaystyle=n\|UU^{\ast}\|_{L^{2}_{n\times n}}^{2}+n\left\|\int_{\mathbb{T}}UU^{\ast}d\lambda(z)\right\|_{\mathbb{C}^{n\times n}}^{2}.$$

And in this case, $(\mathbb{E}_{kj})^{\ast}U\in\text{Dom}H^{(r)}_{U}$ for all $k,j$ if and only if $UU^{\ast}\in L^{2}_{n\times n}$.

Thus we conclude that $UU^{\ast}\in L^{2}_{n\times n}$ if and only if the second derivative $\partial_{x}^{2}J(x,U)$ remains bounded as $x\rightarrow 0_{+}$, and in this case

$$\partial^{2}_{x}J(0_{+},U)=n\|UU^{\ast}\|_{L^{2}_{n\times n}}^{2}+n\left\|\int_{\mathbb{T}}UU^{\ast}d\lambda(z)\right\|_{\mathbb{C}^{n\times n}}^{2}.$$

Furthermore, for initial data $U\in\mathcal{H}_{+}^{s}(\mathbb{T},\mathbb{C}^{n\times n})$, $s>1/2$, the corresponding solution

$$\mathcal{W}(t)U\in C(\mathbb{R},\mathcal{H}_{+}^{s}(\mathbb{T},\mathbb{C}^{n\times n}))$$

satisfies, by the Lax pair structure, that $J(x,\mathcal{W}(t)U)$ is a conservation law of the cubic matrix Szegő equation (1); see Lemma 3.2. Hence,

$$J(x,\mathcal{W}(t)U)=J(x,U)$$

for all sufficiently small $x>0$. Moreover, Lemma 3.3 gives the conservation law

$$\int_{\mathbb{T}}(\mathcal{W}(t)U)(\mathcal{W}(t)U)^{\ast}d\lambda(z)=\int_{\mathbb{T}}UU^{\ast}d\lambda(z).$$

We next extend this conservation property to general $H^{2}_{n\times n}$ data. If $U_{k}\rightarrow U$ in $H^{2}_{n\times n}$, then Theorem 2.9 gives

$$H_{U_{k}}^{(r)}H_{U_{k}}^{(l)}\rightarrow H_{U}^{(r)}H_{U}^{(l)}$$

in the strong resolvent sense. Consequently, for each fixed $x>0$, the map $U\mapsto J(x,U)$ from $H^{2}_{n\times n}$ to $\mathbb{C}$ is continuous. Combining this continuity with Theorem 1.1(ii), we obtain,

$$J(x,\mathcal{W}(t)U)=J(x,U),\quad U\in H^{2}_{n\times n}.$$

Now assume that $UU^{\ast}\in L^{2}_{n\times n}$. By identity (21), the above two conservation laws imply that

$$(\mathcal{W}(t)U)(\mathcal{W}(t)U)^{\ast}\in L^{2}_{n\times n}$$

and moreover,

$$\displaystyle\|(\mathcal{W}(t)U)(\mathcal{W}(t)U)^{\ast}\|_{L^{2}_{n\times n}}^{2} \displaystyle=\partial^{2}_{x}J(0_{+},\mathcal{W}(t)U)-n\left\|\int_{\mathbb{T}}\left(\mathcal{W}(t)U\right)\left(\mathcal{W}(t)U\right)^{\ast}d\lambda(z)\right\|_{\mathbb{C}^{n\times n}}^{2}$$

$$\displaystyle=\partial^{2}_{x}J(0_{+},U)-n\left\|\int_{\mathbb{T}}UU^{\ast}d\lambda(z)\right\|_{\mathbb{C}^{n\times n}}^{2}$$

$$\displaystyle=\|UU^{\ast}\|_{L^{2}_{n\times n}}^{2}.$$

This completes the proof of Theorem 1.1(iv).

## 4 Proof of the basic properties of the right Hankel operator

This section is devoted to proving Theorem 2.2. The argument relies on the commutation relation for the right Hankel operator $\Gamma_{U}^{(r)}$, which implies that its graph is invariant under $S\oplus S^{\ast}$. This allows us to apply the description of the invariant subspaces of $S_{E}\oplus S_{F}^{\ast}$ on the vector-valued Hardy space $H^{2}_{E}\oplus H^{2}_{F}$ established by Gu and Luo [13].

### 4.1 The commutation relation and the graph of $\Gamma^{(r)}_{U}$

The following lemma establishes a commutation relation that reflects the invariance of the underlying Hardy spaces. This relation is crucial for proving Theorem 2.2.

###### Lemma 4.1

Let $U\in H^{2}_{n\times n}$, and let $\Gamma^{(r)}_{U}$ be the right Hankel operator, defined by (3) on the domain (5). Then $\Gamma^{(r)}_{U}$ satisfies the following commutation relation

$$\displaystyle\Gamma^{(r)}_{U}S=S^{\ast}\Gamma^{(r)}_{U}.$$

The above formula exactly meaning: for any $f\in\operatorname{Dom}\Gamma^{(r)}_{U}$, we have $Sf\in\operatorname{Dom}\Gamma^{(r)}_{U}$ and $\Gamma^{(r)}_{U}Sf=S^{\ast}\Gamma^{(r)}_{U}f$. This commutation relation can be verified directly on the domain (for more details, see V. Peller [19, Page 71]).

The commutation relation also holds for the left Hankel operator.

###### Lemma 4.2

Let $U\in H^{2}_{n\times n}$, and let $\Gamma^{(l)}_{U}$ be the left Hankel operator, defined by (4) on the domain (6). Then $\Gamma^{(l)}_{U}$ satisfies the following commutation relation

$$\Gamma^{(l)}_{U}S=S^{\ast}\Gamma^{(l)}_{U}.$$

We also establish the following two commutation relations.

By Lemma 4.1, we have, for any $f\in\operatorname{Dom}H^{(r)}_{U}$,

$$\displaystyle S^{\ast}H^{(r)}_{U}f \displaystyle=S^{\ast}\,\Gamma^{(r)}_{U}f^{\#}\overset{\text{by}(\ref{commutation relation})}{=}\Gamma^{(r)}_{U}(Sf^{\#})$$

$$\displaystyle=\mathbb{P}(U\overline{z}(f)^{\ast})$$

$$\displaystyle=\Gamma^{(r)}_{U}(Sf)^{\#}=H^{(r)}_{U}(Sf).$$

Thus the right shifted Hankel operator $K^{(r)}_{U}:=H^{(r)}_{S^{\ast}U}$ can be alternatively written as

$$\displaystyle K^{(r)}_{U}=S^{\ast}H^{(r)}_{U}=H^{(r)}_{U}S$$

on $\operatorname{Dom}H^{(r)}_{U}$, and the left shifted Hankel operator $K^{(l)}_{U}:=H^{(l)}_{S^{\ast}U}$ can be written as

$$\displaystyle K^{(l)}_{U}=S^{\ast}H^{(l)}_{U}=H^{(l)}_{U}S$$

on $\operatorname{Dom}H^{(l)}_{U}$. Moreover,

$$\operatorname{Dom}K^{(r)}_{U}=\operatorname{Dom}H^{(r)}_{U},\qquad\text{Dom}\,K^{(l)}_{U}=\operatorname{Dom}H^{(l)}_{U}.$$

Next, our proof of Theorem 2.2 is based on the following observation.

Clearly, using Lemma 4.1, $\text{Dom}\,\Gamma^{(r)}_{U}$ is invariant for $S$. In addition, using Lemma 4.1,

$$\displaystyle(S\oplus S^{\ast})(f,\Gamma^{(r)}_{U}(f)) \displaystyle=(Sf,S^{\ast}\Gamma^{(r)}_{U}(f))$$

$$\displaystyle\overset{\text{by}(\ref{commutation relation})}{=}(Sf,\Gamma^{(r)}_{U}S(f))\in\operatorname{Graph}\,(\Gamma^{(r)}_{U}),$$

that is

$$\displaystyle(S\oplus S^{\ast})\operatorname{Graph}\,(\Gamma^{(r)}_{U})\subset\operatorname{Graph}\,(\Gamma^{(r)}_{U}).$$

Then, we also see that $\operatorname{Graph}\,(\Gamma^{(r)}_{U})$ is invariant under $S\oplus S^{\ast}$. Therefore, we need to study the subspaces of $H^{2}_{n\times n}\oplus H^{2}_{n\times n}$ that are invariant under $S\oplus S^{\ast}$.

### 4.2 Invariant subspaces of $S_{E}\oplus S_{F}^{\ast}$

Recently, Gu and Luo [13] characterized the invariant subspaces of $S_{E}\oplus S_{F}^{\ast}$ on the vector-valued Hardy space $H^{2}_{E}\oplus H^{2}_{F}$, where $S_{E}$ and $S_{F}$ denote the shift operators on $H_{E}^{2}$ and $H_{F}^{2}$, respectively. In order to state their main results, we need to introduce the following notation.

Let

$$\Phi(z)=\left[\begin{array}[c]{cc}A(z)&B(z)\\ C(z)&D(z)\end{array}\right],$$

where $A\in H_{B(E)}^{\infty}$, $B\in H_{B(F,E)}^{\infty}$, $C\in L_{B(E,F)}^{\infty}$, $D\in L_{B(F)}^{\infty}$. Let $\Gamma_{E\oplus F}^{\infty}$ denote the set of all symbols $\Phi$ above. Let $W_{\Phi}$ be a bounded operator defined by

$$W_{\Phi}=\left[\begin{array}[c]{cc}T_{A}&T_{B}\\ H_{C}&H_{D}\end{array}\right],$$

where the corresponding definitions of Toeplitz and Hankel operators can be found in Appendix A.1.

Recall $\Theta\in H_{B\left(F_{1},F\right)}^{\infty}$ is left inner if $\Theta(z)^{\ast}\Theta(z)=I_{F_{1}}$ a.e. $z\in\mathbb{T}$ for some $F_{1}\subset F,F_{1}\neq\{0\}$. In addition, we say $\Theta$ is right extremal if $\Theta$ can not be factored as $\Theta_{1}\eta$ where $\Theta_{1}$ is left inner and $\eta$ is a non-constant square inner function (i.e. $\eta\in H_{B\left(F_{1}\right)}^{\infty}$ is not constant valued, and $\eta(z)^{\ast}\eta(z)=\eta(z)\eta(z)^{\ast}=I_{F_{1}}$ a.e. $z\in\mathbb{T}$ ). Let $K_{\Theta}=H_{F}^{2}\ominus\Theta H_{F_{1}}^{2}$ denote the model space. $\Phi(z)$ is partial isometry-valued means that $\Phi(z)^{\ast}\Phi(z)=I_{E_{0}}$ a.e. $z\in\mathbb{T}$ and $E_{0}\subset E\oplus F$.

###### Theorem 4.3

[13, Theorem 4.15] A closed subspace $M$ of $H_{E}^{2}\oplus H_{F}^{2}$ is an invariant subspace of $S_{E}\oplus S_{F}^{\ast}$, if and only if

$$M=\text{Span}\left\{\operatorname{Ran}\left(W_{\Phi}\right),K_{\Theta}\right\},$$

where $\text{Span}\left\{\operatorname{Ran}\left(W_{\Phi}\right),K_{\Theta}\right\}$ denotes the closed linear span of $\operatorname{Ran}(W_{\Phi})$ and $K_{\Theta}$, $\Phi\in\Gamma_{E\oplus F}^{\infty}$ is zero or partial isometry-valued, and $\Theta\in H_{B\left(F_{1},F\right)}^{\infty}$ is zero or left inner, right extremal.

Thus, we obtain the description of the invariant subspaces of $S_{n\times 1}\oplus S_{n\times 1}^{\ast}$ on the matrix-valued Hardy space $H^{2}_{n\times 1}\oplus H^{2}_{n\times 1}$, which will be used as a key tool in the proof of Theorem 2.2. Note that the notation in Corollary 4.4 slightly differs from that in [13]. These changes are presented in Appendix A.1 for the interested readers.

###### Corollary 4.4

A closed subspace $M$ of $H^{2}_{n\times 1}\oplus H^{2}_{n\times 1}$ is an invariant subspace of $S_{n\times 1}\oplus S_{n\times 1}^{\ast}$, if and only if $M=\text{Span}\left\{\operatorname{Ran}\left(W_{\Phi}\right),K_{\Theta}\right\}$, where $\Phi\in\Gamma_{\mathbb{C}^{n\times 1}\oplus\mathbb{C}^{n\times 1}}^{\infty}$ is partial isometry-valued, and $\Theta\in H_{B\left(F_{1},\mathbb{C}^{n\times 1}\right)}^{\infty}$ is zero or left inner, right extremal.

### 4.3 Proof of Theorem 2.2

Before proving the theorem, we first reduce the matrix-valued setting to the standard vector-valued one.

Let $N:=n^{2}.$ We identify

$$H^{2}_{n\times n}\cong H^{2}_{N\times 1}$$

via the vectorization map

$$\operatorname{Vec}:\mathbb{C}^{n\times n}\to\mathbb{C}^{N\times 1},$$

which stacks the columns of a matrix into a single column vector.

Next, define the symbol

$$w=\begin{pmatrix}U&0&\cdots&0\\ 0&U&\cdots&0\\ \vdots&\vdots&\ddots&\vdots\\ 0&0&\cdots&U\end{pmatrix}\in H^{2}_{n^{2}\times n^{2}}.$$

Then the right Hankel operator $\Gamma_{U}^{(r)}$ is unitarily equivalent to the vector-valued Hankel operator $\Gamma_{w}$. Consequently, recall (5),

$$\operatorname{Dom}\Gamma_{U}^{(r)}\cong\operatorname{Dom}\Gamma_{w},$$

where

$$\operatorname{Dom}\Gamma_{w}=\left\{h\in H^{2}_{N\times 1}:\mathbb{P}(wJh)\in H^{2}_{N\times 1}\right\}.$$

In this subsection, we will present the proof of Theorem 2.2, following the idea of [10]. The proof combines the commutation relations established above with the description of invariant subspaces of $S_{N\times 1}\oplus S_{N\times 1}^{\ast}$ on $H^{2}_{N\times 1}\oplus H^{2}_{N\times 1}$, provided by Corollary 4.4, applied with dimension $N$. Therefore, by the above unitary equivalence, it suffices to establish Theorem 2.2 for the vector-valued Hankel operator $\Gamma_{w}$.

Proof of Theorem 2.2(i): Suppose that $\{f^{(k)}\}$ is a sequence in $\operatorname{Dom}\Gamma_{w}$ which is Cauchy with respect to the graph norm. The sequence $\{f^{(k)}\}$ is Cauchy in the usual norm of $H^{2}_{N\times 1}$ and therefore

$$\|f^{(k)}-f\|_{H^{2}_{N\times 1}}\to 0$$

for some $f\in H^{2}_{N\times 1}$. Moreover, there exists $h\in H^{2}_{N\times 1}$ such that

$$\|\Gamma_{w}f^{(k)}-h\|_{H^{2}_{N\times 1}}\to 0.$$

It remains to show that $f\in\operatorname{Dom}\Gamma_{w}$ and $\Gamma_{w}f=h$.

Denote by $\mathbb{P}_{M}$ the projection from $L^{1}_{N\times 1}$ onto the subspace of analytic polynomials of degree at most $M$. Clearly, $wJf^{(k)},$ $wJf\in L^{1}_{N\times 1}.$ Convergence $\|\Gamma_{w}f^{(k)}-h\|_{H^{2}_{N\times 1}}\rightarrow 0$ implies that, for every fixed $M$,

$$\|\mathbb{P}_{M}(\Gamma_{w}f^{(k)}-h)\|_{H^{2}_{N\times 1}}\rightarrow 0.$$

On the other hand, the convergence $\|f^{(k)}-f\|_{H^{2}_{N\times 1}}\rightarrow 0$ implies

$$\|wJf^{(k)}-wJf\|_{L^{1}_{N\times 1}}\rightarrow 0.$$

Consequently, the Fourier coefficients of $wJf^{(k)}$ converge to those of $wJf$. Therefore, for every fixed $M$,

$$\|\mathbb{P}_{M}(\Gamma_{w}f^{(k)})-\mathbb{P}_{M}(wJf)\|_{H^{2}_{N\times 1}}\rightarrow 0,\quad k\rightarrow\infty.$$

Combining this with (26), we obtain

$$\mathbb{P}_{M}(wJf)=\mathbb{P}_{M}(h)$$

for every $M$. Hence all nonnegative Fourier coefficients of $wJf$ coincide with those of $h$, which implies that

$$\mathbb{P}(wJf)=h\in H^{2}_{N\times 1}.$$

Thus, $f\in\operatorname{Dom}\Gamma_{w}$, and (27) can be rewritten as

$$\mathbb{P}_{M}(\Gamma_{w}f)=\mathbb{P}_{M}(h)$$

for every $M$. Since $M$ is arbitrary, the Fourier coefficients of $\Gamma_{w}f$ and $h$ coincide for all nonnegative indices, and hence $\Gamma_{w}f=h$. The proof of Theorem 2.2(i) is complete.

Proof of Theorem 2.2(ii): Let $Y$ denote the graph of $\Gamma_{w}:$

$$Y=\operatorname{Graph}\,(\Gamma_{w})=\left\{(f,\Gamma_{w}f):f\in\operatorname{Dom}\Gamma_{w}\right\}\subset H^{2}_{N\times 1}\oplus H^{2}_{N\times 1}.$$

Let $Y_{0}$ be the nonclosed subspace of $Y:$

$$Y_{0}=\left\{(p,\Gamma_{w}p):p\in\mathcal{P}_{N\times 1}\right\}.$$

We have proved that $Y$ is closed in $H^{2}_{N\times 1}\oplus H^{2}_{N\times 1}$ in the above Theorem 2.2(i), and now we prove that the closure of $Y_{0}$ coincides with $Y$. We will do this by proving that $Y_{0}^{\perp}\subset Y^{\perp}$, where the orthogonal complements are taken in $H^{2}_{N\times 1}\oplus H^{2}_{N\times 1}$.

Since $Y_{0}$ is invariant for $S_{N\times 1}\oplus S_{N\times 1}^{\ast}$, its orthogonal complement $Y_{0}^{\perp}$ is invariant for $S_{N\times 1}^{\ast}\oplus S_{N\times 1}$. Define $\mathbf{V}$ to be the unitary operator by

$$\displaystyle\mathbf{V} \displaystyle\mathbf{:}H^{2}_{N\times 1}\oplus H^{2}_{N\times 1}\rightarrow H^{2}_{N\times 1}\oplus H^{2}_{N\times 1},$$

$$\displaystyle\mathbf{V} \displaystyle(f\oplus h)=h\oplus f,\quad f\in H^{2}_{N\times 1},\quad h\in H^{2}_{N\times 1}.$$

Then

$$S_{N\times 1}^{\ast}\oplus S_{N\times 1}=\mathbf{V}^{\ast}(S_{N\times 1}\oplus S_{N\times 1}^{\ast})\mathbf{V}.$$

Thus, $\mathbf{V}Y_{0}^{\perp}$ is invariant for $S_{N\times 1}\oplus S_{N\times 1}^{\ast}$, if and only if $Y_{0}^{\perp}$ is invariant for $S_{N\times 1}^{\ast}\oplus S_{N\times 1}$.

Applying Corollary 4.4 with the multiplicity parameter chosen as $N=n^{2}$, we obtain a description of the invariant subspace $\mathbf{V}Y_{0}^{\perp}$. Let $\Phi,\Theta$ be as in Corollary 4.4, write

$$\mathbf{V}Y_{0}^{\perp}=\text{Span}\left\{\operatorname{Ran}\left(W_{\Phi}\right),K_{\Theta}\right\}.$$

Set

$$\begin{bmatrix}\alpha\\ \beta\end{bmatrix}:=W_{\Phi}\begin{bmatrix}h_{1}\\ h_{2}\end{bmatrix}=\begin{bmatrix}Ah_{1}+Bh_{2}\\ \Gamma_{\overline{z}C}h_{1}+\Gamma_{\overline{z}D}h_{2}\end{bmatrix}$$

where $h_{1},h_{2}\in H^{2}_{N\times 1}.$ Then

$$\mathbf{V}Y_{0}^{\perp}=\left\{\begin{bmatrix}\alpha\\ \beta+k_{\Theta}\end{bmatrix}:h_{1},h_{2}\in H^{2}_{N\times 1},k_{\Theta}\in K_{\Theta}\right\}^{\_}$$

Note that $\mathbf{V}Y_{0}^{\perp}=(\mathbf{V}Y_{0})^{\perp}$ and

$$\mathbf{V}Y_{0}=\left\{(\Gamma_{w}p,p):p\in\mathcal{P}_{N\times 1}\right\}.$$

The column vector of the form $\left[\alpha,\ \beta+k_{\Theta}\right]^{\mathsf{T}}$ belongs to $\mathbf{V}Y_{0}^{\perp}$ if and only if all polynomials $p\in\mathcal{P}_{N\times 1}$,

$$\langle\alpha,\Gamma_{w}p\rangle_{H^{2}_{N\times 1}}+\langle\beta+k_{\Theta},p\rangle_{H^{2}_{N\times 1}}=0.$$

By (28), equivalently

$$\langle Ah_{1}+Bh_{2},\mathbb{P}\left(wJp\right)\rangle_{H^{2}_{N\times 1}}+\langle\Gamma_{\overline{z}C}h_{1}+\Gamma_{\overline{z}D}h_{2}+k_{\Theta},p\rangle_{H^{2}_{N\times 1}}=0.$$

Rewrite the first term in (30) as

$$\displaystyle\langle Ah_{1}+Bh_{2},\mathbb{P}\left(wJp\right)\rangle_{H^{2}_{N\times 1}}$$

$$\displaystyle= \displaystyle\langle Ah_{1}+Bh_{2},wJp\rangle_{L^{2}_{N\times 1}}$$

$$\displaystyle= \displaystyle\int_{\mathbb{T}}\mathrm{tr}\left((Ah_{1}+Bh_{2})(z)\,\left(w(z)\,p(\overline{z})\right)^{\ast}\right)\,d\lambda(z)\quad$$

$$\displaystyle= \displaystyle\int_{\mathbb{T}}\mathrm{tr}\left(((Ah_{1}+Bh_{2})p^{\#})(z)\,w(z)^{\ast}\right)\,d\lambda(z)$$

$$\displaystyle= \displaystyle\langle(Ah_{1}+Bh_{2})p^{\#},w\rangle_{H^{2}_{N\times N}}.$$

Thus, (30) can be rewritten as:

$$\langle(Ah_{1}+Bh_{2})p^{\#},w\rangle_{H^{2}_{N\times N}}+\langle\Gamma_{\overline{z}C}h_{1}+\Gamma_{\overline{z}D}h_{2}+k_{\Theta},p\rangle_{H^{2}_{N\times 1}}=0$$

for all polynomials $p\in\mathcal{P}_{N\times 1}.$

To prove $Y_{0}^{\perp}\subset Y^{\perp}$, we need to show $Y\perp Y_{0}^{\perp}$. Equivalently, we will show $\mathbf{V}Y\perp\mathbf{V}Y_{0}^{\perp}$. Recall that

$$\mathbf{V}Y=\left\{(\Gamma_{w}f,f):f\in\operatorname{Dom}(\Gamma_{w})\right\}.$$

Take any $f\in\text{Dom}\,\Gamma_{w}$, we will check $(\Gamma_{w}f,f)\perp\mathbf{V}Y_{0}^{\perp}$. Since

$$\left\{\begin{bmatrix}\alpha\\ \beta+k_{\Theta}\end{bmatrix}:h_{1},h_{2}\in\mathcal{P}_{N\times 1},k_{\Theta}\in K_{\Theta}\right\}$$

is a dense subset of $\mathbf{V}Y_{0}^{\perp}$ because of $A,B\in H_{N\times N}^{\infty}$, $C,D\in L_{N\times N}^{\infty}$ by Corollary 4.4. Thus, it suffices to check that

$$\langle\alpha,\Gamma_{w}f\rangle_{H_{N\times 1}^{2}}+\langle\beta+k_{\Theta},f\rangle_{H_{N\times 1}^{2}}=0,$$

for all polynomials $h_{1},h_{2}\in\mathcal{P}_{N\times 1}$, $k_{\Theta}\in K_{\Theta}.$ Equivalently,

$$\langle Ah_{1}+Bh_{2},\mathbb{P}\left(wJf\right)\rangle_{H_{N\times 1}^{2}}+\langle\Gamma_{\overline{z}C}h_{1}+\Gamma_{\overline{z}D}h_{2}+k_{\Theta},f\rangle_{H_{N\times 1}^{2}}=0.$$

By the same computation as in (31) with $p$ replaced by $f,$ (33) can be rewritten as

$$\langle(Ah_{1}+Bh_{2})f^{\#},w\rangle_{H_{N\times N}^{2}}+\langle\Gamma_{\overline{z}C}h_{1}+\Gamma_{\overline{z}D}h_{2}+k_{\Theta},f\rangle_{H_{N\times 1}^{2}}=0$$

for all $h_{1},h_{2}\in\mathcal{P}_{N\times 1}$, $k_{\Theta}\in K_{\Theta}.$

Now let $\{p_{l}\}$ be a sequence of polynomials such that $\|p_{l}-f\|\rightarrow 0$ as $l\rightarrow\infty$. For each $p=p_{l}$, each $h_{1},h_{2}\in\mathcal{P}_{N\times 1}$, and $k_{\Theta}\in K_{\Theta},$ orthogonality condition (32)

$$\langle(Ah_{1}+Bh_{2})p_{l}^{\#},w\rangle_{H^{2}_{N\times N}}+\langle\Gamma_{\overline{z}C}h_{1}+\Gamma_{\overline{z}D}h_{2}+k_{\Theta},p_{l}\rangle_{H^{2}_{N\times 1}}=0$$

holds true. We pass to the limit $l\rightarrow\infty$ in the above equation. Since $Ah_{1}+Bh_{2}\in H^{\infty}_{N\times 1},$

$$\|(Ah_{1}+Bh_{2})p_{l}^{\#}-(Ah_{1}+Bh_{2})f^{\#}\|\rightarrow 0.$$

This limit yields (34) which proves $\mathbf{V}Y\perp\mathbf{V}Y_{0}^{\perp}$. The proof of Theorem 2.2(ii) is complete.

Proof of Theorem 2.2(iii): Suppose that $f\in\operatorname{Dom}\Gamma_{w}^{\ast}$, then there exists $h\in H^{2}_{N\times 1}$ such that

$$\langle\Gamma_{w}h_{1},f\rangle_{H^{2}_{N\times 1}}=\langle h_{1},h\rangle_{H^{2}_{N\times 1}},\quad\forall h_{1}\in\operatorname{Dom}\Gamma_{w}$$

In this case, $h=\Gamma_{w}^{\ast}f$. In particular, the above relation holds for any polynomial $h_{1}\in\mathcal{P}_{N\times 1}$. For polynomial $h_{1}$, we have

$$\displaystyle\langle\Gamma_{w}h_{1},f\rangle_{H^{2}_{N\times 1}} \displaystyle=\langle\mathbb{P}(wJh_{1}),f\rangle$$

$$\displaystyle=\langle wJh_{1},f\rangle_{L^{2}_{N\times 1}}$$

$$\displaystyle=\int_{\mathbb{T}}\operatorname{tr}\left(w(z)h_{1}(\overline{z})f(z)^{\ast}\right)\,d\lambda(z)$$

$$\displaystyle=\int_{\mathbb{T}}\operatorname{tr}\left(h_{1}(\overline{z})f(z)^{\ast}w(z)\right)\,d\lambda(z)$$

$$\displaystyle=\int_{\mathbb{T}}\operatorname{tr}\left(h_{1}(z)f(\overline{z})^{\ast}w(\overline{z})\right)\,d\lambda(z)$$

$$\displaystyle=\langle h_{1},w^{\#}Jf\rangle_{L^{2}_{N\times 1}}.$$

where $h_{\ast}=w^{\#}Jf\in L^{1}_{N\times 1}$. Since this identity agrees with (35) for all polynomials $h_{1}\in\mathcal{P}_{N\times 1}$, it follows that $f\in\operatorname{Dom}\Gamma_{w^{\#}}$, and

$$\Gamma_{w^{\#}}f=\mathbb{P}h_{\ast}=h=\Gamma_{w}^{\ast}f.$$

This proves $\Gamma_{w}^{\ast}\subset\Gamma_{w^{\#}}$.

Conversely, let $f\in\operatorname{Dom}\Gamma_{w^{\#}}$, then $h:=\mathbb{P}(w^{\#}Jf)\in H^{2}_{N\times 1}$. For every polynomial $h_{1}\in\mathcal{P}_{N\times 1}$, by the same computation as in (36), we have

$$\langle\Gamma_{w}h_{1},f\rangle_{H^{2}_{N\times 1}}=\langle h_{1},\mathbb{P}\left(w^{\#}Jf\right)\rangle_{H^{2}_{N\times 1}}.$$

By Theorem 2.2-(ii), polynomials are dense in $\operatorname{Dom}\Gamma_{w}$ with respect to the graph norm, this identity extends to all $h_{1}\in\operatorname{Dom}\Gamma_{w}$. Therefore, $f\in\Gamma_{w}^{\ast}$ and $\mathbb{P}\left(w^{\#}Jf\right)=h=\Gamma_{w}^{\ast}f$ for all $f\in\operatorname{Dom}\Gamma_{w^{\#}}$. This proves $\Gamma_{w^{\#}}\subset\Gamma_{w}^{\ast}.$ In summary, $\Gamma_{w}^{\ast}=\Gamma_{w^{\#}}$ and the proof of Theorem 2.2(iii) is complete.

## 5 Wold decomposition and spectral properties of $\Omega^{(r)}$ and $\Omega^{(l)}$

In this section, we prove Theorem 2.15, which shows that $U$ belongs to the pure part generated by the wandering subspace of the isometry $\Omega^{(l)}$. The proof is organized into several steps.

In Subsection 5.1, we introduce the auxiliary anti-linear operators, and state Theorem 5.1, which shows that $\mathcal{H}^{(l)}$ maps the pure part of $\Omega^{(r)}$ into the pure part of $\Omega^{(l)}$ . This property provides the main structural ingredient for the proof of Theorem 2.15.

In Subsection 5.2, we establish the absence of absolutely continuous spectral components in the unitary parts of $\Omega^{(r)}$ and $\Omega^{(l)}$.

Finally, in Subsection 5.3, we prove Theorem 5.1. The argument relies on the result from Subsection 5.2, stated in Lemma 5.4, as well as on the symmetry and commutation relations established in Lemma 5.5.

### 5.1 The pure part of $\Omega^{(l)}$ and Hankel operator invariance

Here we introduce two auxiliary anti-linear operators whose properties mirror those of $H_{U}^{(r)}$ and $H_{U}^{(l)}$. We set

$$\displaystyle\mathcal{H}^{(r)} \displaystyle=e^{itH_{U}^{(r)}H_{U}^{(l)}}H_{U}^{(r)},\quad\operatorname{Dom}\mathcal{H}^{(r)}=\operatorname{Dom}H_{U}^{(r)}.$$

$$\displaystyle\mathcal{H}^{(l)} \displaystyle=e^{itH_{U}^{(l)}H_{U}^{(r)}}H_{U}^{(l)},\quad\operatorname{Dom}\mathcal{H}^{(l)}=\operatorname{Dom}H_{U}^{(l)}.$$

Since $H_{U}^{(r)}$ and $H_{U}^{(l)}$ are closed operators, $\mathcal{H}^{(r)}$ and $\mathcal{H}^{(l)}$ are also closed operators.

The following theorem shows that $\mathcal{H}^{(l)}$ maps the pure part of the Wold decomposition of $\Omega^{(r)}$ into the pure part of the Wold decomposition of $\Omega^{(l)}$, and will be used in the proof of Theorem 2.15, which is postponed to Section 5.3.

###### Theorem 5.1 (Proof deferred to Section 5.3)

The operator $\mathcal{H}^{(l)}$ maps the pure part of $\Omega^{(r)}$ into the pure part of $\Omega^{(l)}$ on its domain. Specifically, let $P^{(r)}_{\mathrm{pure}}$ be the orthogonal projection in $X:=H^{2}_{n\times n}$ onto the subspace $X^{(r)}_{\mathrm{pure}}$ in the Wold decomposition (16) of $\Omega^{(r)}$, and let $P^{(l)}_{\mathrm{pure}}$ be the orthogonal projection in $X$ onto the subspace $X^{(l)}_{\mathrm{pure}}$ in the Wold decomposition of $\Omega^{(l)}$. Then we have

$$\displaystyle P^{(r)}_{\mathrm{pure}}\operatorname{Dom}\mathcal{H}^{(l)}\subset\operatorname{Dom}\mathcal{H}^{(l)}\text{ and }$$

$$\displaystyle\mathcal{H}^{(l)}P^{(r)}_{\mathrm{pure}}(\operatorname{Dom}\mathcal{H}^{(l)})\subset X^{(l)}_{\mathrm{pure}}.$$

Proof of Theorem 2.15: Throughout this argument, we assume that

$$U\in H^{2}_{n\times n}.$$

For

$$Q^{(r)}=\{q^{(r)}_{kj}:1\leq k,j\leq n\},\text{ where}\quad q^{(r)}_{kj}=e^{itH_{U}^{(r)}H_{U}^{(l)}}\mathbb{E}_{kj}.$$

Since $H_{U}^{(r)}H_{U}^{(l)}$ is self-adjoint, $e^{itH_{U}^{(r)}H_{U}^{(l)}}$ is unitary on $H^{2}_{n\times n}$. Hence,

$$q^{(r)}_{kj}=e^{itH_{U}^{(r)}H_{U}^{(l)}}\mathbb{E}_{kj}\in H^{2}_{n\times n}.$$

We also have

$$\displaystyle\mathcal{H}^{(l)}q^{(r)}_{kj} \displaystyle=(H^{(l)}_{U}e^{-itH^{(r)}_{U}H^{(l)}_{U}})(e^{itH^{(r)}_{U}H^{(l)}_{U}}\mathbb{E}_{kj})$$

$$\displaystyle=H^{(l)}_{U}\mathbb{E}_{kj}$$

$$\displaystyle=\mathbb{P}((\mathbb{E}_{kj})^{\ast}U)=(\mathbb{E}_{kj})^{\ast}U\in H^{2}_{n\times n}$$

for all $k,j$. Hence $q^{(r)}_{kj}\in\operatorname{Dom}\mathcal{H}^{(l)}$. Recall that (18),

$$Q^{(r)}\subset X^{(r)}_{\mathrm{pure}},$$

we obtain

$$q^{(r)}_{kj}\in X^{(r)}_{\mathrm{pure}}\cap\operatorname{Dom}\mathcal{H}^{(l)}.$$

Together with (38) in Theorem 5.1, we have for all $k,j$,

$$(\mathbb{E}_{kj})^{\ast}U=\mathcal{H}^{(l)}q^{(r)}_{kj}\in X^{(l)}_{\mathrm{pure}}.$$

We now choose $j=k$. Then, for each $k=1,\dots,n$ , we have

$$(\mathbb{E}_{kk})^{\ast}U=\mathcal{H}^{(l)}q_{kk}^{(r)}\in X^{(l)}_{\mathrm{pure}}.$$

Moreover,

$$U=\sum_{k=1}^{n}(\mathbb{E}_{kk})^{\ast}U.$$

Since $X^{(l)}_{\mathrm{pure}}=\overline{\left\{\left(\Omega^{(l)}\right)^{m}Q^{(l)}:m\geq 0\right\}}$ is a closed linear subspace, it follows that

$$U\in\overline{\left\{\left(\Omega^{(l)}\right)^{m}Q^{(l)}:m\geq 0\right\}}.$$

Therefore, Theorem 2.15 has been proved.

### 5.2 Absence of absolutely continuous spectrum

In this subsection, we show that the unitary parts of $\Omega^{(r)}$ and $\Omega^{(l)}$ have no absolutely continuous spectrum in Lemma 5.4. We begin by establishing a trace class perturbation framework.

###### Lemma 5.2

Fix $U\in H^{2}_{n\times n}$ and $t\in\mathbb{R}$. Recall

$$\displaystyle\Omega^{(r)}=e^{itH^{(r)}_{U}H^{(l)}_{U}}Se^{-itK^{(r)}_{U}K^{(l)}_{U}}:H^{2}_{n\times n}\to H^{2}_{n\times n},$$

and define

$$\Omega_{0}=e^{itH^{(r)}_{U}H^{(l)}_{U}}Se^{-itH^{(r)}_{U}H^{(l)}_{U}}.$$

Then $\Omega^{(r)}-\Omega_{0}$ is trace class.

Proof. By (23) and (24), we have

$$\displaystyle H_{U}^{(r)}H_{U}^{(l)}-K_{U}^{(r)}K_{U}^{(l)} \displaystyle=H_{U}^{(r)}H_{U}^{(l)}-H_{U}^{(r)}SS^{\ast}H_{U}^{(l)}$$

$$\displaystyle=H_{U}^{(r)}\left(I-SS^{\ast}\right)H_{U}^{(l)}$$

$$\displaystyle=H_{U}^{(r)}\Delta H_{U}^{(l)}.$$

It follows from (39) that $H^{(r)}_{U}H^{(l)}_{U}-K^{(r)}_{U}K^{(l)}_{U}$ is a finite-rank operator. Since $H^{(r)}_{U}H^{(l)}_{U}$ and $K^{(r)}_{U}K^{(l)}_{U}$ are self-adjoint operators, by the Duhamel formula [24], we have

$$\displaystyle e^{-itH^{(r)}_{U}H^{(l)}_{U}}-e^{-itK^{(r)}_{U}K^{(l)}_{U}}$$

$$\displaystyle= \displaystyle-i\int_{0}^{t}e^{-i(t-s)K^{(r)}_{U}K^{(l)}_{U}}(H^{(r)}_{U}H^{(l)}_{U}-K^{(r)}_{U}K^{(l)}_{U})e^{-isH^{(r)}_{U}H^{(l)}_{U}}ds$$

$$\displaystyle= \displaystyle-i\int_{0}^{t}e^{-i(t-s)K^{(r)}_{U}K^{(l)}_{U}}(H_{U}^{(r)}\Delta H_{U}^{(l)})e^{-isH^{(r)}_{U}H^{(l)}_{U}}ds,$$

Multiply both sides of the above equation by $e^{itK^{(r)}_{U}K^{(l)}_{U}}$, we have

$$\displaystyle e^{itK^{(r)}_{U}K^{(l)}_{U}}e^{-itH^{(r)}_{U}H^{(l)}_{U}}-I$$

$$\displaystyle= \displaystyle-i\int_{0}^{t}e^{isK^{(r)}_{U}K^{(l)}_{U}}(H_{U}^{(r)}\Delta H_{U}^{(l)})e^{-isH^{(r)}_{U}H^{(l)}_{U}}ds$$

is a trace class operator. It follows that the operator

$$\displaystyle\Omega^{(r)}-\Omega_{0}=e^{itH^{(r)}_{U}H^{(l)}_{U}}Se^{-itK^{(r)}_{U}K^{(l)}_{U}}\left(I-e^{itK^{(r)}_{U}K^{(l)}_{U}}e^{-itH^{(r)}_{U}H^{(l)}_{U}}\right)$$

is trace class.

We recall the following Kato-Rosenblum’s theorem, which will be used later.

###### Theorem 5.3 (Kato-Rosenblum)

[15, Theorem X4.3] Let $A$ and $B$ be self-adjoint operators in a Hilbert space $X$ such that the difference $A-B$ is trace class. Then the absolutely continuous parts of $A$ and $B$ are unitarily equivalent.

Before proving Lemma 5.4, we firstly write $A^{\mathrm{ac}}\simeq B^{\mathrm{ac}}$ to denote that the absolutely continuous parts of $A$ and $B$ are unitarily equivalent.

###### Lemma 5.4

Let

$$\displaystyle\Omega^{(r)} \displaystyle=e^{itH^{(r)}_{U}H^{(l)}_{U}}Se^{-itK^{(r)}_{U}K^{(l)}_{U}}:H^{2}_{n\times n}\to H^{2}_{n\times n}$$

$$\displaystyle\Omega^{(l)} \displaystyle=e^{itH^{(l)}_{U}H^{(r)}_{U}}Se^{-itK^{(l)}_{U}K^{(r)}_{U}}:H^{2}_{n\times n}\to H^{2}_{n\times n}.$$

Then the unitary parts of both $\Omega^{(r)}$ and $\Omega^{(l)}$ have no absolutely continuous components.

Proof. Writing $\mathrm{Re}\,\Omega^{(r)}=\left(\Omega^{(r)}+\left(\Omega^{(r)}\right)^{\ast}\right)/2$, Lemma 5.2 implies that the difference

$$\displaystyle\mathrm{Re}\,\Omega^{(r)}-\mathrm{Re}\,\Omega_{0}$$

is a trace class operator. By Theorem 5.3, we have

$$\displaystyle(\mathrm{Re}\,\Omega^{(r)})^{\mathrm{ac}}\simeq(\mathrm{Re}\,S)^{\mathrm{ac}}.$$

Since

$$\displaystyle\mathrm{Re}\,S=1/2(S+S^{\ast})=1/2(T_{z}+T_{\bar{z}})=T_{\frac{z+\bar{z}}{2}},$$

thus $\sigma(\mathrm{Re}\,S)=[-1,1]$, and that $\mathrm{Re}\,S$ has purely absolutely continuous spectrum [25, 26], where $\sigma(\mathrm{Re}\,S)$ denotes the spectrum of $\mathrm{Re}\,S$.

Let $N=n^{2}$. We identify $H^{2}_{n\times n}\cong H^{2}_{N\times 1}$, via the vectorization map

$$\text{Vec}:\mathbb{C}^{n\times n}\to\mathbb{C}^{N\times 1},$$

which stacks the columns of a matrix into a single column vector. More precisely, for $F=(f_{kj})_{1\leq k,j\leq n}\in H^{2}_{n\times n}$ we define

$$\text{Vec}(F)=\begin{pmatrix}f_{11},\cdots,f_{n1},f_{12},\cdots,f_{n2},\cdots,f_{1n},\cdots,f_{nn}\end{pmatrix}^{\mathsf{T}}\in H^{2}_{N\times 1}.$$

Under this identification, the shift operator

$$\displaystyle S_{n\times n}F(z)=zF(z),\,F\in H^{2}_{n\times n},$$

is unitarily equivalent to the standard vector-valued shift of multiplicity $N$:

$$S^{(N)}:H^{2}_{N\times 1}\to H^{2}_{N\times 1},\quad(S^{(N)}\text{Vec}(F))(z)=z\text{Vec}(F)(z).$$

The multiplicity of a shift operator is the dimension of its wandering subspace, i.e.

$$\dim\ker\left((S^{(N)})^{\ast}\right).$$

For the scalar shift on $H^{2}(\mathbb{T})$, this dimension is $1$, since the wandering subspace is spanned by the constant function $1$. For $H^{2}_{N\times 1}$, we have

$$\ker\left((S^{(N)})^{\ast}\right)=\{F\in H^{2}_{N\times 1}:F(z)\equiv c,\ c\in\mathbb{C}^{N\times 1}\},$$

thus the multiplicity of $S^{(N)}$ is $N$.

Therefore, from Toeplitz spectral theory, $\mathrm{Re}\,S_{n\times n}$ has purely absolutely continuous spectrum, spectrum $[-1,1]$, and spectral multiplicity $n^{2}$.

Thus, we have

$$\displaystyle(\mathrm{Re}\,\Omega^{(r)})^{\mathrm{ac}}\simeq\mathrm{Re}\,S.$$

In addition, by the Wold decomposition (16), we obtain

$$(\mathrm{Re}\,\Omega^{(r)})^{\mathrm{ac}}\simeq(\mathrm{Re}\,\Omega^{(r)}_{\mathrm{u}})^{\mathrm{ac}}\oplus(\mathrm{Re}\,\Omega^{(r)}_{\mathrm{pure}})^{\mathrm{ac}},$$

where $\Omega^{(r)}_{\mathrm{pure}}$ is unitarily equivalent to $S$. Since the real part of unitarily equivalent operators is also unitarily equivalent, we have $(\mathrm{Re}\,\Omega^{(r)}_{\mathrm{pure}})^{\mathrm{ac}}\simeq\mathrm{Re}\,S$. Therefore,

$$(\mathrm{Re}\,\Omega^{(r)})^{\mathrm{ac}}\simeq(\mathrm{Re}\,\Omega^{(r)}_{\mathrm{u}})^{\mathrm{ac}}\oplus\mathrm{Re}\,S.$$

Comparing with (40), we have

$$\displaystyle\mathrm{Re}\,S\simeq(\mathrm{Re}\,\Omega^{(r)}_{\mathrm{u}})^{\mathrm{ac}}\oplus\mathrm{Re}\,S.$$

Let $m_{(\cdot)}$ denote the multiplicity function of the absolutely continuous spectrum. Then (41) implies

$$m_{(\mathrm{Re}\,S)}(x)=m_{(\mathrm{Re}\,\Omega_{\mathrm{u}})^{\mathrm{ac}}}(x)+m_{(\mathrm{Re}\,S)}(x),\quad\text{a.e. }x\in\mathbb{R}.$$

Since multiplicity functions are non-negative, it follows that

$$(\mathrm{Re}\,\Omega^{(r)}_{\mathrm{u}})^{\mathrm{ac}}=0.$$

Let $E_{\Omega^{(r)}_{\mathrm{u}}}(\cdot)$ and $E_{\mathrm{Re}\,\Omega^{(r)}_{\mathrm{u}}}(\cdot)$ denote the spectral measures of the unitary operator $\Omega^{(r)}_{\mathrm{u}}$ and the self-adjoint operator $\mathrm{Re}\,\Omega^{(r)}_{\mathrm{u}}$, respectively. By the functional calculus for the unitary operator $\Omega^{(r)}_{\mathrm{u}}$, these are related by

$$E_{\mathrm{Re}\,\Omega^{(r)}_{\mathrm{u}}}(B)=E_{\Omega^{(r)}_{\mathrm{u}}}\left(\{z\in\mathbb{T}:\mathrm{Re}\,z\in B\}\right),\quad B\subset\mathbb{R}\text{ Borel}.$$

Hence the absolutely continuous part of the spectral measure of $\operatorname{Re}\Omega^{(r)}_{\mathrm{u}}$ is the push-forward of that of $\Omega^{(r)}_{\mathrm{u}}$. Since $(\mathrm{Re}\,\Omega^{(r)}_{\mathrm{u}})^{\mathrm{ac}}=0$, it follows that $\Omega^{(r)}_{\mathrm{u}}$ has no absolutely continuous part.

Finally, by defining

$$\Omega_{0}^{\prime}=e^{itH^{(l)}_{U}H^{(r)}_{U}}Se^{-itH^{(l)}_{U}H^{(r)}_{U}},$$

one can show that the unitary part of $\Omega^{(l)}$ has no absolutely continuous component by an analogous argument. This completes the proof of Lemma 5.4.

### 5.3 The Wold decomposition and the action of $\mathcal{H}^{(l)}$

In this subsection, we give the proof of Theorem 5.1 used above. The proof relies on the fact that the unitary parts of $\Omega^{(r)}$ and $\Omega^{(l)}$ have no absolutely continuous components, as proved in the preceding section in Lemma 5.4. We also establish in Lemma 5.5 the symmetry relations for the anti-linear left and right Hankel operators and their associated operators $\mathcal{H}^{(r)}$ and $\mathcal{H}^{(l)}$, as well as the commutation relation needed in the proof.

###### Lemma 5.5

Let $U\in H^{2}_{n\times n}$, then
(i) for all $f\in\operatorname{Dom}H^{(r)}_{U}$, $g\in\operatorname{Dom}H^{(l)}_{U}$, we have

$$\displaystyle\langle H^{(r)}_{U}f,g\rangle_{H^{2}_{n\times n}}=\langle H^{(l)}_{U}g,f\rangle_{H^{2}_{n\times n}};$$

(ii) let $\mathcal{H}^{(r)}=e^{itH_{U}^{(r)}H_{U}^{(l)}}H_{U}^{(r)}$ and $\mathcal{H}^{(l)}=e^{itH_{U}^{(l)}H_{U}^{(r)}}H_{U}^{(l)}$. We have

$$\displaystyle\langle\mathcal{H}^{(r)}f,g\rangle_{H^{2}_{n\times n}}=\langle\mathcal{H}^{(l)}g,f\rangle_{H^{2}_{n\times n}}$$

for all $f\in\operatorname{Dom}\mathcal{H}^{(r)}$, $g\in\text{Dom}\,\mathcal{H}^{(l)}$;
(iii)

$$\displaystyle\mathcal{H}^{(l)}\Omega^{(r)}=\left(\Omega^{(l)}\right)^{\ast}\mathcal{H}^{(l)}$$

holds on the domain of $\mathcal{H}^{(l)}$.

Proof. (i) If $f,g$ are polynomials, this is a direct calculation. Now, use Theorem 2.4 to extend to all $f\in\operatorname{Dom}H^{(r)}_{U}$, $g\in\operatorname{Dom}H^{(l)}_{U}$.

(ii) Using (42), we find

$$\displaystyle\langle\mathcal{H}^{(r)}f,g\rangle= \displaystyle\langle e^{itH^{(r)}_{U}H^{(l)}_{U}}H^{(r)}_{U}f,g\rangle$$

$$\displaystyle= \displaystyle\langle H^{(r)}_{U}f,e^{-itH^{(r)}_{U}H^{(l)}_{U}}g\rangle$$

$$\displaystyle= \displaystyle\langle H^{(l)}_{U}e^{-itH^{(r)}_{U}H^{(l)}_{U}}g,f\rangle$$

$$\displaystyle= \displaystyle\langle\mathcal{H}^{(l)}g,f\rangle$$

for all $f\in\operatorname{Dom}\mathcal{H}^{(r)}$, $g\in\text{Dom}\,\mathcal{H}^{(l)}$.

(iii) By the relation

$$\displaystyle K^{(l)}_{U}=S^{\ast}H^{(l)}_{U}=H^{(l)}_{U}S,$$

we find

$$\displaystyle\mathcal{H}^{(l)}\Omega^{(r)} \displaystyle=(H^{(l)}_{U}e^{-itH^{(r)}_{U}H^{(l)}_{U}})(e^{itH^{(r)}_{U}H^{(l)}_{U}}Se^{-itK^{(r)}_{U}K^{(l)}_{U}})$$

$$\displaystyle=H^{(l)}_{U}Se^{-itK^{(r)}_{U}K^{(l)}_{U}}=K^{(l)}_{U}e^{-itK^{(r)}_{U}K^{(l)}_{U}}=e^{itK^{(l)}_{U}K^{(r)}_{U}}K^{(l)}_{U},$$

$$\displaystyle\left(\Omega^{(l)}\right)^{\ast}\mathcal{H}^{(l)} \displaystyle=(e^{itK^{(l)}_{U}K^{(r)}_{U}}S^{\ast}e^{-itH^{(l)}_{U}H^{(r)}_{U}})(e^{itH^{(l)}_{U}H^{(r)}_{U}}H^{(l)}_{U})$$

$$\displaystyle=e^{itK^{(l)}_{U}K^{(r)}_{U}}S^{\ast}H^{(l)}_{U}=e^{itK^{(l)}_{U}K^{(r)}_{U}}K^{(l)}_{U}.$$

Then, we have (44) holds on the domain of $\mathcal{H}^{(l)}$.

We now have the tools that we need to prove the crucial Theorem 5.1.

Proof of Theorem 5.1: First, we discuss the spectral measures associated with the isometry $\Omega^{(r)}$ (and similarly for $\Omega^{(l)}$). Recall that $X:=H^{2}_{n\times n}$. Let $P^{(r)}_{\mathrm{u}}$ (resp. $P^{(r)}_{\mathrm{pure}}$ ) denote the orthogonal projection from $X$ onto $X^{(r)}_{\mathrm{u}}$ (resp. $X^{(r)}_{\mathrm{pure}}$) in the Wold decomposition (16) of $\Omega^{(r)}$. For $f,g\in X$ and $m\geq 0$, we have

$$\displaystyle\left\langle\left(\Omega^{(r)}\right)^{m}f,g\right\rangle \displaystyle=\left\langle\left(\Omega^{(r)}\right)^{m}(P^{(r)}_{\mathrm{u}}f+P^{(r)}_{\mathrm{pure}}f),\,P^{(r)}_{\mathrm{u}}g+P^{(r)}_{\mathrm{pure}}g\right\rangle$$

$$\displaystyle=\left\langle\left(\Omega_{\mathrm{u}}^{(r)}\right)^{m}P^{(r)}_{\mathrm{u}}f,P^{(r)}_{\mathrm{u}}g\right\rangle+\left\langle\left(\Omega_{\mathrm{pure}}^{(r)}\right)^{m}P^{(r)}_{\mathrm{pure}}f,P^{(r)}_{\mathrm{pure}}g\right\rangle.$$

Indeed, for $m\geq 0$,

$$\left\langle\left(\Omega_{\mathrm{u}}^{(r)}\right)^{m}P^{(r)}_{\mathrm{u}}f,\,P^{(r)}_{\mathrm{pure}}g\right\rangle=0,\qquad\left\langle\left(\Omega_{\mathrm{pure}}^{(r)}\right)^{m}P^{(r)}_{\mathrm{pure}}f,\,P^{(r)}_{\mathrm{u}}g\right\rangle=0,$$

because $\left(\Omega_{\mathrm{u}}^{(r)}\right)^{m}P^{(r)}_{\mathrm{u}}f\in X^{(r)}_{\mathrm{u}}$, $P^{(r)}_{\mathrm{pure}}g\in X^{(r)}_{\mathrm{pure}}$, $\left(\Omega_{\mathrm{pure}}^{(r)}\right)^{m}P^{(r)}_{\mathrm{pure}}f\in X^{(r)}_{\mathrm{pure}}$, $P^{(r)}_{\mathrm{u}}g\in X^{(r)}_{\mathrm{u}}$, and $X^{(r)}_{\mathrm{u}}\perp X^{(r)}_{\mathrm{pure}}$.

Then we write

$$\displaystyle\left\langle\left(\Omega_{\mathrm{u}}^{(r)}\right)^{m}P^{(r)}_{\mathrm{u}}f,P^{(r)}_{\mathrm{u}}g\right\rangle=\int_{\mathbb{T}}z^{m}d\nu_{f,g}^{(r)}(z),$$

where $\nu_{f,g}^{(r)}$ denotes the complex spectral measure of $\Omega^{(r)}_{\mathrm{u}}$, associated with the pair of vectors $P_{\mathrm{u}}f,P_{\mathrm{u}}g$. By Lemma 5.4, $\Omega^{(r)}_{\mathrm{u}}$ has no absolutely continuous component. Hence, the measure $\nu_{f,g}^{(r)}$ is singular with respect to the Lebesgue measure.

In order to handle the second term on the right hand side of (45), we use the Wold decomposition theorem. By Theorem 2.14, $\Omega^{(r)}_{\mathrm{pure}}$ is unitarily equivalent to the shift operator $S$ on $H^{2}_{n\times n}$, i.e. there exists a unitary map $\mathbf{V}:X^{(r)}_{\mathrm{pure}}\to H^{2}_{n\times n}$ such that

$$\mathbf{V}\Omega^{(r)}_{\mathrm{pure}}\mathbf{V}^{\ast}=S.$$

Equivalently, for any $m\geq 0$,

$$\mathbf{V}\left(\Omega_{\mathrm{pure}}^{(r)}\right)^{m}=S^{m}\mathbf{V}.$$

Set

$$f_{\ast}:=\mathbf{V}(P^{(r)}_{\mathrm{pure}}f),\quad g_{\ast}:=\mathbf{V}(P^{(r)}_{\mathrm{pure}}g)\in H^{2}_{n\times n}.$$

Then

$$\mathbf{V}\left(\Omega_{\mathrm{pure}}^{(r)}\right)^{m}P^{(r)}_{\mathrm{pure}}f=S^{m}f_{\ast},\quad\left\langle\left(\Omega_{\mathrm{pure}}^{(r)}\right)^{m}P^{(r)}_{\mathrm{pure}}f,P^{(r)}_{\mathrm{pure}}g\right\rangle=\langle S^{m}f_{\ast},g_{\ast}\rangle_{H^{2}_{n\times n}}.$$

Recalling the inner product,

$$\langle F,G\rangle_{H^{2}_{n\times n}}=\int_{\mathbb{T}}\operatorname{tr}(F(z)G(z)^{\ast})\,d\lambda(z),$$

we obtain

$$\displaystyle\left\langle\left(\Omega_{\mathrm{pure}}^{(r)}\right)^{m}P^{(r)}_{\mathrm{pure}}f,P^{(r)}_{\mathrm{pure}}g\right\rangle=\int_{\mathbb{T}}z^{m}\operatorname{tr}(f_{\ast}(z)g_{\ast}(z)^{\ast})\,d\lambda(z)=\int_{\mathbb{T}}z^{m}\,d\mu^{(r)}_{f,g}(z),$$

where $\mu^{(r)}_{f,g}$ is the absolutely continuous measure on $\mathbb{T}$ defined by the above identity. Combining equations (46) and (47), we obtain

$$\displaystyle\left\langle\left(\Omega^{(r)}\right)^{m}f,g\right\rangle=\int_{\mathbb{T}}z^{m}d\nu_{f,g}^{(r)}(z)+\int_{\mathbb{T}}z^{m}d\mu_{f,g}^{(r)}(z),\quad m\geq 0,$$

where $\nu_{f,g}^{(r)}$ is singular and $\mu_{f,g}^{(r)}$ is absolutely continuous with respect to the Lebesgue measure.

Similarly, by Lemma 5.4, $\Omega^{(l)}_{\mathrm{u}}$ has no absolutely continuous component. Hence, the measure $\nu_{f,g}^{(l)}$ is singular with respect to the Lebesgue measure. The same argument yields

$$\displaystyle\left\langle\left(\Omega^{(l)}\right)^{m}f,g\right\rangle=\int_{\mathbb{T}}z^{m}d\nu_{f,g}^{(l)}(z)+\int_{\mathbb{T}}z^{m}d\mu_{f,g}^{(l)}(z),\quad m\geq 0,$$

where $\nu_{f,g}^{(l)}$ is singular and $\mu_{f,g}^{(l)}$ is absolutely continuous with respect to the Lebesgue measure.

Now, taking $f\in\operatorname{Dom}\mathcal{H}^{(r)}$ and $g\in\operatorname{Dom}\mathcal{H}^{(l)}$, we aim to prove the two statements (37) and (38).

We find that

$$\displaystyle\Omega^{(r)}\operatorname{Dom}\mathcal{H}^{(l)}\subset\operatorname{Dom}\mathcal{H}^{(l)}.$$

By $g\in\operatorname{Dom}\mathcal{H}^{(l)}$, that is $g\in H^{2}_{n\times n}$, and $\mathcal{H}^{(l)}g\in H^{2}_{n\times n}$. Then $\Omega^{(r)}g\in H^{2}_{n\times n}$, and by equation (44), we have $\mathcal{H}^{(l)}\Omega^{(r)}g=\left(\Omega^{(l)}\right)^{\ast}\mathcal{H}^{(l)}g\in H^{2}_{n\times n}$, that is $\Omega^{(r)}g\in\operatorname{Dom}\mathcal{H}^{(l)}$. Thus (50) holds.

Iterating the commutation relation (44) in Lemma 5.5, we obtain

$$\mathcal{H}^{(l)}\left(\Omega^{(r)}\right)^{m}=\left(\left(\Omega^{(l)}\right)^{\ast}\right)^{m}\mathcal{H}^{(l)}$$

for all $m\geq 0$. Applying the inner product to this identity, we obtain

$$\displaystyle\left\langle f,\mathcal{H}^{(l)}\left(\Omega^{(r)}\right)^{m}g\right\rangle=\left\langle f,\left(\left(\Omega^{(l)}\right)^{\ast}\right)^{m}\mathcal{H}^{(l)}g\right\rangle=\left\langle\left(\Omega^{(l)}\right)^{m}f,\mathcal{H}^{(l)}g\right\rangle.$$

Taking complex conjugates on (43) yields

$$\displaystyle\langle g,\mathcal{H}^{(r)}f\rangle=\langle f,\mathcal{H}^{(l)}g\rangle.$$

By the symmetry relation (52), the left hand side of (51) can be written as

$$\left\langle f,\mathcal{H}^{(l)}\left(\Omega^{(r)}\right)^{m}g\right\rangle=\left\langle\left(\Omega^{(r)}\right)^{m}g,\mathcal{H}^{(r)}f\right\rangle.$$

Combining this with (51), we obtain

$$\displaystyle\left\langle\left(\Omega^{(r)}\right)^{m}g,\mathcal{H}^{(r)}f\right\rangle=\left\langle\left(\Omega^{(l)}\right)^{m}f,\mathcal{H}^{(l)}g\right\rangle.$$

By (48), (49) and (53), this yields

$$\displaystyle\int_{\mathbb{T}}z^{m}d\nu^{(r)}_{g,\mathcal{H}^{(r)}f}(z)+\int_{\mathbb{T}}z^{m}d\mu^{(r)}_{g,\mathcal{H}^{(r)}f}(z)=\int_{\mathbb{T}}z^{m}d\nu^{(l)}_{f,\mathcal{H}^{(l)}g}(z)+\int_{\mathbb{T}}z^{m}d\mu^{(l)}_{f,\mathcal{H}^{(l)}g}(z)$$

for all $m\geq 0$.

Then

$$\displaystyle\int_{\mathbb{T}}z^{m}d(\nu^{(r)}_{g,\mathcal{H}^{(r)}f}-\nu^{(l)}_{f,\mathcal{H}^{(l)}g})(z)=\int_{\mathbb{T}}z^{m}d(\mu^{(l)}_{f,\mathcal{H}^{(l)}g}-\mu^{(r)}_{g,\mathcal{H}^{(r)}f})(z).$$

By the F. and M. Riesz theorem, the singular parts of the two measures coincide, namely,

$$\nu^{(r)}_{g,\mathcal{H}^{(r)}f}=\nu^{(l)}_{f,\mathcal{H}^{(l)}g}.$$

In particular,

$$\nu^{(r)}_{g,\mathcal{H}^{(r)}f}(\mathbb{T})=\nu^{(l)}_{f,\mathcal{H}^{(l)}g}(\mathbb{T});$$

Using the definition (46) of the measure $\nu^{(r)}_{f,g}$ (an analogous definition applies to $\nu_{f,g}^{(l)}$), we obtain

$$\displaystyle\langle P^{(r)}_{\mathrm{u}}g,P^{(r)}_{\mathrm{u}}\mathcal{H}^{(r)}f\rangle=\langle P^{(l)}_{\mathrm{u}}f,P^{(l)}_{\mathrm{u}}\mathcal{H}^{(l)}g\rangle.$$

Equivalently, since $P^{(r)}_{\mathrm{u}}$ and $P^{(l)}_{\mathrm{u}}$ are orthogonal projections, taking complex conjugates gives

$$\displaystyle\langle\mathcal{H}^{(r)}f,P^{(r)}_{\mathrm{u}}g\rangle=\langle P^{(l)}_{\mathrm{u}}\mathcal{H}^{(l)}g,f\rangle.$$

On the other hand, by Theorem 2.4 (iv) and $\operatorname{Dom}\mathcal{H}^{(r)}=\operatorname{Dom}H^{(r)}_{U}$, there exists $h_{0}\in H^{2}_{n\times n}$ such that

$$\langle\mathcal{H}^{(r)}f,P^{(r)}_{\mathrm{u}}g\rangle=\langle h_{0},f\rangle,\quad\forall f\in\operatorname{Dom}\mathcal{H}^{(r)},$$

then $P^{(r)}_{\mathrm{u}}g\in\operatorname{Dom}\mathcal{H}^{(l)}$ and $h_{0}=\mathcal{H}^{(l)}P^{(r)}_{\mathrm{u}}g$.

Combining the above equation with (54), we can obtain

$$\mathcal{H}^{(l)}P^{(r)}_{\mathrm{u}}g=P^{(l)}_{\mathrm{u}}\mathcal{H}^{(l)}g.$$

Since

$$\displaystyle\mathcal{H}^{(l)}P^{(r)}_{\mathrm{pure}}g \displaystyle=\mathcal{H}^{(l)}(g-P^{(r)}_{\mathrm{u}}g)$$

$$\displaystyle=\mathcal{H}^{(l)}g-\mathcal{H}^{(l)}P^{(r)}_{\mathrm{u}}g$$

and $g\in\operatorname{Dom}\mathcal{H}^{(l)}$, we also have $P^{(r)}_{\mathrm{pure}}g\in\operatorname{Dom}\mathcal{H}^{(l)}$, and furthermore $\mathcal{H}^{(l)}P^{(r)}_{\mathrm{pure}}g=P^{(l)}_{\mathrm{pure}}\mathcal{H}^{(l)}g$.

## 6 Proof of the strong resolvent convergence of $H^{(r)}_{U}H^{(l)}_{U}$

This section is devoted to the proof of Theorem 2.9. The main idea is to first establish the strong resolvent convergence of $\Gamma^{(r)}_{U}(\Gamma^{(r)}_{U})^{\ast}$, from which the corresponding result for $H^{(r)}_{U}H^{(l)}_{U}$ follows immediately.

Let $U\in H^{2}_{n\times n}$ and let $\Gamma^{(r)}_{U}$ and $\Gamma^{(l)}_{U}$ be defined as in Theorems 2.2 and 2.3, respectively. Consider the operator $(\Gamma^{(r)}_{U})^{\ast}\Gamma^{(r)}_{U}$ with the domain

$$\displaystyle\operatorname{Dom}(\Gamma^{(r)}_{U})^{\ast}\Gamma^{(r)}_{U}=\left\{f\in\,\operatorname{Dom}\Gamma^{(r)}_{U}:\Gamma^{(r)}_{U}f\in\operatorname{Dom}(\Gamma^{(r)}_{U})^{\ast}\right\}.$$

Since $\Gamma_{U}^{(r)}$ is closed, $(\Gamma_{U}^{(r)})^{\ast}\Gamma_{U}^{(r)}$ is a self-adjoint operator. Moreover, it is the self-adjoint operator associated with the closed sesquilinear form

$$\displaystyle\langle\Gamma^{(r)}_{U}f,\Gamma^{(r)}_{U}h\rangle,$$

where $f,h\in\operatorname{Dom}\Gamma^{(r)}_{U}$, see e.g. [22, Section VIII.6].

A simple calculation with the first resolvent identity can obtain the following result.

###### Lemma 6.1

[22, Problem VIII.20] Let $\{A_{k}\}_{k\in\mathbb{N}}$ and $A$ be self-adjoint operators on the Hilbert space $X$ and suppose that for all $f,g\in X$ and all $\lambda\in\mathbb{C}$ with $\operatorname{Im}\,\lambda\neq 0$,

$$\langle(A_{k}-\lambda\,I)^{-1}f,g\rangle\to\langle(A-\lambda\,I)^{-1}f,g\rangle.$$

Then $A_{k}\to A$ in the strong resolvent sense.

The proof of the following theorem is similar to that of [10, Theorem 2.2], using Lemma 6.1.

###### Theorem 6.2

Let $\{U_{k}\}_{k=1}^{\infty}$ be a sequence of elements of $H^{2}_{n\times n}$ with $\|U_{k}-U\|_{H^{2}_{n\times n}}\to 0$ as $k\to\infty$. Then

$$\displaystyle(\Gamma^{(r)}_{U_{k}})^{\ast}\Gamma^{(r)}_{U_{k}}\to(\Gamma^{(r)}_{U})^{\ast}\Gamma^{(r)}_{U}$$

and

$$\displaystyle\Gamma^{(r)}_{U_{k}}(\Gamma^{(r)}_{U_{k}})^{\ast}\to\Gamma^{(r)}_{U}(\Gamma^{(r)}_{U})^{\ast}$$

in the strong resolvent sense.

Proof. We only prove the convergence of $(\Gamma^{(r)}_{U_{k}})^{\ast}\Gamma^{(r)}_{U_{k}}$; the corresponding convergence of $\Gamma^{(r)}_{U_{k}}(\Gamma^{(r)}_{U_{k}})^{\ast}$ then follows by replacing $U_{k}$ with $U_{k}^{\#}$. Fix $\lambda$ with $\text{Im}\lambda\neq 0$ and $f\in H^{2}_{n\times n}$; denote

$$\varphi_{k}=((\Gamma^{(r)}_{U_{k}})^{\ast}\Gamma^{(r)}_{U_{k}}-\lambda\,I)^{-1}f,\quad\varphi=((\Gamma^{(r)}_{U})^{\ast}\Gamma^{(r)}_{U}-\lambda\,I)^{-1}f.$$

Our goal is to show that $\|\varphi_{k}-\varphi\|\to 0$ as $k\to\infty$. By Lemma 6.1, it is enough to prove that $\varphi_{k}\to\varphi$ weakly.

Since $\operatorname{Im}\lambda\neq 0$, we have

$$\|\varphi_{k}\|\leq C_{1}(\lambda)\|f\|.$$

Next,

$$\displaystyle\|\Gamma^{(r)}_{U_{k}}\varphi_{k}\|^{2}-\lambda\|\varphi_{k}\|^{2} \displaystyle=\langle(\Gamma^{(r)}_{U_{k}})^{\ast}\Gamma^{(r)}_{U_{k}}\varphi_{k},\varphi_{k}\rangle-\lambda\|\varphi_{k}\|^{2}$$

$$\displaystyle=\langle f,\varphi_{k}\rangle=\langle f,((\Gamma^{(r)}_{U_{k}})^{\ast}\Gamma^{(r)}_{U_{k}}-\lambda\,I)^{-1}f\rangle,$$

and so

$$\displaystyle\|\Gamma^{(r)}_{U_{k}}\varphi_{k}\|^{2} \displaystyle\leq\left|\langle f,(\Gamma^{(r)}_{U_{k}})^{\ast}\Gamma^{(r)}_{U_{k}}\varphi_{k},\varphi_{k}\rangle-\lambda\,I)^{-1}f\rangle\right|+|\lambda|\|\varphi_{k}\|^{2}$$

$$\displaystyle\leq C_{2}(\lambda)\|f\|^{2}.$$

Hence, we can select a subsequence such that $\varphi_{k}\to\tilde{\varphi}$ weakly and $\Gamma^{(r)}_{U_{k}}\varphi_{k}\to\psi$ weakly for some $\tilde{\varphi}\in H^{2}_{n\times n}$, $\psi\in H^{2}_{n\times n}$.

We first show that $\tilde{\varphi}\in\text{Dom }\Gamma^{(r)}_{U}$ and $\Gamma^{(r)}_{U}\tilde{\varphi}=\psi$. For any polynomial $p_{1}\in\mathcal{P}_{n\times n}$, we have

$$\langle\varphi_{k},(\Gamma^{(r)}_{U_{k}})^{\ast}p_{1}\rangle=\langle\Gamma^{(r)}_{U_{k}}\varphi_{k},p_{1}\rangle\to\langle\psi,p_{1}\rangle.$$

Since $p_{1}\in H^{\infty}_{n\times n}$, we also have

$$\|(\Gamma^{(r)}_{U_{k}})^{\ast}p_{1}-(\Gamma^{(r)}_{U})^{\ast}p_{1}\|\to 0,$$

and so

$$\langle\varphi_{k},(\Gamma^{(r)}_{U_{k}})^{\ast}p_{1}\rangle\to\langle\tilde{\varphi},(\Gamma^{(r)}_{U})^{\ast}p_{1},\rangle.$$

Therefore,

$$\langle\tilde{\varphi},(\Gamma^{(r)}_{U})^{\ast}p_{1}\rangle=\langle\psi,p_{1}\rangle$$

for any polynomial $p_{1}$. By Theorem 2.2, polynomials are dense in $\text{Dom }(\Gamma^{(r)}_{U})^{\ast}$ with respect to the graph norm and therefore the last identity extends by continuity to all $p_{1}\in\text{Dom }(\Gamma^{(r)}_{U})^{\ast}$. And by

$$\langle\psi,p_{1}\rangle=\langle\tilde{\varphi},(\Gamma^{(r)}_{U})^{\ast}p_{1}\rangle=\langle\Gamma^{(r)}_{U}\tilde{\varphi},p_{1}\rangle,$$

we have $\tilde{\varphi}\in\text{Dom }\Gamma^{(r)}_{U}$ and $\Gamma^{(r)}_{U}\tilde{\varphi}=\psi$.

By the definition of $\varphi_{k}$, for any polynomial $p_{2}\in\mathcal{P}_{n\times n}$ we have

$$\displaystyle\langle\Gamma^{(r)}_{U_{k}}\varphi_{k},\Gamma^{(r)}_{U_{k}}p_{2}\rangle-\lambda\langle\varphi_{k},p_{2}\rangle=\langle f,p_{2}\rangle.$$

From what has already been established, we have $\varphi_{k}\to\tilde{\varphi}$ and $\Gamma^{(r)}_{U_{k}}\varphi_{k}\to\Gamma^{(r)}_{U}\tilde{\varphi}$ weakly. Since $p_{2}\in H^{\infty}_{n\times n}$, we also have

$$\|\Gamma^{(r)}_{U_{k}}p_{2}-\Gamma^{(r)}_{U}p_{2}\|\to 0.$$

Passing to the limit (55) yields

$$\langle\Gamma^{(r)}_{U}\tilde{\varphi},\Gamma^{(r)}_{U}p_{2}\rangle-\lambda\langle\tilde{\varphi},p_{2}\rangle=\langle f,p_{2}\rangle.$$

for all polynomials $p_{2}$. Applying Theorem 2.2 once again, we extend this identity from polynomials $p_{2}$ to all elements $p_{2}\in\text{Dom }\Gamma^{(r)}_{U}$. It follows that $\Gamma^{(r)}_{U}\tilde{\varphi}\in\text{Dom }(\Gamma^{(r)}_{U})^{\ast}$ and

$$(\Gamma^{(r)}_{U})^{\ast}\Gamma^{(r)}_{U}\tilde{\varphi}=\lambda\tilde{\varphi}+f.$$

Equivalently,

$$\tilde{\varphi}=((\Gamma^{(r)}_{U})^{\ast}\Gamma^{(r)}_{U}-\lambda\,I)^{-1}f.$$

By the definition of $\varphi$, the right-hand side is precisely $\varphi$. Hence, we have proved that $\varphi_{k}\to\tilde{\varphi}=\varphi$ weakly along a subsequence. Therefore, $\varphi_{k}\rightharpoonup\varphi$ weakly. Indeed, otherwise one could find a subsequence that does not converge weakly to $\varphi$, while the same argument yields a further subsequence converging weakly to $\varphi$, a contradiction. This completes the proof of Theorem 6.2.

By Theorem 6.2, together with the identity

$$H^{(r)}_{U}H^{(l)}_{U}=\Gamma^{(r)}_{U}\mathcal{C}\Gamma^{(l)}_{U}\mathcal{C}=\Gamma^{(r)}_{U}\Gamma^{(r)}_{U^{\#}}=\Gamma^{(r)}_{U}(\Gamma^{(r)}_{U})^{\ast},$$

we immediately obtain Theorem 2.9.

## Appendix A Appendix

### A.1 Some notions in the Corollary 4.4

Here, Corollary 4.4 has some changes to the notation that differ from those in [13]. These changes are presented in the Appendix A.1 for interested readers.

In this appendix, we introduce a change of notation and a definition of the Hankel operator that differs from the one in [13]; however, the two definitions can be easily converted into each other. The details are given below.

Let $\Psi\in L^{\infty}_{B(E,F)}$. The Toeplitz operator $T_{\Psi}$ from $H^{2}_{E}$ into $H^{2}_{F}$ is defined by

$$\displaystyle T_{\Psi}(f)=\mathbb{P}(\Psi f),f\in H^{2}_{E}.$$

Let $J_{1}$ be defined on $L^{2}_{E}$ by

$$\displaystyle J_{1}f(z)=\bar{z}f(\bar{z}),f(z)\in L^{2}_{E}.$$

The $J_{1}$ maps $\overline{zH^{2}_{E}}$ onto $H^{2}_{E}$, and $J_{1}$ maps $H^{2}_{E}$ onto $\overline{zH^{2}_{E}}$.

The Hankel operator $H_{\Psi}$ from $H^{2}_{E}$ into $H^{2}_{F}$ is defined by

$$\displaystyle H_{\Psi}(f)=\mathbb{P}J_{1}(\Psi f),f\in H^{2}_{E}.$$

Then if we let $\Psi\in L^{\infty}_{n\times n}$; the Toeplitz operator $T_{\Psi}$ from $H^{2}_{n\times 1}$ into $H^{2}_{n\times 1}$ is defined by

$$\displaystyle T_{\Psi}(f)=\mathbb{P}(\Psi f),f\in H^{2}_{n\times 1}.$$

Let $J_{1}$ be defined on $L^{2}_{n\times 1}$ by

$$\displaystyle J_{1}f(z)=\bar{z}f(\bar{z}),f(z)\in L^{2}_{n\times 1}.$$

The Hankel operator $H_{\Psi}$ from $H^{2}_{n\times 1}$ into $H^{2}_{n\times 1}$ is defined by

$$\displaystyle H_{\Psi}(f)=\mathbb{P}J_{1}(\Psi f),f\in H^{2}_{n\times 1}.$$

For convenience, we rewrite the notation in Corollary 4.4 in the form used in the proof of Theorem 2.2. Let

$$\displaystyle\Phi(z)=\left[\begin{array}[c]{cc}A(z)&B(z)\\ C(\overline{z})&D(\overline{z})\end{array}\right],$$

where $A,B\in H^{\infty}_{n\times n}$, $C(\overline{z}),D(\overline{z})\in L^{\infty}_{n\times n}$.

$$\displaystyle W_{\Phi}=\left[\begin{array}[c]{cc}T_{A}&T_{B}\\ H_{C(\overline{z})}&H_{D(\overline{z})}\end{array}\right],$$

For $\left[\begin{array}[c]{c}h_{1}\\ h_{2}\end{array}\right]\in H^{2}_{n\times 1}\oplus H^{2}_{n\times 1}$, where $h_{1},h_{2}\in H^{2}_{n\times 1}$.

In Corollary 4.4, if

$$\begin{bmatrix}\alpha\\ \beta\end{bmatrix}\in\operatorname{Ran}(W_{\Phi}),$$

then there exist $h_{1},h_{2}\in H^{2}_{n\times 1}$ such that

$$\begin{bmatrix}\alpha\\ \beta\end{bmatrix}=W_{\Phi}\begin{bmatrix}h_{1}\\ h_{2}\end{bmatrix}=\begin{bmatrix}T_{A}h_{1}+T_{B}h_{2}\\ H_{C(\overline{z})}h_{1}+H_{D(\overline{z})}h_{2}\end{bmatrix}.$$

Hence,

$$\alpha=T_{A}h_{1}+T_{B}h_{2},$$

and

$$\beta=H_{C(\overline{z})}h_{1}+H_{D(\overline{z})}h_{2}.$$

Let us rewrite (56) and (57) in another form, we have

$$\displaystyle H_{C(\overline{z})}h_{1}(z)=\mathbb{P}(\overline{z}C(z)h_{1}(\overline{z}))=\mathbb{P}((\overline{z}C)Jh_{1})=\Gamma_{\overline{z}C}h_{1}.$$

Then

$$\displaystyle\alpha \displaystyle=Ah_{1}+Bh_{2}$$

$$\displaystyle\beta \displaystyle=\Gamma_{\overline{z}C}h_{1}+\Gamma_{\overline{z}D}h_{2}.$$

The condition on $\Phi$ in Corollary 4.4 will not play a role in our proof of Theorem 2.2(ii) below; all that matters to us is that $A,B\in H^{\infty}_{n\times n}$, $\overline{z}C,\overline{z}D\in L^{\infty}_{n\times n}$.

### A.2 Proof of Theorem 2.11 and Theorem 2.12

In [27, Theorem 1.3], Sun established the two-Lax pair structure of the cubic matrix Szegő equation (1), which we refer to as Theorem 2.11. Although all the results in this appendix are contained in the more general framework of [27], the more specialized setting considered here allows for simpler notation and more direct proofs. Therefore, for the reader’s convenience and for completeness, we present self-contained proofs of all the lemmas in this appendix by adapting the arguments used for the cubic scalar Szegő equation in [8] to the matrix-valued setting.

To facilitate the proof of Theorem 2.11, we present the following relations between Hankel and Toeplitz operators.

###### Lemma A.1

[27, Lemma 3.11] Let $U\in\mathcal{H}_{+}^{s}(\mathbb{T},\mathbb{C}^{n\times n})$ for $s>1/2$. Then

$$\displaystyle H^{(r)}_{\mathbb{P}(UU^{\ast}U)} \displaystyle=T^{(r)}_{UU^{\ast}}H^{(r)}_{U}+H^{(r)}_{U}T^{(l)}_{U^{\ast}U}-H^{(r)}_{U}H^{(l)}_{U}H^{(r)}_{U}:H^{2}_{n\times n}\to H^{2}_{n\times n},$$

$$\displaystyle H^{(l)}_{\mathbb{P}(UU^{\ast}U)} \displaystyle=T^{(l)}_{U^{\ast}U}H^{(l)}_{U}+H^{(l)}_{U}T^{(r)}_{UU^{\ast}}-H^{(l)}_{U}H^{(r)}_{U}H^{(l)}_{U}:H^{2}_{n\times n}\to H^{2}_{n\times n}.$$

Proof. We only give the proof of the first equality. Given $f\in H^{2}_{n\times n}$,

$$\displaystyle H^{(r)}_{\mathbb{P}(UU^{\ast}U)}f \displaystyle=\mathbb{P}(\mathbb{P}(UU^{\ast}U)f^{\ast})=\mathbb{P}(UU^{\ast}Uf^{\ast})+\mathbb{P}((I-\mathbb{P})(UU^{\ast}U)f^{\ast})$$

$$\displaystyle=\mathbb{P}(UU^{\ast}Uf^{\ast})$$

$$\displaystyle=\mathbb{P}(UU^{\ast}\mathbb{P}(Uf^{\ast}))+\mathbb{P}(UU^{\ast}((I-\mathbb{P})(Uf^{\ast}))$$

$$\displaystyle=T^{(r)}_{UU^{\ast}}H^{(r)}_{U}f+H^{(r)}_{U}h,$$

where $h=\overline{U^{\ast}(I-\mathbb{P})(Uf^{\ast})}=\overline{U^{\ast}Uf^{\ast}}-\overline{U^{\ast}\mathbb{P}(Uf^{\ast})}$.

Since $h\in H^{2}_{n\times n}$,

$$\displaystyle h \displaystyle=\mathbb{P}(h)=\mathbb{P}\left((U^{\ast}Uf^{\ast})^{\ast}\right)-\mathbb{P}(\overline{U^{\ast}\mathbb{P}(Uf^{\ast})})$$

$$\displaystyle=\mathbb{P}(fU^{\ast}U)-\mathbb{P}(\overline{\mathbb{P}(Uf^{\ast})}U)$$

$$\displaystyle=\mathbb{P}(fU^{\ast}U)-H_{U}^{(l)}H_{U}^{(r)}f$$

$$\displaystyle=T_{U^{\ast}U}^{(l)}f-H_{U}^{(l)}H_{U}^{(r)}f.$$

This completes the proof.

Using Lemma A.1 and the property of shift operators, we have the following result.

###### Lemma A.2

[27, Lemma 3.11] Let $U\in\mathcal{H}_{+}^{s}(\mathbb{T},\mathbb{C}^{n\times n})$ for $s>1/2$. Then

$$\displaystyle K^{(r)}_{\mathbb{P}(UU^{\ast}U)} \displaystyle=T^{(r)}_{UU^{\ast}}K^{(r)}_{U}+K^{(r)}_{U}T^{(l)}_{U^{\ast}U}-K^{(r)}_{U}K^{(l)}_{U}K^{(r)}_{U}:H^{2}_{n\times n}\to H^{2}_{n\times n},$$

$$\displaystyle K^{(l)}_{\mathbb{P}(UU^{\ast}U)} \displaystyle=T^{(l)}_{U^{\ast}U}K^{(l)}_{U}+K^{(l)}_{U}T^{(r)}_{UU^{\ast}}-K^{(l)}_{U}K^{(r)}_{U}K^{(l)}_{U}:H^{2}_{n\times n}\to H^{2}_{n\times n}.$$

Proof. We observe that

$$\displaystyle K_{\mathbb{P}(UU^{\ast}U)}^{(r)} \displaystyle=H_{\mathbb{P}(UU^{\ast}U)}^{(r)}S$$

$$\displaystyle=T_{UU^{\ast}}^{(r)}H_{U}^{(r)}S+H_{U}^{(r)}T_{U^{\ast}U}^{(l)}S-H_{U}^{(r)}H_{U}^{(l)}H_{U}^{(r)}S$$

$$\displaystyle=T_{UU^{\ast}}^{(r)}K_{U}^{(r)}+H_{U}^{(r)}\left(T_{U^{\ast}U}^{(l)}S-H_{U}^{(l)}K_{U}^{(r)}\right).$$

Moreover, it is well known that the left Toeplitz operator $T_{U^{\ast}U}^{(l)}$ satisfy

$$S^{\ast}T_{U^{\ast}U}^{(l)}S=T_{U^{\ast}U}^{(l)}.$$

By $SS^{\ast}=I-\Delta$, then for given $f\in H^{2}_{n\times n}$,

$$\displaystyle[S,T^{(l)}_{U^{\ast}U}]f \displaystyle=ST_{U^{\ast}U}^{(l)}f-T_{U^{\ast}U}^{(l)}Sf$$

$$\displaystyle=-\Delta T_{U^{\ast}U}^{(l)}Sf$$

$$\displaystyle=-\sum_{k,j=1}^{n}\langle\mathbb{P}(SfU^{\ast}U),\mathbb{E}_{kj}\rangle_{H^{2}_{n\times n}}\mathbb{E}_{kj}$$

$$\displaystyle=-\sum_{k,j}\langle SfU^{\ast}U,\mathbb{E}_{kj}\rangle_{L^{2}_{n\times n}}\mathbb{E}_{kj}.$$

And

$$\displaystyle\sum_{k,j}\langle SfU^{\ast}U,\mathbb{E}_{kj}\rangle_{L^{2}_{n\times n}} \displaystyle=\sum_{k,j}\langle U(\mathbb{E}_{kj})^{\ast},U(Sf)^{\ast}\rangle$$

$$\displaystyle=\sum_{k,j}\langle H_{U}^{(r)}\mathbb{E}_{kj},H_{U}^{(r)}(Sf)\rangle$$

$$\displaystyle=\sum_{k,j}\langle H_{U}^{(r)}\mathbb{E}_{kj},K_{U}^{(r)}f\rangle$$

$$\displaystyle=\sum_{k,j}\langle H_{U}^{(l)}K_{U}^{(r)}f,\mathbb{E}_{kj}\rangle_{H^{2}_{n\times n}},$$

where the last equality follows from Theorem 2.4(iv). Consequently,

$$\displaystyle[S,T^{(l)}_{U^{\ast}U}]f=-\sum_{k,j}\langle H_{U}^{(l)}K_{U}^{(r)}f,\mathbb{E}_{kj}\rangle_{H^{2}_{n\times n}}\mathbb{E}_{kj}.$$

That is

$$\displaystyle[S,T^{(l)}_{U^{\ast}U}] \displaystyle=-\Delta H_{U}^{(l)}K_{U}^{(r)}$$

$$\displaystyle=(SS^{\ast}-I)H_{U}^{(l)}K_{U}^{(r)}$$

$$\displaystyle=SK_{U}^{(l)}K_{U}^{(r)}-H_{U}^{(l)}K_{U}^{(r)}.$$

Coming back to (60), we obtain

$$\displaystyle K_{\mathbb{P}(UU^{\ast}U)}^{(r)} \displaystyle=T_{UU^{\ast}}^{(r)}K_{U}^{(r)}+H_{U}^{(r)}\left(T_{U^{\ast}U}^{(l)}S-H_{U}^{(l)}K_{U}^{(r)}\right)$$

$$\displaystyle=T_{UU^{\ast}}^{(r)}K_{U}^{(r)}+H_{U}^{(r)}\left(ST_{U^{\ast}U}^{(l)}-SK_{U}^{(l)}K_{U}^{(r)}\right)$$

$$\displaystyle=T^{(r)}_{UU^{\ast}}K^{(r)}_{U}+K^{(r)}_{U}T^{(l)}_{U^{\ast}U}-K^{(r)}_{U}K^{(l)}_{U}K^{(r)}_{U}.$$

Proof of Theorem 2.11: Here, we only provide the proof of formula (14) using Lemma A.1. The remaining three formulas can be derived in a similar way by applying Lemma A.1 together with Lemma A.2.

Using equation (1) and Lemma A.1,

$$\displaystyle\partial_{t}H_{U}^{(r)} \displaystyle=H_{\partial_{t}U}^{(r)}=H_{-i\mathbb{P}(UU^{\ast}U)}^{(r)}=-iH_{\mathbb{P}(UU^{\ast}U)}^{(r)}$$

$$\displaystyle=-i(T^{(r)}_{UU^{\ast}}H^{(r)}_{U}+H^{(r)}_{U}T^{(l)}_{U^{\ast}U}-H^{(r)}_{U}H^{(l)}_{U}H^{(r)}_{U}),$$

$$\displaystyle\partial_{t}H_{U}^{(l)} \displaystyle=-iH_{\mathbb{P}(UU^{\ast}U)}^{(l)}$$

$$\displaystyle=-i(T^{(l)}_{U^{\ast}U}H^{(l)}_{U}+H^{(l)}_{U}T^{(r)}_{UU^{\ast}}-H^{(l)}_{U}H^{(r)}_{U}H^{(l)}_{U}).$$

Using the anti-linearity of $H_{U}^{(r)}$, then

$$\displaystyle\frac{d}{dt}(H_{U}^{(r)}H_{U}^{(l)}) \displaystyle=(\partial_{t}H_{U}^{(r)})H_{U}^{(l)}+H_{U}^{(r)}(\partial_{t}H_{U}^{(l)})$$

$$\displaystyle=-i\left(T^{(r)}_{UU^{\ast}}H^{(r)}_{U}+H^{(r)}_{U}T^{(l)}_{U^{\ast}U}-H^{(r)}_{U}H^{(l)}_{U}H^{(r)}_{U}\right)H_{U}^{(l)}$$

$$\displaystyle\quad+H_{U}^{(r)}\left(-i(T^{(l)}_{U^{\ast}U}H^{(l)}_{U}+H^{(l)}_{U}T^{(r)}_{UU^{\ast}}-H^{(l)}_{U}H^{(r)}_{U}H^{(l)}_{U})\right)$$

$$\displaystyle=-i\left(T^{(r)}_{UU^{\ast}}H^{(r)}_{U}+H^{(r)}_{U}T^{(l)}_{U^{\ast}U}-H^{(r)}_{U}H^{(l)}_{U}H^{(r)}_{U}\right)H_{U}^{(l)}$$

$$\displaystyle\quad+iH_{U}^{(r)}\left(T^{(l)}_{U^{\ast}U}H^{(l)}_{U}+H^{(l)}_{U}T^{(r)}_{UU^{\ast}}-H^{(l)}_{U}H^{(r)}_{U}H^{(l)}_{U}\right)$$

$$\displaystyle=iH^{(r)}_{U}H^{(l)}_{U}T^{(r)}_{UU^{\ast}}-iT^{(r)}_{UU^{\ast}}H^{(r)}_{U}H^{(l)}_{U}$$

$$\displaystyle=i[H^{(r)}_{U}H^{(l)}_{U},T^{(r)}_{UU^{\ast}}].$$

This completes the proof of formula (14) in Theorem 2.11.

In [27, Lemma 3.11], the following commutator formula is established. Using Lemmas A.1 and A.2, the corresponding result in the particular case considered in [27] follows immediately.

###### Lemma A.3

Notations as above. Then

$$[S^{\ast},T_{UU^{\ast}}^{(r)}]H^{(r)}_{U}=K^{(r)}_{U}(H^{(l)}_{U}H^{(r)}_{U}-K^{(l)}_{U}K^{(r)}_{U}):H^{2}_{n\times n}\to H^{2}_{n\times n}.$$

Proof. By Lemma A.1 and $K^{(r)}_{U}=S^{\ast}H^{(r)}_{U}$,

$$\displaystyle K^{(r)}_{\mathbb{P}(UU^{\ast}U)} \displaystyle=S^{\ast}H^{(r)}_{\mathbb{P}(UU^{\ast}U)}$$

$$\displaystyle=S^{\ast}T^{(r)}_{UU^{\ast}}H^{(r)}_{U}+S^{\ast}H^{(r)}_{U}T^{(l)}_{U^{\ast}U}-S^{\ast}H^{(r)}_{U}H^{(l)}_{U}H^{(r)}_{U}$$

$$\displaystyle=S^{\ast}T^{(r)}_{UU^{\ast}}H^{(r)}_{U}+K^{(r)}_{U}T^{(l)}_{U^{\ast}U}-K^{(r)}_{U}H^{(l)}_{U}H^{(r)}_{U}.$$

Combining the equality above with Lemma A.2, we obtain the following result.

$$\displaystyle S^{\ast}T^{(r)}_{UU^{\ast}}H^{(r)}_{U}+K^{(r)}_{U}T^{(l)}_{U^{\ast}U}-K^{(r)}_{U}H^{(l)}_{U}H^{(r)}_{U}=T^{(r)}_{UU^{\ast}}K^{(r)}_{U}+K^{(r)}_{U}T^{(l)}_{U^{\ast}U}-K^{(r)}_{U}K^{(l)}_{U}K^{(r)}_{U},$$

then

$$\displaystyle S^{\ast}T^{(r)}_{UU^{\ast}}H^{(r)}_{U}-K^{(r)}_{U}H^{(l)}_{U}H^{(r)}_{U}=T^{(r)}_{UU^{\ast}}S^{\ast}H^{(r)}_{U}-K^{(r)}_{U}K^{(l)}_{U}K^{(r)}_{U},$$

that is

$$[S^{\ast},T_{UU^{\ast}}^{(r)}]H^{(r)}_{U}=K^{(r)}_{U}(H^{(l)}_{U}H^{(r)}_{U}-K^{(l)}_{U}K^{(r)}_{U}).$$

By applying formula (14) in Theorem 2.11, and following the classical argument of Lax [16], we obtain the following result.

###### Lemma A.4

[27, Corollary 4.1] Let $U\in C^{\infty}(\mathbb{R};\mathcal{H}_{+}^{s}(\mathbb{T},\mathbb{C}^{n\times n}))$ , $s>1/2$ be solution of equation (1), and let $\mathbf{W}\in C^{1}(\mathbb{R};B(H^{2}_{n\times n}))$ denote the unique solution of the following equation:

$$\displaystyle\frac{\mathrm{d}}{\mathrm{d}t}\mathbf{W}(t)=-iT_{U(t)U(t)^{\ast}}^{(r)}\mathbf{W}(t)$$

with initial data $\mathbf{W}(0)=I_{H^{2}_{n\times n}}$.

Then for any $t\in\mathbb{R}$, $\mathbf{W}\in C^{1}(\mathbb{R};B(H^{2}_{n\times n}))$ is unitary operator and the following identities of unitary equivalences hold:

$$\displaystyle H_{U(t)}^{(r)}H_{U(t)}^{(l)} \displaystyle=\mathbf{W}(t)H_{U(0)}^{(r)}H_{U(0)}^{(l)}\mathbf{W}(t)^{\ast},$$

$$\displaystyle K_{U(t)}^{(r)}K_{U(t)}^{(l)} \displaystyle=\mathbf{W}(t)K_{U(0)}^{(r)}K_{U(0)}^{(l)}\mathbf{W}(t)^{\ast}.$$

Proof. We only give the proof of the first identity.

Let $\mathcal{L}(t):=H^{(r)}_{U(t)}H^{(l)}_{U(t)}$, $t\in\mathbb{R}.$ In particular, $\mathcal{L}(0)=H^{(r)}_{U(0)}H^{(l)}_{U(0)}$. Since $\mathbf{W}(t)$ is unitary, we have $\mathbf{W}(t)^{\ast}=\mathbf{W}(t)^{-1}$. To get

$$\mathcal{L}(t)=\mathbf{W}(t)\mathcal{L}(0)\mathbf{W}(t)^{\ast},$$

we need to prove

$$\mathbf{W}(t)^{-1}\mathcal{L}(t)\mathbf{W}(t)=\mathcal{L}(0).$$

Indeed, differentiating $\mathbf{W}(t)^{-1}\mathcal{L}(t)\mathbf{W}(t)$ with respect to $t$, we obtain

$$\displaystyle\frac{d}{dt}\left(\mathbf{W}(t)^{-1}\mathcal{L}(t)\mathbf{W}(t)\right)$$

$$\displaystyle= \displaystyle\frac{d}{dt}\mathbf{W}(t)^{-1}\mathcal{L}(t)\mathbf{W}(t)+\mathbf{W}(t)^{-1}\frac{d}{dt}\mathcal{L}(t)\mathbf{W}(t)+\mathbf{W}(t)^{-1}\mathcal{L}(t)\frac{d}{dt}\mathbf{W}(t).$$

From (61), we have

$$\frac{d}{dt}\mathbf{W}(t)^{-1}=i\mathbf{W}(t)^{-1}T^{(r)}_{U(t)U(t)^{\ast}}.$$

Therefore,

$$\displaystyle\frac{d}{dt}\left(\mathbf{W}(t)^{-1}\mathcal{L}(t)\mathbf{W}(t)\right)$$

$$\displaystyle= \displaystyle i\mathbf{W}(t)^{-1}T^{(r)}_{U(t)U(t)^{\ast}}\mathcal{L}(t)\mathbf{W}(t)+\mathbf{W}(t)^{-1}\frac{d}{dt}\mathcal{L}(t)\mathbf{W}(t)-i\mathbf{W}(t)^{-1}\mathcal{L}(t)T^{(r)}_{U(t)U(t)^{\ast}}\mathbf{W}(t)$$

$$\displaystyle= \displaystyle\mathbf{W}(t)^{-1}\left(T^{(r)}_{U(t)U(t)^{\ast}}\mathcal{L}(t)+\frac{d}{dt}\mathcal{L}(t)-i\mathcal{L}(t)T^{(r)}_{U(t)U(t)^{\ast}}\right)\mathbf{W}(t).$$

By the Lax pair identity (14)

$$\frac{d}{dt}\mathcal{L}(t)=i[\mathcal{L}(t),T^{(r)}_{U(t)U(t)^{\ast}}].$$

Hence,

$$\frac{d}{dt}\left(\mathbf{W}(t)^{-1}\mathcal{L}(t)\mathbf{W}(t)\right)=0.$$

It follows that

$$\mathbf{W}(t)^{-1}\mathcal{L}(t)\mathbf{W}(t)=\mathbf{W}(0)^{-1}\mathcal{L}(0)\mathbf{W}(0)=\mathcal{L}(0).$$

For the reader’s convenience, we provide some additional details of the argument in [27].

###### Lemma A.5

[27, Lemma 4.2] As in the previous lemma, let $U$ and $\mathbf{W}$ be as above. Then the following identity holds on $H^{2}_{n\times n}$ for all $t\in\mathbb{R}$ :

$$\mathbf{W}(t)^{\ast}S^{\ast}\mathbf{W}(t)H_{U(0)}^{(r)}H_{U(0)}^{(l)}=e^{itK_{U(0)}^{(r)}K_{U(0)}^{(l)}}S^{\ast}e^{-itH_{U(0)}^{(r)}H_{U(0)}^{(l)}}H_{U(0)}^{(r)}H_{U(0)}^{(l)}.$$

Moreover, for any constant matrix $P\in\mathbb{C}^{n\times n}$ , we have

$$\displaystyle\mathbf{W}(t)^{\ast}(P)=e^{itH_{U(0)}^{(r)}H_{U(0)}^{(l)}}(P)\in H^{2}_{n\times n}.$$

We also have

$$\displaystyle\mathbf{W}(t)^{\ast}(U(t))=U(0)\in\mathcal{H}_{+}^{s}(\mathbb{T},\mathbb{C}^{n\times n}).$$

Proof. Set $\mathcal{Y}(t):=\mathbf{W}(t)^{\ast}S^{\ast}\mathbf{W}(t)H^{(r)}_{U(0)}H^{(l)}_{U(0)}$. By (61), we have

$$\displaystyle\frac{\mathrm{d}}{\mathrm{d}t}\mathbf{W}(t)^{\ast}=i\mathbf{W}(t)^{\ast}T_{U(t)U(t)^{\ast}}^{(r)}.$$

As before, let $\mathcal{L}(t):=H^{(r)}_{U(t)}H^{(l)}_{U(t)}$. Then

$$\displaystyle\frac{d}{dt}\mathcal{Y}(t)= \displaystyle\frac{d(\mathbf{W}(t)^{\ast}S^{\ast})}{dt}\mathbf{W}(t)\mathcal{L}(0)+\mathbf{W}(t)^{\ast}S^{\ast}\frac{d\mathbf{W}(t)}{dt}\mathcal{L}(0)$$

$$\displaystyle= \displaystyle i\mathbf{W}(t)^{\ast}T_{U(t)U(t)^{\ast}}^{(r)}S^{\ast}\mathbf{W}(t)\mathcal{L}(0)+\mathbf{W}(t)^{\ast}S^{\ast}\left(-iT_{U(t)U(t)^{\ast}}^{(r)}\mathbf{W}(t)\right)\mathcal{L}(0)$$

$$\displaystyle= \displaystyle-i\mathbf{W}(t)^{\ast}\left[S^{\ast},T_{U(t)U(t)^{\ast}}^{(r)}\right]\mathbf{W}(t)\mathcal{L}(0)$$

$$\displaystyle= \displaystyle-i\mathbf{W}(t)^{\ast}\left[S^{\ast},T_{U(t)U(t)^{\ast}}^{(r)}\right]\mathcal{L}(t)\mathbf{W}(t),$$

where the last equality follows from the unitary equivalences (62) in Lemma A.4.

By Lemma A.3, we have

$$\displaystyle\left[S^{\ast},T_{U(t)U(t)^{\ast}}^{(r)}\right]\mathcal{L}(t)= \displaystyle K^{(r)}_{U(t)}\left(H^{(l)}_{U(t)}H^{(r)}_{U(t)}-K^{(l)}_{U(t)}K^{(r)}_{U(t)}\right)H_{U(t)}^{(l)}$$

$$\displaystyle= \displaystyle K^{(r)}_{U(t)}H^{(l)}_{U(t)}\mathcal{L}(t)-K^{(r)}_{U(t)}K^{(l)}_{U(t)}K^{(r)}_{U(t)}H_{U(t)}^{(l)}$$

$$\displaystyle= \displaystyle S^{\ast}\mathcal{L}(t)\mathcal{L}(t)-K^{(r)}_{U(t)}K^{(l)}_{U(t)}K^{(r)}_{U(t)}H_{U(t)}^{(l)}.$$

Again by Lemma A.4,

$$\displaystyle\frac{d}{dt}\mathcal{Y}(t)= \displaystyle-i\mathbf{W}(t)^{\ast}\left(S^{\ast}\mathcal{L}(t)\mathcal{L}(t)-K^{(r)}_{U(t)}K^{(l)}_{U(t)}K^{(r)}_{U(t)}H_{U(t)}^{(l)}\right)\mathbf{W}(t)$$

$$\displaystyle= \displaystyle-i\mathbf{W}(t)^{\ast}S^{\ast}\mathcal{L}(t)\mathcal{L}(t)\mathbf{W}(t)+i\mathbf{W}(t)^{\ast}K^{(r)}_{U(t)}K^{(l)}_{U(t)}S^{\ast}H^{(r)}_{U(t)}H_{U(t)}^{(l)}\mathbf{W}(t)$$

$$\displaystyle\overset{\text{by}(\ref{unitary equivalences})}{=} \displaystyle-i\mathbf{W}(t)^{\ast}S^{\ast}\mathcal{L}(t)\mathbf{W}(t)\mathcal{L}(0)+i\mathbf{W}(t)^{\ast}\mathbf{W}(t)K^{(r)}_{U(0)}K^{(l)}_{U(0)}\mathbf{W}(t)^{\ast}S^{\ast}\mathbf{W}(t)\mathcal{L}(0)$$

$$\displaystyle= \displaystyle-i\mathcal{Y}(t)\mathcal{L}(0)+iK^{(r)}_{U(0)}K^{(l)}_{U(0)}\mathcal{Y}(t).$$

Now we have

$$\displaystyle\mathcal{Y}(t)= \displaystyle e^{itK^{(r)}_{U(0)}K^{(l)}_{U(0)}}\mathcal{Y}(0)e^{-it\mathcal{L}(0)}$$

$$\displaystyle= \displaystyle e^{itK^{(r)}_{U(0)}K^{(l)}_{U(0)}}\mathbf{W}(0)^{\ast}S^{\ast}\mathbf{W}(0)\mathcal{L}(0)e^{-it\mathcal{L}(0)}$$

$$\displaystyle= \displaystyle e^{itK^{(r)}_{U(0)}K^{(l)}_{U(0)}}S^{\ast}e^{-it\mathcal{L}(0)}\mathcal{L}(0).$$

Thus (63) obtains.

Next, by (62) and (66), then for any constant matrix $P\in\mathbb{C}^{n\times n}$, we have

$$H_{U}^{(r)}H_{U}^{(l)}(P)=T_{UU^{\ast}}^{(r)}(P)$$

and

$$\displaystyle\frac{\mathrm{d}}{\mathrm{d}t}(\mathbf{W}(t)^{\ast}(P))=i\mathbf{W}(t)^{\ast}\mathcal{L}(t)(P)=i\mathcal{L}(0)\mathbf{W}(t)^{\ast}(P).$$

The solution is

$$\displaystyle\mathbf{W}(t)^{\ast}(P)=e^{it\mathcal{L}(0)}\mathbf{W}(0)^{\ast}(P)=e^{it\mathcal{L}(0)}(P).$$

Thus (64) obtains.

Finally, by (1) and (66), then

$$\displaystyle\frac{d}{dt}\left(\mathbf{W}(t)^{\ast}(U(t))\right) \displaystyle=\frac{d}{dt}\left(\mathbf{W}(t)^{\ast}\right)(U(t))+\mathbf{W}(t)^{\ast}(\partial_{t}U(t))$$

$$\displaystyle=i\mathbf{W}(t)^{\ast}T_{U(t)U(t)^{\ast}}^{(r)}(U(t))-i\mathbf{W}(t)^{\ast}\left(T_{U(t)U(t)^{\ast}}^{(r)}(U(t))\right)$$

$$\displaystyle=0.$$

Thus,

$$\mathbf{W}(t)^{\ast}(U(t))=\mathbf{W}(0)^{\ast}(U(0))=U(0),$$

which proves (65).

We now provide the proof of Theorem 2.12, following the argument in [27].

Proof of Theorem 2.12. We prove only the first explicit formula. For every $\mathcal{V}\in H^{2}_{n\times n}$,

$$\displaystyle\underline{\mathcal{V}}(z) \displaystyle=\sum_{m=0}^{\infty}\widehat{\mathcal{V}}(m)z^{m}=\sum_{k,j=1}^{n}\sum_{m=0}^{\infty}z^{m}\langle\mathcal{V},S^{m}\mathbb{E}_{kj}\rangle\mathbb{E}_{kj}$$

$$\displaystyle=\sum_{k,j}\sum_{m=0}^{\infty}z^{m}\langle(S^{\ast})^{m}\mathcal{V},\mathbb{E}_{kj}\rangle\mathbb{E}_{kj}$$

$$\displaystyle=\Delta\left(\sum_{m=0}^{\infty}\left(zS^{\ast}\right)^{m}\mathcal{V}\right)$$

$$\displaystyle=\Delta\left((I-zS^{\ast})^{-1}\mathcal{V}\right).$$

Then

$$\displaystyle\underline{\mathcal{V}}(z)=\Delta\left((I-zS^{\ast})^{-1}\mathcal{V}\right),z\in\mathbb{D}.$$

We first consider the case where the initial datum $U(0)$ is rational. Let $U\in C^{\infty}(\mathbb{R},\mathcal{H}_{+}^{s}(\mathbb{T},\mathbb{C}^{n\times n}))$ be a solution of (1), $s>1/2$. Applying (67) to $\mathcal{V}=U(t)$, $\underline{\mathcal{V}}(z)=\underline{U}(t,z)$ and using the unitarity of $\mathbf{W}(t)$, we get

$$\displaystyle\underline{U}(t,z) \displaystyle=\Delta\left((I-zS^{\ast})^{-1}U(t)\right)$$

$$\displaystyle=\sum_{k,j}\langle\mathbf{W}(t)^{\ast}(I-zS^{\ast})^{-1}U(t),\mathbf{W}(t)^{\ast}\mathbb{E}_{kj}\rangle_{H^{2}_{n\times n}}\mathbb{E}_{kj},$$

which yield

$$\displaystyle\underline{U}(t,z)=\sum_{k,j}\langle(I-z\mathbf{W}(t)^{\ast}S^{\ast}\mathbf{W}(t))^{-1}\mathbf{W}(t)^{\ast}U(t),\mathbf{W}(t)^{\ast}\mathbb{E}_{kj}\rangle_{H^{2}_{n\times n}}\mathbb{E}_{kj}.$$

Indeed,

$$\displaystyle\underline{U}(t,z) \displaystyle=\sum_{k,j}\langle\mathbf{W}(t)^{\ast}\sum_{m=0}^{\infty}(zS^{\ast})^{m}U(t),\mathbf{W}(t)^{\ast}\mathbb{E}_{kj}\rangle\mathbb{E}_{kj}$$

$$\displaystyle=\sum_{k,j}\langle\sum_{m=0}^{\infty}z^{m}\mathbf{W}(t)^{\ast}(S^{\ast})^{m}\mathbf{W}(t)\mathbf{W}(t)^{\ast}U(t),\mathbf{W}(t)^{\ast}\mathbb{E}_{kj}\rangle\mathbb{E}_{kj}$$

$$\displaystyle=\sum_{k,j}\langle\sum_{m=0}^{\infty}z^{m}\left(\mathbf{W}(t)^{\ast}S^{\ast}\mathbf{W}(t)\right)^{m}\mathbf{W}(t)^{\ast}U(t),\mathbf{W}(t)^{\ast}\mathbb{E}_{kj}\rangle\mathbb{E}_{kj}$$

$$\displaystyle=\sum_{k,j}\langle(I-z\mathbf{W}(t)^{\ast}S^{\ast}\mathbf{W}(t))^{-1}\mathbf{W}(t)^{\ast}U(t),\mathbf{W}(t)^{\ast}\mathbb{E}_{kj}\rangle\mathbb{E}_{kj}.$$

By Proposition 3.5 in [27], which relies on Kronecker’s theorem for rational symbols, we obtain

$$\operatorname{Ran}H^{(r)}_{U(0)}=\operatorname{Ran}\left(H^{(r)}_{U(0)}H^{(l)}_{U(0)}\right).$$

Since $U(0)\in\operatorname{Ran}H^{(r)}_{U(0)}$, we have $U(0)\in\operatorname{Ran}\left(H^{(r)}_{U(0)}H^{(l)}_{U(0)}\right)$. By (63), the following identity holds on the range of $H^{(r)}_{U(0)}H^{(l)}_{U(0)}$,

$$\displaystyle\mathbf{W}(t)^{\ast}S^{\ast}\mathbf{W}(t)= \displaystyle e^{itK_{U(0)}^{(r)}K_{U(0)}^{(l)}}S^{\ast}e^{-itH_{U(0)}^{(r)}H_{U(0)}^{(l)}}.$$

It remains to plug identities (64), (65), (69) into (68). We finally obtain

$$\displaystyle\underline{U}(t,z)= \displaystyle\sum_{k,j=1}^{n}\langle(I-ze^{itK_{U(0)}^{(r)}K_{U(0)}^{(l)}}S^{\ast}e^{-itH_{U(0)}^{(r)}H_{U(0)}^{(l)}})^{-1}(U(0)),e^{itH_{U(0)}^{(r)}H_{U(0)}^{(l)}}(\mathbb{E}_{kj})\rangle\mathbb{E}_{kj}$$

$$\displaystyle= \displaystyle\Delta\left((I-ze^{-itH^{(r)}_{U(0)}H^{(l)}_{U(0)}}e^{itK^{(r)}_{U(0)}K^{(l)}_{U(0)}}S^{\ast})^{-1}e^{-itH^{(r)}_{U(0)}H^{(l)}_{U(0)}}(U(0))\right),$$

which proves the formula for rational initial data. The general case $U(0)\in\mathcal{H}_{+}^{s}(\mathbb{T},\mathbb{C}^{n\times n})$, $s>1/2$, follows by the approximation argument and the continuity of the flow map used in the proof of Theorem 1.6 in [27].

Acknowledgement: P. Ma was supported by NNSF of China (Grant numbers 12171484,12571140), the Natural Science Foundation of Hunan Province (Grant number 2023JJ20056), the Science and Technology Innovation Program of Hunan Province (Grant number 2023RC3028), and Central South University Innovation-Driven Research Programme (Grant number 2023CXQD032), Hunan Basic Science Research Center for Mathematical Analysis (2024JC2002). M. Li was also supported by the Graduate Research and Innovation Projects of Hunan Province (Grant number CX20250159).
